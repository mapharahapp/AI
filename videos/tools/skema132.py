"""Schematic animations for Titik Heran #132 (long-tailed macaque mothers at Prang Sam Yot, Lopburi, floss with human
hair; filmed in Feb 2008, 7 mothers flossed with longer sessions, more re-insertions and more pauses when their
infants watched than when alone; the number of hairs used did not differ (Masataka et al., PLoS ONE 4(3):e4768,
2009)), run in the episode work dir.
skema_lopburi: the Buddha at Prang Sam Yot with monkeys on its lap (Pixabay 3219514, framed by prep132.py), then a map
  card of Southeast Asia (Natural Earth ne_50m_land / ne_50m_admin_0_countries in GEO, default /home/user/work/geo):
  the account's red dot falls on Lopburi, "LOPBURI" under it, Thailand lights up, a small dot on Bali ("Bali", the
  same species as the Uluwatu monkeys of #113).
skema_banding: over the darkened H2 (the mother flossing, the infant watching), two columns TANPA ANAK and ANAKNYA
  NONTON; three rows come in on the words: LEBIH LAMA (a short grey bar vs a long yellow one), DIULANG-ULANG (one
  stroke vs a back-and-forth line), BANYAK JEDA (a solid bar vs a bar broken by gaps). No numbers: the paper's tables
  are not copied, so the bars only show the direction.
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 132 plan`
(lopburi: Ini 0.05, monyet 0.31, ekor 0.58, panjang 0.83, di 1.29, Lopburi 1.41, Thailand 1.81, the shot runs 2,60 s;
banding: di 0.04, depan 0.14, anaknya 0.43, gerakannya 1.16, lebih 1.68, lama 1.99, diulang-ulang 2.69, banyak 3.73,
jeda 4.13, the shot runs 4,77 s).
usage: python3 skema132.py [lopburi] [banding] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite
from skema35 import sheet
from skema94 import push
from skema124 import map_card, dot_sprite, drop, ring_sprite, RED

LOPBURI = (100.62, 14.80)
BALI = (115.19, -8.41)
SEA = dict(w=600, h=470, lon_c=106.0, lat_c=3.5, k=17.0, box=(85, -14, 128, 22))
GREY = (175, 182, 195)


def dark(im, k):
    return Image.fromarray((np.asarray(im, np.float32) * k).astype(np.uint8))


# ---------- lopburi ----------
def skema_lopburi(times=None):
    """2,60 s in the plan: clip 2,9 s"""
    n = round(2.9 * FPS)
    photo = Image.open("img/3219514v.jpg").convert("RGB")
    args = (SEA["w"], SEA["h"], SEA["lon_c"], SEA["lat_c"], SEA["k"], SEA["box"])
    card0, (ox, oy) = map_card(*args, pin=LOPBURI)
    card1, _ = map_card(*args, hi={"Thailand"}, pin=LOPBURI)
    cx = math.cos(math.radians(SEA["lat_c"]))
    bx, by = (BALI[0] - SEA["lon_c"]) * SEA["k"] * cx, -(BALI[1] - SEA["lat_c"]) * SEA["k"]
    CX, CY = 540, 950
    label = text_sprite([("LOPBURI", 34, WHITE, True)])
    bali = text_sprite([("Bali", 26, WHITE, False)])
    dot, small = dot_sprite(14), dot_sprite(8)
    T_CARD, T_DROP, T_LAND, T_TH, T_BALI = 0.75, 1.08, 1.41, 1.81, 2.05
    frames = []
    for i in range(n):
        t = i / FPS
        k = 1.0 - 0.5 * ramp(t, T_CARD - 0.1, T_CARD + 0.25)
        im = dark(push(photo, 1.0 + 0.05 * t / 2.9), k).convert("RGBA")
        lay = layer()
        pc = pop(t, T_CARD, 0.28)
        a = min(pc * 1.5, 1)
        put(lay, card0, CX, CY, a, 0.6 + 0.4 * pc)
        put(lay, card1, CX, CY, a * ramp(t, T_TH - 0.05, T_TH + 0.2), 0.6 + 0.4 * pc)
        if t >= T_DROP:
            drop(lay, t, T_DROP, T_LAND, CX + ox, CY + oy, dot, ripples=(T_LAND + 0.5,))
        put(lay, label, CX + ox + 10, CY + oy - 46, ramp(t, T_LAND, T_LAND + 0.15))
        pb = pop(t, T_BALI, 0.25)
        if pb > 0:
            blink = 0.65 + 0.35 * math.cos((t - T_BALI) * 9)
            put(lay, glow_sprite(14, RED), CX + bx, CY + by, 0.5 * min(pb, 1) * blink)
            put(lay, small, CX + bx, CY + by, min(pb * 1.5, 1), pb)
            put(lay, bali, CX + bx + 52, CY + by, ramp(t, T_BALI + 0.1, T_BALI + 0.25))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- banding ----------
LX0, LX1, RX0, RX1 = 120, 460, 620, 960     # the two columns
ROWS = [  # label y, bar y, word time
    (800, 852, 1.68),
    (935, 990, 2.69),
    (1070, 1125, 3.73),
]


def bar(d, x0, x1, y, col, a, h=26):
    if x1 - x0 < 2:
        return
    d.rounded_rectangle([x0 * S, (y - h / 2) * S, x1 * S, (y + h / 2) * S], radius=h / 2 * S, fill=col + (int(255 * a),))


def skema_banding(times=None):
    """4,77 s in the plan: clip 5,1 s"""
    n = round(5.1 * FPS)
    bg = dark(Image.open("img/H2.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(10)), 0.3)
    head_l = text_sprite([("TANPA ANAK", 34, GREY, True)])
    head_r = text_sprite([("ANAKNYA NONTON", 34, YELLOW, True)])
    labels = [text_sprite([(s, 40, WHITE, True)]) for s in ("LEBIH LAMA", "DIULANG-ULANG", "BANYAK JEDA")]
    T_L, T_R = 0.15, 0.43
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.03 * t / 5.1).convert("RGBA")
        lay = layer()
        d = ImageDraw.Draw(lay)
        put(lay, head_l, (LX0 + LX1) / 2, 712, ramp(t, T_L, T_L + 0.2))
        put(lay, head_r, (RX0 + RX1) / 2, 712, ramp(t, T_R, T_R + 0.2))
        a_rule = ramp(t, T_L, T_L + 0.3)
        d.line([(LX0 * S, 748 * S), (LX1 * S, 748 * S)], fill=GREY + (int(150 * a_rule),), width=3 * S)
        d.line([(RX0 * S, 748 * S), (RX1 * S, 748 * S)], fill=YELLOW + (int(190 * ramp(t, T_R, T_R + 0.3)),), width=3 * S)
        for k, ((ly, y, t0), lab) in enumerate(zip(ROWS, labels)):
            if t < t0 - 0.05:
                continue
            pl = pop(t, t0 - 0.05, 0.25)
            put(lay, lab, 540, ly, min(pl * 1.5, 1), pl)
            u_l, u_r = ramp(t, t0 + 0.05, t0 + 0.4), ramp(t, t0 + 0.1, t0 + 0.75)
            if k == 0:      # longer: a short grey bar, a long yellow one
                bar(d, LX0, LX0 + 150 * u_l, y, GREY, 0.9)
                bar(d, RX0, RX0 + (RX1 - RX0) * u_r, y, YELLOW, 1.0)
            elif k == 1:    # repeated: one stroke vs a back-and-forth line
                d.line([(LX0 * S, y * S), ((LX0 + 150 * u_l) * S, y * S)], fill=GREY + (230,), width=8 * S)
                m = max(2, int(120 * u_r))
                pts = []
                for j in range(m):
                    s = j / 119
                    pts.append(((RX0 + (RX1 - RX0) * s) * S, (y + 22 * math.sin(s * 5 * 2 * math.pi)) * S))
                d.line(pts, fill=YELLOW + (255,), width=8 * S, joint="curve")
            else:           # pauses: a solid bar vs a bar broken by gaps
                bar(d, LX0, LX0 + (LX1 - LX0) * u_l, y, GREY, 0.9)
                seg, gap = 46, 24
                x = RX0
                while x < RX0 + (RX1 - RX0) * u_r:
                    bar(d, x, min(x + seg, RX0 + (RX1 - RX0) * u_r), y, YELLOW, 1.0)
                    x += seg + gap
            if k == 2 and t >= t0 + 0.4:
                put(lay, glow_sprite(60, YELLOW), (RX0 + RX1) / 2, y, 0.25 * (1 - ramp(t, t0 + 0.4, t0 + 1.0)))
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
    fns = {"lopburi": skema_lopburi, "banding": skema_banding}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
