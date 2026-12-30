"""Shot list final untuk aikepake-14, 15 dan 16: menyusun ulang naskah + caption, lalu menambah shot list sesuai video jadi.
Pakai: python3 shotlist1416.py FOLDER_KERJA
FOLDER_KERJA berisi 14|15|16/ dengan seg/info.json (dari render.js), words.json, dan film.mp4."""
import json
import pathlib
import re
import subprocess
import sys

from naskah1416 import E14, E15, E16, caption, naskah

W = pathlib.Path(sys.argv[1])
REPO = pathlib.Path(__file__).resolve().parents[2]
PROYEK = pathlib.Path('/mnt/project-files')
MUSE, A = 'Muse Image 2.0', 'Animasi'

META = {
 '14': [
  ('Pak Yudi menarik amplop menjauh dari tangan Nadia', 'H1, ' + MUSE, 'SETAHUN INI NGAPAIN AJA?! · AI YANG KEPAKE, 3 detik pertama', 'Menantang, seperti bos yang iseng'),
  ('Nadia berpikir keras, telunjuk di dagu', 'H2, ' + MUSE, 'BLANK · YANG KEINGET: MINGGU LALU', 'Turun, malu sendiri'),
  ('Nadia lembur malam-malam di sebelah tumpukan map', 'H3, ' + MUSE, 'DATA 300 ORANG · NADIA YANG BERESIN', 'Membela Nadia'),
  ('Pak Yudi menggaruk kepala sambil memegang amplop', 'H4, ' + MUSE, 'BOSNYA JUGA LUPA · RECENCY BIAS · istilah penilaian kerja, sumber: SHRM', 'Menerangkan santai'),
  ('Dua belas kotak bulan padam satu per satu, tinggal Desember yang dilingkari', A, 'YANG KEINGET: INI · KAMU AJA LUPA... · APALAGI BOSMU', 'Jeda, lalu menyindir sambil senyum'),
  ('Nadia duduk di kantor yang sepi, laptop menyala di kursi seberangnya seperti pewawancara', 'H5, ' + MUSE, 'KANTOR LAGI SEPI · BIAR AI YANG NANYA', 'Lega, mengajak'),
  ('Kolom Gemini digambar ulang, kalimat pertama diketik mengikuti suara', A, 'KETIK INI · Wawancarai aku soal kerjaanku tahun 2026. · Gemini gratis bisa, ada batas pakai', 'Pelan, supaya bisa disalin'),
  ('Kalimat kedua diketik', A, 'SATU PER SATU · Tanya satu per satu, mulai dari Januari.', 'Pelan'),
  ('Kalimat ketiga diketik', A, 'JADI 5 HASIL KERJA · Habis itu ringkas jadi lima hasil kerja.', 'Pelan'),
  ('Kalimat keempat diketik lalu distabilo kuning', A, 'JANGAN DIKARANG · Yang nggak aku sebut, jangan dikarang.', 'Ditekan di "jangan dikarang"'),
  ('Nadia membuka buku agenda sambil memegang HP, balon pertanyaan Gemini muncul di atasnya', 'H6, ' + MUSE, 'Januari 2026: apa kerjaan utama, proyek, atau pencapaianmu? · Kalender · Email terkirim · pertanyaan Gemini, dipendekkan', 'Seperti memberi tahu triknya'),
  ('Kotak bulan yang tadi padam menyala lagi: Maret dan Agustus', A, 'KETEMU! · Mar: data 300 karyawan · Agu: acara kantor · contoh', 'Kaget senang'),
  ('Lima baris hasil kerja contoh, baris yang ada angkanya dicoret merah', A, 'TETAP DICEK · ANGKA DARI MANA? · HAPUS! · Efisiensi naik 40% (dicoret)', 'Curiga, tegas di "hapus"'),
  ('Kamera mendekat ke HP dan agenda Nadia, dua label silang muncul', 'H6', 'JANGAN DIKETIK · Nama klien ✗ · Rahasia kantor ✗', 'Mengingatkan teman'),
  ('Pak Yudi membaca selembar kertas, Nadia berdiri di sebelahnya. Isi lembarnya digambar di sampingnya', 'H7, ' + MUSE, '1 LEMBAR · 5 BARIS · HASIL KERJA 2026 · contoh', 'Bangga, ringan'),
  ('Kamera mendekat ke Nadia yang tenang', 'H7', 'NAIK? BELUM TENTU · NGGAK DIAM LAGI', 'Jujur, hangat'),
  ('Perintah lengkap memenuhi layar, ikon simpan jatuh', A, 'SIMPAN PERINTAHNYA · ketik di Gemini · @aikepake', 'Mengajak'),
  ('Kepala Pak Yudi masuk dari samping sambil memegang amplop, lalu potong ke gambar pembuka. Bingkai akhirnya sama dengan detik 0', 'H8 dan H1, ' + MUSE, 'ADA YANG NANYA... · SETAHUN INI NGAPAIN AJA?!', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 '15': [
  ('Bu Erna menagih sambil memegang sepiring gunung daging, Bayu mengangkat satu jagung bakar', 'H1, ' + MUSE, '1 JAGUNG = Rp75.000?! · AI YANG KEPAKE, 3 detik pertama', 'Tidak terima, sedikit berlebihan supaya lucu'),
  ('Bayu, Bu Erna, Rani, dan Nadia mengelilingi panggangan', 'H2, ' + MUSE, '4 ORANG · Rp300.000', 'Hangat, mulai bercerita'),
  ('Hitungan muncul, lalu empat foto profil masing-masing dapat 75rb', A, '300.000 ÷ 4 · 75rb · angka contoh', 'Datar, seperti menghitung'),
  ('Bu Erna menyantap daging sendirian', 'H3, ' + MUSE, 'DAGING 1 PAK · SENDIRIAN!', 'Pelan, lalu ditekan di "sendirian"'),
  ('Bayu membuka dompet yang kosong sambil memegang jagungnya', 'H4, ' + MUSE, 'PROTES = PELIT · DIAM = NOMBOK', 'Serba salah'),
  ('Timbangan: jagung di satu sisi, daging di sisi lain. Baru rata kalau isinya sama', A, 'BAGI RATA ITU ADIL · KALAU MAKANNYA RATA', 'Opini akun ini, tenang'),
  ('Bayu memotret struk contoh, kamera mendekat ke struknya', 'H5, ' + MUSE + ', isi struk dicetak lewat kode', 'FOTO STRUKNYA · KIRIM KE GEMINI', 'Semangat'),
  ('Kolom Gemini digambar ulang dengan gambar struk terlampir, kalimat pertama diketik', A, 'KETIK INI · Bagi struk ini buat 4 orang · Gemini gratis bisa, ada batas pakai', 'Pelan, supaya bisa disalin'),
  ('Daging dibagi ke pemiliknya: 1 pak ke Bu Erna, 1 pak ke Rani dan Nadia', A, 'SIAPA MAKAN APA · 1 pak · Rp110.000 · harga contoh', 'Menerangkan satu per satu'),
  ('Jagung ke tiap orang, sisanya dibagi empat', A, 'JAGUNG SATU-SATU · SISANYA BAGI RATA · Arang + saus + minuman 60.000 ÷ 4', 'Ringan'),
  ('Perintah lengkap, kalimat terakhirnya distabilo', A, 'TOTALNYA HARUS SAMA', 'Ditekan'),
  ('Batang tiga orang naik: Bayu 20.000, Rani dan Nadia 75.000', A, 'KETAHUAN! · jawaban Gemini · angka contoh', 'Puas'),
  ('Bu Erna kaget melihat HP, piring di depannya sudah kosong', 'H6, ' + MUSE, 'BU ERNA: Rp130.000', 'Jeda, lalu geli'),
  ('Kalkulator menjumlah 20 + 75 + 75 + 130', A, 'JUMLAHIN LAGI · AI BISA SALAH BACA · 300 · Sama dengan total struk ✓', 'Mengingatkan teman'),
  ('Bayu duduk sendirian besok paginya di depan panggangan yang sudah dingin', 'H7, ' + MUSE, 'NGITUNG: GAMPANG · NAGIH: SUSAH', 'Pahit tapi lucu'),
  ('Kamera mendekat ke HP Bayu, chat grup digambar ulang', 'H7', 'Grup bakar-bakar: Guys, jangan lupa ya... · CENTANG SATU · chat contoh', 'Datar, kecewa'),
  ('Kolom Gemini lagi, perintah kedua diketik', A, 'TAMBAHIN INI · Tulis pesan tagihan yang santai,', 'Semangat, pelan'),
  ('Kalimatnya selesai, tiga syaratnya menyala satu per satu', A, 'TAMBAHIN INI · ada nama, jumlah, dan batas bayarnya.', 'Pelan di tiga syaratnya'),
  ('Pesan tagihan dari Gemini terkirim, centangnya jadi dua', A, 'KIRIM MALAM ITU JUGA · Bayu Rp20.000 · Rani Rp75.000 · Nadia Rp75.000 · Bu Erna Rp130.000 · paling lambat hari Jumat, 1 Januari 2027 ya · dipendekkan · Batas bayarnya bisa kamu ganti', 'Mendorong, ringan'),
  ('Bayu menunjukkan HP ke Rani dan Nadia di depan arang yang masih hitam, ikon kirim terbang', 'H8, ' + MUSE, 'KIRIM KE GRUP BAKAR-BAKARMU · @aikepake', 'Mengajak, agak jahil'),
  ('Kembali ke gambar pembuka. Bingkai akhirnya sama dengan detik 0', 'H1', 'ADA YANG TERIAK... · 1 JAGUNG = Rp75.000?!', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 '16': [
  ('Bu Tini menyambar HP Rani di tengah telepon', 'H1, ' + MUSE, 'DARI GOOGLE, BU! · PENIPU?! · AI YANG KEPAKE, 3 detik pertama', 'Tidak terima, membela diri'),
  ('Rani panik di sebelah tumpukan nasi kotak, lembar kalender 1 Januari jatuh', 'H2, ' + MUSE, 'UANG NYANGKUT · 1 JANUARI · besok libur', 'Ikut cemas'),
  ('Kolom pencarian digambar ulang tanpa logo, kalimat diketik cepat', A, 'CARI DI GOOGLE · nomor cs aplikasi pembayaran · contoh', 'Cepat, terburu-buru'),
  ('Kotak ringkasan AI terbuka paling atas', A, 'JAWABAN AI · ringkasan AI nggak selalu muncul · contoh', 'Lega, seperti menemukan jalan'),
  ('Kamera mendekat, nomor bertitik menyala hijau', A, 'RAPI BANGET · ADA NOMORNYA! · 08•• •••• ••••', 'Yakin'),
  ('Layar dibelah dua: orang tanpa wajah melambai ramah, Rani tersenyum lega', 'H3 dan H4, ' + MUSE, 'RAMAH BANGET', 'Manis'),
  ('Kamera ke orang tanpa wajah, balon merah muncul', 'H3', 'KODE OTP?! · Boleh minta kode OTP-nya, Kak?', 'Jeda, lalu turun di "kode OTP"'),
  ('Kembali ke HP yang disambar Bu Tini', 'H1', 'NYARIS!', 'Lega, geli sedikit'),
  ('Garis-garis menghubungkan kotak AI ke kartu Situs, Forum, dan Artikel', A, 'AI NGUTIP INTERNET', 'Menerangkan santai'),
  ('Orang tanpa wajah menempel kertas bernomor titik di papan', 'H5, ' + MUSE + ', nomor bertitik lewat kode', 'PENIPU NYEBAR NOMOR PALSU', 'Curiga'),
  ('Dua kartu situs polos (gedung bertiang dan topi toga) ditempeli stiker merah', A, 'BCA NGINGETIN · Peringatan BCA, 13 April 2026', 'Heran, serius'),
  ('Kartu ringkasan peringatan di atas papan tadi', A + ' + H5', 'GOOGLE JUGA · Awas nomor bantuan palsu di situs yang dibobol dan di forum. · Google, 10 Desember 2026, diringkas', 'Tegas'),
  ('Dua nomor bertitik yang bentuknya persis sama, satu berubah merah', A, 'AI NGGAK BOHONG · YANG MANA PENIPU?', 'Opini akun ini, tenang'),
  ('Bu Tini mengangkat telunjuk, menatap di atas kacamata', 'H6, ' + MUSE, 'DICARI (dicoret) · DIAMBIL', 'Seperti ibu yang menasihati'),
  ('Rani mengetuk HP, Bu Tini menunjuk. Panel aplikasi contoh di bawahnya, menu "Bantuan" menyala', 'H7, ' + MUSE, '1. BUKA APLIKASINYA · 2. MENU BANTUAN · contoh aplikasi, bisa juga bernama Pusat Bantuan', 'Pelan, satu per satu'),
  ('Rani menahan HP yang tertelungkup di meja, menatap kamera', 'H8, ' + MUSE, 'MINTA OTP? · TUTUP.', 'Tegas'),
  ('Kamera mendekat ke Rani', 'H8', 'CS YANG ASLI · NGGAK MINTA OTP', 'Yakin'),
  ('Dua kartu langkah muncul berurutan', A, 'TELANJUR NGASIH? · 1. Hubungi bankmu lewat aplikasinya · 2. Lapor ke OJK, iasc.ojk.go.id atau 157', 'Menenangkan'),
  ('Tiga langkah tadi jadi satu kartu, ikon simpan jatuh', A, 'SIMPAN INI · Ambil dari menu Bantuan · Ada yang minta OTP? tutup · Telanjur ngasih? bankmu, lalu iasc.ojk.go.id · @aikepake', 'Hangat, mengajak'),
  ('Rani panik lagi, lalu potong ke gambar pembuka. Bingkai akhirnya sama dengan detik 0', 'H2 dan H1', 'KITA SEMUA... · DARI GOOGLE, BU!', 'Menggantung. Menyambung ke kalimat pertama'),
 ]}

CATATAN = {
 '14': 'Ceritanya sama dengan storyboard yang kamu setujui. Perintahnya dipecah jadi empat shot supaya tiap syaratnya sempat dibaca, dan pertanyaan Gemini di shot 11 diambil dari hasil ujimu.',
 '15': 'Ceritanya sama dengan storyboard yang kamu setujui. Beberapa kalimat panjang dipecah jadi dua shot. Batas bayar di shot 19 mengikuti jawaban Gemini waktu kamu uji: Jumat, 1 Januari 2027.',
 '16': 'Ceritanya sama dengan storyboard yang kamu setujui. Satu yang berubah dari hasil ujimu: di shot 4 dan 5 ada tulisan "ringkasan AI nggak selalu muncul".'}
CEK = {
 '14': '"recency bias" di 0:13, "AI" di 0:22, "Gemini" di 0:23.',
 '15': '"Gemini" di 0:25, "AI" di 0:48.',
 '16': '"CS" di 0:08 dan 0:51, "AI" di 0:11 dan 0:23, "BCA ngingetin" di 0:29, "bankmu" di 0:55.'}
BIAYA = ('**Biaya nyata untuk tiga video:** **12,5 kredit Higgsfield** (50 gambar Muse 2K, batas 15, tidak ada yang gagal) dan **1.683 kredit ElevenLabs** '
         '(batas 2.400). Satu rekaman utuh per video, tidak ada yang direkam ulang.')
JUDUL_SAMPUL = {'14': 'SETAHUN INI NGAPAIN AJA?!', '15': '1 JAGUNG = Rp75.000?!', '16': 'DARI GOOGLE, KOK PENIPU?!'}
JUDUL_B = {'14': 'MINTA NAIK GAJI? SETAHUN NGAPAIN AJA?!', '15': 'MAKAN 1 JAGUNG, BAYAR Rp75.000?!', '16': 'DARI GOOGLE, KOK PENIPU?!'}
SAMPUL_A = {'14': 'Pak Yudi menarik amplop menjauh dari tangan Nadia (H1).', '15': 'Bayu memegang satu jagung di depan gunung daging Bu Erna (H1).', '16': 'Bu Tini menyambar HP Rani (H1).'}
SAMPUL_B = {'14': 'formulir "Hasil kerja 2026" yang barisnya kosong, dengan cap merah KOSONG.', '15': 'struk contoh di taplak kotak-kotak, dibagi 4 dengan tulisan tangan, daging dan jagung di sampingnya.', '16': 'kotak pencarian dan ringkasan AI dengan nomor bertitik dan cap merah PENIPU.'}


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
    for d in (E14, E15, E16):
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
        s = ganti(s, r'\nStatus: .*', '\nStatus: **video, subtitle, dan sampul selesai 30 Des 2026. Kamu memilih sampul A (30 Des 14.45 WIB).** Naskah dan biaya kamu setujui 30 Des 10.27 WIB. Belum ada yang diunggah atau dijadwalkan.')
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

**Berkas:** `video/{slug}.mp4` dan `.srt`, sampul terpilih `sampul/flyer-carousel/aikepake-{ep}-A.png` (cadangan `-B.png`), gambar adegan di `higgsfield/aikepake-{ep}/`, lembar tokoh di `tokoh/`.
"""
        c = caption(d)
        c = ganti(c, r'\*\*Sampul:\*\* .*', f'**Sampul yang dipakai:** A, `sampul/flyer-carousel/aikepake-{ep}-A.png` (dipilih 30 Des 2026). Cadangan: `aikepake-{ep}-B.png`.\n\n**Video dan subtitle:** `video/{slug}.mp4` dan `video/{slug}.srt`.')
        tulis((f'{slug}.md', f'naskah/{slug}.md'), s)
        tulis((f'captions/{slug}.md', f'caption/{slug}.md'), c)
        print(slug, len(s), pakai, 'kata', dt, 'detik')


main()
