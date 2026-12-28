"""Menempelkan tulisan transparan ke kertas miring di foto (perspektif).
Pakai: python3 warp.py FOLDER_TULISAN FOLDER_ASET  (tulisan dari kertas08.js, hasil K_judul/min20/empat/lingkar.png)"""
import pathlib
import sys

import numpy as np
from PIL import Image


def coef(dst, src):
    a, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        a += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        b += [u, v]
    return np.linalg.solve(np.array(a, float), np.array(b, float)).tolist()


def tempel(png, size, quad, out, op=1.0):
    """quad = sudut kertas di foto, urut kiri atas, kanan atas, kanan bawah, kiri bawah."""
    im = Image.open(png).convert('RGBA')
    w, h = im.size
    o = im.transform(size, Image.PERSPECTIVE, coef(quad, [(0, 0), (w, 0), (w, h), (0, h)]), Image.BICUBIC)
    if op < 1:
        o.putalpha(o.getchannel('A').point(lambda v: int(v * op)))
    o.save(out)


if __name__ == '__main__':
    src, dst = map(pathlib.Path, sys.argv[1:3])
    KERTAS08 = [(447, 1765), (1342, 1774), (1318, 2356), (469, 2332)]
    for k in ('judul', 'min20', 'empat', 'lingkar'):
        tempel(src / f'k_{k}.png', (1536, 2736), KERTAS08, dst / f'K_{k}.png', .93)
