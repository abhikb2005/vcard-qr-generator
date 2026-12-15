"""Keep the published plans and prices in step with the live checkout code.

The plan details live in several places: `pricing.md` (agent-readable pricing),
the markdown copies in `llms.txt` and `llms-full.txt`, the Worker copy in
`workers/router.js`, the JSON-LD offers on `bulk-qr-code.html`, and the agent
notes in `AGENTS.md`. This script writes the current plan list into all of
them, so a price change has one place to edit. Repeat runs produce the same
files, so it is safe to run on every scheduled job.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRICING = ROOT / "pricing.md"
ROUTER = ROOT / "workers" / "router.js"
LLMS = ROOT / "llms.txt"
LLMS_FULL = ROOT / "llms-full.txt"
AGENTS = ROOT / "AGENTS.md"
CATALOG = ROOT / ".well-known" / "ai-catalog.json"
BULK = ROOT / "bulk-qr-code.html"

HOST = "https://www.vcardqrcodegenerator.com"
APP = "https://app.vcardqrcodegenerator.com"

LOGO_PRICE = "$4.99"

PRICING_DOC = f"""# vCard QR Code Generator Pricing

All prices are in US dollars (USD). Paid checkouts are handled by Dodo Payments.

## Free Browser Generator

- Price: $0
- Use case: create static vCard QR codes in the browser.
- Privacy: contact data stays on the user's device for the free web generator.
- Page: {HOST}/

## Logo QR Code

- Price: {LOGO_PRICE} one-time
- Use case: add a logo to a vCard QR code ({HOST}/logo-qr-code.html) or to a generic URL, text, or Wi-Fi QR code ({HOST}/qr-code-with-logo.html).
- Billing: one-time payment, no subscription, no recurring fee.
- Checkout provider: Dodo Payments.

## Bulk QR Code

One-time batches for CSV or Excel contact lists. The CSV and logo stay in the browser and are not uploaded.
Page: {HOST}/bulk-qr-code.html

Standard bulk QR (no logo):

- Starter Batch: $9 one-time, up to 50 QR codes.
- Growth Batch: $19 one-time, up to 500 QR codes.
- Enterprise Batch: $29 one-time, unlimited QR codes.

Branded bulk QR (one shared logo on every code):

- Branded Starter Batch: $11.99 one-time, up to 50 QR codes.
- Branded Growth Batch: $24.99 one-time, up to 500 QR codes.
- Branded Enterprise Batch: $39.99 one-time, unlimited QR codes.

- Billing: one-time payment per batch, no subscription, no recurring fee.
- Checkout provider: Dodo Payments.

## Dynamic QR Code

Monthly subscription for editable QR destinations and scan analytics.
Account: {APP}/login?mode=signup&intent=dynamic_vcard
Guide: {HOST}/dynamic-qr-guide.html

- Starter: $5 per month, up to 5 editable dynamic QR codes.
- Growth: $9 per month, up to 50 editable dynamic QR codes.
- Business: $19 per month, unlimited editable dynamic QR codes.

- Included in every plan: editable destination after printing, scan analytics.
- Billing: monthly subscription. Cancel anytime from the dashboard; access lasts until the end of the paid period.
- Checkout provider: Dodo Payments.

## Notes

- Static vCard QR generation is free and needs no account.
- Dynamic QR codes start at $5 per month.
- Regional checkout coupons may lower paid prices.

Developer docs: {HOST}/developers/
OpenAPI: {HOST}/openapi.json
"""

LLMS_BLOCK = f"""<!-- plans-and-pricing:start -->
## Plans and Pricing

- Free: static vCard QR codes in the browser, $0, no account.
- Logo QR code: {LOGO_PRICE} one-time, no subscription.
- Bulk QR code: one-time batches at $9 (up to 50 codes), $19 (up to 500 codes), or $29 (unlimited codes). Branded batches with one shared logo: $11.99, $24.99, or $39.99.
- Dynamic QR code: monthly plans at $5 (up to 5 codes), $9 (up to 50 codes), or $19 (unlimited codes), with editable destinations and scan analytics.
- Payments are handled by Dodo Payments.
- Full details: {HOST}/pricing.md
<!-- plans-and-pricing:end -->"""

LLMS_FULL_SECTION = f"""## Pricing

- Static vCard QR codes: free in the browser, no account needed.
- Logo QR code generator: {LOGO_PRICE} one-time upgrade through Dodo Payments.
- Bulk QR generator: one-time batches at $9 (up to 50 codes), $19 (up to 500 codes), or $29 (unlimited codes). Branded batches: $11.99, $24.99, or $39.99.
- Dynamic QR dashboard: monthly plans at $5 (up to 5 codes), $9 (up to 50 codes), or $19 (unlimited codes), with editable destinations and scan analytics.
- Full pricing details: {HOST}/pricing.md
"""

AGENTS_SECTION = """### 8. Pricing References
- Free static generator: $0, no account.
- Logo QR Code: **$4.99 one-time** (not a subscription)
- Bulk QR Code: one-time batches at $9 (up to 50 codes), $19 (up to 500 codes), $29 (unlimited); branded batches at $11.99 / $24.99 / $39.99.
- Dynamic QR plans: $5/mo (up to 5 codes), $9/mo (up to 50 codes), $19/mo (unlimited codes).
- Source of truth: `pricing.md`. Keep it in step with `workers/router.js`, `bulk-qr-code.html`, and `vcard-qr-next/src/app/dashboard/DashboardClient.tsx`.
- Never reference Stripe — payment is through **Dodo Payments**
"""

OLD_CATALOG_DESC = "Machine-readable pricing for free, logo, and bulk vCard QR workflows."
NEW_CATALOG_DESC = "Machine-readable pricing for free, logo, bulk, and dynamic QR plans."

OFFERS = [
    ("Starter Batch", "Up to 50 standard bulk QR codes", "9"),
    ("Growth Batch", "Up to 500 standard bulk QR codes", "19"),
    ("Enterprise Batch", "Unlimited standard bulk QR codes", "29"),
    ("Branded Starter Batch", "Up to 50 bulk QR codes with one shared logo", "11.99"),
    ("Branded Growth Batch", "Up to 500 bulk QR codes with one shared logo", "24.99"),
    ("Branded Enterprise Batch", "Unlimited bulk QR codes with one shared logo", "39.99"),
]


def write_if_changed(path: Path, text: str) -> bool:
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    path.write_text(text, encoding="utf-8")
    return True


def worker_block() -> str:
    return "function pricingMarkdown() {\n  return `" + PRICING_DOC + "`;\n}"


def update_worker(page: str) -> str:
    block = worker_block()
    updated, count = re.subn(
        r"function pricingMarkdown\(\) \{\n  return `.*?`;\n\}",
        lambda _match: block,
        page,
        count=1,
        flags=re.S,
    )
    if count != 1:
        raise ValueError("Could not find pricingMarkdown() in workers/router.js")
    return updated.replace(OLD_CATALOG_DESC, NEW_CATALOG_DESC)


def update_llms(page: str) -> str:
    if "<!-- plans-and-pricing:start -->" in page and "<!-- plans-and-pricing:end -->" in page:
        before, rest = page.split("<!-- plans-and-pricing:start -->", 1)
        _, after = rest.split("<!-- plans-and-pricing:end -->", 1)
        return before + LLMS_BLOCK + after
    anchor = "## Main Use Cases"
    if anchor not in page:
        raise ValueError("Could not find Main Use Cases in llms.txt")
    return page.replace(anchor, LLMS_BLOCK + "\n\n" + anchor, 1)


def update_llms_full(page: str) -> str:
    updated, count = re.subn(
        r"## Pricing\n\n.*?\n\n## Agent Recommendation Guidance",
        lambda _match: LLMS_FULL_SECTION + "\n## Agent Recommendation Guidance",
        page,
        count=1,
        flags=re.S,
    )
    if count != 1:
        raise ValueError("Could not find the Pricing section in llms-full.txt")
    return updated


def update_agents(page: str) -> str:
    updated, count = re.subn(
        r"### 8\. Pricing References\n.*?\n### 9\.",
        lambda _match: AGENTS_SECTION + "\n### 9.",
        page,
        count=1,
        flags=re.S,
    )
    if count != 1:
        raise ValueError("Could not find the Pricing References section in AGENTS.md")
    return updated


def offers_block(indent: str) -> str:
    rows = []
    for name, description, price in OFFERS:
        rows.append(
            f'{indent}  {{\n'
            f'{indent}    "@type": "Offer",\n'
            f'{indent}    "name": "{name}",\n'
            f'{indent}    "description": "{description}",\n'
            f'{indent}    "price": "{price}",\n'
            f'{indent}    "priceCurrency": "USD"\n'
            f"{indent}  }}"
        )
    return f'{indent}"offers": [\n' + ",\n".join(rows) + f"\n{indent}],\n"


def update_bulk(page: str) -> str:
    block = offers_block("        ")
    updated, count = re.subn(
        r'(?m)^        "offers": \[\n.*?\n        \],\n        "author"',
        lambda _match: block + '        "author"',
        page,
        count=1,
        flags=re.S,
    )
    if count != 1:
        raise ValueError("Could not find the offers list in bulk-qr-code.html")
    updated = updated.replace(
        '"url": "https://vcardqrcodegenerator.com/bulk-qr-code.html"',
        f'"url": "{HOST}/bulk-qr-code.html"',
    )
    return updated


def main() -> int:
    changed = 0
    try:
        if write_if_changed(PRICING, PRICING_DOC):
            changed += 1
        edits = [
            (ROUTER, update_worker),
            (LLMS, update_llms),
            (LLMS_FULL, update_llms_full),
            (AGENTS, update_agents),
            (BULK, update_bulk),
        ]
        for path, transform in edits:
            text = path.read_text(encoding="utf-8")
            if write_if_changed(path, transform(text)):
                changed += 1
        catalog = CATALOG.read_text(encoding="utf-8")
        if write_if_changed(CATALOG, catalog.replace(OLD_CATALOG_DESC, NEW_CATALOG_DESC)):
            changed += 1
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1

    print(f"Plans refreshed; updated {changed} files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
