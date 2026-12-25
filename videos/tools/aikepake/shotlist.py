import json, re, pathlib

N = pathlib.Path('/mnt/project-files/naskah')
MUSE = 'Muse Image 2.0'
S1 = [
 ('Nadia berhenti menatap spanduk ayam buatan AI, cap SKIP! jatuh di spanduk', 'H1, ' + MUSE, 'SPANDUKNYA AI? · SKIP!', 'Penasaran, lalu tegas di "skip"'),
 ('Kartu komentar digambar ulang, angka suka berjalan sampai 3,9 rb', 'Animasi', 'komentar asli, nama disamarkan · 3,9 rb suka', 'Kagum, tekan "empat ribu"'),
 ('Bu Tini memasang spanduk di atas bangku', 'H3, ' + MUSE, 'NIATNYA SEDERHANA: KELIHATAN ENAK', 'Hangat'),
 ('Bu Tini di dapur gelap, meja berantakan', 'H4, ' + MUSE, 'FOTONYA GELAP · MEJA BERANTAKAN', 'Pelan, simpati'),
 ('Chat minta gambar ke AI, gambar ayam muncul sebagai jawaban', 'G1, ' + MUSE, 'chat ilustrasi, gambar AI', 'Ringan'),
 ('Gambar AI penuh, lalu layar dibelah dengan foto makanan asli', 'G1 dan foto stok Pixabay 6223457', 'GAMBARNYA BAGUS KOK · DI SPANDUK · YANG DATANG', 'Naik, tekan "beda"'),
 ('Menu aplikasi digambar ulang, tiga foto AI dicoret', 'Animasi, potongan G1', 'INDIA · ZOMATO · FOTO MENU AI: DILARANG', 'Seperti membawa kabar'),
 ('Balon keluhan masuk satu per satu', 'Animasi', 'BANYAK YANG KOMPLAIN · keluhan ilustrasi', 'Datar'),
 ('Sampul riset digambar ulang', 'Animasi', 'RISET LARANGAN FOTO MENU AI · Dai, Li & Telang', 'Jelas'),
 ('Angka naik ke 10,4% dan dua batang Swiggy dan Zomato', 'Animasi', 'PESANAN SETELAH DILARANG +10,4% · dibanding Swiggy', 'Heran, jeda sebelum "dibanding"'),
 ('Pertanyaan besar di layar gelap, cap NGGAK, lalu diganti', 'H4 diburamkan', 'BERHENTI PAKAI AI? · NGGAK · GANTI TUGASNYA', 'Tanya, lalu tegas'),
 ('Lampu menyala di atas, panci abu-abu di bawah', 'Potongan H4', 'TUKANG LAMPU ✓ · TUKANG MASAK ✗', 'Mantap'),
 ('Bu Tini memotret makanan di dekat jendela', 'H10, ' + MUSE, '1. FOTO YANG ASLI DEKAT JENDELA', 'Seperti menemani'),
 ('Layar chat Gemini digambar ulang, perintah diketik sesuai suara', 'Animasi', '2. BUKA GEMINI · 2. TULIS INI', 'Pelan, bisa diikuti'),
 ('Geser sebelum dan sesudah, tiga centang masuk', 'Foto stok yang digelapkan dan hasil edit Nano Banana 3 (G2D)', '3. COCOKKAN SAMA ASLINYA · JUMLAH · UKURAN · ISI', 'Tiap kata berhenti sebentar'),
 ('Foto hasil yang salah, potongan tambahan dilingkari', 'G3, ' + MUSE, 'AYAMNYA NAMBAH? · JANGAN DIPAKAI! · contoh salah, sengaja dibuat', 'Kaget, lalu tegas'),
 ('Contoh unggahan dengan keterangan', 'G2D', '4. KASIH KETERANGAN · Foto asli, latar dirapikan AI', 'Jelas'),
 ('Kartu aturan', 'Animasi', 'BUAT JUALAN ONLINE MEMANG ATURANNYA · Permendag 19/2026, Pasal 47', 'Datar, tidak menakut-nakuti'),
 ('Spanduk sudah diganti foto asli, Nadia makan di warung. Bingkai akhirnya sama dengan bingkai pembuka', 'H16, ' + MUSE, 'KIRIM KE YANG JUALAN MAKANAN · @aikepake', 'Senyum, tekan "sebelum"'),
]
S2 = [
 ('Foto kue hancur memenuhi layar, dua balon chat masuk', 'E1, Nano Banana 3', 'chat ilustrasi, gambar AI', 'Menirukan pembeli yang marah'),
 ('Kamera masuk ke bagian putih, lingkaran kuning mengunci', 'E1', 'DALAMNYA PUTIH?', 'Jadi penyelidik, pelan'),
 ('Layar dibelah: kue yang dikirim dan foto pembeli', 'E0, ' + MUSE + ', dan E1', 'YANG DIKIRIM: BROWNIES! · DI FOTO PEMBELI: PUTIH', 'Kaget, tekan "brownies"'),
 ('Mbak Rani menutup mulut melihat HP', 'H3, ' + MUSE, 'CERITA INI DARI KOLOM KOMENTAR', 'Turun, seperti cerita ke teman'),
 ('Kartu komentar digambar ulang, angka suka berjalan sampai 9,5 rb', 'Animasi', 'komentar asli, nama disamarkan · 9,5 rb suka', 'Kagum'),
 ('Foto kue diberi cap', 'E1', 'DIDUGA FOTO AI', 'Tekan "diduga"'),
 ('Pecahan mug di meja', 'E2, ' + MUSE, 'WALES, BULAN LALU · FOTO MUG PECAH · Laporan BBC, 29 November 2026', 'Seperti membawa kabar'),
 ('Garis putus-putus bentuk mug, bagian kosong diberi tanda tanya', 'E2 dan animasi', 'PECAHANNYA KURANG · SISANYA KE MANA?', 'Heran, agak geli'),
 ('Kepiting di nampan putih', 'E3, ' + MUSE, 'CHINA, NOV 2025 · KATANYA MATI', 'Naik tempo'),
 ('Angka 1 sampai 9 mendarat di tiap kaki, yang ke-9 merah', 'E3 dan animasi', 'KAKINYA 9?! · normalnya 8, belum termasuk capit', 'Berhenti sebentar, lalu "sembilan"'),
 ('Angka 8 besar di layar gelap', 'Animasi', 'DITAHAN POLISI 8 HARI · China Daily, 12 Desember 2025', 'Datar dan serius'),
 ('Nadia bertopi ulang tahun, sedih melihat kue yang memang rusak', 'H6, ' + MUSE, 'YANG JUJUR JUGA ADA', 'Lebih lembut'),
 ('Gambar yang sama, dari kue mundur ke wajah Nadia', 'H6', 'SALAH TUDUH? PELANGGAN HILANG', 'Pelan'),
 ('Mbak Rani menarik napas, satu telapak tangan terangkat', 'H7, ' + MUSE, 'JANGAN REFUND DULU · JANGAN MARAH DULU · CEK 3 HAL', 'Titik balik, tenang'),
 ('Dua foto berdampingan, dibesarkan ke bagian dalam kue', 'E0 dan E1', '1. COCOKKAN · WARNA ✗ · ISI ✗ · JUMLAH ✓', 'Tiap kata berhenti sebentar'),
 ('Layar chat Gemini digambar ulang mengikuti tangkapan layarmu, foto masuk lalu pertanyaan diketik sesuai suara', 'E1 dan animasi', '2. MASUKKAN KE GEMINI · 2. TANYA INI · tampilan digambar ulang, foto AI', 'Pelan, jeda setelah "tanya"'),
 ('Jawaban Gemini dari uji di HP-mu digambar ulang, lalu tiga tulisan artinya', 'Animasi, teks dari tangkapan layarmu', 'jawaban Gemini 25 Des 2026, digambar ulang · NGGAK KETEMU TANDANYA? · BELUM TENTU ASLI · TERUTAMA KENAL AI GOOGLE · Login dulu, jatah cek harian terbatas', 'Serius'),
 ('Mbak Rani menerima kotak kue dari kurir', 'H11, ' + MUSE, '3. MINTA BARANGNYA DIKIRIM BALIK · PALING KUAT!', 'Mantap'),
 ('Mbak Rani menyerahkan kotak baru ke Nadia', 'H12, ' + MUSE, 'MEMANG RUSAK? GANTI', 'Hangat'),
 ('Balon chat penolakan', 'Animasi', 'BOLEH CURIGA · chat ilustrasi', 'Agak jahil'),
 ('Mbak Rani memotret kue sebelum dikirim', 'H13, ' + MUSE, 'FOTO DULU, BARU KIRIM', 'Ringan'),
 ('Mbak Rani memegang HP, lalu chat pembuka naik menutup layar dan menyambung ke awal', 'H3 dan E1', 'SIMPAN DULU · @aikepake', 'Senyum, tekan "sebelum"'),
]


def t(x):
    return f'{int(x // 60)}:{x % 60:04.1f}'.replace('.', ',')


def table(ep, meta):
    info = json.load(open(f'r{ep}c/info.json'))['scenes']
    words = json.load(open(f'vo3/{ep}.words.json'))['words']
    assert len(info) == len(meta), (len(info), len(meta))
    rows = ['| # | Waktu | VO | Arahan suara | Visual | Sumber gambar | Teks layar |', '|---|---|---|---|---|---|---|']
    for i, (s, m) in enumerate(zip(info, meta), 1):
        vo = ' '.join(w['w'] for w in words if s['t0'] - .02 <= w['s'] < s['t1'] - .02)
        rows.append(f"| {i} | {t(s['t0'])}–{t(s['t1'])} | {vo} | {m[3]} | {m[0]} | {m[1]} | {m[2]} |")
    return '\n'.join(rows)


import naskah_txt

REPO = pathlib.Path('/home/user/AI/videos')
SUARA = ' Suara direkam ulang 25 Des sore supaya "AI" dibaca "ei-ai": {x}'
DATA = {
 '01': ('aikepake-01-foto-makanan-ai', S1, '72,8 detik',
        'Yang beda dari storyboard awal: 16 adegan dipecah jadi 19 shot supaya tiap shot tidak lebih dari ±7 detik. Tokohnya sekarang orang nyata buatan AI (Bu Tini dan Nadia), bukan tanah liat. Hasil edit di adegan 15 dan 17 dibuat dengan perintah yang sama persis dengan yang diajarkan, di Nano Banana 3 (model yang dipakai Gemini), dari foto stok yang sengaja digelapkan.'
        + SUARA.format(x='satu rekaman utuh, kata "AI" muncul 6 kali.')),
 '02': ('aikepake-02-kue-hancur-foto-ai-refund', S2, '77,4 detik',
        'Yang beda dari storyboard awal: tokohnya sekarang orang nyata buatan AI (Mbak Rani dan Nadia), bukan tanah liat. Jawaban Gemini di adegan 17 diambil dari uji di HP-mu (25 Des, 14.38 WIB) dan digambar ulang tanpa nama dan foto profil. Di adegan 15, WARNA dan ISI diberi silang karena dalam kuenya putih, bukan cokelat.'
        + SUARA.format(x='tiga kalimat yang memuat kata "AI" direkam terpisah dengan lambang bunyi, lalu disambung ke rekaman utama tepat di jeda antarkalimat.')),
}
for ep, (slug, meta, dur, note) in DATA.items():
    p = N / f'{slug}.md'
    s = p.read_text()
    s = naskah_txt.fix(ep, s)
    s = s.split('\n## Shot list final')[0].rstrip() + '\n'
    s = re.sub(r'\nStatus: .*', '\nStatus: **dirender ulang 25 Des sore: tokoh orang nyata, "AI" dibaca ei-ai. Video, subtitle, dan sampul A/B selesai, menunggu cek akhirmu.** Biaya disetujui 25 Des 09.55 WIB.', s, count=1)
    s += f"""
## Shot list final

Sesuai video jadi ({dur}). {note}

{table(ep, meta)}

**Cek pengucapan "AI":** saya tidak bisa mendengar, jadi tiap kata "AI" diukur bunyi vokalnya (harus bergerak dari "e" ke "i", lalu dari "a" ke "i") dan dicocokkan dengan pengenal ucapan. Hasilnya ei-ai di semua tempat. Tolong dengarkan sekali sebelum tayang.

**Biaya nyata untuk dua video, termasuk render ulang:** 19,25 kredit Higgsfield (batas 20; 14,75 untuk versi pertama dan 4,5 untuk tokoh orang nyata) dan ±4.264 kredit ElevenLabs (batas 4.500; ±1.482 untuk versi pertama dan ±2.782 untuk perbaikan pengucapan, termasuk rekaman "ei-ai" yang tidak jadi dipakai).

**Berkas:** `video/{slug}.mp4`, `video/{slug}.srt`, `sampul/flyer-carousel/aikepake-{ep}-A.png` dan `-B.png`, gambar di `higgsfield/aikepake-{ep}/`, lembar tokoh di `tokoh/`.
"""
    p.write_text(s)
    (REPO / f'{slug}.md').write_text(s)
    print(slug, len(s))
