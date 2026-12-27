"""Shot list final untuk aikepake-05, 06 dan 07, ditulis ke naskah di repo dan folder proyek.
Pakai: python3 shotlist567.py EP INFO.json WORDS.json DURASI_DETIK"""
import json
import pathlib
import re
import sys

MUSE = 'Muse Image 2.0'
A = 'Animasi'
META = {
 '05': [
  ('Bayu memakai ban renang di atas baju kerja dan menangkupkan tangan, Pak Yudi menatap datar dari balik meja', 'H1, ' + MUSE, '"BOS, TANGGAL 31 LIBUR, NGGAK?"', 'Menirukan karyawan yang sopan tapi berharap banget'),
  ('Telapak tangan Pak Yudi memenuhi layar, cap jatuh', 'H2, ' + MUSE, 'KERJA!', 'Satu kata, pendek dan galak. Lalu senyum, mulai bercerita'),
  ('Bayu pergi dengan ban renang yang sudah kempes', 'H3, ' + MUSE, 'LAGI RAME BANGET · JAWABANNYA KETEBAK · 5 video serupa: 2,8 juta+ tayangan (vidIQ, 27 Des)', 'Seperti cerita ke teman'),
  ('Balon chat "Bos, tanggal 31 libur, nggak?" dicoret merah', A, 'PERTANYAANNYA SALAH! · chat ilustrasi', 'Jeda sebelum "pertanyaannya salah"'),
  ('Kalender Desember 2026 digambar ulang: 24 cuti bersama, 25 libur nasional, 31 dilingkari', A, 'KAMIS, 31 DESEMBER · BUKAN TANGGAL MERAH · BUKAN CUTI BERSAMA · hari kerja · SKB 3 Menteri', 'Datar, seperti membacakan kabar buruk'),
  ('Dua belas kupon "CUTI 1 hari" jatuh satu per satu', A, 'YANG KAMU PUNYA: JATAH CUTI', 'Naik, titik balik pertama'),
  ('Angka berjalan sampai 12, kartu pasal naik', A, 'PALING SEDIKIT 12 HARI KERJA · Setelah 12 bulan kerja terus-menerus · UU 27/2026 Pasal 118 ayat (5)', 'Jelas, angkanya ditekan'),
  ('"Nanya libur?" dicoret, cap hijau jatuh', A, 'NANYA LIBUR? (dicoret) · AJUKAN CUTI! · Libur itu dikasih. Cuti itu hakmu.', 'Paling bersemangat'),
  ('Pak Yudi memeluk menara map yang hampir roboh', 'H4, ' + MUSE, 'BEGITU DENGAR "CUTI" · PAK YUDI MIKIR SATU', 'Seperti membuka rahasia'),
  ('Kamera mendekat ke wajah Pak Yudi', 'H4', '"TERUS KERJAANNYA SIAPA YANG PEGANG?"', 'Menirukan bos yang panik'),
  ('Bayu mengetik di HP, ban renangnya tergantung di sandaran kursi', 'H5, ' + MUSE, 'BAYU NGGAK MINTA ALASAN KE AI', 'Santai, percaya diri'),
  ('Kolom chat digambar ulang, perintahnya diketik, tiga bagian menyala bergantian', A, 'KETIK 3 HAL INI: Buatkan chat izin cuti ke atasanku, paling banyak empat kalimat, sopan. Cuti tanggal 31 Desember. Laporan stok selesai tanggal 30. Yang gantiin Dimas. · tanggal · kerjaan beres · pengganti', 'Tiga potongan, tiap potongan berhenti sebentar'),
  ('Kalimat terakhir diketik dan distabilo', A, '+ SATU KALIMAT LAGI: Jangan tambahin alasan yang nggak aku sebut.', 'Pelan, supaya bisa disalin'),
  ('Nenek berbaju olahraga ungu mengangkat dumbel sambil tertawa', 'H6, ' + MUSE, 'AI BISA NGARANG · NENEKMU: SEHAT WALAFIAT', 'Rahasia dulu, lalu kaget pura-pura'),
  ('Balasan Gemini dari uji di HP-mu, digambar ulang, tiap kalimat diberi nomor 1 sampai 4', A, 'JADINYA 4 KALIMAT · Sopan · Jelas · Tanpa drama · jawaban Gemini 27 Des 2026, digambar ulang', 'Puas'),
  ('Pak Yudi membaca HP dengan alis terangkat, Bayu menunjuk layarnya, dua balon dialog bergantian', 'H7, ' + MUSE, '"Laporan stok siapa yang pegang?" · "Sudah ada di chat, Pak."', 'Suara bos curiga, lalu Bayu tenang'),
  ('Kamera mendekat pelan ke wajah Pak Yudi', 'H7', 'DISETUJUI ATAU NGGAK? · IKUT ATURAN KANTORMU · Pasal 118 ayat (7): diatur di aturan perusahaan', 'Jujur, tidak menjanjikan apa-apa'),
  ('Kamera mundur dari Bayu, ikon kirim menyala', 'H5', 'KIRIM KE TEMAN YANG MAU NANYA BOSNYA · @aikepake', 'Hangat, mengajak'),
  ('Kantor malam, Pak Yudi sendirian memakai ban renang Bayu, mengetik di HP', 'H8, ' + MUSE, 'MALAMNYA...', 'Seperti membuka rahasia'),
  ('Kamera mendekat, balon chat diketik. Kalimatnya sama dengan detik 0', 'H8', 'Bos... tanggal 31 libur, nggak?', 'Persis nada kalimat pertama, menyambung ke awal'),
 ],
 '06': [
  ('Pak Yudi mengangkat dua sobekan kertas di samping wajah sok polosnya, Bu Tini melotot di belakang', 'H1, ' + MUSE, '"NOTANYA SOBEK, BU. BERARTI LUNAS, YA?"', 'Menirukan orang yang sok polos, naik di "lunas, ya"'),
  ('Bu Tini tenang, HP-nya sudah di tangan', 'H2, ' + MUSE, 'BU TINI NGGAK MARAH · SOBEKANNYA DIPUNGUT', 'Datar, bikin curiga'),
  ('Nota contoh dari atas: empat sobekan bergeser ke tempatnya, bingkai kamera, kilatan', A + ', nota contoh', 'DIJEJER, DIFOTO DARI ATAS', 'Tiga gerakan, tiga jeda pendek'),
  ('Serpihan kertas buatan sendiri menyatu di layar gelap', A, 'LAGI RAME: AI NYUSUN KERTAS SOBEK', 'Antusias, seperti habis lihat videonya'),
  ('Dua kartu bersebelahan, kartu Gemini menyala', A, 'GPT-6.3 Astra, untuk ChatGPT Plus ke atas: BERBAYAR · Gemini, bisa terima foto, ada batas pakainya: GRATIS · dicek 27 Des 2026', 'Turun di "berbayar", lega di "gratis"'),
  ('Kolom chat digambar ulang: foto nota menempel, kalimat pertama diketik', A, 'BUKAN MINTA DISUSUN · MINTA ISINYA DISALIN · Salin nota ini jadi daftar: nama barang, jumlah, harga, dan totalnya.', 'Jelas, tekan "disalin jadi daftar"'),
  ('Kamera masuk ke lubang di baris nasi rames', A + ', nota contoh', 'SATU ANGKANYA BOLONG · DI SINI BAHAYANYA', 'Rem mendadak, lalu pelan'),
  ('Di lubang itu angka 60.000 mengetik dirinya sendiri', A, 'KALAU NGGAK DILARANG · AI BISA NEBAK · contoh tebakan, bukan hasil uji', 'Pelan dan serius'),
  ('Angka tebakan berdiri rapi, lalu dicap merah', A, 'ANGKANYA RAPI · KARANGAN! · contoh tebakan, bukan hasil uji', 'Tegas di "karangan"'),
  ('Bu Tini mengangkat telunjuk', 'H4, ' + MUSE, 'BU TINI NAMBAH 1 KALIMAT', 'Naik, mau membagi trik'),
  ('Kolom chat, kalimat kedua diketik dan distabilo', A, 'TAMBAH KALIMAT INI: Yang nggak kebaca, tulis TIDAK TERBACA. Jangan ditebak.', 'Pelan, supaya bisa disalin'),
  ('Daftar dari jawaban Gemini di HP-mu, digambar ulang, empat baris dicentang', A, '4 BARIS KEBACA · Kopi 6 gls 30.000 · Gorengan 12 bj 18.000 · Mi rebus 3 36.000 · Es teh 5 gls 20.000 · jawaban Gemini 27 Des 2026, digambar ulang', 'Cepat seperti mengabsen'),
  ('Satu baris dibesarkan', A, 'NASI RAMES · Jumlah: 4 · Harga: TIDAK TERBACA · NGGAK DITEBAK!', 'Berhenti di "nasi rames", lalu pelan'),
  ('Pak Yudi menunjuk menang, tangan kanannya mengepal di balik punggung, kepalannya dilingkari kuning', 'H3, ' + MUSE, '"TUH KAN, BU." · "NGGAK ADA BUKTINYA!"', 'Sombong, nyaris ketawa'),
  ('Bu Tini mengangkat telunjuk, kalkulator di depannya', 'H4', 'EITS! · TOTALNYA MASIH ADA', 'Bangkit, senyum menang'),
  ('Papan hitung: total, lalu empat baris yang kebaca', A, 'TOTAL 176.000 − YANG KEBACA 104.000 (30.000 + 18.000 + 36.000 + 20.000) · SISANYA ?', 'Pelan, seperti detektif menyusun bukti'),
  ('Sobekan bertulis 72.000 jatuh tepat ke lubang di nota', A + ', nota contoh', 'SISANYA 72.000', 'Turun, puas'),
  ('Kamera mendekat ke kepalan Pak Yudi di balik punggung', 'H3', 'PAK YUDI PELAN-PELAN BUKA GENGGAMANNYA', 'Tahan napas'),
  ('Telapak tangan terbuka, di atasnya sobekan bertulis 72.000 (tulisannya ditempel lewat kode)', 'H5, ' + MUSE, 'DI SITU SOBEKANNYA · 72.000. COCOK!', 'Lepas di angkanya'),
  ('Pak Yudi mencuci menara piring di dapur warung, Bu Tini bersedekap puas', 'H6, ' + MUSE, 'KIRIM KE TEMAN YANG UTANGNYA NYANGKUT · @aikepake', 'Jahil'),
  ('Kembali ke gambar pembuka, bingkai akhirnya sama dengan detik 0', 'H1', '"NOTANYA SOBEK, BU..."', 'Menirukan Pak Yudi lagi, menyambung ke awal'),
 ],
 '07': [
  ('Rani nyaris tertimbun paket, telapak tangannya cuma berisi tiga koin', 'H1, ' + MUSE, '"LAKU 50 BUNGKUS, KOK UNTUNGNYA SEGINI?"', 'Heran, setengah ketawa setengah nangis'),
  ('Rani memamerkan sebungkus keripik', 'H2, ' + MUSE, 'HARGA 20.000 · BAHAN 9.000 · angka contoh', 'Ceria, seperti sedang promosi'),
  ('Kamera mendekat, awan pikiran berisi hitungan', 'H2', '20.000 − 9.000 = 11.000', 'Bangga, terlalu yakin'),
  ('Layar gelap, lembar kalender 1 Des 2026, kartu program', A, 'SEJAK 1 DESEMBER · POTONGAN NAIK · Program Gratis Ongkir XTRA, untuk penjual non-Mall, programnya opsional · TakarLaba dan Flexeet, merujuk artikel resmi Shopee', 'Seperti membawa kabar'),
  ('Dua balok tarif, balok merah tumbuh', A, 'MAKANAN RINGAN · 6% dulu · 9,5% sejak 1 Des 2026 · Ukuran biasa, penjual non-Mall. Mall menyusul 1 Jan 2027.', 'Pelan di dua angkanya'),
  ('Rani baru sadar gulungan lakban melingkar di lengannya', 'H3, ' + MUSE, 'PLASTIK? · LAKBAN? · BIAYA ADMIN? · NGGAK PERNAH KEHITUNG', 'Tiga pertanyaan makin cepat, lalu lemas'),
  ('Rani duduk tegak seperti diwawancara, HP di tripod kecil', 'H4, ' + MUSE, 'RANI BUKA GEMINI · "Untungku berapa?" (dicoret)', 'Bikin penasaran'),
  ('Kamera mendekat ke HP', 'H4', 'DIA SURUH AI YANG NANYA!', 'Titik balik, paling bersemangat'),
  ('Kolom chat digambar ulang, perintahnya diketik', A, 'KETIK INI: Aku jualan keripik online, harganya Rp20.000 sebungkus. Tanyai aku satu per satu sampai semua biaya jualanku ketemu. Jangan hitung dulu.', 'Pelan, supaya bisa disalin'),
  ('Dua pertanyaan Gemini dari uji di HP-mu, diringkas dan digambar ulang. Yang pertama dijawab, yang kedua belum', A, 'Berapa biaya bahan baku atau harga modal per bungkus? 9.000 · Bagaimana dengan kardus luar, bubble wrap, lakban, dan kertas resi? Hmm... · MULAI MIKIR · pertanyaan Gemini 27 Des 2026, diringkas · jawaban contoh', 'Tanya jawab cepat'),
  ('Rani bingung, telunjuk di bibir, balon pertanyaan ketiga', 'H5, ' + MUSE, 'Biaya gas elpiji, listrik, dan penyusutan alat sudah termasuk? · DIEM.', 'Senyap di "diem"'),
  ('Kartu "Potongan toko" berisi tebakan tulisan tangan yang dicoret', A, 'POTONGAN TOKO · JANGAN DIKIRA-KIRA! · contoh', 'Tegas, seperti menahan tangan teman'),
  ('Kartu jawaban AI "6%" dicap', A, 'ANGKA DARI AI? JANGAN · 6% · TARIF LAMA · Tarifnya ganti 1 Des 2026. Angka lama masih banyak beredar. · contoh jawaban usang, bukan hasil uji', 'Tegas'),
  ('Kartu rincian satu pesanan, tiga baris potongan menyala bergantian', A, 'BUKA RINCIAN PESANAN · Biaya admin 10% 2.000 · Gratis Ongkir XTRA 9,5% 1.900 · Biaya proses pesanan 1.250 · contoh rincian, bukan tampilan asli aplikasi', 'Jelas, langkah demi langkah'),
  ('Harga jual dipotong baris demi baris, angka sisa turun dari 11.000', A, '20.000 − 9.000 − 2.000 − 2.000 − 1.900 − 1.250 · SISA 3.850 · hitungan contoh, 1 pesanan 1 bungkus', 'Jeda panjang setelah "hasilnya"'),
  ('Angka 3.850 besar, dua cap jatuh', A, 'SISA PER BUNGKUS 3.850 · BELUM GAS · BELUM TENAGA', 'Kaget sendiri'),
  ('Rani menekan kalkulator, buku catatannya terbuka', 'H6, ' + MUSE, 'JUMLAHIN ULANG PAKAI KALKULATOR · BARU PUTUSIN HARGANYA', 'Tenang, sudah pegang kendali'),
  ('Kamera mundur pelan, ikon simpan jatuh', 'H6', 'SIMPAN VIDEO INI · COBA KE BARANG TERLARISMU · @aikepake', 'Hangat, mengajak'),
  ('Kembali ke gambar pembuka, bingkai akhirnya sama dengan detik 0', 'H1', 'YANG PALING LAKU... BELUM TENTU PALING UNTUNG', 'Pelan, biar nempel. Menyambung ke awal'),
 ]}
SLUG = {'05': 'aikepake-05-chat-izin-cuti-31-desember-ai', '06': 'aikepake-06-nota-utang-sobek-dibaca-ai', '07': 'aikepake-07-untung-jualan-online-ditanya-ai'}
BIAYA = 'Biaya nyata untuk tiga video: **9,5 kredit Higgsfield** (38 gambar Muse 2K, batas 14) dan **1.760 kredit ElevenLabs** (582 untuk 05, 533 + 68 untuk 06, 577 untuk 07, batas 2.600). Satu rekaman utuh per video. Di video 06 satu kalimat direkam ulang lalu disambung.'
CATATAN = {
 '05': 'Yang beda dari storyboard awal: 19 adegan jadi 20 shot, karena kalimat Pak Yudi dipecah dua supaya tiap shot tidak lewat 6 detik. Balasan Gemini di shot 15 disalin dari uji di HP-mu.',
 '06': 'Yang beda dari storyboard awal: 18 adegan jadi 21 shot. Kalimat panjang dipecah, dan daftar dari Gemini dibagi dua: empat baris yang kebaca, lalu baris nasi rames. Angka 60.000 di shot 8 dan 9 adalah contoh tebakan buatan dan ditulis begitu di layar, karena di uji HP-mu Gemini tidak menebak.',
 '07': 'Yang beda dari storyboard awal: 17 adegan jadi 19 shot, dan **baris 7 serta 8 naskah diubah** setelah uji di HP-mu. Gemini ternyata tidak pernah menanyakan potongan toko, jadi videonya tidak lagi bilang begitu. Pertanyaan yang tampil (bahan, kardus dan lakban, gas) diambil dari jawaban Gemini-mu, dan potongan toko jadi langkah yang ditambahkan penonton sendiri. Rincian pesanan di shot 14 adalah contoh buatan, bukan tampilan asli aplikasi, karena aplikasi penjualnya tidak bisa saya buka.'}
CEK = {
 '05': 'Pengenal ucapan membaca semua kata sesuai naskah. Saya tidak bisa mendengar langsung, jadi tolong dengarkan sekali, terutama "AI" di sekitar 0:32 dan 0:42.',
 '06': 'Kalimat "Kalau nggak dilarang, AI bisa nebak" (0:26) direkam ulang karena "AI" terdengar "e-a", lalu disambung ke rekaman utama. Pengenal ucapan masih ragu di 0:10, 0:27, 0:44, dan 0:50. Dari ukuran bunyinya itu salah dengar mesin, tapi saya tidak bisa mendengar langsung. Tolong dengarkan empat titik itu.',
 '07': 'Pengenal ucapan membaca semua kata sesuai naskah. "Shopee" ada di sekitar 0:15, "AI" di 0:29 dan 0:48. Saya tidak bisa mendengar langsung, jadi tolong dengarkan sekali.'}
GEMINI = 'Di tangkapan layarmu tertulis "Gemini Helium". Saya tidak tahu itu paket gratis atau berbayar, jadi di layar hanya ditulis tanggal ujinya.'
UJI = {
 '05': f"""### Hasil uji di HP-mu (27 Des 2026, antara 09.36 dan 09.45 WIB, aplikasi Gemini)
Gemini membalas **empat kalimat** dan **tidak menambahkan alasan** yang tidak ditulis. Balasannya dipakai di shot 15, digambar ulang tanpa nama dan foto. {GEMINI}
""",
 '06': f"""### Hasil uji di HP-mu (27 Des 2026, antara 09.36 dan 09.45 WIB, aplikasi Gemini)
Gemini menyalin empat baris dengan benar (Kopi 6 gls 30.000, Gorengan 12 bj 18.000, Mi rebus 3 36.000, Es teh 5 gls 20.000), menulis **Harga: TIDAK TERBACA** untuk nasi rames (jumlah 4), dan total 176.000. Tidak ada angka yang ditebak. Dipakai di shot 12 dan 13, digambar ulang. {GEMINI} Kalimat "Gemini yang gratis" bersandar pada keterangan resminya bahwa versi gratis menerima foto, bukan pada uji di akun gratis.
""",
 '07': f"""### Hasil uji di HP-mu (27 Des 2026, antara 09.36 dan 09.45 WIB, aplikasi Gemini)
Gemini bertanya satu per satu. Pertanyaan pertama soal bahan baku, lalu kemasan (kardus luar, bubble wrap, lakban, kertas resi), gas, listrik dan penyusutan alat, promosi dan affiliate, serta biaya tak terduga. **Potongan toko tidak pernah ditanyakan.** Karena itu baris 7 dan 8 naskah diubah, lihat Shot list final. {GEMINI}
"""}
SAMPUL = {
 '05': ('- Judul sampul: **"TANGGAL 31 LIBUR, NGGAK?"** di gaya A, **NANYA LIBUR? AJUKAN CUTI!** di gaya B.',
        '- Sampul gaya A: Bayu dengan ban renang di depan Pak Yudi (H1), cap merah "KERJA!". Sampul gaya B: lembar kalender Desember 2026 dengan 31 dilingkari, kupon cuti, dan tulisan tangan "tanggal 31 masih kerja!".'),
 '06': ('- Judul sampul: **"NOTANYA SOBEK, UTANG LUNAS?"** di gaya A dan B.',
        '- Sampul gaya A: Pak Yudi mengangkat dua sobekan, judulnya di spanduk kosong (H1). Sampul gaya B: nota contoh yang sobek di meja kayu, lubangnya dilingkari merah, cap "TIDAK TERBACA".'),
 '07': ('- Judul sampul: **"LAKU 50 BUNGKUS, UNTUNG SEGINI?"** di gaya A dan B.',
        '- Sampul gaya A: Rani tertimbun paket dengan tiga koin (H1). Sampul gaya B: struk hitungan contoh, sisa 3.850 dilingkari.')}
KATA = {'05': '153', '06': '146', '07': '152'}
VO07 = [
 ('[dramatic] Bahan? Gampang. Kemasan? Mulai mikir. Potongan toko? Nah... diem.',
  '[dramatic] Bahan? Gampang. Kardus sama lakban? Mulai mikir. Gas? Nah... diem.'),
 ('[excited] Yang ini jangan dikira-kira, jangan percaya angka dari AI juga.',
  '[excited] Terus potongan toko. Yang ini jangan dikira-kira, jangan percaya angka dari AI juga.')]


def jam(x):
    return f'{int(x // 60)}:{x % 60:04.1f}'.replace('.', ',')


def ganti(s, pola, baru):
    s, n = re.subn(pola, lambda m: baru, s, count=1)
    assert n == 1, pola
    return s


def main():
    ep, info, words, dur = sys.argv[1], json.load(open(sys.argv[2]))['scenes'], json.load(open(sys.argv[3]))['words'], float(sys.argv[4])
    meta, slug = META[ep], SLUG[ep]
    assert len(info) == len(meta), (len(info), len(meta))
    rows = ['| # | Waktu | VO | Arahan suara | Visual | Sumber gambar | Teks layar |', '|---|---|---|---|---|---|---|']
    pakai = 0
    for i, (s, m) in enumerate(zip(info, meta), 1):
        ws = [w['w'] for w in words if s['t0'] - .02 <= w['s'] < (s['t1'] if i < len(meta) else 1e9) - .02]
        pakai += len(ws)
        akhir = s['t1'] if i < len(meta) else dur
        rows.append(f"| {i} | {jam(s['t0'])}–{jam(akhir)} | {' '.join(ws)} | {m[3]} | {m[0]} | {m[1]} | {m[2]} |")
    assert pakai == len(words), (pakai, len(words))
    repo = pathlib.Path(__file__).resolve().parents[2]
    p = repo / f'{slug}.md'
    s = p.read_text().split('\n## Shot list final')[0].rstrip() + '\n'
    d = f'{dur:.1f}'.replace('.', ',')
    if 'naskah menunggu persetujuanmu' in s:
        s = ganti(s, r'Durasi: perkiraan \*\*[^*]*\*\*', f'Durasi: **{d} detik**')
        s = ganti(s, r'\nStatus: .*', '\nStatus: **video, subtitle, dan sampul A/B selesai 27 Des 2026, menunggu cek akhirmu.** Naskah dan biaya kamu setujui 27 Des 09.53 WIB. Belum ada yang diunggah.')
        if ep == '07':
            for a, b in VO07:
                assert s.count(a) == 1, a
                s = s.replace(a, b)
        tambah = ' Baris 7 dan 8 diubah setelah uji di HP-mu, lihat Shot list final.' if ep == '07' else ''
        s = ganti(s, r'\*\*1\d\d kata\*\*, perkiraan \d+ detik\.', f'**{KATA[ep]} kata**, hasil rekamannya {d} detik.{tambah}')
        s = ganti(s, r'Detiknya perkiraan\. Versi yang sama persis dengan video ditulis setelah suaranya jadi\.', 'Ini storyboard yang kamu setujui, detiknya masih perkiraan. Versi yang sama persis dengan video ada di bagian **Shot list final** paling bawah.')
        a, b = s.find('### Uji di HP-mu'), s.find('Sebelum diunggah, cek:')
        assert 0 < a < b
        s = s[:a] + UJI[ep] + '\n' + s[b:]
        s = ganti(s, r'- Judul sampul: .*', SAMPUL[ep][0])
        s = ganti(s, r'- Sampul gaya A: .*', SAMPUL[ep][1])
        s = ganti(s, r'\| Yang dibayar \| Perkiraan \|', '| Yang dibayar | Perkiraan awal (angka nyatanya di Shot list final) |')
    s += f"""
## Shot list final

Sesuai video jadi ({d} detik). {CATATAN[ep]}

{chr(10).join(rows)}

**Cek pengucapan:** {CEK[ep]}

**{BIAYA.split(':')[0]}:**{BIAYA.split(':', 1)[1]}

**Berkas:** `video/{slug}.mp4` dan `.srt`, `sampul/flyer-carousel/aikepake-{ep}-A.png` dan `-B.png`, gambar adegan di `higgsfield/aikepake-{ep}/`, lembar tokoh di `tokoh/`.
"""
    p.write_text(s)
    pathlib.Path(f'/mnt/project-files/naskah/{slug}.md').write_text(s)
    print(slug, len(s), pakai, 'kata')


main()
