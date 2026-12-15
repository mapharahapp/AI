"""Schematic animations for Titik Heran #121 (dr. Didik Tamtomo's self-kerokan biopsy, CDK 160, 2008; beta-endorphin
up after kerokan, 2005), run in the episode work dir.
skema_kulit: a simple skin cross-section (a cream horny layer with a slightly worn top, the epidermis, the dermis with
  three capillaries); the capillaries widen on "melebar" and red cells seep out of them on "darah merembes", a few pale
  dots for the mild inflammation. No arrow says "angin".
skema_stempel: the doctor's scraped arm (img/H4c.jpg, ilustrasi) darkened a little; a green stamp "KULIT TIDAK RUSAK"
  with a tick slams on "nggak".
skema_endorfin: the man resting after kerokan (img/H6.jpg, ilustrasi) darkened; a beta-endorphin molecule (a chain of
  beads, a peptide) pops on "beta", "pereda nyeri alami tubuh" under it on "pereda", a green arrow grows up on "naik".
  No number: the sources give none.
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 121 plan`
(kulit: kapiler 0.40, melebar 0.79, darah 1.64, merembes 1.99, the shot runs 2,90 s;
stempel: kulit 0.56, nggak 0.83, rusak 1.00, the shot runs 1,63 s;
endorfin: beta 0.90, pereda 1.87, naik 2.76, the shot runs 3,30 s).
usage: python3 skema121.py [kulit] [stempel] [endorfin] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite
from skema35 import sheet
from skema108 import backdrop

RED = (205, 30, 45)
GREEN = (40, 185, 95)
DARK = (18, 22, 34)


def darkened(path, f):
    im = Image.open(path).convert("RGB")
    return Image.fromarray((np.asarray(im).astype(np.float32) * f).astype(np.uint8)).convert("RGBA")


def skema_kulit(times=None):
    """2,90 s in the plan: clip 3,3 s"""
    bg = backdrop()
    X0, X1 = 90, 990
    Y_TOP, Y_EPI, Y_DER, Y_BOT = 730, 790, 870, 1180
    tubes = [(1000, 0.0), (1075, 0.5), (1145, 1.0)]       # y of each capillary, phase of its wobble
    lab_tanduk = text_sprite([("lapisan tanduk", 32, WHITE, True)])
    lab_kap = text_sprite([("kapiler melebar", 38, YELLOW, True)])
    lab_rbc = text_sprite([("sel darah merah keluar", 38, YELLOW, True)])
    T_WIDE, T_SEEP = 0.75, 1.6
    rng = random.Random(121)
    seeps = [(rng.uniform(X0 + 30, X1 - 30), rng.choice(tubes)[0], rng.uniform(-1, 1), rng.uniform(0, 0.8))
             for _ in range(70)]
    inflam = [(rng.uniform(X0 + 30, X1 - 30), rng.uniform(Y_DER + 20, Y_BOT - 20)) for _ in range(18)]
    frames = []
    for i in range(round(3.3 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        a = ramp(t, 0.0, 0.2)
        A = round(255 * a)
        # dermis, epidermis, horny layer (its top worn by the coin: a ragged edge)
        d.rounded_rectangle([X0 * S, Y_DER * S, X1 * S, Y_BOT * S], radius=24 * S, fill=(236, 168, 160, A))
        d.rectangle([X0 * S, Y_EPI * S, X1 * S, Y_DER * S], fill=(222, 150, 128, A))
        top = [(X0, Y_EPI)]
        for k in range(0, 46):
            x = X0 + (X1 - X0) * k / 45
            top.append((x, Y_TOP + 10 * math.sin(k * 1.7) + (8 if k % 3 == 0 else 0)))
        top.append((X1, Y_EPI))
        d.polygon([(x * S, y * S) for x, y in top], fill=(244, 226, 186, A))
        # capillaries: red tubes that widen
        wide = ramp(t, T_WIDE, T_WIDE + 0.5)
        for y, ph in tubes:
            hh = 9 + 13 * wide
            pts = [(x, y + 6 * math.sin(x / 70 + ph)) for x in range(X0 + 20, X1 - 19, 10)]
            up = [(x * S, (yy - hh) * S) for x, yy in pts]
            dn = [(x * S, (yy + hh) * S) for x, yy in reversed(pts)]
            d.polygon(up + dn, fill=(170, 20, 40, A))
            d.line(up, fill=(120, 10, 25, A), width=3 * S)
            d.line(dn, fill=(120, 10, 25, A), width=3 * S)
            for k in range(14):  # red cells flowing in the tube
                x = X0 + 40 + ((k * 64 + t * 160) % (X1 - X0 - 80))
                yy = y + 6 * math.sin(x / 70 + ph)
                r = 6 + 3 * wide
                d.ellipse([(x - r) * S, (yy - r * 0.7) * S, (x + r) * S, (yy + r * 0.7) * S], fill=(235, 60, 70, A))
        # red cells seep out of the vessels
        for x, y, dirn, t0 in seeps:
            u = ramp(t, T_SEEP + t0, T_SEEP + t0 + 0.6)
            if u <= 0:
                continue
            yy = y + dirn * (14 + 38 * u)
            d.ellipse([(x - 6) * S, (yy - 4) * S, (x + 6) * S, (yy + 4) * S], fill=(235, 60, 70, round(255 * u)))
        # mild inflammation: a few pale cells
        for x, y in inflam:
            u = ramp(t, T_SEEP + 0.4, T_SEEP + 0.8)
            if u > 0:
                d.ellipse([(x - 7) * S, (y - 7) * S, (x + 7) * S, (y + 7) * S], fill=(250, 245, 235, round(210 * u)),
                          outline=(150, 120, 170, round(255 * u)), width=2 * S)
        put(lay, lab_tanduk, 250, Y_TOP - 32, ramp(t, 0.1, 0.3))
        if t >= T_WIDE:   # the yellow label changes from "kapiler melebar" to "sel darah merah keluar"
            put(lay, lab_kap, 760, Y_TOP - 32, ramp(t, T_WIDE, T_WIDE + 0.2) * (1 - ramp(t, T_SEEP - 0.12, T_SEEP)))
        if t >= T_SEEP:
            put(lay, lab_rbc, 720, Y_TOP - 32, ramp(t, T_SEEP, T_SEEP + 0.2))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


def stamp_sprite():
    """a green rubber stamp KULIT TIDAK RUSAK with a tick, rotated, at 2x"""
    t = text_sprite([("KULIT", 54, GREEN, True), ("TIDAK RUSAK", 66, GREEN, True)], gap=2)
    w, h = t.width + 150 * S, t.height + 40 * S
    sp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([6 * S, 6 * S, w - 6 * S, h - 6 * S], radius=22 * S, fill=(255, 255, 255, 215),
                        outline=GREEN + (255,), width=9 * S)
    sp.alpha_composite(t, (120 * S, (h - t.height) // 2))
    cx, cy = 72 * S, h // 2
    d.line([(cx - 30 * S, cy), (cx - 8 * S, cy + 24 * S), (cx + 34 * S, cy - 30 * S)], fill=GREEN + (255,),
           width=14 * S, joint="curve")
    return sp.rotate(-7, resample=Image.BICUBIC, expand=True)


def skema_stempel(times=None):
    """1,63 s in the plan: clip 2,0 s"""
    bg = darkened("img/H4c.jpg", 0.72)
    stamp = stamp_sprite()
    T = 0.78
    frames = []
    for i in range(round(2.0 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        if t >= T:
            u = ramp(t, T, T + 0.12)
            sc = 1.7 - 0.7 * u + 0.05 * (pop(t, T + 0.12, 0.25) - ramp(t, T + 0.12, T + 0.37))
            put(lay, stamp, W / 2, 1010, min(1.0, 0.25 + u), sc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


def molecule():
    """beta-endorphin drawn as a peptide: a zigzag chain of beads, at 2x"""
    n = 13
    w, h = 620 * S, 260 * S
    sp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    pts = [((40 + k * 45) * S, (130 + (40 if k % 2 else -40)) * S) for k in range(n)]
    d.line(pts, fill=WHITE + (230,), width=7 * S, joint="curve")
    cols = [(255, 205, 60), (120, 200, 255), (255, 140, 160), (160, 230, 150)]
    for k, (x, y) in enumerate(pts):
        r = 22 * S
        d.ellipse([x - r, y - r, x + r, y + r], fill=cols[k % 4] + (255,), outline=WHITE + (255,), width=4 * S)
    return sp


def skema_endorfin(times=None):
    """3,30 s in the plan: clip 3,7 s"""
    bg = darkened("img/H6.jpg", 0.35)
    mol = molecule()
    name = text_sprite([("β-ENDORFIN", 64, YELLOW, True)])
    sub = text_sprite([("pereda nyeri alami tubuh", 40, WHITE, True)])
    T_MOL, T_SUB, T_UP0, T_UP1 = 0.85, 1.85, 2.2, 2.85
    frames = []
    for i in range(round(3.7 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        if t >= T_MOL:
            p = pop(t, T_MOL, 0.35)
            put(lay, mol, 400, 900, min(1.0, p * 1.5), max(p, 0.01))
            put(lay, name, 400, 1050, ramp(t, T_MOL + 0.1, T_MOL + 0.3))
        if t >= T_SUB:
            put(lay, sub, 400, 1125, ramp(t, T_SUB, T_SUB + 0.2))
        if t >= T_UP0:
            u = ramp(t, T_UP0, T_UP1)
            x, yb, yt = 880, 1150, 760
            y = yb - (yb - yt) * u
            put(lay, glow_sprite(60, GREEN), x, y, 0.5 * u)
            if yb > y + 40:
                d.rectangle([(x - 26) * S, (y + 40) * S, (x + 26) * S, yb * S], fill=GREEN + (255,))
            d.polygon([((x - 70) * S, (y + 60) * S), ((x + 70) * S, (y + 60) * S), (x * S, (y - 30) * S)],
                      fill=GREEN + (255,))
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
    for name in args or ["kulit", "stempel", "endorfin"]:
        frames = {"kulit": skema_kulit, "stempel": skema_stempel, "endorfin": skema_endorfin}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
