"""Write a static, crawlable list of blog posts into the blog hub page.

`blogs/index.html` builds its cards in JavaScript from `blog_index.json`, so the
page has no static links to the posts without JavaScript. Search engines and
plain HTTP clients see an empty list. This script adds one plain list of links,
taken from the same manifest, between two marker comments, so the list stays in
step with the manifest each time the scheduled site job runs.
"""
from __future__ import annotations

import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "blogs" / "index.html"
MANIFEST = ROOT / "blog_index.json"

START = "<!-- blog-plain-list:start -->"
END = "<!-- blog-plain-list:end -->"

APEX_CANONICAL = '<link rel="canonical" href="https://vcardqrcodegenerator.com/blogs/">'
WWW_CANONICAL = '<link rel="canonical" href="https://www.vcardqrcodegenerator.com/blogs/">'
CONSENT_TAG = '<script src="/consent.js"></script>'
APEX_LINK_PREFIX = 'href="https://vcardqrcodegenerator.com/'
WWW_LINK_PREFIX = 'href="https://www.vcardqrcodegenerator.com/'


def post_links(posts: list[dict]) -> list[tuple[str, str]]:
    entries = []
    for post in posts:
        url = post.get("url") or f"/blog/{post.get('slug', '')}/"
        if url.startswith("https://vcardqrcodegenerator.com/"):
            url = url[len("https://vcardqrcodegenerator.com"):]
        title = post.get("title") or post.get("slug", "").replace("-", " ")
        entries.append((url, html.escape(html.unescape(title), quote=False)))
    return entries


def render_block(posts: list[dict]) -> str:
    lines = [
        START,
        '    <section aria-labelledby="plain-list-heading" class="mt-16">',
        '      <details class="rounded-2xl border border-slate-200 bg-white p-6">',
        '        <summary id="plain-list-heading" class="cursor-pointer text-lg font-semibold text-slate-900">All posts as a plain list</summary>',
        '        <p class="mt-2 text-sm text-slate-500">Every article as a simple text link, newest first. This list works without JavaScript.</p>',
        '        <ol class="mt-4 grid gap-2 text-sm md:grid-cols-2">',
    ]
    for url, title in post_links(posts):
        lines.append(
            f'          <li><a class="text-indigo-600 hover:text-indigo-500" href="{url}">{title}</a></li>'
        )
    lines += [
        "        </ol>",
        "      </details>",
        "    </section>",
        END,
    ]
    return "\n".join(lines)


def main() -> int:
    page = PAGE.read_text(encoding="utf-8")
    posts = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if not isinstance(posts, list) or not posts:
        print("blog_index.json is empty; nothing to do.", file=sys.stderr)
        return 1

    posts = sorted(posts, key=lambda p: (p.get("date") or ""), reverse=True)
    block = render_block(posts)

    if START in page and END in page:
        before, rest = page.split(START, 1)
        _, after = rest.split(END, 1)
        updated = before + block + after
    else:
        anchor = '    <div id="all-posts" class="grid gap-4 md:grid-cols-2"></div>\n    </section>\n'
        if anchor not in page:
            print("Could not find the all-posts section in blogs/index.html.", file=sys.stderr)
            return 1
        updated = page.replace(anchor, anchor + "\n" + block + "\n", 1)

    if APEX_CANONICAL in updated:
        updated = updated.replace(APEX_CANONICAL, WWW_CANONICAL)

    # The hub must load the consent script once and point links at the www host.
    first = updated.find(CONSENT_TAG)
    if first != -1:
        rest = updated[first + len(CONSENT_TAG):].replace(CONSENT_TAG, "")
        updated = updated[: first + len(CONSENT_TAG)] + rest
    updated = updated.replace(APEX_LINK_PREFIX, WWW_LINK_PREFIX)

    if updated == page:
        print(f"Blog hub already lists {len(posts)} posts.")
        return 0

    PAGE.write_text(updated, encoding="utf-8")
    print(f"Blog hub now lists {len(posts)} posts.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
