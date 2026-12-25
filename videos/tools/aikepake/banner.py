"""Tempel karya spanduk ke kain kosong di gambar warung (episode 01).
Kain dipisahkan dari kepala/tangan tokoh lewat warnanya, jadi tokoh tetap di depan spanduk.
Pakai: python3 banner.py GAMBAR.png KARYA.png KELUAR.jpg "x,y x,y x,y x,y"  (TL TR BR BL)"""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

def coeffs(dst, src):
    A = []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y]]
    return np.linalg.solve(np.array(A, float), np.array(src, float).reshape(8))

def main(scene, art, out, quad):
    im = Image.open(scene).convert('RGB'); W, H = im.size
    q = [tuple(map(float, p.split(','))) for p in quad.split()]
    x0, y0 = int(min(p[0] for p in q))-20, int(min(p[1] for p in q))-20
    x1, y1 = int(max(p[0] for p in q))+20, int(max(p[1] for p in q))+20
    crop = im.crop((x0, y0, x1, y1)); w, h = crop.size
    a = Image.open(art).convert('RGB'); aw, ah = a.size
    dst = [(p[0]-x0, p[1]-y0) for p in q]
    warp = a.transform((w, h), Image.PERSPECTIVE, coeffs(dst, [(0, 0), (aw, 0), (aw, ah), (0, ah)]), Image.BICUBIC)
    c = np.asarray(crop).astype(np.float32)
    ycc = np.asarray(crop.convert('YCbCr')).astype(np.float32)
    ref = np.median(c[int(h*.3):int(h*.6), int(w*.25):int(w*.6)].reshape(-1, 3), 0)
    ref_y = np.median(ycc[int(h*.3):int(h*.6), int(w*.25):int(w*.6)].reshape(-1, 3), 0)
    ch = np.hypot(ycc[..., 1]-ref_y[1], ycc[..., 2]-ref_y[2])
    cloth = ((ch < 17) & (ycc[..., 0] > ref_y[0]*0.52)).astype(np.uint8)*255
    top = int(h*.55)          # bagian atas kain tidak pernah tertutup tokoh, cukup buang tali yang gelap
    cloth[:top] = np.where((ycc[:top, :, 0] > ref_y[0]*.5) & (ch[:top] < 34), 255, 0)
    # isi lubang kecil di kain dan buang bercak kecil di luar kain
    m = Image.fromarray(cloth).filter(ImageFilter.MedianFilter(9))
    m = np.array(m)
    from scipy import ndimage as nd
    lab, n = nd.label(m > 127)
    m = lab == 1+int(np.argmax(nd.sum(np.ones_like(lab), lab, range(1, n+1))))
    m = m.astype(np.uint8)*255
    m = Image.fromarray(m).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.3))
    pm = Image.new('L', (w, h), 0)
    ImageDraw.Draw(pm).polygon([tuple(p) for p in dst], fill=255)
    pm = pm.filter(ImageFilter.GaussianBlur(1.0))
    alpha = np.minimum(np.asarray(m), np.asarray(pm)).astype(np.float32)[..., None]/255
    shade = (c @ np.array([.3, .59, .11], np.float32)) / float(ref @ np.array([.3, .59, .11]))
    shade = np.clip(shade, .55, 1.25)[..., None]
    art_px = np.asarray(warp).astype(np.float32) * shade * np.array([1.0, .985, .95], np.float32)
    res = c*(1-alpha*.97) + np.clip(art_px, 0, 255)*alpha*.97
    im.paste(Image.fromarray(np.clip(res, 0, 255).astype(np.uint8)), (x0, y0))
    im.save(out, quality=94)

if __name__ == '__main__':
    main(*sys.argv[1:5])
