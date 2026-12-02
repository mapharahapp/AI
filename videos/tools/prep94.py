"""Prepare Arif's Higgsfield images and two Pixabay photos for Titik Heran #94 (run in the episode work dir).
img/H1_orig.png .. H6_orig.png (Arif's uploads 94-H1..94-H6) -> img/H1d.jpg, H2.jpg .. H6.jpg, all 1080x1920.
- H1 (Lisbon hotel room) shows the spy's face in profile, so only the left part is used: the wall of cards, the guidebook,
  the typewriter and his hands (H1d, cut at x 700 so neither the face nor the hat brim is in it).
- H2 and H5 came small (768x1344) and are scaled up to cover 1080x1920. H5 (radio at night) showed a little of the
  profile under the hat brim: the inside of the face is pressed down to the shadow's own dark tone, the outline stays.
- H3 (obituary + pension envelope): the made-up newspaper words (masthead, headline, the frame heading, the banknote
  lettering) are blurred, so nothing reads as fake text.
- H4 (soldiers waiting at Calais): the eagle on the middle soldier's chest and the decals on three helmets are filled in
  from the surrounding cloth / steel (normalised blur plus the grain of a nearby patch), so no insignia is left.
- H6 (the spy before the wall of 27 cards; the skema agen27 background and the cover) came out with the back of a head on
  a front-facing body (tie and lapels show), so the hair under the hat brim is pressed into the dark of a face in shadow.
- Pixabay 1398738 (Iron Cross 2nd class, reverse "1813") is cut above the eagle stamp and the "1945" date of the
  document under it: img/1398738c.jpg.
usage: python3 prep94.py
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920


def cover(im):
    k = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


def src(k):
    return Image.open(f"img/{k}_orig.png").convert("RGB")


def blur_boxes(im, boxes, r):
    im = im.copy()
    for b in boxes:
        reg = im.crop(b).filter(ImageFilter.GaussianBlur(r))
        m = Image.new("L", reg.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([4, 4, reg.width - 5, reg.height - 5], radius=10, fill=255)
        im.paste(reg, b[:2], m.filter(ImageFilter.GaussianBlur(4)))
    return im


def fill(a, box, src_off, r=14):
    """fill an elliptical area with the blurred surroundings plus the high-frequency grain of a patch src_off away"""
    x0, y0, x1, y1 = box
    m = Image.new("L", (a.shape[1], a.shape[0]), 0)
    ImageDraw.Draw(m).ellipse(box, fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    pad = 3 * r
    X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(a.shape[1], x1 + pad), min(a.shape[0], y1 + pad)
    sub = a[Y0:Y1, X0:X1]
    keep = 1 - m[Y0:Y1, X0:X1]
    num = np.stack([np.asarray(Image.fromarray(np.clip(sub[..., c] * keep, 0, 255).astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(r)), np.float32) for c in range(3)], -1)
    den = np.asarray(Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
    smooth = num / np.maximum(den, 1e-3)[..., None]
    dx, dy = src_off
    patch = a[Y0 + dy:Y1 + dy, X0 + dx:X1 + dx]
    pl = np.stack([np.asarray(Image.fromarray(np.clip(patch[..., c], 0, 255).astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(4)), np.float32) for c in range(3)], -1)
    grain = patch - pl
    mm = m[Y0:Y1, X0:X1][..., None]
    a[Y0:Y1, X0:X1] = sub * (1 - mm) + (smooth + grain) * mm
    return a


# H1: the desk side of the hotel room, no face
h1 = src("H1")
h1.crop((0, 1150, 700, 1150 + round(700 * 16 / 9))).resize((W, H), Image.LANCZOS).save("img/H1d.jpg", quality=95)

# H2: the British official says no
cover(src("H2")).save("img/H2.jpg", quality=95)

# H3: blur the fake lettering
h3 = blur_boxes(src("H3"), [(150, 515, 995, 775), (40, 800, 380, 900), (470, 760, 735, 860), (480, 1395, 1030, 1485)], 10)
cover(h3).save("img/H3.jpg", quality=95)

# H4: remove the eagle and the helmet decals
a = np.asarray(src("H4"), np.float32).copy()
for box, off in [((498, 1118, 582, 1188), (-95, 40)),    # chest eagle, middle soldier
                 ((170, 304, 222, 356), (-60, 30)),      # helmet decal, soldier with binoculars
                 ((568, 733, 622, 787), (-70, 10)),      # helmet decal, middle soldier
                 ((698, 1462, 762, 1538), (-110, -40))]: # helmet decal, front soldier
    a = fill(a, box, off)
cover(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))).save("img/H4.jpg", quality=95)

# H5: press the faint profile under the hat brim into shadow
h5 = src("H5")
a = np.asarray(h5, np.float32)
m = Image.new("L", h5.size, 0)
ImageDraw.Draw(m).ellipse([236, 640, 352, 800], fill=255)   # cheek, nose and chin (768x1344 coordinates)
m = np.asarray(m.filter(ImageFilter.GaussianBlur(10)), np.float32) / 255
lum = a @ np.array((0.299, 0.587, 0.114), np.float32)
m = (m * np.clip((205 - lum) / 40, 0, 1))[..., None]       # the figure only: the lit wall behind keeps its tone
dark = np.array((20, 17, 14), np.float32)
out = a * (1 - 0.88 * m) + dark * 0.88 * m
cover(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))).save("img/H5.jpg", quality=95)

# H6: the spy before the wall of cards (agen27 background, cover); the hair where the face should be goes into shadow
h6 = src("H6")
a = np.asarray(h6, np.float32)
m = Image.new("L", h6.size, 0)
ImageDraw.Draw(m).ellipse([628, 918, 852, 1050], fill=255)   # under the hat brim, down to the collar (1440x2560 coordinates)
m = np.asarray(m.filter(ImageFilter.GaussianBlur(14)), np.float32) / 255
lum = a @ np.array((0.299, 0.587, 0.114), np.float32)
m = (m * np.clip((215 - lum) / 45, 0, 1))[..., None]        # the head only: the lit wall behind keeps its tone
dark = np.array((16, 13, 11), np.float32)
out = a * (1 - 0.92 * m) + dark * 0.92 * m
cover(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))).save("img/H6.jpg", quality=95)

# Iron Cross photo without the eagle stamp and the 1945 date
Image.open("img/1398738.jpg").convert("RGB").crop((50, 0, 830, 690)).save("img/1398738c.jpg", quality=95)
print("img/H1d.jpg H2.jpg H3.jpg H4.jpg H5.jpg H6.jpg 1398738c.jpg")
