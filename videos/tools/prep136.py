"""Prep for Titik Heran #136 (1955: a child's wrong-number call reaches Col. Harry Shoup at CONAD, the air-defence command
in Colorado Springs; the boy asks for Santa, the colonel plays along, his staff draw a sleigh on the plotting board, and
NORAD still takes the calls every 24 December (NPR StoryCorps, 19 Dec 2014; AP, Dec 2025; noradsanta.org)), run in the
episode work dir.
vo: the v4 take (vo136.mp3, 31,79 s); w136.json holds the script's words with the timings Scribe heard (68 words).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI; at most 1280 px; stock pictures, not the people of the story): 7701573 and 7701574 (one
  boy in a fedora with a rotary phone, 2023), the black studio wall extended upward; 7701574b is the same frame with our
  own speech balloon; 79529 (a radar room, 2013), only the left 40 percent: the radar screen and the lit keys, no face
  and no name tag; 3262715 (an octopus with one arm raised, 2018: the frame #137 opens on, pv3262715, shared with
  prep137.py).
- Muse Image 2.0 images generated for this batch on Higgsfield, 23 Dec 2026 (hf/*.png, 1536x2736, character sheet CS and
  the empty command room as references): H1 (the colonel from behind, the glass map board) moved down 130 px and H1t (cut
  to his head, the handset and the shoulder), H2 (the boy in pyjamas dials) moved down 150 px, H3 (he sits on the floor,
  sleeve over his eyes) moved up 230 px, H4 (the colonel plays Santa), H5 (a hand draws the sleigh) and H5t (cut to the
  sleigh). All are labelled "ilustrasi".
sampul: the backgrounds of the flyer-carousel covers (136A, 136B).
clips: 119507 (a hand lifts the handset of a white rotary phone, 2022) for skema_kartu.
usage: python3 prep136.py [images] [clips] [sampul]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import W, H, cover, shift, framed, src, px, dark, clip

BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"


def pv3262715():
    """the octopus with one raised, curled arm (the "fist"), scaled 1,40x with its top at y 520: the arm and the eye sit
    just under the title; #136 ends and #137 starts and ends on it"""
    return framed(px(3262715), (230, 0, 1000, 871), 520, dark=0.5)


def studio(i, y0):
    """a vertical studio photo at the frame's full width with its top at y0; its near-black wall goes on upward"""
    im = px(i)
    s = W / im.width
    fg = im.resize((W, round(im.height * s)), Image.LANCZOS)
    row = fg.crop((0, 0, W, 24)).resize((W, 1), Image.BOX).resize((W, y0 + 60)).filter(ImageFilter.GaussianBlur(12))
    out = Image.new("RGB", (W, H))
    out.paste(row, (0, 0))
    m = Image.new("L", fg.size, 255)
    a = np.asarray(m).copy()
    a[:50] = (np.linspace(0, 1, 50)[:, None] * 255).astype(np.uint8)
    out.paste(fg, (0, y0), Image.fromarray(a))
    return out


def balloon(im, lines, box, tail, size=78):
    """a white speech balloon on a frame; box = x0, y0, x1, y1, tail = the tip's x, y"""
    s = 2
    lay = Image.new("RGBA", (im.width * s, im.height * s))
    d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = [v * s for v in box]
    bx = x0 + (x1 - x0) * 0.72
    d.polygon([(bx, y1 - 30 * s), (tail[0] * s, tail[1] * s), (bx + 96 * s, y1 - 30 * s)], fill=(255, 255, 255, 255))
    d.rounded_rectangle([x0, y0, x1, y1], radius=66 * s, fill=(255, 255, 255, 255))
    f = ImageFont.truetype(BOLD, size * s)
    n = len(lines)
    for k, (t, col) in enumerate(lines):
        d.text(((x0 + x1) / 2, (y0 + y1) / 2 + (k - (n - 1) / 2) * size * 1.18 * s), t, font=f, fill=col + (255,), anchor="mm")
    lay = lay.resize(im.size, Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.putalpha(lay.getchannel("A").filter(ImageFilter.GaussianBlur(16)).point(lambda v: v // 2))
    out = im.convert("RGBA")
    out.alpha_composite(sh, (0, 10))
    out.alpha_composite(lay)
    return out.convert("RGB")


def images():
    studio(7701573, 430).save("img/7701573v.jpg", quality=95)
    b = studio(7701574, 440)
    b.save("img/7701574v.jpg", quality=95)
    balloon(b, [("INI SINTERKLAS,", (28, 28, 34)), ("BUKAN?", (235, 50, 45))], (200, 300, 980, 540),
            (636, 1010)).save("img/7701574b.jpg", quality=95)
    cover(px(79529), box=(0, 0, 512, 914)).save("img/79529v.jpg", quality=95)
    pv3262715().save("img/3262715v.jpg", quality=95)
    shift(cover(src("H1")), -130).save("img/H1.jpg", quality=95)
    cover(src("H1"), box=(384, 512, 1308, 2155)).save("img/H1t.jpg", quality=95)
    shift(cover(src("H2")), -150).save("img/H2.jpg", quality=95)
    shift(cover(src("H3")), 230).save("img/H3.jpg", quality=95)
    cover(src("H4")).save("img/H4.jpg", quality=95)
    cover(src("H5")).save("img/H5.jpg", quality=95)
    cover(src("H5"), box=(230, 700, 1230, 2478)).save("img/H5t.jpg", quality=95)
    print("img/7701573v, 7701574v, 7701574b, 79529v, 3262715v, H1, H1t, H2, H3, H4, H5, H5t")


def clips():
    """119507 (a white rotary phone, 2022: a hand lifts the handset) as a 1080x1080 cut on its own blurred cover"""
    clip(119507, 480, 480, 3.45, 3.0)
    print("clips/119507v.mp4")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 136A = the boy with the phone
    (Pixabay 7701573, the frame the reel opens on) with his studio wall drawn up for the headline; 136B = the colonel on
    the phone in front of the glass map (H1), the scene the telephone note lies on."""
    studio(7701573, 800).save("136A.jpg", quality=92)
    cover(src("H1")).save("136B.jpg", quality=92)
    print("136A.jpg, 136B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images", "clips"]:
        globals()[a]()
