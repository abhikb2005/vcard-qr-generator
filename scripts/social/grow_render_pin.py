#!/usr/bin/env python3
"""Pinterest renderer."""
from __future__ import annotations

from grow_helpers import *
from grow_scenes_b import *


def draw_chips(d, chips, x, y, max_width, theme_key, size=22):
    t = THEMES[theme_key]
    cx, cy = x, y
    for text in chips:
        fnt = font("semibold", size)
        tw = d.textlength(text, font=fnt)
        w = int(tw + 44)
        h = 50
        if cx + w > x + max_width:
            cx = x
            cy += h + 12
        bg = (*t["accent"],) if t["dark"] and len(chips) == 3 else (WHITE if not t["dark"] else (255, 255, 255))
        if t["dark"]:
            bg = t["soft"]
            fill = t["fg"]
            outline = t["soft"]
        else:
            bg = WHITE
            fill = t["fg"]
            outline = t["line"]
        rr(d, (cx, cy, cx + w, cy + h), 25, fill=bg, outline=outline, width=2)
        d.text((cx + 22, cy + 25), text, font=fnt, fill=fill, anchor="lm")
        cx += w + 12
    return cy + h


def render_pin(data):
    W, H = 1000, 1500
    theme = data["theme"]
    t = THEMES[theme]
    im = make_background(W, H, theme)
    draw_header(im, W, theme, data["tip"], margin=64, y=50)
    d = ImageDraw.Draw(im)
    # Kicker
    kw, kh = pill(d, 64, 144, data["kicker"], "bold", 21, t["accent_fg"] if t["dark"] else t["accent"], t["accent"] if t["dark"] else t["soft"])
    # Headline
    hfnt, hlines = fit_text(d, data["title"], "bold", 872, 86, 3, min_size=60)
    asc, desc = hfnt.getmetrics()
    hlh = int((asc + desc) * 0.80)
    hy = 214
    y_end = draw_lines(d, hlines, hfnt, t["fg"], 64, hy, 872, line_height=hlh)
    # Subtitle
    sub_size = 31
    sfnt = font("medium", sub_size)
    slines = wrap_lines(d, data["sub"], sfnt, 872)
    if len(slines) > 2:
        sub_size = 28
        sfnt = font("medium", sub_size)
        slines = wrap_lines(d, data["sub"], sfnt, 872)
    sub_y = max(y_end + 14, 500)
    if hy + hlh * len(hlines) > 600:
        sub_y = y_end + 14
    sasc, sdesc = sfnt.getmetrics()
    slh = int((sasc + sdesc) * 0.94)
    sub_end = draw_lines(d, slines, sfnt, t["muted"], 64, sub_y, 872, line_height=slh)
    # Scene panel fixed lower area
    panel_y = max(606, sub_end + 22)
    panel_h = 508
    if panel_y + panel_h > 1132:
        panel_h = 1132 - panel_y
    scene_panel(im, 60, panel_y, 880, panel_h, data["scene"])
    d = ImageDraw.Draw(im)
    chips_y = max(1154, panel_y + panel_h + 22)
    draw_chips(d, data["chips"], 64, chips_y, 872, theme, size=22)
    draw_footer(im, W, H, theme, margin=64, y=H - 92, right="10-Point Print Checklist")
    return im
