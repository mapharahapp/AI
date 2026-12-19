"""Prep for Titik Heran #128 (Masako Wakamiya, born 1935 in Tokyo, a bank clerk for 43 years from the age of 18, bought
her first computer close to 60 while caring for her mother; app makers ignored her asks for apps for old people, so she
learned to code; in Feb 2017, at 81, her iPhone game Hinadan came out (put 12 Hinamatsuri dolls on their tiers); at WWDC
2017 in San Jose Tim Cook hugged her and called her the world's oldest app developer), run in the episode work dir.
Masako Wakamiya and Tim Cook are never shown: no photo of them, no face; THE GRANNY in the Higgsfield images is invented
and seen from behind only. No Apple logo, no WWDC or App Store text.
vo: the v4 take (vo128.mp3, 32,24 s); w128.json holds its words with the timings forced alignment gave. render.py
  tightens the plain pauses and speeds it up to land on 30 s.
images: every still as a finished 1080x1920 frame, so the title (y 300-760), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI): 4130253 (an old woman's wrinkled hands holding an iPhone; not Masako Wakamiya; the
  screen's app icons softened so no logo can be read) at full width from y 660, 1:1; 6135627 (a real hina doll in
  kimono, 961x1280) cut to its right edge and moved down 300 px so the face sits under the title; 7106312 (a smiling
  man in a peci holding a phone; a stock model) at full width from y 630, 1:1: the frame #129 opens on, so the pagi reel
  runs into the sore one (pv7106312, shared with prep129.py).
- Higgsfield images generated for this batch via MCP on 19 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CS, H4 Seedream 4.5 1440x2560): H1 (1990s CRT at night, the folded futon), H2b (the retake of H2:
  waiting at a blank laptop, the clock with no numbers) moved up 250 px, H3 (hands coding, red glasses, a pencil
  sketch of the doll tiers), H4 (hands holding a phone with a hina doll game), H5 (the hug from behind: the man's head
  is hidden behind hers, the tip of his ear softened) and H5c (its close cut on the arms), H6 (her back to a golden
  stage). All are labelled "ilustrasi"; no face shows and no AI text can be read.
usage: python3 prep128.py [images] [sampul]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px
from prep120 import soften

SCREEN_4130253 = [(462, 46, 752, 610)]     # the iPhone's screen: app icons and dock
H5_EAR = [(915, 790, 995, 915)]           # the tip of the man's ear above her hair


def pv7106312():
    """the man in a peci with a phone at full width from y 630 (1:1, no upscaling): his peci just under the title, the
    face above the watermark's line, the phone above the captions"""
    return framed(px(7106312), (100, 0, 1180, 854), 630, dark=0.5)


def images():
    framed(soften(px(4130253), SCREEN_4130253, sigma=9), (100, 0, 1180, 853), 660, dark=0.5).save(
        "img/4130253v.jpg", quality=95)
    shift(cover(px(6135627), None, 1.0), -300).save("img/6135627v.jpg", quality=95)
    pv7106312().save("img/7106312v.jpg", quality=95)
    cover(src("H1")).save("img/H1.jpg", quality=95)
    shift(cover(src("H2b")), 250).save("img/H2.jpg", quality=95)
    cover(src("H3")).save("img/H3.jpg", quality=95)
    cover(src("H4")).save("img/H4.jpg", quality=95)
    h5 = soften(src("H5"), H5_EAR, sigma=14)
    cover(h5).save("img/H5.jpg", quality=95)
    cover(h5, (300, 600, 1300, 2378)).save("img/H5c.jpg", quality=95)
    cover(src("H6")).save("img/H6.jpg", quality=95)
    print("img/4130253v, 6135627v, 7106312v, H1, H2, H3, H4, H5, H5c, H6")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 128A = her back to the golden stage
    (H6) moved down 160 px, the bright screen under the headline; 128B = the hands coding beside the red glasses and the
    doll sketch (H3), the desk object scene the cover's badge sits on."""
    shift(cover(src("H6")), -160).save("128A.jpg", quality=92)
    cover(src("H3")).save("128B.jpg", quality=92)
    print("128A.jpg, 128B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
