"""Prep for Titik Heran #101 (beruang madu Raffles yang cuma mau sampanye), run in the episode work dir.
vo: nothing here; the v4 take (vo101.mp3, 31,56 s) is tightened by render.py (TIGHT).
images: the Higgsfield images generated for this batch (hf/*.png, via MCP on 5 Dec 2026) -> img/H1.jpg .. H5.jpg, 1080x1920.
- H1 (Seedream 4.5, 1440x2560: the bear at the candlelit table with a champagne flute): cropped to x 400-1280,
  y 500-2064, which keeps Raffles' raised hand and glass but leaves out his bearded profile on the left (his face may
  never show) and the labelled bottle on the right.
- H2 (nursery), H3 (family lunch, Raffles and his wife from behind), H4 (four animals at one dish) and H5 (the sulk,
  Raffles' hand offering a mangosteen, an empty unlabelled bottle) are Nano Banana Pro 1536x2752, only scaled.
usage: python3 prep101.py [images]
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
    cover(src("H1"), (400, 500, 1280, 2064)).save("img/H1.jpg", quality=95)
    for k in ("H2", "H3", "H4", "H5"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    print("img/H1.jpg H2.jpg H3.jpg H4.jpg H5.jpg")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"images": images}[a]()
