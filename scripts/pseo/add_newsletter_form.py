"""Add the newsletter signup form to the public content pages.

The form posts to the Cloudflare Worker endpoint /api/v1/newsletter, which
stores each email in the account's Workers KV store. Each page gets one
marker-wrapped block before </body>, so repeat runs replace the block instead
of adding a second copy. The signup copy offers the free 10-Point QR Code
Print Checklist as the reason to join.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
START = "<!-- newsletter-form:start -->"
END = "<!-- newsletter-form:end -->"
ENDPOINT = "https://vcardqrcodegenerator.com/api/v1/newsletter"
CHECKLIST_PATH = "qr-code-print-checklist.html"


def make_block(checklist_page: bool = False) -> str:
    if checklist_page:
        heading = "Want more QR tips like these?"
        text = "Join Scan & Grow: one simple QR tip a month for small businesses. No spam. Unsubscribe at any time."
        button = "Subscribe"
        link_line = ""
    else:
        heading = "Get free QR tips each month"
        text = "Join Scan & Grow: one simple QR tip a month for small businesses. Plus the free 10-Point QR Code Print Checklist when you join. No spam. Unsubscribe at any time."
        button = "Get the checklist"
        link_line = (
            '\n    <p style="margin:.25rem 0 0;font-size:.9rem;">'
            '<a href="/qr-code-print-checklist.html" style="color:#a5b4fc;font-weight:600;">'
            'See the free 10-Point QR Code Print Checklist &rarr;</a></p>'
        )
    return f"""{START}
<section id="newsletter-signup" aria-labelledby="newsletter-signup-heading" style="font-family:Inter,system-ui,-apple-system,'Segoe UI',sans-serif;background:#0f172a;color:#e2e8f0;padding:2.5rem 1.25rem;">
  <div style="max-width:44rem;margin:0 auto;text-align:center;">
    <h2 id="newsletter-signup-heading" style="font-size:1.5rem;font-weight:700;margin:0 0 .5rem;color:#ffffff;">{heading}</h2>
    <p style="margin:0 auto 1.25rem;max-width:36rem;color:#cbd5e1;line-height:1.6;">{text}</p>
    <form data-newsletter-form action="{ENDPOINT}" method="POST" novalidate style="display:flex;flex-wrap:wrap;gap:.75rem;justify-content:center;align-items:center;">
      <label for="newsletter-email" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;">Email address</label>
      <input id="newsletter-email" name="email" type="email" autocomplete="email" required placeholder="you@example.com" style="flex:1 1 16rem;min-width:0;max-width:22rem;padding:.8rem 1rem;border-radius:999px;border:1px solid #334155;background:#ffffff;color:#0f172a;font-size:1rem;">
      <input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none;">
      <input type="hidden" name="source" value="">
      <button type="submit" style="padding:.8rem 1.5rem;border-radius:999px;border:none;background:#6366f1;color:#ffffff;font-size:1rem;font-weight:700;cursor:pointer;">{button}</button>
    </form>
    <p data-newsletter-status role="status" aria-live="polite" style="min-height:1.5em;margin:.75rem 0 0;font-size:.95rem;color:#a5b4fc;"></p>{link_line}
    <p style="margin:.5rem 0 0;font-size:.8rem;color:#94a3b8;">We use your email only for QR tips and product updates. See our <a href="/privacy-policy.html" style="color:#a5b4fc;">Privacy Policy</a>.</p>
  </div>
</section>
<script src="/newsletter.js" defer></script>
{END}"""


def target_paths() -> list[Path]:
    paths = [
        ROOT / "index.html",
        ROOT / "blogs/index.html",
        ROOT / "alternatives/index.html",
        ROOT / "qr-code-print-checklist.html",
        ROOT / "vcard-qr-checker.html",
        ROOT / "bulk-qr-code.html",
        ROOT / "logo-qr-code.html",
        ROOT / "qr-code-with-logo.html",
        ROOT / "dynamic-qr-code-generator.html",
        ROOT / "dynamic-qr-guide.html",
        ROOT / "vcard-qr-code-guide.html",
    ]
    paths += sorted((ROOT / "blog").glob("*/index.html"))
    paths += sorted((ROOT / "p").glob("**/index.html"))
    paths += sorted((ROOT / "guides").glob("*/index.html"))
    return [path for path in paths if path.is_file()]


def apply(path: Path, block: str) -> bool:
    text = path.read_text(encoding="utf-8")
    if START in text and END in text:
        start = text.index(START)
        end = text.index(END, start) + len(END)
        new_text = text[:start] + block + text[end:]
    else:
        matches = list(re.finditer(r"</body\s*>", text, flags=re.IGNORECASE))
        if not matches:
            raise SystemExit(f"No </body> tag in {path}")
        match = matches[-1]
        new_text = text[: match.start()] + block + "\n" + text[match.start():]
    if new_text == text:
        return False
    path.write_text(new_text, encoding="utf-8")
    return True


def main() -> int:
    paths = target_paths()
    default_block = make_block()
    checklist_block = make_block(checklist_page=True)
    changed = 0
    for path in paths:
        block = checklist_block if path.name == CHECKLIST_PATH else default_block
        if apply(path, block):
            changed += 1
    print(f"Newsletter form on {len(paths)} pages, {changed} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
