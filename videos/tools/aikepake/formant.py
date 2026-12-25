"""Jejak forman F1/F2 untuk satu potongan suara, dipakai mengecek bunyi "AI" (a-i atau ei-ai).
python3 formant.py FILE.wav MULAI SELESAI [LABEL]
"""
import sys, wave
import numpy as np
from scipy.signal import resample_poly, lfilter


def baca(f):
    w = wave.open(f)
    sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64)
    if w.getnchannels() == 2:
        x = x.reshape(-1, 2).mean(1)
    return x, sr


def lpc(x, p):
    r = np.correlate(x, x, 'full')[len(x) - 1:len(x) + p]
    a = np.zeros(p + 1)
    a[0] = 1.0
    e = r[0] + 1e-9
    for i in range(1, p + 1):
        k = -(r[i] + np.dot(a[1:i], r[i - 1:0:-1])) / e
        a[1:i + 1] = a[1:i + 1] + k * np.append(a[i - 1:0:-1], 1.0)
        e *= (1 - k * k)
    return a


def jejak(x, sr, t0, t1, langkah=0.02, lebar=0.03):
    seg = x[int(t0 * sr):int(t1 * sr)]
    seg = resample_poly(seg, 11000, sr)
    fs = 11000
    seg = lfilter([1, -0.97], [1], seg)
    n = int(lebar * fs)
    h = int(langkah * fs)
    out = []
    puncak = max(np.sqrt(np.mean(seg ** 2)), 1.0)
    for i in range(0, len(seg) - n, h):
        fr = seg[i:i + n] * np.hamming(n)
        rms = np.sqrt(np.mean(fr ** 2))
        if rms < 0.25 * puncak:
            out.append((t0 + i / fs, 0, 0, rms))
            continue
        a = lpc(fr, 12)
        rts = [z for z in np.roots(a) if z.imag > 0.01]
        fq = sorted((np.angle(z) * fs / (2 * np.pi), -fs / np.pi * np.log(abs(z))) for z in rts)
        fq = [f for f, bw in fq if 200 < f < 3500 and bw < 500]
        f1 = fq[0] if fq else 0
        f2 = fq[1] if len(fq) > 1 else 0
        out.append((t0 + i / fs, f1, f2, rms))
    return out


if __name__ == '__main__':
    x, sr = baca(sys.argv[1])
    t0, t1 = float(sys.argv[2]), float(sys.argv[3])
    lab = sys.argv[4] if len(sys.argv) > 4 else ''
    print(lab, f'{t0:.2f}-{t1:.2f}')
    for t, f1, f2, r in jejak(x, sr, t0, t1):
        print(f'  {t:6.2f}  F1 {f1:5.0f}  F2 {f2:5.0f}  ' + '#' * int(f1 / 40) + ' ' * max(0, 30 - int(f1 / 40)) + '|' + '=' * int(f2 / 80))
