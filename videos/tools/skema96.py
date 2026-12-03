"""Schematic animations for Titik Heran #96 (jerapah dikira qilin, Cheng Ho), run in the episode work dir.
skema_qilin: over a blurred, darkened H5 (the palace courtyard) two photo cards pop in side by side: the red qilin stamp
  (Pixabay 9972066, an illustration, labelled "QILIN · legenda") and a giraffe's head (Pixabay 5739828, labelled
  "JERAPAH"); a pulsing "=?" between them, then three trait chips: "tanduk berbalut kulit", "kuku belah", "lembut".
skema_takhta: over a blurred, darkened H4 two name cards, "KAISAR JIANWEN / keponakan" and "ZHU DI / paman, kelak
  Kaisar Yongle"; a gold crown sits over the nephew's card and slides in an arc to the uncle's, whose card lights up;
  chip "perang saudara 1399–1402".
skema_kirin: Pixabay 856839 (a giraffe at Asahikawa zoo, Japan) pushed in on its face and darkened; on "kirin!" a big
  キリン pops in, then "KIRIN = JERAPAH", then a note "Korea: 기린 (girin) · sama-sama dari kata qilin".
cover: img/cover96.jpg from H5_orig (the giraffe among kneeling rows), title over the rows, "ilustrasi".
usage: python3 skema96.py [qilin|takhta|kirin|cover] [--sheet out.jpg t1,t2,...]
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
from skema94 import cover_crop, push, dim, note_sprite, photo_card

WHITE = (255, 255, 255)
INK = (34, 30, 28)
GOLD = (255, 196, 40)
CJK = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"


def chip(text, size=30, fill=(0, 0, 0, 185), col=WHITE, bold=False):
    f = ImageFont.truetype(BOLD if bold else MED, size * S)
    b = f.getbbox(text)
    w, h = b[2] - b[0] + 36 * S, b[3] - b[1] + 26 * S
    sp = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=fill)
    d.text((18 * S - b[0], 13 * S - b[1]), text, font=f, fill=col + (255,))
    return sp


def labelled(card, text):
    """a dark strip with a label across the bottom of a photo card"""
    card = card.copy()
    m = 26 * S
    d = ImageDraw.Draw(card)
    f = ImageFont.truetype(BOLD, 30 * S)
    y1 = card.height - m
    d.rectangle([m, y1 - 58 * S, card.width - m, y1], fill=(0, 0, 0, 170))
    d.text((card.width / 2, y1 - 29 * S), text, font=f, fill=WHITE + (255,), anchor="mm")
    return card


def bg_from(path, k=0.36):
    im = Image.open(path).convert("RGB").filter(ImageFilter.GaussianBlur(22))
    return dim(im, k)


# ---------- qilin vs giraffe ----------
def skema_qilin(times=None):
    """3,03 s in the plan (hewan 0.05, suci 0.36, yang 0.76, muncul 1.03, kalau 1.54, rajanya 1.78, bijaksana 2.33)"""
    bg = bg_from("img/H5.jpg")
    q = Image.open("img/9972066.jpg").convert("RGB")
    q = q.crop((80, 40, 1200, 1160))
    q.save("img/9972066sq.jpg", quality=95)
    g = Image.open("img/5739828.jpg").convert("RGB")
    g = g.crop((150, 0, 1003, 853))
    g.save("img/5739828sq.jpg", quality=95)
    cq = labelled(photo_card("img/9972066sq.jpg", 360), "QILIN · legenda")
    cg = labelled(photo_card("img/5739828sq.jpg", 360), "JERAPAH")
    eq = text_sprite([("=?", 96, YELLOW, True)])
    chips = [chip("tanduk berbalut kulit", 38), chip("kuku belah", 38), chip("lembut", 38)]
    frames = []
    n = 99
    for i in range(n):
        t = i / FPS
        im = push(bg, 1 + 0.05 * i / (n - 1)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        p1, p2 = pop(t, 0.0, 0.3), pop(t, 0.25, 0.3)
        put(lay, cq, 282, 850, min(p1 * 1.5, 1), p1)
        put(lay, cg, 798, 850, min(p2 * 1.5, 1), p2)
        pe = pop(t, 0.55, 0.25)
        put(lay, eq, 540, 850, min(pe * 1.5, 1), pe * (1 + 0.08 * math.sin(max(t - 0.8, 0) * 9)))
        for k, (c, x, y) in enumerate(zip(chips, [540, 395, 700], [1078, 1158, 1158])):
            pc = pop(t, 0.95 + 0.4 * k, 0.25)
            put(lay, c, x, y, min(pc * 1.5, 1), pc)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- the crown moves from nephew to uncle ----------
def name_card(top, name, sub, lit=0.0):
    w, h = 452, 196
    m = 22
    sp = Image.new("RGBA", ((w + 2 * m) * S, (h + 2 * m) * S))
    sh = Image.new("RGBA", sp.size)
    ImageDraw.Draw(sh).rounded_rectangle([(m + 6) * S, (m + 10) * S, (m + w + 6) * S, (m + h + 10) * S], radius=18 * S,
                                         fill=(0, 0, 0, 180))
    sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10 * S)))
    d = ImageDraw.Draw(sp)
    fill = tuple(round(a + (b - a) * lit) for a, b in zip((248, 246, 240), (255, 236, 170)))
    d.rounded_rectangle([m * S, m * S, (m + w) * S, (m + h) * S], radius=18 * S, fill=fill + (255,),
                        outline=GOLD + (round(255 * lit),), width=6 * S)
    d.text(((m + w / 2) * S, (m + 40) * S), top, font=ImageFont.truetype(MED, 26 * S), fill=(120, 112, 100, 255), anchor="mm")
    d.text(((m + w / 2) * S, (m + 100) * S), name, font=ImageFont.truetype(BOLD, 42 * S), fill=INK + (255,), anchor="mm")
    d.text(((m + w / 2) * S, (m + 156) * S), sub, font=ImageFont.truetype(MED, 26 * S), fill=(90, 84, 76, 255), anchor="mm")
    return sp


def crown_sprite(size=120):
    s = size * S
    sp = Image.new("RGBA", (s + 40 * S, s + 40 * S))
    d = ImageDraw.Draw(sp)
    o = 20 * S
    pts = [(0.05, 0.85), (0.05, 0.3), (0.28, 0.55), (0.5, 0.12), (0.72, 0.55), (0.95, 0.3), (0.95, 0.85)]
    d.polygon([(o + x * s, o + y * s) for x, y in pts], fill=GOLD + (255,), outline=(150, 100, 0, 255))
    d.rectangle([o + 0.05 * s, o + 0.85 * s, o + 0.95 * s, o + 0.97 * s], fill=(230, 160, 20, 255))
    for x, y in [(0.05, 0.3), (0.5, 0.12), (0.95, 0.3)]:
        r = 0.07 * s
        d.ellipse([o + x * s - r, o + y * s - r, o + x * s + r, o + y * s + r], fill=(255, 235, 140, 255))
    glow = sp.getchannel("A").filter(ImageFilter.GaussianBlur(14 * S))
    halo = Image.new("RGBA", sp.size, GOLD + (0,))
    halo.putalpha(glow.point(lambda v: int(v * 0.55)))
    halo.alpha_composite(sp)
    return halo


def skema_takhta(times=None):
    """1,60 s in the plan (dari 0.05, keponakannya 0.23, sendiri 0.94): clip 1,9 s"""
    bg = bg_from("img/H4.jpg", 0.34)
    crown = crown_sprite()
    note = chip("perang saudara 1399–1402", 36)
    frames = []
    n = 57
    xl, xr, yc = 272, 808, 870
    for i in range(n):
        t = i / FPS
        im = push(bg, 1 + 0.04 * i / (n - 1)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        u = ramp(t, 0.3, 0.85)
        lit = ramp(t, 0.8, 0.95)
        p1, p2 = pop(t, 0.0, 0.25), pop(t, 0.08, 0.25)
        nl = name_card("keponakan", "KAISAR JIANWEN", "naik takhta 1398")
        nr = name_card("paman", "ZHU DI", "kelak Kaisar Yongle", lit)
        put(lay, nl, xl, yc, min(p1 * 1.5, 1) * (1 - 0.45 * lit), p1)
        put(lay, nr, xr, yc, min(p2 * 1.5, 1), p2 * (1 + 0.05 * lit))
        cx = xl + (xr - xl) * u
        cy = (yc - 175) - 120 * math.sin(math.pi * u)
        pc = pop(t, 0.05, 0.25)
        put(lay, crown, cx, cy, min(pc * 1.5, 1), pc)
        pn = pop(t, 0.95, 0.25)
        put(lay, note, 540, 1100, min(pn * 1.5, 1), pn)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- kirin ----------
def skema_kirin(times=None):
    """from the third "jerapah..." to "follow": 1,77 s in the plan, "kirin!" at 0.91: clip 2,0 s"""
    base = cover_crop("img/856839.jpg", 0.34)
    kana = Image.new("RGBA", (900 * S, 300 * S))
    d = ImageDraw.Draw(kana)
    f = ImageFont.truetype(CJK, 200 * S)
    d.text((450 * S, 150 * S), "キリン", font=f, fill=WHITE + (255,), anchor="mm", stroke_width=8 * S, stroke_fill=(0, 0, 0, 255))
    sh = kana.getchannel("A").filter(ImageFilter.GaussianBlur(10 * S))
    kana2 = Image.new("RGBA", kana.size, (0, 0, 0, 0))
    kana2.putalpha(sh.point(lambda v: int(v * 0.7)))
    kana2.alpha_composite(kana)
    eqs = text_sprite([("KIRIN = JERAPAH", 66, YELLOW, True)])
    kf = ImageFont.truetype(CJK, 34 * S)
    note = Image.new("RGBA", (800 * S, 74 * S))
    dn = ImageDraw.Draw(note)
    dn.rounded_rectangle([0, 0, note.width - 1, note.height - 1], radius=37 * S, fill=(0, 0, 0, 185))
    dn.text((note.width / 2, note.height / 2), "Korea: 기린 (girin) · sama-sama dari kata qilin", font=kf,
            fill=WHITE + (255,), anchor="mm")
    tk = 0.9
    frames = []
    n = 60
    for i in range(n):
        t = i / FPS
        z = 1.12 + 0.10 * ramp(t, 0, 2.0) + 0.06 * ramp(t, tk - 0.05, tk + 0.2)
        im = push(base, z, -40, -60)
        im = dim(im, 1 - 0.45 * ramp(t, tk - 0.1, tk + 0.15)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        pk = pop(t, tk, 0.28)
        put(lay, kana2, 540, 720, min(pk * 1.5, 1), pk)
        pe = pop(t, tk + 0.2, 0.25)
        put(lay, eqs, 540, 872, min(pe * 1.5, 1), pe)
        pn = ramp(t, tk + 0.45, tk + 0.65)
        put(lay, note, 540, 1100, pn)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------
def cover():
    im = Image.open("img/H5_orig.png").convert("RGB")
    im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS).crop((0, 0, W, H))
    a = np.asarray(im, np.float32)
    yy = np.mgrid[0:H, 0:W][0]
    a *= np.clip(1 - 0.62 * ((yy - 1020) / 380), 0.38, 1)[..., None]
    im = to_img(a).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    t = text_sprite([("JERAPAH INI BIKIN SELURUH", 58, WHITE, True), ("ISTANA CHINA", 112, YELLOW, True),
                     ("BERSUJUD!", 124, YELLOW, True)], gap=8)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14))
                  .point(lambda v: min(255, int(v * 0.85))))
    put(lay, halo, W / 2, 1330)
    put(lay, t, W / 2, 1330)
    tag = text_sprite([("ilustrasi", 26, WHITE, False)])
    put(lay, tag, W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover96.jpg", quality=92)
    print("img/cover96.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    todo = args or ["qilin", "takhta", "kirin"]
    fns = {"qilin": skema_qilin, "takhta": skema_takhta, "kirin": skema_kirin}
    for name in todo:
        if name == "cover":
            cover()
            continue
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
