"""Prepare Arif's Higgsfield images for Titik Heran #93 (run in the episode work dir).
img/H1_orig.png .. H6_orig.png (Arif's uploads 93-H1..93-H6) -> img/H1.jpg .. H6.jpg, all 1080x1920, framed so the subject
sits under the title (titles fill y ~300-560) and above the captions (from y ~1210).
- H1, H2, H6 came square (2048x2048): a 9:16 strip is cut around the subject; H1 and H2 are then moved down with
  skema70.shifted (the uncovered top is mirrored sky / rock wall) so the faces clear the title.
- H3, H4, H5 came small (768x1344): H4 fills the frame; H3 and H5 are set a little smaller and lower on a blurred, darkened
  copy of themselves, so the keeper (H3) and the watching orangutan (H5) are not hidden by the title.
- Pixabay 7760085 (the CTA orangutan, 3:4) is cut to 9:16 and moved down so "FOLLOW" does not cover his face.
usage: python3 prep93.py
"""
import os
import sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H
from skema70 import shifted


def strip(im, x0):
    """9:16 strip of a taller-than-wide-enough image, full height, starting at x0; scaled to 1080x1920"""
    w = round(im.height * 9 / 16)
    x0 = max(0, min(x0, im.width - w))
    return im.crop((x0, 0, x0 + w, im.height)).resize((W, H), Image.LANCZOS)


def framed(im, s, y0):
    """the 9:16 picture at scale s with its top at y0, centred, on a blurred and darkened copy of itself"""
    full = im.resize((W, H), Image.LANCZOS)
    bg = full.filter(ImageFilter.GaussianBlur(34))
    bg = Image.fromarray((np.asarray(bg, np.float32) * 0.5).astype(np.uint8))
    w, h = round(W * s), round(H * s)
    fg = im.resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w, h), 0)
    mask.paste(255, (10, 10, w - 10, h - 10))
    mask = mask.filter(ImageFilter.GaussianBlur(6))
    bg.paste(fg, ((W - w) // 2, y0), mask)
    return bg


def src(k):
    return Image.open(f"img/{k}_orig.png").convert("RGB")


shifted(strip(src("H1"), 260), 120).save("img/H1.jpg", quality=95)      # orangutan strolling by the flamingos
shifted(strip(src("H2"), 280), 170).save("img/H2.jpg", quality=95)      # keeper peeking over his map, orangutan behind
framed(src("H3"), 0.84, 354).save("img/H3.jpg", quality=95)             # "I know you're watching", keeper far behind
src("H4").resize((W, H), Image.LANCZOS).save("img/H4.jpg", quality=95)  # the pebble toss
framed(src("H5"), 0.8, 470).save("img/H5.jpg", quality=95)              # climbers chalk the holds, orangutan watches
strip(src("H6"), 509).save("img/H6.jpg", quality=95)                    # peeking over the wall (also the cover)
cta = Image.open("img/7760085.jpg").convert("RGB")
shifted(strip(cta, (cta.width - round(cta.height * 9 / 16)) // 2), 250, 40).save("img/7760085s.jpg", quality=95)
print("img/H1.jpg .. H6.jpg, img/7760085s.jpg")
