"""Prep for Titik Heran #112 ("Bob", the US programmer who paid a firm in Shenyang a fifth of his salary to do his
job; Verizon security blog, Jan 2013), run in the episode work dir.
vo: nothing here; the v4 take (vo112.mp3, 31,87 s) is tightened by render.py (TIGHT).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
  (y 1210-1400) stay clear of the people and the props.
- Higgsfield images generated for this batch via MCP on 11 Dec 2026 (hf/*.png, Nano Banana 2 1536x2752 unless noted;
  the reference is CSclean, the Seedream character sheet with its text labels painted out and the panel showing
  Bob's face blanked): H1 (Bob from behind, feet on the desk, a kitten video on the left monitor, code on the right)
  moved up 150 px, H1c its cut on the kitten monitor, H1f its cut on the feet and the mug; H2 (the boss gives a
  thumbs-up over the partition, Bob types) moved down 70 px, H2b the same frame moved up 150 px with everything
  above the monitors out of focus (Bob at work, before the boss looks in), H2m its cut on the code monitor (the boss's
  shirt above the partition, which lands behind the title, is put out of focus), H2c its cut on the
  boss; H3 (Seedream 4.5, 1440x2560: three engineers at night, city lights) moved up 200 px; H4 (a security room,
  a wall map with a red arc from China to the US) moved up 120 px, H4c its cut on the arc: the city names the model
  wrote on the map ("Beijing", "San Francisco" and three garbled ones) are painted out first, because no source
  names the city of Bob's employer; H5 (a courier box with a key-fob token, a hand in a navy sleeve) as it is.
  All are labelled "ilustrasi". Bob never shows a face; the boss, the engineers and the analysts are invented.
clips: three real Pixabay clips open the reel, each as a 810x1080 cut of the 1920x1080 clip scaled to the frame's
  width on its own blurred, darkened copy (tall): 42305 (a man at a desk from behind), 136268 (hands typing on a
  laptop), 30091 (an old map, the lettering CHINA in the middle of the cut). 27706 (code on a black screen) is used
  as it is.
sampul: the background of the Canva cover (H1 with a dark area for the headline), see videos/sampul/src/.
usage: python3 prep112.py [images|clips|sampul]
"""
import os
import subprocess
import sys

from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import W, H, cover, shift, src, dark

# city names on H4's wall map, as boxes in the 1536x2752 source
H4_LABELS = [(628, 1312, 690, 1342), (590, 1350, 650, 1376), (622, 1384, 692, 1410), (590, 1402, 650, 1424),
             (1008, 1392, 1100, 1418)]


def unlabel(im, boxes, pad=14):
    """paint small light lettering out of a dark map: each box takes its own median-filtered copy (the thin strokes
    vanish, the map's glow stays), blended in with a soft edge"""
    im = im.copy()
    for x0, y0, x1, y1 in boxes:
        b = (x0 - pad, y0 - pad, x1 + pad, y1 + pad)
        reg = im.crop(b)
        soft = reg.filter(ImageFilter.MedianFilter(21)).filter(ImageFilter.GaussianBlur(2))
        m = Image.new("L", reg.size, 0)
        m.paste(255, (pad // 2, pad // 2, reg.width - pad // 2, reg.height - pad // 2))
        im.paste(soft, b[:2], m.filter(ImageFilter.GaussianBlur(4)))
    return im


def defocus(im, y, sigma=26, feather=60):
    """the rows above y as an out-of-focus copy (soft edge), so what sits behind the title does not distract"""
    soft = im.filter(ImageFilter.GaussianBlur(sigma))
    m = Image.new("L", im.size, 0)
    m.paste(255, (0, 0, im.width, y))
    im = im.copy()
    im.paste(soft, (0, 0), m.filter(ImageFilter.GaussianBlur(feather / 2)))
    return im


def tall(i, x0, y0, ss, t, w=810):
    """a w x 1080 cut (from x0) of a clip scaled to 1920x1080, scaled to the frame's width with its top at y0, on the
    clip's own blurred, darkened cover"""
    vf = (f"[0:v]fps=30,scale=1920:1080,crop={w}:1080:{x0}:0,split[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=30,"
          f"eq=brightness=-0.14:saturation=0.8[bg];[b]scale={W}:-2:flags=lanczos[fg];"
          f"[bg][fg]overlay=0:{y0},format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(t), "-i", f"clips/{i}.mp4",
                    "-filter_complex", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                    f"clips/{i}v.mp4"], check=True)


def images():
    h1 = src("H1")
    shift(cover(h1), 150).save("img/H1.jpg", quality=95)
    cover(h1, (90, 813, 890, 2235)).save("img/H1c.jpg", quality=95)
    cover(h1, (676, 971, 1536, 2500)).save("img/H1f.jpg", quality=95)
    h2 = src("H2")
    defocus(shift(cover(h2), 150), 770, feather=40).save("img/H2b.jpg", quality=95)
    shift(cover(h2), -70).save("img/H2.jpg", quality=95)
    defocus(cover(h2, (790, 967, 1430, 2105)), 560).save("img/H2m.jpg", quality=95)
    cover(h2, (376, 264, 1276, 1864)).save("img/H2c.jpg", quality=95)
    shift(cover(src("H3")), 200).save("img/H3.jpg", quality=95)
    h4 = unlabel(src("H4"), H4_LABELS)
    shift(cover(h4), 120).save("img/H4.jpg", quality=95)
    cover(h4, (480, 720, 1240, 2071)).save("img/H4c.jpg", quality=95)
    cover(src("H5")).save("img/H5.jpg", quality=95)
    print("img/H1..H5.jpg, H1c, H1f, H2b, H2m, H2c, H4c")


def clips():
    tall(42305, 555, 330, 0.5, 4.0)
    tall(136268, 450, 330, 0.3, 4.5)
    tall(30091, 818, 330, 2.0, 5.0)
    print("clips/42305v.mp4, 136268v.mp4, 30091v.mp4")


def sampul():
    """Background of the Canva cover: H1 as framed for the reel (Bob from behind, the kitten video), top darkened
    for the headline, bottom for the handle."""
    im = shift(cover(src("H1")), 150)
    dark(im, [(0, 0.85), (560, 0.74), (780, 0.0), (1500, 0.0), (1700, 0.45), (1919, 0.6)]).save(
        "112-latar-sampul.jpg", quality=93)
    print("112-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images", "clips"]:
        {"images": images, "clips": clips, "sampul": sampul}[a]()
