"""Schematic animation for Titik Heran #88 (run in the episode work dir).
keping: one iron plate drawn big next to a Rp1.000 coin for scale (plate ~3,3 x 2,9 cm, 1,5 mm thick; the coin is
  24,1 mm), then the plate shrinks into its slot and rows of plates fill an armour outline from the top while a
  counter runs to 1.000 (the paper's estimate is 800-1.200 plates for the whole corselet, front and back); then the
  armour slides left and "= a 10 kg sack of rice" appears (the corselet weighed ~10 kg). Numbers: naskah #88 section 1.
Event times are seconds from the start of the clip, read off `render.py 88 plan`. Text stays out of the watermark
band (y 935-985), the title zone (y < ~640) and the captions (y >= 1210).
cover: img/cover88.jpg from H2 (the armour on its stand), title "ZIRAH BESI / TERTUA DI TIONGKOK", tag "ilustrasi".
usage: python3 skema88.py [keping|cover] [--sheet out.jpg t1,t2,...]
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skema11 import W, H, FPS, S, YELLOW, ramp, pop, encode, text_sprite
from skema35 import sheet
from skema37 import to_img, put1, noise
from skema46 import pill, ease, wanted, XB

WHITE, CORD = (255, 255, 255), (150, 48, 36)
# from `render.py 88 plan`: shot 7 ("sekitar" 0.03, "seribu" 0.40, "keping," 0.78, "beratnya" 1.28, "sepuluh" 1.80,
# "kilo!" 2.33, cut 3.07)
N = 93
YY = np.mgrid[0:H, 0:W][0].astype(np.float32)
PW, PH = 34, 30            # one plate in the armour, 1x px (3,3 x 2,9 cm)
AX0, AY0, AW, AH = 240, 650, 600, 460   # armour box, 1x


def background():
    u = (YY / H)[..., None]
    a = np.array((30, 34, 42), np.float32) * (1 - u) + np.array((14, 16, 20), np.float32) * u
    tex = noise((H, W), [(40, 0.6), (9, 0.4)], 88)[..., None]
    a *= 0.9 + 0.2 * tex
    glow = np.exp(-(((YY - 880) / 420) ** 2))[..., None] * np.array((26, 22, 16), np.float32)
    a += glow
    shade = np.clip(np.maximum((640 - YY) / 380, (YY - 1180) / 260), 0, 1)[..., None] * 0.8
    a *= 1 - shade
    return to_img(np.dstack([a, np.full((H, W, 1), 255, np.float32)])).convert("RGBA")


def plate(w, h, holes=2, s=1.0):
    """one dark iron plate as a 2x RGBA sprite of w x h (1x px)"""
    W2, H2 = int(w * S), int(h * S)
    sp = Image.new("RGBA", (W2 + 4, H2 + 4))
    d = ImageDraw.Draw(sp)
    r = max(2, int(min(W2, H2) * 0.16))
    d.rounded_rectangle([0, 0, W2 + 3, H2 + 3], radius=r, fill=(14, 14, 16, 255))
    d.rounded_rectangle([4, 4, W2 - 1, H2 - 1], radius=r, fill=(104, 107, 114, 255))
    g = np.asarray(sp, np.float32).copy()
    yy = np.linspace(1.18, 0.78, sp.height)[:, None, None]
    g[..., :3] *= yy
    sp = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(sp)
    hr = max(1.5, W2 * 0.035)
    xs = np.linspace(W2 * 0.3, W2 * 0.7, holes) if holes > 1 else [W2 / 2]
    for x in xs:
        for y in ([H2 * 0.2] if holes <= 2 else [H2 * 0.2, H2 * 0.8]):
            d.ellipse([x - hr + 2, y - hr + 2, x + hr + 2, y + hr + 2], fill=(10, 10, 12, 255))
    return sp


def big_plate():
    sp = plate(330, 290, holes=3)
    d = ImageDraw.Draw(sp)
    for k in range(4):   # faint hammer marks and a rust touch
        x, y = 120 + 140 * k, 220 + 70 * (k % 2)
        d.arc([x, y, x + 90, y + 40], 200, 330, fill=(120, 122, 128, 120), width=4)
    return sp


def coin(r=120):
    sp = Image.new("RGBA", (2 * r * S + 8, 2 * r * S + 8))
    d = ImageDraw.Draw(sp)
    c = r * S + 4
    d.ellipse([c - r * S, c - r * S, c + r * S, c + r * S], fill=(150, 154, 160, 255), outline=(90, 92, 98, 255), width=6 * S)
    d.ellipse([c - (r - 22) * S, c - (r - 22) * S, c + (r - 22) * S, c + (r - 22) * S], outline=(118, 122, 128, 255), width=3 * S)
    f = ImageFont.truetype(XB, 64 * S)
    d.text((c, c), "1000", font=f, fill=(100, 104, 110, 255), anchor="mm")
    return sp


def armour_rows():
    """rows of plates inside the corselet outline: list of (row y, 2x sprite of the row, plates in the row)"""
    def inside(x, y):
        hw = 165 + 20 * (y - 670) / 420
        torso = y >= 670 and abs(x - 540) <= hw and not (y < 760 and abs(x - 540) < 60 + (760 - y) * 0.9)
        sh = 670 <= y <= 790 and 165 < abs(x - 540) <= 262 - (y - 670) * 0.2
        return torso or sh
    pls = []
    for k in range(5):   # slightly different shades, so the plates read one by one
        p = plate(PW, PH)
        g = np.asarray(p, np.float32).copy()
        g[..., :3] *= 0.86 + 0.07 * k
        pls.append(Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)))
    rows = []
    for y in range(668, AY0 + AH - PH, 23):
        L = Image.new("RGBA", (AW * S, AH * S))
        n = 0
        off = 0 if (y // 23) % 2 else 18
        for x in range(AX0 + off - 30, AX0 + AW, 37):
            if inside(x + PW / 2, y + PH / 2):
                L.alpha_composite(pls[(x * 7 + y * 3) % len(pls)], ((x - AX0) * S, (y - AY0) * S))
                n += 1
        d = ImageDraw.Draw(L)   # the cord along the row and down each column
        xs = [x for x in range(AX0 + off - 30, AX0 + AW, 37) if inside(x + PW / 2, y + PH / 2)]
        for x in xs[::2]:
            cx = (x - AX0 + PW / 2) * S
            d.line([(cx, (y - AY0 + 1) * S), (cx, (y - AY0 + 11) * S)], fill=CORD + (255,), width=4 * S)
        rows.append((y, L, n))
    return rows


def armour_at(rows, u):
    """armour sprite with the top fraction u of the rows shown (the newest row fades in), upper rows over lower ones"""
    A = Image.new("RGBA", (AW * S, AH * S))
    k = u * len(rows)
    for j in range(len(rows) - 1, -1, -1):
        a = min(max(k - j, 0.0), 1.0)
        if a <= 0:
            continue
        L = rows[j][1]
        if a < 1:
            L = L.copy()
            L.putalpha(L.getchannel("A").point(lambda v, a=a: int(v * a)))
        A.alpha_composite(L)
    return A


def sack():
    w, h = 230, 290
    sp = Image.new("RGBA", ((w + 20) * S, (h + 20) * S))
    d = ImageDraw.Draw(sp)
    pts = [(30, 40), (w - 10, 40), (w + 5, h - 30), (w - 15, h), (25, h), (5, h - 30)]
    d.polygon([(x * S, y * S) for x, y in pts], fill=(222, 208, 170, 255), outline=(150, 132, 96, 255))
    d.rounded_rectangle([20 * S, 10 * S, (w) * S, 52 * S], radius=12 * S, fill=(205, 190, 150, 255), outline=(150, 132, 96, 255), width=2 * S)
    for x in range(30, w, 16):   # stitches on the fold
        d.line([(x * S, 46 * S), ((x + 8) * S, 46 * S)], fill=(120, 100, 70, 255), width=3 * S)
    f1, f2 = ImageFont.truetype(XB, 52 * S), ImageFont.truetype(XB, 74 * S)
    d.text(((w / 2 + 8) * S, 130 * S), "BERAS", font=f1, fill=(40, 110, 60, 255), anchor="mm")
    d.text(((w / 2 + 8) * S, 210 * S), "10 kg", font=f2, fill=(200, 40, 30, 255), anchor="mm")
    return sp


def skema_keping(times=None):
    bg = background()
    big, cn, rows, sk = big_plate(), coin(), armour_rows(), sack()
    total = sum(n for _, _, n in rows)
    lab1 = text_sprite([("1 keping", 34, WHITE, True), ("±3,3 × 2,9 cm · tebal 1,5 mm", 26, (220, 220, 220), False)], gap=6)
    lab2 = text_sprite([("koin Rp1.000", 34, WHITE, True), ("Ø 2,4 cm", 26, (220, 220, 220), False)], gap=6)
    eq = text_sprite([("=", 120, WHITE, True)])
    note = text_sprite([("perkiraan 800–1.200 keping · jurnal Antiquity", 24, (215, 215, 215), False)])
    frames = []
    for i in range(N):
        t = i / FPS
        if not wanted(i, times):
            frames.append(None)
            continue
        im = bg.copy()
        # phase A: one plate vs a coin
        aA = 1 - ramp(t, 0.42, 0.58)
        put1(im, cn, 790, 830, a=aA, scale=min(pop(t, 0.08, 0.3), 1.05))
        put1(im, lab1, 380, 1045, a=aA * ramp(t, 0.0, 0.15))
        put1(im, lab2, 790, 1045, a=aA * ramp(t, 0.1, 0.25))
        # phase B: rows fill the outline, counter
        u = ease((t - 0.55) / 0.7)
        if t >= 0.55:
            ac = 1 - 0.2 * ease((t - 1.35) / 0.35)
            cx = 540 - 225 * ease((t - 1.35) / 0.35)
            put1(im, armour_at(rows, max(u, 0.02)), cx, AY0 + AH / 2, scale=ac)
        if t < 0.75:   # the big plate shrinks into the first row
            v = ease((t - 0.45) / 0.3)
            px, py = 380 + (420 - 380) * v, 830 + (690 - 830) * v
            put1(im, big, px, py, scale=1 - 0.9 * v)
        if 0.55 <= t < 1.45:
            n = int(round(1000 * u / 10) * 10) if u < 1 else 1000
            cnt = pill(f"{n:,}".replace(",", ".") + " keping", 34, (20, 20, 20), YELLOW + (240,), (255, 255, 255, 200))
            put1(im, cnt, 540, 1140, a=1 - ramp(t, 1.3, 1.45))
        # phase C: = a 10 kg sack of rice
        put1(im, eq, 640, 870, scale=min(pop(t, 1.7, 0.25), 1.06))
        put1(im, sk, 840, 880, scale=min(pop(t, 1.85, 0.3), 1.06))
        if t >= 2.3:
            put1(im, pill("±10 kg = sekarung beras", 32, WHITE, (10, 14, 24, 220)), 540, 1140, scale=min(pop(t, 2.3, 0.3), 1.05))
        put1(im, note, 540, 1188, a=ramp(t, 0.6, 0.8) * 0.9)
        frames.append(im.convert("RGB"))
    return frames


# ---------- cover ----------
def cover():
    im = Image.open("img/H2.jpg").convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    a = np.asarray(im, np.float32).copy()
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    a[..., :3] *= 1 - np.clip((760 - yy) / 520, 0, 1)[..., None] * 0.55   # darker behind the title
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    t = text_sprite([("ZIRAH BESI", 104, YELLOW, True), ("TERTUA DI TIONGKOK", 76, WHITE, True)], gap=10)
    put1(im, t, 540, 400)
    put1(im, pill("ilustrasi", 24, WHITE), 960, 1860)
    im.convert("RGB").save("img/cover88.jpg", quality=93)
    print("img/cover88.jpg")


if __name__ == "__main__":
    args = sys.argv[1:]
    times, out = None, None
    if "--sheet" in args:
        k = args.index("--sheet")
        out, times = args[k + 1], [float(x) for x in args[k + 2].split(",")]
        args = args[:k] + args[k + 3:]
    for name in args or ["keping"]:
        if name == "cover":
            cover()
            continue
        fr = {"keping": skema_keping}[name](times)
        if out:
            sheet(fr, name, out)
        else:
            encode(fr, f"clips/skema_{name}.mp4")
