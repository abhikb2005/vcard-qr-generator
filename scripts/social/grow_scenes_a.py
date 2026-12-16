#!/usr/bin/env python3
"""Scenes for business cards, reuse, mistakes, windows, and market tables."""
from __future__ import annotations

from grow_helpers import *

# ---------------------------------------------------------------------------
# Scenes: each is a transparent 900 x 500 canvas, scaled into the asset
# ---------------------------------------------------------------------------
SW, SH = 900, 500


def new_scene():
    im = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def paste_rounded(im, img, xy, radius):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, img.size[0], img.size[1]), radius=radius, fill=255)
    im.paste(img, xy, mask)


def scene_card():
    """Day 1/2/3: business card with QR + phone showing saved contact."""
    im, d = new_scene()
    # Left card (rotated slightly)
    card = Image.new("RGBA", (540, 360), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    rr(cd, (0, 0, 540, 360), 34, fill=WHITE, outline=BORDER, width=3)
    cd.text((42, 34), "SCAN TO SAVE MY NUMBER", font=font("bold", 22), fill=INDIGO)
    qr = qr_png(SITE_URL, 224).convert("RGBA")
    card.paste(qr, (36, 92))
    cd.text((292, 118), "Alex Morgan", font=font("bold", 34), fill=INK)
    cd.text((292, 166), "Founder, Bloom Studio", font=font("regular", 22), fill=SLATE)
    cd.text((292, 232), "Name · Phone · Email", font=font("semibold", 20), fill=SLATE)
    cd.text((292, 264), "Website · Job title", font=font("semibold", 20), fill=SLATE)
    rr(cd, (292, 304, 492, 322), 9, fill=INDIGO_SOFT)
    rot = card.rotate(5, expand=True, resample=Image.Resampling.BICUBIC)
    shadow(im, (52, 78, 545, 430), 34, offset=(0, 16), blur=22)
    im.alpha_composite(rot, (48, 58))
    # Phone on the right
    px, py, pw, ph = 650, 14, 214, 472
    shadow(im, (px, py, px + pw, py + ph), 38, offset=(0, 16), blur=24)
    d = ImageDraw.Draw(im)
    rr(d, (px, py, px + pw, py + ph), 38, fill=INK)
    rr(d, (px + 11, py + 11, px + pw - 11, py + ph - 11), 29, fill=WHITE)
    rr(d, (px + 74, py + 23, px + pw - 74, py + 33), 5, fill=INK)
    check_icon(d, px + pw // 2, py + 92, 30, GREEN)
    d.text((px + pw // 2, py + 138), "Contact saved", font=font("bold", 24), fill=INK, anchor="ma")
    d.ellipse((px + 65, py + 196, px + 149, py + 280), fill=INDIGO_SOFT)
    d.text((px + 107, py + 238), "AM", font=font("bold", 30), fill=INDIGO_DARK, anchor="mm")
    d.text((px + pw // 2, py + 302), "Alex Morgan", font=font("bold", 25), fill=INK, anchor="ma")
    d.text((px + pw // 2, py + 338), "+1 234 567 890", font=font("regular", 20), fill=SLATE, anchor="ma")
    d.text((px + pw // 2, py + 366), "alex@bloom.studio", font=font("regular", 19), fill=SLATE, anchor="ma")
    rr(d, (px + 26, py + 406, px + pw - 26, py + 442), 18, fill=GREEN_SOFT)
    d.text((px + pw // 2, py + 424), "Saved in Contacts", font=font("semibold", 18), fill=(4, 120, 87), anchor="mm")
    return im


def mini_place_icon(d, cx, cy, key, col):
    if key == "card":
        rr(d, (cx - 22, cy - 14, cx + 22, cy + 14), 5, outline=col, width=3)
        d.rectangle((cx - 12, cy - 5, cx + 1, cy + 8), outline=col, width=3)
    elif key == "window":
        rr(d, (cx - 20, cy - 20, cx + 20, cy + 22), 3, outline=col, width=3)
        d.line([(cx, cy - 20), (cx, cy + 22)], fill=col, width=3)
        d.line([(cx - 20, cy + 2), (cx + 20, cy + 2)], fill=col, width=3)
    elif key == "van":
        rr(d, (cx - 24, cy - 12, cx + 16, cy + 14), 5, outline=col, width=3)
        rr(d, (cx + 16, cy - 4, cx + 28, cy + 14), 3, outline=col, width=3)
        d.ellipse((cx - 17, cy + 10, cx - 3, cy + 24), fill=col)
        d.ellipse((cx + 8, cy + 10, cx + 22, cy + 24), fill=col)
    elif key == "receipt":
        d.line([(cx - 14, cy - 22), (cx + 14, cy - 22), (cx + 14, cy + 22), (cx - 14, cy + 22), (cx - 14, cy - 22)], fill=col, width=3)
        for yy in (-10, 0, 10):
            d.line([(cx - 7, cy + yy), (cx + 7, cy + yy)], fill=col, width=3)
    elif key == "email":
        rr(d, (cx - 24, cy - 16, cx + 24, cy + 16), 4, outline=col, width=3)
        d.line([(cx - 24, cy - 14), (cx, cy + 4), (cx + 24, cy - 14)], fill=col, width=3, joint="curve")


def scene_places():
    """Day 4/5/6: one QR code, five places."""
    im, d = new_scene()
    # Left QR tile
    shadow(im, (36, 70, 336, 434), 32)
    d = ImageDraw.Draw(im)
    rr(d, (36, 70, 336, 434), 32, fill=INDIGO_DARK)
    d.text((186, 102), "ONE CODE", font=font("bold", 24), fill=AMBER, anchor="ma")
    im.paste(qr_png(SITE_URL, 214), (79, 140))
    d.text((186, 372), "One page you can edit", font=font("semibold", 21), fill=WHITE, anchor="ma")
    # Right rows
    places = [
        ("card", "Business card", "Hand it over. They scan."),
        ("window", "Shop window", "Works after you close."),
        ("van", "Van", "Parked, still selling."),
        ("receipt", "Receipt", "A reason to come back."),
        ("email", "Email signature", "Every message shares it."),
    ]
    y = 42
    for key, label, sub in places:
        rr(d, (380, y, 864, y + 78), 22, fill=(248, 250, 252), outline=BORDER, width=2)
        d.ellipse((398, y + 15, 446, y + 63), fill=INDIGO_SOFT)
        mini_place_icon(d, 422, y + 39, key, INDIGO_DARK)
        d.text((464, y + 12), label, font=font("bold", 25), fill=INK)
        d.text((464, y + 45), sub, font=font("regular", 19), fill=SLATE)
        y += 90
    return im


def scene_mistakes():
    """Day 7/8/9: three QR mistakes, each with a fix."""
    im, d = new_scene()
    cards = [
        ("1", "Too small", "Make it bigger"),
        ("2", "Hard to see", "Dark on light"),
        ("3", "No reason", "Give a reason"),
    ]
    xs = [28, 318, 608]
    for i, (num, bad, fix) in enumerate(cards):
        x = xs[i]
        shadow(im, (x, 32, x + 264, 468), 28, offset=(0, 10), blur=16, color=(15, 23, 42, 28))
        d = ImageDraw.Draw(im)
        rr(d, (x, 32, x + 264, 468), 28, fill=WHITE, outline=BORDER, width=2)
        cross_icon(d, x + 38, 72, 17, ROSE)
        d.text((x + 64, 56), f"MISTAKE {num}", font=font("bold", 19), fill=ROSE)
        # Visual area
        rr(d, (x + 20, 104, x + 244, 292), 18, fill=(248, 250, 252))
        if i == 0:
            rr(d, (x + 54, 124, x + 210, 272), 12, fill=WHITE, outline=BORDER, width=2)
            d.text((x + 74, 136), "FLYER", font=font("bold", 15), fill=SLATE_LIGHT)
            d.line([(x + 74, 164), (x + 185, 164)], fill=BORDER, width=7)
            d.line([(x + 74, 180), (x + 160, 180)], fill=BORDER, width=7)
            im.paste(qr_png(SITE_URL, 62), (x + 96, 194))
            d.text((x + 132, 264), "tiny", font=font("semibold", 16), fill=ROSE, anchor="ma")
        elif i == 1:
            rr(d, (x + 34, 118, x + 230, 278), 14, fill=(51, 65, 85))
            d.ellipse((x + 50, 132, x + 122, 204), fill=(71, 85, 105))
            d.polygon([(x + 138, 278), (x + 192, 190), (x + 240, 278)], fill=(71, 85, 105))
            q = qr_png(SITE_URL, 132, fg=(120, 130, 148), bg=(51, 65, 85)).convert("RGBA")
            im.paste(q, (x + 70, 144))
            d.text((x + 132, 260), "low contrast", font=font("semibold", 16), fill=ROSE, anchor="ma")
        else:
            rr(d, (x + 76, 140, x + 180, 214), 16, fill=INDIGO_DARK)
            d.text((x + 128, 177), "Scan here", font=font("bold", 19), fill=WHITE, anchor="mm")
            im.paste(qr_png(SITE_URL, 116), (x + 82, 224))
        # Fix
        check_icon(d, x + 38, 330, 15, GREEN)
        d.text((x + 60, 312), bad, font=font("bold", 22), fill=INK)
        d.text((x + 24, 352), "Fix", font=font("semibold", 16), fill=GREEN)
        d.text((x + 24, 380), fix, font=font("bold", 28), fill=INK)
        d.text((x + 24, 424), ["Bigger + white space", "No photo behind it", "Say what they get"][i], font=font("regular", 17), fill=SLATE)
    return im


def scene_window():
    """Day 10/11/12: shop window decal with QR + booking phone."""
    im, d = new_scene()
    # Window frame
    wx, wy, ww, wh = 28, 20, 596, 460
    shadow(im, (wx, wy, wx + ww, wy + wh), 26, offset=(0, 12), blur=20)
    d = ImageDraw.Draw(im)
    rr(d, (wx, wy, wx + ww, wy + wh), 26, fill=INK)
    # Glass gradient
    glass = Image.new("RGB", (ww - 28, wh - 28), (186, 230, 253))
    gd = ImageDraw.Draw(glass)
    for yy in range(glass.size[1]):
        f = yy / glass.size[1]
        col = tuple(int((224, 242, 254)[k] * (1 - f) + (125, 211, 252)[k] * f) for k in range(3))
        gd.line([(0, yy), (glass.size[0], yy)], fill=col)
    gd.polygon([(40, 0), (150, 0), (30, 240), (0, 240), (0, 160)], fill=(255, 255, 255))
    gd.polygon([(230, 0), (275, 0), (120, 432), (75, 432)], fill=(255, 255, 255))
    glass_rgba = glass.convert("RGBA")
    paste_rounded(im, glass_rgba, (wx + 14, wy + 14), 18)
    d = ImageDraw.Draw(im)
    # Awning stripes along top of window
    for i in range(10):
        x0 = wx + 20 + i * 56
        col = (239, 68, 68) if i % 2 == 0 else WHITE
        d.pieslice((x0, wy - 24, x0 + 56, wy + 30), 180, 360, fill=col)
        d.rectangle((x0, wy + 2, x0 + 56, wy + 20), fill=col)
    # Decal card on glass
    dx0, dy0, dx1, dy1 = wx + 62, wy + 124, wx + ww - 54, wy + 352
    shadow(im, (dx0, dy0, dx1, dy1), 24, offset=(0, 8), blur=14, color=(15, 23, 42, 50))
    d = ImageDraw.Draw(im)
    rr(d, (dx0, dy0, dx1, dy1), 24, fill=WHITE)
    d.text((dx0 + 26, dy0 + 22), "CLOSED NOW?", font=font("bold", 19), fill=ROSE)
    d.text((dx0 + 26, dy0 + 52), "Book your slot", font=font("bold", 34), fill=INK)
    d.text((dx0 + 26, dy0 + 92), "for tomorrow.", font=font("bold", 34), fill=INK)
    d.text((dx0 + 26, dy0 + 144), "Scan to book", font=font("semibold", 21), fill=INDIGO)
    sw = d.textlength("Scan to book", font=font("semibold", 21))
    arrow_right(d, dx0 + 26 + sw + 10, dy0 + 158, 22, INDIGO, width=3)
    im.paste(qr_png(SITE_URL, 136), (dx1 - 154, dy0 + 34))
    # Plant pot bottom-left of window
    d = ImageDraw.Draw(im)
    d.rectangle((wx + 28, wy + wh - 112, wx + 88, wy + wh - 30), fill=(180, 83, 9))
    for cx, cy, r in ((58, 350, 30), (44, 330, 22), (74, 330, 22), (58, 320, 26)):
        d.ellipse((wx + cx - r, wy + cy - r, wx + cx + r, wy + cy + r), fill=(22, 163, 74))
    # Booking phone on the right
    px, py, pw, ph = 668, 58, 196, 392
    shadow(im, (px, py, px + pw, py + ph), 34, offset=(0, 14), blur=22)
    d = ImageDraw.Draw(im)
    rr(d, (px, py, px + pw, py + ph), 34, fill=INK)
    rr(d, (px + 10, py + 10, px + pw - 10, py + ph - 10), 26, fill=WHITE)
    rr(d, (px + 64, py + 22, px + pw - 64, py + 31), 4, fill=INK)
    d.text((px + 22, py + 48), "Book a slot", font=font("bold", 24), fill=INK)
    d.text((px + 22, py + 82), "Bloom Studio", font=font("regular", 17), fill=SLATE)
    for i, (day, time) in enumerate((("Mon", "09:00"), ("Tue", "11:30"), ("Wed", "14:00"), ("Thu", "16:30"))):
        yy = py + 118 + i * 46
        fill = INDIGO if i == 1 else (248, 250, 252)
        fg = WHITE if i == 1 else INK
        rr(d, (px + 20, yy, px + pw - 20, yy + 36), 12, fill=fill, outline=None if i == 1 else BORDER, width=1)
        d.text((px + 32, yy + 18), day, font=font("semibold", 17), fill=fg, anchor="lm")
        d.text((px + pw - 32, yy + 18), time, font=font("semibold", 17), fill=fg, anchor="rm")
    rr(d, (px + 20, py + ph - 66, px + pw - 20, py + ph - 24), 18, fill=AMBER)
    d.text((px + pw // 2, py + ph - 45), "Confirm booking", font=font("bold", 17), fill=INK, anchor="mm")
    return im


def scene_table():
    """Day 13/14/15: market table sign + product tag + giveaway card."""
    im, d = new_scene()
    # Table sign
    shadow(im, (34, 36, 514, 464), 30, offset=(0, 12), blur=20)
    d = ImageDraw.Draw(im)
    rr(d, (34, 36, 514, 464), 30, fill=WHITE, outline=BORDER, width=2)
    d.rectangle((34, 36, 514, 96), fill=AMBER)
    rr(d, (34, 36, 514, 96), 30, fill=AMBER)
    d.rectangle((34, 66, 514, 96), fill=AMBER)
    d.text((274, 67), "MARKET DAY", font=font("bold", 22), fill=INK, anchor="mm")
    d.text((274, 122), "Scan to see", font=font("bold", 36), fill=INK, anchor="ma")
    d.text((274, 164), "all 20 products", font=font("bold", 36), fill=INK, anchor="ma")
    im.paste(qr_png(SITE_URL, 206), (104, 226))
    d = ImageDraw.Draw(im)
    d.text((330, 262), "No app.", font=font("semibold", 22), fill=SLATE)
    d.text((330, 294), "No typing.", font=font("semibold", 22), fill=SLATE)
    rr(d, (330, 342, 472, 392), 25, fill=INDIGO)
    d.text((401, 367), "Scan me", font=font("bold", 21), fill=WHITE, anchor="mm")
    # Product tag
    shadow(im, (548, 50, 862, 238), 24, offset=(0, 10), blur=16, color=(15, 23, 42, 28))
    d = ImageDraw.Draw(im)
    rr(d, (548, 50, 862, 238), 24, fill=(255, 251, 235), outline=(253, 230, 138), width=2)
    d.ellipse((828, 64, 846, 82), fill=WHITE, outline=KRAFT, width=3)
    d.line([(838, 82), (838, 104)], fill=KRAFT, width=3)
    im.paste(qr_png(SITE_URL, 122), (566, 88))
    d = ImageDraw.Draw(im)
    d.text((704, 92), "HAND POURED", font=font("bold", 15), fill=AMBER_DARK)
    d.text((704, 116), "Candle", font=font("bold", 28), fill=INK)
    d.text((704, 154), "$18", font=font("bold", 30), fill=INDIGO)
    d.text((704, 194), "Scan for details", font=font("regular", 16), fill=SLATE)
    # Giveaway card
    shadow(im, (548, 270, 862, 466), 24, offset=(0, 10), blur=16, color=(15, 23, 42, 28))
    d = ImageDraw.Draw(im)
    rr(d, (548, 270, 862, 466), 24, fill=INDIGO_DARK)
    im.paste(qr_png(SITE_URL, 122), (566, 307))
    d = ImageDraw.Draw(im)
    d.text((704, 310), "GIVEAWAY", font=font("bold", 16), fill=AMBER)
    d.text((704, 334), "Win a", font=font("bold", 27), fill=WHITE)
    d.text((704, 366), "gift box", font=font("bold", 27), fill=WHITE)
    d.text((704, 408), "Scan to enter", font=font("semibold", 18), fill=(199, 210, 254))
    return im
