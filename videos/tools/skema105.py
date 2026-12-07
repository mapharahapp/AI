"""Schematic animations for Titik Heran #105 (arwana dioperasi plastik di Singapura vs jadi lauk), run in the episode work dir.
skema_cites (shot "Begitu dunia melarang perdagangannya...", 2,37 s in the plan; clip 2,6 s): a dark blue field; "1975"
  pops in, then "CITES Lampiran I" and what CITES is; a plain line drawing of an arwana (not a photo) glows in; on
  "melarang" a red DILARANG DIPERDAGANGKAN stamp slams onto it; a note under the captions: the ban is on international
  trade, licensed farms may export microchipped fish.
skema_harga (shot "harganya malah meledak!", 1,53 s; clip 1,9 s): the rupiah photo (Pixabay 7304261) darkened; a price
  line runs flat, then shoots up to the top right; on "meledak" its tip bursts. Labels "1970-an: ikan lauk" at the
  start and "kini: jutaan sampai ratusan juta rupiah" at the tip; the axis has no numbers and says "ilustrasi tren".
The big title of each shot sits at y 300-650 (render.py), so nothing here goes above y 680; no text in the watermark band
(y 935-985). Event times are seconds from the start of the shot, read off `render.py 105 plan`.
usage: python3 skema105.py [cites|harga] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, BOLD, MED, YELLOW, WHITE, ramp, pop, encode, put, glow_sprite, text_sprite
from skema35 import sheet
from skema94 import cover_crop, push, dim, note_sprite, stamp_sprite, slam, shake

RED = (226, 38, 38)
CYAN = (120, 220, 255)
ARW_RED = (200, 40, 40)


def field():
    """dark navy, a soft blue glow behind the fish"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = (yy / H)[..., None]
    a = np.array([10, 26, 58]) * (1 - v) + np.array([4, 10, 26]) * v
    a = a + np.exp(-((xx - 540) ** 2 + (yy - 820) ** 2) / 430 ** 2)[..., None] * np.array([18, 52, 96])
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def fish_pts(cx, cy, k=1.0):
    """an arwana side-on facing right: torpedo body, upturned jaw, dorsal and anal fins set far back, rounded fan tail"""
    raw = [(300, -24), (262, -46), (180, -66), (60, -76), (-60, -74), (-150, -64),
           (-170, -62), (-215, -104), (-262, -112), (-284, -80), (-276, -40),
           (-292, -30), (-332, -88), (-372, -84), (-398, -40), (-404, 0), (-398, 40), (-372, 84), (-332, 88), (-292, 30),
           (-276, 40), (-284, 84), (-258, 116), (-212, 106), (-170, 64),
           (-150, 66), (-40, 80), (90, 76), (200, 58), (262, 36), (296, 6)]
    return [(cx + x * k, cy + y * k) for x, y in raw]


def fish_sprite(cx, cy, k):
    lay = Image.new("RGBA", (W * S, H * S))
    d = ImageDraw.Draw(lay)
    pts = [(x * S, y * S) for x, y in fish_pts(cx, cy, k)]
    d.polygon(pts, fill=ARW_RED + (90,))
    d.line(pts + pts[:1], fill=CYAN + (255,), width=5 * S, joint="curve")
    for a, b in [((cx + 228 * k, cy - 70 * k), (cx + 236 * k, cy + 70 * k)),       # gill line
                 ((cx - 150 * k, cy - 62 * k), (cx - 276 * k, cy - 36 * k)), ((cx - 150 * k, cy + 64 * k), (cx - 276 * k, cy + 36 * k))]:
        d.line([(a[0] * S, a[1] * S), ((a[0] + b[0]) / 2 * S + 14 * S, (a[1] + b[1]) / 2 * S), (b[0] * S, b[1] * S)],
               fill=CYAN + (150,), width=3 * S, joint="curve")
    for row in range(3):                     # a hint of the big scales
        for col in range(5):
            x0 = cx + (150 - col * 70 - (row % 2) * 35) * k
            y0 = cy + (-34 + row * 34) * k
            d.arc([(x0 - 26 * k) * S, (y0 - 22 * k) * S, (x0 + 26 * k) * S, (y0 + 22 * k) * S], 100, 260, fill=CYAN + (110,), width=2 * S)
    ex, ey = cx + 246 * k, cy - 28 * k
    d.ellipse([(ex - 15 * k) * S, (ey - 15 * k) * S, (ex + 15 * k) * S, (ey + 15 * k) * S], outline=CYAN + (255,), width=4 * S)
    d.ellipse([(ex - 6 * k) * S, (ey - 6 * k) * S, (ex + 6 * k) * S, (ey + 6 * k) * S], fill=CYAN + (255,))
    for bx, by in [(338, -46), (334, -12)]:  # the two chin barbels
        d.line([((cx + 300 * k) * S, (cy - 22 * k) * S), ((cx + bx * k) * S, (cy + by * k) * S)], fill=CYAN + (255,), width=4 * S)
    g = lay.filter(ImageFilter.GaussianBlur(9 * S))
    g.alpha_composite(lay)
    return g


def skema_cites(times=None):
    """2,37 s in the plan; events: dunia 0.55, melarang 0.96, perdagangannya 1.44"""
    base = field()
    fish = fish_sprite(540, 830, 0.95)
    year = text_sprite([("1975", 170, YELLOW, True)])
    cites = text_sprite([("CITES Lampiran I", 62, WHITE, True), ("perjanjian dagang satwa liar sedunia", 34, WHITE, False)], gap=8)
    stamp = stamp_sprite("DILARANG DIPERDAGANGKAN", RED, 46, 9, seed=105, wear=0.25, solid=True)
    note = note_sprite(["larangan perdagangan antarnegara;", "kini arwana hasil penangkaran berizin boleh diekspor (ber-microchip)"], 26)
    glow = glow_sprite(170, RED)
    frames = []
    T = 0.96
    for i in range(round(2.6 * FPS)):
        t = i / FPS
        dx, dy = shake(t, [T + 0.1], amp=9)
        im = push(base.convert("RGB"), 1.0 + 0.03 * t / 2.6, dx, dy).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        p = pop(t, 0.05, 0.3)
        put(lay, year, 540, 470, min(p * 1.4, 1), max(p, 0.01))
        put(lay, cites, 540, 610, ramp(t, 0.4, 0.6))
        put(lay, fish, 540, 960, ramp(t, 0.15, 0.55))     # the fish sprite is full-frame: (540, 960) puts it as drawn
        if t >= T:
            put(lay, glow, 540, 830, 0.55 * (1 - ramp(t, T + 0.1, T + 0.8)) + 0.15)
        slam(lay, stamp, 540, 830, t, T)
        put(lay, note, 540, 1510, ramp(t, 1.2, 1.45))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


def skema_harga(times=None):
    """1,53 s in the plan; events: harganya 0.05, malah 0.70, meledak 0.89"""
    base = dim(cover_crop("img/7304261.jpg", 0.62), 0.4)
    x0, y0, x1, y1 = 150, 1170, 930, 700
    curve = [(170, 1140), (300, 1132), (420, 1120), (530, 1096), (620, 1050), (700, 975), (770, 880), (830, 790), (880, 715)]
    seg = [math.dist(a, b) for a, b in zip(curve, curve[1:])]
    L = sum(seg)
    lab0 = text_sprite([("1970-an:", 34, WHITE, True), ("ikan lauk", 34, WHITE, False)], gap=2)
    lab1 = text_sprite([("kini: jutaan sampai", 34, YELLOW, True), ("ratusan juta rupiah", 34, YELLOW, True)], gap=2)
    axis = text_sprite([("harga (ilustrasi tren, tanpa skala)", 26, WHITE, False)])
    note = note_sprite(["larangan bikin langka, kolektor makin memburu", "(penjelasan Emily Voigt, National Geographic 2016)"], 26)
    glow = glow_sprite(90, YELLOW)
    frames = []
    for i in range(round(1.9 * FPS)):
        t = i / FPS
        im = push(base, 1.02 + 0.04 * t / 1.9).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        d = ImageDraw.Draw(lay)
        a = ramp(t, 0.0, 0.2)
        d.line([(x0 * S, y1 * S), (x0 * S, y0 * S), (x1 * S, y0 * S)], fill=(255, 255, 255, int(190 * a)), width=4 * S)
        u = ramp(t, 0.05, 0.86) ** 1.6     # slow along the flat part, fast up the climb
        want, pts, acc = u * L, [curve[0]], 0.0
        for (ax, ay), (bx, by), s in zip(curve, curve[1:], seg):
            if acc + s <= want:
                pts.append((bx, by)); acc += s
            else:
                f = (want - acc) / s
                pts.append((ax + (bx - ax) * f, ay + (by - ay) * f))
                break
        if len(pts) > 1 and u > 0:
            sc = [(x * S, y * S) for x, y in pts]
            d.line(sc, fill=YELLOW + (255,), width=12 * S, joint="curve")
            tx, ty = pts[-1]
            (px, py) = pts[-2]
            ang = math.atan2(ty - py, tx - px)
            hd = [(tx + 34 * math.cos(ang), ty + 34 * math.sin(ang)),
                  (tx + 26 * math.cos(ang + 2.4), ty + 26 * math.sin(ang + 2.4)),
                  (tx + 26 * math.cos(ang - 2.4), ty + 26 * math.sin(ang - 2.4))]
            d.polygon([(x * S, y * S) for x, y in hd], fill=YELLOW + (255,))
        lay2 = lay.filter(ImageFilter.GaussianBlur(6 * S))
        lay2.alpha_composite(lay)
        lay = lay2
        put(lay, lab0, 270, 1065, ramp(t, 0.08, 0.25))
        put(lay, axis, 400, 1205, ramp(t, 0.1, 0.3))
        if t >= 0.86:
            b = ramp(t, 0.86, 1.3)
            put(lay, glow, 890, 705, 0.9 * (1 - b) + 0.25, 0.6 + 1.6 * b)
        put(lay, lab1, 540, 745, min(pop(t, 0.89, 0.25), 1.0), max(pop(t, 0.89, 0.25), 0.01))
        put(lay, note, 540, 1510, ramp(t, 0.2, 0.45))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(v) for v in args[k + 2].split(",")]
        args = args[:k]
    for name in args or ["cites", "harga"]:
        frames = {"cites": skema_cites, "harga": skema_harga}[name]()
        if out:
            sheet([frames[min(round(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
