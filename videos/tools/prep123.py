"""Prep for Titik Heran #123 (Kraken, the Komodo dragon at the Smithsonian's National Zoo, stole a handkerchief from
her keeper's back pocket and played tug-of-war like a puppy; filmed for 2 years in 31 sessions (Burghardt et al.,
2002); she was the first Komodo hatched outside Indonesia, 13 Sep 1992, and her parents Friendty and Sobat were a
1988 gift from Indonesia), run in the episode work dir.
vo: the v4 take (vo123.mp3, 34,88 s, TTS "Frisbi", "Dua tahun"); w123.json holds the take's words with the timings
  Scribe heard (text from the TTS, start/end from Scribe). render.py tightens the plain pauses and speeds the rest up
  about 7 % (TARGET 30,3).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI): 2324160 (a handkerchief knotted in a jeans back pocket) and 2556820 (two retrievers in
  a tug-of-war), both at full width on a blurred copy of themselves.
- Higgsfield images generated for this batch via MCP on 16 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CS; H2, H3, H5 Seedream 4.5 1440x2560): H1 (tug-of-war over the keeper's handkerchief, only his
  forearm in frame), H2 (the dragon carries a red Frisbee; H2c its cut on the head), H3 (a 1990s camcorder on a tripod
  films the dragon nudging a bucket; the clipboard's pseudo-writing blurred), H4 (the dragon pulls the handkerchief
  from the keeper's back pocket, keeper from the waist down; moved down so the cloth clears the title), H5 (a hatchling
  on its egg in an incubator tray). All are labelled "ilustrasi"; no keeper's face shows and no AI text can be read.
usage: python3 prep123.py [images]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px
from prep120 import soften


def images():
    framed(px(2324160), (380, 0, 1280, 712), 640, dark=0.5).save("img/2324160v.jpg", quality=95)
    framed(px(2556820), (0, 0, 1280, 853), 640, dark=0.5).save("img/2556820v.jpg", quality=95)
    shift(cover(src("H1")), 200).save("img/H1.jpg", quality=95)
    h2 = src("H2")
    shift(cover(h2), 120).save("img/H2.jpg", quality=95)
    cover(h2, (340, 620, 1060, 1900)).save("img/H2c.jpg", quality=95)
    h3 = soften(src("H3"), [(500, 2060, 1100, 2460)], sigma=7)           # the clipboard's pseudo-writing
    shift(cover(h3), 150).save("img/H3.jpg", quality=95)
    shift(cover(src("H4")), -300).save("img/H4.jpg", quality=95)
    cover(src("H5")).save("img/H5.jpg", quality=95)
    print("img/2324160v, 2556820v, H1, H2, H2c, H3, H4, H5")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
