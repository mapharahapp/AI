"""Schematic animations for Titik Heran #120 (John Gurdon: last of 250 in biology at Eton, 1949; in 1962 at Oxford a
frog egg given the nucleus of a tadpole's gut cell still grew into a tadpole), run in the episode work dir.
skema_peringkat: 250 small dots (10 x 25) drop in over the darkened exam hall (img/H1.jpg, ilustrasi); the very last
  one turns red and grows on "lima puluh", a chip "JOHN GURDON, peringkat 250 dari 250" pops under it on "anak".
skema_tukar: a tadpole's gut cell (left, purple nucleus) and a frog egg (right, dark top, pale bottom); the egg's own
  nucleus is crossed out ("inti asli dibuang"), then the gut-cell nucleus travels along a dashed arrow into the egg,
  which glows.
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 120 plan`
(peringkat: dari 0.04, dua 0.26, lima 0.65, anak 1.14, the shot runs 1,97 s;
tukar: pakai 0.04, inti 0.44, sel 0.75, usus 1.00, the shot runs 1,63 s).
usage: python3 skema120.py [peringkat] [tukar] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite, dashed
from skema35 import sheet
from skema108 import backdrop

RED = (225, 45, 52)
GREY = (205, 210, 220)
PURPLE = (150, 70, 200)
DARK = (18, 22, 34)


def chip(lines, pad=22):
    """text on a dark rounded plate with a yellow rim, at 2x"""
    t = text_sprite(lines)
    w, h = t.width + 2 * pad * S, t.height + pad * S
    sp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(sp).rounded_rectangle([5 * S, 5 * S, w - 5 * S, h - 5 * S], radius=18 * S,
                                         fill=DARK + (230,), outline=YELLOW + (255,), width=5 * S)
    sp.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
    return sp


def hall():
    """the exam hall (H1) darkened, as the background of the dot grid"""
    im = Image.open("img/H1.jpg").convert("RGB")
    a = (np.asarray(im).astype(np.float32) * 0.38).astype(np.uint8)
    return Image.fromarray(a).convert("RGBA")


def skema_peringkat(times=None):
    """1,97 s in the plan: clip 2,4 s"""
    bg = hall()
    cols, rows, gap, r = 25, 10, 34, 11
    x0 = W / 2 - (cols - 1) * gap / 2
    y0 = 740
    chip_sp = chip([("JOHN GURDON", 40, YELLOW, True), ("peringkat 250 dari 250", 30, WHITE, False)])
    T_RED, T_CHIP = 0.62, 1.1
    frames = []
    for i in range(round(2.4 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        for k in range(cols * rows):
            row, col = divmod(k, cols)
            t0 = 0.02 + 0.5 * k / (cols * rows)          # a quick wave, row by row
            u = ramp(t, t0, t0 + 0.12)
            if u <= 0:
                continue
            x, y = x0 + col * gap, y0 + row * gap - 30 * (1 - u)
            last = k == cols * rows - 1
            col_ = GREY
            rr = r
            if last and t >= T_RED:
                p = pop(t, T_RED, 0.3)
                col_ = RED
                rr = r * (1 + 1.4 * min(p, 1.2))
            d.ellipse([(x - rr) * S, (y - rr) * S, (x + rr) * S, (y + rr) * S],
                      fill=col_ + (round(255 * u),))
        if t >= T_RED:
            xl, yl = x0 + (cols - 1) * gap, y0 + (rows - 1) * gap
            g = glow_sprite(26, RED)
            put(lay, g, xl, yl, 0.7 * ramp(t, T_RED, T_RED + 0.2))
        if t >= T_CHIP:
            p = pop(t, T_CHIP, 0.3)
            put(lay, chip_sp, W / 2 + 170, y0 + rows * gap + 62, min(1.0, p * 1.5), max(p, 0.01))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


def egg_sprite(R):
    """a frog egg: dark top half, pale bottom half, soft edge, at 2x"""
    n = 2 * R * S + 8 * S
    sp = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    c = n / 2
    d.ellipse([c - R * S, c - R * S, c + R * S, c + R * S], fill=(232, 220, 190, 255))
    d.pieslice([c - R * S, c - R * S, c + R * S, c + R * S], 180, 360, fill=(58, 44, 40, 255))
    d.ellipse([c - R * S, c - R * S, c + R * S, c + R * S], outline=WHITE + (255,), width=5 * S)
    return sp


def cell_sprite(R):
    """a gut cell: a rounded pink cell, its nucleus drawn separately"""
    n = 2 * R * S + 8 * S
    sp = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    c = n / 2
    d.rounded_rectangle([c - R * S, c - R * 0.8 * S, c + R * S, c + R * 0.8 * S], radius=R * 0.45 * S,
                        fill=(240, 150, 170, 255), outline=WHITE + (255,), width=5 * S)
    return sp


def skema_tukar(times=None):
    """1,63 s in the plan: clip 2,0 s"""
    bg = backdrop()
    cell_c, egg_c = (250, 930), (740, 930)
    cell, egg = cell_sprite(120), egg_sprite(185)
    lab_cell = text_sprite([("SEL USUS", 46, WHITE, True), ("kecebong", 34, WHITE, False)])
    lab_egg = text_sprite([("TELUR KATAK", 46, WHITE, True)])
    lab_x = text_sprite([("inti aslinya dibuang", 38, YELLOW, True)])
    T_X, T_GO, T_IN = 0.3, 0.55, 1.15
    own = (egg_c[0], egg_c[1] - 60)
    frames = []
    for i in range(round(2.0 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        for (x, y), sp, lab, t0, dy in ((cell_c, cell, lab_cell, 0.0, 175), (egg_c, egg, lab_egg, 0.06, 240)):
            p = pop(t, t0, 0.3)
            put(lay, sp, x, y, min(1.0, p * 1.5), 0.9 + 0.1 * min(p, 1.0))
            put(lay, lab, x, y + dy, ramp(t, t0 + 0.1, t0 + 0.3))
        # the egg's own nucleus, crossed out
        a = ramp(t, 0.1, 0.25) * (1 - ramp(t, T_IN, T_IN + 0.2))
        if a > 0:
            r = 26
            d.ellipse([(own[0] - r) * S, (own[1] - r) * S, (own[0] + r) * S, (own[1] + r) * S],
                      fill=(120, 100, 90, round(255 * a)), outline=WHITE + (round(200 * a),), width=3 * S)
            if t >= T_X:
                u = ramp(t, T_X, T_X + 0.12)
                for sx in (-1, 1):
                    d.line([((own[0] - 34 * sx) * S, (own[1] - 34) * S),
                            ((own[0] - 34 * sx + 68 * sx * u) * S, (own[1] - 34 + 68 * u) * S)],
                           fill=RED + (round(255 * a),), width=8 * S)
                put(lay, lab_x, own[0] - 40, own[1] - 200, ramp(t, T_X, T_X + 0.15) * (1 - ramp(t, T_IN, T_IN + 0.2)))
        # the gut-cell nucleus travels along a dashed arc into the egg
        path = [(cell_c[0] + (own[0] - cell_c[0]) * k / 40,
                 cell_c[1] + (own[1] - cell_c[1]) * k / 40 - 170 * math.sin(math.pi * k / 40)) for k in range(41)]
        if t >= T_GO - 0.15:
            L = sum(math.hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(path, path[1:]))
            dashed(d, path, YELLOW + (230,), 5, upto=L * ramp(t, T_GO - 0.15, T_GO + 0.2))
        u = ramp(t, T_GO, T_IN)
        k = u * 40
        j = min(int(k), 39)
        f = k - j
        nx = path[j][0] + (path[j + 1][0] - path[j][0]) * f
        ny = path[j][1] + (path[j + 1][1] - path[j][1]) * f
        r = 30
        d.ellipse([(nx - r) * S, (ny - r) * S, (nx + r) * S, (ny + r) * S], fill=PURPLE + (255,),
                  outline=WHITE + (255,), width=4 * S)
        if t >= T_IN:
            put(lay, glow_sprite(120, YELLOW), egg_c[0], egg_c[1], 0.45 * ramp(t, T_IN, T_IN + 0.2))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    for name in args or ["peringkat", "tukar"]:
        frames = {"peringkat": skema_peringkat, "tukar": skema_tukar}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
