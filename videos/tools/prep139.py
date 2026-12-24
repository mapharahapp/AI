"""Prep for Titik Heran #139 (roosters wait for the top-ranking one to crow first; Shimmura, Ohashi & Yoshimura, Scientific
Reports, 2015), run in the episode work dir.
vo: the v4 take (vo139.mp3, 30,28 s); w139.json holds the script's words with the timings Scribe heard (69 words).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, at most 1280 px; stock animals, not the ones of the study): 10558011 (a red rooster crowing, moved
  down 200 px) with a BOS tag, 6804328 (an office building at night), 3919446 (chickens in a row, cocks and hens),
  5494052 (a red junglefowl, Gallus gallus).
- Muse Image 2.0 images generated for this batch on Higgsfield, 24 Dec 2026 (hf/*.png, 1536x2736, character sheet CS and
  the empty yard LOC as references): H2 (the boss asleep on the top perch, three wait) moved down 230 px, H3 cut to the
  white rooster that takes over (skema139.py uses the empty top perch of the same picture), H4 (two keep their beaks shut),
  H5 (four cages, only the boss crows) moved up 200 px. All are labelled "ilustrasi".
clips: 105226 (a black rooster, beak shut) twice as a 1080x1080 cut on its own blurred cover: 105226v runs 0-1,45 s of the
  clip (the last part slowed) for the opening, 105226l the same stretch backwards, so the last frame of the reel is its
  first; 154675 (a rooster crowing on a trunk) from 3,3 s.
sampul: the backgrounds of the flyer-carousel covers (139A, 139B).
usage: python3 prep139.py [images] [clips] [sampul]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px, dark, clip
from prep137 import stick
from prep138 import remap
from skema11 import FPS, BOLD

RED = (235, 50, 45)


def tag(text="BOS", h=120, rot=-6):
    """a red name tag with a small crown of our own, as an RGBA sprite"""
    s = 2
    f = ImageFont.truetype(BOLD, round(h * 0.58) * s)
    tw = f.getlength(text) / s
    w = round(tw + h * 1.55)
    sp = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([0, 0, w * s - 1, h * s - 1], radius=h * s // 4, fill=(255, 255, 255, 255))
    d.rounded_rectangle([7 * s, 7 * s, (w - 7) * s, (h - 7) * s], radius=h * s // 5, fill=RED + (255,))
    crown(d, h * 0.62, h / 2, h * 0.36, s)
    d.text((h * 1.1 * s, h / 2 * s), text, font=f, fill=(255, 255, 255, 255), anchor="lm")
    r = sp.rotate(rot, expand=True, resample=Image.BICUBIC)
    return r.resize((r.width // s, r.height // s), Image.LANCZOS)


def crown(d, cx, cy, r, s, col=(255, 225, 0)):
    """a small flat crown, 2r wide, centred on cx, cy"""
    P = [(-1, 0.62), (-1, -0.42), (-0.48, 0.08), (0, -0.7), (0.48, 0.08), (1, -0.42), (1, 0.62)]
    d.polygon([((cx + x * r) * s, (cy + y * r) * s) for x, y in P], fill=col + (255,))
    for x, y in ((-1, -0.5), (0, -0.78), (1, -0.5)):
        q = 0.15 * r
        d.ellipse([(cx + x * r - q) * s, (cy + y * r - q) * s, (cx + x * r + q) * s, (cy + y * r + q) * s], fill=col + (255,))


def images():
    stick(shift(cover(px(10558011)), -200), tag(), 250, 1120).save("img/10558011v.jpg", quality=95)
    framed(px(6804328), (120, 60, 1150, 800), 560).save("img/6804328v.jpg", quality=95)
    framed(px(3919446), (40, 60, 1220, 853), 600).save("img/3919446v.jpg", quality=95)
    framed(px(5494052), (120, 20, 900, 853), 500).save("img/5494052v.jpg", quality=95)
    shift(cover(src("H2")), -230).save("img/H2.jpg", quality=95)
    cover(src("H3"), box=(250, 300, 1150, 1900)).save("img/H3.jpg", quality=95)
    cover(src("H4")).save("img/H4.jpg", quality=95)
    shift(cover(src("H5")), 200).save("img/H5.jpg", quality=95)
    print("img/10558011v, 6804328v, 3919446v, 5494052v, H2, H3, H4, H5")


def clips():
    calm = list(np.arange(0, 0.6, 1 / FPS))                  # the head turns from the camera to the side, at its own speed
    remap("clips/105226.mp4", 740, 520, calm + list(np.linspace(0.6, 1.45, round(2.1 * FPS))), "clips/105226v.mp4")
    n = round(2.80 * FPS) - len(calm)                         # the closing shot runs 84 frames in the plan
    remap("clips/105226.mp4", 740, 520, list(np.linspace(1.45, 0.6, n)) + calm[::-1], "clips/105226l.mp4")
    clip(154675, 680, 480, 3.3, 3.0)
    print("clips/105226v, 105226l, 154675v")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 139A = the boss crows, the other three
    wait (H1), under a dark band for the headline; 139B = the empty yard at dawn (LOC), blurred by the page, behind the
    coop's organisation chart."""
    dark(shift(cover(src("H1")), -150), [(0, 0.6), (700, 0.5), (960, 0.0), (1920, 0.0)]).save("139A.jpg", quality=92)
    cover(src("LOC")).save("139B.jpg", quality=92)
    print("139A.jpg, 139B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images", "clips"]:
        globals()[a]()
