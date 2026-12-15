"""Prep for Titik Heran #121 (dr. Didik Gunawan Tamtomo of FK UNS scraped his own upper arm with a coin and coconut
oil and had it biopsied an hour later: widened capillaries, red cells outside the vessels, mild inflammation, skin not
damaged; in America the Vietnamese cao gio was once taken for child abuse and parents went to court), run in the
episode work dir.
vo: the v4 take (vo121.mp3, 33,52 s, TTS "U-En-Es", "beta endorfin") is tightened by render.py (TIGHT) and sped up to
  30 s (TARGET); w121.json holds the take's aligned words (from the speech node).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI): 2090575 (coconut oil in a jar with a wooden scoop) and 275984 (microscope objectives),
  each set on its own blurred copy between title and captions.
- Higgsfield images generated for this batch via MCP on 15 Dec 2026 (hf/*.png, Nano Banana 2 2K 1536x2752, reference
  CS, a doctor's-arm/coin/saucer/sarong sheet; H1 Seedream 4.5 1440x2560): H1 (a 1970s American exam room: a folded
  child's T-shirt, a coin and an oil bottle on the couch, a doctor's hand writing on a clipboard; the clipboard's
  pseudo-writing is blurred; H1c its cut on the shirt, coin and oil), H2 (a courtroom from behind the defence table, an
  Asian couple seen from behind, the judge far off and out of focus), H3 (rainy night: a man in a sarong from behind,
  his back scraped with a coin; moved up so the stripes clear the captions), H4 (the doctor's own upper arm scraped
  with a copper coin, a saucer of oil, a microscope behind; H4c its cut on the stripes, the background of skema121
  stempel), H6 (the same man resting face down after kerokan, ginger tea; also the darkened background of skema121
  endorfin). No child appears in any image and no face shows; all are labelled "ilustrasi".
sampul: the background of the Canva cover (H4, the doctor scraping his own arm), see videos/sampul/src/.
usage: python3 prep121.py [images|sampul]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px, dark
from prep120 import soften, inset


def images():
    inset(px(2090575), (250, 40, 1030, 820), 760, 930, dark_=0.5).save("img/2090575v.jpg", quality=95)
    framed(px(275984), (0, 0, 1280, 848), 560, dark=0.5).save("img/275984v.jpg", quality=95)
    h1 = soften(src("H1"), [(150, 1720, 960, 2140)], sigma=7)     # the clipboard's pseudo-writing
    cover(h1).save("img/H1.jpg", quality=95)
    cover(h1, (450, 562, 1200, 1895)).save("img/H1c.jpg", quality=95)
    cover(src("H2")).save("img/H2.jpg", quality=95)
    shift(cover(src("H3")), 150).save("img/H3.jpg", quality=95)
    h4 = src("H4")
    cover(h4).save("img/H4.jpg", quality=95)
    cover(h4, (300, 736, 1100, 2158)).save("img/H4c.jpg", quality=95)
    cover(src("H6")).save("img/H6.jpg", quality=95)
    print("img/2090575v, 275984v, H1, H1c, H2, H3, H4, H4c, H6")


def sampul():
    """Background of the Canva cover: H4 (the doctor scraping his own arm), top darkened for the headline."""
    im = shift(cover(src("H4")), -160)  # arm and white coat lower, below the headline
    dark(im, [(0, 0.75), (600, 0.6), (760, 0.0), (1500, 0.0), (1700, 0.4), (1919, 0.6)]).save(
        "121-latar-sampul.jpg", quality=93)
    print("121-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
