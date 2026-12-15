"""Build RSS and JSON feeds for the blog from blog_index.json.

The blog hub and every post link to `/feed.xml` (RSS 2.0) and `/feed.json`
(JSON Feed 1.1) in their <head>, so feed readers and crawlers can subscribe.
Entries come from the same manifest that drives `/blogs/`, so the feeds stay
in step with the site each time the scheduled job runs. Repeat runs replace
the generated files and the marker block in each page head, so the script is
safe to run on every job.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
BLOG = ROOT / "blog"
MANIFEST = ROOT / "blog_index.json"
RSS_FILE = ROOT / "feed.xml"
JSON_FILE = ROOT / "feed.json"

HOST = "https://www.vcardqrcodegenerator.com"
HUB_URL = f"{HOST}/blogs/"
RSS_URL = f"{HOST}/feed.xml"
JSON_URL = f"{HOST}/feed.json"
TITLE = "vCard QR Code Generator Blog"
DESCRIPTION = "Guides about vCard QR codes, contactless networking and digital business cards."
AUTHOR = "vCard QR Code Generator"

START = "<!-- feed-links:start -->"
END = "<!-- feed-links:end -->"
LINKS = "\n".join(
    [
        START,
        f'  <link rel="alternate" type="application/rss+xml" title="{TITLE}" href="{RSS_URL}">',
        f'  <link rel="alternate" type="application/feed+json" title="{TITLE} (JSON Feed)" href="{JSON_URL}">',
        END,
    ]
)
CANONICAL = re.compile(r'<link rel="canonical" href="[^"]+"\s*/?>')


def absolute_url(post: dict) -> str:
    url = post.get("url") or f"/blog/{post.get('slug', '')}/"
    if url.startswith("https://vcardqrcodegenerator.com/"):
        url = url[len("https://vcardqrcodegenerator.com"):]
    if url.startswith("http://vcardqrcodegenerator.com/"):
        url = url[len("http://vcardqrcodegenerator.com"):]
    if url.startswith("/"):
        url = HOST + url
    return url


def post_date(post: dict) -> datetime:
    raw = (post.get("date") or "").strip()
    try:
        return datetime.strptime(raw[:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)
    except ValueError:
        return datetime(1970, 1, 1, tzinfo=timezone.utc)


def clean_title(post: dict) -> str:
    return post.get("title") or (post.get("slug") or "").replace("-", " ")


def clean_description(post: dict) -> str:
    return post.get("description") or clean_title(post)


def latest_posts() -> list[dict]:
    posts = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if not isinstance(posts, list) or not posts:
        raise ValueError("blog_index.json is empty; nothing to do.")
    return sorted(posts, key=lambda p: (post_date(p), p.get("url") or ""), reverse=True)


def render_rss(posts: list[dict]) -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">',
        "  <channel>",
        f"    <title>{escape(TITLE)}</title>",
        f"    <link>{HUB_URL}</link>",
        f'    <atom:link href="{RSS_URL}" rel="self" type="application/rss+xml" />',
        f"    <description>{escape(DESCRIPTION)}</description>",
        "    <language>en-us</language>",
        f"    <lastBuildDate>{format_datetime(post_date(posts[0]), usegmt=True)}</lastBuildDate>",
    ]
    for post in posts:
        url = absolute_url(post)
        lines += [
            "    <item>",
            f"      <title>{escape(clean_title(post))}</title>",
            f"      <link>{escape(url)}</link>",
            f'      <guid isPermaLink="true">{escape(url)}</guid>',
            f"      <description>{escape(clean_description(post))}</description>",
            f"      <pubDate>{format_datetime(post_date(post), usegmt=True)}</pubDate>",
            "    </item>",
        ]
    lines += ["  </channel>", "</rss>"]
    return "\n".join(lines) + "\n"


def render_json(posts: list[dict]) -> str:
    items = []
    for post in posts:
        url = absolute_url(post)
        stamp = post_date(post).strftime("%Y-%m-%dT%H:%M:%SZ")
        items.append(
            {
                "id": url,
                "url": url,
                "title": clean_title(post),
                "summary": clean_description(post),
                "content_text": clean_description(post),
                "date_published": stamp,
                "date_modified": stamp,
                "authors": [{"name": AUTHOR, "url": HOST + "/"}],
            }
        )
    feed = {
        "version": "https://jsonfeed.org/version/1.1",
        "title": TITLE,
        "home_page_url": HUB_URL,
        "feed_url": JSON_URL,
        "description": DESCRIPTION,
        "language": "en-US",
        "authors": [{"name": AUTHOR, "url": HOST + "/"}],
        "items": items,
    }
    return json.dumps(feed, ensure_ascii=False, indent=2) + "\n"


def write_if_changed(path: Path, text: str) -> bool:
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    path.write_text(text, encoding="utf-8")
    return True


def add_links(page: str) -> str:
    if START in page and END in page:
        before, rest = page.split(START, 1)
        _, after = rest.split(END, 1)
        return before + LINKS + after
    match = CANONICAL.search(page)
    if not match:
        return page
    return page[: match.end()] + "\n" + LINKS + page[match.end():]


def is_redirect(page: str) -> bool:
    return 'http-equiv="refresh"' in page or "http-equiv='refresh'" in page


def main() -> int:
    try:
        posts = latest_posts()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1

    changed = 0
    if write_if_changed(RSS_FILE, render_rss(posts)):
        changed += 1
    if write_if_changed(JSON_FILE, render_json(posts)):
        changed += 1

    pages = [ROOT / "blogs" / "index.html"]
    pages += [BLOG / post["slug"] / "index.html" for post in posts if post.get("slug")]
    for page_path in pages:
        if not page_path.is_file():
            continue
        page = page_path.read_text(encoding="utf-8")
        if is_redirect(page):
            continue
        new_page = add_links(page)
        if new_page != page:
            page_path.write_text(new_page, encoding="utf-8")
            changed += 1

    print(f"Feeds cover {len(posts)} posts; updated {changed} files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
