"""Prep for Titik Heran #108 (Jane Snowball, pembeli online rumahan pertama: belanja telur pakai remote TV, bayar COD,
1984), run in the episode work dir.
vo: nothing here; the v4 take (vo108.mp3, 33,15 s) is tightened by render.py (TIGHT).
images: every still of the reel as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the
captions (y 1210-1400) stay clear of faces and key props.
- Higgsfield images generated for this batch via MCP on 9 Dec 2026 (hf/*.png): H2 (Seedream 4.5, 1440x2560, the anchor:
  over the granny's shoulder, her thumb on the remote, the TV glowing blue) is only scaled; H2c is its cut on the TV
  (for "Tapi... bayarnya gimana?"). H1 (from behind at the window), H3 (the technician plugs the adapter box into the
  phone socket; H3b its closer cut), H5 (the hand with the wedding ring puts notes and coins into the courier's palm)
  are Nano Banana 1536x2752, only scaled; H4 (the delivery man at the door with the box) is moved down 170 px, so
  his face leaves the title. The granny is never seen from the front: Jane Snowball was a real person. The delivery
  man and the technician are invented. The boxes in H5 read "Cornflakes" and "Margarine" (generic words, no brand).
- Pixabay photos (1280 px wide): 1280445 (a stock photo of an older woman, NOT Jane Snowball; a = the whole photo,
  b = closer), 525705 (a TV remote on a British TV guide; the cut leaves out the small face printed in the guide),
  2924508 (Angel of the North, Gateshead), 1920670 (a tub of margarine; the cut leaves out the broken stripes at the
  photo's edges) and 6753797 (cash handed to a courier on a motorbike at night, the hands in the middle, brightened
  with a gamma curve) are set as a sharp
  picture on a blurred, darkened copy of themselves (framed); 6254861 (eggs; a and b are two cuts) and 4907490
  (cornflakes falling into a bowl, moved down 250 px out of the title) fill the frame (cover).
clips: 29483 (an old tube TV flickering white, 3840x2160) as a 1080x1080 cut of the clip scaled to 1920x1080 on its own
  blurred copy, so the TV sits between the title and the captions.
sampul: the background of the Canva cover (H2 with a soft dark area for the headline), see videos/sampul/src/.
usage: python3 prep108.py [images|clips|sampul]
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import W, H, cover, shift, framed, src, px, dark


def lift(im, g):
    """brighten a dark photo with a gamma curve (g < 1)"""
    return Image.fromarray((255 * (np.asarray(im, np.float32) / 255) ** g).astype(np.uint8))


def images():
    cover(src("H2")).save("img/H2.jpg", quality=95)
    cover(src("H2"), (295, 500, 1195, 2100)).save("img/H2c.jpg", quality=95)
    for k in ("H1", "H3", "H5"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    cover(src("H3"), (260, 825, 1020, 2176)).save("img/H3b.jpg", quality=95)
    shift(cover(src("H4")), -170).save("img/H4.jpg", quality=95)
    framed(px(1280445), (0, 0, 1280, 1042), 620).save("img/1280445a.jpg", quality=95)
    framed(px(1280445), (0, 0, 1000, 1042), 600).save("img/1280445b.jpg", quality=95)
    cover(px(6254861), pos=0.3).save("img/6254861a.jpg", quality=95)
    cover(px(6254861), (640, 100, 1063, 853)).save("img/6254861b.jpg", quality=95)
    framed(px(525705), (430, 100, 1280, 853), 640).save("img/525705v.jpg", quality=95)
    framed(px(2924508), (0, 0, 1280, 853), 600).save("img/2924508v.jpg", quality=95)
    framed(px(1920670), (130, 70, 1150, 730), 640, dark=0.35).save("img/1920670v.jpg", quality=95)
    shift(cover(px(4907490)), -250).save("img/4907490v.jpg", quality=95)
    framed(lift(px(6753797), 0.62), (700, 0, 1280, 560), 600, dark=0.3).save("img/6753797v.jpg", quality=95)
    print("img/H1..H5.jpg, H2c, H3b, img/*a|b|v.jpg")


def clip(i, x0, y0, ss, t):
    """a 1080x1080 cut (from x0) of a clip scaled to 1920x1080, its top at y0, on the clip's own blurred, darkened cover"""
    vf = (f"[0:v]fps=30,scale=1920:1080,crop=1080:1080:{x0}:0,split[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=30,"
          f"eq=brightness=-0.14:saturation=0.8[bg];[bg][b]overlay=0:{y0},format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(t), "-i", f"clips/{i}.mp4",
                    "-filter_complex", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                    f"clips/{i}v.mp4"], check=True)


def clips():
    clip(29483, 458, 430, 2.0, 5)
    print("clips/29483v.mp4")


def sampul():
    """Background of the Canva cover: H2 as it is (the wallpaper above the TV takes the headline), top and bottom
    darkened for the text."""
    im = cover(src("H2"))
    dark(im, [(0, 0.82), (600, 0.70), (800, 0.0), (1500, 0.0), (1700, 0.45), (1919, 0.6)]).save(
        "108-latar-sampul.jpg", quality=93)
    print("108-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images", "clips"]:
        {"images": images, "clips": clips, "sampul": sampul}[a]()
