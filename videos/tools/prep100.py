"""Prep for Titik Heran #100 (PR Dantzig, soal yang belum terpecahkan), run in the episode work dir.
vo: nothing here; the v4 take (vo100.mp3, 31,32 s) is tightened by render.py (TIGHT).
images: the Higgsfield images generated for this batch (hf/*.png, via MCP on 5 Dec 2026) -> img/H1.jpg .. H4.jpg, 1080x1920.
- H1 (Seedream 4.5, 1440x2560: the student from behind copying the two chalk blocks): only scaled.
- H2 (Nano Banana Pro, 1536x2752, second take H2b): cropped to the right part (x 691-1536, y 740-2242) so only the
  professor's back at the window, the heap of papers and the student's hands with his pages show; the student's lost
  profile on the left stays out (first take H2 showed it too and was dropped).
- H3 (second take H3b: the couple from behind in the hallway, the professor a shadow behind frosted glass) and H4
  (hands passing the pages at the door) are only scaled.
usage: python3 prep100.py [images]
"""
import sys

from PIL import Image

W, H = 1080, 1920


def cover(im, box=None):
    if box:
        im = im.crop(box)
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


def src(k):
    return Image.open(f"hf/{k}.png").convert("RGB")


def images():
    cover(src("H1")).save("img/H1.jpg", quality=95)
    cover(src("H2b"), (691, 740, 1536, 2242)).save("img/H2.jpg", quality=95)
    cover(src("H3b")).save("img/H3.jpg", quality=95)
    cover(src("H4")).save("img/H4.jpg", quality=95)
    print("img/H1.jpg H2.jpg H3.jpg H4.jpg")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"images": images}[a]()
