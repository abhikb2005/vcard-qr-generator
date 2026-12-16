#!/usr/bin/env python3
"""Instagram slide renderer."""
from __future__ import annotations

from grow_helpers import *
from grow_scenes_b import *
from grow_content_ig import *


def draw_cta_slide(im, theme, title, subtitle=None, items=None, margin=64):
    W, H = im.size
    t = THEMES[theme]
    d = ImageDraw.Draw(im)
    # Title
    hfnt, hlines = fit_text(d, title, "bold", W - 2 * margin, 84, 2, min_size=58)
    asc, desc = hfnt.getmetrics()
    y_end = draw_lines(d, hlines, hfnt, t["fg"], margin, 164, W - 2 * margin, line_height=int((asc + desc) * 0.79))
    y = y_end + 16
    if subtitle:
        y = para(d, subtitle, "medium", 31, t["muted"], margin, y, W - 2 * margin, line_height=42) + 6
    # Checklist card left
    card_x, card_y, card_w = margin, max(500, y + 34), 566
    card_h = 560
    shadow(im, (card_x, card_y, card_x + card_w, card_y + card_h), 30, offset=(0, 12), blur=22)
    d = ImageDraw.Draw(im)
    rr(d, (card_x, card_y, card_x + card_w, card_y + card_h), 30, fill=t["panel"])
    d.text((card_x + 34, card_y + 30), "10-POINT QR PRINT CHECKLIST", font=font("bold", 20), fill=INDIGO)
    d.text((card_x + 34, card_y + 62), "Check before you print", font=font("bold", 31), fill=INK)
    d.line([(card_x + 34, card_y + 112), (card_x + card_w - 34, card_y + 112)], fill=BORDER, width=2)
    items = items or CHECK_ITEMS
    for i, item in enumerate(items):
        yy = card_y + 136 + i * 56
        check_icon(d, card_x + 52, yy + 16, 15, GREEN if i < len(items) - 1 else INDIGO)
        d.text((card_x + 82, yy + 16), item, font=font("semibold", 23), fill=INK if i < len(items) - 1 else INDIGO_DARK, anchor="lm")
    # QR card right
    qx, qy, qs = 688, max(530, card_y + 6), 306
    shadow(im, (qx, qy, qx + qs, qy + qs + 100), 30, offset=(0, 12), blur=22)
    d = ImageDraw.Draw(im)
    rr(d, (qx, qy, qx + qs, qy + qs + 100), 30, fill=WHITE)
    im.paste(qr_png(CHECKLIST_URL, 232), (qx + (qs - 232) // 2, qy + 26))
    d = ImageDraw.Draw(im)
    d.text((qx + qs // 2, qy + qs + 12), "Scan to get the checklist", font=font("bold", 21), fill=INK, anchor="ma")
    d.text((qx + qs // 2, qy + qs + 46), "or tap the link in bio", font=font("regular", 19), fill=SLATE, anchor="ma")
    # Note under cards
    note = "Free. No signup. Make your code at vcardqrcodegenerator.com"
    rr(d, (margin, card_y + card_h + 34, W - margin, card_y + card_h + 92), 29, fill=t["accent"] if t["dark"] else t["fg"])
    txt_col = t["accent_fg"] if t["dark"] else WHITE
    d.text((W // 2, card_y + card_h + 63), note, font=font("semibold", 24), fill=txt_col, anchor="mm")


def draw_bullets(im, bullets, x, y, w, theme, numbered=False, max_bottom=1140):
    t = THEMES[theme]
    d = ImageDraw.Draw(im)
    n = len(bullets)
    avail = max_bottom - y
    gap = 16
    # Choose card height based on content
    card_h = min(152, int((avail - gap * (n - 1)) / n))
    card_h = max(96, card_h)
    small = card_h < 118
    for i, item in enumerate(bullets):
        if isinstance(item, str):
            head, text = item, None
        else:
            head, text = item.get("head", ""), item.get("text")
        cy = y + i * (card_h + gap)
        rr(d, (x, cy, x + w, cy + card_h), 24, fill=t["panel"], outline=BORDER if not t["dark"] else (255, 255, 255, 80), width=2)
        cy_mid = cy + card_h // 2
        if numbered:
            r = 23 if not small else 19
            d.ellipse((x + 24, cy_mid - r, x + 24 + 2 * r, cy_mid + r), fill=t["accent"])
            d.text((x + 24 + r, cy_mid), str(i + 1), font=font("bold", 23 if not small else 19), fill=t["accent_fg"], anchor="mm")
            tx = x + 24 + 2 * r + 18
        else:
            r = 17 if not small else 14
            check_icon(d, x + 24 + r, cy_mid, r, t["accent"] if t["dark"] else INDIGO)
            tx = x + 24 + 2 * r + 18
        if text:
            d.text((tx, cy + (22 if card_h >= 130 else 16)), head, font=font("bold", 31 if not small else 27), fill=t["fg"] if t["dark"] else INK)
            # Wrap body, adjust size if needed
            body_size = 24 if card_h >= 130 else 20
            para(d, text, "regular", body_size, t["muted"] if t["dark"] else SLATE, tx, cy + (64 if card_h >= 130 else 52), w - (tx - x) - 24, line_height=int(body_size * 1.25))
        else:
            fnt = font("semibold", 30 if not small else 26)
            lines = wrap_lines(d, head, fnt, w - (tx - x) - 24)
            if len(lines) == 1:
                d.text((tx, cy_mid), lines[0], font=fnt, fill=t["fg"] if t["dark"] else INK, anchor="lm")
            else:
                draw_lines(d, lines, fnt, t["fg"] if t["dark"] else INK, tx, cy + 18, w - (tx - x) - 24, line_height=int((30 if not small else 26) * 1.3))


def draw_compare(im, left, right, theme, x=64, y=480, w=952, bottom=1160):
    t = THEMES[theme]
    d = ImageDraw.Draw(im)
    col_w = (w - 28) // 2
    h = bottom - y
    for i, (title, sub, items, col) in enumerate((left, right)):
        cx = x + i * (col_w + 28)
        rr(d, (cx, y, cx + col_w, y + h), 28, fill=t["panel"], outline=BORDER if not t["dark"] else (255, 255, 255, 80), width=2)
        rr(d, (cx, y, cx + col_w, y + 92), 28, fill=col)
        d.rectangle((cx, y + 60, cx + col_w, y + 92), fill=col)
        d.text((cx + 26, y + 28), title, font=font("bold", 27), fill=WHITE if col != AMBER else INK)
        if sub:
            d.text((cx + 26, y + 58), sub, font=font("semibold", 18), fill=WHITE if col != AMBER else INK)
        iy = y + 122
        for item in items:
            if isinstance(item, dict):
                head, text = item.get("head", ""), item.get("text")
            else:
                head, text = item, None
            cross_icon(d, cx + 42, iy + 18, 14, ROSE) if i == 0 else check_icon(d, cx + 42, iy + 18, 14, GREEN)
            fnt = font("bold", 25)
            lines = wrap_lines(d, head, fnt, col_w - 104)
            yy = draw_lines(d, lines, fnt, t["fg"] if t["dark"] else INK, cx + 70, iy, col_w - 104, line_height=30)
            if text:
                yy = para(d, text, "regular", 20, t["muted"] if t["dark"] else SLATE, cx + 70, yy + 2, col_w - 104, line_height=25)
            iy = yy + 24


def draw_big_visual(im, visual, theme, x=64, y=560, w=952, h=520):
    """Large centered statement card."""
    t = THEMES[theme]
    d = ImageDraw.Draw(im)
    shadow(im, (x, y, x + w, y + h), 34, offset=(0, 14), blur=24)
    d = ImageDraw.Draw(im)
    rr(d, (x, y, x + w, y + h), 34, fill=t["panel"])
    main = visual["main"]
    label = visual.get("label", "")
    sub = visual.get("sub")
    d.text((x + w // 2, y + 96), label.upper(), font=font("bold", 22), fill=t["accent"] if not t["dark"] else INDIGO, anchor="ma")
    size = 150
    while size > 60 and d.textlength(main, font=font("bold", size)) > w - 90:
        size -= 4
    d.text((x + w // 2, y + h // 2 - 10), main, font=font("bold", size), fill=INK, anchor="mm")
    if sub:
        para(d, sub, "medium", 29, SLATE, x + 70, y + h - 130, w - 140, line_height=38, align="center")


def draw_icon_visual(im, key, col, soft, theme, x=64, y=640, w=952, h=480):
    t = THEMES[theme]
    d = ImageDraw.Draw(im)
    shadow(im, (x, y, x + w, y + h), 34, offset=(0, 14), blur=24)
    d = ImageDraw.Draw(im)
    rr(d, (x, y, x + w, y + h), 34, fill=t["panel"])
    cx, cy = x + w // 2, y + h // 2
    d.ellipse((cx - 170, cy - 170, cx + 170, cy + 170), fill=soft)
    # Draw icon at 3x scale around center
    class ScaledDraw:
        def __init__(self, dd, cx, cy, k):
            self.d, self.cx, self.cy, self.k = dd, cx, cy, k
        def _p(self, v):
            return self.cx + (v - 450) * self.k if False else v
        def ellipse(self, box, **kw):
            x0, y0, x1, y1 = box
            self.d.ellipse((x0, y0, x1, y1), **kw)
        def rounded_rectangle(self, box, **kw):
            self.d.rounded_rectangle(box, **kw)
        def line(self, pts, **kw):
            self.d.line(pts, **kw)
        def polygon(self, pts, **kw):
            self.d.polygon(pts, **kw)
    # Build the icon on a temp layer then scale
    tmp = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    draw_shop_icon(td, 100, 100, key, col)
    tmp = tmp.resize((int(200 * 2.2), int(200 * 2.2)), Image.Resampling.LANCZOS)
    im.alpha_composite(tmp, (cx - tmp.size[0] // 2, cy - tmp.size[1] // 2))
    return im


def render_ig_slide(day, tip, idx, total, spec):
    W, H = 1080, 1350
    theme = spec.get("theme", "light")
    t = THEMES[theme]
    im = make_background(W, H, theme)
    draw_header(im, W, theme, tip, right_text=f"TIP {tip:02d}", margin=64, y=52)
    ig_counter(im, W, H, idx, total, theme)
    d = ImageDraw.Draw(im)
    margin = 64
    layout = spec["layout"]
    kicker = spec.get("kicker")
    title = spec["title"]
    subtitle = spec.get("subtitle")
    ky = 152
    if kicker:
        pill(d, margin, ky, kicker, "bold", 20, t["accent_fg"] if t["dark"] else t["accent"], t["accent"] if t["dark"] else t["soft"])
        ty = ky + 62
    else:
        ty = ky
    # Title sizing depends on layout
    if layout == "cover":
        hfnt, hlines = fit_text(d, title, "bold", W - 2 * margin, 96, 3, min_size=62)
        asc, desc = hfnt.getmetrics()
        y_end = draw_lines(d, hlines, hfnt, t["fg"], margin, ty, W - 2 * margin, line_height=int((asc + desc) * 0.80))
        if subtitle:
            sf = 33
            sl = wrap_lines(d, subtitle, font("medium", sf), W - 2 * margin)
            if len(sl) > 2:
                sf = 29
                sl = wrap_lines(d, subtitle, font("medium", sf), W - 2 * margin)
            sa, sd = font("medium", sf).getmetrics()
            sub_end = draw_lines(d, sl, font("medium", sf), t["muted"], margin, y_end + 14, W - 2 * margin, line_height=int((sa + sd) * 0.94))
        else:
            sub_end = y_end
        scene = spec.get("scene")
        if scene:
            py = min(664, max(520, sub_end + 22))
            ph = 534
            if py + ph > 1204:
                ph = 1204 - py
            scene_panel(im, 64, py, 952, ph, scene)
        d = ImageDraw.Draw(im)
        # Swipe pill
        rr(d, (64, 1188, 302, 1248), 30, fill=t["accent"] if t["dark"] else t["fg"])
        txt_col = t["accent_fg"] if t["dark"] else WHITE
        sw_f = font("bold", 27)
        sw_t = "Swipe"
        sw_w = d.textlength(sw_t, font=sw_f)
        d.text((90, 1218), sw_t, font=sw_f, fill=txt_col, anchor="lm")
        arrow_right(d, 90 + sw_w + 14, 1218, 28, txt_col, width=4)
        d.text((W - 64, 1218), "Save this idea", font=font("semibold", 23), fill=t["muted"], anchor="rm")
        # Footer on cover: simple checklist note
        d.line([(64, 1272), (W - 64, 1272)], fill=(*t["fg"], 60 if t["dark"] else 34), width=2)
        d.text((64, 1292), "Free 10-point QR print checklist · link in bio", font=font("semibold", 23), fill=t["fg"] if not t["dark"] else t["fg"])
        return im
    if layout == "cta":
        draw_cta_slide(im, theme, title, subtitle, spec.get("items"), margin=64)
        d = ImageDraw.Draw(im)
        d.line([(margin, 1272), (W - margin, 1272)], fill=(*t["fg"], 60 if t["dark"] else 34), width=2)
        d.text((margin, 1292), "Free 10-Point QR Code Print Checklist · vcardqrcodegenerator.com", font=font("semibold", 21), fill=t["fg"])
        return im
    # Standard layouts: title at top
    start_size = 88 if layout in ("points", "step") else 92
    hfnt, hlines = fit_text(d, title, "bold", W - 2 * margin, start_size, 2 if layout in ("points", "step", "compare") else 3, min_size=56)
    asc, desc = hfnt.getmetrics()
    y_end = draw_lines(d, hlines, hfnt, t["fg"], margin, ty, W - 2 * margin, line_height=int((asc + desc) * 0.80))
    y = y_end + 10
    if subtitle:
        y = para(d, subtitle, "medium", 32, t["muted"], margin, y, W - 2 * margin, line_height=42)
    content_y = max(y + 26, 450 if layout == "points" else 480)
    if layout == "points":
        bullets = spec["bullets"]
        bottom = 1176
        if spec.get("note"):
            bottom = 1096
        draw_bullets(im, bullets, margin, content_y, W - 2 * margin, theme, numbered=spec.get("numbered", False), max_bottom=bottom)
        if spec.get("note"):
            d = ImageDraw.Draw(im)
            rr(d, (margin, 1114, W - margin, 1176), 31, fill=t["accent"] if t["dark"] else t["fg"])
            d.text((W // 2, 1145), spec["note"], font=font("semibold", 25), fill=t["accent_fg"] if t["dark"] else WHITE, anchor="mm")
    elif layout == "step":
        scene = spec.get("scene")
        big = spec.get("big")
        body = spec.get("body")
        if scene:
            py = max(content_y + 20, 590)
            ph = 1204 - py
            scene_panel(im, 64, py, 952, ph, scene)
        elif big:
            draw_big_visual(im, big, theme, 64, max(content_y + 20, 560), 952, 540)
        else:
            # Quote card
            quote = spec.get("quote", "")
            rr(d, (margin, max(content_y + 20, 560), W - margin, 1120), 34, fill=t["panel"])
            para(d, quote, "bold", 48, INK, margin + 56, 640, W - 2 * margin - 112, line_height=62)
        if body:
            d = ImageDraw.Draw(im)
            yy = 1210 if not (scene or big) else 1224
            # Note strip above footer
            if scene or big:
                pass
    elif layout == "compare":
        left, right = spec["left"], spec["right"]
        draw_compare(im, left, right, theme, 64, max(content_y + 10, 470), 952, 1170)
    elif layout == "quote":
        quote = spec.get("quote", title)
        # Title already drawn; big quote panel
        shadow(im, (margin, 520, W - margin, 1110), 34, offset=(0, 14), blur=24)
        d = ImageDraw.Draw(im)
        rr(d, (margin, 520, W - margin, 1110), 34, fill=t["panel"])
        para(d, quote, "bold", 48, INK, margin + 56, 590, W - 2 * margin - 112, line_height=64)
    elif layout == "icon":
        draw_icon_visual(im, spec["icon"], spec["color"], spec["soft"], theme, 64, 620, 952, 500)
        d = ImageDraw.Draw(im)
        if spec.get("prompt"):
            rr(d, (margin, 1140, W - margin, 1202), 31, fill=t["accent"] if t["dark"] else t["fg"])
            d.text((W // 2, 1171), spec["prompt"], font=font("semibold", 27), fill=t["accent_fg"] if t["dark"] else WHITE, anchor="mm")
    # Footer
    d = ImageDraw.Draw(im)
    line_col = (*t["fg"], 60 if t["dark"] else 34)
    d.line([(margin, 1272), (W - margin, 1272)], fill=line_col, width=2)
    d.text((margin, 1292), "Free 10-point QR print checklist · link in bio", font=font("semibold", 23), fill=t["fg"])
    return im
