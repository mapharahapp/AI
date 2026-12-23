"""Schematic animations for Titik Heran #136 (the wrong-number call of 1955 that became NORAD Tracks Santa), run in the
episode work dir.
skema_iklan: a yellowed newspaper cutting of our own (the store ad of 1955 retold: "HEI ANAK-ANAK! TELEPON SINTERKLAS
  LANGSUNG", "pastikan nomornya benar, ya"; no store name, no number): the account's red dot falls on the small print and
  becomes the pen ring around it.
skema_kartu: the save card over the white rotary phone (Pixabay 119507, prep136.py clips: the handset is lifted): "71 TAHUN
  KEMUDIAN", a counter to 430.000+ calls last year (WDBO, 2 Dec 2026), tonight's hours in WIB (24 Dec 18.00 to 25 Dec
  14.00; AP via CPR News, 22 Dec 2026: 4 a.m. to midnight Mountain time) and noradsanta.org.
skema_chat: a plain chat screen of our own (no app's look or logo): a sweet message lands in the family group, "Pakde
  sedang mengetik...", the message is deleted, a red stamp TELAT comes down.
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 136 plan`
(iklan: nomornya 0.05, dari 0.45, iklan 0.63, koran 0.94, the shot runs 1,53 s;
kartu: Dan 0.03, nanti 0.16, malam 0.43, teleponnya 1.01, buka 1.51, lagi 1.77, the shot runs 2,43 s;
chat: Kirim 0.04, temanmu 0.36, yang 0.73, suka 0.87, salah 1.06, kirim 1.33, chat 1.68, the shot runs 1,97 s).
usage: python3 skema136.py [iklan] [kartu] [chat] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, BOLD, MED, ramp, pop, layer, down, encode, put
from skema35 import sheet
from skema94 import push, stamp_sprite, slam, shake
from skema124 import dot_sprite, drop, vstream, RED

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-{}.ttf"
INK = (30, 27, 24)


def font(path, size):
    return ImageFont.truetype(path, size * S)


def gradient(top, bottom):
    v = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    a = np.array(top, np.float32) * (1 - v) + np.array(bottom, np.float32) * v
    return Image.fromarray(np.broadcast_to(a, (H, W, 3)).astype(np.uint8))


# ---------- iklan ----------
PW, PH = 820, 540
RING = (410, 452, 316, 50)                       # the small print's centre and the ring's half axes, from the cutting's corner


def phone_icon(d, cx, cy, k, col):
    """a rotary phone from the front, about 200k wide (2x pixels)"""
    P = lambda pts: [((cx + x * k) * S, (cy + y * k) * S) for x, y in pts]
    d.polygon(P([(-62, -18), (62, -18), (92, 62), (-92, 62)]), fill=col)
    d.rounded_rectangle(P([(-96, 54)]) + P([(96, 74)]), radius=round(8 * k * S), fill=col)
    d.rounded_rectangle(P([(-104, -62)]) + P([(104, -34)]), radius=round(14 * k * S), fill=col)
    for s in (-1, 1):
        x0, x1 = sorted((s * 104, s * 58))
        d.rounded_rectangle(P([(x0, -52)]) + P([(x1, -8)]), radius=round(12 * k * S), fill=col)
        x0, x1 = sorted((s * 40, s * 22))
        d.rectangle(P([(x0, -36)]) + P([(x1, -14)]), fill=col)
    paper = (233, 222, 196, 255)
    d.ellipse(P([(-34, -10)]) + P([(34, 58)]), fill=paper)
    for a in range(10):
        t = math.radians(-60 + a * 30)
        x, y = 24 * math.cos(t), 24 + 24 * math.sin(t)
        d.ellipse(P([(x - 5, y - 5)]) + P([(x + 5, y + 5)]), fill=col)
    d.ellipse(P([(-9, 15)]) + P([(9, 33)]), fill=col)


def cutting():
    """the torn newspaper cutting as an RGBA sprite"""
    rng = np.random.default_rng(5)
    w, h = PW * S, PH * S
    grain = Image.fromarray(rng.integers(0, 255, (h // 6, w // 6), np.uint8)).resize((w, h), Image.BICUBIC)
    g = np.asarray(grain, np.float32)[..., None] / 255 - 0.5
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    edge = np.minimum(np.minimum(x, w - x), np.minimum(y, h - y))[..., None] / (70 * S)
    a = np.array([236, 225, 200], np.float32) + 12 * g - 26 * np.clip(1 - edge, 0, 1)
    sp = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (w, h), 0)
    def side(p, q, n=46, amp=7):
        return [(p[0] + (q[0] - p[0]) * k / n + rng.uniform(-amp, amp) * S, p[1] + (q[1] - p[1]) * k / n + rng.uniform(-amp, amp) * S)
                for k in range(n)]
    e = 10 * S
    c = [(e, e), (w - e, e), (w - e, h - e), (e, h - e)]
    ImageDraw.Draw(m).polygon(side(c[0], c[1]) + side(c[1], c[2], 30) + side(c[2], c[3]) + side(c[3], c[0], 30), fill=255)
    d = ImageDraw.Draw(sp)
    d.rectangle([44 * S, 40 * S, (PW - 44) * S, (PH - 40) * S], outline=INK + (255,), width=4 * S)
    d.rectangle([54 * S, 50 * S, (PW - 54) * S, (PH - 50) * S], outline=INK + (255,), width=S)
    d.text((PW / 2 * S, 106 * S), "HEI ANAK-ANAK!", font=font(SERIF.format("Bold"), 80), fill=INK + (255,), anchor="mm")
    d.text((PW / 2 * S, 178 * S), "TELEPON SINTERKLAS LANGSUNG", font=font(SERIF.format("Bold"), 39), fill=INK + (255,), anchor="mm")
    phone_icon(d, PW / 2, 298, 1.12, INK + (255,))
    for s in (-1, 1):                             # two rules beside the phone
        for k in range(3):
            x0, x1 = PW / 2 + s * 150, PW / 2 + s * 330
            d.line([(x0 * S, (270 + 26 * k) * S), (x1 * S, (270 + 26 * k) * S)], fill=(120, 108, 90, 255), width=3 * S)
    d.text((RING[0] * S, RING[1] * S), "pastikan nomornya benar, ya", font=font(SERIF.format("BoldItalic"), 46), fill=INK + (255,), anchor="mm")
    sp.putalpha(m)
    return sp


def skema_iklan():
    """1,53 s in the plan: clip 1,9 s"""
    n = round(1.9 * FPS)
    bg = Image.open("img/H2.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(16)).point(lambda v: v * 38 // 100)
    cut = cutting()
    sh = Image.new("RGBA", (cut.width + 80 * S, cut.height + 80 * S), (0, 0, 0, 0))
    a = Image.new("L", sh.size, 0)
    a.paste(cut.getchannel("A"), (40 * S, 40 * S))
    sh.putalpha(a.resize((sh.width // 4, sh.height // 4)).filter(ImageFilter.GaussianBlur(9)).resize(sh.size).point(lambda v: v * 6 // 10))
    ang = -2.5
    cut, sh = (i.rotate(ang, expand=True, resample=Image.BICUBIC) for i in (cut, sh))
    CX, CY = 540, 920
    r = math.radians(ang)
    def at(x, y):                                 # a point of the cutting -> the frame
        x, y = x - PW / 2, y - PH / 2
        return CX + x * math.cos(r) + y * math.sin(r), CY - x * math.sin(r) + y * math.cos(r)
    dot = dot_sprite(15)
    ring = [at(RING[0] + (RING[2] + 4 * math.sin(3 * q)) * math.cos(q), RING[1] + (RING[3] + 3 * math.cos(2 * q)) * math.sin(q))
            for q in np.linspace(math.pi, 3 * math.pi + 0.35, 110)]
    T_DROP, T_LAND, T_END = 0.34, 0.63, 1.02
    frames = []
    for i in range(n):
        t = i / FPS
        z = 1.0 + 0.05 * t / 1.9
        im = bg.convert("RGBA")
        lay = layer()
        p = pop(t + 0.06, 0.0, 0.26)
        put(lay, sh, CX, CY + 14, min(p, 1) * 0.9, 0.8 + 0.2 * p)
        put(lay, cut, CX, CY, min(p * 2, 1), 0.8 + 0.2 * p)
        u = ramp(t, T_LAND, T_END)
        if u > 0:
            k = max(2, round(u * len(ring)))
            ImageDraw.Draw(lay).line([(x * S, y * S) for x, y in ring[:k]], fill=RED + (255,), width=8 * S, joint="curve")
        if T_DROP <= t:
            if t < T_LAND:
                drop(lay, t, T_DROP, T_LAND, *ring[0], dot)
            else:
                put(lay, dot, *ring[max(0, min(len(ring), round(u * len(ring))) - 1)], 1 - ramp(t, T_END + 0.05, T_END + 0.2))
        im.alpha_composite(down(lay))
        frames.append(push(im.convert("RGB"), z))
    return frames


# ---------- kartu ----------
KW, KH = 900, 540


def board():
    """an edge-lit dark glass card with a faint grid"""
    sp = Image.new("RGBA", ((KW + 60) * S, (KH + 60) * S), (0, 0, 0, 0))
    g = Image.new("RGBA", sp.size, (90, 180, 255, 0))
    ImageDraw.Draw(g).rounded_rectangle([24 * S, 24 * S, (KW + 36) * S, (KH + 36) * S], radius=34 * S, fill=(90, 180, 255, 190))
    sp.alpha_composite(g.resize((g.width // 4, g.height // 4)).filter(ImageFilter.GaussianBlur(8)).resize(g.size))
    d = ImageDraw.Draw(sp)
    box = [30 * S, 30 * S, (KW + 30) * S - 1, (KH + 30) * S - 1]
    d.rounded_rectangle(box, radius=30 * S, fill=(8, 24, 52, 255), outline=(130, 200, 255, 255), width=3 * S)
    gr = Image.new("RGBA", sp.size, (0, 0, 0, 0))
    dg = ImageDraw.Draw(gr)
    for x in range(30 + 75, KW + 30, 75):
        dg.line([(x * S, 34 * S), (x * S, (KH + 26) * S)], fill=(130, 200, 255, 24), width=S)
    for y in range(30 + 67, KH + 30, 67):
        dg.line([(34 * S, y * S), ((KW + 26) * S, y * S)], fill=(130, 200, 255, 24), width=S)
    sp.alpha_composite(gr)
    d.text((72 * S, 78 * S), "71 TAHUN KEMUDIAN", font=font(BOLD, 42), fill=YELLOW + (255,), anchor="lm")
    d.rounded_rectangle([(KW - 142) * S, 50 * S, (KW + 2) * S, 106 * S], radius=28 * S, fill=RED + (255,))
    d.text(((KW - 70) * S, 78 * S), "SIMPAN", font=font(BOLD, 28), fill=WHITE + (255,), anchor="mm")
    return sp


def skema_kartu():
    """2,43 s in the plan: clip 2,8 s"""
    n = round(2.8 * FPS)
    vid = vstream("clips/119507v.mp4", 0, n, 0, W, H)
    base = board()
    X0, Y0 = 540 - KW / 2 - 30, 920 - KH / 2 - 30           # the sprite's corner in the frame
    row = Image.new("RGBA", (KW * S, 230 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(row)
    d.line([(42 * S, 8 * S), ((KW - 42) * S, 8 * S)], fill=(130, 200, 255, 150), width=2 * S)
    d.text((KW / 2 * S, 72 * S), "24 Des 18.00 – 25 Des 14.00 WIB", font=font(BOLD, 47), fill=WHITE + (255,), anchor="mm")
    d.text((KW / 2 * S, 148 * S), "peta gratis: noradsanta.org", font=font(BOLD, 40), fill=(150, 210, 255, 255), anchor="mm")
    T_CARD, T_ROW = 0.42, 0.78
    frames = []
    for i in range(n):
        t = i / FPS
        k = 1.0 - 0.6 * ramp(t, T_CARD - 0.08, T_CARD + 0.2)
        im = Image.fromarray((np.asarray(vid[i], np.float32) * k).astype(np.uint8)).convert("RGBA")
        p = pop(t, T_CARD, 0.26)
        if p > 0:
            lay = layer()
            sp = base.copy()
            v = int(430000 * ramp(t, T_CARD, T_ROW + 0.1) / 1000) * 1000
            txt = f"{v:,}".replace(",", ".") + ("+" if v >= 430000 else "")
            dd = ImageDraw.Draw(sp)
            dd.text(((KW / 2 + 30) * S, 192 * S), txt, font=font(BOLD, 128), fill=WHITE + (255,), anchor="mm")
            dd.text(((KW / 2 + 30) * S, 282 * S), "telepon masuk tahun lalu", font=font(MED, 38), fill=(200, 215, 235, 255), anchor="mm")
            put(lay, sp, 540, 920, min(p * 2, 1), 0.8 + 0.2 * p)
            put(lay, row, 540, Y0 + 30 + 318 + 115 + 16 * (1 - ramp(t, T_ROW, T_ROW + 0.2)), ramp(t, T_ROW, T_ROW + 0.2))
            im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- chat ----------
def bubble(text, col, tcol, size=46, tail="r", heart=False, italic=False):
    f = font("/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf" if italic else MED, size)
    b = f.getbbox(text)
    hw = 64 if heart else 0
    w, h = (b[2] - b[0]) // S + 68 + hw, 96
    sp = Image.new("RGBA", ((w + 30) * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    x0 = 0 if tail == "r" else 30
    d.rounded_rectangle([x0 * S, 0, (x0 + w) * S, h * S - 1], radius=30 * S, fill=col + (255,))
    if tail == "r":
        d.polygon([((w - 30) * S, (h - 34) * S), ((w + 22) * S, h * S - 1), ((w - 40) * S, h * S - 1)], fill=col + (255,))
    else:
        d.polygon([(60 * S, (h - 34) * S), (8 * S, h * S - 1), (70 * S, h * S - 1)], fill=col + (255,))
    d.text(((x0 + 32) * S, h / 2 * S), text, font=f, fill=tcol + (255,), anchor="lm")
    if heart:
        k, cx, cy = 1.25 * S, (x0 + w - 62) * S, (h / 2 - 1) * S
        pts = [(cx + 16 * math.sin(q) ** 3 * k, cy - (13 * math.cos(q) - 5 * math.cos(2 * q) - 2 * math.cos(3 * q) - math.cos(4 * q)) * k)
               for q in np.linspace(0, 2 * math.pi, 80)]
        d.polygon(pts, fill=RED + (255,))
    return sp


def skema_chat():
    """1,97 s in the plan: clip 2,3 s"""
    n = round(2.3 * FPS)
    bg = gradient((44, 38, 84), (16, 14, 36))
    CW, CH = 900, 540
    card = Image.new("RGBA", (CW * S, CH * S), (0, 0, 0, 0))
    m = Image.new("L", card.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, CW * S - 1, CH * S - 1], radius=34 * S, fill=255)
    body = Image.new("RGBA", card.size, (240, 239, 246, 255))
    d = ImageDraw.Draw(body)
    d.rectangle([0, 0, CW * S, 116 * S], fill=(78, 70, 150, 255))
    d.ellipse([32 * S, 18 * S, 112 * S, 98 * S], fill=(255, 212, 120, 255))
    d.polygon([(48 * S, 58 * S), (72 * S, 34 * S), (96 * S, 58 * S)], fill=(78, 70, 150, 255))         # a small house
    d.rectangle([54 * S, 56 * S, 90 * S, 80 * S], fill=(78, 70, 150, 255))
    d.rectangle([67 * S, 64 * S, 77 * S, 80 * S], fill=(255, 212, 120, 255))
    d.text((136 * S, 42 * S), "KELUARGA BESAR", font=font(BOLD, 40), fill=WHITE + (255,), anchor="lm")
    d.text((136 * S, 84 * S), "48 anggota", font=font(MED, 28), fill=(214, 210, 245, 255), anchor="lm")
    card.paste(body, (0, 0), m)
    love = bubble("Sayang, aku kangen", (196, 222, 255), INK, heart=True)
    gone = bubble("Pesan ini telah dihapus", (222, 222, 232), (120, 118, 134), size=42, italic=True)
    typ = [bubble("Pakde sedang mengetik" + "." * k, (255, 255, 255), (70, 66, 90), size=42, tail="l") for k in (1, 2, 3)]
    stamp = stamp_sprite("TELAT!", RED, 92, -8, 3, wear=0.2)
    CX, CY = 540, 920
    T1, T2, T3, T4 = 0.30, 0.80, 1.30, 1.66
    frames = []
    for i in range(n):
        t = i / FPS
        im = bg.convert("RGBA")
        lay = layer()
        p = pop(t + 0.08, 0.0, 0.26)
        put(lay, card, CX, CY, min(p * 2, 1), 0.85 + 0.15 * p)
        right = CX + CW / 2 - 14
        q = pop(t, T1, 0.24)
        g = ramp(t, T3, T3 + 0.1)
        if q > 0:
            put(lay, love, right - love.width / S / 2, 842, min(q * 2, 1) * (1 - g), 0.8 + 0.2 * q)
            put(lay, gone, right - gone.width / S / 2, 842, g)
        q = pop(t, T2, 0.24)
        if q > 0:
            sp = typ[int(t * 5) % 3]
            put(lay, sp, CX - CW / 2 + 14 + typ[2].width / S / 2 - (typ[2].width - sp.width) / S / 2, 1048, min(q * 2, 1), 0.8 + 0.2 * q)
        slam(lay, stamp, 786, 1118, t, T4)
        im.alpha_composite(down(lay))
        dx, dy = shake(t, [T4 + 0.13])
        frames.append(push(im.convert("RGB"), 1.02 + 0.02 * t / 2.3, dx, dy))
    return frames


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    fns = {"iklan": skema_iklan, "kartu": skema_kartu, "chat": skema_chat}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
