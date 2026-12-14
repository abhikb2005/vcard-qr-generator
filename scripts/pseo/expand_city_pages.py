"""Expand the /p/ city landing pages with unique sections, FAQs and internal links.

Run from the repo root:  python3 scripts/pseo/expand_city_pages.py
The script is idempotent: it replaces its own marked blocks on every run.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from city_page_data import CITIES
from city_page_professions import JOB_TITLE, LEADS, PROS

ROOT = Path(__file__).resolve().parents[2]
P_DIR = ROOT / "p"

SITE = "https://www.vcardqrcodegenerator.com"
MARK_START = "<!--city-expand:start-->"
MARK_END = "<!--city-expand:end-->"
FAQ_START = "<!--city-expand-faq:start-->"
FAQ_END = "<!--city-expand-faq:end-->"

FAQ_ANCHOR = "<div class=\"py-20 bg-gray-50\"><div class=\"max-w-3xl mx-auto px-4 sm:px-6 lg:px-8\"><h2 class=\"text-3xl font-bold text-gray-900 text-center mb-12\">Frequently Asked Questions</h2><div class=\"space-y-6\">"
CARD_ANCHOR = "from an Excel file.</p></div>"


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def split_slug(slug: str):
    for city_key in sorted(CITIES, key=len, reverse=True):
        if slug.endswith("-" + city_key):
            return slug[: -len(city_key) - 1], city_key
    raise ValueError(f"unknown slug: {slug}")


def siblings(slug: str, profession: str, city_key: str):
    all_slugs = sorted(p.name for p in P_DIR.iterdir() if p.is_dir() and (p / "index.html").exists())
    same_city, same_job = [], []
    for other in all_slugs:
        if other == slug:
            continue
        try:
            j, c = split_slug(other)
        except ValueError:
            continue
        if c == city_key:
            same_city.append((other, j, c))
        elif j == profession:
            same_job.append((other, j, c))
    return same_city[:2], same_job[:2]


def related_links(slug, profession, city_key):
    same_city, same_job = siblings(slug, profession, city_key)
    links = []
    for other, j, c in same_city + same_job:
        label = f"{PROS[j]['plural'].capitalize()} in {CITIES[c]['name']}"
        links.append((f"/p/{other}/", label))
    seen, out = set(), []
    for href, label in links:
        if href not in seen:
            seen.add(href)
            out.append((href, label))
    out.append(("/p/", "All city and profession pages"))
    out.append(("/vcard-qr-checker.html", "Free vCard QR code checker"))
    return out[:6]


def pick(items, slug, count):
    offset = sum(ord(ch) for ch in slug) % len(items)
    return [items[(offset + i) % len(items)] for i in range(count)]


def build_section(slug, profession, city_key, city, pro):
    lead = LEADS[slug]
    scenarios = pick(pro["scenarios"], slug, 3)
    areas = pick(city["areas"], slug, 3)
    steps = [
        f"Open the free generator and type your name, business name, phone, email and website.",
        f"Add a job title such as {esc(pro['job'])} so people in {esc(city['name'])} know what you do.",
        "Press Generate, then download the PNG image at the largest size you can use.",
        "Scan the code with one iPhone and one Android phone to confirm the details are correct.",
        f"Print it on {esc(pro['items'][0])} and {esc(pro['items'][1])}, then scan the printed copy once more.",
    ]
    steps_html = "\n".join(
        f'        <li class="flex gap-4"><span class="flex-shrink-0 w-8 h-8 rounded-full bg-indigo-100 text-indigo-700 font-bold flex items-center justify-center">{i}</span><span class="text-gray-600 pt-1">{step}</span></li>'
        for i, step in enumerate(steps, start=1)
    )
    cards_html = "\n".join(
        f'''          <div class="bg-white p-6 rounded-2xl border border-gray-200 shadow-sm">
            <h3 class="text-lg font-bold text-gray-900">{esc(title)}</h3>
            <p class="mt-2 text-gray-600">{esc(body)}</p>
          </div>'''
        for title, body in scenarios
    )
    areas_html = "\n".join(
        f'        <li><strong>{esc(area)}</strong> — {esc(note)}.</li>' for area, note in areas
    )
    links_html = "\n".join(
        f'          <a class="text-indigo-600 hover:underline" href="{href}">{esc(label)}</a>' for href, label in related_links(slug, profession, city_key)
    )

    return f'''{MARK_START}
<div class="py-16 bg-white border-t border-gray-100">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
    <h2 class="text-3xl font-bold text-gray-900">Why {esc(pro['plural'])} in {esc(city['name'])} use a vCard QR code</h2>
    <p class="mt-4 text-gray-600">{esc(lead)}</p>
    <p class="mt-4 text-gray-600">{esc(city['note'])}</p>
  </div>
</div>

<div class="py-16 bg-gray-50">
  <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
    <h2 class="text-3xl font-bold text-gray-900">Three ways {esc(pro['plural'])} in {esc(city['name'])} use the code</h2>
    <div class="grid md:grid-cols-3 gap-6 mt-10">
{cards_html}
    </div>
  </div>
</div>

<div class="py-16 bg-white border-t border-gray-100">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
    <h2 class="text-3xl font-bold text-gray-900">Where it helps around {esc(city['name'])}</h2>
    <ul class="mt-6 space-y-4 text-gray-600 list-disc pl-6">
{areas_html}
    </ul>
    <h2 class="text-3xl font-bold text-gray-900 mt-16">From contact details to a working code</h2>
    <ol class="mt-6 space-y-4">
{steps_html}
    </ol>
    <p class="mt-8 text-gray-600">Static codes carry the details you enter, so a printed card cannot update itself. If your number or address may change, read our guide on <a class="text-indigo-600 hover:underline" href="/dynamic-qr-code-generator.html">dynamic QR codes</a>, or check every printed copy with our <a class="text-indigo-600 hover:underline" href="/vcard-qr-checker.html">free QR code reader and checker</a>.</p>
  </div>
</div>

<div class="py-16 bg-gray-50">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
    <h2 class="text-3xl font-bold text-gray-900">Related pages for {esc(pro['plural'])}</h2>
    <div class="mt-6 grid sm:grid-cols-2 gap-3 text-sm">
{links_html}
    </div>
  </div>
</div>
{MARK_END}
'''


def build_faq_cards(profession, city_key, city, pro):
    city_q = f"Where do {pro['plural']} in {city['name']} use this most?"
    a1, n1 = city["areas"][0]
    a2, n2 = city["areas"][1]
    city_a = f"Common uses are {n1}, and {n2}. Print the code on the card or sheet you already hand out, then test the scan on both phone types."
    faqs = [
        (q, a.replace(city["name"], city["name"])) for q, a in pro["faq"]
    ] + [(city_q, city_a)]
    cards = "\n".join(
        f'<div class="bg-white p-6 rounded-xl shadow-sm"><h3 class="font-bold text-lg mb-2">{esc(q)}</h3><p class="text-gray-600">{esc(a)}</p></div>'
        for q, a in faqs
    )
    return f"{FAQ_START}{cards}{FAQ_END}", faqs


def update_head(html, slug, profession, city_key, city, pro):
    desc = (
        f"Free vCard QR code for {pro['plural']} in {city['name']}: how to create, test and print a card that saves your contact details in one scan, "
        f"where local {pro['plural']} use it, common mistakes and print tips. No sign-up."
    )
    if len(desc) > 320:
        desc = desc[:317].rstrip() + "..."
    html = re.sub(r'<meta name="description" content="[^"]*"/>', f'<meta name="description" content="{esc(desc)}"/>', html, count=1)
    html = re.sub(r'<meta property="og:description" content="[^"]*" />', f'<meta property="og:description" content="{esc(desc)}" />', html, count=1)
    return html


def merge_schema(html, faqs):
    match = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    if not match:
        raise ValueError("no JSON-LD block")
    obj = json.loads(match.group(1))
    new_names = {q for q, _ in faqs}
    kept = [q for q in obj.get("mainEntity", []) if q.get("name") not in new_names]
    for q, a in faqs:
        kept.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    obj["mainEntity"] = kept
    payload = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return html[: match.start(1)] + payload + html[match.end(1):]


def expand_page(path: Path):
    slug = path.parent.name
    profession, city_key = split_slug(slug)
    if profession not in PROS:
        raise ValueError(f"no profession data for {slug}")
    pro, city = PROS[profession], CITIES[city_key]
    html = path.read_text(encoding="utf-8")

    # Drop earlier inserted blocks so the script can run again safely.
    html = re.sub(re.escape(MARK_START) + r".*?" + re.escape(MARK_END) + r"\n?", "", html, flags=re.S)
    html = re.sub(re.escape(FAQ_START) + r".*?" + re.escape(FAQ_END), "", html, flags=re.S)
    html = update_head(html, slug, profession, city_key, city, pro)

    section = build_section(slug, profession, city_key, city, pro)
    if FAQ_ANCHOR not in html:
        raise ValueError(f"FAQ anchor missing in {slug}")
    html = html.replace(FAQ_ANCHOR, section + FAQ_ANCHOR, 1)

    faq_html, faqs = build_faq_cards(profession, city_key, city, pro)
    if CARD_ANCHOR not in html:
        raise ValueError(f"FAQ card anchor missing in {slug}")
    html = html.replace(CARD_ANCHOR, CARD_ANCHOR + faq_html, 1)

    html = merge_schema(html, faqs)
    path.write_text(html, encoding="utf-8")


HOME_ANCHOR = '<a href="/p/" class="text-indigo-400 hover:text-white transition font-medium">View All Professions →</a>'


def ensure_home_links(slugs):
    """Add a footer link on the home page for every city page that lacks one."""
    home = ROOT / "index.html"
    html = home.read_text(encoding="utf-8")
    if HOME_ANCHOR not in html:
        raise ValueError("home page footer anchor not found")
    missing = [s for s in slugs if f'href="/p/{s}/"' not in html]
    if not missing:
        print("home footer already links every city page")
        return
    start = html.find("Popular Professional Tools")
    block_end = html.find(HOME_ANCHOR, start)
    block = html[start:block_end]
    added = "".join(
        f'          <a href="/p/{slug}/" class="text-gray-500 hover:text-white transition">{_home_label(slug)}</a>\n'
        for slug in missing
    )
    html = html[:block_end] + added + html[block_end:]
    home.write_text(html, encoding="utf-8")
    print("home footer linked:", ", ".join(missing))


def _home_label(slug):
    profession, city_key = split_slug(slug)
    return f"{PROS[profession]['plural'].capitalize()} {CITIES[city_key]['short']}"


def main():
    pages = sorted(p for p in P_DIR.glob("*/index.html") if p.parent.name not in {"industries"})
    expanded = []
    for path in pages:
        if split_slug(path.parent.name)[0] not in PROS:
            continue
        expand_page(path)
        expanded.append(path.parent.name)
        print("expanded", path.parent.name)
    ensure_home_links(expanded)
    print(f"done: {len(expanded)} city pages expanded")


if __name__ == "__main__":
    main()
