"""Schematic animations for Titik Heran #126 (a pharmacy worker in Nuevo León, Mexico, took an empty Ferrero Rocher
cardboard display from her branch's trash for her cats, joked on TikTok about "selling" it for 500 pesos, a supplier took
it back and HR fired her on 4 Dec 2026; 150,6 million impressions in 4 days; the 12 Dec settlement paid severance), run
in the episode work dir after prep126.py.
skema_dipecat: the HR desk (H4, ilustrasi) and a red "DIPECAT!" stamp that slams down on "dipecat".
skema_titik: hands on a phone (Pixabay 174003, real, the face out of frame), darkened; a map card of Mexico pops in and
  the account's red dot falls on Monterrey, Nuevo León, and ripples, "NUEVO LEÓN, MEKSIKO" under it. The map is
  Natural Earth (ne_50m_land.geojson, ne_50m_admin_0_countries.geojson) in GEO (default /home/user/work/geo), see
  skema124.py.
skema_peso: a Mexican banknote (Pixabay 1292162, real) cut without its "50" and darkened; a yellow price tag
  "500 PESO" swings in from above and pulses on "peso".
skema_hrd: H4c (her hands at the HR desk, ilustrasi), a "4 DES" chip, and the DIPECAT stamp again on "dipecat".
skema_juta: the thumb on the phone (Pixabay 202987, darkened, continuing where its shot left off) under a counter that
  runs 0 -> 150.000.000 and lands on "juta"; a chip "impresi di medsos · 4 HARI" pops in.
skema_damai: a hand signing papers (Pixabay 198890, real; the gavel and the scales cut out, the faces out of frame) and
  a green "DAMAI" stamp that slams down on "pesangon".
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 126 plan`
(dipecat: majikannya 0.05, malah 0.86, dipecat 1.13, the shot runs 2,03 s;
titik: Karyawati 0.04, apotek 0.52, bercanda 1.25, TikTok 1.83, the shot runs 2,43 s;
peso: dijual 0.03, lima 0.57, ratus 0.73, peso 1.04, the shot runs 1,87 s;
hrd: lalu 0.04, dia 0.48, dipecat 0.71, the shot runs 1,23 s;
juta: seratus 0.05, juta 1.05, kali 1.36, medsos 1.75, the shot runs 2,50 s;
damai: dan 0.05, dapat 0.71, pesangon 1.06, the shot runs 1,97 s).
usage: python3 skema126.py [dipecat] [titik] [peso] [hrd] [juta] [damai] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, BOLD, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite
from skema35 import sheet
from skema94 import push, stamp_sprite, slam, shake
from skema120 import chip
from skema124 import vstream, map_card, dot_sprite, drop, RED
from prep107 import cover

GREEN = (40, 190, 90)
MONTERREY = (-100.31, 25.69)


def still(path, k=1.0):
    im = Image.open(path).convert("RGB")
    if k != 1.0:
        im = Image.fromarray((np.asarray(im, np.float32) * k).astype(np.uint8))
    return im


def stamped(bgs, st, cx, cy, t_st, n, zoom=0.04):
    """frames of a background (one still or a list of frames) with a stamp slamming down at t_st and a small shake"""
    frames = []
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [t_st + 0.13])
        bg = bgs[i] if isinstance(bgs, list) else bgs
        im = push(bg, 1.0 + zoom * t / (n / FPS), dx, dy).convert("RGBA")
        lay = layer()
        slam(lay, st, cx, cy, t, t_st)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- dipecat ----------
def skema_dipecat(times=None):
    """2,03 s in the plan: clip 2,4 s"""
    st = stamp_sprite("DIPECAT!", RED, 130, 7, 126, wear=0.3)
    return stamped(still("img/H4.jpg", 0.85), st, 540, 990, 1.10, round(2.4 * FPS))


# ---------- titik ----------
def skema_titik(times=None):
    """2,43 s in the plan: clip 2,8 s"""
    n = round(2.8 * FPS)
    bgs = vstream("clips/174003.mp4", 0.5, n, 2004, 1215, 2160, k=0.42, blur=2)
    card, (ox, oy) = map_card(660, 440, -102.0, 23.5, 18.0, (-125, 8, -79, 40), hi={"Mexico"}, pin=MONTERREY)
    CX, CY = 540, 930
    label = text_sprite([("NUEVO LEÓN, MEKSIKO", 38, WHITE, True)])
    dot = dot_sprite(16)
    T_CARD, T_DROP, T_LAND = 0.0, 0.15, 0.45
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bgs[i], 1.0 + 0.04 * t / 2.8).convert("RGBA")
        lay = layer()
        pc = pop(t, T_CARD, 0.28)
        put(lay, card, CX, CY, min(pc * 1.5, 1), 0.6 + 0.4 * pc)
        drop(lay, t, T_DROP, T_LAND, CX + ox, CY + oy, dot, ripples=(0.85, 1.55))
        put(lay, label, CX + ox + 10, CY + oy + 52, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- peso ----------
def tag_sprite(text="500 PESO", size=96):
    """a yellow price tag with a notched left end and a string hole, the text in black, at 2x"""
    f = ImageFont.truetype(BOLD, size * S)
    b = f.getbbox(text)
    tw, th = b[2] - b[0], b[3] - b[1]
    nx, pad = 90 * S, 34 * S
    w, h = nx + tw + 2 * pad, th + 2 * pad + 10 * S
    m = 30 * S
    sp = Image.new("RGBA", (w + 2 * m, h + 2 * m))
    d = ImageDraw.Draw(sp)
    poly = [(m, m + h / 2), (m + nx, m), (m + w, m), (m + w, m + h), (m + nx, m + h)]
    shd = Image.new("RGBA", sp.size)
    ImageDraw.Draw(shd).polygon([(x + 8 * S, y + 12 * S) for x, y in poly], fill=(0, 0, 0, 150))
    sp.alpha_composite(shd.filter(ImageFilter.GaussianBlur(10 * S)))
    d = ImageDraw.Draw(sp)
    d.polygon(poly, fill=(255, 214, 0, 255), outline=(60, 40, 0, 255))
    hx, hy, r = m + nx * 0.62, m + h / 2, 15 * S
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=(40, 30, 10, 255))
    d.text((m + nx + pad - b[0], m + (h - th) / 2 - b[1]), text, font=f, fill=(20, 16, 10, 255))
    return sp


def skema_peso(times=None):
    """1,87 s in the plan: clip 2,2 s"""
    n = round(2.2 * FPS)
    note = Image.open("img/1292162.jpg").convert("RGB")
    bg = cover(note, (0, 0, 840, 960))                    # the note's "50" and its "Pesos" side text cut off
    bg = Image.fromarray((np.asarray(bg, np.float32) * 0.55).astype(np.uint8))
    tag = tag_sprite()
    T_IN0, T_IN1, T_PESO = 0.0, 0.38, 1.04
    CX, CY = 540, 960
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.05 * t / 2.2).convert("RGBA")
        lay = layer()
        u = ramp(t, T_IN0, T_IN1)
        y = -260 + (CY + 260) * u
        swing = 16 * math.exp(-max(t - T_IN1, 0) / 0.5) * math.cos(max(t - T_IN1, 0) * 9.0) if t >= T_IN1 else 22 * (1 - u)
        sp = tag.rotate(swing, resample=Image.BICUBIC, expand=True)
        sc = 1.0 + 0.14 * math.exp(-max(t - T_PESO, 0) / 0.18) * (t >= T_PESO)
        if t >= T_PESO:
            put(lay, glow_sprite(170, YELLOW), CX, y, 0.3 * (1 - ramp(t, T_PESO, T_PESO + 0.6)))
        put(lay, sp, CX, y, 1.0, sc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- hrd ----------
def skema_hrd(times=None):
    """1,23 s in the plan: clip 1,6 s"""
    n = round(1.6 * FPS)
    bg = still("img/H4c.jpg", 0.85)
    st = stamp_sprite("DIPECAT!", RED, 130, -6, 127, wear=0.3)
    day = chip([("4 DES 2026", 46, WHITE, True)])
    T_CHIP, T_ST = 0.05, 0.68
    frames = []
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [T_ST + 0.13])
        im = push(bg, 1.0 + 0.04 * t / 1.6, dx, dy).convert("RGBA")
        lay = layer()
        pc = pop(t, T_CHIP, 0.28)
        put(lay, day, 540, 790, min(pc * 1.5, 1), pc)
        slam(lay, st, 540, 1010, t, T_ST)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- juta ----------
def skema_juta(times=None):
    """2,50 s in the plan: clip 2,9 s; 202987 continues from 1,83 s (its shot ran 1,0-1,83 s)"""
    n = round(2.9 * FPS)
    bgs = vstream("clips/202987.mp4", 1.83, n, 1312, 1215, 2160, k=0.33, blur=3)
    per = chip([("impresi di medsos · 4 HARI", 40, WHITE, True)])
    T0, T1 = 0.05, 1.02                       # lands on "juta"
    cache = {}
    frames = []
    for i in range(n):
        t = i / FPS
        im = bgs[i].convert("RGBA")
        lay = layer()
        u = ramp(t, T0, T1)
        v = int(round(150_000_000 * (1 - (1 - u) ** 3) / 100_000)) * 100_000 if u < 1 else 150_000_000
        s = f"{v:,}".replace(",", ".")
        if s not in cache:
            cache[s] = text_sprite([(s, 124, YELLOW, True)])
        land = t >= T1
        put(lay, cache[s], 540, 860, 1.0, 1.0 + 0.12 * (1 - ramp(t, T1, T1 + 0.25)) * land)
        if land:
            put(lay, glow_sprite(150, YELLOW), 540, 860, 0.28 * (1 - ramp(t, T1, T1 + 0.6)))
        pc = pop(t, 1.36, 0.3)
        put(lay, per, 540, 1080, min(pc * 1.5, 1), pc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- damai ----------
def skema_damai(times=None):
    """1,97 s in the plan: clip 2,3 s"""
    n = round(2.3 * FPS)
    bgs = vstream("clips/198890.mp4", 0.5, n, 845, 1215, 2160, k=0.72)
    st = stamp_sprite("DAMAI", GREEN, 140, 6, 128, wear=0.25)
    return stamped(bgs, st, 540, 990, 1.03, n)


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    fns = {"dipecat": skema_dipecat, "titik": skema_titik, "peso": skema_peso, "hrd": skema_hrd, "juta": skema_juta,
           "damai": skema_damai}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, f"{out[:-4]}_{name}.jpg")
        encode(frames, f"clips/skema_{name}.mp4")
