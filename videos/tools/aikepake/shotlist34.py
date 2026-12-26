"""Shot list final untuk aikepake-03 dan 04, ditulis ke naskah di repo dan folder proyek.
Pakai: python3 shotlist34.py EP INFO.json WORDS.json DURASI_DETIK"""
import json
import pathlib
import re
import sys

MUSE = 'Muse Image 2.0'
A = 'Animasi'
META = {
 '03': [
  ('Tangan HRD menyodorkan pulpen, telapak satunya menutupi kontrak. Bayu melirik', 'H1, ' + MUSE, '"ISINYA SAMA, KOK!"', 'Menirukan HRD yang santai, senyum'),
  ('Cap jatuh, lalu kamera masuk ke telapak yang menutupi kertas', 'H1', 'EH, JANGAN DULU · ATURANNYA BARU GANTI · UU 27/2026, berlaku 28 Oktober 2026', 'Rem mendadak di "eh", lalu serius'),
  ('Kartu komentar digambar ulang, kalimatnya utuh', A, 'CERITA DI KOLOM KOMENTAR · komentar asli, nama disamarkan', 'Turun, seperti cerita ke teman'),
  ('Kartu didekatkan, empat kata distabilo satu per satu', A, '"...tidak mendapatkan kompensasi apapun..."', 'Pelan, tekan "apa pun"'),
  ('Bayu memegang pulpen di atas kertas', 'H2, ' + MUSE, 'MAU TANDA TANGAN LAGI', 'Pelan, agak miris'),
  ('Kartu pasal, cap besar jatuh', A, 'UU 27/2026, Pasal 88 ayat (1) · WAJIB DIBAYAR · Usaha mikro dan kecil: besarnya sesuai kesepakatan', 'Tegas, tekan "wajib"'),
  ('Malam di kamar kos, Bayu memegang kepala', 'H3, ' + MUSE, 'NANYA HRD? SUNGKAN · BACA SENDIRI? PUSING', 'Capek, dua kalimat pendek'),
  ('Kamera dekat ke HP yang menyala di meja', 'H3', 'TANYA AI? BOLEH · TAPI ADA JEBAKANNYA!', 'Naik semangat, berhenti sebelum "tapi"'),
  ('Dua artikel di web yang bertentangan, digambar ulang', A, 'AI BISA PAKAI ATURAN LAMA · 5 tahun (7 November 2026) · 4 tahun (4 Desember 2026) · nama disamarkan', 'Pelan, seperti membuka rahasia'),
  ('Lima kotak tahun dicoret, lalu tersusun 2 + 1 + 1', A, 'DULU: 5 TAHUN · SEKARANG: 4 TAHUN · Diuji 26 Des 2026: Gemini sudah benar, 4 tahun. Tetap cek sendiri.', 'Jeda di titik-titik, tekan "empat"'),
  ('Kolom chat, lalu kontrak dan PDF undang-undang masuk', A + ', kontrak contoh', 'JANGAN CUMA NANYA · KASIH BAHANNYA', 'Titik balik, tenang dan yakin'),
  ('Tangan menempelkan tiga sticky note di kertas', 'H4, ' + MUSE + ', tulisannya lewat kode', '1. TUTUP DATA PRIBADI · nama · NIK · gaji', 'Jelas, tiap data berhenti sebentar'),
  ('Bayu memotret kontrak yang sudah ditutup', 'H5, ' + MUSE, 'BARU FOTO KONTRAKNYA', 'Jelas'),
  ('Alamat situs diketik, PDF muncul, tombol unduh ditekan', A, '2. UNDUH PDF UU-NYA · jdih.kemnaker.go.id · 2026uu027.pdf', 'Santai, seperti menemani'),
  ('Dua lampiran masuk ke kolom chat', A, '3. KIRIM DUA-DUANYA · Gemini · ChatGPT · Versi gratis bisa, jatah unggahnya terbatas', 'Tempo naik, jeda setelah "ketik"'),
  ('Pertanyaan diketik sama persis dengan suara', A, 'KETIK INI: Bagian mana di kontrakku yang nggak cocok sama undang-undang ini? Kutip pasalnya.', 'Pelan, supaya bisa disalin'),
  ('Tiga temuan dari jawaban Gemini di HP-mu, nomor pasalnya dilingkari', A, 'YANG NGGAK COCOK: 3 · Pasal 82 (2) · Pasal 86 (1) · Pasal 88 (1) · jawaban Gemini 26 Des 2026, diringkas', 'Serius'),
  ('Bayu mencocokkan kertas dengan layar HP', 'H6, ' + MUSE, 'COCOKKAN SENDIRI · AI BISA SALAH KUTIP', 'Serius, ini batas alatnya'),
  ('Bayu bertanya sopan ke HRD sambil menunjuk satu baris', 'H7, ' + MUSE, 'TANYA BAIK-BAIK SEBELUM TANDA TANGAN · Bisa juga tanya ke Dinas Tenaga Kerja', 'Hangat, jangan mengajak ribut'),
  ('Kamera mundur dari kertas', 'H2', 'KIRIM KE TEMANMU YANG MASIH KONTRAK · @aikepake', 'Senyum, mengajak'),
  ('Kembali ke gambar pembuka, bingkai akhirnya sama dengan detik 0', 'H1', '"ISINYA SAMA, KOK!"', 'Menirukan HRD lagi, jahil'),
 ],
 '04': [
  ('Menara map di meja, Nadia melotot, Pak Yudi menunjuk pergelangan tangannya', 'H1, ' + MUSE, '"300 KARYAWAN. SORE INI, YA!"', 'Menirukan bos yang buru-buru'),
  ('Nadia nyengir di depan laptop', 'H2, ' + MUSE, 'GAMPANG, KATANYA', 'Santai, agak jahil'),
  ('Kartu komentar distabilo, angka suka berjalan sampai 205', A, 'komentar asli, nama disamarkan · 205 suka', 'Tiga potongan pendek, lalu kagum'),
  ('Nadia menarik tangannya dari laptop', 'H3, ' + MUSE, 'EITS, TAHAN!', 'Rem mendadak'),
  ('Tabel contoh, tiga kolomnya ditutup balok merah', A, 'DATA ORANG SEKANTOR · NIK · GAJI · NO. HP · data contoh', 'Serius'),
  ('Kartu dari Pusat Privasi Gemini', A, 'JANGAN MASUKKAN INFO RAHASIA · Sebagian chat dibaca peninjau manusia · diperbarui 14 Desember 2026', 'Seperti membawa kabar'),
  ('Tabel 300 baris bergulir, satu baris berkedip merah lalu hilang', A, 'KALAU 1 BARIS SALAH? · YANG SALAH YANG MANA?', 'Heran, pelan di "dari mana"'),
  ('Dua permintaan ke AI, satu disilang dan satu dicentang', A, 'JANGAN SURUH NGITUNG · MINTA RUMUSNYA!', 'Titik balik, paling bersemangat'),
  ('Nadia mengetik dengan tenang', 'H4, ' + MUSE, 'TANPA KIRIM FILE · KETIK AJA · Gemini versi gratis cukup', 'Lega, jeda setelah "ketik aja"'),
  ('Lembar Excel, kolom B menyala hijau', A, 'KOLOM B: TANGGAL MASUK · Tanggalmu di kolom lain? Ganti hurufnya.', 'Jelas'),
  ('Pertanyaan diketik sama persis dengan suara', A, 'KETIK INI: Kolom B isinya tanggal masuk. Buatkan rumus Excel buat masa kerja sampai hari ini, hitung tahun yang sudah genap.', 'Pelan, supaya bisa disalin'),
  ('Rumus dari Gemini disalin, masuk ke C2, lalu ditarik turun', A, '=DATEDIF(B2, TODAY(), "Y") · Muncul error? Ganti koma jadi titik koma.', 'Tiap langkah berhenti sebentar'),
  ('Kolom C terisi sampai baris 301', A, '300 BARIS · BERES!', 'Puas'),
  ('Nadia mengintip lewat kaca pembesar', 'H5, ' + MUSE, 'JANGAN LANGSUNG SETOR', 'Berhenti di "tapi"'),
  ('Satu baris dilingkari merah', A, 'CEK BARIS INI DULU · hari ini 28 Des 2026 · genap 5 tahun 29 Des 2026', 'Seperti detektif'),
  ('Dua hitungan dibandingkan', A, '2026 − 2021 = 5 (silang) · yang sudah genap: 4 tahun (centang)', 'Tekan "lima", jeda, lalu "empat"'),
  ('Balasan ke AI diketik', A, 'KELUARNYA 5? · BALAS INI: Dia belum genap, perbaiki rumusnya.', 'Ringan, seperti menegur teman'),
  ('Nadia menyerahkan hasilnya, Pak Yudi melongo, mejanya kosong', 'H6, ' + MUSE, 'HASILNYA 4? BARU SETOR', 'Bangga, pendek'),
  ('Kamera mundur, ikon simpan jatuh', 'H4', 'SIMPAN BUAT HARI SENIN · @aikepake', 'Senyum'),
  ('Kembali ke gambar pembuka, bingkai akhirnya sama dengan detik 0', 'H1', '"SORE INI, YA!"', 'Menirukan bos lagi'),
 ]}
SLUG = {'03': 'aikepake-03-kontrak-kerja-cek-pakai-ai', '04': 'aikepake-04-rumus-excel-masa-kerja-ai'}
BIAYA = 'Biaya nyata untuk dua video: **9,5 kredit Higgsfield** (38 gambar Muse 2K, batas 14) dan **1.148 kredit ElevenLabs** (601 untuk 03, 547 untuk 04, batas 2.500). Satu rekaman utuh per video, tanpa rekam ulang.'
CATATAN = {
 '03': 'Yang beda dari storyboard awal: 19 adegan dipecah jadi 21 shot. Di uji HP-mu, Gemini ternyata sudah menjawab benar (4 tahun), jadi adegan 9 tidak menampilkan jawaban Gemini yang salah. Isinya dua artikel web yang memang bertentangan, dan adegan 10 menulis terang-terangan bahwa Gemini sudah benar.',
 '04': 'Yang beda dari storyboard awal: 18 adegan jadi 20 shot. Ada satu shot tambahan yang menunjukkan kolom B, karena istilah itu ternyata membingungkan. Rumus di layar disalin dari jawaban Gemini di HP-mu dan sama dengan rumus yang saya uji di 500 baris.'}
CEK = {
 '03': 'Pengenal ucapan membaca semua kata sesuai naskah. "AI" di tiga tempat diukur bunyi vokalnya dan bergerak dari "e" ke "i", lalu dari "a" ke "i". Kemnaker terdengar "kem-na-ker". Saya tidak bisa mendengar langsung, jadi tolong dengarkan sekali.',
 '04': 'Pengenal ucapan membaca semua kata sesuai naskah. "AI" di tiga tempat terukur ei-ai. Saya tidak bisa mendengar langsung, jadi tolong dengarkan sekali.'}
UJI = {
 '03': """### Hasil uji di HP-mu (26 Des 2026, aplikasi Gemini)
| Uji | Jawaban Gemini | Dipakai di |
|---|---|---|
| "Kontrak kerja PKWT maksimal berapa tahun?" (11.33 WIB) | **Benar.** 4 tahun menurut UU 27/2026 Pasal 82 ayat 2, dan Gemini menyebut aturan lama 5 tahun | Adegan 10, ditulis apa adanya |
| PDF UU 27/2026 + kontrak contoh (11.38 WIB) | **Menemukan ketiga kejanggalan** yang saya tanam: 3 tahun (Pasal 82 ayat 2), masa percobaan (Pasal 86 ayat 1), tanpa kompensasi (Pasal 88 ayat 1). Kutipannya cocok dengan PDF resmi | Adegan 17, diringkas dan digambar ulang |
""",
 '04': """### Hasil uji di HP-mu (26 Des 2026, 11.42 WIB, aplikasi Gemini)
Gemini memberi `=DATEDIF(B2, TODAY(), "Y")`, sama dengan rumus yang saya uji di 500 baris data buatan. Gemini juga menyebut versi titik koma `=DATEDIF(B2; TODAY(); "Y")` untuk pengaturan Indonesia. Dipakai di adegan 12, digambar ulang.
"""}


def jam(x):
    return f'{int(x // 60)}:{x % 60:04.1f}'.replace('.', ',')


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
    s = re.sub(r'Durasi: \*\*[^*]*\*\*', f'Durasi: **{d} detik**', s, count=1)
    s = re.sub(r'\nStatus: .*', '\nStatus: **video, subtitle, dan sampul A/B selesai 26 Des 2026, menunggu cek akhirmu.** Naskah, tokoh baru, dan biaya kamu setujui 26 Des 11.43 WIB. Belum ada yang diunggah.', s, count=1)
    s = re.sub(r'(\*\*15\d kata\*\*), perkiraan \d+ detik[^\n]*', rf'\1, hasil rekamannya {d} detik.', s, count=1)
    s = s.replace('Detiknya perkiraan dari jumlah kata. Angka pastinya ditulis ulang setelah suara direkam.', 'Ini storyboard yang kamu setujui, detiknya masih perkiraan. Versi yang sama persis dengan video ada di bagian **Shot list final** paling bawah.')
    a, b = s.find('**Satu uji di HP-mu'), s.find('Sebelum diunggah, cek:')
    if a > 0:
        s = s[:a] + UJI[ep] + '\n' + s[b:]
    if ep == '03':
        s = s.replace('**Jawaban Gemini-nya sendiri belum diuji**, lihat bagian 12', 'Di uji 26 Des, **Gemini sendiri sudah menjawab benar**, dan itu ditulis di layar. VO memakai kata "bisa"')
        s = s.replace('Layar chat digambar ulang. Pertanyaan "kontrak PKWT maksimal berapa tahun?" lalu jawaban asli dari uji di HP-mu', 'Dua artikel web yang bertentangan (5 dan 4 tahun), digambar ulang, nama situs disamarkan')
        s = s.replace('lembar kontrak dengan stabilo merah dan sticky note bertulisan "ISINYA SAMA?".', 'lembar kontrak dengan stabilo merah dan sticky note "isinya sama, kok!", judulnya "TANDA TANGAN? JANGAN DULU!".')
    else:
        s = s.replace('Sampul gaya A: Nadia mengintip dari balik menara map (H1).', 'Sampul gaya A: Nadia mengintip dari balik menara map, Pak Yudi menunjuk pergelangan tangannya (H1).')
    s = s.replace('| Yang dibayar | Perkiraan |', '| Yang dibayar | Perkiraan awal (angka nyatanya di Shot list final) |')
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
