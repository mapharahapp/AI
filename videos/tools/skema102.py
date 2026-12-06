"""Schematic animations for Titik Heran #102 (Pythagoras memilih tertangkap daripada menginjak kebun kacang), run in the
episode work dir. Maps are drawn from Natural Earth (ne_10m_land.geojson, from github.com/nvkelso/natural-earth-vector,
folder geojson/) in GEO (default /home/user/work/geo), equirectangular with the x scale shrunk by cos(latitude).
skema_sel: the 3D red blood cells of Pixabay 3188223 darkened; three schematic red cells pop in, crack on "merah" and
  burst on "orang!"; a note under the captions names the trigger (vicine and convicine in fava beans).
skema_peta: the Mediterranean; on "banyak" its coasts glow red (a rough sketch, labelled as such, not a data map),
  "LAUT TENGAH" on "Laut"; on "tempat" the map pushes in to southern Italy and the Aegean: a red KROTON pin pulses
  (his school, today Crotone) and a white SAMOS pin (where he was born).
cover: img/cover102.jpg from H4 (he stops at the edge of the bean field), title on top, "ilustrasi".
Event times are seconds from the start of each shot, read off `render.py 102 plan`.
usage: python3 skema102.py [sel|peta|cover] [--sheet out.jpg t1,t2,...]
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, BOLD, MED, ramp, pop, encode, text_sprite, put
from skema35 import sheet
from skema37 import to_img
from skema94 import cover_crop, push, dim, note_sprite

GEO = os.environ.get("GEO", "/home/user/work/geo")
WHITE = (255, 255, 255)
RED = (235, 50, 45)
SEA0, SEA1 = np.array([12, 36, 74]), np.array([5, 16, 38])
LAND, LAND_LIT = (40, 70, 52), (70, 120, 78)
_RINGS = {}


def land_rings(path="ne_10m_land.geojson"):
    """every outer ring (with its holes) of a geojson file, with its lon/lat bounding box, loaded once"""
    if path not in _RINGS:
        out = []
        for f in json.load(open(os.path.join(GEO, path)))["features"]:
            g = f["geometry"]
            for poly in g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]:
                lo, la = [p[0] for p in poly[0]], [p[1] for p in poly[0]]
                out.append(((min(lo), min(la), max(lo), max(la)), poly))
        _RINGS[path] = out
    return _RINGS[path]


class Proj:
    """equirectangular around (lon_c, lat_c): k px per degree of latitude, x shrunk by cos(lat_ref)"""
    def __init__(self, k, lon_c, lat_c, xc=W / 2, yc=H / 2, lat_ref=None):
        self.k, self.lon_c, self.lat_c, self.xc, self.yc = k, lon_c, lat_c, xc, yc
        self.kx = k * math.cos(math.radians(lat_c if lat_ref is None else lat_ref))

    def __call__(self, lon, lat):
        return self.xc + (lon - self.lon_c) * self.kx, self.yc - (lat - self.lat_c) * self.k

    def box(self, m=60):
        return (self.lon_c - (self.xc + m) / self.kx, self.lat_c - (H - self.yc + m) / self.k,
                self.lon_c + (W - self.xc + m) / self.kx, self.lat_c + (self.yc + m) / self.k)


def sea():
    yy = np.mgrid[0:H * S, 0:W * S][0].astype(np.float32)
    v = (yy / (H * S))[..., None]
    return Image.fromarray(np.clip(SEA0 * (1 - v) + SEA1 * v, 0, 255).astype(np.uint8)).convert("RGBA")


_SEA = []


def draw_map(P, lit=None, coast=None, path="ne_10m_land.geojson"):
    """the map as a 1x RGBA image (drawn at 2x): sea, land, a faint grid; lit(ring) -> brighter land;
    coast = (alpha 0..1, mask_fn(x, y arrays) -> 0..1): a red glow along the coastlines inside the mask"""
    if not _SEA:
        _SEA.append(sea())
    im = _SEA[0].copy()
    d = ImageDraw.Draw(im)
    lon0, lat0, lon1, lat1 = P.box()
    rings = [poly for (a, b, c, e), poly in land_rings(path) if not (c < lon0 or a > lon1 or e < lat0 or b > lat1)]
    pts = lambda r: [(x * S, y * S) for x, y in (P(*p) for p in r)]
    for poly in rings:
        on = lit(poly[0]) if lit else False
        d.polygon(pts(poly[0]), fill=(LAND_LIT if on else LAND) + (255,), outline=(255, 255, 255, 235 if on else 150),
                  width=(3 if on else 2) * S)
    if coast and coast[0] > 0:
        g = Image.new("L", im.size, 0)
        dg = ImageDraw.Draw(g)
        for poly in rings:
            if len(poly[0]) > 3:
                dg.line(pts(poly[0]) + pts(poly[0][:1]), fill=255, width=7 * S)
        g = g.filter(ImageFilter.GaussianBlur(9 * S))
        yy, xx = np.mgrid[0:H * S, 0:W * S].astype(np.float32) / S
        a = np.asarray(g, np.float32) / 255 * 1.8 * coast[1](xx, yy) * coast[0]
        red = Image.new("RGBA", im.size, RED + (0,))
        red.putalpha(Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)))
        im.alpha_composite(red)
    gr = Image.new("RGBA", im.size)
    dgr = ImageDraw.Draw(gr)
    for x in range(0, W + 1, 135):
        dgr.line([(x * S, 0), (x * S, H * S)], fill=(255, 255, 255, 14), width=2 * S)
    for y in range(-45, H + 1, 135):
        dgr.line([(0, y * S), (W * S, y * S)], fill=(255, 255, 255, 14), width=2 * S)
    im.alpha_composite(gr)
    return im.resize((W, H), Image.LANCZOS)


def label(text, size=30, col=WHITE, bold=True):
    return text_sprite([(text, size, col, bold)])


def pin_sprite(r=20, col=RED):
    sp = Image.new("RGBA", (6 * r * S, 6 * r * S))
    d = ImageDraw.Draw(sp)
    c = 3 * r * S
    d.ellipse([c - r * S, c - r * S, c + r * S, c + r * S], fill=col + (255,), outline=WHITE + (255,), width=4 * S)
    return sp


def ring_sprite(r, col=RED):
    sp = Image.new("RGBA", ((2 * r + 20) * S, (2 * r + 20) * S))
    c = (r + 10) * S
    ImageDraw.Draw(sp).ellipse([c - r * S, c - r * S, c + r * S, c + r * S], outline=col + (255,), width=5 * S)
    return sp


# ---------- sel ----------
def cell_sprite(r, crack=0.0, seed=0):
    """a red blood cell seen from above: a red disc, brighter rim, darker hollow centre; crack 0..1 grows dark cracks"""
    n = 2 * r + 8
    yy, xx = np.mgrid[0:n * S, 0:n * S].astype(np.float32) / S
    d = np.hypot(xx - n / 2, yy - n / 2) / r
    shade = np.clip(0.55 + 0.45 * np.exp(-((d - 0.78) / 0.22) ** 2) - 0.25 * np.exp(-(d / 0.42) ** 2), 0, 1)
    rgb = np.stack([200 * shade + 40, 28 * shade + 8, 30 * shade + 10], -1)
    a = np.clip((1 - d) * r * 0.9, 0, 1) * 255
    sp = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), "RGBA")
    if crack > 0:
        rng = np.random.default_rng(seed)
        dr = ImageDraw.Draw(sp)
        c = n / 2 * S
        for k in range(5):
            ang = rng.uniform(0, 2 * math.pi)
            pts, x, y = [(c, c)], c, c
            for j in range(6):
                ang += rng.uniform(-0.6, 0.6)
                step = r * S * 0.17 * min(1, crack * 6 - j)
                if step <= 0:
                    break
                x, y = x + step * math.cos(ang), y + step * math.sin(ang)
                pts.append((x, y))
            if len(pts) > 1:
                dr.line(pts, fill=(25, 0, 0, 235), width=5 * S)
    return sp


def fragments(r, seed):
    """six wedge-shaped pieces of a cell: (sprite, direction)"""
    rng = np.random.default_rng(seed)
    full = cell_sprite(r, 1.0, seed)
    n = full.width
    out = []
    cuts = np.sort(rng.uniform(0, 2 * math.pi, 6))
    for k in range(6):
        a0, a1 = cuts[k], cuts[(k + 1) % 6] + (2 * math.pi if k == 5 else 0)
        m = Image.new("L", full.size, 0)
        c = n / 2
        poly = [(c, c)] + [(c + n * math.cos(a), c + n * math.sin(a)) for a in np.linspace(a0, a1, 8)]
        ImageDraw.Draw(m).polygon(poly, fill=255)
        piece = full.copy()
        piece.putalpha(Image.fromarray(np.minimum(np.asarray(full.getchannel("A")), np.asarray(m))))
        mid = (a0 + a1) / 2
        out.append((piece, (math.cos(mid), math.sin(mid)), rng.uniform(-40, 40)))
    return out


def skema_sel(times=None):
    """2,47 s in the plan (menghancurkan 0.04, sel 0.61, merah 1.07, sebagian 1.37, orang! 1.82): clip 2,6 s"""
    base = cover_crop("img/3188223.jpg", 0.45)
    xs, y0, r = (235, 540, 845), 870, 120
    seeds = (3, 7, 11)
    whole = [cell_sprite(r) for _ in xs]
    frags = [fragments(r, s) for s in seeds]
    note = note_sprite(["pemicunya: zat vicine dan convicine dalam kacang fava"], 27)
    frames = []
    for i in range(round(2.6 * FPS)):
        t = i / FPS
        im = dim(push(base, 1.04 + 0.06 * t / 2.6), 0.42).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        for j, x in enumerate(xs):
            tb = 1.45 + 0.1 * j                                    # burst
            jit = 4 * math.sin(t * 70 + j) * ramp(t, 1.0, 1.2) if t < tb else 0
            if t < tb:
                cr = ramp(t, 0.95 + 0.08 * j, 1.4 + 0.08 * j)
                sp = cell_sprite(r, cr, seeds[j]) if cr > 0 else whole[j]
                p = pop(t, 0.08 + 0.12 * j, 0.3)
                put(lay, sp, x + jit, y0 + (j - 1) * 0, min(p * 1.5, 1), p)
            else:
                u = min((t - tb) / 0.6, 1)
                for piece, (dx, dy), spin in frags[j]:
                    pr = piece.rotate(spin * u, resample=Image.BICUBIC)
                    put(lay, pr, x + dx * 150 * u, y0 + dy * 150 * u + 120 * u * u, 1 - u * 0.85, 1 - 0.35 * u)
        put(lay, note, 540, 1560, ramp(t, 1.6, 1.9))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- peta ----------
KROTON = (17.13, 39.08)
SAMOS = (26.85, 37.75)
MED_C = (17.0, 37.2)


def med_mask(P):
    """soft ellipse over the Mediterranean basin, in screen coordinates of P"""
    cx, cy = P(*MED_C)
    rx, ry = 23 * P.kx, 8.2 * P.k
    return lambda x, y: np.clip(1.6 - np.hypot((x - cx) / rx, (y - cy) / ry) * 1.25, 0, 1)


def skema_peta(times=None):
    """4,37 s in the plan (Namanya 0.05, favisme 0.49, banyak 1.48, Laut 2.20, Tengah 2.39, tempat 2.92,
    Pitagoras 3.11, tinggal 3.60): clip 4,5 s"""
    k0, k1 = 34.0, 92.0                     # px per degree of latitude: the whole sea, then the push-in
    c0, c1 = (17.0, 38.5), (22.0, 38.45)
    names = {"EROPA": ((12.0, 46.3), 30), "AFRIKA": ((13.0, 29.5), 30), "ASIA": ((35.0, 39.5), 30)}
    spr = {k: label(k, s, (225, 225, 225)) for k, (_, s) in names.items()}
    med_l = label("LAUT TENGAH", 40, YELLOW)
    rough = note_sprite(["sebaran kira-kira (skema), bukan peta data"], 26)
    kro_l = text_sprite([("KROTON", 40, YELLOW, True), ("(kini Crotone, Italia) · sekolahnya", 24, WHITE, False)], gap=2)
    sam_l = text_sprite([("SAMOS", 34, WHITE, True), ("kampung halamannya", 24, WHITE, False)], gap=2)
    pin, pin_w = pin_sprite(18), pin_sprite(14, (235, 235, 235))
    frames = []
    for i in range(round(4.5 * FPS)):
        t = i / FPS
        u = ramp(t, 2.85, 3.5)              # the push-in
        k = k0 * (k1 / k0) ** u
        lon_c = c0[0] + (c1[0] - c0[0]) * u
        lat_c = c0[1] + (c1[1] - c0[1]) * u
        z = 1 + 0.03 * min(t, 2.85) / 2.85 + 0.03 * max(t - 3.5, 0)
        P = Proj(k * z, lon_c, lat_c, W / 2, 880, lat_ref=38.0)
        glow = ramp(t, 1.45, 2.0) * (1 - 0.6 * u)
        im = draw_map(P, coast=(glow, med_mask(P)) if glow > 0 else None)
        lay = Image.new("RGBA", (W * S, H * S))
        fa = ramp(t, 0.05, 0.4) * (1 - u)
        for nm, (ll, _) in names.items():
            put(lay, spr[nm], *P(*ll), fa)
        pm = pop(t, 2.15, 0.3) * (1 - ramp(t, 2.85, 3.1))
        if pm > 0:
            put(lay, med_l, *P(18.5, 34.6), min(pm * 1.5, 1), pm)
        put(lay, rough, 540, 1560, ramp(t, 1.7, 2.0) * (1 - ramp(t, 2.8, 3.0)))
        kx, ky = P(*KROTON)
        sx, sy = P(*SAMOS)
        pk = pop(t, 3.1, 0.3)
        if pk > 0:
            for k2 in (3.2, 3.75):
                v = (t - k2) / 0.7
                if 0 < v < 1:
                    put(lay, ring_sprite(round(20 + 70 * v)), kx, ky, 1 - v)
            put(lay, pin, kx, ky, min(pk * 1.5, 1), pk)
            put(lay, kro_l, kx + 30, ky - 95, min(pk * 1.5, 1), pk)
        ps = pop(t, 3.45, 0.3)
        if ps > 0:
            put(lay, pin_w, sx, sy, min(ps * 1.5, 1), ps)
            put(lay, sam_l, sx - 10, sy + 80, min(ps * 1.5, 1), ps)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------
def fit(text, size, col, maxw=960):
    f = ImageFont.truetype(BOLD, size * S)
    while (f.getbbox(text)[2] - f.getbbox(text)[0]) > maxw * S:
        size -= 2
        f = ImageFont.truetype(BOLD, size * S)
    return (text, size, col, True)


def cover():
    im = Image.open("img/H4.jpg").convert("RGB")
    a = np.asarray(im, np.float32)
    yy = np.mgrid[0:H, 0:W][0]
    a *= np.clip(0.45 + 0.55 * (yy - 380) / 420, 0.45, 1)[..., None]
    im = to_img(a).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    t = text_sprite([fit("PYTHAGORAS MEMILIH MATI", 66, WHITE), fit("DARIPADA MENGINJAK", 70, WHITE),
                     fit("KEBUN KACANG?!", 116, YELLOW)], gap=10)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14))
                  .point(lambda v: min(255, int(v * 0.85))))
    put(lay, halo, W / 2, 330)
    put(lay, t, W / 2, 330)
    put(lay, text_sprite([("ilustrasi", 26, WHITE, False)]), W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover102.jpg", quality=92)
    print("img/cover102.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    todo = args or ["sel", "peta"]
    fns = {"sel": skema_sel, "peta": skema_peta}
    for name in todo:
        if name == "cover":
            cover()
            continue
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
