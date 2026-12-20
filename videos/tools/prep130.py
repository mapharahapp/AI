"""Prep for Titik Heran #130 (a 175 cm Atlantic bluefin tuna tagged off Cornwall on 2 Nov 2018; on 7 Aug 2019 in the Bay of
Biscay its pop-up tag's temperature jumped from 18,4 to 32,4 °C in 20 seconds, so it sat in a warm-blooded predator,
"most likely an orca" (white sharks run cooler, 35,9 °C average inside for the 11 days); it logged 77 feeding events
from inside the stomach, was regurgitated and washed up on a French beach where a member of the public found it
(Rudd et al., Scientific Reports 14:29352, 2024; SRF 5 Mar 2025)), run in the episode work dir.
vo: the v4 take (vo130.mp3, 32,72 s; TTS spelling "orka" and numbers in words); w130.json holds its words with the
  timings forced alignment gave. render.py tightens the plain pauses and speeds it up to land on 30 s.
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI; 1280 px wide): 1469753 (a caught yellowfin tuna held up on a boat, not the tuna of the
  study) cut to the fish: the angler's face above y 262 and the outboard's MERCURY logo below y 690 stay out, the
  blood on his right hand is softened; 9125058 (a wild orca pod, cut close and upscaled 1,4x); 2434070 (two orcas in a
  marine park); 34672 (real laron, winged termites, swarming on a stump: the frame #131 opens on, so the pagi reel runs
  into the sore one; pv34672, shared with prep131.py).
- Higgsfield images generated for this batch via MCP on 20 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CS, H4 Seedream 4.5 1440x2560): H1 (gloved hands hold the tag over the tuna in a sling; no face)
  moved down 250 px so the hands sit under the title, H2 (the tuna races up toward the full moon), H3 (an orca's fin in
  the moonlit sea, the tuna below; no blood) moved up 120 px, H4 (the tag on a sunrise beach), H5 (a hand in a beige
  sleeve picks it up; the engraving is a pattern no one can read). All are labelled "ilustrasi".
sampul: the backgrounds of the flyer-carousel covers (130A, 130B).
usage: python3 prep130.py [images] [sampul]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import cover, shift, framed, src, px
from prep120 import soften

STAIN_1469753 = [(820, 545, 930, 650)]       # blood on the angler's right hand and wrist


def pv34672():
    """real laron swarming on a stump, the photo at 0,96x from y 600: the swarm on the stump's crown sits between the
    title and the captions; #130 ends and #131 starts and ends on it"""
    return framed(px(34672), (80, 60, 1200, 960), 600, dark=0.5)


def images():
    tuna = soften(px(1469753), STAIN_1469753, sigma=9)
    framed(tuna, (120, 262, 1240, 690), 700, dark=0.5).save("img/1469753v.jpg", quality=95)
    framed(px(9125058), (260, 420, 1040, 840), 680, dark=0.5).save("img/9125058v.jpg", quality=95)
    framed(px(2434070), (0, 180, 1280, 830), 640, dark=0.5).save("img/2434070v.jpg", quality=95)
    pv34672().save("img/34672v.jpg", quality=95)
    shift(cover(src("H1")), -250).save("img/H1.jpg", quality=95)
    cover(src("H2")).save("img/H2.jpg", quality=95)
    shift(cover(src("H3")), 120).save("img/H3.jpg", quality=95)
    cover(src("H4")).save("img/H4.jpg", quality=95)
    cover(src("H5")).save("img/H5.jpg", quality=95)
    print("img/1469753v, 9125058v, 2434070v, 34672v, H1, H2, H3, H4, H5")


def sampul():
    """Backgrounds of the flyer-carousel covers (videos/sampul/flyer-carousel/src/): 130A = the orca's fin in the
    moonlit sea with the tuna below (H3) moved down 250 px, the headline in the dark sky above the fin; 130B = the tag
    on the sunrise beach (H4), the object scene the cover's data card sits on."""
    shift(cover(src("H3")), -250).save("130A.jpg", quality=92)
    cover(src("H4")).save("130B.jpg", quality=92)
    print("130A.jpg, 130B.jpg (copy to videos/sampul/flyer-carousel/src/)")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images"]:
        globals()[a]()
