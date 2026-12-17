"""Schematic animations for Titik Heran #125 (BlackBerry Bold 9790 at half price for the first 1.000 buyers, Pacific
Place, Jakarta, 25 Nov 2011: about 5.000 came; since 4 Jan 2022 BlackBerry OS 7.1 and older no longer reliably works for
calls, SMS and data), run in the episode work dir. Helpers (vstream, map_card, drop) come from skema124.py.
skema_jakarta: a packed mall atrium seen from above (Pixabay 30745, a real clip but not Jakarta) and a map card of
  Indonesia (Natural Earth, see skema124.py); the account's red dot falls on Jakarta and ripples, "JAKARTA" under it,
  and ripples again on "pingsan".
skema_harga: the black BlackBerry Bold (Pixabay 2202189, "verizon" softened) darkened; a tag "HARGA NORMAL Rp 4,6 jt"
  pops in, is struck through in red on "Promonya", and a yellow tag "PROMO Rp 2,3 jt" pops in under it.
skema_kuota: a busy mall (Pixabay 57128, darkened) and five person icons, 1 icon = 1.000 people: the first green
  ("kuota"), then four red ones pop in up to "ribu".
skema_2022: the phone drawer (H6) darkened and blurred, a line drawing of a QWERTY phone whose screen shows signal, SMS
  and call icons; on "2022" the screen dims and "4 JAN 2022" shows, then the icons are struck out one by one, the call
  icon on "nelpon".
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 125 plan`
(jakarta: sampai 0.03, sembilan 0.44, orang 1.28, pingsan 1.66, the shot runs 2,57 s;
harga: Jakarta 0.04, dua 0.88, Promonya 1.76, cuma 2.35, seribu 2.80, pertama 3.51, the shot runs 4,30 s;
kuota: Yang 0.04, datang 0.28, sekitar 0.72, lima 1.12, ribu 1.42, the shot runs 2,17 s;
2022: sejak 0.02, dua 0.44, dua 1.19, tak 1.47, diandalkan 1.98, nelpon 2.69, the shot runs 3,40 s).
usage: python3 skema125.py [jakarta] [harga] [kuota] [2022] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, BOLD, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite
from skema35 import sheet
from skema94 import push
from skema124 import vstream, map_card, dot_sprite, drop, RED

JAKARTA = (106.85, -6.2)
GREEN = (60, 200, 100)
DARK = (18, 22, 34)


def dark_img(path, k, blur=0):
    im = Image.open(path).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x0, y0, x0 + W, y0 + H))
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    return Image.fromarray((np.asarray(im, np.float32) * k).astype(np.uint8))


# ---------- jakarta ----------
def skema_jakarta(times=None):
    """2,57 s in the plan: clip 2,9 s"""
    n = round(2.9 * FPS)
    bgs = vstream("clips/30745.mp4", 1.0, n, 656, 608, 1080, k=0.62)
    card, (ox, oy) = map_card(480, 230, 118.0, -2.5, 9.0, (92, -13, 144, 9), hi={"Indonesia"}, pin=JAKARTA)
    CX, CY = 540, 830
    label = text_sprite([("JAKARTA", 30, WHITE, True)])
    dot = dot_sprite(14)
    T_DROP, T_LAND = 0.12, 0.42
    frames = []
    for i in range(n):
        t = i / FPS
        im = bgs[i].convert("RGBA")
        lay = layer()
        pc = pop(t, 0.0, 0.28)
        put(lay, card, CX, CY, min(pc * 1.5, 1), 0.6 + 0.4 * pc)
        drop(lay, t, T_DROP, T_LAND, CX + ox, CY + oy, dot, ripples=(1.66, 1.96))
        put(lay, label, CX + ox, CY + oy + 40, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- harga ----------
def tag_sprite(lines, fill, ink, w=560):
    """a price tag: a rounded plate with a punched hole on the left, text centred"""
    t = text_sprite(lines)
    h = t.height // S + 30
    sp = Image.new("RGBA", ((w + 20) * S, (h + 20) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([10 * S, 10 * S, (w + 10) * S, (h + 10) * S], radius=22 * S, fill=fill + (255,),
                        outline=(255, 255, 255, 255), width=4 * S)
    r = 14
    d.ellipse([(40 - r) * S, (h / 2 + 10 - r) * S, (40 + r) * S, (h / 2 + 10 + r) * S], fill=DARK + (255,))
    sh = sp.copy()
    sh.putalpha(sp.getchannel("A").filter(ImageFilter.GaussianBlur(8 * S)).point(lambda v: int(v * 0.5)))
    out = Image.new("RGBA", sp.size, (0, 0, 0, 0))
    out.alpha_composite(sh, (0, 4 * S))
    out.alpha_composite(sp)
    out.alpha_composite(t, ((sp.width - t.width) // 2 + 18 * S, (sp.height - t.height) // 2))
    return out


def skema_harga(times=None):
    """4,30 s in the plan: clip 4,6 s"""
    bg = dark_img("img/2202189s.jpg", 0.5)
    old = tag_sprite([("HARGA NORMAL", 30, (60, 60, 60), True), ("Rp 4,6 jt", 84, (30, 30, 30), True)], (235, 235, 235), None)
    new = tag_sprite([("PROMO SETENGAH HARGA", 30, (40, 30, 0), True), ("Rp 2,3 jt", 96, (20, 20, 20), True)], YELLOW, None, w=600)
    T_OLD, T_STRIKE0, T_STRIKE1, T_NEW = 0.15, 1.76, 2.0, 2.05
    OX, OY, NX, NY = 540, 800, 540, 1070
    frames = []
    for i in range(round(4.6 * FPS)):
        t = i / FPS
        im = push(bg, 1.0 + 0.05 * t / 4.6).convert("RGBA")
        lay = layer()
        d = ImageDraw.Draw(lay)
        po = pop(t, T_OLD, 0.3)
        dim = 1.0 - 0.35 * ramp(t, T_STRIKE1, T_STRIKE1 + 0.3)
        put(lay, old, OX, OY, min(po * 1.5, 1) * dim, po)
        if t >= T_STRIKE0:
            u = ramp(t, T_STRIKE0, T_STRIKE1)
            x0, x1 = OX - 250, OX + 250
            d.line([(x0 * S, (OY + 30) * S), ((x0 + (x1 - x0) * u) * S, (OY + 30 - 40 * u) * S)],
                   fill=RED + (255,), width=12 * S)
        pn = pop(t, T_NEW, 0.32)
        if t >= T_NEW:
            put(lay, glow_sprite(160, YELLOW), NX, NY, 0.3 * (1 - ramp(t, T_NEW, T_NEW + 0.7)))
        put(lay, new, NX, NY, min(pn * 1.5, 1), pn)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- kuota ----------
def person_sprite(col, w=130):
    sp = Image.new("RGBA", (w * S, round(w * 1.35) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    r = w * 0.22
    cx = w / 2
    d.ellipse([(cx - r) * S, 6 * S, (cx + r) * S, (6 + 2 * r) * S], fill=col + (255,), outline=WHITE + (255,), width=4 * S)
    top = 6 + 2 * r + 8
    d.rounded_rectangle([8 * S, top * S, (w - 8) * S, (w * 1.35 - 4) * S], radius=round(w * 0.3) * S,
                        fill=col + (255,), outline=WHITE + (255,), width=4 * S)
    return sp


def skema_kuota(times=None):
    """2,17 s in the plan: clip 2,5 s"""
    n = round(2.5 * FPS)
    bgs = vstream("clips/57128.mp4", 2.0, n, 656, 608, 1080, k=0.32, blur=4)
    green, red = person_sprite(GREEN), person_sprite(RED)
    kuota = text_sprite([("KUOTA", 30, GREEN, True)])
    legend = text_sprite([("1 ikon = ±1.000 orang", 32, WHITE, True)])
    xs = [540 + (k - 2) * 180 for k in range(5)]
    T = [0.1, 0.75, 0.95, 1.15, 1.42]              # the last red one lands on "ribu"
    frames = []
    for i in range(n):
        t = i / FPS
        im = bgs[i].convert("RGBA")
        lay = layer()
        for k, x in enumerate(xs):
            p = pop(t, T[k], 0.28)
            put(lay, green if k == 0 else red, x, 830, min(p * 1.5, 1), p)
        put(lay, kuota, xs[0], 960, ramp(t, 0.3, 0.45))
        put(lay, legend, 540, 1080, ramp(t, 0.5, 0.7))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- 2022 ----------
PX, PY, PW, PH = 540, 950, 330, 500                 # the phone drawing: centre and size
SX0, SY0, SX1, SY1 = PX - 130, PY - 200, PX + 130, PY - 20


def phone_base(bg):
    lay = layer()
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([(PX - PW / 2) * S, (PY - PH / 2) * S, (PX + PW / 2) * S, (PY + PH / 2) * S], radius=60 * S,
                        fill=(235, 235, 235, 255), outline=(255, 255, 255, 255), width=5 * S)
    d.rounded_rectangle([(SX0 - 6) * S, (SY0 - 6) * S, (SX1 + 6) * S, (SY1 + 6) * S], radius=12 * S, fill=(60, 60, 60, 255))
    for row in range(4):                              # the QWERTY keys
        y = PY + 60 + row * 36
        for c in range(10):
            x = PX - 126 + c * 28
            d.rounded_rectangle([(x - 11) * S, (y - 12) * S, (x + 11) * S, (y + 12) * S], radius=5 * S,
                                fill=(200, 200, 200, 255), outline=(150, 150, 150, 255), width=1 * S)
    d.ellipse([(PX - 20) * S, (PY + 2) * S, (PX + 20) * S, (PY + 40) * S], fill=(40, 40, 40, 255))
    im = bg.convert("RGBA")
    im.alpha_composite(down(lay))
    return im


def icon(kind, col, size=62):
    sp = Image.new("RGBA", (size * S, size * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    s = size * S
    if kind == "signal":
        for k in range(4):
            h = s * (0.3 + 0.2 * k)
            x = s * (0.08 + 0.23 * k)
            d.rectangle([x, s - h, x + s * 0.16, s * 0.98], fill=col + (255,))
    elif kind == "sms":
        d.rounded_rectangle([s * 0.04, s * 0.12, s * 0.96, s * 0.72], radius=s * 0.12, fill=col + (255,))
        d.polygon([(s * 0.22, s * 0.68), (s * 0.18, s * 0.95), (s * 0.45, s * 0.7)], fill=col + (255,))
    else:                                             # a phone receiver: a thick arc with rounded ends
        d.arc([s * 0.12, s * 0.12, s * 0.88, s * 0.88], 120, 330, fill=col + (255,), width=round(s * 0.16))
        for a in (120, 330):
            x = s * 0.5 + s * 0.38 * math.cos(math.radians(a))
            y = s * 0.5 + s * 0.38 * math.sin(math.radians(a))
            d.ellipse([x - s * 0.13, y - s * 0.13, x + s * 0.13, y + s * 0.13], fill=col + (255,))
    return sp


def skema_2022(times=None):
    """3,40 s in the plan: clip 3,7 s"""
    bg = dark_img("img/H6.jpg", 0.3, blur=10)
    base = phone_base(bg)
    kinds = ["signal", "sms", "call"]
    on = [icon(k, WHITE) for k in kinds]
    off = [icon(k, (120, 120, 120)) for k in kinds]
    date = text_sprite([("4 JAN 2022", 34, YELLOW, True)])
    xs = [PX - 80, PX, PX + 80]
    IY = SY0 + 104
    names = [text_sprite([(n, 20, WHITE, True)]) for n in ("sinyal", "SMS", "telepon")]
    T_DIM, T_X = 1.19, [1.47, 1.98, 2.69]            # dims on the last "dua" of "2022"; the call icon on "nelpon"
    frames = []
    for i in range(round(3.7 * FPS)):
        t = i / FPS
        im = base.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        u = ramp(t, T_DIM, T_DIM + 0.25)
        lit = int(150 * (1 - u))
        d.rectangle([SX0 * S, SY0 * S, SX1 * S, SY1 * S], fill=(70 + lit // 2, 120 + lit // 2, 200, 255) if u < 1 else (12, 12, 14, 255))
        put(lay, date, PX, SY0 + 45, u)
        for k, x in enumerate(xs):
            put(lay, on[k] if t < T_X[k] else off[k], x, IY)
            put(lay, names[k], x, IY + 52, 1.0 if t < T_X[k] else 0.5)
            if t >= T_X[k]:
                v = ramp(t, T_X[k], T_X[k] + 0.15)
                r = 32
                d.line([((x - r) * S, (IY - r) * S), ((x - r + 2 * r * v) * S, (IY - r + 2 * r * v) * S)], fill=RED + (255,), width=9 * S)
                d.line([((x + r) * S, (IY - r) * S), ((x + r - 2 * r * v) * S, (IY - r + 2 * r * v) * S)], fill=RED + (255,), width=9 * S)
        if t >= T_X[2]:
            put(lay, glow_sprite(60, RED), xs[2], IY, 0.35 * (1 - ramp(t, T_X[2], T_X[2] + 0.6)))
        im.alpha_composite(down(lay))
        frames.append(push(im.convert("RGB"), 1.0 + 0.05 * t / 3.7))
    return frames


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    fns = {"jakarta": skema_jakarta, "harga": skema_harga, "kuota": skema_kuota, "2022": skema_2022}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, f"{out[:-4]}_{name}.jpg")
        encode(frames, f"clips/skema_{name}.mp4")
