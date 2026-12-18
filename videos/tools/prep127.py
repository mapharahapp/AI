"""Prep for Titik Heran #127 (Mon 5 Nov 2018: a flight from Bengkulu to Jakarta carried more than two tonnes of durian in
its hold; the smell reached the cabin, passengers argued with the crew and refused to fly; the airline said the smell
would go once airborne and had put pandan leaves and coffee powder with the fruit; the durian was unloaded and the plane
left about an hour late; durian may go in the hold if it is wrapped tight, the airline said), run in the episode work dir.
The airline is never named (on screen, in the VO or the caption).
vo: the v4 take (vo127.mp3, 32,37 s); w127.json holds its words with the timings forced alignment gave. render.py
  tightens the plain pauses and speeds it up to land on 30 s.
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI): 2570438 (an airliner cabin from the back, passengers seen from behind; not that plane)
  framed at y 640 on a blurred copy of itself, the same frame #126 ends on (prep126.py makes it the same way), so the
  two reels loop into each other and #127 loops onto itself; 262735 (pandan leaves) framed at full width at y 690;
  6487114 (cups of ground coffee) moved down under the title; 314915 (a durian pile) and 519008 (a cabin seen from the
  aisle) are used by skema127.py.
- Higgsfield images generated for this batch via MCP on 18 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CS): H1 (the cabin aisle: passengers standing and arguing with a flight attendant seen from behind;
  the few cheeks and profiles that show softened), H1c (its close cut on the standing group), H2b (from the plane's
  door, a man in batik walks down the stairs), H3 (ground crew from behind unload white durian sacks onto a cart), H4b
  (from above, hands tape shut a box of net-wrapped durians; H4c its close cut). All are labelled "ilustrasi"; no face
  shows and no AI text can be read.
usage: python3 prep127.py [images] [sampul]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px
from prep120 import soften

H1_FACES = [(510, 880, 700, 1100),     # the grey-shirted man pinching his nose: cheek and ear
            (940, 840, 1130, 1040),    # the batik man's profile
            (850, 930, 1010, 1090),    # the second grey shirt's cheek
            (40, 1170, 200, 1290),     # a seated man's profile on the left
            (0, 1460, 240, 1820),      # the seated man bottom left: ear and cheek
            (1390, 1500, 1536, 1800)]  # the seated woman bottom right: cheek


def images():
    framed(px(2570438), (190, 0, 1090, 848), 640, dark=0.55).save("img/2570438v.jpg", quality=95)
    framed(px(262735), (0, 0, 1280, 936), 690, dark=0.5).save("img/262735v.jpg", quality=95)
    shift(cover(px(6487114)), -180).save("img/6487114v.jpg", quality=95)
    h1 = soften(src("H1"), H1_FACES, sigma=12)
    cover(h1).save("img/H1.jpg", quality=95)
    cover(h1, (360, 820, 1300, 2491)).save("img/H1c.jpg", quality=95)
    for k in ("H2b", "H3"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    cover(src("H4b")).save("img/H4.jpg", quality=95)
    cover(src("H4b"), (200, 560, 1336, 2580)).save("img/H4c.jpg", quality=95)
    print("img/2570438v, 262735v, 6487114v, H1, H1c, H2b, H3, H4, H4c")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 127A = the cabin row (H1, faces
    softened) moved down 200 px, its calm ceiling under the headline; 127B = the durian sacks unloaded from the hold (H3) moved down
    260 px, under the baggage tag."""
    shift(cover(soften(src("H1"), H1_FACES, sigma=12)), -200).save("127A.jpg", quality=92)
    shift(cover(src("H3")), -260).save("127B.jpg", quality=92)
    print("127A.jpg, 127B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
