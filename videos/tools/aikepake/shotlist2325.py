"""Shot list final untuk aikepake-23, 24 dan 25: menyusun ulang naskah + caption, lalu menambah shot list sesuai video jadi.
Pakai: python3 shotlist2325.py FOLDER_KERJA
FOLDER_KERJA berisi o23|o24|o25/info.json (dari render.js), words23|24|25.json, dan film23|24|25.mp4."""
import json
import pathlib
import re
import subprocess
import sys

from isi2325 import E23, E24, E25
from naskah2325 import caption, naskah

W = pathlib.Path(sys.argv[1])
REPO = pathlib.Path(__file__).resolve().parents[2]
PROYEK = pathlib.Path('/mnt/project-files')
MUSE, A = 'Muse Image 2.0', 'Animasi'
CETAK = ', tulisannya dicetak lewat kode'
CONTOH = 'contoh jawaban, bisa beda di HP kamu'
GRATIS = 'Gemini gratis bisa, ada batas pakai'

META = {
 '23': [
  ('Kartu ulasan memenuhi layar sejak frame pertama, satu bintang menyala, fotonya kotak nasi berisi dua tulang', 'K1, ' + MUSE + ' + animasi', 'Pembeli · Ayamnya dikit banget. · AI YANG KEPAKE, 2 detik pertama', 'Membaca sambil nggak percaya'),
  ('Rani dan Bu Tini melotot ke HP. Foto kotaknya jatuh ke atas, tulangnya dilingkari', 'H1 dan K1, ' + MUSE, 'TINGGAL TULANG!', 'Meledak, tapi lucu'),
  ('Bu Erna mengelap mulut sambil memotret kotak kosongnya', 'H2, ' + MUSE, 'NASI: HABIS · AYAM: HABIS · FOTO: TULANG', 'Menghitung satu-satu, datar'),
  ('Bu Tini mengetik pakai dua jempol, kalimatnya muncul di kolom balasan', 'H3, ' + MUSE, 'Situ makan ayam apa makan kotaknya sekalian?!', 'Menirukan Bu Tini, cepat dan pedas'),
  ('Rani merebut HP-nya ke udara', 'H4, ' + MUSE, 'JANGAN DIKIRIM!', 'Lega, napasnya habis'),
  ('Kolom balasan di tengah, belasan mata menyala di sekelilingnya', A, 'YANG BACA SEMUA ORANG · Bantuan Google: balasan pemilik usaha tampil untuk umum', 'Turun, lebih serius'),
  ('Kolom Gemini digambar ulang, kalimat pendek diketik', A, 'MINTA TOLONG GEMINI · Balasin ulasan ini. · ' + GRATIS, 'Ringan, berharap'),
  ('Contoh jawaban Gemini digulir ke bawah, "minta maaf" dan "gratis" distabilo', A, 'MAAF · MAAF · GRATIS?! · ' + CONTOH, 'Mulai bingung, makin lama makin nggak terima'),
  ('Rani menatap kamera, dua telapak tangan terbuka', 'H5, ' + MUSE, 'YANG SALAH SIAPA?! · AYAMNYA HABIS, KOK', 'Protes, lucu'),
  ('Kalimat perintah diketik mengikuti suara', A, 'PERINTAHNYA DITAMBAH · 1. MAKS 3 KALIMAT · 2. SOPAN · ' + GRATIS, 'Pelan, supaya bisa disalin'),
  ('Ketikan berlanjut, dua larangannya distabilo kuning', A, '3. JANGAN MINTA MAAF · 4. JANGAN JANJI GRATISAN', 'Tegas'),
  ('Rani menunjukkan kotak nasi yang baru dikemas, faktanya diketik di atas', 'H6, ' + MUSE, '+ FAKTANYA · 1 kotak isinya 1 potong ayam, sesuai foto menu.', 'Jelas, sedikit bangga'),
  ('Kartu ulasan kembali, balasan penjual muncul di bawahnya', A, 'BALASANNYA JADI GINI · Makasih ulasannya, Kak.', 'Kalem'),
  ('Dua foto disandingkan: kotak waktu dikirim dan waktu difoto', 'H6 dan K1, ' + MUSE, '1 KOTAK = 1 POTONG AYAM · PAS DIKIRIM · PAS DIFOTO', 'Kalem, hampir datar'),
  ('Balasan utuh terbaca di kartu', A, '3 KALIMAT, BERES · contoh balasan', 'Kalem, ramah'),
  ('Bu Erna membaca balasannya, tangan menutup mulut', 'H7, ' + MUSE, 'KALEM, TAPI KENA', 'Geli, ditahan'),
  ('Dua kartu muncul bergantian', A, 'SIAPA YANG SALAH? · Pembelinya ngawur: JAWAB PAKAI FAKTA · Kita yang salah: NGAKU, MINTA MAAF · pendapat kami', 'Jujur, opini akun ini'),
  ('Perintahnya jadi satu kartu, ikon simpan jatuh ke pojok', 'H6', 'ketik di Gemini: (perintah lengkap, tinggal ganti faktamu dan ulasannya) · @aikepake', 'Mengajak'),
  ('Rani menyerahkan dua kotak, Bu Erna pura-pura nggak ada apa-apa', 'H8, ' + MUSE, 'BU ERNA PESAN LAGI · 2 KOTAK!', 'Kaget senang'),
  ('Rani dan Bu Tini membeku menatap HP di meja, lalu potong ke kartu ulasan. Bingkai akhirnya sama dengan detik 0', 'H9, ' + MUSE + ', layar HP dicetak lewat kode', 'Kartu ulasan di layar HP', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 '24': [
  ('Kertas kardus bertulisan tangan memenuhi layar, telunjuk Nadia mengetuknya', 'H1, ' + MUSE + CETAK, 'BAYAR QRIS NAMBAH?! · QRIS + Rp1.000 · AI YANG KEPAKE, 2 detik pertama', 'Protes, tapi masih sopan'),
  ('Nadia menunjuk es tehnya, harganya berubah', 'H2, ' + MUSE, 'ES TEH · Rp5.000, lalu Rp6.000', 'Nggak percaya'),
  ('Kamera mendekat ke Bu Tini yang kipas-kipas', 'H2, ' + MUSE, 'Kan dipotong bank, Nad!', 'Menirukan Bu Tini, santai banget'),
  ('Nadia duduk di bangku merah, menyedot es teh sambil mengetik', 'H3, ' + MUSE, 'NGGAK USAH DEBAT · TANYA DULU', 'Kalem, punya rencana'),
  ('Kolom Gemini digambar ulang, kalimat diketik mengikuti suara', A, 'KETIK DI GEMINI · Pedagang boleh nambahin biaya QRIS ke pembeli nggak? · ' + GRATIS, 'Pelan, supaya bisa disalin'),
  ('Contoh jawaban Gemini, lalu cap merah jatuh di atasnya', A, 'NGGAK BOLEH · TUNGGU DULU · ' + CONTOH, 'Senang, lalu ditahan'),
  ('Kalender 1 Oktober 2026. Aturan lama dicoret, yang baru menyala', A, 'ATURANNYA BARU BERUBAH · AI bisa aja pakai yang lama · Bank Indonesia: berlaku 1 Oktober 2026', 'Serius sedikit, seperti mengingatkan teman'),
  ('Ketikan berlanjut di kotak yang sama', A, 'TAMBAHIN INI · + BERLAKU SEJAK KAPAN · Pakai aturan terbaru, sebut berlaku sejak kapan,', 'Pelan, tegas'),
  ('Ketikan selesai, "link resmi" distabilo, tombol kirim ditekan', A, '+ LINK RESMI BI · dan kasih link resmi Bank Indonesia.', 'Tegas'),
  ('Nadia dan Bu Tini membaca satu HP bareng', 'H4, ' + MUSE, 'BUKA LINKNYA · BACA BENERAN · cek alamatnya: bi.go.id', 'Menekankan "beneran"'),
  ('Tabel digambar ulang dari halaman Bank Indonesia, baris pertama menyala', A, 'KETEMU! · SAMPAI Rp100.000: 0% · *kategori reguler. Bank Indonesia, MDR QRIS, berlaku 1 Oktober 2026', 'Lega, seperti nemu jawaban'),
  ('Baris kedua menyala', A, 'USAHA MIKRO: Rp500.000 · 0%', 'Naik sedikit'),
  ('Struk contoh: es teh Rp5.000, potongan Rp0', A, 'POTONGANNYA Rp0 · struk contoh', 'Pelan, membiarkan angkanya masuk'),
  ('Bu Tini membeku, kipasnya berhenti di udara', 'H5, ' + MUSE, 'SERIBUNYA BUAT SIAPA?', 'Jeda sesudah "bengong", lalu menirukan Bu Tini'),
  ('Bu Tini mengintip kertas di warung sebelah sambil menyalin', 'H6, ' + MUSE + CETAK, 'IKUT-IKUTAN WARUNG SEBELAH', 'Geli, sayang'),
  ('Kertas yang sudah sobek dari dekat, lalu kamera mundur ke bakwan dan koinnya', 'H7, ' + MUSE + CETAK, 'DISOBEK! · BALIK Rp1.000 · + 2 BAKWAN', 'Cepat, ceria'),
  ('Nadia menunjukkan HP-nya sambil senyum', 'H8, ' + MUSE, 'TUNJUKIN HALAMANNYA · JANGAN MARAH', 'Hangat, opini akun ini'),
  ('Kamera mendekat ke Bu Tini', 'H8, ' + MUSE, 'BISA JADI DIA BELUM TAHU', 'Hangat'),
  ('Kartu kontak digambar lewat kode', A, 'MASIH NGOTOT? LAPOR · Bank Indonesia 131 · bicara@bi.go.id · Senin sampai Jumat, 08.00 sampai 16.00', 'Tegas, tetap santai'),
  ('Larangan, dua batas, dan sumbernya jadi satu kartu, ikon simpan jatuh', 'H8', 'Biaya QRIS nggak boleh dibebankan ke pembeli · (dua batas 0%) · Sumber: bi.go.id. Lapor: telepon 131 · @aikepake', 'Mengajak'),
  ('Kepala Nadia menoleh ke kertas di meja warung sebelah, lalu potong ke gambar pembuka. Bingkai akhirnya sama dengan detik 0', 'H9 dan H1, ' + MUSE + CETAK, 'BESOKNYA... · QRIS + Rp1.000', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 '25': [
  ('Notifikasi pembayaran memenuhi layar sejak frame pertama. Di "Kok saldoku" mengecil, di belakangnya Bayu menyodorkan HP ke muka Nadia', 'H1, ' + MUSE + ' + animasi', 'FotoKartun Pro · Rp129.000 berhasil dibayar · AI YANG KEPAKE, 2 detik pertama', 'Panik, menuduh'),
  ('Saldo Bayu turun sesuai angka yang diucapkan', A, '-Rp129.000 · Saldo Bayu · contoh', 'Setiap angka ditekan, sakit'),
  ('Bayu menggeser layar mencari aplikasinya', 'H2, ' + MUSE, 'APLIKASINYA MANA?!', 'Bingung'),
  ('Nadia selfie dengan muka dibuat imut, lalu fotonya berubah jadi kartun', 'H3, ' + MUSE + ', efek kartun lewat kode', 'MINGGU LALU · FOTO JADI KARTUN', 'Pelan, merasa bersalah'),
  ('Ikon aplikasi karangan jatuh ke tempat sampah', A, 'GRATIS 3 HARI · DIHAPUS', 'Santai, merasa beres'),
  ('Bayu makan mi sambil menempelkan jempol tanpa melihat, kamera mendekat ke HP-nya', 'H4, ' + MUSE, 'JEMPOL SIAPA INI?!', 'Nadia balik menyerang, jahil'),
  ('Dua saklar: "Aplikasi" mati, "Langganan" masih menyala', A, 'MASALAHNYA DI SINI · HAPUS ≠ BERHENTI · SUDAH DIHAPUS · JALAN TERUS', 'Jelas, pelan'),
  ('Kalimat dari halaman bantuan Google Play, distabilo', A, 'KATA GOOGLE PLAY: · "Jika Anda meng-uninstal aplikasi, langganan Anda tidak akan dibatalkan." · support.google.com/googleplay', 'Datar, membiarkan kalimatnya bicara'),
  ('Layar Play Store digambar ulang, jari menekan satu per satu', A, 'LEWAT PLAY STORE · 1. FOTO PROFIL · 2. PEMBAYARAN & LANGGANAN', 'Pelan, mengikuti jari'),
  ('Dua layar berikutnya, tombol batalkan ditekan', A, '3. LANGGANAN · 4. BATALKAN', 'Pelan'),
  ('Nadia menunjuk tiga jari, daftar langganan contoh turun dari atas', 'H5, ' + MUSE, 'FotoKartun Pro · Aplikasi diet · Belajar bahasa Korea · ADA TIGA?!', 'Kaget'),
  ('Nadia melipat tangan menang, Bayu sembunyi di balik HP', 'H6, ' + MUSE, 'DIET · BAHASA KOREA · PUNYA BAYU', 'Geli, puas'),
  ('Halaman "Coba gratis" contoh, layar berkedip seperti difoto', A, 'JANGAN PENCET DULU · SCREENSHOT DULU · halaman contoh', 'Mengajak, praktis'),
  ('Kolom Gemini, gambarnya terlampir, kalimat diketik', A, 'KIRIM KE GEMINI · KAPAN? BERAPA? · Kapan aku mulai ditagih, berapa, · ' + GRATIS, 'Pelan, supaya bisa disalin'),
  ('Ketikan selesai, tombol kirim ditekan', A, 'CARA BERHENTINYA? · tiap berapa lama, dan gimana cara berhentinya?', 'Pelan'),
  ('Tulisan kecil di halaman tadi membesar dan menghitam, lalu contoh jawaban Gemini muncul', A, 'TULISAN KECILNYA · TIAP MINGGU! · Mulai ditagih setelah 3 hari, Rp129.000 tiap minggu, sampai kamu batalkan. · contoh jawaban, halaman contoh', 'Kaget di "tiap minggu"'),
  ('Nadia dan Bayu mencocokkan dua HP', 'H7, ' + MUSE, 'COCOKIN LAGI · AI BISA SALAH BACA', 'Jujur, santai'),
  ('Empat langkah dan empat pertanyaan jadi satu kartu, ikon simpan jatuh', 'H7', 'CEK LANGGANANMU · SEBELUM COBA GRATIS · (langkah dan pertanyaan lengkap) · @aikepake', 'Mengajak'),
  ('Nadia mengulurkan tangan mau pinjam, Bayu memeluk HP-nya, lalu potong ke notifikasi. Bingkai akhirnya sama dengan detik 0', 'H8 dan H1, ' + MUSE, 'PINJAM HP BENTAR, YA?', 'Menggantung. Menyambung ke kalimat pertama'),
 ]}

UJI = ' **Jawaban Gemini di layar masih contoh buatan saya, belum hasil dari HP-mu,** dan labelnya menulis begitu.'
CATATAN = {
 '23': 'Ceritanya sama dengan storyboard yang kamu setujui. Satu kalimat berubah waktu rekaman: dari "Jadi sih, tapi minta maafnya panjang banget, terus nawarin ganti gratis" ke "Jadi sih. Tapi AI-nya bisa kebablasan minta maaf, malah nawarin ganti gratis", supaya tetap jujur sebelum diuji.' + UJI,
 '24': 'Ceritanya sama dengan storyboard yang kamu setujui.' + UJI,
 '25': 'Ceritanya sama dengan storyboard yang kamu setujui.' + UJI}
CEK = {
 '23': '"direbut" di 0:14, "Gemini" di 0:20, "AI-nya" di 0:24, "Bu Erna" di 1:09.',
 '24': '"QRIS" (dibaca "kris") di 0:00, 0:13, dan 0:20, "Gemini" di 0:11, "AI" di 0:22, "satu tiga satu" di 1:07.',
 '25': '"HP-ku" di 0:01, "AI" di 0:14 dan 1:02, "Google Play" di 0:27, "Play Store" di 0:32, "screenshot" di 0:47.'}
BIAYA = ('**Biaya nyata untuk tiga video:** **15,75 kredit Higgsfield** (batas 18; 63 gambar, termasuk 6 gambar perbaikan) dan **3.777 kredit ElevenLabs** (batas 4.200; satu rekaman utuh per video: 1.265, 1.306, dan 1.206).')
JUDUL = {'23': 'BINTANG SATU?! TINGGAL TULANG!', '24': 'QRIS KOK NAMBAH SERIBU?!', '25': 'SALDOKU KOK KEPOTONG?!'}
SAMPUL_A = {'23': 'Rani dan Bu Tini melotot ke HP, foto kotak tinggal tulang di pojok (H1 dan K1).', '24': 'Nadia menunjuk, Bu Tini kipas-kipas santai, kertas "QRIS + Rp1.000" di depan (H2).', '25': 'Bayu menyodorkan HP ke muka Nadia, notifikasi Rp129.000 besar di bawah (H1).'}
SAMPUL_B = {'23': 'kartu ulasan bintang satu berselotip di dinding dapur, tulangnya dilingkari spidol merah dengan tulisan "ayamnya mana?".', '24': 'kertas kardus "QRIS + Rp1.000" yang sobek dua, ditempel struk "potongan: Rp0".', '25': 'struk panjang: "Aplikasi: sudah dihapus", "Tagihan: jalan terus" dilingkari merah.'}


def jam(x):
    return f'{int(x // 60)}:{x % 60:04.1f}'.replace('.', ',')


def ganti(s, pola, baru):
    s, n = re.subn(pola, lambda m: baru, s, count=1)
    assert n == 1, pola
    return s


def durasi(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))


def tulis(rel, isi):
    assert '—' not in isi and '[perlu dicek]' not in isi, rel
    (REPO / rel[0]).write_text(isi)
    (PROYEK / rel[1]).write_text(isi)


def main():
    for d in (E23, E24, E25):
        ep, slug, meta = d['no'], d['file'], META[d['no']]
        info = json.load(open(W / f'o{ep}/info.json'))['scenes']
        words = json.load(open(W / f'words{ep}.json'))['words']
        dur = durasi(W / f'film{ep}.mp4')
        assert len(info) == len(meta), (ep, len(info), len(meta))
        d['sampul'], d['sampulA'], d['sampulB'] = JUDUL[ep], SAMPUL_A[ep], SAMPUL_B[ep]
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
        s = ganti(s, r'\nStatus: .*', '\nStatus: **video, subtitle, dan sampul selesai 2 Jan 2027.** Naskah, biaya, dan baju baru kamu setujui 2 Jan 12.10 WIB. Uji Gemini di HP belum dilakukan. Belum ada yang diunggah atau dijadwalkan.')
        s = ganti(s, r'kata\*\*, perkiraan \d+ detik\.', f'kata**, hasil rekamannya {dt} detik.')
        s = ganti(s, r'Detiknya perkiraan dari jumlah kata, nanti dikunci mengikuti rekaman suara\.', 'Ini storyboard yang kamu setujui, detiknya masih perkiraan. Versi yang sama persis dengan video ada di bagian **Shot list final** paling bawah.')
        s = ganti(s, r'\| Yang dibayar \| Perkiraan \|', '| Yang dibayar | Perkiraan awal (angka nyatanya di Shot list final) |')
        s = s.rstrip() + f"""

## Shot list final

Sesuai video jadi ({dt} detik). {CATATAN[ep]}

| # | Waktu | VO | Arahan suara | Visual | Sumber gambar | Teks layar |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}

**Cek pengucapan:** semua kata sudah dicocokkan dengan pengenal ucapan. Tetap dengarkan sekali sebelum tayang. Titik yang paling rawan: {CEK[ep]}

{BIAYA}

**Berkas:** `video/{slug}.mp4` dan `.srt`, sampul `sampul/flyer-carousel/aikepake-{ep}-A.png` dan `-B.png`, gambar adegan di `higgsfield/aikepake-{ep}/`, lembar tokoh di `tokoh/`.
"""
        c = caption(d)
        c = ganti(c, r'\*\*Sampul:\*\* .*', f'**Sampul:** `sampul/flyer-carousel/aikepake-{ep}-A.png` (disarankan) atau `aikepake-{ep}-B.png`.\n\n**Video dan subtitle:** `video/{slug}.mp4` dan `video/{slug}.srt`.')
        tulis((f'{slug}.md', f'naskah/{slug}.md'), s)
        tulis((f'captions/{slug}.md', f'caption/{slug}.md'), c)
        print(slug, len(s), pakai, 'kata', dt, 'detik')


main()
