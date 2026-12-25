"""Cari empat sudut kain spanduk krem di gambar warung (TL TR BR BL).
Pakai: python3 quad.py GAMBAR [KELUAR_CEK.jpg]"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

def fit(u, v):
    """garis v = a*u + b yang tahan pencilan"""
    u, v = np.asarray(u, float), np.asarray(v, float)
    keep = np.ones(len(u), bool)
    for _ in range(4):
        a, b = np.polyfit(u[keep], v[keep], 1)
        r = np.abs(v - (a*u + b)); keep = r <= max(2.0, 2.2*np.median(r[keep]))
    return a, b

def find(path, dbg=None):
    im = Image.open(path).convert('RGB'); W, H = im.size
    s = 4
    y = np.asarray(im.resize((W//s, H//s)).convert('YCbCr')).astype(np.float32)
    h, w = y.shape[:2]
    # kain krem: Cb di bawah netral, Cr di atas netral, tidak segelap balok, tidak sekuning tenda
    m = (y[..., 0] > 70) & (y[..., 1] > 96) & (y[..., 1] < 124) & (y[..., 2] > 129) & (y[..., 2] < 146)
    m[int(h*.56):] = False
    m = nd.binary_opening(m, iterations=2)
    lab, n = nd.label(m)
    big = 1 + int(np.argmax(nd.sum(m, lab, range(1, n+1))))
    m = nd.binary_fill_holes(lab == big)
    if dbg: Image.fromarray((m*255).astype(np.uint8)).save(dbg)
    ys, xs = np.nonzero(m)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    cx = np.arange(int(x0+(x1-x0)*.08), int(x1-(x1-x0)*.08))
    top = [np.argmax(m[:, c]) for c in cx]; bot = [h-1-np.argmax(m[::-1, c]) for c in cx]
    # bagian atas kain kena bayangan tenda (lebih kuning): naik terus selama masih kain
    wide = (y[..., 0] > 105) & (y[..., 1] < 124) & (y[..., 2] > 129)
    for i, c in enumerate(cx):
        r = top[i]; miss = 0
        while r > 0 and miss < 3:
            r -= 1; miss = 0 if wide[r, c] else miss+1
        top[i] = r + miss
    ry = np.arange(int(y0+(y1-y0)*.22), int(y1-(y1-y0)*.12))
    lef = [np.argmax(m[r]) for r in ry]; rig = [w-1-np.argmax(m[r, ::-1]) for r in ry]
    at, bt = fit(cx, top); ab, bb = fit(cx, bot); al, bl_ = fit(ry, lef); ar, br_ = fit(ry, rig)
    def cross(a, b, c, d):  # y=a*x+b dengan x=c*y+d
        yy = (a*d + b)/(1 - a*c); return (int(round((c*yy + d)*s)), int(round(yy*s)))
    return im, [cross(at, bt, al, bl_), cross(at, bt, ar, br_), cross(ab, bb, ar, br_), cross(ab, bb, al, bl_)]

if __name__ == '__main__':
    im, q = find(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else None)
    print(' '.join(f'{x},{y}' for x, y in q))
    if len(sys.argv) > 2:
        d = ImageDraw.Draw(im); d.line(q+[q[0]], fill=(255, 0, 0), width=6)
        im.resize((im.width//3, im.height//3)).save(sys.argv[2], quality=85)
