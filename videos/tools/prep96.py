"""Prep for Titik Heran #96 (jerapah dikira qilin, Cheng Ho), run in the episode work dir.
images: Arif's Higgsfield uploads img/H1_orig.png .. H5_orig.png (96-H1 .. 96-H5) -> img/H1.jpg .. H5.jpg, 1080x1920.
- H1 (the giraffe led through the red gate, rows of officials bowing, the crane-badge official kneeling in front and
  looking up) is 1440x2560 and only scaled; its title sits mid-frame (y ~640) between the giraffe's head and the official.
- H2 (the giraffe on a treasure junk's deck, 768x1344) and H5 (the giraffe in the courtyard among kneeling rows,
  1440x2560) have the giraffe's head at the top edge (y ~300-500), under the title: framed() sets them at 80 % with the
  top at y 420 on a blurred, darkened copy, so the head lands at y ~650-800.
- H3 (the official's amazed close-up, the giraffe's head above him, 768x1344) is scaled up to cover and moved down
  90 px (the plain sky at the top is mirrored into the gap), so the giraffe's eye clears a one-line title.
- H4 (the emperor from behind on the steps, 768x1344) came with black bands (rows 0-88 and 1255-1343): the picture
  between them is set full width with its top at y 330 on a blurred copy, so the giraffe's head clears a two-line title.
  The emperor's face is not visible in it.
usage: python3 prep96.py [images]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema70 import shifted

W, H = 1080, 1920


def framed(im, s, y0):
    """the 9:16 picture at scale s with its top at y0, centred, on a blurred and darkened copy of itself (as prep93)"""
    bg = im.filter(ImageFilter.GaussianBlur(34))
    bg = Image.fromarray((np.asarray(bg, np.float32) * 0.5).astype(np.uint8))
    w, h = round(W * s), round(H * s)
    fg = im.resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w, h), 0)
    mask.paste(255, (10, 10, w - 10, h - 10))
    bg.paste(fg, ((W - w) // 2, y0), mask.filter(ImageFilter.GaussianBlur(6)))
    return bg


def cover(im):
    k = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


def src(k):
    return Image.open(f"img/{k}_orig.png").convert("RGB")


def images():
    cover(src("H1")).save("img/H1.jpg", quality=95)
    shifted(cover(src("H3")), 90).save("img/H3.jpg", quality=95)   # the giraffe's eye below a one-line title
    framed(cover(src("H2")), 0.8, 420).save("img/H2.jpg", quality=95)
    framed(cover(src("H5")), 0.8, 420).save("img/H5.jpg", quality=95)
    h4 = src("H4").crop((0, 89, 768, 1255))                         # without the black bands
    bg = cover(h4).filter(ImageFilter.GaussianBlur(34))
    bg = Image.fromarray((np.asarray(bg, np.float32) * 0.5).astype(np.uint8))
    fg = h4.resize((W, round(h4.height * W / h4.width)), Image.LANCZOS)   # 1080x1640
    mask = Image.new("L", fg.size, 0)
    mask.paste(255, (0, 14, fg.width, fg.height))
    bg.paste(fg, (0, 330), mask.filter(ImageFilter.GaussianBlur(8)))
    bg.save("img/H4.jpg", quality=95)
    print("img/H1.jpg H2.jpg H3.jpg H4.jpg H5.jpg")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"images": images}[a]()
