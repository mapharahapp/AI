"""Schematic animation for Titik Heran #103 (Tuan Guru, pangeran Tidore di pulau penjara Mandela), run in the episode
work dir. The map is drawn from Natural Earth (ne_50m_land.geojson, from github.com/nvkelso/natural-earth-vector,
folder geojson/) in GEO (default /home/user/work/geo) with the helpers of skema102.py, equirectangular.
skema_peta: close on a red TIDORE pin on "Belanda", a pull-out to the Indian Ocean, a "1780" chip, a dashed yellow arc to CAPE TOWN
  (Tanjung Harapan) on "membuangnya ... Afrika", then "±11.800 km (garis lurus)" (great circle Tidore - Cape Town,
  ~11.790 km; the arc only sketches the way, it is not the ship's route).
cover: img/cover103.jpg from H1 (Tuan Guru from behind writing in his cell), title on top, "ilustrasi".
Event times are seconds from the start of the shot, read off `render.py 103 plan`.
usage: python3 skema103.py [peta|cover] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, BOLD, ramp, pop, encode, text_sprite, put, dashed
from skema35 import sheet
from skema37 import to_img
from skema99 import chip
from skema102 import Proj, draw_map, pin_sprite, ring_sprite, label, fit, WHITE

TIDORE = (127.40, 0.68)
CAPE = (18.42, -33.92)


def skema_peta(times=None):
    """2,43 s in the plan (Belanda 0.02, membuangnya 0.53, ujung 1.21, Afrika 1.45): clip 2,6 s.
    It opens close on Tidore and pulls out to the whole ocean by 0,6 s, then pushes in slowly."""
    k0, c0 = 7.9, (72.9, -16.6)
    P0 = Proj(k0, *c0, W / 2, 860, lat_ref=0)
    base = draw_map(P0, path="ne_50m_land.geojson").convert("RGB")
    pin_t, pin_c = pin_sprite(18), pin_sprite(16, YELLOW)
    tid_l = text_sprite([("TIDORE", 40, YELLOW, True), ("Maluku Utara", 24, WHITE, False)], gap=2)
    cap_l = text_sprite([("CAPE TOWN", 36, YELLOW, True), ("(Tanjung Harapan)", 24, WHITE, False)], gap=2)
    year = chip("1780", 44, (0, 0, 0, 200), YELLOW, bold=True)
    dist = chip("±11.800 km (garis lurus)", 30)
    faint = {"AFRIKA": ((22.0, 6.0), 28), "INDONESIA": ((112.0, -4.5), 22), "SAMUDRA HINDIA": ((84.0, -52.0), 30),
             "AUSTRALIA": ((132.0, -24.0), 24)}
    fspr = {k: label(k, s_, (215, 215, 215)) for k, (_, s_) in faint.items()}
    frames = []
    for i in range(round(2.6 * FPS)):
        t = i / FPS
        u = ramp(t, 0.0, 0.6)                    # pull-out: 3x on Tidore -> the whole ocean
        zz = 3.0 ** (1 - u)
        lon_c = TIDORE[0] + (c0[0] - TIDORE[0]) * u
        lat_c = TIDORE[1] + (c0[1] - TIDORE[1]) * u
        yc = 760 + 100 * u
        P = Proj(k0 * zz, lon_c, lat_c, W / 2, yc, lat_ref=0)
        if u < 1:
            im = draw_map(P, path="ne_50m_land.geojson").convert("RGBA")
            scr = P
        else:
            z = 1.0 + 0.04 * (t - 0.6) / 2.0
            im = push(base, z).convert("RGBA")
            scr = lambda lon, lat, z=z: (lambda x, y: (W / 2 + (x - W / 2) * z, H / 2 + (y - H / 2) * z))(*P0(lon, lat))
        lay = Image.new("RGBA", (W * S, H * S))
        d = ImageDraw.Draw(lay)
        for k, (ll, _) in faint.items():
            put(lay, fspr[k], *scr(*ll), 0.8 * ramp(t, 0.35, 0.6))
        tx, ty = scr(*TIDORE)
        cx, cy = scr(*CAPE)
        ctrl = scr(80.0, -40.0)
        pts = [((1 - v) ** 2 * tx + 2 * (1 - v) * v * ctrl[0] + v * v * cx,
                (1 - v) ** 2 * ty + 2 * (1 - v) * v * ctrl[1] + v * v * cy) for v in np.linspace(0, 1, 90)]
        L = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
        dashed(d, pts, YELLOW + (255,), 6, upto=L * ramp(t, 0.6, 1.4))
        ah = ramp(t, 1.3, 1.45)
        if ah > 0:
            a = math.atan2(pts[-1][1] - pts[-5][1], pts[-1][0] - pts[-5][0])
            tip = (pts[-1][0] - 20 * math.cos(a), pts[-1][1] - 20 * math.sin(a))
            hd = [(tip[0] - 26 * math.cos(a + s_), tip[1] - 26 * math.sin(a + s_)) for s_ in (0.5, -0.5)]
            d.polygon([(tip[0] * S, tip[1] * S)] + [(x * S, y * S) for x, y in hd], fill=YELLOW + (round(255 * ah),))
        pt = pop(t, 0.02, 0.3)
        for k0_ in (0.15, 0.75):
            v = (t - k0_) / 0.7
            if 0 < v < 1:
                put(lay, ring_sprite(round(20 + 60 * v)), tx, ty, 1 - v)
        put(lay, pin_t, tx, ty, min(pt * 1.5, 1), pt)
        put(lay, tid_l, tx - 40, ty - 80, min(pt * 1.5, 1), pt)
        py_ = pop(t, 0.5, 0.3)
        put(lay, year, 545, 770, min(py_ * 1.5, 1), py_)
        pc = pop(t, 1.42, 0.3)
        put(lay, pin_c, cx, cy, min(pc * 1.5, 1), pc)
        put(lay, cap_l, cx + 70, cy + 80, min(pc * 1.5, 1), pc)
        pd = pop(t, 1.65, 0.3)
        put(lay, dist, 600, 1045, min(pd * 1.5, 1), pd)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


def push(im, z):
    w, h = W / z, H / z
    x0, y0 = (W - w) / 2, (H - h) / 2
    return im.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BICUBIC)


def cover():
    im = Image.open("img/H1.jpg").convert("RGB")
    a = np.asarray(im, np.float32)
    yy = np.mgrid[0:H, 0:W][0]
    a *= np.clip(0.45 + 0.55 * (yy - 380) / 420, 0.45, 1)[..., None]
    im = to_img(a).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    t = text_sprite([fit("PANGERAN TIDORE", 74, WHITE), fit("DI PENJARA MANDELA", 104, YELLOW),
                     fit("TULIS AL-QUR'AN DARI INGATAN!", 62, WHITE)], gap=10)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14))
                  .point(lambda v: min(255, int(v * 0.85))))
    put(lay, halo, W / 2, 330)
    put(lay, t, W / 2, 330)
    put(lay, text_sprite([("ilustrasi", 26, WHITE, False)]), W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover103.jpg", quality=92)
    print("img/cover103.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    for name in args or ["peta"]:
        if name == "cover":
            cover()
            continue
        frames = skema_peta()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
