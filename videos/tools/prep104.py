"""Prep for Titik Heran #104 (pegawai toilet Raja Henry VIII, Groom of the Stool), run in the episode work dir.
vo: nothing here; the v4 take (vo104.mp3, 32,0 s) is tightened by render.py (TIGHT).
images: the Higgsfield images generated for this batch via MCP on 7 Dec 2026 (hf/*.png) -> img/H1.jpg .. H6.jpg, 1080x1920.
- H1 (Seedream 4.5, 1440x2560: the groom kneels by the close stool, from behind): only scaled.
- H2 (Nano Banana Pro 1536x2752, second take: over the groom's shoulder, he writes the note, the physician holds up a
  flask): the groom's cheek and jaw at the left are darkened into shadow and the page's AI scribbles put out of focus;
  only scaled. (A crop to x 670-1536 hid him but left the quill in the caption band.) The first take (Seedream,
  hf/H2a.png) showed the groom's whole face and is not used.
- H3 (the nobles crowd the groom at the door), H5 (king and groom walk down the gallery, from behind) and H6 (the groom
  led through the gate by two yeomen) are Nano Banana Pro 1536x2752, only scaled.
- H4 (king on the close stool, the groom bends to his ear): the groom's cheek and ear at his cupped hand are darkened
  into shadow, so no face shows.
- img/1297149w.jpg: the Pixabay engraving (a transparent PNG) set on a cream page.
usage: python3 prep104.py [images]
"""
import sys

from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920


def cover(im, box=None, pos=0.5):
    if box:
        im = im.crop(box)
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0, y0 = round((im.width - W) * pos), (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


def src(k):
    return Image.open(f"hf/{k}.png").convert("RGB")


def defocus(im, rects, sigma=10, feather=22):
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    for r in rects:
        d.rectangle(r, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(im.filter(ImageFilter.GaussianBlur(sigma)), im, m)


def shade(im, box, k=0.22, feather=40):
    """darken an ellipse (soft edge) to k of its brightness, like a shadow falling over it"""
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse(box, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(feather))
    dark = im.point(lambda v: int(v * k)).filter(ImageFilter.GaussianBlur(6))
    return Image.composite(dark, im, m)


def images():
    cover(src("H1")).save("img/H1.jpg", quality=95)
    h2 = shade(defocus(src("H2"), [(600, 2000, 910, 2290)]), (300, 1400, 580, 2000), k=0.18, feather=50)
    cover(h2).save("img/H2.jpg", quality=95)
    for k in ("H3", "H5", "H6"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    h4 = shade(src("H4"), (815, 1030, 985, 1230))
    cover(h4).save("img/H4.jpg", quality=95)
    eng = Image.open("img/1297149.jpg").convert("RGBA")
    page = Image.new("RGBA", eng.size, (244, 237, 222, 255))
    page.alpha_composite(eng)
    page.convert("RGB").save("img/1297149w.jpg", quality=95)
    print("img/H1.jpg .. H6.jpg, img/1297149w.jpg")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"images": images}[a]()
