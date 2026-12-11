"""Schematic animations for Titik Heran #113 (the Uluwatu macaques that hold visitors' things for ransom), run in the
episode work dir.
skema_hitung: a counter runs from 0 to 5.267 (the attempts at token-robbing that Leca et al. 2021 recorded) and
  lands on "lebih"; "PERCOBAAN PENCURIAN" pops in on "percobaan", "dalam 273 hari pengamatan" on "pencurian".
skema_rak: how often people tried to buy each kind of thing back, in % of the robberies (Leca et al. 2021): empty
  containers such as plastic bottles 8,4, accessories such as hairpins 16,3, hats 74,3, glasses 90,6, electronic
  devices and wallets 98,7 (one category in the paper, so one row). The three grey bars are there from the start; the
  yellow rows light up on "HP," (and pulse on "dompet,") and on "kacamata."
Numbers and rows sit between the title (y < 600) and the captions (y > 1210) and keep clear of the watermark band
(935-985).
Event times are seconds from the start of each shot, read off `render.py 113 plan`
(hitung: mencatat 0.46, lima 1.12, lebih 1.63, percobaan 1.99, pencurian 2.50, the shot runs 3,33 s; rak: HP 0.60,
dompet 1.26, kacamata 1.75, the shot runs 2,60 s).
usage: python3 skema113.py [hitung] [rak] [--sheet out.jpg t1,t2,...]
"""
import os
import sys

from PIL import ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put
from skema35 import sheet
from skema108 import backdrop

DARK = (18, 22, 34)
SLATE = (132, 150, 178)


def left(sp, x, y, lay, a=1.0, scale=1.0):
    """put a 2x sprite with its left edge at x"""
    put(lay, sp, x + sp.width * scale / (2 * S), y, a, scale)


def right(sp, x, y, lay, a=1.0, scale=1.0):
    """put a 2x sprite with its right edge at x"""
    put(lay, sp, x - sp.width * scale / (2 * S), y, a, scale)


def skema_hitung(times=None):
    """3,33 s in the plan: clip 4,0 s"""
    bg = backdrop()
    N, T0, T1 = 5267, 0.46, 1.66
    what = text_sprite([("PERCOBAAN", 70, WHITE, True), ("PENCURIAN", 70, WHITE, True)], gap=24)
    days = text_sprite([("dalam 273 hari pengamatan", 44, WHITE, True)])
    cache = {}
    frames = []
    for i in range(round(4.0 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        u = min(max((t - T0) / (T1 - T0), 0.0), 1.0)
        n = round(N * (1 - (1 - u) ** 3))            # fast at first, slowing into the final number
        txt = f"{n:,}".replace(",", ".")
        if txt not in cache:
            cache[txt] = text_sprite([(txt, 230, YELLOW, True)])
        land = 1 + 0.08 * (pop(t, T1, 0.3) - ramp(t, T1, T1 + 0.3)) if t >= T1 else 1.0
        put(lay, cache[txt], W / 2, 790, ramp(t, 0.0, 0.2), land)
        # a thin bar fills with the count
        d.rounded_rectangle([170 * S, 902 * S, 910 * S, 916 * S], radius=7 * S, fill=(255, 255, 255, 40))
        if n:
            d.rounded_rectangle([170 * S, 902 * S, (170 + max(740 * n / N, 14)) * S, 916 * S], radius=7 * S,
                                fill=YELLOW + (255,))
        p = pop(t, 1.99, 0.28)
        put(lay, what, W / 2, 1062, min(p * 1.5, 1), max(p, 0.01))
        put(lay, days, W / 2, 1176, ramp(t, 2.5, 2.72))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


def skema_rak(times=None):
    """2,60 s in the plan: clip 3,2 s"""
    bg = backdrop()
    X0, X1 = 70, 1010
    rows = [  # label, %, top y, height, lit at (None: grey, there from the start), pulses at
        ("BOTOL KOSONG", 8, 690, 66, None, None),
        ("JEPIT RAMBUT", 16, 766, 66, None, None),
        ("TOPI", 74, 842, 66, None, None),
        ("HP & DOMPET", 99, 1005, 84, 0.60, 1.26),
        ("KACAMATA", 91, 1101, 84, 1.75, None),
    ]
    head = text_sprite([("SEBERAPA SERING DITEBUS MANUSIA?", 38, WHITE, True)])
    frames = []
    sp = {}
    for name, pct, y, h, t0, t1 in rows:
        size = 40 if t0 is None else 52
        sp[name] = (text_sprite([(name, size, WHITE, True)]), text_sprite([(name, size, DARK, True)]),
                    text_sprite([(f"{pct}%", size, WHITE, True)]), text_sprite([(f"{pct}%", size, DARK, True)]))
    for i in range(round(3.2 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        put(lay, head, W / 2, 648, ramp(t, 0.0, 0.2) * 0.92)
        for k, (name, pct, y, h, t0, t1) in enumerate(rows):
            grey = t0 is None
            a = ramp(t, 0.0, 0.2) if grey else 1.0
            g0 = 0.05 + 0.08 * k if grey else t0
            u = ramp(t, g0, g0 + (0.35 if grey else 0.3))
            s = 1.0
            if not grey:
                s = 1 + 0.05 * (pop(t, t0, 0.3) - ramp(t, t0, t0 + 0.3))
                if t1 is not None:
                    s += 0.05 * (pop(t, t1, 0.3) - ramp(t, t1, t1 + 0.3))
            cy = y + h / 2
            hh = h * s
            d.rounded_rectangle([X0 * S, (cy - hh / 2) * S, X1 * S, (cy + hh / 2) * S], radius=16 * S,
                                fill=(255, 255, 255, round(26 * a)))
            if u > 0:
                x1 = X0 + max((X1 - X0) * pct / 100 * u, 16)
                col = SLATE if grey else YELLOW
                d.rounded_rectangle([X0 * S, (cy - hh / 2) * S, x1 * S, (cy + hh / 2) * S], radius=16 * S,
                                    fill=col + (round(255 * a),))
            w_lab, d_lab, w_pct, d_pct = sp[name]
            lit = (not grey) and u > 0.5
            left(d_lab if lit else w_lab, X0 + 2, cy, lay, a if grey else (1.0 if lit else 0.5), s)
            pa = ramp(t, g0 + 0.2, g0 + 0.4)
            # a lit row carries its value in dark type inside the bar's end; a grey row at the track's end
            if grey:
                right(w_pct, X1 - 2, cy, lay, pa * a, s)
            else:
                right(d_pct, X0 + (X1 - X0) * pct / 100 + 6, cy, lay, pa, s)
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
    for name in args or ["hitung", "rak"]:
        frames = {"hitung": skema_hitung, "rak": skema_rak}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
