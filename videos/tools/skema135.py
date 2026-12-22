"""Schematic animations for Titik Heran #135 (Nonja, the Bornean orangutan of Schönbrunn Zoo in Vienna whose camera sent
her photos to a Facebook page and paid her in raisins, Dec 2009), run in the episode work dir.
skema_post: the opening photo (Pixabay 3509788, prep134.pv3509788) shrinks into a plain post card of our own (no network's
  look or logo): "Nonja", "1 Des 2009" (the day the page opened), a KIRIM button that is pressed on "Facebook".
skema_fans: over the blurred orangutan photo 4473134 a counter runs 0 -> 3.000 -> 51.700 -> 75.000+ with the dates of
  the first two counts (NPR 3 Dec, National Geographic 7 Dec 2009; vienna.at 2011) while small hearts rise.
skema_wina: Schönbrunn palace (Pixabay 7205048), then a map card of central Europe (Natural Earth in GEO, default
  /home/user/work/geo): the red dot falls on Vienna, Austria lights up.
skema_kirim: three blurry snapshots of our own (ropes, fruit, fur; prep135.py tiles) drop in, then each gets a tick and
  a small Wi-Fi arc: sent without anyone doing anything.
skema_bantu: the forest of Kalimantan (Pixabay 233197) and a map card: a dashed line runs from Vienna to East
  Kalimantan, where a second red dot lands on "Kalimantan".
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 135 plan`
(post: upload 0.04, foto 0.32, ke 0.56, Facebook 0.74, the shot runs 1,73 s;
fans: Fans-nya 0.03, Tembus 0.83, tujuh 1.15, ribu 1.83, the shot runs 2,60 s;
wina: Namanya 0.03, Nonja 0.42, kebun 1.22, Wina 1.86, Austria 2.36, the shot runs 3,27 s;
kirim: Fotonya 0.04, Terkirim 0.74, sendiri 1.18, the shot runs 2,07 s;
bantu: buat 0.04, bantu 0.32, saudaranya 0.66, Kalimantan 1.30, the shot runs 2,33 s).
usage: python3 skema135.py [post] [fans] [wina] [kirim] [bantu] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import (W, H, FPS, S, YELLOW, WHITE, BOLD, MED, ramp, pop, layer, down, encode, text_sprite, put, dashed)
from skema35 import sheet
from skema94 import push
from skema124 import map_card, dot_sprite, drop, vstream, RED

WINA = (16.37, 48.21)
KALTIM = (117.0, -1.0)
INK = (28, 28, 34)


def dark(im, k):
    return Image.fromarray((np.asarray(im, np.float32) * k).astype(np.uint8))


def tick_sprite(r, col=RED):
    sp = Image.new("RGBA", (2 * r * S, 2 * r * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.ellipse([S, S, (2 * r - 1) * S, (2 * r - 1) * S], fill=col + (255,), outline=WHITE + (255,), width=4 * S)
    d.line([(0.56 * r * S, 1.04 * r * S), (0.88 * r * S, 1.36 * r * S), (1.46 * r * S, 0.70 * r * S)],
           fill=WHITE + (255,), width=round(0.2 * r * S), joint="curve")
    return sp


# ---------- post ----------
CARD = (180, 632, 900, 1196)                    # the post card
R1 = (0, 545, 1080, 1165)                       # the part of the opening frame the card shows
D1 = (212, 736, 868, 1113)                      # where the card shows it


def skema_post():
    """1,73 s in the plan: clip 2,1 s"""
    n = round(2.1 * FPS)
    photo = Image.open("img/3509788v.jpg").convert("RGB")
    bg = dark(photo.filter(ImageFilter.GaussianBlur(24)), 0.55)
    x0, y0, x1, y1 = CARD
    card = Image.new("RGBA", ((x1 - x0) * S, (y1 - y0) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=30 * S, fill=(252, 251, 249, 255))
    av = photo.crop((520, 780, 900, 1160)).resize((68 * S, 68 * S), Image.LANCZOS)
    m = Image.new("L", av.size, 0)
    ImageDraw.Draw(m).ellipse([0, 0, av.width - 1, av.height - 1], fill=255)
    card.paste(av, (32 * S, 18 * S), m)
    d.text((118 * S, 38 * S), "Nonja", font=ImageFont.truetype(BOLD, 32 * S), fill=INK + (255,), anchor="lm")
    d.text((118 * S, 74 * S), "1 Des 2009", font=ImageFont.truetype(MED, 25 * S), fill=(110, 110, 118, 255), anchor="lm")

    def button(text, col):
        sp = Image.new("RGBA", (656 * S, 58 * S), (0, 0, 0, 0))
        ImageDraw.Draw(sp).rounded_rectangle([0, 0, sp.width - 1, sp.height - 1], radius=16 * S, fill=col + (255,))
        ImageDraw.Draw(sp).text((328 * S, 29 * S), text, font=ImageFont.truetype(BOLD, 30 * S), fill=WHITE + (255,), anchor="mm")
        return sp
    send, sent = button("KIRIM", RED), button("TERKIRIM", (46, 140, 84))
    T_PRESS = 0.86
    frames = []
    for i in range(n):
        t = i / FPS
        u = ramp(t, 0.0, 0.42)
        im = Image.blend(photo, push(bg, 1.0 + 0.03 * t), u).convert("RGBA")
        lay = layer()
        put(lay, card, (x0 + x1) / 2, (y0 + y1) / 2, ramp(t, 0.1, 0.4))
        press = 1 - 0.06 * math.sin(min(max((t - T_PRESS) / 0.18, 0), 1) * math.pi)
        put(lay, send if t < T_PRESS + 0.1 else sent, 540, 1154, ramp(t, 0.25, 0.45), press)
        im.alpha_composite(down(lay))
        s = [a + (b - a) * u for a, b in zip((0, 0, W, H), R1)]
        q = [round(a + (b - a) * u) for a, b in zip((0, 0, W, H), D1)]
        part = photo.transform((q[2] - q[0], q[3] - q[1]), Image.EXTENT, s, Image.BICUBIC)
        im.paste(part, (q[0], q[1]))
        frames.append(im.convert("RGB"))
    return frames


# ---------- fans ----------
def heart_sprite(r):
    k = r * S
    sp = Image.new("RGBA", (round(2.4 * k), round(2.4 * k)), (0, 0, 0, 0))
    pts = []
    for a in np.linspace(0, 2 * math.pi, 80):
        x, y = 16 * math.sin(a) ** 3, 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append((1.2 * k + x / 16 * k, 1.15 * k - y / 16 * k))
    ImageDraw.Draw(sp).polygon(pts, fill=RED + (255,))
    return sp


def skema_fans():
    """2,60 s in the plan: clip 2,95 s"""
    n = round(2.95 * FPS)
    bg = dark(Image.open("img/4473134v.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(10)), 0.42)
    keys = [(0.05, 0), (0.45, 3000), (0.95, 51700), (1.83, 75000)]
    chips = [(0.40, "3 Des 2009", "3.000+"), (0.92, "7 Des 2009", "51.700+"), (1.83, "2011", "75.000+")]
    f_big = ImageFont.truetype(BOLD, 170 * S)
    unit = text_sprite([("penggemar", 44, WHITE, True)])
    cs = [text_sprite([(b, 40, YELLOW if k == 2 else WHITE, True), (a, 27, WHITE, False)], gap=12) for k, (_, a, b) in enumerate(chips)]
    rng = np.random.default_rng(3)
    hearts = [(rng.uniform(90, 990), rng.uniform(0.0, 2.1), heart_sprite(int(rng.uniform(16, 32)))) for _ in range(18)]
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.04 * t / 2.95).convert("RGBA")
        lay = layer()
        for x, t0, sp in hearts:
            v = (t - t0) / 1.3
            if 0 < v < 1:
                put(lay, sp, x + 16 * math.sin(v * 7 + x), 1190 - 480 * v, 0.85 * min(1, 4 * (1 - v)))
        v = 0
        for (ta, a), (tb, b) in zip(keys, keys[1:]):
            if t >= ta:
                v = a + (b - a) * ramp(t, ta, tb)
        txt = f"{int(v / 100) * 100 if v < 75000 else 75000:,}".replace(",", ".") + ("+" if t >= 1.83 else "")
        big = Image.new("RGBA", (1000 * S, 240 * S), (0, 0, 0, 0))
        dd = ImageDraw.Draw(big)
        dd.text((500 * S, 120 * S), txt, font=f_big, fill=YELLOW + (255,), anchor="mm", stroke_width=6 * S, stroke_fill=(0, 0, 0, 255))
        bump = 1 + 0.10 * math.sin(min(max((t - 1.83) / 0.25, 0), 1) * math.pi)
        put(lay, big, 540, 800, 1, bump)
        put(lay, unit, 540, 915)
        d = ImageDraw.Draw(lay)
        a_l = ramp(t, 0.1, 0.35)
        d.line([(200 * S, 1030 * S), (880 * S, 1030 * S)], fill=(190, 195, 205, int(170 * a_l)), width=5 * S)
        for (tk, *_), c, x in zip(chips, cs, (200, 540, 880)):
            p = pop(t, tk, 0.25)
            if p > 0:
                put(lay, dot_sprite(9), x, 1030, min(p * 2, 1), p)
                put(lay, c, x, 1100, min(p * 2, 1), 0.7 + 0.3 * p)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- wina ----------
def skema_wina():
    """3,27 s in the plan: clip 3,6 s"""
    n = round(3.6 * FPS)
    photo = Image.open("img/7205048v.jpg").convert("RGB")
    args = (640, 440, 14.5, 48.3, 26.0, (-8, 36, 36, 60))
    card0, (ox, oy) = map_card(*args, pin=WINA)
    card1, _ = map_card(*args, hi={"Austria"}, pin=WINA)
    CX, CY = 540, 930
    label = text_sprite([("WINA", 36, WHITE, True)])
    dot = dot_sprite(15)
    T_CARD, T_DROP, T_LAND, T_AT = 1.22, 1.52, 1.86, 2.36
    frames = []
    for i in range(n):
        t = i / FPS
        k = 1.0 - 0.5 * ramp(t, T_CARD - 0.1, T_CARD + 0.25)
        im = dark(push(photo, 1.0 + 0.07 * t / 3.6), k).convert("RGBA")
        lay = layer()
        pc = pop(t, T_CARD, 0.28)
        a = min(pc * 1.5, 1)
        put(lay, card0, CX, CY, a, 0.6 + 0.4 * pc)
        put(lay, card1, CX, CY, a * ramp(t, T_AT - 0.05, T_AT + 0.2), 0.6 + 0.4 * pc)
        if t >= T_DROP:
            drop(lay, t, T_DROP, T_LAND, CX + ox, CY + oy, dot, ripples=(T_LAND + 0.5,))
        put(lay, label, CX + ox + 6, CY + oy - 48, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- kirim ----------
def wifi_sprite(r):
    sp = Image.new("RGBA", (2 * r * S, round(1.3 * r) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    cx, cy = r * S, 1.12 * r * S
    for q in (0.35, 0.65, 0.95):
        d.arc([cx - q * r * S, cy - q * r * S, cx + q * r * S, cy + q * r * S], 225, 315, fill=WHITE + (255,), width=round(0.13 * r * S))
    d.ellipse([cx - 0.09 * r * S, cy - 0.09 * r * S, cx + 0.09 * r * S, cy + 0.09 * r * S], fill=WHITE + (255,))
    return sp


def skema_kirim():
    """2,07 s in the plan: clip 2,4 s"""
    n = round(2.4 * FPS)
    bg = dark(Image.open("img/H2.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(14)), 0.42)
    tiles = []
    for k, rot in enumerate((-6, 3, 7)):
        im = Image.open(f"img/tile{k + 1}.jpg").convert("RGB").resize((280 * S, 280 * S), Image.LANCZOS)
        p = Image.new("RGBA", (304 * S, 304 * S), (250, 249, 245, 255))
        p.paste(im, (12 * S, 12 * S))
        tiles.append(p.rotate(rot, expand=True, resample=Image.BICUBIC))
    tick, wifi = tick_sprite(36), wifi_sprite(44)
    pos = [(215, 960), (540, 930), (865, 960)]
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.04 * t / 2.4).convert("RGBA")
        lay = layer()
        for k, (sp, (x, y)) in enumerate(zip(tiles, pos)):
            p = pop(t, 0.02 + 0.13 * k, 0.26)
            t1 = 0.74 + 0.22 * k
            hop = 22 * math.sin(min(max((t - t1) / 0.3, 0), 1) * math.pi)
            put(lay, sp, x, y - hop, min(p * 2, 1), 0.7 + 0.3 * p)
            v = (t - t1) / 0.7
            if v > 0:
                put(lay, wifi, x, y - 185 - hop, 1.0 if (v * 3) % 1 < 0.6 or v > 1 else 0.35)
            q = pop(t, t1 + 0.05, 0.22)
            put(lay, tick, x + 104, y + 116 - hop, min(q * 2, 1), q)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- bantu ----------
def skema_bantu():
    """2,33 s in the plan: clip 2,7 s"""
    n = round(2.7 * FPS)
    vid = vstream("clips/233197.mp4", 1.0, n, 1000, 810, 1440)
    CW, CH, LON, LAT, K = 860, 460, 72.0, 22.0, 6.1
    args = (CW, CH, LON, LAT, K, (-10, -20, 160, 65))
    card, (bx, by) = map_card(*args, hi={"Indonesia", "Austria"}, pin=KALTIM)
    cx = math.cos(math.radians(LAT))
    CX, CY = 540, 920
    ax, ay = CX + (WINA[0] - LON) * K * cx, CY - (WINA[1] - LAT) * K
    zx, zy = CX + bx, CY + by
    mx, my = (ax + zx) / 2 + 40, min(ay, zy) - 60
    arc = [((1 - s) ** 2 * ax + 2 * (1 - s) * s * mx + s * s * zx, (1 - s) ** 2 * ay + 2 * (1 - s) * s * my + s * s * zy)
           for s in np.linspace(0, 1, 60)]
    L = sum(math.dist(p, q) for p, q in zip(arc, arc[1:]))
    dot = dot_sprite(14)
    lw, lk = text_sprite([("WINA", 30, WHITE, True)]), text_sprite([("KALIMANTAN", 32, WHITE, True)])
    T_LAND = 1.30
    frames = []
    for i in range(n):
        t = i / FPS
        im = dark(push(vid[i], 1.0 + 0.04 * t / 2.7), 0.85).convert("RGBA")
        lay = layer()
        pc = pop(t, 0.0, 0.26) if t else 0.3
        put(lay, card, CX, CY, min(pc * 1.5, 1), 0.7 + 0.3 * pc)
        if t > 0.12:
            put(lay, dot, ax, ay, ramp(t, 0.12, 0.25))
            put(lay, lw, ax + 4, ay + 38, ramp(t, 0.12, 0.25))
        u = ramp(t, 0.3, T_LAND)
        if u > 0:
            dashed(ImageDraw.Draw(lay), arc, YELLOW + (255,), 6, dash=22, gap=14, upto=L * u)
        if t >= T_LAND - 0.3:
            drop(lay, t, T_LAND - 0.3, T_LAND, zx, zy, dot, ripples=(T_LAND + 0.45,))
        put(lay, lk, zx - 20, zy + 46, ramp(t, T_LAND, T_LAND + 0.12))
        if t > T_LAND:
            put(lay, heart_sprite(26), zx + 70, zy - 40 - 26 * ramp(t, T_LAND, T_LAND + 0.8), pop(t, T_LAND + 0.1, 0.25))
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
    fns = {"post": skema_post, "fans": skema_fans, "wina": skema_wina, "kirim": skema_kirim, "bantu": skema_bantu}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out.replace(".jpg", f"-{name}.jpg"))
        encode(frames, f"clips/skema_{name}.mp4")
