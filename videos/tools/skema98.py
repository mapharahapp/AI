"""Schematic animations for Titik Heran #98 (tentara Amerika, keju bau mayat), run in the episode work dir.
skema_kadaverin: a brie (Pixabay 3497, sharp in the middle on its own blurred copy) darkens; on "kadaverin..." the
  molecule draws itself as a zigzag chain H2N-(CH2)5-NH2 above the cheese, then the chip "cadaver (Latin) = MAYAT"; a note
  under the captions names the 2020 study (high cadaverine in brie and camembert).
skema_bangkai: a camembert (Pixabay 630511) pushes in, wavy smell lines rise from it, and on "bangkai!" a red rubber
  stamp "BAU BANGKAI!" slams down with a jolt; the note under the captions: with putrescine it adds to the smell of
  rotting flesh.
cover: img/cover98.jpg from H1 (three GIs pinching their noses in the cellar), title on top, "ilustrasi".
Event times are seconds from the start of each shot, read off `render.py 98 plan`.
usage: python3 skema98.py [kadaverin|bangkai|cover] [--sheet out.jpg t1,t2,...]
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
from skema94 import cover_crop, push, dim, shake, note_sprite, stamp_sprite, slam

WHITE = (255, 255, 255)
RED = (225, 40, 35)


def chip(text, size=34, fill=(0, 0, 0, 190), col=WHITE, bold=False):
    f = ImageFont.truetype(BOLD if bold else MED, size * S)
    b = f.getbbox(text)
    w, h = b[2] - b[0] + 40 * S, b[3] - b[1] + 28 * S
    sp = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=fill)
    d.text((20 * S - b[0], 14 * S - b[1]), text, font=f, fill=col + (255,))
    return sp


def kind_b(path):
    """the photo full width in the middle, on its own blurred and darkened copy (like render.py kind b)"""
    im = Image.open(path).convert("RGB")
    bg = cover_crop(path).filter(ImageFilter.GaussianBlur(30))
    bg = dim(bg, 0.6).convert("RGB")
    fg = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    bg.paste(fg, (0, (H - fg.height) // 2 + 120))       # a little low, so the chain sits on the dark top part
    return bg


# ---------- kadaverin ----------
def skema_kadaverin(times=None):
    """2,83 s in the plan (keju 0.05, mengandung 1.41, kadaverin... 1.88): clip 3,1 s"""
    base = kind_b("img/3497.jpg")
    TK = 1.88
    # the chain: H2N - C - C - C - C - C - NH2, a zigzag between y 770 and 830
    xs = np.linspace(250, 830, 6)
    pts = [(x, 770 if k % 2 == 0 else 830) for k, x in enumerate(xs)]
    h2n, nh2 = text_sprite([("H₂N", 44, YELLOW, True)]), text_sprite([("NH₂", 44, YELLOW, True)])
    ch2 = text_sprite([("CH₂", 30, (235, 235, 235), True)])
    cad = chip("cadaver (bahasa Latin) = MAYAT", 36, bold=True)
    note = note_sprite(["studi 2020: kadar kadaverin tinggi", "di keju brie & camembert"], 28)
    frames = []
    for i in range(round(3.1 * FPS)):
        t = i / FPS
        im = dim(push(base, 1.02 + 0.06 * t / 3.1), 1 - 0.45 * ramp(t, 1.2, 1.8)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        d = ImageDraw.Draw(lay)
        u = ramp(t, TK, TK + 0.5) * (len(pts) - 1)               # bonds draw one after another
        for k in range(len(pts) - 1):
            f = min(max(u - k, 0), 1)
            if f <= 0:
                continue
            (x0, y0), (x1, y1) = pts[k], pts[k + 1]
            d.line([(x0 * S, y0 * S), ((x0 + (x1 - x0) * f) * S, (y0 + (y1 - y0) * f) * S)], fill=WHITE + (255,), width=7 * S)
        for k, (x, y) in enumerate(pts):
            pk = pop(t, TK + 0.1 * k, 0.2)
            if pk > 0:
                d.ellipse([(x - 11 * pk) * S, (y - 11 * pk) * S, (x + 11 * pk) * S, (y + 11 * pk) * S], fill=WHITE + (255,))
                put(lay, ch2, x, y + (-40 if k % 2 == 0 else 42), min(pk, 1))
        pa, pb = pop(t, TK, 0.25), pop(t, TK + 0.5, 0.25)
        put(lay, h2n, pts[0][0] - 100, pts[0][1], min(pa * 1.5, 1), pa)
        put(lay, nh2, pts[-1][0] + 100, pts[-1][1], min(pb * 1.5, 1), pb)
        pc = pop(t, TK + 0.55, 0.25)
        put(lay, cad, 540, 1085, min(pc * 1.5, 1), pc)
        put(lay, note, 540, 1500, ramp(t, 0.4, 0.7))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- bangkai ----------
def wave_line(d, x, y0, y1, phase, amp, col, width):
    pts = [(x + amp * math.sin(phase + (y - y0) / 38.0), y) for y in np.linspace(y0, y1, 40)]
    d.line([(px * S, py * S) for px, py in pts], fill=col, width=width * S, joint="curve")


def skema_bangkai(times=None):
    """2,17 s in the plan (zat 0.04, bau 1.21, bangkai! 1.45): clip 2,4 s"""
    base = cover_crop("img/630511.jpg", 0.62)
    TB = 1.45
    st = stamp_sprite("BAU BANGKAI!", RED, 104, 8, seed=98, wear=0.35)
    note = note_sprite(["bersama putresin, zat ini ikut bikin", "bau daging busuk"], 28)
    frames = []
    for i in range(round(2.4 * FPS)):
        t = i / FPS
        dx, dy = shake(t, [TB])
        im = push(base, 1.05 + 0.12 * ramp(t, 0, 2.4), dx, dy)
        im = dim(im, 1 - 0.3 * ramp(t, 1.1, 1.4)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        d = ImageDraw.Draw(lay)
        a = ramp(t, 0.1, 0.5)                                        # smell lines rising from the cheese
        for k, x in enumerate((300, 470, 640, 800)):
            rise = (t * 220 + k * 90) % 360
            y1 = 1150 - rise
            fade = a * (1 - rise / 360)
            wave_line(d, x, y1, y1 - 230, t * 5 + k, 24, (200, 235, 110, round(235 * fade)), 10)
        slam(lay, st, 540, 760, t, TB)
        put(lay, note, 540, 1500, ramp(t, 0.4, 0.7))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------
def fit(text, size, col, maxw=960):
    f = ImageFont.truetype(BOLD, size * S)
    while (f.getbbox(text)[2] - f.getbbox(text)[0]) > maxw * S:
        size -= 2
        f = ImageFont.truetype(BOLD, size * S)
    return (text, size, col, True)


def cover():
    im = Image.open("img/H1.jpg").convert("RGB")
    a = np.asarray(im, np.float32)
    yy = np.mgrid[0:H, 0:W][0]
    a *= np.clip(0.42 + 0.58 * (yy - 380) / 420, 0.42, 1)[..., None]
    im = to_img(a).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    t = text_sprite([fit("TENTARA AMERIKA HANCURKAN", 66, WHITE), fit("PABRIK KEJU", 118, YELLOW),
                     fit("KARENA DIKIRA BAU MAYAT!", 70, WHITE)], gap=10)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14))
                  .point(lambda v: min(255, int(v * 0.85))))
    put(lay, halo, W / 2, 400)
    put(lay, t, W / 2, 400)
    put(lay, text_sprite([("ilustrasi", 26, WHITE, False)]), W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover98.jpg", quality=92)
    print("img/cover98.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    todo = args or ["kadaverin", "bangkai"]
    fns = {"kadaverin": skema_kadaverin, "bangkai": skema_bangkai}
    for name in todo:
        if name == "cover":
            cover()
            continue
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
