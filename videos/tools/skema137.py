"""Schematic animations for Titik Heran #137 (day octopuses hunt with fish and punch groupers; Sampaio et al., Nature
Ecology & Evolution, 2024), run in the episode work dir.
skema_tonjok: the Muse image H5 (the grouper hangs around) pushes in slowly while a small dial fills to almost half
  ("Hampir separuh waktu ia ikut", NPR 23 Sep 2024: almost half the time they are in the group), then the punch H2, which
  has the same framing, lands with a jolt and a ring at the point of contact.
skema_laut: reef footage from the Red Sea (Pixabay 123272) and a map card (Natural Earth in GEO, default
  /home/user/work/geo): the account's red dot falls into the Red Sea; no country is named.
skema_tugas: the Muse image H3, then a sheet of squared paper "PEMBAGIAN TUGAS KELOMPOK" with one row per animal (cut out
  of the character sheet CS): goatfish = nyari, octopus = mutusin + nonjok, grouper = nungguin; the row being told gets a
  marker stroke. "SIMPAN" on the corner, the source line at the bottom.
skema_indo: Indonesia on a map card, red dots on Banggai and Wakatobi (two places in Sulawesi where Octopus cyanea is
  caught; Mongabay Indonesia 2019, draft octopus fishery plan Oct 2025), the octopus of the character sheet beside it.
skema_laporan: the group-work table (Pixabay 2557399), then the cover of a group report: "1. kamu 2. kamu 3. kamu lagi
  4. dia" and a red stamp NUMPANG NAMA on the last line.
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 137 plan`
(tonjok: Hampir 0.05, separuh 0.50, waktu 0.98, ikut 1.65, kena 2.23, tonjok 2.55, the shot runs 3,30 s;
laut: Peneliti 0.03, merekamnya 0.46, the shot runs 1,27 s;
tugas: ikan 0.04, nyari 0.59, mangsa 0.85, gurita 1.61, mutusin 2.24, the shot runs 2,97 s;
indo: Jenis 0.04, gurita 0.30, banyak 1.11, laut 1.61, Indonesia 1.79, the shot runs 2,67 s;
laporan: Kirim 0.03, temanmu 0.41, yang 0.84, cuma 1.08, numpang 1.34, nama 1.64, the shot runs 2,17 s).
usage: python3 skema137.py [tonjok] [laut] [tugas] [indo] [laporan] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, BOLD, MED, ramp, pop, layer, down, encode, text_sprite, put
from skema35 import sheet
from skema94 import push, stamp_sprite, slam, shake
from skema120 import chip
from skema124 import map_card, dot_sprite, ring_sprite, drop, vstream, RED

INK = (28, 28, 34)
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-{}.ttf"


def font(path, size):
    return ImageFont.truetype(path, size * S)


def dark(im, k):
    return im.point(lambda v: round(v * k))


def cutout(box, w):
    """an animal of the character sheet CS without its pale-grey ground, w px wide (1x), as a 2x RGBA sprite; box in
    thousandths of the sheet"""
    cs = Image.open("hf/CS.png").convert("RGB")
    im = cs.crop([round(v * cs.width / 1000) for v in box])
    a = np.asarray(im, np.int16)
    sat = a.max(2) - a.min(2)
    m = ((sat > 30) | (a.max(2) < 135)).astype(np.uint8) * 255           # coloured or dark: the animal, not the ground
    mk = Image.fromarray(m).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(9))
    fl = Image.new("L", (mk.width + 2, mk.height + 2), 0)                  # fill the holes: whatever the outside can't reach
    fl.paste(mk, (1, 1))
    ImageDraw.floodfill(fl, (0, 0), 128)
    mk = fl.crop((1, 1, 1 + mk.width, 1 + mk.height)).point(lambda v: 0 if v == 128 else 255)
    im.putalpha(mk.filter(ImageFilter.GaussianBlur(1.2)))
    im = im.crop(mk.getbbox())
    return im.resize((w * S, round(im.height * w * S / im.width)), Image.LANCZOS)


GOAT, OCTO, GROUPER = (670, 610, 1000, 747), (10, 60, 440, 475), (0, 625, 432, 845)


# ---------- tonjok ----------
HIT = (738, 866)                                 # where the arm meets the cheek in H2


def dial(frac):
    r = 74
    sp = Image.new("RGBA", (2 * (r + 10) * S, 2 * (r + 10) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    b = [10 * S, 10 * S, (2 * r + 10) * S, (2 * r + 10) * S]
    d.ellipse(b, fill=(8, 20, 40, 215))
    if frac > 0:
        d.pieslice(b, -90, -90 + 360 * frac, fill=RED + (255,))
    d.ellipse(b, outline=WHITE + (255,), width=7 * S)
    return sp


def skema_tonjok():
    """3,30 s in the plan: clip 3,65 s"""
    n = round(3.65 * FPS)
    a, b = Image.open("img/H5.jpg").convert("RGB"), Image.open("img/H2.jpg").convert("RGB")
    lab = text_sprite([("waktu ikut", 30, WHITE, True)])
    T_HIT = 2.23
    frames = []
    for i in range(n):
        t = i / FPS
        if t < T_HIT:
            im = push(a, 1.0 + 0.05 * t / T_HIT).convert("RGBA")
            lay = layer()
            p = pop(t, 0.45, 0.25)
            if p > 0:
                put(lay, dial(0.47 * ramp(t, 0.55, 1.75)), 905, 1068, min(p * 2, 1), 0.7 + 0.3 * p)
                put(lay, lab, 905, 1172, min(p, 1))
            im.alpha_composite(down(lay))
            frames.append(im.convert("RGB"))
            continue
        u = t - T_HIT
        hold = max(u - 0.3, 0)                    # the frame is held 0,3 s on the contact
        z = 1.05 + 0.10 * math.exp(-u / 0.07) + 0.03 * hold
        dx, dy = shake(t, [T_HIT], amp=16)
        k = 1 - 1 / z                             # zoom towards the point of contact
        im = push(b, z, (HIT[0] - W / 2) * k + dx, (HIT[1] - H / 2) * k + dy).convert("RGBA")
        lay = layer()
        for t0 in (0.0, 0.09):
            v = (u - t0) / 0.45
            if 0 < v < 1:
                put(lay, ring_sprite(round(24 + 150 * v)), HIT[0], HIT[1], 1 - v)
        im.alpha_composite(down(lay))
        if u < 0.1:
            im = Image.blend(im, Image.new("RGBA", im.size, (255, 255, 255, 255)), 0.45 * (1 - u / 0.1))
        frames.append(im.convert("RGB"))
    return frames


# ---------- laut ----------
def skema_laut():
    """1,27 s in the plan: clip 1,6 s"""
    n = round(1.6 * FPS)
    vid = vstream("clips/123272.mp4", 3.0, n, 2300, 1215, 2160, k=0.8)
    card, (ox, oy) = map_card(640, 430, 41.0, 21.0, 15.5, (15, 5, 70, 38), pin=(38.0, 20.8))
    CX, CY = 540, 900
    dot = dot_sprite(15)
    lab = text_sprite([("LAUT MERAH", 34, WHITE, True)])
    ch = chip([("13 perburuan direkam", 34, WHITE, True)])
    T_DROP, T_LAND = 0.10, 0.44
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(vid[i], 1.0 + 0.04 * t / 1.6).convert("RGBA")
        lay = layer()
        p = pop(t + 0.06, 0.0, 0.22)
        put(lay, card, CX, CY, min(p * 1.6, 1), 0.7 + 0.3 * p)
        if t >= T_DROP:
            drop(lay, t, T_DROP, T_LAND, CX + ox, CY + oy, dot, ripples=(T_LAND + 0.4,))
        put(lay, lab, CX + ox + 142, CY + oy - 4, ramp(t, T_LAND, T_LAND + 0.12))
        q = pop(t, 0.58, 0.22)
        put(lay, ch, CX, CY + 262, min(q * 2, 1), 0.7 + 0.3 * q)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- tugas ----------
TW, TH = 920, 540
ROWS = [(GOAT, 176, "Ikan biji nangka", "nyari", None), (OCTO, 118, "Gurita", "mutusin + nonjok", None),
        (GROUPER, 176, "Kerapu", "nungguin", RED)]
TY0, TDY = 172, 114                              # first row's centre and the row pitch from the card's top


def paper():
    """squared paper with the heading, the corner tab and the source line"""
    sp = Image.new("RGBA", (TW * S, TH * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([0, 0, TW * S - 1, TH * S - 1], radius=24 * S, fill=(252, 251, 246, 255))
    for x in range(36, TW, 36):
        d.line([(x * S, 0), (x * S, TH * S)], fill=(206, 222, 238, 255), width=S)
    for y in range(36, TH, 36):
        d.line([(0, y * S), (TW * S, y * S)], fill=(206, 222, 238, 255), width=S)
    d.text((38 * S, 58 * S), "PEMBAGIAN TUGAS KELOMPOK", font=font(BOLD, 38), fill=INK + (255,), anchor="lm")
    d.rounded_rectangle([(TW - 176) * S, 30 * S, (TW - 30) * S, 86 * S], radius=28 * S, fill=RED + (255,))
    d.text(((TW - 103) * S, 58 * S), "SIMPAN", font=font(BOLD, 28), fill=WHITE + (255,), anchor="mm")
    d.line([(38 * S, 102 * S), ((TW - 38) * S, 102 * S)], fill=INK + (255,), width=4 * S)
    d.text((TW / 2 * S, (TH - 34) * S), "13 perburuan di Laut Merah · Nature Ecology & Evolution, 2024", font=font(MED, 25),
           fill=(95, 95, 102, 255), anchor="mm")
    return sp


def skema_tugas():
    """2,97 s in the plan: clip 3,3 s"""
    n = round(3.3 * FPS)
    scene = Image.open("img/H3.jpg").convert("RGB")
    blur = dark(scene.filter(ImageFilter.GaussianBlur(12)), 0.45)
    base = paper()
    rows = []
    for box, w, who, does, col in ROWS:
        r = Image.new("RGBA", (TW * S, TDY * S), (0, 0, 0, 0))
        a = cutout(box, w)
        r.alpha_composite(a, (round(118 * S - a.width / 2), round(TDY / 2 * S - a.height / 2)))
        d = ImageDraw.Draw(r)
        d.text((226 * S, TDY / 2 * S), who, font=font(MED, 38), fill=INK + (255,), anchor="lm")
        d.text(((TW - 38) * S, TDY / 2 * S), does, font=font(BOLD, 40), fill=(col or INK) + (255,), anchor="rm")
        f = font(BOLD, 40)
        rows.append((r, f.getlength(does) / S))
    X0, Y0, T_CARD = 540 - TW / 2, 640, 0.44
    marks = (0.60, 1.62, 2.36)
    frames = []
    for i in range(n):
        t = i / FPS
        u = ramp(t, T_CARD - 0.1, T_CARD + 0.2)
        im = Image.blend(push(scene, 1.0 + 0.05 * t / 3.3), blur, u).convert("RGBA")
        lay = layer()
        p = pop(t, T_CARD, 0.24)
        if p > 0:
            put(lay, base, 540, Y0 + TH / 2, min(p * 2, 1), 0.85 + 0.15 * p)
        for k, (r, w) in enumerate(rows):
            y = Y0 + TY0 + k * TDY
            t0 = T_CARD + 0.10 + 0.12 * k
            m = ramp(t, marks[k], marks[k] + 0.22)
            if m > 0:
                x1 = X0 + TW - 24
                x0 = x1 - (w + 28)
                ImageDraw.Draw(lay).rounded_rectangle([x0 * S, (y - 34) * S, (x0 + (x1 - x0) * m) * S, (y + 34) * S], radius=10 * S,
                                                      fill=(255, 196, 190, 255) if k == 2 else YELLOW + (255,))
            put(lay, r, 540, y + 14 * (1 - ramp(t, t0, t0 + 0.2)), ramp(t, t0, t0 + 0.16))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- indo ----------
def skema_indo():
    """2,67 s in the plan: clip 3,0 s"""
    n = round(3.0 * FPS)
    bg = dark(Image.open("hf/LOC.png").convert("RGB").resize((W, 1924), Image.LANCZOS).crop((0, 0, W, H))
              .filter(ImageFilter.GaussianBlur(10)), 0.5)
    args = (1000, 440, 118.2, -2.2, 20.6, (88, -16, 150, 14))
    BANG, WAKA = (123.1, -1.7), (123.7, -5.5)
    c0, (bx, by) = map_card(*args, pin=BANG)
    c1, (wx, wy) = map_card(*args, hi={"Indonesia"}, pin=WAKA)
    CX, CY = 540, 968
    octo = cutout(OCTO, 230)
    dot = dot_sprite(14)
    lb, lw = (text_sprite([(s, 30, WHITE, True)]) for s in ("BANGGAI", "WAKATOBI"))
    T_B, T_W, T_ID = 1.10, 1.42, 1.72
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.05 * t / 3.0).convert("RGBA")
        lay = layer()
        p = pop(t + 0.06, 0.0, 0.26)
        put(lay, c0, CX, CY, min(p * 1.6, 1), 0.75 + 0.25 * p)
        put(lay, c1, CX, CY, ramp(t, 0.25, 0.5))
        q = pop(t, 0.28, 0.28)
        bob = 5 * math.sin(t * 5)
        put(lay, octo, 178, 1118 + bob, min(q * 2, 1), 0.6 + 0.4 * q)
        for t0, x, y, l, dy in ((T_B, bx, by, lb, -6), (T_W, wx, wy, lw, 4)):
            if t >= t0 - 0.3:
                drop(lay, t, t0 - 0.3, t0, CX + x, CY + y, dot, ripples=(t0 + 0.5,))
            put(lay, l, CX + x + 28 + l.width / S / 2 - 24, CY + y + dy, ramp(t, t0, t0 + 0.12))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- laporan ----------
def skema_laporan():
    """2,17 s in the plan: clip 2,5 s"""
    n = round(2.5 * FPS)
    photo = Image.open("img/2557399v.jpg").convert("RGB")
    blur = dark(photo.filter(ImageFilter.GaussianBlur(12)), 0.5)
    PW, PH = 700, 556
    sp = Image.new("RGBA", (PW * S, PH * S), (252, 251, 247, 255))
    d = ImageDraw.Draw(sp)
    d.rectangle([20 * S, 20 * S, (PW - 20) * S, (PH - 20) * S], outline=(60, 62, 72, 255), width=3 * S)
    d.text((PW / 2 * S, 72 * S), "LAPORAN KERJA KELOMPOK", font=font(SERIF.format("Bold"), 42), fill=INK + (255,), anchor="mm")
    d.line([(60 * S, 108 * S), ((PW - 60) * S, 108 * S)], fill=(60, 62, 72, 255), width=3 * S)
    d.text((78 * S, 150 * S), "Anggota:", font=font(SERIF.format("Bold"), 42), fill=INK + (255,), anchor="lm")
    names = []
    for s in ("1.  kamu", "2.  kamu", "3.  kamu lagi", "4.  dia"):
        r = Image.new("RGBA", (460 * S, 80 * S), (0, 0, 0, 0))
        ImageDraw.Draw(r).text((4 * S, 40 * S), s, font=font(SERIF.format("Regular"), 54), fill=INK + (255,), anchor="lm")
        names.append(r)
    stamp = stamp_sprite("NUMPANG NAMA", RED, 48, -5, 4, wear=0.2)
    rot = 2.0
    page = sp.rotate(rot, expand=True, resample=Image.BICUBIC)
    CX, CY = 540, 916
    r_ = math.radians(rot)
    def at(x, y):
        x, y = x - PW / 2, y - PH / 2
        return CX + x * math.cos(r_) + y * math.sin(r_), CY - x * math.sin(r_) + y * math.cos(r_)
    T_PAGE, T_STAMP = 0.32, 1.58
    frames = []
    for i in range(n):
        t = i / FPS
        u = ramp(t, T_PAGE - 0.08, T_PAGE + 0.2)
        im = Image.blend(push(photo, 1.0 + 0.05 * t / 2.5), blur, u).convert("RGBA")
        lay = layer()
        p = pop(t, T_PAGE, 0.24)
        if p > 0:
            put(lay, page, CX, CY, min(p * 2, 1), 0.85 + 0.15 * p)
        for k, r in enumerate(names):
            t0 = (0.50, 0.68, 0.86, 1.08)[k]
            put(lay, r.rotate(rot, expand=True, resample=Image.BICUBIC), *at(96 + 230, 226 + 78 * k), ramp(t, t0, t0 + 0.1))
        slam(lay, stamp, *at(470, 466), t, T_STAMP)
        im.alpha_composite(down(lay))
        dx, dy = shake(t, [T_STAMP + 0.13], amp=9)
        frames.append(push(im.convert("RGB"), 1.02, dx, dy))
    return frames


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    fns = {"tonjok": skema_tonjok, "laut": skema_laut, "tugas": skema_tugas, "indo": skema_indo, "laporan": skema_laporan}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
