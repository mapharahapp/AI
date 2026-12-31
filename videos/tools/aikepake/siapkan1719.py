"""Siapkan gambar video 17-19: simpan JPG pilihan, foto profil, dan cetak kalender serta layar HP di gambar 19.
Pakai: python3 siapkan1719.py FOLDER_PNG FOLDER_KERJA [LAYAR_HP.png]"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage as nd

from warp import coef

src, dst = map(pathlib.Path, sys.argv[1:3])
PILIH = {'17': dict(H1='b', H2='a', H3='b', H4='b', H5='a', H6='a', H7='a', H8='b'),
         '18': dict(H1='b', H2='a', H3='a', H4='a', H5='a', H6='a', F1='a', F2='a', F3='a'),
         '19': dict(H1='b', H2='a', H3='a', H4='a', H5='b', H6='a', H7='b', H8='b')}


def buka(ep, h):
    return Image.open(src / f'{ep}-{h}-{PILIH[ep][h]}.png').convert('RGB')


for ep, d in PILIH.items():
    (dst / f'a{ep}').mkdir(parents=True, exist_ok=True)
    for h in d:
        im = buka(ep, h)
        if h[0] == 'F':
            im = im.resize((1200, 1200), Image.LANCZOS)
        im.save(dst / f'a{ep}' / f'{h}.jpg', quality=93)

# ---- foto profil Bu Tini (lembar tokoh baju baru)
Image.open(src / 'CS-TINI-b.png').convert('RGB').crop((0, 150, 810, 960)).resize((400, 400), Image.LANCZOS).save(dst / 'a17' / 'P_tini.jpg', quality=93)

# ---- 19: kalender dan layar HP
ANTON = str(dst / 'font' / 'anton.ttf')
INTER = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def cetak(foto, im, q, halus=.7):
    """tinta di atas kertas: dikalikan supaya cahaya dan jari tetap kelihatan"""
    w, h = im.size
    lay = ImageChops.invert(im).transform(foto.size, Image.PERSPECTIVE, coef(q, [(0, 0), (w, 0), (w, h), (0, h)]), Image.BICUBIC)
    return ImageChops.multiply(foto, ImageChops.invert(lay.filter(ImageFilter.GaussianBlur(halus))))


def kalender(w, h, tegak):
    im = Image.new('RGB', (w, h), 'white')
    dr = ImageDraw.Draw(im)
    f = lambda s: ImageFont.truetype(ANTON, s)
    if tegak:
        dr.rectangle((0, 0, w, 250), fill=(222, 44, 38))
        dr.text((w / 2, 122), 'JANUARI', font=f(170), fill='white', anchor='mm')
        dr.text((w / 2, 700), '1', font=f(760), fill=(214, 40, 34), anchor='mm')
        dr.text((w / 2, 1160), 'JUMAT', font=f(150), fill=(30, 30, 34), anchor='mm')
        dr.text((w / 2, 1320), '2027', font=f(110), fill=(90, 90, 96), anchor='mm')
    else:
        dr.rectangle((0, 0, w, 190), fill=(222, 44, 38))
        dr.text((w / 2, 92), 'JANUARI 2027', font=f(130), fill='white', anchor='mm')
        dr.text((w / 2, 540), '1', font=f(560), fill=(214, 40, 34), anchor='mm')
    return im


h1, h2 = buka('19', 'H1'), buka('19', 'H2')
h1 = cetak(h1, kalender(1050, 880, False), [(954, 2101), (1270.7, 2060.7), (1315, 2330), (993.3, 2385)])
cetak(h2, kalender(1000, 1460, True), [(565, 1665), (927.5, 1665), (927.5, 2204), (546, 2199)]).save(dst / 'a19' / 'H2.jpg', quality=94)
if len(sys.argv) > 3:
    ui = Image.open(sys.argv[3]).convert('RGB')
    w, h = ui.size
    A = np.asarray(h1).astype(int)
    lab, _ = nd.label(A.min(2) > 232)
    m = nd.binary_fill_holes(lab == lab[880, 430])
    q = [(344.5, 678.7), (523.2, 691.2), (508.2, 1090), (331.2, 1080.5)]
    lay = ui.transform(h1.size, Image.PERSPECTIVE, coef(q, [(0, 0), (w, 0), (w, h), (0, h)]), Image.BICUBIC)
    mk = Image.fromarray((nd.binary_dilation(m, iterations=1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.9))
    h1.paste(lay, (0, 0), mk)
h1.save(dst / 'a19' / 'H1.jpg', quality=94)

# ---- 18: potongan Pak Yudi (lembar tokoh lama) bergaya stiker, untuk adegan "orang yang nggak datang"
lama = src / 'yudi2.jpg'
if lama.exists():
    im = Image.open(lama).convert('RGB').crop((700, 60, 1400, 1010))
    B = np.asarray(im).astype(int)
    bg = (B.max(2) - B.min(2) < 24) & (B.min(2) > 118)
    lab, _ = nd.label(nd.binary_opening(bg, iterations=1))
    tepi = set(np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1]]))) - {0}
    orang = nd.binary_opening(nd.binary_fill_holes(~np.isin(lab, list(tepi))), iterations=3)
    lab, n = nd.label(orang)
    orang = lab == 1 + int(np.argmax(nd.sum(orang, lab, range(1, n + 1))))
    luar = nd.binary_dilation(orang, iterations=12)
    out = Image.new('RGBA', im.size, (255, 255, 255, 0))
    halus = lambda m: Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    out.paste((255, 255, 255, 255), (0, 0), halus(luar))
    out.paste(im, (0, 0), halus(nd.binary_erosion(orang, iterations=2)))
    out.save(dst / 'a18' / 'K_yudi.png')
