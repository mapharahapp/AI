"""Schematic animations for Titik Heran #131 (laron round the house lamp after rain: Fabian et al., Nature Communications
15:689, 2024, Imperial College London, filmed night-flying insects with high-speed cameras, in the lab and in the field
in Monteverde, Costa Rica: they keep their back toward the brightest part of the view (the dorsal light response),
which in nature is the sky, so round a lamp they orbit it, pitch up and stall, or flip upside down and fall; they are
trapped, not drawn to the light. The study filmed moths, dragonflies and other night insects, not termites), run in
the episode work dir.
skema_kosta: a red dragonfly taking off in slow motion (Pixabay 27452, real stock footage, not footage of the study)
  with a small map card of Central America; Costa Rica is lit and the account's red dot falls on Monteverde, "KOSTA
  RIKA" under it. The map is Natural Earth (ne_50m_land.geojson, ne_50m_admin_0_countries.geojson,
  github.com/nvkelso/natural-earth-vector, folder geojson/) in GEO (default /home/user/work/geo).
skema_balik: a drawn laron flies over a drawn hanging bulb; a yellow arrow marks its back; over the bulb it rolls belly
  up (back to the light), then tumbles down past the bulb on "jatuh".
skema_punggung: the laron in side view under a night sky (lighter above, dark ground below, a crescent moon); the
  arrow from its back points up to the sky, chip "punggung -> langit".
skema_gerak: the bulb; the laron comes in, its back turns to the bulb ("lampu dikira langit"), it loops round the bulb
  with its back always to it (chip BERPUTAR), then leaves the loop nose up, climbs, slows and drops (chip MOGOK).
  The drawn insect and the paths are schematic: the three behaviours come from the paper, their shapes do not.
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 131 plan`
(kosta: Kamera 0.04, super 0.42, cepat 0.74, menangkap 1.13, serangga 1.53, malam 1.84, terbang 2.08, the shot runs
2,37 s; balik: terbalik 0.03, lalu 0.93, jatuh 1.13, the shot runs 1,87 s; punggung: di 0.03, alam 0.24, itu 0.77,
langit 1.16, the shot runs 1,43 s; gerak: Lampu 0.03, dikira 0.55, langit 0.94, mereka 1.35, berputar-putar 1.67,
mendongak 2.90, sampai 3.65, mogok 3.96, the shot runs 4,43 s).
usage: python3 skema131.py [kosta] [balik] [punggung] [gerak] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite, dashed
from skema35 import sheet
from skema94 import push
from skema120 import chip
from skema124 import vstream, map_card, dot_sprite, drop, RED

MONTEVERDE = (-84.82, 10.30)
TAN, BROWN, DARK = (210, 165, 100), (175, 120, 62), (95, 60, 28)
C = 130                          # the insect's canvas is 2C x 2C (1x), the insect centred, before scaling by Z
Z = 1.7                          # the drawn insect is scaled up by Z


# ---------- drawn pieces ----------
def insect(t):
    """a laron (winged termite) in side view facing right, back up, wings beating with time t; RGBA at 2x"""
    sp = Image.new("RGBA", (2 * C * S, 2 * C * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    P = lambda x, y: ((C + x) * S, (C + y) * S)
    flap = math.sin(t * 2 * math.pi * 7.5)
    for k, (a0, col) in enumerate([(-24, (255, 255, 255, 95)), (-10, (255, 255, 255, 140))]):
        a = math.radians(a0 + 16 * flap)          # wing angle above the body's line, pointing back
        wing = Image.new("RGBA", sp.size, (0, 0, 0, 0))
        dw = ImageDraw.Draw(wing)
        L, Wd = 118, 15
        pts = []
        for j in range(40):
            s = j / 39 * 2 * math.pi
            u, v = L / 2 * (1 - math.cos(s)), Wd * math.sin(s)         # along the wing, across it
            x = -u * math.cos(a) + v * math.sin(a)
            y = -u * math.sin(a) - v * math.cos(a)
            pts.append(P(x + 4, y - 8))
        dw.polygon(pts, fill=col, outline=(255, 255, 255, 210))
        sp.alpha_composite(wing)
    d.ellipse([*P(-66, -13), *P(-6, 15)], fill=TAN + (255,), outline=DARK + (255,), width=2 * S)       # abdomen
    for x in (-52, -40, -28):                                                                         # segments
        d.arc([*P(x - 6, -12), *P(x + 6, 14)], 300, 60, fill=BROWN + (255,), width=2 * S)
    d.ellipse([*P(-14, -13), *P(18, 11)], fill=BROWN + (255,), outline=DARK + (255,), width=2 * S)    # thorax
    d.ellipse([*P(14, -15), *P(38, 7)], fill=DARK + (255,))                                          # head
    d.ellipse([*P(27, -10), *P(33, -4)], fill=(20, 12, 6, 255))                                      # eye
    for k in range(7):                                                                               # antenna
        x, y = 36 + 5 * k, -12 - 3.2 * k
        d.ellipse([*P(x - 2.6, y - 2.6), *P(x + 2.6, y + 2.6)], fill=DARK + (255,))
    for (x0, x1, y1) in ((-6, -14, 26), (4, 4, 28), (12, 24, 25)):                                   # legs
        d.line([P(x0, 8), P((x0 + x1) / 2, 18), P(x1, y1)], fill=DARK + (255,), width=3 * S, joint="curve")
    return sp.resize((round(sp.width * Z), round(sp.height * Z)), Image.LANCZOS)


def pose(sp, theta=0.0, roll=1.0):
    """roll: the insect's height scaled by roll (negative = belly up, still facing the same way); theta: turned
    counter-clockwise by theta degrees"""
    if roll != 1.0:
        h = max(2, round(sp.height * abs(roll)))
        r = sp.resize((sp.width, h), Image.BICUBIC)
        if roll < 0:
            r = r.transpose(Image.FLIP_TOP_BOTTOM)
        out = Image.new("RGBA", sp.size, (0, 0, 0, 0))
        out.alpha_composite(r, (0, (sp.height - h) // 2))
        sp = out
    if theta:
        sp = sp.rotate(theta, resample=Image.BICUBIC)
    return sp


def theta_of(dx, dy):
    """the turn (degrees, counter-clockwise) that points the insect's back along (dx, dy) in screen coordinates"""
    return math.degrees(math.atan2(-dx, -dy))


def arrow(d, x, y, dx, dy, length, a=1.0, start=34 * Z):
    """a yellow arrow from the insect's back along (dx, dy)"""
    n = math.hypot(dx, dy) or 1
    dx, dy = dx / n, dy / n
    x0, y0 = x + dx * start, y + dy * start
    x1, y1 = x + dx * (start + length), y + dy * (start + length)
    col = YELLOW + (int(255 * a),)
    d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=col, width=8 * S)
    px, py = -dy, dx
    tip = (x1 + dx * 22, y1 + dy * 22)
    d.polygon([(tip[0] * S, tip[1] * S), ((x1 + px * 17) * S, (y1 + py * 17) * S), ((x1 - px * 17) * S, (y1 - py * 17) * S)],
              fill=col)


def bulb_sprite():
    """a hanging bulb: cord, screw base, warm glass; RGBA at 2x, the glass centre at the sprite's centre"""
    R = 62
    sp = Image.new("RGBA", (700 * S, 1000 * S), (0, 0, 0, 0))
    cx, cy = 350 * S, 500 * S
    g = glow_sprite(150, (255, 214, 140))
    sp.alpha_composite(g, (cx - g.width // 2, cy - g.height // 2))
    d = ImageDraw.Draw(sp)
    d.line([(cx, 0), (cx, cy - (R + 40) * S)], fill=(40, 40, 46, 255), width=5 * S)
    d.rounded_rectangle([cx - 26 * S, cy - (R + 46) * S, cx + 26 * S, cy - (R - 8) * S], radius=6 * S,
                        fill=(150, 150, 158, 255), outline=(90, 90, 98, 255), width=2 * S)
    for k in range(4):
        y = cy - (R + 38 - 10 * k) * S
        d.line([(cx - 26 * S, y), (cx + 26 * S, y + 4 * S)], fill=(105, 105, 112, 255), width=2 * S)
    d.ellipse([cx - R * S, cy - R * S, cx + R * S, cy + R * S], fill=(255, 238, 196, 255))
    d.ellipse([cx - (R - 18) * S, cy - (R - 18) * S, cx + (R - 18) * S, cy + (R - 18) * S], fill=(255, 252, 236, 255))
    return sp


def night(bx, by, warm=0.38):
    """a night background, darker at the bottom, warm light round the bulb at (bx, by)"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = (yy / H)[..., None]
    sky = np.array([14, 20, 40], np.float32) * (1 - v) + np.array([5, 7, 14], np.float32) * v
    r = np.exp(-((xx - bx) ** 2 + (yy - by) ** 2) / 430 ** 2)[..., None]
    sky = sky * (1 - warm * r) + np.array([120, 88, 48], np.float32) * warm * r
    return Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8))


# ---------- kosta ----------
PAN = [(0.0, 430), (0.6, 560), (1.4, 790), (1.9, 900), (2.3, 1040), (2.7, 1150)]   # crop x of 27452 from 9 s


def pan_frames(path, ss, n, keys):
    """n frames of a 1920x1080 clip from ss, a 608x1080 window panning along keys [(t, x0), ...] to follow the
    dragonfly, scaled to 1080x1920"""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", path, "-vf", f"fps={FPS}", "-frames:v", str(n),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = []
    for i in range(n):
        b = p.stdout.read(1920 * 1080 * 3)
        if len(b) < 1920 * 1080 * 3:
            break
        x0 = round(float(np.interp(i / FPS, [k for k, _ in keys], [x for _, x in keys])))
        full = Image.frombytes("RGB", (1920, 1080), b)
        out.append(full.crop((x0, 0, x0 + 608, 1080)).resize((W, H), Image.LANCZOS))
    p.stdout.close()
    p.wait()
    while len(out) < n:
        out.append(out[-1])
    return out


def skema_kosta(times=None):
    """2,37 s in the plan: clip 2,7 s; 27452 from 9 s: perched at first, it takes off near the word terbang; the
    window pans along with it"""
    n = round(2.7 * FPS)
    bgs = pan_frames("clips/27452.mp4", 9.0, n, PAN)
    card, (ox, oy) = map_card(340, 250, -84.6, 11.6, 20.0, (-95, 3, -74, 20), hi={"Costa Rica"}, pin=MONTEVERDE)
    CX, CY = 800, 805
    label = text_sprite([("KOSTA RIKA", 28, WHITE, True)])
    dot = dot_sprite(11)
    T_DROP, T_LAND = 0.12, 0.42
    frames = []
    for i in range(n):
        t = i / FPS
        im = bgs[i].convert("RGBA")
        lay = layer()
        pc = pop(t, 0.0, 0.28)
        put(lay, card, CX, CY, min(pc * 1.5, 1), 0.6 + 0.4 * pc)
        drop(lay, t, T_DROP, T_LAND, CX + ox, CY + oy, dot, ripples=(1.0,))
        put(lay, label, CX + ox, CY + oy + 36, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- balik ----------
def skema_balik(times=None):
    """1,87 s in the plan: clip 2,2 s"""
    n = round(2.2 * FPS)
    BX, BY = 540, 1075
    bg = night(BX, BY)
    bulb = bulb_sprite()
    T_ROLL0, T_ROLL1, T_FALL = 0.10, 0.70, 1.13
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.03 * t / 2.2).convert("RGBA")
        lay = layer()
        put(lay, bulb, BX, BY, 1.0, 1.0 + 0.03 * math.sin(t * 9))
        sp = insect(t)
        if t < T_FALL:
            u = ramp(t, 0.0, 0.85)
            x, y = 150 + (565 - 150) * u, 870 - 30 * math.sin(u * math.pi) + 6 * math.sin(t * 11)
            phi = math.pi * ramp(t, T_ROLL0, T_ROLL1)
            r = math.cos(phi)
            put(lay, pose(sp, 0.0, r if abs(r) > 0.06 else 0.06), x, y)
            if abs(r) > 0.25:
                arrow(ImageDraw.Draw(lay), x - 14 * Z, y, 0, -1 if r > 0 else 1, 80 * abs(r), a=min(1, abs(r) * 1.4))
        else:
            u = ramp(t, T_FALL, T_FALL + 0.75)
            x = 565 + 150 * u
            y = 870 + 520 * u * u
            spin = -400 * u
            a = 1 - ramp(t, T_FALL + 0.5, T_FALL + 0.85)
            put(lay, pose(sp, spin, -1.0), x, y, a)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- punggung ----------
def sky_ground():
    """night sky lighter above, dark ground below a soft horizon at y 1230, a crescent moon"""
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    v = np.clip(yy / 1230, 0, 1)[..., None]
    sky = np.array([70, 104, 168], np.float32) * (1 - v) ** 1.2 + np.array([22, 30, 58], np.float32) * (1 - (1 - v) ** 1.2)
    g = np.clip((yy - 1210) / 50, 0, 1)[..., None]
    img = sky * (1 - g) + np.array([10, 12, 10], np.float32) * g
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = layer()
    d = ImageDraw.Draw(lay)
    mx, my, r = 790, 790, 40
    d.ellipse([(mx - r) * S, (my - r) * S, (mx + r) * S, (my + r) * S], fill=(250, 244, 220, 255))
    d.ellipse([(mx - r + 16) * S, (my - r - 8) * S, (mx + r + 16) * S, (my + r - 8) * S], fill=(0, 0, 0, 0))
    rng = np.random.default_rng(131)
    for _ in range(60):
        x, y = rng.uniform(20, 1060), rng.uniform(20, 1150)
        s = rng.uniform(1.2, 2.6)
        d.ellipse([(x - s) * S, (y - s) * S, (x + s) * S, (y + s) * S], fill=(255, 255, 255, int(rng.uniform(80, 200))))
    glow = glow_sprite(70, (255, 246, 214))
    im.alpha_composite(down(lay))
    return im, glow, (mx, my)


def skema_punggung(times=None):
    """1,43 s in the plan: clip 1,8 s"""
    n = round(1.8 * FPS)
    bg, glow, (mx, my) = sky_ground()
    lab = chip([("punggung → langit", 42, WHITE, True)])
    sky_lab = text_sprite([("LANGIT", 40, YELLOW, True)])
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.03 * t / 1.8).convert("RGB").convert("RGBA")
        lay = layer()
        put(lay, glow, mx, my, 0.55)
        x, y = 470 + 60 * t / 1.8, 1015 + 6 * math.sin(t * 9)
        put(lay, insect(t), x, y)
        arrow(ImageDraw.Draw(lay), x - 14 * Z, y, 0, -1, 110 * ramp(t, 0.1, 0.45), a=ramp(t, 0.1, 0.2))
        put(lay, sky_lab, x - 14 * Z, y - 34 * Z - 110 - 60, ramp(t, 0.35, 0.5))
        pc = pop(t, 0.77, 0.28)
        put(lay, lab, 540, 1150, min(pc * 1.5, 1), pc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- gerak ----------
def skema_gerak(times=None):
    """4,43 s in the plan: clip 4,8 s"""
    n = round(4.8 * FPS)
    BX, BY, RX, RY = 540, 1010, 270, 160          # the loop is an ellipse round the bulb
    bg = night(BX, BY)
    bulb = bulb_sprite()
    c_put = chip([("BERPUTAR", 50, YELLOW, True)])
    c_mog = chip([("MOGOK", 50, YELLOW, True)])
    T_IN1, T_ORB1, T_CLIMB1, T_STALL = 1.30, 2.95, 3.90, 3.96
    LOOPS = 1.5
    # approach: a curve from the upper left into the loop's left point, heading down there
    ax0, ay0 = 70, 840
    lx, ly = BX - RX, BY
    ctrl = (lx - 40, ay0 - 10)
    approach = lambda s: ((1 - s) ** 2 * ax0 + 2 * (1 - s) * s * ctrl[0] + s * s * lx,
                          (1 - s) ** 2 * ay0 + 2 * (1 - s) * s * ctrl[1] + s * s * ly)
    trail = []
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.03 * t / 4.8).convert("RGBA")
        lay = layer()
        d = ImageDraw.Draw(lay)
        pb = pop(t, 0.0, 0.3)
        put(lay, bulb, BX, BY, min(pb * 1.5, 1), 0.7 + 0.3 * pb)
        a_arrow = 0.0
        tumble = 0.0
        alpha = 1.0
        if t < T_IN1:
            s = ramp(t, 0.0, T_IN1)
            x, y = approach(s)
            w = ramp(t, 0.45, 1.25)                               # "dikira langit": the back turns to the bulb
            tb = ((BX - x), (BY - y))
            nb = math.hypot(*tb)
            dx, dy = (1 - w) * 0 + w * tb[0] / nb, (1 - w) * -1 + w * tb[1] / nb
            a_arrow = ramp(t, 0.25, 0.45)
        elif t < T_ORB1:
            u = (t - T_IN1) / (T_ORB1 - T_IN1)
            ang = math.pi - 2 * math.pi * LOOPS * u
            x, y = BX + RX * math.cos(ang), BY + RY * math.sin(ang)
            dx, dy = -math.cos(ang) / RX, -math.sin(ang) / RY       # the inward normal: back to the bulb
            a_arrow = 1 - ramp(t, T_IN1, T_IN1 + 0.3)
        else:
            u = ramp(t, T_ORB1, T_CLIMB1)
            if t < T_STALL:
                x, y = BX + RX + 30 * u, BY - 230 * (1 - (1 - u) ** 2)
                dx, dy = BX - x, BY - y
            else:
                v = ramp(t, T_STALL, T_STALL + 0.7)
                x, y = BX + RX + 30 + 40 * v, BY - 230 + 330 * v * v
                dx, dy = BX - x, BY - y
                tumble = -260 * v
                alpha = 1 - ramp(t, T_STALL + 0.55, T_STALL + 0.8)
        if t >= T_IN1 - 0.05:
            trail.append((x, y))
        if len(trail) > 1:
            fade_t = 1 - ramp(t, T_STALL + 0.3, T_STALL + 0.8)
            dashed(d, trail, (255, 225, 0, int(150 * fade_t)), 4, dash=16, gap=12)
        put(lay, pose(insect(t), theta_of(dx, dy) + tumble), x, y, alpha)
        if a_arrow > 0.02:
            arrow(d, x, y, dx, dy, 70, a=a_arrow)
        p1 = pop(t, 1.67, 0.28)
        put(lay, c_put, 540, 735, min(p1 * 1.5, 1) * (1 - ramp(t, 3.75, 3.9)), p1)
        p2 = pop(t, T_STALL, 0.28)
        put(lay, c_mog, 540, 735, min(p2 * 1.5, 1), p2)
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
    fns = {"kosta": skema_kosta, "balik": skema_balik, "punggung": skema_punggung, "gerak": skema_gerak}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
