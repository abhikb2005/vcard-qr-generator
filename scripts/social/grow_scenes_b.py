#!/usr/bin/env python3
"""Scenes for the 3-second test, reviews, tracking, local shops, and tap cards."""
from __future__ import annotations

from grow_helpers import *
from grow_scenes_a import *


def scene_clock():
    """Day 16/17/18: flyer + stopwatch (3-second test) + 4 checks."""
    im, d = new_scene()
    # Flyer
    shadow(im, (40, 28, 330, 474), 22, offset=(0, 12), blur=18)
    d = ImageDraw.Draw(im)
    rr(d, (40, 28, 330, 474), 22, fill=WHITE, outline=BORDER, width=2)
    rr(d, (56, 44, 314, 128), 14, fill=INDIGO_DARK)
    d.text((185, 70), "FRESH COFFEE", font=font("bold", 24), fill=WHITE, anchor="ma")
    d.text((185, 100), "Open daily · 7am", font=font("medium", 16), fill=(199, 210, 254), anchor="ma")
    d.text((62, 150), "This week only", font=font("semibold", 18), fill=SLATE)
    d.text((62, 178), "2 for 1", font=font("bold", 44), fill=INK)
    d.text((62, 232), "on all hot drinks", font=font("medium", 19), fill=SLATE)
    im.paste(qr_png(SITE_URL, 146), (72, 278))
    d = ImageDraw.Draw(im)
    d.text((232, 314), "Scan to", font=font("bold", 22), fill=INDIGO_DARK)
    d.text((232, 342), "order", font=font("bold", 22), fill=INDIGO_DARK)
    d.text((232, 376), "ahead", font=font("bold", 22), fill=INDIGO_DARK)
    # Stopwatch
    cx, cy, r = 548, 152, 96
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
    d.ellipse((cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12), fill=AMBER)
    d.rectangle((cx - 14, cy - r - 20, cx + 14, cy - r + 2), fill=INK)
    d.rectangle((cx + 38, cy - r - 2, cx + 62, cy - r + 22), fill=INK)
    d.text((cx, cy - 2), "0:03", font=font("bold", 44), fill=INK, anchor="mm")
    # Question
    d.text((688, 70), "Show it for", font=font("semibold", 25), fill=SLATE)
    d.text((688, 102), "3 seconds.", font=font("bold", 35), fill=INK)
    d.text((688, 152), "Hide it. Ask:", font=font("semibold", 25), fill=SLATE)
    d.text((688, 190), "“What does", font=font("bold", 30), fill=INDIGO_DARK)
    d.text((688, 226), "the code do?”", font=font("bold", 30), fill=INDIGO_DARK)
    # Checks 2x2
    checks = [("Size", "2.5 cm +"), ("Contrast", "Dark on light"), ("Words", "Say the action"), ("Placement", "Near the offer")]
    for i, (h, sub) in enumerate(checks):
        x = 420 + (i % 2) * 232
        y = 300 + (i // 2) * 92
        rr(d, (x, y, x + 216, y + 78), 18, fill=(248, 250, 252), outline=BORDER, width=2)
        check_icon(d, x + 28, y + 39, 14, GREEN)
        d.text((x + 52, y + 12), h, font=font("bold", 21), fill=INK)
        d.text((x + 52, y + 42), sub, font=font("regular", 16), fill=SLATE)
    return im


def scene_reviews():
    """Day 19/20/21: receipt, bag sticker, thank-you card with QR."""
    im, d = new_scene()
    # Receipt
    shadow(im, (36, 28, 300, 474), 18, offset=(0, 12), blur=18)
    d = ImageDraw.Draw(im)
    rr(d, (36, 28, 300, 474), 18, fill=WHITE, outline=BORDER, width=2)
    d.text((168, 54), "BLOOM STUDIO", font=font("bold", 22), fill=INK, anchor="ma")
    d.text((168, 84), "Thank you!", font=font("regular", 17), fill=SLATE, anchor="ma")
    for i, (item, price) in enumerate((("Candle", "$18"), ("Gift wrap", "$3"), ("Card", "$4"))):
        yy = 126 + i * 34
        d.text((58, yy), item, font=font("regular", 18), fill=INK)
        d.text((278, yy), price, font=font("medium", 18), fill=INK, anchor="ra")
    d.line([(58, 240), (278, 240)], fill=BORDER, width=2)
    d.text((58, 254), "TOTAL", font=font("bold", 19), fill=INK)
    d.text((278, 254), "$25", font=font("bold", 21), fill=INK, anchor="ra")
    im.paste(qr_png(SITE_URL, 130), (58, 300))
    d = ImageDraw.Draw(im)
    d.text((204, 320), "Happy with", font=font("bold", 19), fill=INK)
    d.text((204, 346), "your order?", font=font("bold", 19), fill=INK)
    d.text((204, 382), "Scan to tell us", font=font("semibold", 18), fill=INDIGO)
    # Takeaway bag
    bx, by, bw, bh = 356, 86, 228, 360
    shadow(im, (bx, by, bx + bw, by + bh), 16, offset=(0, 12), blur=18)
    d = ImageDraw.Draw(im)
    d.arc((bx + 50, by - 48, bx + bw - 50, by + 68), 180, 360, fill=KRAFT, width=10)
    rr(d, (bx, by, bx + bw, by + bh), 10, fill=KRAFT)
    # Sticker
    d.ellipse((bx + 42, by + 86, bx + 186, by + 230), fill=WHITE)
    im.paste(qr_png(SITE_URL, 104), (bx + 62, by + 106))
    d = ImageDraw.Draw(im)
    d.text((bx + bw // 2, by + 270), "Happy with your order?", font=font("bold", 20), fill=INK, anchor="ma")
    d.text((bx + bw // 2, by + 300), "Scan to tell us.", font=font("semibold", 20), fill=INDIGO_DARK, anchor="ma")
    # Thank-you card
    cx, cy = 636, 50
    shadow(im, (cx, cy, 864, 328), 22, offset=(0, 12), blur=18)
    d = ImageDraw.Draw(im)
    rr(d, (cx, cy, 864, 328), 22, fill=INDIGO_DARK)
    for sx, sy in ((cx + 28, cy + 26), (cx + 60, cy + 26), (cx + 92, cy + 26), (cx + 124, cy + 26), (cx + 156, cy + 26)):
        d.polygon([(sx + 12, sy), (sx + 24, sy + 16), (sx + 12, sy + 32), (sx, sy + 16)], fill=AMBER)
    d.text((cx + 28, cy + 78), "Loved your visit?", font=font("bold", 30), fill=WHITE)
    d.text((cx + 28, cy + 118), "Scan to leave", font=font("bold", 30), fill=WHITE)
    d.text((cx + 28, cy + 158), "a review.", font=font("bold", 30), fill=WHITE)
    rr(d, (cx + 28, cy + 216, cx + 190, cy + 260), 22, fill=AMBER)
    d.text((cx + 109, cy + 238), "Takes 30 seconds", font=font("bold", 16), fill=INK, anchor="mm")
    im.paste(qr_png(SITE_URL, 116), (cx + 210, cy + 28))
    # Rule strip
    rr(d, (636, 356, 864, 468), 20, fill=ROSE_SOFT, outline=(254, 205, 211), width=2)
    cross_icon(d, 668, 388, 14, ROSE)
    d.text((690, 374), "Never pay for", font=font("bold", 21), fill=INK)
    d.text((690, 402), "a good review.", font=font("bold", 21), fill=INK)
    d.text((660, 438), "Ask at the happy moment.", font=font("regular", 17), fill=SLATE)
    return im


def scene_tracking():
    """Day 22/23/24: one code per place, bars, keep the winner."""
    im, d = new_scene()
    cols = [("Window", "41", 1.0, True), ("Flyer", "18", 0.46, False), ("Van", "9", 0.24, False)]
    for i, (name, scans, frac, winner) in enumerate(cols):
        x = 28 + i * 286
        shadow(im, (x, 28, x + 262, 472), 26, offset=(0, 10), blur=16, color=(15, 23, 42, 28))
        d = ImageDraw.Draw(im)
        rr(d, (x, 28, x + 262, 472), 26, fill=WHITE, outline=(199, 210, 254) if winner else BORDER, width=4 if winner else 2)
        d.text((x + 24, 50), name, font=font("bold", 28), fill=INK)
        if winner:
            rr(d, (x + 154, 48, x + 238, 86), 19, fill=GREEN)
            d.text((x + 196, 67), "KEEP", font=font("bold", 17), fill=WHITE, anchor="mm")
        im.paste(qr_png(SITE_URL, 122), (x + 24, 100))
        d = ImageDraw.Draw(im)
        d.text((x + 164, 118), scans, font=font("bold", 46), fill=INDIGO_DARK if winner else INK)
        d.text((x + 164, 170), "scans", font=font("regular", 18), fill=SLATE)
        d.text((x + 164, 202), "in 2 weeks", font=font("regular", 15), fill=SLATE_LIGHT)
        # Bar track
        rr(d, (x + 24, 270, x + 238, 292), 11, fill=(241, 245, 249))
        rr(d, (x + 24, 270, x + 24 + int(214 * frac), 292), 11, fill=INDIGO if winner else (165, 180, 252))
        # Row stats
        d.text((x + 24, 326), "Scans per place", font=font("semibold", 18), fill=INK)
        d.text((x + 24, 356), "Actions after scan", font=font("semibold", 18), fill=INK)
        d.text((x + 24, 386), "Bookings or calls", font=font("semibold", 18), fill=INK)
        check_icon(d, x + 232, 336, 10, GREEN)
        check_icon(d, x + 232, 366, 10, GREEN)
        if winner:
            check_icon(d, x + 232, 396, 10, GREEN)
        else:
            d.line([(x + 222, 396), (x + 242, 396)], fill=SLATE_LIGHT, width=4)
        rr(d, (x + 24, 426, x + 238, 454), 14, fill=INDIGO_SOFT if winner else (248, 250, 252))
        d.text((x + 131, 440), "Keep this one" if winner else "Move it", font=font("semibold", 15), fill=INDIGO_DARK if winner else SLATE, anchor="mm")
    return im


def draw_shop_icon(d, cx, cy, key, col):
    if key == "salon":
        for ox in (-16, 16):
            d.ellipse((cx + ox - 12, cy + 2, cx + ox + 12, cy + 26), outline=col, width=5)
        d.line([(cx - 4, cy + 6), (cx + 18, cy - 32)], fill=col, width=5)
        d.line([(cx + 4, cy + 6), (cx - 18, cy - 32)], fill=col, width=5)
    elif key == "clinic":
        rr(d, (cx - 9, cy - 34, cx + 9, cy + 34), 5, fill=col)
        rr(d, (cx - 34, cy - 9, cx + 34, cy + 9), 5, fill=col)
    elif key == "repair":
        d.ellipse((cx - 30, cy - 30, cx + 12, cy + 12), outline=col, width=7)
        d.line([(cx + 4, cy + 4), (cx + 34, cy + 34)], fill=col, width=11)
        d.ellipse((cx - 25, cy - 25, cx - 11, cy - 11), fill=WHITE)
    elif key == "realestate":
        d.polygon([(cx - 38, cy - 2), (cx, cy - 36), (cx + 38, cy - 2)], outline=col, width=6)
        rr(d, (cx - 27, cy - 4, cx + 27, cy + 34), 3, outline=col, width=6)
        rr(d, (cx - 7, cy + 12, cx + 7, cy + 34), 2, fill=col)


def scene_shops():
    """Day 25/26/27: four local shop ideas."""
    im, d = new_scene()
    shops = [
        ("salon", "Salon", "Scan to book your next cut.", "Put it on the mirror.", INDIGO, INDIGO_SOFT),
        ("clinic", "Clinic", "Scan to fill in your form.", "Put it at the front desk.", GREEN, GREEN_SOFT),
        ("repair", "Repair shop", "Scan to check repair status.", "Add it to the job card.", (217, 119, 6), AMBER_SOFT),
        ("realestate", "Real estate", "Scan for photos + floor plan.", "Put it on the yard sign.", BLUE, SKY),
    ]
    for i, (key, name, prompt, where, col, soft) in enumerate(shops):
        x = 18 + (i % 2) * 438
        y = 18 + (i // 2) * 238
        shadow(im, (x, y, x + 426, y + 222), 24, offset=(0, 10), blur=16, color=(15, 23, 42, 26))
        d = ImageDraw.Draw(im)
        rr(d, (x, y, x + 426, y + 222), 24, fill=WHITE, outline=BORDER, width=2)
        d.ellipse((x + 20, y + 22, x + 96, y + 98), fill=soft)
        draw_shop_icon(d, x + 58, y + 60, key, col)
        d.text((x + 114, y + 22), name.upper(), font=font("bold", 17), fill=col)
        d.text((x + 114, y + 46), where, font=font("regular", 18), fill=SLATE)
        # Prompt
        lines = wrap_lines(d, prompt, font("bold", 25), 262)
        draw_lines(d, lines, font("bold", 25), INK, x + 24, y + 118, 270, line_height=32)
        im.paste(qr_png(SITE_URL, 92), (x + 316, y + 104))
        d = ImageDraw.Draw(im)
        d.text((x + 362, y + 197), "Scan me", font=font("semibold", 13), fill=SLATE, anchor="mb")
    return im


def draw_contactless(d, cx, cy, col):
    for i, r in enumerate((14, 28, 42)):
        d.arc((cx - r, cy - r, cx + r, cy + r), 300, 60, fill=col, width=5)


def scene_tap():
    """Day 28/29/30: tap chip on the front, QR code on the back."""
    im, d = new_scene()
    # Left card - front
    x, y, w, h = 28, 92, 390, 248
    shadow(im, (x, y, x + w, y + h), 26, offset=(0, 14), blur=20)
    d = ImageDraw.Draw(im)
    rr(d, (x, y, x + w, y + h), 26, fill=INK)
    d.text((x + 30, y + 28), "BLOOM STUDIO", font=font("bold", 19), fill=AMBER)
    d.text((x + 30, y + 96), "Alex Morgan", font=font("bold", 34), fill=WHITE)
    d.text((x + 30, y + 142), "Founder", font=font("regular", 21), fill=(148, 163, 184))
    d.ellipse((x + w - 104, y + h - 104, x + w - 28, y + h - 28), fill=INDIGO)
    draw_contactless(d, x + w - 66, y + h - 66, WHITE)
    rr(d, (x + 30, y + 190, x + 150, y + 224), 17, fill=(30, 41, 59))
    d.text((x + 90, y + 207), "Tap to save", font=font("semibold", 16), fill=WHITE, anchor="mm")
    # Right card - back
    x2, y2 = 448, 130
    shadow(im, (x2, y2, x2 + w, y2 + h), 26, offset=(0, 14), blur=20)
    d = ImageDraw.Draw(im)
    rr(d, (x2, y2, x2 + w, y2 + h), 26, fill=WHITE, outline=BORDER, width=2)
    im.paste(qr_png(SITE_URL, 176), (x2 + 26, y2 + 36))
    d = ImageDraw.Draw(im)
    d.text((x2 + 224, y2 + 64), "Scan to save", font=font("bold", 26), fill=INK)
    d.text((x2 + 224, y2 + 102), "my number", font=font("bold", 26), fill=INK)
    d.text((x2 + 224, y2 + 150), "Works on any phone.", font=font("regular", 18), fill=SLATE)
    rr(d, (x2 + 224, y2 + 184, x2 + 360, y2 + 218), 17, fill=INDIGO_SOFT)
    d.text((x2 + 292, y2 + 201), "iPhone + Android", font=font("semibold", 15), fill=INDIGO_DARK, anchor="mm")
    # Center plus
    d.ellipse((405, 184, 461, 240), fill=AMBER)
    d.line([(419, 212), (447, 212)], fill=INK, width=7)
    d.line([(433, 198), (433, 226)], fill=INK, width=7)
    # Labels
    d.text((223, 52), "FRONT · TAP", font=font("bold", 20), fill=SLATE, anchor="ma")
    d.text((643, 90), "BACK · SCAN", font=font("bold", 20), fill=SLATE, anchor="ma")
    # Bottom banner
    rr(d, (28, 404, 872, 474), 35, fill=INDIGO_SOFT)
    d.text((450, 439), "Use both. If one fails, the other works.", font=font("bold", 25), fill=INDIGO_DARK, anchor="mm")
    return im


SCENES = {
    "card": scene_card,
    "places": scene_places,
    "mistakes": scene_mistakes,
    "window": scene_window,
    "table": scene_table,
    "clock": scene_clock,
    "reviews": scene_reviews,
    "tracking": scene_tracking,
    "shops": scene_shops,
    "tap": scene_tap,
}


def scene_panel(im, x, y, w, h, scene_key, radius=32):
    """White panel with the scene scaled to fit inside."""
    shadow(im, (x, y, x + w, y + h), radius, offset=(0, 14), blur=26, color=(15, 23, 42, 44))
    d = ImageDraw.Draw(im)
    rr(d, (x, y, x + w, y + h), radius, fill=WHITE)
    scene = SCENES[scene_key]()
    inner_w, inner_h = w - 36, h - 28
    scale = min(inner_w / SW, inner_h / SH)
    nw, nh = int(SW * scale), int(SH * scale)
    scene = scene.resize((nw, nh), Image.Resampling.LANCZOS)
    im.alpha_composite(scene, (x + (w - nw) // 2, y + (h - nh) // 2))
