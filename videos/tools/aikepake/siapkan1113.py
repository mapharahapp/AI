"""Siapkan gambar video 11-13: simpan JPG, isi layar HP di 13-H1 dengan muka palsu (H2), dan buat lapisan muka untuk topeng 13-H3.
Pakai: python3 siapkan1113.py FOLDER_PNG FOLDER_KERJA"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from scipy import ndimage as nd

from warp import coef

src, dst = map(pathlib.Path, sys.argv[1:3])
PILIH = {'11': dict(H1='a', H2='a', H3='a', H4='b', H5='b', H6='a', H7='a', H8='b'),
         '12': dict(H1='b', H2='b', H3='a', H4='b', H5='a', H6='a', H7='a', H8='b'),
         '13': dict(H1='a', H2='b', H3='c', H4='b', H5='b', H6='b', H7='a')}


def buka(ep, h):
    return Image.open(src / f'{ep}-{h}-{PILIH[ep][h]}.png').convert('RGB')


def bagian(m, seed):
    lab, _ = nd.label(m)
    return nd.binary_fill_holes(lab == lab[seed[1], seed[0]])


def garis(p, q):
    a, b = np.polyfit(p, q, 1)
    return a, b


def sudut(m):
    """empat sudut layar dari garis tepinya (sudut layar melengkung, jadi dihitung dari sisi lurusnya)"""
    ys, xs = np.nonzero(m)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    R = np.arange(int(y0 + (y1 - y0) * .15), int(y1 - (y1 - y0) * .35))
    C = np.arange(int(x0 + (x1 - x0) * .3), int(x1 - (x1 - x0) * .3))
    lf = garis(R, [np.argmax(m[r]) for r in R])
    rt = garis(R, [m.shape[1] - 1 - np.argmax(m[r, ::-1]) for r in R])
    tp = garis(C, [np.argmax(m[:, c]) for c in C])
    bt = garis(C, [m.shape[0] - 1 - np.argmax(m[::-1, c]) for c in C])
    def x(h, v):
        a, b = h; c, d = v
        y = (a * d + b) / (1 - a * c)
        return (c * y + d, y)
    return [x(tp, lf), x(tp, rt), x(bt, rt), x(bt, lf)]


for ep, d in PILIH.items():
    (dst / f'a{ep}').mkdir(parents=True, exist_ok=True)
    for h in d:
        buka(ep, h).save(dst / f'a{ep}' / f'{h}.jpg', quality=93)

# ---- 13-H1: layar HP diisi panggilan video palsu
h1, h2 = buka('13', 'H1'), buka('13', 'H2')
A = np.asarray(h1).astype(int)
m = A.min(2) > 243
m = bagian(m, (322, 1720))
q = sudut(m)
print('layar', [tuple(round(v) for v in p) for p in q])
w, h = 720, 1420
ui = h2.crop((117, 40, 117 + 1240, 40 + round(1240 * h / w))).resize((w, h), Image.LANCZOS)
dr = ImageDraw.Draw(ui, 'RGBA')
dr.rounded_rectangle((w - 210, 40, w - 40, 290), 26, fill=(40, 44, 52, 235), outline=(255, 255, 255, 160), width=4)
dr.ellipse((w - 155, 92, w - 95, 152), fill=(150, 156, 166)); dr.pieslice((w - 185, 166, w - 65, 290), 180, 360, fill=(150, 156, 166))
dr.ellipse((w / 2 - 75, h - 210, w / 2 + 75, h - 60), fill=(230, 51, 45, 255))
dr.arc((w / 2 - 48, h - 150, w / 2 + 48, h - 70), 205, 335, fill=(255, 255, 255, 255), width=20)
lay = ui.transform(h1.size, Image.PERSPECTIVE, coef(q, [(0, 0), (w, 0), (w, h), (0, h)]), Image.BICUBIC)
mk = Image.fromarray((nd.binary_dilation(m, iterations=2) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
out = h1.copy(); out.paste(lay, (0, 0), mk)
out.save(dst / 'a13' / 'H1.jpg', quality=93)

# ---- 13-H3: muka palsu di topeng (lapisan transparan)
h3 = buka('13', 'H3')
B = np.asarray(h3).astype(int)
kulit = nd.binary_dilation((B[..., 0] - B[..., 2] > 28) & (B.max(2) > 60), iterations=3)
m = (B.min(2) > 95) & ~kulit
m = bagian(nd.binary_opening(m, iterations=3), (958, 1143))
ys, xs = np.nonzero(m); print('topeng', xs.min(), xs.max(), ys.min(), ys.max())
x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
muka = [(290, 380), (1200, 380), (1220, 1930), (300, 1930)]   # kotak muka di H2
quad = [(x0 - 4, y0 - 6), (x1 + 4, y0 + 2), (x1 - 6, y1 + 4), (x0 + 6, y1 - 4)]
lay = h2.transform(h3.size, Image.PERSPECTIVE, coef(quad, muka), Image.BICUBIC)
bayang = Image.fromarray(np.clip(nd.gaussian_filter(B.mean(2), 6) * 1.25, 0, 255).astype(np.uint8)).convert('RGB')
lay = ImageChops.multiply(lay, bayang)
lay = Image.blend(lay, h3, .12).convert('RGBA')
a = Image.fromarray((nd.binary_erosion(m, iterations=4) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))
lay.putalpha(a); lay.save(dst / 'a13' / 'M_muka.png')
cek = Image.new('RGB', (1900, 1100))
cek.paste(out.crop((0, 1000, 1200, 2100)), (0, 0))
z = h3.convert('RGBA'); z.alpha_composite(lay); cek.paste(z.convert('RGB').crop((600, 800, 1300, 1900)), (1200, 0))
cek.save(dst / 'cek13.jpg', quality=90)
