"""Schematic animations for Titik Heran #92 (run in the episode work dir).
sketsa: old paper; an eye in profile, the bone of the eye socket and the bodkin's thin curve between them are drawn
  stroke by stroke like a pen, then the letters a-f along the curve and the small circles r, s, t pop in (redrawn and
  simplified after the sketch in Newton's notebook "Of Colours", MS Add. 3975; line art only, no realistic needle, no red).
lingkaran: photo 3348431 (an eye with rainbow light) pushed in on the pupil; on "ditekan" the frame dims as if pressed,
  on "muncul" white, dark and then coloured rings pulse out of the pupil.
bayangan: a bright sun disc on near-black turns into a soft reddish afterimage, then a blue one, drifting and fading
  (Newton's item 63: white things looked red, in a dark room the phantasm was blue).
arsip: the finished sketch on the same paper with a slow push-in; on "Cambridge" a catalogue card pops in:
  "CAMBRIDGE UNIVERSITY LIBRARY / MS Add. 3975 · Of Colours".
Event times are seconds from the start of each clip, read off `render.py 92 plan`. Text stays out of the watermark band
(y 935-985), the title zone (y < ~640) and the captions (y >= 1210).
cover: img/cover92.jpg from H4 (the scholar holding up a prism), title "NEWTON / JARUM DI MATANYA?!", tag "ilustrasi".
usage: python3 skema92.py [sketsa|lingkaran|bayangan|arsip|cover] [--sheet out.jpg t1,t2,...]
"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, ramp, pop, encode, text_sprite, put, BOLD
from skema35 import sheet
from skema37 import to_img, noise

WHITE = (255, 255, 255)
INK = (58, 36, 18)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)

# ---------- paper ----------


def paper():
    """warm old paper, darker at the top (titles) and the bottom (captions), a little foxing"""
    tex = noise((H, W), [(60, 0.5), (14, 0.35), (4, 0.15)], 92)[..., None]
    base = np.array((226, 208, 172), np.float32)
    a = base * (0.9 + 0.16 * tex)
    spots = noise((H, W), [(30, 1.0)], 7)
    a -= np.clip(spots - 0.72, 0, 1)[..., None] * 160 * np.array((0.25, 0.4, 0.6), np.float32)
    r = np.sqrt(((XX - W / 2) / (W * 0.62)) ** 2 + ((YY - 880) / (H * 0.55)) ** 2)
    a *= np.clip(1.08 - 0.45 * r ** 2, 0.45, 1)[..., None]
    shade = np.clip(np.maximum((660 - YY) / 520, (YY - 1180) / 420), 0, 1)[..., None] * 0.62
    a *= 1 - shade
    return to_img(a).convert("RGBA")


# ---------- the eye sketch (1x coordinates) ----------
CX, CY, R = 590, 830, 165          # eyeball
K = 0.8                            # whole sketch scaled round (CX, CY) so it sits between the title and the label


def arc(cx, cy, r, a0, a1, n=80, rx=None):
    rx = rx or r
    return [(cx + rx * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]


def strokes():
    """(points, width) in drawing order"""
    eye = arc(CX, CY, R, 0, 360, 140)
    cornea = arc(CX - R + 8, CY, 70, 125, 235, 40, rx=46)              # the bulge at the front (left)
    lens = arc(CX - R + 30, CY, 34, 0, 360, 50, rx=14)
    bone = arc(CX + 10, CY, R + 70, -128, 128, 120)                     # socket bone, open at the front
    brow = [(CX - R - 40, CY - R - 40), (CX - R + 40, CY - R - 95), (CX + 30, CY - R - 112)]
    bodkin = [(CX - 75, CY - R - 120), (CX - 40, CY - R - 62)] + arc(CX + 6, CY, R + 30, -112, 38, 70)
    raw = [(eye, 5), (cornea, 4), (lens, 3), (bone, 4), (brow, 3), (bodkin, 4)]
    return [([tf(p) for p in pts], w) for pts, w in raw]


def tf(p):
    return CX + K * (p[0] - CX), CY + K * (p[1] - CY)


LETTERS = [("a", -0.0), ("b", 0.28), ("c", 0.46), ("d", 0.62), ("e", 0.78), ("f", 0.95)]


def bodkin_point(u):
    pts = strokes()[5][0]
    k = min(int(u * (len(pts) - 1)), len(pts) - 1)
    return pts[k]


def draw_upto(d, pts, frac, width):
    if frac <= 0:
        return
    n = max(2, int(round(frac * (len(pts) - 1))) + 1)
    sub = [(x * S, y * S) for x, y in pts[:n]]
    d.line(sub, fill=INK + (235,), width=width * S, joint="curve")
    r = width * S / 2
    for x, y in (sub[0], sub[-1]):
        d.ellipse([x - r, y - r, x + r, y + r], fill=INK + (235,))


FONT_HAND = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"


def letter_sprite(ch, size=34):
    f = ImageFont.truetype(FONT_HAND, size * S)
    x0, y0, x1, y1 = f.getbbox(ch)
    sp = Image.new("RGBA", (x1 - x0 + 8 * S, y1 - y0 + 8 * S))
    ImageDraw.Draw(sp).text((4 * S - x0, 4 * S - y0), ch, font=f, fill=INK + (240,))
    return sp


def sketch_layer(t, t_eye=(0.05, 0.45), t_cor=(0.3, 0.5), t_lens=(0.38, 0.55), t_bone=(0.4, 0.75), t_brow=(0.55, 0.7),
                 t_bod=(0.62, 1.1), t_let=0.85, t_rst=1.25):
    lay = Image.new("RGBA", (W * S, H * S))
    d = ImageDraw.Draw(lay)
    for (pts, w), (a, b) in zip(strokes(), [t_eye, t_cor, t_lens, t_bone, t_brow, t_bod]):
        draw_upto(d, pts, min(max((t - a) / (b - a), 0), 1), w)
    for k, (ch, u) in enumerate(LETTERS):
        p = pop(t, t_let + 0.07 * k, 0.22)
        if p > 0:
            x, y = bodkin_point(u)
            off = 30 if u < 0.15 else 26
            ang = math.atan2(y - CY, x - CX)
            put(lay, letter_sprite(ch), x + off * math.cos(ang), y + off * math.sin(ang), min(p, 1), p)
    # small circles r, s, t where the pressure shows (front-lower part of the eye)
    for k, (ch, rr) in enumerate([("r", 18), ("s", 30), ("t", 42)]):
        p = ramp(t, t_rst + 0.08 * k, t_rst + 0.08 * k + 0.2)
        if p > 0:
            cx, cy = tf((CX - 40, CY + 70))
            rr = rr * K
            draw_upto(d, arc(cx, cy, rr, -90, 270, 50), p, 2)
            if p > 0.6:
                put(lay, letter_sprite(ch, 24), cx - rr - 12, cy - 6, 1.0)
    return lay


def note_sprite(text, size=26, col=(245, 235, 215)):
    return text_sprite([(text, size, col, False)])


def finish(bg, lay):
    im = bg.copy()
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    return im.convert("RGB")


def skema_sketsa(times=None):
    """2,03 s in the plan (lalu 0.04, santai 0.47, menggambarnya 1.12): clip 2,4 s"""
    bg = paper()
    note = note_sprite("skema, digambar ulang dari catatan Newton, ±1666", 28, (66, 42, 20))
    frames = []
    for i in range(72):
        t = i / FPS
        im = bg.copy()
        lay = sketch_layer(t)
        put(lay, note, W / 2, 1052, ramp(t, 0.2, 0.5))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


def skema_arsip(times=None):
    """1,93 s in the plan (masih 0.04, disimpan 0.24, Cambridge 0.67, sampai 1.10): clip 2,3 s"""
    bg = paper()
    lay = sketch_layer(9.0)
    still = finish(bg, lay)
    card = Image.new("RGBA", (760 * S, 130 * S))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=22 * S, fill=(16, 12, 8, 225),
                        outline=(255, 225, 0, 200), width=3 * S)
    t1 = text_sprite([("CAMBRIDGE UNIVERSITY LIBRARY", 34, YELLOW, True), ("MS Add. 3975 · \"Of Colours\"", 28, WHITE, False)])
    card.alpha_composite(t1, ((card.width - t1.width) // 2, (card.height - t1.height) // 2))
    frames = []
    n = 69
    for i in range(n):
        t = i / FPS
        z = 1 + 0.05 * i / (n - 1)
        im = still.resize((round(W * z), round(H * z)), Image.LANCZOS)
        x0, y0 = (im.width - W) // 2, round((im.height - H) * 0.42)
        im = im.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        p = pop(t, 0.6, 0.3)
        put(lay, card, W / 2, 1080, min(p, 1), p)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- lingkaran ----------
PUP = (370, 385)                    # pupil in the 1280x810 Pixabay image


def skema_lingkaran(times=None):
    """3,43 s in the plan (Saat 0.03, ditekan 0.67, muncul 1.67, lingkaran 2.12, warna-warni 2.52): clip 3,8 s"""
    src = Image.open("img/3348431.jpg").convert("RGB")
    k0 = 2.6
    n = 114
    cols = [(255, 255, 255), (20, 20, 30), (235, 60, 50), (255, 150, 30), (255, 230, 40), (60, 200, 90),
            (50, 120, 255), (150, 70, 230)]
    frames = []
    for i in range(n):
        t = i / FPS
        k = k0 * (1 + 0.08 * i / (n - 1))
        big = src.resize((round(src.width * k), round(src.height * k)), Image.BICUBIC)
        px, py = PUP[0] * k, PUP[1] * k
        x0, y0 = round(px - 540), round(py - 820)
        im = big.crop((x0, y0, x0 + W, y0 + H))
        a = np.asarray(im, np.float32)
        # "ditekan": a short dim and squeeze of light towards the pupil
        press = ramp(t, 0.62, 0.8) * (1 - ramp(t, 1.3, 1.7))
        r = np.sqrt((XX - 540) ** 2 + (YY - 820) ** 2)
        a *= (1 - 0.35 * press * np.clip(r / 700, 0, 1))[..., None]
        im = to_img(a).convert("RGBA")
        lay = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(lay)
        for j, c in enumerate(cols):
            t0 = 1.62 + 0.13 * j
            u = (t - t0) / 1.6
            if 0 < u < 1:
                rad = 40 + 520 * (1 - (1 - u) ** 2)
                alpha = int(235 * (1 - u) ** 1.2)
                wdt = 16 if j > 1 else 12
                d.ellipse([540 - rad, 820 - rad, 540 + rad, 820 + rad], outline=c + (alpha,), width=wdt)
        lay = lay.filter(ImageFilter.GaussianBlur(1.4))
        im.alpha_composite(lay)
        frames.append(im.convert("RGB"))
    return frames


# ---------- bayangan ----------


def blob(cx, cy, r, col, a):
    g = np.exp(-(((XX - cx) ** 2 + (YY - cy) ** 2) / (2 * r * r)))
    return g[..., None] * np.array(col, np.float32) * a


def skema_bayangan(times=None):
    """1,50 s in the plan (tertinggal 0.03, di 0.66, matanya 0.77): clip 1,9 s"""
    base = np.zeros((H, W, 3), np.float32) + np.array((10, 8, 7), np.float32)
    note = note_sprite("catatan Newton no. 63: bayangannya kemerahan, lalu biru di kamar gelap", 24)
    frames = []
    for i in range(57):
        t = i / FPS
        a = base.copy()
        sun = 1 - ramp(t, 0.05, 0.35)
        a += blob(540, 800, 95, (255, 250, 225), 1.6 * sun) + blob(540, 800, 260, (255, 200, 120), 0.5 * sun)
        red = ramp(t, 0.15, 0.4) * (1 - ramp(t, 0.75, 1.05))
        blue = ramp(t, 0.8, 1.1) * (1 - 0.35 * ramp(t, 1.5, 1.9))
        dx, dy = 40 * t, -25 * t
        a += blob(540 + dx, 800 + dy, 120, (230, 70, 80), 0.9 * red) + blob(540 + dx, 800 + dy, 210, (150, 40, 60), 0.35 * red)
        a += blob(540 + dx, 800 + dy, 120, (70, 120, 255), 0.95 * blue) + blob(540 + dx, 800 + dy, 220, (40, 60, 160), 0.4 * blue)
        im = to_img(a).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        put(lay, note, W / 2, 1045, ramp(t, 0.25, 0.5))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------


def cover():
    im = Image.open("img/H4.jpg").convert("RGB")
    im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    y0 = (im.height - H) // 2
    im = im.crop((0, y0, W, y0 + H)).convert("RGBA")
    a = np.asarray(im, np.float32)
    a[..., :3] *= np.clip(0.38 + 0.62 * (YY / 820), 0, 1)[..., None]      # darker top for the title
    im = to_img(a).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    t = text_sprite([("ISAAC NEWTON", 64, WHITE, True), ("JARUM DI", 120, YELLOW, True),
                     ("MATANYA?!", 120, YELLOW, True)], gap=2)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))                          # dark halo so the title reads over the hair
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(255, int(v * 0.85))))
    put(lay, halo, W / 2, 400)
    put(lay, t, W / 2, 400)
    tag = text_sprite([("ilustrasi", 26, WHITE, False)])
    put(lay, tag, W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover92.jpg", quality=92)
    print("img/cover92.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    todo = args or ["sketsa", "lingkaran", "bayangan", "arsip"]
    for name in todo:
        if name == "cover":
            cover()
            continue
        frames = {"sketsa": skema_sketsa, "lingkaran": skema_lingkaran, "bayangan": skema_bayangan,
                  "arsip": skema_arsip}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
