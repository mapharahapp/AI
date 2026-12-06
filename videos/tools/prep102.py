"""Prep for Titik Heran #102 (Pythagoras memilih tertangkap daripada menginjak kebun kacang), run in the episode work dir.
vo: nothing here; the v4 take (vo102.mp3, 32,13 s) is tightened by render.py (TIGHT).
images: the Higgsfield images generated for this batch (hf/*.png, via MCP on 6 Dec 2026) -> img/H1.jpg .. H5.jpg, 1080x1920.
- H1 (Seedream 4.5, 1440x2560: courtyard, Pythagoras from behind forbidding the bowl of beans): cropped to x 0-1080,
  y 560-2480, which leaves out a second copy of him the model drew on the right.
- H2 (Seedream 4.5, a bean before the gate of the underworld): only scaled.
- H3 (Nano Banana Pro 1536x2752, the burning house): scaled; H3b is its punch-in on the fleeing man (x 636-1536,
  y 900-2500).
- H4 (second take: he stops on the bare path at the edge of the bean field; the first take, kept as hf/H4a.png,
  stood him inside the field) and H5 (second take: one continuous photo, his heels and robe hem from behind at the
  first bean plants, the pursuers' torchlight and shadows falling past him; the first take, kept as hf/H5a.png, was a
  split collage with his feet toward the camera) are Nano Banana Pro 1536x2752, only scaled.
usage: python3 prep102.py [images]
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
    cover(src("H1"), (0, 560, 1080, 2480)).save("img/H1.jpg", quality=95)
    cover(src("H2")).save("img/H2.jpg", quality=95)
    h3 = src("H3")
    cover(h3).save("img/H3.jpg", quality=95)
    cover(h3, (636, 900, 1536, 2500)).save("img/H3b.jpg", quality=95)
    for k in ("H4", "H5"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    print("img/H1.jpg H2.jpg H3.jpg H3b.jpg H4.jpg H5.jpg")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"images": images}[a]()
