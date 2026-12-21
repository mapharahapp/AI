"""Prep for Titik Heran #133 (the great hornbill, Buceros bicornis, in Indonesia only in Sumatra: the female seals
herself into a tree hollow with a wall of her own and her mate's droppings, leaving a narrow slit; she moults fully and
cannot fly; for more than 2 months (38-40 days of incubation and about 5 weeks after hatching) the male brings all
her food through the slit; when she breaks out, the chick seals the entrance again itself (Animal Diversity Web;
Wikipedia "Great hornbill")), run in the episode work dir.
vo: the v4 take (vo133.mp3, 29,73 s); w133.json holds the script's words with the timings Scribe heard (65 words).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI; at most 1280 px): 5606205 (a male great hornbill tossing a piece of fruit, red eye; the
  frame the reel opens and ends on, and #132 ends on: pv5606205 from prep132.py); 7996382 (an Indian grey hornbill
  beside its open nest hole, 2023; another species, labelled so).
- Higgsfield images generated for this batch via MCP on 21 Dec 2026 (hf/*.png; one reference sheet CS of the female,
  the male and the sealed nest; Seedream 4.5 1440x2560 for H1, H3, H4, Nano Banana 2 1536x2752 for H2, H5): H1 (the
  sealed entrance, the female's bill tip in the slit) and H1t (cut close to the dry plaster), H2 (the female inside
  the hollow among shed feathers, one egg) and H2t (cut to her ragged wings and the feathers), H3 (the male passes a
  fruit to the female's bill in the slit) moved down 150 px, H4 (the opened nest, the female stretching a new wing)
  moved down 80 px, H5 (the half-grown chick at the opening with a lump of plaster). All are labelled "ilustrasi".
sampul: the backgrounds of the flyer-carousel covers (133A, 133B).
usage: python3 prep133.py [images] [sampul]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px, dark
from prep132 import pv5606205


def images():
    pv5606205().save("img/5606205v.jpg", quality=95)
    framed(px(7996382), (0, 250, 1050, 1207), 740, dark=0.5).save("img/7996382v.jpg", quality=95)
    cover(src("H1")).save("img/H1.jpg", quality=95)
    cover(src("H1"), box=(270, 650, 1170, 2250)).save("img/H1t.jpg", quality=95)
    cover(src("H2")).save("img/H2.jpg", quality=95)
    cover(src("H2"), box=(330, 900, 1536, 2752)).save("img/H2t.jpg", quality=95)
    shift(cover(src("H3")), -150).save("img/H3.jpg", quality=95)
    shift(cover(src("H4")), -80).save("img/H4.jpg", quality=95)
    cover(src("H5")).save("img/H5.jpg", quality=95)
    print("img/5606205v, 7996382v, H1, H1t, H2, H2t, H3, H4, H5")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 133A = the male passing a fruit
    into the slit (H3) moved down 420 px under a dark band for the headline; 133B = the sealed entrance with the
    female's bill in the slit (H1), the object scene the cover's data card sits on."""
    dark(shift(cover(src("H3")), -420), [(0, 0.6), (900, 0.45), (1150, 0.0), (1920, 0.0)]).save("133A.jpg", quality=92)
    cover(src("H1")).save("133B.jpg", quality=92)
    print("133A.jpg, 133B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
