"""Prep for Titik Heran #99 (pelaut zaman es bawa walabi ke Fordata, Tanimbar), run in the episode work dir.
vo: nothing here; the v4 take (vo99.mp3, 32,16 s) is tightened by render.py (TIGHT) and sped up a little (TARGET).
images: the Higgsfield images generated for this batch, img/H1_orig.png .. H5_orig.png -> img/H1.jpg .. H5.jpg, 1080x1920.
- H1 (the raft at sea at golden hour, the seafarer paddling, two wallabies in a cage, a woman with a jug, 1440x2560):
  the seafarer's head is at the top (y ~315-480, under the title), so framed() sets it at 85 % with its top at y 380 on a
  blurred, darkened copy: his head lands at y ~650-790 and the woman's face above the watermark band.
- H2 (wading ashore with a wallaby), H3 (feeding two wallabies at the rock shelter, dusk) and H4 (the cliff at sunset,
  from behind, with a wallaby) are only scaled.
- H5 (on the raft, a wallaby on his lap; a dark navy band over the top 35 %) is not used in the video; skema99.py cover
  crops the band off for the cover.
usage: python3 prep99.py [images]
"""
import sys

import numpy as np
from PIL import Image, ImageFilter

W, H = 1080, 1920


def framed(im, s, y0):
    """the 9:16 picture at scale s with its top at y0, centred, on a blurred and darkened copy of itself (as prep97)"""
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
    framed(cover(src("H1")), 0.85, 380).save("img/H1.jpg", quality=95)
    for k in ("H2", "H3", "H4"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    print("img/H1.jpg H2.jpg H3.jpg H4.jpg")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"images": images}[a]()
