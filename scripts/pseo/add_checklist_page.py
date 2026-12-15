"""Build the free 10-Point QR Code Print Checklist page and inline signup promos.

Creates qr-code-print-checklist.html and inserts one marker-wrapped signup
promo block (with the checklist offer and its own email form) into the home
page and the vCard QR checker page. Safe to run many times.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "qr-code-print-checklist.html"
START = "<!-- checklist-promo:start -->"
END = "<!-- checklist-promo:end -->"
ENDPOINT = "https://vcardqrcodegenerator.com/api/v1/newsletter"

CHECKS = [
    ("Choose the right code type",
     "A static code keeps the data in the pattern and never expires. A dynamic code needs a service that runs it, and you can change its link later. Pick one you can support for the life of the print."),
    ("Send people to a fast page made for phones",
     "Use one page with one clear action. No login, no slow download, no long form. If the page takes more than 3 seconds to open, some people will leave."),
    ("Test the link on a phone before you print",
     "Open the link on mobile data, not only on your office Wi-Fi. Check that it opens the correct page and that the page looks right on a small screen."),
    ("Make the code big enough",
     "Start at 2 cm (0.8 inch) wide for business cards and flyers. For a poster, a good rule is a code width of about 1/10 of the scanning distance. A code to scan from 1 metre (3 feet) away should be about 10 cm (4 inches) wide."),
    ("Use dark code on a light background",
     "Black or dark ink on white or a very light colour works best. Do not put the code on a photo, a busy pattern, or a low-contrast background."),
    ("Leave white space around the code",
     "Keep an empty margin around the code. As a guide, leave at least the width of 4 small squares of the code. No text, border, or image should touch the code."),
    ("Keep a logo small, or leave it out",
     "A logo in the middle covers data. Most phones still read a code with a small logo if the rest is clean, but test it first. When in doubt, print it without the logo."),
    ("Add words that give a reason to scan",
     "Write the action next to the code: \"Scan to book a table\" or \"Scan to save my number\". \"Scan here\" alone is not a reason."),
    ("Test with three phones in real light",
     "Use one older phone, one iPhone, and one Android. Test where the code will really be: under shop light, in daylight, or behind a window. Check the scan from the normal distance."),
    ("Print one proof at full size before the full run",
     "Print one copy on the real paper at the real size. Scan it. Fix any problem, then print the rest. Check the final print, not just the screen."),
]

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>10-Point QR Code Print Checklist (Free)</title>
  <meta name="description"
    content="A free 10-point checklist to check your QR code before you print. Test the link, size, contrast, white space, logo, and the words that get scans.">
  <link rel="canonical" href="https://www.vcardqrcodegenerator.com/qr-code-print-checklist.html">
  <!-- Cookie Consent (must load before any tracking) -->
  <script src="/consent.js"></script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-E90B41BNEH"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag() { dataLayer.push(arguments); }
    gtag('js', new Date());
    gtag('config', 'G-E90B41BNEH');
  </script>
  <style>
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
    header {
      background: #4f46e5;
      color: #fff;
      padding: 2.5rem 1.25rem;
    }
    .wrap { max-width: 56rem; margin: 0 auto; }
    header a { color: #e0e7ff; text-decoration: none; font-weight: 600; font-size: 0.9rem; }
    header h1 { margin: 0.75rem 0 0.5rem; font-size: clamp(1.7rem, 4vw, 2.4rem); line-height: 1.2; }
    header p { margin: 0; color: #e0e7ff; max-width: 42rem; }
    main { padding: 2rem 1.25rem 2.5rem; }
    .intro {
      background: #eef2ff;
      border: 1px solid #c7d2fe;
      border-radius: 1rem;
      padding: 1.25rem 1.5rem;
      margin: 0 0 1.5rem;
      color: #1e1b4b;
    }
    .intro p { margin: 0 0 0.5rem; }
    .intro p:last-child { margin-bottom: 0; }
    ol.checks { list-style: none; margin: 0; padding: 0; counter-reset: check; }
    ol.checks li {
      background: #fff;
      border: 1px solid #e2e8f0;
      border-radius: 1rem;
      padding: 1.25rem 1.5rem 1.25rem 4.25rem;
      margin-bottom: 0.9rem;
      position: relative;
    }
    ol.checks li::before {
      counter-increment: check;
      content: counter(check);
      position: absolute;
      left: 1.25rem;
      top: 1.2rem;
      width: 2.1rem;
      height: 2.1rem;
      border-radius: 999px;
      background: #4f46e5;
      color: #fff;
      font-weight: 700;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    ol.checks h2 { font-size: 1.1rem; margin: 0 0 0.3rem; }
    ol.checks p { margin: 0; color: #334155; font-size: 0.97rem; }
    .next {
      background: #fff;
      border: 1px solid #e2e8f0;
      border-radius: 1rem;
      padding: 1.5rem;
      margin-top: 1.5rem;
    }
    .next h2 { font-size: 1.3rem; margin: 0 0 0.4rem; }
    .next p { margin: 0 0 0.9rem; color: #334155; }
    .btn {
      display: inline-block;
      padding: 0.75rem 1.4rem;
      border-radius: 999px;
      background: #4f46e5;
      color: #fff;
      font-weight: 700;
      text-decoration: none;
      margin: 0 0.4rem 0.5rem 0;
    }
    .btn.alt { background: #fff; color: #4f46e5; border: 2px solid #4f46e5; }
    footer { border-top: 1px solid #e2e8f0; padding: 1.5rem 1.25rem 2.5rem; }
    footer nav { display: flex; flex-wrap: wrap; gap: 1rem; font-size: 0.9rem; }
  </style>
</head>

<body>
  <header>
    <div class="wrap">
      <a href="/">&larr; Free vCard QR code generator</a>
      <h1>The 10-Point QR Code Print Checklist</h1>
      <p>Before you print 100 cards or a shop window sign, check these 10 points. It takes two minutes and can save a whole print run.</p>
    </div>
  </header>

  <main class="wrap">
    <div class="intro">
      <p><strong>How to use this checklist:</strong> go through the 10 points in order. Each one is a quick check. Fix any fail before you print.</p>
      <p>This page is free to keep, save, or share with your printer.</p>
    </div>

    <ol class="checks">
{CHECK_ITEMS}
    </ol>

    <div class="next">
      <h2>Test your code now</h2>
      <p>Use our free checker to read the code from a photo, check the contact details inside it, and test the print size.</p>
      <a class="btn" href="/vcard-qr-checker.html">Open the free QR checker</a>
      <a class="btn alt" href="/">Make a free vCard QR code</a>
    </div>
  </main>

  <footer>
    <nav class="wrap" aria-label="Footer">
      <a href="/">vCard QR code generator</a>
      <a href="/vcard-qr-checker.html">QR code checker</a>
      <a href="/blogs/">Blog</a>
      <a href="/privacy-policy.html">Privacy Policy</a>
    </nav>
  </footer>
</body>

</html>
"""

PROMO_BLOCK = f"""{START}
<section id="qr-checklist-promo" aria-labelledby="qr-checklist-promo-heading" style="font-family:Inter,system-ui,-apple-system,'Segoe UI',sans-serif;background:#eef2ff;border-top:1px solid #c7d2fe;border-bottom:1px solid #c7d2fe;color:#1e1b4b;padding:2.5rem 1.25rem;">
  <div style="max-width:44rem;margin:0 auto;text-align:center;">
    <p style="margin:0 0 .4rem;font-size:.8rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#4f46e5;">Free print checklist</p>
    <h2 id="qr-checklist-promo-heading" style="font-size:1.5rem;font-weight:700;margin:0 0 .5rem;color:#1e1b4b;">10 checks before you print your QR code</h2>
    <p style="margin:0 auto 1rem;max-width:36rem;color:#3730a3;line-height:1.6;">Do not waste a print run on a code that fails to scan. Get the free 10-Point QR Code Print Checklist, plus one simple QR tip each month for small businesses. No spam. Unsubscribe at any time.</p>
    <p style="margin:0 0 1.25rem;"><a href="/qr-code-print-checklist.html" style="color:#4f46e5;font-weight:700;">Open the checklist page &rarr;</a></p>
    <form data-newsletter-form action="{ENDPOINT}" method="POST" novalidate style="display:flex;flex-wrap:wrap;gap:.75rem;justify-content:center;align-items:center;">
      <input aria-label="Email address" name="email" type="email" autocomplete="email" required placeholder="you@example.com" style="flex:1 1 16rem;min-width:0;max-width:22rem;padding:.8rem 1rem;border-radius:999px;border:1px solid #a5b4fc;background:#ffffff;color:#0f172a;font-size:1rem;">
      <input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none;">
      <input type="hidden" name="source" value="">
      <button type="submit" style="padding:.8rem 1.5rem;border-radius:999px;border:none;background:#4f46e5;color:#ffffff;font-size:1rem;font-weight:700;cursor:pointer;">Get the checklist</button>
    </form>
    <p data-newsletter-status role="status" aria-live="polite" style="min-height:1.5em;margin:.75rem 0 0;font-size:.95rem;color:#3730a3;"></p>
    <p style="margin:.5rem 0 0;font-size:.8rem;color:#4338ca;">We use your email only for QR tips and product updates. See our <a href="/privacy-policy.html" style="color:#4f46e5;">Privacy Policy</a>.</p>
  </div>
</section>
{END}"""

PROMO_TARGETS = [
    (ROOT / "index.html", "  <!-- FAQ Section (New) -->"),
    (ROOT / "vcard-qr-checker.html", '    <section class="card" aria-labelledby="next-heading">'),
]


def build_page() -> str:
    items = []
    for heading, body in CHECKS:
        items.append(f"      <li>\n        <h2>{heading}</h2>\n        <p>{body}</p>\n      </li>")
    return PAGE_TEMPLATE.replace("{CHECK_ITEMS}", "\n".join(items))


def apply_promo(path: Path, anchor: str) -> bool:
    text = path.read_text(encoding="utf-8")
    if START in text and END in text:
        start = text.index(START)
        end = text.index(END, start) + len(END)
        new_text = text[:start] + PROMO_BLOCK + text[end:]
    else:
        if anchor not in text:
            raise SystemExit(f"Anchor not found in {path}: {anchor!r}")
        if text.count(anchor) != 1:
            raise SystemExit(f"Anchor is not unique in {path}: {anchor!r}")
        new_text = text.replace(anchor, PROMO_BLOCK + "\n\n" + anchor, 1)
    if new_text == text:
        return False
    path.write_text(new_text, encoding="utf-8")
    return True


def main() -> int:
    page_html = build_page()
    if not PAGE.exists() or PAGE.read_text(encoding="utf-8") != page_html:
        PAGE.write_text(page_html, encoding="utf-8")
        print("Checklist page written")
    changed = 0
    for path, anchor in PROMO_TARGETS:
        if apply_promo(path, anchor):
            changed += 1
    print(f"Checklist promo on {len(PROMO_TARGETS)} pages, {changed} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
