"""Schematic animations for Titik Heran #128 (Masako Wakamiya, born 1935 in Tokyo, a bank clerk for 43 years, bought her
first computer close to 60; app makers ignored her asks for apps for old people, so she learned to code; in Feb 2017, at
81, her iPhone game Hinadan came out; at WWDC 2017 Tim Cook hugged her and called her the world's oldest app
developer), run in the episode work dir after prep128.py. She and Tim Cook are never shown.
skema_umur: fingers on a white keyboard (Pixabay 3188, real, continuing where its shot left off), darkened; an age counter
  runs 18 -> 60 and lands on "puluh", "tahun" under it, then a small beige 1990s CRT icon pops in beside it.
skema_tokyo: THE GRANNY from behind at her CRT (H1, ilustrasi); a small map card of Japan pops in over the dark window
  and the account's red dot falls on Tokyo on "Jepang", "TOKYO" under it. The map is Natural Earth
  (ne_50m_land.geojson, ne_50m_admin_0_countries.geojson) in GEO (default /home/user/work/geo), see skema124.py.
skema_surat: THE GRANNY waiting at her laptop late at night (H2b, ilustrasi); three white envelopes fly off to the right
  ("minta developer bikin aplikasi"), then a chip "0 balasan" pops in on "nggak".
skema_lencana: her back to a golden stage (H6, ilustrasi); a gold badge "DEVELOPER / TERTUA / DI DUNIA" spins in and
  lands on "tertua", a glow and a shine sweep after it.
Everything sits between the title (y < 760) and the captions (y > 1210), away from the watermark's middle and the
right edge Instagram covers with its buttons.
Event times are seconds from the start of each shot, read off `render.py 128 plan`
(umur: hampir 0.03, umur 0.30, enam 0.53, puluh 0.76, the shot runs 1,37 s;
tokyo: Masako 0.04, Wakamiya 0.46, pensiunan 1.27, bank 1.81, di 2.00, Jepang 2.12, the shot runs 2,70 s;
surat: minta 0.03, developer 0.26, bikin 0.80, aplikasi 1.11, buat 1.72, lansia 1.92, nggak 2.82, digubris 3.26, the
  shot runs 4,07 s;
lencana: dan 0.03, menyebutnya 0.18, developer 0.99, aplikasi 1.30, tertua 1.84, di 2.41, dunia 2.53, the shot runs
  3,07 s).
usage: python3 skema128.py [umur] [tokyo] [surat] [lencana] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, BOLD, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite
from skema35 import sheet
from skema94 import push, shake
from skema120 import chip
from skema124 import vstream, map_card, dot_sprite, drop, RED
from skema126 import still

TOKYO = (139.69, 35.69)
GOLD, GOLD_D, GOLD_L, INK = (226, 172, 40), (150, 100, 18), (252, 214, 96), (84, 50, 8)


# ---------- umur ----------
def crt_sprite(w=170):
    """a small beige 1990s CRT monitor with a glowing blue screen, at 2x"""
    h = int(w * 0.92)
    sp = Image.new("RGBA", (w * S, (h + 40) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([0, 0, w * S - 1, int(h * 0.82) * S], radius=16 * S, fill=(226, 214, 182, 255),
                        outline=(120, 108, 84, 255), width=3 * S)
    m = int(w * 0.11) * S
    d.rounded_rectangle([m, m, w * S - m, int(h * 0.82) * S - m], radius=10 * S, fill=(58, 112, 226, 255),
                        outline=(40, 52, 80, 255), width=3 * S)
    d.rectangle([w * S // 2 - 22 * S, int(h * 0.82) * S, w * S // 2 + 22 * S, int(h * 0.92) * S], fill=(196, 184, 150, 255))
    d.rounded_rectangle([w * S // 2 - 60 * S, int(h * 0.92) * S, w * S // 2 + 60 * S, (h + 6) * S], radius=6 * S,
                        fill=(214, 202, 170, 255), outline=(120, 108, 84, 255), width=2 * S)
    return sp


def skema_umur(times=None):
    """1,37 s in the plan: clip 1,7 s"""
    n = round(1.7 * FPS)
    bgs = vstream("clips/3188.mp4", 2.9, n, 498, 608, 1080, k=0.42)
    crt, tahun = crt_sprite(), text_sprite([("tahun", 50, WHITE, True)])
    T0, T1, T_CRT = 0.06, 0.76, 0.82                     # the counter lands on "puluh"
    cache = {}
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bgs[i], 1.0 + 0.04 * t / 1.7).convert("RGBA")
        lay = layer()
        u = ramp(t, T0, T1)
        v = 60 if t >= T1 else int(round(18 + 42 * (1 - (1 - u) ** 2)))
        if v not in cache:
            cache[v] = text_sprite([(str(v), 230, YELLOW, True)])
        land = t >= T1
        put(lay, cache[v], 400, 930, 1.0, 1.0 + 0.16 * (1 - ramp(t, T1, T1 + 0.25)) * land)
        if land:
            put(lay, glow_sprite(150, YELLOW), 400, 930, 0.35 * (1 - ramp(t, T1, T1 + 0.6)))
        put(lay, tahun, 400, 1080, ramp(t, 0.15, 0.35))
        pc = pop(t, T_CRT, 0.3)
        put(lay, crt, 760, 950, min(pc * 1.5, 1), pc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- tokyo ----------
def skema_tokyo(times=None):
    """2,70 s in the plan: clip 3,0 s"""
    n = round(3.0 * FPS)
    bg = still("img/H1.jpg")
    CW, CH, LON, LAT, K = 280, 300, 137.3, 38.0, 17.5
    card, (bx, by) = map_card(CW, CH, LON, LAT, K, (120, 25, 155, 52), hi={"Japan"}, pin=TOKYO)
    CX, CY = 815, 852
    label = text_sprite([("TOKYO", 34, WHITE, True)])
    dot = dot_sprite(13)
    T_CARD, T_DROP, T_LAND = 0.85, 1.78, 2.10            # the dot lands on "Jepang"
    x, y = CX + bx, CY + by
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.05 * t / 3.0).convert("RGBA")
        lay = layer()
        pc = pop(t, T_CARD, 0.3)
        put(lay, card, CX, CY, min(pc * 1.5, 1), 0.6 + 0.4 * pc if t >= T_CARD else 0)
        drop(lay, t, T_DROP, T_LAND, x, y, dot, ripples=(2.55,))
        put(lay, label, x - 4, y + 44, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- surat ----------
def envelope_sprite(w=150):
    h = int(w * 0.64)
    sp = Image.new("RGBA", ((w + 24) * S, (h + 24) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    o = 12 * S
    d.rounded_rectangle([o + 4 * S, o + 6 * S, o + w * S + 4 * S, o + h * S + 6 * S], radius=8 * S, fill=(0, 0, 0, 110))
    d.rounded_rectangle([o, o, o + w * S, o + h * S], radius=8 * S, fill=(250, 248, 240, 255),
                        outline=(150, 150, 150, 255), width=2 * S)
    d.line([(o + 4 * S, o + 4 * S), (o + w * S // 2, o + h * S * 0.58), (o + w * S - 4 * S, o + 4 * S)],
           fill=(150, 150, 150, 255), width=3 * S, joint="curve")
    r = 9 * S
    d.ellipse([o + w * S // 2 - r, o + h * S * 0.58 - r, o + w * S // 2 + r, o + h * S * 0.58 + r], fill=RED + (255,))
    return sp


def skema_surat(times=None):
    """4,07 s in the plan: clip 4,4 s"""
    n = round(4.4 * FPS)
    bg = still("img/H2.jpg")
    env = envelope_sprite()
    nol = chip([("0 balasan", 54, WHITE, True)])
    LAUNCH, FLY = (0.30, 0.86, 1.46), 0.95
    X0, Y0, X1, Y1 = 640, 980, 1150, 720
    T_NOL = 2.82                                          # the chip pops on "nggak"
    frames = []
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [T_NOL + 0.05], amp=4.0)
        im = push(bg, 1.0 + 0.05 * t / 4.4, dx, dy).convert("RGBA")
        lay = layer()
        for k, t0 in enumerate(LAUNCH):
            u = (t - t0) / FLY
            if 0 <= u <= 1:
                e = u * u * (3 - 2 * u)
                x = X0 + (X1 - X0) * e
                y = Y0 + (Y1 - Y0) * e - 140 * math.sin(math.pi * e)      # an arc up and away
                a = min(1.0, u * 6) * (1 - ramp(u, 0.8, 1.0))
                put(lay, env.rotate(-12 + 24 * e, resample=Image.BICUBIC, expand=True), x, y, a, 1.0 - 0.35 * e)
        pc = pop(t, T_NOL, 0.3)
        put(lay, nol, 760, 800, min(pc * 1.5, 1), pc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- lencana ----------
def badge_sprite(r=135):
    """a gold rosette badge: a toothed rim, a ring, a star and three lines of dark text, at 2x"""
    size = (2 * r + 40) * S
    sp = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    c = size / 2
    pts = []
    for k in range(72):                                   # the toothed rim: 36 teeth
        a = math.pi * 2 * k / 72
        rr = (r if k % 2 == 0 else r - 12) * S
        pts.append((c + rr * math.cos(a), c + rr * math.sin(a)))
    d.polygon(pts, fill=GOLD_D + (255,))
    for rr, col in ((r - 14, GOLD), (r - 26, GOLD_L), (r - 34, GOLD)):
        d.ellipse([c - rr * S, c - rr * S, c + rr * S, c + rr * S], fill=col + (255,))
    rr = (r - 30) * S
    d.ellipse([c - rr, c - rr, c + rr, c + rr], outline=GOLD_D + (255,), width=3 * S)
    star = []
    for k in range(10):                                   # a five-point star above the text
        a = -math.pi / 2 + math.pi * k / 5
        q = (22 if k % 2 == 0 else 9) * S
        star.append((c + q * math.cos(a), c - 62 * S + q * math.sin(a)))
    d.polygon(star, fill=INK + (255,))
    for txt, sz, dy in (("DEVELOPER", 25, -20), ("TERTUA", 52, 22), ("DI DUNIA", 25, 66)):
        f = ImageFont.truetype(BOLD, sz * S)
        d.text((c, c + dy * S), txt, font=f, fill=INK + (255,), anchor="mm")
    return sp


def shine(sp, u):
    """a soft white band sweeping across the sprite (u 0-1), kept inside its alpha"""
    band = Image.new("L", sp.size, 0)
    x = int((-0.3 + 1.6 * u) * sp.width)
    ImageDraw.Draw(band).polygon([(x - 60 * S, 0), (x + 10 * S, 0), (x - 140 * S, sp.height), (x - 210 * S, sp.height)],
                                 fill=150)
    band = Image.fromarray((np.asarray(band, np.float32) * np.asarray(sp.getchannel("A"), np.float32) / 255).astype(np.uint8))
    out = sp.copy()
    out.alpha_composite(Image.merge("RGBA", (Image.new("L", sp.size, 255),) * 3 + (band,)))
    return out


def skema_lencana(times=None):
    """3,07 s in the plan: clip 3,4 s"""
    n = round(3.4 * FPS)
    bg = still("img/H6.jpg")
    badge = badge_sprite()
    T0, T1, T_SH = 0.95, 1.84, 2.15                       # spins in from "developer", lands on "tertua"
    CX, CY = 540, 880
    frames = []
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [T1 + 0.02], amp=5.0)
        im = push(bg, 1.0 + 0.06 * t / 3.4, dx, dy).convert("RGBA")
        lay = layer()
        if t >= T0:
            u = ramp(t, T0, T1)
            sc = 0.25 + 0.75 * (1 - (1 - u) ** 3)
            sx = abs(math.cos(3 * math.pi * (1 - u))) if t < T1 else 1.0          # one and a half turns
            sp = badge if t >= T1 else badge.resize((max(2, int(badge.width * max(sx, 0.04))), badge.height),
                                                    Image.LANCZOS)
            if T_SH <= t <= T_SH + 0.5:
                sp = shine(sp, (t - T_SH) / 0.5)
            if t >= T1:
                put(lay, glow_sprite(170, (255, 210, 90)), CX, CY, 0.55 * (1 - ramp(t, T1, T1 + 0.7)))
            put(lay, sp, CX, CY, min(1.0, (t - T0) * 5), sc * (1.0 + 0.1 * (1 - ramp(t, T1, T1 + 0.2)) * (t >= T1)))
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
    fns = {"umur": skema_umur, "tokyo": skema_tokyo, "surat": skema_surat, "lencana": skema_lencana}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
