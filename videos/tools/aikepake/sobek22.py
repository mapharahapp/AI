"""Sobek foto nikahan F1 jadi enam (potongan kiri atas = muka Ibu = yang hilang).
python3 sobek22.py F1.png FOLDER_KELUAR"""
import sys, pathlib, json
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
src, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(7)
im = Image.open(src).convert('RGB'); im = im.resize((900, round(900*im.height/im.width)), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(.86)                                   # sedikit pudar
a = np.asarray(im).astype(float); a = a*.9+np.array([22, 17, 8]); im = Image.fromarray(a.clip(0, 255).astype('uint8'))
ph = ImageOps.expand(im, 32, (242, 236, 222)); W, H = ph.size
ph.save(out/'F1.jpg', quality=94)
def garis(n, amp):
    p = np.interp(np.arange(n), np.linspace(0, n, 7), rng.normal(0, amp, 7)); b = np.cumsum(rng.normal(0, 1.1, n)); b -= np.linspace(b[0], b[-1], n)
    return p+b*.6
yy, xx = np.mgrid[0:H, 0:W]
vx = W*.5+garis(H, 15); h1 = H*.47+garis(W, 14); h2 = H*.745+garis(W, 18)
col = (xx > vx[:, None]).astype(int); row = (yy > h1[None]).astype(int)+(yy > h2[None]).astype(int)
P = 20; info = {}
for c in range(2):
    for r in range(3):
        m = Image.fromarray(((col == c) & (row == r)).astype('uint8')*255)
        m2 = Image.new('L', (W+2*P, H+2*P)); m2.paste(m, (P, P))
        luar = Image.new('L', m2.size); luar.paste(255, (P, P, P+W, P+H))
        tebal = m2.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1))
        tebal = Image.fromarray(np.minimum(np.asarray(tebal), np.asarray(luar)))
        pc = Image.new('RGBA', m2.size); pc.paste((247, 244, 237, 255), (0, 0), tebal); pc.paste(ph, (P, P), m)
        b = pc.getbbox(); k = f'P{c}{r}'; pc.crop(b).save(out/f'{k}.png'); info[k] = [b[0]-P, b[1]-P, b[2]-b[0], b[3]-b[1]]
info['W'], info['H'] = W, H
json.dump(info, open(out/'sobek.json', 'w')); print(info)
# foto dari atas: potongan di kain abu-abu, yang hilang dikosongkan
CW, CH = 1400, 1750
rng2 = np.random.default_rng(3)
kain = np.full((CH, CW, 3), (150, 158, 168), float)+rng2.normal(0, 4, (CH, CW, 1))+4*np.sin(np.arange(CH)/2.2)[:, None, None]+3*np.sin(np.arange(CW)/2.2)[None, :, None]
kn = Image.fromarray(kain.clip(0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6))
K2 = np.full((1920, 1080, 3), (150, 158, 168), float)+rng2.normal(0, 4, (1920, 1080, 1))+4*np.sin(np.arange(1920)/2.2)[:, None, None]+3*np.sin(np.arange(1080)/2.2)[None, :, None]
Image.fromarray(K2.clip(0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6)).save(out/'KAIN.jpg', quality=90)
S = 1.06; ROT = {'P10': 1.6, 'P01': -1.8, 'P11': 1.2, 'P02': 1.5, 'P12': -1.4, 'P00': -1.2}
GES = {'P10': (26, -26), 'P01': (-26, 4), 'P11': (28, 6), 'P02': (-24, 40), 'P12': (24, 38), 'P00': (-26, -26)}
for nama, lewat in (('SOBEK', 'P00'), ('LENGKAPSOBEK', None)):
    cv = kn.copy()
    for k in ('P10', 'P01', 'P11', 'P02', 'P12', 'P00'):
        if k == lewat: continue
        x, y, w, h = info[k]; pc = Image.open(out/f'{k}.png'); z = Image.new('RGBA', (w+60, h+60)); z.paste(pc, (30, 30)); z = z.rotate(ROT[k], Image.BICUBIC)
        z = z.resize((round(z.width*S), round(z.height*S)), Image.LANCZOS)
        px, py = round((CW-W*S)/2+(x-30)*S+GES[k][0]), round((CH-H*S)/2+(y-30)*S+GES[k][1])
        sh = z.split()[3].filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v*.5))
        cv.paste((40, 44, 52), (px+8, py+12), sh); cv.paste(z, (px, py), z)
    cv.save(out/f'{nama}.jpg', quality=93)
