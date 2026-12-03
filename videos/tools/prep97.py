"""Prep for Titik Heran #97 (komodo gigit suami Sharon Stone), run in the episode work dir.
vo: the v4 take runs only 28,96 s, so nothing is cut. Two pauses grow inside their own quiet runs, filled with that
    run's room tone (mirrored, same method as prep84.py), and every later word moves down by the same amount:
    +0,15 s after the first "kakinya!" (the bite, before "Itu kado Hari Ayah") and +0,25 s after "kakinya..." (the
    script asks for about 0,5 s before the sock reveal; the take gave 0,26 s). 28,96 s + 0,4 s + PAD 0,6 = 30,0 s.
    Reads vo97.mp3 and w97_scribe.json (the generation's own word timings), writes vo97pad.wav and w97.json.
images: Arif's Higgsfield uploads img/H1_orig.png .. H5_orig.png (97-H1 .. 97-H5) -> img/H1.jpg .. H5.jpg, 1080x1920.
- H1 (husband from behind, barefoot, shoes in hand; keeper waving; Komodo on the sand, 1440x2560): only scaled.
- H2 (keeper crouching with a hand on the Komodo's back, husband's side at the left edge, 768x1344): framed() at 0,8
  with its top at y 330, so the keeper's face (y ~800-880) sits under a two-line title and above the watermark.
- H3 (the husband's hands forcing the jaws open, 768x1344): scaled up to cover.
- H4 (the wife's hands tie the inside-out sock round his calf, 768x1344): the top 236 rows show the wife's face and
  the husband's nose, mouth and chin, so they are cut off; the rest is set full width from y 200 on a blurred copy
  of itself. Only hands and legs remain.
- H5 (the Komodo's tongue flicking at a pair of white sneakers, 1440x2560): only scaled (also the cover).
- Pixabay 6848160 (white rat on a palm) -> img/6848160v.jpg, framed below the title.
usage: python3 prep97.py [vo] [images]
"""
import json
import subprocess
import wave

import numpy as np
from PIL import Image, ImageFilter

W, H = 1080, 1920
SR = 44100


def vo():
    x = np.frombuffer(subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", "vo97.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32)
    n = len(x) // 441
    lvl = 20 * np.log10(np.sqrt((x[:n * 441].reshape(n, 441) ** 2).mean(1)) + 1e-9)  # 10 ms frames
    quiet = lvl < -40
    words = json.load(open("w97_scribe.json"))["words"]
    ADD = {"kakinya!": (0.15, 11.24, 11.65), "kakinya...": (0.25, 24.23, 24.49)}  # seconds added, quiet window
    cuts = []
    for w in words:
        if w["text"] in ADD:
            add, s, e = ADD[w["text"]]
            assert quiet[int(s * 100):int(e * 100)].all(), (w["text"], s, e)
            f0 = min(range(int(s * 100), int(e * 100) - 7), key=lambda f: lvl[f:f + 8].max())
            cuts.append((f0 / 100 + 0.04, add, f0 / 100, f0 / 100 + 0.08))
    assert len(cuts) == len(ADD), cuts
    xf = 220  # 5 ms crossfades
    ramp = np.linspace(0, 1, xf, dtype=np.float32)
    y, last = [], 0
    for m, add, s, e in cuts:
        tone = x[int(s * SR):int(e * SR)]
        k = int(add * SR) + 2 * xf
        fill = np.concatenate([tone, tone[::-1]] * (k // (2 * len(tone)) + 1))[:k]
        a = x[last:int(m * SR)]
        y += [a[:-xf], a[-xf:] * (1 - ramp) + fill[:xf] * ramp, fill[xf:-xf]]
        b = x[int(m * SR):int(m * SR) + xf]
        y.append(fill[-xf:] * (1 - ramp) + b * ramp)
        last = int(m * SR) + xf
    y.append(x[last:])
    y = np.concatenate(y)
    with wave.open("vo97pad.wav", "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    out = []
    for w in words:
        st = sum(add for m, add, *_ in cuts if w["start"] >= m)
        en = sum(add for m, add, *_ in cuts if w["end"] > m)
        out.append(dict(w, start=round(w["start"] + st, 3), end=round(w["end"] + en, 3)))
    json.dump({"words": out}, open("w97.json", "w"), ensure_ascii=False)
    print(" ".join(f"{m:.2f}s +{add:.2f}" for m, add, *_ in cuts) + f": {len(x) / SR:.2f}s -> {len(y) / SR:.2f}s")


def dark_blur(im):
    bg = im.filter(ImageFilter.GaussianBlur(34))
    return Image.fromarray((np.asarray(bg, np.float32) * 0.5).astype(np.uint8))


def framed(im, s, y0):
    """the 9:16 picture at scale s with its top at y0, centred, on a blurred and darkened copy of itself (as prep96)"""
    bg = dark_blur(im)
    w, h = round(W * s), round(H * s)
    fg = im.resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w, h), 0)
    mask.paste(255, (10, 10, w - 10, h - 10))
    bg.paste(fg, ((W - w) // 2, y0), mask.filter(ImageFilter.GaussianBlur(6)))
    return bg


def cover(im):
    k = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


def src(k):
    return Image.open(f"img/{k}_orig.png").convert("RGB")


def images():
    cover(src("H1")).save("img/H1.jpg", quality=95)
    cover(src("H3")).save("img/H3.jpg", quality=95)
    cover(src("H5")).save("img/H5.jpg", quality=95)
    framed(cover(src("H2")), 0.8, 330).save("img/H2.jpg", quality=95)
    h4 = src("H4").crop((0, 236, 768, 1344))                         # no faces left above row 236
    bg = dark_blur(cover(h4))
    fg = h4.resize((W, round(h4.height * W / h4.width)), Image.LANCZOS)   # 1080x1558
    mask = Image.new("L", fg.size, 0)
    mask.paste(255, (0, 16, fg.width, fg.height))
    bg.paste(fg, (0, 200), mask.filter(ImageFilter.GaussianBlur(8)))   # sock knot at y ~750, clear of title and captions
    bg.save("img/H4.jpg", quality=95)
    # Pixabay 6848160 (a white rat on a palm, 1280x851): the rat and the hand (x 60-700) set full width from y 480 on a
    # blurred copy, so the rat's head sits under a two-line title; sharper than a 2,3x cover crop
    r = Image.open("img/6848160.jpg").convert("RGB")
    rc = r.crop((60, 0, 700, r.height))
    bg = dark_blur(cover(rc))
    fg = rc.resize((W, round(rc.height * W / rc.width)), Image.LANCZOS)      # 1080x1436
    mask = Image.new("L", fg.size, 0)
    mask.paste(255, (0, 16, fg.width, fg.height))
    bg.paste(fg, (0, 480), mask.filter(ImageFilter.GaussianBlur(8)))
    bg.save("img/6848160v.jpg", quality=95)
    print("img/H1.jpg H2.jpg H3.jpg H4.jpg H5.jpg 6848160v.jpg")


if __name__ == "__main__":
    import sys
    for a in sys.argv[1:] or ["vo", "images"]:
        {"vo": vo, "images": images}[a]()
