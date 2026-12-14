"""Prep for Titik Heran #118 (a borrower returned a library book 43 years late because he is a "slow reader";
Burlington Public Library, Massachusetts, Scripps News 4 Dec 2026), run in the episode work dir.
vo: nothing here; the v4 take (vo118.mp3, 32,96 s) is tightened by render.py (TIGHT).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of the book, the slot and the parcel.
- Pixabay photos (1280 px wide, real, not AI): 791884 (hands holding an old closed book; the book set between title
  and captions on its own blurred copy), 735075 (a library "RETURNS" slot in a steel panel; the slot moved up out of
  the caption band), 5757815 (aerial view of Cambridge colleges), 419254 (antique leather-bound books on a shelf).
- Higgsfield images generated for this batch via MCP on 14 Dec 2026 (hf/*.png, Nano Banana 2 2K 1536x2752; the
  reference is CS, a borrower/book/parcel/librarian sheet): H1 (THE BORROWER from behind in the armchair, the book open
  at page three under a reading lamp; an ear shows, no face), H2 (he walks away down a wet street at night, blue-red
  glow far off; the shop lettering on the left is blurred), H3 (THE PARCEL in the return bin under the steel slot; H3c
  its cut on the parcel), H4 (the librarian's hands unwrap it, the note's handwriting already blurred by the model).
  All are labelled "ilustrasi"; the borrower is real but anonymous and never shows a face.
sampul: the background of the Canva cover (H1, the slow reader under the lamp), see videos/sampul/src/.
usage: python3 prep118.py [images|sampul]
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import W, H, cover, shift, framed, src, px, dark

# shop-front lettering in H2 (source px): the two signs on the left wall
H2_SIGNS = [(0, 330, 150, 760), (150, 760, 330, 1060)]


def blur_boxes(im, boxes, sigma=14):
    out = im.copy()
    for b in boxes:
        out.paste(im.crop(b).filter(ImageFilter.GaussianBlur(sigma)), b[:2])
    return out


def images():
    # hook: the hands and the old book, the book between the title and the captions
    framed(px(791884), (60, 0, 900, 853), 500, dark=0.55).save("img/791884v.jpg", quality=95)
    # the RETURNS slot: steel panel and letters, slot lifted out of the caption band
    shift(cover(px(735075), (170, 0, 710, 960)), 230).save("img/735075v.jpg", quality=95)
    shift(cover(src("H1")), 60).save("img/H1.jpg", quality=95)
    cover(blur_boxes(src("H2"), H2_SIGNS)).save("img/H2.jpg", quality=95)
    h3 = src("H3")
    shift(cover(h3), 280).save("img/H3.jpg", quality=95)
    cover(h3, (268, 970, 1268, 2748)).save("img/H3c.jpg", quality=95)
    shift(cover(src("H4")), 120).save("img/H4.jpg", quality=95)
    framed(px(5757815), (120, 0, 1080, 851), 470, dark=0.55).save("img/5757815v.jpg", quality=95)
    framed(px(419254), (240, 0, 1100, 853), 420, dark=0.55).save("img/419254v.jpg", quality=95)
    print("img/791884v, 735075v, H1, H2, H3, H3c, H4, 5757815v, 419254v")


def sampul():
    """Background of the Canva cover: H1 (the slow reader under the lamp), top darkened for the headline."""
    im = cover(src("H1"))
    dark(im, [(0, 0.75), (600, 0.55), (820, 0.0), (1500, 0.0), (1700, 0.4), (1919, 0.6)]).save(
        "118-latar-sampul.jpg", quality=93)
    print("118-latar-sampul.jpg (copy to videos/sampul/src/)")


def zones(paths, out):
    """contact sheet with the title, watermark and caption zones drawn in"""
    ims = []
    for p in paths:
        im = Image.open(p).convert("RGB")
        d = ImageDraw.Draw(im)
        for y0, y1, c in ((300, 700, (255, 225, 0)), (935, 985, (255, 255, 255)), (1210, 1400, (0, 200, 255))):
            d.rectangle([0, y0, W - 1, y1], outline=c, width=6)
        ims.append(im.resize((270, 480)))
    s = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims):
        s.paste(im, (270 * i, 0))
    s.save(out, quality=85)


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        if a == "zones":
            zones(sorted(f"img/{f}" for f in os.listdir("img") if f[0] == "H" or f.endswith("v.jpg")), "/tmp/z118.jpg")
        else:
            globals()[a]()
