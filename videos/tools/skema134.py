"""Schematic animations for Titik Heran #134 (Koshik, the Asian elephant of Everland in Yongin, South Korea, who imitates
five Korean words; Stoeger et al., Current Biology 22(22), 2012), run in the episode work dir.
skema_kartu: a white flashcard "5 KATA KOREA VERSI KOSHIK" over the darkened H1; five rows come in (Hangul in WenQuanYi
  Zen Hei, reading, meaning), the first gets a marker stroke and "56% menulis tepat" on the word "annyeong" (56% of the
  answers written down for that word were right); "SIMPAN" on the corner, the source line at the bottom.
skema_everland: the park (Pixabay 3845590, framed by prep134.py), then a map card of the Korean peninsula (Natural Earth
  in GEO, default /home/user/work/geo): the account's red dot falls on Yongin, South Korea lights up.
skema_tahun: one Asian elephant alone in its yard (Pixabay 128477, darkened a little); below it a plate with a line
  1995 -> 2002 whose seven years fill one by one, each with a single elephant.
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 134 plan`
(kartu: yang 0.03, paling 0.20, jelas 0.42, annyeong 1.07, the shot runs 1,73 s;
everland: Namanya 0.03, Koshik 0.45, di 0.99, Everland 1.14, Korea 1.70, Selatan 2.00, the shot runs 2,67 s;
tahun: Tujuh 0.04, tahun 0.50, tanpa 1.02, gajah 1.29, lain 1.58, the shot runs 2,10 s).
usage: python3 skema134.py [kartu] [everland] [tahun] [--sheet out.jpg t1,t2,...]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import FPS, S, YELLOW, WHITE, BOLD, MED, ramp, pop, layer, down, encode, text_sprite, put
from skema35 import sheet
from skema94 import push
from skema124 import map_card, dot_sprite, drop, vstream, RED

HANGUL = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
YONGIN = (127.20, 37.29)
KOR = dict(w=500, h=470, lon_c=127.6, lat_c=37.9, k=50.0, box=(120, 30, 135, 45))
INK = (28, 28, 34)


def dark(im, k):
    return Image.fromarray((np.asarray(im, np.float32) * k).astype(np.uint8))


# ---------- kartu ----------
CW, CH = 860, 560
ROWS = [("안녕", "annyeong", "halo"), ("앉아", "anja", "duduk"), ("아니야", "aniya", "tidak"),
        ("누워", "nuwo", "berbaring"), ("좋아", "joa", "bagus")]
ROW0, DY = 142, 72           # centre of the first row and the row pitch, from the card's top


def card_sprite():
    """the empty flashcard with its heading, the corner tab and the source line"""
    sp = Image.new("RGBA", (CW * S, CH * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([0, 0, CW * S - 1, CH * S - 1], radius=30 * S, fill=(252, 251, 247, 255))
    d.text((44 * S, 58 * S), "5 KATA KOREA VERSI KOSHIK", font=ImageFont.truetype(BOLD, 34 * S), fill=RED + (255,),
           anchor="lm")
    d.rounded_rectangle([(CW - 188) * S, 32 * S, (CW - 32) * S, 84 * S], radius=26 * S, fill=INK + (255,))
    d.text(((CW - 110) * S, 58 * S), "SIMPAN", font=ImageFont.truetype(BOLD, 28 * S), fill=WHITE + (255,), anchor="mm")
    d.line([(44 * S, 100 * S), ((CW - 44) * S, 100 * S)], fill=(210, 208, 200, 255), width=3 * S)
    d.text((CW / 2 * S, (CH - 32) * S), "16 penutur asli · 47 rekaman · Current Biology, 2012",
           font=ImageFont.truetype(MED, 25 * S), fill=(95, 95, 102, 255), anchor="mm")
    return sp


def row_sprite(han, lat, ind):
    sp = Image.new("RGBA", (CW * S, DY * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    y = DY / 2 * S
    d.text((50 * S, y), han, font=ImageFont.truetype(HANGUL, 52 * S), fill=INK + (255,), anchor="lm",
           stroke_width=S, stroke_fill=INK + (255,))
    d.text((250 * S, y), lat, font=ImageFont.truetype(BOLD, 40 * S), fill=INK + (255,), anchor="lm")
    d.text((490 * S, y), "= " + ind, font=ImageFont.truetype(MED, 38 * S), fill=(70, 70, 78, 255), anchor="lm")
    return sp


def skema_kartu():
    """1,73 s in the plan: clip 2,1 s"""
    n = round(2.1 * FPS)
    bg = dark(Image.open("img/H1.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(12)), 0.38)
    base, rows = card_sprite(), [row_sprite(*r) for r in ROWS]
    f = ImageFont.truetype(BOLD, 24 * S)
    tag = Image.new("RGBA", (206 * S, 50 * S), (0, 0, 0, 0))
    ImageDraw.Draw(tag).rounded_rectangle([0, 0, 206 * S - 1, 50 * S - 1], radius=25 * S, fill=RED + (255,))
    ImageDraw.Draw(tag).text((103 * S, 25 * S), "56% tepat", font=f, fill=WHITE + (255,), anchor="mm")
    X0, Y0, T_MARK = 110, 636, 1.07
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.03 * t / 2.1).convert("RGBA")
        lay = layer()
        pc = pop(t, 0.0, 0.22) if t > 0 else 0.35
        put(lay, base, 540, Y0 + CH / 2, min(pc * 2, 1), 0.85 + 0.15 * pc)
        u = ramp(t, T_MARK - 0.05, T_MARK + 0.2)
        if u > 0:                                   # the marker stroke under the first word
            y = Y0 + ROW0
            ImageDraw.Draw(lay).rounded_rectangle([(X0 + 36) * S, (y - 32) * S, (X0 + 36 + 590 * u) * S, (y + 32) * S],
                                                  radius=10 * S, fill=YELLOW + (255,))
        for k, sp in enumerate(rows):
            put(lay, sp, 540, Y0 + ROW0 + k * DY + 14 * (1 - ramp(t, 0.12 + 0.09 * k, 0.32 + 0.09 * k)),
                ramp(t, 0.12 + 0.09 * k, 0.28 + 0.09 * k))
        pt = pop(t, T_MARK + 0.12, 0.22)
        put(lay, tag, X0 + CW - 118, Y0 + ROW0, min(pt * 2, 1), pt)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- everland ----------
def skema_everland():
    """2,67 s in the plan: clip 3,0 s"""
    n = round(3.0 * FPS)
    photo = Image.open("img/3845590v.jpg").convert("RGB")
    args = (KOR["w"], KOR["h"], KOR["lon_c"], KOR["lat_c"], KOR["k"], KOR["box"])
    card0, (ox, oy) = map_card(*args, pin=YONGIN)
    card1, _ = map_card(*args, hi={"South Korea"}, pin=YONGIN)
    CX, CY = 540, 940
    label = text_sprite([("EVERLAND", 34, WHITE, True), ("Yongin", 26, WHITE, False)])
    seoul = text_sprite([("Seoul", 24, WHITE, False)])
    k = KOR["k"]
    sx, sy = (126.98 - KOR["lon_c"]) * k * np.cos(np.radians(KOR["lat_c"])), -(37.57 - KOR["lat_c"]) * k
    dot, small = dot_sprite(15), dot_sprite(6, WHITE)
    T_CARD, T_DROP, T_LAND, T_KR = 0.92, 1.14, 1.45, 1.70
    frames = []
    for i in range(n):
        t = i / FPS
        dk = 1.0 - 0.5 * ramp(t, T_CARD - 0.1, T_CARD + 0.25)
        im = dark(push(photo, 1.0 + 0.07 * t / 3.0), dk).convert("RGBA")
        lay = layer()
        pc = pop(t, T_CARD, 0.26)
        a = min(pc * 1.5, 1)
        put(lay, card0, CX, CY, a, 0.6 + 0.4 * pc)
        put(lay, card1, CX, CY, a * ramp(t, T_KR - 0.05, T_KR + 0.2), 0.6 + 0.4 * pc)
        put(lay, small, CX + sx, CY + sy, ramp(t, T_CARD + 0.15, T_CARD + 0.3))
        put(lay, seoul, CX + sx - 52, CY + sy - 12, ramp(t, T_CARD + 0.15, T_CARD + 0.3))
        if t >= T_DROP:
            drop(lay, t, T_DROP, T_LAND, CX + ox, CY + oy, dot, ripples=(T_LAND + 0.5,))
        put(lay, label, CX + ox + 126, CY + oy + 6, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- tahun ----------
def elephant_sprite(w, col):
    """a small side-view silhouette of an Asian elephant facing left, w px wide, at 2x"""
    k = w * S / 100
    sp = Image.new("RGBA", (round(100 * k), round(76 * k)), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    c = col + (255,)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    d.ellipse([30 * k, 8 * k, 96 * k, 56 * k], fill=c)                      # body, high back
    d.ellipse([10 * k, 6 * k, 44 * k, 42 * k], fill=c)                      # head
    d.line(P([(17, 28), (11, 42), (10, 56), (14, 68), (20, 70)]), fill=c, width=round(8 * k), joint="curve")   # trunk
    for x in (36, 49, 71, 84):
        d.rounded_rectangle([x * k, 42 * k, (x + 10) * k, 74 * k], radius=2 * k, fill=c)
    d.line(P([(95, 28), (98, 44)]), fill=c, width=round(2.5 * k))           # tail
    d.ellipse([33 * k, 14 * k, 48 * k, 38 * k], outline=(0, 0, 0, 90), width=round(1.6 * k))   # small ear
    return sp


def skema_tahun():
    """2,10 s in the plan: clip 2,45 s"""
    n = round(2.45 * FPS)
    vid = vstream("clips/128477.mp4", 1.6, n, 1493, 1214, 2158, k=0.82)
    on, off = elephant_sprite(76, YELLOW), elephant_sprite(76, (120, 126, 138))
    PX0, PX1, PY = 60, 1020, 1098                                         # the plate
    X0, STEP = 128, 137.0                                                 # first year's centre, year pitch
    plate = Image.new("RGBA", ((PX1 - PX0) * S, 196 * S), (0, 0, 0, 0))
    ImageDraw.Draw(plate).rounded_rectangle([0, 0, (PX1 - PX0) * S - 1, 196 * S - 1], radius=26 * S, fill=(8, 16, 34, 205))
    y0, y1 = text_sprite([("1995", 32, WHITE, True)]), text_sprite([("2002", 32, WHITE, True)])
    T0, T1 = 0.12, 1.35                                                   # the seven years fill up to "gajah"
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(vid[i], 1.0 + 0.04 * t / 2.45).convert("RGBA")
        lay = layer()
        put(lay, plate, 540, PY, ramp(t, 0.0, 0.12) if t else 0.4)
        d = ImageDraw.Draw(lay)
        lx0, lx1, ly = X0 - STEP / 2 + 6, X0 + 6.5 * STEP - 6, PY + 34
        d.line([(lx0 * S, ly * S), (lx1 * S, ly * S)], fill=(120, 126, 138, 255), width=6 * S)
        u = min(max((t - T0) / (T1 - T0), 0), 1)
        d.line([(lx0 * S, ly * S), ((lx0 + (lx1 - lx0) * u) * S, ly * S)], fill=YELLOW + (255,), width=8 * S)
        for k in range(8):
            x = lx0 + (lx1 - lx0) * k / 7
            d.line([(x * S, (ly - 9) * S), (x * S, (ly + 9) * S)], fill=WHITE + (255,), width=4 * S)
        for k in range(7):
            tk = T0 + (T1 - T0) * (k + 0.5) / 7
            x = lx0 + (lx1 - lx0) * (k + 0.5) / 7
            put(lay, off, x, PY - 24, 0.6 * (1 - ramp(t, tk, tk + 0.08)))
            p = pop(t, tk, 0.2)
            put(lay, on, x, PY - 24, min(p * 2, 1), p)
        put(lay, y0, lx0 + 32, PY + 68)
        put(lay, y1, lx1 - 32, PY + 68)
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
    fns = {"kartu": skema_kartu, "everland": skema_everland, "tahun": skema_tahun}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out.replace(".jpg", f"-{name}.jpg"))
        encode(frames, f"clips/skema_{name}.mp4")
