"""Schematic animations for Titik Heran #97 (komodo gigit suami Sharon Stone), run in the episode work dir.
skema_kaki: over a blurred, darkened H3 a white line drawing of a right foot seen from above (no wound, no blood):
  the tendons fade in as thin lines from the ankle to the toes; on "remuk..." the big toe flashes orange with crack
  marks, then its tendon snaps (orange, with a gap) and chips pop: "tendon putus" (left) and "harus dioperasi" (right),
  early enough (1,0 and 1,2 s) to be read in a 1,77 s shot.
skema_kaus: H4 (the wife's hands tying the sock, faces already cut off by prep97.py) pushes in on the knot; a yellow
  ring pulses round it; a line-drawn sock flips over to its inside ("dibalik"), then "= TORNIKET" and "(kata Sharon
  Stone)" pop in.
cover: img/cover97.jpg from H5_orig (the Komodo's tongue at the white sneakers), title over the darkened top, "ilustrasi".
usage: python3 skema97.py [kaki|kaus|cover] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, BOLD, MED, ramp, pop, encode, text_sprite, put
from skema35 import sheet
from skema37 import to_img
from skema94 import push, dim

WHITE = (255, 255, 255)
ORANGE = (255, 150, 30)


def chip(text, size=36, fill=(0, 0, 0, 190), col=WHITE, bold=False):
    f = ImageFont.truetype(BOLD if bold else MED, size * S)
    b = f.getbbox(text)
    w, h = b[2] - b[0] + 40 * S, b[3] - b[1] + 28 * S
    sp = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=fill)
    d.text((20 * S - b[0], 14 * S - b[1]), text, font=f, fill=col + (255,))
    return sp


def bg_from(path, k=0.34):
    im = Image.open(path).convert("RGB").filter(ImageFilter.GaussianBlur(22))
    return dim(im, k)


# ---------- the foot ----------
# toes of a right foot seen from above (big toe on the left), centre x, y, half-width, half-height (1x px)
TOES = [(452, 672, 52, 66), (540, 652, 36, 46), (604, 666, 32, 41), (659, 693, 29, 36), (706, 731, 26, 32)]
ANKLE = (548, 1110)


def foot_mask():
    m = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(m)
    e = lambda cx, cy, rx, ry: d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=255)
    e(560, 840, 175, 125)      # forefoot (ball)
    e(548, 1020, 122, 150)     # arch and heel
    d.polygon([(p[0] * S, p[1] * S) for p in [(400, 860), (720, 840), (668, 1000), (430, 1000)]], fill=255)
    for cx, cy, rx, ry in TOES:
        e(cx, cy, rx, ry)
    return m


def outline(m, width=9):
    edge = Image.fromarray(np.clip(np.asarray(m.filter(ImageFilter.MaxFilter(2 * width * S // 2 * 2 + 1)), np.int16)
                                   - np.asarray(m, np.int16), 0, 255).astype(np.uint8))
    sp = Image.new("RGBA", m.size, WHITE + (0,))
    sp.putalpha(edge)
    return sp


def skema_kaki(times=None):
    """1,77 s in the plan (Jempol 0.04, kakinya 0.52, remuk 0.92): clip 2,0 s"""
    bg = bg_from("img/H3.jpg", 0.3)
    m = foot_mask()
    line = outline(m)
    fill = Image.new("RGBA", m.size, (255, 255, 255, 0))
    fill.putalpha(m.point(lambda v: v * 34 // 255))
    big = Image.new("L", m.size, 0)
    cx, cy, rx, ry = TOES[0]
    ImageDraw.Draw(big).ellipse([(cx - rx + 4) * S, (cy - ry + 4) * S, (cx + rx - 4) * S, (cy + ry - 4) * S], fill=255)
    tendon_l = chip("tendon putus", 38)
    oper = chip("harus dioperasi", 38)
    frames = []
    n = 60
    for i in range(n):
        t = i / FPS
        im = push(bg, 1 + 0.04 * i / (n - 1)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        pf = pop(t, 0.0, 0.3)
        f1 = Image.new("RGBA", m.size)
        f1.alpha_composite(fill)
        f1.alpha_composite(line)
        d = ImageDraw.Draw(f1)
        # tendons from the ankle to each toe
        ta = ramp(t, 0.15, 0.45)
        snap = ramp(t, 1.05, 1.15)
        for k, (tx, ty, trx, try_) in enumerate(TOES):
            x0, y0 = ANKLE[0] + (k - 2) * 14, ANKLE[1] - 40
            x1, y1 = tx, ty + try_ + 14
            col = (230, 230, 230, round(150 * ta))
            if k == 0 and snap > 0:
                col = ORANGE + (round(255 * ta),)
                gm = 0.5
                g = 0.06 * snap   # the gap opens in the middle
                d.line([(x0 * S, y0 * S), ((x0 + (x1 - x0) * (gm - g)) * S, (y0 + (y1 - y0) * (gm - g)) * S)], fill=col, width=7 * S)
                d.line([((x0 + (x1 - x0) * (gm + g)) * S, (y0 + (y1 - y0) * (gm + g)) * S), (x1 * S, y1 * S)], fill=col, width=7 * S)
            else:
                d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=col, width=5 * S)
        # the big toe flashes on "remuk..."
        fl = ramp(t, 0.9, 1.0) * (0.65 + 0.35 * math.sin(max(t - 0.9, 0) * 16))
        if fl > 0:
            o = Image.new("RGBA", m.size, ORANGE + (0,))
            o.putalpha(big.point(lambda v: round(v * fl * 0.85)))
            f1.alpha_composite(o)
            dc = ImageDraw.Draw(f1)
            cx, cy = TOES[0][:2]
            for a0, l in [(-2.4, 46), (-0.5, 40), (1.9, 44)]:   # crack marks around the toe
                pts = [(cx + math.cos(a0) * 62, cy + math.sin(a0) * 76), (cx + math.cos(a0) * (62 + l * 0.5) + 8, cy + math.sin(a0) * (76 + l * 0.5)),
                       (cx + math.cos(a0) * (62 + l), cy + math.sin(a0) * (76 + l))]
                dc.line([(x * S, y * S) for x, y in pts], fill=YELLOW + (round(255 * ramp(t, 0.9, 1.0)),), width=6 * S)
        if pf < 1:
            f1 = f1.resize((max(1, round(f1.width * pf)), max(1, round(f1.height * pf))), Image.LANCZOS) if pf > 0.01 else None
            if f1 is not None:
                lay.alpha_composite(f1, (round(W * S / 2 - f1.width / 2 + (548 - 540) * S * pf), round(H * S / 2 - f1.height / 2 + (900 - 960) * S * pf)))
        else:
            lay.alpha_composite(f1)
        pt = pop(t, 1.0, 0.25)
        put(lay, tendon_l, 215, 1080, min(pt * 1.5, 1), pt)
        po = pop(t, 1.2, 0.25)
        put(lay, oper, 870, 1080, min(po * 1.5, 1), po)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- the sock ----------
def sock_sprite(inside=False, w=150, h=180):
    """a plain sock in side view; inside=True: the inside out look (rougher cream colour, seam lines)"""
    s = S
    sp = Image.new("RGBA", ((w + 20) * s, (h + 20) * s))
    d = ImageDraw.Draw(sp)
    o = 10
    body = [(o + 40, o), (o + 100, o), (o + 100, o + 105), (o + w - 4, o + 120), (o + w, o + 150), (o + w - 18, o + h),
            (o + 52, o + h), (o + 30, o + 168), (o + 40, o + 120)]
    fill = (238, 226, 200, 255) if inside else (250, 250, 250, 255)
    d.polygon([(x * s, y * s) for x, y in body], fill=fill, outline=(40, 40, 40, 255))
    d.line([(x * s, y * s) for x, y in body + body[:1]], fill=(30, 30, 30, 255), width=4 * s)
    d.rectangle([(o + 40) * s, o * s, (o + 100) * s, (o + 22) * s], fill=(200, 200, 200, 255) if not inside else (215, 200, 170, 255))
    if inside:   # stitched seams show on the inside
        for y in (o + 40, o + 70, o + 100):
            d.line([((o + 44) * s, y * s), ((o + 96) * s, y * s)], fill=(150, 130, 100, 255), width=3 * s)
        d.line([((o + 70) * s, (o + 150) * s), ((o + w - 10) * s, (o + 150) * s)], fill=(150, 130, 100, 255), width=3 * s)
    halo = Image.new("RGBA", sp.size, (0, 0, 0, 0))
    halo.putalpha(sp.getchannel("A").filter(ImageFilter.GaussianBlur(8 * s)).point(lambda v: v * 3 // 4))
    halo.alpha_composite(sp)
    return halo


def ring_sprite(rx=120, ry=105):
    sp = Image.new("RGBA", ((rx + 30) * 2 * S, (ry + 30) * 2 * S))
    d = ImageDraw.Draw(sp)
    c = (rx + 30) * S, (ry + 30) * S
    d.ellipse([c[0] - rx * S, c[1] - ry * S, c[0] + rx * S, c[1] + ry * S], outline=YELLOW + (255,), width=8 * S)
    g = Image.new("RGBA", sp.size, YELLOW + (0,))
    g.putalpha(sp.getchannel("A").filter(ImageFilter.GaussianBlur(10 * S)))
    g.alpha_composite(sp)
    return g


def skema_kaus(times=None):
    """1,93 s in the plan (pakai 0.04, kaus 0.38, kaki 0.62, suaminya 0.86): clip 2,0 s"""
    base = Image.open("img/H4.jpg").convert("RGB")
    ring = ring_sprite()
    s_out, s_in = sock_sprite(False), sock_sprite(True)
    balik = chip("dibalik", 34)
    tork = text_sprite([("= TORNIKET", 78, YELLOW, True)])
    kata = chip("kata Sharon Stone", 28)
    frames = []
    n = 60
    for i in range(n):
        t = i / FPS
        u = ramp(t, 0, 0.8)
        z = 1.06 + 0.36 * u
        im = push(base, z, -140 * u, -10 * u)
        im = dim(im, 1 - 0.25 * ramp(t, 0.3, 0.6)).convert("RGBA")
        lay = Image.new("RGBA", (W * S, H * S))
        pr = pop(t, 0.36, 0.25)
        put(lay, ring, 540, 800, min(pr * 1.5, 1), pr * (1 + 0.05 * math.sin(max(t - 0.6, 0) * 10)))
        ps = pop(t, 0.3, 0.25)
        fu = ramp(t, 0.5, 0.85)
        sx = abs(math.cos(math.pi * fu))
        sp = s_out if fu < 0.5 else s_in.transpose(Image.FLIP_LEFT_RIGHT)
        if ps > 0.01 and sx > 0.03:
            sp = sp.resize((max(1, round(sp.width * sx)), sp.height), Image.LANCZOS)
            put(lay, sp, 880, 790, min(ps * 1.5, 1), ps * 1.4)
        pb = pop(t, 0.8, 0.22)
        put(lay, balik, 880, 962, min(pb * 1.5, 1), pb)
        pt = pop(t, 0.88, 0.25)
        put(lay, tork, 540, 1085, min(pt * 1.5, 1), pt)
        pk = ramp(t, 1.15, 1.35)
        put(lay, kata, 540, 1160, pk)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------
def fit(text, size, col, maxw=960):
    f = ImageFont.truetype(BOLD, size * S)
    while (f.getbbox(text)[2] - f.getbbox(text)[0]) > maxw * S:
        size -= 2
        f = ImageFont.truetype(BOLD, size * S)
    return (text, size, col, True)


def cover():
    im = Image.open("img/H5_orig.png").convert("RGB").resize((W, H), Image.LANCZOS)
    a = np.asarray(im, np.float32)
    yy = np.mgrid[0:H, 0:W][0]
    a *= np.clip(0.42 + 0.58 * (yy - 380) / 420, 0.42, 1)[..., None]
    im = to_img(a).convert("RGBA")
    lay = Image.new("RGBA", (W * S, H * S))
    t = text_sprite([fit("DISURUH LEPAS SEPATU", 70, WHITE), fit("DI KANDANG KOMODO", 104, YELLOW),
                     fit("SUPAYA TIDAK DIKIRA TIKUS!", 66, WHITE)], gap=10)
    halo = Image.new("RGBA", t.size, (0, 0, 0, 0))
    halo.putalpha(t.getchannel("A").filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(14))
                  .point(lambda v: min(255, int(v * 0.85))))
    put(lay, halo, W / 2, 430)
    put(lay, t, W / 2, 430)
    tag = text_sprite([("ilustrasi", 26, WHITE, False)])
    put(lay, tag, W - 110, 70, 0.85)
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.convert("RGB").save("img/cover97.jpg", quality=92)
    print("img/cover97.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    todo = args or ["kaki", "kaus"]
    fns = {"kaki": skema_kaki, "kaus": skema_kaus}
    for name in todo:
        if name == "cover":
            cover()
            continue
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        else:
            encode(frames, f"clips/skema_{name}.mp4")
