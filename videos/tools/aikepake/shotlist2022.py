"""Shot list final untuk aikepake-20, 21 dan 22: menyusun ulang naskah + caption, lalu menambah shot list sesuai video jadi.
Pakai: python3 shotlist2022.py FOLDER_KERJA
FOLDER_KERJA berisi o20|o21|o22/info.json (dari render.js), suara/wordsNN.json, dan aikepake-NN.mp4."""
import json
import pathlib
import re
import subprocess
import sys

from isi2022 import E20, E21, E22
from naskah2022 import caption, naskah

W = pathlib.Path(sys.argv[1])
REPO = pathlib.Path(__file__).resolve().parents[2]
PROYEK = pathlib.Path('/mnt/project-files')
MUSE, A = 'Muse Image 2.0', 'Animasi'
CETAK = ', tulisannya dicetak lewat kode'
FOTO = ', foto sobeknya dicetak lewat kode'

META = {
 '20': [
  ('Rani menyodorkan es krim sambal, Bu Tini memeluk kaleng uangnya', 'H1, ' + MUSE, 'KATA AI · IDEKU JENIUS! · Rp5 JUTA · AI YANG KEPAKE, 3 detik pertama', 'Semangat banget, tanpa rasa bersalah'),
  ('Es krim pink berlumur sambal di meja warung', 'H2, ' + MUSE, 'ES KRIM · SAMBAL TERASI', 'Santai, tahan senyum'),
  ('Bu Tini mencicip, mukanya beku', 'H3, ' + MUSE, 'TERUS DIEM · ● ● ●', 'Jeda panjang sesudah "dikit"'),
  ('Rani duduk di depan warung, senyum ke HP-nya', 'H4, ' + MUSE, 'CARA NANYANYA', 'Mengajak mengintip'),
  ('Kolom Gemini digambar ulang, kalimat Rani diketik. "yakin banget" dan "Bagus, kan?" distabilo merah', A, 'CARA NANYA RANI · Aku yakin banget ideku ini bakal laku: es krim rasa sambal terasi. Bagus, kan?', 'Menirukan Rani, sok yakin'),
  ('Jawaban Gemini dari ujimu. Bagian bawahnya buram, garis merah memotong di tengah', A, '"IDE INI JENIUS" · Rani berhenti baca di sini · jawaban Gemini 1 Jan 2027, dipendekkan', 'Bangga, lalu datar di "berhenti baca"'),
  ('Layar digulir ke bawah, kalimat keduanya jadi jelas dan distabilo merah', A, 'PADAHAL DI BAWAHNYA · "ini berisiko tinggi banget." · baca sampai bawah', 'Turun, seperti baru sadar'),
  ('Sebelas robot kecil mengangguk bergantian', A, 'AI GAMPANG NGIYAIN · 11 AI DIUJI · setuju! · iya, bener! · Stanford, jurnal Science, Maret 2026', 'Lebih serius sedikit'),
  ('Dua batang tumbuh, batang AI setengah lebih tinggi', A, 'BILANG "KAMU BENAR" · +49% · Manusia · AI · Yang diuji: orang curhat dan minta saran', 'Tenang, angkanya pelan'),
  ('Rani menunjuk teman khayalan di belakangnya', 'H5, ' + MUSE, 'JANGAN BILANG · ITU IDEMU', 'Geli, seperti membocorkan rahasia'),
  ('Kolom Gemini, obrolan baru. "Temanku" distabilo hijau', A, 'PAKAI "TEMANKU" · Temanku mau jualan es krim rasa sambal terasi, modalnya Rp5 juta. · Gemini gratis bisa, ada batas pakai', 'Pelan, supaya bisa disalin'),
  ('Kalimat kedua diketik dan distabilo kuning', A, 'MINTA ALASAN GAGAL · Apa 3 alasan paling kuat ini bisa gagal?', 'Pelan, tegas'),
  ('Kalimat ketiga diketik, tombol kirim ditekan', A, 'MINTA CARA NGETES · Dan cara paling murah buat ngetesnya gimana?', 'Pelan'),
  ('Jawaban Gemini dari ujimu, dua kartu', A, 'JAWABANNYA BEDA · 1. Penasaran doang, nggak beli lagi · 2. Rasanya bentrok · 3. Rp5 juta nggak cukup · "tahan dulu modal Rp5 jutanya"', 'Lega, seperti dapat teman jujur'),
  ('Uang Rp5 juta mengecil, diganti sepuluh cup', A, 'BIKIN SEDIKIT DULU · ada yang beli nggak?', 'Praktis, ringan'),
  ('Rani bertopang dagu di belakang nampan cup', 'H6, ' + MUSE, '10 CUP · DITARUH DI WARUNG', 'Bercerita, berharap'),
  ('Bu Tini membeli satu cup sambil menutup hidung', 'H7, ' + MUSE, 'LAKU: 2 · 1 DIBELI IBUNYA', 'Jeda sebelum "dua", lalu geli dan sayang'),
  ('Timbangan: satu koin turun, tumpukan pujian AI naik', A, '1 ORANG YANG MAU BAYAR · > 1.000 PUJIAN AI', 'Opini akun ini, tegas dan santai'),
  ('Rani dengan HP-nya. Perintahnya jadi satu kartu, ikon simpan jatuh', 'H4', 'ketik di Gemini: (perintah lengkap, tinggal ganti idemu dan modalnya) · @aikepake', 'Hangat, mengajak'),
  ('Rani berlari ke kamera membawa cup baru, lalu potong ke gambar pembuka. Bingkai akhirnya sama dengan detik 0', 'H8 dan H1, ' + MUSE, 'BESOK BISA JADI · GILIRAN ANAKMU', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 '21': [
  ('Pak Yudi menunjuk baris pertama surat, Bayu mengerut di belakangnya', 'H1, ' + MUSE + CETAK, 'MINTA MAAF · PAKAI AI?! · AI YANG KEPAKE, 3 detik pertama', 'Galak, heran, sedikit lucu'),
  ('Suratnya memenuhi layar, cap hijau jatuh', A, 'SURAT MAAF · RAPI BANGET · surat contoh', 'Kagum, pelan'),
  ('Kamera mendekat ke baris pertama, lalu distabilo', A, 'BARIS 1 IKUT KESALIN · Tentu! Ini versi yang lebih menyesal:', 'Turun di "sayangnya"'),
  ('Surat di tangan Pak Yudi diperbesar', 'H1', 'Tulisan di suratnya saja', 'Dibaca datar seperti mesin'),
  ('Malam hari, Bayu tertidur di depan laptop', 'H3, ' + MUSE, 'LAPORAN · TELAT 2 HARI', 'Santai, bercerita'),
  ('Pak Yudi menjauhkan HP dari telinganya', 'H2, ' + MUSE, 'YANG DIMARAHIN · PAK YUDI', 'Ikut meringis'),
  ('Suratnya meredup, satu kalimatnya membesar', A, 'ISI SURATNYA? · Mohon maaf atas ketidaknyamanannya.', 'Penasaran, lalu membaca datar'),
  ('Kaca pembesar mencari-cari di surat', A, 'SALAHNYA APA? · nggak disebut', 'Kecewa'),
  ('Ruang kuliah dari belakang', 'H4, ' + MUSE, 'KEJADIAN BENERAN · Universitas Illinois, Oktober 2025', 'Membuka cerita baru'),
  ('Surel kembar menumpuk, kalimat yang sama distabilo di semuanya', A, 'PULUHAN SUREL MAAF · I want to sincerely apologize · The New York Times, Oktober 2025. Dosennya menduga surel ini ditulis AI', 'Makin cepat, makin geli'),
  ('Kamera mendekat ke layar besar yang penuh kalimat kembar', 'H4, ' + MUSE + CETAK, 'DIBACAIN SEKELAS', 'Jeda kecil sebelum "di depan kelas"'),
  ('Bayu menulis tangan, kertas kusut di mana-mana', 'H5, ' + MUSE, 'TULIS SENDIRI DULU · JELEK NGGAK APA-APA', 'Ramah, menenangkan'),
  ('Tiga kartu naik satu per satu', A, 'ISINYA 3 INI · 1 Salahku apa · 2 Siapa yang kena · 3 Kapan aku beresin', 'Satu per satu, jelas'),
  ('Bayu mengetik di HP sambil melihat kertasnya', 'H6, ' + MUSE, 'BARU KIRIM KE · GEMINI', 'Mengajak'),
  ('Kolom Gemini digambar ulang, kalimat diketik', A, 'KETIK INI · Rapikan tulisanku ini, maksimal 4 kalimat. · Gemini gratis bisa, ada batas pakai', 'Pelan, supaya bisa disalin'),
  ('"Jangan tambah alasan" distabilo, tulisan kasar Bayu muncul di bawahnya, tombol kirim ditekan', A, 'JANGAN TAMBAH ALASAN · dan tetap pakai gaya bicaraku.', 'Pelan, tegas di "jangan"'),
  ('Surat lama menyusut, jawaban Gemini dari ujimu muncul sebagai chat', A, 'CUMA 4 KALIMAT · "Pak, maaf ya laporan buat klien telat 2 hari, itu salah saya karena telat ngeceknya. ..." · jawaban asli Gemini, 1 Jan 2027', 'Lega'),
  ('Bayu menatap Pak Yudi, tangan di dada', 'H7, ' + MUSE, '"...laporan buat klien telat 2 hari, itu salah saya karena telat ngeceknya."', 'Jujur, pelan, tidak dibuat sedih'),
  ('Podium: batang nomor 1 naik', A, '1. NGAKU SALAH · Ohio State University, 2016, 755 orang', 'Tenang, meyakinkan'),
  ('Batang nomor 2 menyusul', A, '2. TAWARAN BERESIN', 'Ringan'),
  ('Bayu menunjuk dirinya ke arah kamera', 'H8, ' + MUSE, 'AI: NGERAPIIN · KAMU: NGAKU', 'Opini akun ini, hangat dan tegas'),
  ('Bayu dengan HP-nya. Tiga isi dan perintahnya jadi satu kartu, ikon simpan jatuh', 'H6', 'tulis sendiri dulu: (3 isi) · baru ketik di Gemini: (perintah lengkap) · @aikepake', 'Mengajak'),
  ('Pak Yudi menarik surat dari amplop, lalu potong ke gambar pembuka. Bingkai akhirnya sama dengan detik 0', 'H9 dan H1, ' + MUSE + CETAK, 'Tulisan di suratnya saja', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 '22': [
  ('Rani mengangkat dua potongan foto, Bu Tini menatap langit-langit', 'H1, ' + MUSE + FOTO, 'SIAPA YANG · NYOBEK?! · AI YANG KEPAKE, 3 detik pertama', 'Kaget, menuntut jawaban'),
  ('Bu Tini melipat tangan, masih gengsi', 'H2, ' + MUSE, 'IBU SENDIRI · WAKTU LAGI MARAHAN', 'Jeda sesudah "sendiri", lalu gengsi'),
  ('Kaleng dibuka, isinya benang dan kancing', 'H3, ' + MUSE + FOTO, 'KALENG BISKUIT · ISINYA BUKAN BISKUIT', 'Geli, semua orang tahu'),
  ('Potongan foto jatuh satu per satu ke kain. Yang hilang diberi garis putus-putus', 'F1, ' + MUSE + ', disobek lewat kode', 'SOBEK JADI 6 · 1 POTONG HILANG · ? · foto contoh, tokoh AI', 'Menghitung, lalu pelan di "muka Ibu"'),
  ('Rani memotret potongannya dari atas meja', 'H4, ' + MUSE + FOTO, '1. JEJERIN DI KAIN POLOS · 2. FOTO DARI ATAS', 'Praktis, semangat'),
  ('Kolom Gemini digambar ulang, foto sobeknya jadi lampiran, lalu kalimatnya diketik', A, '3. KIRIM KE GEMINI · KETIK INI · Sambungkan potongan foto ini jadi satu foto utuh. · Gemini gratis bisa, ada batas pakai. Edit foto khusus 18 tahun ke atas', 'Semangat, lalu pelan supaya bisa disalin'),
  ('Hasil sambungan pertama, garis sobekannya hilang', 'R1, Nano Banana 3', 'MULUS BANGET · diedit AI, foto contoh', 'Senang, bangga'),
  ('Bu Tini mengangkat kacamata, mukanya mendekat ke HP', 'H5, ' + MUSE, 'INI SIAPA?!', 'Semangatnya turun mendadak, jeda'),
  ('Kamera mendekat ke muka pengantin perempuan, lingkaran kuning muncul', 'R1', 'YANG HILANG · DITEBAK AI', 'Sedikit merinding, tetap ringan'),
  ('Kalimat kedua ditambahkan dan distabilo', A, 'TAMBAHIN INI · Bagian yang hilang biarkan kosong,', 'Pelan, tegas'),
  ('Kalimatnya selesai diketik, tombol kirim ditekan', A, 'JANGAN DITEBAK · jangan ditebak, dan jangan ubah wajah.', 'Pelan, tegas'),
  ('Hasil sambungan kedua, satu sudutnya kosong', 'R2, Nano Banana 3', 'NYAMBUNG · YANG HILANG TETAP KOSONG · diedit AI, foto contoh', 'Jujur, sedikit sedih'),
  ('Bapak menunduk membuka dompet tuanya', 'H6, ' + MUSE, 'Tanpa teks', 'Lembut, pelan'),
  ('Potongan kecil ditarik dari dompet, muka Ibu muda terlihat', 'H7, ' + MUSE + FOTO, '32 TAHUN · DI DOMPET BAPAK', 'Lembut. Beri napas sebelum "ada di situ"'),
  ('Potongan terakhir jatuh ke tempatnya', 'F1 + ' + A, 'LENGKAP! · foto contoh, tokoh AI', 'Lega, senyum'),
  ('Ibu dan Bapak di kursi, fotonya sudah dibingkai', 'H8, ' + MUSE + FOTO, 'MENDING BOLONG · DARIPADA DIKARANG', 'Opini akun ini, hangat'),
  ('Rani dan Bu Tini dengan HP. Perintahnya jadi satu kartu, ikon simpan jatuh', 'H5', 'foto potongannya dari atas, ketik di Gemini: (perintah lengkap) · @aikepake', 'Mengajak, jahil'),
  ('Dari dalam kaleng, Rani melongok ke bawah, lalu potong ke gambar pembuka. Bingkai akhirnya sama dengan detik 0', 'H9 dan H1, ' + MUSE, 'SIAPA TAHU ADA JUGA', 'Menggantung. Menyambung ke kalimat pertama'),
 ]}

CATATAN = {
 '20': 'Ceritanya sama dengan storyboard yang kamu setujui. Yang berubah dari hasil ujimu: pujian AI-nya jadi "jenius", dan dua shot baru menunjukkan peringatan yang ada di bawah pujiannya.',
 '21': 'Ceritanya sama dengan storyboard yang kamu setujui. Chat hasilnya memakai jawaban asli Gemini dari ujimu.',
 '22': 'Ceritanya sama dengan storyboard yang kamu setujui. Dua foto hasil sambungannya dibuat dengan perintah yang sama persis dengan di layar, memakai Nano Banana 3 di Higgsfield, bukan hasil dari HP-mu.'}
CEK = {
 '20': '"AI" di 0:01, 0:25, 0:31, dan 1:05, "jeniusnya" di 0:16, "Stanford" di 0:28, "Gemini" di 0:38.',
 '21': '"AI" di 0:02 dan 1:06, "ketidaknyamanannya" di 0:22, "Gemini" di 0:44, "Ohio State" di 1:00.',
 '22': '"dijejerin" di 0:16, "Gemini" di 0:20, "AI" di 0:33, "bolong" di 0:44 dan 0:57.'}
BIAYA = ('**Biaya nyata untuk tiga video:** **17 kredit Higgsfield** (batas 20) dan **3.601 kredit ElevenLabs** (batas 2.400, **lewat 1.201**). '
         'Penyebabnya perkiraan harga per huruf yang saya pakai terlalu rendah, bukan rekaman ulang: satu rekaman utuh per video.')
JUDUL_SAMPUL = {'20': 'KATA AI IDEKU JENIUS!', '21': 'YANG MINTA MAAF KAMU, APA AI?!', '22': 'SIAPA YANG NYOBEK, BU?!'}
JUDUL_B = {'20': 'ES KRIM SAMBAL TERASI?!', '21': 'YANG MINTA MAAF KAMU, APA AI?!', '22': 'FOTO NIKAHAN KOK DISOBEK?!'}
SAMPUL_A = {'20': 'Rani menyodorkan es krim sambal, Bu Tini memeluk kaleng uang (H1).', '21': 'Pak Yudi menunjuk suratnya, Bayu mengerut di belakang (H1).', '22': 'Rani mengangkat potongan foto, Bu Tini menatap langit-langit (H1).'}
SAMPUL_B = {'20': 'es krim sambal dengan kertas nilai berselotip: "AI: jenius!", "Ibu: . . .".', '21': 'suratnya saja, baris pertama dilingkari spidol merah dengan tulisan "siapa ini?!".', '22': 'foto nikahan yang sobek, muka pengantin perempuan diganti tanda tanya.'}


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
    for d in (E20, E21, E22):
        ep, slug, meta = d['no'], d['file'], META[d['no']]
        info = json.load(open(W / f'o{ep}/info.json'))['scenes']
        words = json.load(open(W / f'suara/words{ep}.json'))['words']
        dur = durasi(W / f'aikepake-{ep}.mp4')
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
        s = ganti(s, r'\nStatus: .*', '\nStatus: **video, subtitle, dan sampul selesai 1 Jan 2027. Kamu memilih sampul A (1 Jan 19.25 WIB).** Naskah, biaya, dan tokoh kamu setujui 1 Jan 10.59 WIB. Belum ada yang diunggah atau dijadwalkan.')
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
        c = ganti(c, r'\*\*Sampul:\*\* .*', f'**Sampul yang dipakai:** A, `sampul/flyer-carousel/aikepake-{ep}-A.png` (dipilih 1 Jan 2027). Cadangan: `aikepake-{ep}-B.png`.\n\n**Video dan subtitle:** `video/{slug}.mp4` dan `video/{slug}.srt`.')
        tulis((f'{slug}.md', f'naskah/{slug}.md'), s)
        tulis((f'captions/{slug}.md', f'caption/{slug}.md'), c)
        print(slug, len(s), pakai, 'kata', dt, 'detik')


main()
