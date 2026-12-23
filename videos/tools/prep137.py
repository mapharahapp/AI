"""Prep for Titik Heran #137 (day octopuses, Octopus cyanea, hunt with fish and punch the groupers that hang around and
exploit the group; 13 hunts filmed in the Red Sea (Sampaio et al., Nature Ecology & Evolution, 2024)), run in the episode
work dir.
vo: the v4 take (vo137.mp3, 31,24 s); w137.json holds the script's words with the timings Scribe heard (68 words).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI; at most 1280 px; stock animals, not the ones of the study): 3262715 (an octopus with one
  arm raised, pv3262715 from prep136.py: the frame the reel opens and ends on); 1886582 (a grouper from below, moved down
  so the frown sits under the title) with our own name sticker "ANGGOTA: NUMPANG NAMA"; 1118892 (a red grouper on the
  coral); 2557399 (a group-work table without faces).
- Muse Image 2.0 images generated for this batch on Higgsfield, 23 Dec 2026 (hf/*.png, 1536x2736, character sheet CS and
  the empty reef as references): H1 (the grouper hangs around, two goatfish dig) moved up 150 px, H2 (the punch lands), H3
  (the goatfish check a crevice, the octopus follows) moved up 200 px, H4 (all move on) moved up 40 px and H4t (cut to the grouper and the octopus), H5 (the octopus
  back at its crevice, the grouper keeps off; same framing as H2) and H5t (cut to the grouper's face). All are labelled
  "ilustrasi".
clips: 1198 (an octopus walks off over the seabed, 2015) as a 1080x1080 cut on its own blurred cover.
sampul: the backgrounds of the flyer-carousel covers (137A, 137B).
usage: python3 prep137.py [images] [clips] [sampul]
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import W, H, cover, shift, framed, src, px, dark, clip
from prep136 import pv3262715

BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
RED, INK = (235, 50, 45), (28, 28, 34)


def sticker(name="NUMPANG NAMA", head="ANGGOTA:", w=600, h=250, rot=-7):
    """a name sticker: red head and foot, white field, the name in bold ink, as an RGBA sprite"""
    s = 2
    sp = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([0, 0, w * s - 1, h * s - 1], radius=30 * s, fill=RED + (255,))
    d.rectangle([14 * s, 84 * s, (w - 14) * s, (h - 28) * s], fill=(252, 251, 247, 255))
    d.text((w / 2 * s, 44 * s), head, font=ImageFont.truetype(BOLD, 44 * s), fill=(255, 255, 255, 255), anchor="mm")
    d.text((w / 2 * s, (84 + h - 28) / 2 * s), name, font=ImageFont.truetype(BOLD, 58 * s), fill=INK + (255,), anchor="mm")
    return sp.rotate(rot, expand=True, resample=Image.BICUBIC).resize(
        tuple(v // s for v in sp.rotate(rot, expand=True).size), Image.LANCZOS)


def stick(im, sp, cx, cy):
    out = im.convert("RGBA")
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    a = Image.new("L", out.size, 0)
    a.paste(sp.getchannel("A"), (cx - sp.width // 2, cy - sp.height // 2 + 12))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(12)).point(lambda v: v // 2))
    out.alpha_composite(sh)
    out.alpha_composite(sp, (cx - sp.width // 2, cy - sp.height // 2))
    return out.convert("RGB")


def grouper():
    """1886582 at full width, moved down 190 px"""
    return shift(cover(px(1886582), box=(40, 0, 760, 1280)), -150)


def images():
    pv3262715().save("img/3262715v.jpg", quality=95)
    g = grouper()
    g.save("img/1886582v.jpg", quality=95)
    stick(g, sticker(), 560, 1110).save("img/1886582s.jpg", quality=95)
    framed(px(1118892), (140, 60, 1040, 900), 440, dark=0.5).save("img/1118892v.jpg", quality=95)
    framed(px(2557399), (330, 100, 1280, 853), 560, dark=0.5).save("img/2557399v.jpg", quality=95)
    shift(cover(src("H1")), 150).save("img/H1.jpg", quality=95)
    cover(src("H2")).save("img/H2.jpg", quality=95)
    shift(cover(src("H3")), 200).save("img/H3.jpg", quality=95)
    shift(cover(src("H4")), 40).save("img/H4.jpg", quality=95)
    cover(src("H4"), box=(260, 610, 1360, 2566)).save("img/H4t.jpg", quality=95)
    cover(src("H5")).save("img/H5.jpg", quality=95)
    cover(src("H5"), box=(696, 440, 1536, 1934)).save("img/H5t.jpg", quality=95)
    print("img/3262715v, 1886582v, 1886582s, 1118892v, 2557399v, H1, H2, H3, H4, H4t, H5, H5t")


def clips():
    clip(1198, 270, 480, 56.6, 3.4)
    print("clips/1198v.mp4")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 137A = the punch (H2) moved down
    430 px under a dark band for the headline; 137B = the grouper hanging around the crevice (H5), the scene the group
    report lies on."""
    dark(shift(cover(src("H2")), -430), [(0, 0.55), (800, 0.5), (1040, 0.0), (1920, 0.0)]).save("137A.jpg", quality=92)
    cover(src("H5")).save("137B.jpg", quality=92)
    print("137A.jpg, 137B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images", "clips"]:
        globals()[a]()
