"""Schematic animations for Titik Heran #90 (run in the episode work dir).
runtuh: a price line climbs steeply through the winter of 1636-37, peaks, and on "runtuh" drops straight down in red
  (a sketch of the shape historians describe, not real price data: the clip says so in small text).
virus: photo 7884877 (a yellow tulip with red flames) on black; on "corak api" the flames glow, on "virus" they pulse
  red and small virus particles pop in around the petals, with a pill "corak api = gejala virus".
Event times are seconds from the start of the clip, read off `render.py 90 plan`. Text stays out of the watermark
band (y 935-985), the title zone (y < ~640) and the captions (y >= 1210).
cover: img/cover90.jpg from H4 (the merchant holding up the tulip), title "1 UMBI TULIP / SEHARGA RUMAH?!", tag "ilustrasi".
usage: python3 skema90.py [runtuh|virus|cover] [--sheet out.jpg t1,t2,...]
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, ramp, pop, encode, text_sprite
from skema35 import sheet
from skema37 import to_img, put1, noise
from skema46 import pill, ease, wanted

WHITE, RED = (255, 255, 255), (235, 50, 40)
YY = np.mgrid[0:H, 0:W][0].astype(np.float32)

# ---------- runtuh ----------
# from `render.py 90 plan`: shot 11 ("harganya" 0.04, "runtuh." 0.67, cut 1.23)
N_RUNTUH = 40
CX0, CX1, CY0, CY1 = 150, 930, 680, 1100      # chart box (y0 top, y1 baseline)


def paper():
    u = (YY / H)[..., None]
    a = np.array((44, 38, 30), np.float32) * (1 - u) + np.array((20, 17, 14), np.float32) * u
    tex = noise((H, W), [(40, 0.6), (9, 0.4)], 90)[..., None]
    a *= 0.88 + 0.24 * tex
    a += np.exp(-(((YY - 900) / 430) ** 2))[..., None] * np.array((30, 24, 14), np.float32)
    shade = np.clip(np.maximum((640 - YY) / 380, (YY - 1190) / 260), 0, 1)[..., None] * 0.8
    a *= 1 - shade
    return to_img(np.dstack([a, np.full((H, W, 1), 255, np.float32)])).convert("RGBA")


def price_path():
    """x in 0..1 (Nov 1636 .. Feb 1637), y in 0..1 (0 = baseline): slow rise, then a steep climb to the peak"""
    xs = np.linspace(0, 0.78, 60)
    ys = 0.08 + 0.86 * (xs / 0.78) ** 2.6
    return list(zip(xs, ys))


def to_px(x, y):
    return CX0 + (CX1 - CX0) * x, CY1 - (CY1 - CY0) * y


def skema_runtuh(times=None):
    bg = paper()
    pts = price_path()
    lab_nov = text_sprite([("Nov 1636", 26, (225, 215, 195), False)])
    lab_feb = text_sprite([("Feb 1637", 30, YELLOW, True)])
    note = text_sprite([("skema bentuknya, bukan data harga asli", 24, (215, 205, 190), False)])
    frames = []
    for i in range(N_RUNTUH):
        t = i / FPS
        if not wanted(i, times):
            frames.append(None)
            continue
        im = bg.copy()
        lay = Image.new("RGBA", (W * S, H * S))
        d = ImageDraw.Draw(lay)
        # axes
        d.line([(CX0 * S, CY0 * S - 20 * S), (CX0 * S, CY1 * S), (CX1 * S + 20 * S, CY1 * S)], fill=(230, 220, 200, 230), width=5 * S)
        # rising line drawn 0.0-0.45 s
        u = ease(t / 0.45)
        k = max(2, int(len(pts) * u))
        seg = [tuple(v * S for v in to_px(x, y)) for x, y in pts[:k]]
        d.line(seg, fill=YELLOW + (255,), width=12 * S, joint="curve")
        # the drop on "runtuh" (0.62-0.80 s)
        px, py = to_px(*pts[-1])
        v = ease((t - 0.62) / 0.18)
        if v > 0:
            ey = py + (CY1 - 8 - py) * v
            d.line([(px * S, py * S), ((px + 14 * v) * S, ey * S)], fill=RED + (255,), width=14 * S)
            if v >= 1:
                d.line([((px + 14) * S, ey * S), ((CX1 - 10) * S, ey * S)], fill=RED + (255,), width=12 * S)
        if u >= 1 and v <= 0:      # the peak dot pulses before the fall
            r = (16 + 4 * np.sin(t * 30)) * S
            d.ellipse([px * S - r, py * S - r, px * S + r, py * S + r], fill=YELLOW + (255,))
        lay = lay.resize((W, H), Image.LANCZOS)
        im.alpha_composite(lay)
        put1(im, lab_nov, CX0 + 60, CY1 + 34, a=ramp(t, 0.0, 0.15))
        put1(im, lab_feb, px, CY1 + 34, a=ramp(t, 0.3, 0.45))
        if v >= 1:                 # a big red down arrow beside the drop
            a = Image.new("RGBA", (120 * S, 170 * S))
            ImageDraw.Draw(a).polygon([(35 * S, 0), (85 * S, 0), (85 * S, 100 * S), (118 * S, 100 * S), (60 * S, 168 * S),
                                       (2 * S, 100 * S), (35 * S, 100 * S)], fill=RED + (255,))
            put1(im, a, px + 110, CY0 + 170, scale=min(pop(t, 0.8, 0.25), 1.06))
        put1(im, note, 540, 1192, a=0.9 * ramp(t, 0.05, 0.2))
        frames.append(im.convert("RGB"))
    return frames


# ---------- virus ----------
# from `render.py 90 plan`: shot 14 ("corak" 0.05, "api" 0.28, "itu..." 0.60, "virus," 1.37, "yang" 2.04, cut 2.10)
N_VIRUS = 66
T_API, T_VIRUS = 0.1, 1.37
SC, FX, FY = 1.55, 536, 435        # photo scale; flower centre in the photo (852 x 1280)
OX, OY = 540 - FX * SC, 900 - FY * SC


def virus_sprite(r, seed):
    """a small virus particle: round body with knobbed spikes, red, 2x RGBA"""
    rng = np.random.default_rng(seed)
    R = int(r * S)
    sz = int(R * 3.2)
    sp = Image.new("RGBA", (sz, sz))
    d = ImageDraw.Draw(sp)
    c = sz / 2
    n = 12
    ph = rng.uniform(0, np.pi)
    for k in range(n):
        a = ph + 2 * np.pi * k / n
        x1, y1 = c + np.cos(a) * R * 1.25, c + np.sin(a) * R * 1.25
        d.line([(c + np.cos(a) * R * 0.9, c + np.sin(a) * R * 0.9), (x1, y1)], fill=(120, 10, 20, 255), width=max(2, R // 6))
        kr = R * 0.22
        d.ellipse([x1 - kr, y1 - kr, x1 + kr, y1 + kr], fill=(255, 90, 80, 255), outline=(110, 10, 20, 255), width=max(1, R // 12))
    d.ellipse([c - R, c - R, c + R, c + R], fill=(225, 40, 45, 255), outline=(110, 10, 20, 255), width=max(2, R // 7))
    for k in range(5):
        a = rng.uniform(0, 2 * np.pi); q = rng.uniform(0.2, 0.6) * R; dr = R * 0.16
        d.ellipse([c + np.cos(a) * q - dr, c + np.sin(a) * q - dr, c + np.cos(a) * q + dr, c + np.sin(a) * q + dr],
                  fill=(255, 140, 130, 255))
    return sp


def skema_virus(times=None):
    src = Image.open("img/7884877.jpg").convert("RGB")
    a = np.asarray(src).astype(np.float32)
    streak = ((a[..., 0] > 110) & (a[..., 1] < 0.55 * a[..., 0])).astype(np.float32)
    big = src.resize((round(src.width * SC), round(src.height * SC)), Image.LANCZOS)
    m = Image.fromarray((streak * 255).astype(np.uint8)).resize(big.size, Image.LANCZOS)
    base = Image.new("RGB", (W, H), (0, 0, 0)); base.paste(big, (round(OX), round(OY)))
    mk = Image.new("L", (W, H), 0); mk.paste(m, (round(OX), round(OY)))
    base_a = np.asarray(base).astype(np.float32)
    mk_a = np.asarray(mk).astype(np.float32)[..., None] / 255
    glow_a = np.asarray(mk.filter(ImageFilter.GaussianBlur(14))).astype(np.float32)[..., None] / 255
    rng = np.random.default_rng(90)
    parts = []
    for k in range(16):    # particles around and on the petals
        ang = rng.uniform(0, 2 * np.pi); rad = rng.uniform(60, 330)
        x, y = 540 + np.cos(ang) * rad * 0.95, 860 + np.sin(ang) * rad * 0.75
        parts.append((virus_sprite(rng.uniform(15, 26), k), x, y, T_VIRUS + 0.04 * k, rng.uniform(-30, 30), rng.uniform(-30, 30)))
    lab = pill("corak api = gejala virus", 32, WHITE, (120, 14, 20, 225))
    frames = []
    for i in range(N_VIRUS):
        t = i / FPS
        if not wanted(i, times):
            frames.append(None)
            continue
        hi = 0.55 * ramp(t, T_API, T_API + 0.3) * (1 - ramp(t, 1.0, 1.3))          # flames glow on "corak api"
        rv = ramp(t, T_VIRUS - 0.05, T_VIRUS + 0.12)
        pulse = rv * (0.65 + 0.35 * np.sin((t - T_VIRUS) * 14))                    # red pulse on "virus"
        img = base_a.copy()
        img += glow_a * (hi * np.array((90, 80, 40)) + pulse * np.array((160, 0, 0)))
        img = img * (1 - mk_a * pulse * 0.5) + mk_a * pulse * 0.5 * np.array((255, 30, 30))
        img *= 1 - 0.25 * rv * (1 - np.clip(glow_a * 3, 0, 1))                    # the rest darkens a little
        z = 1 + 0.05 * (t / (N_VIRUS / FPS))                                       # slow push
        im = to_img(img)
        if z > 1.001:
            w2, h2 = round(W * z), round(H * z)
            im = im.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, int((h2 - H) * 0.45), (w2 - W) // 2 + W, int((h2 - H) * 0.45) + H))
        im = im.convert("RGBA")
        for sp, x, y, t0, dx, dy in parts:
            if t >= t0:
                q = t - t0
                put1(im, sp, x + dx * q, y + dy * q, scale=min(pop(t, t0, 0.25), 1.08) * (1 + 0.06 * np.sin(q * 9)))
        if t >= T_VIRUS + 0.25:
            put1(im, lab, 540, 1175, scale=min(pop(t, T_VIRUS + 0.25, 0.3), 1.05))
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------
def cover():
    """img/cover90.jpg from H4 (the merchant on a canal quay holding up the tulip), title "1 UMBI TULIP / SEHARGA RUMAH?!" """
    im = Image.open("img/H4.png").convert("RGB").resize((W, H), Image.LANCZOS)
    a = np.asarray(im, np.float32).copy()
    a[..., :3] *= 1 - np.clip((760 - YY) / 520, 0, 1)[..., None] * 0.55   # darker behind the title
    im = to_img(a).convert("RGBA")
    t = text_sprite([("1 UMBI TULIP", 96, YELLOW, True), ("SEHARGA RUMAH?!", 76, WHITE, True)], gap=10)
    put1(im, t, 640, 300)   # right of the tulip bloom, inside the 3:4 grid crop
    put1(im, pill("ilustrasi", 24, WHITE), 960, 1860)
    im.convert("RGB").save("img/cover90.jpg", quality=93)
    print("img/cover90.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    for name in args or ["runtuh", "virus"]:
        if name == "cover":
            cover()
            continue
        fr = {"runtuh": skema_runtuh, "virus": skema_virus}[name](times)
        if out:
            sheet(fr, name, out)
        else:
            encode(fr, f"clips/skema_{name}.mp4")
