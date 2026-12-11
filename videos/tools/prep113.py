"""Prep for Titik Heran #113 (the long-tailed macaques of Pura Uluwatu, Bali, that take visitors' phones and hold
out for a better ransom; Leca et al. 2021, WSJ 2025), run in the episode work dir.
vo: nothing here; the v4 take (vo113.mp3, 32,84 s) is tightened by render.py (TIGHT).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
  (y 1210-1400) stay clear of the monkeys' faces and the props.
- Pixabay photos (1280 px wide): 4029536v (a macaque reaches into a visitor's jeans pocket: the hook, moved down 70 px),
  3541057v (a macaque eats from both hands) and 1542569v (the Uluwatu cliff with the path along its edge) fill the frame (cover);
  2713264f (an adult with long cheek whiskers beside a young one) is set whole on a blurred, darkened copy of itself.
- Higgsfield images generated for this batch via MCP on 11 Dec 2026 (hf/*.png, Nano Banana 2 1536x2752; the
  reference for every monkey is CS2, the keeper's is the keeper panel of the first sheet): H1 (THE MONKEY hugs a
  phone on the carved wall, cliff and ocean behind) as it is; H2 (a young monkey chews a pink hair clip, a key ring
  and an empty bottle beside it) moved up 60 px; H3 (the keeper, from behind, holds up one cracker, the monkey looks
  away with the phone) moved down 280 px and H3c its cut on the monkey and the phone; H4 (the monkey catches an egg,
  the phone drops toward the keeper's palm, a bag of fruit on the wall) moved down 220 px; H5 (the keeper walks off
  with a basket of phones, glasses and a wallet) moved down 100 px and H5c its cut on the basket; H6 (the monkey
  eats the egg, the fruit beside it, a hand takes the phone back) moved down 60 px and H6c its cut on the hand
  and the phone (moved up 200 px). All are labelled "ilustrasi"; the keeper is invented and never shows his face.
sampul: the background of the Canva cover (H1, the monkey with the phone), see videos/sampul/src/.
usage: python3 prep113.py [images|sampul]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px, dark


def images():
    shift(cover(px(4029536), (150, 0, 630, 854)), -70).save("img/4029536v.jpg", quality=95)
    cover(px(3541057), (200, 0, 680, 853)).save("img/3541057v.jpg", quality=95)
    cover(px(1542569), (800, 0, 1280, 853)).save("img/1542569v.jpg", quality=95)
    framed(px(2713264), (0, 0, 1280, 960), 620).save("img/2713264f.jpg", quality=95)
    cover(src("H1")).save("img/H1.jpg", quality=95)
    shift(cover(src("H2")), 60).save("img/H2.jpg", quality=95)
    shift(cover(src("H3")), -280).save("img/H3.jpg", quality=95)
    cover(src("H3"), (324, 118, 1224, 1718)).save("img/H3c.jpg", quality=95)
    shift(cover(src("H4")), -220).save("img/H4.jpg", quality=95)
    shift(cover(src("H5")), -100).save("img/H5.jpg", quality=95)
    cover(src("H5"), (136, 689, 896, 2040)).save("img/H5c.jpg", quality=95)
    shift(cover(src("H6")), -60).save("img/H6.jpg", quality=95)
    shift(cover(src("H6"), (490, 1401, 1250, 2752)), 200).save("img/H6c.jpg", quality=95)
    print("img/4029536v, 3541057v, 1542569v, 2713264f, H1..H6.jpg, H3c, H5c, H6c")


def sampul():
    """Background of the Canva cover: H1 as it is (the sky and the frangipani above the monkey take the headline),
    top and bottom darkened for the text."""
    im = cover(src("H1"))
    dark(im, [(0, 0.82), (560, 0.72), (760, 0.0), (1500, 0.0), (1700, 0.45), (1919, 0.6)]).save(
        "113-latar-sampul.jpg", quality=93)
    print("113-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"images": images, "sampul": sampul}[a]()
