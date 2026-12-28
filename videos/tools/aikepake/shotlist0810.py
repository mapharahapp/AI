"""Shot list final untuk aikepake-08, 09 dan 10: menyusun ulang naskah + caption, lalu menambah shot list sesuai video jadi.
Pakai: python3 shotlist0810.py FOLDER_KERJA
FOLDER_KERJA berisi r08|r09|r10/info.json (render.js --info), vo/words08|09|10.json, dan f08|f09|f10.mp4."""
import json
import pathlib
import re
import subprocess
import sys

from naskah0810 import E08, E09, E10, caption, naskah

W = pathlib.Path(sys.argv[1])
REPO = pathlib.Path(__file__).resolve().parents[2]
PROYEK = pathlib.Path('/mnt/project-files')
MUSE, A = 'Muse Image 2.0', 'Animasi'

META = {
 '08': [
  ('Bayu menyodorkan kertas rekap ke kamera, Nadia di belakangnya memegang pipi. Tulisan di kertas ditempel lewat kode', 'H1, ' + MUSE, 'LEMBUR BAYU: −20 JAM (dilingkari merah) · AI YANG KEPAKE, 3 detik pertama', 'Tidak terima, setengah ketawa'),
  ('Bayu menghitung kardus di gudang', 'H2, ' + MUSE, 'STOK OPNAME AKHIR TAHUN', 'Santai, mulai bercerita'),
  ('Gudang dari jauh, jam digital berputar', 'H2 versi lebar, ' + MUSE, '21.00 → 01.00 · = 4 JAM', 'Capek, seperti ikut begadang'),
  ('Nadia menopang dagu di depan laptop, daftar 40 baris turun di sampingnya', 'H3, ' + MUSE, '40 ORANG · SORE INI!', 'Agak terburu-buru'),
  ('Lembar Excel digambar ulang, rumus biasa diketik di D2', A, '=(C2-B2)*24 · contoh data', 'Biasa saja, seolah tidak ada yang salah'),
  ('Garis waktu satu hari: 01.00 di kiri, 21.00 di kanan. Lalu garis sebenarnya, dua hari yang bersambung', A, 'EXCEL CUMA LIHAT JAMNYA · SEBENARNYA: hari kerja, besoknya, 4 jam', 'Seperti membuka rahasia'),
  ('Hitungan muncul satu per satu, sel lembur Bayu jadi merah', A, '1 − 21 = −20', 'Jeda di titik-titik, lalu datar'),
  ('File rekap bergerak ke lingkaran AI, Nadia menahan pergelangan tangannya sendiri', 'H4, ' + MUSE, 'EITS!', 'Kaget di "eits"'),
  ('Lembar nama dan gaji diburamkan, cap merah jatuh', A, 'INI DATA ORANG LAIN · JANGAN DIKIRIM', 'Turun, serius'),
  ('Nadia bercerita ke laptop seperti ke teman dekat', 'H5, ' + MUSE, 'DATANYA (dicoret) · CERITANYA', 'Ringan, seperti baru sadar'),
  ('Kolom chat digambar ulang, kalimat pertama diketik', A, 'KETIK INI: Buatkan rumus Excel buat hitung lembur. · Gemini bisa gratis, ada batas pakai', 'Pelan, supaya bisa disalin'),
  ('Kalimat kedua diketik, kolom B dan C di lembar Excel menyala bergantian', A, 'Mulai di kolom B, selesai di kolom C.', 'Pelan'),
  ('Kalimat ketiga diketik dan distabilo kuning', A, 'Ada yang pulang lewat tengah malam. Hasilnya angka jam.', 'Tekan di "lewat tengah malam"'),
  ('Kalimat berstabilo memenuhi layar', A, 'INI KUNCINYA! · Ada yang pulang lewat tengah malam.', 'Tegas'),
  ('Kamera mendekat ke wajah Nadia', 'H5', 'AI CUMA SEPINTAR CERITA YANG KAMU KASIH', 'Opini akun ini, yakin dan hangat'),
  ('Rumus dari jawaban Gemini di HP-mu digambar ulang, masuk ke D2, hasilnya 4', A, '=MOD(C2-B2, 1)*24 · 4 JAM · Muncul error? Ganti koma jadi titik koma. · jawaban Gemini 28 Des 2026, digambar ulang', 'Semangat, lalu menunggu hasilnya'),
  ('Sel ditarik ke bawah, kolom Lembur terisi semua', A, 'PAS? BARU TARIK · ISTIRAHAT BELUM DIPOTONG · untuk lembur di bawah 24 jam', 'Puas, lalu mengingatkan'),
  ('Bayu mengangkat empat jari, Nadia tertawa lega, ikon simpan jatuh', 'H6, ' + MUSE, 'SIMPAN BUAT REKAP AKHIR BULAN · @aikepake', 'Hangat, mengajak'),
  ('Kembali ke gambar pembuka. Di kertas, 4 JAM berubah lagi jadi −20 JAM, bingkai akhirnya sama dengan detik 0', 'H1', 'LEMBUR BAYU: 4 JAM, lalu −20 JAM', 'Pelan. Menyambung ke kalimat pertama'),
 ],
 '09': [
  ('Pembeli bertopi dan bermasker menyodorkan HP, sepuluh kotak nasi sudah di tangannya, Bu Tini menyipitkan mata. Tulisan ditempel di spanduk lewat kode', 'H1, ' + MUSE, '"UDAH TRANSFER, BU!" MASA NGGAK PERCAYA?! · AI YANG KEPAKE, 3 detik pertama', 'Suara pembeli yang mendesak'),
  ('Kamera mendekat ke dua kantong nasi kotak', 'H1', '10 NASI KOTAK · Rp250.000 · ANTREAN PANJANG! · harga contoh', 'Cepat, suasana warung ramai'),
  ('HP pembeli dari dekat, bukti transfer contoh digambar di layarnya, tiga bagian menyala bergantian', 'H2, ' + MUSE, 'Transfer berhasil · Rp250.000 · 11.42 · CONTOH', 'Meyakinkan, seperti ikut percaya'),
  ('Dua HP digambar bersebelahan: hitam milik pembeli, toska milik penjual', A, 'HP DIA: Berhasil · HP-MU: BELUM MASUK · contoh', 'Senyap sebentar sebelum "uangnya"'),
  ('Tumpukan ayam beku di samping laci kas kosong', 'H3, ' + MUSE, 'BOGOR, DES 2026 · ±68 KG AYAM BEKU · Radar Bogor, 17 Des 2026, menurut polisi', 'Seperti membawa kabar'),
  ('Dua kartu berita digambar ulang, muncul bergantian', A, 'BOGOR: Bukti transfernya editan · SURABAYA, MEI 2026: Diedit pakai AI · Memorandum: pengakuan tersangka, kata polisi', 'Makin pelan di "pakai AI"'),
  ('Chat berisi foto bukti dan pertanyaan, dicoret silang, cap merah jatuh', A, '"Ini asli nggak?" · JANGAN · chat ilustrasi', 'Tanya santai, jawab tegas'),
  ('Balon jawaban AI contoh retak', A, 'URUSAN UANG? · Kemungkinan besar asli. · CUMA TEBAKAN · KAMU BUTUH UANGNYA · contoh jawaban, bukan hasil uji', 'Opini akun ini, yakin'),
  ('Bukti transfer lepas dari HP dan miring seperti selembar foto', A, '"SEJATINYA HANYALAH GAMBAR" · Bank Indonesia, Cerita BI, 11 November 2026', 'Jelas, seperti mengutip'),
  ('Bu Tini melihat HP toskanya sendiri, tangannya menahan kantong nasi', 'H4, ' + MUSE, 'LIHAT HP-MU, BUKAN HP DIA', 'Paling bersemangat'),
  ('Menu notifikasi contoh: tombol menyala, lonceng berdering, lalu dicoret', A, '1. NOTIFIKASI UANG MASUK · NGGAK ADA BUNYI? · contoh, nama menunya beda tiap aplikasi', 'Langkah demi langkah'),
  ('Riwayat transaksi contoh, kaca pembesar mencari 250.000 pukul 11.42', A, '2. CEK RIWAYAT · Cari: 250.000, 11.42 · NGGAK ADA', 'Teliti, tidak buru-buru'),
  ('Tangan Bu Tini menahan dua kantong nasi di meja', 'H4', 'BELUM MASUK = BELUM JALAN', 'Tegas dan pendek'),
  ('Bu Tini tersenyum ramah, telapak kanannya terbuka, kalimatnya muncul sebagai balon', 'H5, ' + MUSE, '"Maaf Kak, di HP saya belum masuk. Tunggu sebentar, ya."', 'Menirukan Bu Tini, sopan'),
  ('Bu Tini menyerahkan pesanan, HP toska berdiri di dudukan', 'H6, ' + MUSE, 'Uang masuk Rp250.000 · NGGAK RUGI NUNGGU · notifikasi contoh', 'Ringan'),
  ('Kamera mendekat ke Bu Tini yang tetap tenang, jam pasir berbalik', 'H5', 'MAKIN GALAK? TETAP NUNGGU', 'Jahil sedikit'),
  ('Kamera mundur pelan, ikon simpan jatuh', 'H6', 'SIMPAN BUAT YANG JAGA TOKO · @aikepake', 'Hangat, mengajak'),
  ('Kembali ke gambar pembuka, tulisan di spanduk berganti, centang hijaunya hilang. Bingkai akhirnya sama dengan detik 0', 'H1', 'BUKTI BISA DIBIKIN. UANG MASUK NGGAK BISA. · "UDAH TRANSFER, BU!"', 'Pelan. Menyambung ke awal'),
 ],
 '10': [
  ('Nadia mendekap HP dan mundur dari laptopnya, empat kotak PIN terbuka satu per satu', 'H1, ' + MUSE, 'PIN-KU KETAHUAN?! · 5 2 8 0 · PIN contoh · AI YANG KEPAKE, 3 detik pertama', 'Kaget'),
  ('Nadia mengetik di HP, yang tampak cuma punggung HP dan jempolnya. Garis kuning mengikuti gerak jempol', 'H2, ' + MUSE, 'YANG KELIHATAN CUMA JEMPOLNYA', 'Pelan, seperti membuka rahasia'),
  ('Lembar kalender 16 Desember 2026, kartu video di belakangnya', A, 'LAGI RAME · DES 2026, 16 · ilustrasi', 'Santai, membawa kabar'),
  ('Lima kartu video digambar ulang, semuanya cuma punggung HP', A, '5 VIDEO, PIN 4 ANGKA', 'Menghitung'),
  ('Empat dari lima kartu menyala merah', A, '4 DARI 5 KETEBAK? · GPT-6.3 Astra. Tes perusahaan Intelligence, 16 Desember 2026', 'Tekan di "katanya"'),
  ('Kata besar "Serem?" lalu "Bentar...", kemudian daftar 10 tebakan, satu dilingkari', A, 'SEREM? · BENTAR... · 1 VIDEO = 10 TEBAKAN · contoh daftar tebakan', 'Mengerem, seperti menahan bahu teman'),
  ('Angka 5 besar, lalu map CARA TES digembok', A, 'CUMA 5 VIDEO · CARA TES · NGGAK DIBUKA · dicek 28 Des 2026', 'Datar, menyebut fakta'),
  ('Angka tebakan berjatuhan, semuanya dicoret', A, 'THE VERGE NYOBA ULANG · NGAWUR · The Verge, lewat The Next Web, 20 Des 2026 · angka contoh', 'Jeda di titik-titik, lalu geli'),
  ('Nadia menulis di balik buku yang berdiri, yang kelihatan cuma ujung pulpennya', 'H3, ' + MUSE, 'YANG BERHASIL: TULISAN TANGAN', 'Kejutan'),
  ('Kamera mendekat, tulisan kuning muncul di atas kepala Nadia', 'H3', 'DARI GERAK PULPENNYA! · beli telur · tulisan contoh', 'Takjub'),
  ('Nadia mengerudungi kepala dan HP-nya dengan kardigan', 'H4, ' + MUSE, 'TAKUT SECUKUPNYA, NUTUPNYA SEKALIAN', 'Opini akun ini, sambil senyum'),
  ('Kembali ke Nadia yang mengetik, gembok hijau di HP, tangannya dilingkari merah', 'H2', 'LAYAR ✓ · TANGAN ?', 'Mengajak mengingat'),
  ('Telapak kiri Nadia jadi atap di atas HP', 'H5, ' + MUSE, 'TANGANNYA JUGA', 'Mantap'),
  ('Jempol menempel di layar gelap, cahaya hijau menyala', 'H6, ' + MUSE, '1. LOGIN: SIDIK JARI ATAU WAJAH', 'Langkah demi langkah'),
  ('Kamera mendekat ke telapak tangan yang jadi atap', 'H5', '2. NGETIK PIN: TUTUPIN TANGANNYA', 'Jelas'),
  ('Jari menggeser penutup kamera laptop', 'H7, ' + MUSE, '3. VIDEO CALL: TUTUP KAMERANYA', 'Ringan'),
  ('Kamera mundur pelan, ikon simpan jatuh', 'H7', 'SIMPAN DULU SEBELUM BUKA M-BANKING · @aikepake', 'Hangat, mengajak'),
  ('Kembali ke gambar pembuka, kotak PIN tertutup lagi satu per satu, bingkai akhirnya sama dengan detik 0', 'H1', 'BELUM TENTU LIHAT LAYARMU · PIN-KU KETAHUAN?!', 'Pelan. Menyambung ke awal'),
 ]}

CATATAN = {
 '08': 'Jumlah adegannya sama dengan storyboard yang kamu setujui. Bedanya dua: rumus di shot 16 disalin dari jawaban Gemini di HP-mu, dan shot 3 memakai gambar gudang versi lebar supaya tidak mengulang shot 2.',
 '09': 'Jumlah adegannya sama dengan storyboard yang kamu setujui. Teks "Antrean panjang!" ditambahkan di shot 2, dan spanduk di shot terakhir berganti tulisan sebelum kembali ke kalimat pembuka.',
 '10': 'Jumlah adegannya sama dengan storyboard yang kamu setujui. Jejak jempol dibuat kuning, karena garis merah tidak kelihatan di atas kardigan merah.'}
EDIT = {
 '08': '',
 '09': """
**Gambar yang diedit sekali lagi:** H1. Hasil pertama memberi gelang merah di dua tangan pembeli, jadi yang di tangan kantong dihapus.
```
Edit @Image1: remove the red string bracelet from the wrist of the hand that holds the plastic bags, so that wrist is bare. The red bracelet on the other wrist, the one of the hand that holds the phone, stays. Keep everything else exactly the same.
```
""",
 '10': """
**Gambar yang diedit sekali lagi:** H2 dan H7. Di H2 jempolnya tertutup HP, padahal VO bilang "jempolnya yang kelihatan". Di H7 lubang kameranya masih terbuka, padahal VO bilang ditutup.
```
H2: Edit @Image1: change only the phone and the hand that holds it. The phone is now turned sideways about 45 degrees toward the window, so we see its plain dark grey back and its thin left edge, and we never see the screen. Her right thumb reaches around that edge to type on the hidden screen, and the tip of the thumb with its nail is clearly visible sticking out above the edge of the phone. Her other four fingers rest behind the phone. One natural hand with five fingers. No text, no logo, no camera lens details added. Keep everything else exactly the same: her face, hairstyle, brick-red cardigan, white T-shirt, wooden table, teal backpack with the yellow badge, plant, brass lamp, window blinds, light and framing.

H7: Edit @Image1: the small black camera cover under the fingertip is now closed. Its surface is one solid, plain matte black without any hole, ring or lens, so the webcam is completely covered. Keep everything else exactly the same.
```
"""}
CEK = {
 '08': '"AI" di sekitar 0:25, 0:30, dan 0:46, "Gemini" di 0:34, "file" di 0:25.',
 '09': '"AI" di sekitar 0:26 dan 0:28, "HP" di 0:08 dan 0:34.',
 '10': '"AI" di sekitar 0:12, 0:19, dan 0:32, "ChatGPT" di 0:14, "The Verge" di 0:25.'}
BIAYA = ('**Biaya nyata untuk tiga video:** **13 kredit Higgsfield** (52 gambar Muse 2K, batas 14) dan **1.635 kredit ElevenLabs** '
         '(560 untuk 08, 558 untuk 09, 517 untuk 10, batas 2.400). Satu rekaman utuh per video, tidak ada yang direkam ulang.')
UJI = {
 '08': '''### Hasil uji di HP-mu (28 Des 2026, 12.17 WIB, aplikasi Gemini)
Perintahnya sama persis dengan yang tampil di layar. Gemini menjawab `=MOD(C2-B2, 1)*24`, menyuruh mengganti koma jadi titik koma kalau perlu, dan memberi cara lain dengan IF. Kedua rumusnya saya coba di 45 baris contoh, termasuk lembur 21.00 sampai 01.00, dan semuanya benar. Rumus itu yang dipakai di shot 16. Di tangkapan layarmu tertulis "Gemini Helium". Saya tidak tahu itu paket gratis atau berbayar, jadi di layar hanya ditulis tanggal ujinya.

Sebelum diunggah, cek: (1) dengarkan suaranya sekali; (2) **label AI Instagram menyala**.''',
 '09': '''### Sebelum diunggah
Tidak ada uji AI di video ini. Urutan "notifikasi, lalu riwayat transaksi" diambil dari panduan Bank Indonesia. Tampilannya contoh, dan di layar tertulis "nama menunya beda tiap aplikasi". Kalau kamu punya aplikasi merchant atau m-banking, buka sekali menunya untuk memastikan. **Jangan kirim tangkapan layarnya**, isinya data pribadi.

Cek juga: (1) dengarkan suaranya sekali; (2) **label AI Instagram menyala**.''',
 '10': '''### Sebelum diunggah
**[perlu dicek di HP-mu]** Buka m-banking-mu sekali dan pastikan dua hal: ada pilihan masuk pakai sidik jari atau wajah, dan transfer masih meminta PIN. Kalimat di VO memakai "biasanya" karena tiap bank bisa beda. **Jangan kirim tangkapan layarnya.**

Cek juga: (1) dengarkan suaranya sekali; (2) **label AI Instagram menyala**.'''}
SAMPUL_A = {'08': 'Bayu menyodorkan rekap −20 JAM, Nadia panik di belakangnya (H1).', '09': 'pembeli menyodorkan HP dengan centang hijau ke Bu Tini, judulnya di spanduk (H1).', '10': 'Nadia mendekap HP di depan laptop, PIN contoh di atasnya (H1).'}
SAMPUL_B = {'08': 'rekap lembur contoh ditempel lakban di kardus gudang, −20 dilingkari, tulisan tangan "kok minus?!".', '09': 'bukti transfer contoh dipajang di bingkai emas seperti lukisan, cap merah CUMA GAMBAR.', '10': 'papan PIN dengan urutan sentuhan 5-2-8-0 dan cap BELUM TERBUKTI.'}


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
    for d in (E08, E09, E10):
        ep, slug, meta = d['no'], d['file'], META[d['no']]
        info = json.load(open(W / f'r{ep}/info.json'))['scenes']
        words = json.load(open(W / f'vo/words{ep}.json'))['words']
        dur = durasi(W / f'f{ep}.mp4')
        assert len(info) == len(meta), (ep, len(info), len(meta))
        d['uji'], d['sampulA'], d['sampulB'] = UJI[ep], SAMPUL_A[ep], SAMPUL_B[ep]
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
        s = ganti(s, r'\nStatus: .*', '\nStatus: **video dan subtitle selesai 28 Des 2026, sampul A kamu pilih 28 Des 14.00 WIB.** Naskah dan biaya kamu setujui 28 Des 12.17 WIB. Belum ada yang diunggah atau dijadwalkan.')
        s = ganti(s, r'kata\*\*, perkiraan \d+ detik\.', f'kata**, hasil rekamannya {dt} detik.')
        s = ganti(s, r'Detiknya perkiraan dari jumlah kata, nanti dikunci mengikuti rekaman suara\.', 'Ini storyboard yang kamu setujui, detiknya masih perkiraan. Versi yang sama persis dengan video ada di bagian **Shot list final** paling bawah.')
        s = ganti(s, r'\| Yang dibayar \| Perkiraan \|', '| Yang dibayar | Perkiraan awal (angka nyatanya di Shot list final) |')
        s = s.rstrip() + f"""

## Shot list final

Sesuai video jadi ({dt} detik). {CATATAN[ep]}

| # | Waktu | VO | Arahan suara | Visual | Sumber gambar | Teks layar |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}
{EDIT[ep]}
**Cek pengucapan:** pengenal ucapan membaca semua kata sesuai naskah, dan ukuran bunyi "AI" cocok dengan "ei-ai" di semua tempat. Saya tidak bisa mendengar langsung, jadi tolong dengarkan sekali, terutama {CEK[ep]}

{BIAYA}

**Berkas:** `video/{slug}.mp4` dan `.srt`, `sampul/flyer-carousel/aikepake-{ep}-A.png` dan `-B.png`, gambar adegan di `higgsfield/aikepake-{ep}/`, lembar tokoh di `tokoh/`.
"""
        c = caption(d)
        c = ganti(c, r'\*\*Sampul:\*\* .*', f'**Sampul:** **A, pilihanmu 28 Des 2026:** `sampul/flyer-carousel/aikepake-{ep}-A.png`. Cadangan: `aikepake-{ep}-B.png`.\n\n**Video dan subtitle:** `video/{slug}.mp4` dan `video/{slug}.srt`.')
        tulis((f'{slug}.md', f'naskah/{slug}.md'), s)
        tulis((f'captions/{slug}.md', f'caption/{slug}.md'), c)
        print(slug, len(s), pakai, 'kata', dt, 'detik')


main()
