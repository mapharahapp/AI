"""Schematic animation for Titik Heran #101 (beruang madu Raffles yang cuma mau sampanye), run in the episode work dir.
skema_london: Regent's Park, London (Pixabay 833755) darkened; on "Kebun" a gold seal pops in, "DIDIRIKAN RAFFLES" over
  a big "1826" and "Zoological Society of London" under it; a note under the captions: ZSL founded 1826 (200 years in
  2026), the zoo opened to its members in 1828, after Raffles died.
cover: img/cover101.jpg from H1 (the bear at the candlelit table), title on top, "ilustrasi".
Event times are seconds from the start of the shot, read off `render.py 101 plan` (dan 0.05, Kebun 0.20, London! 0.80).
usage: python3 skema101.py [cover|london] [--sheet out.jpg t1,t2,...]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, BOLD, MED, ramp, pop, encode, put, glow_sprite
from skema35 import sheet
from skema94 import cover_crop, push, dim, note_sprite

GOLD = (240, 196, 70)
NAVY = (18, 34, 70)


def seal_sprite():
    r = 190
    sp = Image.new("RGBA", (2 * r * S, 2 * r * S))
    d = ImageDraw.Draw(sp)
    d.ellipse([0, 0, 2 * r * S - 1, 2 * r * S - 1], fill=GOLD + (255,))
    d.ellipse([12 * S, 12 * S, (2 * r - 12) * S, (2 * r - 12) * S], fill=NAVY + (255,))
    d.ellipse([22 * S, 22 * S, (2 * r - 22) * S, (2 * r - 22) * S], outline=GOLD + (220,), width=3 * S)
    f1, f2, f3 = ImageFont.truetype(BOLD, 25 * S), ImageFont.truetype(BOLD, 112 * S), ImageFont.truetype(MED, 25 * S)
    c = r * S
    d.text((c, c - 88 * S), "DIDIRIKAN RAFFLES", font=f1, fill=GOLD + (255,), anchor="mm")
    d.text((c, c + 6 * S), "1826", font=f2, fill=(255, 255, 255, 255), anchor="mm")
    d.text((c, c + 92 * S), "Zoological Society", font=f3, fill=GOLD + (255,), anchor="mm")
    d.text((c, c + 122 * S), "of London", font=f3, fill=GOLD + (255,), anchor="mm")
    return sp


def skema_london(times=None):
    """1,53 s in the plan: clip 1,7 s"""
    base = cover_crop("img/833755.jpg", 0.3)
    seal, glow = seal_sprite(), glow_sprite(200, GOLD)
    note = note_sprite(["ZSL didirikan Raffles 1826 (200 tahun di 2026)", "kebun binatangnya dibuka 1828, setelah ia wafat"], 28)
    frames = []
    for i in range(round(1.7 * FPS)):
        t = i / FPS
        im = dim(push(base, 1.04 + 0.06 * t / 1.7), 0.6).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        p = pop(t, 0.2, 0.32)
        put(lay, glow, 540, 762, 0.5 * min(p, 1) * (0.85 + 0.15 * np.sin(t * 7)))
        put(lay, seal, 540, 762, min(p * 1.5, 1), p * 0.88)
        put(lay, note, 540, 1520, ramp(t, 0.1, 0.35))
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
    t = text_sprite([fit('BERUANG MADU INI', 70, (255, 255, 255)), fit('OGAH MINUM ANGGUR', 112, (255, 225, 0)), fit('SELAIN SAMPANYE!', 70, (255, 255, 255))], gap=10)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14))
                  .point(lambda v: min(255, int(v * 0.85))))
    put(lay, halo, W / 2, 400)
    put(lay, t, W / 2, 400)
    put(lay, text_sprite([("ilustrasi", 26, (255, 255, 255), False)]), W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover101.jpg", quality=92)
    print("img/cover101.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    fns = {"london": skema_london}
    for name in args or list(fns):
        if name == "cover":
            cover()
            continue
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
