"""Prep for Titik Heran #106 (ohaguro: pengantin Jepang menghitamkan gigi), run in the episode work dir.
vo: nothing here; the v4 take (vo106.mp3, 32,4 s) is tightened by render.py (TIGHT).
images: every still of the reel as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the
captions (y 1210-1400) stay clear of faces and of the black teeth.
- Higgsfield images generated for this batch via MCP on 8 Dec 2026 (hf/*.png):
  H1 (Seedream 4.5, 1440x2560: the clay jar of rusty nails, a sake flask, a vinegar bottle, a bowl of rice water) is
  moved down 110 px; H2 (Nano Banana Pro 1536x2752: the bride pinches her nose at the jar) is moved down 250 px, so her
  face sits under the title; H3 (she paints her teeth at the bronze mirror) is cut closer (70 % of the frame) and
  moved down; H5 is hf/H5b.png (the Javanese village woman with black teeth), cut closer (70 %).
  H4 (her wide smile, all teeth black) came back letterboxed: the picture is sharp only in rows 605-2149 and the
  model blurred the rest. The upper seam is softened with a gradient blur and the band below is redrawn from the
  kimono's last sharp rows (stretched, blurred); img/H4.jpg is the whole picture (face
  small, blurred wall above for the title), img/H4c.jpg a closer cut for the last shot.
  The first take of H5 (Seedream, black lips and white fangs) and the character sheet are not used.
- Pixabay photos: 7486230 (bride) is used whole by render.py ("top"), 74007 (the Utamaro print) loses its paper
  border and moves up 100 px; 4544466 (moved down 260 px, the nail head under the title), 1720391 and 1837148
  (moved down 200 px, the bride's ring under the title) fill the frame; 1867933 gets room on top (render.py); 1514697, 3801729
  and 3541493 are set as a sharp picture on a blurred, darkened copy of themselves (framed).
sampul: the background of the Canva cover (H4 close, the kimono darkened for the headline), see videos/sampul/src/.
usage: python3 prep106.py [images|sampul]
"""
import sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from prep107 import W, H, cover, shift, framed, px, src


def soften(im, top=605, bottom=2149, ramp=150, sigma=22):
    """H4: the model's own blur above the sharp rows fades in over `ramp` px, so the upper seam goes; below the sharp
    rows its pale blur is replaced by the kimono's last sharp rows stretched downward, blurred and darkened toward the
    bottom edge (out-of-focus cloth falling into shadow)"""
    im = im.copy()
    rest = im.height - bottom
    im.paste(im.crop((0, bottom - 18, im.width, bottom - 4)).resize((im.width, rest), Image.BICUBIC), (0, bottom))
    y = np.arange(im.height, dtype=np.float32)
    blur = im.filter(ImageFilter.GaussianBlur(sigma))
    a = np.clip(1 - (y - top) / ramp, 0, 1)
    im = Image.composite(blur, im, Image.fromarray(np.repeat((a * 255).astype(np.uint8)[:, None], im.width, 1)))
    low = im.filter(ImageFilter.GaussianBlur(34))
    b = np.clip((y - (bottom - 70)) / 140, 0, 1)
    im = Image.composite(low, im, Image.fromarray(np.repeat((b * 255).astype(np.uint8)[:, None], im.width, 1)))
    k = 1 - 0.6 * np.clip((y - (bottom - 40)) / 380, 0, 1)
    return Image.fromarray((np.asarray(im, np.float32) * k[:, None, None]).astype(np.uint8))


def images():
    shift(cover(src("H1")), -110).save("img/H1.jpg", quality=95)
    shift(cover(src("H2")), -250).save("img/H2.jpg", quality=95)
    h3 = src("H3")
    shift(cover(h3, (184, 0, 1259, 1911)), -80).save("img/H3.jpg", quality=95)
    h4 = soften(src("H4"))
    shift(cover(h4), 60).save("img/H4.jpg", quality=95)
    cover(h4, (218, 527, 1318, 2483)).save("img/H4c.jpg", quality=95)
    h5 = src("H5b")
    cover(h5, (230, 138, 1306, 2051)).save("img/H5.jpg", quality=95)
    u = px(74007)
    shift(cover(u.crop((26, 26, u.width - 26, u.height - 26)), pos=0.3), 100).save("img/74007v.jpg", quality=95)
    shift(cover(px(4544466), pos=0.37), -260).save("img/4544466v.jpg", quality=95)
    cover(px(1720391), pos=0.4).save("img/1720391v.jpg", quality=95)
    shift(cover(px(1837148), pos=0.2), -200).save("img/1837148v.jpg", quality=95)
    framed(px(1514697), (282, 0, 1101, 853), 380, dark=0.62).save("img/1514697v.jpg", quality=95)
    framed(px(3801729), (0, 0, 768, 720), 450).save("img/3801729v.jpg", quality=95)
    framed(px(3541493), (100, 0, 1180, 720), 560).save("img/3541493v.jpg", quality=95)
    print("img/H1..H5.jpg, H4c.jpg, img/*v.jpg")


def sampul():
    """Background of the Canva cover: the softened H4 cut close with the face in the upper middle, the kimono below
    the chin darkened for the headline."""
    from prep107 import dark
    dark(cover(soften(src("H4")), (218, 637, 1318, 2593)), [(0, 0), (1110, 0), (1320, 0.72), (1919, 0.82)]).save(
        "106-latar-sampul.jpg", quality=93)
    print("106-latar-sampul.jpg (copy to videos/sampul/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        {"images": images, "sampul": sampul}[a]()
