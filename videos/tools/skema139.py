"""Schematic animations for Titik Heran #139 (roosters wait for the top-ranking one to crow first; Shimmura, Ohashi &
Yoshimura, Scientific Reports, 2015), run in the episode work dir.
skema_diam: the black rooster the reel opens on (Pixabay 105226, beak shut, prep139.py clips) gets an empty thought cloud,
  three dots come and go. The first frame has no cloud, so the reel loops onto it.
skema_pindah: the Muse images H2 and H3 show the same yard: the sleeping boss is cut out of H2 (the difference between the
  two), lifted off his perch, H3's empty background behind him; a dashed outline and "KOSONG" stay.
skema_bagan: the save card "STRUKTUR ORGANISASI KANDANG": the four roosters of the character sheet CS as BOS, WAKIL, SENIOR,
  ANAK BARU; the turn to crow runs down the ranks. 97,6 % = mornings on which the top-ranking rooster was the first.
skema_peta: the red junglefowl photo (Pixabay 5494052, blurred) and a map card of western Indonesia (Natural Earth in GEO,
  default /home/user/work/geo): the account's red dot falls on Sumatra, then on Java; a small "+ Bali".
skema_grup: the coop's group chat of our own (no app's look or logo).
Everything sits between the title (y < 640) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 139 plan`
(diam: Ayam 0.07, nggak 0.73, berani 0.93, berkokok 1.23, the shot runs 2,30 s;
pindah: Bosnya 0.03, dipindahin 0.40, the shot runs 1,20 s;
bagan: urutannya 0.04, hampir 0.90, selalu 1.37, sesuai 1.69, pangkat 2.04, the shot runs 2,47 s;
peta: liar 0.05, di 0.33, Sumatra 0.49, dan 0.80, Jawa 0.96, the shot runs 1,67 s;
grup: Kirim 0.04, temanmu 0.42, yang 0.94, paling 1.13, takut 1.58, bos 2.08, the shot runs 2,53 s).
usage: python3 skema139.py [diam] [pindah] [bagan] [peta] [grup] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, BOLD, MED, ramp, pop, layer, down, encode, text_sprite, put
from skema35 import sheet
from skema94 import push
from skema120 import chip
from skema124 import map_card, dot_sprite, drop, vstream, RED
from skema136 import gradient
from skema138 import font, dark, shadowed, INK, PAPER, GREY
from prep139 import crown

GOLD = (255, 214, 60)
# the head portraits on the character sheet CS, in thousandths of its side
HEADS = [(10, 612, 290, 892), (285, 640, 515, 870), (522, 680, 752, 910), (757, 680, 987, 910)]


def head(k, size):
    cs = Image.open("hf/CS.png").convert("RGB")
    q = cs.width / 1000
    return cs.crop([round(v * q) for v in HEADS[k]]).resize((size * S, size * S), Image.LANCZOS)


# ---------- diam ----------
def skema_diam():
    """2,30 s in the plan: clip 2,7 s"""
    n = round(2.7 * FPS)
    vid = vstream("clips/105226v.mp4", 0, n, 0, W, H)
    CX, CY, cw, ch = 846, 694, 330, 196
    cl = Image.new("L", ((cw + 80) * S, (ch + 200) * S), 0)
    d = ImageDraw.Draw(cl)
    ox, oy = 40, 20
    for x, y, r in ((0.20, 0.52, 74), (0.42, 0.34, 78), (0.66, 0.36, 76), (0.82, 0.55, 70), (0.62, 0.66, 74), (0.38, 0.68, 74)):
        cx, cy = ox + x * cw, oy + y * ch
        d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=255)
    for x, y, r in ((58, ch + 46, 20), (26, ch + 92, 12)):
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
    cloud = Image.new("RGBA", cl.size, WHITE + (0,))
    cloud.putalpha(cl)
    cloud = shadowed(cloud, 6, 9, 0.5)
    dy = (ch + 200) / 2 - (20 + ch / 2)              # the cloud's middle against the sprite's middle
    frames = []
    for i in range(n):
        t = i / FPS
        im = vid[i].convert("RGBA")
        p = pop(t, 0.12, 0.28)
        if p > 0:
            lay = layer()
            put(lay, cloud, CX, CY + dy, min(p * 2, 1), 0.6 + 0.4 * p)
            d = ImageDraw.Draw(lay)
            for k in range(3):
                q = pop(t, 0.42 + 0.26 * k, 0.2)
                bob = 7 * math.sin((t - 0.42 - 0.26 * k) * 6) if t > 1.1 else 0
                r = 19 * min(q, 1.15)
                if q > 0:
                    x, y = CX - 78 + 74 * k, CY + bob
                    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=INK + (255,))
            im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- pindah ----------
VIEW = (0, 0, 1000, 1778)


def boss_parts():
    """H2 with the boss, the same yard without him (H3's background in his place) and the boss's mask, all in the view"""
    h2, h3 = (Image.open(f"hf/{k}.png").convert("RGB") for k in ("H2", "H3"))
    patch = Image.new("L", h2.size, 0)               # where H3 stands in: his perch and the sky, not the white rooster
    d = ImageDraw.Draw(patch)
    d.rectangle([0, 480, 455, 1215], fill=255)
    d.rectangle([0, 480, 640, 862], fill=255)
    empty = h2.copy()
    empty.paste(h3, (0, 0), patch.filter(ImageFilter.GaussianBlur(14)))
    diff = np.asarray(ImageChops.difference(h2, h3).filter(ImageFilter.GaussianBlur(2)), np.int16).max(2)
    m = (diff > 34).astype(np.uint8) * 255
    y, x = np.mgrid[0:h2.height, 0:h2.width]
    m[(x < 145) | (y < 555) | (y > 1046) | (x > 605) | ((x > 470) & (y > 872))
      | ((y > 925) & ((x < 262) | (x > 345)))] = 0         # below his belly only the legs, not the perch
    mk = Image.fromarray(m).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.MinFilter(13)).filter(ImageFilter.MedianFilter(7))
    fl = mk.copy()                                   # keep the one piece with his breast in it, holes filled
    ImageDraw.floodfill(fl, (0, 0), 90)
    fl = fl.point(lambda v: 0 if v == 90 else 255)
    ImageDraw.floodfill(fl, (330, 780), 200)
    fl = fl.point(lambda v: 255 if v == 200 else 0)
    cut = lambda im: im.crop(VIEW).resize((W, H), Image.LANCZOS)
    return cut(h2), cut(empty), cut(fl)


def skema_pindah():
    """1,20 s in the plan: clip 1,6 s"""
    n = round(1.6 * FPS)
    full, empty, mask = boss_parts()
    boss = full.convert("RGBA")
    boss.putalpha(mask.filter(ImageFilter.GaussianBlur(1)))
    solid = mask.point(lambda v: 255 if v > 127 else 0)
    ring = ImageChops.subtract(solid.filter(ImageFilter.MaxFilter(9)), solid)
    box = solid.getbbox()
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    y, x = np.mgrid[0:H, 0:W]
    a = (np.arctan2(y - cy, x - cx) / (2 * math.pi) * 34) % 1
    dash = np.asarray(ring) * (a < 0.62)
    outline = Image.new("RGBA", (W, H), WHITE + (0,))
    outline.putalpha(Image.fromarray(dash.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)))
    lab = chip([("KOSONG", 40, YELLOW, True)])
    T_UP = 0.36
    frames = []
    for i in range(n):
        t = i / FPS
        u = max(t - T_UP, 0) / 0.34
        im = (full if t < T_UP else empty).convert("RGBA")
        if t >= T_UP:
            o = outline.copy()
            o.putalpha(o.getchannel("A").point(lambda v, k=ramp(t, T_UP, T_UP + 0.12): round(v * k)))
            im.alpha_composite(o)
            if u < 1.4:
                lift = round(1350 * u * u)
                b = boss.rotate(-5 * math.sin(u * 6), center=(cx, box[1]), resample=Image.BICUBIC)
                im.alpha_composite(b.crop((0, min(lift, H - 1), W, H)), (0, 0))
            lay = layer()
            p = pop(t, 0.66, 0.2)
            put(lay, lab, cx, cy, min(p * 2, 1), 0.7 + 0.3 * p)
            im.alpha_composite(down(lay))
        frames.append(push(im.convert("RGB"), 1.0 + 0.04 * t / 1.6))
    return frames


# ---------- bagan ----------
BW, BH, TILE = 990, 566, 204
COLS, STAIR, TOP = (130, 373, 617, 860), 26, 104
RANKS = ["BOS", "WAKIL", "SENIOR", "ANAK BARU"]


def board():
    sp = Image.new("RGBA", (BW * S, BH * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([0, 0, BW * S - 1, BH * S - 1], radius=28 * S, fill=PAPER + (255,))
    d.text((34 * S, 50 * S), "STRUKTUR ORGANISASI KANDANG", font=font(BOLD, 40), fill=INK + (255,), anchor="lm")
    d.rounded_rectangle([(BW - 172) * S, 24 * S, (BW - 30) * S, 76 * S], radius=26 * S, fill=RED + (255,))
    d.text(((BW - 101) * S, 50 * S), "SIMPAN", font=font(BOLD, 28), fill=WHITE + (255,), anchor="mm")
    d.text((BW / 2 * S, (BH - 32) * S), "Bos mulai duluan di 97,6% pagi · Scientific Reports, 2015", font=font(MED, 30), fill=GREY + (255,),
           anchor="mm")
    for k in range(3):                               # the lines of command
        y0, y1 = TOP + STAIR * k + TILE / 2, TOP + STAIR * (k + 1) + TILE / 2
        x0, x1 = COLS[k] + TILE / 2, COLS[k + 1] - TILE / 2
        xm = (x0 + x1) / 2
        d.line([(x0 * S, y0 * S), (xm * S, y0 * S), (xm * S, y1 * S), (x1 * S, y1 * S)], fill=INK + (255,), width=5 * S, joint="curve")
    return shadowed(sp, 12, 12, 0.6)


def tile(k):
    """a rounded portrait with its frame, and the same lit"""
    m = 10
    out = []
    im = head(k, TILE)
    r = Image.new("L", im.size, 0)
    ImageDraw.Draw(r).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=26 * S, fill=255)
    for col, w in ((INK, 5), (YELLOW, 12)):
        sp = Image.new("RGBA", ((TILE + 2 * m) * S, (TILE + 2 * m) * S), (0, 0, 0, 0))
        sp.paste(im, (m * S, m * S), r)
        e = (12 - w) / 2 if w == 5 else 0
        ImageDraw.Draw(sp).rounded_rectangle([(m - 6 + e) * S, (m - 6 + e) * S, (TILE + m + 6 - e) * S, (TILE + m + 6 - e) * S],
                                             radius=30 * S, outline=col + (255,), width=w * S)
        out.append(sp)
    return out


def skema_bagan():
    """2,47 s in the plan: clip 2,8 s"""
    n = round(2.8 * FPS)
    bg = dark(Image.open("img/H5.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(12)), 0.5)
    base = board()
    tiles = [tile(k) for k in range(4)]
    labs, turns = [], []
    for k, r in enumerate(RANKS):
        sp = Image.new("RGBA", (250 * S, 50 * S), (0, 0, 0, 0))
        ImageDraw.Draw(sp).text((125 * S, 25 * S), r, font=font(BOLD, 36), fill=(RED if k == 0 else INK) + (255,), anchor="mm")
        labs.append(sp)
        sp = Image.new("RGBA", (250 * S, 44 * S), (0, 0, 0, 0))
        ImageDraw.Draw(sp).text((125 * S, 22 * S), f"berkokok ke-{k + 1}", font=font(MED, 29), fill=INK + (255,), anchor="mm")
        turns.append(sp)
    cr = Image.new("RGBA", (100 * S, 80 * S), (0, 0, 0, 0))
    crown(ImageDraw.Draw(cr), 50, 44, 34, S, GOLD)
    cr = shadowed(cr, 3, 4, 0.5)
    CX, CY = 540, 925
    X0, Y0 = CX - BW / 2, CY - BH / 2
    turn = (0.34, 0.80, 1.26, 1.72)
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.04 * t / 2.8).convert("RGBA")
        lay = layer()
        p = pop(t + 0.08, 0.0, 0.24)
        put(lay, base, CX, CY, min(p * 2, 1), 0.88 + 0.12 * p)
        for k in range(4):
            x, y = X0 + COLS[k], Y0 + TOP + STAIR * k + TILE / 2
            a = ramp(t, -0.08, 0.08)
            v = (t - turn[k]) / 0.3
            hop = 14 * math.sin(math.pi * v) if 0 < v < 1 else 0
            put(lay, tiles[k][1 if t >= turn[k] else 0], x, y - hop, a, 1.0 + 0.06 * (hop / 14))
            put(lay, labs[k], x, y + TILE / 2 + 34, a)
            put(lay, turns[k], x, y + TILE / 2 + 72, ramp(t, turn[k], turn[k] + 0.12))
        put(lay, cr, X0 + COLS[0] + 74, Y0 + TOP + 8 - (12 * math.sin(math.pi * min(max((t - 0.34) / 0.3, 0), 1))), ramp(t, -0.08, 0.08))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- peta ----------
LIT = {"Aceh", "Sumatera Utara", "Sumatera Barat", "Riau", "Jambi", "Bengkulu", "Sumatera Selatan", "Lampung", "Banten",
       "Jakarta Raya", "Jawa Barat", "Jawa Tengah", "Yogyakarta", "Jawa Timur"}


def skema_peta():
    """1,67 s in the plan: clip 2,0 s"""
    n = round(2.0 * FPS)
    bg = dark(Image.open("img/5494052v.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(14)), 0.6)
    SUM, JAW, BALI = (101.6, -0.6), (110.4, -7.25), (115.15, -8.4)
    args = (1000, 520, 107.5, -2.3, 26.0, (84, -16, 132, 14))
    card, (sx, sy) = map_card(*args, hi={"Indonesia"}, hi2=LIT, pin=SUM)
    _, (jx, jy) = map_card(40, 40, *args[2:], pin=JAW)
    _, (bx, by) = map_card(40, 40, *args[2:], pin=BALI)
    dot = dot_sprite(17)
    ls, lj, lb = (text_sprite([(s, k, WHITE, b)]) for s, k, b in (("SUMATRA", 42, True), ("JAWA", 42, True), ("+ Bali", 30, False)))
    CX, CY = 540, 915
    marks = ((0.49, sx, sy, ls, -28, 66), (0.96, jx, jy, lj, -10, 62))
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.04 * t / 2.0).convert("RGBA")
        lay = layer()
        p = pop(t + 0.08, 0.0, 0.24)
        put(lay, card, CX, CY, min(p * 1.6, 1), 0.8 + 0.2 * p)
        for t1, x, y, l, dx, dy in marks:
            if t >= t1 - 0.28:
                drop(lay, t, t1 - 0.28, t1, CX + x, CY + y, dot, ripples=(t1 + 0.4,))
            put(lay, l, CX + x + dx, CY + y + dy, ramp(t, t1, t1 + 0.12))
        put(lay, lb, CX + bx + 26, CY + by + 42, ramp(t, 1.2, 1.35))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- grup ----------
def avatar(k, r=42):
    im = head(k, 2 * r)
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse([0, 0, im.width - 1, im.height - 1], fill=255)
    sp = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sp.paste(im, (0, 0), m)
    ImageDraw.Draw(sp).ellipse([S, S, im.width - 1 - S, im.height - 1 - S], outline=WHITE + (255,), width=3 * S)
    return sp


def bubble(name, text, ncol, col=WHITE, italic=False):
    f, g = font("/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf" if italic else MED, 42), font(BOLD, 26)
    w = round(max(f.getlength(text), g.getlength(name)) / S) + 60
    h = 98
    sp = Image.new("RGBA", ((w + 22) * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.polygon([(0, 4 * S), (50 * S, 4 * S), (50 * S, 44 * S)], fill=col + (255,))
    d.rounded_rectangle([22 * S, 0, (w + 22) * S - 1, h * S - 1], radius=26 * S, fill=col + (255,))
    d.text((52 * S, 24 * S), name, font=g, fill=ncol + (255,), anchor="lm")
    d.text((52 * S, 64 * S), text, font=f, fill=INK + (255,), anchor="lm")
    return sp


def skema_grup():
    """2,53 s in the plan: clip 2,9 s"""
    n = round(2.9 * FPS)
    bg = gradient((28, 52, 92), (12, 18, 38))
    CW, CH = 940, 580
    card = Image.new("RGBA", (CW * S, CH * S), (0, 0, 0, 0))
    m = Image.new("L", card.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, CW * S - 1, CH * S - 1], radius=34 * S, fill=255)
    body = Image.new("RGBA", card.size, (226, 232, 240, 255))
    d = ImageDraw.Draw(body)
    d.rectangle([0, 0, CW * S, 104 * S], fill=(150, 46, 40, 255))
    d.ellipse([28 * S, 12 * S, 108 * S, 92 * S], fill=(255, 212, 120, 255))
    d.polygon([(44 * S, 52 * S), (68 * S, 28 * S), (92 * S, 52 * S)], fill=(150, 46, 40, 255))              # a small coop
    d.rectangle([50 * S, 50 * S, 86 * S, 74 * S], fill=(150, 46, 40, 255))
    d.ellipse([61 * S, 56 * S, 75 * S, 88 * S], fill=(255, 212, 120, 255))
    d.rectangle([58 * S, 74 * S, 78 * S, 92 * S], fill=(255, 212, 120, 255))
    d.text((132 * S, 38 * S), "GRUP KANDANG", font=font(BOLD, 40), fill=WHITE + (255,), anchor="lm")
    d.text((132 * S, 78 * S), "4 anggota · jam 4 pagi", font=font(MED, 27), fill=(250, 220, 214, 255), anchor="lm")
    card.paste(body, (0, 0), m)
    card = shadowed(card, 12, 12, 0.6)
    rows = [(3, bubble("Anak Baru", "udah boleh berkokok belum?", (190, 110, 20))), (2, bubble("Senior", "tunggu bos", (70, 80, 96))),
            (1, bubble("Wakil", "sabar", (40, 110, 170)))]
    typ = [bubble("Bos", "sedang mengetik" + "." * k, RED, (255, 240, 190), True) for k in (1, 2, 3)]
    av = [avatar(k) for k in range(4)]
    CX, CY = 540, 925
    X0, Y0 = CX - CW / 2, CY - CH / 2 + 104
    times = (0.22, 0.72, 1.12, 1.62)
    frames = []
    for i in range(n):
        t = i / FPS
        im = bg.convert("RGBA")
        lay = layer()
        p = pop(t + 0.08, 0.0, 0.26)
        put(lay, card, CX, CY, min(p * 2, 1), 0.85 + 0.15 * p)
        for j in range(4):
            q = pop(t, times[j], 0.22)
            if q <= 0:
                continue
            k, sp = rows[j] if j < 3 else (0, typ[int(t * 5) % 3])
            y = Y0 + 62 + 117 * j
            put(lay, av[k], X0 + 70, y, min(q * 2, 1), 0.7 + 0.3 * min(q, 1.1))
            put(lay, sp, X0 + 122 + sp.width / S / 2, y, min(q * 2, 1), 0.85 + 0.15 * q)
        im.alpha_composite(down(lay))
        frames.append(push(im.convert("RGB"), 1.0 + 0.02 * t / 2.9))
    return frames


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    fns = {k[6:]: v for k, v in list(globals().items()) if k.startswith("skema_")}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
