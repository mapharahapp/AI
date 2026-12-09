"""Schematic animations for Titik Heran #109 (Snowball, kakatua yang joget mengikuti irama), run in the episode work dir.
skema_tempo: a metronome; its arm swings at a middle pace, faster from "dipercepat" (a yellow "+20%" pops in on the
  right), slower from "diperlambat..." (a white "-20%" on the left). Patel et al. (2009) played Snowball 11 versions of
  the same song, from 2,5% to 20% faster or slower; the swing rates here only show "faster" and "slower", they are
  not the song's real tempo. The render's titles say "TEMPO LAGUNYA DIPERCEPAT" / "LALU DIPERLAMBAT...".
skema_peta: Indonesia from Natural Earth (ne_10m_land.geojson in GEO, default /home/user/work/geo; helpers of
  skema102.py, equirectangular); a yellow ring pings in the south-east, the map pushes in to the Aru Islands, which
  light up; a red pin and "KEPULAUAN ARU" on "Aru"; on "Maluku!" a wide ping and a quiet "MALUKU" sea label west of
  Aru (the title already shouts MALUKU!), small "PAPUA" for orientation. The render's
  title says "ASLI KEPULAUAN ARU, MALUKU!". A sketch, not a range map: the subspecies eleonora is native to the Aru
  Islands (and introduced to the Kei Islands, not shown).
Event times are seconds from the start of each shot, read off `render.py 109 plan`
(tempo: tempo 0.05, lagunya 0.24, dipercepat 0.72, diperlambat 1.60, shot 2,53 s;
 peta: asli 0.05, Kepulauan 0.36, Aru 0.93, Maluku 1.46, shot 2,20 s).
usage: python3 skema109.py [tempo|peta] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put
from skema35 import sheet
from skema94 import push
from skema102 import Proj, draw_map, ring_sprite, pin_sprite, label, RED
from skema108 import backdrop

# ---------- tempo ----------
PIV = (540, 1140)          # the arm's pivot
ARM, AMP = 500, math.radians(30)
WOOD, WOOD_D = (150, 92, 48), (104, 62, 30)


def metronome():
    """the body behind the arm: a wooden trapezoid with a pale scale strip (1x RGBA image)"""
    lay = layer()
    d = ImageDraw.Draw(lay)
    x, y0, y1 = PIV[0], 720, 1195
    body = [(x - 90, y0), (x + 90, y0), (x + 240, y1), (x - 240, y1)]
    d.polygon([(a * S, b * S) for a, b in body], fill=WOOD + (255,), outline=WHITE + (255,))
    d.line([(a * S, b * S) for a, b in body + body[:1]], fill=WHITE + (255,), width=6 * S, joint="curve")
    inner = [(x - 60, y0 + 28), (x + 60, y0 + 28), (x + 180, y1 - 62), (x - 180, y1 - 62)]
    d.polygon([(a * S, b * S) for a, b in inner], fill=WOOD_D + (255,))
    d.rectangle([(x - 20) * S, (y0 + 42) * S, (x + 20) * S, (y1 - 76) * S], fill=(236, 232, 214, 255))
    for k in range(15):
        yy = y0 + 58 + k * 22
        d.line([((x - 20) * S, yy * S), ((x - 4 + 9 * (k % 2)) * S, yy * S)], fill=(60, 50, 40, 255), width=2 * S)
    d.rectangle([(x - 240) * S, (y1 - 48) * S, (x + 240) * S, y1 * S], fill=WOOD_D + (255,), outline=WHITE + (255,),
                width=5 * S)
    return down(lay)


def arm(d, th, a=255):
    tip = (PIV[0] + ARM * math.sin(th), PIV[1] - ARM * math.cos(th))
    d.line([(PIV[0] * S, PIV[1] * S), (tip[0] * S, tip[1] * S)], fill=(245, 245, 245, a), width=9 * S)
    wx, wy = PIV[0] + 0.56 * ARM * math.sin(th), PIV[1] - 0.56 * ARM * math.cos(th)
    r = 31
    c, s = math.cos(th), math.sin(th)
    box = [(-r, -r * 0.7), (r, -r * 0.7), (r * 0.72, r * 0.7), (-r * 0.72, r * 0.7)]
    d.polygon([((wx + px_ * c - py_ * s) * S, (wy + px_ * s + py_ * c) * S) for px_, py_ in box], fill=YELLOW + (a,))


def skema_tempo(times=None):
    """2,53 s in the plan: clip 3,0 s. Swing rate 1,5 Hz, 3,6 Hz from 0,72 s, 0,8 Hz from 1,60 s."""
    bg = backdrop()
    bg.alpha_composite(metronome())
    fast = text_sprite([("+20%", 96, YELLOW, True)])
    slow = text_sprite([("-20%", 96, WHITE, True)])
    f_note = text_sprite([("lebih cepat", 34, WHITE, True)])
    s_note = text_sprite([("lebih lambat", 34, WHITE, True)])
    n = round(3.0 * FPS)
    rate = lambda t: 1.5 + 2.1 * ramp(t, 0.66, 0.9) - 2.8 * ramp(t, 1.54, 1.8)
    ph, phases = 0.0, []
    for i in range(n * 4):                       # phase integrated at 4x the frame rate
        ph += 2 * math.pi * rate(i / (4 * FPS)) / (4 * FPS)
        phases.append(ph)
    frames = []
    for i in range(n):
        t = i / FPS
        im = bg.copy()
        lay = layer()
        d = ImageDraw.Draw(lay)
        for k, a in ((3, 40), (2, 75), (1, 120)):            # a short motion trail
            j = max(0, i * 4 - 2 * k)
            arm(d, AMP * math.sin(phases[j]), a)
        arm(d, AMP * math.sin(phases[i * 4]))
        d.ellipse([(PIV[0] - 15) * S, (PIV[1] - 15) * S, (PIV[0] + 15) * S, (PIV[1] + 15) * S], fill=WHITE + (255,))
        if t < 1.6:
            p = pop(t, 0.72, 0.28)
            put(lay, fast, 905, 800, min(p * 1.5, 1), p)     # beside the body, clear of the arm and its trail
            put(lay, f_note, 905, 878, ramp(t, 0.8, 1.0))
        else:
            p = pop(t, 1.6, 0.28)
            put(lay, slow, 175, 800, min(p * 1.5, 1), p)
            put(lay, s_note, 175, 878, ramp(t, 1.68, 1.88))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- peta ----------
K0, LON_C, LAT_C, YC = 22.5, 118.2, -2.3, 900
ARU = (134.55, -6.15)
ZEND = 5.0
P0 = Proj(K0, LON_C, LAT_C, W / 2, YC, lat_ref=-4)
P1 = Proj(K0 * ZEND, ARU[0], ARU[1], W / 2, YC, lat_ref=-4)


def is_aru(ring):
    lo, la = [p[0] for p in ring], [p[1] for p in ring]
    return 133.8 < min(lo) and max(lo) < 135.1 and -7.3 < min(la) and max(la) < -5.2


def dimmed(im, y0=560, y1=1440):
    """the map above the title's lower edge and under the captions a little darker"""
    a = np.asarray(im.convert("RGB"), np.float32)
    y = np.arange(H, dtype=np.float32)
    k = np.minimum(np.clip(0.55 + 0.45 * (y - y0 + 150) / 150, 0.55, 1), np.clip(0.6 + 0.4 * (y1 - y) / 160, 0.6, 1))
    return Image.fromarray((a * k[:, None, None]).astype(np.uint8))


def skema_peta(times=None):
    """2,20 s in the plan: clip 2,7 s. Ping 0,05 s, push 0,22-0,95 s, crisp map 0,95-1,10 s, pin and name 0,93 s,
    MALUKU (sea label west of Aru) and a wide ping 1,46 s."""
    wide = dimmed(draw_map(P0))
    close = dimmed(draw_map(P1, lit=is_aru))
    ax, ay = P0(*ARU)
    dx_end, dy_end = ax - W / 2, ay - H / 2 - (YC - H / 2) / ZEND
    pin = pin_sprite(17, RED)
    name = text_sprite([("KEPULAUAN ARU", 46, YELLOW, True)])
    prov = label("MALUKU", 40, (235, 235, 235))          # a quiet sea label: the title already shouts MALUKU!
    papua = label("PAPUA", 36, (225, 225, 225))
    indo = label("INDONESIA", 44, (235, 235, 235))
    frames = []
    for i in range(round(2.7 * FPS)):
        t = i / FPS
        e = ramp(t, 0.22, 0.95)
        z = 1 + (ZEND - 1) * e ** 1.6           # the zoom leads slowly, the pan follows the point
        dx = dx_end * e
        dy = (ay - H / 2 - (YC - H / 2) / z) * e + 0 * dy_end
        im = push(wide, z, dx, dy)
        if t > 0.95:
            im = Image.blend(im, close, ramp(t, 0.95, 1.1))
        im = im.convert("RGBA")
        lay = layer()
        sx = lambda lon, lat: ((P0(lon, lat)[0] - W / 2 - dx) * z + W / 2, (P0(lon, lat)[1] - H / 2 - dy) * z + H / 2)
        x, y = sx(*ARU)
        put(lay, indo, *sx(113.5, -2.0), 0.9 * (1 - ramp(t, 0.2, 0.45)))
        for t0 in (0.05, 0.35, 1.0, 1.46, 2.0):               # pings on the islands
            v = (t - t0) / 0.6
            if 0 < v < 1:
                put(lay, ring_sprite(round((18 if t0 < 0.9 else 60) + 90 * v), YELLOW), x, y, 1 - v)
        p = pop(t, 0.93, 0.28)
        put(lay, pin, x, y - 14, min(p * 1.5, 1), p)
        put(lay, name, x - 40, y + 150, min(p * 1.5, 1), p)
        put(lay, prov, *sx(131.3, -6.5), 0.9 * ramp(t, 1.46, 1.66))
        put(lay, papua, *sx(138.2, -4.8), 0.85 * ramp(t, 1.0, 1.25))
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
    for name in args or ["tempo", "peta"]:
        frames = {"tempo": skema_tempo, "peta": skema_peta}[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
