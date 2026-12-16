#!/usr/bin/env python3
"""Palette, fonts, drawing helpers, and brand header/footer for social assets."""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

import qrcode
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT_DIR = Path(os.environ.get("FONT_DIR", "/tmp/fonts"))

SITE = "vcardqrcodegenerator.com"
SITE_URL = "https://www.vcardqrcodegenerator.com/"
CHECKLIST_URL = "https://www.vcardqrcodegenerator.com/qr-code-print-checklist.html"

# Palette (matches the site's indigo / slate look)
INK = (15, 23, 42)
SLATE = (71, 85, 105)
SLATE_LIGHT = (148, 163, 184)
WHITE = (255, 255, 255)
CREAM = (248, 245, 239)
INDIGO = (79, 70, 229)
INDIGO_DARK = (55, 48, 163)
INDIGO_DEEP = (30, 27, 75)
INDIGO_SOFT = (224, 231, 255)
BLUE = (29, 95, 167)
SKY = (224, 242, 254)
AMBER = (245, 158, 11)
AMBER_DARK = (180, 83, 9)
AMBER_SOFT = (254, 243, 199)
GREEN = (5, 150, 105)
GREEN_SOFT = (209, 250, 229)
ROSE = (225, 29, 72)
ROSE_SOFT = (255, 228, 230)
KRAFT = (225, 199, 164)
BORDER = (226, 232, 240)

THEMES = {
    "light": dict(bg=CREAM, fg=INK, muted=SLATE, accent=INDIGO, accent_dark=INDIGO_DARK,
                  accent_fg=WHITE, soft=INDIGO_SOFT, panel=WHITE, line=(226, 232, 240), dark=False),
    "indigo": dict(bg=INDIGO_DARK, fg=WHITE, muted=(199, 210, 254), accent=AMBER, accent_dark=AMBER,
                   accent_fg=INK, soft=(67, 56, 202), panel=WHITE, line=(255, 255, 255), dark=True),
    "ink": dict(bg=INK, fg=WHITE, muted=(148, 163, 184), accent=AMBER, accent_dark=AMBER,
                accent_fg=INK, soft=(30, 41, 59), panel=WHITE, line=(255, 255, 255), dark=True),
    "rose": dict(bg=(255, 241, 242), fg=INK, muted=SLATE, accent=ROSE, accent_dark=(190, 18, 60),
                 accent_fg=WHITE, soft=ROSE_SOFT, panel=WHITE, line=(254, 205, 211), dark=False),
    "amber": dict(bg=(255, 247, 230), fg=INK, muted=(120, 90, 40), accent=(217, 119, 6), accent_dark=AMBER_DARK,
                  accent_fg=WHITE, soft=AMBER_SOFT, panel=WHITE, line=(253, 230, 138), dark=False),
    "sky": dict(bg=(239, 246, 255), fg=INK, muted=SLATE, accent=BLUE, accent_dark=(30, 64, 175),
                accent_fg=WHITE, soft=SKY, panel=WHITE, line=(191, 219, 254), dark=False),
    "mint": dict(bg=(236, 253, 245), fg=INK, muted=SLATE, accent=GREEN, accent_dark=(4, 120, 87),
                 accent_fg=WHITE, soft=GREEN_SOFT, panel=WHITE, line=(167, 243, 208), dark=False),
}

FONT_FILES = {
    "bold": "Poppins-Bold.ttf",
    "semibold": "Poppins-SemiBold.ttf",
    "medium": "Poppins-Medium.ttf",
    "regular": "Poppins-Regular.ttf",
}


@lru_cache(maxsize=None)
def font(style: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / FONT_FILES[style]), size)


# ---------------------------------------------------------------------------
# Text and shape helpers
# ---------------------------------------------------------------------------
def wrap_lines(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    lines: list[str] = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def fit_text(draw, text, style, max_width, start_size, max_lines, min_size=36):
    size = start_size
    while size > min_size:
        fnt = font(style, size)
        lines = wrap_lines(draw, text, fnt, max_width)
        if len(lines) <= max_lines:
            return fnt, lines
        size -= 2
    fnt = font(style, min_size)
    return fnt, wrap_lines(draw, text, fnt, max_width)


def draw_lines(draw, lines, fnt, fill, x, y, max_width, line_height=None, align="left"):
    if line_height is None:
        asc, desc = fnt.getmetrics()
        line_height = int((asc + desc) * 0.84)
    for line in lines:
        dx = x
        anchor = "la"
        if align == "center":
            dx = x + max_width // 2
            anchor = "ma"
        elif align == "right":
            dx = x + max_width
            anchor = "ra"
        draw.text((dx, y), line, font=fnt, fill=fill, anchor=anchor)
        y += line_height
    return y


def para(draw, text, style, size, fill, x, y, max_width, line_height=None, align="left"):
    fnt = font(style, size)
    lines = wrap_lines(draw, text, fnt, max_width)
    return draw_lines(draw, lines, fnt, fill, x, y, max_width, line_height, align)


def rr(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def shadow(im, box, radius, offset=(0, 12), blur=22, color=(15, 23, 42, 42)):
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = box
    rr(d, (x0 + offset[0], y0 + offset[1], x1 + offset[0], y1 + offset[1]), radius, fill=color)
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    im.alpha_composite(layer)


def pill(draw, x, y, text, style, size, fg, bg, pad_x=22, pad_y=10, outline=None, radius=None):
    fnt = font(style, size)
    bbox = draw.textbbox((0, 0), text, font=fnt)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    w, h = tw + pad_x * 2, th + pad_y * 2 + 4
    rr(draw, (x, y, x + w, y + h), radius if radius is not None else h // 2, fill=bg, outline=outline, width=2 if outline else 1)
    draw.text((x + w // 2, y + h // 2), text, font=fnt, fill=fg, anchor="mm")
    return w, h


def check_icon(draw, cx, cy, r, bg, fg=WHITE):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bg)
    w = max(3, r // 5)
    draw.line([(cx - r * 0.42, cy + r * 0.02), (cx - r * 0.08, cy + r * 0.34), (cx + r * 0.48, cy - r * 0.34)], fill=fg, width=w, joint="curve")


def arrow_right(draw, x, cy, length, col, width=4):
    draw.line([(x, cy), (x + length, cy)], fill=col, width=width)
    a = length * 0.45
    draw.line([(x + length - a, cy - a), (x + length, cy), (x + length - a, cy + a)], fill=col, width=width, joint="curve")


def cross_icon(draw, cx, cy, r, bg, fg=WHITE):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bg)
    w = max(3, r // 5)
    a = r * 0.38
    draw.line([(cx - a, cy - a), (cx + a, cy + a)], fill=fg, width=w)
    draw.line([(cx + a, cy - a), (cx - a, cy + a)], fill=fg, width=w)


@lru_cache(maxsize=64)
def qr_png(url: str, target: int = 260, fg=INK, bg=WHITE):
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    box = max(1, target // (qr.modules_count + 8))
    qr.box_size = box
    img = qr.make_image(fill_color=fg, back_color=bg).convert("RGB")
    canvas = Image.new("RGB", (target, target), bg)
    canvas.paste(img, ((target - img.size[0]) // 2, (target - img.size[1]) // 2))
    return canvas


def paste_qr(im: Image.Image, x, y, url, size, fg=INK, pad=0, card=True, radius=24, bg=WHITE):
    """Paste a crisp QR code, optionally on a white rounded card."""
    if card:
        total = size + pad * 2
        shadow(im, (x, y, x + total, y + total), radius, offset=(0, 10), blur=18, color=(15, 23, 42, 34))
        d = ImageDraw.Draw(im)
        rr(d, (x, y, x + total, y + total), radius, fill=bg)
        im.paste(qr_png(url, size, fg), (x + pad, y + pad))
    else:
        im.paste(qr_png(url, size, fg), (x, y))


# ---------------------------------------------------------------------------
# Background, header, footer
# ---------------------------------------------------------------------------
def make_background(W, H, theme_key):
    t = THEMES[theme_key]
    bg = t["bg"]
    if theme_key == "indigo":
        top, bottom = (67, 56, 202), (30, 27, 75)
        base = Image.new("RGB", (W, H), top)
        d = ImageDraw.Draw(base)
        for yy in range(H):
            f = yy / H
            col = tuple(int(top[i] * (1 - f) + bottom[i] * f) for i in range(3))
            d.line([(0, yy), (W, yy)], fill=col)
        im = base.convert("RGBA")
    elif t["dark"]:
        im = Image.new("RGBA", (W, H), bg)
    else:
        im = Image.new("RGBA", (W, H), bg)
    # Soft decorative blobs
    decor = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(decor)
    accent = t["accent"]
    if t["dark"]:
        dd.ellipse((W * 0.62, -H * 0.18, W * 1.35, H * 0.45), fill=(*accent, 26))
        dd.ellipse((-W * 0.30, H * 0.72, W * 0.38, H * 1.35), fill=(255, 255, 255, 14))
    else:
        dd.ellipse((W * 0.66, -H * 0.22, W * 1.42, H * 0.42), fill=(*accent, 22))
        dd.ellipse((-W * 0.28, H * 0.76, W * 0.35, H * 1.30), fill=(*accent, 18))
    im.alpha_composite(decor)
    return im


def draw_mark(draw, x, y, size, bg, fg):
    rr(draw, (x, y, x + size, y + size), int(size * 0.27), fill=bg)
    u = size * 0.16
    for ox, oy in ((0, 0), (size - u * 2.15, 0), (0, size - u * 2.15)):
        rr(draw, (x + size * 0.19 + ox, y + size * 0.19 + oy, x + size * 0.19 + ox + u * 1.45, y + size * 0.19 + oy + u * 1.45), int(u * 0.35), fill=fg)
    # Little dot block, like a QR data module
    rr(draw, (x + size * 0.57, y + size * 0.57, x + size * 0.74, y + size * 0.74), int(u * 0.3), fill=fg)


def draw_header(im, W, theme_key, tip_no, right_text=None, margin=64, y=52, brand_size=26):
    t = THEMES[theme_key]
    d = ImageDraw.Draw(im)
    mark_bg = t["accent"] if t["dark"] else t["accent"]
    mark_fg = t["accent_fg"] if t["dark"] else WHITE
    m = 44
    draw_mark(d, margin, y, m, mark_bg, mark_fg)
    d.text((margin + m + 16, y + 1), "SCAN & GROW", font=font("bold", brand_size), fill=t["fg"])
    d.text((margin + m + 16, y + brand_size + 7), SITE, font=font("medium", int(brand_size * 0.68)), fill=t["muted"])
    if right_text is None:
        right_text = f"TIP {tip_no:02d} / 10"
    fnt = font("semibold", 22)
    tw = d.textlength(right_text, font=fnt)
    pw = int(tw + 40)
    x = W - margin - pw
    pill_fill = t["accent"] if t["dark"] else t["fg"]
    pill_fg = t["accent_fg"] if t["dark"] else WHITE
    rr(d, (x, y + 4, x + pw, y + 52), 24, fill=pill_fill)
    d.text((x + pw // 2, y + 28), right_text, font=fnt, fill=pill_fg, anchor="mm")


def draw_footer(im, W, H, theme_key, label="Free 10-point QR print checklist", margin=64, y=None, right=None, ig=False):
    t = THEMES[theme_key]
    d = ImageDraw.Draw(im)
    if y is None:
        y = H - 94
    line_col = (*t["fg"][:3], 55 if t["dark"] else 34)
    d.line([(margin, y - 18), (W - margin, y - 18)], fill=line_col, width=2)
    fnt = font("semibold", 24)
    pill_bg = t["accent"] if t["dark"] else t["fg"]
    pill_fg = t["accent_fg"] if t["dark"] else WHITE
    txt = label
    tw = d.textlength(txt, font=fnt)
    arrow_len = 26
    pill_w = tw + 44 + arrow_len + 14
    rr(d, (margin, y, margin + pill_w, y + 54), 27, fill=pill_bg)
    d.text((margin + 22, y + 27), txt, font=fnt, fill=pill_fg, anchor="lm")
    arrow_right(d, margin + 22 + tw + 14, y + 27, arrow_len, pill_fg, width=4)
    if right:
        d.text((W - margin, y + 27), right, font=font("medium", 22), fill=t["muted"], anchor="rm")


# ---------------------------------------------------------------------------
# Shared brand mark for IG slide counter
# ---------------------------------------------------------------------------
def ig_counter(im, W, H, idx, total, theme_key, margin=64):
    t = THEMES[theme_key]
    d = ImageDraw.Draw(im)
    text = f"{idx} / {total}"
    fnt = font("semibold", 22)
    tw = d.textlength(text, font=fnt)
    # Put it on the top header right instead of the tip pill
    x = W - margin - int(tw + 40)
    pill_fill = t["accent"] if t["dark"] else t["fg"]
    pill_fg = t["accent_fg"] if t["dark"] else WHITE
    rr(d, (x, 56, x + tw + 40, 104), 24, fill=pill_fill)
    d.text((x + (tw + 40) // 2, 80), text, font=fnt, fill=pill_fg, anchor="mm")
