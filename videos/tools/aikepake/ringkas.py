"""Jejak forman ringkas: satu baris per potongan, tiap 20 ms ditulis F1/F2 dalam ratusan Hz.
python3 ringkas.py FILE.wav T0 T1 [FILE T0 T1 ...]"""
import sys
from formant import baca, jejak
a = sys.argv[1:]
cache = {}
for i in range(0, len(a), 3):
    f, t0, t1 = a[i], float(a[i + 1]), float(a[i + 2])
    if f not in cache:
        cache[f] = baca(f)
    x, sr = cache[f]
    s = ' '.join('--' if f1 == 0 else f'{f1/100:.0f}/{f2/100:.0f}' for t, f1, f2, r in jejak(x, sr, t0, t1))
    print(f'{f} {t0:.2f}-{t1:.2f}: {s}')
