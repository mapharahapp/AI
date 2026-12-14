"""Prep for Titik Heran #119 (Columbus tasted chilli and called it pepper; Nusantara's sambal had no chilli before the
16th century and the word cabai comes from cabya, the Javanese long pepper), run in the episode work dir.
vo: the v4 take (vo119.mp3, 33,92 s) runs long, so "Dia nulis:" (13,88-14,97 s, quiet at both joints: -89 and -69 dB)
  is cut and stays on screen as a title ("DIA NULIS:"), as the naskah planned; the words after it move up.
  vocut writes vo119c.wav and w119.json (from w119_scribe.json, the aligned take).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of the statue, the cobek and the spikes.
- Pixabay photos (1280 px wide, real, not AI): 3381359 (the bronze Columbus statue in Funchal, Madeira, the base
  inscribed CRISTOVAO COLOMBO; set on its own blurred copy so statue and inscription sit under the title),
  1305712 (a Borobudur relief), 2779828 (a basket of red chillies, for skema119 beda).
- Higgsfield images generated for this batch via MCP on 14 Dec 2026 (hf/*.png, Nano Banana 2 2K 1536x2752; the
  reference is CS, an admiral/logbook/chilli/cabya/cobek sheet): H1 (a cook's hands grind sambal in a stone cobek, cabe
  jawa, pepper, ginger, shallots, lime around it, not one chilli), H2 (THE ADMIRAL from behind writing his log by a
  candle; H2c its cut on the chillies and peppercorns on the table), H3 (the retake: a 16th-century Javanese jetty with
  baskets of chillies, a carrack offshore, the few people seen from behind; H3c its cut on the baskets; the first take
  H3a showed faces and is not used), H4 (cabe jawa spikes beside black pepper and a green pepper spike; H4c its cut for
  skema119 marga). All are labelled "ilustrasi"; the admiral never shows a face.
clips: 21198 (black peppercorns in a spoon) and 30090 (an old globe turning over the Caribbean) as a 1080x1080 cut of
  the 1920x1080 clip on its own blurred copy; 21198f.jpg, a still of the spoon, for skema119.
sampul: the background of the Canva cover (H2, the admiral writing by candlelight), see videos/sampul/src/.
usage: python3 prep119.py [vocut|images|clips|sampul]
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px, dark, clip

CUTS = [(13.88, 14.97)]   # "[curious] Dia nulis:" (take seconds)


def vocut():
    sr, xf = 44100, 441
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", "vo119.mp3", "-ac", "1", "-ar", str(sr),
                                               "-f", "f32le", "-"]), np.float32)
    rmp = np.linspace(0, 1, xf, dtype=np.float32)
    y, last = None, 0
    for c0, c1 in CUTS + [(len(x) / sr, None)]:
        p = x[last:int(c0 * sr)]
        y = p if y is None else np.concatenate([y[:-xf], y[-xf:] * (1 - rmp) + p[:xf] * rmp, p[xf:]])
        last = int(c1 * sr) if c1 else 0
    with wave.open("vo119c.wav", "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    words = json.load(open("w119_scribe.json"))["words"]
    out = []
    for w in words:
        if any(c0 <= w["start"] < c1 for c0, c1 in CUTS):   # "Dia", "nulis:" and the tag before them
            continue
        d = sum(c1 - c0 + xf / sr for c0, c1 in CUTS if w["start"] >= c1)
        out.append(dict(w, start=round(w["start"] - d, 3), end=round(w["end"] - d, 3)))
    json.dump({"words": out}, open("w119.json", "w"))
    print(f"vo119c.wav {len(y) / sr:.2f}s, w119.json {len(out)} words (dropped {len(words) - len(out)})")


def images():
    framed(px(3381359), (230, 0, 950, 853), 520, dark=0.55).save("img/3381359v.jpg", quality=95)
    framed(px(1305712), (80, 0, 1200, 960), 560, dark=0.55).save("img/1305712v.jpg", quality=95)
    h1 = src("H1")
    shift(cover(h1), 100).save("img/H1.jpg", quality=95)
    cover(h1, (160, 600, 1360, 2733)).save("img/H1c.jpg", quality=95)
    h2 = src("H2")
    cover(h2).save("img/H2.jpg", quality=95)
    cover(h2, (536, 817, 1536, 2595)).save("img/H2c.jpg", quality=95)
    h3 = src("H3")
    shift(cover(h3), -200).save("img/H3.jpg", quality=95)
    cover(h3, (436, 974, 1536, 2752), pos=0.5).save("img/H3c.jpg", quality=95)
    h4 = src("H4")
    cover(h4).save("img/H4.jpg", quality=95)
    cover(h4, (100, 543, 1200, 2498)).save("img/H4c.jpg", quality=95)
    print("img/3381359v, 1305712v, H1, H1c, H2, H2c, H3, H3c, H4, H4c")


def clips():
    clip(21198, 420, 480, 2.0, 4)
    clip(30090, 560, 430, 6.0, 5)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "12", "-i", "clips/21198.mp4", "-frames:v", "1",
                    "-q:v", "2", "img/21198f.jpg"], check=True)
    print("clips/21198v.mp4, clips/30090v.mp4, img/21198f.jpg")


def sampul():
    """Background of the Canva cover: H2 (the admiral writing by candlelight), top darkened for the headline."""
    im = cover(src("H2"))
    dark(im, [(0, 0.7), (600, 0.5), (820, 0.0), (1500, 0.0), (1700, 0.4), (1919, 0.6)]).save(
        "119-latar-sampul.jpg", quality=93)
    print("119-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["vocut", "images", "clips"]:
        globals()[a]()
