"""Schematic animations and the cover for Titik Heran #91 (run in the episode work dir; needs ../geo/ne_50m_land.geojson
and ../geo/ne_110m_land.geojson from Natural Earth, see skema68).
peta: the Indian Ocean (17 px per degree, north up): Krakatau in the Sunda Strait pulses, sound rings spread west, a dashed
  line draws to Rodrigues (east of Mauritius) with a pill "+-4.800 km"; great-circle distance Krakatau-Rodrigues ~4.780 km
  (the VO and title say "hampir 5.000 km"). Small note: "terdengar di Rodrigues, 27 Agustus 1883".
abu: an orthographic globe turns from Indonesia to America while a hazy orange-grey belt runs west from Krakatau along the
  equator all the way round, then widens north and south; pill "abu & gas belerang Krakatau".
cover: img/cover91.jpg from Arif's H5 (the invented fire captain with a hose nozzle looking up at the red sky): title
  "GARA-GARA KRAKATAU, / PEMADAM AMERIKA / DIKERAHKAN?!" in the dark upper third, small "ilustrasi" tag.
Event times are seconds from the start of each clip, read off `render.py 91 plan`. Text stays out of the watermark
band (y 935-985), the title zone (y < ~640) and the captions (y >= 1210).
usage: python3 skema91.py [peta|abu|cover ...] [--sheet out.jpg t1,t2,...]
"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, ramp, pop, encode, dashed, text_sprite
from skema35 import sheet
from skema37 import to_img, put1, noise
from skema46 import pill, ease, wanted
from skema68 import pulse
from skema81 import land_layer, sea, finish

WHITE, ASH = (255, 255, 255), (214, 128, 70)
# from `render.py 91 plan`: peta = shot 05 ("dentumannya" 0.04, "hampir" 1.04, "lima" 1.44, "kilometer" 2.11,
# "jauhnya..." 2.70, cut 3.50); abu = shot 08 ("lalu" 0.05, "dibawa" 0.42, "angin" 0.86, "keliling" 1.23,
# "dunia." 1.74, cut 2.37)
N = {"peta": 106, "abu": 72}
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)

# ---------- peta: Krakatau -> Rodrigues ----------
K, KLON, KLAT, KX, KY = 17.0, 105.42, -6.10, 900, 620     # Krakatau (105.42 E, 6.10 S) at (900, 620)


def xy(lon, lat):
    return (KX + (lon - KLON) * K, KY + (KLAT - lat) * K)


KRAK, RODR, MAUR = xy(105.42, -6.10), xy(63.42, -19.72), xy(57.55, -20.25)


def skema_peta(times=None):
    base = Image.fromarray(sea().astype(np.uint8)).convert("RGBA")
    lay, _ = land_layer("../geo/ne_50m_land.geojson", xy, (40.0, 130.0, -45.0, 30.0), (82, 94, 64, 255), (150, 166, 120, 255))
    base.alpha_composite(lay)
    d = ImageDraw.Draw(base)
    for x, y in (RODR, MAUR):   # both islands are too small for the 1:50m outline: a small land dot
        d.ellipse([x - 7, y - 6, x + 7, y + 6], fill=(82, 94, 64, 255), outline=(150, 166, 120, 255), width=2)
    base = finish(base, top=600)
    kr = pill("Krakatau", 30, (20, 20, 20), YELLOW + (240,), (255, 255, 255, 200))
    ro = pill("Pulau Rodrigues", 28, WHITE, (10, 14, 24, 220))
    ma = pill("Mauritius", 22, (215, 220, 225), (0, 0, 0, 0), (0, 0, 0, 0))
    oc = pill("SAMUDRA HINDIA", 26, (170, 200, 225), (0, 0, 0, 0), (0, 0, 0, 0))
    km = pill("±4.800 km", 40, (20, 20, 20), YELLOW + (245,), (255, 255, 255, 210))
    note = text_sprite([("terdengar di Rodrigues, 27 Agustus 1883", 26, (230, 230, 225), False)])
    L_len = math.hypot(RODR[0] - KRAK[0], RODR[1] - KRAK[1])
    mx, my = (KRAK[0] + RODR[0]) / 2, (KRAK[1] + RODR[1]) / 2
    frames = []
    for i in range(N["peta"]):
        t = i / FPS
        if not wanted(i, times):
            frames.append(None)
            continue
        im = base.copy()
        put1(im, oc, 520, 1045, a=ramp(t, 0.1, 0.5))
        # sound rings: a new ring every 0.32 s, each grows to the Rodrigues distance in 1.6 s and fades
        R = Image.new("RGBA", (W * S, H * S))
        dr = ImageDraw.Draw(R)
        for k in range(12):
            t0 = 0.05 + 0.32 * k
            u = (t - t0) / 1.6
            if 0 < u < 1:
                r = (20 + (L_len + 30) * u) * S
                al = int(200 * (1 - u) ** 1.3 * ramp(t, t0, t0 + 0.1))
                dr.ellipse([KRAK[0] * S - r, KRAK[1] * S - r, KRAK[0] * S + r, KRAK[1] * S + r],
                           outline=(255, 214, 90, al), width=5 * S)
        im.alpha_composite(R.resize((W, H), Image.LANCZOS))
        # the dashed line Krakatau -> Rodrigues, drawn on "hampir lima ribu kilometer"
        u = ease((t - 1.0) / 1.15)
        if u > 0.01:
            Ln = Image.new("RGBA", (W * S, H * S))
            dl = ImageDraw.Draw(Ln)
            dashed(dl, [KRAK, RODR], (20, 20, 20, 170), 11, dash=26, gap=14, upto=u * L_len)
            dashed(dl, [KRAK, RODR], YELLOW + (255,), 7, dash=26, gap=14, upto=u * L_len)
            im.alpha_composite(Ln.resize((W, H), Image.LANCZOS))
        pulse(im, KRAK[0], KRAK[1], (255, 90, 40), t, 0.0)
        put1(im, kr, KRAK[0] - 10, KRAK[1] + 56, a=ramp(t, 0.0, 0.2))
        if t > 1.45:
            put1(im, km, mx + 30, my + 72, scale=min(pop(t, 1.45, 0.3), 1.06))
        if t > 2.1:
            pulse(im, RODR[0], RODR[1], (255, 70, 50), t, 2.1)
            put1(im, ro, RODR[0] + 70, RODR[1] + 58, scale=min(pop(t, 2.1, 0.3), 1.06))
            put1(im, ma, MAUR[0] + 30, MAUR[1] - 36, a=ramp(t, 2.2, 2.5))
            put1(im, note, 540, 1128, a=ramp(t, 2.3, 2.6))
        frames.append(im.convert("RGB"))
    return frames


# ---------- abu: the ash belt around the globe ----------
GX, GY, GR = 540, 862, 320          # globe centre and radius (top at y 542, under the one-line title)
TILT = math.radians(18)             # the view looks from 18 N, so America and Europe show


def land_raster(w=1440, h=720):
    """equirectangular land mask from the 1:110m outlines"""
    im = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(im)
    for f in json.load(open("../geo/ne_110m_land.geojson"))["features"]:
        g = f["geometry"]
        for p in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
            d.polygon([((q[0] + 180) / 360 * w, (90 - q[1]) / 180 * h) for q in p[0]], fill=255)
    return np.asarray(im, np.float32) / 255


def globe_coords(lon0):
    """inverse orthographic projection of every pixel in the disc: (mask, lon, lat, light)"""
    x = (XX - GX) / GR
    y = (GY - YY) / GR
    rho2 = x * x + y * y
    disc = rho2 <= 1
    z = np.sqrt(np.clip(1 - rho2, 0, 1))
    # rotate the view vector back to Earth coordinates (tilt about the x axis)
    ye = y * math.cos(TILT) + z * math.sin(TILT)
    ze = -y * math.sin(TILT) + z * math.cos(TILT)
    lat = np.degrees(np.arcsin(np.clip(ye, -1, 1)))
    lon = (np.degrees(np.arctan2(x, ze)) + lon0 + 180) % 360 - 180
    light = np.clip(0.35 + 0.75 * (0.45 * x * -1 + 0.55 * y + 0.75 * z), 0.25, 1.15)
    return disc, lon, lat, light, z


def project(lon, lat, lon0):
    la, lo = math.radians(lat), math.radians(lon - lon0)
    xe, ye, ze = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)
    y = ye * math.cos(TILT) - ze * math.sin(TILT)
    z = ye * math.sin(TILT) + ze * math.cos(TILT)
    return GX + xe * GR, GY - y * GR, z


def skema_abu(times=None):
    land = land_raster()
    lh, lw = land.shape
    haze = noise((360, 720), [(40, 0.6), (12, 0.4)], 91)    # wispy texture in lon/lat space
    rng = np.random.default_rng(5)
    stars = rng.uniform(0, 1, (160, 3))
    bg = np.zeros((H, W, 3), np.float32) + np.array((7, 9, 16), np.float32)
    for sx, sy, sb in stars:
        x0, y0 = int(sx * W), int(sy * H)
        bg[y0:y0 + 2, x0:x0 + 2] = 120 + 120 * sb
    r = np.sqrt((XX - GX) ** 2 + (YY - GY) ** 2)
    bg += np.exp(-(((r - GR) / 26) ** 2))[..., None] * np.array((40, 80, 140), np.float32) * (r > GR)[..., None]
    pl = pill("abu & gas belerang Krakatau", 30, WHITE, (10, 14, 24, 220))
    frames = []
    for i in range(N["abu"]):
        t = i / FPS
        if not wanted(i, times):
            frames.append(None)
            continue
        lon0 = 100 - 180 * ease((t - 0.15) / 2.05)          # Indonesia -> America
        disc, lon, lat, light, z = globe_coords(lon0)
        li = np.clip(((lon + 180) / 360 * lw).astype(int), 0, lw - 1)
        lj = np.clip(((90 - lat) / 180 * lh).astype(int), 0, lh - 1)
        m = land[lj, li][..., None]
        col = np.array((18, 52, 98), np.float32) * (1 - m) + np.array((86, 104, 66), np.float32) * m
        col = col * light[..., None]
        # the belt: runs west from Krakatau round the whole globe, then widens north and south
        run = ease((t - 0.25) / 1.6) * 360
        d_w = (105.4 - lon) % 360                              # degrees west of Krakatau
        head = np.clip((run - d_w) / 25, 0, 1)
        wide = ease((t - 1.55) / 0.75)
        south, north = -12 - 18 * wide, 8 + 37 * wide
        band = np.clip((lat - south) / 6, 0, 1) * np.clip((north - lat) / 6, 0, 1)
        hz = haze[np.clip(((90 - lat) / 180 * 360).astype(int), 0, 359), np.clip(((lon + 180) / 360 * 720).astype(int), 0, 719)]
        a = band * head * (0.42 + 0.38 * hz) * (0.55 + 0.45 * z)
        col = col * (1 - a[..., None]) + np.array(ASH, np.float32) * light[..., None] * a[..., None]
        out = bg.copy()
        out[disc] = col[disc]
        im = to_img(out).convert("RGBA")
        im = finish(im, top=600)
        kx, ky, kz = project(105.42, -6.10, lon0)
        if kz > 0.15:
            pulse(im, kx, ky, (255, 90, 40), t, 0.0)
        put1(im, pl, 540, 1128, a=ramp(t, 0.15, 0.45))
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------
def cover():
    im = Image.open("img/H5.jpg").convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    a = np.asarray(im, np.float32)
    a[..., :3] *= 1 - np.clip((600 - YY) / 520, 0, 1)[..., None] * 0.35   # a little darker behind the title
    im = to_img(a).convert("RGBA")
    t = text_sprite([("GARA-GARA KRAKATAU,", 76, YELLOW, True), ("PEMADAM AMERIKA", 92, WHITE, True),
                     ("DIKERAHKAN?!", 104, WHITE, True)], gap=12)
    put1(im, t, 540, 300)
    put1(im, pill("ilustrasi", 24, WHITE), 960, 1860)
    im.convert("RGB").save("img/cover91.jpg", quality=93)
    print("img/cover91.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    todo = args or ["peta", "abu", "cover"]
    fns = {"peta": skema_peta, "abu": skema_abu}
    for name in todo:
        if name == "cover":
            cover()
            continue
        fr = fns[name](times)
        if out:
            sheet(fr, name, out)
        else:
            encode(fr, f"clips/skema_{name}.mp4")
