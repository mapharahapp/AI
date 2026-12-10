"""Prep for Titik Heran #111 (Ratu, the Sumatran rhino villagers in Lampung took for a babi ngepet in Sep 2005, now a
grandmother at the Suaka Rhino Sumatra, Way Kambas), run in the episode work dir.
vo: the v4 take (vo111.mp3, 30,67 s, w111_raw.json from the ElevenLabs timings): the beats after "Sumatra..." (the
  reveal) and "nama..." (before "Ratu.") grow by 0,15 s and 0,2 s, filled with the room tone after "senjata!"
  (prep110.grow); writes vo111pad.wav and w111.json. render.py then tightens the plain pauses (TIGHT).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
  (y 1210-1400) stay clear of the rhinos' heads.
- Higgsfield images generated for this batch via MCP on 10 Dec 2026 (hf/*.png, Nano Banana 1536x2752, CS2 as the
  reference for every rhino: dark grey-brown, two horns, hairy ear fringes): H1 (villagers with torches and sticks on
  a dirt road at dawn) as it is, H2 (the rhino walks down the village road at dawn) whole and H2c its cut on the rhino,
  H3 (Seedream 4.5, 1440x2560: the rhino's portrait among ferns) moved up 40 px and H3c its cut on the head, H4 (keepers
  walk her down a ramp from a truck, villagers watch) and H5 (a rhino at a crate by a cargo plane, keepers with leaves:
  Andalas arrives) as they are, H6 (two adults and a calf in a wallow: three generations) moved up 150 px and H6c its
  cut on the first adult. All are labelled "ilustrasi"; no real Ratu or Andalas photo is used.
  The naskah's Pixabay opener 3335982 (an Indian rhino's head) is dropped: H2c (the rhino in the village) carries the
  hook's scene, and an Indian rhino next to the words "badak Sumatra" would mislead.
clips: 203472 (a wild boar rooting at a mud pool, 3840x2160), its first 3,5 s (the boar faces right, snout in the
  mud) as a 1080x1080 cut on its blurred copy (prep108.clip).
sampul: the background of the Canva cover (H2, the rhino on the village road), see videos/sampul/src/.
usage: python3 prep111.py [vo|images|clips|sampul]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, src, dark
from prep108 import clip
from prep110 import grow


def vo():
    grow("111", [("Sumatra...", 0.15, 11.93, 12.08, 5.75, 6.10), ("nama...", 0.2, 17.60, 17.76, 5.75, 6.10)])


def images():
    cover(src("H1")).save("img/H1.jpg", quality=95)
    cover(src("H2")).save("img/H2.jpg", quality=95)
    cover(src("H2"), (268, 671, 1268, 2449)).save("img/H2c.jpg", quality=95)
    shift(cover(src("H3")), 40).save("img/H3.jpg", quality=95)
    cover(src("H3"), (400, 492, 1300, 2092)).save("img/H3c.jpg", quality=95)
    cover(src("H4")).save("img/H4.jpg", quality=95)
    cover(src("H5")).save("img/H5.jpg", quality=95)
    shift(cover(src("H6")), 150).save("img/H6.jpg", quality=95)
    cover(src("H6"), (40, 770, 840, 2192)).save("img/H6c.jpg", quality=95)
    print("img/H1..H6.jpg, H2c, H3c, H6c")


def clips():
    clip(203472, 320, 500, 0.0, 3.5)
    print("clips/203472v.mp4")


def sampul():
    """Background of the Canva cover: H2 as it is (the sky and the palms above the rhino take the headline), top and
    bottom darkened for the text."""
    im = cover(src("H2"))
    dark(im, [(0, 0.82), (600, 0.70), (820, 0.0), (1500, 0.0), (1700, 0.45), (1919, 0.6)]).save(
        "111-latar-sampul.jpg", quality=93)
    print("111-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["vo", "images", "clips"]:
        {"vo": vo, "images": images, "clips": clips, "sampul": sampul}[a]()
