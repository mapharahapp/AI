"""Schematic animations for Titik Heran #95 (selfie monyet Sulawesi digugat), run in the episode work dir.
skema_hapus: over Pixabay 4617076 (a camera on a tripod in a forest, darkened) a request card pops in: "kepada: Wikipedia",
  "HAPUS FOTO INI", and a hatched box "selfie monyet (tidak ditampilkan)" in place of the real photo, which is never shown.
skema_ditolak: the same card over Pixabay 6626792 (a yaki, not Naruto, darkened); a red "DITOLAK" stamp slams on, the card
  slides away, a second card "PEMILIK HAK CIPTA:" gets a red "TIDAK ADA" stamp and a "domain publik" chip; small source line.
skema_lineup: a police height chart; three real yakis (Pixabay 8154785, 3066274, 8930549, none of them Naruto) slide in as
  numbered line-up photos, a "?" pops over each at "jangan-jangan", then "YANG MANA NARUTO?"; small "November 2015".
skema_ai: H3's laptop painting in a frame tagged "GAMBAR BUATAN AI" over a blurred H3; a red "HAK CIPTA DITOLAK" stamp at
  "menolak"; a chip "di AS: karya harus buatan manusia · dasarnya kasus Naruto".
cover: img/cover95.jpg from H4 (the yaki behind a judge's bench), title + "ilustrasi".
usage: python3 skema95.py [hapus|ditolak|lineup|ai|cover] [--sheet out.jpg t1,t2,...]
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
from skema94 import cover_crop, push, dim, shake, note_sprite, stamp_sprite, slam, RED, INK

WHITE = (255, 255, 255)
CARD = (248, 246, 240)


def card_base(w, h):
    """a white card with a soft shadow, as a 2x sprite (m px margin)"""
    m = 26
    sp = Image.new("RGBA", ((w + 2 * m) * S, (h + 2 * m) * S))
    sh = Image.new("RGBA", sp.size)
    ImageDraw.Draw(sh).rounded_rectangle([(m + 8) * S, (m + 12) * S, (m + w + 8) * S, (m + h + 12) * S], radius=18 * S,
                                         fill=(0, 0, 0, 180))
    sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12 * S)))
    ImageDraw.Draw(sp).rounded_rectangle([m * S, m * S, (m + w) * S, (m + h) * S], radius=18 * S, fill=CARD + (255,))
    return sp, m


# ---------- the takedown request card ----------
def request_card(beat_box=False):
    w, h = 760, 430
    sp, m = card_base(w, h)
    d = ImageDraw.Draw(sp)
    fm, fb = ImageFont.truetype(MED, 28 * S), ImageFont.truetype(BOLD, 64 * S)
    d.text(((m + 40) * S, (m + 50) * S), "kepada: Wikipedia", font=fm, fill=(120, 116, 108, 255), anchor="lm")
    d.text(((m + w - 40) * S, (m + 50) * S), "2014", font=fm, fill=(120, 116, 108, 255), anchor="rm")
    d.text(((m + 40) * S, (m + 112) * S), "HAPUS FOTO INI", font=fb, fill=INK + (255,), anchor="lm")
    x0, y0, x1, y1 = (m + 40) * S, (m + 168) * S, (m + w - 40) * S, (m + h - 36) * S
    box = Image.new("RGBA", (x1 - x0, y1 - y0), (206, 204, 198, 255))
    bd = ImageDraw.Draw(box)
    for k in range(-box.height, box.width, 26 * S):                  # hatching: nothing is shown here
        bd.line([(k, box.height), (k + box.height, 0)], fill=(190, 188, 182, 255), width=6 * S)
    bd.rectangle([0, 0, box.width - 1, box.height - 1], outline=(160, 158, 150, 255), width=3 * S)
    sp.alpha_composite(box, (x0, y0))
    f1, f2 = ImageFont.truetype(BOLD, 34 * S), ImageFont.truetype(MED, 26 * S)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.text((cx, cy - 20 * S), "selfie monyet", font=f1, fill=(84, 82, 78, 255), anchor="mm")
    d.text((cx, cy + 24 * S), "(tidak ditampilkan)", font=f2, fill=(96, 94, 90, 255), anchor="mm")
    return sp


CARD_Y = 880


def skema_hapus(times=None):
    """1,40 s in the plan (menghapus 0.02, foto 0.54, itu 0.77): clip 1,8 s"""
    bg = dim(cover_crop("img/4617076.jpg", 0.46), 0.45)
    card = request_card()
    frames = []
    n = 54
    for i in range(n):
        t = i / FPS
        im = push(bg, 1 + 0.05 * i / (n - 1)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        p = pop(t, 0.03, 0.28)
        beat = 1 + 0.04 * math.exp(-((t - 0.62) / 0.1) ** 2)            # a nudge at "foto"
        put(lay, card, W / 2, CARD_Y, min(p * 1.5, 1), p * beat)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- ditolak ----------
def owner_card():
    w, h = 760, 330
    sp, m = card_base(w, h)
    d = ImageDraw.Draw(sp)
    d.text(((m + w / 2) * S, (m + 58) * S), "PEMILIK HAK CIPTA:", font=ImageFont.truetype(BOLD, 44 * S),
           fill=INK + (255,), anchor="mm")
    d.line([((m + 60) * S, (m + 100) * S), ((m + w - 60) * S, (m + 100) * S)], fill=(200, 196, 188, 255), width=2 * S)
    return sp


def chip(text, size=28, fg=INK, bgc=YELLOW):
    t = text_sprite([(text, size, fg, True)])
    c = Image.new("RGBA", (t.width - 16 * S, t.height - 20 * S))
    ImageDraw.Draw(c).rounded_rectangle([0, 0, c.width - 1, c.height - 1], radius=c.height // 2, fill=bgc + (255,))
    f = ImageFont.truetype(BOLD, size * S)
    ImageDraw.Draw(c).text((c.width // 2, c.height // 2), text, font=f, fill=fg + (255,), anchor="mm")
    return c


def skema_ditolak(times=None):
    """3,70 s in the plan (ditolak 0.04, yang 0.99, memotret 1.17, monyet 1.58, jadi 2.16, tak 2.53, ada 2.68,
    pemiliknya 2.81): clip 4,0 s"""
    bg = dim(cover_crop("img/6626792.jpg", 0.5), 0.42)
    card = request_card()
    no = stamp_sprite("DITOLAK", RED, 100, 10, 51, wear=0.2)
    owner = owner_card()
    none = stamp_sprite("TIDAK ADA", RED, 82, -6, 52, wear=0.2)
    dom = chip("domain publik", 28)
    note = note_sprite(["Wikimedia, 2014: hak cipta tidak bisa dimiliki pencipta bukan manusia"], 25)
    frames = []
    n = 120
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [0.05 + 0.13, 2.53 + 0.13], 9)
        im = push(bg, 1 + 0.06 * i / (n - 1), dx, dy).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        out = ramp(t, 0.85, 1.2)                                         # the request card leaves to the left
        if out < 1:
            x = W / 2 - 760 * out
            put(lay, card, x + dx, CARD_Y + dy, 1 - out)
            slam(lay, no, x + 20 + dx, CARD_Y + 30 + dy, t, 0.05)
        p = pop(t, 1.45, 0.3)
        put(lay, owner, W / 2 + dx, 905 + dy, min(p * 1.5, 1), p)
        slam(lay, none, W / 2 + dx, 935 + dy, t, 2.53)
        q = pop(t, 2.85, 0.25)
        put(lay, dom, W / 2 + dx, 1030 + dy, min(q * 1.5, 1), q)
        put(lay, note, W / 2, 1172, ramp(t, 1.7, 1.95))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- lineup ----------
PW, PH = 320, 450
PX, PY = (180, 540, 900), 875
CROPS = {"8154785": (500, 80, 1030, 825), "3066274": (0, 0, 907, 1275), "8930549": (230, 80, 853, 956)}


def chart_bg():
    """a police line-up height chart, in cm (a yaki stands about 50-60 cm)"""
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    a = np.array((44, 52, 66), np.float32) * (1 - y) + np.array((24, 28, 38), np.float32) * y
    im = Image.fromarray(np.broadcast_to(a, (H, W, 3)).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    d = ImageDraw.Draw(lay)
    f = ImageFont.truetype(BOLD, 26 * S)
    for k, yy in enumerate(range(1120, 600, -40)):
        major = k % 2 == 0
        d.line([(0, yy * S), (W * S, yy * S)], fill=(255, 255, 255, 70 if major else 34), width=(3 if major else 2) * S)
        if major:
            d.text((14 * S, (yy - 6) * S), f"{20 + 10 * k}", font=f, fill=(255, 255, 255, 120), anchor="ls")
            d.text(((W - 14) * S, (yy - 6) * S), f"{20 + 10 * k}", font=f, fill=(255, 255, 255, 120), anchor="rs")
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    return im


def mug(pid, num):
    src = Image.open(f"img/{pid}.jpg").convert("RGB").crop(CROPS[pid]).resize((PW * S, PH * S), Image.LANCZOS)
    m = 24
    sp = Image.new("RGBA", ((PW + 2 * m) * S, (PH + 2 * m + 30) * S))
    sh = Image.new("RGBA", sp.size)
    ImageDraw.Draw(sh).rectangle([(m + 8) * S, (m + 12) * S, (m + PW + 8) * S, (m + PH + 12) * S], fill=(0, 0, 0, 190))
    sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10 * S)))
    sp.alpha_composite(src.convert("RGBA"), (m * S, m * S))
    d = ImageDraw.Draw(sp)
    d.rectangle([m * S, m * S, (m + PW) * S, (m + PH) * S], outline=(240, 240, 240, 255), width=5 * S)
    pw, ph = 96, 62                                                       # the number plate across the bottom edge
    x0, y0 = m + (PW - pw) / 2, m + PH - ph / 2
    d.rounded_rectangle([x0 * S, y0 * S, (x0 + pw) * S, (y0 + ph) * S], radius=8 * S, fill=(16, 16, 18, 255),
                        outline=(240, 240, 240, 255), width=3 * S)
    d.text(((x0 + pw / 2) * S, (y0 + ph / 2) * S), str(num), font=ImageFont.truetype(BOLD, 44 * S), fill=WHITE + (255,),
           anchor="mm")
    return sp


def qmark():
    r = 40
    sp = Image.new("RGBA", ((2 * r + 16) * S, (2 * r + 16) * S))
    d = ImageDraw.Draw(sp)
    d.ellipse([8 * S, 8 * S, (2 * r + 8) * S, (2 * r + 8) * S], fill=YELLOW + (255,), outline=(20, 20, 20, 255), width=4 * S)
    d.text(((r + 8) * S, (r + 10) * S), "?", font=ImageFont.truetype(BOLD, 58 * S), fill=(20, 20, 20, 255), anchor="mm")
    return sp


def skema_lineup(times=None):
    """3,60 s in the plan (Pengacara 0.03, lawan 0.53, curiga 0.87, jangan-jangan 1.54, monyetnya 2.39, salah 2.84):
    clip 3,9 s"""
    bg = chart_bg()
    mugs = [mug(pid, k + 1) for k, pid in enumerate(["8154785", "3066274", "8930549"])]
    q = qmark()
    which = text_sprite([("YANG MANA NARUTO?", 60, YELLOW, True)])
    plate = Image.new("RGBA", (which.width - 10 * S, which.height - 18 * S))
    ImageDraw.Draw(plate).rounded_rectangle([0, 0, plate.width - 1, plate.height - 1], radius=16 * S, fill=(0, 0, 0, 190))
    plate.alpha_composite(which, ((plate.width - which.width) // 2, (plate.height - which.height) // 2))
    when = text_sprite([("November 2015", 26, WHITE, False)])
    frames = []
    n = 117
    for i in range(n):
        t = i / FPS
        im = push(bg, 1 + 0.03 * i / (n - 1)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        for k, (sp, x) in enumerate(zip(mugs, PX)):                      # they walk in from the right, one by one
            u = ramp(t, 0.05 + 0.16 * k, 0.45 + 0.16 * k)
            put(lay, sp, x + (W + 200 - x) * (1 - u), PY + 15, min(u * 2, 1))
            p = pop(t, 1.54 + 0.2 * k, 0.26)
            wob = 1 + 0.06 * math.sin(max(t - 1.54 - 0.2 * k, 0) * 12) * math.exp(-max(t - 1.8 - 0.2 * k, 0) * 3)
            put(lay, q, x + PW / 2 - 44, PY - PH / 2 + 40, min(p * 1.5, 1), p * wob)
        r = pop(t, 2.84, 0.3)
        put(lay, plate, W / 2, 1190, min(r * 1.5, 1), r)
        put(lay, when, 130, 636, ramp(t, 0.6, 0.9))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- ai ----------
def ai_frame():
    scr = Image.open("img/H3_orig.png").convert("RGB").crop((76, 692, 284, 858))     # the laptop screen
    iw, ih = 600, round(600 * scr.height / scr.width)
    scr = scr.resize((iw * S, ih * S), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2 * S))
    m, b = 28, 14
    sp = Image.new("RGBA", ((iw + 2 * m + 2 * b) * S, (ih + 2 * m + 2 * b) * S))
    sh = Image.new("RGBA", sp.size)
    ImageDraw.Draw(sh).rounded_rectangle([(m + 8) * S, (m + 12) * S, (m + iw + 2 * b + 8) * S, (m + ih + 2 * b + 12) * S],
                                         radius=20 * S, fill=(0, 0, 0, 200))
    sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12 * S)))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([m * S, m * S, (m + iw + 2 * b) * S, (m + ih + 2 * b) * S], radius=20 * S, fill=(18, 22, 30, 255),
                        outline=(120, 200, 255, 255), width=4 * S)
    sp.alpha_composite(scr.convert("RGBA"), ((m + b) * S, (m + b) * S))
    tag = chip("GAMBAR BUATAN AI", 30, WHITE, (36, 104, 196))
    sp.alpha_composite(tag, ((m + b + 14) * S, (m + b + 14) * S))
    return sp


def skema_ai(times=None):
    """2,47 s in the plan (untuk 0.04, menolak 0.38, hak 0.73, cipta 0.90, gambar 1.35, ei-ai 1.72): clip 2,8 s"""
    bg = Image.open("img/H3.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(22))
    bg = dim(bg, 0.38)
    fr = ai_frame()
    st = stamp_sprite("HAK CIPTA DITOLAK", RED, 62, -8, 61, wear=0.2)
    note = note_sprite(["di AS: karya harus buatan manusia · dasarnya kasus Naruto"], 26)
    frames = []
    n = 84
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [0.38 + 0.13], 9)
        im = push(bg, 1 + 0.04 * i / (n - 1), dx, dy).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        p = pop(t, 0.03, 0.28)
        put(lay, fr, W / 2 + dx, 905 + dy, min(p * 1.5, 1), p)
        slam(lay, st, W / 2 + dx, 930 + dy, t, 0.38)
        put(lay, note, W / 2, 1180, ramp(t, 1.0, 1.25))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------
def cover():
    im = Image.open("img/H4.jpg").convert("RGB")
    a = np.asarray(im, np.float32)
    a *= np.clip(0.45 + 0.55 * ((np.mgrid[0:H, 0:W][0] - 100) / 700), 0.45, 1)[..., None]
    im = to_img(a).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    t = text_sprite([("MONYET SULAWESI INI", 64, WHITE, True), ("\"MENGGUGAT\"", 124, YELLOW, True),
                     ("DI PENGADILAN AMERIKA!", 62, WHITE, True)], gap=8)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14))
                  .point(lambda v: min(255, int(v * 0.85))))
    put(lay, halo, W / 2, 360)
    put(lay, t, W / 2, 360)
    tag = text_sprite([("ilustrasi", 26, WHITE, False)])
    put(lay, tag, W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover95.jpg", quality=92)
    print("img/cover95.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    todo = args or ["hapus", "ditolak", "lineup", "ai"]
    fns = {"hapus": skema_hapus, "ditolak": skema_ditolak, "lineup": skema_lineup, "ai": skema_ai}
    for name in todo:
        if name == "cover":
            cover()
            continue
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
