"""Schematic animations for Titik Heran #127 (Mon 5 Nov 2018: a flight from Bengkulu to Jakarta carried more than two
tonnes of durian in its hold; the smell reached the cabin and the passengers refused to fly until it was unloaded; the
plane left about an hour late; durian may go in the hold if it is wrapped tight, the airline said), run in the episode
work dir after prep127.py. The airline is never named.
skema_ton: a durian pile (Pixabay 314915, real, not that cargo) under a weight counter that runs 0 -> 2.000 kg and lands
  on "ton" ("lebih dari" in small type above it, as the sources say "more than two tonnes"), then a chip
  "di BAGASI pesawat" on "bagasi".
skema_bau: a cabin seen from the aisle (Pixabay 519008, real, passengers from behind) with green wisps of smell rising
  from the floor through the cabin on "nembus".
skema_peta: the same cabin blurred and darkened; a map card of southern Sumatra and western Java pops in, the account's
  red dot falls on Bengkulu and a dashed flight line draws to Jakarta, "BENGKULU → JAKARTA" under it. The map is
  Natural Earth (ne_50m_land.geojson, ne_50m_admin_0_countries.geojson) in GEO (default /home/user/work/geo), see
  skema124.py.
skema_jam: a plane on a runway at dusk (Pixabay 176930, real, no logo; not that plane), darkened; a clock face whose hand
  sweeps one full hour from "telat" to "jam", then "±1 JAM" pops in.
skema_boleh: hands taping a box of wrapped durians (H4, ilustrasi) and a green "BOLEH" stamp that slams down on "boleh".
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 127 plan`
(ton: gara-gara 0.03, dua 0.71, ton 1.08, durian 1.31, bagasi 1.91, the shot runs 2,67 s;
bau: Baunya 0.05, nembus 0.45, sampai 0.72, kabin 1.09, the shot runs 1,90 s;
peta: Bengkulu 0.02, dua 0.70, delapan 1.08, belas 1.38, the shot runs 1,90 s;
jam: pesawat 0.03, telat 0.48, satu 1.08, jam 1.46, the shot runs 2,03 s;
boleh: Padahal 0.05, durian 0.66, boleh 1.04, masuk 1.34, bagasi 1.56, the shot runs 2,27 s).
usage: python3 skema127.py [ton] [bau] [peta] [jam] [boleh] [--sheet out.jpg t1,t2,...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite, dashed
from skema35 import sheet
from skema94 import push, stamp_sprite
from skema120 import chip
from skema124 import vstream, map_card, dot_sprite, drop, RED
from skema126 import stamped, still, GREEN
from prep107 import cover

BENGKULU = (102.26, -3.80)
JAKARTA = (106.85, -6.20)


def dark(im, k):
    return Image.fromarray((np.asarray(im, np.float32) * k).astype(np.uint8))


# ---------- ton ----------
def skema_ton(times=None):
    """2,67 s in the plan: clip 3,0 s"""
    n = round(3.0 * FPS)
    bg = dark(cover(Image.open("img/314915.jpg").convert("RGB"), None, 0.45), 0.5)
    small = text_sprite([("lebih dari", 46, WHITE, True)])
    hold = chip([("di BAGASI pesawat", 46, WHITE, True)])
    T0, T1, T_BAG = 0.10, 1.05, 1.88                     # the counter lands on "ton"
    cache = {}
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.05 * t / 3.0).convert("RGBA")
        lay = layer()
        u = ramp(t, T0, T1)
        v = int(round(2000 * (1 - (1 - u) ** 3) / 10)) * 10 if u < 1 else 2000
        s = f"{v:,}".replace(",", ".") + " kg"
        if s not in cache:
            cache[s] = text_sprite([(s, 150, YELLOW, True)])
        land = t >= T1
        put(lay, small, 540, 790, ramp(t, 0.6, 0.8))
        put(lay, cache[s], 540, 900, 1.0, 1.0 + 0.14 * (1 - ramp(t, T1, T1 + 0.25)) * land)
        if land:
            put(lay, glow_sprite(160, YELLOW), 540, 900, 0.3 * (1 - ramp(t, T1, T1 + 0.6)))
        pc = pop(t, T_BAG, 0.3)
        put(lay, hold, 540, 1080, min(pc * 1.5, 1), pc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- bau ----------
def wisp_layer(t, seeds, t0):
    """green wisps of smell: soft wavy bands rising from the floor, each starting a little later"""
    lay = Image.new("RGBA", (W // 2, H // 2), (0, 0, 0, 0))       # drawn at half size, blurred, scaled up
    d = ImageDraw.Draw(lay)
    for k, (x0, ph, amp, delay) in enumerate(seeds):
        u = ramp(t, t0 + delay, t0 + delay + 1.1)
        if u <= 0:
            continue
        top = 1900 - 1500 * u                                   # the wisp's head climbs from the floor
        pts = []
        for y in range(1920, int(top), -30):
            x = x0 + amp * math.sin(y / 170 + ph + t * 3.2)
            pts.append((x / 2, y / 2))
        if len(pts) > 1:
            a = int(150 * min(1.0, 3 * (1 - abs(u - 0.5))))
            d.line(pts, fill=(120, 230, 90, a), width=26, joint="curve")
            d.line(pts, fill=(200, 255, 160, a // 2), width=9, joint="curve")
    return lay.filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR)


def skema_bau(times=None):
    """1,90 s in the plan: clip 2,25 s"""
    n = round(2.25 * FPS)
    bg = dark(cover(Image.open("img/519008.jpg").convert("RGB"), None, 0.55), 0.8)
    seeds = [(170, 0.0, 60, 0.0), (420, 1.7, 80, 0.12), (640, 3.1, 70, 0.05), (880, 4.4, 60, 0.18), (300, 2.5, 50, 0.3),
             (760, 5.2, 70, 0.36)]
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.05 * t / 2.25).convert("RGBA")
        im.alpha_composite(wisp_layer(t, seeds, 0.15))
        frames.append(im.convert("RGB"))
    return frames


# ---------- peta ----------
def skema_peta(times=None):
    """1,90 s in the plan: clip 2,25 s"""
    n = round(2.25 * FPS)
    bg = dark(cover(Image.open("img/519008.jpg").convert("RGB"), None, 0.55).filter(ImageFilter.GaussianBlur(14)), 0.4)
    CW, CH, LON, LAT, K = 680, 470, 104.6, -4.6, 44.0
    card, (bx, by) = map_card(CW, CH, LON, LAT, K, (94, -12, 116, 3), hi={"Indonesia"}, pin=BENGKULU)
    jx, jy = (JAKARTA[0] - LON) * K * math.cos(math.radians(LAT)), -(JAKARTA[1] - LAT) * K   # map_card's projection
    CX, CY = 540, 930
    label = text_sprite([("BENGKULU → JAKARTA", 38, WHITE, True)])
    dot, dot_j = dot_sprite(16), dot_sprite(11, WHITE)
    T_DROP, T_LAND, T_L0, T_L1 = 0.05, 0.35, 0.45, 1.25
    ax, ay, zx, zy = CX + bx, CY + by, CX + jx, CY + jy
    mx, my = (ax + zx) / 2, min(ay, zy) - 120                              # the flight arc bulges north
    arc = [((1 - s) ** 2 * ax + 2 * (1 - s) * s * mx + s * s * zx, (1 - s) ** 2 * ay + 2 * (1 - s) * s * my + s * s * zy)
           for s in np.linspace(0, 1, 60)]
    L = sum(math.dist(p, q) for p, q in zip(arc, arc[1:]))
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.03 * t / 2.25).convert("RGBA")
        lay = layer()
        pc = pop(t, 0.0, 0.28)
        put(lay, card, CX, CY, min(pc * 1.5, 1), 0.6 + 0.4 * pc)
        u = ramp(t, T_L0, T_L1)
        if u > 0:
            dashed(ImageDraw.Draw(lay), arc, YELLOW + (255,), 6, dash=22, gap=14, upto=L * u)
        if u >= 1:
            put(lay, dot_j, zx, zy, ramp(t, T_L1, T_L1 + 0.12))
        drop(lay, t, T_DROP, T_LAND, ax, ay, dot, ripples=(1.0,))
        put(lay, label, CX, CY + CH / 2 - 46, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- jam ----------
def clock_sprite(r, a):
    """a white clock face of radius r (1x) with the minute hand at angle a (radians from 12) and the swept part shaded"""
    sp = Image.new("RGBA", ((2 * r + 40) * S, (2 * r + 40) * S))
    c = (r + 20) * S
    d = ImageDraw.Draw(sp)
    d.ellipse([c - r * S, c - r * S, c + r * S, c + r * S], fill=(15, 20, 30, 225), outline=WHITE + (255,), width=8 * S)
    if a > 0:
        d.pieslice([c - (r - 14) * S, c - (r - 14) * S, c + (r - 14) * S, c + (r - 14) * S], -90, -90 + math.degrees(a),
                   fill=(255, 225, 0, 90))
    for k in range(12):
        q = k * math.pi / 6
        r0, r1 = (r - 30) * S, (r - 12) * S
        d.line([(c + r0 * math.sin(q), c - r0 * math.cos(q)), (c + r1 * math.sin(q), c - r1 * math.cos(q))],
               fill=WHITE + (255,), width=(6 if k % 3 == 0 else 3) * S)
    hl = (r - 40) * S
    d.line([(c, c), (c + hl * math.sin(a), c - hl * math.cos(a))], fill=YELLOW + (255,), width=9 * S)
    d.line([(c, c), (c + 0.5 * hl * math.sin(a / 12 + math.pi * 0.25), c - 0.5 * hl * math.cos(a / 12 + math.pi * 0.25))],
           fill=WHITE + (255,), width=11 * S)
    d.ellipse([c - 14 * S, c - 14 * S, c + 14 * S, c + 14 * S], fill=YELLOW + (255,))
    return sp


def skema_jam(times=None):
    """2,03 s in the plan: clip 2,4 s"""
    n = round(2.4 * FPS)
    bgs = vstream("clips/176930.mp4", 5.0, n, 564, 608, 1080, k=0.55)
    late = chip([("±1 JAM", 64, YELLOW, True)])
    T0, T1 = 0.45, 1.45                                    # one full sweep from "telat" to "jam"
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bgs[i], 1.0 + 0.04 * t / 2.4).convert("RGBA")
        lay = layer()
        pc = pop(t, 0.0, 0.3)
        a = 2 * math.pi * ramp(t, T0, T1)
        put(lay, clock_sprite(170, a), 540, 900, min(pc * 1.5, 1), pc)
        if t >= T1:
            put(lay, glow_sprite(150, YELLOW), 540, 900, 0.25 * (1 - ramp(t, T1, T1 + 0.6)))
        pl = pop(t, T1, 0.3)
        put(lay, late, 540, 1135, min(pl * 1.5, 1), pl)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- boleh ----------
def skema_boleh(times=None):
    """2,27 s in the plan: clip 2,6 s"""
    st = stamp_sprite("BOLEH", GREEN, 150, 6, 129, wear=0.25)
    return stamped(still("img/H4.jpg", 0.85), st, 540, 1000, 1.00, round(2.6 * FPS))


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    fns = {"ton": skema_ton, "bau": skema_bau, "peta": skema_peta, "jam": skema_jam, "boleh": skema_boleh}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, f"{out[:-4]}_{name}.jpg")
        encode(frames, f"clips/skema_{name}.mp4")
