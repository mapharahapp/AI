"""Prep for Titik Heran #129 (the RT, rukun tetangga, comes from the tonarigumi the Japanese occupation set up across Java
in January 1944: groups of 10-20 households under the Jawa Hokokai that met every 35 days, handed out ration coupons and
reported on residents; after Japan's surrender the 28 Aug 1945 orders kept the tonarigumi watch going and the groups
became the RT; in Japan itself the occupation authorities banned the tonarigumi in 1947, they came back after 1951),
run in the episode work dir after prep128.py has made img/7106312v.jpg the same way. No rising-sun flag, military
emblem or soldier is shown; Japan is present only through the seal and the map.
vo: the v4 take (vo129.mp3, 31,84 s); w129.json holds its words with the timings forced alignment gave. render.py
  tightens the plain pauses and speeds it up to land on 30 s.
images: every still as a finished 1080x1920 frame, so the title (y 300-760), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI): 7106312 (a smiling man in a peci holding a phone, a stock model standing in for "Pak
  RT"; the frame #128 ends on and this reel opens and ends on, made by prep128.pv7106312); 3431772 (rupiah notes) cut to
  the 100.000 note; 1283234 (an eye peeking through wooden planks, b/w) cut to its right edge; 2553104 (an old
  handwritten ledger) at full width from y 560 on a blurred copy of itself.
- Higgsfield images generated for this batch via MCP on 19 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CS, H5 Seedream 4.5 1440x2560): H1 (Java 1944 at dusk: the group head pins a blank sheet on the
  notice board, villagers from behind; a cheek at H1c's edge softened) cut close as H1c; H1 (three profiles on its
  right softened) is only used blurred and darkened under skema_jawa;
  H2 (the night meeting on a porch by an oil lamp; the cheek at its left edge softened) moved up 300 px; H3b (the retake of H3: from above, his hands write
  in a ledger; the pseudo-writing softened); H4 (the same lane late in 1945, a small red-and-white flag) moved down
  220 px so the flag clears the title; H5 came out as two panels: H5a (top: a Tokyo lane of wooden houses, 1947) and H5b (bottom: the neighbourhood
  board taken down, used by skema_larang). All are labelled "ilustrasi"; no face shows and no AI text can be read.
usage: python3 prep129.py [images] [sampul]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px
from prep120 import soften
from prep128 import pv7106312

H1_FACES = [(430, 1500, 505, 1625),      # the woman's cheek at H1c's left edge
            (1270, 1420, 1536, 1635)]    # three profiles right of the board (outside H1c; H1 is only used blurred)
H1C_BOX = (440, 800, 1260, 2258)         # the group head pinning the sheet, the board, the bun of the woman beside him
H2_FACES = [(60, 1600, 205, 1800)]       # the cheek and ear of the man at the left edge
H3B_TEXT = [(700, 960, 1110, 1790)]      # the ledger's pseudo-writing
H5A_BOX, H5B_BOX = (0, 0, 1440, 1280), (0, 1280, 1440, 2560)


def images():
    pv7106312().save("img/7106312v.jpg", quality=95)
    cover(px(3431772), None, 0.22).save("img/3431772v.jpg", quality=95)
    cover(px(1283234), None, 1.0).save("img/1283234v.jpg", quality=95)
    framed(px(2553104), (160, 0, 1180, 853), 560, dark=0.5).save("img/2553104v.jpg", quality=95)
    h1 = soften(src("H1"), H1_FACES, sigma=12)
    cover(h1).save("img/H1.jpg", quality=95)
    cover(h1, H1C_BOX).save("img/H1c.jpg", quality=95)
    shift(cover(soften(src("H2"), H2_FACES, sigma=9)), 300).save("img/H2.jpg", quality=95)
    cover(soften(src("H3b"), H3B_TEXT, sigma=4)).save("img/H3.jpg", quality=95)
    shift(cover(src("H4")), -220).save("img/H4.jpg", quality=95)
    cover(src("H5"), H5A_BOX, 0.3).save("img/H5a.jpg", quality=95)
    cover(src("H5"), H5B_BOX, 0.75).save("img/H5b.jpg", quality=95)
    print("img/7106312v, 3431772v, 1283234v, 2553104v, H1, H1c, H2, H3, H4, H5a, H5b")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 129A = the 1944 notice board with
    the villagers from behind (H1c), its dusk sky under the headline; 129B = the ledger and the oil lamp from above (H3b,
    the writing softened), the desk the old coupon and the phone sit on."""
    shift(cover(soften(src("H1"), H1_FACES, sigma=12), H1C_BOX), -120).save("129A.jpg", quality=92)
    cover(soften(src("H3b"), H3B_TEXT, sigma=4)).save("129B.jpg", quality=92)
    print("129A.jpg, 129B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
