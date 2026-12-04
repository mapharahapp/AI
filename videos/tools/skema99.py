"""Schematic animations for Titik Heran #99 (walabi dibawa pelaut zaman es ke Pulau Fordata, Tanimbar), run in the
episode work dir. Maps are drawn from Natural Earth (ne_10m_land.geojson, ne_10m_bathymetry_K_200.geojson, from
github.com/nvkelso/natural-earth-vector, folder geojson/) in GEO (default /home/user/work/geo), equirectangular.
skema_peta: SE Maluku today: Fordata (the island across a narrow strait north of Larat, ~131,96 E 7,03 S) gets a red
  pin that pulses on "42"; chips "ceruk batu Elivavan", "ratusan tulang", "2 spesies walabi" pop in.
skema_jarak: the ice-age view: the Sahul shelf (sea floor shallower than 200 m, a rough stand-in for the land exposed
  when the sea was lower; labelled "perkiraan") joins Aru, Papua and Australia; a dashed arc runs from the shelf edge
  to Fordata ("laut terbuka"), and a 10 km bar shows how far a wallaby has been recorded swimming.
skema_rekor: over a darkened H4, a timeline from "42.000 tahun lalu" to "hari ini": a gold dot for Tanimbar, a grey one
  ±20.000 years later for the previous record, then the source chip.
cover: img/cover99.jpg from H5_orig (the navy band at the top cropped off), title on top, "ilustrasi".
Event times are seconds from the start of each shot, read off `render.py 99 plan`.
usage: python3 skema99.py [peta|jarak|rekor|cover] [--sheet out.jpg t1,t2,...]
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, BOLD, MED, ramp, pop, encode, text_sprite, put, dashed
from skema35 import sheet
from skema37 import to_img
from skema94 import push, dim, note_sprite

GEO = os.environ.get("GEO", "/home/user/work/geo")
WHITE = (255, 255, 255)
RED = (235, 50, 45)
SEA0, SEA1 = np.array([12, 36, 74]), np.array([5, 16, 38])
SHELF = (122, 98, 62)
FORDATA = (131.96, -7.03)


def chip(text, size=34, fill=(0, 0, 0, 190), col=WHITE, bold=False):
    f = ImageFont.truetype(BOLD if bold else MED, size * S)
    b = f.getbbox(text)
    w, h = b[2] - b[0] + 40 * S, b[3] - b[1] + 28 * S
    sp = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=fill)
    d.text((20 * S - b[0], 14 * S - b[1]), text, font=f, fill=col + (255,))
    return sp


def rings(path, box):
    """outer rings and holes of the polygons of a geojson file that touch box (lon0, lat0, lon1, lat1)"""
    lon0, lat0, lon1, lat1 = box
    out = []
    for f in json.load(open(os.path.join(GEO, path)))["features"]:
        g = f["geometry"]
        for poly in g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]:
            lo, la = [p[0] for p in poly[0]], [p[1] for p in poly[0]]
            if max(lo) < lon0 or min(lo) > lon1 or max(la) < lat0 or min(la) > lat1:
                continue
            out.append(poly)
    return out


class Proj:
    def __init__(self, k, lon_c, lat_c, xc, yc):
        self.k, self.lon_c, self.lat_c, self.xc, self.yc = k, lon_c, lat_c, xc, yc

    def __call__(self, lon, lat):
        return self.xc + (lon - self.lon_c) * self.k, self.yc - (lat - self.lat_c) * self.k * 1.008  # ~cos-free at 7 S


def sea(w, h):
    yy = np.mgrid[0:h, 0:w][0].astype(np.float32)
    v = (yy / h)[..., None]
    return Image.fromarray(np.clip(SEA0 * (1 - v) + SEA1 * v, 0, 255).astype(np.uint8)).convert("RGBA")


def draw_map(P, w, h, shelf=False, lit=None):
    """the map at 1x size w x h (drawn at 2x): sea, optional ice-age shelf, land; lit(poly) -> brighter land"""
    box = (P.lon_c - (P.xc + 50) / P.k, P.lat_c - (h - P.yc + 50) / P.k, P.lon_c + (w - P.xc + 50) / P.k, P.lat_c + (P.yc + 50) / P.k)
    im = sea(w * S, h * S)
    d = ImageDraw.Draw(im)
    pts = lambda r: [(x * S, y * S) for x, y in (P(*p) for p in r)]
    if shelf:   # shallow = shelf colour everywhere, then the deep sea (with its shallow holes) painted back
        d.rectangle([0, 0, w * S, h * S], fill=SHELF + (255,))
        deep = sea(w * S, h * S)
        m = Image.new("L", (w * S, h * S), 0)
        dm = ImageDraw.Draw(m)
        for poly in rings("ne_10m_bathymetry_K_200.geojson", box):
            dm.polygon(pts(poly[0]), fill=255)
            for hole in poly[1:]:
                dm.polygon(pts(hole), fill=0)
        im.paste(deep, (0, 0), m)
        d = ImageDraw.Draw(im)
    for poly in rings("ne_10m_land.geojson", box):
        on = lit(poly[0]) if lit else False
        d.polygon(pts(poly[0]), fill=(70, 120, 78, 255) if on else (40, 70, 52, 255),
                  outline=(255, 255, 255, 240 if on else 150), width=(3 if on else 2) * S)
    g = Image.new("RGBA", im.size)       # a faint grid
    dg = ImageDraw.Draw(g)
    for x in range(0, w + 1, 135):
        dg.line([(x * S, 0), (x * S, h * S)], fill=(255, 255, 255, 14), width=2 * S)
    for y in range(-45, h + 1, 135):
        dg.line([(0, y * S), (w * S, y * S)], fill=(255, 255, 255, 14), width=2 * S)
    im.alpha_composite(g)
    return im.resize((w, h), Image.LANCZOS)


def label(text, size=30, col=WHITE, bold=True):
    return text_sprite([(text, size, col, bold)])


def pin_sprite(r=20):
    sp = Image.new("RGBA", (6 * r * S, 6 * r * S))
    d = ImageDraw.Draw(sp)
    c = 3 * r * S
    d.ellipse([c - r * S, c - r * S, c + r * S, c + r * S], fill=RED + (255,), outline=WHITE + (255,), width=4 * S)
    return sp


def ring_sprite(r):
    sp = Image.new("RGBA", ((2 * r + 20) * S, (2 * r + 20) * S))
    c = (r + 10) * S
    ImageDraw.Draw(sp).ellipse([c - r * S, c - r * S, c + r * S, c + r * S], outline=RED + (255,), width=5 * S)
    return sp


def in_tanimbar(r):
    lo, la = [p[0] for p in r], [p[1] for p in r]
    return 130.7 < min(lo) and max(lo) < 132.1 and -8.4 < min(la) and max(la) < -6.6


# ---------- peta ----------
PK = Proj(150, FORDATA[0], FORDATA[1], 430, 800)


def skema_peta(times=None):
    """2,30 s in the plan (umurnya 0.04, 42 0.72, tahun 1.62): clip 2,5 s"""
    base = draw_map(PK, W, H, lit=in_tanimbar).convert("RGB")
    fx, fy = PK(*FORDATA)
    pin, names = pin_sprite(), {
        "PULAU FORDATA": (fx + 30, fy - 62, 40, YELLOW), "Kep. Tanimbar": (PK(131.0, -7.75)[0] - 40, PK(131.0, -7.75)[1] + 20, 28, WHITE),
        "Kep. Kei": (PK(132.9, -5.5)[0] + 70, PK(132.9, -5.5)[1], 28, WHITE), "Kep. Aru": (PK(134.45, -6.1)[0] + 20, PK(134.45, -6.1)[1] + 160, 28, WHITE),
        "AUSTRALIA": (PK(133.8, -12.8)[0], PK(133.8, -12.8)[1], 34, WHITE)}
    spr = {k: label(k, s, c) for k, (_, _, s, c) in names.items()}
    chips = [chip("ceruk batu Elivavan", 32), chip("ratusan tulang", 32), chip("2 spesies walabi", 32)]
    frames = []
    for i in range(round(2.5 * FPS)):
        t = i / FPS
        z = 1.18 - 0.12 * ramp(t, 0, 0.7) + 0.04 * t / 2.5           # settle in, then a slow push
        im = push(base, z, (fx - W / 2) * (1 - 1 / z), (fy - H / 2) * (1 - 1 / z)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        # map points move with the push: screen = centre + (p - centre_of_view) * z
        cxv, cyv = W / 2 + (fx - W / 2) * (1 - 1 / z), H / 2 + (fy - H / 2) * (1 - 1 / z)
        scr = lambda x, y: (W / 2 + (x - cxv) * z, H / 2 + (y - cyv) * z)
        px, py = scr(fx, fy)
        for k, (x, y, _, _) in names.items():
            a = ramp(t, 0.1, 0.4) if k != "PULAU FORDATA" else 0
            put(lay, spr[k], *scr(x, y), a)
        pp = pop(t, 0.15, 0.3)
        put(lay, pin, px, py, min(pp * 1.5, 1), pp)
        for k0 in (0.72, 1.3):                                        # pulses on "42"
            u = (t - k0) / 0.7
            if 0 < u < 1:
                put(lay, ring_sprite(round(22 + 70 * u)), px, py, 1 - u)
        pl = pop(t, 0.3, 0.3)
        put(lay, spr["PULAU FORDATA"], *scr(*names["PULAU FORDATA"][:2]), min(pl * 1.5, 1), pl)
        # chips side by side on one row under the watermark band
        row_w = sum(c.width for c in chips) / S + 16 * (len(chips) - 1)
        x = 540 - row_w / 2
        for j, c in enumerate(chips):
            pc = pop(t, 1.0 + 0.2 * j, 0.25)
            put(lay, c, x + c.width / S / 2, 1095, min(pc * 1.5, 1), pc)
            x += c.width / S + 16
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- jarak ----------
JK = Proj(230, FORDATA[0], FORDATA[1], 330, 800)
SHORE = (133.02, -7.0)    # the Sahul shelf edge due east of Fordata, read off the drawn shelf (probe): ~117 km


def skema_jarak(times=None):
    """2,57 s in the plan (lebih 0.04, 100 0.64, kilometer 1.16, seberang 1.76, laut 2.07): clip 2,8 s"""
    base = draw_map(JK, W, H, shelf=True, lit=in_tanimbar).convert("RGB")
    fx, fy = JK(*FORDATA)
    sx, sy = JK(*SHORE)
    pin = pin_sprite(16)
    names = {"Fordata": (fx - 20, fy - 52, 32, YELLOW), "Kep. Tanimbar": (fx - 120, fy + 150, 26, WHITE),
             "Kep. Aru": (JK(134.45, -6.2)[0], JK(134.45, -6.2)[1] + 10, 28, WHITE),
             "ke Papua →": (965, 880, 28, WHITE), "↓ ke Australia": (760, 1480, 28, WHITE)}
    spr = {k: label(k, s, c) for k, (_, _, s, c) in names.items()}
    shelf_l = text_sprite([("daratan Sahul zaman es", 30, (255, 228, 180), True), ("(perkiraan: dasar laut < 200 m)", 24, (255, 228, 180), False)])
    open_l = label("laut terbuka", 28, WHITE, False)
    swim = note_sprite(["walabi tercatat menyeberang air ±10 km saja"], 26)
    km10 = 10 / 111.0 * JK.k
    km_l = label("10 km", 24, (255, 160, 60), True)
    mid = ((fx + sx) / 2, (fy + sy) / 2 - 90)
    arc = [((1 - u) ** 2 * sx + 2 * (1 - u) * u * mid[0] + u * u * fx, (1 - u) ** 2 * sy + 2 * (1 - u) * u * mid[1] + u * u * fy)
           for u in np.linspace(0, 1, 60)]
    L = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(arc, arc[1:]))
    frames = []
    for i in range(round(2.8 * FPS)):
        t = i / FPS
        im = push(base, 1.0 + 0.04 * t / 2.8).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        d = ImageDraw.Draw(lay)
        put(lay, shelf_l, 800, 1035, ramp(t, 0.1, 0.4))
        for k, (x, y, _, _) in names.items():
            put(lay, spr[k], x, y, ramp(t, 0.05, 0.3))
        put(lay, pin, fx, fy)
        dashed(d, arc, YELLOW + (255,), 6, upto=L * ramp(t, 0.5, 1.2))
        ah = ramp(t, 1.1, 1.25)                                     # arrow head at Fordata
        if ah > 0:
            a = math.atan2(arc[-1][1] - arc[-4][1], arc[-1][0] - arc[-4][0])
            tip = (fx - 22 * math.cos(a), fy - 22 * math.sin(a))
            hd = [(tip[0] + 26 * math.cos(a + s) * -1, tip[1] + 26 * math.sin(a + s) * -1) for s in (0.5, -0.5)]
            d.polygon([(tip[0] * S, tip[1] * S)] + [(x * S, y * S) for x, y in hd], fill=YELLOW + (round(255 * ah),))
        put(lay, open_l, mid[0], mid[1] - 28, ramp(t, 1.2, 1.5))
        pb = ramp(t, 1.7, 2.0)                                      # the 10 km bar next to Fordata
        if pb > 0:
            bx, by = fx - 10, fy + 60
            d.line([(bx * S, by * S), ((bx + km10) * S, by * S)], fill=(255, 140, 40, round(255 * pb)), width=8 * S)
            put(lay, km_l, bx + km10 + 44, by, pb)
            put(lay, swim, 540, 1150, pb)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- rekor ----------
def skema_rekor(times=None):
    """3,73 s in the plan (bukti 0.05, tertua 0.41, dunia 0.86, manusia 1.31, sengaja 1.99, hewan 3.08): clip 4,0 s"""
    base = Image.open("img/H4.jpg").convert("RGB")
    x0, x1, y = 130, 950, 800
    xr = x0 + (x1 - x0) * 20 / 42          # the previous record, ±20.000 years later
    gold, grey = (255, 200, 40), (170, 170, 170)
    l42 = text_sprite([("TANIMBAR", 46, YELLOW, True), ("42.000 tahun lalu", 32, WHITE, True)], gap=2)
    lrec = text_sprite([("rekor sebelumnya", 34, (225, 225, 225), True), ("±20.000 tahun lebih muda", 28, (225, 225, 225), True)], gap=2)
    lnow = label("hari ini", 32, WHITE, True)
    src = note_sprite(["menurut studi di jurnal Science, 3 Des 2026 (ANU + BRIN)"], 26)
    frames = []
    for i in range(round(4.0 * FPS)):
        t = i / FPS
        im = dim(push(base, 1.04 + 0.05 * t / 4.0), 1 - 0.55 * ramp(t, 0.0, 0.4)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        d = ImageDraw.Draw(lay)
        u = ramp(t, 0.15, 0.7)
        if u > 0:
            d.line([(x0 * S, y * S), ((x0 + (x1 - x0) * u) * S, y * S)], fill=(255, 255, 255, 230), width=6 * S)
        if u >= 1:
            d.polygon([(x1 * S + 22 * S, y * S), (x1 * S, (y - 14) * S), (x1 * S, (y + 14) * S)], fill=(255, 255, 255, 230))
        put(lay, lnow, x1 - 20, y + 48, ramp(t, 0.6, 0.9))
        pg = pop(t, 0.4, 0.3)
        if pg > 0:
            g = Image.new("RGBA", (120 * S, 120 * S))
            ImageDraw.Draw(g).ellipse([30 * S, 30 * S, 90 * S, 90 * S], fill=gold + (255,))
            glow = g.filter(ImageFilter.GaussianBlur(14 * S))
            glow.alpha_composite(g)
            put(lay, glow, x0, y, min(pg * 1.5, 1), pg * (1 + 0.08 * math.sin(max(t - 0.7, 0) * 9)))
            put(lay, l42, x0 + 90, y - 100, min(pg * 1.5, 1), pg)
        pr = pop(t, 1.3, 0.3)
        if pr > 0:
            ImageDraw.Draw(lay).ellipse([(xr - 18) * S, (y - 18) * S, (xr + 18) * S, (y + 18) * S], fill=grey + (round(255 * min(pr, 1)),))
            put(lay, lrec, xr + 40, y + 88, min(pr * 1.5, 1), pr)
        pb = ramp(t, 1.7, 2.2)                                          # the gap between the two, in gold
        if pb > 0:
            d.line([(x0 * S, (y - 2) * S), ((x0 + (xr - x0) * pb) * S, (y - 2) * S)], fill=gold + (255,), width=10 * S)
        put(lay, src, 540, 1095, ramp(t, 2.2, 2.5))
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
    src_ = Image.open("img/H5_orig.png").convert("RGB")
    k = W / src_.width
    im = src_.resize((W, round(src_.height * k)), Image.LANCZOS)     # 1080x1935
    top = 560                                                        # under the navy band
    body = im.crop((0, top, W, im.height))                           # 1080x1375
    bg = im.crop((0, top, W, top + 400)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
    bg = dim(bg, 0.55).convert("RGB")
    bg.paste(body, (0, H - body.height))
    a = np.asarray(bg, np.float32)
    yy = np.mgrid[0:H, 0:W][0]
    a *= np.clip(0.45 + 0.55 * (yy - 380) / 420, 0.45, 1)[..., None]
    im = to_img(a).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    t = text_sprite([fit("PELAUT ZAMAN ES BAWA", 70, WHITE), fit("KANGURU KECIL", 112, YELLOW),
                     fit("KE MALUKU, JADI KULKAS BERJALAN?!", 60, WHITE)], gap=10)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14))
                  .point(lambda v: min(255, int(v * 0.85))))
    put(lay, halo, W / 2, 330)
    put(lay, t, W / 2, 330)
    put(lay, text_sprite([("ilustrasi", 26, WHITE, False)]), W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover99.jpg", quality=92)
    print("img/cover99.jpg")


def probe():
    """the ice-age map with a lon/lat grid, to read the shelf edge nearest Fordata"""
    im = draw_map(JK, W, H, shelf=True, lit=in_tanimbar)
    d = ImageDraw.Draw(im)
    for lon in np.arange(130, 141, 0.5):
        x, _ = JK(lon, 0)
        d.line([(x, 0), (x, H)], fill=(255, 0, 0, 120) if lon % 1 == 0 else (255, 255, 0, 60))
        d.text((x + 2, 4), f"{lon:g}", fill="white")
    for lat in np.arange(-15, 0, 0.5):
        _, y = JK(130, lat)
        d.line([(0, y), (W, y)], fill=(255, 0, 0, 120) if lat % 1 == 0 else (255, 255, 0, 60))
        d.text((4, y + 2), f"{lat:g}", fill="white")
    im.convert("RGB").save("probe99.jpg", quality=90)
    print("probe99.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    todo = args or ["peta", "jarak", "rekor"]
    fns = {"peta": skema_peta, "jarak": skema_jarak, "rekor": skema_rekor}
    for name in todo:
        if name in ("cover", "probe"):
            {"cover": cover, "probe": probe}[name]()
            continue
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
