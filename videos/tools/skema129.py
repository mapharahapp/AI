"""Schematic animations for Titik Heran #129 (the RT comes from the tonarigumi the Japanese occupation set up across Java
in 1944: groups of 10-20 households that met every 35 days, handed out ration coupons and reported on residents; the
groups went on after the surrender and became the RT; in Japan itself the tonarigumi were banned in 1947), run in the
episode work dir after prep129.py. No rising-sun flag, military emblem or soldier: Japan shows only as a seal and a map.
skema_cap: an old ledger (Pixabay 2553104, real, blurred and darkened) under a yellowed paper card with typed "1944" and
  grey lines of writing; a round red seal 隣組 (tonarigumi; IPAGothic) slams onto it on "Jepang", "隣組 = tonarigumi"
  typed under it.
skema_jawa: the 1944 notice board scene (H1, ilustrasi) blurred and darkened under a map card of Java; the account's red
  dot falls on Java on "Jawa", "JAWA · 1944" under it. The map is Natural Earth (ne_50m_land.geojson,
  ne_50m_admin_0_countries.geojson) in GEO (default /home/user/work/geo), see skema124.py.
skema_hari: the night meeting (H2, ilustrasi) darkened under a calendar of 35 days that fill in one by one; day 35 turns
  yellow with a red ring on "lima".
skema_rt: Jakarta rooftops today (Pixabay 211414, real, vertical); the red 隣組 seal shrinks away and a green RT signboard
  "RT 05 / RW 03" pops in on "Rukun".
skema_larang: the Tokyo neighbourhood board taken down (H5b, ilustrasi) with the faded 隣組 seal on its sheet; a red
  "DILARANG" stamp slams over it on "dilarang".
skema_grup: thumbs on a phone (Pixabay 9490, real), darkened; a plain chat card "Grup RT 05" (no WhatsApp logo) with the
  message "Bapak/Ibu, iuran bulan ini ya" pops in on "grup", its red "99+" badge pulses on "RT".
Everything sits between the title (y < 760) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 129 plan`
(cap: padahal 0.04, jabatannya 0.72, warisan 1.33, tentara 1.98, Jepang 2.25, the shot runs 2,90 s;
jawa: tonarigumi 0.04, di 0.69, Jawa 0.81, the shot runs 1,37 s;
hari: Kumpul 0.03, tiap 0.53, tiga 0.83, puluh 1.14, lima 1.36, hari 1.59, the shot runs 1,97 s;
rt: jadi 0.05, Rukun 0.28, Tetangga 0.51, the shot runs 1,37 s;
larang: dilarang 0.04, tahun 0.65, tujuh 1.87, the shot runs 2,60 s;
grup: sampai 0.05, grup 0.24, WA 0.47, RT 0.93, the shot runs 1,50 s).
usage: python3 skema129.py [cap] [jawa] [hari] [rt] [larang] [grup] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, BOLD, MED, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite
from skema35 import sheet
from skema94 import push, stamp_sprite, slam, shake
from skema124 import vstream, map_card, dot_sprite, drop, ring_sprite, RED
from skema126 import still
from skema127 import dark
from prep107 import cover

CJK = "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"
SEAL = (200, 30, 30)
PAPER, INK = (232, 220, 184), (52, 44, 34)
JAWA = (110.4, -7.3)


def worn(sp, seed, wear):
    """speckled holes in a sprite's alpha, like a rubber stamp's ink"""
    rng = np.random.default_rng(seed)
    nz = rng.random((sp.height // (3 * S) + 1, sp.width // (3 * S) + 1)).astype(np.float32)
    nz = np.asarray(Image.fromarray((nz * 255).astype(np.uint8)).resize(sp.size, Image.BILINEAR), np.float32) / 255
    al = np.asarray(sp.getchannel("A"), np.float32) * np.clip(1 - wear + 2 * wear * nz, 0, 1) * 0.95
    sp.putalpha(Image.fromarray(al.astype(np.uint8)))
    return sp


def seal_sprite(r=110, rot=-8, seed=7, wear=0.3):
    """a round red seal with 隣組 stacked in its middle, at 2x"""
    size = (2 * r + 30) * S
    sp = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    c = size / 2
    d.ellipse([c - r * S, c - r * S, c + r * S, c + r * S], outline=SEAL + (255,), width=10 * S)
    q = (r - 18) * S
    d.ellipse([c - q, c - q, c + q, c + q], outline=SEAL + (255,), width=3 * S)
    f = ImageFont.truetype(CJK, int(0.62 * r) * S)
    d.text((c, c - 0.34 * r * S), "隣", font=f, fill=SEAL + (255,), anchor="mm")
    d.text((c, c + 0.34 * r * S), "組", font=f, fill=SEAL + (255,), anchor="mm")
    return worn(sp, seed, wear).rotate(rot, resample=Image.BICUBIC, expand=True)


def paper_card(w=820, h=440, seed=3):
    """a yellowed sheet with typed "1944" and grey lines of writing, at 2x"""
    rng = np.random.default_rng(seed)
    sp = Image.new("RGBA", ((w + 40) * S, (h + 40) * S), (0, 0, 0, 0))
    sh = Image.new("RGBA", sp.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([26 * S, 30 * S, (w + 26) * S, (h + 30) * S], fill=(0, 0, 0, 150))
    sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10 * S)))
    pa = Image.new("RGBA", (w * S, h * S), PAPER + (255,))
    nz = rng.normal(0, 9, (h // 4 + 1, w // 4 + 1)).astype(np.float32)
    nz = np.asarray(Image.fromarray(np.clip(128 + nz, 0, 255).astype(np.uint8)).resize(pa.size, Image.BILINEAR), np.float32) - 128
    a = np.asarray(pa, np.float32).copy()
    a[..., :3] = np.clip(a[..., :3] + nz[..., None], 0, 255)
    pa = Image.fromarray(a.astype(np.uint8))
    d = ImageDraw.Draw(pa)
    f = ImageFont.truetype(BOLD, 46 * S)
    d.text((44 * S, 34 * S), "1944", font=f, fill=INK + (235,))
    for k in range(6):                                   # lines of writing, too faint and rough to read
        y = (128 + 48 * k) * S
        x1 = (w - 60 - rng.integers(0, 240)) * S
        x = 44 * S
        while x < x1:
            seg = int(rng.integers(30, 110)) * S
            d.line([(x, y), (min(x + seg, x1), y + int(rng.integers(-2, 3)) * S)], fill=(110, 100, 84, 190), width=5 * S)
            x += seg + int(rng.integers(12, 26)) * S
    sp.alpha_composite(pa, (20 * S, 20 * S))
    return sp


def cjk_tag(cjk, rest, size, col=WHITE, shadow=True):
    """a label: CJK characters (IPAGothic) followed by Latin text (Inter), with a soft shadow or none, at 2x"""
    fc, fl = ImageFont.truetype(CJK, size * S), ImageFont.truetype(BOLD, size * S)
    wc, wl = fc.getlength(cjk), fl.getlength(rest)
    m = 24 * S
    w, h = int(wc + wl) + 2 * m, int(size * 1.5) * S + 2 * m
    sh, tx = Image.new("RGBA", (w, h), (0, 0, 0, 0)), Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for d, off, col in ((ImageDraw.Draw(sh), (2 * S, 3 * S), (0, 0, 0, 200)), (ImageDraw.Draw(tx), (0, 0), col + (255,))):
        d.text((m + off[0], h / 2 + off[1]), cjk, font=fc, fill=col, anchor="lm")
        d.text((m + wc + off[0], h / 2 + off[1]), rest, font=fl, fill=col, anchor="lm")
    if not shadow:
        return tx
    sh = sh.filter(ImageFilter.GaussianBlur(5 * S))
    sh.alpha_composite(tx)
    return sh


# ---------- cap ----------
def skema_cap(times=None):
    """2,90 s in the plan: clip 3,2 s"""
    n = round(3.2 * FPS)
    bg = dark(cover(Image.open("img/2553104.jpg").convert("RGB"), None, 0.5).filter(ImageFilter.GaussianBlur(10)), 0.45)
    card, seal = paper_card(), seal_sprite()
    tag = cjk_tag("隣組", " = tonarigumi", 32, INK, shadow=False)
    T_CARD, T_SEAL = 0.0, 2.17                            # the seal lands on "Jepang"
    frames = []
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [T_SEAL + 0.13])
        im = push(bg, 1.0 + 0.04 * t / 3.2, dx, dy).convert("RGBA")
        lay = layer()
        pc = pop(t, T_CARD, 0.3)
        put(lay, card, 540 + dx, 945 + dy, min(pc * 1.5, 1), 0.7 + 0.3 * pc)
        slam(lay, seal, 760 + dx, 985 + dy, t, T_SEAL)
        put(lay, tag, 760 + dx, 1128 + dy, ramp(t, T_SEAL + 0.3, T_SEAL + 0.45))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- jawa ----------
def skema_jawa(times=None):
    """1,37 s in the plan: clip 1,7 s"""
    n = round(1.7 * FPS)
    bg = dark(Image.open("img/H1.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(14)), 0.42)
    CW, CH, LON, LAT, K = 760, 400, 110.4, -7.2, 64.0
    card, (bx, by) = map_card(CW, CH, LON, LAT, K, (103, -11, 118, -3), hi={"Indonesia"}, pin=JAWA)
    CX, CY = 540, 960
    label = text_sprite([("JAWA · 1944", 40, WHITE, True)])
    dot = dot_sprite(16)
    T_DROP, T_LAND = 0.42, 0.78                           # the dot lands on "Jawa"
    x, y = CX + bx, CY + by
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.03 * t / 1.7).convert("RGBA")
        lay = layer()
        pc = pop(t, 0.0, 0.28)
        put(lay, card, CX, CY, min(pc * 1.5, 1), 0.6 + 0.4 * pc)
        drop(lay, t, T_DROP, T_LAND, x, y, dot, ripples=(1.25,))
        put(lay, label, CX, CY + CH / 2 - 44, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- hari ----------
def cell_sprite(num, state):
    """a calendar day: state 0 not yet (dark), 1 passed (white), 2 the 35th (yellow), at 2x"""
    c = 86
    sp = Image.new("RGBA", (c * S, c * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    fill = {0: (20, 24, 34, 170), 1: (245, 242, 232, 235), 2: YELLOW + (255,)}[state]
    d.rounded_rectangle([0, 0, c * S - 1, c * S - 1], radius=12 * S, fill=fill,
                        outline=(255, 255, 255, 120 if state == 0 else 255), width=2 * S)
    f = ImageFont.truetype(BOLD, 34 * S)
    d.text((c * S / 2, c * S / 2), str(num), font=f, fill=(200, 200, 200, 230) if state == 0 else INK + (255,), anchor="mm")
    return sp


def skema_hari(times=None):
    """1,97 s in the plan: clip 2,3 s"""
    n = round(2.3 * FPS)
    bg = dark(Image.open("img/H2.jpg").convert("RGB"), 0.42)
    cells = {(k, s): cell_sprite(k, s) for k in range(1, 36) for s in (0, 1)}
    last = cell_sprite(35, 2)
    C, G = 86, 10
    X0, Y0 = 540 - (7 * C + 6 * G) / 2 + C / 2, 960 - (5 * C + 4 * G) / 2 + C / 2
    T0, T1, T_35 = 0.12, 1.30, 1.36                      # the days fill in; day 35 lights up on "lima"
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.04 * t / 2.3).convert("RGBA")
        lay = layer()
        done = int(35 * ramp(t, T0, T1)) if t < T1 else 35
        a = ramp(t, 0.0, 0.12)
        for k in range(1, 36):
            x, y = X0 + ((k - 1) % 7) * (C + G), Y0 + ((k - 1) // 7) * (C + G)
            if k == 35 and t >= T_35:
                put(lay, last, x, y, 1.0, 1.0 + 0.25 * (1 - ramp(t, T_35, T_35 + 0.25)))
                v = ramp(t, T_35, T_35 + 0.7)
                put(lay, ring_sprite(round(54 + 30 * v)), x, y, 1 - 0.6 * v)
            else:
                put(lay, cells[(k, 1 if k <= done else 0)], x, y, a)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- rt ----------
def sign_sprite():
    """a green RT/RW signboard on a short post, at 2x"""
    w, h = 440, 250
    sp = Image.new("RGBA", ((w + 40) * S, (h + 130) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    cx = (w + 40) * S // 2
    d.rectangle([cx - 12 * S, (h + 10) * S, cx + 12 * S, (h + 130) * S], fill=(90, 96, 104, 255))
    sh = Image.new("RGBA", sp.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([26 * S, 28 * S, (w + 26) * S, (h + 28) * S], radius=16 * S, fill=(0, 0, 0, 160))
    sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8 * S)))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([20 * S, 20 * S, (w + 20) * S, (h + 20) * S], radius=16 * S, fill=(22, 110, 64, 255),
                        outline=WHITE + (255,), width=7 * S)
    fb, fm = ImageFont.truetype(BOLD, 104 * S), ImageFont.truetype(BOLD, 62 * S)
    d.text((cx, 20 * S + 92 * S), "RT 05", font=fb, fill=WHITE + (255,), anchor="mm")
    d.text((cx, 20 * S + 196 * S), "RW 03", font=fm, fill=WHITE + (255,), anchor="mm")
    return sp


def skema_rt(times=None):
    """1,37 s in the plan: clip 1,7 s"""
    n = round(1.7 * FPS)
    bgs = vstream("clips/211414.mp4", 2.0, n, 0, 720, 1280, k=0.85)
    seal, sign = seal_sprite(100, seed=7, wear=0.3), sign_sprite()
    T_SW = 0.26                                            # the seal gives way to the sign on "Rukun"
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bgs[i], 1.0 + 0.04 * t / 1.7).convert("RGBA")
        lay = layer()
        u = ramp(t, T_SW - 0.12, T_SW + 0.08)
        put(lay, seal, 540, 960, 1 - u, 1.0 - 0.6 * u)
        pc = pop(t, T_SW, 0.3)
        put(lay, sign, 540, 1010, min(pc * 1.5, 1), pc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- larang ----------
def skema_larang(times=None):
    """2,60 s in the plan: clip 2,9 s"""
    n = round(2.9 * FPS)
    bg = Image.open("img/H5b.jpg").convert("RGBA")
    old = seal_sprite(105, rot=6, seed=11, wear=0.5)
    old.putalpha(old.getchannel("A").point(lambda v: int(v * 0.8)))
    lay0 = layer()
    put(lay0, old, 600, 840)
    bg.alpha_composite(down(lay0))                          # the faded seal is part of the sheet
    st = stamp_sprite("DILARANG", RED, 118, 9, 47, wear=0.28)
    T_ST = 0.10                                            # slams just after "dilarang"
    frames = []
    for i in range(n):
        t = i / FPS
        dx, dy = shake(t, [T_ST + 0.13])
        im = push(bg.convert("RGB"), 1.0 + 0.05 * t / 2.9, dx, dy).convert("RGBA")
        lay = layer()
        slam(lay, st, 545, 990, t, T_ST)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- grup ----------
def chat_sprite(badge_scale=1.0):
    """a plain chat card: green header "Grup RT 05" with a red "99+" badge, one message bubble; no app logo; at 2x"""
    w, h = 780, 300
    sp = Image.new("RGBA", ((w + 60) * S, (h + 70) * S), (0, 0, 0, 0))
    sh = Image.new("RGBA", sp.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([36 * S, 44 * S, (w + 36) * S, (h + 44) * S], radius=26 * S, fill=(0, 0, 0, 170))
    sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12 * S)))
    d = ImageDraw.Draw(sp)
    o = 30 * S
    d.rounded_rectangle([o, o, o + w * S, o + h * S], radius=26 * S, fill=(236, 229, 221, 255))
    d.rounded_rectangle([o, o, o + w * S, o + 110 * S], radius=26 * S, fill=(18, 128, 96, 255))
    d.rectangle([o, o + 80 * S, o + w * S, o + 110 * S], fill=(18, 128, 96, 255))
    r = 34 * S
    d.ellipse([o + 26 * S, o + 21 * S, o + 26 * S + 2 * r, o + 21 * S + 2 * r], fill=(200, 230, 214, 255))
    fh = ImageFont.truetype(BOLD, 44 * S)
    d.text((o + 26 * S + r, o + 21 * S + r), "RT", font=ImageFont.truetype(BOLD, 26 * S), fill=(18, 128, 96, 255), anchor="mm")
    d.text((o + 118 * S, o + 55 * S), "Grup RT 05", font=fh, fill=WHITE + (255,), anchor="lm")
    d.rounded_rectangle([o + 26 * S, o + 140 * S, o + 640 * S, o + 262 * S], radius=20 * S, fill=(214, 246, 200, 255))
    fm, fs = ImageFont.truetype(MED, 36 * S), ImageFont.truetype(MED, 26 * S)
    d.text((o + 52 * S, o + 182 * S), "Bapak/Ibu, iuran", font=fm, fill=(30, 36, 34, 255), anchor="lm")
    d.text((o + 52 * S, o + 226 * S), "bulan ini ya", font=fm, fill=(30, 36, 34, 255), anchor="lm")
    d.text((o + 620 * S, o + 246 * S), "19.30", font=fs, fill=(110, 120, 116, 255), anchor="rm")
    return sp


def badge99():
    sp = Image.new("RGBA", (150 * S, 90 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([4 * S, 4 * S, 146 * S, 86 * S], radius=41 * S, fill=RED + (255,), outline=WHITE + (255,), width=5 * S)
    d.text((75 * S, 46 * S), "99+", font=ImageFont.truetype(BOLD, 46 * S), fill=WHITE + (255,), anchor="mm")
    return sp


def skema_grup(times=None):
    """1,50 s in the plan: clip 1,8 s"""
    n = round(1.8 * FPS)
    bgs = vstream("clips/9490.mp4", 1.0, n, 787, 608, 1080, k=0.55)
    card, b99 = chat_sprite(), badge99()
    T_CARD, T_99 = 0.18, 0.90                             # the card on "grup", the badge pulses on "RT"
    CX, CY = 540, 965
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bgs[i], 1.0 + 0.04 * t / 1.8).convert("RGBA")
        lay = layer()
        pc = pop(t, T_CARD, 0.3)
        put(lay, card, CX, CY, min(pc * 1.5, 1), pc)
        if t >= T_CARD + 0.15:
            k = 1.0 + (0.3 * math.sin(min((t - T_99) / 0.35, 1) * math.pi) if t >= T_99 else 0)
            put(lay, b99, CX + 360, CY - 150, ramp(t, T_CARD + 0.15, T_CARD + 0.3), k)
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
    fns = {"cap": skema_cap, "jawa": skema_jawa, "hari": skema_hari, "rt": skema_rt, "larang": skema_larang,
           "grup": skema_grup}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
