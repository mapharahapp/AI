"""Prepare Arif's Higgsfield images for Titik Heran #92 (run in the episode work dir).
img/H1_orig.png .. H4_orig.png (Arif's uploads 92-H1..92-H4, saved as RGB png) -> img/H1.jpg .. H4.jpg.
H2 (the young scholar as a side silhouette at a window): the profile still showed a little cheek and eye shading, so the
inside of the face is pressed down to the silhouette's own dark tone; the outline against the window stays, no features.
usage: python3 prep92.py
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

for k in ("H1", "H3", "H4"):
    Image.open(f"img/{k}_orig.png").convert("RGB").save(f"img/{k}.jpg", quality=95)

im = Image.open("img/H2_orig.png").convert("RGB")
a = np.asarray(im, np.float32)
m = Image.new("L", im.size, 0)
ImageDraw.Draw(m).ellipse([380, 392, 452, 512], fill=255)   # inside of the profile (768x1344 coordinates)
m = np.asarray(m.filter(ImageFilter.GaussianBlur(9)), np.float32) / 255
lum = a @ np.array((0.299, 0.587, 0.114), np.float32)
m = (m * np.clip((228 - lum) / 38, 0, 1))[..., None]   # only the figure: the bright window behind the profile stays
dark = np.array((22, 16, 11), np.float32)
out = a * (1 - 0.9 * m) + dark * 0.9 * m
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save("img/H2.jpg", quality=95)
print("img/H1.jpg img/H2.jpg img/H3.jpg img/H4.jpg")
