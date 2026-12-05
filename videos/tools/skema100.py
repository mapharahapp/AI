"""Schematic animations for Titik Heran #100 (PR Dantzig, soal yang belum terpecahkan), run in the episode work dir.
skema_belum: the blackboard photo (Pixabay 4855963) darkened; two chalk-framed cards SOAL 1 and SOAL 2 pop in, and on
  "terpecahkan!" a red rubber stamp "BELUM TERPECAHKAN!" slams down over them with a jolt; a note under the captions:
  two famous unsolved problems in statistics (Dantzig's own account, 1986).
skema_disertasi: the Berkeley library (Pixabay 1014434) darkened; on "dua" and "pe-er" two handwritten "PR" sheets pop
  in, on "jadi" they fly into a dark-blue bound thesis whose gold spine reads DISERTASI DOKTOR, with a gold glow; the
  note: accepted by Neyman as his thesis, doctorate in 1946.
cover: img/cover100.jpg from H1 (the student copying the chalk blocks), title on top, "ilustrasi".
Event times are seconds from the start of each shot, read off `render.py 100 plan`.
usage: python3 skema100.py [cover|belum|disertasi] [--sheet out.jpg t1,t2,...]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, BOLD, MED, ramp, pop, encode, text_sprite, put, glow_sprite
from skema35 import sheet
from skema94 import cover_crop, push, dim, shake, note_sprite, stamp_sprite, slam

WHITE = (255, 255, 255)
RED = (225, 40, 35)
CHALK = (238, 238, 230)
GOLD = (240, 196, 70)


def chalk_card(text, w=360, h=230):
    """a chalk-drawn rectangle with scribbled 'formula' lines and a label, as on the blackboard"""
    sp = Image.new("RGBA", (w * S, h * S))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([4 * S, 4 * S, (w - 4) * S, (h - 4) * S], radius=10 * S, fill=(20, 26, 24, 200),
                        outline=CHALK + (235,), width=5 * S)
    rng = np.random.default_rng(len(text) * 7 + ord(text[-1]))
    for k in range(3):                                   # abstract chalk scribbles, no readable symbols
        y = (92 + 42 * k) * S
        x = 40 * S
        pts = []
        while x < (w - 40) * S:
            pts.append((x, y + rng.uniform(-9, 9) * S))
            x += rng.uniform(14, 26) * S
        d.line(pts, fill=CHALK + (150,), width=4 * S, joint="curve")
    f = ImageFont.truetype(BOLD, 52 * S)
    d.text((w * S / 2, 46 * S), text, font=f, fill=YELLOW + (255,), anchor="mm")
    return sp


def skema_belum(times=None):
    """3,03 s in the plan (padahal 0.05, belum 1.59, terpecahkan! 1.82): clip 3,2 s"""
    base = cover_crop("img/4855963.jpg", 0.5)
    TS = 1.82
    c1, c2 = chalk_card("SOAL 1"), chalk_card("SOAL 2")
    st = stamp_sprite("BELUM TERPECAHKAN!", RED, 68, 8, seed=100, wear=0.3)
    note = note_sprite(["2 soal statistik terkenal yang belum terpecahkan", "(cerita Dantzig sendiri, 1986)"], 28)
    frames = []
    for i in range(round(3.2 * FPS)):
        t = i / FPS
        dx, dy = shake(t, [TS])
        im = push(base, 1.03 + 0.06 * t / 3.2, dx, dy)
        im = dim(im, 0.55 - 0.15 * ramp(t, TS - 0.2, TS)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        p1, p2 = pop(t, 0.15, 0.3), pop(t, 0.4, 0.3)
        put(lay, c1, 290 + dx, 770 + dy, min(p1 * 1.5, 1), p1)
        put(lay, c2, 790 + dx, 770 + dy, min(p2 * 1.5, 1), p2)
        slam(lay, st, 540, 780, t, TS)
        put(lay, note, 540, 1520, ramp(t, 0.5, 0.8))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


def pr_sheet(label):
    """a sheet of ruled paper with handwriting-like scribbles and a red 'PR' tag"""
    w, h = 230, 300
    sp = Image.new("RGBA", (w * S, h * S))
    d = ImageDraw.Draw(sp)
    d.rectangle([0, 0, w * S - 1, h * S - 1], fill=(246, 242, 228, 255), outline=(170, 160, 140, 255), width=2 * S)
    rng = np.random.default_rng(ord(label[-1]))
    for k in range(9):
        y = (78 + 24 * k) * S
        d.line([(16 * S, y + 8 * S), ((w - 16) * S, y + 8 * S)], fill=(150, 175, 210, 255), width=S)
        x, pts = 22 * S, []
        while x < (w - 26) * S:
            pts.append((x, y + rng.uniform(-5, 4) * S))
            x += rng.uniform(7, 13) * S
        d.line(pts, fill=(60, 60, 90, 230), width=2 * S, joint="curve")
    f = ImageFont.truetype(BOLD, 44 * S)
    d.rounded_rectangle([14 * S, 12 * S, 120 * S, 64 * S], radius=8 * S, fill=RED + (255,))
    d.text((67 * S, 38 * S), label, font=f, fill=WHITE + (255,), anchor="mm")
    return sp


def thesis_sprite():
    """a dark-blue bound thesis, gold border and gold lettering"""
    w, h = 400, 300
    sp = Image.new("RGBA", (w * S, h * S))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([0, 14 * S, w * S - 1, h * S - 1], radius=10 * S, fill=(232, 228, 214, 255))   # page edges
    d.rounded_rectangle([0, 0, w * S - 1, (h - 14) * S], radius=12 * S, fill=(22, 40, 86, 255), outline=GOLD + (255,), width=4 * S)
    d.rounded_rectangle([18 * S, 18 * S, (w - 18) * S, (h - 32) * S], radius=8 * S, outline=GOLD + (200,), width=2 * S)
    f1, f2 = ImageFont.truetype(BOLD, 54 * S), ImageFont.truetype(BOLD, 64 * S)
    d.text((w * S / 2, 100 * S), "DISERTASI", font=f1, fill=GOLD + (255,), anchor="mm")
    d.text((w * S / 2, 180 * S), "DOKTOR", font=f2, fill=GOLD + (255,), anchor="mm")
    return sp


def skema_disertasi(times=None):
    """3,47 s in the plan (Dan 0.04, dua 0.41, pe-er 0.72, jadi 1.70, disertasi 2.04): clip 3,6 s"""
    base = cover_crop("img/1014434.jpg", 0.5)
    TJ, TB = 1.70, 1.95
    s1, s2 = pr_sheet("PR"), pr_sheet("PR")
    book = thesis_sprite()
    glow = glow_sprite(170, GOLD)
    note = note_sprite(["diterima Neyman sebagai disertasinya", "gelar doktor 1946 (tertunda perang)"], 28)
    frames = []
    for i in range(round(3.6 * FPS)):
        t = i / FPS
        im = dim(push(base, 1.03 + 0.07 * t / 3.6), 0.55).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        f = ramp(t, TJ, TJ + 0.3)                              # the sheets fly into the book
        for k, (sp, t0, x0) in enumerate(((s1, 0.41, 340), (s2, 0.72, 740))):
            pk = pop(t, t0, 0.3)
            x = x0 + (540 - x0) * f
            y = 760 - 30 * f
            put(lay, sp, x, y, min(pk * 1.5, 1) * (1 - ramp(t, TJ + 0.2, TJ + 0.35)), pk * (1 - 0.6 * f))
        pb = pop(t, TB, 0.35)
        if pb > 0:
            put(lay, glow, 540, 770, 0.55 * min(pb, 1) * (0.85 + 0.15 * np.sin(t * 6)))
            put(lay, book, 540, 770, min(pb * 1.5, 1), pb)
        put(lay, note, 540, 1520, ramp(t, 0.5, 0.8))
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
    from PIL import ImageFilter
    from skema11 import text_sprite
    from skema37 import to_img
    im = Image.open("img/H1.jpg").convert("RGB")
    a = np.asarray(im, np.float32)
    yy = np.mgrid[0:H, 0:W][0]
    a *= np.clip(0.42 + 0.58 * (yy - 380) / 420, 0.42, 1)[..., None]
    im = to_img(a).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    t = text_sprite([fit('MENGIRA INI PR...', 70, (255, 255, 255)), fit('TERNYATA SOAL', 112, (255, 225, 0)), fit('YANG BELUM TERPECAHKAN!', 70, (255, 255, 255))], gap=10)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14))
                  .point(lambda v: min(255, int(v * 0.85))))
    put(lay, halo, W / 2, 400)
    put(lay, t, W / 2, 400)
    put(lay, text_sprite([("ilustrasi", 26, (255, 255, 255), False)]), W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover100.jpg", quality=92)
    print("img/cover100.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    fns = {"belum": skema_belum, "disertasi": skema_disertasi}
    for name in args or list(fns):
        if name == "cover":
            cover()
            continue
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
