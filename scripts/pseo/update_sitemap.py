from __future__ import annotations
import json
import logging
import re
import subprocess
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List
from xml.etree.ElementTree import Element, SubElement, tostring
import xml.dom.minidom

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://www.vcardqrcodegenerator.com"
CANONICAL_HOST = "www.vcardqrcodegenerator.com"
CANONICAL_SCHEME = "https"
MANIFEST = ROOT / "blog_index.json"
SITEMAP = ROOT / "sitemap.xml"
ROBOTS  = ROOT / "robots.txt"

BLOG_DIRS = ["blog", "blogs"]  # scan both roots

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.IGNORECASE | re.DOTALL)
REDIRECT_RE = re.compile(r'<meta\b[^>]*\bhttp-equiv\s*=\s*["\x27]refresh["\x27]', re.I)
META_DESC_RE = re.compile(
    r"<meta\s+[^>]*name=[\"']description[\"'][^>]*content=[\"'](.*?)[\"']",
    re.IGNORECASE | re.DOTALL,
)

@dataclass
class Post:
    slug: str
    url: str
    title: str
    description: str
    date: str  # ISO date (YYYY-MM-DD)

    def to_dict(self) -> Dict[str, str]:
        return {
            "slug": self.slug,
            "title": self.title,
            "description": self.description,
            "url": self.url,
            "date": self.date,
        }

def _git_last_commit_iso(path: Path) -> str:
    try:
        iso = subprocess.check_output(
            ["git", "log", "-1", "--format=%cI", "--", str(path.relative_to(ROOT))],
            cwd=ROOT, text=True
        ).strip()
        if iso:
            return iso
    except Exception as exc:
        logging.warning("Could not read git date for %s: %s", path, exc)
        pass
    return datetime.now(timezone.utc).isoformat()

def _parse_html_meta(html: str) -> Dict[str, str]:
    title_match = TITLE_RE.search(html)
    desc_match = META_DESC_RE.search(html)
    title = (title_match.group(1).strip() if title_match else "Untitled")
    description = (desc_match.group(1).strip() if desc_match else "")
    return {"title": title, "description": description}

def _load_manifest() -> Dict[str, Dict[str, str]]:
    if not MANIFEST.exists():
        return {}
    try:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except Exception as exc:
        logging.warning("Could not parse %s: %s", MANIFEST, exc)
        return {}
    out = {}
    if isinstance(data, list):
        for row in data:
            if isinstance(row, dict) and "slug" in row:
                out[row["slug"]] = row
    return out

def _discover_posts() -> List[Post]:
    existing = _load_manifest()
    posts: List[Post] = []
    for root_name in BLOG_DIRS:
        root = ROOT / root_name
        if not root.exists():
            continue
        for idx in sorted(root.glob("*/index.html")):
            slug = idx.parent.name
            # URL namespace matches the directory root
            url = f"/{root_name}/{slug}/"
            try:
                html = idx.read_text(encoding="utf-8")
                if REDIRECT_RE.search(html):
                    continue
                meta = _parse_html_meta(html)
                prev = existing.get(slug, {})
                # Preserve existing date when possible; else derive from git commit date
                prev_date = prev.get("date", "")
                if prev_date:
                    date_iso = prev_date[:10]
                else:
                    commit_iso = _git_last_commit_iso(idx)
                    date_iso = commit_iso[:10]
                posts.append(
                    Post(
                        slug=slug,
                        url=url,
                        title=meta["title"] or prev.get("title") or slug.replace("-", " ").title(),
                        description=meta["description"] or prev.get("description", ""),
                        date=date_iso,
                    )
                )
            except Exception as exc:
                logging.warning("Skipping malformed post at %s: %s", idx, exc)
    # Sort newest first by date
    posts.sort(key=lambda p: p.date, reverse=True)
    return posts

def _write_manifest(posts: Iterable[Post]) -> None:
    MANIFEST.write_text(
        json.dumps([p.to_dict() for p in posts], indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

def file_lastmod_iso(path: Path) -> str:
    try:
        timestamp = path.stat().st_mtime
    except FileNotFoundError:
        return datetime.now(timezone.utc).isoformat(timespec="seconds")
    dt = datetime.fromtimestamp(timestamp, tz=timezone.utc)
    return dt.isoformat(timespec="seconds")


def _load_existing_sitemap_lastmods() -> Dict[str, str]:
    if not SITEMAP.exists():
        return {}
    try:
        text = SITEMAP.read_text(encoding="utf-8")
    except Exception as exc:
        logging.warning("Could not read existing sitemap lastmods from %s: %s", SITEMAP, exc)
        return {}

    lastmods: Dict[str, str] = {}
    for match in re.finditer(
        r"<url>\s*<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>\s*</url>",
        text,
        re.DOTALL,
    ):
        lastmods[match.group(1).strip()] = match.group(2).strip()
    return lastmods


def normalize_url(path: Path) -> str:
    rel = path.resolve().relative_to(ROOT)

    if rel == Path("index.html"):
        url_path = "/"
    elif rel == Path("blogs/index.html"):
        url_path = "/blogs/"
    elif len(rel.parts) >= 3 and rel.parts[0] == "blog" and rel.name == "index.html":
        slug = rel.parts[1]
        url_path = f"/blog/{slug}/"
    elif len(rel.parts) == 1 and rel.suffix == ".html":
        url_path = f"/{rel.name}"
    else:
        parts = list(rel.parts)
        if parts and parts[-1] == "index.html":
            parts = parts[:-1]
            url_path = "/" + "/".join(parts) + "/" if parts else "/"
        else:
            url_path = "/" + "/".join(parts)

    if not url_path.startswith("/"):
        url_path = f"/{url_path}"

    if url_path == "/":
        return f"{CANONICAL_SCHEME}://{CANONICAL_HOST}/"
    return f"{CANONICAL_SCHEME}://{CANONICAL_HOST}{url_path}"


def _add_url(urlset: Element, loc: str, lastmod_iso: str):
    el = SubElement(urlset, "url")
    SubElement(el, "loc").text = loc
    SubElement(el, "lastmod").text = lastmod_iso
def _write_sitemap(posts: List[Post]) -> None:
    urlset = Element("urlset")
    urlset.set("xmlns", "http://www.sitemaps.org/schemas/sitemap/0.9")

    seen: set[str] = set()
    existing_lastmods = _load_existing_sitemap_lastmods()

    def include(path: Path) -> None:
        if not path.exists():
            return
        try:
            html = path.read_text(encoding="utf-8")
            if REDIRECT_RE.search(html):
                return
            if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+content=["\'][^"\']*noindex', html, re.I):
                return
            loc = normalize_url(path)
            if loc in seen:
                return
            seen.add(loc)
            _add_url(urlset, loc, existing_lastmods.get(loc) or _git_last_commit_iso(path))
        except Exception as exc:
            logging.warning("Skipping sitemap path %s: %s", path, exc)

    include(ROOT / "index.html")
    include(ROOT / "privacy-policy.html")
    include(ROOT / "contact.html")
    include(ROOT / "terms-of-service.html")
    include(ROOT / "logo-qr-code.html")
    include(ROOT / "qr-code-with-logo.html")
    include(ROOT / "dynamic-qr-code-generator.html")
    include(ROOT / "bulk-qr-code.html")
    include(ROOT / "vcard-qr-checker.html")
    include(ROOT / "qr-code-print-checklist.html")
    include(ROOT / "alternatives" / "index.html")

    # Profession + city pages: include the hub and every generated page.
    p_root = ROOT / "p"
    include(p_root / "index.html")
    for page in sorted(p_root.glob("*/index.html")):
        include(page)

    blogs_index = ROOT / "blogs" / "index.html"
    if blogs_index.exists():
        include(blogs_index)

    for post in posts:
        slug = post.slug
        candidate_paths = [
            ROOT / "blog" / slug / "index.html",
            ROOT / "blogs" / slug / "index.html",
        ]
        for candidate in candidate_paths:
            if candidate.exists():
                try:
                    include(candidate)
                except Exception as exc:
                    logging.warning("Skipping sitemap candidate %s: %s", candidate, exc)
                break

    try:
        xml_string = tostring(urlset, 'utf-8')
        dom = xml.dom.minidom.parseString(xml_string)
        pretty_xml = dom.toprettyxml(indent="  ")
        # Remove the extra XML declaration from minidom
        pretty_xml = "\n".join(pretty_xml.split("\n")[1:])
    except Exception as exc:
        logging.warning("Could not render sitemap XML: %s", exc)
        return

    SITEMAP.write_text(
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n" + pretty_xml,
        encoding="utf-8",
    )

def _ensure_robots():
    line = f"Sitemap: {SITE}/sitemap.xml"
    if ROBOTS.exists():
        lines = ROBOTS.read_text(encoding="utf-8").splitlines()
        non_sitemap_lines = [item for item in lines if not item.lower().startswith("sitemap:")]
        ROBOTS.write_text("\n".join([*non_sitemap_lines, "", line, ""]), encoding="utf-8")
    else:
        ROBOTS.write_text(line + "\n", encoding="utf-8")

def main():
    try:
        posts = _discover_posts()
        _write_manifest(posts)
        _write_sitemap(posts)
        _ensure_robots()
    except Exception as exc:
        logging.warning("pSEO sitemap refresh skipped after unexpected error: %s", exc)

if __name__ == "__main__":
    main()
