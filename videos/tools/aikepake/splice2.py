"""Sambung kalimat rekaman ulang ke rekaman 02 dan susun waktu kata barunya.
Keluaran: vo3/02.wav dan vo3/02.asr.json (dipakai align.py)."""
import json, wave
import numpy as np
SR = 48000

def baca(f):
    w = wave.open(f); assert w.getframerate() == SR and w.getnchannels() == 1
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64)

def aktif(x):  # rms bagian yang bersuara
    n = SR // 100; fr = x[:len(x) // n * n].reshape(-1, n); r = np.sqrt((fr ** 2).mean(1))
    return np.sqrt((fr[r > 0.1 * r.max()] ** 2).mean())

def tepi(x, t0, t1):  # batas suara sebenarnya di sekitar t0..t1
    n = SR // 200; a = int(max(0, t0 - .12) * SR); b = int(min(len(x) / SR, t1 + .25) * SR)
    r = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(a, b - n, n)])
    k = np.where(r > 60)[0]
    return a / SR + k[0] * n / SR, a / SR + (k[-1] + 1) * n / SR

def pudar(seg, ms=6):
    f = int(ms / 1000 * SR); seg = seg.copy(); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f); return seg

base = baca('vo2/02.wav'); W = json.load(open('vo2/02.words.json'))['words']
L = {}
for w in W: L.setdefault(w['line'], []).append(w)
r4 = baca('vo3/p/r4.wav'); r5 = baca('vo3/p/r5.wav')
# angkat ekor "AI?" yang melemah di r5 (6,37-6,56 dtk) supaya luncuran ke "i" terdengar
t = np.arange(len(r5)) / SR
g = np.interp(t, [6.37, 6.41, 6.49, 6.56], [0, 5, 5, 0], left=0, right=0)
r5 = r5 * 10 ** (g / 20)
E4 = "Cerita .08 .32|ini .40 .64|muncul .72 1.12|di 1.16 1.20|kolom 1.28 1.44|komentar, 1.52 2.48|disukai 2.60 2.96|sembilan 3.04 3.52|ribu 3.60 3.84|orang 3.92 4.08|lebih. 4.16 4.80|Fotonya 5.04 5.68|diduga 5.76 6.16|buatan 6.24 6.56|AI. 6.64 7.36"
E5 = "Dua, .16 .68|masukkan .88 1.28|fotonya 1.32 1.68|ke 1.72 1.76|Gemini, 1.84 2.44|lalu 2.56 2.72|tanya: 2.80 3.36|gambar 3.60 3.92|ini 4.00 4.24|dibuat 4.40 4.96|atau 5.04 5.36|diedit 5.44 5.84|pakai 5.92 6.16|AI? 6.24 6.56|Nggak 7.107 7.20|ketemu 7.28 7.52|tandanya? 7.56 8.16|Belum 8.56 8.72|tentu 8.80 9.04|asli. 9.16 9.76|Yang 10.00 10.16|dikenali 10.267 10.80|terutama 10.88 11.36|buatan 11.44 11.84|AI 11.92 12.20|Google. 12.24 12.96"
pw = lambda s: [(a.split()[0], float(a.split()[1]), float(a.split()[2])) for a in s.split('|')]
# buang 0,2 dtk hening di antara dua kalimat r5 supaya jedanya mirip rekaman asli
c0, c1 = 6.72, 6.92
assert np.abs(r5[int(c0 * SR):int(c1 * SR)]).max() < 80
r5 = np.concatenate([r5[:int(c0 * SR)], r5[int(c1 * SR):]])
P5 = [(w, s - (c1 - c0 if s > c1 else 0), e - (c1 - c0 if s > c1 else 0)) for w, s, e in pw(E5)]
jobs = [([2], r4, pw(E4)), ([8, 9], r5, P5)]
out, asr, pos = [], [], 0.0   # pos = waktu keluaran, cur = posisi di rekaman asli
cur = 0.0
for lines, pc, pwords in jobs:
    a0, a1 = L[lines[0]][0]['s'], L[lines[-1]][-1]['e']
    prev_e = L[lines[0] - 1][-1]['e']; next_s = L[lines[-1] + 1][0]['s']
    cutA, cutB = (prev_e + a0) / 2, (a1 + next_s) / 2
    for w in W:
        if cur <= w['s'] < cutA: asr.append([w['s'] - cur + pos, w['e'] - cur + pos, w['w']])
    seg = base[int(cur * SR):int(cutA * SR)]; out.append(pudar(seg)); pos += len(seg) / SR
    s0, s1 = tepi(pc, pwords[0][1], pwords[-1][2])
    pre, post = a0 - cutA, cutB - a1
    p = pc[int((s0 - pre) * SR) if s0 > pre else 0:int((s1 + post) * SR)]
    lead = min(pre, s0)
    gain = aktif(base[int(a0 * SR):int(a1 * SR)]) / aktif(pc[int(s0 * SR):int(s1 * SR)])
    print('baris', lines, 'asli %.2f-%.2f' % (a0, a1), 'potongan %.2f-%.2f' % (s0, s1), 'gain %.2f dB' % (20 * np.log10(gain)))
    gain = min(max(gain, 10 ** (-4 / 20)), 10 ** (4 / 20))
    for w, s, e in pwords: asr.append([s - s0 + lead + pos, e - s0 + lead + pos, w])
    out.append(pudar(p * gain)); pos += len(p) / SR; cur = cutB
for w in W:
    if w['s'] >= cur: asr.append([w['s'] - cur + pos, w['e'] - cur + pos, w['w']])
out.append(pudar(base[int(cur * SR):]))
x = np.concatenate(out)
w = wave.open('vo3/02.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(np.clip(x, -32768, 32767).astype(np.int16).tobytes()); w.close()
json.dump([[round(s, 3), round(e, 3), t] for s, e, t in asr], open('vo3/02.asr.json', 'w'), ensure_ascii=False)
print('durasi', len(x) / SR, 'kata', len(asr))
