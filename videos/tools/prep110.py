"""Prep for Titik Heran #110 (Walter Arnold, the first speeding ticket on record: 8 mph = 13 km/jam, Kent, Jan 1896,
caught by a constable on a bicycle), run in the episode work dir.
vo: the v4 take (vo110.mp3, 30,59 s, w110_raw.json from the ElevenLabs timings) has almost no air between "Dan..." and
  "ketangkep!" (70 ms), so that beat grows by 0,35 s, filled with the room tone of the quiet after "ketangkep!"
  (mirrored back and forth, 5 ms crossfades); every word after it moves down. Writes vo110pad.wav and w110.json.
  render.py then tightens the plain pauses (TIGHT) and keeps the dramatic ones whole.
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
  (y 1210-1400) stay clear of faces and key props.
- Higgsfield images generated for this batch via MCP on 10 Dec 2026 (hf/*.png, Nano Banana 1536x2752 unless noted):
  H1 (Arnold from behind in his car in a Kent village, villagers watching) moved down 250 px and H1c its cut
  on Arnold's back and the villagers, H2 (a man with a red flag
  walks ahead of a car) down 160, H3 (the car alone on an empty country road) as it is, H4 (Seedream 4.5, 1440x2560:
  the constable rides his bicycle toward the camera) only as a cut on the constable, which also leaves out the parked
  car behind him, H4b (the constable from behind chasing the car) down 200, H4bc its cut on the car ahead, H5 (the
  constable writes in his notebook beside the stopped car, the driver from behind) down 320. Arnold is never seen
  from the front: he was a real person; the constable is invented (the real one is not named in the sources used).
- Pixabay cut-outs (transparent PNGs): 2448349 (a Benz Patent-Motorwagen 1886 replica, NOT Arnold's car; a = whole
  car, b = the seat and the big wheel) and 1498339 (a British police helmet) are set on a dark backdrop with a soft
  glow behind them.
clips: 65202 (a CG speedometer, 1920x1080, 25 fps): 0,6-1,13 s, where the needle leaves 0 and reaches about 13, slowed
  4x (frames blended to 30 fps) and then held, as the left 1440x1080 (the numbers) scaled to 1080x810; 157437 (feet walking in a park)
  as a 1080x1080 cut (prep108.clip).
sampul: the background of the Canva cover (the H4 cut, the constable on his bicycle), see videos/sampul/src/.
usage: python3 prep110.py [vo|images|clips|sampul]
"""
import json
import os
import shutil
import subprocess
import sys
import wave

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import W, H, cover, shift, src, dark
from prep108 import clip

SR = 44100


def grow(ep, adds):
    """Grow pauses of vo{ep}.mp3: adds = [(word, seconds, gap_start, gap_end, tone_start, tone_end)]; the pause is
    grown in the middle of the gap after that word, filled with the room tone between tone_start and tone_end.
    Reads w{ep}_raw.json (moved there from w{ep}.json the first time), writes vo{ep}pad.wav and w{ep}.json."""
    if not os.path.exists(f"w{ep}_raw.json"):
        shutil.move(f"w{ep}.json", f"w{ep}_raw.json")
    x = np.frombuffer(subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", f"vo{ep}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32)
    n = len(x) // 441
    lvl = 20 * np.log10(np.sqrt((x[:n * 441].reshape(n, 441) ** 2).mean(1)) + 1e-9)  # 10 ms frames
    words = json.load(open(f"w{ep}_raw.json"))["words"]
    texts = [w["text"] for w in words]
    cuts = []
    for word, add, g0, g1, t0, t1 in adds:
        assert word in texts, word
        assert (lvl[int(g0 * 100):int(g1 * 100)] < -40).all(), (word, "gap not quiet")
        assert (lvl[int(t0 * 100):int(t1 * 100)] < -40).all(), (word, "tone not quiet")
        cuts.append(((g0 + g1) / 2, add, t0, t1))
    cuts.sort()
    xf = 220  # 5 ms crossfades
    ramp = np.linspace(0, 1, xf, dtype=np.float32)
    y, last = [], 0
    for m, add, s, e in cuts:
        tone = x[int(s * SR):int(e * SR)]
        need = int(add * SR) + 2 * xf
        fill = np.concatenate([tone, tone[::-1]] * (need // (2 * len(tone)) + 1))[:need]
        a = x[last:int(m * SR)]
        y += [a[:-xf], a[-xf:] * (1 - ramp) + fill[:xf] * ramp, fill[xf:-xf]]
        b = x[int(m * SR):int(m * SR) + xf]
        y.append(fill[-xf:] * (1 - ramp) + b * ramp)
        last = int(m * SR) + xf
    y.append(x[last:])
    y = np.concatenate(y)
    with wave.open(f"vo{ep}pad.wav", "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    out = []
    for w in words:
        st = sum(add for m, add, *_ in cuts if w["start"] >= m)
        en = sum(add for m, add, *_ in cuts if w["end"] > m)
        out.append(dict(w, start=round(w["start"] + st, 3), end=round(w["end"] + en, 3)))
    json.dump({"words": out}, open(f"w{ep}.json", "w"), ensure_ascii=False)
    print(" ".join(f"{m:.2f}s +{add:.2f}" for m, add, *_ in cuts) + f": {len(x) / SR:.2f}s -> {len(y) / SR:.2f}s")


def vo():
    grow("110", [("Dan...", 0.35, 27.18, 27.25, 27.75, 28.15)])


def cut(i):
    """a Pixabay cut-out (a transparent PNG saved under img/{i}.jpg)"""
    return Image.open(f"img/{i}.jpg").convert("RGBA")


def cutout(im, box, w, y0, glow=(70, 64, 58)):
    """the box of a cut-out scaled to w px wide, centred, its top at y0, on a dark backdrop with a soft warm glow
    behind the object (no fake scenery)"""
    im = im.crop(box)
    fg = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cy = y0 + fg.height / 2
    r = np.sqrt(((xx - W / 2) / 700) ** 2 + ((yy - cy) / 800) ** 2)
    k = np.clip(1 - r, 0, 1)[..., None] ** 1.6
    bg = (np.array([12, 12, 14], np.float32) + k * np.array(glow, np.float32)).astype(np.uint8)
    bg = Image.fromarray(bg).convert("RGBA")
    bg.alpha_composite(fg, ((W - w) // 2, y0))
    return bg.convert("RGB")


def images():
    shift(cover(src("H1")), -250).save("img/H1.jpg", quality=95)
    cover(src("H1"), (560, 100, 1536, 1835)).save("img/H1c.jpg", quality=95)
    shift(cover(src("H2")), -160).save("img/H2.jpg", quality=95)
    cover(src("H3")).save("img/H3.jpg", quality=95)
    cover(src("H4"), (560, 0, 1360, 1422)).save("img/H4c.jpg", quality=95)
    shift(cover(src("H4b")), -200).save("img/H4b.jpg", quality=95)
    cover(src("H4b"), (250, 159, 1250, 1937)).save("img/H4bc.jpg", quality=95)
    shift(cover(src("H5")), -320).save("img/H5.jpg", quality=95)
    cutout(cut(2448349), (0, 0, 1280, 937), 1060, 640).save("img/2448349a.jpg", quality=95)
    cutout(cut(2448349), (420, 80, 1180, 880), 1000, 620).save("img/2448349b.jpg", quality=95)
    cutout(cut(1498339), (0, 0, 984, 1280), 760, 640).save("img/1498339v.jpg", quality=95)
    print("img/H1..H5.jpg, H1c, H4c, H4bc, 2448349a|b, 1498339v")


def clips():
    vf = ("[0:v]setpts=4*PTS,minterpolate=fps=30:mi_mode=blend,tpad=stop_mode=clone:stop_duration=3,"
          "crop=1440:1080:0:0,split[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=30,"
          "eq=brightness=-0.12:saturation=0.8[bg];[b]scale=1080:810[fg];[bg][fg]overlay=0:560,format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.6", "-t", "0.53", "-i", "clips/65202.mp4",
                    "-filter_complex", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                    "clips/65202v.mp4"], check=True)
    clip(157437, 400, 280, 2.0, 5)
    print("clips/65202v.mp4, clips/157437v.mp4")


def sampul():
    """Background of the Canva cover: the H4 cut (the constable on his bicycle, face at y ~800), top darkened for the
    headline, bottom for the handle."""
    im = cover(src("H4"), (560, 0, 1360, 1422))
    dark(im, [(0, 0.82), (600, 0.70), (760, 0.0), (1500, 0.0), (1700, 0.45), (1919, 0.6)]).save(
        "110-latar-sampul.jpg", quality=93)
    print("110-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["vo", "images", "clips"]:
        {"vo": vo, "images": images, "clips": clips, "sampul": sampul}[a]()
