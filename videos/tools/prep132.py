"""Prep for Titik Heran #132 (long-tailed macaque mothers in Lopburi, Thailand, floss their teeth with hair pulled from
tourists' heads, and when their infants watch they floss more slowly, repeat more and pause more: 7 mothers filmed in
Feb 2008, "so as to facilitate the learning" (Masataka, Koda, Urasopon & Watanabe, PLoS ONE 4(3):e4768, 2009;
tool use first confirmed in 2004 in 9 adult females, Watanabe et al. 2007)), run in the episode work dir.
vo: the v4 take (vo132.mp3, 30,93 s); w132.json holds the script's words with the timings Scribe heard (64 words).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI; at most 1280 px): 4550160 (a long-tailed macaque in Ubud, Bali, holding a thread at
  its teeth, 2019; not a Lopburi monkey) cut to the head and hands (v) and close to the mouth and thread (t);
  2811047 (a mother and baby at a laterite wall, tagged "lop buri", 2017); 1710828 (a macaque family hugging at a
  laterite wall); 5606205 (a male great hornbill tossing a piece of fruit, red eye: the frame #133 opens on, so the
  pagi reel runs into the sore one; pv5606205, shared with prep133.py).
- Higgsfield images generated for this batch via MCP on 21 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CS): H1 (the mother on a tourist's head pulling one hair up; the tourist seen from behind, no face)
  moved down 340 px so the monkey sits under the title, H2 (the mother flossing on a laterite block, the infant
  staring) moved down 60 px, H3 (the retake: an exaggerated flossing pose, the hair between her teeth, the infant's
  head in front) moved down 60 px, H4 (a mother's hand puts toothpaste on a child's brush; hands only, no brand).
  All are labelled "ilustrasi".
clips: 180674 (a mother hugging her baby on a branch, 1920x1080) as a 1080x1080 cut on its own blurred cover.
sampul: the backgrounds of the flyer-carousel covers (132A, 132B).
usage: python3 prep132.py [images] [clips] [sampul]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px, clip, dark


def pv5606205():
    """the male great hornbill tossing a piece of fruit, scaled 1,69x with its top at y 640: the fruit sits just under
    the title, the red eye above the captions; #132 ends and #133 starts and ends on it"""
    return framed(px(5606205), (440, 40, 1080, 851), 640, dark=0.5)


def images():
    framed(px(4550160), (500, 60, 1200, 620), 470, dark=0.5).save("img/4550160v.jpg", quality=95)
    framed(px(4550160), (600, 230, 1120, 600), 640, dark=0.5).save("img/4550160t.jpg", quality=95)
    framed(px(2811047), (150, 600, 790, 1280), 420, dark=0.5).save("img/2811047v.jpg", quality=95)
    framed(px(1710828), (250, 180, 1250, 853), 600, dark=0.5).save("img/1710828v.jpg", quality=95)
    framed(px(3219514), (300, 120, 1060, 960), 560, dark=0.5).save("img/3219514v.jpg", quality=95)
    pv5606205().save("img/5606205v.jpg", quality=95)
    shift(cover(src("H1")), -340).save("img/H1.jpg", quality=95)
    shift(cover(src("H2")), -60).save("img/H2.jpg", quality=95)
    shift(cover(src("H3")), -60).save("img/H3.jpg", quality=95)
    cover(src("H4")).save("img/H4.jpg", quality=95)
    print("img/4550160v, 4550160t, 2811047v, 1710828v, 3219514v, 5606205v, H1..H4")


def clips():
    clip(180674, 100, 460, 4.0, 4)
    print("clips/180674v.mp4")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 132A = the exaggerated flossing
    pose (H3, the hair between her teeth, the infant watching) moved down 540 px under a dark band for the headline; 132B =
    the mother flossing with the infant at her knee (H2), the object scene the cover's data card sits on."""
    dark(shift(cover(src("H3")), -540), [(0, 0.6), (900, 0.45), (1150, 0.0), (1920, 0.0)]).save("132A.jpg", quality=92)
    cover(src("H2")).save("132B.jpg", quality=92)
    print("132A.jpg, 132B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
