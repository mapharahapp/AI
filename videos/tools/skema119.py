"""Schematic animations for Titik Heran #119 (Columbus named the chilli a pepper; its Javanese name came from cabya),
run in the episode work dir.
skema_beda: two photo cards side by side, CABAI (Capsicum, Pixabay 2779828) and MERICA (Piper nigrum, black peppercorns
  from Pixabay video 21198); a red "not equal" badge pops between them on "Salah", a yellow CHILI PEPPER stamp slams
  onto the chilli card on "chili" and the pepper card lights up on "pepper" (the English name stuck to the chilli).
skema_marga: CABE JAWA (Piper retrofractum, cut from this batch's Higgsfield H4) and MERICA (Piper nigrum) side by side;
  a yellow bracket joins them and a pill MARGA: PIPER pops on it on "merica" (both are Piper, the chilli is not).
Cards sit between the title (y < 620) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 119 plan`
(beda: Salah 0.03, Tapi 0.93, nempel 1.69, chili 2.42, pepper 2.71, the shot runs 3,37 s;
marga: sepupunya 0.03, merica 0.77, the shot runs 1,43 s).
usage: python3 skema119.py [beda] [marga] [--sheet out.jpg t1,t2,...]
"""
import os
import sys

from PIL import Image, ImageDraw, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put
from skema35 import sheet
from skema108 import backdrop

RED = (215, 38, 48)
DARK = (18, 22, 34)


def card(path, box, side):
    """a photo cut to a square card with rounded corners and a thin white rim, at 2x"""
    im = Image.open(path).convert("RGB").crop(box).resize((side * S, side * S), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=0.5)
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=26 * S, fill=255)
    sp = Image.new("RGBA", (im.width + 12 * S, im.height + 12 * S), (0, 0, 0, 0))
    ImageDraw.Draw(sp).rounded_rectangle([0, 0, sp.width - 1, sp.height - 1], radius=32 * S, fill=WHITE + (255,))
    sp.paste(im, (6 * S, 6 * S), mask)
    return sp


def label(name, latin):
    return text_sprite([(name, 46, WHITE, True), (latin, 32, WHITE, False)], gap=6)


def glow_ring(d, cx, cy, half, a):
    """a yellow rim around a card"""
    for k, al in ((10, 0.35), (6, 1.0)):
        d.rounded_rectangle([(cx - half - k) * S, (cy - half - k) * S, (cx + half + k) * S, (cy + half + k) * S],
                            radius=(34 + k) * S, outline=YELLOW + (round(255 * a * al),), width=5 * S)


def not_equal(d, cx, cy, r):
    d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=RED + (255,),
              outline=WHITE + (255,), width=max(1, round(5 * S * r / 52)))
    bw, bh, gap = 0.95 * r, 0.13 * r, 0.22 * r
    for yy in (cy - gap, cy + gap):
        d.rounded_rectangle([(cx - bw / 1.6) * S, (yy - bh) * S, (cx + bw / 1.6) * S, (yy + bh) * S],
                            radius=bh * S, fill=WHITE + (255,))
    d.line([((cx + 0.32 * r) * S, (cy - 0.62 * r) * S), ((cx - 0.32 * r) * S, (cy + 0.62 * r) * S)],
           fill=WHITE + (255,), width=round(0.2 * r * S))


def stamp_sprite(text, size, pad=24):
    """a yellow stamp on a dark plate, at 2x"""
    t = text_sprite([(text, size, YELLOW, True)])
    w, h = t.width + 2 * pad * S, t.height + pad * S
    sp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(sp).rounded_rectangle([5 * S, 5 * S, w - 5 * S, h - 5 * S], radius=16 * S,
                                         fill=DARK + (225,), outline=YELLOW + (255,), width=6 * S)
    sp.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
    return sp.rotate(8, resample=Image.BICUBIC, expand=True)


def skema_beda(times=None):
    """3,37 s in the plan: clip 4,0 s"""
    bg = backdrop()
    side, cy = 380, 890
    xa, xb = 285, 795
    chili = card("img/2779828.jpg", (410, 110, 1150, 850), side)
    pepper = card("img/21198f.jpg", (560, 140, 1400, 980), side)
    lab_a, lab_b = label("CABAI", "Capsicum"), label("MERICA", "Piper nigrum")
    stamp = stamp_sprite("CHILI PEPPER", 46)
    T_NE, T_CHILI, T_PEPPER = 0.03, 2.42, 2.71
    frames = []
    for i in range(round(4.0 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        for x, sp, lab, t0 in ((xa, chili, lab_a, 0.0), (xb, pepper, lab_b, 0.08)):
            p = pop(t, t0, 0.3)
            put(lay, sp, x, cy + 40 * (1 - ramp(t, t0, t0 + 0.3)), min(1.0, p * 1.5), 0.9 + 0.1 * min(p, 1.0))
            put(lay, lab, x, cy + side / 2 + 62, ramp(t, t0 + 0.1, t0 + 0.35))
        if t >= T_PEPPER:
            glow_ring(d, xb, cy, side / 2 + 6, ramp(t, T_PEPPER, T_PEPPER + 0.15))
        if t >= T_NE:
            p = pop(t, T_NE, 0.3)
            not_equal(d, W / 2, cy, 52 * max(p, 0.05))
        if t >= T_CHILI:
            u = ramp(t, T_CHILI, T_CHILI + 0.14)
            sc = 1.6 - 0.6 * u + 0.05 * (pop(t, T_CHILI + 0.14, 0.25) - ramp(t, T_CHILI + 0.14, T_CHILI + 0.39))
            put(lay, stamp, xa - 5, cy + 95, min(1.0, 0.3 + u), sc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


def skema_marga(times=None):
    """1,43 s in the plan: clip 2,2 s"""
    bg = backdrop()
    side, cy = 340, 925
    xa, xb = 300, 780
    jawa = card("hf/H4.png", (150, 860, 910, 1620), side)
    pepper = card("img/21198f.jpg", (560, 140, 1400, 980), side)
    lab_a, lab_b = label("CABE JAWA", "Piper retrofractum"), label("MERICA", "Piper nigrum")
    pill = text_sprite([("MARGA: PIPER", 52, YELLOW, True)])
    YB, YT = cy - side / 2 - 14, cy - side / 2 - 76
    T_LINE0, T_LINE1, T_PILL = 0.15, 0.6, 0.77
    frames = []
    for i in range(round(2.2 * FPS)):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        for x, sp, lab, t0 in ((xa, jawa, lab_a, 0.0), (xb, pepper, lab_b, 0.06)):
            p = pop(t, t0, 0.3)
            put(lay, sp, x, cy + 40 * (1 - ramp(t, t0, t0 + 0.3)), min(1.0, p * 1.5), 0.9 + 0.1 * min(p, 1.0))
            put(lay, lab, x, cy + side / 2 + 60, ramp(t, t0 + 0.1, t0 + 0.3))
        # the bracket: up from both cards, then in towards the middle
        u = ramp(t, T_LINE0, T_LINE1)
        if u > 0:
            lw = 7 * S
            up = min(1.0, u / 0.3)
            for x in (xa, xb):
                d.line([(x * S, YB * S), (x * S, (YB - (YB - YT) * up) * S)], fill=YELLOW + (255,), width=lw)
            if u > 0.3:
                v = (u - 0.3) / 0.7
                half = (xb - xa) / 2
                d.line([(xa * S, YT * S), ((xa + half * v) * S, YT * S)], fill=YELLOW + (255,), width=lw)
                d.line([(xb * S, YT * S), ((xb - half * v) * S, YT * S)], fill=YELLOW + (255,), width=lw)
        if t >= T_PILL:
            p = pop(t, T_PILL, 0.3)
            pw, ph = 400, 84
            cx, cyy = W / 2, YT
            d.rounded_rectangle([(cx - pw / 2 * p) * S, (cyy - ph / 2 * p) * S, (cx + pw / 2 * p) * S,
                                 (cyy + ph / 2 * p) * S], radius=38 * S, fill=DARK + (235,),
                                outline=YELLOW + (255,), width=6 * S)
            put(lay, pill, cx, cyy, min(1.0, p * 1.4), max(p, 0.01))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    for name in args or ["beda", "marga"]:
        frames = {"beda": skema_beda, "marga": skema_marga}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
