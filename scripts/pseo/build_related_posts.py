"""Add a short "Related guides" block to every blog post.

The posts had no links to each other, so each article was a dead end for a
reader and for a crawler. This script picks the closest posts from
`blog_index.json` (by shared words in the slug and title, newest first on a
tie) and writes four links into the page between two marker comments. Repeat
runs replace the block, so the script is safe to run on every scheduled job.

Pages that redirect elsewhere are skipped.
"""
from __future__ import annotations

import html
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BLOG = ROOT / "blog"
MANIFEST = ROOT / "blog_index.json"

START = "<!-- related-posts:start -->"
END = "<!-- related-posts:end -->"
MAX_LINKS = 4

STOPWORDS = {
    "a", "an", "and", "are", "at", "be", "best", "by", "can", "code", "codes",
    "do", "does", "for", "free", "from", "generator", "guide", "how", "in",
    "is", "it", "make", "new", "of", "on", "or", "qr", "s", "the", "to",
    "vs", "what", "when", "which", "why", "with", "without", "your",
}


def tokens(post: dict) -> set[str]:
    text = f"{post.get('slug', '')} {post.get('title', '')}".lower()
    words = re.split(r"[^a-z0-9]+", text)
    return {word for word in words if len(word) > 2 and word not in STOPWORDS}


def related_for(post: dict, posts: list[dict]) -> list[dict]:
    mine = tokens(post)
    scored = []
    for other in posts:
        if other["url"] == post["url"]:
            continue
        shared = mine & tokens(other)
        score = sum(1.0 / math.log(2 + len(word)) for word in shared)
        scored.append((score, other.get("date") or "", other["url"], other))
    scored.sort(key=lambda item: (item[0], item[1], item[2]), reverse=True)
    return [item[3] for item in scored[:MAX_LINKS]]


def render_block(post: dict, posts: list[dict]) -> str:
    rows = []
    for other in related_for(post, posts):
        title = html.escape(html.unescape(other.get("title") or other["slug"]), quote=False)
        rows.append(
            f'      <li><a href="{other["url"]}" '
            'style="color:#4f46e5;text-decoration:underline;">'
            f"{title}</a></li>"
        )
    return "\n".join(
        [
            START,
            '  <section aria-labelledby="related-posts-heading" '
            'style="max-width:56rem;margin:3rem auto 0;padding-top:2rem;'
            'border-top:1px solid #e2e8f0;text-align:left;">',
            '    <h2 id="related-posts-heading" '
            'style="font-size:1.5rem;font-weight:700;color:#0f172a;margin:0 0 1rem;">'
            "Related guides</h2>",
            '    <ul style="list-style:disc;padding-left:1.5rem;line-height:1.9;">',
            *rows,
            "    </ul>",
            '    <p style="margin:1rem 0 0;font-size:0.9rem;">Not sure your code works? '
            '<a href="/vcard-qr-checker.html" style="color:#4f46e5;text-decoration:underline;">'
            "Run the free vCard QR code checker</a>. "
            'Or compare every option on the '
            '<a href="/alternatives/" style="color:#4f46e5;text-decoration:underline;">'
            "vCard QR code alternatives hub</a>.</p>",
            "  </section>",
            END,
        ]
    )


def is_redirect(page: str) -> bool:
    return 'http-equiv="refresh"' in page or "http-equiv='refresh'" in page


def main() -> int:
    posts = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if not isinstance(posts, list) or not posts:
        print("blog_index.json is empty; nothing to do.", file=sys.stderr)
        return 1

    updated = skipped = 0
    for post in posts:
        page_path = BLOG / post["slug"] / "index.html"
        if not page_path.is_file():
            print(f"Missing page: {page_path.relative_to(ROOT)}", file=sys.stderr)
            skipped += 1
            continue
        page = page_path.read_text(encoding="utf-8")
        if is_redirect(page):
            skipped += 1
            continue

        block = render_block(post, posts)
        if START in page and END in page:
            before, rest = page.split(START, 1)
            _, after = rest.split(END, 1)
            new_page = before + block + after
        elif "</main>" in page:
            new_page = page.replace("</main>", block + "\n  </main>", 1)
        else:
            print(f"No </main> in {page_path.relative_to(ROOT)}", file=sys.stderr)
            skipped += 1
            continue

        if new_page != page:
            page_path.write_text(new_page, encoding="utf-8")
            updated += 1

    print(f"Related links written to {updated} pages; skipped {skipped}.")
    return 0 if updated or not skipped else 1


if __name__ == "__main__":
    sys.exit(main())
