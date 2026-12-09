"""Schematic animation for Titik Heran #108 (Jane Snowball; "tersambung kabel telepon ke supermarket Tesco"), run in the
episode work dir.
skema_jalur: a TV set in a circle on the left ("RUMAH NENEK") pops in; a dashed phone line draws on to the right with
  a handset above it; a shop in a circle ("SUPERMARKET", "TESCO") pops in on "supermarket"; yellow pulses then run
  along the line from the TV to the shop: the order. A sketch of the idea (a home TV on a phone line to the shop's
  computer: Michael Aldrich's Videotex system of 1979), not the real wiring. No logos; the render's title says
  "TERSAMBUNG KABEL TELEPON" above it.
Event times are seconds from the start of the shot, read off `render.py 108 plan`
(tersambung 0.03, kabel 0.40, telepon 0.66, ke 1.11, supermarket 1.33, Tesko 1.77; the shot runs 2,43 s).
usage: python3 skema108.py [jalur] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite, dashed
from skema35 import sheet

NAVY0, NAVY1 = np.array([14, 40, 82]), np.array([5, 16, 40])
YC, R = 880, 150
TVX, SHX = 300, 780   # 1x layout; the frame is then enlarged 1,22x around (W/2, YC)
SCREEN = (120, 196, 255)


def backdrop():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = (yy / H)[..., None]
    a = NAVY0 * (1 - v) + NAVY1 * v
    a += np.exp(-((xx - W / 2) ** 2 + (yy - YC) ** 2) / 560 ** 2)[..., None] * np.array([14, 34, 60])
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    g = layer()
    d = ImageDraw.Draw(g)
    for x in range(0, W + 1, 135):
        d.line([(x * S, 0), (x * S, H * S)], fill=(255, 255, 255, 14), width=2 * S)
    for y in range(-45, H + 1, 135):
        d.line([(0, y * S), (W * S, y * S)], fill=(255, 255, 255, 14), width=2 * S)
    im.alpha_composite(down(g))
    return im


def node(icon):
    """a filled circle with a white rim and an icon drawn by icon(d, c) (2x sprite, centre c)"""
    n = (2 * R + 40) * S
    sp = Image.new("RGBA", (n, n))
    d = ImageDraw.Draw(sp)
    c = n // 2
    d.ellipse([c - R * S, c - R * S, c + R * S, c + R * S], fill=(20, 52, 104, 255), outline=WHITE + (255,), width=6 * S)
    icon(d, c)
    return sp


def tv_icon(d, c):
    w, h = 190 * S, 132 * S
    x0, y0 = c - w // 2, c - h // 2 + 14 * S
    d.line([(c, y0), (c - 46 * S, y0 - 62 * S)], fill=WHITE + (255,), width=7 * S)      # antenna
    d.line([(c, y0), (c + 46 * S, y0 - 62 * S)], fill=WHITE + (255,), width=7 * S)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=16 * S, fill=(92, 58, 36, 255), outline=WHITE + (255,), width=6 * S)
    d.rounded_rectangle([x0 + 16 * S, y0 + 16 * S, x0 + 132 * S, y0 + h - 16 * S], radius=14 * S, fill=SCREEN + (255,),
                        outline=(10, 20, 40, 255), width=4 * S)
    for k, col in enumerate(((255, 225, 0), (90, 220, 120), (255, 255, 255))):          # chunky teletext blocks
        d.rectangle([x0 + 30 * S, y0 + (32 + 24 * k) * S, x0 + (86 + 14 * (k % 2)) * S, y0 + (46 + 24 * k) * S],
                    fill=col + (255,))
    for k in range(2):                                                                   # knobs
        cy = y0 + (40 + 44 * k) * S
        d.ellipse([x0 + 150 * S, cy - 11 * S, x0 + 172 * S, cy + 11 * S], fill=WHITE + (255,))
    d.line([(x0 + 30 * S, y0 + h), (x0 + 22 * S, y0 + h + 16 * S)], fill=WHITE + (255,), width=7 * S)   # feet
    d.line([(x0 + w - 30 * S, y0 + h), (x0 + w - 22 * S, y0 + h + 16 * S)], fill=WHITE + (255,), width=7 * S)


def shop_icon(d, c):
    w, h = 196 * S, 104 * S
    x0, y0 = c - w // 2, c - 10 * S
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(232, 236, 244, 255), outline=WHITE + (255,), width=5 * S)
    d.rectangle([x0 + 18 * S, y0 + 22 * S, x0 + 104 * S, y0 + 72 * S], fill=(120, 196, 255, 255),
                outline=(20, 40, 80, 255), width=4 * S)                                                  # window
    d.rectangle([x0 + 124 * S, y0 + 22 * S, x0 + 172 * S, y0 + h], fill=(52, 84, 140, 255), outline=(20, 40, 80, 255),
                width=4 * S)                                                                             # door
    n, top = 6, y0 - 54 * S                                                                              # striped awning
    for k in range(n):
        xa, xb = x0 - 14 * S + k * (w + 28 * S) / n, x0 - 14 * S + (k + 1) * (w + 28 * S) / n
        ta, tb = x0 + 10 * S + k * (w - 20 * S) / n, x0 + 10 * S + (k + 1) * (w - 20 * S) / n
        col = YELLOW if k % 2 == 0 else WHITE
        d.polygon([(ta, top), (tb, top), (xb, y0), (xa, y0)], fill=col + (255,))
        d.pieslice([xa, y0 - 12 * S, xb, y0 + 14 * S], 0, 180, fill=col + (255,))


def handset():
    """a classic telephone handset (2x sprite)"""
    n = 150 * S
    sp = Image.new("RGBA", (n, n))
    d = ImageDraw.Draw(sp)
    d.arc([22 * S, 34 * S, 128 * S, 150 * S], 200, 340, fill=WHITE + (255,), width=17 * S)
    d.rounded_rectangle([12 * S, 60 * S, 50 * S, 92 * S], radius=13 * S, fill=WHITE + (255,))
    d.rounded_rectangle([100 * S, 60 * S, 138 * S, 92 * S], radius=13 * S, fill=WHITE + (255,))
    return sp


def skema_jalur(times=None):
    """2,43 s in the plan: clip 2,9 s"""
    bg = backdrop()
    tv, shop, tel = node(tv_icon), node(shop_icon), handset()
    lab_tv = text_sprite([("RUMAH NENEK", 34, WHITE, True)])
    lab_shop = text_sprite([("SUPERMARKET", 34, WHITE, True)])
    lab_tesco = text_sprite([("TESCO", 50, YELLOW, True)])
    dot = glow_sprite(13, YELLOW)
    x0, x1 = TVX + R + 14, SHX - R - 14
    frames = []
    for i in range(round(2.9 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        u = ramp(t, 0.38, 1.15)
        if u > 0:
            dashed(d, [(x0, YC), (x1, YC)], WHITE + (235,), 7, dash=26, gap=16, upto=u * (x1 - x0))
        p = pop(t, 0.05, 0.3)
        put(lay, tv, TVX, YC, min(p * 1.5, 1), p)
        put(lay, lab_tv, TVX, YC + R + 52, ramp(t, 0.18, 0.4))
        p = pop(t, 0.64, 0.28)
        put(lay, tel, (x0 + x1) / 2, YC - 78, min(p * 1.5, 1), p)
        p = pop(t, 1.27, 0.3)
        put(lay, shop, SHX, YC, min(p * 1.5, 1), p)
        put(lay, lab_shop, SHX, YC + R + 52, ramp(t, 1.33, 1.55))
        p = pop(t, 1.75, 0.28)
        put(lay, lab_tesco, SHX, YC + R + 112, min(p * 1.5, 1), p)
        if t > 1.2:                                              # the order runs down the line
            for k in range(3):
                ph = ((t - 1.2) / 0.62 + k / 3) % 1.0
                put(lay, dot, x0 + ph * (x1 - x0), YC, min(1.0, 4 * ph, 4 * (1 - ph)))
        im.alpha_composite(down(lay))
        z = 1.22 + 0.03 * t / 2.9
        w, h = W / z, H / z
        y0 = YC - YC / z
        im = im.transform((W, H), Image.EXTENT, ((W - w) / 2, y0, (W + w) / 2, y0 + h), Image.BICUBIC)
        frames.append(im.convert("RGB"))
    return frames


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    for name in args or ["jalur"]:
        frames = {"jalur": skema_jalur}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
