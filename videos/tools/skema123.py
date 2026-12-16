"""Schematic maps for Titik Heran #123 (Kraken, the first Komodo dragon hatched outside Indonesia, 13 Sep 1992 at the
Smithsonian's National Zoo in Washington DC; her parents Friendty and Sobat were a 1988 gift from Indonesia), run in
the episode work dir. One Pacific-centred world map (Natural Earth ne_50m_land.geojson and, for Indonesia lit in
green, ne_50m_admin_0_countries.geojson, from github.com/nvkelso/natural-earth-vector, folder geojson/, in GEO, default
/home/user/work/geo; equirectangular): Indonesia on the left, Washington DC on the right.
skema_dc: the account's red dot falls on Washington DC and ripples, "WASHINGTON DC" and a chip "1992 · KRAKEN menetas"
  pop in; Indonesia is lit and labelled.
skema_hadiah: the DC dot is there; a red dot falls on Komodo National Park (Indonesia) on "Indonesia...", a dashed arc
  runs over the Pacific to Washington DC with a "1988" chip, then two name cards FRIENDTY and SOBAT pop in under the
  arc and SOBAT grows and lights up on "Sobat!".
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 123 plan`
(dc: yang 0.03, menetas 0.18, luar 0.89, Indonesia 1.19, the shot runs 1,87 s;
hadiah: Hadiah 0.04, Indonesia 0.68, salah 1.67, bernama 2.39, Sobat 2.83, the shot runs 3,30 s).
usage: python3 skema123.py [dc] [hadiah] [--sheet out.jpg t1,t2,...]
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
from skema120 import chip

GEO = os.environ.get("GEO", "/home/user/work/geo")
RED = (235, 50, 45)
SEA0, SEA1 = np.array([12, 36, 74]), np.array([5, 16, 38])
K, LON_C, LAT_C, YC = 5.4, 201.0, 15.0, 940          # px per degree, centre longitude (0-360), centre latitude
KOMODO = (119.5, -8.6)
DC = (-77.04, 38.9)


def P(lon, lat):
    lon = lon + 360 if lon < 0 else lon
    return 540 + (lon - LON_C) * K, YC - (lat - LAT_C) * K


def rings(path, pred=None):
    out = []
    for f in json.load(open(os.path.join(GEO, path)))["features"]:
        if pred and not pred(f["properties"]):
            continue
        g = f["geometry"]
        for poly in g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]:
            ring = poly[0]
            lo, la = [p[0] for p in ring], [p[1] for p in ring]
            if min(la) < -60 or max(la) < -40 or min(la) > 75:
                continue
            shift = 360 if max(lo) <= 0 else 0      # the Americas and the Pacific west of 180 move east of Asia
            out.append([(x + shift, y) for x, y in ring])
    return out


def base_map():
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    v = (yy / H)[..., None]
    im = Image.fromarray(np.clip(SEA0 * (1 - v) + SEA1 * v, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = layer()
    d = ImageDraw.Draw(lay)
    pt = lambda r: [((540 + (x - LON_C) * K) * S, (YC - (y - LAT_C) * K) * S) for x, y in r]
    for r in rings("ne_50m_land.geojson"):
        d.polygon(pt(r), fill=(40, 70, 52, 255), outline=(255, 255, 255, 120))
    for r in rings("ne_50m_admin_0_countries.geojson", lambda p: p.get("ADMIN") == "Indonesia"):
        d.polygon(pt(r), fill=(78, 140, 86, 255), outline=(255, 255, 255, 230))
    for x in range(0, W + 1, 135):                  # a faint grid
        d.line([(x * S, 0), (x * S, H * S)], fill=(255, 255, 255, 12), width=2 * S)
    for y in range(-45, H + 1, 135):
        d.line([(0, y * S), (W * S, y * S)], fill=(255, 255, 255, 12), width=2 * S)
    im.alpha_composite(down(lay))
    return im


def dot_sprite(r=16):
    sp = Image.new("RGBA", (6 * r * S, 6 * r * S))
    c = 3 * r * S
    ImageDraw.Draw(sp).ellipse([c - r * S, c - r * S, c + r * S, c + r * S], fill=RED + (255,),
                               outline=WHITE + (255,), width=4 * S)
    return sp


def ring_sprite(r):
    sp = Image.new("RGBA", ((2 * r + 20) * S, (2 * r + 20) * S))
    c = (r + 10) * S
    ImageDraw.Draw(sp).ellipse([c - r * S, c - r * S, c + r * S, c + r * S], outline=RED + (255,), width=5 * S)
    return sp


def drop(lay, t, t0, t1, x, y, dot):
    """a red dot that falls from 260 px above onto (x, y) between t0 and t1, bounces once and ripples"""
    if t < t0:
        return
    u = ramp(t, t0, t1)
    yy = y - 260 * (1 - u * u) if t < t1 else y - 16 * math.sin(min((t - t1) / 0.22, 1) * math.pi)
    if t >= t1:
        put(lay, glow_sprite(26, RED), x, y, 0.6)
    put(lay, dot, x, yy)
    for k0 in (t1, t1 + 0.5):
        v = (t - k0) / 0.7
        if 0 < v < 1:
            put(lay, ring_sprite(round(18 + 70 * v)), x, y, 1 - v)


def card(name, size=40):
    return chip([(name, size, YELLOW, True)])


INDO_LABEL = (250, 1010)                # in the sea right of the islands, under the arc


def skema_dc(times=None):
    """1,87 s in the plan: clip 2,2 s"""
    base = base_map()
    dot = dot_sprite()
    dx, dy = P(*DC)
    lab = text_sprite([("WASHINGTON DC", 30, WHITE, True)])
    indo = text_sprite([("INDONESIA", 30, WHITE, True)])
    kr = chip([("1992 · KRAKEN", 40, YELLOW, True), ("menetas di sini", 28, WHITE, False)])
    frames = []
    for i in range(round(2.2 * FPS)):
        t = i / FPS
        im = base.copy()
        lay = layer()
        put(lay, indo, *INDO_LABEL, ramp(t, 0.0, 0.2))
        drop(lay, t, 0.08, 0.38, dx, dy, dot)
        put(lay, lab, dx - 40, dy + 44, ramp(t, 0.38, 0.5))
        pc = pop(t, 0.6, 0.3)
        put(lay, kr, dx - 150, dy + 255, min(pc * 1.5, 1), pc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


def skema_hadiah(times=None):
    """3,30 s in the plan: clip 3,7 s"""
    base = base_map()
    dot = dot_sprite()
    dx, dy = P(*DC)
    kx, ky = P(*KOMODO)
    lab = text_sprite([("WASHINGTON DC", 30, WHITE, True)])
    indo = text_sprite([("INDONESIA", 30, WHITE, True)])
    year = chip([("1988 · HADIAH", 36, YELLOW, True)])
    friendty, sobat = card("FRIENDTY"), card("SOBAT")
    # the arc: a quadratic curve over the Pacific
    cx, cy = (kx + dx) / 2, min(ky, dy) - 230
    arc = [((1 - u) ** 2 * kx + 2 * (1 - u) * u * cx + u * u * dx, (1 - u) ** 2 * ky + 2 * (1 - u) * u * cy + u * u * dy)
           for u in np.linspace(0, 1, 120)]
    L = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(arc, arc[1:]))
    T_DROP0, T_DROP1, T_ARC0, T_ARC1, T_F, T_S, T_SOBAT = 0.4, 0.68, 0.8, 1.5, 1.65, 1.85, 2.83
    frames = []
    for i in range(round(3.7 * FPS)):
        t = i / FPS
        im = base.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        put(lay, dot, dx, dy)                                         # the DC dot from the shot before
        put(lay, lab, dx - 40, dy + 44)
        put(lay, indo, *INDO_LABEL)
        drop(lay, t, T_DROP0, T_DROP1, kx, ky, dot)
        if t >= T_ARC0:
            dashed(d, arc, WHITE + (235,), 6, upto=L * ramp(t, T_ARC0, T_ARC1))
            # an arrowhead riding the end of the arc
            k = max(1, min(len(arc) - 1, int(119 * ramp(t, T_ARC0, T_ARC1))))
            (ax, ay), (bx, by) = arc[k - 1], arc[k]
            a = math.atan2(by - ay, bx - ax)
            tip = [(bx + 18 * math.cos(a), by + 18 * math.sin(a)),
                   (bx + 14 * math.cos(a + 2.5), by + 14 * math.sin(a + 2.5)),
                   (bx + 14 * math.cos(a - 2.5), by + 14 * math.sin(a - 2.5))]
            if t < T_ARC1 + 0.1:
                d.polygon([(x * S, y * S) for x, y in tip], fill=WHITE + (255,))
        py = pop(t, 1.1, 0.3)
        put(lay, year, cx, cy + 60, min(py * 1.5, 1), py)
        pf, ps = pop(t, T_F, 0.3), pop(t, T_S, 0.3)
        grow = 1.0 + 0.3 * ramp(t, T_SOBAT, T_SOBAT + 0.18) - 0.08 * ramp(t, T_SOBAT + 0.18, T_SOBAT + 0.4)
        dim = 1.0 - 0.45 * ramp(t, T_SOBAT, T_SOBAT + 0.2)
        put(lay, friendty, 505, 1060, min(pf * 1.5, 1) * dim, pf)
        if t >= T_SOBAT:
            put(lay, glow_sprite(90, YELLOW), 850, 1060, 0.5 * ramp(t, T_SOBAT, T_SOBAT + 0.2))
        put(lay, sobat, 850, 1060, min(ps * 1.5, 1), ps * grow)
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
    for name in args or ["dc", "hadiah"]:
        frames = {"dc": skema_dc, "hadiah": skema_hadiah}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
