"""Prep for Titik Heran #124 (the first modern barcode scan, 26 Jun 1974 at 08.01, Marsh Supermarket in Troy, Ohio:
a 10-pack of Juicy Fruit gum, 67 cents; the idea began in 1949 as four fingers drawn through Miami beach sand, and the
patent sold for 15,000 dollars), run in the episode work dir.
vo: the v4 take (vo124.mp3, 30,04 s, TTS "nge-sken", "barkod", "di-sken", "hape"); w124.json holds the take's words
  as written for the TTS with the timings Scribe heard (Scribe heard "nge-scan", "barcode", "di-scan", "hp" right).
  render.py keeps the take's own pauses (TIGHT None) and speeds it up about 1,5 % to land on 30 s (TARGET).
images: every still as a finished 1080x1920 frame, so the title (y 300-700), the watermark band and the captions
(y 1210-1400) stay clear of what matters.
- Pixabay photos (real, not AI): 3671507 (gum pellets spilling from a foil bag) at full width on a blurred copy of
  itself; 5983140 (a gloved hand with a handheld scanner) is used by skema124.py.
- Higgsfield images generated for this batch via MCP on 17 Dec 2026 (hf/*.png; Nano Banana 2 2K 1536x2752 with the
  reference sheet CS; H2 and H4 Seedream 4.5 1440x2560): H1 (four finger grooves in Miami beach sand, 1949), H2 (a
  1950s workbench: bull's-eye and bar codes on graph paper, a dead reader machine), H3 (the 1974 checkout: the cashier
  from behind, the customer from the chest down puts the gum on the belt), H4 (the gum pack on the counter, barcode end
  to camera), H5 (the cashier's hand slides the pack over the red laser window; the canned goods behind softened, their
  pseudo-labels and barcodes unreadable), H5c (its close cut on the barcode). All are labelled "ilustrasi"; no face
  shows and no AI text can be read.
clips: 21117v (a real supermarket checkout, 2560x1440: a 9:16 cut on the cashier in teal; the shop signs at the top
  blurred) and 31701v (a real long queue behind railings, 1920x1080: a 9:16 cut; the shop signs above the queue
  blurred), also the opening clip of #125.
usage: python3 prep124.py [images] [clips]
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep107 import W, H, cover, shift, src, px
from prep120 import soften, inset


def images():
    inset(px(3671507), (0, 150, 1100, 850), 1080, 900, dark_=0.35).save("img/3671507v.jpg", quality=95)
    for k in ("H1", "H2", "H3", "H4"):
        cover(src(k)).save(f"img/{k}.jpg", quality=95)
    h5 = soften(src("H5"), [(760, 1050, 1536, 1830)], sigma=14)       # the cans' pseudo-labels and barcodes
    cover(h5).save("img/H5.jpg", quality=95)
    cover(h5, (440, 1150, 1340, 2750)).save("img/H5c.jpg", quality=95)
    print("img/3671507v, H1-H5, H5c")


def vclip(i, x0, w, h, blur, ss, t, out, sigma=18, feather=0):
    """a w x h cut (from x0) of a clip, scaled to 1080x1920, with the band blur = (y0, y1) of the cut blurred;
    feather > 0 fades the band's lower edge over that many output pixels (a grey mask PNG and maskedmerge)"""
    y0, y1 = blur
    b0, b1 = round(y0 * H / h), round(y1 * H / h)
    if feather:
        from PIL import Image
        m = Image.new("L", (W, H), 0)
        for y in range(H):
            v = 255 if b0 <= y < b1 - feather // 2 else max(0, min(255, round(255 * (b1 + feather // 2 - y) / feather))) \
                if y >= b0 else 0
            m.paste(v, (0, y, W, y + 1))
        mp = f"/tmp/mask_{i}.png"
        m.save(mp)
        vf = (f"[0:v]fps=30,crop={w}:{h}:{x0}:0,scale={W}:{H}:flags=lanczos,format=gbrp,split[a][b];"
              f"[b]gblur=sigma={sigma}:steps=3[bl];[1:v]scale={W}:{H},format=gbrp[m];"
              f"[a][bl][m]maskedmerge,format=yuv420p")
        ins = ["-i", f"clips/{i}.mp4", "-loop", "1", "-i", mp]
    else:
        vf = (f"[0:v]fps=30,crop={w}:{h}:{x0}:0,scale={W}:{H}:flags=lanczos,split[a][b];"
              f"[b]crop={W}:{b1 - b0}:0:{b0},gblur=sigma={sigma}:steps=3[bl];"
              f"[a][bl]overlay=0:{b0},format=yuv420p")
        ins = ["-i", f"clips/{i}.mp4"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(t)] + ins +
                   ["-filter_complex", vf, "-t", str(t), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                    out], check=True)
    print(out)


def clips():
    vclip(21117, 670, 810, 1440, (0, 430), 0.0, 6.0, "clips/21117v.mp4", sigma=40, feather=160)
    vclip(31701, 752, 608, 1080, (270, 480), 0.0, 14.0, "clips/31701v.mp4")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["images", "clips"]:
        globals()[a]()
