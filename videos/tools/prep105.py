"""Prep for Titik Heran #105 (arwana dioperasi plastik di Singapura vs jadi lauk di Tanjungbalai), run in the episode work dir.
vocut: the take (vo105.mp3, 33,7 s, over the naskah's 33 s line) cut to vo105c.wav: the optional "cuma" in "Ayahnya cuma
  bilang" has no quiet edge before "bilang", so the second optional cut goes instead: "super red" (14,97-15,66 s, from
  the hiss of "s" after "arwana" to the low point before "ayahnya"); the words in w105_scribe.json are shifted into
  w105.json. Without the cut the tempo was 1,126.
images: the Higgsfield images generated for this batch via MCP on 7 Dec 2026 (hf/*.png) -> img/H1.jpg .. H5.jpg, 1080x1920.
- H1 (Seedream 4.5, 1440x2560: the arwana on a wet towel, gloved hands with tweezers near its eye): the model drew the
  vet's face at the top, so the frame starts at y 420 (hands, tweezers, fish).
- H2 (the girls from behind at the aquarium) and H3 (small hands lift the arwana out in a green net) are Nano Banana
  Pro 1536x2752, only scaled.
- H4 (the father films the fried fish on his phone, the girls at the table): the father's ear and cheek and the girls'
  cheeks are put out of focus (they stand for real people); H4b is its punch-in on the phone and the plate.
- H5 (second take, Seedream 4.5: over a 1970s fisherman's shoulder, a wild silvery arwana on a basket of common river
  fish): only scaled. The first take (hf/H5a.png) drew a forked-tail milkfish, not an arwana, and is not used.
usage: python3 prep105.py [vocut|images]
"""
import json
import subprocess
import sys
import wave

import numpy as np

from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920
CUTS = [(14.97, 15.66)]   # seconds in vo105.mp3


def vocut():
    sr, xf = 44100, 441
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", "vo105.mp3", "-ac", "1", "-ar", str(sr),
                                               "-f", "f32le", "-"]), np.float32)
    rmp = np.linspace(0, 1, xf, dtype=np.float32)
    y, last = None, 0
    for c0, c1 in CUTS + [(len(x) / sr, None)]:
        p = x[last:int(c0 * sr)]
        y = p if y is None else np.concatenate([y[:-xf], y[-xf:] * (1 - rmp) + p[:xf] * rmp, p[xf:]])
        last = int(c1 * sr) if c1 else 0
    with wave.open("vo105c.wav", "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    words = json.load(open("w105_scribe.json"))["words"]
    out = []
    for w in words:
        if any(c0 <= w["start"] < c1 for c0, c1 in CUTS):   # "super" and "red"
            continue
        after = [(c0, c1) for c0, c1 in CUTS if w["start"] >= c0]
        d = sum(c1 - c0 + xf / sr for c0, c1 in after)
        joint = after[-1][0] - (d - (after[-1][1] - after[-1][0] + xf / sr)) if after else 0
        out.append(dict(w, start=round(max(w["start"] - d, joint), 3), end=round(w["end"] - d, 3)))
    json.dump({"words": out}, open("w105.json", "w"))
    print(f"vo105c.wav {len(y) / sr:.2f}s, w105.json {len(out)} words (dropped {len(words) - len(out)})")


def cover(im, box=None, pos=0.5):
    if box:
        im = im.crop(box)
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0, y0 = round((im.width - W) * pos), (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


def src(k):
    return Image.open(f"hf/{k}.png").convert("RGB")


def defocus(im, boxes, sigma=14, feather=26):
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    for b in boxes:
        d.ellipse(b, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(im.filter(ImageFilter.GaussianBlur(sigma)), im, m)


def images():
    cover(src("H1"), (0, 420, 1440, 2560), pos=0.6).save("img/H1.jpg", quality=95)
    for k in ("H2", "H3", "H5"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    h4 = defocus(src("H4"), [(420, 540, 640, 880), (430, 1340, 620, 1730), (1080, 1480, 1220, 1710)])
    cover(h4).save("img/H4.jpg", quality=95)
    cover(h4, (560, 740, 1150, 1789)).save("img/H4b.jpg", quality=95)
    print("img/H1.jpg .. H5.jpg, H4b.jpg")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"vocut": vocut, "images": images}[a]()
