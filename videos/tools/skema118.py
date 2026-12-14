"""Schematic animations for Titik Heran #118 (the library book returned 43 years late; the world record of 288 years),
run in the episode work dir.
skema_kartu: a cream library loan card slides up; a red stamp "MEI 1983" slams onto it on "Mei", the year below runs
  from 1983 to 2026 and a dark pill "TELAT 43 TAHUN" pops in at the end (due May 1983, returned Dec 2026: Scripps News,
  4 Dec 2026).
skema_rekor: a timeline from 1667 (borrowed, 1667-68) to 1956 (returned, 16 Jan 1956) fills from left to right while a
  counter runs from 0 to 288 TAHUN (Sidney Sussex College, Cambridge; Guinness World Records). The college is named in
  the next shot's label, so the diagram keeps to the two years and the count.
Shapes and numbers sit between the title (y < 600) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 118 plan`
(kartu: Mei 1.48, sembilan 1.78, tiga 2.87, the shot runs 3,50 s; rekor: Telat 0.05, dua 0.42, tahun... 1.81, the shot
runs 2,50 s).
usage: python3 skema118.py [kartu] [rekor] [--sheet out.jpg t1,t2,...]
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put
from skema35 import sheet
from skema108 import backdrop

CREAM = (246, 238, 218)
INK = (70, 52, 38)
RULE = (150, 175, 210)
RED = (205, 32, 44)
DARK = (18, 22, 34)
GREEN = (60, 200, 110)


def rotated(sprite, deg):
    return sprite.rotate(deg, resample=Image.BICUBIC, expand=True)


def stamp_sprite(text, size, col, pad=26):
    """a rubber stamp: bold text inside a rounded frame, at 2x"""
    t = text_sprite([(text, size, col, True)])
    w, h = t.width + 2 * pad * S, t.height + pad * S
    sp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([6 * S, 6 * S, w - 6 * S, h - 6 * S], radius=18 * S, outline=col + (255,), width=8 * S)
    sp.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
    return sp


def skema_kartu(times=None):
    """3,50 s in the plan: clip 4,2 s"""
    bg = backdrop()
    X0, X1, Y0, Y1 = 150, 930, 700, 1190
    head = text_sprite([("KARTU PINJAM PERPUSTAKAAN", 38, INK, True)])
    due = text_sprite([("HARUS KEMBALI:", 34, INK, False)])
    stamp = rotated(stamp_sprite("MEI 1983", 88, RED), 7)
    pill = text_sprite([("TELAT 43 TAHUN", 64, YELLOW, True)])
    years = {}
    T_STAMP, T_RUN0, T_RUN1, T_PILL = 1.48, 1.9, 2.75, 2.87
    frames = []
    for i in range(round(4.2 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        dy = 120 * (1 - ramp(t, 0.0, 0.35))
        a = ramp(t, 0.0, 0.25)
        d.rounded_rectangle([X0 * S, (Y0 + dy) * S, X1 * S, (Y1 + dy) * S], radius=22 * S,
                            fill=CREAM + (round(255 * a),))
        d.rectangle([X0 * S, (Y0 + 92 + dy) * S, X1 * S, (Y0 + 98 + dy) * S], fill=RED + (round(200 * a),))
        for k in range(5):
            y = Y0 + 175 + 62 * k + dy
            d.line([((X0 + 30) * S, y * S), ((X1 - 30) * S, y * S)], fill=RULE + (round(200 * a),), width=2 * S)
        put(lay, head, W / 2, Y0 + 50 + dy, a)
        put(lay, due, X0 + 40 + due.width / (2 * S), Y0 + 135 + dy, a)
        # the stamp slams down: big and faint, then hard and a little overshoot
        if t >= T_STAMP:
            u = ramp(t, T_STAMP, T_STAMP + 0.16)
            put(lay, stamp, W / 2 + 50, 912, min(1.0, 0.3 + u), 1.7 - 0.7 * u + 0.05 * (pop(t, T_STAMP + 0.16, 0.25) - ramp(t, T_STAMP + 0.16, T_STAMP + 0.41)))
        # the year runs on from 1983 to 2026
        if t >= T_RUN0 - 0.2:
            u = ramp(t, T_RUN0, T_RUN1)
            yr = 1983 + round(43 * u)
            key = str(yr)
            if key not in years:
                years[key] = text_sprite([(f"SEKARANG: {key}", 58, INK, True)])
            put(lay, years[key], W / 2, 1030, ramp(t, T_RUN0 - 0.2, T_RUN0))
        if t >= T_PILL:
            p = pop(t, T_PILL, 0.3)
            pw, ph = 620, 100
            cx, cy = W / 2, 1140
            d.rounded_rectangle([(cx - pw / 2 * p) * S, (cy - ph / 2 * p) * S, (cx + pw / 2 * p) * S,
                                 (cy + ph / 2 * p) * S], radius=30 * S, fill=DARK + (235,))
            put(lay, pill, cx, cy, min(1.0, p * 1.4), max(p, 0.01))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


def skema_rekor(times=None):
    """2,50 s in the plan: clip 3,2 s"""
    bg = backdrop()
    XA, XB, YL = 210, 870, 930
    lab_a = text_sprite([("1667", 72, WHITE, True), ("DIPINJAM", 34, WHITE, False)], gap=10)
    lab_b = text_sprite([("1956", 72, WHITE, True), ("DIKEMBALIKAN", 34, WHITE, False)], gap=10)
    cache = {}
    T0, T1 = 0.25, 1.85
    frames = []
    for i in range(round(3.2 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        a = ramp(t, 0.0, 0.2)
        d.rounded_rectangle([XA * S, (YL - 9) * S, XB * S, (YL + 9) * S], radius=9 * S, fill=(255, 255, 255, round(50 * a)))
        u = ramp(t, T0, T1)
        if u > 0:
            d.rounded_rectangle([XA * S, (YL - 9) * S, (XA + max((XB - XA) * u, 18)) * S, (YL + 9) * S], radius=9 * S,
                                fill=YELLOW + (255,))
        for x, lab, t0 in ((XA, lab_a, 0.0), (XB, lab_b, T1)):
            p = pop(t, t0, 0.3) if t0 else a
            r = 20 * max(p, 0.01)
            d.ellipse([(x - r) * S, (YL - r) * S, (x + r) * S, (YL + r) * S], fill=(YELLOW if t0 else WHITE) + (255,))
            put(lay, lab, x, YL - 105, min(1.0, p), max(p, 0.01))
        n = round(288 * (1 - (1 - u) ** 2))
        key = str(n)
        if key not in cache:
            cache[key] = text_sprite([(f"{key} TAHUN", 120, YELLOW, True)])
        land = 1 + 0.08 * (pop(t, T1, 0.3) - ramp(t, T1, T1 + 0.3)) if t >= T1 else 1.0
        put(lay, cache[key], W / 2, 1100, ramp(t, 0.1, 0.3), land)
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
    for name in args or ["kartu", "rekor"]:
        frames = {"kartu": skema_kartu, "rekor": skema_rekor}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
