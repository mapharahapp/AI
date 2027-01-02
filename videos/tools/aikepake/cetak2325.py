"""Cetak tulisan kardus QRIS (24), layar HP (23), dan versi kartun selfie Nadia (25) ke gambar yang kertasnya sengaja dikosongkan.
Pakai: python3 cetak2325.py FOLDER_KERJA FOLDER_LAPISAN"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageChops, ImageEnhance, ImageFilter

from warp import coef

K, L = map(pathlib.Path, sys.argv[1:3])


def cetak(foto, nama, q, halus=.8):
    im = Image.open(L / f'k_{nama}.png').convert('RGB')
    w, h = im.size
    lay = ImageChops.invert(im).transform(foto.size, Image.PERSPECTIVE, coef(q, [(0, 0), (w, 0), (w, h), (0, h)]), Image.BICUBIC)
    return ImageChops.multiply(foto, ImageChops.invert(lay.filter(ImageFilter.GaussianBlur(halus))))


KARDUS = {'H1': [(387, 1029), (1459, 1053), (1410, 2313), (350, 2211)],
          'H6': [(1186, 1499), (1416, 1496), (1441, 1735), (1201, 1748)],
          'H9': [(977, 1595), (1465, 1626), (1404, 2356), (916, 2286)]}
for h, q in KARDUS.items():
    cetak(Image.open(K / 'a24' / f'{h}.jpg').convert('RGB'), 'kardus', q).save(K / 'a24' / f'{h}S.jpg', quality=94)
im = Image.open(K / 'a24/H7.jpg').convert('RGB')
im = cetak(im, 'kiri', [(735, 2195), (895, 2170), (1015, 2345), (822, 2365)], .6)
im = cetak(im, 'kanan', [(960, 2152), (1118, 2142), (1258, 2303), (1072, 2315)], .6)
cetak(im, 'stand', [(1166, 1912), (1310, 1890), (1306, 2126), (1170, 2148)], .6).save(K / 'a24/H7S.jpg', quality=94)
cetak(Image.open(K / 'a23/H9.jpg').convert('RGB'), 'hp', [(652, 2320), (846, 2411), (724, 2465), (527, 2365)], .6).save(K / 'a23/H9S.jpg', quality=94)


def kartun(f):
    """selfie jadi kartun: warna dihaluskan dan dikelompokkan, lalu garis tepi ditebalkan (bukan hasil aplikasi sungguhan)"""
    k = f.resize((768, 1368), Image.LANCZOS)
    for _ in range(3):
        k = k.filter(ImageFilter.MedianFilter(7))
    w = ImageEnhance.Color(k.quantize(22, Image.MEDIANCUT, dither=0).convert('RGB').filter(ImageFilter.MedianFilter(5))).enhance(1.55)
    g = k.convert('L')
    a, b = (np.asarray(g.filter(ImageFilter.GaussianBlur(r)), float) for r in (1.2, 2.6))
    garis = Image.fromarray(np.clip(255 - np.clip(b - a - 1.2, 0, 99) * 42, 0, 255).astype('uint8')).filter(ImageFilter.MedianFilter(3))
    return ImageChops.multiply(ImageEnhance.Brightness(w).enhance(1.08), Image.merge('RGB', [garis] * 3)).resize(f.size, Image.LANCZOS)


kartun(Image.open(K / 'a25/H3.jpg').convert('RGB')).save(K / 'a25/H3K.jpg', quality=93)
