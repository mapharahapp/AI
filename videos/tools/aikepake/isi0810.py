# Isi naskah @aikepake 08, 09, 10 (28 Des 2026).
IG = lambda n, c, t: f"[@{n}, {t}](https://www.instagram.com/reel/{c})"

E08 = dict(
 no='08', file='aikepake-08-rumus-excel-lembur-lewat-tengah-malam-ai',
 judul='Lemburku Empat Jam, Kok Ditulis Minus Dua Puluh?!',
 kelompok='Kerja** (rumus Excel, rekap lembur)**'.replace('**', ''),
 jam='07.00–08.00', kenapa_jam='Orang kantor berangkat kerja di minggu rekap akhir bulan.',
 masalah='Yang lembur lewat tengah malam jamnya jadi minus di rekap. Yang ngerekap panik, lalu tergoda mengirim file berisi nama dan gaji satu kantor ke AI.',
 solusi='Solusinya: **jangan kirim datanya, ceritakan kasusnya.** AI cukup diberi tahu letak kolom dan satu kejadian anehnya, "ada yang pulang lewat tengah malam". Rumusnya dites di satu baris yang jawabannya sudah kamu tahu.',
 skor='8,5', skor_catatan='Perkiraan saya, bukan jaminan. Video 04 dulu saya beri 9 dan tayangannya cuma 200, tapi dikirim 6 kali. Topiknya dibutuhkan, pembukanya yang kalah. Sekarang pembukanya orang yang dirugikan, bukan tumpukan map.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Bayu memegang rekap bertuliskan −20 JAM dan protes'),
  ('Cermin yang dialami penonton minggu ini', 'Rekap lembur Desember, stok opname, dan tutup buku'),
  ('Kenapa disimpan?', 'Perintahnya tinggal disalin tiap akhir bulan'),
  ('Segar?', 'Video rumus Excel karyawan masih ramai 21 sampai 25 Desember 2026'),
  ('Sudah dibahas kreator Indonesia?', 'Rumus jam kerja sering. Kasus "lewat tengah malam jadi minus" tidak saya temukan di pencarian vidIQ 28 Desember'),
  ('Tanpa suara, gambarnya sudah janggal?', 'Ya. Lembur kok minus'),
 ],
 perlu_tahu='ini lanjutan video 04, jenis yang menurut review Senin layak digandakan. Nadia dan kantornya sama, jadi penonton lama langsung kenal.',
 rujukan=[
  (IG('dewimalini_', 'DhMKi9zIztT', '21 Des'), '**5,1 juta tayangan**', 'Satu tugas kantor musiman, satu rumus, langsung kelihatan hasilnya'),
  (IG('dewimalini_', 'DguegOMKf4q', '9 Des'), '**3 juta tayangan**', 'Jumlah orangnya disebut di awal supaya terasa beratnya'),
  (IG('sarmani_sasmita', 'Dege3zQR2nK', '15 Okt'), '**1 juta tayangan**', 'Rumus rentang waktu, tiap langkah berhenti sebentar'),
  (IG('fokus.excel', 'DgVvvfdBFr-', '29 Nov'), '**534 ribu tayangan**, 152 kali biasanya', 'Akun kecil bisa meledak dari satu lembar jadwal shift'),
  (IG('pulangtepat.waktu', 'DhUwZ1MS9Jp', '25 Des'), '**112 ribu tayangan** dalam 3 hari', 'Jadwal shift, tiga hari sebelum riset ini'),
 ],
 bedah=[
  ('Emosi', 'tidak terima, bingung, lega.'),
  ('Rasa penasaran', 'kok bisa orang kerja empat jam ditulis minus?'),
  ('Tiga kejutan', 'angka −20 di detik 0, alasan Excel salah hitung, dan AI yang ternyata tidak butuh file-nya.'),
  ('Alasan disimpan', 'satu perintah yang dipakai tiap akhir bulan.'),
  ('Celah yang kita isi', 'video lain memberi rumus jadi. Kita mengajari cara menceritakan kasusnya, supaya kepakai juga di masalah Excel yang lain.'),
 ],
 komentar=[
  ('"tinggal di foto/kirim file, kirim ke ai suruh hitung ai + langsung jadiin file excel, and finish" (video THR, dipotong)', '211'),
  ('"PERUSAHAAN MANA ADA JOBDESK SEPELE GINI" (video umur 500 karyawan)', '709'),
  ('"ga berlaku di tempat kerja saya" (video kerja di tanggal merah)', '1,8 ribu'),
 ],
 fakta=[
  ('Selesai pukul 01.00 dikurangi mulai pukul 21.00 jadi minus 20', '[Exceljet](https://exceljet.net/formulas/time-difference-in-hours-as-decimal-value): kalau jam selesai lebih kecil dari jam mulai, hasilnya negatif. Saya uji di LibreOffice: `=(C2-B2)*24` menghasilkan −20'),
  ('Rumus yang benar menghasilkan 4', 'Exceljet: `=MOD(C2-B2,1)` atau bentuk IF, dikali 24 untuk jam desimal. Saya uji di 45 baris contoh dan acak, sebagian lewat tengah malam. Kedua rumus benar di semua baris, rumus biasa minus tiap kali lewat tengah malam'),
  ('"Excel nggak tahu itu udah ganti hari"', 'Selnya cuma berisi jam tanpa tanggal, jadi 01.00 dibaca lebih awal dari 21.00. Exceljet menjelaskan hal yang sama'),
  ('Kadang yang muncul malah #####', 'Exceljet: Excel menampilkan # untuk waktu negatif kalau selnya berformat jam'),
  ('Contoh lembur 4 jam masih wajar', '[iNews, 10 Nov 2026](https://www.rctiplus.com/news/detail/inews/5513345/uu-pelindungan-ketenagakerjaan--waktu-kerja-40-jam--lembur-maksimal-4-jam-sehari): UU 27/2026 Pasal 116, lembur paling lama 4 jam sehari dan 18 jam seminggu. Tidak disebut di VO'),
  ('Gemini bisa dipakai gratis, ada batas pakainya', '[Bantuan Google](https://support.google.com/gemini/answer/16275805), dicek 27 Des 2026: pengguna tanpa paket mendapat batas standar'),
  ('Jawaban Gemini untuk perintah di layar', 'Kamu uji di aplikasi Gemini, 28 Des 2026 pukul 12.17 WIB: `=MOD(C2-B2, 1)*24`. Benar di 45 dari 45 baris, lihat bagian 12'),
 ],
 buang=[
  ('Tarif upah lembur.', 'Beda aturan hari kerja dan hari libur. Itu satu video sendiri.'),
  ('Lembur di tanggal merah.', 'Sudah penuh: ada video 1,2 juta dan 1,1 juta tayangan dari akun Indonesia.'),
  ('"AI pasti salah kalau tidak diberi tahu."', 'Belum tentu. Jadi VO cuma bilang kalimatnya jangan sampai ketinggalan.'),
  ('Menyuruh kirim file ke AI.', 'Isinya data orang lain.'),
  ('Istirahat dipotong otomatis.', 'Tiap kantor beda, jadi disebut sebagai batasan rumusnya.'),
 ],
 hook=[
  ('Lemburku empat jam, kok ditulis minus dua puluh?!', '8 kata. Orang yang dirugikan bicara langsung, angkanya absurd, dan bendanya ada di tangannya'),
  ('Pernah lembur, terus jamnya malah dipotong?', 'Tentang penonton. Semua yang pernah lembur langsung ingat slipnya sendiri'),
  ('Jangan kirim data gaji sekantor ke AI.', 'Tentang kebiasaan penonton, menahan orang di detik pertama'),
  ('Rekap lemburmu udah dicek belum bulan ini?', 'Tentang penonton, tapi gambarnya kurang mengejutkan'),
  ('Pulang jam satu pagi, dibayar minus.', 'Lucu dan pedih, tapi "dibayar" tidak tepat karena baru rekapnya'),
  ('Excel ngira kamu pulang sebelum berangkat.', 'Lucu, cocok untuk judul sampul cadangan'),
  ('Empat puluh orang lembur, satu rumus salah.', 'Rapi, tapi belum ada orangnya'),
  ('Rumus Excel ini bikin orang lembur rugi.', 'Mirip video lain'),
  ('AI bisa bikin rumus lembur dalam semenit.', 'Terdengar seperti iklan, waktunya juga belum diuji'),
  ('Lewat tengah malam, Excel langsung bingung.', 'Benar, tapi baru terasa setelah dijelaskan'),
 ],
 alur=[
  ('Hook', '1', 'Bayu protes sambil menunjukkan rekap bertuliskan −20 jam'),
  ('Latar belakang', '2–4', 'Hitung stok sampai pukul satu pagi, lalu Nadia merekap 40 orang'),
  ('Permasalahan', '5–9', 'Excel tidak tahu harinya berganti. Nadia hampir mengirim data satu kantor ke AI'),
  ('Solusi', '10–17', 'Ceritakan kasusnya, minta rumusnya, tes di baris Bayu, baru tarik'),
  ('CTA dan akhir', '18–19', 'Simpan untuk rekap bulan ini. Kalimat penutup kembali ke "minus dua puluh"'),
 ],
 vo=[
  '[angry] Lemburku empat jam, kok ditulis minus dua puluh?!',
  '[curious] Bayu ikut hitung stok akhir tahun. Mulai jam sembilan malam, pulang jam satu pagi.',
  '[curious] Yang ngerekap Nadia. Empat puluh orang, harus beres sore ini. Di Excel, dia cuma ngurangin jam selesai sama jam mulai.',
  '[dramatic] Masalahnya, Excel nggak tahu itu udah ganti hari. Satu dikurang dua puluh satu... ya minus dua puluh.',
  '[excited] Nadia hampir ngirim file-nya ke AI. Eits! [dramatic] Isinya nama sama gaji orang sekantor.',
  '[curious] Padahal AI nggak butuh datanya. Dia butuh ceritanya.',
  '[curious] Ketik gini di Gemini: buatkan rumus Excel buat hitung lembur. Mulai di kolom B, selesai di kolom C. Ada yang pulang lewat tengah malam. Hasilnya angka jam.',
  '[dramatic] Kalimat tengah malam itu jangan sampai ketinggalan. AI cuma sepintar cerita yang kamu kasih.',
  '[excited] Rumusnya keluar? Coba dulu di baris Bayu. Harusnya empat. Pas? Baru tarik ke bawah. [curious] Istirahatnya kurangin sendiri, ya.',
  '[excited] Simpan video ini buat rekap lembur bulan ini. [dramatic] Biar nggak ada lagi yang kerja empat jam... dihitung minus dua puluh.',
 ],
 vo_catatan='Kalau hasil rekamannya lewat 80 detik, buang "Istirahatnya kurangin sendiri, ya" dan pindahkan ke teks layar. Yang tidak boleh dibuang: "Isinya nama sama gaji orang sekantor" dan "Coba dulu di baris Bayu".\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "file" ditulis **fail** kalau salah baca. Subtitle memakai angka: 4 jam, −20, 21.00, 01.00.',
 shots=[
  ('Lemburku empat jam, kok ditulis minus dua puluh?!', '**H1** memenuhi layar: Bayu menyodorkan kertas rekap, Nadia di belakangnya memegang pipi. Isi kertas ditulis lewat kode', 'Di kertas: **LEMBUR BAYU: −20 JAM**, angkanya dilingkari merah · kecil "gambar AI, ilustrasi"', 'Tidak terima, setengah ketawa karena angkanya konyol'),
  ('Bayu ikut hitung stok akhir tahun.', '**H2**: Bayu menguap di antara rak gudang', '**STOK OPNAME AKHIR TAHUN**', 'Santai, mulai bercerita'),
  ('Mulai jam sembilan malam, pulang jam satu pagi.', 'H2 mendekat, jam digital di layar berputar dari 21.00 ke 01.00', '**21.00 → 01.00 = 4 JAM**', 'Capek, seperti ikut begadang'),
  ('Yang ngerekap Nadia. Empat puluh orang, harus beres sore ini.', '**H3**: Nadia menopang dagu di depan laptop, daftar 40 baris kosong turun di sampingnya', '**40 ORANG · SORE INI**', 'Agak terburu-buru'),
  ('Di Excel, dia cuma ngurangin jam selesai sama jam mulai.', 'Lembar Excel digambar ulang. Kolom A Nama, B Mulai, C Selesai, D Lembur. Rumusnya diketik di D2', '**=(C2-B2)*24** · "contoh data"', 'Biasa saja, seolah tidak ada yang salah'),
  ('Masalahnya, Excel nggak tahu itu udah ganti hari.', 'Garis waktu: 21.00 di ujung kanan, 01.00 di ujung kiri, garis tengah malam menyala', '**EXCEL CUMA LIHAT JAMNYA**', 'Seperti membuka rahasia'),
  ('Satu dikurang dua puluh satu... ya minus dua puluh.', 'Hitungan muncul satu per satu, sel D2 berubah merah', '1 − 21 = **−20**', 'Jeda di titik-titik, lalu datar'),
  ('Nadia hampir ngirim file-nya ke AI. Eits!', '**H4**: Nadia menahan pergelangan tangannya sendiri', '**EITS!**', 'Kaget di "eits"'),
  ('Isinya nama sama gaji orang sekantor.', 'Lembar Excel dengan kolom nama dan gaji diburamkan, cap jatuh di atasnya', '**JANGAN DIKIRIM** · nama dan gaji itu data orang', 'Turun, serius'),
  ('Padahal AI nggak butuh datanya. Dia butuh ceritanya.', '**H5**: Nadia bercerita ke laptop seperti ke teman dekat', '~~DATANYA~~ **CERITANYA**', 'Ringan, seperti baru sadar'),
  ('Ketik gini di Gemini: buatkan rumus Excel buat hitung lembur.', 'Kolom chat digambar ulang, kalimat diketik mengikuti suara', '**KETIK INI:** Buatkan rumus Excel buat hitung lembur. · kecil "Gemini gratis bisa, ada batas pakai"', 'Pelan, supaya bisa disalin'),
  ('Mulai di kolom B, selesai di kolom C.', 'Chat di atas, lembar Excel kecil di bawah. Kepala kolom B dan C menyala bergantian', 'Mulai di kolom B, selesai di kolom C.', 'Pelan'),
  ('Ada yang pulang lewat tengah malam. Hasilnya angka jam.', 'Kalimat "Ada yang pulang lewat tengah malam" distabilo kuning', 'Ada yang pulang lewat tengah malam. Hasilnya angka jam.', 'Tekan di "lewat tengah malam"'),
  ('Kalimat tengah malam itu jangan sampai ketinggalan.', 'Kalimat stabilo membesar memenuhi layar', '**INI KUNCINYA**', 'Tegas'),
  ('AI cuma sepintar cerita yang kamu kasih.', 'H5 mendekat ke wajah Nadia', '**AI CUMA SEPINTAR CERITA YANG KAMU KASIH**', 'Opini akun ini, yakin dan hangat'),
  ('Rumusnya keluar? Coba dulu di baris Bayu. Harusnya empat.', 'Kartu jawaban Gemini digambar ulang, rumusnya masuk ke D2, hasilnya 4', '**=MOD(C2-B2,1)*24** · hasil **4** ✓', 'Semangat, lalu menunggu hasilnya'),
  ('Pas? Baru tarik ke bawah. Istirahatnya kurangin sendiri, ya.', 'Gagang sel ditarik turun, kolom D terisi. Catatan kecil muncul di samping', '**BARU TARIK** · untuk lembur di bawah 24 jam · istirahat belum dipotong', 'Puas, lalu mengingatkan'),
  ('Simpan video ini buat rekap lembur bulan ini.', '**H6**: Bayu mengangkat empat jari, Nadia tertawa lega. Ikon simpan jatuh', '**SIMPAN BUAT REKAP AKHIR BULAN** · @aikepake', 'Hangat, mengajak'),
  ('Biar nggak ada lagi yang kerja empat jam... dihitung minus dua puluh.', 'H1 kembali dengan bingkai yang sama. Di kertas, 4 berubah lagi jadi −20', '**4 JAM ≠ −20 JAM**', 'Pelan. Menyambung ke kalimat pertama'),
 ],
 visual=[
  'Semua adegan bertokoh diberi tulisan **"gambar AI, ilustrasi"**, isi tabel diberi **"contoh data"**.',
  'Tulisan di kertas Bayu dibuat lewat kode. Model gambar tidak pernah diminta menulis angka.',
  'Huruf kolom A, B, C, D selalu kelihatan besar, karena "kolom B" gampang bikin bingung.',
  'Usulan review Senin yang belum kamu putuskan: label seri kecil **"AI YANG KEPAKE"** di pojok selama 3 detik pertama. Saya siapkan, tinggal bilang kalau tidak mau.',
 ],
 lembar='2. Lembar tokohnya **tidak perlu dibuat lagi**. Unggah berkas yang sudah kamu setujui: `tokoh/aikepake-tokoh-bayu.jpg` (CS-BAYU) dan `tokoh/aikepake-tokoh-nadia.jpg` (CS-NADIA). Kantor kosongnya (LOC-KANTOR) juga sudah ada: `higgsfield/aikepake-04/LOC-kantor.jpg`. Yang baru cuma gudangnya.',
 penanda='**Bayu** berkemeja hijau tua dengan satu pulpen oranye di saku. **Nadia** berjaket oranye, ransel hijau toska berpin kuning tergantung di kursi.',
 shopee_judul='ADA (cocok, tapi paling lemah dari tiga video)',
 shopee=[
  ('**Numpad USB** (paling cocok, buat input angka di laptop)', 'Adegan 4 dan 18, tergeletak di samping laptop', '`numpad usb`, `keyboard numerik laptop`'),
  ('Papan jalan', 'Adegan 2 dan 3, dipegang Bayu di gudang', '`papan jalan a4`, `clipboard kayu a4`'),
  ('Penyangga laptop', 'Tidak tampil, cocok untuk Story', '`stand laptop aluminium`'),
 ],
 shopee_catatan=['Penontonnya datang untuk rumus, jadi jangan berharap banyak klik dari video ini.'],
 seo=[
  ('gemini ai', '154.921 (27 Des)', 'VO, layar, caption, hashtag'),
  ('belajar excel', '23.748, naik 104,7% (28 Des)', 'caption, hashtag'),
  ('rumus excel lembur', 'di bawah 750 (28 Des)', 'VO, layar, baris pertama caption, hashtag'),
  ('rekap lembur, jam lembur lewat tengah malam', 'belum ada angkanya, dipakai karena persis masalahnya', 'VO, caption'),
 ],
 alt='Karyawan protes karena lembur empat jam tertulis minus dua puluh jam di rekap Excel, lalu diperbaiki dengan rumus dari Gemini',
 sampul='LEMBUR 4 JAM, DIHITUNG −20?', sampulA='Bayu menyodorkan rekap −20 JAM (H1).', sampulB='sobekan kertas rekap dengan −20 dilingkari spidol merah.',
 biaya=[
  ('Suara, 1 rekaman', '±600 kredit ElevenLabs'),
  ('7 prompt Muse, 2 hasil per prompt', '3,5 kredit Higgsfield (0,25 per gambar 2K)'),
  ('Animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Uji di HP-mu (sekali, sekitar 1 menit)
Buka Gemini, tempel kalimat ini, lalu kirim tangkapan layarnya ke sini:
```
Buatkan rumus Excel buat hitung lembur. Mulai di kolom B, selesai di kolom C. Ada yang pulang lewat tengah malam. Hasilnya angka jam.
```
Yang saya cek: rumusnya menghasilkan 4 untuk 21.00 sampai 01.00. Rumus yang tampil di adegan 16 akan disamakan dengan jawaban di HP-mu.''',
 jawab=[
  ('Kok hasilnya error?', 'Ganti koma di rumusnya jadi titik koma. Excel mengikuti pengaturan wilayah komputermu.'),
  ('Hasilnya malah 04:00 atau 0,17.', 'Ubah format selnya ke Angka, dan pastikan rumusnya dikali 24.'),
  ('Kenapa nggak kirim file-nya aja, kan cepat?', 'Boleh kalau datanya punyamu sendiri. Kalau ada nama dan gaji orang lain, cukup kirim ceritanya.'),
  ('Tarif lemburnya gimana?', 'Itu hitungan lain dan beda antara hari kerja dan hari libur. Rumus ini cuma menghitung jam.'),
 ],
 caption='''Lembur lewat tengah malam malah jadi minus di rekap? Rumus Excel-nya belum tahu kalau harinya udah ganti.

Data satu kantor nggak perlu dikirim ke AI. Ceritakan kasusnya aja. Ketik ini di Gemini, versi gratisnya bisa:
"Buatkan rumus Excel buat hitung lembur. Mulai di kolom B, selesai di kolom C. Ada yang pulang lewat tengah malam. Hasilnya angka jam."

Sebelum ditarik ke bawah, tes dulu di satu baris yang jawabannya kamu tahu. 21.00 sampai 01.00 harus keluar 4.

Rumus ini cuma buat lembur di bawah 24 jam, dan jam istirahatnya belum dipotong.

Kasus paling aneh di rekap kantormu apa?

Suara dan gambar di video ini dibuat dengan AI. Datanya cuma contoh.
Sumber rumus: Exceljet, diuji lagi di 45 baris contoh.

#aikepake #rumusexcel #belajarexcel #geminiai #lembur''',
 sematan='Bonus: rumusnya error? Ganti koma jadi titik koma: =MOD(C2-B2;1)*24. Excel ikut pengaturan wilayah komputermu. Kalau yang muncul malah 04:00, ubah format selnya ke Angka.',
 sematan_sumber='[Microsoft](https://learn.microsoft.com/en-us/office/troubleshoot/excel/formula-errors) untuk pemisah rumus, [Exceljet](https://exceljet.net/formulas/time-difference-in-hours-as-decimal-value) untuk rumus dan format angkanya. Dibaca 28 Des 2026.',
 cadangan='EXCEL NGIRA KAMU PULANG SEBELUM BERANGKAT',
)

E09 = dict(
 no='09', file='aikepake-09-bukti-transfer-palsu-editan-ai',
 judul='Udah Transfer, Bu! Masa Nggak Percaya?!',
 kelompok='Jualan dan Waspada AI (bukti transfer palsu)',
 jam='11.00–12.00', kenapa_jam='Menjelang jam makan siang, persis situasi di ceritanya.',
 masalah='Pembeli menyodorkan bukti transfer yang kelihatan sempurna, antrean panjang, dan penjual sungkan bilang uangnya belum masuk.',
 solusi='Solusinya satu aturan: **lihat HP-mu, bukan HP dia.** Ditambah satu kalimat sopan untuk minta pembeli menunggu.',
 skor='9', skor_catatan='Perkiraan saya, bukan jaminan. Alasannya: beritanya masih bulan ini, videonya tembus 10 juta di TikTok, dan ini lanjutan video 02 yang 1.538 tayangan, 8 simpanan, dan satu-satunya yang menghasilkan pengikut minggu lalu.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Sepuluh kotak nasi sudah di tangan pembeli, uangnya belum ada'),
  ('Cermin yang dialami penonton minggu ini', 'Siapa pun yang menerima transfer atau QRIS dan sungkan mengecek di depan pembeli'),
  ('Kenapa disimpan?', 'Ada satu aturan dan satu kalimat siap pakai untuk yang jaga toko'),
  ('Segar?', 'Kasus Bogor diumumkan polisi 17 Desember 2026, panduan Bank Indonesia terbit 11 November 2026'),
  ('Sudah dibahas kreator Indonesia?', 'Sudah, ramai. Sudut barunya: jangan minta AI menilai fotonya, dan kalimat sopan untuk menahan barang'),
  ('Tanpa suara, gambarnya sudah janggal?', 'Ya. Pembeli bertopi dan bermasker menyodorkan HP ke muka penjual'),
 ],
 perlu_tahu='review Senin mengusulkan topik ini sebagai lanjutan video 02, dan kamu belum menjawab usulan itu. Kalau kamu mau menahannya, slot siang bisa diganti cadangan "stiker QRIS ditukar".',
 rujukan=[
  ('[@jawapos.tv, 4 Des](https://www.tiktok.com/@jawapos.tv/video/7715395185647209748)', '**10 juta tayangan** TikTok', 'Pelaku yang malah marah duluan. Kita ambil ketegangannya, bukan rekamannya'),
  (IG('noonapay_', 'DguMLzUuJoZ', '9 Des'), '**3 juta tayangan**', 'Satu modus QRIS, satu cara cek'),
  (IG('usahabarengfani', 'Df_TP2iRyqI', '21 Nov'), '**1,5 juta tayangan**', 'Bicara sebagai sesama penjual, bukan sebagai polisi'),
  ('@jadi.ceritanyaaa, 3 Des', '**748 ribu tayangan** TikTok', 'Dua modus QRIS diceritakan seperti drama pendek'),
  ('@nitamustafa98, 14 Des', '**709 ribu tayangan** TikTok', 'Adu mulut soal bukti transfer, kalimat pertamanya langsung kutipan orang'),
 ],
 bedah=[
  ('Emosi', 'terdesak, sungkan, lalu tenang karena punya pegangan.'),
  ('Rasa penasaran', 'buktinya sempurna, terus salahnya di mana?'),
  ('Tiga kejutan', 'uangnya tidak ada padahal buktinya rapi, tersangka yang mengaku memakai AI, dan saran untuk tidak bertanya ke AI.'),
  ('Alasan disimpan', 'aturan pendek dan kalimat sopan yang bisa langsung dikasih ke penjaga toko.'),
  ('Celah yang kita isi', 'video lain mengajari cara mengenali foto editan. Kita bilang fotonya tidak perlu dinilai sama sekali.'),
 ],
 komentar=[
  ('"Buset maling nya galak bngt gk ada takut2 nye" (video Jawa Pos)', '76,9 ribu'),
  ('"modus tuh giliran ketahuan begitu"', '50,5 ribu'),
  ('"kalau orang semakin marah semakin emosi,itu tandanya sedang menutupi kesalahannya"', '3,5 ribu'),
  ('"tinggal tunjukin mutasi rekening beres gak perlu teriak…"', '1,4 ribu'),
 ],
 fakta=[
  ('"Bukti di HP pembeli itu cuma gambar"', '[Bank Indonesia, Cerita BI, 11 Nov 2026](https://www.bi.go.id/id/publikasi/ruang-media/cerita-bi/Pages/cara-memastikan-pembayaran-qris-benar-benar-masuk.aspx): bukti di ponsel "sejatinya hanyalah gambar", bisa diedit, dibuat dengan AI, atau bukti lama yang dipakai ulang'),
  ('Nyalakan notifikasi, kalau tidak bunyi cek riwayat transaksi, barang jangan diserahkan dulu', 'Halaman BI yang sama. BI juga menulis pembeli jujur tidak dirugikan kalau diminta menunggu'),
  ('Bogor: polisi menangkap pembeli 68 kg ayam beku, bukti transfernya editan', '[Radar Bogor, 17 Des 2026](https://radarbogor.jawapos.com/kabupaten-bogor/2612170037/beli-68-kg-ayam-frozen-pakai-bukti-transfer-editan-pria-di-bogor-ditangkap-polisi). "Sekitar 68 kg", pemilik toko mengecek rekening dan uangnya tidak masuk. Belum ada putusan, jadi di layar ditulis "menurut polisi"'),
  ('Surabaya: tersangka mengaku mengedit bukti pakai aplikasi AI', '[Memorandum, 28 Mei 2026](https://memorandum.disway.id/amp/160227/modus-baru-penipuan-di-surabaya-manfaatkan-aplikasi-ai-untuk-manipulasi-bukti-transfer-qris): polisi menyebut tersangka mengaku empat kali memakai bukti QRIS yang diedit dengan AI. Ketahuan setelah pemilik toko mencocokkan mutasi'),
  ('Kalau sudah terlanjur: bank atau penyedia pembayaran dulu, lalu BI 131', 'Halaman BI yang sama: BICARA 131, bicara@bi.go.id'),
 ],
 buang=[
  ('Nama aplikasi AI yang dipakai pelaku.', 'Jadinya memberi petunjuk.'),
  ('Kasus toko emas Cikini.', 'Nilainya beda antar media (13,8 juta dan 18,3 juta).'),
  ('Kasus mobil rental di Kabupaten Banjar.', 'Unsur AI-nya cuma dugaan di tulisan media, bukan keterangan polisi.'),
  ('Ciri-ciri bukti palsu (huruf, jarak, warna).', 'Editan sekarang rapi. Mengandalkan mata malah bikin penjual merasa aman.'),
  ('"Yang marah pasti penipu."', 'Tidak adil. Orang jujur juga bisa kesal. Aturannya tetap sama: tunggu.'),
 ],
 hook=[
  ('Udah transfer, Bu! Masa nggak percaya?!', '6 kata. Dialog yang pernah didengar tiap penjual, dan nadanya langsung menekan'),
  ('Kamu pernah sungkan ngecek transferan di depan pembeli?', 'Tentang penonton, tepat di rasa tidak enaknya'),
  ('Bukti transfernya sempurna. Uangnya nggak ada.', 'Kontras paling pendek, kuat juga untuk sampul'),
  ('Yang jaga tokomu tahu aturan ini belum?', 'Tentang penonton yang punya karyawan'),
  ('Warungmu rame? Ini yang diincar penipu.', 'Tentang penonton, tapi agak menakut-nakuti'),
  ('Enam puluh delapan kilo ayam, dibayar gambar.', 'Lucu dan ada beritanya, tapi baru terasa setelah dijelaskan'),
  ('Centang hijau itu belum tentu uang.', 'Bagus untuk teks layar, kurang ada orangnya'),
  ('Jangan suruh AI ngecek bukti transfer.', 'Sudutnya baru, cocok untuk versi kedua'),
  ('Bank Indonesia bilang ini cuma gambar.', 'Berwibawa, tapi kaku'),
  ('Pembeli paling galak hari ini belum bayar.', 'Seru, tapi menuduh'),
 ],
 alur=[
  ('Hook', '1', 'Pembeli bertopi dan bermasker menyodorkan HP ke Bu Tini'),
  ('Latar belakang', '2–4', 'Warung penuh, bukti di layar rapi, tapi uangnya tidak ada'),
  ('Permasalahan', '5–8', 'Dua kasus nyata, lalu godaan untuk bertanya ke AI'),
  ('Solusi', '9–16', 'Lihat HP sendiri, cek notifikasi dan riwayat, tahan barangnya dengan sopan'),
  ('CTA dan akhir', '17–18', 'Simpan untuk yang jaga toko. Kalimat penutup kembali ke bukti transfer'),
 ],
 vo=[
  '[angry] Udah transfer, Bu! Masa nggak percaya?!',
  '[curious] Jam makan siang. Sepuluh kotak nasi udah di tangannya, antrean panjang. Di layar HP-nya semua beres: centang hijau, nominalnya pas, jamnya barusan.',
  '[dramatic] Yang nggak ada cuma satu. Uangnya.',
  '[curious] Bulan ini di Bogor, polisi menangkap pembeli enam puluh delapan kilo ayam beku. Bukti transfernya editan. Di Surabaya, tersangkanya ngaku ngedit pakai AI.',
  '[curious] Terus, dicek pakai AI aja? [dramatic] Jangan. Buat urusan uang, kamu nggak butuh tebakan.',
  '[excited] Bank Indonesia bilang, bukti di HP pembeli itu cuma gambar. Jadi aturannya satu: lihat HP-mu, bukan HP dia.',
  '[curious] Nyalain notifikasi uang masuk. Nggak ada bunyi? Buka riwayat transaksi, cocokin nominal sama jamnya. [dramatic] Belum masuk, barang belum jalan.',
  '[excited] Ngomongnya gampang. Maaf Kak, di HP saya belum masuk. Tunggu sebentar, ya. Yang beneran bayar nggak rugi disuruh nunggu. [curious] Yang makin galak? Ya tetap nunggu.',
  '[excited] Simpan video ini buat yang jaga toko. [dramatic] Soalnya bukti transfer bisa dibikin siapa aja. Uang masuk... nggak bisa.',
 ],
 vo_catatan='Kalau hasil rekamannya lewat 80 detik, buang "Di Surabaya, tersangkanya ngaku ngedit pakai AI" dan pindahkan ke teks layar. Yang tidak boleh dibuang: "Buka riwayat transaksi, cocokin nominal sama jamnya".\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "HP" ditulis **hape** kalau salah baca. Subtitle memakai angka: 10 kotak, 68 kilo.',
 shots=[
  ('Udah transfer, Bu! Masa nggak percaya?!', '**H1** memenuhi layar: pembeli menyodorkan HP, sepuluh kotak nasi sudah di tangannya, Bu Tini menyipitkan mata', 'Di spanduk kosong: **"UDAH TRANSFER, BU!"** · kecil "gambar AI, ilustrasi"', 'Suara pembeli yang mendesak, agak membentak'),
  ('Jam makan siang. Sepuluh kotak nasi udah di tangannya, antrean panjang.', 'H1 mendekat ke dua kantong nasi kotak, label harga menempel', '**10 NASI KOTAK · Rp250.000** · "contoh"', 'Cepat, suasana warung ramai'),
  ('Di layar HP-nya semua beres: centang hijau, nominalnya pas, jamnya barusan.', '**H2**: HP pembeli dari dekat. Bukti transfer contoh digambar di layarnya, tiga bagian menyala bergantian', '✓ **BERHASIL** · Rp250.000 · 11.42 · "contoh, bukan aplikasi asli"', 'Meyakinkan, seperti ikut percaya'),
  ('Yang nggak ada cuma satu. Uangnya.', 'Layar terbelah: HP hitam pembeli penuh centang, HP toska Bu Tini kosong', '**HP DIA: BERHASIL · HP-MU: BELUM ADA UANG MASUK**', 'Senyap sebentar sebelum "uangnya"'),
  ('Bulan ini di Bogor, polisi menangkap pembeli enam puluh delapan kilo ayam beku.', '**H3**: tumpukan ayam beku di samping laci kas yang kosong', '**BOGOR, DES 2026: ±68 KG AYAM BEKU** · Radar Bogor, menurut polisi · "ilustrasi"', 'Seperti membawa kabar'),
  ('Bukti transfernya editan. Di Surabaya, tersangkanya ngaku ngedit pakai AI.', 'Dua kartu berita digambar ulang, kota dan bulannya muncul bergantian', '**SURABAYA, MEI 2026: DIEDIT PAKAI AI** · Memorandum, pengakuan tersangka menurut polisi', 'Makin pelan di "pakai AI"'),
  ('Terus, dicek pakai AI aja? Jangan.', 'Kolom chat berisi "Ini asli nggak?", lalu dicoret merah', '~~"INI ASLI NGGAK?"~~ **JANGAN**', 'Tanya santai, jawab tegas'),
  ('Buat urusan uang, kamu nggak butuh tebakan.', 'Kartu jawaban AI contoh bertuliskan "Kemungkinan asli" retak', '**KAMU BUTUH UANGNYA** · "contoh jawaban"', 'Opini akun ini, yakin'),
  ('Bank Indonesia bilang, bukti di HP pembeli itu cuma gambar.', 'Bukti transfer dari adegan 3 lepas dari HP dan jatuh seperti selembar foto', '**"SEJATINYA HANYALAH GAMBAR"** · Bank Indonesia, 11 Nov 2026', 'Jelas, seperti mengutip'),
  ('Jadi aturannya satu: lihat HP-mu, bukan HP dia.', '**H4**: Bu Tini membaca HP-nya sendiri, tangan kirinya menutup kotak nasi', '**LIHAT HP-MU, BUKAN HP DIA**', 'Titik balik, paling mantap'),
  ('Nyalain notifikasi uang masuk. Nggak ada bunyi?', 'Layar HP toska digambar ulang, tombol notifikasi digeser menyala', '**1. NOTIFIKASI UANG MASUK: NYALA**', 'Langkah demi langkah'),
  ('Buka riwayat transaksi, cocokin nominal sama jamnya.', 'Daftar riwayat contoh. Kaca pembesar mencari 250.000 pukul 11.42 dan tidak menemukan', '**2. CEK RIWAYAT: NOMINAL + JAM** · "contoh, nama menunya beda tiap aplikasi"', 'Pelan, supaya bisa diikuti'),
  ('Belum masuk, barang belum jalan.', 'H4 mendekat ke tangan yang menahan kotak nasi', '**BELUM MASUK = BELUM JALAN**', 'Pendek dan tegas'),
  ('Ngomongnya gampang. Maaf Kak, di HP saya belum masuk. Tunggu sebentar, ya.', '**H5**: Bu Tini tersenyum sambil mengangkat telapak tangan. Balon percakapan muncul', '**"MAAF KAK, DI HP SAYA BELUM MASUK. TUNGGU SEBENTAR, YA."**', 'Ramah, benar-benar seperti di warung'),
  ('Yang beneran bayar nggak rugi disuruh nunggu.', '**H6**: Bu Tini menyerahkan nasi kotak ke pembeli lain, notifikasi masuk di HP toska', '**✓ UANG MASUK** · "contoh"', 'Hangat'),
  ('Yang makin galak? Ya tetap nunggu.', 'H5 lagi, kamera bergeser ke bahu si pembeli. Jam pasir kecil berputar', '**TETAP NUNGGU**', 'Datar, sedikit jail'),
  ('Simpan video ini buat yang jaga toko.', 'H6 mundur pelan, ikon simpan jatuh ke meja', '**SIMPAN BUAT YANG JAGA TOKO** · @aikepake', 'Hangat, mengajak'),
  ('Soalnya bukti transfer bisa dibikin siapa aja. Uang masuk... nggak bisa.', 'H1 kembali dengan bingkai yang sama. Bukti di HP pembeli memudar', '**BUKTI BISA DIBIKIN. UANG MASUK NGGAK BISA.**', 'Pelan. Menyambung ke "Udah transfer, Bu!"'),
 ],
 visual=[
  'Warna jadi petunjuk: HP pembeli **hitam**, HP Bu Tini **toska**. Penonton langsung paham HP mana yang harus dilihat.',
  'Wajah pembeli tidak pernah kelihatan. Dia tokoh rekaan dan tidak menggambarkan tersangka di berita, jadi tidak muncul di adegan 5 dan 6.',
  'Bukti transfer dan riwayat digambar ulang tanpa logo bank, nama, dan nomor rekening, diberi tulisan **"contoh"**.',
  'Tidak memakai rekaman CCTV atau potongan berita.',
 ],
 lembar='2. **Baju Bu Tini ganti mulai video ini**, sesuai aturan ganti baju tiap 6 sampai 8 video. Buat **CS-BU TINI 2** dan **CS-PEMBELI** lebih dulu, pilih satu hasil terbaik, lalu pakai hasil itu sebagai acuan di semua adegan. LOC-WARUNG sudah ada di riwayat Higgsfield-mu dari video 01.',
 penanda='**Bu Tini** berkacamata bulat toska, blus magenta bintik putih, celemek hijau tua, sendok kayu di saku. **Pembeli** bergelang benang merah di tangan kanan dan wajahnya tidak pernah kelihatan.',
 shopee_judul='ADA (paling kuat dari tiga video)',
 shopee=[
  ('**Stand QRIS akrilik** (paling cocok)', 'Adegan 15 dan 17, di atas meja', '`stand qris akrilik`, `akrilik qris berdiri`'),
  ('**Dudukan HP di meja kasir**', 'Adegan 15 dan 17, menyangga HP Bu Tini', '`holder hp meja`, `stand hp kasir`'),
  ('Tanda tulisan "tunggu notifikasi masuk"', 'Tidak tampil, cocok untuk Story', '`acrylic sign kasir`, `papan akrilik custom`'),
 ],
 shopee_catatan=['Speaker notifikasi pembayaran biasanya disewa atau dibeli lewat penyedia QRIS-nya, jadi jangan ambil dari penjual sembarangan.'],
 seo=[
  ('qris', '120.214 (28 Des)', 'layar, caption, hashtag'),
  ('bukti transfer palsu', 'di bawah 750 (28 Des)', 'VO, baris pertama caption, hashtag'),
  ('cara cek bukti transfer palsu', 'di bawah 750 (28 Des)', 'caption'),
  ('bisnis online', '36.873 (27 Des)', 'caption'),
 ],
 alt='Pembeli bermasker menyodorkan bukti transfer di HP, pemilik warung mengecek uang masuk di HP miliknya sendiri',
 sampul='BUKTINYA ADA, UANGNYA NGGAK', sampulA='pembeli menyodorkan HP ke Bu Tini (H1).', sampulB='bukti transfer contoh yang dicap merah CUMA GAMBAR.',
 biaya=[
  ('Suara, 1 rekaman', '±580 kredit ElevenLabs'),
  ('8 prompt Muse, 2 hasil per prompt (warung sudah ada)', '4 kredit Higgsfield (0,25 per gambar 2K)'),
  ('Animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Sebelum produksi
Tidak ada uji AI di video ini. Kalau kamu punya aplikasi merchant atau m-banking, buka sekali menu notifikasi dan riwayat transaksinya, lalu bilang apakah urutannya masuk akal. **Jangan kirim tangkapan layarnya**, isinya data pribadi.''',
 jawab=[
  ('Transfer kan kadang telat masuk?', 'Bisa. Makanya barangnya ditahan sampai masuk, pembelinya tidak perlu dituduh.'),
  ('Kalau antreannya panjang?', 'Nyalakan notifikasi bersuara. Kamu cukup dengar, tidak perlu buka HP tiap pesanan.'),
  ('Aku udah terlanjur ketipu, gimana?', 'Simpan bukti dan rekaman, lapor ke bank atau penyedia pembayaranmu. Kalau tidak ditanggapi, hubungi Bank Indonesia di 131.'),
  ('Kenapa nggak tanya AI aja?', 'AI cuma menilai gambarnya. Uangnya ada atau tidak, itu cuma kelihatan di akunmu.'),
 ],
 caption='''Bukti transfer palsu sekarang bisa rapi banget: centang hijau, nominal pas, jamnya barusan. Uangnya aja yang nggak ada.

Fotonya nggak usah dinilai asli atau editan. Ini urutannya:
1. Nyalain notifikasi uang masuk, transfer maupun QRIS.
2. Nggak ada bunyi? Buka riwayat transaksi di HP-mu, cocokin nominal dan jamnya.
3. Belum masuk, barangnya jangan jalan dulu.

Kalimat yang bisa kamu pakai: "Maaf Kak, di HP saya belum masuk. Tunggu sebentar, ya."

Kamu pernah disodorin bukti transfer yang uangnya nggak masuk?

Suara dan gambar di video ini dibuat dengan AI. Nominal dan tampilannya cuma contoh.
Sumber: Bank Indonesia (11 Nov 2026), Radar Bogor (17 Des 2026), Memorandum (28 Mei 2026).

#aikepake #qris #buktitransferpalsu #umkm #waspadapenipuan''',
 sematan='Bonus: sudah terlanjur ketipu? Simpan buktinya, lapor dulu ke bank atau penyedia pembayaranmu. Kalau belum beres, hubungi Bank Indonesia di nomor 131 atau email bicara@bi.go.id.',
 sematan_sumber='[Bank Indonesia, Cerita BI](https://www.bi.go.id/id/publikasi/ruang-media/cerita-bi/Pages/cara-memastikan-pembayaran-qris-benar-benar-masuk.aspx), dibaca 28 Des 2026.',
 cadangan='LIHAT HP-MU, BUKAN HP DIA',
)

E10 = dict(
 no='10', file='aikepake-10-ai-tebak-pin-dari-gerakan-jari',
 judul='PIN-ku Ketahuan? Layarnya Kan Nggak Kelihatan!',
 kelompok='Waspada AI dan Kabar AI (privasi)',
 jam='17.00–18.00', kenapa_jam='Orang pulang kerja, buka HP di tempat umum.',
 masalah='Video "AI bisa menebak PIN dari gerakan jari" sudah ditonton jutaan kali. Penonton tidak tahu mana yang terbukti dan mana yang belum, apalagi harus berbuat apa.',
 solusi='Solusinya: **takut secukupnya, tapi tangannya ikut ditutup.** Login pakai sidik jari atau wajah, tutupi tangan saat mengetik PIN, tutup kamera saat video call.',
 skor='9', skor_catatan='Perkiraan saya, bukan jaminan. Beritanya baru 12 hari, videonya 5 juta tayangan di Instagram, dan belum ada kreator Indonesia di pencarian saya yang memisahkan bagian terbukti dari bagian yang belum.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Nadia mendekap HP dan menatap kamera laptop dengan panik'),
  ('Cermin yang dialami penonton minggu ini', 'Semua orang mengetik PIN di depan orang, CCTV, atau saat video call'),
  ('Kenapa disimpan?', 'Tiga kebiasaan pendek yang bisa langsung dilakukan'),
  ('Segar?', 'Klaimnya muncul 16 Desember 2026, uji The Verge menyusul 17 Desember'),
  ('Sudah dibahas kreator Indonesia?', 'Sudah, dan ada yang di atas 500 ribu. Sudut barunya: cek kebenarannya dulu. Pencarian YouTube Indonesia untuk sudut ini kosong'),
  ('Tanpa suara, gambarnya sudah janggal?', 'Ya. Orang ketakutan pada laptop yang diam'),
 ],
 perlu_tahu='@realmrbert memperagakan aplikasi buatannya menemukan PIN di percobaan ketiga. Itu peragaan kreatornya sendiri dan tidak bisa saya cek. Jadi VO tidak bilang PIN mustahil ketebak, cuma bilang buktinya masih tipis. Cara atau perintahnya juga tidak kita tampilkan.',
 rujukan=[
  (IG('arieladhidevara', 'DhEbJADtZ_Y', '18 Des'), '**5 juta tayangan**, 528 kali biasanya', 'Tulisan yang disembunyikan ternyata terbaca'),
  ('@ariel_tech, Des 2026', '**2 juta tayangan** TikTok', 'Versi TikTok dari peragaan yang sama'),
  (IG('realmrbert', 'DhP5Z3EhfWn', '22 Des'), '**805 ribu tayangan**', 'Peringatan dulu, lalu peragaan dari belakang HP, ditutup saran menutup tangan'),
  ('@fanzzgadget, 17 Des', '**576 ribu tayangan** TikTok', 'Kabar disampaikan sehari setelah muncul'),
  (IG('bramzed_', 'DhC7Z54RzML', '17 Des'), '**268 ribu tayangan**', 'Satu pertanyaan besar di awal'),
 ],
 bedah=[
  ('Emosi', 'panik, ragu, lega, lalu mau berbuat sesuatu.'),
  ('Rasa penasaran', 'layarnya tidak kelihatan, kok bisa ketebak?'),
  ('Tiga kejutan', 'jempolnya yang dibaca, tesnya ternyata tipis, dan tulisan tangan yang justru berhasil dibaca.'),
  ('Alasan disimpan', 'tiga kebiasaan pendek sebelum membuka m-banking.'),
  ('Celah yang kita isi', 'video lain berhenti di rasa takut. Kita menyebut mana yang belum terbukti.'),
 ],
 komentar=[
  ('"Kyknya habis ni semua bank harus kasi urutan angka acak"', '864'),
  ('"cara singkat spy aman… fake touch"', '426'),
  ('"Abang ini sebenarnya edukasi masyarakat atau mengajari penjahat"', '62'),
  ('**"Berarti better sidik jari aja ya dr pd pin"**', '11'),
 ],
 fakta=[
  ('Lima video, layar tidak kelihatan, empat PIN masuk daftar tebakan', '[Android Authority, 17 Des 2026](https://androidauthority.com/gpt-6-3-astra-phone-pin-guessing-intelligence-interview-3747449) dan [GIGAZINE, 17 Des](https://gigazine.net/gsc_news/en/20261217-ai-can-guess-pin/): GPT-6.3 Astra 4 dari 5, PIN 4 angka acak. Yang mengetes perusahaan bernama Intelligence, unggahannya 16 Desember'),
  ('Tiap video boleh menebak sepuluh kali', 'Android Authority: satu daftar berisi 10 kemungkinan per video'),
  ('Yang kelihatan cuma belakang HP dan sebagian tangan', '[XenoSpectrum](https://xenospectrum.com/en/gpt-6-3-astra-phone-pin-video-inference-demo/): garis di video melacak gerak jempol'),
  ('Cara ngetesnya tidak dibuka', 'Android Authority: perusahaannya belum tentu merilis metode, perintah, atau videonya. Klipnya juga ada suaranya, dan versi tanpa suara tidak dites'),
  ('Wartawan The Verge mencoba, hasilnya ngawur', '[The Next Web, 20 Des 2026](https://thenextweb.com/news/gpt-6-3-astra-privacy-viral-clips-pin-shredded-documents): nyaris tebakan acak, di satu percobaan tingkat yakinnya 5% atau kurang'),
  ('Tulisan tangan terbaca dari gerak pulpen', 'The Next Web: kalimat pendek terbaca kata per kata beberapa kali, kertasnya tidak diperlihatkan'),
  ('Tutupi tangan yang mengetik', 'XenoSpectrum menyarankan menutup seluruh area tangan. [USENIX Security 2022](https://www.usenix.org/conference/usenixsecurity22/presentation/cardaioli): di mesin ATM, menutup sebagian tidak cukup, perlu seluruh tombolnya'),
  ('Login m-banking bisa pakai sidik jari atau wajah', '[BCA](https://www.bca.co.id/id/informasi/edukatips/2022/10/21/01/50/Fitur-Biometrik-Bikin-Lancar-Akses-myBCA): biometrik myBCA hanya untuk login. Karena itu VO bilang transfer "biasanya" tetap minta PIN'),
 ],
 buang=[
  ('"AI pasti bisa menebak PIN-mu."', 'Baru lima video dari satu perusahaan, dan [XenoSpectrum](https://xenospectrum.com/en/gpt-6-3-astra-phone-pin-video-inference-demo/) menulis belum ada pembuktian dari pihak lain.'),
  ('Dokumen hancur yang disusun ulang AI.', 'Belum terverifikasi dan terkait dokumen politik.'),
  ('Perintah atau cara mengulang tesnya.', 'Bisa ditiru orang jahat.'),
  ('Hasil AI lain di tes yang sama.', 'Gemini 1 dari 5, Claude menolak. Ceritanya jadi adu merek.'),
  ('"Tenang, salah tiga kali diblokir."', 'Dua dari empat PIN itu kena di tiga tebakan pertama, jadi tidak menenangkan.'),
 ],
 hook=[
  ('Loh, PIN-ku ketahuan? Layarnya kan nggak kelihatan!', '7 kata. Orang panik bicara langsung, dan pertanyaannya belum terjawab'),
  ('Kamu nutupin layarnya. Jempolmu gimana?', 'Tentang penonton, membalik kebiasaan yang dikira aman'),
  ('Benar nggak AI bisa nebak PIN-mu?', 'Tentang penonton, untuk yang sudah melihat video viralnya'),
  ('Coba tebak PIN ini dari jempolnya.', 'Mengajak main, tapi terasa mengajari caranya'),
  ('Kamu ngetik PIN sambil video call?', 'Tentang penonton, sempit tapi mengena'),
  ('Empat dari lima PIN ini ketebak.', 'Angkanya kuat, tapi butuh penjelasan dulu'),
  ('AI baca tulisanku tanpa lihat kertasnya.', 'Terdengar seperti pengalaman pribadi, jadi tidak dipakai'),
  ('Video PIN yang viral itu dilebih-lebihkan.', 'Jujur, tapi mematikan rasa penasaran'),
  ('Mulai sekarang, tutup juga tanganmu.', 'Langsung ke saran, belum ada alasannya'),
  ('Kamera laptop lihat jempolmu.', 'Pendek dan seram, agak menakut-nakuti'),
 ],
 alur=[
  ('Hook', '1', 'Nadia mendekap HP dan menatap laptop dengan panik'),
  ('Latar belakang', '2–5', 'Jempolnya yang kelihatan. Tes yang ramai sejak pertengahan Desember'),
  ('Permasalahan', '6–10', 'Tesnya tipis dan gagal diulang wartawan, tapi tulisan tangan berhasil terbaca'),
  ('Solusi', '11–16', 'Takut secukupnya: sidik jari, tutup tangan, tutup kamera'),
  ('CTA dan akhir', '17–18', 'Simpan. Kalimat penutup kembali ke "layarnya nggak kelihatan"'),
 ],
 vo=[
  '[surprised] Loh, PIN-ku ketahuan? Layarnya kan nggak kelihatan!',
  '[dramatic] Layarnya memang nggak kelihatan. Jempolnya yang kelihatan.',
  '[curious] Ini lagi rame sejak pertengahan Desember. Lima video orang ngetik PIN dikasih ke AI baru dari pembuat ChatGPT. Katanya, empat ketebak.',
  '[dramatic] Serem? Bentar. [curious] Tiap video, AI-nya boleh nebak sepuluh kali. Videonya cuma lima. Cara ngetesnya juga nggak dibuka.',
  '[curious] Wartawan The Verge nyoba sendiri. Hasilnya... ngawur.',
  '[excited] Yang berhasil malah tulisan tangan. Kertasnya disembunyiin, AI baca dari gerak pulpennya!',
  '[dramatic] Jadi takutnya secukupnya aja. Tapi nutupnya sekalian.',
  '[curious] Selama ini yang kamu tutupin layarnya, kan? Mulai sekarang, tangannya juga.',
  '[excited] Login m-banking, pakai sidik jari atau wajah. Transfer biasanya tetap minta PIN, jadi tutupin tangan yang ngetik. Lagi video call? Tutup dulu kameranya.',
  '[excited] Simpan video ini sebelum buka m-banking lagi. [dramatic] Karena yang ngintip sekarang... belum tentu lihat layarmu.',
 ],
 vo_catatan='Ini yang paling pendek dari tiga video, dan memang tidak perlu diulur. Yang tidak boleh dibuang: "Videonya cuma lima. Cara ngetesnya juga nggak dibuka", karena bagian itu yang bikin videonya jujur.\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "The Verge" ditulis **de verj** kalau salah baca, "ChatGPT" ditulis **cet ji-pi-ti**. Subtitle memakai angka: 5 video, 4 ketebak, 10 kali.',
 shots=[
  ('Loh, PIN-ku ketahuan? Layarnya kan nggak kelihatan!', '**H1** memenuhi layar: Nadia mendekap HP dan mundur dari laptopnya. Empat kotak PIN terbuka satu per satu di atas', '**5 2 8 0** · "contoh" · kecil "gambar AI, ilustrasi"', 'Kaget, setengah berbisik ke diri sendiri'),
  ('Layarnya memang nggak kelihatan. Jempolnya yang kelihatan.', '**H2**: Nadia mengetik di HP, yang tampak cuma punggung HP dan jempolnya. Garis merah mengikuti jempol', '**YANG KELIHATAN CUMA JEMPOLNYA**', 'Pelan, seperti membuka rahasia'),
  ('Ini lagi rame sejak pertengahan Desember.', 'Lembar kalender 16 Des 2026, kartu video bertumpuk di belakangnya', '**16 DES 2026: VIRAL**', 'Santai, membawa kabar'),
  ('Lima video orang ngetik PIN dikasih ke AI', 'Lima kartu video digambar ulang, semuanya cuma punggung HP', '**5 VIDEO · PIN 4 ANGKA**', 'Menghitung'),
  ('baru dari pembuat ChatGPT. Katanya, empat ketebak.', 'Empat dari lima kartu menyala merah', '**4 DARI 5 KETEBAK** · GPT-6.3 Astra, tes perusahaan Intelligence', 'Tekan di "katanya"'),
  ('Serem? Bentar. Tiap video, AI-nya boleh nebak sepuluh kali.', 'Satu kartu membuka daftar 10 tebakan, salah satunya dilingkari', '**1 VIDEO = 10 TEBAKAN** · "contoh daftar"', 'Mengerem, seperti menahan bahu teman'),
  ('Videonya cuma lima. Cara ngetesnya juga nggak dibuka.', 'Angka 5 mengecil sendirian di layar luas, map bertuliskan CARA TES tergembok', '**CUMA 5 VIDEO · CARANYA NGGAK DIBUKA**', 'Datar, menyebut fakta'),
  ('Wartawan The Verge nyoba sendiri. Hasilnya... ngawur.', 'Deretan tebakan acak berjatuhan, semuanya dicoret', '**DICOBA ULANG: NGAWUR** · The Verge, lewat The Next Web, 20 Des 2026', 'Jeda di titik-titik, lalu geli'),
  ('Yang berhasil malah tulisan tangan.', '**H3**: Nadia menulis di balik buku yang berdiri, yang kelihatan cuma ujung pulpennya', '**YANG BERHASIL: TULISAN TANGAN**', 'Kejutan'),
  ('Kertasnya disembunyiin, AI baca dari gerak pulpennya!', 'H3 mendekat ke ujung pulpen, garis kuning menulis "beli telur" di udara', '**DARI GERAK PULPENNYA** · "contoh"', 'Takjub'),
  ('Jadi takutnya secukupnya aja. Tapi nutupnya sekalian.', '**H4**: Nadia mengerudungi kepala dan HP-nya dengan kardigan', '**TAKUT SECUKUPNYA, NUTUPNYA SEKALIAN**', 'Opini akun ini, sambil senyum'),
  ('Selama ini yang kamu tutupin layarnya, kan?', 'H2 lagi, layar HP diberi tanda gembok, jempolnya dilingkari merah', '**LAYAR ✓ · TANGAN ?**', 'Mengajak mengingat'),
  ('Mulai sekarang, tangannya juga.', '**H5**: telapak kiri Nadia menutupi tangan yang mengetik', '**TANGANNYA JUGA**', 'Mantap'),
  ('Login m-banking, pakai sidik jari atau wajah.', '**H6**: jempol menempel di layar gelap, cahaya hijau menyala', '**1. LOGIN: SIDIK JARI ATAU WAJAH**', 'Langkah demi langkah'),
  ('Transfer biasanya tetap minta PIN, jadi tutupin tangan yang ngetik.', 'H5 mendekat ke telapak tangan yang jadi atap', '**2. NGETIK PIN: TUTUPIN TANGANNYA**', 'Jelas'),
  ('Lagi video call? Tutup dulu kameranya.', '**H7**: jari menggeser penutup di atas kamera laptop', '**3. VIDEO CALL: TUTUP KAMERANYA**', 'Ringan'),
  ('Simpan video ini sebelum buka m-banking lagi.', 'H7 mundur pelan, ikon simpan jatuh', '**SIMPAN DULU** · @aikepake', 'Hangat, mengajak'),
  ('Karena yang ngintip sekarang... belum tentu lihat layarmu.', 'H1 kembali dengan bingkai yang sama, empat kotak PIN tertutup lagi', '**BELUM TENTU LIHAT LAYARMU**', 'Pelan. Menyambung ke "layarnya kan nggak kelihatan"'),
 ],
 visual=[
  'PIN 5280 dan daftar tebakannya karangan, diberi tulisan **"contoh"**.',
  'Tidak ada perintah AI, cara merekam, atau urutan langkah tesnya di layar.',
  'Kartu video digambar ulang. Rekaman asli dari X dan berita tidak dipakai.',
  'Garis merah untuk yang diintip, hijau untuk yang aman, kuning untuk tulisan tangan.',
 ],
 lembar='2. **Baju Nadia ganti mulai video ini.** Buat **CS-NADIA 2** dan **LOC-KAFE** lebih dulu, pilih satu hasil terbaik, lalu pakai hasil itu sebagai acuan di semua adegan. Di video 08 pagi Nadia masih memakai baju lama, jadi jangan tertukar.',
 penanda='**Nadia** berkardigan merah bata di atas kaus putih, celana krem, ransel hijau toska berpin kuning.',
 shopee_judul='ADA (cocok dan tampil sebagai solusi)',
 shopee=[
  ('**Penutup kamera laptop** (paling cocok, disebut di VO)', 'Adegan 16 dan 17', '`penutup kamera laptop`, `webcam cover slide`'),
  ('Tempered glass anti spy', 'Tidak tampil, cocok untuk Story', '`tempered glass anti spy`'),
 ],
 shopee_catatan=['Kalau menaruh tautan anti spy, tulis jujur: kaca itu menutup layar dari samping, bukan menyembunyikan gerak jarimu.', 'Pilih penutup kamera yang tipis. Yang tebal bisa mengganjal saat laptop ditutup.'],
 seo=[
  ('chatgpt', '583.589 (28 Des)', 'VO, caption, hashtag'),
  ('pin m banking', 'di bawah 750 (28 Des)', 'VO, layar, caption, hashtag'),
  ('ai tebak pin, gpt 6.3 astra', 'belum ada angkanya, jadi judul banyak berita Desember 2026', 'layar, baris pertama caption'),
  ('sidik jari m banking', 'belum ada angkanya, dipakai karena persis solusinya', 'VO, caption'),
 ],
 alt='Perempuan mendekap HP karena takut PIN m-banking miliknya ditebak AI dari gerakan jempol lewat kamera laptop',
 sampul='PIN-MU KETAHUAN DARI JEMPOL?', sampulA='Nadia mendekap HP di depan laptop (H1).', sampulB='punggung HP dengan jejak jempol merah dan cap BELUM TERBUKTI.',
 biaya=[
  ('Suara, 1 rekaman', '±500 kredit ElevenLabs'),
  ('9 prompt Muse, 2 hasil per prompt', '4,5 kredit Higgsfield (0,25 per gambar 2K)'),
  ('Animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Sebelum produksi
Buka m-banking-mu sekali dan pastikan dua hal: ada pilihan masuk pakai sidik jari atau wajah, dan transfer masih meminta PIN. Balas "sesuai" atau "beda". **Jangan kirim tangkapan layarnya.**''',
 jawab=[
  ('Jadi hoaks atau bukan?', 'Tesnya memang ada, tapi baru lima video dan belum ada pembuktian dari pihak lain. Waktu wartawan mencoba, yang berhasil itu tulisan tangan.'),
  ('Sidik jari lebih aman dari PIN?', 'Untuk urusan diintip, iya, karena tidak ada yang diketik. PIN tetap dipakai, jadi tetap harus dijaga.'),
  ('AI-nya bisa dipakai gratis?', 'Waktu dirilis 11 Desember, GPT-6.3 Astra cuma untuk pengguna berbayar.'),
  ('Harus ganti PIN sekarang?', 'Tidak perlu panik. Ganti kalau PIN-mu gampang ditebak atau pernah kamu kasih ke orang.'),
 ],
 caption='''AI bisa nebak PIN dari gerakan jempol? Videonya lagi rame, jadi kita cek dulu.

Yang belum terbukti: tes PIN-nya cuma lima video, tiap video boleh sepuluh tebakan, dan caranya nggak dibuka. Waktu wartawan The Verge nyoba, hasilnya ngawur.
Yang berhasil dicoba: tulisan tangan. Kertasnya nggak kelihatan, tapi gerak pulpennya kebaca.

Takutnya secukupnya, nutupnya sekalian:
1. Login m-banking pakai sidik jari atau wajah.
2. Waktu ngetik PIN, tutupin tangannya, jangan cuma layarnya.
3. Lagi video call? Tutup dulu kameranya.

Selama ini yang kamu tutupin layarnya, tangannya, atau nggak dua-duanya?

Suara dan gambar di video ini dibuat dengan AI. PIN di layar cuma contoh.
Sumber: Android Authority (17 Des 2026), The Next Web (20 Des 2026), XenoSpectrum.

#aikepake #chatgpt #mbanking #keamanandigital #beritaai''',
 sematan='Bonus: cari menunya di pengaturan aplikasi bankmu, biasanya namanya biometrik, sidik jari, atau Face ID. Di myBCA dan BRImo ada. Fitur ini buat masuk aplikasinya, jadi PIN transaksinya tetap harus dijaga.',
 sematan_sumber='[BCA EdukaTips](https://www.bca.co.id/id/informasi/edukatips/2022/10/21/01/50/Fitur-Biometrik-Bikin-Lancar-Akses-myBCA) dan [detikFinance soal BRImo](https://finance.detik.com/moneter/d-7379430/ini-cara-pakai-biometric-untuk-login-brimo), dibaca 28 Des 2026. Langkah menunya sengaja tidak ditulis karena halamannya dari 2022 dan 2024.',
 cadangan='LAYARMU KETUTUP. JEMPOLMU?',
)
