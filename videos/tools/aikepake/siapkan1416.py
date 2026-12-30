"""Siapkan gambar video 14-16: simpan JPG pilihan, cetak isi struk di 15-H5, tulis nomor bertitik di kertas 16-H5, potong foto profil.
Pakai: python3 siapkan1416.py FOLDER_PNG FOLDER_KERJA"""
import pathlib
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

from warp import coef

src, dst = map(pathlib.Path, sys.argv[1:3])
PILIH = {'14': dict(H1='b', H2='a', H3='b', H4='a', H5='a', H6='a', H7='a', H8='a'),
         '15': dict(H1='a', H2='b', H3='b', H4='a', H5='a', H6='a', H7='b', H8='b', LOC='b'),
         '16': dict(H1='a', H2='a', H3='a', H4='a', H5='a', H6='b', H7='b', H8='a')}
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'


def buka(ep, h):
    return Image.open(src / f'{ep}-{h}{PILIH[ep][h]}.png').convert('RGB')


for ep, d in PILIH.items():
    (dst / f'a{ep}').mkdir(parents=True, exist_ok=True)
    for h in d:
        buka(ep, h).save(dst / f'a{ep}' / f'{h}.jpg', quality=93)

# ---- 15-H5: struk contoh dicetak di kertas kosong, bagian yang tertutup jari dibiarkan kosong
w, h = 460, 1800
s = Image.new('L', (w, h), 255)
dr = ImageDraw.Draw(s)
f, b = ImageFont.truetype(MONO, 40), ImageFont.truetype(MONO, 54)
y = 470
dr.text((w / 2, y), 'STRUK CONTOH', font=f, fill=70, anchor='mm')
y += 70
for a, r in (('DAGING 2', '220.000'), ('JAGUNG 4', '20.000'), ('ARANG', '25.000'), ('SAUS', '10.000'), ('MINUM 2', '25.000')):
    dr.line((30, y, w - 30, y), fill=170, width=3)
    dr.text((30, y + 62), a, font=f, fill=60, anchor='lm')
    dr.text((w - 30, y + 122), r, font=f, fill=60, anchor='rm')
    y += 170
dr.line((30, y, w - 30, y), fill=60, width=6)
dr.text((30, y + 74), 'TOTAL', font=b, fill=30, anchor='lm')
dr.text((w - 30, y + 150), '300.000', font=b, fill=30, anchor='rm')
foto = buka('15', 'H5')
q = [(860, 1462), (1016, 1478), (950, 2080), (793, 2072)]
lay = ImageChops.invert(s).transform(foto.size, Image.PERSPECTIVE, coef(q, [(0, 0), (w, 0), (w, h), (0, h)]), Image.BICUBIC)
lay = ImageChops.invert(lay.filter(ImageFilter.GaussianBlur(.6)))
ImageChops.multiply(foto, Image.merge('RGB', [lay] * 3)).save(dst / 'a15' / 'H5.jpg', quality=93)

# ---- 16-H5: tiap kertas dapat nomor bertitik (tidak ada nomor sungguhan)
foto = buka('16', 'H5')
dr = ImageDraw.Draw(foto)
f = ImageFont.truetype(MONO, 26)
K = [(570, 183), (686, 202), (607, 258), (937, 262), (969, 372), (825, 408), (1011, 474), (708, 505), (907, 503), (613, 568), (810, 571), (701, 634), (916, 645), (629, 723), (797, 729)]
for x, y in K:
    X, Y = 700 + (x - 500) * 1.2496, 650 + y * 1.25
    for i, t in enumerate(('08••', '••••')):
        dr.text((X, Y - 6 + i * 25), t, font=f, fill=(70, 52, 30), anchor='mm')
foto.save(dst / 'a16' / 'H5.jpg', quality=93)

# ---- foto profil untuk pembagian dan chat
for nama, ep, hh, cx, cy, r in (('bayu', '15', 'H4', 544, 896, 250), ('erna', '15', 'H1', 304, 1165, 215), ('rani', '16', 'H8', 704, 1040, 235), ('nadia', '14', 'H6', 672, 1120, 280),
                              ('jagung', '15', 'H4', 1080, 1610, 250), ('daging', '15', 'H3', 711, 1970, 350)):
    buka(ep, hh).crop((cx - r, cy - r, cx + r, cy + r)).resize((400, 400), Image.LANCZOS).save(dst / 'a15' / f'P_{nama}.jpg', quality=93)
