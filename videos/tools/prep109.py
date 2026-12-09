"""Prep for Titik Heran #109 (Snowball, kakatua yang diserahkan ke penampungan bersama CD Backstreet Boys dan terbukti
bisa joget mengikuti irama; jenisnya asli Kepulauan Aru), run in the episode work dir.
vocut: the take (vo109.mp3, 35,84 s) is far over the 33 s line: even with every plain pause tightened and the two
  optional words of the naskah cut ("pemiliknya", the second "lagunya") the tempo would be 1,15. So one whole
  sentence goes instead, cut at its own pauses (no splice inside a phrase): "Gerakannya ada empat belas, nggak pernah
  dilatih." (25,50-29,02 s: from 0,10 s after "irama!" to 0,25 s before "Dan"). Its fact stays on screen as a label
  ("14 gerakan berbeda, tanpa dilatih (Keehn dkk. 2019)"). vo109c.wav is 32,3 s; the words of w109_scribe.json are
  shifted into w109.json.
images: every still of the reel as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the
captions (y 1210-1400) stay clear of the bird's head and the key props.
- Higgsfield images generated for this batch via MCP on 9 Dec 2026 (hf/*.png, Nano Banana 1536x2752): H3b (the head bob
  beside the silver CD boombox; the Seedream anchor hf/H3.png drew a vinyl turntable, so it was redone with the
  boombox and saved as img/H3.jpg) and H4 (one foot lifted, wings open) are moved down 80 px; H2 (a hand presses play,
  the bird turns its head) is moved up 200 px, so the finger on the button stays above the captions; H5 (the
  experiment: camera, speaker, laptop with a waveform) is moved down 60 px; H1 (the carrier on the rescue's counter,
  a plain CD and a blank note on top, two hands) is moved up 250 px, so the bird behind the wire door stays above the
  captions. People appear only as hands; the CD is plain (no album art).
- Pixabay photos: 864402 (a CD in a player's tray) and 220005 (gloved hands with a pipette and a dish; the cut starts
  below the blurred face) are set as a sharp picture on a blurred, darkened copy of themselves (framed); 8409655 (a
  sulphur-crested cockatoo in a gum tree, NOT Snowball) fills the frame, moved down 190 px.
clips: 48731 (a cockatoo behind aviary mesh, 1920x1080, NOT Snowball) as two cuts on the clip's own blurred copy:
  a = 1080x1080 around the bird, b = a closer 760x760 cut of its head and chest, both brightened a little;
  190511 (a cockatoo holding its foot to its beak, NOT Snowball) as a 1080x1080 cut.
sampul: the background of the Canva cover (H4 with a soft dark area for the headline), see videos/sampul/src/.
usage: python3 prep109.py [vocut|images|clips|sampul]
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import W, H, cover, shift, framed, src, px, dark

CUTS = [(25.50, 29.02)]   # seconds in vo109.mp3


def vocut():
    sr, xf = 44100, 441
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", "vo109.mp3", "-ac", "1", "-ar", str(sr),
                                               "-f", "f32le", "-"]), np.float32)
    rmp = np.linspace(0, 1, xf, dtype=np.float32)
    y, last = None, 0
    for c0, c1 in CUTS + [(len(x) / sr, None)]:
        p = x[last:int(c0 * sr)]
        y = p if y is None else np.concatenate([y[:-xf], y[-xf:] * (1 - rmp) + p[:xf] * rmp, p[xf:]])
        last = int(c1 * sr) if c1 else 0
    with wave.open("vo109c.wav", "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    words = json.load(open("w109_scribe.json"))["words"]
    out = []
    for w in words:
        if any(c0 <= w["start"] < c1 for c0, c1 in CUTS):   # the cut sentence and its tag
            continue
        after = [(c0, c1) for c0, c1 in CUTS if w["start"] >= c0]
        d = sum(c1 - c0 + xf / sr for c0, c1 in after)
        joint = after[-1][0] - (d - (after[-1][1] - after[-1][0] + xf / sr)) if after else 0
        out.append(dict(w, start=round(max(w["start"] - d, joint), 3), end=round(w["end"] - d, 3)))
    json.dump({"words": out}, open("w109.json", "w"))
    print(f"vo109c.wav {len(y) / sr:.2f}s, w109.json {len(out)} words (dropped {len(words) - len(out)})")


def images():
    shift(cover(src("H3b")), -80).save("img/H3.jpg", quality=95)
    shift(cover(src("H4")), -80).save("img/H4.jpg", quality=95)
    shift(cover(src("H2")), 200).save("img/H2.jpg", quality=95)
    shift(cover(src("H5")), -60).save("img/H5.jpg", quality=95)
    shift(cover(src("H1")), 250).save("img/H1.jpg", quality=95)
    framed(px(864402), (0, 60, 1000, 853), 600).save("img/864402v.jpg", quality=95)
    framed(px(220005), (0, 500, 853, 1280), 560, dark=0.6).save("img/220005v.jpg", quality=95)
    shift(cover(px(8409655), pos=1.0), -190).save("img/8409655v.jpg", quality=95)
    print("img/H1..H5.jpg, img/*v.jpg")


def clip(i, out, x0, y0c, size, y0, ss, t, eq="eq=brightness=0.0"):
    """a size x size cut (from x0, y0c) of a 1920x1080 clip scaled to 1080x1080, its top at y0, on the clip's own
    blurred, darkened cover; eq is applied to the cut"""
    vf = (f"[0:v]fps=30,scale=1920:1080,split[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=30,"
          f"eq=brightness=-0.10:saturation=0.8[bg];"
          f"[b]crop={size}:{size}:{x0}:{y0c},scale=1080:1080:flags=lanczos,{eq}[fg];[bg][fg]overlay=0:{y0},format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(t), "-i", f"clips/{i}.mp4",
                    "-filter_complex", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                    f"clips/{out}.mp4"], check=True)


def clips():
    bright = "eq=brightness=0.07:contrast=1.12:saturation=1.15"
    clip(48731, "48731a", 362, 0, 1080, 560, 0.3, 4, bright)
    clip(48731, "48731b", 522, 0, 760, 560, 5.0, 4, bright)
    clip(190511, "190511v", 0, 0, 1080, 560, 1.0, 5)
    print("clips/48731a.mp4, 48731b.mp4, 190511v.mp4")


def sampul():
    """Background of the Canva cover: H4 (one foot lifted, wings open) moved down 330 px, the strip on top filled
    with a strong blur of the wall, top and bottom darkened for the text."""
    from PIL import Image, ImageDraw, ImageFilter
    n = 330
    im = shift(cover(src("H4")), -n)
    f = 240                                       # the blurred strip fades into the picture over 240 px
    top = im.crop((0, n, W, n + 250)).filter(ImageFilter.GaussianBlur(60)).resize((W, n + f))
    m = Image.new("L", (W, n + f), 255)
    d = ImageDraw.Draw(m)
    for y in range(f):
        d.line((0, n + f - 1 - y, W, n + f - 1 - y), fill=int(255 * y / f))
    im.paste(top, (0, 0), m)
    dark(im, [(0, 0.80), (560, 0.66), (780, 0.0), (1500, 0.0), (1700, 0.45), (1919, 0.6)]).save(
        "109-latar-sampul.jpg", quality=93)
    print("109-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images", "clips"]:
        {"vocut": vocut, "images": images, "clips": clips, "sampul": sampul}[a]()
