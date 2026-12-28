"""Pasangkan kata naskah (ejaan layar) dengan waktu kata dari pengenal suara, lalu rapikan batasnya
memakai jeda sungguhan di rekaman. Pakai: python3 align.py vo.txt asr.json suara.wav words.json"""
import sys, re, json, difflib, wave
import numpy as np
vo, asr, wav, out = sys.argv[1:5]
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
W = []
for li, line in enumerate(l for l in open(vo, encoding='utf-8').read().split('\n') if l.strip()):
    for tok in line.split():
        W.append({'w': tok, 'line': li})
A = []
SATU = ['nol', 'satu', 'dua', 'tiga', 'empat', 'lima', 'enam', 'tujuh', 'delapan', 'sembilan', 'sepuluh', 'sebelas']
def terbilang(k):
    if k < 12: return [SATU[k]]
    if k < 20: return [SATU[k-10], 'belas']
    if k < 100: return [SATU[k//10], 'puluh'] + (terbilang(k % 10) if k % 10 else [])
    if k < 1000: return (['seratus'] if k < 200 else [SATU[k//100], 'ratus']) + (terbilang(k % 100) if k % 100 else [])
    return (['seribu'] if k < 2000 else terbilang(k//1000) + ['ribu']) + (terbilang(k % 1000) if k % 1000 else [])
ADA = {norm(x['w']) for x in W}   # angka yang memang ditulis sebagai angka di naskah dibiarkan
for s, e, t in json.load(open(asr)):
    n = norm(t)
    if not n: continue
    parts = [n] if n in ADA or not n.isdigit() or len(n) > 6 else terbilang(int(n)) + (['persen'] if '%' in t else [])
    for i, p in enumerate(parts):
        A.append((s+(e-s)*i/len(parts), s+(e-s)*(i+1)/len(parts), p))
a, b = [norm(x['w']) for x in W], [x[2] for x in A]
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if tag == 'delete':
        print('TIDAK TERDENGAR:', a[i1:i2]); continue
    if tag == 'insert':
        print('KATA LEBIH:', b[j1:j2], 'sebelum', a[i1:i1+1]); continue
    if tag == 'replace': print('beda dengar:', a[i1:i2], '<-', b[j1:j2])
    s, e = A[j1][0], A[j2-1][1]
    if i2-i1 == j2-j1:
        for k in range(i2-i1): W[i1+k]['s'], W[i1+k]['e'] = A[j1+k][0], A[j1+k][1]
    else:
        L = [max(1, len(x)) for x in a[i1:i2]]; c = 0
        for k in range(i2-i1):
            W[i1+k]['s'] = s+(e-s)*c/sum(L); c += L[k]; W[i1+k]['e'] = s+(e-s)*c/sum(L)
assert all('s' in x for x in W), [x for x in W if 's' not in x]
f = wave.open(wav); sr = f.getframerate()
x = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32)/32768
hop = sr//100
r = 20*np.log10(np.sqrt(np.add.reduceat(x[:len(x)//hop*hop]**2, np.arange(0, len(x)//hop*hop, hop))/hop)+1e-6)
quiet = r < np.percentile(r, 95)-33
gaps, i = [], 0
while i < len(quiet):
    if quiet[i]:
        j = i
        while j < len(quiet) and quiet[j]: j += 1
        if j-i >= 9: gaps.append((i/100, j/100))
        i = j
    else: i += 1
# tiap jeda hanya boleh dipakai satu batas kata: yang terdekat, diutamakan setelah tanda baca
bounds = [(k, (W[k-1]['e']+W[k]['s'])/2, W[k-1]['w'][-1] in '.,!?:;') for k in range(1, len(W))]
for g0, g1 in sorted(gaps, key=lambda g: g[0]-g[1]):
    c = []
    for k, t, punct in bounds:
        far = max(0, g0-t, t-g1)
        if far <= (.55 if punct else .2) and (punct or g1-g0 >= .12 or far == 0):
            c.append((far-(.35 if punct else 0), k))
    if c:
        k = min(c)[1]; W[k-1]['e'], W[k]['s'] = g0, g1
        bounds = [b for b in bounds if b[0] != k]
W[0]['s'] = max(0, next(i for i, q in enumerate(quiet) if not q)/100)
for k in range(1, len(W)):          # kata pendek yang tergeser: beri ruang minimal 0,1 detik
    if W[k]['s'] < W[k-1]['s']+.1: W[k]['s'] = W[k-1]['s']+.1
for k, w in enumerate(W):
    w['e'] = max(w['e'], w['s']+.1)
    if k+1 < len(W): w['e'] = min(w['e'], W[k+1]['s'])
    w['s'], w['e'] = round(w['s'], 2), round(w['e'], 2)
json.dump({'dur': round(len(x)/sr, 3), 'words': W}, open(out, 'w'), ensure_ascii=False)
print(len(W), 'kata,', len(gaps), 'jeda, durasi', round(len(x)/sr, 2))
for li in range(W[-1]['line']+1):
    L = [w for w in W if w['line'] == li]
    print(f"{li+1:2d} {L[0]['s']:6.2f}-{L[-1]['e']:6.2f} "+' '.join(w['w'] for w in L))
