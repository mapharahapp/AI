"""Prep for Titik Heran #116 (the man in a red jacket who said he fled from an animal and got stuck in a chimney in
Santa Clara County, California, 8 Dec 2026), run in the episode work dir.
vo: nothing here; the v4 take (vo116.mp3, 34,08 s) is tightened by render.py (TIGHT).
video: the opening shots are real Pixabay videos used as they are (render.py crops them): 4727 (a dog running at the
  camera across a park, from 8 s in) and 7544 (a brick chimney on a roof, smoke in a blue sky).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
  (y 1210-1400) stay clear of the man and the props.
- Higgsfield images generated for this batch via MCP on 13 Dec 2026 (hf/*.png, Nano Banana 2 2K 1536x2752; the
  reference for the man is CS, a back/legs/hands sheet, and for the house H1): H1 (THE MAN IN RED crouches at the
  chimney of the house with the Christmas lights) as it is and H1c its cut on the man; H2 (he climbs the wooden side
  gate) moved up 60 px; H3 (he has slid into the chimney, the grate beside him) as it is; H4 (two legs dangle in the
  living-room fireplace, the presents untouched; the names knitted on the three stockings are painted out) as it is;
  H5 (two firefighters haul a rope over the chimney, red and blue lights) as it is; H6 (handcuffed wrists in the red
  sleeves, the gloves on the ground) moved down 80 px; H7 (a glowing wire reindeer on the lawn) as it is and H7c its
  cut on the reindeer, moved down 320 px so its head clears the title; H8 (only his legs stick out of the chimney, a full moon; the pattern band at the top is
  cropped away) as it is. All are labelled "ilustrasi"; the man is real
  but never shows a face.
sampul: the background of the Canva cover (H8, the legs in the chimney under the moon), see videos/sampul/src/.
usage: python3 prep116.py [images|sampul]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, src, dark
from prep112 import unlabel

# the knitted names on the three stockings in H4 (source px)
H4_LABELS = [(255, 1025, 360, 1110), (615, 1060, 695, 1135), (915, 1095, 1005, 1170)]


def h8():
    """H8 without the patterned band the model left along the top"""
    im = src("H8")
    return im.crop((0, 480, im.width, im.height))


def images():
    h1 = src("H1")
    cover(h1).save("img/H1.jpg", quality=95)
    cover(h1, (330, 900, 1230, 2500)).save("img/H1c.jpg", quality=95)
    shift(cover(src("H2")), 60).save("img/H2.jpg", quality=95)
    cover(src("H3")).save("img/H3.jpg", quality=95)
    cover(unlabel(src("H4"), H4_LABELS, pad=20)).save("img/H4.jpg", quality=95)
    cover(src("H5")).save("img/H5.jpg", quality=95)
    shift(cover(src("H6")), -80).save("img/H6.jpg", quality=95)
    h7 = src("H7")
    cover(h7).save("img/H7.jpg", quality=95)
    shift(cover(h7, (520, 960, 1520, 2738)), -320).save("img/H7c.jpg", quality=95)
    im8 = h8()
    cover(im8).save("img/H8.jpg", quality=95)
    print("img/H1..H8.jpg, H1c, H7c")


def sampul():
    """Background of the Canva cover: H8 (the legs in the chimney under the moon), top and bottom darkened for the text."""
    im = cover(h8())
    dark(im, [(0, 0.8), (520, 0.6), (760, 0.0), (1500, 0.0), (1700, 0.45), (1919, 0.6)]).save(
        "116-latar-sampul.jpg", quality=93)
    print("116-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"images": images, "sampul": sampul}[a]()
