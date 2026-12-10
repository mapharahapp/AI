"""Schematic animations for Titik Heran #111 (Ratu, the Sumatran rhino taken for a babi ngepet), run in the episode
work dir.
skema_langka: a class roll of 40 rhino icons (8 x 5) pops in row by row on "salah satu hewan"; on "langka" the roll
  dims and "±34-47" pops over it with "EKOR TERSISA DI ALAM"; on "dunia!" a note: "kira-kira sebanyak murid satu
  kelas" (the mirror for the viewer). Under the captions the source: the IUCN SSC Asian Rhino Specialist Group's
  estimate (34-47 Sumatran rhinos in the wild), as earth.com quoted it (Oct 2026). 40 icons stand for "about one
  class", not for an exact count.
skema_peta: a Pacific-centred world map from Natural Earth (ne_50m_land.geojson in GEO, default /home/user/work/geo;
  the Americas shifted by 360 degrees, equirectangular): a yellow WAY KAMBAS pin in Lampung on "Jodohnya"; a white
  CINCINNATI pin in Ohio on "didatangkan"; a dashed arc draws from Cincinnati to Way Kambas with a dot running along
  it, "AMERIKA SERIKAT" pops under the pin on "Amerika:", and Way Kambas pings when the dot lands. A route sketch, not Andalas's real
  flight path (he came by plane in 2007); the note gives the straight-line distance (±16.000 km, haversine).
Event times are seconds from the start of each shot, read off `render.py 111 plan`
(langka: salah 0.03, hewan 0.42, paling 0.80, langka 1.19, dunia 1.69, shot 2,33 s;
 peta: Jodohnya 0.04, didatangkan 0.81, dari 1.42, Amerika 1.62, shot 2,70 s).
usage: python3 skema111.py [langka|peta] [--sheet out.jpg t1,t2,...]
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite, dashed
from skema35 import sheet
from skema108 import backdrop
from skema102 import sea, pin_sprite, ring_sprite, RED, LAND, LAND_LIT

GEO = os.environ.get("GEO", "/home/user/work/geo")


# ---------- langka ----------
def rhino_icon(w=96, col=(236, 232, 224)):
    """a side-on rhino silhouette facing right (2x sprite), drawn on a 100 x 60 unit box"""
    k = w * S / 100
    sp = Image.new("RGBA", (round(104 * k), round(62 * k)))
    d = ImageDraw.Draw(sp)
    f = col + (255,)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    d.ellipse(P([(8, 14), (72, 46)]), fill=f)                                         # body
    d.polygon(P([(62, 18), (82, 20), (95, 32), (93, 41), (78, 44), (64, 40)]), fill=f)  # head
    d.polygon(P([(88, 30), (98, 12), (96, 33)]), fill=f)                              # front horn
    d.polygon(P([(80, 25), (85, 15), (87, 26)]), fill=f)                              # back horn
    d.polygon(P([(66, 21), (69, 11), (73, 20)]), fill=f)                              # ear
    for x in (16, 29, 50, 61):                                                          # legs
        d.rounded_rectangle(P([(x, 38), (x + 9, 57)]), radius=2 * k, fill=f)
    d.line(P([(10, 27), (4, 37)]), fill=f, width=round(3 * k))                         # tail
    return sp


def skema_langka(times=None):
    """2,33 s in the plan: clip 2,8 s"""
    bg = backdrop()
    icon = rhino_icon()
    cols, rows, cw, rh, x0, y0 = 8, 5, 118, 82, 540 - 3.5 * 118, 760
    count = text_sprite([("±34–47", 150, YELLOW, True)])
    ekor = text_sprite([("EKOR TERSISA DI ALAM", 48, WHITE, True)])
    kelas = text_sprite([("kira-kira sebanyak murid satu kelas", 40, WHITE, True)])
    src = text_sprite([("perkiraan IUCN SSC AsRSG, dikutip earth.com (Okt 2026)", 28, (220, 220, 220), True)])
    frames = []
    for i in range(round(2.8 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        dimk = 1 - 0.72 * ramp(t, 1.15, 1.4)
        for r in range(rows):
            for c in range(cols):
                t0 = 0.05 + 0.16 * r + 0.02 * c
                p = pop(t, t0, 0.25)
                put(lay, icon, x0 + c * cw, y0 + r * rh, min(p * 1.5, 1) * dimk, max(p, 0.01) * 0.9)
        p = pop(t, 1.19, 0.3)
        put(lay, count, W / 2, 880, min(p * 1.5, 1), max(p, 0.01))
        p = pop(t, 1.32, 0.28)
        put(lay, ekor, W / 2, 1012, min(p * 1.5, 1), max(p, 0.01))
        put(lay, kelas, W / 2, 1100, ramp(t, 1.69, 1.9))
        put(lay, src, W / 2, 1530, ramp(t, 0.2, 0.5) * 0.95)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- peta ----------
LONC, LATC, K, YC = 190.5, 17.0, 5.2, 930
WK = (105.78, -4.93)          # Way Kambas, Lampung Timur
CIN = (-84.51 + 360, 39.10)   # Cincinnati, Ohio (shifted to the Pacific-centred map)


def P(lon, lat):
    return W / 2 + (lon - LONC) * K, YC - (lat - LATC) * K


def world():
    """the map as a 1x RGBA image (drawn at 2x): sea, land (the Americas shifted east by 360 degrees), faint grid;
    the United States' main body a little lighter"""
    im = sea()
    d = ImageDraw.Draw(im)
    for f in json.load(open(os.path.join(GEO, "ne_50m_land.geojson")))["features"]:
        g = f["geometry"]
        for poly in g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]:
            ring = poly[0]
            lo = [p[0] for p in ring]
            shift = 360 if (min(lo) + max(lo)) / 2 < -20 else 0
            pts = [P(x + shift, y) for x, y in ring]
            if max(p[0] for p in pts) < -20 or min(p[0] for p in pts) > W + 20:
                continue
            d.polygon([(x * S, y * S) for x, y in pts], fill=LAND + (255,), outline=(255, 255, 255, 150), width=2 * S)
    gr = Image.new("RGBA", im.size)
    dg = ImageDraw.Draw(gr)
    for x in range(0, W + 1, 135):
        dg.line([(x * S, 0), (x * S, H * S)], fill=(255, 255, 255, 14), width=2 * S)
    for y in range(-45, H + 1, 135):
        dg.line([(0, y * S), (W * S, y * S)], fill=(255, 255, 255, 14), width=2 * S)
    im.alpha_composite(gr)
    return im.resize((W, H), Image.LANCZOS)


def arc_pts(n=120, bulge=170):
    """a quadratic curve from Cincinnati to Way Kambas, bowed upward (north) over the Pacific"""
    (x0, y0), (x1, y1) = P(*CIN), P(*WK)
    cx, cy = (x0 + x1) / 2, min(y0, y1) - bulge
    return [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy + u * u * y1)
            for u in (k / n for k in range(n + 1))]


def skema_peta(times=None):
    """2,70 s in the plan: clip 3,2 s"""
    base = world()
    arc = arc_pts()
    pin_wk, pin_cin = pin_sprite(17, YELLOW), pin_sprite(15, WHITE)
    lab_wk = text_sprite([("WAY KAMBAS", 40, YELLOW, True), ("Lampung", 30, WHITE, True)])
    lab_cin = text_sprite([("CINCINNATI", 36, WHITE, True)])
    amerika = text_sprite([("AMERIKA SERIKAT", 40, YELLOW, True)])
    note = text_sprite([("jarak garis lurus ±16.000 km · rute digambar kasar", 28, (220, 220, 220), True)])
    dot = glow_sprite(14, YELLOW)
    seg = [math.dist(a, b) for a, b in zip(arc, arc[1:])]
    total = sum(seg)
    frames = []
    for i in range(round(3.2 * FPS)):
        t = i / FPS
        im = base.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        u = ramp(t, 0.95, 2.15)
        if u > 0:
            dashed(d, arc, YELLOW + (235,), 6, dash=22, gap=14, upto=u * total)
            acc, k = 0.0, 0
            while k < len(seg) and acc + seg[k] < u * total:
                acc += seg[k]; k += 1
            if u < 1:
                put(lay, dot, *arc[min(k, len(arc) - 1)], 1.0)
        x, y = P(*WK)
        p = pop(t, 0.04, 0.3)
        put(lay, pin_wk, x, y - 4, min(p * 1.5, 1), max(p, 0.01))
        put(lay, lab_wk, x + 92, y + 70, ramp(t, 0.12, 0.35))
        for t0 in (0.04, 2.15, 2.5):
            v = (t - t0) / 0.6
            if 0 < v < 1:
                put(lay, ring_sprite(round(18 + 80 * v), YELLOW), x, y, 1 - v)
        cx, cy = P(*CIN)
        p = pop(t, 0.81, 0.3)
        put(lay, pin_cin, cx, cy - 4, min(p * 1.5, 1), max(p, 0.01))
        put(lay, lab_cin, cx - 90, cy + 54, ramp(t, 0.9, 1.1))
        p = pop(t, 1.62, 0.3)
        put(lay, amerika, cx - 160, cy + 102, min(p * 1.5, 1), max(p, 0.01))
        put(lay, note, W / 2, 1530, ramp(t, 0.3, 0.6) * 0.95)
        frame = im.copy()
        frame.alpha_composite(down(lay))
        z = 1.0 + 0.05 * t / 3.2
        w, h = W / z, H / z
        y0 = YC - YC / z
        frame = frame.transform((W, H), Image.EXTENT, ((W - w) / 2, y0, (W + w) / 2, y0 + h), Image.BICUBIC)
        frames.append(frame.convert("RGB"))
    return frames


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    for name in args or ["langka", "peta"]:
        frames = {"langka": skema_langka, "peta": skema_peta}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
