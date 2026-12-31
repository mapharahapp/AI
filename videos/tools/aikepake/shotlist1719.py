"""Shot list final untuk aikepake-17, 18 dan 19: menyusun ulang naskah + caption, lalu menambah shot list sesuai video jadi.
Pakai: python3 shotlist1719.py FOLDER_KERJA
FOLDER_KERJA berisi 17|18|19/ dengan seg/info.json (dari render.js), words.json, dan film.mp4."""
import json
import pathlib
import re
import subprocess
import sys

from naskah1719 import E17, E18, E19, caption, naskah

W = pathlib.Path(sys.argv[1])
REPO = pathlib.Path(__file__).resolve().parents[2]
PROYEK = pathlib.Path('/mnt/project-files')
MUSE, A = 'Muse Image 2.0', 'Animasi'

META = {
 '17': [
  ('Nadia menahan tangan Bu Tini. Kartu file melayang di atas, tombol BUKA berkedip', 'H1, ' + MUSE, 'Ucapan_Tahun_Baru_2027.apk · BUKA · BUKAN UCAPAN! · AI YANG KEPAKE, 3 detik pertama', 'Teriak panik, cepat'),
  ('Bu Tini tersenyum membaca HP di warungnya', 'H2, ' + MUSE, '1 JANUARI, PAGI', 'Hangat, mulai bercerita'),
  ('Chat Bu Erna digambar ulang: ucapan, lalu satu kartu file', A, 'MANIS, KAN? · Selamat Tahun Baru, Bu Tini! Dibuka ya. · Ucapan_Tahun_Baru_2027.apk · contoh', 'Manis, seperti membacakan'),
  ('Kamera mendekat ke wajah Bu Tini', 'H2', 'NGGAK DIBUKA, NGGAK ENAK', 'Serba salah, geli'),
  ('Kartu file diperbesar, ujung namanya dilingkari kuning', A, 'LIHAT BUNTUTNYA · .apk · artinya: aplikasi', 'Curiga, pelan di "a pe ka"'),
  ('Tiga kartu hijau: gambar, video, tulisan', A, 'UCAPAN ASLI · Gambar ✓ Video ✓ Tulisan ✓ · nggak ada yang perlu dipasang', 'Tegas, satu per satu'),
  ('Kotak pemasangan aplikasi contoh, tombolnya merah', A, 'MINTA DIPASANG? · ITU APLIKASI · BRI ngingetin lagi soal file APK, 30 Des 2026', 'Tegas'),
  ('Bu Tini tertawa sambil memamerkan toples berisi tiga koin', 'H3, ' + MUSE, '"AMBIL AJA" · SALDO: Rp12.000 · contoh', 'Menirukan Bu Tini, santai'),
  ('Nadia serius, tawa Bu Tini berhenti', 'H4, ' + MUSE, 'BUKAN CUMA SALDO IBU', 'Jeda di titik-titik, lalu pelan'),
  ('Foto profil Bu Tini berlipat ganda jadi banyak chat yang minta uang', A + ', foto profil dari lembar tokoh', 'NAMA IBU JUGA · pinjam dulu ya · transfer sini ya · ilustrasi', 'Rendah. Ini titik baliknya'),
  ('Garis peta Sulawesi, pin jatuh di Sulawesi Selatan, lalu satu kartu undangan', A, 'KASUS NYATA · Undangan.apk · Polda Sulsel, Media Indonesia, 12 Okt 2026', 'Serius, bercerita'),
  ('Chat digambar ulang: akun teman menagih uang', A, 'AKUNNYA DIBAJAK · Yang kemarin tolong ditransfer ya. · yang ngetik bukan dia · ilustrasi', 'Makin rendah'),
  ('Angka berputar lalu berhenti', A, 'Yang hilang: Rp50.000.000', 'Datar, berat'),
  ('Bu Tini mengangkat dua tangan menjauh dari HP', 'H5, ' + MUSE, 'RAGU? JANGAN DISENTUH', 'Tegas, sedikit lucu'),
  ('Bingkai kamera menutup di atas chat, lalu gambarnya mengecil masuk ke kolom Gemini', A, '1. TANGKAP LAYAR · 2. KIRIM KE GEMINI · Gemini gratis bisa, ada batas pakai', 'Semangat, membimbing'),
  ('Kalimat diketik mengikuti suara, lalu tombol kirim ditekan', A, 'KETIK INI · Ini file apa? Aman dibuka nggak? Jelasin singkat, kayak ke ibu umur 57.', 'Pelan, supaya bisa disalin'),
  ('Jawaban Gemini dari hasil ujimu, digambar ulang dan dipendekkan', A, 'JAWABANNYA · "Bu, jangan dibuka ya, file itu tidak aman." · "Langsung hapus saja pesannya, jangan diklik."', 'Lega, menirukan'),
  ('Bu Tini menelepon, Nadia ikut menguping', 'H6, ' + MUSE, 'AI BISA SALAH · 3. TELEPON BIASA, BUKAN LEWAT CHAT', 'Mengingatkan teman'),
  ('Bu Erna di kasur, rambut berantakan, menerima telepon', 'H7, ' + MUSE, 'UCAPAN APA?! · Bu Erna, baru bangun', 'Jeda, lalu menirukan orang baru bangun'),
  ('Nadia menunjukkan HP ke Bu Tini. Tiga langkah jadi satu daftar, ikon simpan jatuh', 'H8, ' + MUSE, '1 Jangan dibuka dulu · 2 Tangkap layar, tanya Gemini · 3 Telepon biasa orangnya · @aikepake', 'Hangat, mengajak'),
  ('Kamera mendekat ke jari Bu Tini, lalu potong ke gambar pembuka. Bingkai akhirnya sama dengan detik 0', 'H1', 'SEBELUM KAMU YANG TERIAK...', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 '18': [
  ('Rani menunjuk dirinya sambil memegang HP, Bu Erna mengangkat bahu', 'H1, ' + MUSE, '40 FOTO · AKU: 0 · AI YANG KEPAKE, 3 detik pertama', 'Tidak terima, sedikit merajuk'),
  ('Rani dari belakang, tiga orang bergaya di depannya', 'H2, ' + MUSE, 'YANG MOTOIN: RANI TERUS', 'Santai, bercerita'),
  ('Kamera bergeser ke Bu Erna', 'H1', '"YA KAN KAMU YANG MEGANG HP"', 'Menirukan Bu Erna, polos'),
  ('Sembilan foto galeri, di tiap foto muncul garis putus-putus berbentuk orang', 'F1, ' + MUSE + ' + ' + A, 'TIAP KELUARGA PUNYA', 'Mengajak penonton mengingat'),
  ('Rani berjinjit di bangku demi satu foto', 'H3, ' + MUSE, 'PALING RAJIN MOTOIN · PALING NGGAK ADA', 'Geli, sayang'),
  ('Rani sendirian di sebelah panggangan dingin', 'H4, ' + MUSE, 'MAU FOTO ULANG? · UDAH PULANG', 'Turun, agak sedih'),
  ('Dua foto masuk dari kiri dan kanan', 'F1 dan F2, ' + MUSE, 'BISA DITOLONG AI · 2 foto + 1 perintah', 'Naik lagi, cerah'),
  ('Foto rame-rame, lalu foto Rani sendiri', 'F1 dan F2', 'FOTO 1: RAME-RAME · FOTO 2: KAMU SENDIRI · nggak punya? foto sekarang, bajunya disamain', 'Pelan, menunjuk satu per satu'),
  ('Kolom Gemini digambar ulang, dua foto jadi lampiran', A, 'KIRIM KE GEMINI · gratis bisa, ada batas pakai, 18 tahun ke atas', 'Semangat'),
  ('Kalimat pertama diketik mengikuti suara', A, 'KETIK INI · Masukkan orang di foto 2 ke foto 1, berdiri paling kanan.', 'Pelan, supaya bisa disalin'),
  ('Dua kalimat berikutnya diketik, "Jangan ubah" distabilo, tombol kirim ditekan', A, 'KUNCI: JANGAN UBAH · Jangan ubah wajah, baju, dan posisi orang lain. Samakan cahayanya.', 'Pelan, tegas di "jangan ubah"'),
  ('Foto lama digeser seperti tirai menjadi foto berempat', 'F1 dan F3, Nano Banana 3', 'SEBELUM · RANI IKUT FOTO! · gambar AI, hasil perintah tadi', 'Jeda, lalu lega dan senang'),
  ('Foto berempat memenuhi layar', 'F3', 'TAHAN DULU', 'Mengingatkan'),
  ('Angka 1 sampai 4 di atas kepala, lalu kamera mendekat ke muka dan jari', 'F3', '1. JUMLAH ORANG · 2. MUKA · 3. JARI', 'Satu per satu'),
  ('Muka Bu Erna sebelum dan sesudah disandingkan', 'F1 dan F3', 'BANDINGIN MUKANYA · Sebelum · Sesudah · yang ini masih sama', 'Sedikit misterius'),
  ('Rani mengangkat tangan kanan seperti bersumpah', 'H5, ' + MUSE, 'BOHONG NGGAK, SIH? · KAMU MEMANG ADA DI SANA', 'Opini akun ini, jujur dan ringan'),
  ('Potongan Pak Yudi ditempel di foto, lalu dicoret merah', 'F3 + lembar tokoh lama', 'YANG NGGAK DATANG JANGAN DITEMPEL · contoh yang jangan ditiru', 'Geli, lalu tegas'),
  ('Chat grup digambar ulang, foto berempat terkirim', A + ' + F3', 'BILANG AJA DIEDIT · Aku nyusul masuk foto, diedit pakai AI · contoh', 'Enteng'),
  ('HP di tripod, akhirnya berempat. Perintahnya jadi satu kartu, ikon simpan jatuh', 'H6, ' + MUSE, 'ke Gemini, kirim bareng 2 foto: (perintah lengkap) · @aikepake', 'Hangat, mengajak'),
  ('Foto terus masuk ke grup, Rani mulai mengetik, lalu potong ke gambar pembuka. Bingkai akhirnya sama dengan detik 0', A + ' dan H1', 'GRUP KELUARGAMU · Fotonya bagus-bagus! · Rani mengetik...', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 '19': [
  ('Pak Yudi menyodorkan HP, Bayu menatapnya datar', 'H1, ' + MUSE + ', layar HP dan kalender lewat kode', 'VIDEO INI HILANG 1 JANUARI! · AI YANG KEPAKE, 3 detik pertama', 'Heboh, tergesa-gesa'),
  ('Bayu memegang kalender', 'H2, ' + MUSE + ', tanggal lewat kode', 'JUMAT · 1 JANUARI 2027', 'Datar sekali. Jeda di titik-titik'),
  ('Videonya masih berputar di HP, cap hijau jatuh', A, 'MASIH ADA · contoh', 'Datar, geli'),
  ('Kartun bebek buatan sendiri melompat-lompat', A, '1. BIKIN KARTUN ANAK PAKAI AI · contoh', 'Manis, seperti iklan'),
  ('Pak Yudi melamun, koin berjatuhan', 'H3, ' + MUSE + ' + ' + A, '2. UNGGAH · 3. TINGGAL NUNGGU UANG', 'Makin manis, mulai menyindir'),
  ('Penghitung tayangan berputar', A, 'SATU VIDEO AJA · 4,2 juta tayangan · vidIQ, 31 Des 2026', 'Heran'),
  ('Lembar kalender Januari jatuh, berganti 1 Februari', A, 'YANG NGGAK DISEBUT · mulai 1 Februari 2027 · SYARATNYA 2X LIPAT', 'Rendah, seperti membuka rahasia'),
  ('Dua batang tumbuh, yang kedua dua kali lebih tinggi', A, 'CHANNEL BARU WAJIB · 4.000 jam tonton, sampai 31 Jan 2027 · 8.000 jam tonton, mulai 1 Feb 2027 · + 1.000 subscriber · atau 20 juta tayangan Shorts per 90 hari. Yang sudah gabung nggak kena. Sumber: YouTube', 'Menerangkan, pelan di angkanya'),
  ('Bebek yang sama persis keluar berderet dari mesin, cap merah jatuh', A, 'DICETAK MASSAL? · BISA DITOLAK · kebijakan konten tidak autentik YouTube', 'Tegas'),
  ('Bayu menahan HP Pak Yudi di meja', 'H4, ' + MUSE, 'SEBELUM IKUT · SURUH AI NGEBANTAH', 'Naik, yakin'),
  ('Kolom Gemini digambar ulang, kalimat pertama diketik', A, 'BUKA GEMINI, KETIK INI · Ada video janjiin uang dari YouTube, modalnya kartun anak buatan AI. · Gemini gratis bisa, ada batas pakai', 'Pelan, supaya bisa disalin'),
  ('Kalimat kedua distabilo, kalimat ketiga menyusul', A, 'KUNCI: JANGAN SETUJU · Jangan setuju dulu. Cek syarat uang iklan YouTube terbaru, termasuk yang berubah 2027.', 'Tegas di "jangan setuju dulu"'),
  ('Kalimat terakhir selesai diketik, tombol kirim ditekan', A, 'MINTA TANGGAL + TAUTAN · Sebut tanggal dan tautannya, terus kasih tahu apa yang biasanya nggak disebut di video kayak gitu.', 'Pelan, lalu penasaran'),
  ('Dua jawaban Gemini dari ujimu disandingkan, dipendekkan', A, 'TULIS NAMA APLIKASINYA · Pakai kata "YouTube": berlaku 1 Februari 2027, 8.000 jam tayang (sebelumnya 4.000 jam) ✓ · Tanpa kata "YouTube": "hoaks atau modus penipuan" ✗', 'Mengingatkan, sedikit geli'),
  ('Bayu dan Pak Yudi membaca HP yang sama', 'H5, ' + MUSE, 'BUKA TAUTANNYA · support.google.com/youtube', 'Mengingatkan teman'),
  ('Pak Yudi menunggu di depan HP sampai malam, ada sarang laba-laba', 'H6, ' + MUSE, 'BIKIN KARTUN: BOLEH · TINGGAL NUNGGU (dicoret)', 'Opini akun ini. Adil, lalu menyindir'),
  ('Bayu menatap kamera. Perintahnya jadi satu kartu, ikon simpan jatuh', 'H7, ' + MUSE, 'ketik di Gemini: (perintah lengkap) · @aikepake', 'Hangat, mengajak'),
  ('Pak Yudi berlari ke arah kamera, lalu potong ke gambar pembuka. Bingkai akhirnya sama dengan detik 0', 'H8 dan H1, ' + MUSE, 'SEBENTAR LAGI PASTI ADA YANG BILANG...', 'Menggantung. Menyambung ke kalimat pertama'),
 ]}

CATATAN = {
 '17': 'Ceritanya sama dengan storyboard yang kamu setujui. Yang ditambah dari hasil ujimu: satu kalimat VO, "Jawabannya, jangan dibuka ya, Bu", dan jawaban Gemini-nya di layar.',
 '18': 'Ceritanya sama dengan storyboard yang kamu setujui. Foto hasilnya dibuat dengan perintah yang sama persis dengan di layar, memakai Nano Banana 3, model gambar yang juga dipakai Gemini.',
 '19': 'Yang berubah dari storyboard yang kamu setujui: perintahnya memakai versi yang lolos di uji kedua, dan ada shot baru yang membandingkan dua jawaban Gemini. Pesannya jadi "tulis nama aplikasinya".'}
CEK = {
 '17': '"titik APK" di 0:15 dan 0:35, "Gemini" di 0:46, "57" di 0:52, "AI" di 0:56.',
 '18': '"motoin" di 0:04, "AI" di 0:19 dan 0:42, "Gemini" di 0:25.',
 '19': '"AI" di 0:11 dan 0:55, "templat" di 0:30, "ngebantah" di 0:34, "nyasar" di 0:53.'}
BIAYA = ('**Biaya nyata untuk tiga video:** **15,25 kredit Higgsfield** (55 gambar Muse dan 2 gambar Nano Banana 3, batas 18) dan **1.697 kredit ElevenLabs** '
         '(batas 2.400). Satu rekaman utuh per video, tidak ada yang direkam ulang.')
JUDUL_SAMPUL = {'17': 'INI BUKAN UCAPAN, BU!', '18': '40 FOTO, AKU: 0', '19': 'HILANG 1 JANUARI? INI UDAH TANGGAL 1!'}
JUDUL_B = {'17': 'INI BUKAN UCAPAN, INI APLIKASI!', '18': '40 FOTO, AKU NGGAK ADA!', '19': 'HILANG 1 JANUARI? INI UDAH TANGGAL 1!'}
SAMPUL_A = {'17': 'Nadia menahan tangan Bu Tini di warung (H1).', '18': 'Rani menunjuk dirinya di depan Bu Erna (H1).', '19': 'Pak Yudi menyodorkan HP, kalender 1 Januari di meja Bayu (H1).'}
SAMPUL_B = {'17': 'kartu ucapan 2027 yang menutupi file .apk, dengan cap merah JANGAN.', '18': 'foto cetak berselotip dengan lubang berbentuk orang bertulisan "aku?".', '19': 'kalender 1 Januari dan HP berisi video bebek, dengan cap hijau MASIH ADA.'}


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
    for d in (E17, E18, E19):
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
        s = ganti(s, r'\nStatus: .*', '\nStatus: **video, subtitle, dan sampul A dan B selesai 31 Des 2026, menunggu kamu tonton dan pilih sampulnya.** Naskah dan biaya kamu setujui 31 Des 10.45 WIB. Belum ada yang diunggah atau dijadwalkan.')
        s = ganti(s, r'kata\*\*, perkiraan \d+ detik\.', f'kata**, hasil rekamannya {dt} detik.')
        s = ganti(s, r'Detiknya perkiraan dari jumlah kata, nanti dikunci mengikuti rekaman suara\.', 'Ini storyboard yang kamu setujui, detiknya masih perkiraan. Versi yang sama persis dengan video ada di bagian **Shot list final** paling bawah.')
        s = ganti(s, r'\| Yang dibayar \| Perkiraan \|', '| Yang dibayar | Perkiraan awal (angka nyatanya di Shot list final) |')
        s = ganti(s, r'\*\* di gaya A dan B\.', f'** di gaya A, **"{JUDUL_B[ep]}"** di gaya B.')
        s = s.rstrip() + f"""

## Shot list final

Sesuai video jadi ({dt} detik). {CATATAN[ep]}

| # | Waktu | VO | Arahan suara | Visual | Sumber gambar | Teks layar |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}

**Cek pengucapan:** kata-kata yang rawan sudah dicocokkan dengan pengenal ucapan. Tetap dengarkan sekali sebelum tayang. Titik yang paling rawan: {CEK[ep]}

{BIAYA}

**Berkas:** `video/{slug}.mp4` dan `.srt`, sampul `sampul/flyer-carousel/aikepake-{ep}-A.png` dan `-B.png`, gambar adegan di `higgsfield/aikepake-{ep}/`, lembar tokoh di `tokoh/`.
"""
        c = caption(d)
        c = ganti(c, r'\*\*Sampul:\*\* .*', f'**Sampul:** saran A, `sampul/flyer-carousel/aikepake-{ep}-A.png`. Pilihan lain: `aikepake-{ep}-B.png`. Tinggal kamu pilih.\n\n**Video dan subtitle:** `video/{slug}.mp4` dan `video/{slug}.srt`.')
        tulis((f'{slug}.md', f'naskah/{slug}.md'), s)
        tulis((f'captions/{slug}.md', f'caption/{slug}.md'), c)
        print(slug, len(s), pakai, 'kata', dt, 'detik')


main()
