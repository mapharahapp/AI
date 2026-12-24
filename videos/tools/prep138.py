"""Prep for Titik Heran #138 (Neil the Seal, a southern elephant seal of about a ton in Tasmania, sleeps across driveways and
wrestles cars; interim protection order and draft management plan, 15 Nov 2026), run in the episode work dir.
vo: the v4 take (vo138.mp3, 32,99 s); w138.json holds the script's words with the timings Scribe heard (67 words).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real elephant seals, at most 1280 px; stock animals, not Neil): 3873680 (flat on the sand, looks at the
  camera: the frame the reel opens on), 5027743 (the side-eye), 5027744 (asleep on its back), 337608 (mouth wide open),
  3175407 (two of them chest to chest). Each is set as a sharp picture on its own blurred copy.
- Muse Image 2.0 images generated for this batch on Higgsfield, 24 Dec 2026 (hf/*.png, 1536x2736, character sheet CS and
  the empty street LOC as references): H1 (asleep across a driveway, the car can't get out) moved up 200 px, H2 (chin on a
  leaning post) cut in a little and moved up 90 px, H3 (leans on the car) moved up 50 px, H4 (alone on the road), H5 (asleep
  on the grass, cones and cars far behind; skema138.py pans over it). All are labelled "ilustrasi".
clips: 105226 (a black rooster, beak shut, 5,95-8,55 s of the clip slowed to 4,1 s) as a 1080x1080 cut on its own blurred
  cover, the framing #139 opens on.
sampul: the backgrounds of the flyer-carousel covers (138A, 138B).
usage: python3 prep138.py [images] [clips] [sampul]
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import W, H, cover, shift, framed, src, px, dark
from skema11 import FPS


def images():
    framed(px(3873680), (440, 170, 1160, 851), 440).save("img/3873680v.jpg", quality=95)
    framed(px(5027743), (260, 80, 1060, 853), 430).save("img/5027743v.jpg", quality=95)
    framed(px(5027744), (280, 110, 1080, 853), 450).save("img/5027744v.jpg", quality=95)
    framed(px(337608), (420, 240, 1140, 960), 440).save("img/337608v.jpg", quality=95)
    framed(px(3175407), (200, 0, 1010, 850), 560).save("img/3175407v.jpg", quality=95)
    shift(cover(src("H1")), 200).save("img/H1.jpg", quality=95)
    shift(cover(src("H2"), box=(236, 425, 1536, 2736)), 90).save("img/H2.jpg", quality=95)
    shift(cover(src("H3")), 50).save("img/H3.jpg", quality=95)
    cover(src("H4"), box=(100, 620, 1290, 2736)).save("img/H4.jpg", quality=95)
    print("img/3873680v, 5027743v, 5027744v, 337608v, 3175407v, H1, H2, H3, H4")


def remap(path, x0, y0, times, out):
    """a 1080x1080 cut (from x0) of a 1920x1080 clip on its own blurred, darkened cover, one output frame per source time
    in times; between two source frames the nearest is taken while the clip plays at its own speed, a blend while slowed"""
    fps = 25
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"crop=1080:1080:{x0}:0", "-f", "rawvideo", "-pix_fmt",
                        "rgb24", "-"], capture_output=True, check=True).stdout
    raw = np.frombuffer(p, np.uint8).reshape(-1, 1080, 1080, 3)
    m = Image.new("L", (W, 1080), 0)
    m.paste(255, (0, 12, W, 1080 - 12))
    m = m.filter(ImageFilter.GaussianBlur(7))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out],
                           stdin=subprocess.PIPE)
    for k, t in enumerate(times):
        v = min(max(t * fps, 0), len(raw) - 1)
        slow = 0 < k and abs(t - times[k - 1]) < 0.9 / FPS
        i = int(v)
        a = Image.fromarray(raw[i])
        if slow and i + 1 < len(raw):
            a = Image.blend(a, Image.fromarray(raw[i + 1]), v - i)
        elif not slow:
            a = Image.fromarray(raw[round(v)])
        s = a.resize((270, 270)).resize((480, 480)).crop((105, 0, 375, 480)).filter(ImageFilter.GaussianBlur(9))
        bg = s.resize((W, H), Image.BICUBIC).point(lambda q: round(q * 0.62))
        bg.paste(a, (0, y0), m)
        enc.stdin.write(bg.tobytes())
    enc.stdin.close()
    enc.wait()


def clips():
    n = round(4.1 * FPS)
    remap("clips/105226.mp4", 740, 520, list(np.linspace(5.95, 8.55, n)), "clips/105226v.mp4")
    print("clips/105226v.mp4")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 138A = the seal asleep across the
    driveway (H1) moved down under a dark band for the headline; 138B = the empty street (LOC), the scene
    the parking ticket hangs in front of."""
    dark(shift(cover(src("H1")), -120), [(0, 0.6), (760, 0.5), (1000, 0.0), (1920, 0.0)]).save("138A.jpg", quality=92)
    cover(src("LOC")).save("138B.jpg", quality=92)
    print("138A.jpg, 138B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images", "clips"]:
        globals()[a]()
