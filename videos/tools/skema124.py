"""Schematic animations for Titik Heran #124 (the first modern barcode scan: 26 Jun 1974 at 08.01, Marsh Supermarket in
Troy, Ohio, a 10-pack of Juicy Fruit gum; the idea began in 1949 as four fingers drawn through Miami beach sand; more than
6 billion scans a day now (GS1); the patent sold to Philco in 1952 for 15,000 dollars), run in the episode work dir.
skema_troy: the gloved hand with a handheld scanner (Pixabay 5983140, a real photo, not Ohio 1974) at full width on a
  blurred copy of itself; a small map card of the United States pops in over the photo's blurred top right and the
  account's red dot falls on Troy, Ohio and ripples, "TROY, OHIO" under it. The map is Natural Earth
  (ne_50m_land.geojson, ne_50m_admin_0_countries.geojson and ne_50m_admin_1_states_provinces.geojson,
  github.com/nvkelso/natural-earth-vector, folder geojson/) in GEO (default /home/user/work/geo), equirectangular with
  a cos(lat) squeeze; Ohio is drawn a shade lighter.
skema_tahun: over the 1950s workbench (H2, darkened and blurred), a year counter runs 1949 -> 1974 while a dot runs a
  timeline with three stops: 1949 pasir Miami, 1960 laser, 1974 kasir Ohio (the 1974 stop turns red as it lands).
skema_miliar: over the busy checkouts (Pixabay 159164, darkened, continuing where its shot left off) a counter runs
  0 -> 6.000.000.000 and a chip "scan barcode / hari" pops in.
skema_paten: hands counting dollar bundles (Pixabay 50628) and a red "TERJUAL" stamp that slams down on "laku".
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 124 plan`
(troy: barkod 0.05, modern 0.39, pertama 0.74, the shot runs 1,93 s;
tahun: Dua 0.03, puluh 0.27, lima 0.51, tahun 0.82, menunggu 1.08, the shot runs 1,87 s;
miliar: enam 0.03, miliar 0.35, kali 0.70, sehari 0.94, the shot runs 1,73 s;
paten: patennya 0.05, cuma 0.66, laku 0.92, lima 1.14, dolar 1.87, the shot runs 2,70 s).
usage: python3 skema124.py [troy] [tahun] [miliar] [paten] [--sheet out.jpg t1,t2,...]
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite
from skema35 import sheet
from skema94 import push, stamp_sprite, slam, shake
from skema120 import chip

GEO = os.environ.get("GEO", "/home/user/work/geo")
RED = (235, 50, 45)
TROY = (-84.20, 40.04)


# ---------- shared (skema125.py imports these) ----------
def vstream(path, ss, n, x0, w, h, k=1.0, blur=0):
    """n frames of a clip from ss: a w x h cut from x0, scaled to 1080x1920, darkened by k and blurred, as RGB images"""
    vf = f"fps={FPS},crop={w}:{h}:{x0}:0,scale={W}:{H}:flags=lanczos"
    if blur:
        vf += f",gblur=sigma={blur}"
    if k != 1.0:
        vf += f",colorchannelmixer=rr={k}:gg={k}:bb={k}"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", path, "-vf", vf, "-frames:v", str(n),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = []
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        out.append(Image.frombytes("RGB", (W, H), b))
    p.stdout.close()
    p.wait()
    while len(out) < n:                       # a clip that runs out holds its last frame
        out.append(out[-1])
    return out


def framed(path, y0, k_bg=0.45, sharpen=True):
    """a landscape photo at full width (no upscaling past 1080) from y0, on a blurred, darkened copy of itself"""
    im = Image.open(path).convert("RGB")
    fg = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    if sharpen:
        fg = fg.filter(ImageFilter.UnsharpMask(2, 40, 2))
    s = max(W / im.width, H / im.height)
    bg = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    bx = (bg.width - W) // 2
    bg = bg.crop((bx, 0, bx + W, H)).filter(ImageFilter.GaussianBlur(30))
    bg = Image.fromarray((np.asarray(bg, np.float32) * k_bg).astype(np.uint8))
    m = Image.new("L", fg.size, 0)
    m.paste(255, (0, 6, W, fg.height - 6))
    bg.paste(fg, (0, y0), m.filter(ImageFilter.GaussianBlur(5)))
    return bg


def features(path, pred=None, box=None):
    """outer rings of a Natural Earth layer, optionally filtered by properties and by a lon/lat box"""
    out = []
    for f in json.load(open(os.path.join(GEO, path)))["features"]:
        if pred and not pred(f["properties"]):
            continue
        g = f["geometry"]
        if g is None:
            continue
        for poly in g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]:
            ring = poly[0]
            if box:
                lo, la = [p[0] for p in ring], [p[1] for p in ring]
                if max(lo) < box[0] or min(lo) > box[2] or max(la) < box[1] or min(la) > box[3]:
                    continue
            out.append(ring)
    return out


def map_card(w, h, lon_c, lat_c, k, box, hi=None, hi2=None, pin=None):
    """a dark sea card w x h (1x) with land (box = lon0, lat0, lon1, lat1), the countries in hi lit green, the regions in
    hi2 a shade lighter; returns the 2x sprite and the pin's 1x offset from the card centre"""
    cx = math.cos(math.radians(lat_c))
    P = lambda lo, la: ((w / 2 + (lo - lon_c) * k * cx) * S, (h / 2 - (la - lat_c) * k) * S)
    sp = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    m = Image.new("L", sp.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=26 * S, fill=255)
    sea = Image.new("RGBA", sp.size, (10, 30, 62, 240))
    d = ImageDraw.Draw(sea)
    for ring in features("ne_50m_land.geojson", box=box):
        d.polygon([P(*p) for p in ring], fill=(40, 70, 52, 255), outline=(255, 255, 255, 110))
    if hi:
        for ring in features("ne_50m_admin_0_countries.geojson", lambda p: p.get("ADMIN") in hi, box):
            d.polygon([P(*p) for p in ring], fill=(62, 118, 74, 255), outline=(255, 255, 255, 200))
    if hi2:
        for ring in features("ne_50m_admin_1_states_provinces.geojson", lambda p: p.get("name") in hi2, box):
            d.polygon([P(*p) for p in ring], fill=(104, 168, 110, 255), outline=(255, 255, 255, 220))
    sp.paste(sea, (0, 0), m)
    ImageDraw.Draw(sp).rounded_rectangle([2 * S, 2 * S, w * S - 2 * S, h * S - 2 * S], radius=26 * S,
                                         outline=(255, 255, 255, 200), width=3 * S)
    if pin is None:
        return sp, (0, 0)
    x, y = P(*pin)
    return sp, (x / S - w / 2, y / S - h / 2)


def ring_sprite(r):
    sp = Image.new("RGBA", ((2 * r + 20) * S, (2 * r + 20) * S))
    c = (r + 10) * S
    ImageDraw.Draw(sp).ellipse([c - r * S, c - r * S, c + r * S, c + r * S], outline=RED + (255,), width=5 * S)
    return sp


def dot_sprite(r=16, col=RED):
    sp = Image.new("RGBA", (6 * r * S, 6 * r * S))
    c = 3 * r * S
    ImageDraw.Draw(sp).ellipse([c - r * S, c - r * S, c + r * S, c + r * S], fill=col + (255,),
                               outline=WHITE + (255,), width=4 * S)
    return sp


def drop(lay, t, t0, t1, x, y, dot, ripples=()):
    """the account's red dot falls from 260 px above onto (x, y) between t0 and t1, bounces once and ripples"""
    if t >= t0:
        u = ramp(t, t0, t1)
        yy = y - 260 * (1 - u * u) if t < t1 else y - 16 * math.sin(min((t - t1) / 0.22, 1) * math.pi)
        if t >= t1:
            put(lay, glow_sprite(26, RED), x, y, 0.6)
        put(lay, dot, x, yy)
    for k0 in (t1,) + tuple(ripples):
        v = (t - k0) / 0.7
        if 0 < v < 1:
            put(lay, ring_sprite(round(18 + 70 * v)), x, y, 1 - v)


# ---------- troy ----------
def skema_troy(times=None):
    """1,93 s in the plan: clip 2,3 s"""
    base = framed("img/5983140.jpg", 560)
    card, (ox, oy) = map_card(400, 250, -96.0, 38.0, 7.6, (-128, 20, -60, 54), hi={"United States of America"},
                              hi2={"Ohio"}, pin=TROY)
    CX, CY = 820, 830
    label = text_sprite([("TROY, OHIO", 28, WHITE, True)])
    dot = dot_sprite(14)
    T_CARD, T_DROP, T_LAND = 0.0, 0.12, 0.42
    frames = []
    for i in range(round(2.3 * FPS)):
        t = i / FPS
        im = push(base, 1.0 + 0.05 * t / 2.3).convert("RGBA")
        lay = layer()
        pc = pop(t, T_CARD, 0.28)
        put(lay, card, CX, CY, min(pc * 1.5, 1), 0.6 + 0.4 * pc)
        drop(lay, t, T_DROP, T_LAND, CX + ox, CY + oy, dot, ripples=(0.75,))
        put(lay, label, CX + ox + 6, CY + oy + 40, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- tahun ----------
TX0, TX1, TY = 150, 930, 1088


def skema_tahun(times=None):
    """1,87 s in the plan: clip 2,3 s"""
    bg = Image.open("img/H2.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(8))
    bg = Image.fromarray((np.asarray(bg, np.float32) * 0.3).astype(np.uint8))
    stops = [(1949, "pasir Miami"), (1960, "laser"), (1974, "kasir Ohio")]
    xs = [TX0 + (y - 1949) / 25 * (TX1 - TX0) for y, _ in stops]
    labs = [text_sprite([(str(y), 36, WHITE, True), (n, 28, WHITE, False)]) for y, n in stops]
    labs_on = [text_sprite([(str(y), 36, YELLOW, True), (n, 28, YELLOW, False)]) for y, n in stops]
    nums = {}
    T_LINE0, T_LINE1, T_RUN0, T_RUN1 = 0.0, 0.3, 0.05, 0.85      # the counter lands on "tahun"
    frames = []
    for i in range(round(2.3 * FPS)):
        t = i / FPS
        im = push(bg, 1.0 + 0.04 * t / 2.3).convert("RGBA")
        lay = layer()
        d = ImageDraw.Draw(lay)
        u_line = ramp(t, T_LINE0, T_LINE1)
        d.line([(TX0 * S, TY * S), ((TX0 + (TX1 - TX0) * u_line) * S, TY * S)], fill=(255, 255, 255, 170), width=6 * S)
        u = ramp(t, T_RUN0, T_RUN1)
        year = round(1949 + 25 * u)
        x = TX0 + (TX1 - TX0) * u
        if t >= T_RUN0:
            d.line([(TX0 * S, TY * S), (x * S, TY * S)], fill=YELLOW + (255,), width=8 * S)
        for k, (sx, (y, _)) in enumerate(zip(xs, stops)):
            reached = year >= y
            col = (RED if k == 2 else YELLOW) if reached else (200, 200, 200)
            r = 13 if reached else 10
            d.ellipse([(sx - r) * S, (TY - r) * S, (sx + r) * S, (TY + r) * S], fill=col + (255,),
                      outline=WHITE + (255,), width=3 * S)
            lx = min(max(sx, 130), 950)
            put(lay, labs_on[k] if reached else labs[k], lx, TY + 70, ramp(t, 0.1 + 0.1 * k, 0.25 + 0.1 * k))
        if t >= T_RUN0:
            put(lay, glow_sprite(18, YELLOW), x, TY, 0.7)
        if year not in nums:
            nums[year] = text_sprite([(str(year), 190, YELLOW, True)])
        land = t >= T_RUN1
        put(lay, nums[year], 540, 822, 1.0, 1.0 + 0.18 * (1 - ramp(t, T_RUN1, T_RUN1 + 0.25)) * land)
        if land:
            put(lay, glow_sprite(140, YELLOW), 540, 822, 0.3 * (1 - ramp(t, T_RUN1, T_RUN1 + 0.6)))
            for k0 in (T_RUN1,):
                v = (t - k0) / 0.7
                if 0 < v < 1:
                    put(lay, ring_sprite(round(18 + 60 * v)), xs[2], TY, 1 - v)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- miliar ----------
def skema_miliar(times=None):
    """1,73 s in the plan: clip 2,1 s; 159164 continues from 2,33 s (its shot ran 1,0-2,33 s)"""
    n = round(2.1 * FPS)
    bgs = vstream("clips/159164.mp4", 2.33, n, 656, 608, 1080, k=0.33, blur=3)
    per = chip([("scan barcode / HARI", 42, WHITE, True)])
    T0, T1 = 0.03, 0.5                       # lands just after "miliar"
    cache = {}
    frames = []
    for i in range(n):
        t = i / FPS
        im = bgs[i].convert("RGBA")
        lay = layer()
        u = ramp(t, T0, T1)
        v = int(round(6_000_000_000 * (1 - (1 - u) ** 3) / 1_000_000)) * 1_000_000 if u < 1 else 6_000_000_000
        s = f"{v:,}".replace(",", ".")
        if s not in cache:
            cache[s] = text_sprite([(s, 118, YELLOW, True)])
        land = t >= T1
        put(lay, cache[s], 540, 830, 1.0, 1.0 + 0.12 * (1 - ramp(t, T1, T1 + 0.25)) * land)
        if land:
            put(lay, glow_sprite(150, YELLOW), 540, 830, 0.28 * (1 - ramp(t, T1, T1 + 0.6)))
        pc = pop(t, 0.72, 0.3)
        put(lay, per, 540, 1085, min(pc * 1.5, 1), pc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- paten ----------
def skema_paten(times=None):
    """2,70 s in the plan: clip 3,0 s"""
    n = round(3.0 * FPS)
    bgs = vstream("clips/50628.mp4", 1.5, n, 656, 608, 1080, k=0.75)
    st = stamp_sprite("TERJUAL", RED, 130, 8, 124, wear=0.3)
    T_ST = 0.92                                # "laku"
    frames = []
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [T_ST + 0.13])
        im = push(bgs[i], 1.0 + 0.04 * t / 3.0, dx, dy).convert("RGBA")
        lay = layer()
        slam(lay, st, 540, 1060, t, T_ST)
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
    fns = {"troy": skema_troy, "tahun": skema_tahun, "miliar": skema_miliar, "paten": skema_paten}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, f"{out[:-4]}_{name}.jpg")
        encode(frames, f"clips/skema_{name}.mp4")
