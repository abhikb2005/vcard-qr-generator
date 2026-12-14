"""Build the /alternatives/ hub from the alternative blog posts.

Every competitor has a comparison post at /blog/<tool>-alternative/, but the
posts are only reachable from the blog list. This script writes one hub page
that groups all of them, so a reader can compare the options in one place and
crawlers get a single strong page for the "vCard QR code alternative" topic.

The page is rebuilt on every scheduled site job, so a new comparison post shows
up in the hub without a manual edit.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "blog_index.json"
OUT = ROOT / "alternatives" / "index.html"
SITE = "https://www.vcardqrcodegenerator.com"

BRAND_RE = re.compile(r"^Best\s+(.+?)\s+Alternative\b", re.IGNORECASE)

# Fixed groups keep the order stable between runs. Slugs not listed here fall
# into the last group, so a new comparison post never disappears from the hub.
GROUPS = [
    (
        "Digital business card apps",
        "Apps that give you a profile page and a contact card. They usually charge a monthly fee.",
        {
            "contact-et", "popl", "qrvcards", "v1ce", "vcard-garden", "yohn-io",
        },
    ),
    (
        "QR code platforms with dynamic codes",
        "Tools with editable links, scan analytics, and team plans. Most need a paid plan for dynamic codes.",
        {
            "autonix", "bitly-qr", "compzets", "flowcode", "kaywa", "me-qr",
            "metriqr", "midiacode", "mini-qr", "qr-code-io", "qr-dive",
            "qr-factory", "qr-io", "qr-planet", "qr-studio-pro", "qr-tiger",
            "qrcodechimp", "qrfy", "qroq", "safercodes", "scanova",
            "scantrust", "trueqrcode", "uniqode", "unitag", "viralqr",
        },
    ),
    (
        "Free QR code generators",
        "Free tools for a quick code. Check the limits: many add a watermark, expire, or charge for vCard codes.",
        {
            "free-qr-code-generator", "free-qr-code-generator-com", "freeqrcode-fr",
            "online-qr-code-image-generator", "qr-code-ai", "qr-code-dynamic",
            "qr-code-generator", "qrcode-monkey", "qrcodefree",
        },
    ),
    (
        "More QR code tools",
        "Other generators that people compare with a free vCard QR code.",
        set(),
    ),
]

STYLE = """
    :root { color-scheme: light; }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: Inter, system-ui, -apple-system, 'Segoe UI', sans-serif;
      background: #f8fafc;
      color: #0f172a;
      line-height: 1.6;
    }
    a { color: #4f46e5; }
    header { background: #4f46e5; color: #fff; padding: 2.5rem 1.25rem; }
    .wrap { max-width: 60rem; margin: 0 auto; }
    header a { color: #e0e7ff; text-decoration: none; font-weight: 600; font-size: 0.9rem; }
    header h1 { margin: 0.75rem 0 0.5rem; font-size: clamp(1.7rem, 4vw, 2.4rem); line-height: 1.2; }
    header p { margin: 0; color: #e0e7ff; max-width: 44rem; }
    main { padding: 2.5rem 1.25rem 3rem; }
    .lede { max-width: 44rem; }
    h2 { font-size: 1.35rem; margin: 0 0 0.25rem; }
    .section-hint { color: #475569; font-size: 0.95rem; margin: 0 0 1.25rem; }
    section.group { margin-bottom: 2.5rem; }
    ul.cards {
      list-style: none;
      margin: 0;
      padding: 0;
      display: grid;
      gap: 1rem;
      grid-template-columns: repeat(auto-fill, minmax(17rem, 1fr));
    }
    li.card {
      background: #fff;
      border: 1px solid #e2e8f0;
      border-radius: 0.9rem;
      padding: 1.1rem 1.2rem;
      display: flex;
      flex-direction: column;
    }
    li.card h3 { margin: 0 0 0.35rem; font-size: 1.05rem; }
    li.card p { margin: 0 0 0.75rem; color: #475569; font-size: 0.92rem; flex: 1; }
    li.card a { font-weight: 600; font-size: 0.92rem; text-decoration: none; }
    li.card a:hover { text-decoration: underline; }
    .steps {
      display: grid;
      gap: 1rem;
      grid-template-columns: repeat(auto-fit, minmax(16rem, 1fr));
      margin: 0 0 2.5rem;
    }
    .step { background: #eef2ff; border: 1px solid #e0e7ff; border-radius: 0.9rem; padding: 1rem 1.15rem; }
    .step h3 { margin: 0 0 0.35rem; font-size: 1rem; }
    .step p { margin: 0; font-size: 0.92rem; color: #3730a3; }
    .cta {
      background: #fff;
      border: 1px solid #e2e8f0;
      border-radius: 1rem;
      padding: 1.5rem;
      margin-top: 1rem;
    }
    .cta h2 { margin-bottom: 0.35rem; }
    .cta p { margin: 0 0 1rem; color: #475569; }
    .button {
      display: inline-block;
      background: #4f46e5;
      color: #fff;
      border-radius: 0.6rem;
      padding: 0.7rem 1.2rem;
      font-weight: 700;
      text-decoration: none;
    }
    .button:hover { background: #4338ca; }
    .small { color: #475569; font-size: 0.9rem; }
    footer { border-top: 1px solid #e2e8f0; padding: 1.5rem 1.25rem 2.5rem; }
    footer nav { display: flex; flex-wrap: wrap; gap: 1rem; font-size: 0.9rem; }
"""


def clean(text: str) -> str:
    return html.escape(html.unescape(text or ""), quote=True)


def brand_for(post: dict) -> str:
    match = BRAND_RE.match(post.get("title") or "")
    if match:
        return match.group(1).strip()
    return (post.get("slug") or "").replace("-", " ").title()


def url_for(post: dict) -> str:
    url = post.get("url") or f"/blog/{post.get('slug', '')}/"
    if url.startswith("https://vcardqrcodegenerator.com/"):
        url = url[len("https://vcardqrcodegenerator.com"):]
    elif url.startswith("https://www.vcardqrcodegenerator.com/"):
        url = url[len("https://www.vcardqrcodegenerator.com"):]
    if not url.startswith("/"):
        url = "/" + url
    return url


def alternatives(posts: list[dict]) -> list[dict]:
    rows = []
    for post in posts:
        url = url_for(post)
        if "alternative" not in url:
            continue
        slug = post.get("slug", "")
        rows.append(
            {
                "slug": slug,
                "key": slug[: -len("-alternative")] if slug.endswith("-alternative") else slug,
                "brand": brand_for(post),
                "description": post.get("description", ""),
                "url": url,
            }
        )
    return rows


def render_card(row: dict) -> str:
    description = row["description"] or "See how this tool compares with a free vCard QR code."
    return (
        "        <li class=\"card\">\n"
        f"          <h3>{clean(row['brand'])}</h3>\n"
        f"          <p>{clean(description)}</p>\n"
        f"          <a href=\"{clean(row['url'])}\">Read the comparison &rarr;</a>\n"
        "        </li>"
    )


def render_groups(rows: list[dict]) -> str:
    remaining = {row["key"] for row in rows}
    blocks = []
    for heading, hint, slugs in GROUPS:
        if slugs:
            picked = [row for row in rows if row["key"] in slugs]
        else:
            picked = [row for row in rows if row["key"] in remaining]
        if not picked:
            continue
        remaining -= {row["key"] for row in picked}
        picked.sort(key=lambda row: row["brand"].lower())
        cards = "\n".join(render_card(row) for row in picked)
        anchor = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
        blocks.append(
            f"    <section class=\"group\" aria-labelledby=\"{anchor}\">\n"
            f"      <h2 id=\"{anchor}\">{clean(heading)} ({len(picked)})</h2>\n"
            f"      <p class=\"section-hint\">{clean(hint)}</p>\n"
            "      <ul class=\"cards\">\n"
            f"{cards}\n"
            "      </ul>\n"
            "    </section>"
        )
    return "\n\n".join(blocks)


def render_item_list(rows: list[dict]) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "vCard QR code alternatives",
        "numberOfItems": len(rows),
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": index,
                "name": row["brand"],
                "url": f"{SITE}{row['url']}",
            }
            for index, row in enumerate(sorted(rows, key=lambda row: row["brand"].lower()), start=1)
        ],
    }
    return json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")


def render_page(rows: list[dict]) -> str:
    count = len(rows)
    title = f"vCard QR Code Alternatives: {count} Tools Compared (2026)"
    description = (
        f"Compare {count} vCard QR code alternatives: digital business card apps, dynamic QR platforms, "
        "and free generators. See which tool fits your contact code."
    )
    return f"""<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{clean(title)}</title>
  <meta name="description" content="{clean(description)}">
  <link rel="canonical" href="{SITE}/alternatives/">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{clean(title)}">
  <meta property="og:description" content="{clean(description)}">
  <meta property="og:url" content="{SITE}/alternatives/">
  <!-- Cookie Consent (must load before any tracking) -->
  <script src="/consent.js"></script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-E90B41BNEH"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag() {{ dataLayer.push(arguments); }}
    gtag('js', new Date());
    gtag('config', 'G-E90B41BNEH');
  </script>
  <style>{STYLE}  </style>
  <script type="application/ld+json">
{render_item_list(rows)}
  </script>
</head>

<body>
  <header>
    <div class="wrap">
      <a href="/">&larr; Free vCard QR code generator</a>
      <h1>vCard QR code alternatives</h1>
      <p>{count} tools compared: digital business card apps, dynamic QR platforms, and free generators.
        Find the one that fits how you share your contact details.</p>
    </div>
  </header>

  <main class="wrap">
    <p class="lede">A vCard QR code stores your name, phone number, email address, and links in the code
      itself. Some tools charge a monthly fee for that code, and some make you depend on their link. The
      list below groups the options so you can pick the right trade-off. Each link goes to a full
      comparison on this site.</p>

    <div class="steps">
      <div class="step">
        <h3>Free static code</h3>
        <p>No account and no expiry. The contact data is inside the printed code, so it works offline.
          Best for business cards and events.</p>
      </div>
      <div class="step">
        <h3>Dynamic code</h3>
        <p>You can edit the destination after printing, but the code needs an online redirect and
          usually a paid plan.</p>
      </div>
      <div class="step">
        <h3>Digital business card app</h3>
        <p>A hosted profile plus an app. Useful for teams and lead capture, but costs more than a
          single static code.</p>
      </div>
    </div>

{render_groups(rows)}

    <section class="cta" aria-labelledby="cta-heading">
      <h2 id="cta-heading">Want a free code without an account?</h2>
      <p>The generator makes a static vCard QR code in your browser. No signup, no watermark, and the
        code does not expire. Check it before you print with the free checker.</p>
      <a class="button" href="/">Create a free vCard QR code</a>
      <p class="small" style="margin-top:1rem;">Already have a code? <a href="/vcard-qr-checker.html">Read it and check the vCard</a>.</p>
    </section>
  </main>

  <footer>
    <div class="wrap">
      <nav>
        <a href="/">Generator</a>
        <a href="/blogs/">Blog</a>
        <a href="/p/">Profession and city pages</a>
        <a href="/vcard-qr-checker.html">QR code checker</a>
        <a href="/privacy-policy.html">Privacy</a>
        <a href="/contact.html">Contact</a>
      </nav>
    </div>
  </footer>
</body>

</html>
"""


def main() -> int:
    posts = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if not isinstance(posts, list) or not posts:
        print("blog_index.json is empty; nothing to do.", file=sys.stderr)
        return 1

    rows = alternatives(posts)
    if not rows:
        print("No alternative posts found; the hub was not written.", file=sys.stderr)
        return 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(render_page(rows), encoding="utf-8")
    print(f"Alternatives hub written with {len(rows)} tools.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
