"""Schematic animations for Titik Heran #122 (120 runners ran a full marathon, 34 laps and 42,2 km, inside IKEA
Croydon, south London, on 13 Dec 2026), run in the episode work dir.
skema_toko: the sofa showroom (Pixabay 4864033, a real photo but not IKEA Croydon) at full width on a blurred copy of
  itself, with a slow push; a small map card of Great Britain pops in over the photo's ceiling and the account's red dot falls on Croydon (south London) and ripples on
  "Ikea!", with a "LONDON" label. The map is Natural Earth (ne_10m_land.geojson, github.com/nvkelso/natural-earth-vector,
  folder geojson/) in GEO (default /home/user/work/geo), equirectangular with a cos(lat) squeeze.
skema_putaran: over the darkened showroom, a schematic store plan: a one-way loop past KASUR, SOFA, DAPUR, GUDANG and
  KASIR (the zones the runners passed; positions are schematic, not the real floor plan); the loop draws on, a yellow
  runner dot laps it faster and faster while a counter in the middle runs 1 -> 34 and lands on "putaran".
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 122 plan`
(toko: di 0.03, dalam 0.24, toko 0.55, Ikea 0.89, the shot runs 1,47 s;
putaran: Empat 0.04, kilometer 1.01, tiga 1.91, empat 2.44, putaran 2.78, the shot runs 3,43 s).
usage: python3 skema122.py [toko] [putaran] [--sheet out.jpg t1,t2,...]
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, BOLD, MED, ramp, pop, layer, down, encode, text_sprite, put, \
    glow_sprite, chaikin, resample
from skema35 import sheet
from skema94 import push
from skema120 import chip

GEO = os.environ.get("GEO", "/home/user/work/geo")
RED = (235, 50, 45)
ORANGE = (255, 140, 30)
DARK = (18, 22, 34)
CROYDON = (-0.10, 51.37)


def showroom(k=1.0, blur=0):
    """the showroom photo (4864033, 1280 px) as a full 1080x1920 frame: the sofas and the white aisle"""
    im = Image.open("img/4864033.jpg").convert("RGB")
    box = (250, 0, 730, 853)                      # 480 px wide: the corner sofa, the red wall and the aisle
    im = im.crop(box).resize((W, round(853 * W / 480)), Image.LANCZOS)
    y0 = (im.height - H) // 2
    im = im.crop((0, y0, W, y0 + H)).filter(ImageFilter.UnsharpMask(3, 60, 2))
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    if k != 1.0:
        im = Image.fromarray((np.asarray(im).astype(np.float32) * k).astype(np.uint8))
    return im


def showroom_framed():
    """the whole showroom photo at full width (1280 -> 1080 px, no upscaling) on a blurred, darkened copy of itself,
    from y 600: sofas, the red wall and the aisle all show, the ceiling on the right is free for the map card"""
    im = Image.open("img/4864033.jpg").convert("RGB")
    fg = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    bg = im.crop((250, 0, 730, 853)).resize((W, round(853 * W / 480)), Image.LANCZOS)
    y0 = (bg.height - H) // 2
    bg = bg.crop((0, y0, W, y0 + H)).filter(ImageFilter.GaussianBlur(30))
    bg = Image.fromarray((np.asarray(bg).astype(np.float32) * 0.45).astype(np.uint8))
    m = Image.new("L", fg.size, 0)
    m.paste(255, (0, 6, W, fg.height - 6))
    bg.paste(fg, (0, 600), m.filter(ImageFilter.GaussianBlur(5)))
    return bg


def land(box):
    lon0, lat0, lon1, lat1 = box
    out = []
    for f in json.load(open(os.path.join(GEO, "ne_10m_land.geojson")))["features"]:
        g = f["geometry"]
        for poly in g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]:
            lo, la = [p[0] for p in poly[0]], [p[1] for p in poly[0]]
            if max(lo) < lon0 or min(lo) > lon1 or max(la) < lat0 or min(la) > lat1:
                continue
            out.append(poly[0])
    return out


def map_card(w=400, h=440):
    """Great Britain (and the edge of France) on a dark sea card, at 2x; returns the sprite and Croydon's 1x offset
    from the card centre"""
    lon_c, lat_c, k = -2.2, 53.6, 46.0 * w / 400     # px per degree of latitude
    cx = math.cos(math.radians(53))
    P = lambda lo, la: ((w / 2 + (lo - lon_c) * k * cx) * S, (h / 2 - (la - lat_c) * k) * S)
    sp = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    m = Image.new("L", sp.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=26 * S, fill=255)
    sea = Image.new("RGBA", sp.size, (10, 30, 62, 240))
    d = ImageDraw.Draw(sea)
    for ring in land((-11, 48, 6, 61)):
        d.polygon([P(*p) for p in ring], fill=(48, 84, 60, 255), outline=(255, 255, 255, 170))
    sp.paste(sea, (0, 0), m)
    ImageDraw.Draw(sp).rounded_rectangle([2 * S, 2 * S, w * S - 2 * S, h * S - 2 * S], radius=26 * S,
                                         outline=(255, 255, 255, 200), width=3 * S)
    x, y = P(*CROYDON)
    return sp, (x / S - w / 2, y / S - h / 2)


def ring_sprite(r):
    sp = Image.new("RGBA", ((2 * r + 20) * S, (2 * r + 20) * S))
    c = (r + 10) * S
    ImageDraw.Draw(sp).ellipse([c - r * S, c - r * S, c + r * S, c + r * S], outline=RED + (255,), width=5 * S)
    return sp


def dot_sprite(r=16):
    sp = Image.new("RGBA", (6 * r * S, 6 * r * S))
    c = 3 * r * S
    ImageDraw.Draw(sp).ellipse([c - r * S, c - r * S, c + r * S, c + r * S], fill=RED + (255,),
                               outline=WHITE + (255,), width=4 * S)
    return sp


def skema_toko(times=None):
    """1,47 s in the plan: clip 1,8 s"""
    base = showroom_framed()
    card, (ox, oy) = map_card(330, 360)
    CX, CY = 870, 820                              # card centre: over the ceiling at the photo's top right
    label = text_sprite([("LONDON", 30, WHITE, True)])
    dot = dot_sprite()
    T_CARD, T_DROP, T_LAND = 0.0, 0.12, 0.42
    frames = []
    for i in range(round(1.8 * FPS)):
        t = i / FPS
        im = push(base, 1.0 + 0.05 * t / 1.8).convert("RGBA")
        lay = layer()
        pc = pop(t, T_CARD, 0.28)
        put(lay, card, CX, CY, min(pc * 1.5, 1), 0.6 + 0.4 * pc)
        px, py = CX + ox, CY + oy
        u = ramp(t, T_DROP, T_LAND)
        if t >= T_DROP:
            yy = py - 260 * (1 - u * u) if t < T_LAND else py - 18 * math.sin(min((t - T_LAND) / 0.22, 1) * math.pi) * (t < T_LAND + 0.22)
            if t >= T_LAND:
                put(lay, glow_sprite(26, RED), px, py, 0.6)
            put(lay, dot, px, yy, 1.0)
        for k0 in (T_LAND, 0.95):                  # ripples as it lands and on "Ikea!"
            v = (t - k0) / 0.7
            if 0 < v < 1:
                put(lay, ring_sprite(round(18 + 70 * v)), px, py, 1 - v)
        put(lay, label, px, py + 44, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- putaran ----------
X0, Y0, X1, Y1 = 150, 760, 930, 1150            # the loop: a rounded rectangle, run clockwise from the top left
ZONES = [("KASUR", 245, 0), ("SOFA", 540, 0), ("DAPUR", 835, 0), ("GUDANG", 835, 1), ("KASIR", 245, 1)]


def loop_path():
    r = 70
    pts = []
    for (cx, cy, a0) in [(X1 - r, Y0 + r, -90), (X1 - r, Y1 - r, 0), (X0 + r, Y1 - r, 90), (X0 + r, Y0 + r, 180)]:
        for k in range(0, 91, 6):
            a = math.radians(a0 + k)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    pts.append(pts[0])
    p, acc = resample(pts, 3.0)
    return p, acc


def plan_base(bg):
    """the dark plan panel with its zone boxes, at 1x over bg"""
    lay = layer()
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([(X0 - 70) * S, (Y0 - 60) * S, (X1 + 70) * S, (Y1 + 50) * S], radius=30 * S,
                        fill=DARK + (215,), outline=(255, 255, 255, 110), width=3 * S)
    f = ImageFont.truetype(BOLD, 26 * S)
    for name, x, row in ZONES:
        y = Y0 + 62 if row == 0 else Y1 - 62
        d.rounded_rectangle([(x - 88) * S, (y - 28) * S, (x + 88) * S, (y + 28) * S], radius=12 * S,
                            fill=(60, 66, 82, 255), outline=(255, 255, 255, 150), width=2 * S)
        d.text((x * S, y * S), name, font=f, fill=WHITE + (235,), anchor="mm")
    im = bg.convert("RGBA")
    im.alpha_composite(down(lay))
    return im


def skema_putaran(times=None):
    """3,43 s in the plan: clip 3,8 s"""
    base = plan_base(showroom(0.32, blur=6))
    path, acc = loop_path()
    L = acc[-1]
    small = text_sprite([("PUTARAN", 30, WHITE, True)])
    nums = {}
    T_DRAW0, T_DRAW1, T_RUN0, T_RUN1 = 0.05, 0.75, 0.75, 2.78    # the counter lands on "putaran"
    trail = []
    frames = []
    for i in range(round(3.8 * FPS)):
        t = i / FPS
        im = base.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        upto = L * ramp(t, T_DRAW0, T_DRAW1)
        seg = [(x * S, y * S) for (x, y), a in zip(path, acc) if a <= upto]
        if len(seg) > 1:
            d.line(seg, fill=ORANGE + (255,), width=10 * S, joint="curve")
        # laps: slow first lap, then faster and faster; 34 complete on T_RUN1
        u = min(max((t - T_RUN0) / (T_RUN1 - T_RUN0), 0.0), 1.0)
        laps = 34 * (u ** 2.2)
        lap_no = min(34, int(laps) + 1) if t >= T_RUN0 else 0
        if t >= T_RUN0:
            pos = (laps % 1.0) * L if laps < 34 else 0.0
            j = min(range(len(acc)), key=lambda q: abs(acc[q] - pos))
            trail.append(path[j])
            if u < 1:
                for k, (tx, ty) in enumerate(trail[-6:-1]):
                    put(lay, glow_sprite(14, YELLOW), tx, ty, 0.12 * (k + 1))
            put(lay, glow_sprite(22, YELLOW), *path[j], 0.8)
            r = 14
            x, y = path[j]
            d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=YELLOW + (255,),
                      outline=WHITE + (255,), width=3 * S)
        if lap_no:
            if lap_no not in nums:
                nums[lap_no] = text_sprite([(str(lap_no), 150, YELLOW, True)])
            sc = 1.0 + 0.25 * (1 - ramp(t, T_RUN1, T_RUN1 + 0.25)) * (lap_no == 34 and t >= T_RUN1)
            put(lay, small, 540, 885, 1.0)   # label above the centre watermark (y 935-985)
            put(lay, nums[lap_no], 540, 1042, 1.0, sc)
            if lap_no == 34 and t >= T_RUN1:
                put(lay, glow_sprite(120, YELLOW), 540, 1042, 0.35 * (1 - ramp(t, T_RUN1, T_RUN1 + 0.6)))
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
    for name in args or ["toko", "putaran"]:
        frames = {"toko": skema_toko, "putaran": skema_putaran}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
