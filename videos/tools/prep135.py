"""Prep for Titik Heran #135 (Nonja, a female Bornean orangutan born in 1976 at Schönbrunn Zoo in Vienna, got a camera
in a protective case in late 2009: each press released one raisin and sent the photo by Wi-Fi to a Facebook page
opened on 1 Dec 2009, over 75.000 fans; she does not know that she is taking pictures (National Geographic, 7 Dec 2009);
20 of 155 photos were printed on canvas with her thumbprint and auctioned on eBay in Jan 2010 for an orangutan rescue
station on Borneo (vol.at, 26 Jan 2010)), run in the episode work dir.
vo: the v4 take (vo135.mp3, 29,81 s); w135.json holds the script's words with the timings Scribe heard (64 words).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI; at most 1280 px): 3509788 (an orangutan under a sheet of brown paper, a zoo stock photo,
  not Nonja: pv3509788 from prep134.py, the frame the reel opens and ends on); 5612149 (raisins); 4473134 (an
  orangutan, finger at its lip); 7205048 (Schönbrunn palace, whose park holds the zoo).
- Higgsfield images generated for this batch via MCP on 22 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CS; H4 Seedream 4.5 1440x2560): H1 (she presses the button, a raisin falls) and H1t (cut to the chute,
  the raisin and her palm), with the second raisin inside the chute painted out so that one press gives one raisin; H2
  (she holds the camera, puzzled) moved up 100 px; H3 (canvases in a gallery) moved up 60 px, the AI's whole handprint
  painted out and our own thumbprint put in its place; H4 (hands framing a plate of fried rice) moved down 230 px. All
  are labelled "ilustrasi".
tiles: three blurred snapshots (ropes, fruit, fur) cut from H3 and the reference sheet for skema_kirim.
sampul: the backgrounds of the flyer-carousel covers (135A, 135B).
usage: python3 prep135.py [images] [tiles] [sampul]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px, dark
from prep134 import pv3509788


def thumbprint(h, col=(30, 26, 32), seed=4):
    """an ape's inked thumbprint, h px high: a whorl of ridges inside a ragged oval, as an RGBA sprite"""
    H = h * 2
    W = round(H * 0.72)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    u, v = (x / W - 0.5) * 2, (y / H - 0.5) * 2
    rng = np.random.default_rng(seed)
    noise = Image.fromarray(rng.integers(0, 255, (H // 10 + 1, W // 10 + 1), np.uint8)).resize((W, H), Image.BICUBIC)
    n = np.asarray(noise, np.float32) / 255 - 0.5
    r = np.sqrt((u * 0.9 + 0.10 * np.sin(3 * v)) ** 2 + ((v - 0.12) * 0.72) ** 2)
    ridges = np.sin(r * 58 + 2.2 * u * v + 1.6 * n) > -0.25
    oval = u ** 2 + v ** 2 + 0.22 * n < 0.93
    a = (ridges & oval & (n > -0.42)).astype(np.uint8) * 235
    sp = Image.new("RGBA", (W, H), col + (0,))
    sp.putalpha(Image.fromarray(a))
    return sp.resize((W // 2, H // 2), Image.LANCZOS)


def inpaint(im, box, mask):
    """fill the masked pixels of a box with a smooth blend of what surrounds them (soft, blurred areas only)"""
    a = np.asarray(im.crop(box), np.float32)
    w = 1 - mask.astype(np.float32)
    out = a.copy()
    todo = mask.copy()
    for s in (8, 16, 32, 64):
        den = np.asarray(Image.fromarray((w * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s)), np.float32) / 255
        ok = todo & (den > 0.08)
        for c in range(3):
            num = Image.fromarray((a[..., c] * w).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s))
            out[..., c][ok] = (np.asarray(num, np.float32) / np.maximum(den, 1e-3))[ok]
        todo &= ~ok
    im = im.copy()
    im.paste(Image.fromarray(out.clip(0, 255).astype(np.uint8)), box[:2])
    return im


def h1():
    """H1 without the second raisin that sits in the chute"""
    im = src("H1")
    d = Image.new("L", im.size, 0)
    pts = [(355, 412), (352, 372), (372, 340), (405, 322), (430, 300), (470, 302), (484, 322), (478, 346), (446, 384),
           (442, 418), (440, 438), (385, 440)]
    ImageDraw.Draw(d).polygon([(860 + x / 2, 1820 + y / 2) for x, y in pts], fill=255)
    fill = np.zeros((im.height, 1, 3), np.float32)
    y = np.arange(im.height)
    k = np.clip((y - 1970) / 60, 0, 1)[:, None]                     # dark inside the chute, lighter on its floor
    fill[:, 0, :] = np.array([22, 21, 23]) * (1 - k) + np.array([112, 108, 110]) * k
    g = Image.fromarray(fill.astype(np.uint8)).resize(im.size)
    im.paste(g, (0, 0), d.filter(ImageFilter.GaussianBlur(1.6)))
    return im


def h3():
    """H3 with our thumbprint instead of the handprint"""
    im = src("H3")
    box = (550, 1520, 724, 1900)
    lum = np.asarray(im.crop(box).convert("L"))
    m = Image.fromarray(((lum < 122) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(23))
    im = inpaint(im, box, np.asarray(m) > 0)
    tp = thumbprint(190).rotate(-14, expand=True, resample=Image.BICUBIC)
    im.paste(tp, (640 - tp.width // 2, 1680 - tp.height // 2), tp)
    return im


def images():
    pv3509788().save("img/3509788v.jpg", quality=95)
    framed(px(5612149), (0, 0, 720, 853), 480, dark=0.5).save("img/5612149v.jpg", quality=95)
    framed(px(4473134), (250, 0, 1130, 853), 480, dark=0.5).save("img/4473134v.jpg", quality=95)
    framed(px(7205048), (200, 60, 1080, 624), 600, dark=0.5).save("img/7205048v.jpg", quality=95)
    im = h1()
    cover(im).save("img/H1.jpg", quality=95)
    cover(im, box=(640, 1188, 1520, 2752)).save("img/H1t.jpg", quality=95)
    shift(cover(src("H2")), 100).save("img/H2.jpg", quality=95)
    shift(cover(h3()), 60).save("img/H3.jpg", quality=95)
    shift(cover(src("H4")), -230).save("img/H4.jpg", quality=95)
    print("img/3509788v, 5612149v, 4473134v, 7205048v, H1, H1t, H2, H3, H4")


def tiles():
    """badly framed, blurry snapshots, 600x600"""
    h, cs = src("H3"), src("CS")
    W = cs.width
    for k, (im, box, rot) in enumerate((
            (h, (180, 880, 560, 1260), 14),
            (h, (822, 1080, 1010, 1650), -10),
            (cs, (round(0.02 * W), round(0.60 * W), round(0.20 * W), round(0.78 * W)), 20))):
        t = im.crop(box).resize((820, 820), Image.LANCZOS).rotate(rot, resample=Image.BICUBIC)
        t = t.crop((150, 150, 670, 670)).resize((600, 600), Image.LANCZOS)
        t = t.filter(ImageFilter.GaussianBlur(7))
        t.save(f"img/tile{k + 1}.jpg", quality=95)
    print("img/tile1..3.jpg")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 135A = she presses the button of the
    camera box and a raisin falls (H1) moved down 330 px under a dark band for the headline; 135B = she holds the
    camera, puzzled (H2), the object scene the pay slip sits on."""
    dark(shift(cover(h1()), -330), [(0, 0.6), (780, 0.5), (1040, 0.0), (1920, 0.0)]).save("135A.jpg", quality=92)
    cover(src("H2")).save("135B.jpg", quality=92)
    print("135A.jpg, 135B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images", "tiles"]:
        globals()[a]()
