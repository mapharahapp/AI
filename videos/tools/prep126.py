"""Prep for Titik Heran #126 (a pharmacy worker in Nuevo León, Mexico, took an empty Ferrero Rocher cardboard display
from her branch's trash for her cats, joked on TikTok about "selling" it for 500 pesos, a supplier took it back from her
home and HR fired her on 4 Dec 2026; 150,6 million impressions in 4 days; other brands sent new displays and cat food;
12 Dec settlement with severance), run in the episode work dir.
vo: the v4 take (vo126.mp3, 31,24 s); w126.json holds its words with the timings forced alignment gave. render.py
  tightens the plain pauses and speeds it up to land on 30 s.
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI): 7688476 (a tabby in an open cardboard box) inset at full width under the title;
  5543222 (an orange cat sitting in a parcel box; the box's printed labels and barcode softened) moved down so its face
  sits under the title; 2570438 (an airliner cabin from the back, passengers seen from behind) framed at y 640 on a
  blurred copy of itself, the same frame that opens #127 (the loop between the two reels); 1292162 (a Mexican banknote)
  is cut by skema126.py without its "50".
- Higgsfield images generated for this batch via MCP on 18 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CSclean; H5 Seedream 4.5 1440x2560): H1b (the worker from behind at the branch's back door takes the
  empty gold display from beside the bins), H2 (from behind, she films her two cats on the display in her living room),
  H3 (a man from behind carries the display out of her front door, the cats watch), H4 (an HR desk from above: a letter
  pushed across, her hands with the red bracelet; the letter's pseudo-text softened), H5 (a new display, cat food sacks,
  toys and gift boxes by the door, the cats), H2c (H2's close cut on the cats and the phone, for the CTA). All are
  labelled "ilustrasi"; no face shows and no AI text can be read.
H4c is H4's close cut on her hands and the red bracelet, for skema_hrd. The stock clips are cut by render.py and
skema126.py themselves.
usage: python3 prep126.py [images] [sampul]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px
from prep120 import soften, inset


def images():
    inset(px(7688476), (0, 0, 1000, 1006), 1080, 1180, dark_=0.35).save("img/7688476v.jpg", quality=95)
    p = soften(px(5543222), [(250, 930, 854, 1260)], sigma=10)          # the box's printed labels and barcode
    shift(cover(p), -260).save("img/5543222v.jpg", quality=95)
    framed(px(2570438), (190, 0, 1090, 848), 640, dark=0.55).save("img/2570438v.jpg", quality=95)
    for k in ("H1b", "H2", "H3", "H5"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    h4 = soften(src("H4"), [(480, 1010, 1130, 1760)], sigma=6)   # the letter's pseudo-text
    cover(h4).save("img/H4.jpg", quality=95)
    cover(h4, (200, 900, 1300, 2752)).save("img/H4c.jpg", quality=95)
    cover(src("H2"), (380, 700, 1536, 2752)).save("img/H2c.jpg", quality=95)
    print("img/7688476v, 5543222v, 2570438v, H1b, H2, H3, H4, H4c, H5, H2c")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 126A = the real orange cat in its
    parcel box (5543222, labels softened) moved down 520 px so the headline sits above its face; 126B = the cats on the
    gold display at home (H2), under the price tag and the stamp, the headline below the cats."""
    p = soften(px(5543222), [(250, 930, 854, 1260)], sigma=10)
    shift(cover(p), -520).save("126A.jpg", quality=92)
    cover(src("H2")).save("126B.jpg", quality=92)
    print("126A.jpg, 126B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
