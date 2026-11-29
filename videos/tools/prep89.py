"""Prep for Titik Heran #89 (run in the episode work dir).
vocut: the take (vo89.mp3, 33,0 s) cut to vo89c.wav: "Bahkan," (25,20-26,29 s, from the quiet after "mengelusnya." to
  the dip just before "komodo") goes, as the naskah allows over 33 s; Scribe's words (w89_scribe.json) are shifted
  into w89.json. Tempo falls from 1,109 to ~1,07.
crops: img/H1k.jpg (H1 on the crate, the keepers and the peeking Komodo), img/H2k.jpg (H2 on the egg and the
  stroking hand, below the curator's hat). Sources: Claude's Higgsfield PNGs (1440x2560) in ../hf/.
usage: python3 prep89.py [vocut|crops]
"""
import json, subprocess, sys, wave
import numpy as np
from PIL import Image

CUTS = [(25.20, 26.29)]   # seconds in vo89.mp3


def vocut():
    sr, xf = 44100, 441
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", "vo89.mp3", "-ac", "1", "-ar", str(sr),
                                               "-f", "f32le", "-"]), np.float32)
    rmp = np.linspace(0, 1, xf, dtype=np.float32)
    y, last = None, 0
    for c0, c1 in CUTS + [(len(x) / sr, None)]:
        p = x[last:int(c0 * sr)]
        y = p if y is None else np.concatenate([y[:-xf], y[-xf:] * (1 - rmp) + p[:xf] * rmp, p[xf:]])
        last = int(c1 * sr) if c1 else 0
    with wave.open("vo89c.wav", "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    words = json.load(open("w89_scribe.json"))["words"]
    out = []
    for w in words:
        if any(c0 <= w["start"] < c1 for c0, c1 in CUTS):   # "[excited]" and "Bahkan,"
            continue
        after = [(c0, c1) for c0, c1 in CUTS if w["start"] >= c0]
        d = sum(c1 - c0 + xf / sr for c0, c1 in after)
        joint = after[-1][0] - (d - (after[-1][1] - after[-1][0] + xf / sr)) if after else 0
        out.append(dict(w, start=round(max(w["start"] - d, joint), 3), end=round(w["end"] - d, 3)))
    json.dump({"words": out}, open("w89.json", "w"))
    print(f"vo89c.wav {len(y) / sr:.2f}s, w89.json {len(out)} words (dropped {len(words) - len(out)})")


def crops():
    def crop(src, box, dst):
        Image.open(src).convert("RGB").crop(box).resize((1080, 1920), Image.LANCZOS).save(dst, quality=93)
        print(dst, box)
    crop("../hf/89-H1.png", (380, 260, 1280, 1860), "img/H1k.jpg")
    crop("../hf/89-H2.png", (420, 960, 1320, 2560), "img/H2k.jpg")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["vocut", "crops"]:
        {"vocut": vocut, "crops": crops}[a]()
