"""Prep for Titik Heran #95 (selfie monyet Sulawesi digugat), run in the episode work dir.
vocut: the take (vo95.mp3, 33,9 s) cut to vo95c.wav: the optional "Kini," (25,90-26,66 s, inside the quiet after
  "cipta." up to the gap before "kasus") goes, as the naskah allows over 31 s; the words in w95_scribe.json are shifted
  into w95.json. Tempo falls from 1,099 to ~1,07. ("lalu" in "Peta lalu menggugat" has no quiet edge, so it stays.)
images: Arif's Higgsfield uploads img/H1_orig.png .. H4_orig.png (95-H1 .. 95-H4) -> img/H1.jpg .. H4.jpg, 1080x1920.
- H1 (photographer from behind, the yaki touching the camera on its tripod) and H4 (the yaki behind a judge's bench, the
  cover) are 1440x2560 and only scaled; H1 shows no more of the photographer's face than an ear.
- H2 (the yaki in the plaintiff's chair, a made-up lawyer) came 768x1344 and is scaled up to cover.
- H3 (the yaki before a laptop showing a digital painting) came 768x1344 with black bands (rows 0-140, 1204-1343): the
  picture between them is set full width at y 120 on a blurred copy, so the laptop screen sits above the captions.
usage: python3 prep95.py [vocut|images]
"""
import json
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageFilter

W, H = 1080, 1920
CUTS = [(25.90, 26.66)]   # seconds in vo95.mp3


def vocut():
    sr, xf = 44100, 441
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", "vo95.mp3", "-ac", "1", "-ar", str(sr),
                                               "-f", "f32le", "-"]), np.float32)
    rmp = np.linspace(0, 1, xf, dtype=np.float32)
    y, last = None, 0
    for c0, c1 in CUTS + [(len(x) / sr, None)]:
        p = x[last:int(c0 * sr)]
        y = p if y is None else np.concatenate([y[:-xf], y[-xf:] * (1 - rmp) + p[:xf] * rmp, p[xf:]])
        last = int(c1 * sr) if c1 else 0
    with wave.open("vo95c.wav", "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    words = json.load(open("w95_scribe.json"))["words"]
    out = []
    for w in words:
        if any(c0 <= w["start"] < c1 for c0, c1 in CUTS):   # "[excited]" and "Kini,"
            continue
        after = [(c0, c1) for c0, c1 in CUTS if w["start"] >= c0]
        d = sum(c1 - c0 + xf / sr for c0, c1 in after)
        joint = after[-1][0] - (d - (after[-1][1] - after[-1][0] + xf / sr)) if after else 0
        out.append(dict(w, start=round(max(w["start"] - d, joint), 3), end=round(w["end"] - d, 3)))
    json.dump({"words": out}, open("w95.json", "w"))
    print(f"vo95c.wav {len(y) / sr:.2f}s, w95.json {len(out)} words (dropped {len(words) - len(out)})")


def cover(im):
    k = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


def src(k):
    return Image.open(f"img/{k}_orig.png").convert("RGB")


def images():
    cover(src("H1")).save("img/H1.jpg", quality=95)
    cover(src("H2")).save("img/H2.jpg", quality=95)
    cover(src("H4")).save("img/H4.jpg", quality=95)
    h3 = src("H3").crop((0, 141, 768, 1203))                     # without the black bands
    bg = cover(h3).filter(ImageFilter.GaussianBlur(34))
    bg = Image.fromarray((np.asarray(bg, np.float32) * 0.5).astype(np.uint8))
    fg = h3.resize((W, round(h3.height * W / h3.width)), Image.LANCZOS)   # 1080x1493
    mask = Image.new("L", fg.size, 0)
    mask.paste(255, (0, 12, fg.width, fg.height - 12))
    bg.paste(fg, (0, 120), mask.filter(ImageFilter.GaussianBlur(8)))
    bg.save("img/H3.jpg", quality=95)
    print("img/H1.jpg H2.jpg H3.jpg H4.jpg")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["vocut", "images"]:
        {"vocut": vocut, "images": images}[a]()
