"""Schematic animations for Titik Heran #94 (Agen GARBO, 27 mata-mata palsu), run in the episode work dir.
skema_agen27: over Arif's H6 (the spy before a wall of cards, face in shadow, darkened), 27 faceless agent cards (9x3) pop in,
  each stamped red "PALSU"; a green "DIGAJI ✓" stamp slams on at "menggaji" and a tick sweeps over every card; small
  "dibiayai Jerman ±US$340.000 selama perang".
skema_tolak: over H2 (the British official raising his hand), three red "DITOLAK" stamps numbered 1-2-3 land one after
  another, small "1941".
skema_pensiun: over H3 (obituary + envelope, dimmed), a "PENSIUN JANDA" form card pops in, a green "DIBAYAR JERMAN ✓"
  stamp lands at "membayar", a red "PALSU" stamp hits the widow line at "palsunya", small "jandanya juga palsu".
skema_medali: the Iron Cross photo (Pixabay 1398738, cropped) on the left, a line-drawn MBE badge (silver cross patonce,
  rose-pink ribbon with pearl-grey edges) slides in on the right; both pulse at "juga"; note that the MBE is a drawing.
cover: img/cover94.jpg from H6, title + "ilustrasi".
usage: python3 skema94.py [agen27|tolak|pensiun|medali|cover] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, BOLD, MED, ramp, pop, encode, text_sprite, put
from skema35 import sheet
from skema37 import to_img

WHITE = (255, 255, 255)
INK = (40, 32, 26)
RED = (206, 34, 30)
GREEN = (36, 168, 72)
PAPER = (238, 232, 216)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def cover_crop(path, cx=0.5):
    im = Image.open(path).convert("RGB")
    k = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x0 = round((im.width - W) * cx)
    y0 = (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


def push(im, z, dx=0.0, dy=0.0):
    w, h = W / z, H / z
    x0, y0 = (W - w) / 2 + dx, (H - h) / 2 + dy
    return im.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BICUBIC)


def dim(im, k, top=None):
    a = np.asarray(im, np.float32) * k
    return to_img(a)


def shake(t, hits, amp=7.0):
    """a short jolt after each stamp lands"""
    dx = dy = 0.0
    for h in hits:
        u = t - h
        if 0 <= u < 0.25:
            e = math.exp(-u / 0.06)
            dx += amp * e * math.sin(u * 95)
            dy += amp * 0.6 * e * math.cos(u * 80)
    return dx, dy


def note_sprite(lines, size=26):
    """small white text on a dark rounded plate"""
    t = text_sprite([(s, size, WHITE, False) for s in lines], gap=6)
    plate = Image.new("RGBA", (t.width - 18 * S, t.height - 22 * S))
    ImageDraw.Draw(plate).rounded_rectangle([0, 0, plate.width - 1, plate.height - 1], radius=12 * S, fill=(0, 0, 0, 175))
    plate.alpha_composite(t, ((plate.width - t.width) // 2, (plate.height - t.height) // 2))
    return plate


def stamp_sprite(text, col, size, rot, seed, badge=None, wear=0.45, solid=False):
    """a rubber stamp: double border, bold text, worn ink (wear 0-1), a soft dark shadow for contrast; optional number
    badge on the top-left corner; solid=True gives a filled block with white letters (legible at small sizes)"""
    f = ImageFont.truetype(BOLD, size * S)
    b = f.getbbox(text)
    tw, th = b[2] - b[0], b[3] - b[1]
    px, py = int(0.34 * size * S), int(0.24 * size * S)
    w, h = tw + 2 * px, th + 2 * py
    m = 30 * S
    sp = Image.new("RGBA", (w + 2 * m, h + 2 * m))
    d = ImageDraw.Draw(sp)
    lw = max(3 * S, size * S // 14)
    if solid:
        d.rounded_rectangle([m, m, m + w, m + h], radius=size * S // 5, fill=col + (255,))
        d.text((m + px - b[0], m + py - b[1]), text, font=f, fill=(255, 255, 255, 255))
    else:
        d.rounded_rectangle([m, m, m + w, m + h], radius=size * S // 6, outline=col + (255,), width=lw)
        g = lw + 3 * S
        d.rounded_rectangle([m + g, m + g, m + w - g, m + h - g], radius=size * S // 8, outline=col + (255,), width=max(2 * S, lw // 2))
        d.text((m + px - b[0], m + py - b[1]), text, font=f, fill=col + (255,))
    if badge:
        r = int(0.36 * size * S)
        cx, cy = m + 4 * S, m + 4 * S
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (255,))
        fb = ImageFont.truetype(BOLD, int(0.46 * size * S))
        d.text((cx, cy), badge, font=fb, fill=(255, 255, 255, 255), anchor="mm")
    rng = np.random.default_rng(seed)          # worn ink: speckled holes in the alpha
    nz = rng.random((sp.height // (3 * S) + 1, sp.width // (3 * S) + 1)).astype(np.float32)
    nz = np.asarray(Image.fromarray((nz * 255).astype(np.uint8)).resize(sp.size, Image.BILINEAR), np.float32) / 255
    al0 = sp.getchannel("A")
    al = np.asarray(al0, np.float32) * np.clip(1 - wear + 2 * wear * nz, 0, 1) * 0.95
    sp.putalpha(Image.fromarray(al.astype(np.uint8)))
    if size >= 40:
        shd = Image.new("RGBA", sp.size, (0, 0, 0, 0))
        shd.putalpha(al0.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(6 * S)).point(lambda v: int(v * 0.55)))
        shd.alpha_composite(sp)
        sp = shd
    return sp.rotate(rot, resample=Image.BICUBIC, expand=True)


def slam(lay, sp, cx, cy, t, t0, d=0.13):
    """a stamp coming down: big and faint -> full size, solid"""
    u = (t - t0) / d
    if u <= 0:
        return
    u = min(u, 1.0)
    e = 1 - (1 - u) ** 2
    put(lay, sp, cx, cy, min(1.0, 0.25 + e), 1.7 - 0.7 * e)


# ---------- agen27 ----------
CW, CH, GX, GY = 100, 128, 12, 14
COLS, ROWS = 9, 3
GX0 = (W - (COLS * CW + (COLS - 1) * GX)) / 2
GY0 = 688


def card_pos(k):
    r, c = divmod(k, COLS)
    return GX0 + c * (CW + GX) + CW / 2, GY0 + r * (CH + GY) + CH / 2


def card_sprite(k, rng):
    sp = Image.new("RGBA", ((CW + 24) * S, (CH + 24) * S))
    d = ImageDraw.Draw(sp)
    o = 12 * S
    sh = Image.new("RGBA", sp.size)
    ImageDraw.Draw(sh).rectangle([o + 4 * S, o + 6 * S, o + CW * S + 4 * S, o + CH * S + 6 * S], fill=(0, 0, 0, 150))
    sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5 * S)))
    tone = np.array(PAPER) - rng.integers(0, 18)
    d.rectangle([o, o, o + CW * S, o + CH * S], fill=tuple(int(v) for v in tone) + (255,), outline=(150, 140, 120, 255), width=S)
    cx = o + CW * S // 2
    grey = (128, 124, 118, 255)
    d.ellipse([cx - 17 * S, o + 22 * S, cx + 17 * S, o + 56 * S], fill=grey)                 # faceless head
    d.pieslice([cx - 36 * S, o + 58 * S, cx + 36 * S, o + 122 * S], 180, 360, fill=grey)      # shoulders
    fn = ImageFont.truetype(BOLD, 13 * S)
    d.text((o + 6 * S, o + 5 * S), f"#{k + 1:02d}", font=fn, fill=(90, 84, 76, 255))
    st = stamp_sprite("PALSU", RED, 21, rng.uniform(-12, 6), 100 + k, wear=0.15, solid=True)
    sp.alpha_composite(st, (cx - st.width // 2, o + 104 * S - st.height // 2))
    return sp


def tick_sprite():
    sp = Image.new("RGBA", (64 * S, 64 * S))
    d = ImageDraw.Draw(sp)
    d.ellipse([4 * S, 4 * S, 60 * S, 60 * S], fill=GREEN + (255,), outline=(255, 255, 255, 255), width=3 * S)
    d.line([(18 * S, 33 * S), (28 * S, 44 * S), (47 * S, 21 * S)], fill=(255, 255, 255, 255), width=6 * S, joint="curve")
    return sp


def skema_agen27(times=None):
    """2,60 s in the plan (dan 0.04, Nazi 0.41, menggaji 0.94, mereka 1.67, semua 1.94): clip 3,0 s"""
    bg = dim(cover_crop("img/H6.jpg"), 0.42)
    rng = np.random.default_rng(94)
    cards = [card_sprite(k, rng) for k in range(27)]
    tick = tick_sprite()
    big = stamp_sprite("DIGAJI ✓", GREEN, 108, 8, 7, wear=0.12)
    note = note_sprite(["dibiayai Jerman ±US$340.000 selama perang"], 27)
    frames = []
    n = 90
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [0.94 + 0.13])
        im = push(bg, 1 + 0.05 * i / (n - 1), dx, dy).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        for k, sp in enumerate(cards):
            t0 = 0.02 + 0.021 * k
            p = pop(t, t0, 0.22)
            cx, cy = card_pos(k)
            put(lay, sp, cx + dx, cy + dy, min(p * 1.5, 1), p)
        for k in range(27):                     # the tick sweeps over every card, "mereka semua"
            p = pop(t, 1.45 + 0.022 * k, 0.2)
            cx, cy = card_pos(k)
            put(lay, tick, cx + 30 + dx, cy - 38 + dy, min(p * 1.5, 1), 0.8 * p)
        slam(lay, big, W / 2 + dx, 896 + dy, t, 0.94)
        put(lay, note, W / 2, 1160, ramp(t, 1.25, 1.5))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- tolak ----------
def skema_tolak(times=None):
    """1,67 s in the plan (Ditolak 0.03, Inggris 0.49, tiga 0.76, kali 1.02): clip 2,0 s"""
    bg = dim(cover_crop("img/H2.jpg"), 0.72)
    hits = [0.04, 0.47, 0.90]
    spots = [(290, 735, -12), (790, 850, 9), (330, 1088, -4)]
    stamps = [stamp_sprite("DITOLAK", RED, 74, r, 20 + j, badge=str(j + 1)) for j, (_, _, r) in enumerate(spots)]
    note = note_sprite(["1941 · ditolak pihak Inggris 3 kali"], 26)   # sits under stamp 3
    frames = []
    n = 60
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [h + 0.13 for h in hits], 9)
        im = push(bg, 1 + 0.04 * i / (n - 1), dx, dy).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        for (x, y, _), sp, h in zip(spots, stamps, hits):
            slam(lay, sp, x + dx, y + dy, t, h)
        put(lay, note, W / 2, 1178, ramp(t, 1.05, 1.3))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- pensiun ----------
def form_sprite():
    w, h = 640, 270
    m = 24
    sp = Image.new("RGBA", ((w + 2 * m) * S, (h + 2 * m) * S))
    sh = Image.new("RGBA", sp.size)
    ImageDraw.Draw(sh).rectangle([(m + 8) * S, (m + 12) * S, (m + w + 8) * S, (m + h + 12) * S], fill=(0, 0, 0, 170))
    sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10 * S)))
    d = ImageDraw.Draw(sp)
    d.rectangle([m * S, m * S, (m + w) * S, (m + h) * S], fill=PAPER + (255,), outline=(160, 150, 130, 255), width=2 * S)
    fb, fm = ImageFont.truetype(BOLD, 52 * S), ImageFont.truetype(MED, 28 * S)
    d.text(((m + w / 2) * S, (m + 62) * S), "PENSIUN JANDA", font=fb, fill=INK + (255,), anchor="mm")
    d.line([((m + 40) * S, (m + 104) * S), ((m + w - 40) * S, (m + 104) * S)], fill=INK + (255,), width=2 * S)
    rows = [("almarhum:", "agen di Liverpool"), ("penerima:", "jandanya")]
    for j, (k, v) in enumerate(rows):
        y = (m + 150 + 58 * j) * S
        d.text(((m + 48) * S, y), k, font=fm, fill=(110, 100, 88, 255), anchor="lm")
        d.text(((m + 270) * S, y), v, font=fm, fill=INK + (255,), anchor="lm")
        d.line([((m + 262) * S, y + 22 * S), ((m + w - 48) * S, y + 22 * S)], fill=(170, 160, 140, 255), width=S)
    return sp


def skema_pensiun(times=None):
    """2,80 s in the plan (Jerman 0.03, membayar 0.45, pensiun 0.83, untuk 1.44, janda 1.63, palsunya 1.86): clip 3,1 s"""
    bg = dim(cover_crop("img/H3.jpg"), 0.5)
    form = form_sprite()
    paid = stamp_sprite("DIBAYAR JERMAN ✓", GREEN, 64, 7, 31, wear=0.3)
    fake = stamp_sprite("PALSU", RED, 46, -10, 32, wear=0.3)
    note = note_sprite(["jandanya juga palsu"], 30)
    frames = []
    n = 93
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [0.45 + 0.13, 1.86 + 0.13])
        im = push(bg, 1 + 0.05 * i / (n - 1), dx, dy).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        p = pop(t, 0.04, 0.28)
        put(lay, form, W / 2 + dx, 850 + dy, min(p * 1.5, 1), p)       # card 715-985, rows at y 865 and 923
        slam(lay, paid, W / 2 + 20 + dx, 1010 + dy, t, 0.45)
        slam(lay, fake, 742 + dx, 921 + dy, t, 1.86)
        put(lay, note, W / 2, 1165, ramp(t, 2.0, 2.25))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- medali ----------
def photo_card(path, w):
    im = Image.open(path).convert("RGB")
    h = round(w * im.height / im.width)
    im = im.resize((w * S, h * S), Image.LANCZOS).convert("RGBA")
    m = 26 * S
    sp = Image.new("RGBA", (im.width + 2 * m, im.height + 2 * m))
    sh = Image.new("RGBA", sp.size)
    ImageDraw.Draw(sh).rounded_rectangle([m + 8 * S, m + 12 * S, m + im.width + 8 * S, m + im.height + 12 * S], radius=18 * S, fill=(0, 0, 0, 190))
    sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12 * S)))
    mk = Image.new("L", im.size, 0)
    ImageDraw.Draw(mk).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=18 * S, fill=255)
    im.putalpha(mk)
    sp.alpha_composite(im, (m, m))
    ImageDraw.Draw(sp).rounded_rectangle([m, m, m + im.width - 1, m + im.height - 1], radius=18 * S, outline=(255, 255, 255, 230), width=3 * S)
    return sp


def mbe_sprite():
    """line drawing of an MBE badge: rose-pink ribbon with pearl-grey edges, silver cross patonce with a central medallion"""
    w, h = 420, 640
    sp = Image.new("RGBA", (w * S, h * S))
    d = ImageDraw.Draw(sp)
    cx = w / 2

    def P(pts):
        return [(x * S, y * S) for x, y in pts]

    # ribbon: a folded strip ending in a bar, then the suspension ring
    rx0, rx1, ry0, ry1 = cx - 78, cx + 78, 20, 230
    d.rectangle(P([(rx0, ry0), (rx1, ry1)]), fill=(214, 112, 140, 255))
    for x in (rx0, rx1 - 22):
        d.rectangle(P([(x, ry0), (x + 22, ry1)]), fill=(200, 202, 206, 255))
    d.polygon(P([(rx0, ry1), (rx1, ry1), (cx, ry1 + 40)]), fill=(186, 92, 118, 255))
    d.rectangle(P([(rx0, ry0), (rx1, ry1)]), outline=(80, 60, 66, 255), width=2 * S)
    d.ellipse(P([(cx - 16, ry1 + 22), (cx + 16, ry1 + 54)]), outline=(205, 208, 214, 255), width=5 * S)
    # cross patonce: four arms widening outwards, each tip split into three points
    cy, r0, r1 = 438, 34, 150
    metal, edge = (214, 218, 224, 255), (96, 100, 110, 255)
    for k in range(4):
        a = k * math.pi / 2 - math.pi / 2
        ux, uy = math.cos(a), math.sin(a)
        vx, vy = -uy, ux

        def Q(s, q):
            return (cx + ux * s + vx * q, cy + uy * s + vy * q)

        arm = [Q(r0, -18), Q(r1 - 30, -46), Q(r1 - 8, -62), Q(r1, -40), Q(r1 - 18, -20), Q(r1 + 6, 0),
               Q(r1 - 18, 20), Q(r1, 40), Q(r1 - 8, 62), Q(r1 - 30, 46), Q(r0, 18)]
        d.polygon(P(arm), fill=metal, outline=edge, width=3 * S)
        d.line(P([Q(r0 + 10, 0), Q(r1 - 26, 0)]), fill=(180, 184, 192, 255), width=2 * S)
    # central medallion with a ring for the motto band
    d.ellipse(P([(cx - 62, cy - 62), (cx + 62, cy + 62)]), fill=(196, 200, 208, 255), outline=edge, width=3 * S)
    d.ellipse(P([(cx - 42, cy - 42), (cx + 42, cy + 42)]), fill=(226, 228, 234, 255), outline=edge, width=2 * S)
    for k in range(24):                                 # dots standing for the motto letters
        a = 2 * math.pi * k / 24
        x, y = cx + 52 * math.cos(a), cy + 52 * math.sin(a)
        d.ellipse(P([(x - 2.4, y - 2.4), (x + 2.4, y + 2.4)]), fill=(110, 114, 124, 255))
    d.ellipse(P([(cx - 16, cy - 22), (cx + 16, cy + 14)]), fill=(170, 174, 184, 255))   # a plain head shape, no portrait
    d.pieslice(P([(cx - 28, cy + 4), (cx + 28, cy + 52)]), 180, 360, fill=(170, 174, 184, 255))
    gl = Image.new("RGBA", sp.size)
    ImageDraw.Draw(gl).ellipse(P([(cx - 170, cy - 170), (cx + 170, cy + 170)]), fill=(255, 255, 255, 40))
    out = gl.filter(ImageFilter.GaussianBlur(30 * S))
    out.alpha_composite(sp)
    return out


def skema_medali(times=None):
    """1,50 s in the plan (dan 0.04, Inggris 0.34, juga 0.80): clip 1,8 s"""
    bg = cover_crop("img/1398738c.jpg").filter(ImageFilter.GaussianBlur(18))
    bg = dim(bg, 0.32)
    cross = photo_card("img/1398738c.jpg", 500)
    mbe = mbe_sprite()
    lj = text_sprite([("JERMAN", 40, YELLOW, True)])
    li = text_sprite([("INGGRIS", 40, YELLOW, True)])
    note = note_sprite(["medali MBE, 1944 · skema, bukan foto medali aslinya",
                        "salah satu dari sedikit orang yang dapat medali dari dua pihak"], 27)
    frames = []
    n = 54
    for i in range(n):
        t = i / FPS
        im = push(bg, 1 + 0.04 * i / (n - 1)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        beat = 1 + 0.07 * math.exp(-((t - 0.95) / 0.11) ** 2)
        slide = ramp(t, 0.0, 0.3)                       # the photo moves left to make room
        # below the two-line title (ends ~y 570), above the caption (from ~y 1290)
        put(lay, cross, 540 - 262 * slide, 872, 1, (1 - 0.12 * slide) * beat)
        put(lay, lj, 540 - 262 * slide, 1146, ramp(t, 0.2, 0.4))
        p = pop(t, 0.28, 0.3)
        if p > 0:
            put(lay, mbe, 790 + 300 * (1 - min(p, 1)), 868, min(p * 1.6, 1), 0.85 * beat)
        put(lay, li, 790, 1146, ramp(t, 0.45, 0.65))
        put(lay, note, W / 2, 1222, ramp(t, 0.55, 0.8))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------
def cover():
    im = Image.open("img/H6.jpg").convert("RGB")
    a = np.asarray(im, np.float32)
    a *= np.clip(0.3 + 0.7 * ((YY - 120) / 820), 0.3, 1)[..., None]      # darker top for the title
    im = to_img(a).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    t = text_sprite([("PETERNAK AYAM INI", 64, WHITE, True), ("MENIPU NAZI", 112, YELLOW, True),
                     ("PAKAI", 64, WHITE, True), ("27 MATA-MATA PALSU!", 84, YELLOW, True)], gap=6)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14))
                  .point(lambda v: min(255, int(v * 0.85))))
    put(lay, halo, W / 2, 400)
    put(lay, t, W / 2, 400)
    tag = text_sprite([("ilustrasi", 26, WHITE, False)])
    put(lay, tag, W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover94.jpg", quality=92)
    print("img/cover94.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    todo = args or ["agen27", "tolak", "pensiun", "medali"]
    fns = {"agen27": skema_agen27, "tolak": skema_tolak, "pensiun": skema_pensiun, "medali": skema_medali}
    for name in todo:
        if name == "cover":
            cover()
            continue
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
