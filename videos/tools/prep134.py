"""Prep for Titik Heran #134 (Koshik, an Asian elephant born in 1990 at Everland in Yongin, South Korea, imitates five
Korean words by putting the tip of his trunk into his mouth; 16 native speakers wrote down 47 recordings, "annyong" was
right most often; from 1995 to 2002 he was the only elephant there and people were his only social contact, and the
authors suggest he matched his voice to them to bond (Stoeger et al., Current Biology 22(22), 2012); he now lives with
two elephants, Hati and Udara (Money Today, 12 Aug 2026)), run in the episode work dir.
vo: the v4 take (vo134.mp3, 33,96 s); w134.json holds the script's words with the timings Scribe heard (67 words).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI; at most 1280 px; stock Asian elephants, not Koshik): 4292973 (trunk curled into the
  mouth, 2019) wide (v) and cut to the eye (t); 4738276 (facing the camera, mouth open, 2020) with our own speech
  balloon in Hangul; 5810995 (hands writing Hangul, 2020), turned 180 degrees so the letter reads upright; 4658095
  (two Asian elephants, 2019); 3845590 (Everland, 2018); 3509788 (an orangutan under a sheet of brown paper, 2018: the
  frame #135 opens on, pv3509788, shared with prep135.py).
- Higgsfield images generated for this batch via MCP on 22 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CS; H4 Seedream 4.5 1440x2560): H1 (the trunk tip inside his mouth) moved down 40 px and H1t (cut to
  eye, mouth and trunk), H2 (the young elephant alone at dusk, the keeper walking off) moved up 330 px, H3 (the keeper
  from behind and the elephant) moved down 90 px and H3t (cut to the elephant's face), H4 (hands writing in bed next
  to a phone). All are labelled "ilustrasi".
sampul: the backgrounds of the flyer-carousel covers (134A, 134B).
usage: python3 prep134.py [images] [sampul]
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px, dark

HANGUL = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"


def pv3509788():
    """the orangutan under a sheet of brown paper, scaled 1,14x with its top at y 500: the paper sits just under the
    title, the eyes at y 877 and the mouth above the captions; #134 ends and #135 starts and ends on it"""
    return framed(px(3509788), (250, 20, 1200, 853), 500, dark=0.5)


def balloon(im, text, box, tail, size=104):
    """a white speech balloon with Hangul on a frame; box = x0, y0, x1, y1 and tail = the tip's x, y"""
    s = 2
    lay = Image.new("RGBA", (im.width * s, im.height * s))
    d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = [v * s for v in box]
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.polygon([(cx - 60 * s, cy), (tail[0] * s, tail[1] * s), (cx - 10 * s, y1 - 14 * s)], fill=(255, 255, 255, 255))
    d.rounded_rectangle([x0, y0, x1, y1], radius=(y1 - y0) / 2, fill=(255, 255, 255, 255))
    f = ImageFont.truetype(HANGUL, size * s)
    d.text((cx, cy), text, font=f, fill=(25, 25, 30, 255), anchor="mm", stroke_width=2 * s, stroke_fill=(25, 25, 30, 255))
    lay = lay.resize(im.size, Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.putalpha(lay.getchannel("A").filter(ImageFilter.GaussianBlur(14)).point(lambda v: v // 2))
    out = im.convert("RGBA")
    out.alpha_composite(sh, (0, 8))
    out.alpha_composite(lay)
    return out.convert("RGB")


def images():
    framed(px(4292973), (100, 40, 1000, 851), 560, dark=0.5).save("img/4292973v.jpg", quality=95)
    framed(px(4292973), (500, 60, 1060, 520), 600, dark=0.5).save("img/4292973t.jpg", quality=95)
    im = framed(px(4738276), (150, 0, 1000, 854), 390, dark=0.5)
    balloon(im, "안녕!", (690, 1010, 1040, 1180), (600, 1130)).save("img/4738276v.jpg", quality=95)
    framed(px(5810995).rotate(180), (330, 120, 1130, 853), 620, dark=0.5).save("img/5810995v.jpg", quality=95)
    framed(px(4658095), (60, 0, 1230, 860), 600, dark=0.5).save("img/4658095v.jpg", quality=95)
    framed(px(3845590), (130, 0, 1020, 853), 580, dark=0.5).save("img/3845590v.jpg", quality=95)
    pv3509788().save("img/3509788v.jpg", quality=95)
    shift(cover(src("H1")), -40).save("img/H1.jpg", quality=95)
    cover(src("H1"), box=(200, 323, 1380, 2421)).save("img/H1t.jpg", quality=95)
    shift(cover(src("H2")), 330).save("img/H2.jpg", quality=95)
    shift(cover(src("H3")), -90).save("img/H3.jpg", quality=95)
    cover(src("H3"), box=(440, 401, 1440, 2179)).save("img/H3t.jpg", quality=95)
    cover(src("H4")).save("img/H4.jpg", quality=95)
    print("img/4292973v, 4292973t, 4738276v, 5810995v, 4658095v, 3845590v, 3509788v, H1, H1t, H2, H3, H3t, H4")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 134A = the trunk tip inside his
    mouth (H1) moved down 420 px under a dark band for the headline; 134B = the keeper and the elephant (H3), the object
    scene the flashcard sits on."""
    dark(shift(cover(src("H1")), -420), [(0, 0.6), (850, 0.5), (1100, 0.0), (1920, 0.0)]).save("134A.jpg", quality=92)
    cover(src("H3")).save("134B.jpg", quality=92)
    print("134A.jpg, 134B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
