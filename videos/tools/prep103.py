"""Prep for Titik Heran #103 (Tuan Guru, pangeran Tidore di pulau penjara Mandela), run in the episode work dir.
vo: nothing here; the v4 take (vo103.mp3, 30,04 s) is tightened by render.py (TIGHT).
images: the Higgsfield images generated for this batch (hf/*.png, via MCP on 6 Dec 2026) -> img/H1.jpg .. H5.jpg, 1080x1920.
The models wrote the manuscript as Latin-looking cursive; a Qur'an written from memory would be Arabic, and no AI
script may be readable anyway, so every page is put out of focus here (a feathered mask, Gaussian blur), which also
reads as a shallow depth of field.
- H1 (Seedream 4.5, 1440x2560: Tuan Guru from behind writing in his cell): the paper stack in the foreground blurred;
  H1b (7 Dec re-cut, new hook) is its punch-in on the man and the lamp (x 293-1200, y 333-1945).
- H2 (rowing boat to Robben Island) and H3 (at the mosque door, 1794): Nano Banana Pro 1536x2752, only scaled.
- H4 (attic: two hands lift the pages from a paper bag): the page blurred inside a polygon drawn around the hands, so
  they stay sharp; H4b is its punch-in on the bag (x 410-1170, y 1050-2401).
- H5 (the open manuscript in a glass case): the open pages, the loose sheets and their reflections blurred.
usage: python3 prep103.py [images|check]
"""
import sys

from PIL import Image, ImageDraw, ImageFilter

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


def defocus(im, polys=(), rects=(), sigma=8, feather=24):
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    for p in polys:
        d.polygon(p, fill=255)
    for r in rects:
        d.rectangle(r, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(im.filter(ImageFilter.GaussianBlur(sigma)), im, m)


def thumb_poly(pts, k, dx=0, dy=0):
    return [(x / k + dx, y / k + dy) for x, y in pts]


def images():
    h1 = src("H1")
    stack = thumb_poly([(20, 130), (440, 65), (560, 110), (780, 380), (790, 500), (700, 640), (200, 672), (0, 672), (0, 560)],
                       0.5556, 0, 1350)
    h1 = defocus(h1, polys=[stack], sigma=9)
    cover(h1).save("img/H1.jpg", quality=95)
    cover(h1, (293, 333, 1200, 1945)).save("img/H1b.jpg", quality=95)   # 7 Dec hook: punch-in on the man and the lamp
    cover(src("H2")).save("img/H2.jpg", quality=95)
    cover(src("H3")).save("img/H3.jpg", quality=95)
    page = thumb_poly([(158, 250), (495, 232), (500, 275), (478, 290), (515, 335), (535, 370), (522, 420), (508, 445),
                       (492, 470), (470, 490), (162, 490)], 0.8, 300, 1000)   # the written part only: page edges and bag stay sharp
    h4 = defocus(src("H4"), polys=[page], sigma=6, feather=8)
    cover(h4).save("img/H4.jpg", quality=95)
    cover(h4, (410, 1050, 1170, 2401)).save("img/H4b.jpg", quality=95)
    h5 = defocus(src("H5"), rects=[(350, 1370, 1195, 1775), (250, 1750, 790, 1935), (185, 1320, 300, 1610),
                                    (1240, 1310, 1370, 1570)], sigma=8)
    cover(h5).save("img/H5.jpg", quality=95)
    print("img/H1.jpg H1b.jpg H2.jpg H3.jpg H4.jpg H4b.jpg H5.jpg")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"images": images}[a]()
