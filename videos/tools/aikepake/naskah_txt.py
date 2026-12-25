import re

def blocks(path):
    out, cur = {}, None
    for ln in open(path).read().split('\n'):
        if ln.startswith('#### '):
            cur = ln.split(' ')[1]; out[cur] = []
        if cur: out[cur].append(ln)
    return {k: '\n'.join(v).rstrip() + '\n' for k, v in out.items()}

CS = blocks('p00.md')
EJA = ('Ejaan untuk mesin suara (diperbarui 25 Des sore): "AI" ditulis dengan lambang bunyi **/ˌeɪˈaɪ/** di antara garis miring, '
       'supaya dibaca "ei-ai" seperti bahasa Inggris. Ditulis "AI" atau "A.I." hasilnya "a-i", ditulis "ei-ai" hasilnya lebih sering "ei-ei". '
       '{lain} ditulis biasa dan sudah terbaca benar. Subtitle memakai ejaan biasa.')
CARA = '''**Tokoh sekarang orang nyata buatan AI, bukan tanah liat** (permintaanmu 25 Des). Lembar tokohnya sudah jadi di `tokoh/aikepake-tokoh-*.jpg` dan dipakai untuk semua video. Kalau mau membuat adegan baru, unggah lembar itu sebagai acuan dan lewati langkah CS. Nomor adegan di bagian ini mengikuti Shot list final.

**Cara pakai supaya tokohnya tetap sama:**
1. Pilih model **Muse Image 2.0**, resolusi **2K**, rasio sesuai yang tertulis di tiap prompt.
2. Buat **{dulu} dulu**. Ambil hasil terbaik, jangan lanjut sebelum gambar-gambar ini kamu suka.
3. Untuk adegan berikutnya, unggah acuan **sesuai urutan** yang tertulis. Urutan unggah menentukan mana @Image1, @Image2, dan seterusnya.
4. Blok **KEEP IDENTICAL** jangan diubah, bahkan satu kata pun. Blok itu yang menjaga wajah, baju, dan tempatnya.
5. Buat 2 hasil per prompt, pilih satu. Cek cepat penandanya: {tanda}.
6. Kalau cuma ada cacat kecil, jangan ulang dari nol. Unggah hasil itu saja lalu tulis: `Edit @Image1: [yang salah]. Keep everything else exactly the same.`
'''
CFG = {
 '01': dict(dur='72,8 detik', lain='Zomato, Carnegie Mellon, Gemini, dan skip', cs=['CS-TINI', 'CS-NADIA'], pf='p01b.md', keep='#### G1 ',
   dulu='CS-TINI, CS-NADIA, LOC-A, dan LOC-B', tanda='**Bu Tini** kacamata bulat toska dan sendok kayu di celemek, **Nadia** jaket oranye dan tas toska berpin kuning',
   sub=[('#### G3 · contoh hasil yang salah, adegan 13', '#### G3 · contoh hasil yang salah, adegan 16'),
        ('dipakai di adegan 11, 12, 14, 16', 'dipakai di adegan 15, 17, dan 19'),
        ('| Adegan 10 |', '| Adegan 13 di shot list final |')],
   note=('- **Tokoh cerita dibuat dari tanah liat miniatur**, jadi sekali lihat orang tahu itu ilustrasi.',
         '- **Tokoh cerita sekarang orang nyata buatan AI** (permintaanmu 25 Des), supaya senada dengan foto makanannya. Bu Tini dan Nadia adalah dua dari tiga tokoh tetap akun ini. Tiap adegan bertokoh diberi tulisan "gambar AI, ilustrasi" supaya tidak dikira orang sungguhan.')),
 '02': dict(dur='77,4 detik', lain='Gemini, Wales, mug, refund, dan brownies', cs=['CS-RANI', 'CS-NADIA'], pf='p02b.md', keep='#### E0 ',
   dulu='CS-RANI, CS-NADIA, LOC, dan E0', tanda='**Mbak Rani** bando kuning dan satu kancing biru besar, **Nadia** jaket oranye dan tas toska berpin kuning',
   sub=[('#### H6 · adegan 11', '#### H6 · adegan 12 dan 13'), ('#### H7 · adegan 12', '#### H7 · adegan 14'),
        ('#### H11 · adegan 19', '#### H11 · adegan 18'), ('#### H12 · adegan 20', '#### H12 · adegan 19'),
        ('#### E0 · "yang dikirim", adegan 3 dan 13', '#### E0 · "yang dikirim", adegan 3 dan 15'),
        ('#### E2 · mug pecah, adegan 6 dan 7', '#### E2 · mug pecah, adegan 7 dan 8'),
        ('#### E3 · kepiting 9 kaki, adegan 8 dan 9', '#### E3 · kepiting 9 kaki, adegan 9 dan 10'),
        ('dipakai di adegan 1, 2, 3, 13, 14', 'dipakai di adegan 1, 2, 3, 6, 15, 16, dan 22'),
        ('| Adegan 20 |', '| Adegan 21 di shot list final |'), ('| Adegan 17, 18, 20 |', '| Adegan 18, 19, 21 di shot list final |'),
        ('**H6**: Dina bertopi ulang tahun', '**H6**: Nadia bertopi ulang tahun'), ('kotak baru ke Dina,', 'kotak baru ke Nadia,')],
   note=('- Tokoh cerita dibuat dari **tanah liat miniatur**. Sekali lihat orang tahu itu ilustrasi, dan tokohnya lebih gampang dijaga supaya tetap sama.',
         '- Tokoh cerita sekarang **orang nyata buatan AI** (permintaanmu 25 Des): Mbak Rani si penjual dan Nadia si pembeli, dua dari tiga tokoh tetap akun ini. Pembeli di adegan ulang tahun sekarang Nadia, bukan Dina. Tiap adegan bertokoh diberi tulisan "gambar AI, ilustrasi" supaya tidak dikira orang sungguhan.')),
}
HP_OLD = '**Satu langkah yang butuh HP-mu:**'
HP_NEW = ('**Uji di HP sudah selesai (25 Des, 14.38 WIB).** Kamu mengunggah E1 ke aplikasi Gemini dan bertanya "Gambar ini dibuat atau diedit pakai AI?". '
          'Jawabannya: "Ya, sebagian besar atau seluruh gambar ini dibuat atau diedit menggunakan AI Google", dengan keterangan bahwa pemeriksaan menemukan tanda air digital SynthID. '
          'Adegan 16 dan 17 digambar ulang mengikuti tangkapan layarmu, tanpa nama dan foto profil.')

def fix(ep, s):
    c = CFG[ep]
    s = re.sub(r'Durasi: \*\*[^*]+\*\*', f"Durasi: **{c['dur']}**", s, count=1)
    s, n = re.subn(r'\nEjaan untuk mesin suara[^\n]*', '\n' + EJA.format(lain=c['lain']), s, count=1); assert n == 1
    a, b = c['note']; assert s.count(a) == 1, a; s = s.replace(a, b)
    h = s.index('\n## 8. Prompt gambar'); k = s.index('\n' + c['keep'], h)
    head = s[h:s.index('\n', h + 1) + 1]
    new = head + '\n' + CARA.format(dulu=c['dulu'], tanda=c['tanda']) + '\n' + '\n'.join(CS[x] for x in c['cs']) + '\n' + open(c['pf']).read().rstrip() + '\n'
    s = s[:h] + new + s[k:]
    for a, b in c['sub']:
        assert s.count(a) >= 1, a; s = s.replace(a, b)
    if ep == '02':
        i = s.index(HP_OLD); j = s.index('\n', i); s = s[:i] + HP_NEW + s[j:]
    assert 'clay' not in s.split('## 9.')[0].split('## 8.')[1].replace('raw clay', ''), 'clay left'
    assert 'Dina' not in s.split('## Shot list final')[0].replace('bukan Dina', ''), 'Dina left'
    return s
