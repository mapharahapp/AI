"""Schematic animations for Titik Heran #133 (the great hornbill, Buceros bicornis: the female walls herself into a tree
hole with her own droppings and her mate's, moults all her flight feathers, sits 38-40 days on 1-2 eggs and stays on
after they hatch, more than 2 months in all, while the male passes every meal through the slit; in Indonesia it lives
only in Sumatra (ADW; Kemp 1995)), run in the episode work dir.
skema_sumatra: a wild great hornbill on a treetop (Pixabay video 214669, portrait), then a map card of Indonesia
  (Natural Earth ne_50m_land / ne_50m_admin_0_countries in GEO, default /home/user/work/geo): Indonesia lit, the
  account's red dot falls on Sumatra, the island lights up and "SUMATRA" appears.
skema_sarang: the front of a tree trunk with a hole; a drawn female hornbill sits on two eggs inside; on "pintunya" the
  hole is plastered shut from the rim inward ("tembok kotoran") until only a slit is left, which glows on "celah".
skema_bulan: two month grids (BULAN 1, BULAN 2) fill day by day, then a third "+" grid keeps going (more than 2 months;
  no exact day count is claimed), then the slit again with three fruits passed in one after another.
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 133 plan`
(sumatra: Ini 0.03, rangkong 0.27, papan 0.65, penghuni 1.35, hutan 1.75, Sumatra 2.01, the shot runs 2,90 s;
sarang: Betinanya 0.03, mengeram 0.55, di 1.03, lubang 1.13, pohon 1.45, pintunya 2.13, tinggal 2.61, celah 2.91,
sempit 3.17, the shot runs 4,00 s; bulan: Lebih 0.03, dari 0.47, dua 0.69, bulan 0.91, semua 1.57, makanannya 2.07,
the shot runs 2,57 s).
usage: python3 skema133.py [sumatra] [sarang] [bulan] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite
from skema35 import sheet
from skema94 import push
from skema124 import map_card, dot_sprite, drop, features, vstream, RED

SUMATRA_PIN = (101.3, 0.2)
IDN = dict(w=640, h=380, lon_c=117.5, lat_c=-2.5, k=13.0, box=(93, -14, 143, 9))
BARK = (92, 64, 44)
MUD = (122, 92, 64)
CAVITY = (26, 18, 13)


def dark(im, k):
    return Image.fromarray((np.asarray(im, np.float32) * k).astype(np.uint8))


# ---------- sumatra ----------
def sumatra_sprite(w, h, lon_c, lat_c, k):
    """Sumatra (the land rings inside lon 95-106.5, lat -6.5-6) lit, as a card-sized overlay"""
    cx = math.cos(math.radians(lat_c))
    P = lambda lo, la: ((w / 2 + (lo - lon_c) * k * cx) * S, (h / 2 - (la - lat_c) * k) * S)
    sp = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    for ring in features("ne_50m_land.geojson", box=(95, -6.5, 106.5, 6)):
        lo, la = [p[0] for p in ring], [p[1] for p in ring]
        if min(lo) >= 95 and max(lo) <= 106.5 and min(la) >= -6.5 and max(la) <= 6:
            d.polygon([P(*p) for p in ring], fill=(126, 190, 120, 255), outline=(255, 255, 255, 235))
    return sp


def skema_sumatra(times=None):
    """2,90 s in the plan: clip 3,2 s"""
    n = round(3.2 * FPS)
    vid = vstream("clips/214669.mp4", 1.0, n, 0, 1080, 1920)
    args = (IDN["w"], IDN["h"], IDN["lon_c"], IDN["lat_c"], IDN["k"], IDN["box"])
    card, (ox, oy) = map_card(*args, hi={"Indonesia"}, pin=SUMATRA_PIN)
    lit = sumatra_sprite(IDN["w"], IDN["h"], IDN["lon_c"], IDN["lat_c"], IDN["k"])
    CX, CY = 540, 950
    label = text_sprite([("SUMATRA", 34, WHITE, True)])
    dot = dot_sprite(14)
    T_CARD, T_DROP, T_LAND = 1.30, 1.66, 2.01
    frames = []
    for i in range(n):
        t = i / FPS
        k = 1.0 - 0.5 * ramp(t, T_CARD - 0.1, T_CARD + 0.25)
        im = dark(push(vid[i], 1.0 + 0.06 * t / 3.2), k).convert("RGBA")
        lay = layer()
        pc = pop(t, T_CARD, 0.28)
        if pc > 0:
            a = min(pc * 1.5, 1)
            put(lay, card, CX, CY, a, 0.6 + 0.4 * pc)
            put(lay, lit, CX, CY, a * ramp(t, T_LAND - 0.05, T_LAND + 0.2), 0.6 + 0.4 * pc)
        if t >= T_DROP:
            drop(lay, t, T_DROP, T_LAND, CX + ox, CY + oy, dot, ripples=(T_LAND + 0.5,))
        put(lay, label, CX + ox + 6, CY + oy - 46, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- sarang ----------
HX, HY, HA, HB = 540, 960, 118, 150      # the hole: centre and half-axes (1x)
TX0, TX1, TY0, TY1 = 320, 760, 640, 1270  # the trunk


def ell(cx, cy, a, b):
    return [(cx - a) * S, (cy - b) * S, (cx + a) * S, (cy + b) * S]


def hornbill(d, cx, cy, s=1.0, alpha=255, eggs=True):
    """a drawn great hornbill in profile, facing right, (cx, cy) the body centre, 1x units scaled by s"""
    def P(x, y):
        return ((cx + x * s) * S, (cy + y * s) * S)

    def E(x, y, a, b, col):
        d.ellipse([P(x - a, y - b), P(x + a, y + b)], fill=col + (alpha,))
    if eggs:
        E(-30, 46, 17, 13, (244, 240, 228))
        E(6, 50, 17, 13, (236, 232, 218))
    d.polygon([P(-58, 0), P(-118, 34), P(-110, 50), P(-48, 22)], fill=(245, 245, 240, alpha))   # tail
    d.polygon([P(-92, 26), P(-104, 36), P(-100, 44), P(-86, 33)], fill=(20, 20, 22, alpha))     # tail band
    E(-8, 12, 58, 36, (20, 20, 22))                                                               # body
    d.polygon([P(-52, 4), P(-8, -6), P(30, 6), P(-30, 18)], fill=(236, 214, 120, alpha))          # wing bar
    E(30, -22, 21, 30, (238, 214, 112))                                                           # neck
    E(44, -48, 20, 18, (20, 20, 22))                                                              # head
    d.polygon([P(54, -56), P(100, -48), P(134, -24), P(120, -26), P(90, -36), P(56, -40)],
              fill=(250, 196, 40, alpha))                                                         # bill
    d.polygon([P(44, -64), P(60, -76), P(106, -70), P(110, -60), P(58, -56)],
              fill=(246, 170, 30, alpha))                                                         # casque
    E(46, -50, 5, 5, (214, 236, 244))                                                             # pale eye (female)


def bark_layer():
    """the trunk front, with soft top and bottom edges and a few bark lines (2x RGBA)"""
    rnd = random.Random(133)
    sp = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([TX0 * S, TY0 * S, TX1 * S, TY1 * S], radius=30 * S, fill=BARK + (255,))
    for _ in range(26):
        x = rnd.uniform(TX0 + 18, TX1 - 18)
        y0 = rnd.uniform(TY0, TY1 - 120)
        d.line([(x * S, y0 * S), ((x + rnd.uniform(-8, 8)) * S, (y0 + rnd.uniform(60, 200)) * S)],
               fill=(70, 48, 33, 255), width=rnd.randint(3, 6) * S)
    d.ellipse(ell(HX, HY, HA + 16, HB + 16), fill=(112, 80, 56, 255))      # the rim
    a = np.asarray(sp).copy()
    y = np.arange(H * S)[:, None] / S
    fade = np.clip((y - TY0) / 90, 0, 1) * np.clip((TY1 - y) / 90, 0, 1)
    a[..., 3] = (a[..., 3] * fade).astype(np.uint8)
    return Image.fromarray(a)


def mud_layer():
    """the plaster of droppings filling the hole, dabbed texture (2x RGBA, hole area only)"""
    rnd = random.Random(7)
    sp = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.ellipse(ell(HX, HY, HA + 2, HB + 2), fill=MUD + (255,))
    for _ in range(170):
        r = rnd.uniform(6, 15)
        ang, rr = rnd.uniform(0, 2 * math.pi), math.sqrt(rnd.random())
        x, y = HX + HA * rr * math.cos(ang), HY + HB * rr * math.sin(ang)
        c = rnd.choice([(100, 74, 50), (140, 108, 76), (110, 84, 58), (86, 64, 44)])
        d.ellipse(ell(x, y, r, r * 0.8), fill=c + (255,))
    m = Image.new("L", sp.size, 0)
    ImageDraw.Draw(m).ellipse(ell(HX, HY, HA, HB), fill=255)
    out = Image.new("RGBA", sp.size, (0, 0, 0, 0))
    out.paste(sp, (0, 0), m)
    return out


def skema_sarang(times=None):
    """4,00 s in the plan: clip 4,3 s"""
    n = round(4.3 * FPS)
    bg = dark(Image.open("img/H1.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(12)), 0.3)
    trunk, mud = bark_layer(), mud_layer()
    tag = text_sprite([("tembok kotoran", 32, WHITE, True)])
    T_TRUNK, T_BIRD, T_WALL, T_SLIT, T_SEMPIT = 0.03, 0.55, 2.13, 2.91, 3.17
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.03 * t / 4.3).convert("RGBA")
        lay = layer()
        pt = pop(t, T_TRUNK, 0.3)
        # the open part of the hole shrinks to a slit between "pintunya" and "celah"
        u = ramp(t, T_WALL, T_SLIT)
        a_open, b_open = HA + (9 - HA) * u, HB + (70 - HB) * u
        cav = layer()
        dc = ImageDraw.Draw(cav)
        dc.ellipse(ell(HX, HY, HA, HB), fill=CAVITY + (255,))
        pb = pop(t, T_BIRD, 0.3)
        if pb > 0:
            hornbill(dc, HX - 26, HY + 50 + 30 * (1 - min(pb, 1)), 0.95, int(255 * min(pb * 1.5, 1)))
        m = Image.new("L", cav.size, 0)
        ImageDraw.Draw(m).ellipse(ell(HX, HY, a_open, b_open), fill=255)
        if pt > 0:
            sc = 0.85 + 0.15 * pt
            a = min(pt * 1.5, 1)
            lay2 = layer()
            lay2.alpha_composite(trunk)
            lay2.alpha_composite(mud)
            hole = Image.new("RGBA", cav.size, (0, 0, 0, 0))
            hole.paste(cav, (0, 0), m)
            lay2.alpha_composite(hole)
            if t >= T_SLIT:
                g = 0.7 * (1 - ramp(t, T_SEMPIT + 0.2, T_SEMPIT + 0.9)) + 0.25
                gl = layer()
                ImageDraw.Draw(gl).ellipse(ell(HX, HY, 14, 76), fill=YELLOW + (int(255 * g),))
                gl = gl.filter(ImageFilter.GaussianBlur(10 * S))
                lay2.alpha_composite(gl)
                d2 = ImageDraw.Draw(lay2)
                d2.ellipse(ell(HX, HY, a_open, b_open), outline=YELLOW + (int(255 * min(1, g + 0.3)),), width=4 * S)
            small = down(lay2)
            if sc != 1 or a != 1:
                small = small.resize((round(W * sc), round(H * sc)), Image.LANCZOS)
                arr = np.asarray(small).copy()
                arr[..., 3] = (arr[..., 3] * a).astype(np.uint8)
                small = Image.fromarray(arr)
                ox, oy = round(HX - HX * sc), round(HY - HY * sc)
                tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                tmp.alpha_composite(small, (ox, oy))
                small = tmp
            im.alpha_composite(small)
        # the plaster label, on its own layer so it stays sharp
        pl = ramp(t, T_WALL + 0.15, T_WALL + 0.35)
        if pl > 0:
            d = ImageDraw.Draw(lay)
            d.line([((HX + 70) * S, (HY + 95) * S), (868 * S, 1132 * S)], fill=WHITE + (int(220 * pl),), width=3 * S)
            d.ellipse(ell(HX + 70, HY + 95, 6, 6), fill=WHITE + (int(255 * pl),))
            put(lay, tag, 880, 1160, pl)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- bulan ----------
GX = (150, 470)            # left edges of the two month grids
GY, CELL, GAP = 770, 34, 6  # grid top, cell, gap (7 x 5 cells, 30 days shown each)
PX, PY = 790, 770          # the "+" grid (3 x 5)


def skema_bulan(times=None):
    """2,57 s in the plan: clip 2,9 s"""
    n = round(2.9 * FPS)
    bg = dark(Image.open("img/H3.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(12)), 0.3)
    heads = [text_sprite([(s, 30, WHITE, True)]) for s in ("BULAN 1", "BULAN 2")]
    plus = text_sprite([("+", 48, YELLOW, True)])
    fruit = Image.new("RGBA", (52 * S, 52 * S), (0, 0, 0, 0))
    ImageDraw.Draw(fruit).ellipse([4 * S, 4 * S, 48 * S, 48 * S], fill=(222, 70, 40, 255), outline=(255, 200, 130, 255),
                                  width=3 * S)
    wall = layer()                       # trunk, plaster and the glowing slit, drawn once
    wall.alpha_composite(bark_layer())
    wall.alpha_composite(mud_layer())
    dw = ImageDraw.Draw(wall)
    gl = layer()
    ImageDraw.Draw(gl).ellipse(ell(HX, HY, 14, 76), fill=YELLOW + (110,))
    wall.alpha_composite(gl.filter(ImageFilter.GaussianBlur(10 * S)))
    dw.ellipse(ell(HX, HY, 9, 70), fill=CAVITY + (255,), outline=YELLOW + (200,), width=4 * S)
    wall = down(wall)
    T0, T1, TP0, TP1, T_SLIT, T_FOOD = 0.05, 1.05, 1.05, 1.5, 1.52, 1.62
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.03 * t / 2.9).convert("RGBA")
        lay = layer()
        d = ImageDraw.Draw(lay)
        g_out = 1 - ramp(t, T_SLIT - 0.05, T_SLIT + 0.2)   # the grids leave when the slit comes
        days = 60 * ramp(t, T0, T1)
        for g, x0 in enumerate(GX):
            put(lay, heads[g], x0 + (7 * (CELL + GAP) - GAP) / 2, GY - 34, g_out * ramp(t, T0 + g * 0.45, T0 + g * 0.45 + 0.15))
            for j in range(35):
                r, c = divmod(j, 7)
                x, y = x0 + c * (CELL + GAP), GY + r * (CELL + GAP)
                day = g * 30 + j
                if j >= 30:
                    continue
                on = days > day
                col = (YELLOW + (int(255 * g_out),)) if on else ((255, 255, 255, int(55 * g_out)))
                d.rounded_rectangle([x * S, y * S, (x + CELL) * S, (y + CELL) * S], radius=6 * S, fill=col)
        # the "+" grid: more days keep coming, blinking at the end
        pp = ramp(t, TP0, TP1)
        put(lay, plus, PX + (3 * (CELL + GAP) - GAP) / 2, GY - 34, g_out * ramp(t, TP0 - 0.1, TP0 + 0.05))
        for j in range(15):
            r, c = divmod(j, 3)
            x, y = PX + c * (CELL + GAP), GY + r * (CELL + GAP)
            on = pp * 15 > j
            a = g_out * (1.0 if on else 0.2)
            if t > TP0 - 0.1:
                d.rounded_rectangle([x * S, y * S, (x + CELL) * S, (y + CELL) * S], radius=6 * S,
                                    fill=(YELLOW if on else (255, 255, 255)) + (int(255 * a * (1 if on else 0.3)),))
        # the sealed hole of skema_sarang again, and three fruits passed in through the slit
        ps = pop(t, T_SLIT, 0.3)
        if ps > 0:
            sc, a = 0.85 + 0.15 * ps, min(ps * 1.5, 1)
            fr = wall.resize((round(W * sc), round(H * sc)), Image.LANCZOS) if sc != 1 else wall
            arr = np.asarray(fr).copy()
            arr[..., 3] = (arr[..., 3] * a).astype(np.uint8)
            tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            tmp.alpha_composite(Image.fromarray(arr), (round(HX - HX * sc), round(HY - HY * sc)))
            im.alpha_composite(tmp)
            for k in range(3):
                tf = T_FOOD + k * 0.36
                v = ramp(t, tf, tf + 0.34)
                if t < tf or v >= 1:
                    continue
                fx, fy = HX + 380 - 380 * v, HY - 36 + 36 * k
                put(lay, fruit, fx, fy - 40 * math.sin(v * math.pi) * 0.5, a * (1 - ramp(t, tf + 0.28, tf + 0.34)),
                    1 - 0.4 * ramp(t, tf + 0.2, tf + 0.34))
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
    fns = {"sumatra": skema_sumatra, "sarang": skema_sarang, "bulan": skema_bulan}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
