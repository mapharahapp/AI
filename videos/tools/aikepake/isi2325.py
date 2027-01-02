# Isi naskah @aikepake 23, 24, 25 (2 Jan 2027).
from isi1113 import IG, TT, SALAH, LABEL
from isi1719 import GEM, GIMG
SEOX = 'belum ada angkanya (kredit vidIQ tinggal 1, disimpan untuk review Senin)'
GBP = '[Bantuan Google Profil Bisnis](https://support.google.com/business/answer/3474122?hl=id)'
BRL = '[BrightLocal, 11 Feb 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)'
BIM = '[Bank Indonesia, Cerita BI, Okt 2026](https://www.bi.go.id/id/publikasi/ruang-media/cerita-bi/Pages/mdr-QRIS.aspx)'
BIS = '[The Stance, 26 Agu 2026](https://thestance.id/bank-indonesia-tak-ada-biaya-admin-transaksi-qris-pemungut-bisa-kena-sanksi)'
GPL = '[Bantuan Google Play](https://support.google.com/googleplay/answer/7018481?hl=id&co=GENIE.Platform%3DAndroid)'
GPV = '[Bantuan Google Play, verifikasi pembelian](https://support.google.com/googleplay/answer/1626831?hl=id)'
GSRC = '[Bantuan Gemini](https://support.google.com/gemini/answer/14143489?hl=id&co=GENIE.Platform%3DAndroid)'

E23 = dict(
 no='23', file='aikepake-23-balas-ulasan-bintang-satu-ai',
 judul='Bintang Satu, Ayamnya Dikit?! Ini Kan Udah Tinggal Tulang!',
 kelompok='Kerja dan jualan (membalas ulasan buruk)',
 jam='07.00–08.00', kenapa_jam='Minggu pagi, waktu pedagang makanan buka toko dan baca ulasan yang masuk semalam.',
 masalah='Dapat ulasan bintang satu yang nggak adil, penjual membalas sambil marah. Padahal balasannya dibaca semua calon pembeli.',
 solusi='Solusinya **minta Gemini menulis balasan dengan empat batas**: maksimal tiga kalimat, sopan, jangan minta maaf untuk yang bukan salahmu, dan jangan janji gratisan. Lalu masukkan faktanya.',
 skor='9', skor_catatan='Perkiraan saya, bukan jaminan. Empat video bertema pembeli yang protesnya aneh meledak sejak Oktober, satu di antaranya 3,4 juta tayangan. Saya tahan di 9 karena temanya lucu untuk semua orang, tapi perintahnya paling kepakai buat yang jualan.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Kartu ulasan bintang satu memenuhi layar, fotonya kotak nasi yang tinggal tulang'),
  ('Ada dua orang yang berselisih?', 'Ya. Bu Erna lawan Rani, dan Bu Tini yang sudah siap ngamuk'),
  ('Ada barang yang bikin ragu "ini bener nggak?"', 'Ya. Katanya ayamnya dikit, tapi ayamnya sudah habis dimakan'),
  ('Cermin yang dialami penonton hari itu', 'Penjual kesal baca ulasan. Pembeli pernah lihat ulasan ngawur'),
  ('Kenapa disimpan?', 'Satu perintah buat membalas ulasan apa pun'),
  ('Segar?', 'Video rujukannya 14 Desember dan 25 November 2026'),
  ('Sudah dibahas kreator Indonesia?', 'Keluhannya sudah ramai. Yang belum saya temukan: cara membalasnya supaya calon pembeli tetap percaya'),
 ],
 perlu_tahu='**Bu Erna ganti baju.** Blus ungunya sudah dipakai sejak video 12. Sekarang blusnya biru tua mengilap dan celananya putih. Kacamata hitam di kepala, gelang emas, dan tas emasnya tetap.',
 rujukan=[
  (IG('jessicaha.92', 'DfRgxQThumT', '3 Nov'), '**3,4 juta tayangan**, 852,6 kali biasanya', 'Protes pembeli yang nggak masuk akal dibuka dari buktinya'),
  (TT('helmpalumurah', '7699391762669866258', '23 Okt'), '**859,9 ribu tayangan**, 64,7 kali biasanya', 'Kalimat capek seorang penjual: "Lagi lagi bintang satu deh"'),
  (IG('intanandrianaaa', 'Dg6_Tptz6o3', '14 Des'), '**226,4 ribu tayangan**, 51,8 kali biasanya', 'Cuma tangkapan layar keluhan yang diam, tapi isinya bikin orang mau berkomentar'),
  (IG('aaaaamirahumairaaaaa', 'DgKHMuIBlHH', '25 Nov'), '**116,4 ribu tayangan**, 21 kali biasanya', 'Barangnya dimakan habis, lalu minta uang kembali'),
 ],
 bedah=[
  ('Emosi', 'geli, lalu gemas, lalu puas karena jawabannya kalem tapi kena.'),
  ('Rasa penasaran', 'jadinya dibalas apa? Dan Bu Erna baca nggak?'),
  ('Tiga kejutan', 'foto yang isinya tulang, AI yang malah minta maaf dan nawarin gratis, lalu Bu Erna pesan lagi.'),
  ('Alasan disimpan', 'perintahnya tinggal disalin, ganti faktanya saja.'),
  ('Celah yang kita isi', 'video lain berhenti di curhat. Kita lanjut sampai balasan yang bisa ditempel.'),
 ],
 komentar=[
  ('"Apa salahku bukannya udah jelas yaa gambar mini gitu kurang mini apa sih" (tulisan penjual di keterangan video)', '–'),
  ('"barang di makan habis tapi ajukan kembalian dana" (tulisan penjual di keterangan video)', '–'),
  ('Kolom komentarnya tidak sempat saya buka. Kredit vidIQ hari ini habis untuk pencarian videonya, jadi saya tidak mengarangnya', '–'),
 ],
 fakta=[
  ('Balasan ulasan bisa dibaca semua orang', GBP + ': "Balasan Anda bersifat publik"'),
  ('Balasan sebaiknya singkat dan sopan', GBP + ': "Pastikan balasan Anda jelas, bermanfaat, dan sopan", dan balasan panjang susah dipahami'),
  ('Jangan menawarkan promo atau gratisan di balasan', GBP + ': "Anda tidak perlu lagi menawarkan promo atau promosi"'),
  ('Jangan minta maaf untuk yang bukan salahmu, tapi akui kalau memang salah', GBP + ': akui kesalahan, tetapi jangan bertanggung jawab atas hal di luar kendali, dan minta maaf jika perlu'),
  ('Gemini gratis bisa dipakai', GEM),
  ('Jawaban pertama Gemini minta maaf panjang dan menawarkan ganti gratis', '**Belum diuji di HP.** Di video diberi label "contoh jawaban, bisa beda di HP kamu". Kalimat VO-nya saya buat "bisa kebablasan", jadi tetap benar walau jawaban di HP-mu lebih pendek'),
 ],
 buang=[
  ('"Separuh pembeli malas ke toko yang balasannya template."', 'Angkanya ada (' + BRL + ', 50%), tapi yang ditanya 1.002 orang Amerika. Saya simpan untuk jawaban komentar saja.'),
  ('"Ulasan nggak adil bisa dihapus."', 'Google hanya menghapus ulasan yang melanggar aturan. Tidak setuju dengan isinya bukan alasan.'),
  ('"Rajin membalas menaikkan rating."', 'Penelitiannya ada, tapi khusus hotel di TripAdvisor tahun 2017.'),
  ('Menyebut nama aplikasi pesan makanan.', 'Tombol dan aturannya beda-beda, dan saya belum mengujinya.'),
 ],
 hook=[
  ('Bintang satu, ayamnya dikit?! Ini kan udah tinggal tulang!', '9 kata. Buktinya memenuhi layar, penonton langsung tahu siapa yang aneh'),
  ('Dapat bintang satu, kamu balas pakai emosi atau diam?', 'Tentang penonton, dua-duanya terasa salah'),
  ('Balasanmu dibaca calon pembeli. Yakin mau ngegas?', 'Tentang penonton, taruhannya jelas'),
  ('Ayamnya habis, bintangnya satu.', 'Pendek, kurang marahnya'),
  ('Nasinya habis, baru bilang porsinya kurang.', 'Lucu, tapi buktinya belum kelihatan'),
  ('Ulasan paling jujur: fotonya tulang semua.', 'Menyindir, pelan'),
  ('Situ makan ayam apa makan kotaknya sekalian?!', 'Dipakai di tengah cerita, lebih lucu di sana'),
  ('Jangan balas ulasan bintang satu sebelum nonton ini.', 'Terdengar seperti iklan'),
  ('Cara balas ulasan bintang satu pakai AI.', 'Kata kuncinya dapat, ceritanya hilang'),
  ('Pembeli itu nggak bohong. Ayamnya emang tinggal dikit.', 'Jahil, cocok untuk versi lanjutan'),
 ],
 alur=[
  ('Hook', '1–2', 'Kartu ulasan bintang satu, fotonya tulang'),
  ('Latar belakang', '3–5', 'Bu Erna makan sampai habis, Bu Tini ngetik marah, Rani merebut HP-nya'),
  ('Permasalahan', '6–9', 'Balasan dibaca semua calon pembeli, tapi balasan AI malah minta maaf'),
  ('Solusi', '10–17', 'Perintah dengan empat batas, hasilnya tiga kalimat yang kalem'),
  ('CTA dan akhir', '18–20', 'Simpan perintahnya, Bu Erna pesan lagi, HP Rani bunyi, kembali ke awal'),
 ],
 vo=[
  '[shocked] Bintang satu, ayamnya dikit?! Ini kan udah tinggal tulang!',
  '[dramatic] Nasinya habis, ayamnya habis, terus yang difoto tulangnya.',
  '[excited] Bu Tini langsung ngetik: situ makan ayam apa makan kotaknya sekalian?! [curious] Untung HP-nya keburu direbut Rani.',
  '[dramatic] Soalnya balasan itu dibaca semua orang yang lagi mikir mau pesan.',
  '[curious] Akhirnya Rani minta tolong Gemini: balasin ulasan ini. Jadi sih. Tapi AI-nya bisa kebablasan minta maaf, malah nawarin ganti gratis.',
  '[shocked] Lho, yang salah siapa?! Ayamnya kan habis!',
  '[excited] Jadi perintahnya ditambahin: balas maksimal tiga kalimat, yang sopan. Jangan minta maaf kalau aku nggak salah, dan jangan janji gratisan. [curious] Terus kasih faktanya: satu kotak isinya satu potong ayam, sesuai foto menu.',
  '[softly] Nah, balasannya jadi begini: makasih ulasannya, Kak. Satu kotak memang isinya satu potong ayam, kayak di foto menu. Kalau pas dibuka isinya kurang, kirim fotonya ya, nanti kami cek.',
  '[curious] Sopan banget. Tapi yang baca langsung paham.',
  '[dramatic] Kecuali kamu yang salah, ya. Kalau itu, ngaku aja terus minta maaf.',
  '[excited] Simpan perintahnya, buat jaga-jaga kalau dapat bintang satu.',
  '[curious] Besoknya Bu Erna pesan lagi, dua kotak malah! [dramatic] Habis itu HP Rani bunyi...',
 ],
 vo_catatan='Balasan di adegan 13 sampai 15 dibaca kalem, hampir datar. Kalemnya itu yang lucu. Yang tidak boleh dibuang: "jangan minta maaf kalau aku nggak salah" dan "Kecuali kamu yang salah". Kalau rekamannya lewat 85 detik, buang "Sopan banget. Tapi yang baca langsung paham".\n\nTidak ada kata asing yang sulit di naskah ini. "Gemini" dan "direbut" tetap dicek sekali.',
 shots=[
  ('Bintang satu, ayamnya dikit?!', 'Kartu ulasan memenuhi layar sejak frame pertama: satu bintang menyala, tulisan "Ayamnya dikit banget", dan foto **K1**. Kartunya digambar lewat kode', '★☆☆☆☆ **"Ayamnya dikit banget"** · kecil "contoh, gambar AI"', 'Membaca sambil nggak percaya'),
  ('Ini kan udah tinggal tulang!', '**H1**: Rani dan Bu Tini melotot ke HP. Foto K1 menempel besar di atas, tulangnya dilingkari', '**TINGGAL TULANG!**', 'Meledak, tapi lucu'),
  ('Nasinya habis, ayamnya habis, terus yang difoto tulangnya.', '**H2**: Bu Erna mengelap mulut sambil memotret kotak kosongnya', 'NASI: HABIS · AYAM: HABIS · **FOTO: TULANG**', 'Menghitung satu-satu, datar'),
  ('Bu Tini langsung ngetik: situ makan ayam apa makan kotaknya sekalian?!', '**H3**: Bu Tini mengetik pakai dua jempol. Kalimatnya muncul di kolom balasan', '"Situ makan ayam apa makan kotaknya sekalian?!"', 'Menirukan Bu Tini, cepat dan pedas'),
  ('Untung HP-nya keburu direbut Rani.', '**H4**: Rani menyambar HP-nya ke udara', '**JANGAN DIKIRIM!**', 'Lega, napasnya habis'),
  ('Soalnya balasan itu dibaca semua orang yang lagi mikir mau pesan.', 'Kolom balasan di tengah, lalu puluhan ikon mata menyala di sekelilingnya', '**YANG BACA BUKAN DIA DOANG** · kecil "sumber: Bantuan Google"', 'Turun, lebih serius'),
  ('Akhirnya Rani minta tolong Gemini: balasin ulasan ini.', 'Kolom Gemini digambar ulang, kalimat pendek diketik', '**KETIK:** Balasin ulasan ini. · kecil "gratis bisa, ada batas pakai"', 'Ringan, berharap'),
  ('Jadi sih. Tapi AI-nya bisa kebablasan minta maaf, malah nawarin ganti gratis.', 'Contoh jawaban Gemini, digulir ke bawah. Kata "maaf" dan "gratis" distabilo', 'MAAF · MAAF · **GRATIS?!** · kecil "contoh jawaban, bisa beda di HP kamu"', 'Mulai bingung, makin lama makin nggak terima'),
  ('Lho, yang salah siapa?! Ayamnya kan habis!', '**H5**: Rani menatap kamera, dua telapak tangan terbuka', '**YANG SALAH SIAPA?!**', 'Protes, lucu'),
  ('Jadi perintahnya ditambahin: balas maksimal tiga kalimat, yang sopan.', 'Kalimat diketik di kotak yang sama, mengikuti suara', '**1. MAKSIMAL 3 KALIMAT** · **2. SOPAN**', 'Pelan, supaya bisa disalin'),
  ('Jangan minta maaf kalau aku nggak salah, dan jangan janji gratisan.', 'Ketikan berlanjut, dua kata "jangan" distabilo kuning', '**3. JANGAN MINTA MAAF** kalau aku nggak salah · **4. JANGAN JANJI GRATISAN**', 'Tegas'),
  ('Terus kasih faktanya: satu kotak isinya satu potong ayam, sesuai foto menu.', '**H6**: Rani menunjukkan kotak nasi yang baru dikemas, ketikannya selesai di bawah', '**+ FAKTANYA:** 1 kotak = 1 potong ayam', 'Jelas, sedikit bangga'),
  ('Nah, balasannya jadi begini: makasih ulasannya, Kak.', 'Kartu ulasan yang tadi kembali, balasan penjual muncul di bawahnya', 'Balasan penjual: "Makasih ulasannya, Kak."', 'Kalem'),
  ('Satu kotak memang isinya satu potong ayam, kayak di foto menu.', '**H6** di kiri, foto K1 di kanan: sebelum dan sesudah', '**SEBELUM** · **SESUDAH**', 'Kalem, hampir datar'),
  ('Kalau pas dibuka isinya kurang, kirim fotonya ya, nanti kami cek.', 'Balasan utuh terbaca di kartu, diam dua detik', 'Balasan lengkap, tiga kalimat', 'Kalem, ramah'),
  ('Sopan banget. Tapi yang baca langsung paham.', '**H7**: Bu Erna membaca balasannya, tangan menutup mulut', '**KALEM, TAPI KENA**', 'Geli, ditahan'),
  ('Kecuali kamu yang salah, ya. Kalau itu, ngaku aja terus minta maaf.', 'Dua kartu: "pembeli ngawur" dijawab fakta, "kita yang salah" dijawab maaf', 'KITA YANG SALAH? **NGAKU, MINTA MAAF**', 'Jujur, opini akun ini'),
  ('Simpan perintahnya, buat jaga-jaga kalau dapat bintang satu.', 'Perintah utuh dalam satu kartu, ikon simpan jatuh ke pojoknya', '**SIMPAN PERINTAHNYA** · @aikepake', 'Mengajak'),
  ('Besoknya Bu Erna pesan lagi, dua kotak malah!', '**H8**: Rani menyerahkan dua kotak, Bu Erna pura-pura nggak ada apa-apa', '**2 KOTAK**', 'Kaget senang'),
  ('Habis itu HP Rani bunyi...', '**H9**: Rani dan Bu Tini membeku menatap HP di meja. Potong ke kartu ulasan di adegan 1', '. . .', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 visual=[
  '**Pembukanya diganti.** Detik 0 berisi kartu ulasan yang memenuhi layar, orangnya baru muncul di detik ke-2. Video 14 sampai 22 hampir semuanya dibuka dua orang dengan judul kuning merah di ruangan hangat. Kalau dijejerkan kelihatan kembar, dan semuanya berhenti di 301 tayangan ke bawah. Belum tentu itu sebabnya, tapi gratis untuk dites.',
  'Kartu ulasan dan layar Gemini digambar lewat kode, tanpa logo aplikasi. Nama pembeli di kartu ditulis "Pembeli (contoh)".',
  'Semua gambar Muse diberi tulisan **"gambar AI, ilustrasi"**.',
  LABEL,
 ],
 lembar='2. **Buat lebih dulu CS-BU ERNA 2** (baju baru), acuannya `aikepake-tokoh-bu-erna.jpg` dari folder `tokoh/`. Rani dan Bu Tini memakai lembar yang sudah ada: `aikepake-tokoh-rani-3.jpg` dan `aikepake-tokoh-bu-tini-3.jpg`. Dapur kosongnya sudah ada di Higgsfield dari video 02.',
 penanda='**Rani** berikat kepala kuning, kaus koral, overall jin biru muda. **Bu Tini** berkacamata bulat toska, blus kuning, celemek biru dongker. **Bu Erna** berkacamata hitam di kepala, blus biru tua mengilap, celana putih, gelang emas di tangan kanan.',
 shopee_judul='ADA',
 shopee=[
  ('**Kotak nasi kertas** (paling cocok)', 'Adegan 12, 14, dan 19', '`kotak nasi kraft`, `lunch box kertas tutup mika`'),
  ('**Stiker atau kartu ucapan terima kasih**', 'Bisa ditempel di kotak adegan 19', '`stiker terima kasih olshop`, `kartu ucapan thank you card`'),
  ('**Timbangan dapur digital**', 'Komentar sematan atau tautan di bio', '`timbangan dapur digital`'),
 ],
 shopee_catatan=['Kotak nasinya muncul tiga kali dan memang jadi inti cerita, jadi tidak terasa ditempel.', 'Kotak di gambar polos tanpa merek, bebas memilih produknya.'],
 seo=[
  ('gemini ai', '163.868 (29 Des)', 'VO, layar, caption, hashtag'),
  ('cara balas ulasan bintang satu, balas ulasan buruk', SEOX, 'VO ("ulasan", "bintang satu", "balasan"), baris pertama caption, hashtag'),
  ('balasan review negatif, tips jualan online', SEOX, 'caption, hashtag'),
 ],
 alt='Penjual nasi kotak membaca ulasan bintang satu yang fotonya tinggal tulang ayam, lalu membalasnya dengan sopan memakai bantuan Gemini AI',
 sampul='BINTANG SATU?! TINGGAL TULANG!', sampulA='Rani dan Bu Tini melotot ke HP, foto kotak tinggal tulang menempel di pojok (H1 dan K1).', sampulB='kartu ulasan bintang satu yang ditempel di dinding dapur, fotonya tulang ayam, dilingkari spidol merah dengan tulisan "ayamnya mana?".',
 biaya=[
  ('Suara, 1 rekaman', '±1.256 kredit ElevenLabs'),
  ('11 prompt Muse (termasuk baju baru Bu Erna), 2 hasil per prompt', '5,5 kredit Higgsfield (0,25 per gambar 2K)'),
  ('Kartu ulasan, animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Uji di HP (belum dilakukan, sebaiknya kamu coba sekali sebelum tayang)
Buka Gemini, dua obrolan baru, kirim tangkapan layarnya ke sini.

**Obrolan 1:**
```
Balasin ulasan ini: "Bintang 1. Ayamnya dikit banget." Fotonya kotak nasi yang udah habis, tinggal tulang.
```
**Obrolan 2:**
```
Balas ulasan ini maksimal 3 kalimat, yang sopan. Jangan minta maaf kalau aku nggak salah, dan jangan janji gratisan. Faktanya: 1 kotak isinya 1 potong ayam, sesuai foto menu. Ulasannya: "Bintang 1. Ayamnya dikit banget." Fotonya kotak yang udah habis, tinggal tulang.
```
Kalimat di adegan 8 sudah saya ubah waktu rekaman jadi "AI-nya bisa kebablasan minta maaf, malah nawarin ganti gratis", jadi tetap jujur walau jawaban di HP-mu berbeda.
Jawaban di adegan 8 dan balasan di adegan 13 sampai 15 adalah contoh buatan saya dan diberi label contoh. Kalau kamu kirim hasil ujimu, saya ganti dengan kalimat Gemini yang asli, dipendekkan kalau perlu.''',
 jawab=[
  ('Kalau pembelinya malah makin marah?', 'Balas sekali saja di kolom ulasan, sisanya ajak ngobrol lewat chat. Yang baca biasanya cuma lihat satu balasan pertamamu.'),
  ('Ulasannya bisa dihapus nggak?', 'Di Google, cuma yang melanggar aturan yang bisa dilaporkan, misalnya spam atau kata kasar. Nggak setuju sama isinya bukan alasan.'),
  ('Kelihatan dong kalau yang balas AI?', 'Bisa. Baca dulu, ganti satu dua kata biar kayak cara kamu ngomong. Di survei BrightLocal 2026 di Amerika, separuh orang malas sama toko yang balasannya kelihatan template.'),
  ('Di ChatGPT bisa?', 'Perintahnya sama. Yang dipakai di video ini Gemini.'),
  ('Ini kejadian asli?', 'Ceritanya ilustrasi, orang dan fotonya buatan AI. Idenya dari video-video penjual yang lagi ramai.'),
 ],
 caption='''Cara balas ulasan bintang satu tanpa ngegas, pakai AI.

Buka Gemini AI, terus ketik:
"Balas ulasan ini maksimal 3 kalimat, yang sopan. Jangan minta maaf kalau aku nggak salah, dan jangan janji gratisan. Faktanya: [isi faktamu]. Ulasannya: [tempel ulasannya]."

Kenapa harus kalem? Balasanmu dibaca semua orang yang lagi mikir mau pesan, termasuk yang belum kenal tokomu.

Kalau ternyata memang kita yang salah, jangan pakai perintah ini. Ngaku, minta maaf, beresin.

Baca dulu sebelum dikirim, dan jangan tulis nama atau nomor pembelinya. Gemini gratis bisa, ada batas pakainya.

Ulasan paling aneh yang pernah kamu baca, apa isinya?

Suara dan gambar di video ini dibuat dengan AI. Ceritanya ilustrasi.
Sumber: Bantuan Google Profil Bisnis.

#aikepake #geminiai #ulasanbintangsatu #tipsjualanonline #umkmindonesia''',
 sematan='Bonus: kalau ulasannya di Google Maps, kamu cuma bisa minta hapus yang melanggar aturan, misalnya spam atau kata kasar. Yang isinya cuma nyebelin nggak bakal dihapus, jadi ya balas saja yang kalem.',
 sematan_sumber='[Bantuan Google Profil Bisnis](https://support.google.com/business/answer/4596773?hl=id), dibaca 2 Jan 2027.',
 cadangan='AYAMNYA HABIS, BINTANGNYA SATU',
)

E24 = dict(
 no='24', file='aikepake-24-bayar-qris-nambah-seribu-cek-aturan-ai',
 judul='Bayar QRIS Kok Nambah Seribu, Bu?!',
 kelompok='Kerja dan jualan (aturan QRIS untuk pembeli dan pedagang)',
 jam='11.00–12.00', kenapa_jam='Minggu siang, orang jajan dan makan di luar. Kejadiannya bisa pas banget.',
 masalah='Bayar QRIS di warung ditambah seribu. Mau protes ragu, karena jawaban orang beda-beda dan jawaban AI bisa memakai aturan lama.',
 solusi='Solusinya **tanya Gemini dengan tiga tambahan**: pakai aturan terbaru, sebut berlaku sejak kapan, dan kasih link resmi Bank Indonesia. Setelah itu linknya dibuka dan dibaca.',
 skor='9,5', skor_catatan='Perkiraan saya, bukan jaminan. Hampir semua orang pernah kena, uangnya kecil tapi bikin gregetan, dan satu video bertema ini tembus 1 juta tayangan dengan 2,1 ribu komentar. Komentarnya sendiri saling membantah soal aturannya, jadi videomu bisa dipakai orang buat menjawab.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Tulisan tangan "QRIS + Rp1.000" memenuhi layar'),
  ('Ada dua orang yang berselisih?', 'Ya. Nadia protes, Bu Tini santai kipas-kipas'),
  ('Ada barang yang bikin ragu "ini bener nggak?"', 'Ya. Kertasnya kelihatan resmi, tapi boleh nggak sih?'),
  ('Cermin yang dialami penonton hari itu', 'Jajan Minggu siang, bayar pakai QRIS'),
  ('Kenapa disimpan?', 'Aturannya bisa ditunjukkan ke kasir, sekarang juga'),
  ('Segar?', 'Aturan barunya berlaku 1 Oktober 2026. Video rujukannya 29 November 2026'),
  ('Sudah dibahas kreator Indonesia?', 'Sudah. Yang belum saya temukan: kenapa jawaban AI bisa salah di sini, dan cara memaksa dia memakai aturan terbaru'),
 ],
 perlu_tahu='angka di video ini **sudah saya cocokkan langsung dengan halaman Bank Indonesia**, bukan dari jawaban AI. Jadi walaupun Gemini nanti menjawab beda di HP-mu, isi videonya tetap benar.',
 rujukan=[
  (TT('haikacunggg', '7713572195942845703', '29 Nov'), '**1 juta tayangan**, 2,1 ribu komentar', 'Kekesalan kecil yang semua orang pernah rasakan'),
  ('@aikepake, video 09 (bukti transfer palsu)', '**1,1 ribu tayangan**, 20 suka', 'Bukti besar di detik 0, di depan warung Bu Tini'),
  ('@aikepake, video 06 (nota utang sobek)', '**1,4 ribu tayangan**, 37 suka (1 Jan)', 'Uang kecil, hubungan yang taruhannya besar'),
 ],
 bedah=[
  ('Emosi', 'kesal kecil yang sering dipendam, lalu lega karena ada jawabannya.'),
  ('Rasa penasaran', 'sebenarnya boleh nggak? Terus seribunya masuk ke siapa?'),
  ('Tiga kejutan', 'jawaban AI jangan langsung dipamerin, potongannya ternyata nol, dan Bu Tini cuma ikut-ikutan.'),
  ('Alasan disimpan', 'dipakai lagi setiap kali lihat kertas seperti itu.'),
  ('Celah yang kita isi', 'video lain berhenti di marah. Kita kasih halaman resminya dan cara bilangnya tanpa bikin malu.'),
 ],
 komentar=[
  ('"TERUS KITA NGASI DUIT CASH DIBILANG GADA KEMBALIAN"', '31,6 ribu'),
  ('"jajan 10 ribu, disuruh biaya admin 1000. 10% jir"', '18,4 ribu'),
  ('"sumpa gregetan, bisa di laporin ga sih ??"', '9,2 ribu'),
  ('"emg pada bebel bgt, males udh debat…"', '4,9 ribu'),
  ('"0.7% itu setiap 1 transaksi 500rb ke atas" (aturannya keliru, tapi banyak yang setuju)', '4,6 ribu'),
  ('"Coba lu dagang bang, ntr ngrasain untung tipis kena potong" (suara pedagang, dibalas 102 orang)', '115'),
 ],
 fakta=[
  ('Pedagang tidak boleh membebankan biaya QRIS ke pembeli', BIM + ': "biaya MDR ini ditanggung oleh merchant dan tidak boleh dibebankan kepada konsumen". Dasarnya Pasal 52 ayat (1) PBI 23/6/PBI/2021, menurut ' + BIS),
  ('Transaksi sampai Rp100.000 potongannya nol di semua pedagang reguler', BIM + ', berlaku 1 Oktober 2026. Cocok dengan [Antara, 17 Agu 2026](https://www.antaranews.com/berita/5697901)'),
  ('Usaha mikro nol sampai Rp500.000', BIM + ': usaha mikro 0% sampai Rp500.000, di atasnya 0,3%'),
  ('Aturannya baru berubah Oktober', BIM + ', merujuk siaran pers Bank Indonesia 17 Agustus 2026'),
  ('Bisa dilaporkan', BIS + ': Deputi Gubernur Filianingsih Hendarta bilang "Enggak boleh. Laporkan saja itu." Laporannya ke penyedia QRIS pedagang itu. Kontak Bank Indonesia di ' + BIM + ': telepon 131, Senin sampai Jumat jam 08.00 sampai 16.00'),
  ('Gemini menjawab "nggak boleh"', '**Belum diuji di HP.** Di video diberi label "contoh jawaban, bisa beda di HP kamu". Aturannya sendiri sudah pasti dari Bank Indonesia'),
  ('AI bisa memakai informasi yang salah', SALAH),
  ('Link di jawaban Gemini tidak selalu muncul', GSRC + ': "Tidak semua respons akan disertai dengan link terkait atau sumber." Karena itu linknya diminta, lalu dibuka'),
  ('Ada pedagang yang memang tidak tahu kalau dilarang', 'Judul berita Kompas.com, 25 Agu 2026, tentang pedagang di Margonda, Depok: "Enggak Tahu Kalau Dilarang". Isinya tidak bisa saya buka, jadi yang dipakai hanya sebatas itu'),
 ],
 buang=[
  ('Video warung yang ribut dengan pembeli berseragam.', 'Kejadian nyata yang sensitif, dan bukan masalah di video ini.'),
  ('"Pedagangnya bisa dipenjara."', 'Tidak ada sumbernya. Sanksi yang disebut berupa penghentian layanan QRIS.'),
  ('"Semua potongan QRIS sekarang nol."', 'Salah. Di atas batas tadi tetap ada, antara 0,3% dan 0,7%.'),
  ('"Uangnya masuk utuh ke pedagang."', 'Biaya pencairan tiap penyedia QRIS bisa beda. Di layar saya tulis "potongan QRIS (MDR) Rp0" saja.'),
  ('Menyebut pedagang sebagai maling atau penipu.', 'Di cerita ini Bu Tini memang tidak tahu, dan banyak pedagang kecil yang begitu.'),
 ],
 hook=[
  ('Bayar QRIS kok nambah seribu, Bu?!', '6 kata. Persis kalimat yang biasanya cuma diucapkan dalam hati'),
  ('Kamu pernah bayar admin QRIS seribu? Harusnya nggak usah.', 'Tentang penonton, langsung menjawab'),
  ('Seribu rupiahmu tadi masuk ke kantong siapa?', 'Tentang penonton, bikin curiga'),
  ('Jajan lima ribu, adminnya seribu.', 'Diambil dari keluhan penonton, tanpa pertanyaan'),
  ('QRIS plus seribu itu aturannya siapa?', 'Bagus, tapi kurang orangnya'),
  ('Kertas ini ada di warung langgananmu?', 'Tentang penonton, pelan'),
  ('Jangan debat sama kasir. Tunjukin ini.', 'Menjanjikan, tapi ceritanya hilang'),
  ('Bu Tini ngaku: uang adminnya buat bakwan.', 'Lucu, membocorkan akhir'),
  ('Biaya admin QRIS 2027, boleh atau nggak?', 'Kata kuncinya dapat, kaku'),
  ('AI bilang nggak boleh. Tapi jangan percaya dulu.', 'Bagus untuk versi lanjutan'),
 ],
 alur=[
  ('Hook', '1', 'Kertas "QRIS + Rp1.000" memenuhi layar'),
  ('Latar belakang', '2–3', 'Es teh lima ribu jadi enam ribu, Bu Tini santai'),
  ('Permasalahan', '4–7', 'Nadia tanya AI, jawabannya ada, tapi aturannya baru berubah'),
  ('Solusi', '8–19', 'Tiga tambahan, linknya dibuka, potongannya ternyata nol, lalu cara bilangnya'),
  ('CTA dan akhir', '20–21', 'Simpan aturannya, lalu Nadia menemukan kertas yang sama di warung sebelah'),
 ],
 vo=[
  '[shocked] Bayar QRIS kok nambah seribu, Bu?!',
  '[dramatic] Es tehnya lima ribu, bayarnya jadi enam ribu. [curious] Kata Bu Tini: kan dipotong bank, Nad!',
  '[curious] Nadia males debat. Dia tanya Gemini: pedagang boleh nambahin biaya QRIS ke pembeli nggak?',
  '[dramatic] Jawabannya jelas, nggak boleh. Tapi jangan langsung dipamerin dulu. [curious] Aturan QRIS baru berubah Oktober kemarin, dan AI bisa aja pakai yang lama.',
  '[excited] Makanya tambahin: pakai aturan terbaru, sebut berlaku sejak kapan, terus kasih link resmi Bank Indonesia. [dramatic] Habis itu linknya dibuka, dibaca beneran.',
  '[excited] Ketemu! Transaksi sampai seratus ribu, potongannya nol, buat semua pedagang. Usaha mikro malah sampai lima ratus ribu.',
  '[dramatic] Jadi es teh tadi nggak kepotong sama sekali. [shocked] Bu Tini bengong. Lho, terus yang seribu itu buat siapa?',
  '[curious] Ternyata dia cuma ikut-ikutan warung sebelah. [excited] Kertasnya langsung disobek, seribunya dibalikin, plus bakwan dua.',
  '[softly] Jadi kalau kamu kena juga, tunjukin halamannya dulu, jangan langsung marah. Bisa jadi dia memang belum tahu.',
  '[dramatic] Kalau masih ngotot, lapor aja ke Bank Indonesia, telepon satu tiga satu.',
  '[excited] Simpan dulu aturannya, buat ditunjukin pas kamu jajan. [dramatic] Soalnya besoknya Nadia jajan di warung sebelah, terus...',
 ],
 vo_catatan='Bu Tini di sini bukan orang jahat, jadi suaranya santai dan lucu. Yang tidak boleh dibuang: "buat semua pedagang" dan "linknya dibuka, dibaca beneran". Kalau rekamannya lewat 85 detik, buang "Usaha mikro malah sampai lima ratus ribu" (tetap tampil di layar).\n\nEjaan untuk mesin suara: **"QRIS" dibaca "kris"**, dicek khusus di kalimat pertama karena menentukan hook. Kalau kebaca huruf satu-satu, tulis **"Kris"** di teks untuk mesin suara, subtitle tetap QRIS.',
 shots=[
  ('Bayar QRIS kok nambah seribu, Bu?!', '**H1** memenuhi layar: kertas kardus di meja warung, tulisan tangan "QRIS + Rp1.000" dicetak lewat kode, telunjuk Nadia mengetuknya', 'Tulisan di kertas: **QRIS + Rp1.000** · kecil "contoh, gambar AI"', 'Protes, tapi masih sopan'),
  ('Es tehnya lima ribu, bayarnya jadi enam ribu.', '**H2**: Nadia menunjuk es tehnya. Angka 5.000 berputar jadi 6.000', 'Rp5.000 → **Rp6.000**', 'Nggak percaya'),
  ('Kata Bu Tini: kan dipotong bank, Nad!', '**H2** mendekat ke Bu Tini yang kipas-kipas', '"Kan dipotong bank, Nad!"', 'Menirukan Bu Tini, santai banget'),
  ('Nadia males debat. Dia tanya Gemini:', '**H3**: Nadia duduk di bangku merah, menyedot es teh sambil mengetik', '**TANYA DULU**', 'Kalem, punya rencana'),
  ('pedagang boleh nambahin biaya QRIS ke pembeli nggak?', 'Kolom Gemini digambar ulang, kalimat diketik mengikuti suara', '**KETIK:** Pedagang boleh nambahin biaya QRIS ke pembeli nggak? · kecil "gratis bisa, ada batas pakai"', 'Pelan, supaya bisa disalin'),
  ('Jawabannya jelas, nggak boleh. Tapi jangan langsung dipamerin dulu.', 'Contoh jawaban Gemini, lalu cap "TUNGGU" jatuh di atasnya', 'NGGAK BOLEH · **TUNGGU DULU** · kecil "contoh jawaban, bisa beda di HP kamu"', 'Senang, lalu ditahan'),
  ('Aturan QRIS baru berubah Oktober kemarin, dan AI bisa aja pakai yang lama.', 'Kalender Oktober 2026. Dua lembar aturan: yang lama memudar, yang baru menyala', '**BERUBAH 1 OKTOBER 2026** · kecil "Bank Indonesia"', 'Serius sedikit, seperti mengingatkan teman'),
  ('Makanya tambahin: pakai aturan terbaru, sebut berlaku sejak kapan,', 'Ketikan berlanjut di kotak yang sama', '**+ PAKAI ATURAN TERBARU** · **+ BERLAKU SEJAK KAPAN**', 'Pelan, tegas'),
  ('terus kasih link resmi Bank Indonesia.', 'Ketikan selesai, kata "link resmi" distabilo', '**+ LINK RESMI BANK INDONESIA**', 'Tegas'),
  ('Habis itu linknya dibuka, dibaca beneran.', '**H4**: Nadia dan Bu Tini membaca satu HP bareng', '**BUKA LINKNYA. BACA.** · kecil "cek alamatnya: bi.go.id"', 'Menekankan "beneran"'),
  ('Ketemu! Transaksi sampai seratus ribu, potongannya nol, buat semua pedagang.', 'Tabel digambar ulang dari halaman Bank Indonesia, baris pertama menyala', '**SAMPAI Rp100.000: 0%** · semua pedagang · kecil "bi.go.id, berlaku 1 Okt 2026, kategori reguler"', 'Lega, seperti nemu jawaban'),
  ('Usaha mikro malah sampai lima ratus ribu.', 'Baris kedua menyala', '**USAHA MIKRO: 0% SAMPAI Rp500.000**', 'Naik sedikit'),
  ('Jadi es teh tadi nggak kepotong sama sekali.', 'Struk kecil digambar lewat kode: es teh Rp5.000, potongan QRIS (MDR) Rp0', '**POTONGAN QRIS (MDR): Rp0**', 'Pelan, membiarkan angkanya masuk'),
  ('Bu Tini bengong. Lho, terus yang seribu itu buat siapa?', '**H5**: Bu Tini membeku, kipasnya berhenti di udara', '**SERIBUNYA BUAT SIAPA?**', 'Jeda sesudah "bengong", lalu menirukan Bu Tini'),
  ('Ternyata dia cuma ikut-ikutan warung sebelah.', '**H6**: Bu Tini mengintip kertas di warung sebelah, seperti menyontek', '**IKUT-IKUTAN**', 'Geli, sayang'),
  ('Kertasnya langsung disobek, seribunya dibalikin, plus bakwan dua.', '**H7**: Bu Tini menyodorkan piring bakwan dan satu koin, kertasnya sudah sobek dua', '+ Rp1.000 · **+ 2 BAKWAN**', 'Cepat, ceria'),
  ('Jadi kalau kamu kena juga, tunjukin halamannya dulu, jangan langsung marah.', '**H8**: Nadia menunjukkan HP-nya sambil senyum', '**TUNJUKIN, JANGAN MARAH**', 'Hangat, opini akun ini'),
  ('Bisa jadi dia memang belum tahu.', '**H8** mendekat ke Bu Tini yang mengangguk', 'BISA JADI BELUM TAHU', 'Hangat'),
  ('Kalau masih ngotot, lapor aja ke Bank Indonesia, telepon satu tiga satu.', 'Kartu kontak digambar lewat kode', '**BANK INDONESIA: 131** · Senin sampai Jumat, 08.00 sampai 16.00 · bicara@bi.go.id', 'Tegas, tetap santai'),
  ('Simpan dulu aturannya, buat ditunjukin pas kamu jajan.', 'Kartu ringkas: larangan, dua batas, alamat halamannya. Ikon simpan jatuh ke pojok', '**SIMPAN ATURANNYA** · @aikepake', 'Mengajak'),
  ('Soalnya besoknya Nadia jajan di warung sebelah, terus...', '**H9**: kepala Nadia menoleh pelan ke kertas di meja. Potong ke H1', 'Tulisan di kertas: **QRIS + Rp1.000**', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 visual=[
  '**Kembali ke depan warung.** Tiga video yang dibuka di luar warung (01, 06, 09) semuanya lewat 1.100 tayangan. Kali ini kertasnya yang besar, orangnya belakangan.',
  'Semua tulisan dicetak lewat kode di atas kertas kosong dari Muse, jadi angkanya pasti benar. Tidak ada logo QRIS, logo bank, atau kode yang bisa dipindai.',
  'Halaman Bank Indonesia digambar ulang sebagai tabel sederhana dengan alamatnya, bukan tangkapan layar.',
  'Semua gambar Muse diberi tulisan **"gambar AI, ilustrasi"**.',
  LABEL,
 ],
 lembar='2. **Tidak ada lembar tokoh baru.** Unggah `aikepake-tokoh-nadia-3.jpg` dan `aikepake-tokoh-bu-tini-3.jpg` dari folder `tokoh/`. Warung kosongnya sudah ada di Higgsfield dari video 01. Ini terakhir kali Nadia memakai kemeja pink, di video 25 dia ganti baju.',
 penanda='**Nadia** berkemeja pink terbuka di atas kaus putih, ransel toska dengan satu pin kuning. **Bu Tini** berkacamata bulat toska, blus kuning, celemek biru dongker. Semua kertas harus kosong.',
 shopee_judul='ADA',
 shopee=[
  ('**Papan QRIS akrilik untuk meja** (paling cocok)', 'Adegan 16', '`standing qris akrilik`, `papan qris akrilik meja`'),
  ('**Gelas es teh plastik**', 'Adegan 2 dan 4', '`gelas plastik es teh 22 oz`, `cup es teh jumbo`'),
  ('**Kipas anyaman bambu**', 'Adegan 3 dan 14', '`kipas anyaman bambu`'),
 ],
 shopee_catatan=['Papan akrilik menggantikan kertas yang disobek, jadi ada alasan di ceritanya.', 'Di gambar papan itu kosong. Jangan menempelkan kode QRIS asli siapa pun di video.'],
 seo=[
  ('gemini ai', '163.868 (29 Des)', 'layar, VO ("Gemini"), caption, hashtag'),
  ('qris, biaya admin qris, aturan qris terbaru', SEOX, 'kalimat pertama VO, layar, baris pertama caption, hashtag'),
  ('bank indonesia, mdr qris', SEOX, 'VO, layar, caption'),
 ],
 alt='Pembeli protes karena bayar QRIS di warung ditambah seribu rupiah, lalu mengecek aturan terbaru Bank Indonesia dengan bantuan Gemini AI',
 sampul='QRIS KOK NAMBAH SERIBU?!', sampulA='Nadia menunjuk kertasnya, Bu Tini kipas-kipas santai di belakang meja (H2 dengan kertas di depan).', sampulB='kertas kardus "QRIS + Rp1.000" yang sudah sobek dua, ditempel struk kecil bertuliskan "potongan: Rp0".',
 biaya=[
  ('Suara, 1 rekaman', '±1.306 kredit ElevenLabs'),
  ('9 prompt Muse, 2 hasil per prompt', '4,5 kredit Higgsfield'),
  ('Tulisan kertas, tabel, struk, animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Uji di HP (belum dilakukan, sebaiknya kamu coba sekali sebelum tayang)
Buka Gemini, dua obrolan baru, kirim tangkapan layarnya ke sini.

**Obrolan 1:**
```
Pedagang boleh nambahin biaya QRIS ke pembeli nggak?
```
**Obrolan 2:**
```
Pedagang boleh nambahin biaya QRIS ke pembeli nggak? Pakai aturan terbaru, sebut berlaku sejak kapan, dan kasih link resmi Bank Indonesia.
```
Lalu **ketuk linknya** dan lihat apakah halamannya terbuka di bi.go.id.

Yang saya cari: apakah obrolan 1 menyebut angka lama, dan apakah obrolan 2 menyebut 1 Oktober 2026. Kalau obrolan 1 ternyata sudah benar, kalimat "AI bisa aja pakai yang lama" tetap jujur karena itu peringatan, bukan tuduhan. Kalau linknya salah atau mati, adegan 10 saya ganti jadi: "Linknya ternyata mati, jadi cari sendiri di situs Bank Indonesia."''',
 jawab=[
  ('Kalau belanjanya di atas seratus ribu gimana?', 'Potongannya ada, 0,7% buat usaha kecil sampai besar, dan 0,3% buat usaha mikro kalau di atas lima ratus ribu. Tetap ditanggung pedagang, bukan pembeli.'),
  ('Terus pedagang rugi dong?', 'Buat transaksi kecil, potongannya sekarang nol. Kalau kamu pedagang dan tetap kepotong, tanya ke penyedia QRIS-mu, soalnya tiap penyedia bisa punya biaya pencairan sendiri.'),
  ('Kalau dibilang minimal belanja 20 ribu buat QRIS?', 'Itu soal lain, dan aku belum nemu aturan resminya. Yang jelas dilarang itu biaya tambahannya.'),
  ('Lapornya ke mana?', 'Kata Bank Indonesia ke penyedia QRIS pedagang itu. Kalau bingung, telepon 131 di hari kerja, atau email bicara@bi.go.id. Siapkan nama toko dan lokasinya.'),
  ('SPBU sama sekolah sama juga?', 'Sampai seratus ribu sama-sama nol. Di atas itu tarifnya beda: pendidikan 0,6%, SPBU 0,4%.'),
 ],
 caption='''Biaya admin QRIS seribu di warung, boleh nggak sih?

Nggak boleh. Kata Bank Indonesia, biaya QRIS ditanggung pedagang dan nggak boleh dibebankan ke pembeli. Sejak 1 Oktober 2026, potongannya juga nol buat transaksi sampai Rp100.000. Usaha mikro sampai Rp500.000.

Mau cek aturan lewat AI? Ketik di Gemini AI:
"Pedagang boleh nambahin biaya QRIS ke pembeli nggak? Pakai aturan terbaru, sebut berlaku sejak kapan, dan kasih link resmi Bank Indonesia."

Linknya wajib dibuka. AI bisa salah, dan aturan kayak gini sering berubah.

Kalau ketemu warung yang masih nambahin, tunjukin baik-baik dulu. Bisa jadi dia memang belum tahu. Masih ngotot? Bank Indonesia bisa ditelepon di 131 pas hari kerja.

Di tempatmu, tambahannya berapa?

Suara dan gambar di video ini dibuat dengan AI. Ceritanya ilustrasi.
Sumber: Bank Indonesia, Bantuan Gemini.

#aikepake #qris #biayaadminqris #geminiai #bankindonesia''',
 sematan='Bonus buat yang jualan: di atas batas tadi potongannya masih ada, ya. Usaha mikro 0,3% kalau lewat Rp500.000, usaha kecil sampai besar 0,7% kalau lewat Rp100.000. Jadi kalau ada yang beli Rp200.000 dan kamu usaha kecil, kepotongnya Rp1.400, dan itu kamu yang nanggung.',
 sematan_sumber=BIM + ', dibaca 2 Jan 2027. Hitungannya 0,7% × Rp200.000 = Rp1.400, dengan anggapan tarif dihitung dari seluruh nilai transaksi.',
 cadangan='SERIBUNYA BUAT SIAPA, BU?',
)

E25 = dict(
 no='25', file='aikepake-25-aplikasi-dihapus-langganan-masih-dipotong-ai',
 judul='Nad, Kamu Apain HP-ku?! Kok Saldoku Kepotong?!',
 kelompok='Urusan harian (tagihan dan langganan aplikasi)',
 jam='17.00–18.00', kenapa_jam='Minggu sore, orang santai pegang HP. Ngecek langganan cuma butuh satu menit.',
 masalah='Coba aplikasi AI gratis tiga hari, lalu aplikasinya dihapus. Langganannya tetap jalan dan saldonya kepotong.',
 solusi='Solusinya **dua langkah**: batalkan lewat menu Langganan di Play Store, dan lain kali **screenshot dulu halaman "coba gratis"**, kirim ke Gemini, tanya kapan ditagih, berapa, tiap berapa lama, dan cara berhentinya.',
 skor='8,5', skor_catatan='Perkiraan saya, bukan jaminan. Masalahnya kena ke hampir semua orang dan awal tahun waktunya beres-beres keuangan. Saya taruh paling rendah karena video rujukan yang topiknya persis sama cuma 248,7 ribu tayangan, 1,6 kali biasanya. Yang meledak besar justru video cara setel HP secara umum.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Notifikasi "Rp129.000 berhasil dibayar" memenuhi layar'),
  ('Ada dua orang yang berselisih?', 'Ya. Bayu menuduh Nadia, lalu ketahuan dia sendiri juga begitu'),
  ('Ada barang yang bikin ragu "ini bener nggak?"', 'Ya. Aplikasinya sudah tidak ada, kok masih ditagih'),
  ('Cermin yang dialami penonton hari itu', 'Saldo kurang dan nggak tahu buat apa'),
  ('Kenapa disimpan?', 'Urutan menunya gampang lupa, orang perlu membukanya lagi'),
  ('Segar?', 'Paket AI gratis dari operator lagi banyak, sebagian lanjut berbayar otomatis'),
  ('Sudah dibahas kreator Indonesia?', 'Cara batalnya sudah. Yang belum saya temukan: memakai AI untuk membaca syaratnya sebelum menekan tombol'),
 ],
 perlu_tahu='**Nadia ganti baju mulai video ini.** Kemeja pinknya dipakai sejak video 17, jadi sudah delapan nomor. Sekarang rompi rajut biru langit dan celana krem. Muka, kuncir, dan ransel toskanya tetap.',
 rujukan=[
  (IG('hanifmuh_', 'DgSSjYXysvf', '28 Nov'), '**248,7 ribu tayangan**, 1,6 kali biasanya', 'Uang hilang tanpa sebab yang jelas'),
  ('@ashliydienbakir (Instagram)', '**516,9 ribu tayangan**, 15,9 kali biasanya', 'Cara setel HP yang langsung bisa diikuti'),
  ('@beni.creatorbcc4 (TikTok)', '**704,5 ribu tayangan**, 189 kali biasanya', 'Langkah HP yang pendek, hasilnya langsung kelihatan'),
 ],
 bedah=[
  ('Emosi', 'panik soal uang, lalu geli waktu yang menuduh ketahuan.'),
  ('Rasa penasaran', 'kok bisa kepotong padahal sudah dihapus? Salah siapa?'),
  ('Tiga kejutan', 'hapus aplikasi tidak menghentikan tagihan, yang menempelkan jempol Bayu sendiri, dan dua langganan lama juga punya dia.'),
  ('Alasan disimpan', 'urutan menu dan empat pertanyaan yang bisa dipakai lagi.'),
  ('Celah yang kita isi', 'video lain mengajarkan cara berhenti. Kita tambah cara supaya tidak kejadian lagi.'),
 ],
 komentar=[
  ('"Pulsa kesedot langganan" (tulisan pembuat di keterangan video)', '–'),
  ('Kolom komentarnya tidak sempat saya buka. Kredit vidIQ hari ini habis untuk pencarian videonya, jadi saya tidak mengarangnya', '–'),
 ],
 fakta=[
  ('Menghapus aplikasi tidak menghentikan langganan', GPL + ': "Penting: Jika Anda meng-uninstal aplikasi, langganan Anda tidak akan dibatalkan."'),
  ('Berhentinya lewat menu Langganan di Google Play', GPL + ': buka langganan, pilih, ketuk "Batalkan langganan". Urutan menunya belum dicocokkan dengan HP-mu'),
  ('Uji coba gratis berubah jadi bayar kalau tidak dibatalkan', '[Bantuan Google Play](https://support.google.com/googleplay/answer/2476088?hl=id): batalkan sebelum masa uji coba berakhir'),
  ('Pembelian bisa disetujui pakai jempol', GPV + ': biometrik dapat dipakai untuk memverifikasi pembelian, dan setelan bawaannya meminta verifikasi setiap kali'),
  ('Gemini bisa membaca tangkapan layar', GEM + '. Sudah lolos uji di video 06 dan 15. Halaman contoh di video ini belum diuji'),
  ('AI bisa salah baca', SALAH),
 ],
 buang=[
  ('Nama aplikasi yang sering dikeluhkan.', 'Ceritanya dari satu dua orang di TikTok, dan belum bisa saya periksa.'),
  ('"Uangnya pasti bisa balik."', 'Tidak pasti. Google menulis pengembalian dalam 48 jam tergantung rincian pembeliannya.'),
  ('"Semua aplikasi coba gratis itu jebakan."', 'Banyak yang tertulis jelas. Masalahnya kita tidak baca.'),
  ('Cara membobol atau memakai aplikasi berbayar gratis.', 'Melanggar aturan, dan bukan isi akun ini.'),
 ],
 hook=[
  ('Nad, kamu apain HP-ku?! Kok saldoku kepotong?!', '7 kata. Tuduhan, uang, dan tersangkanya ada di layar'),
  ('Aplikasinya udah kamu hapus. Tagihannya belum.', 'Tentang penonton, pendek dan bikin cek HP'),
  ('Saldomu kurang, tapi nggak ingat buat apa?', 'Tentang penonton, kena ke banyak orang'),
  ('Gratis tiga hari, kepotong tiap minggu.', 'Membocorkan kejutan akhir'),
  ('Cek ini sebelum pencet coba gratis.', 'Jelas, tapi tanpa cerita'),
  ('Yang hapus aplikasi, bukan berarti berhenti bayar.', 'Seperti pengumuman'),
  ('HP-mu pernah dipinjam orang? Cek langgananmu.', 'Dipakai sebagai penutup'),
  ('Jempolmu sendiri yang setuju bayar.', 'Membocorkan kejutan kedua'),
  ('Cara berhenti langganan di Play Store.', 'Kata kuncinya dapat, ceritanya hilang'),
  ('Ada tiga langganan di HP-mu yang kamu lupa.', 'Terlalu yakin, belum tentu benar'),
 ],
 alur=[
  ('Hook', '1', 'Notifikasi Rp129.000, Bayu menuduh Nadia'),
  ('Latar belakang', '2–6', 'Nadia ngaku, tapi jempolnya Bayu sendiri'),
  ('Permasalahan', '7–8', 'Aplikasinya hilang, langganannya jalan terus'),
  ('Solusi', '9–17', 'Batalkan di Play Store, lalu screenshot dan tanya Gemini sebelum coba gratis berikutnya'),
  ('CTA dan akhir', '18–19', 'Simpan caranya, cek sekarang, lalu Nadia mau pinjam HP lagi'),
 ],
 vo=[
  '[shocked] Nad, kamu apain HP-ku?! Kok saldoku kepotong?!',
  '[dramatic] Seratus dua puluh sembilan ribu! [curious] Padahal aplikasinya udah nggak ada di HP Bayu.',
  '[softly] Nadia ngaku. Minggu lalu dia pinjam, nyobain foto jadi kartun pakai AI. Gratis tiga hari, terus aplikasinya dihapus. [excited] Lagian kan kamu sendiri yang nempelin jempol, pas lagi makan mi!',
  '[dramatic] Nah, masalahnya di sini. Hapus aplikasi itu beda sama berhenti langganan. [curious] Google Play nulis sendiri, langganannya tetap jalan.',
  '[excited] Berhentinya lewat Play Store. Pencet foto profil, Pembayaran dan langganan, pilih Langganan, terus batalkan.',
  '[shocked] Bayu buka daftarnya. Lho, kok ada tiga?! [dramatic] Yang dua lagi ternyata ulah dia sendiri, dari tahun lalu.',
  '[excited] Biar nggak keulang, sebelum pencet coba gratis, screenshot dulu halamannya. Kirim ke Gemini, tanya: kapan aku mulai ditagih, berapa, tiap berapa lama, dan gimana cara berhentinya?',
  '[shocked] Tulisan kecilnya langsung ketahuan. Habis tiga hari, bayarnya tiap minggu! [curious] Tetap cocokin sama layarnya ya, AI bisa salah baca.',
  '[excited] Simpan caranya, terus cek langgananmu sekarang juga. [dramatic] Apalagi kalau HP-mu habis dipinjam...',
 ],
 vo_catatan='Kalimat jempol dibaca sebagai Nadia yang balik menyerang, cepat dan jahil. Yang tidak boleh dibuang: "Hapus aplikasi itu beda sama berhenti langganan" dan "AI bisa salah baca".\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai (muncul dua kali). "HP-ku", "screenshot", dan "Play Store" dicek khusus.',
 shots=[
  ('Nad, kamu apain HP-ku?! Kok saldoku kepotong?!', 'Notifikasi pembayaran memenuhi layar sejak frame pertama. Di detik ke-2 mengecil, di belakangnya **H1**: Bayu menyodorkan HP ke muka Nadia', '**Rp129.000 berhasil dibayar** · Langganan aplikasi foto · kecil "contoh, gambar AI"', 'Panik, menuduh'),
  ('Seratus dua puluh sembilan ribu!', 'Angka di notifikasi membesar, saldo di bawahnya turun', '**-Rp129.000**', 'Setiap angka ditekan, sakit'),
  ('Padahal aplikasinya udah nggak ada di HP Bayu.', '**H2**: Bayu menggeser layar mencari aplikasinya', '**APLIKASINYA MANA?**', 'Bingung'),
  ('Nadia ngaku. Minggu lalu dia pinjam, nyobain foto jadi kartun pakai AI.', '**H3**: Nadia selfie dengan muka dibuat imut', 'MINGGU LALU · kecil "ilustrasi"', 'Pelan, merasa bersalah'),
  ('Gratis tiga hari, terus aplikasinya dihapus.', 'Ikon aplikasi polos ditarik ke tempat sampah, hilang', 'GRATIS 3 HARI → **DIHAPUS**', 'Santai, merasa beres'),
  ('Lagian kan kamu sendiri yang nempelin jempol, pas lagi makan mi!', '**H4**: Bayu makan mi sambil menempelkan jempol tanpa melihat', '**JEMPOL SIAPA INI?!**', 'Nadia balik menyerang, jahil'),
  ('Nah, masalahnya di sini. Hapus aplikasi itu beda sama berhenti langganan.', 'Dua saklar digambar lewat kode: "Aplikasi" mati, "Langganan" masih menyala', 'APLIKASI: HILANG · **LANGGANAN: JALAN TERUS**', 'Jelas, pelan'),
  ('Google Play nulis sendiri, langganannya tetap jalan.', 'Kalimat dari halaman bantuan Google Play, distabilo', '"Jika Anda meng-uninstal aplikasi, langganan Anda tidak akan dibatalkan." · kecil "Bantuan Google Play"', 'Datar, membiarkan kalimatnya bicara'),
  ('Berhentinya lewat Play Store. Pencet foto profil, Pembayaran dan langganan,', 'Layar Play Store digambar ulang, jari menekan satu per satu', '**1. FOTO PROFIL** · **2. PEMBAYARAN & LANGGANAN**', 'Pelan, mengikuti jari'),
  ('pilih Langganan, terus batalkan.', 'Dua layar berikutnya', '**3. LANGGANAN** · **4. BATALKAN**', 'Pelan'),
  ('Bayu buka daftarnya. Lho, kok ada tiga?!', '**H5**, lalu daftar langganan digambar ulang: aplikasi foto, aplikasi diet, aplikasi belajar bahasa, semuanya nama karangan', '**ADA TIGA?!** · kecil "contoh"', 'Kaget'),
  ('Yang dua lagi ternyata ulah dia sendiri, dari tahun lalu.', '**H6**: Nadia melipat tangan menang, Bayu sembunyi di balik HP', 'DIET · BAHASA KOREA · **PUNYA BAYU**', 'Geli, puas'),
  ('Biar nggak keulang, sebelum pencet coba gratis, screenshot dulu halamannya.', 'Halaman "Coba gratis 3 hari" digambar lewat kode, layar berkedip seperti difoto', '**JANGAN PENCET DULU** · **SCREENSHOT**', 'Mengajak, praktis'),
  ('Kirim ke Gemini, tanya: kapan aku mulai ditagih, berapa,', 'Kolom Gemini, gambarnya terlampir, kalimat diketik', '**KETIK:** Kapan aku mulai ditagih, berapa, · kecil "gratis bisa, ada batas pakai"', 'Pelan, supaya bisa disalin'),
  ('tiap berapa lama, dan gimana cara berhentinya?', 'Ketikan selesai, empat pertanyaan diberi nomor', 'tiap berapa lama, dan gimana cara berhentinya?', 'Pelan'),
  ('Tulisan kecilnya langsung ketahuan. Habis tiga hari, bayarnya tiap minggu!', 'Contoh jawaban Gemini. Di belakangnya tulisan abu-abu kecil di halaman tadi ikut membesar', '**TIAP MINGGU!** · kecil "contoh jawaban, halaman contoh"', 'Kaget di "tiap minggu"'),
  ('Tetap cocokin sama layarnya ya, AI bisa salah baca.', '**H7**: Nadia dan Bayu mencocokkan dua HP', '**COCOKIN LAGI**', 'Jujur, santai'),
  ('Simpan caranya, terus cek langgananmu sekarang juga.', 'Kartu empat langkah dan empat pertanyaan, ikon simpan jatuh ke pojok', '**SIMPAN. TERUS CEK.** · @aikepake', 'Mengajak'),
  ('Apalagi kalau HP-mu habis dipinjam...', '**H8**: Nadia mengulurkan tangan mau pinjam, Bayu memeluk HP-nya. Potong ke notifikasi di adegan 1', '. . .', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 visual=[
  '**Detik 0 berisi notifikasi yang memenuhi layar**, sama seperti rencana di video 23 dan 24. Bentuk notifikasinya umum, tanpa logo dompet digital atau bank mana pun.',
  'Layar Play Store dan halaman "coba gratis" digambar lewat kode. Aplikasi di dalamnya karangan dan diberi tulisan **"contoh"**.',
  'Semua gambar Muse diberi tulisan **"gambar AI, ilustrasi"**.',
  LABEL,
 ],
 lembar='2. **Buat lebih dulu CS-NADIA 4** (baju baru), acuannya `aikepake-tokoh-nadia-3.jpg` dari folder `tokoh/`. Bayu memakai lembar yang sudah ada: `aikepake-tokoh-bayu-3.jpg`. Kafe kosongnya: `higgsfield/aikepake-10/LOC-kafe.jpg`.',
 penanda='**Nadia** berompi rajut biru langit di atas kaus putih, celana krem, ransel toska dengan satu pin kuning di sandaran kursi. **Bayu** berkemeja abu tua dengan satu pulpen oranye di saku. HP Bayu hitam polos.',
 shopee_judul='TIDAK ADA',
 shopee=[('Tidak ada', '–', '–')],
 shopee_catatan=['Isinya soal menu di HP dan tagihan. Casing atau dudukan HP bisa saja dipaksakan, tapi tidak ada hubungannya dengan masalah penonton, jadi lebih baik kosong.'],
 seo=[
  ('gemini ai', '163.868 (29 Des)', 'VO ("Gemini"), layar, caption, hashtag'),
  ('cara berhenti langganan play store, batalkan langganan', SEOX, 'VO, layar, baris pertama caption, hashtag'),
  ('saldo kepotong sendiri, aplikasi dihapus masih bayar', SEOX, 'kalimat pertama VO, caption'),
 ],
 alt='Saldo terpotong langganan aplikasi yang sudah dihapus, lalu dihentikan lewat menu Langganan di Play Store dan dicek dengan Gemini AI sebelum mencoba aplikasi gratis berikutnya',
 sampul='SALDOKU KOK KEPOTONG?!', sampulA='Bayu menyodorkan HP ke muka Nadia yang membeku, notifikasi Rp129.000 besar di antara mereka (H1).', sampulB='struk panjang dengan tulisan "aplikasi: sudah dihapus" dan "tagihan: jalan terus" dilingkari spidol merah.',
 biaya=[
  ('Suara, 1 rekaman', '±1.206 kredit ElevenLabs'),
  ('9 prompt Muse (termasuk baju baru Nadia), 2 hasil per prompt', '4,5 kredit Higgsfield'),
  ('Notifikasi, layar Play Store, animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Uji di HP (belum dilakukan, sebaiknya kamu coba sekali sebelum tayang)
**Uji 1, menunya.** Buka Play Store, ketuk foto profil, lalu cari "Pembayaran & langganan" dan "Langganan". Kirim nama menu yang benar-benar kamu lihat. Tutupi alamat emailmu, dan tidak perlu membatalkan apa pun.

**Uji 2, Gemini.** Simpan gambar `uji-hp/aikepake-25-contoh-coba-gratis.jpg`, kirim ke Gemini di obrolan baru, lalu ketik:
```
Kapan aku mulai ditagih, berapa, tiap berapa lama, dan gimana cara berhentinya?
```
Yang benar: ditagih setelah 3 hari, Rp129.000, tiap minggu, dibatalkan di Google Play paling lambat 24 jam sebelum uji cobanya habis. Kalau ada yang salah baca, kesalahannya justru masuk ke adegan 17.''',
 jawab=[
  ('Kalau udah telanjur kepotong, bisa balik?', 'Coba minta lewat Google Play secepatnya. Dalam 48 jam masih ada kemungkinan, tergantung pembeliannya. Lewat dari itu, hubungi pembuat aplikasinya.'),
  ('Di iPhone gimana?', 'Buka Pengaturan, ketuk namamu di paling atas, pilih Langganan. Kalau masih uji coba, batalkan paling lambat 24 jam sebelum habis.'),
  ('Kalau langganannya lewat pulsa operator?', 'Yang dibeli langsung di operator nggak muncul di Play Store. Ceknya di aplikasi operatormu.'),
  ('Kalau dibatalkan sekarang, langsung nggak bisa dipakai?', 'Biasanya masih bisa dipakai sampai masa yang sudah dibayar habis. Buat masa uji coba, baca dulu tulisannya, soalnya bisa beda.'),
  ('Aman nggak kirim screenshot ke Gemini?', 'Halaman coba gratis biasanya nggak ada data pribadinya. Kalau ada email atau nomor kartu, tutup dulu.'),
 ],
 caption='''Cara berhenti langganan aplikasi di Play Store, biar saldo nggak kepotong terus.

Hapus aplikasi saja nggak cukup. Kata Google Play, langganannya nggak ikut batal.

Caranya: buka Play Store, ketuk foto profil, Pembayaran & langganan, Langganan, pilih aplikasinya, terus Batalkan langganan.

Lain kali, sebelum pencet "coba gratis", screenshot halamannya, kirim ke Gemini AI, terus tanya:
"Kapan aku mulai ditagih, berapa, tiap berapa lama, dan gimana cara berhentinya?"

Cocokin lagi sama layarnya, AI bisa salah baca. Gemini gratis bisa, ada batas pakainya.

Barusan kamu cek, ada berapa langganan yang kamu lupa?

Suara dan gambar di video ini dibuat dengan AI. Aplikasi dan angkanya contoh.
Sumber: Bantuan Google Play.

#aikepake #geminiai #berhentilangganan #playstore #tipshp''',
 sematan='Buat yang pakai iPhone: buka Pengaturan, ketuk namamu di paling atas, terus Langganan. Kalau masih masa uji coba, batalinnya paling lambat 24 jam sebelum habis, ya. Lewat dari itu bisa keburu ditagih.',
 sematan_sumber='[Dukungan Apple](https://support.apple.com/en-us/118428), dibaca 2 Jan 2027.',
 cadangan='APLIKASINYA HILANG, TAGIHANNYA NGGAK',
)
