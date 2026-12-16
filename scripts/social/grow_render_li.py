#!/usr/bin/env python3
"""LinkedIn renderer."""
from __future__ import annotations

from grow_helpers import *
from grow_scenes_b import *


def render_linkedin(data):
    W, H = 1200, 1200
    theme = data["theme"]
    t = THEMES[theme]
    im = make_background(W, H, theme)
    draw_header(im, W, theme, data["tip"], margin=64, y=52, brand_size=26)
    d = ImageDraw.Draw(im)
    pill(d, 64, 146, data["kicker"], "bold", 21, t["accent_fg"] if t["dark"] else t["accent"], t["accent"] if t["dark"] else t["soft"])
    hfnt, hlines = fit_text(d, data["title"], "bold", W - 128, 76, 3, min_size=54)
    asc, desc = hfnt.getmetrics()
    y_end = draw_lines(d, hlines, hfnt, t["fg"], 64, 212, W - 128, line_height=int((asc + desc) * 0.79))
    sf = 30
    sl = wrap_lines(d, data["sub"], font("medium", sf), W - 128)
    if len(sl) > 2:
        sf = 27
        sl = wrap_lines(d, data["sub"], font("medium", sf), W - 128)
    sa, sd = font("medium", sf).getmetrics()
    sub_end = draw_lines(d, sl, font("medium", sf), t["muted"], 64, y_end + 12, W - 128, line_height=int((sa + sd) * 0.94))
    py = max(486, sub_end + 26)
    ph = 1110 - py
    if ph < 460:
        py = 500
        ph = 610
    scene_panel(im, 64, py, 1072, ph, data["scene"])
    draw_footer(im, W, H, theme, margin=64, y=H - 90, right="10-Point Print Checklist")
    return im
