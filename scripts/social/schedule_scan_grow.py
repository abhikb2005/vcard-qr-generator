#!/usr/bin/env python3
"""Schedule the 30 Scan & Grow posts through Buffer's free API.

Default mode is a dry run. It reads the calendar and the generated assets,
then prints the schedule. Pass --apply and set BUFFER_API_KEY to create the
posts in Buffer. The script skips posts that are already scheduled at the
same time on the same channel, so it is safe to rerun.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
CALENDAR = ROOT / "docs" / "newsletter" / "30-day-post-calendar.md"
ASSET_DIR = ROOT / "assets" / "social" / "scan-and-grow"
MANIFEST = ASSET_DIR / "manifest.json"
SITE_URL = "https://www.vcardqrcodegenerator.com"
BUFFER_API = "https://api.buffer.com"
PLATFORMS = ("Pinterest", "Instagram", "LinkedIn")
SERVICES = {"Pinterest": "pinterest", "Instagram": "instagram", "LinkedIn": "linkedin"}

DAY_RE = re.compile(
    r"^### Day (\d+) \([A-Za-z]+\) — (Pinterest|Instagram|LinkedIn)\s*$", re.M
)

ORGS_QUERY = """
query GetOrganizations {
  account {
    organizations { id name }
  }
}
"""

CHANNELS_QUERY = """
query GetChannels($organizationId: OrganizationId!) {
  channels(input: { organizationId: $organizationId }) {
    id
    name
    displayName
    service
    isDisconnected
    isLocked
    isQueuePaused
  }
}
"""

PINTEREST_CHANNEL_QUERY = """
query GetPinterestChannel($id: ChannelId!) {
  channel(input: { id: $id }) {
    id
    metadata {
      ... on PinterestMetadata {
        boards { id name serviceId url }
      }
    }
  }
}
"""

POSTS_QUERY = """
query ExistingPosts($organizationId: OrganizationId!, $channelIds: [ChannelId!]) {
  posts(
    first: 100
    input: {
      organizationId: $organizationId
      filter: { status: [scheduled], channelIds: $channelIds }
    }
  ) {
    edges {
      node { id channelId dueAt }
    }
  }
}
"""

CREATE_POST = """
mutation CreatePost($input: CreatePostInput!) {
  createPost(input: $input) {
    ... on PostActionSuccess {
      post { id channelId dueAt status }
    }
    ... on MutationError { message }
  }
}
"""


def default_start_date() -> date:
    today = date.today()
    days = (7 - today.weekday()) % 7
    return today + timedelta(days=days or 7)


def label_value(block: str, label: str) -> str | None:
    match = re.search(rf"^\*\*{re.escape(label)}:\*\*[ \t]*(.*)$", block, re.M)
    if not match:
        return None
    if match.group(1).strip():
        return match.group(1).strip()
    rest = block[match.end():]
    stop = len(rest)
    for next_label in re.finditer(r"^\*\*[^*\n]+:\*\*", rest, re.M):
        stop = min(stop, next_label.start())
    value = rest[:stop].strip()
    return value or None


def parse_calendar(text: str) -> dict[int, dict]:
    matches = list(DAY_RE.finditer(text))
    if len(matches) != 30:
        raise ValueError(f"Expected 30 day sections in the calendar, found {len(matches)}")
    days: dict[int, dict] = {}
    for index, match in enumerate(matches):
        day = int(match.group(1))
        platform = match.group(2)
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        block = text[match.end():end]
        if day in days:
            raise ValueError(f"Duplicate day {day} in the calendar")
        item = {
            "day": day,
            "platform": platform,
            "post": label_value(block, "Post"),
            "link": label_value(block, "Link"),
            "title": label_value(block, "Title"),
            "description": label_value(block, "Description"),
            "alt": label_value(block, "Alt text"),
            "caption": label_value(block, "Caption"),
        }
        if platform == "Pinterest":
            missing = [key for key in ("link", "title", "description") if not item[key]]
        elif platform == "Instagram":
            missing = ["caption"] if not item["caption"] else []
        else:
            missing = ["caption"] if not item["caption"] else []
        if missing:
            raise ValueError(f"Day {day} ({platform}) is missing: {', '.join(missing)}")
        days[day] = item
    if sorted(days) != list(range(1, 31)):
        raise ValueError("Calendar days must run from 1 to 30")
    return days


def load_manifest() -> dict[int, dict]:
    rows = json.loads(MANIFEST.read_text(encoding="utf-8"))
    manifest = {int(row["day"]): row for row in rows}
    if sorted(manifest) != list(range(1, 31)):
        raise ValueError("Manifest must contain days 1 to 30")
    for day, row in manifest.items():
        if row.get("platform") not in PLATFORMS:
            raise ValueError(f"Day {day} has an unknown platform: {row.get('platform')}")
        slides = row.get("slides") or []
        if not slides:
            raise ValueError(f"Day {day} has no images")
        for filename in slides:
            if not (ASSET_DIR / filename).exists():
                raise ValueError(f"Missing image file: {filename}")
    return manifest


def asset_url(filename: str) -> str:
    return f"{SITE_URL}/assets/social/scan-and-grow/{filename}"


def build_plan(
    calendar: dict[int, dict],
    manifest: dict[int, dict],
    start_date: date,
    post_time: time,
    tz_name: str,
) -> list[dict]:
    tz = ZoneInfo(tz_name)
    plan = []
    for day in range(1, 31):
        item = calendar[day]
        row = manifest[day]
        if item["platform"] != row["platform"]:
            raise ValueError(
                f"Day {day}: calendar says {item['platform']}, manifest says {row['platform']}"
            )
        local_dt = datetime.combine(
            start_date + timedelta(days=day - 1), post_time, tzinfo=tz
        )
        due = local_dt.astimezone(timezone.utc)
        slides = row["slides"]
        platform = item["platform"]

        if platform == "Pinterest":
            text = item["description"]
            metadata = {
                "pinterest": {
                    "title": item["title"],
                    "url": item["link"],
                    "boardServiceId": os.environ.get("BUFFER_PINTEREST_BOARD", ""),
                }
            }
            first_image = {"url": asset_url(slides[0])}
            if item.get("alt"):
                first_image["metadata"] = {"altText": item["alt"]}
            assets = [{"image": first_image}]
        elif platform == "Instagram":
            text = item["caption"]
            metadata = {
                "instagram": {"type": "post", "shouldShareToFeed": True}
            }
            assets = [{"image": {"url": asset_url(name)}} for name in slides]
        else:
            text = item["caption"]
            metadata = None
            assets = [{"image": {"url": asset_url(slides[0])}}]

        plan.append(
            {
                "day": day,
                "platform": platform,
                "service": SERVICES[platform],
                "dueAt": due.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                "localTime": local_dt.strftime("%Y-%m-%d %H:%M %Z"),
                "post": item["post"],
                "title": item["title"] or item["post"],
                "link": item["link"] or "",
                "text": text,
                "assets": assets,
                "metadata": metadata,
                "images": slides,
            }
        )
    return plan


def write_plan_csv(plan: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            ["day", "due_at_utc", "platform", "post", "images", "link"]
        )
        for item in plan:
            writer.writerow(
                [
                    item["day"],
                    item["dueAt"],
                    item["platform"],
                    item["post"],
                    ";".join(item["images"]),
                    item["link"],
                ]
            )


def print_plan(plan: list[dict]) -> None:
    print(f"{'Day':>3}  {'UTC due':<20}  {'Platform':<10}  {'Imgs':>4}  Post")
    for item in plan:
        print(
            f"{item['day']:>3}  {item['dueAt'][:16].replace('T', ' '):<20}  "
            f"{item['platform']:<10}  {len(item['images']):>4}  {item['post']}"
        )
    print(f"\n{len(plan)} posts: 10 Pinterest, 10 Instagram, 10 LinkedIn.")


def buffer_request(api_key: str, query: str, variables: dict | None = None) -> dict:
    body = json.dumps({"query": query, "variables": variables or {}}).encode("utf-8")
    request = urllib.request.Request(
        BUFFER_API,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "scan-and-grow-scheduler/1.0",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            payload = json.load(response)
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8", "replace")[:600]
        raise RuntimeError(f"Buffer API returned HTTP {error.code}: {detail}") from error
    except urllib.error.URLError as error:
        raise RuntimeError(f"Could not reach Buffer API: {error.reason}") from error
    if payload.get("errors"):
        raise RuntimeError(
            "Buffer API error: " + json.dumps(payload["errors"])[:1000]
        )
    return payload.get("data") or {}


def resolve_organization(api_key: str) -> str:
    data = buffer_request(api_key, ORGS_QUERY)
    organizations = (data.get("account") or {}).get("organizations") or []
    if not organizations:
        raise RuntimeError("No Buffer organization found for this API key.")
    wanted = os.environ.get("BUFFER_ORG_ID", "").strip()
    if wanted:
        if not any(org["id"] == wanted for org in organizations):
            names = ", ".join(f"{org['name']} ({org['id']})" for org in organizations)
            raise RuntimeError(f"BUFFER_ORG_ID not found. Organizations: {names}")
        return wanted
    if len(organizations) > 1:
        names = ", ".join(f"{org['name']} ({org['id']})" for org in organizations)
        raise RuntimeError(
            "This account has more than one Buffer organization. "
            f"Set BUFFER_ORG_ID to one of: {names}"
        )
    return organizations[0]["id"]


def resolve_channels(api_key: str, organization_id: str) -> dict[str, str]:
    data = buffer_request(api_key, CHANNELS_QUERY, {"organizationId": organization_id})
    channels = data.get("channels") or []
    by_service: dict[str, list[dict]] = {}
    for channel in channels:
        if channel.get("isDisconnected") or channel.get("isLocked"):
            continue
        by_service.setdefault(channel.get("service", ""), []).append(channel)

    resolved: dict[str, str] = {}
    env_names = {
        "pinterest": "BUFFER_CHANNEL_PINTEREST",
        "instagram": "BUFFER_CHANNEL_INSTAGRAM",
        "linkedin": "BUFFER_CHANNEL_LINKEDIN",
    }
    for service, env_name in env_names.items():
        wanted = os.environ.get(env_name, "").strip()
        choices = by_service.get(service, [])
        if wanted:
            if not any(ch["id"] == wanted for ch in choices):
                names = ", ".join(
                    f"{ch.get('displayName') or ch['name']} ({ch['id']})" for ch in choices
                )
                raise RuntimeError(
                    f"{env_name} is not a usable {service} channel. Found: {names or 'none'}"
                )
            resolved[service] = wanted
        elif len(choices) == 1:
            resolved[service] = choices[0]["id"]
        elif not choices:
            raise RuntimeError(
                f"No connected, unlocked {service} channel found in Buffer."
            )
        else:
            names = ", ".join(
                f"{ch.get('displayName') or ch['name']} ({ch['id']})" for ch in choices
            )
            raise RuntimeError(
                f"More than one {service} channel found. Set {env_name} to one of: {names}"
            )
    return resolved


def resolve_pinterest_board(api_key: str, channel_id: str) -> str:
    data = buffer_request(api_key, PINTEREST_CHANNEL_QUERY, {"id": channel_id})
    metadata = (data.get("channel") or {}).get("metadata") or {}
    boards = metadata.get("boards") or []
    if not boards:
        raise RuntimeError(
            "No Pinterest boards found. Create a board on Pinterest, then refresh the channel in Buffer."
        )
    wanted = os.environ.get("BUFFER_PINTEREST_BOARD", "").strip()
    if wanted:
        for board in boards:
            if wanted in (board.get("serviceId"), board.get("id"), board.get("name")):
                return board["serviceId"]
        names = ", ".join(
            f"{board['name']} ({board['serviceId']})" for board in boards
        )
        raise RuntimeError(f"BUFFER_PINTEREST_BOARD not found. Boards: {names}")
    if len(boards) == 1:
        return boards[0]["serviceId"]
    names = ", ".join(f"{board['name']} ({board['serviceId']})" for board in boards)
    raise RuntimeError(
        "This Pinterest account has more than one board. "
        f"Set BUFFER_PINTEREST_BOARD to a board name or ID from: {names}"
    )


def parse_datetime(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)


def existing_slots(
    api_key: str, organization_id: str, channel_ids: list[str]
) -> set[tuple[str, str]]:
    data = buffer_request(
        api_key,
        POSTS_QUERY,
        {"organizationId": organization_id, "channelIds": channel_ids},
    )
    edges = (data.get("posts") or {}).get("edges") or []
    existing: set[tuple[str, str]] = set()
    for edge in edges:
        node = edge.get("node") or {}
        if node.get("dueAt") and node.get("channelId"):
            due = parse_datetime(node["dueAt"]).strftime("%Y-%m-%dT%H:%M")
            existing.add((node["channelId"], due))
    return existing


def check_asset_urls(plan: list[dict]) -> None:
    urls = sorted(
        {
            asset["image"]["url"]
            for item in plan
            for asset in item["assets"]
            if "image" in asset
        }
    )
    for url in urls:
        request = urllib.request.Request(url, method="HEAD")
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                if response.status != 200:
                    raise RuntimeError(f"Image URL returned {response.status}: {url}")
        except urllib.error.HTTPError as error:
            raise RuntimeError(f"Image URL returned {error.code}: {url}") from error
        except urllib.error.URLError as error:
            raise RuntimeError(f"Could not check image URL {url}: {error.reason}") from error
    print(f"Checked {len(urls)} live image URLs.")


def apply_plan(plan: list[dict], api_key: str, limit: int) -> int:
    organization_id = resolve_organization(api_key)
    channels = resolve_channels(api_key, organization_id)
    board_id = resolve_pinterest_board(api_key, channels["pinterest"])
    check_asset_urls(plan)

    existing = existing_slots(api_key, organization_id, list(channels.values()))
    created = 0
    skipped = 0
    failed = 0
    for item in plan:
        if limit and created >= limit:
            break
        channel_id = channels[item["service"]]
        slot = (channel_id, item["dueAt"][:16])
        if slot in existing:
            print(f"SKIP   day {item['day']:>2} {item['platform']:<9} already scheduled at {item['dueAt']}")
            skipped += 1
            continue

        metadata = item["metadata"]
        if metadata and "pinterest" in metadata:
            metadata = {
                "pinterest": {
                    **metadata["pinterest"],
                    "boardServiceId": board_id,
                }
            }
        input_data = {
            "channelId": channel_id,
            "schedulingType": "automatic",
            "mode": "customScheduled",
            "dueAt": item["dueAt"],
            "text": item["text"],
            "assets": item["assets"],
        }
        if metadata:
            input_data["metadata"] = metadata
        try:
            data = buffer_request(api_key, CREATE_POST, {"input": input_data})
        except RuntimeError as error:
            print(f"FAILED day {item['day']:>2} {item['platform']:<9}: {error}")
            failed += 1
            continue
        result = data.get("createPost") or {}
        if result.get("post"):
            post = result["post"]
            print(
                f"OK     day {item['day']:>2} {item['platform']:<9} "
                f"{item['dueAt']}  post={post.get('id')} status={post.get('status')}"
            )
            existing.add(slot)
            created += 1
        else:
            print(
                f"FAILED day {item['day']:>2} {item['platform']:<9}: "
                f"{result.get('message', 'unknown Buffer error')}"
            )
            failed += 1

    print(f"\nCreated {created}, skipped {skipped}, failed {failed}.")
    return 1 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Preview or schedule the Scan & Grow posts with Buffer."
    )
    parser.add_argument(
        "--start-date",
        help="First day in YYYY-MM-DD. Must be a Monday. Default: next Monday.",
    )
    parser.add_argument("--time", default="09:00", help="Local posting time, HH:MM. Default 09:00.")
    parser.add_argument(
        "--timezone",
        default="UTC",
        help="IANA timezone for --time and --start-date. Default UTC.",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Create the scheduled posts in Buffer. Needs BUFFER_API_KEY.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="With --apply, stop after creating this many posts. 0 means all.",
    )
    parser.add_argument(
        "--write-csv",
        metavar="PATH",
        help="Write a small plan CSV to this path.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print the full plan as JSON instead of a table.",
    )
    args = parser.parse_args()

    try:
        post_time = time.fromisoformat(args.time)
    except ValueError:
        print("--time must use HH:MM in 24-hour time.", file=sys.stderr)
        return 2
    if post_time.second or post_time.microsecond:
        print("--time must use HH:MM, without seconds.", file=sys.stderr)
        return 2

    try:
        if args.start_date:
            start_date = date.fromisoformat(args.start_date)
        else:
            start_date = default_start_date()
    except ValueError:
        print("--start-date must use YYYY-MM-DD.", file=sys.stderr)
        return 2
    if start_date.weekday() != 0:
        print(f"{start_date.isoformat()} is not a Monday. Choose a Monday.", file=sys.stderr)
        return 2

    try:
        calendar = parse_calendar(CALENDAR.read_text(encoding="utf-8"))
        manifest = load_manifest()
        plan = build_plan(calendar, manifest, start_date, post_time, args.timezone)
    except (OSError, ValueError, KeyError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    if args.write_csv:
        write_plan_csv(plan, Path(args.write_csv))
        print(f"Wrote plan CSV to {args.write_csv}")

    if not args.apply:
        if args.json:
            print(json.dumps(plan, indent=2, ensure_ascii=False))
        else:
            print_plan(plan)
            print("Dry run only. Add --apply with BUFFER_API_KEY to schedule these posts.")
        return 0

    api_key = os.environ.get("BUFFER_API_KEY", "").strip()
    if not api_key:
        print("BUFFER_API_KEY is not set. Save it in the environment and run again.", file=sys.stderr)
        return 2
    try:
        return apply_plan(plan, api_key, args.limit)
    except RuntimeError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
