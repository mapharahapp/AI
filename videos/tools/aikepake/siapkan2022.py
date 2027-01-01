"""Siapkan gambar video 20-22: simpan JPG pilihan ke FOLDER_KERJA/a20..a22.
Cetakan surat, foto sobek, dan layar dikerjakan cetak2022.py.
Pakai: python3 siapkan2022.py FOLDER_PNG FOLDER_KERJA"""
import pathlib
import sys

from PIL import Image

PILIH = {'20': dict(H1='b', H2='a', H3='a', H4='a', H5='a', H6='c', H7='a', H8='a'),
         '21': dict(H1='b', H2='a', H3='b', H4='a', H5='a', H6='b', H7='a', H8='b', H9='a'),
         '22': dict(H1='b', H2='a', H3='b', H4='a', H5='a', H6='a', H7='a', H8='b', H9='a')}
if __name__ == '__main__':
    src, dst = map(pathlib.Path, sys.argv[1:3])
    for ep, d in PILIH.items():
        (dst / f'a{ep}').mkdir(parents=True, exist_ok=True)
        for h, v in d.items():
            Image.open(src / f'{ep}-{h}-{v}.png').convert('RGB').save(dst / f'a{ep}' / f'{h}.jpg', quality=93)
