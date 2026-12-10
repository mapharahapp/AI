"""Schematic animation for Titik Heran #110 (Walter Arnold, the first speeding ticket on record), run in the episode
work dir.
skema_batas: three speed bars on one scale (0-15 km/jam, 48 px per km/jam): ARNOLD grows to 13 km/jam (8 mph) on
  "Batas"; on "kecepatannya?" the limit's row shows a red "?"; on "Cuma" the red bar fills to 3 km/jam (the 1865
  Locomotive Act's 2 mph in towns), its value pops on "tiga"; then ORANG JALAN KAKI, ±5 km/jam, a typical walking
  pace. A note under the captions converts the miles. The rows sit between the title (y < 700) and the captions
  (y > 1210) and keep clear of the watermark band (935-985).
Event times are seconds from the start of the shot, read off `render.py 110 plan`
(Batas 0.04, kecepatannya 0.38, Cuma 1.43, tiga 1.81, jam 2.97; the shot runs 3,53 s).
usage: python3 skema110.py [batas] [--sheet out.jpg t1,t2,...]
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put
from skema35 import sheet
from skema108 import backdrop

RED = (235, 50, 45)
X0, PX = 100, 48          # bar start (1x) and px per km/jam
BAR_H = 52


def left(sp, x, y, lay, a=1.0, scale=1.0):
    """put a 2x sprite with its left edge at x"""
    put(lay, sp, x + sp.width * scale / (2 * S), y, a, scale)


def skema_batas(times=None):
    """3,53 s in the plan: clip 4,0 s"""
    bg = backdrop()
    rows = [  # label, km/jam, colour, label y, bar y, bar start, bar end, value text, value pop
        ("ARNOLD", 13, YELLOW, 745, 797, 0.04, 0.6, "13 km/jam", 0.5),
        ("BATAS DALAM KOTA (UU 1865)", 3, RED, 852, 903, 1.43, 1.85, "3 km/jam", 1.81),
        ("ORANG JALAN KAKI", 5, WHITE, 1022, 1074, 2.45, 2.9, "±5 km/jam", 2.85),
    ]
    labs = [text_sprite([(r[0], 40, WHITE, True)]) for r in rows]
    vals = [text_sprite([(r[7], 54, r[2], True)]) for r in rows]
    qm = text_sprite([("?", 64, RED, True)])
    note = text_sprite([("8 mil/jam ≈ 13 km/jam · 2 mil/jam ≈ 3 km/jam", 30, (225, 225, 225), True)])
    lab_t = [0.0, 0.38, 2.4]
    frames = []
    for i in range(round(4.0 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        for k, (name, v, col, ly, by, t0, t1, _, tv) in enumerate(rows):
            a = ramp(t, lab_t[k], lab_t[k] + 0.22)
            if a <= 0:
                continue
            left(labs[k], X0 - 20, ly, lay, a)
            # the empty track (the full scale), then the bar
            d.rounded_rectangle([X0 * S, (by - BAR_H / 2) * S, (X0 + 15 * PX) * S, (by + BAR_H / 2) * S],
                                radius=10 * S, fill=(255, 255, 255, round(26 * a)))
            u = ramp(t, t0, t1)
            if u > 0:
                x1 = X0 + max(v * PX * u, 14)
                d.rounded_rectangle([X0 * S, (by - BAR_H / 2) * S, x1 * S, (by + BAR_H / 2) * S], radius=10 * S,
                                    fill=col + (255,))
                p = pop(t, tv, 0.28)
                left(vals[k], X0 + v * PX + 6, by, lay, min(p * 1.5, 1), max(p, 0.01))
            if k == 1:   # the "?" waits in the empty limit row until "Cuma"
                put(lay, qm, X0 + 60, by, ramp(t, 0.38, 0.55) * (1 - ramp(t, 1.38, 1.5)), pop(t, 0.38, 0.3))
        put(lay, note, W / 2, 1530, ramp(t, 0.3, 0.6) * 0.95)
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
    for name in args or ["batas"]:
        frames = {"batas": skema_batas}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
