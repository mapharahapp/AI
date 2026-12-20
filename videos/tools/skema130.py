"""Schematic animations for Titik Heran #130 (a 175 cm Atlantic bluefin tuna tagged off Cornwall on 2 Nov 2018; on 7 Aug
2019 in the Bay of Biscay its tag's temperature jumped from 18,4 to 32,4 °C within 20 seconds and stayed warm for 11 days
(35,9 °C average), so it had been swallowed by a warm-blooded predator, "most likely an orca"; from inside it logged 77
feeding events; then it was regurgitated and washed up in France, where a member of the public found it and sent it
back (Rudd et al., Scientific Reports 14:29352, 2024; SRF 5 Mar 2025)), run in the episode work dir.
skema_cornwall: the Cornwall coast (Pixabay 2683, a real clip of a Cornish beach, not where the tuna was tagged) with a
  map card of western Europe; the United Kingdom is lit and the account's red dot falls on Cornwall, "CORNWALL" under
  it. The map is Natural Earth (ne_50m_land.geojson, ne_50m_admin_0_countries.geojson,
  github.com/nvkelso/natural-earth-vector, folder geojson/) in GEO (default /home/user/work/geo).
skema_suhu: over the darkened moonlit sea (H2), the tag's temperature: a line runs flat at 18,4 °C, then shoots up to
  32,4 °C and turns red; the readout counts along and lands on "derajat", a chip "dalam 20 detik" pops in. The line's
  shape is schematic: only the two values and the 20 seconds come from the paper.
skema_makan: over the darkened orca belly (Pixabay 110312, an aquarium orca, continuing at 6 s), a counter 0 -> 77
  lands on "makan" while a grid of 77 dots fills in; the grid is a count, not a day-by-day record.
skema_prancis: over the darkened hand with the tag (H5), the same map card; the red dot pops up in the Bay of Biscay
  ("Teluk Biskaya", where the paper places the event) and France lights up on "Prancis" with "PRANCIS" under it. The
  paper does not name the beach, so no beach is marked.
Everything sits between the title (y < 700) and the captions (y > 1210).
Event times are seconds from the start of each shot, read off `render.py 130 plan`
(cornwall: Tuna 0.04, seratus 0.32, senti 1.29, ini 1.67, the shot runs 2,00 s;
suhu: melonjak 0.05, dari 0.57, delapan 0.80, belas 1.10, ke 1.55, tiga 1.77, puluh 2.07, dua 2.22, derajat 2.37, the
shot runs 2,87 s; makan: Sebelas 0.04, hari 0.41, ia 0.78, mencatat 0.97, tujuh 1.45, puluh 1.83, tujuh 1.98, kali 2.20,
makan 2.43, the shot runs 3,07 s; prancis: hanyut 0.03, ke 0.41, pantai 0.53, Prancis 0.78, the shot runs 1,53 s).
usage: python3 skema130.py [cornwall] [suhu] [makan] [prancis] [--sheet out.jpg t1,t2,...]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, WHITE, ramp, pop, layer, down, encode, text_sprite, put, glow_sprite, dashed
from skema35 import sheet
from skema94 import push
from skema120 import chip
from skema124 import vstream, map_card, dot_sprite, drop, ring_sprite, RED

CORNWALL = (-5.05, 50.30)
BISCAY = (-4.5, 45.6)            # a point in the open Bay of Biscay, for the dot only (the paper gives the bay)
EU = dict(w=600, h=470, lon_c=-3.5, lat_c=48.6, k=40.0, box=(-14, 40, 9, 58))


def dark(im, k):
    return Image.fromarray((np.asarray(im, np.float32) * k).astype(np.uint8))


# ---------- cornwall ----------
def skema_cornwall(times=None):
    """2,00 s in the plan: clip 2,3 s"""
    n = round(2.3 * FPS)
    bgs = vstream("clips/2683.mp4", 9.0, n, 1000, 608, 1080, k=0.55)
    card, (ox, oy) = map_card(EU["w"], EU["h"], EU["lon_c"], EU["lat_c"], EU["k"], EU["box"],
                              hi={"United Kingdom"}, pin=CORNWALL)
    CX, CY = 540, 950
    label = text_sprite([("CORNWALL", 34, WHITE, True)])
    dot = dot_sprite(14)
    T_DROP, T_LAND = 0.12, 0.42
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bgs[i], 1.0 + 0.04 * t / 2.3).convert("RGBA")
        lay = layer()
        pc = pop(t, 0.0, 0.28)
        put(lay, card, CX, CY, min(pc * 1.5, 1), 0.6 + 0.4 * pc)
        drop(lay, t, T_DROP, T_LAND, CX + ox, CY + oy, dot, ripples=(0.95,))
        put(lay, label, CX + ox + 10, CY + oy + 44, ramp(t, T_LAND, T_LAND + 0.15))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- suhu ----------
GX0, GX1 = 150, 930                # the graph's x span
YLO, YHI = 1150, 935              # 18,4 °C and 32,4 °C
XR0, XR1 = 470, 600               # the jump: "dalam 20 detik"


def temp_line(u):
    """points of the temperature line drawn up to fraction u of its length (x from GX0 to GX1)"""
    pts = []
    for k in range(121):
        x = GX0 + (GX1 - GX0) * k / 120
        if x <= XR0:
            y = YLO + 2.5 * np.sin(k * 0.55)                   # a small wobble while the tuna swims
        elif x < XR1:
            s = (x - XR0) / (XR1 - XR0)
            y = YLO + (YHI - YLO) * (s * s * (3 - 2 * s))
        else:
            y = YHI + 2 * np.sin(k * 0.5)
        pts.append((x, y))
    m = max(2, int(round(u * 120)) + 1)
    return pts[:m]


def skema_suhu(times=None):
    """2,87 s in the plan: clip 3,2 s"""
    n = round(3.2 * FPS)
    bg = dark(Image.open("img/H2.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(10)), 0.3)
    tick_lo = text_sprite([("18,4 °C", 30, (190, 205, 225), True)])
    tick_hi = text_sprite([("32,4 °C", 30, (255, 170, 160), True)])
    per = chip([("dalam 20 detik", 40, WHITE, True)])
    # the line runs flat until "delapan belas" (18,4 shows), climbs from "ke" and lands on "derajat"
    T_FLAT0, T_FLAT1, T_UP0, T_UP1 = 0.15, 1.30, 1.50, 2.37
    u_flat = (XR0 - GX0) / (GX1 - GX0)
    u_up = (XR1 - GX0) / (GX1 - GX0)
    cache = {}
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.04 * t / 3.2).convert("RGBA")
        lay = layer()
        d = ImageDraw.Draw(lay)
        a_ax = ramp(t, 0.0, 0.2)
        d.line([(GX0 * S, (YHI - 60) * S), (GX0 * S, (YLO + 40) * S), (GX1 * S, (YLO + 40) * S)],
               fill=(255, 255, 255, int(170 * a_ax)), width=4 * S)
        dashed(d, [(GX0, YLO), (GX1, YLO)], (190, 205, 225, int(90 * a_ax)), 2, dash=14, gap=12)
        if t >= T_UP0:
            dashed(d, [(GX0, YHI), (GX1, YHI)], (255, 170, 160, int(110 * ramp(t, T_UP0, T_UP1))), 2, dash=14, gap=12)
        put(lay, tick_lo, GX0 + 30 + tick_lo.width / S / 2 - 24, YLO - 32, ramp(t, 0.8, 1.0))
        if t < T_UP0:
            u = u_flat * ramp(t, T_FLAT0, T_FLAT1)
        elif t < T_UP1:
            u = u_flat + (u_up - u_flat) * ramp(t, T_UP0, T_UP1)
        else:
            u = u_up + (1 - u_up) * ramp(t, T_UP1, T_UP1 + 0.6)
        pts = temp_line(u)
        flat = [p for p in pts if p[0] <= XR0 + 1]
        hot = [p for p in pts if p[0] >= XR0 - 1]
        if len(flat) > 1:
            d.line([(x * S, y * S) for x, y in flat], fill=(150, 205, 255, 255), width=8 * S, joint="curve")
        if len(hot) > 1:
            d.line([(x * S, y * S) for x, y in hot], fill=RED + (255,), width=9 * S, joint="curve")
        tx, ty = pts[-1]
        hotness = min(max((YLO - ty) / (YLO - YHI), 0), 1)
        put(lay, glow_sprite(22, RED if hotness > 0.5 else (150, 205, 255)), tx, ty, 0.8)
        put(lay, dot_sprite(11, RED if hotness > 0.5 else (150, 205, 255)), tx, ty)
        if t >= T_UP1:
            put(lay, tick_hi, GX1 - tick_hi.width / S / 2 + 10, YHI - 34, ramp(t, T_UP1, T_UP1 + 0.15))
        # readout: 18,4 from "delapan" until the climb, then counting to 32,4 on "derajat"
        if t < 0.75:
            v = None
        elif t < T_UP0:
            v = 18.4
        else:
            v = 18.4 + 14.0 * ramp(t, T_UP0, T_UP1)
        if v is not None:
            s = f"{v:.1f}".replace(".", ",") + " °C"
            col = YELLOW if v < 32.35 else (255, 95, 80)
            key = (s, col)
            if key not in cache:
                cache[key] = text_sprite([(s, 120, col, True)])
            land = t >= T_UP1
            put(lay, cache[key], 540, 805, ramp(t, 0.75, 0.9), 1.0 + 0.14 * (1 - ramp(t, T_UP1, T_UP1 + 0.25)) * land)
            if land:
                put(lay, glow_sprite(130, RED), 540, 805, 0.32 * (1 - ramp(t, T_UP1, T_UP1 + 0.6)))
                v2 = (t - T_UP1) / 0.7
                if 0 < v2 < 1:
                    put(lay, ring_sprite(round(18 + 60 * v2)), XR1, YHI, 1 - v2)
        pc = pop(t, T_UP1 + 0.15, 0.3)
        put(lay, per, 760, 1075, min(pc * 1.5, 1), pc)
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- makan ----------
COLS, ROWS = 11, 7                 # 77 dots
DX, DY = 74, 30


def skema_makan(times=None):
    """3,07 s in the plan: clip 3,4 s; 110312 continues at 6 s (its own shot used 3,0-5,6 s)"""
    n = round(3.4 * FPS)
    bgs = vstream("clips/110312.mp4", 6.0, n, 700, 608, 1080, k=0.3, blur=4)
    sub = text_sprite([("KALI MAKAN", 46, WHITE, True)])
    T0, T1 = 1.0, 2.43                       # counts from "mencatat", lands on "makan"
    gx0 = 540 - (COLS - 1) * DX / 2
    gy0 = 985
    cache = {}
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bgs[i], 1.0 + 0.04 * t / 3.4).convert("RGBA")
        lay = layer()
        d = ImageDraw.Draw(lay)
        u = ramp(t, T0, T1)
        v = int(round(77 * u)) if u < 1 else 77
        a_grid = ramp(t, 0.1, 0.4)
        for k in range(77):
            c, r = k % COLS, k // COLS
            x, y = gx0 + c * DX, gy0 + r * DY
            on = k < v
            rr = 11 if on else 8
            col = (YELLOW + (255,)) if on else (255, 255, 255, int(70 * a_grid))
            if on or a_grid > 0:
                d.ellipse([(x - rr) * S, (y - rr) * S, (x + rr) * S, (y + rr) * S], fill=col)
        s = str(v)
        if s not in cache:
            cache[s] = text_sprite([(s, 200, YELLOW, True)])
        land = t >= T1
        put(lay, cache[s], 540, 800, ramp(t, 0.9, 1.05), 1.0 + 0.16 * (1 - ramp(t, T1, T1 + 0.25)) * land)
        put(lay, sub, 540, 920, ramp(t, 1.0, 1.2))
        if land:
            put(lay, glow_sprite(150, YELLOW), 540, 800, 0.3 * (1 - ramp(t, T1, T1 + 0.6)))
        im.alpha_composite(down(lay))
        frames.append(im.convert("RGB"))
    return frames


# ---------- prancis ----------
def skema_prancis(times=None):
    """1,53 s in the plan: clip 1,9 s"""
    n = round(1.9 * FPS)
    bg = dark(Image.open("img/H5.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(6)), 0.42)
    args = (EU["w"], EU["h"], EU["lon_c"], EU["lat_c"], EU["k"], EU["box"])
    card0, (ox, oy) = map_card(*args, pin=BISCAY)
    card1, _ = map_card(*args, hi={"France"}, pin=BISCAY)
    CX, CY = 540, 950
    bay = text_sprite([("Teluk Biskaya", 28, WHITE, False)])
    fr = text_sprite([("PRANCIS", 44, YELLOW, True)])
    fx, fy = (2.4 - EU["lon_c"]) * EU["k"] * np.cos(np.radians(EU["lat_c"])), -(46.8 - EU["lat_c"]) * EU["k"]
    dot = dot_sprite(14)
    T_DROP, T_LAND, T_FR = 0.05, 0.32, 0.78
    frames = []
    for i in range(n):
        t = i / FPS
        im = push(bg, 1.0 + 0.04 * t / 1.9).convert("RGBA")
        lay = layer()
        pc = pop(t, 0.0, 0.25)
        a = min(pc * 1.5, 1)
        put(lay, card0, CX, CY, a, 0.6 + 0.4 * pc)
        put(lay, card1, CX, CY, a * ramp(t, T_FR - 0.05, T_FR + 0.15), 0.6 + 0.4 * pc)
        pd = pop(t, T_DROP, 0.25)                       # the dot pops in where it was (no fall over the UK)
        if pd > 0:
            put(lay, glow_sprite(26, RED), CX + ox, CY + oy, 0.6 * min(pd, 1))
            put(lay, dot, CX + ox, CY + oy, min(pd * 1.5, 1), pd)
        v = (t - T_LAND) / 0.7
        if 0 < v < 1:
            put(lay, ring_sprite(round(18 + 70 * v)), CX + ox, CY + oy, 1 - v)
        put(lay, bay, CX + ox - 10, CY + oy + 40, ramp(t, T_LAND, T_LAND + 0.15))
        pf = pop(t, T_FR, 0.28)
        put(lay, fr, CX + fx, CY + fy, min(pf * 1.5, 1), pf)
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
    fns = {"cornwall": skema_cornwall, "suhu": skema_suhu, "makan": skema_makan, "prancis": skema_prancis}
    for name in args or list(fns):
        frames = fns[name]()
        if out:
            sheet([frames[min(int(t * FPS), len(frames) - 1)] for t in times], name, out)
        encode(frames, f"clips/skema_{name}.mp4")
