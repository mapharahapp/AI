"""Shot list final untuk aikepake-11, 12 dan 13: menyusun ulang naskah + caption, lalu menambah shot list sesuai video jadi.
Pakai: python3 shotlist1113.py FOLDER_KERJA
FOLDER_KERJA berisi 11|12|13/ dengan seg/info.json (dari render.js), words.json, dan film.mp4."""
import json
import pathlib
import re
import subprocess
import sys

from naskah1113 import E11, E12, E13, caption, naskah

W = pathlib.Path(sys.argv[1])
REPO = pathlib.Path(__file__).resolve().parents[2]
PROYEK = pathlib.Path('/mnt/project-files')
MUSE, A = 'Muse Image 2.0', 'Animasi'

META = {
 '11': [
  ('Bayu menyodorkan satu kotak bekal lagi, Pak Yudi memegang kepala di balik tumpukannya', 'H1, ' + MUSE, 'KAN BAPAK YANG BILANG! · TEMPAT MAKAN · AI YANG KEPAKE, 3 detik pertama', 'Membela diri, polos, agak tersinggung'),
  ('Pak Yudi melambaikan tangan asal-asalan, Bayu mencatat. Balon pikiran berisi meja restoran', 'H2, ' + MUSE, 'MAKSUDNYA: RESTORAN', 'Santai, mulai bercerita'),
  ('Bayu datang dengan menara kotak bekal, angkanya naik sampai 20', 'H3, ' + MUSE, 'YANG DATANG: 20 KOTAK BEKAL', 'Jeda di titik-titik, lalu datar'),
  ('Bayu mengangkat bahu, tulisan pertama dicoret', 'H4, ' + MUSE, 'BAYU SALAH? (dicoret) · PERINTAHNYA KURANG', 'Membela Bayu'),
  ('Dua baris foto: bos ke bawahan, kamu ke AI', 'H4 dan H5 dipotong bundar', 'KAMU JUGA GITU', 'Menyindir sambil senyum'),
  ('Kolom chat digambar ulang, kalimat diketik mengikuti suara', A, 'KAMU KETIK GINI: Carikan tempat makan buat 20 orang.', 'Biasa saja'),
  ('Tiga kotak kosong bertanda tanya muncul di bawah chat', A, 'KOTA? · TANGGAL? · BUDGET? · NGGAK DISEBUT', 'Menghitung satu per satu'),
  ('Pak Yudi memarahi laptop dengan telunjuk', 'H5, ' + MUSE, 'DIA NEBAK · KITA NGOMEL', 'Capek, geli sendiri'),
  ('Bayu duduk tegak seperti hari pertama kerja, tangan terangkat', 'H6, ' + MUSE, 'AI BUKAN DUKUN · DIA KARYAWAN BARU', 'Opini akun ini, yakin'),
  ('Kamera mendekat ke wajah Bayu', 'H6', 'PINTAR ✓ · KENAL KAMU ✗', 'Hangat'),
  ('Chat tadi kembali, kursor berkedip di ujung kalimat', A, 'TAMBAHIN 1 KALIMAT', 'Mengajak'),
  ('Kalimat kedua diketik lalu distabilo kuning', A, 'Kalau ada yang belum jelas, tanya dulu, jangan nebak. · Gemini gratis bisa, ada batas pakai', 'Pelan, supaya bisa disalin'),
  ('Kartu jawaban Gemini digambar ulang, lima pertanyaannya muncul satu per satu. Bayu kecil di pojok, tangannya terangkat', A + ' + H6', 'SEKARANG DIA YANG NANYA · Lokasi? Jenis makanan? Budget? Hari dan tanggal? Fasilitas? · jawaban Gemini 29 Des 2026, dipendekkan', 'Seperti karyawan baru yang rajin'),
  ('Kota, tanggal, dan budget terisi hijau, tiga kartu restoran contoh turun', A, 'KAMU JAWAB · MINTA 3 PILIHAN · contoh', 'Puas'),
  ('Pak Yudi menelepon dengan serius', 'H7, ' + MUSE, 'TELEPON DULU', 'Mengingatkan teman'),
  ('Satu kartu restoran jadi abu-abu dan dapat cap, centangnya tetap menyala', A, 'AI BISA SALAH DAN TETAP YAKIN · TUTUP · contoh, bukan tempat asli', 'Datar, agak geli'),
  ('Kalimat stabilo memenuhi layar, ikon simpan jatuh', A, 'SIMPAN KALIMAT INI · @aikepake', 'Hangat, mengajak'),
  ('Pak Yudi melambaikan tangan lagi', 'H2', 'SEKALIAN YA...', 'Santai, tidak sadar salahnya'),
  ('Bayu datang memeluk botol minum, Pak Yudi menutup muka. Tulisan terakhirnya sama dengan detik 0', 'H8, ' + MUSE, 'TEMPAT MINUM?! · KAN BAPAK YANG BILANG!', 'Menyambung ke kalimat pertama'),
 ],
 '12': [
  ('Tangan Bu Erna seperti mau membelah tumpukan nasi kotak, Rani memeluknya. Label harga dicoret', 'H1, ' + MUSE, 'SETENGAH HARGA?! · Rp15.000 (dicoret) · Rp7.500 · AI YANG KEPAKE, 3 detik pertama', 'Tidak terima, sedikit berlebihan supaya lucu'),
  ('Rani menata ayam ke kotak', 'H2, ' + MUSE, 'RANI JUALAN NASI KOTAK', 'Hangat'),
  ('Kamera mendekat ke barisan kotak', 'H2', 'HARGA Rp15.000 · MODAL Rp11.000 · harga contoh', 'Menerangkan pelan'),
  ('Chat pembeli digambar ulang tanpa nama dan nomor', A, 'NAWAR Rp7.500 · Bisa pesan 30 kotak? · Rp7.500 aja, ya · Buat malam tahun baru', 'Menirukan, agak geli'),
  ('Ikon kotak jatuh satu per satu sampai 30', A, '30 KOTAK! · REZEKI NOMPLOK?', 'Ikut senang'),
  ('Hitungan ditulis tangan di kertas, hasilnya dilingkari merah', A, 'TIAP KOTAK: 7.500 − 11.000 = −3.500', 'Turun, mulai curiga'),
  ('Rani menarik kantong celemeknya yang kosong, cap merah jatuh', 'H3, ' + MUSE, '3.500 × 30 = −Rp105.000', 'Jeda di titik-titik, lalu datar'),
  ('Kamera mendekat ke dua kantong kosong', 'H3', 'MAKIN LARIS, MAKIN TEKOR', 'Pahit tapi lucu'),
  ('Rani menunduk ragu di depan HP', 'H4, ' + MUSE, 'NGGAK ENAK NOLAKNYA', 'Jujur, pelan'),
  ('Kolom chat: "Maaf Bu," diketik lalu terhapus', A, 'NGETIK... · HAPUS LAGI', 'Cepat, menyindir diri sendiri'),
  ('Layar Gemini digambar ulang masuk dari kanan, kalimat pertama diketik', A, 'BIAR GEMINI YANG NULIS · Pembeli minta 30 nasi kotak, Rp7.500 per kotak. · Gemini gratis bisa, ada batas pakai', 'Semangat, lalu pelan supaya bisa disalin'),
  ('Kalimat kedua diketik', A, 'KASIH ANGKANYA · Harga normalku Rp15.000, modalku Rp11.000.', 'Pelan'),
  ('Kalimat ketiga diketik, bagian "dua pilihan" menyala hijau', A, 'TOLAK HARGANYA · KASIH 2 PILIHAN · Tulis balasan yang ramah: tolak harganya, tawarkan dua pilihan yang tetap untung.', 'Pelan, tekan di "dua pilihan"'),
  ('Rani menaruh telunjuk di bibir, HP ditutup di dada', 'H5, ' + MUSE, 'JANGAN SEBUT MODALKU · WAJIB!', 'Seperti membuka rahasia, tapi suara penuh'),
  ('Penggeser harga meluncur dari Rp15.000 ke dekat Rp11.000', A, 'MODAL KEBACA? DITAWAR LAGI', 'Tegas'),
  ('Dua nasi kotak berdampingan, kamera ke kotak kiri', 'H6, ' + MUSE, 'INI JAWABANNYA · 1. ISI LENGKAP Rp13.500 · jawaban Gemini, dipendekkan', 'Ramah, seperti membalas pembeli'),
  ('Kamera bergeser ke kotak kanan', 'H6', '2. PAKET HEMAT Rp10.000 · nasi, lauk utama, sambal atau lalapan · Opsi mana yang paling cocok?', 'Ramah dan mantap'),
  ('Rani membandingkan HP dengan kalkulator', 'H7, ' + MUSE, 'EITS! · 10.000 − 11.000 = −1.000?!', 'Kaget di "eits"'),
  ('Dua hitungan: isi lengkap dapat centang, paket hemat belum', A, 'HITUNG DULU · 13.500 − 11.000 = +2.500 · 10.000 − MODAL BARU?', 'Mengingatkan teman'),
  ('Bu Erna berjalan pergi, Rani melambaikan tangan', 'H8, ' + MUSE, 'TETAP PERGI? · YA SUDAH', 'Lega, ringan'),
  ('Kamera mendekat ke senyum Rani', 'H8', 'RAMAH GRATIS · NASINYA NGGAK', 'Opini akun ini, yakin dan hangat'),
  ('Contoh balasan memenuhi layar, ikon simpan jatuh. Harga paket hemat sengaja dikosongkan', A, 'SIMPAN BALASANNYA · Isi harganya setelah modalnya kamu hitung · @aikepake', 'Mengajak'),
  ('Kembali ke Bu Erna. Bingkai akhirnya sama dengan detik 0', 'H1', 'ADA YANG DATANG... · SETENGAH HARGA?!', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 '13': [
  ('Bu Tini memegang HP bermuka Rani, Rani yang asli kaget di belakang sofa', 'H1 + H2 di layar HP, ' + MUSE, 'MASA NGGAK KENAL AKU, BU?! · AI YANG KEPAKE, 3 detik pertama', 'Mendesak, agak merengek'),
  ('Muka Rani memenuhi layar video call, gambarnya sesekali tersendat', 'H2, ' + MUSE, 'MUKA ✓ · SUARA ✓', 'Pelan, seperti ikut yakin'),
  ('Video call berlanjut, kamera mendekat', 'H2', 'DOMPET HILANG · 5 JUTA · SEKARANG!', 'Terburu-buru'),
  ('Kamera di HP, lalu di Rani yang asli, lalu mundur. HP-nya dilingkari merah', 'H1', 'INI RANI · ITU SIAPA?', 'Jeda di titik-titik, lalu turun'),
  ('Orang bertopi dari belakang memegang topeng polos di depan HP', 'H3, ' + MUSE, 'DEEPFAKE', 'Menerangkan, serius'),
  ('Kamera mendekat ke topeng, muka Rani muncul di atasnya', 'H3 + H2 lewat kode', 'GANTI MUKA · GANTI SUARA · SAAT ITU JUGA', 'Menerangkan, serius'),
  ('Ikon video call dicoret, cap merah jatuh', A, 'KATA GOOGLE: video call sebentar BUKAN BUKTI · Google, 10 Desember 2026', 'Tegas'),
  ('Peta pulau Kalimantan, titik Mempawah menyala, kartu panggilan dari "Bibi" masuk', A + ', data peta Natural Earth', 'MEMPAWAH, KALBAR · Kasus 16 Mei 2026', 'Bercerita, hormat ke korbannya'),
  ('Muka dan suara dicentang, lalu cap merah jatuh', A, 'MUKA ✓ · SUARA ✓ · Rp3 JUTA TERKIRIM · Menurut korban, yang sudah lapor polisi', 'Berat'),
  ('Dua kartu kontak tanpa angka: nomor baru merah, nomor asli hijau', A, 'KETAHUAN DARI... NOMORNYA!', 'Seperti membuka rahasia'),
  ('Bu Tini menatap kamera, tangannya di atas HP', 'H4, ' + MUSE, 'UJI MUKANYA (dicoret) · UJI NOMORNYA', 'Tegas, ini kalimat kuncinya'),
  ('Kamera mendekat ke HP yang tertelungkup, daftar kontak contoh muncul', 'H4', '1. TUTUP · 2. CARI NOMOR LAMA', 'Pelan, satu per satu'),
  ('Bu Tini menelusuri buku telepon kecil', 'H5, ' + MUSE, '3. TELEPON BALIK KE NOMOR LAMA · NGGAK DIANGKAT? TANYA KELUARGA LAIN · UANGNYA NUNGGU', 'Menenangkan, tegas di akhir'),
  ('Bu Tini mencubit pipi Rani, memastikan ini yang asli', 'H6, ' + MUSE, 'NGGAK ENAK?', 'Hangat, paham perasaannya'),
  ('Kamera mendekat ke tawa mereka berdua', 'H6', 'ANAK YANG ASLI NGGAK BAKAL MARAH', 'Opini akun ini, yakin'),
  ('Layar video call kembali, merah dan retak', 'H2', 'YANG MAKSA, CURIGAI!', 'Tegas'),
  ('Rani dan Bu Tini menonton satu HP, ikon simpan jatuh', 'H7, ' + MUSE, 'SIMPAN VIDEO INI · TONTON BARENG IBUMU · @aikepake', 'Hangat, mengajak'),
  ('Panggilan masuk di HP mereka, lalu potong ke gambar pembuka. Bingkai akhirnya sama dengan detik 0', 'H7 dan H1', 'Rani? panggilan video masuk... · MASA NGGAK KENAL AKU, BU?!', 'Menggantung. Menyambung ke kalimat pertama'),
 ]}

CATATAN = {
 '11': 'Adegannya sama dengan storyboard yang kamu setujui. Shot 18 dipecah dua supaya Bayu dengan botol minum punya shot sendiri.',
 '12': 'Jumlah adegannya sama dengan storyboard yang kamu setujui. Di shot 22 harga paket hemat sengaja dikosongkan, supaya penonton menghitung modalnya dulu.',
 '13': 'Adegannya sama dengan storyboard yang kamu setujui, dengan tiga beda kecil: penjelasan deepfake dipecah jadi dua shot, petanya memakai satu pulau Kalimantan, dan gembok di shot 13 diganti cap UANGNYA NUNGGU.'}
CEK = {
 '11': '"AI" di sekitar 0:20, 0:32, dan 0:54, "Gemini" di 0:23, "budgetnya" di 0:28.',
 '12': '"nomplok" di 0:16, "Gemini" di 0:30, "eits" di 0:57.',
 '13': '"deepfake" di 0:16, "AI" di 0:18, "Mempawah" di 0:27.'}
BIAYA = ('**Biaya nyata untuk tiga video:** **14 kredit Higgsfield** (56 gambar Muse 2K, batas 15) dan **sekitar 1.635 kredit ElevenLabs** '
         '(batas 2.400). Satu rekaman utuh per video, tidak ada yang direkam ulang.')
JUDUL_SAMPUL = {'11': 'MINTA TEMPAT MAKAN, DATANGNYA BEGINI?!', '12': 'PESAN 30 KOTAK, SETENGAH HARGA?!', '13': 'VIDEO CALL ANAKMU, ITU PENIPU?!'}
JUDUL_B = {'11': 'AI SALAH NEBAK? PERINTAHNYA KURANG', '12': 'PESAN 30 KOTAK, MALAH RUGI?!', '13': 'VIDEO CALL ANAKMU, ITU PENIPU?!'}
SAMPUL_A = {'11': 'Bayu menyodorkan kotak bekal, Pak Yudi memegang kepala di balik tumpukannya (H1).', '12': 'Bu Erna "membelah" tumpukan nasi kotak yang dipeluk Rani (H1).', '13': 'Bu Tini memegang HP bermuka Rani, Rani yang asli di belakangnya (H1).'}
SAMPUL_B = {'11': 'catatan tempel kuning, "tempat makan" dilingkari, di bawahnya gambar restoran atau wadah.', '12': 'label harga contoh Rp15.000 dicoret jadi Rp7.500 x 30 kotak, cap NOMBOK 105.000.', '13': 'layar panggilan video masuk dari "Anakku" dengan cap PALSU!'}


def jam(x):
    return f'{int(x // 60)}:{x % 60:04.1f}'.replace('.', ',')


def ganti(s, pola, baru):
    s, n = re.subn(pola, lambda m: baru, s, count=1)
    assert n == 1, pola
    return s


def durasi(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))


def tulis(rel, isi):
    assert '—' not in isi, rel
    (REPO / rel[0]).write_text(isi)
    (PROYEK / rel[1]).write_text(isi)


def main():
    for d in (E11, E12, E13):
        ep, slug, meta = d['no'], d['file'], META[d['no']]
        info = json.load(open(W / ep / 'seg/info.json'))['scenes']
        words = json.load(open(W / ep / 'words.json'))['words']
        dur = durasi(W / ep / 'film.mp4')
        assert len(info) == len(meta), (ep, len(info), len(meta))
        d['sampul'], d['sampulA'], d['sampulB'] = JUDUL_SAMPUL[ep], SAMPUL_A[ep], SAMPUL_B[ep]
        rows, pakai = [], 0
        for i, (s, m) in enumerate(zip(info, meta), 1):
            akhir = i == len(meta)
            ws = [w['w'] for w in words if s['t0'] - .02 <= w['s'] < (1e9 if akhir else s['t1']) - .02]
            pakai += len(ws)
            rows.append(f"| {i} | {jam(s['t0'])}–{jam(dur if akhir else s['t1'])} | {' '.join(ws)} | {m[3]} | {m[0]} | {m[1]} | {m[2]} |")
        assert pakai == len(words), (ep, pakai, len(words))
        dt = f'{dur:.1f}'.replace('.', ',')
        s = naskah(d)
        s = ganti(s, r'Durasi: \*\*sekitar \d+ detik\*\*', f'Durasi: **{dt} detik**')
        s = ganti(s, r'\nStatus: .*', '\nStatus: **video, subtitle, dan sampul A/B selesai 29 Des 2026, menunggu kamu dengarkan dan pilih sampulnya.** Naskah dan biaya kamu setujui 29 Des 09.33 WIB. Belum ada yang diunggah atau dijadwalkan.')
        s = ganti(s, r'kata\*\*, perkiraan \d+ detik\.', f'kata**, hasil rekamannya {dt} detik.')
        s = ganti(s, r'Detiknya perkiraan dari jumlah kata, nanti dikunci mengikuti rekaman suara\.', 'Ini storyboard yang kamu setujui, detiknya masih perkiraan. Versi yang sama persis dengan video ada di bagian **Shot list final** paling bawah.')
        s = ganti(s, r'\| Yang dibayar \| Perkiraan \|', '| Yang dibayar | Perkiraan awal (angka nyatanya di Shot list final) |')
        s = ganti(s, r'\*\* di gaya A dan B\.', f'** di gaya A, **"{JUDUL_B[ep]}"** di gaya B. Kalimatnya dipendekkan dari rencana awal supaya terbaca di grid.')
        s = s.rstrip() + f"""

## Shot list final

Sesuai video jadi ({dt} detik). {CATATAN[ep]}

| # | Waktu | VO | Arahan suara | Visual | Sumber gambar | Teks layar |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}

**Cek pengucapan:** dua pengenal ucapan membaca kata-katanya sesuai naskah, dan ukuran bunyi "AI" cocok dengan "ei-ai". Tetap dengarkan sekali sebelum tayang. Titik yang paling rawan: {CEK[ep]}

{BIAYA}

**Berkas:** `video/{slug}.mp4` dan `.srt`, `sampul/flyer-carousel/aikepake-{ep}-A.png` dan `-B.png`, gambar adegan di `higgsfield/aikepake-{ep}/`, lembar tokoh di `tokoh/`.
"""
        c = caption(d)
        c = ganti(c, r'\*\*Sampul:\*\* .*', f'**Sampul:** dua gaya, saran saya **A**: `sampul/flyer-carousel/aikepake-{ep}-A.png`. Pilihan lain: `aikepake-{ep}-B.png`.\n\n**Video dan subtitle:** `video/{slug}.mp4` dan `video/{slug}.srt`.')
        tulis((f'{slug}.md', f'naskah/{slug}.md'), s)
        tulis((f'captions/{slug}.md', f'caption/{slug}.md'), c)
        print(slug, len(s), pakai, 'kata', dt, 'detik')


main()
