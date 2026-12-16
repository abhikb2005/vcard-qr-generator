#!/usr/bin/env python3
"""Generate the 30-day Scan & Grow social asset set.

Outputs 10 Pinterest pins, 10 LinkedIn squares, and 10 Instagram carousels
(46 slides) as PNG files, plus a manifest and README. Run from the repo root:
    python scripts/social/generate_scan_grow_assets.py
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from grow_helpers import *
from grow_scenes_b import *
from grow_content_pins import *
from grow_content_ig import *
from grow_render_pin import *
from grow_render_ig import *
from grow_render_li import *

HERE = Path(__file__).resolve()
ROOT = HERE.parents[2]
OUT = Path(os.environ.get("SOCIAL_OUT", ROOT / "assets" / "social" / "scan-and-grow"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = []
    for data in PIN_DATA:
        fname = f"day-{data['day']:02d}-pinterest.png"
        im = render_pin(data).convert("RGB")
        im.save(OUT / fname, "PNG", optimize=True)
        manifest.append(dict(day=data["day"], platform="Pinterest", file=fname, width=1000, height=1500, tip=data["tip"], title=data["title"], slides=[fname]))
    for car in IG_CAROUSELS:
        files = []
        total = len(car["slides"])
        for idx, spec in enumerate(car["slides"], start=1):
            fname = f"day-{car['day']:02d}-instagram-{idx:02d}.png"
            im = render_ig_slide(car["day"], car["tip"], idx, total, spec).convert("RGB")
            im.save(OUT / fname, "PNG", optimize=True)
            files.append(fname)
        manifest.append(dict(day=car["day"], platform="Instagram", file=files[0], width=1080, height=1350, tip=car["tip"], title=car["slides"][0]["title"], slides=files, slide_count=total))
    for data in LI_DATA:
        fname = f"day-{data['day']:02d}-linkedin.png"
        im = render_linkedin(data).convert("RGB")
        im.save(OUT / fname, "PNG", optimize=True)
        manifest.append(dict(day=data["day"], platform="LinkedIn", file=fname, width=1200, height=1200, tip=data["tip"], title=data["title"], slides=[fname]))
    manifest.sort(key=lambda m: m["day"])
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    total_files = sum(len(m["slides"]) for m in manifest)
    write_readme(manifest, total_files)
    print(f"Wrote {total_files} images for {len(manifest)} posts to {OUT}")


def write_readme(manifest, total_files):
    lines = [
        "# Scan & Grow — social graphics",
        "",
        "Ready-to-post images for the 30-day calendar in `docs/newsletter/30-day-post-calendar.md`.",
        "",
        f"There are **{total_files} PNG files** for **{len(manifest)} posts**: 10 Pinterest pins (1000 × 1500), 10 LinkedIn squares (1200 × 1200), and 10 Instagram carousels (1080 × 1350; 46 slides total).",
        "",
        "## How to use",
        "",
        "- Match the day number in the file name to the day in the calendar.",
        "- Post Instagram slides in order (`-01`, `-02`, ...).",
        "- Captions, titles, alt text, and links are in the calendar file.",
        "- The QR codes are real. Scene codes open https://www.vcardqrcodegenerator.com/ and checklist codes open the free 10-Point QR Code Print Checklist.",
        "- Before posting, check each QR code with a phone camera. You can swap in your own code later.",
        "",
        "## Files",
        "",
        "| Day | Platform | Tip | Files | Headline |",
        "|---|---|---|---|---|",
    ]
    for m in manifest:
        files = "<br>".join(f"`{f}`" for f in m["slides"])
        lines.append(f"| {m['day']} | {m['platform']} | {m['tip']} | {files} | {m['title']} |")
    lines += [
        "",
        "## Rebuild",
        "",
        "```bash",
        "pip install pillow 'qrcode[pil]'",
        "# Download Poppins Regular, Medium, SemiBold, and Bold to /tmp/fonts",
        "python scripts/social/generate_scan_grow_assets.py",
        "```",
        "",
        "Set `FONT_DIR` to use a different font folder. Set `SOCIAL_OUT` to write the files to a different folder.",
    ]
    (OUT / "README.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
