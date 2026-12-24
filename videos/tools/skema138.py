"""Schematic animations for Titik Heran #138 (Neil the Seal, about a ton, in Tasmania), run in the episode work dir.
skema_stiker: the seal photo the reel opens on (Pixabay 3873680, a stock elephant seal, not Neil) with our own flat
  stickers, white outlines so they read as drawn: one traffic cone stands there from the first frame, two more and a
  crossed-out P fall around the seal and hop on "sembarangan".
skema_timbangan: Neil (cut out of the character sheet CS) drops onto a drawn platform scale; the needle and the readout run
  to 1.000 kg (about 1.000 kg: Tasmanian NRE information sheet) on "ton".
skema_tasmania: the coast of Tasmania from the air (Pixabay 208945) and a map card (Natural Earth in GEO, default
  /home/user/work/geo): the account's red dot falls on Tasmania, lit green, the mainland above it stays dark.
skema_tagihan: a till receipt "TAGIHAN NEIL": 10 bollards, 1 sign, 1 fence in 15 days, A$31.540, about Rp380 million, most
  of it staff cost (AAP, July 2026).
skema_aturan: a notice board with the rules near Neil (Tasmanian Government, 15 Nov 2026: keep 30 metres, dogs under control,
  parking restricted) and one joke line, marked as such.
skema_manusia: the Muse image H5: from the sleeping seal the camera pushes to the three cars that wait behind the cones; a
  red ring closes around them.
skema_tilang: the save-and-send card, a joke parking ticket with a blank name and a flipper stamp, "bukan surat resmi".
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 138 plan`
(stiker: Anjing 0.07, parkir 0.77, sembarangan 1.10, the shot runs 2,37 s;
timbangan: Beratnya 0.03, satu 0.56, ton 1.06, the shot runs 1,50 s;
tasmania: Tengah 0.05, tahun 0.28, ini 0.56, the shot runs 1,10 s;
tagihan: tiang 0.05, pembatas 0.24, di 0.73, Tasmania 0.86, the shot runs 1,73 s;
aturan: Akhirnya 0.05, pemerintah 0.64, bikin 1.30, aturan 1.67, the shot runs 2,23 s;
manusia: yang 0.04, parkirnya 0.24, dibatasi 0.76, malah 1.57, manusianya 1.82, the shot runs 2,70 s;
tilang: Kirim 0.04, temanmu 0.41, yang 0.84, parkirnya 1.04, sembarangan 1.55, the shot runs 2,30 s).
usage: python3 skema138.py [stiker] [timbangan] [tasmania] [tagihan] [aturan] [manusia] [tilang] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, BOLD, MED, ramp, pop, layer, down, encode, text_sprite, put
from skema35 import sheet
from skema94 import push, slam, shake
from skema124 import map_card, dot_sprite, drop, vstream, RED

INK, PAPER, GREY = (28, 28, 34), (252, 251, 246), (95, 95, 102)
ORANGE = (244, 116, 36)


def font(path, size):
    return ImageFont.truetype(path, size * S)


def dark(im, k):
    return im.point(lambda v: round(v * k))


def shadowed(sp, dy=10, sigma=9, k=0.55):
    """a sprite with a soft shadow under it"""
    m = 40 * S
    out = Image.new("RGBA", (sp.width + 2 * m, sp.height + 2 * m), (0, 0, 0, 0))
    a = Image.new("L", out.size, 0)
    a.paste(sp.getchannel("A"), (m, m + dy * S))
    a = a.resize((a.width // 4, a.height // 4)).filter(ImageFilter.GaussianBlur(sigma * S / 4)).resize(out.size)
    out.putalpha(a.point(lambda v: round(v * k)))
    out.alpha_composite(sp, (m, m))
    return out


def neil(w):
    """Neil from the front, cut out of the character sheet CS (its ground is pale grey, the seal is darker), w px wide"""
    cs = Image.open("hf/CS.png").convert("RGB")
    k = cs.width / 1000
    im = cs.crop([round(v * k) for v in (398, 215, 718, 442)])
    a = np.asarray(im, np.int16)
    m = ((a.max(2) < 172) | (a.max(2) - a.min(2) > 24)).astype(np.uint8) * 255
    y, x = np.mgrid[0:im.height, 0:im.width] / k
    m[(x < 50) & (y < 191) | (x > 285) & (y < 150)] = 0       # his neighbours on the sheet: a tail fin on the left, a chest on the right
    mk = Image.fromarray(m).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(11))
    fl = Image.new("L", (mk.width + 2, mk.height + 2), 0)
    fl.paste(mk, (1, 1))
    ImageDraw.floodfill(fl, (0, 0), 128)
    mk = fl.crop((1, 1, 1 + mk.width, 1 + mk.height)).point(lambda v: 0 if v == 128 else 255)
    ImageDraw.floodfill(mk, (mk.width // 2, mk.height // 2), 200)            # keep the one piece in the middle
    mk = mk.point(lambda v: 255 if v == 200 else 0)
    im.putalpha(mk.filter(ImageFilter.GaussianBlur(1.2)))
    im = im.crop(mk.getbbox())
    return im.resize((w * S, round(im.height * w * S / im.width)), Image.LANCZOS)


# ---------- stiker ----------
def outlined(sp, w=9):
    """the sticker's white cut line around a flat drawing"""
    m = w * S + 4
    out = Image.new("RGBA", (sp.width + 2 * m, sp.height + 2 * m), (0, 0, 0, 0))
    a = Image.new("L", out.size, 0)
    a.paste(sp.getchannel("A"), (m, m))
    e = a.filter(ImageFilter.GaussianBlur(w * S / 2)).point(lambda v: min(255, max(0, (v - 12) * 12)))
    out.paste(Image.new("RGBA", out.size, WHITE + (255,)), (0, 0), e)
    out.alpha_composite(sp, (m, m))
    return shadowed(out, 6, 7, 0.5)


def cone(h):
    """a flat traffic cone, h px high"""
    w = round(h * 0.86)
    sp = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    P = lambda x, y: (x * w * S, y * h * S)
    def half(y):                                  # half the cone's width at height y (0 top, 0.88 foot)
        return 0.07 + 0.27 * y / 0.88
    def band(y0, y1, col):
        d.polygon([P(0.5 - half(y0), y0), P(0.5 + half(y0), y0), P(0.5 + half(y1), y1), P(0.5 - half(y1), y1)], fill=col + (255,))
    d.rounded_rectangle([P(0.02, 0.87), P(0.98, 0.995)], radius=round(0.05 * h * S), fill=(214, 88, 20, 255))
    band(0.02, 0.9, ORANGE)
    band(0.30, 0.46, WHITE)
    band(0.62, 0.76, WHITE)
    return sp


def no_parking(r):
    """a round sign of our own: a red ring, a P, one bar across"""
    sp = Image.new("RGBA", (2 * r * S, 2 * r * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.ellipse([0, 0, 2 * r * S - 1, 2 * r * S - 1], fill=RED + (255,))
    q = round(r * 0.17)
    d.ellipse([q * S, q * S, (2 * r - q) * S, (2 * r - q) * S], fill=WHITE + (255,))
    d.text((r * 1.02 * S, r * S), "P", font=font(BOLD, round(r * 1.2)), fill=INK + (255,), anchor="mm")
    c = r * 0.62
    d.line([((r - c) * S, (r - c) * S), ((r + c) * S, (r + c) * S)], fill=RED + (255,), width=round(r * 0.17 * S))
    return sp


def skema_stiker():
    """2,37 s in the plan: clip 2,8 s"""
    n = round(2.8 * FPS)
    base = Image.open("img/3873680v.jpg").convert("RGB")
    items = [(outlined(cone(250)), 116, 1085, None), (outlined(cone(210)), 952, 1100, 0.30),
             (outlined(no_parking(104)), 872, 806, 0.70), (outlined(cone(150)), 612, 700, 0.98)]
    frames = []
    for i in range(n):
        t = i / FPS
        z = 1.0 + 0.07 * t / 2.8
        lay = layer()
        for k, (sp, x, y, t0) in enumerate(items):
            dy = 0.0
            if t0 is not None:
                if t < t0:
                    continue
                u = min((t - t0) / 0.20, 1)
                dy = -520 * (1 - u * u) if u < 1 else -14 * abs(math.sin(min((t - t0 - 0.2) / 0.2, 1) * math.pi))
            v = (t - 1.32 - 0.05 * k) / 0.26          # the hop on "sembarangan"
            if 0 < v < 1:
                dy -= 34 * math.sin(v * math.pi)
            put(lay, sp, 540 + (x - 540) * z, 960 + (y - 960) * z + dy, 1.0)
        im = push(base, z).convert("RGBA")
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- timbangan ----------
def scale_body():
    w, h = 660, 236
    sp = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([20 * S, 22 * S, (w - 20) * S, h * S - 1], radius=26 * S, fill=(150, 30, 34, 255))
    d.rounded_rectangle([34 * S, 40 * S, (w - 34) * S, (h - 14) * S], radius=18 * S, fill=RED + (255,))
    d.rounded_rectangle([0, 0, w * S - 1, 30 * S], radius=15 * S, fill=(222, 226, 232, 255))
    d.line([(16 * S, 22 * S), ((w - 16) * S, 22 * S)], fill=(160, 166, 176, 255), width=4 * S)
    d.rounded_rectangle([270 * S, 66 * S, (w - 56) * S, 200 * S], radius=16 * S, fill=(18, 24, 34, 255))
    cx, cy, r = 160, 134, 84
    d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=PAPER + (255,), outline=INK + (255,), width=5 * S)
    for k in range(11):
        a = math.radians(135 + 27 * k)
        r0 = 64 if k % 5 == 0 else 70
        d.line([((cx + r0 * math.cos(a)) * S, (cy + r0 * math.sin(a)) * S), ((cx + 77 * math.cos(a)) * S, (cy + 77 * math.sin(a)) * S)],
               fill=(RED if k == 10 else INK) + (255,), width=(6 if k % 5 == 0 else 3) * S)
    return sp


def skema_timbangan():
    """1,50 s in the plan: clip 1,9 s"""
    n = round(1.9 * FPS)
    bg = dark(Image.open("img/H4.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(14)), 0.42)
    body, seal = shadowed(scale_body(), 12, 12, 0.6), neil(500)
    TOP = 955                                     # the plate's upper edge
    sh = seal.height / S
    T_LAND, T_FULL = 0.24, 1.06
    f = font(BOLD, 78)
    frames = []
    for i in range(n):
        t = i / FPS
        lay = layer()
        sink = 10 * (1 - math.exp(-max(t - T_LAND, 0) / 0.05)) * (1 if t >= T_LAND else 0)
        put(lay, body, 540, TOP + 118 + sink, 1.0)
        u = min(t / T_LAND, 1)
        sq = 0.07 * math.exp(-max(t - T_LAND, 0) / 0.09) if t >= T_LAND else 0
        sp = seal if sq < 0.003 else seal.resize((round(seal.width * (1 + sq)), round(seal.height * (1 - sq))), Image.BICUBIC)
        put(lay, sp, 540, TOP + 8 + sink - sh * (1 - sq) / 2 - 420 * (1 - u * u), 1.0)
        v = ramp(t, T_LAND, T_FULL)
        wob = 0.03 * math.sin((t - T_FULL) * 34) * math.exp(-(t - T_FULL) / 0.14) if t > T_FULL else 0
        d = ImageDraw.Draw(lay)
        ox, oy = 540 - 330, TOP + sink
        a = math.radians(135 + 270 * (v + wob))
        cx, cy = ox + 160, oy + 134
        d.line([(cx * S, cy * S), ((cx + 66 * math.cos(a)) * S, (cy + 66 * math.sin(a)) * S)], fill=RED + (255,), width=8 * S)
        d.ellipse([(cx - 11) * S, (cy - 11) * S, (cx + 11) * S, (cy + 11) * S], fill=INK + (255,))
        kg = 1000 if v >= 0.995 else int(v * 1000 / 7) * 7
        d.text(((ox + 437) * S, (oy + 133) * S), ("±1.000" if kg == 1000 else str(kg)) + " KG", font=f if kg < 1000 else font(BOLD, 56),
               fill=(YELLOW if kg == 1000 else WHITE) + (255,), anchor="mm")
        im = bg.convert("RGBA")
        im.alpha_composite(down(lay))
        dx, dy = shake(t, [T_LAND, T_FULL], amp=10)
        frames.append(push(im.convert("RGB"), 1.02, dx, dy))
    return frames


# ---------- tasmania ----------
def skema_tasmania():
    """1,10 s in the plan: clip 1,5 s"""
    n = round(1.5 * FPS)
    vid = vstream("clips/208945.mp4", 1.0, n, 560, 608, 1080, k=0.85)
    card, (ox, oy) = map_card(720, 470, 146.4, -39.3, 38.0, (130, -48, 160, -30), hi2={"Tasmania"}, pin=(146.6, -42.05))
    CX, CY = 540, 905
    la, lt = (text_sprite([(s, k, WHITE, b)]) for s, k, b in (("AUSTRALIA", 32, False), ("TASMANIA", 38, True)))
    dot = dot_sprite(16)
    T_DROP, T_LAND = 0.06, 0.36
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(vid[i], 1.0 + 0.04 * t / 1.5).convert("RGBA")
        lay = layer()
        p = pop(t + 0.08, 0.0, 0.2)
        put(lay, card, CX, CY, min(p * 1.6, 1), 0.75 + 0.25 * p)
        put(lay, la, CX - 60, CY - 168, min(p, 1))
        put(lay, lt, CX + ox + 205, CY + oy + 6, ramp(t, T_LAND, T_LAND + 0.12))
        drop(lay, t, T_DROP, T_LAND, CX + ox, CY + oy, dot, ripples=(T_LAND + 0.35,))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- tagihan ----------
def receipt():
    w, h = 720, 566
    sp = Image.new("RGBA", (w * S, h * S), PAPER + (255,))
    d = ImageDraw.Draw(sp)
    d.text((w / 2 * S, 62 * S), "TAGIHAN NEIL", font=font(BOLD, 58), fill=INK + (255,), anchor="mm")
    d.text((w / 2 * S, 116 * S), "15 hari di Seven Mile Beach", font=font(MED, 32), fill=GREY + (255,), anchor="mm")
    def dashes(y):
        for x in range(44, w - 44, 22):
            d.line([(x * S, y * S), ((x + 12) * S, y * S)], fill=(150, 150, 156, 255), width=3 * S)
    dashes(152)
    dashes(368)
    m = Image.new("L", sp.size, 255)              # a torn, toothed edge at the bottom
    dm = ImageDraw.Draw(m)
    for x in range(0, w, 30):
        dm.polygon([(x * S, h * S), ((x + 15) * S, (h - 18) * S), ((x + 30) * S, h * S)], fill=0)
    sp.putalpha(m)
    return sp


def skema_tagihan():
    """1,73 s in the plan: clip 2,1 s"""
    n = round(2.1 * FPS)
    bg = dark(Image.open("img/H2.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(12)), 0.45)
    base = receipt()
    paper = shadowed(base, 14, 12, 0.6)
    bw, bh = base.width // S, base.height // S
    CX, CY = 540, 925
    rows = []
    for a, b in (("Tiang pembatas", "10"), ("Rambu", "1"), ("Pagar", "1")):
        r = Image.new("RGBA", (bw * S, 64 * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(r)
        d.text((48 * S, 32 * S), a, font=font(MED, 44), fill=INK + (255,), anchor="lm")
        d.text(((bw - 48) * S, 32 * S), "× " + b, font=font(BOLD, 46), fill=INK + (255,), anchor="rm")
        rows.append(r)
    tot = Image.new("RGBA", (bw * S, 170 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(tot)
    d.text((48 * S, 44 * S), "TOTAL", font=font(BOLD, 48), fill=INK + (255,), anchor="lm")
    d.text(((bw - 48) * S, 44 * S), "±Rp380 JUTA", font=font(BOLD, 60), fill=RED + (255,), anchor="rm")
    d.text((bw / 2 * S, 108 * S), "A$31.540, sebagian besar ongkos petugas", font=font(MED, 30), fill=GREY + (255,), anchor="mm")
    times, T_TOT = (0.10, 0.28, 0.46), 0.74
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.04 * t / 2.1).convert("RGBA")
        lay = layer()
        dy = 260 * (1 - ramp(t, -0.06, 0.16))
        put(lay, paper, CX, CY + dy, 1.0)
        top = CY - bh / 2 + dy
        for k, r in enumerate(rows):
            put(lay, r, CX, top + 196 + 64 * k, ramp(t, times[k], times[k] + 0.1))
        q = pop(t, T_TOT, 0.22)
        if q > 0:
            put(lay, tot, CX, top + 380 + 85, min(q * 2, 1), 0.85 + 0.15 * q)
        im.alpha_composite(down(lay))
        dx, dy = shake(t, [T_TOT + 0.08], amp=6)
        frames.append(push(im.convert("RGB"), 1.02, dx, dy))
    return frames


# ---------- aturan ----------
def icon(kind):
    r = 34
    sp = Image.new("RGBA", (2 * r * S, 2 * r * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.ellipse([0, 0, 2 * r * S - 1, 2 * r * S - 1], fill=INK + (255,))
    P = lambda pts: [((r + x) * S, (r + y) * S) for x, y in pts]
    w = WHITE + (255,)
    if kind == "jarak":
        d.line(P([(-20, 0), (20, 0)]), fill=w, width=5 * S)
        for s in (-1, 1):
            d.polygon(P([(s * 25, 0), (s * 12, -10), (s * 12, 10)]), fill=w)
    elif kind == "anjing":                          # a paw
        d.ellipse(P([(-12, -2)]) + P([(12, 18)]), fill=w)
        for x, y in ((-17, -5), (-7, -15), (7, -15), (17, -5)):
            d.ellipse(P([(x - 6, y - 7)]) + P([(x + 6, y + 7)]), fill=w)
    elif kind == "mobil":
        d.polygon(P([(-15, -2), (-9, -14), (9, -14), (15, -2)]), fill=w)
        d.rounded_rectangle(P([(-22, -4)]) + P([(22, 9)]), radius=5 * S, fill=w)
        for s in (-1, 1):
            d.ellipse(P([(s * 12 - 6, 3)]) + P([(s * 12 + 6, 15)]), fill=w, outline=INK + (255,), width=2 * S)
    else:                                           # a seal lying flat
        d.ellipse(P([(-22, -4)]) + P([(12, 12)]), fill=w)
        d.ellipse(P([(4, -11)]) + P([(22, 7)]), fill=w)
        d.polygon(P([(-19, 4), (-28, -6), (-26, 8)]), fill=w)
        d.ellipse(P([(14, -5)]) + P([(18, -1)]), fill=INK + (255,))
    return sp


def skema_aturan():
    """2,23 s in the plan: clip 2,6 s"""
    n = round(2.6 * FPS)
    bg = dark(Image.open("img/H4.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(12)), 0.5)
    BW, BH = 900, 556
    b = Image.new("RGBA", (BW * S, BH * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    d.rounded_rectangle([0, 0, BW * S - 1, BH * S - 1], radius=30 * S, fill=RED + (255,))
    d.rounded_rectangle([12 * S, 12 * S, (BW - 12) * S, (BH - 12) * S], radius=22 * S, fill=PAPER + (255,))
    d.rounded_rectangle([12 * S, 12 * S, (BW - 12) * S, 112 * S], radius=22 * S, fill=RED + (255,))
    d.rectangle([12 * S, 80 * S, (BW - 12) * S, 112 * S], fill=RED + (255,))
    d.text((BW / 2 * S, 62 * S), "ATURAN DEKAT NEIL", font=font(BOLD, 56), fill=WHITE + (255,), anchor="mm")
    d.text((BW / 2 * S, (BH - 44) * S), "Tasmania, 15 Nov 2026 · bareng rencana 27 halaman khusus Neil", font=font(MED, 27),
           fill=GREY + (255,), anchor="mm")
    board = shadowed(b, 14, 12, 0.6)
    rows, widths = [], []
    for kind, a, bb, small in (("jarak", "Jaga jarak ", "30 meter", ""), ("anjing", "Anjing ", "dikendalikan", ""),
                               ("mobil", "Parkir ", "dibatasi", ""), ("neil", "Neil: ", "bebas rebahan", "  (candaan)")):
        r = Image.new("RGBA", (BW * S, 90 * S), (0, 0, 0, 0))
        r.alpha_composite(icon(kind), (56 * S, 11 * S))
        d = ImageDraw.Draw(r)
        x = 152 * S
        for s, f, c in ((a, font(MED, 48), INK), (bb, font(BOLD, 48), INK), (small, font(MED, 30), GREY)):
            d.text((x, 45 * S), s, font=f, fill=c + (255,), anchor="lm")
            x += f.getlength(s)
        widths.append((152, x / S))
        rows.append(r)
    CX, CY, T0 = 540, 920, 0.06
    times, T_MARK = (0.12, 0.44, 0.80, 1.70), 1.36
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.04 * t / 2.6).convert("RGBA")
        lay = layer()
        p = pop(t + 0.06, 0.0, 0.26)
        put(lay, board, CX, CY, min(p * 2, 1), 0.85 + 0.15 * p)
        x0, y0 = CX - BW / 2, CY - BH / 2 + 124
        m = ramp(t, T_MARK, T_MARK + 0.2)
        if m > 0:
            y = y0 + 90 * 2 + 45
            a, z = widths[2]
            ImageDraw.Draw(lay).rounded_rectangle([(x0 + a - 14) * S, (y - 36) * S, (x0 + a - 14 + (z - a + 28) * m) * S, (y + 36) * S],
                                                  radius=10 * S, fill=YELLOW + (255,))
        for k, r in enumerate(rows):
            u = ramp(t, times[k], times[k] + 0.14)
            put(lay, r, CX + 18 * (1 - u), y0 + 90 * k + 45, u)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- manusia ----------
def skema_manusia():
    """2,70 s in the plan: clip 3,1 s"""
    n = round(3.1 * FPS)
    src = Image.open("hf/H5.png").convert("RGB")
    ext = 460                                      # the grass goes on below the picture: its own edge mirrored and blurred
    big = Image.new("RGB", (src.width, src.height + ext))
    big.paste(src, (0, 0))
    big.paste(src.crop((0, src.height - ext, src.width, src.height)).transpose(Image.FLIP_TOP_BOTTOM), (0, src.height))
    soft = big.crop((0, src.height - 60, src.width, big.height)).filter(ImageFilter.GaussianBlur(22))
    m = Image.new("L", soft.size, 255)
    dm = ImageDraw.Draw(m)
    for y in range(60):
        dm.line([(0, y), (src.width, y)], fill=round(255 * y / 60))
    big.paste(soft, (0, src.height - 60), m)
    A, A2, B = (130, 690, 1406), (170, 730, 1326), (262, 700, 540)       # x0, y0, width of the view
    CAR = (532, 1150, 112, 48)                       # the cars behind the cones: centre and half axes in the picture
    T0, T1 = 1.30, 1.80
    frames = []
    for i in range(n):
        t = i / FPS
        a = [p + (q - p) * min(t / T0, 1) for p, q in zip(A, A2)]
        u = ramp(t, T0, T1)
        w = math.exp(math.log(a[2]) * (1 - u) + math.log(B[2]) * u) * (1 - 0.05 * max(t - T1, 0))
        k = (a[2] - w) / (a[2] - B[2]) if a[2] != B[2] else 1
        x0, y0 = a[0] + (B[0] - a[0]) * min(k, 1), a[1] + (B[1] - a[1]) * min(k, 1)
        if t > T1:
            x0, y0 = B[0] + (B[2] - w) / 2, B[1] + (B[2] - w) / 2 * H / W
        h = w * H / W
        im = big.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, min(y0 + h, big.height))).convert("RGBA")
        v = ramp(t, T1 + 0.02, T1 + 0.36)
        if v > 0:
            lay = layer()
            z = W / w
            cx, cy = (CAR[0] - x0) * z, (CAR[1] - y0) * z
            pts = [(cx + CAR[2] * z * math.cos(q), cy + CAR[3] * z * math.sin(q))
                   for q in np.linspace(-2.4, -2.4 + 2 * math.pi + 0.2, 100)]
            ImageDraw.Draw(lay).line([(x * S, y * S) for x, y in pts[:max(2, round(v * 100))]], fill=RED + (255,), width=11 * S, joint="curve")
            im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- tilang ----------
def flipper_stamp():
    """a red print of a front flipper, five claws, in a ring: NEIL"""
    r = 104
    sp = Image.new("RGBA", (2 * (r + 10) * S, 2 * (r + 10) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    c = r + 10
    d.ellipse([10 * S, 10 * S, (2 * r + 10) * S, (2 * r + 10) * S], outline=RED + (255,), width=8 * S)
    d.ellipse([24 * S, 24 * S, (2 * r - 4) * S, (2 * r - 4) * S], outline=RED + (255,), width=3 * S)
    for k in range(5):                              # fingers fan out from the wrist
        a = math.radians(-90 + (k - 2) * 17)
        L = (66, 78, 82, 76, 60)[k]
        bx, by = c, c + 34
        x1, y1 = bx + L * math.cos(a), by + L * math.sin(a)
        d.line([(bx * S, by * S), (x1 * S, y1 * S)], fill=RED + (255,), width=20 * S)
        d.ellipse([(x1 - 10) * S, (y1 - 10) * S, (x1 + 10) * S, (y1 + 10) * S], fill=RED + (255,))
        x2, y2 = bx + (L + 13) * math.cos(a), by + (L + 13) * math.sin(a)
        x3, y3 = bx + (L + 24) * math.cos(a), by + (L + 24) * math.sin(a)
        d.line([(x2 * S, y2 * S), (x3 * S, y3 * S)], fill=RED + (255,), width=6 * S)
    d.ellipse([(c - 24) * S, (c + 8) * S, (c + 24) * S, (c + 50) * S], fill=RED + (255,))
    d.text((c * S, (c + 68) * S), "NEIL", font=font(BOLD, 30), fill=RED + (255,), anchor="mm")
    rng = np.random.default_rng(8)
    nz = Image.fromarray(rng.integers(120, 256, (sp.height // 6, sp.width // 6), np.uint8)).resize(sp.size, Image.BILINEAR)
    sp.putalpha(Image.fromarray((np.asarray(sp.getchannel("A"), np.uint16) * np.asarray(nz, np.uint16) // 255).astype(np.uint8)))
    return sp.rotate(-14, expand=True, resample=Image.BICUBIC)


def skema_tilang():
    """2,30 s in the plan: clip 2,7 s"""
    n = round(2.7 * FPS)
    bg = dark(Image.open("img/H1.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(12)), 0.5)
    TW, TH = 920, 600
    t0 = Image.new("RGBA", (TW * S, TH * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(t0)
    d.rounded_rectangle([0, 0, TW * S - 1, TH * S - 1], radius=18 * S, fill=(255, 246, 214, 255))
    d.rounded_rectangle([0, 0, TW * S - 1, 104 * S], radius=18 * S, fill=RED + (255,))
    d.rectangle([0, 60 * S, TW * S, 104 * S], fill=RED + (255,))
    d.text((40 * S, 54 * S), "SURAT TILANG ALA NEIL", font=font(BOLD, 52), fill=WHITE + (255,), anchor="lm")
    d.text((44 * S, 154 * S), "Nama:", font=font(BOLD, 42), fill=INK + (255,), anchor="lm")
    d.line([(188 * S, 174 * S), (648 * S, 174 * S)], fill=INK + (255,), width=4 * S)
    d.text((44 * S, 226 * S), "Pelanggaran:", font=font(BOLD, 42), fill=INK + (255,), anchor="lm")
    rows = ["nutupin pagar orang", "makan dua slot", "rebahan di depan mobil"]
    ys = [286, 344, 402]
    for y, s in zip(ys, rows):
        d.rounded_rectangle([48 * S, (y - 20) * S, 88 * S, (y + 20) * S], radius=6 * S, fill=WHITE + (255,), outline=INK + (255,), width=4 * S)
        d.text((108 * S, y * S), s, font=font(MED, 40), fill=INK + (255,), anchor="lm")
    d.text((44 * S, 468 * S), "Denda:", font=font(BOLD, 42), fill=INK + (255,), anchor="lm")
    d.text((206 * S, 468 * S), "traktir kopi", font=font(BOLD, 42), fill=RED + (255,), anchor="lm")
    d.line([(44 * S, 510 * S), ((TW - 44) * S, 510 * S)], fill=(190, 178, 140, 255), width=3 * S)
    d.text((44 * S, 555 * S), "bukan surat resmi", font=font(MED, 32), fill=(110, 100, 74, 255), anchor="lm")
    d.rounded_rectangle([(TW - 336) * S, 526 * S, (TW - 44) * S, 584 * S], radius=29 * S, fill=INK + (255,))
    d.text(((TW - 190) * S, 555 * S), "SIMPAN & KIRIM", font=font(BOLD, 30), fill=WHITE + (255,), anchor="mm")
    cs = Image.open("hf/CS.png").convert("RGB")      # his mug shot
    k = cs.width / 1000
    mug = cs.crop([round(v * k) for v in (443, 208, 653, 418)]).resize((196 * S, 196 * S), Image.LANCZOS)
    d.rectangle([(TW - 244) * S, 124 * S, (TW - 36) * S, 332 * S], fill=WHITE + (255,), outline=INK + (255,), width=4 * S)
    t0.paste(mug, ((TW - 238) * S, 130 * S))
    card = shadowed(t0, 14, 12, 0.6)
    stamp = flipper_stamp()
    CX, CY = 540, 915
    ticks, T_STAMP = (0.62, 1.00), 1.55
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.04 * t / 2.7).convert("RGBA")
        lay = layer()
        dx0 = 900 * (1 - ramp(t, -0.1, 0.22))
        put(lay, card, CX + dx0, CY, 1.0)
        d = ImageDraw.Draw(lay)
        ox, oy = CX - TW / 2 + dx0, CY - TH / 2
        for y, tt in zip(ys, ticks):                 # the first two boxes get a red tick, the third one is Neil's own
            u = ramp(t, tt, tt + 0.16)
            if u > 0:
                a, b, c = (54, y - 2), (66, y + 14), (96, y - 30)
                q = min(u * 3, 1)
                pts = [a, (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)]
                if u > 1 / 3:
                    q = (u - 1 / 3) * 1.5
                    pts.append((b[0] + (c[0] - b[0]) * q, b[1] + (c[1] - b[1]) * q))
                d.line([((ox + x) * S, (oy + yy) * S) for x, yy in pts], fill=RED + (255,), width=10 * S, joint="curve")
        slam(lay, stamp, ox + 772, oy + 420, t, T_STAMP)
        im.alpha_composite(down(lay))
        dx, dy = shake(t, [T_STAMP + 0.13], amp=9)
        frames.append(push(im.convert("RGB"), 1.02, dx, dy))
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
