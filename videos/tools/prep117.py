"""Prep for Titik Heran #117 (Sosrobahu: Tjokorda Raka Sukawati saw a jacked-up car spin on a slick of oil and turned
the idea into the hydraulic turntable that swings 480-tonne pier heads of the Cawang-Tanjung Priok toll road
90 degrees), run in the episode work dir.
vocut: the take (vo117.mp3, 35,04 s) is over the 33 s line, so the naskah's first optional words go: "Dari situ"
  (12,245-12,790 s: from the end of "dongkrak!" to the onset of "lahir", a clean dip on both sides), which leaves
  "Lahir Sosrobahu."; still 34,5 s, so "dan berhasil!" goes too (25,250-26,600 s: inside the silences after
  "malam..." and before "Manila", whose [dramatic] tag pause stays) and 0,35 s of the take's own room tone go back in, so BERHASIL! (on screen) has
  its beat. vo117c.wav is 33,5 s; the words of w117_scribe.json are shifted into w117.json ("lahir" starts
  at the joint: the TTS alignment had it 0,3 s late). render.py then tightens the pauses (TIGHT).
video: the opening shots are real Pixabay videos used as they are (render.py crops them): 177412 (a mechanic works
  under the open hood of a car, vertical) and 220487 (drone shot of an elevated road with traffic, vertical).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
  (y 1210-1400) stay clear of the car, the hands and the pier heads.
- Higgsfield images generated for this batch via MCP on 13 Dec 2026 (hf/*.png, Nano Banana 2 2K 1536x2752; the
  reference for the engineer and the car is CS, a back/hands/car sheet, and for the garage H1): H1 (THE ENGINEER
  from behind beside THE CAR on a red bottle jack, the rear wheels in a pool of oil) as it is and H1c its cut on
  the jack and the oil; H2 (his hands push the rear fender, curved oil smears on the floor) as it is; H4 (the night
  site: the T-shaped pier head spans ACROSS the avenue, traffic underneath; generated first, from the prompt of H3)
  and H3 (the same site and camera with the pier head turned PARALLEL to the avenue, made from H4) both moved down
  360 px so the pier head sits under the title, H4b the bottom of H4 (the traffic under the arm); H5 (two steel discs
  with a film of oil between them) as it is; H6 (a modern elevated toll road curving through a tropical city at
  sunset) as it is; H7 (the car on its jack in the oil, a pier head rising behind the garage) as it is. All are
  labelled "ilustrasi"; the engineer is invented and never shows his face.
sampul: the background of the Canva cover (H7), see videos/sampul/src/.
usage: python3 prep117.py [vocut|images|sampul]
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, src, dark


CUTS = [(12.245, 12.790, 0), (25.250, 26.600, 0.35)]   # seconds in vo117.mp3, then seconds of pause put back
TONE = (26.52, 26.76)   # the take's own room tone, between "berhasil!" and "Manila"


def vocut():
    sr, xf = 44100, 441
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", "vo117.mp3", "-ac", "1", "-ar", str(sr),
                                               "-f", "f32le", "-"]), np.float32)
    tone = x[int(TONE[0] * sr):int(TONE[1] * sr)]
    rmp = np.linspace(0, 1, xf, dtype=np.float32)
    y, last = None, 0
    for c0, c1, pad in CUTS + [(len(x) / sr, None, 0)]:
        p = x[last:int(c0 * sr)]
        y = p if y is None else np.concatenate([y[:-xf], y[-xf:] * (1 - rmp) + p[:xf] * rmp, p[xf:]])
        if pad:   # the pause after "malam..." is too short for BERHASIL! once "dan berhasil!" is gone
            t = np.tile(tone, int(pad * sr / len(tone)) + 1)[:int(pad * sr)]
            y = np.concatenate([y[:-xf], y[-xf:] * (1 - rmp) + t[:xf] * rmp, t[xf:]])
        last = int(c1 * sr) if c1 else 0
    with wave.open("vo117c.wav", "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    words = json.load(open("w117_scribe.json"))["words"]
    out = []
    for w in words:
        if w["text"].strip(",.!").lower() in ("dari", "situ", "dan", "berhasil") and \
                (12.2 <= w["start"] < 13.0 or 25.4 <= w["start"] < 26.6):   # the cut words
            continue
        if any(c0 <= w["start"] < c1 for c0, c1, _ in CUTS):   # and the tag inside the cut
            continue
        d = sum(c1 - c0 + xf / sr - (pad - xf / sr if pad else 0) for c0, c1, pad in CUTS if w["start"] >= c0)
        start = CUTS[0][0] if w["text"] == "lahir" else w["start"] - d
        out.append(dict(w, start=round(start, 3), end=round(w["end"] - d, 3)))
    json.dump({"words": out}, open("w117.json", "w"))
    print(f"vo117c.wav {len(y) / sr:.2f}s, w117.json {len(out)} words (dropped {len(words) - len(out)})")


def images():
    h1 = src("H1")
    cover(h1).save("img/H1.jpg", quality=95)
    cover(h1, (0, 974, 1000, 2752)).save("img/H1c.jpg", quality=95)
    cover(src("H2")).save("img/H2.jpg", quality=95)
    shift(cover(src("H3")), -360).save("img/H3.jpg", quality=95)
    h4 = src("H4")
    shift(cover(h4), -360).save("img/H4.jpg", quality=95)
    cover(h4, (300, 1350, 1536, 2752)).save("img/H4b.jpg", quality=95)
    cover(src("H5")).save("img/H5.jpg", quality=95)
    cover(src("H6")).save("img/H6.jpg", quality=95)
    cover(src("H7")).save("img/H7.jpg", quality=95)
    print("img/H1..H7.jpg, H1c, H4b")


def sampul():
    """Background of the Canva cover: H7 (the car on its jack, the pier head behind), top and bottom darkened."""
    im = cover(src("H7"))
    dark(im, [(0, 0.8), (520, 0.6), (760, 0.0), (1500, 0.0), (1700, 0.45), (1919, 0.6)]).save(
        "117-latar-sampul.jpg", quality=93)
    print("117-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"vocut": vocut, "images": images, "sampul": sampul}[a]()
