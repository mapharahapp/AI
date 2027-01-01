# Membuat foto sobek contoh untuk video 22 (gratis, lewat kode). python3 fotosobek.py FOTO X0 Y0 X1 Y1 KELUAR [HILANG]
# HILANG = kolom,baris potongan yang tidak ada (kosong = lengkap)
import sys, numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageChops
src, x0, y0, x1, y1, out = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
lost = tuple(map(int, sys.argv[7].split(','))) if len(sys.argv) > 7 else None
rng = np.random.default_rng(22)
im = Image.open(src).convert('RGB').crop((x0, y0, x1, y1)); im = im.resize((900, round(900 * im.height / im.width)))
g = np.asarray(ImageOps.autocontrast(im.convert('L'), cutoff=1), float) / 255
sep = np.stack([g * 205 + 45, g * 190 + 36, g * 160 + 26], -1)          # kertas foto tua
ph = Image.fromarray(sep.clip(0, 255).astype('uint8')); ph = ImageOps.expand(ph, 34, (240, 232, 212))
W, H = ph.size
def garis(n, amp):   # garis sobekan: lengkung besar + gerigi kecil
    a = np.interp(np.arange(n), np.linspace(0, n, 7), rng.normal(0, amp, 7)); b = np.cumsum(rng.normal(0, 1.1, n)); b -= np.linspace(b[0], b[-1], n)
    return a + b * .6
yy, xx = np.mgrid[0:H, 0:W]
vx = W * .5 + garis(H, 26); h1 = H * .36 + garis(W, 20); h2 = H * .68 + garis(W, 20)
col = (xx > vx[:, None]).astype(int); row = (yy > h1[None]).astype(int) + (yy > h2[None]).astype(int)
CW, CH = 1400, 1750
kain = np.full((CH, CW, 3), (196, 203, 205), float) + rng.normal(0, 3, (CH, CW, 1)) + 5 * np.sin(np.arange(CH) / 2.2)[:, None, None]
cv = Image.fromarray(kain.clip(0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6))
for c in range(2):
    for r in range(3):
        if (c, r) == lost: continue
        m = Image.fromarray(((col == c) & (row == r)).astype('uint8') * 255)
        tebal = m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1))   # serat putih di tepi sobekan
        luar = Image.new('L', (W, H), 255); tebal = ImageChops.multiply(tebal, luar)
        pc = Image.new('RGBA', (W + 120, H + 120)); pc.paste((246, 243, 236, 255), (60, 60), tebal); pc.paste(ph, (60, 60), m)
        pc = pc.rotate(float(rng.uniform(-4, 4)), Image.BICUBIC, center=(60 + W * (.25 + .5 * c), 60 + H * (.18 + .33 * r)))
        px = (CW - W) // 2 - 60 + (c * 2 - 1) * 26 + int(rng.integers(-8, 9)); py = (CH - H) // 2 - 60 + (r - 1) * 34 + int(rng.integers(-8, 9))
        sh = pc.split()[3].filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * .45))
        cv.paste((40, 44, 48), (px + 8, py + 12), sh); cv.paste(pc, (px, py), pc)
cv.save(out, quality=92); print(out, cv.size)
