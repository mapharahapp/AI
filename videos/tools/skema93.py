"""Schematic animations for Titik Heran #93 (orangutan Ken Allen kabur), run in the episode work dir.
skema_hitung: "$0 -> $40.000" counts up over Pixabay 84594 (dollar bills), small "tahun 1987".
skema_kaus: a plain white T-shirt pops in over Pixabay 3532181 (zoo visitors, blurred); its print (a line-drawn orangutan
  face + "FREE / KEN ALLEN") stamps on, then a yellow bumper sticker "FREE KEN ALLEN" slides in; small note that this is a
  schematic, not the real 1980s design, and what the words mean.
cover: img/cover93.jpg from Arif's H6 (peeking over the wall), title + "ilustrasi".
usage: python3 skema93.py [hitung|kaus|cover] [--sheet out.jpg t1,t2,...]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, ramp, pop, encode, text_sprite, put
from skema35 import sheet
from skema37 import to_img

WHITE = (255, 255, 255)
INK = (52, 30, 16)
RUST = (178, 78, 28)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def cover_crop(path, cx=0.5):
    im = Image.open(path).convert("RGB")
    k = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x0 = round((im.width - W) * cx)
    y0 = (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


def push(im, z):
    w, h = W / z, H / z
    x0, y0 = (W - w) / 2, (H - h) / 2
    return im.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BICUBIC)


def money(v):
    return "$" + f"{v:,}".replace(",", ".")


# ---------- hitung ----------
def skema_hitung(times=None):
    """2,73 s in the plan (Kebun 0.03, menghabiskan 0.71, empat 1.38, ribu 2.04, dolar 2.29): clip 3,1 s"""
    base = cover_crop("img/84594.jpg", 0.5)
    a = np.asarray(base, np.float32)
    r = np.sqrt(((XX - W / 2) / W) ** 2 + ((YY - 800) / H) ** 2)
    a *= (0.5 * np.clip(1.1 - 1.1 * r, 0.35, 1))[..., None]
    base = to_img(a)
    sub = text_sprite([("tahun 1987", 34, WHITE, False)])
    frames = []
    n = 93
    for i in range(n):
        t = i / FPS
        im = push(base, 1 + 0.06 * i / (n - 1)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        u = ramp(t, 1.32, 2.4)
        v = int(round(40000 * u / 100)) * 100
        bump = 1 + 0.14 * float(np.exp(-((t - 2.5) / 0.1) ** 2))          # a beat when it lands on 40.000
        num = text_sprite([(money(v), 150, YELLOW, True)])
        put(lay, num, W / 2, 790, ramp(t, 0.1, 0.35), (0.85 + 0.15 * ramp(t, 0.1, 0.35)) * bump)
        put(lay, sub, W / 2, 1040, ramp(t, 0.3, 0.55))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- kaus ----------
def shirt_shape():
    """outline of a plain T-shirt, 1x coordinates"""
    return [(490, 605), (430, 618), (300, 668), (262, 760), (348, 790), (402, 752), (402, 1010), (678, 1010), (678, 752),
            (732, 790), (818, 760), (780, 668), (650, 618), (590, 605), (575, 630), (540, 642), (505, 630)]


SK, SCY = 1.22, 830          # the shirt drawn 1,22x bigger, centred lower (y 580-1074)


def sk(x, y):
    return (540 + SK * (x - 540)) * S, (SCY + SK * (y - 810)) * S


def shirt_layer():
    lay = Image.new("RGBA", (W * S, H * S))
    pts = [sk(x, y) for x, y in shirt_shape()]
    sh = Image.new("RGBA", lay.size)
    ImageDraw.Draw(sh).polygon([(x + 10 * S, y + 14 * S) for x, y in pts], fill=(0, 0, 0, 150))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12 * S)))
    d = ImageDraw.Draw(lay)
    d.polygon(pts, fill=(246, 244, 238, 255))
    d.line(pts + [pts[0]], fill=(200, 196, 188, 255), width=2 * S)
    d.arc([*sk(505, 600), *sk(575, 650)], 10, 170, fill=(200, 196, 188, 255), width=3 * S)   # collar seam
    return lay


def face_sprite():
    """a simple line-drawn orangutan face for the shirt print"""
    sp = Image.new("RGBA", (150 * S, 140 * S))
    d = ImageDraw.Draw(sp)
    cx, cy = 75 * S, 74 * S
    d.ellipse([cx - 52 * S, cy - 50 * S, cx + 52 * S, cy + 54 * S], fill=RUST + (255,))
    for k in range(-3, 4):                                                    # shaggy hair on top
        x = cx + k * 13 * S
        d.line([(x, cy - 44 * S), (x + 4 * S * k / 3, cy - 64 * S)], fill=RUST + (255,), width=6 * S)
    d.ellipse([cx - 36 * S, cy - 30 * S, cx + 36 * S, cy + 46 * S], fill=(92, 62, 50, 255))   # dark face
    d.ellipse([cx - 24 * S, cy + 6 * S, cx + 24 * S, cy + 44 * S], fill=(196, 150, 112, 255))  # muzzle
    for ex in (-15, 15):
        d.ellipse([cx + (ex - 6) * S, cy - 14 * S, cx + (ex + 6) * S, cy - 2 * S], fill=(255, 255, 255, 255))
        d.ellipse([cx + (ex - 3) * S, cy - 11 * S, cx + (ex + 3) * S, cy - 5 * S], fill=INK + (255,))
    d.arc([cx - 12 * S, cy + 18 * S, cx + 12 * S, cy + 36 * S], 20, 160, fill=INK + (255,), width=3 * S)
    return sp


def sticker_sprite():
    w, h = 560, 84
    sp = Image.new("RGBA", ((w + 40) * S, (h + 40) * S))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([20 * S, 20 * S, (w + 20) * S, (h + 20) * S], radius=12 * S, fill=YELLOW + (255,),
                        outline=INK + (255,), width=4 * S)
    t = text_sprite([("FREE KEN ALLEN", 50, INK, True)])
    sp.alpha_composite(t, ((sp.width - t.width) // 2, (sp.height - t.height) // 2))
    return sp.rotate(-6, resample=Image.BICUBIC, expand=True)


def skema_kaus(times=None):
    """3,43 s in the plan (penggemarnya 0.04, malah 0.82, kaus 1.39, Bebaskan 1.79, Ken 2.44, Allen 2.72): clip 3,8 s"""
    bg = cover_crop("img/3532181.jpg", 0.55).filter(ImageFilter.GaussianBlur(14))
    a = np.asarray(bg, np.float32) * 0.36
    bg = to_img(a)
    shirt = shirt_layer()
    face = face_sprite()
    free = text_sprite([("FREE", 60, INK, True)])
    ken = text_sprite([("KEN ALLEN", 48, INK, True)])
    sticker = sticker_sprite()
    nt = text_sprite([("skema, bukan desain aslinya · \"Free Ken Allen\" = \"Bebaskan Ken Allen\"", 24, WHITE, False)])
    note = Image.new("RGBA", (nt.width - 20 * S, 46 * S))
    ImageDraw.Draw(note).rounded_rectangle([0, 0, note.width - 1, note.height - 1], radius=10 * S, fill=(0, 0, 0, 170))
    note.alpha_composite(nt, ((note.width - nt.width) // 2, (note.height - nt.height) // 2))
    frames = []
    n = 114
    for i in range(n):
        t = i / FPS
        im = push(bg, 1 + 0.05 * i / (n - 1)).convert("RGBA")
        p = pop(t, 0.12, 0.32)
        lay = Image.new("RGBA", (W * S, H * S))
        if p > 0.01:                      # the shirt pops in, scaled about its centre (540, 810)
            if abs(p - 1) < 0.002:
                lay.alpha_composite(shirt)
            else:
                sz = (round(W * S * p), round(H * S * p))
                lay.alpha_composite(shirt.resize(sz, Image.BILINEAR), (round(540 * S * (1 - p)), round(SCY * S * (1 - p))))
        # the print stamps on: face at "malah", words at "kaus" / "Bebaskan"
        put(lay, face, 540, 714, min(pop(t, 0.78, 0.3), 1), 1.15 * pop(t, 0.78, 0.3))
        put(lay, free, 540, 826, min(pop(t, 1.36, 0.28), 1), pop(t, 1.36, 0.28))
        beat = 1 + 0.08 * np.exp(-((t - 1.95) / 0.12) ** 2)
        put(lay, ken, 540, 892, min(pop(t, 1.76, 0.28), 1), pop(t, 1.76, 0.28) * beat)
        sp = pop(t, 2.35, 0.32)
        if sp > 0:
            put(lay, sticker, 540 + 260 * (1 - min(sp, 1)), 1098, min(sp * 1.4, 1))
        put(lay, note, W / 2, 1168, ramp(t, 2.5, 2.8))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------
def cover():
    im = Image.open("img/H6.jpg").convert("RGB")
    a = np.asarray(im, np.float32)
    a *= np.clip(0.4 + 0.6 * (YY / 760), 0, 1)[..., None]      # darker top for the title
    im = to_img(a).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    t = text_sprite([("ORANGUTAN KALIMANTAN", 58, WHITE, True), ("KABUR 3 KALI...", 104, YELLOW, True),
                     ("CUMA BUAT", 72, WHITE, True), ("JALAN-JALAN!", 104, YELLOW, True)], gap=4)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14))
                  .point(lambda v: min(255, int(v * 0.8))))
    put(lay, halo, W / 2, 420)
    put(lay, t, W / 2, 420)
    tag = text_sprite([("ilustrasi", 26, WHITE, False)])
    put(lay, tag, W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover93.jpg", quality=92)
    print("img/cover93.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    todo = args or ["hitung", "kaus"]
    for name in todo:
        if name == "cover":
            cover()
            continue
        frames = {"hitung": skema_hitung, "kaus": skema_kaus}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
