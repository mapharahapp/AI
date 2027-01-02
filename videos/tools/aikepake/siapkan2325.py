"""Siapkan gambar video 23-25: simpan JPG pilihan ke FOLDER_KERJA/a23..a25.
Tulisan di kertas kardus dicetak cetak2325.py. Pakai: python3 siapkan2325.py FOLDER_PNG FOLDER_KERJA"""
import pathlib
import sys

from PIL import Image

PILIH = {'23': dict(K1='d', H1='b', H2='d', H3='c', H4='a', H5='b', H6='b', H7='a', H8='b', H9='b'),
         '24': dict(H1='b', H2='b', H3='b', H4='a', H5='b', H6='b', H7='b', H8='b', H9='b'),
         '25': dict(H1='b', H2='b', H3='b', H4='a', H5='a', H6='b', H7='b', H8='b')}
if __name__ == '__main__':
    src, dst = map(pathlib.Path, sys.argv[1:3])
    for ep, d in PILIH.items():
        (dst / f'a{ep}').mkdir(parents=True, exist_ok=True)
        for h, v in d.items():
            Image.open(src / f'{ep}-{h}-{v}.png').convert('RGB').save(dst / f'a{ep}' / f'{h}.jpg', quality=93)
    # potongan nasi kotak untuk perbandingan "pas dikirim" dan "pas difoto"
    Image.open(dst / 'a23/H6.jpg').crop((276, 1330, 1228, 2600)).save(dst / 'a23/H6C.jpg', quality=93)
