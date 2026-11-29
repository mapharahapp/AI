"""Schematic animation for Titik Heran #89 (run in the episode work dir; needs ../geo/ne_10m_land.geojson from
Natural Earth, see skema68).
pulau: Nusa Tenggara (185 px per degree, north up) from west Sumbawa to central Flores, with Sumba to the south. Green dots
  pulse where wild Komodos live (Komodo, Rinca, the west and north coast of Flores), pill "komodo liar di sini"; then
  Sumbawa and Sumba light up with name pills (the names the London pair got in 1927) and get big red crosses on
  "tak ada komodo". Wild Komodos live only on Komodo, Rinca, Flores, Gili Motang and Gili Dasami (naskah #89 section 1).
Event times are seconds from the start of the clip, read off `render.py 89 plan`. Text stays out of the watermark
band (y 935-985), the title zone (y < ~700) and the captions (y >= 1210).
cover: img/cover89.jpg from H3 (the curator steering the Komodo by its tail), title "KOMODO DISETIR / LEWAT EKORNYA".
usage: python3 skema89.py [pulau|cover] [--sheet out.jpg t1,t2,...]
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, ramp, pop, encode, text_sprite
from skema35 import sheet
from skema37 import put1
from skema46 import pill, wanted
from skema68 import pulse
from skema81 import land_layer, inside, sea, finish

WHITE, GREEN, RED = (255, 255, 255), (60, 220, 110), (235, 40, 40)
# from `render.py 89 plan`: shot 7 ("Padahal," 0.05, "di" 1.09, "dua" 1.24, "pulau" 1.46, "itu" 1.69, "tak" 1.95,
# "ada" 2.13, "komodo!" 2.28, cut 3.20)
N = 97
K, LON0, LAT0, Y0 = 185.0, 116.4, -8.9, 870


def xy(lon, lat):
    return ((lon - LON0) * K, Y0 + (LAT0 - lat) * K)


DOTS = [(119.48, -8.60), (119.70, -8.68), (120.05, -8.62), (121.05, -8.45)]   # Komodo, Rinca, west and north Flores
NAMED = [("SUMBAWA", (117.2, -8.65), (250, 905), 1.10, 1.95, (118.4, -8.8)), ("SUMBA", (119.9, -9.75), (330, 1060), 1.35, 2.12, (119.9, -9.75))]
# name, a point inside the island, pill centre, pill time, cross time, cross centre


def cross(im, cx, cy, r, a, w=16):
    L = Image.new("RGBA", (W * S, H * S))
    d = ImageDraw.Draw(L)
    for (x0, y0), (x1, y1) in [((-r, -r), (r, r)), ((-r, r), (r, -r))]:
        d.line([((cx + x0) * S, (cy + y0) * S), ((cx + x1) * S, (cy + y1) * S)], fill=(0, 0, 0, int(150 * a)), width=(w + 8) * S)
    for (x0, y0), (x1, y1) in [((-r, -r), (r, r)), ((-r, r), (r, -r))]:
        d.line([((cx + x0) * S, (cy + y0) * S), ((cx + x1) * S, (cy + y1) * S)], fill=RED + (int(255 * a),), width=w * S)
    im.alpha_composite(L.resize((W, H), Image.LANCZOS))


def skema_pulau(times=None):
    base = Image.fromarray(sea().astype(np.uint8)).convert("RGBA")
    lay, polys = land_layer("../geo/ne_10m_land.geojson", xy, (116.0, 123.0, -11.2, -7.6), (84, 104, 66, 255), (160, 184, 126, 255))
    base.alpha_composite(lay)
    base = finish(base, top=700)
    hl = []
    for name, (lon, lat), lab, t0, tx, xc in NAMED:
        ring = next(r for r, _ in polys if inside(r, lon, lat))
        L = Image.new("RGBA", (W * S, H * S))
        ImageDraw.Draw(L).polygon([(x * S, y * S) for x, y in (xy(*q) for q in ring)], fill=YELLOW + (150,), outline=WHITE + (255,))
        hl.append((L.resize((W, H), Image.LANCZOS), pill(name, 34, (20, 20, 20), YELLOW + (240,), (255, 255, 255, 200)), xy(*xc), lab, t0, tx))
    here = pill("komodo liar di sini", 28, WHITE, (20, 110, 60, 230), (255, 255, 255, 180))
    names = [(pill(n, 25, (225, 235, 215), (0, 0, 0, 0), (0, 0, 0, 0)), xy(*p)) for n, p in
             [("Komodo", (119.2, -8.33)), ("Rinca", (119.62, -9.0)), ("Flores", (121.3, -8.3))]]
    frames = []
    for i in range(N):
        t = i / FPS
        if not wanted(i, times):
            frames.append(None)
            continue
        im = base.copy()
        for sp, (x, y) in names:
            put1(im, sp, x, y, a=ramp(t, 0.0, 0.3) * 0.9)
        for k, (lon, lat) in enumerate(DOTS):
            x, y = xy(lon, lat)
            pulse(im, x, y, GREEN, t, 0.1 + 0.08 * k)
        put1(im, here, 880, 902, scale=min(pop(t, 0.45, 0.3), 1.06))
        for L, sp, (px, py), (lx, ly), t0, tx in hl:
            a = ramp(t, t0, t0 + 0.15)
            if a > 0:
                Lc = L.copy()
                Lc.putalpha(Lc.getchannel("A").point(lambda v, a=a: int(v * a)))
                im.alpha_composite(Lc)
                put1(im, sp, lx, ly, scale=min(pop(t, t0, 0.3), 1.08))
            if t >= tx:
                cross(im, px, py, 62 * min(max(pop(t, tx, 0.25), 0.05), 1.08), ramp(t, tx, tx + 0.08), w=14)
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------
def cover():
    im = Image.open("img/H3.jpg").convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    a = np.asarray(im, np.float32).copy()
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    a[..., :3] *= 1 - np.clip((760 - yy) / 520, 0, 1)[..., None] * 0.55   # darker behind the title
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    t = text_sprite([("KOMODO DISETIR", 92, YELLOW, True), ("LEWAT EKORNYA", 92, WHITE, True)], gap=10)
    put1(im, t, 540, 400)
    put1(im, pill("ilustrasi", 24, WHITE), 960, 1860)
    im.convert("RGB").save("img/cover89.jpg", quality=93)
    print("img/cover89.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    for name in args or ["pulau"]:
        if name == "cover":
            cover()
            continue
        fr = {"pulau": skema_pulau}[name](times)
        if out:
            sheet(fr, name, out)
        else:
            encode(fr, f"clips/skema_{name}.mp4")
