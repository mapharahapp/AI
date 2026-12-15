"""Prep for Titik Heran #120 (John Gurdon's 1949 Eton report called his wish to be a scientist "quite ridiculous";
he came last of 250 in biology, was moved to Latin, and in 1962 at Oxford swapped a frog egg's nucleus for one from a
tadpole's gut cell and still got a tadpole: Nobel 2012; the report hangs framed above his desk), run in the episode
work dir.
vo: the v4 take (vo120.mp3, 30,24 s, TTS "dua ratus lima puluh", "Jon Gurden") is kept whole; render.py speeds it up
  about 2 % (TARGET). w120.json holds the take's aligned words (from the speech node).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI): 683553 (a 1961 English school exam paper with red "BAD" marks; the pupil's and the
  teacher's names and the form are blurred), 1356450 (a Nobel medal, Alfred Nobel's profile, on black; set between
  title and captions), 5757815 (Cambridge from the air, framed on its own blurred copy).
- Higgsfield images generated for this batch via MCP on 15 Dec 2026 (hf/*.png, Nano Banana 2 2K 1536x2752, reference
  CS, a schoolboy/report sheet; H4 and H5 Seedream 4.5 1440x2560): H1 (the exam hall, rows of boys in tailcoats from
  behind), H2 (the retake: a teacher's hand in a gown sleeve slides the microscope away, a Latin grammar pushed in; the
  first take was flagged by the filter; cut above the pupil's shoulders; H2c its cut on the Latin book), H3 (a young
  scientist from behind at the Oxford microscope), H3b (a glass pipette touches one egg among half-dark eggs), H4 (the
  report on a desk under a lamp), H5 (an empty Cambridge office, the report framed on the wall; moved down so the frame
  clears the title; H5c its cut on the frame). All are labelled "ilustrasi"; no face shows, no AI text can be read
  (the report's pseudo-handwriting is softened).
sampul: the background of the Canva cover (H5, the framed report in the empty office), see videos/sampul/src/.
usage: python3 prep120.py [images|sampul]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import W, H, cover, shift, framed, src, px, dark


def soften(im, boxes, sigma=10):
    """blur boxes (x0, y0, x1, y1) of a picture with feathered edges: names and AI pseudo-text"""
    soft = im.filter(ImageFilter.GaussianBlur(sigma))
    m = Image.new("L", im.size, 0)
    for b in boxes:
        m.paste(255, b)
    m = m.filter(ImageFilter.GaussianBlur(sigma / 2))
    return Image.composite(soft, im, m)


def inset(im, box, side, cy, dark_=0.45):
    """the box of a photo scaled to side px wide, centred at (540, cy), on a blurred, darkened copy of itself"""
    im = im.crop(box)
    bg = cover(im).filter(ImageFilter.GaussianBlur(40))
    bg = Image.fromarray((np.asarray(bg, np.float32) * dark_).astype(np.uint8))
    fg = im.resize((side, round(im.height * side / im.width)), Image.LANCZOS)
    mask = Image.new("L", fg.size, 0)
    mask.paste(255, (6, 6, fg.width - 6, fg.height - 6))
    bg.paste(fg, ((W - side) // 2, cy - fg.height // 2), mask.filter(ImageFilter.GaussianBlur(4)))
    return bg


def images():
    # 683553: pupil's name, class and the teacher's name blurred; the left column with the red BADs fills the frame, the second at y ~930
    p = soften(px(683553), [(800, 130, 1010, 235), (520, 180, 700, 240)], sigma=9)
    cover(p, (0, 213, 600, 1280)).save("img/683553v.jpg", quality=95)   # the second BAD sits at y ~930
    inset(px(1356450), (90, 90, 1190, 1190), 660, 940, dark_=0.0).save("img/1356450v.jpg", quality=95)
    framed(px(5757815), (0, 0, 1280, 851), 640, dark=0.55).save("img/5757815v.jpg", quality=95)
    cover(src("H1")).save("img/H1.jpg", quality=95)
    h2 = soften(src("H2"), [(470, 1250, 1060, 1990)], sigma=4)       # the report's pseudo-handwriting
    cover(h2, (300, 0, 1481, 2100)).save("img/H2.jpg", quality=95)
    cover(h2, (0, 560, 760, 1911)).save("img/H2c.jpg", quality=95)
    cover(src("H3")).save("img/H3.jpg", quality=95)
    cover(src("H3b")).save("img/H3b.jpg", quality=95)
    h4 = soften(src("H4"), [(330, 1050, 1330, 2050)], sigma=3)
    cover(h4).save("img/H4.jpg", quality=95)
    h5 = soften(src("H5"), [(290, 500, 880, 1210)], sigma=3)     # the whole framed report, so no seam shows
    shift(cover(h5), -260).save("img/H5.jpg", quality=95)
    cover(h5, (107, 45, 1007, 1645)).save("img/H5c.jpg", quality=95)
    print("img/683553v, 1356450v, 5757815v, H1, H2, H2c, H3, H3b, H4, H5, H5c")


def sampul():
    """Background of the Canva cover: the framed report in the empty office (H5, frame at y 640-1200), the wall
    above it darkened for the headline."""
    im = Image.open("img/H5.jpg").convert("RGB")
    dark(im, [(0, 0.82), (580, 0.72), (700, 0.25), (760, 0.0), (1500, 0.0), (1700, 0.45), (1919, 0.65)]).save(
        "120-latar-sampul.jpg", quality=93)
    print("120-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
