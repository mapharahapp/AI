"""Prep for Titik Heran #98 (tentara Amerika, keju bau mayat), run in the episode work dir.
vo: nothing here; the v4 take (vo98.mp3, 30,96 s) is tightened by render.py (TIGHT).
images: the Higgsfield images generated for this batch, img/H1_orig.png .. H5_orig.png -> img/H1.jpg .. H5.jpg, 1080x1920.
- H1 (three GIs pinching their noses in the cellar door, the cheesemaker with hands on hips, 1440x2560): only scaled;
  the faces sit at y ~690-810, under a two-line title.
- H2 (a GI leaning in, wide-eyed, the cheesemaker turning a cheese, 1536x2752) and H4 (outside: a GI holding a cheese
  at arm's length, the cheesemaker laughing, cows) are only scaled.
- H3 (the toppled shelf, cheeses rolling, the cheesemaker's hands on her head, 1536x2752): scaled and moved down 60 px
  (the stone vault at the top mirrored into the gap), so the GI's face in the doorway clears the title.
- H5 (a GI facing the camera, pinching his nose, shelves behind, 1536x2752): scaled up 8 % and cropped from the bottom,
  so his face (y ~715-910) sits under the title and above the watermark band.
usage: python3 prep98.py [images]
"""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema70 import shifted

W, H = 1080, 1920


def cover(im, k=1.0, bottom=False):
    s = max(W / im.width, H / im.height) * k
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0 = (im.width - W) // 2
    y0 = im.height - H if bottom else (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


def src(k):
    return Image.open(f"img/{k}_orig.png").convert("RGB")


def images():
    for k in ("H1", "H2", "H4"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    shifted(cover(src("H3")), 60).save("img/H3.jpg", quality=95)
    cover(src("H5"), 1.08, bottom=True).save("img/H5.jpg", quality=95)
    print("img/H1.jpg H2.jpg H3.jpg H4.jpg H5.jpg")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"images": images}[a]()
