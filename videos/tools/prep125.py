"""Prep for Titik Heran #125 (BlackBerry Bold 9790 at half price, Rp 2,3 juta instead of 4,6 juta, for the first 1.000
buyers at Pacific Place, Jakarta, 25 Nov 2011: about 5.000 came, some were paid to queue, at least 90 fainted and some
broke bones (The Jakarta Post), the sale was stopped and RIM Indonesia's president director was named a suspect; since
4 Jan 2022 BlackBerry OS 7.1 and older no longer reliably works for calls and SMS), run in the episode work dir.
vo: the v4 take (vo125.mp3, 31,95 s, TTS "Blekberi", "ngantre", "hape"); w125.json holds the take's words as written for
  the TTS with the timings Scribe heard (Scribe heard "BlackBerry" right). render.py tightens plain pauses and speeds the
  rest up about 5 % to land on 30 s.
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI): 365058 (a white BlackBerry Bold on a cloth bag; only the left phone, the second phone
  with a face on its screen cropped out, and the first phone's screen, a wallpaper with a face, softened) as 365058v (on a blurred copy of itself) and 365058c (a close cut, also the
  CTA of #124); 7304261 (a hand holding rupiah notes) at full width on a blurred copy of itself; 2202189 (a black
  BlackBerry Bold, the carrier name under the keyboard softened) as 2202189s for skema125.py.
- Higgsfield images generated for this batch via MCP on 17 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CSclean, the logo key painted out; H3, H5b and H6 Seedream 4.5 1440x2560): H1 (the night queue on
  folding stools, cash held out; the few faces softened), H2 (the crowd pressing on the railings at the mall doors; the
  two newspapers' pseudo-text softened), H3 (a sandal left on the floor), H4 (two guards from behind close the glass
  doors), H5b (an empty executive chair, a sealed envelope and the white phone; the first take H5 showed a skyline like
  Kuala Lumpur and an iPhone, so it is not used), H6 (the white phone in a dusty drawer; the receipts softened). All are
  labelled "ilustrasi".
clips: 31701v is made by prep124.py (the same cut opens #125 and closes #124); copy it from the #124 work dir.
usage: python3 prep125.py [images]
"""
import os
import sys

from PIL import ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, src, px
from prep120 import soften, inset
from skema124 import framed


def sharp(im):
    return im.filter(ImageFilter.UnsharpMask(2, 60, 2))


def images():
    w = soften(px(365058), [(236, 450, 452, 626)], sigma=14)          # the white Bold only: x 218-474, y 384-797;
    # its screen (a wallpaper with a person's face, carrier and date text) softened
    inset(sharp(w), (150, 330, 545, 860), 900, 930, dark_=0.4).save("img/365058v.jpg", quality=95)
    sharp(cover(w, (186, 330, 506, 899))).save("img/365058c.jpg", quality=95)
    framed("img/7304261.jpg", 600).save("img/7304261v.jpg", quality=95)
    soften(px(2202189), [(290, 1160, 490, 1245)], sigma=8).save("img/2202189s.jpg", quality=95)
    h1 = soften(src("H1"), [(290, 1480, 500, 1640), (1030, 1820, 1290, 2050), (0, 1280, 300, 1480)], sigma=12)
    cover(h1).save("img/H1.jpg", quality=95)
    h2 = soften(src("H2"), [(230, 1000, 392, 1170), (1180, 1034, 1436, 1262)], sigma=8)
    cover(h2).save("img/H2.jpg", quality=95)
    for k in ("H3", "H4", "H5b"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    h6 = soften(src("H6"), [(690, 1740, 1040, 1990), (1018, 1152, 1224, 1459)], sigma=8)
    cover(h6).save("img/H6.jpg", quality=95)
    print("img/365058v, 365058c, 7304261v, 2202189s, H1-H4, H5b, H6")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
