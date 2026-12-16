"""Prep for Titik Heran #122 (120 runners ran a full marathon, 34 laps and 42,2 km, inside IKEA Croydon on 13 Dec 2026:
no overtaking in the tableware aisle, breakages to be paid for, rest allowed on the display beds; the winner was a
former IKEA employee, and the medal was a mini chair you had to assemble yourself), run in the episode work dir.
vo: the v4 take (vo122.mp3, 32,48 s, TTS "Seratus dua puluh", "Ikea"); w122.json holds the take's words with the
  timings Scribe heard (merged by /tmp script: text from the TTS, start/end from Scribe). render.py tightens the plain
  pauses and speeds the rest up about 2 % (TARGET).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI): 2269591 (a furniture-store bedroom display; the poster on the back wall blurred),
  3684076 (a marathon medal on its ribbon; the ribbon's logo softened, the child behind it is out of focus and cut at
  the shoulders). 4864033 (a sofa showroom) is used by skema122.py.
- Higgsfield images generated for this batch via MCP on 16 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CS; H3 and H6 Seedream 4.5 1440x2560): H1 (runners from behind along the bedroom displays, a blue
  bag costume and a Viking helmet), H2 (the tableware aisle, runners in single file; H2c its cut on the plate shelves,
  H2b its cut on the runners), H3 (plates wobbling at a table edge, orange shoes rushing past; the sign at the back
  blurred), H4 (the runner face down on a display bed), H5 (the winner from behind breaks the tape by the tills; the
  supporters' faces behind the tape blurred), H6 (the mini chair and its hex key in a palm), H6b (the assembled chair
  on the yellow vest, cut below the bowed head, which looks odd), kit (the flat-pack medal kit, cut from the reference sheet CS). All are labelled "ilustrasi";
  no runner's face shows and no AI text can be read.
usage: python3 prep122.py [images]
"""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import W, H, cover, shift, src, px, dark
from prep120 import soften, inset


def images():
    p = soften(px(2269591), [(500, 170, 580, 380)], sigma=8)              # the poster on the back wall
    cover(p, (230, 0, 770, 853), pos=0.5).save("img/2269591v.jpg", quality=95)
    m = soften(px(3684076), [(405, 40, 600, 335)], sigma=5)               # the logo on the ribbon
    cover(m, (250, 0, 770, 853)).save("img/3684076v.jpg", quality=95)
    cover(src("H1")).save("img/H1.jpg", quality=95)
    h2 = src("H2")
    cover(h2).save("img/H2.jpg", quality=95)
    cover(h2, (0, 0, 1000, 1778)).save("img/H2c.jpg", quality=95)
    cover(h2, (300, 900, 1236, 2564)).save("img/H2b.jpg", quality=95)
    h3 = soften(src("H3"), [(1230, 550, 1440, 750)], sigma=10)            # the poster at the back
    cover(h3).save("img/H3.jpg", quality=95)
    cover(src("H4")).save("img/H4.jpg", quality=95)
    h5 = soften(src("H5"), [(400, 1230, 1170, 1430)], sigma=9)            # the supporters' faces behind the tape
    cover(h5).save("img/H5.jpg", quality=95)
    cover(src("H6")).save("img/H6.jpg", quality=95)
    shift(cover(src("H6b"), (330, 1300, 1180, 2752)), 250).save("img/H6b.jpg", quality=95)  # cut below the bowed head
    inset(src("CS"), (600, 1100, 1120, 1880), 700, 1040, dark_=0.35).save("img/kit.jpg", quality=95)
    print("img/2269591v, 3684076v, H1, H2, H2c, H2b, H3, H4, H5, H6, H6b, kit")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
