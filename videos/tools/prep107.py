"""Prep for Titik Heran #107 (sekolah hutan orangutan, BOS Nyaru Menteng), run in the episode work dir.
vo: nothing here; the v4 take (vo107.mp3, 33,1 s) is tightened by render.py (TIGHT).
images: every still of the reel as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the
captions (y 1210-1400) stay clear of faces.
- Higgsfield images generated for this batch via MCP on 8 Dec 2026 (hf/*.png, Nano Banana Pro 1536x2752 unless noted):
  H8 (close front view of the green wheelbarrow with the three babies; the babysitter's face is out of frame) and H5
  (Seedream 4.5, the crate on the river bank, a young orangutan climbs the trunk), H7 (Seedream 4.5, adult Lykke in the
  canopy) are only scaled; H2 (the babies in a row on a log, the babysitter as teacher), H3 (nest building), H4 (the
  pretend scream at the toy snake) and H6 (the newborn in the blue blanket) are moved up, so the babies' faces and the
  toy snake leave the caption band (the strip that opens at the bottom is the frame's own edge mirrored and blurred).
  H1 (the wide wheelbarrow scene, Seedream 4.5) was the anchor for the characters; the reel uses H8 instead, because
  the babysitter's face in H1 sits where the title goes.
- Pixabay photos (1280 px wide): 2943873w (the whole pose, stick at its head), 3985939, 3534153, 10524944 and 5088615
  are set as a sharp picture on a blurred,
  darkened copy of themselves (framed); 2943873 (moved up 80 px), 2130974 and 10524944c (the bored face close,
  moved up 150 px) fill the frame (cover).
clips: 180691 (orangutans climbing) and 212324 (a green python on a branch) as a 1080x1080 cut of the 1920x1080 clip on
  its own blurred copy, so the animals sit between the title and the captions.
sampul: the background of the Canva cover (H8 with a soft dark area for the headline), see videos/sampul/src/.
usage: python3 prep107.py [images|clips|sampul]
"""
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

W, H = 1080, 1920


def cover(im, box=None, pos=0.5):
    if box:
        im = im.crop(box)
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0, y0 = round((im.width - W) * pos), (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


def shift(im, dy, sigma=16):
    """move a 1080x1920 frame's content up by dy px (down when dy < 0); the strip that opens is the frame's own edge
    mirrored and blurred, so no border shows"""
    if not dy:
        return im
    out = Image.new("RGB", (W, H))
    n = abs(dy)
    if dy > 0:
        out.paste(im.crop((0, n, W, H)), (0, 0))
        fill = im.crop((0, H - n, W, H)).transpose(Image.FLIP_TOP_BOTTOM)
        out.paste(fill, (0, H - n))
        soft = out.filter(ImageFilter.GaussianBlur(sigma))
        out.paste(soft.crop((0, H - n, W, H)), (0, H - n))
    else:
        out.paste(im.crop((0, 0, W, H - n)), (0, n))
        fill = im.crop((0, 0, W, n)).transpose(Image.FLIP_TOP_BOTTOM)
        out.paste(fill, (0, 0))
        soft = out.filter(ImageFilter.GaussianBlur(sigma))
        out.paste(soft.crop((0, 0, W, n)), (0, 0))
    return out


def framed(im, box, y0, dark=0.5):
    """the box of a photo scaled to the frame's width with its top at y0, on a blurred and darkened copy of itself"""
    im = im.crop(box)
    bg = cover(im).filter(ImageFilter.GaussianBlur(34))
    bg = Image.fromarray((np.asarray(bg, np.float32) * dark).astype(np.uint8))
    fg = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    mask = Image.new("L", fg.size, 0)
    mask.paste(255, (0, 10, W, fg.height - 10))
    bg.paste(fg, (0, y0), mask.filter(ImageFilter.GaussianBlur(6)))
    return bg


def src(k):
    return Image.open(f"hf/{k}.png").convert("RGB")


def px(i):
    return Image.open(f"img/{i}.jpg").convert("RGB")


def images():
    for k in ("H5", "H7", "H8"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    for k, dy in (("H2", 192), ("H3", 250), ("H4", 150), ("H6", 200)):
        shift(cover(src(k)), dy).save(f"img/{k}.jpg", quality=95)
    framed(px(2943873), (358, 0, 1152, 853), 330).save("img/2943873w.jpg", quality=95)
    shift(cover(px(2943873), pos=0.71), 80).save("img/2943873v.jpg", quality=95)
    cover(px(2130974), pos=0.48).save("img/2130974v.jpg", quality=95)
    framed(px(3985939), (100, 213, 820, 853), 480).save("img/3985939v.jpg", quality=95)
    framed(px(10524944), (461, 0, 1178, 853), 230, dark=0.6).save("img/10524944v.jpg", quality=95)
    framed(px(5088615), (461, 0, 1254, 853), 300).save("img/5088615v.jpg", quality=95)
    framed(px(3534153), (179, 0, 1075, 853), 500).save("img/3534153v.jpg", quality=95)
    shift(cover(px(10524944), pos=0.69), 150).save("img/10524944c.jpg", quality=95)
    print("img/H2..H8.jpg, img/*v.jpg")


def clip(i, x0, y0, ss, t):
    """a 1080x1080 cut (from x0) of a 1920x1080 clip, its top at y0, on the clip's own blurred, darkened cover"""
    vf = (f"[0:v]fps=30,crop=1080:1080:{x0}:0,split[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=30,"
          f"eq=brightness=-0.14:saturation=0.8[bg];[bg][b]overlay=0:{y0},format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(t), "-i", f"clips/{i}.mp4",
                    "-filter_complex", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                    f"clips/{i}v.mp4"], check=True)


def clips():
    clip(180691, 480, 450, 0.5, 5)
    clip(212324, 691, 300, 5.0, 5)
    print("clips/180691v.mp4, clips/212324v.mp4")


def dark(im, pts):
    """Darken the rows of a 1080x1920 frame along a piecewise-linear profile pts = [(y, alpha), ...], alpha 0..1:
    a soft dark area for the cover's headline instead of a hard band."""
    alpha = np.interp(np.arange(H, dtype=np.float32), [p[0] for p in pts], [p[1] for p in pts])
    a = np.asarray(im).astype(np.float32) * (1 - alpha)[:, None, None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def sampul():
    """Background of the Canva cover: H8 moved down 170 px (room for the headline above the babies), the strip on
    top filled with a strong blur of the forest, top and bottom darkened for the text."""
    from PIL import ImageDraw
    im = shift(cover(src("H8")), -170)
    top = im.crop((0, 170, W, 420)).filter(ImageFilter.GaussianBlur(60)).resize((W, 230))
    m = Image.new("L", (W, 230), 255)
    d = ImageDraw.Draw(m)
    for y in range(60):
        d.line((0, 229 - y, W, 229 - y), fill=int(255 * y / 60))
    im.paste(top, (0, 0), m)
    dark(im, [(0, 0.80), (560, 0.66), (760, 0.0), (1500, 0.0), (1700, 0.45), (1919, 0.6)]).save(
        "107-latar-sampul.jpg", quality=93)
    print("107-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images", "clips"]:
        {"images": images, "clips": clips, "sampul": sampul}[a]()
