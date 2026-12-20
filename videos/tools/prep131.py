"""Prep for Titik Heran #131 (laron round the house lamp after rain: Fabian et al., Nature Communications 15:689, 2024,
Imperial College London, filmed night-flying insects in Monteverde, Costa Rica, with high-speed cameras; they keep
their back toward the brightest part of the view (the dorsal light response), which in nature is the sky, so round a
lamp they orbit it, stall as they climb, or flip upside down and fall; they are trapped, not drawn. The study filmed
moths, dragonflies and other night insects, not termites), run in the episode work dir.
vo: the v4 take (vo131.mp3, 32,00 s; TTS "Follow Titik Heran!"); w131_raw.json holds its words with the timings forced
  alignment gave; `vo` merges "Titik" + "Heran!" into one caption word "@titikheran!" (w131.json). render.py tightens
  the plain pauses and speeds it up to land on 30 s.
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI; 1280 px wide): 34672 (real laron swarming on a stump; pv34672 from prep130.py, the frame
  #130 ends on and this reel opens and ends on); 3418630 (a heap of shed termite wings).
- Higgsfield images generated for this batch via MCP on 20 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CS, H4 Seedream 4.5 1440x2560): H1 (the terrace bulb after rain, a swarm of laron, the blue basin)
  and H5 (long-exposure trails circling the bulb) moved down 300 px so the bulb sits under the title, H2 (laron flying
  over wet rice fields at dusk, backs to the sky), H3b (the retake of H3: a laron flying upside down just above the
  bulb, its back to the light; H3 put the belly toward the bulb and had a white border, so it is not used), H4 (the
  next morning: shed wings on the tiles, the basin, a palm-fibre broom). No people. All are labelled "ilustrasi".
sampul: the backgrounds of the flyer-carousel covers (131A, 131B).
usage: python3 prep131.py [vo] [images] [sampul]
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px
from prep130 import pv34672


def vo():
    """w131_raw.json -> w131.json with "Titik" + "Heran!" as one caption word "@titikheran!" (start of the first, end of
    the second)"""
    w = json.load(open("w131_raw.json"))
    out = []
    for x in w["words"]:
        if out and out[-1]["text"] == "Titik" and x["text"].startswith("Heran"):
            out[-1] = dict(out[-1], text="@titikheran" + x["text"][5:], end=x["end"])
        else:
            out.append(x)
    json.dump({"words": out}, open("w131.json", "w"), ensure_ascii=False)
    print("w131.json:", len(out), "words, last:", out[-1])


def images():
    pv34672().save("img/34672v.jpg", quality=95)
    framed(px(3418630), (0, 0, 1180, 853), 560, dark=0.5).save("img/3418630v.jpg", quality=95)
    shift(cover(src("H1")), -300).save("img/H1.jpg", quality=95)
    cover(src("H2")).save("img/H2.jpg", quality=95)
    cover(src("H3b")).save("img/H3.jpg", quality=95)
    cover(src("H4")).save("img/H4.jpg", quality=95)
    shift(cover(src("H5")), -300).save("img/H5.jpg", quality=95)
    print("img/34672v, 3418630v, H1, H2, H3 (from H3b), H4, H5")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 131A = the terrace bulb with its
    swarm (H1) moved down 420 px, the headline above the bulb; 131B = the next morning's shed wings on the tiles round
    the basin (H4), the object scene the cover's warning sign sits on."""
    shift(cover(src("H1")), -420).save("131A.jpg", quality=92)
    cover(src("H4")).save("131B.jpg", quality=92)
    print("131A.jpg, 131B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
