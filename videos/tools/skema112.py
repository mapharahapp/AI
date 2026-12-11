"""Schematic animations for Titik Heran #112 ("Bob", the programmer who paid a firm in China to do his job), run in the
episode work dir.
skema_jadwal: Bob's working day as the Verizon security team listed it (Jan 2013): 09.00 Reddit and cat videos,
  11.30 lunch, 13.00 eBay, about 14.00 Facebook and LinkedIn, 16.30 the end-of-day e-mail to management, 17.00 home.
  The first two rows are there from the start (already said); the rows for "belanja online", "main Facebook" and
  "kirim laporan ke bos" pop in on those words, the report row stays lit, "pulang" closes the list on "laporan".
skema_gaji: five blocks of salary; on "seperlima" one block turns yellow and drops out of the row ("1/5 buat
  jokinya"), the other four stay ("4/5 tetap buat Bob"). No amounts: the sources differ on the dollar figure.
Rows and blocks sit between the title (y < 600) and the captions (y > 1210) and keep clear of the watermark band
(935-985).
Event times are seconds from the start of each shot, read off `render.py 112 plan`
(jadwal: belanja 0.05, main 1.28, lalu 2.09, laporan 2.56, the shot runs 3,40 s; gaji: cuma 0.06, seperlima 0.41,
gajinya 0.89, the shot runs 1,43 s).
usage: python3 skema112.py [jadwal] [gaji] [--sheet out.jpg t1,t2,...]
"""
import os
import sys

from PIL import ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put
from skema35 import sheet
from skema108 import backdrop

DARK = (18, 22, 34)


def left(sp, x, y, lay, a=1.0, scale=1.0):
    """put a 2x sprite with its left edge at x"""
    put(lay, sp, x + sp.width * scale / (2 * S), y, a, scale)


def skema_jadwal(times=None):
    """3,40 s in the plan: clip 4,0 s"""
    bg = backdrop()
    rows = [  # time, activity, top y, appears at, the row that stays lit
        ("09.00", "Reddit + video kucing", 612, -1.0, False),
        ("11.30", "makan siang", 692, -1.0, False),
        ("13.00", "belanja online (eBay)", 772, 0.05, False),
        ("14.00", "Facebook & LinkedIn", 852, 1.28, False),
        ("16.30", "kirim laporan ke bos", 1000, 2.09, True),
        ("17.00", "pulang", 1080, 2.72, False),
    ]
    RH, X0, X1, CW = 74, 70, 1010, 190
    starts = [r[3] for r in rows]
    tm_w = [text_sprite([(r[0], 46, WHITE, True)]) for r in rows]
    tm_d = [text_sprite([(r[0], 46, DARK, True)]) for r in rows]
    ac_w = [text_sprite([(r[1], 45, WHITE, True)]) for r in rows]
    ac_y = [text_sprite([(r[1], 45, YELLOW, True)]) for r in rows]
    frames = []
    for i in range(round(4.0 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        # the row being spoken: the last one that has appeared
        cur = max((k for k, s in enumerate(starts) if s >= 0 and t >= s), default=None)
        for k, (tm, act, y, t0, keep) in enumerate(rows):
            a = 1.0 if t0 < 0 else ramp(t, t0, t0 + 0.16)
            if a <= 0:
                continue
            on = (k == cur) or (keep and t >= t0)
            sc = 1.0 if t0 < 0 else max(pop(t, t0, 0.26), 0.01)
            dim = 0.62 if (t0 < 0 or not on) else 1.0
            cy = y + RH / 2
            d.rounded_rectangle([X0 * S, y * S, X1 * S, (y + RH) * S], radius=16 * S,
                                fill=(255, 255, 255, round((44 if on else 20) * a)))
            if on:
                d.rounded_rectangle([X0 * S, y * S, X1 * S, (y + RH) * S], radius=16 * S,
                                    outline=YELLOW + (round(255 * a),), width=3 * S)
            d.rounded_rectangle([(X0 + 8) * S, (y + 8) * S, (X0 + CW) * S, (y + RH - 8) * S], radius=12 * S,
                                fill=(YELLOW + (round(255 * a),)) if on else (255, 255, 255, round(46 * a)))
            put(lay, tm_d[k] if on else tm_w[k], X0 + 8 + (CW - 8) / 2, cy, a * (1.0 if on else dim), sc)
            left(ac_y[k] if (on and keep) else ac_w[k], X0 + CW - 4, cy, lay, a * dim)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


def skema_gaji(times=None):
    """1,43 s in the plan: clip 2,0 s"""
    bg = backdrop()
    BW, BH, GAP, Y0 = 160, 130, 20, 770
    xs = [100 + k * (BW + GAP) for k in range(5)]
    top0 = text_sprite([("GAJI BOB", 50, WHITE, True)])
    top1 = text_sprite([("4/5 TETAP BUAT BOB", 50, WHITE, True)])
    cut = text_sprite([("1/5 BUAT JOKINYA", 56, YELLOW, True)])
    dol_d = text_sprite([("$", 78, DARK, True)])
    frames = []
    for i in range(round(2.0 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        u = ramp(t, 0.41, 0.78)          # the fifth block leaves the row
        v = ramp(t, 0.86, 1.05)          # the label of the four that stay
        put(lay, top0, W / 2, 705, 1 - v)
        put(lay, top1, W / 2, 705, v)
        for k, x in enumerate(xs):
            last = k == 4
            y = Y0 + (250 * u if last else 0)
            col = tuple(round(255 + (c - 255) * u) for c in YELLOW) if last else WHITE
            s = 1 + 0.1 * (pop(t, 0.41, 0.3) - ramp(t, 0.41, 0.71)) if last else 1.0
            w, h = BW * s, BH * s
            cx, cy = x + BW / 2, y + BH / 2
            d.rounded_rectangle([(cx - w / 2) * S, (cy - h / 2) * S, (cx + w / 2) * S, (cy + h / 2) * S],
                                radius=18 * S, fill=col + (255,))
            put(lay, dol_d, cx, cy, 1.0, s)
        # the empty slot the fifth block leaves behind
        if u > 0:
            x = xs[4]
            d.rounded_rectangle([x * S, Y0 * S, (x + BW) * S, (Y0 + BH) * S], radius=18 * S,
                                outline=(255, 255, 255, round(110 * u)), width=3 * S)
        a = ramp(t, 0.55, 0.8)
        left(cut, xs[4] - 24 - cut.width / S, Y0 + 250 + BH / 2, lay, a, 1.0)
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
    for name in args or ["jadwal", "gaji"]:
        frames = {"jadwal": skema_jadwal, "gaji": skema_gaji}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
