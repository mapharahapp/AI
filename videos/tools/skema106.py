"""Schematic animations for Titik Heran #106 (ohaguro; "nenek moyang kita ... juga menghitamkan gigi"), run in the
episode work dir. The map is drawn from Natural Earth (ne_10m_land.geojson, from github.com/nvkelso/natural-earth-vector,
folder geojson/) in GEO (default /home/user/work/geo) with the helpers of skema102.py, equirectangular.
skema_kosong: western Nusantara (Sumatra to Sulawesi) dark, then its islands light up and "NUSANTARA" fades in; the
  render's title says "TAPI TUNGGU...".
skema_titik: the same map lit; nine black dots with a yellow ring pop in one by one, west to east, each with its
  name: Aceh, Batak Karo, Minangkabau, Sunda, Jawa, Madura, Bali, Dayak, Bugis-Makassar: the peoples for whom teeth
  blackening is recorded in Zumbroich (2009), Ethnobotany Research & Applications 7: 381-398 (Bali and Java also in
  Rumphius 1747, as cited there). The dots mark the peoples' home regions roughly; it is a sketch, not a data map.
Event times are seconds from the start of each shot, read off `render.py 106 plan`.
usage: python3 skema106.py [kosong|titik] [--sheet out.jpg t1,t2,...]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, ramp, pop, encode, text_sprite, put
from skema35 import sheet
from skema102 import Proj, draw_map, ring_sprite, label, WHITE

K, LON_C, LAT_C, YC = 35.0, 108.6, -1.5, 900
P0 = Proj(K, LON_C, LAT_C, W / 2, YC, lat_ref=0)
DOTS = [  # name, (lon, lat), label offset from the dot in px
    ("Aceh", (95.6, 5.2), (100, -44)),
    ("Batak Karo", (98.4, 3.1), (140, -6)),
    ("Minangkabau", (100.5, -0.6), (-118, 54)),
    ("Sunda", (107.4, -6.9), (-58, 56)),
    ("Jawa", (110.6, -7.5), (14, 58)),
    ("Madura", (113.4, -7.05), (12, -50)),
    ("Bali", (115.15, -8.4), (40, 52)),
    ("Dayak", (113.8, -0.6), (0, -46)),
    ("Bugis-Makassar", (119.9, -4.6), (-95, -54)),
]


def nusantara(ring):
    """the islands of the archipelago inside the frame: every ring but mainland Asia, the Philippines and Australia"""
    lo, la = [p[0] for p in ring], [p[1] for p in ring]
    return 94 < min(lo) and max(lo) < 142 and -11.2 < min(la) and max(la) < 7.6


def dimmed(im):
    """the land above and below the archipelago (mainland Asia under the title, Australia under the captions) dimmed"""
    a = np.asarray(im.convert("RGB"), np.float32)
    y = np.arange(H, dtype=np.float32)
    k = np.minimum(np.clip(0.5 + 0.5 * (y - 470) / 150, 0.5, 1), np.clip(0.55 + 0.45 * (1420 - y) / 160, 0.55, 1))
    return Image.fromarray((a * k[:, None, None]).astype(np.uint8))


def push(im, z):
    w, h = W / z, H / z
    x0, y0 = (W - w) / 2, (H - h) / 2
    return im.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BICUBIC)


def scr(z):
    return lambda lon, lat: (lambda x, y: (W / 2 + (x - W / 2) * z, H / 2 + (y - H / 2) * z))(*P0(lon, lat))


def maps():
    dark = dimmed(draw_map(P0))
    lit = dimmed(draw_map(P0, lit=nusantara))
    return dark, lit


def skema_kosong(times=None):
    """1,03 s in the plan ("Tapi" 0.05, "tunggu..." 0.25): clip 1,5 s. Dark map, the islands light up from 0,15 s."""
    dark, lit = maps()
    dark = Image.fromarray((np.asarray(dark, np.float32) * 0.62).astype(np.uint8))
    name = label("NUSANTARA", 46, (235, 235, 235))
    frames = []
    for i in range(round(1.5 * FPS)):
        t = i / FPS
        z = 1.0 + 0.03 * t / 1.5
        im = push(Image.blend(dark, lit, ramp(t, 0.15, 0.6)), z).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        x, y = scr(z)(111.6, -5.15)
        put(lay, name, x, y, 0.9 * ramp(t, 0.3, 0.6))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


def dot_sprite(r=13):
    sp = Image.new("RGBA", (6 * r * S, 6 * r * S))
    d = ImageDraw.Draw(sp)
    c = 3 * r * S
    d.ellipse([c - r * S, c - r * S, c + r * S, c + r * S], fill=(16, 16, 16, 255), outline=YELLOW + (255,), width=5 * S)
    return sp


def skema_titik(times=None):
    """1,47 s in the plan ("juga" 0.03, "menghitamkan" 0.32, "gigi!" 0.88): clip 2,4 s. A dot every 0,1 s from 0,05 s,
    so all nine are on by 0,85 s, as "gigi!" starts."""
    _, lit = maps()
    dot = dot_sprite()
    labs = [text_sprite([(n, 34, WHITE, True)]) for n, _, _ in DOTS]
    frames = []
    for i in range(round(2.4 * FPS)):
        t = i / FPS
        z = 1.03 + 0.04 * t / 2.4
        im = push(lit, z).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        f = scr(z)
        for n, (_, ll, (dx, dy)) in enumerate(DOTS):
            t0 = 0.05 + 0.1 * n
            p = pop(t, t0, 0.28)
            if p <= 0:
                continue
            x, y = f(*ll)
            v = (t - t0) / 0.55
            if 0 < v < 1:
                put(lay, ring_sprite(round(14 + 46 * v), YELLOW), x, y, 1 - v)
            put(lay, dot, x, y, min(p * 1.5, 1), p)
            put(lay, labs[n], x + dx * z, y + dy * z, ramp(t, t0 + 0.05, t0 + 0.25))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    for name in args or ["kosong", "titik"]:
        frames = {"kosong": skema_kosong, "titik": skema_titik}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
