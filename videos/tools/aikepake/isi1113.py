# Isi naskah @aikepake 11, 12, 13 (29 Des 2026).
IG = lambda n, c, t: f"[@{n}, {t}](https://www.instagram.com/reel/{c})"
TT = lambda n, c, t: f"[@{n}, {t} (TikTok)](https://www.tiktok.com/@{n}/video/{c})"
GEM = '[Bantuan Google](https://support.google.com/gemini/answer/16275805): pengguna tanpa paket mendapat batas standar yang diisi ulang tiap 5 jam sampai batas mingguan. Dibaca 29 Des 2026'
SALAH = '[Bantuan Google](https://support.google.com/gemini/answer/16279220): Gemini "can hallucinate and present inaccurate information as factual"'
LABEL = 'Label seri kecil **"AI YANG KEPAKE"** tampil di pojok selama 3 detik pertama, sama seperti video 08 sampai 10.'

E11 = dict(
 no='11', file='aikepake-11-perintah-ai-nggak-jelas-tempat-makan',
 judul='Kan Bapak Sendiri yang Bilang: Tempat Makan!',
 kelompok='Kerja (cara menyuruh AI, pesan tempat makan kantor)',
 jam='07.00–08.00', kenapa_jam='Jam berangkat kerja, di minggu kantor sibuk mengurus makan-makan akhir tahun.',
 masalah='Orang menyuruh AI setengah-setengah, hasilnya ngawur, lalu AI-nya yang disalahkan.',
 solusi='Solusinya **satu kalimat di ujung perintah: "Kalau ada yang belum jelas, tanya dulu, jangan nebak."** AI jadi bertanya balik soal kota, tanggal, dan budget sebelum menjawab. Kamu tinggal menjawab.',
 skor='9', skor_catatan='Perkiraan saya, bukan jaminan. Alasannya: rujukannya 5,3 juta tayangan dan 324 kali biasanya akun itu, dua video kita yang tembus 1.500 (01 dan 02) juga dibuka dua orang yang berselisih, dan kalimatnya bisa dipakai di perintah apa pun.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Meja bos terkubur kotak bekal, bosnya memegang kepala'),
  ('Cermin yang dialami penonton minggu ini', 'Disuruh atasan dengan perintah setengah, dan urusan makan-makan akhir tahun'),
  ('Kenapa disimpan?', 'Satu kalimat yang ditempel di semua perintah AI'),
  ('Segar?', 'Video rujukannya 13 Desember 2026, dan makan siang akhir tahun memang minggu ini'),
  ('Sudah dibahas kreator Indonesia?', 'Tips "perintah harus detail" banyak. Sudut "suruh AI-nya yang bertanya" tidak saya temukan di pencarian vidIQ 29 Desember'),
  ('Tanpa suara, gambarnya sudah janggal?', 'Ya. Dua puluh kotak bekal kosong di meja kantor'),
 ],
 perlu_tahu='video 07 juga menyuruh AI bertanya, tapi khusus menghitung untung. Yang ini kalimat umum untuk semua urusan. Karena 07 baru 131 tayangan setelah 14 jam, pembukanya sekarang dua orang, bukan satu orang sendirian.',
 rujukan=[
  (IG('robertpangestu', 'Dg3wX3jxZ-1', '13 Des'), '**5,3 juta tayangan**, 324 kali biasanya', 'Bos memberi perintah setengah, bawahan menurut kata per kata. Leluconnya tidak kita pakai, cuma mekanisme salah pahamnya'),
  (TT('davidalfasunarna', '7716859027090656532', 'Des'), '**21,1 juta tayangan**', 'Satu urusan orang biasa, satu perintah Gemini yang bisa disalin'),
  (IG('yoschf', 'DgAFESVATZP', '21 Nov'), '**5,1 juta tayangan**, 795 kali biasanya', 'Kelakuan AI yang bikin kesal diperlakukan seperti sifat orang'),
  (IG('ridho.kreator', 'DhOt_fPiA2x', '22 Des'), '**1,4 juta tayangan**', 'Tips AI pendek, hasilnya langsung kelihatan'),
 ],
 bedah=[
  ('Emosi', 'geli, lalu merasa tersindir.'),
  ('Rasa penasaran', 'siapa yang salah, bosnya atau Bayu?'),
  ('Tiga kejutan', 'kotak bekal di meja bos, ternyata Bayu tidak salah, dan ternyata kita juga begitu ke AI.'),
  ('Alasan disimpan', 'kalimatnya pendek dan bisa dipakai hari itu juga.'),
  ('Celah yang kita isi', 'video lain menyuruh kita menulis perintah yang panjang. Kita balik: biar AI-nya yang bertanya.'),
 ],
 komentar=[
  ('"reaksi jujur gemini ketika diperintah"', '46,8 ribu'),
  ('"Relate bgt, lagian klo ngasih perintah suka setengah2 😭"', '1,8 ribu'),
  ('"Gen z yg terpapar chatgpt emang Ky gitu, ga detail perintahnya berisiko salah😂"', '1,4 ribu'),
  ('"Kalo ngasi perintah tuh yang jelas gitu lah biar ga gagal paham kitanya"', '666'),
 ],
 fakta=[
  ('AI itu seperti karyawan baru: pintar, tapi belum kenal kamu', '[Panduan Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices): anggap AI sebagai "a brilliant but new employee who lacks context on your norms and workflows"'),
  ('Perintahnya harus jelas dan ada konteksnya', '[Grow with Google](https://grow.google/grow-your-career/articles/prompting-best-practices): kuncinya jelas, spesifik, dan memberi konteks'),
  ('Satu kalimat "tanya dulu" membuat AI bertanya balik', '[PCWorld, 23 Mar 2026](https://www.pcworld.com/article/3093921/add-this-one-line-to-your-ai-prompts-for-faster-better-answers.html) mencobanya di Gemini dan jalan. [Tom\'s Guide, 8 Jul 2026](https://www.tomsguide.com/ai/i-added-one-sentence-to-every-chatgpt-prompt-i-write-and-the-results-were-immediately-better) mencoba kalimat serupa di ChatGPT'),
  ('AI **sering** nebak, bukan selalu', 'PCWorld mencatat ChatGPT kadang bertanya sendiri tanpa disuruh. Karena itu VO memakai kata "sering"'),
  ('Restoran yang disebut bisa saja sudah tutup', SALAH),
  ('Gemini bisa dipakai gratis, ada batasnya', GEM),
  ('Gemini bertanya balik soal kota, budget, dan tanggal', 'Kamu uji di aplikasi Gemini, 29 Des 2026 pukul 09.25 WIB. Dia menanyakan lima hal: lokasi, jenis makanan, budget, waktu acara, dan fasilitas'),
 ],
 buang=[
  ('"Hasilnya pasti lebih bagus."', 'Yang diuji media cuma pengalaman penulisnya, bukan penelitian.'),
  ('Menyuruh AI memesan restorannya.', 'Fiturnya belum tentu ada di akun gratis di Indonesia.'),
  ('Rumus perintah lima unsur (peran, konteks, dan seterusnya).', 'Sudah banyak, dan orang awam capek menghafalnya.'),
  ('Lelucon pintu dari video rujukan.', 'Itu milik pembuatnya.'),
 ],
 hook=[
  ('Kan Bapak sendiri yang bilang: tempat makan buat dua puluh orang!', '11 kata. Bawahan membantah bos dengan benar. Gambarnya menjawab sekaligus bikin penasaran'),
  ('Kamu nyuruh AI kayak bosmu nyuruh kamu.', 'Tentang penonton, menyindir dua arah sekaligus'),
  ('Pernah disuruh bos, terus tetap salah?', 'Tentang penonton. Semua karyawan pernah'),
  ('AI-mu nggak bodoh. Perintahmu yang setengah-setengah.', 'Tentang kebiasaan penonton, tapi galak di detik pertama'),
  ('Saya minta restoran, Bayu, bukan kotak bekal!', 'Lucu, tapi kejutannya langsung habis'),
  ('Satu kalimat ini bikin AI berhenti nebak.', 'Mirip judul tips lain'),
  ('Kenapa jawaban AI-mu selalu ngawur?', 'Tentang penonton, tapi "selalu" berlebihan'),
  ('Dua puluh kotak bekal, nol restoran.', 'Bagus untuk judul sampul cadangan'),
  ('AI itu karyawan baru, bukan dukun.', 'Kuat, disimpan untuk kalimat opini di tengah'),
  ('Sebelum nyuruh AI, suruh dia tanya dulu.', 'Langsung ke solusi, tidak ada ceritanya'),
 ],
 alur=[
  ('Hook', '1', 'Bayu membela diri di depan meja bos yang terkubur kotak bekal'),
  ('Latar belakang', '2–3', 'Pak Yudi mau pesan restoran untuk makan siang akhir tahun, perintahnya cuma "tempat makan"'),
  ('Permasalahan', '4–8', 'Bayu tidak salah. Kita melakukan hal yang sama ke AI, lalu AI-nya yang diomeli'),
  ('Solusi', '9–16', 'Anggap AI karyawan baru, tambah satu kalimat, jawab pertanyaannya, telepon restorannya'),
  ('CTA dan akhir', '17–18', 'Simpan kalimatnya. Pak Yudi mengulangi kesalahannya, jadi videonya menyambung ke awal'),
 ],
 vo=[
  '[excited] Kan Bapak sendiri yang bilang: tempat makan buat dua puluh orang!',
  '[curious] Padahal Pak Yudi cuma mau pesan restoran, makan siang akhir tahun sekantor. [dramatic] Yang datang... dua puluh kotak bekal.',
  '[curious] Bayu salah? Nggak juga. Perintahnya yang kurang.',
  '[curious] Nah, kamu juga sering gitu ke AI. Kamu ketik di Gemini, carikan tempat makan buat dua puluh orang. Kotanya mana, tanggalnya kapan, budgetnya berapa, nggak disebut. [dramatic] Ya dia sering nebak. Terus kita yang ngomel.',
  '[dramatic] AI itu bukan dukun. Anggap aja karyawan baru. Pintar, tapi belum kenal kamu.',
  '[excited] Makanya tambahin satu kalimat di ujungnya: kalau ada yang belum jelas, tanya dulu, jangan nebak.',
  '[curious] Sekarang dia yang nanya. Kota mana? Budget berapa? Tanggal berapa? Kamu jawab, baru minta tiga pilihan.',
  '[dramatic] Restorannya tetap kamu telepon dulu, ya. Tempatnya bisa aja udah tutup, AI-nya tetap yakin.',
  '[excited] Simpan kalimatnya, tempel di perintahmu berikutnya.',
  '[curious] Eh, Bayu... sekalian cariin tempat minumnya, ya.',
 ],
 vo_catatan='Kalau hasil rekamannya lewat 80 detik, buang "Pintar, tapi belum kenal kamu". Yang tidak boleh dibuang: "Restorannya tetap kamu telepon dulu" dan kalimat terakhir, karena kalimat itu yang menyambung ke awal.\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "budgetnya" ditulis **bajetnya** kalau salah baca. Subtitle memakai angka: 20 orang, 3 pilihan.',
 shots=[
  ('Kan Bapak sendiri yang bilang: tempat makan buat dua puluh orang!', '**H1** memenuhi layar: meja Pak Yudi terkubur kotak bekal, Bayu menyodorkan satu lagi', '**"KAN BAPAK YANG BILANG!"** · kecil "gambar AI, ilustrasi"', 'Membela diri, polos, agak tersinggung'),
  ('Padahal Pak Yudi cuma mau pesan restoran, makan siang akhir tahun sekantor.', '**H2**: Pak Yudi melambaikan tangan asal-asalan, Bayu mencatat. Balon pikiran berisi meja restoran digambar lewat kode', '**MAKSUDNYA: RESTORAN**', 'Santai, mulai bercerita'),
  ('Yang datang... dua puluh kotak bekal.', '**H3**: Bayu masuk membawa menara kotak bekal, penghitung di layar naik sampai 20', '**YANG DATANG: 20 TEMPAT MAKAN**', 'Jeda di titik-titik, lalu datar'),
  ('Bayu salah? Nggak juga. Perintahnya yang kurang.', '**H4**: Bayu mengangkat bahu', '~~BAYU SALAH~~ **PERINTAHNYA KURANG**', 'Membela Bayu'),
  ('Nah, kamu juga sering gitu ke AI.', 'Gambar H4 mengecil jadi foto profil di pojok aplikasi chat', '**KAMU JUGA GITU KE AI**', 'Menyindir sambil senyum'),
  ('Kamu ketik di Gemini, carikan tempat makan buat dua puluh orang.', 'Kolom chat digambar ulang, kalimat diketik mengikuti suara', 'Carikan tempat makan buat 20 orang · "contoh"', 'Biasa saja'),
  ('Kotanya mana, tanggalnya kapan, budgetnya berapa, nggak disebut.', 'Tiga kotak kosong muncul di bawah chat: kota, tanggal, budget. Masing-masing bertanda tanya merah', '**KOTA? · TANGGAL? · BUDGET?**', 'Menghitung satu per satu'),
  ('Ya dia sering nebak. Terus kita yang ngomel.', '**H5**: Pak Yudi memarahi laptop dengan telunjuk', '**DIA NEBAK, KITA NGOMEL**', 'Capek, geli sendiri'),
  ('AI itu bukan dukun. Anggap aja karyawan baru.', '**H6**: Bayu duduk tegak seperti hari pertama kerja, tangan terangkat', '**AI BUKAN DUKUN. DIA KARYAWAN BARU.**', 'Opini akun ini, yakin'),
  ('Pintar, tapi belum kenal kamu.', 'H6 mendekat ke wajah Bayu', '**PINTAR ✓ · KENAL KAMU ✗**', 'Hangat'),
  ('Makanya tambahin satu kalimat di ujungnya:', 'Chat yang tadi kembali, kursor berkedip di ujung kalimat', '**TAMBAHIN INI DI UJUNGNYA**', 'Mengajak'),
  ('kalau ada yang belum jelas, tanya dulu, jangan nebak.', 'Kalimat diketik lalu distabilo kuning', '**Kalau ada yang belum jelas, tanya dulu, jangan nebak.** · kecil "Gemini gratis bisa, ada batas pakai"', 'Pelan, supaya bisa disalin'),
  ('Sekarang dia yang nanya. Kota mana? Budget berapa? Tanggal berapa?', 'Kartu jawaban Gemini digambar ulang, lima pertanyaannya muncul satu per satu. H6 kecil di pojok, tangannya terangkat', '**1. Lokasi? 2. Jenis makanan? 3. Budget? 4. Hari dan tanggal? 5. Fasilitas?** · kecil "jawaban Gemini, dipendekkan"', 'Seperti karyawan baru yang rajin'),
  ('Kamu jawab, baru minta tiga pilihan.', 'Kotak kota, tanggal, dan budget terisi hijau, tiga kartu restoran tanpa nama turun', '**JAWAB → MINTA 3 PILIHAN**', 'Puas'),
  ('Restorannya tetap kamu telepon dulu, ya.', '**H7**: Pak Yudi menelepon dengan serius', '**TELEPON DULU**', 'Mengingatkan teman'),
  ('Tempatnya bisa aja udah tutup, AI-nya tetap yakin.', 'Satu kartu restoran berubah abu-abu dan dapat tanda "TUTUP", padahal di atasnya masih ada centang', '**AI BISA SALAH, DAN TETAP YAKIN**', 'Datar, agak geli'),
  ('Simpan kalimatnya, tempel di perintahmu berikutnya.', 'Kalimat stabilo memenuhi layar, ikon simpan jatuh', '**SIMPAN KALIMAT INI** · @aikepake', 'Hangat, mengajak'),
  ('Eh, Bayu... sekalian cariin tempat minumnya, ya.', 'H2 kembali sebentar, Pak Yudi melambaikan tangan lagi. Lalu **H8**: Bayu datang memeluk botol minum, Pak Yudi menutup muka. Potongan terakhir jatuh pas ke H1', '**TEMPAT MINUM?!**', 'Santai, tidak sadar salahnya. Menyambung ke kalimat pertama'),
 ],
 visual=[
  'Semua adegan bertokoh diberi tulisan **"gambar AI, ilustrasi"**, isi chat diberi **"contoh"**.',
  'Angka 20 dihitung lewat kode. Model gambar cuma diminta "sekitar dua puluh" kotak, karena jumlah pastinya sering meleset.',
  'Kartu restoran di adegan 14 dan 16 tanpa nama, supaya tidak ada tempat asli yang dituduh tutup.',
  LABEL,
 ],
 lembar='2. **Buat dulu lembar baju baru** (CS-BAYU 2 dan CS-PAK YUDI 2) dengan acuan lembar lamanya. Wajah, rambut, dan penandanya tetap. Setelah jadi, dua lembar itu yang dipakai di semua adegan. Kantor kosongnya (LOC-KANTOR) sudah ada: `higgsfield/aikepake-04/LOC-kantor.jpg`.',
 penanda='**Bayu** sekarang berkemeja biru dongker, tetap dengan satu pulpen oranye di saku. **Pak Yudi** berkemeja biru muda, dasinya ungu dan tetap kependekan.',
 shopee_judul='ADA (cocok, produknya jadi inti cerita)',
 shopee=[
  ('**Kotak bekal warna-warni** (paling cocok)', 'Adegan 1, 3, 4, dan 18', '`kotak bekal set`, `lunch box kantor`, `tempat makan sekat`'),
  ('**Botol minum**', 'Adegan 18', '`botol minum 1 liter`, `tumbler kantor`'),
  ('Tas bekal', 'Tidak tampil, cocok untuk Story', '`tas bekal kantor`, `lunch bag`'),
 ],
 shopee_catatan=['Pilih produk yang warnanya polos, supaya mirip dengan yang di gambar.'],
 seo=[
  ('gemini ai', '163.868 (29 Des)', 'VO, layar, caption, hashtag'),
  ('chatgpt', '583.589 (28 Des)', 'caption'),
  ('cara menggunakan gemini ai', 'di bawah 750 (29 Des)', 'tidak dipakai, terlalu sedikit yang mencari'),
  ('perintah AI', 'belum ada angkanya, dipakai karena persis masalahnya', 'VO, caption'),
 ],
 alt='Karyawan membawa dua puluh kotak bekal karena bosnya cuma bilang tempat makan, lalu dijelaskan satu kalimat supaya AI bertanya dulu',
 sampul='DISURUH CARI TEMPAT MAKAN...', sampulA='Pak Yudi memegang kepala di balik tumpukan kotak bekal (H1).', sampulB='kertas memo kantor bertulisan "TEMPAT MAKAN 20 ORANG", ditindih satu kotak bekal.',
 biaya=[
  ('Suara, 1 rekaman', '±570 kredit ElevenLabs'),
  ('10 prompt Muse, 2 hasil per prompt (dua di antaranya lembar baju baru)', '5 kredit Higgsfield (0,25 per gambar 2K)'),
  ('Animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Hasil uji di HP-mu: LOLOS (29 Des 2026, 09.25 WIB)
Perintah yang dites:
```
Carikan tempat makan buat 20 orang. Kalau ada yang belum jelas, tanya dulu, jangan nebak.
```
Gemini tidak langsung menyebut restoran. Dia bertanya lima hal dulu: lokasi, jenis makanan, budget, waktu acara, dan fasilitas. VO dan adegan 13 sudah disamakan.

**Penting saat produksi:** jawaban aslinya menyebut nama kota, kemungkinan dari lokasi HP atau akunmu. Nama kota itu tidak boleh muncul di video, caption, atau berkas mana pun. Di layar cukup ditulis "Lokasi?".''',
 jawab=[
  ('Di ChatGPT bisa juga?', 'Bisa. Kalimatnya sama saja, tidak terikat satu aplikasi.'),
  ('Kok dia tetap langsung jawab?', 'Kadang begitu. Balas saja: "Tanya dulu apa yang kurang jelas sebelum jawab."'),
  ('Ribet dong harus jawab pertanyaan dulu?', 'Untuk urusan kecil nggak perlu. Pakai kalau salah tebaknya bikin rugi waktu atau uang.'),
  ('Restorannya bisa sekalian dipesan AI?', 'Anggap belum bisa. Telepon sendiri, sekalian pastikan tempatnya masih buka dan muat.'),
 ],
 caption='''"Kan Bapak sendiri yang bilang tempat makan!" Bayu nggak salah, perintahnya yang kurang jelas.

Kita juga sering begitu ke Gemini atau ChatGPT. Nyuruhnya sebaris, terus kesal waktu jawabannya ngawur.

Tempel ini di ujung perintah AI kamu:
"Kalau ada yang belum jelas, tanya dulu, jangan nebak."

Dia bakal nanya balik, kamu tinggal jawab. Versi gratisnya bisa, ada batas pakainya. Nama restoran dari AI tetap ditelepon dulu, siapa tahu udah tutup.

Perintah bos paling nggak jelas yang pernah kamu terima apa?

Suara dan gambar di video ini dibuat dengan AI. Ceritanya ilustrasi.
Sumber: panduan Anthropic dan Google, percobaan PCWorld.

#aikepake #geminiai #chatgpt #tipsai #karyawan''',
 sematan='Bonus: waktu dites, Gemini nanya 5 hal: lokasi, jenis makanan, budget, hari dan jamnya, sama fasilitas (parkir, ruang privat). Catat lima itu, sekalian kepakai waktu kamu telepon restorannya.',
 sematan_sumber='hasil uji di aplikasi Gemini, 29 Des 2026 pukul 09.25 WIB.',
 cadangan='20 KOTAK BEKAL, 0 RESTORAN',
)

E12 = dict(
 no='12', file='aikepake-12-pesan-banyak-minta-setengah-harga-ai',
 judul='Pesan Tiga Puluh Kotak, Masa Nggak Bisa Setengah Harga?!',
 kelompok='Jualan (balas chat pembeli yang menawar)',
 jam='11.00–12.00', kenapa_jam='Jam istirahat pedagang makanan, sehari sebelum malam tahun baru.',
 masalah='Pembeli pesan banyak lalu minta setengah harga. Penjual sungkan menolak, padahal kalau diterima malah nombok.',
 solusi='Solusinya **suruh Gemini menulis balasannya**: tolak harganya dengan ramah, beri dua pilihan yang tetap untung, dan larang dia menyebut modalmu.',
 skor='9', skor_catatan='Perkiraan saya, bukan jaminan. Dua video penjual menolak pesanan 30 porsi tembus 3,4 juta dan 1,1 juta tayangan dalam dua minggu terakhir, kolom komentarnya ramai, dan masalahnya persis musimnya.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Bu Erna "membelah" tumpukan nasi kotak, Rani memeluknya'),
  ('Cermin yang dialami penonton minggu ini', 'Pesanan malam tahun baru dan pembeli yang menawar kebablasan'),
  ('Kenapa disimpan?', 'Perintahnya dipakai tiap ada yang menawar'),
  ('Segar?', 'Rujukannya 14 dan 18 Desember 2026'),
  ('Sudah dibahas kreator Indonesia?', 'Ceritanya ramai, tapi video yang saya temukan berhenti di cerita. Balasan siap pakai lewat AI tidak saya temukan di pencarian vidIQ 29 Desember'),
  ('Tanpa suara, gambarnya sudah janggal?', 'Ya. Ada yang mau membelah nasi kotak orang'),
 ],
 perlu_tahu='semua angkanya contoh buatan saya, bukan harga pasar. Kalau menurutmu modal Rp11.000 kurang masuk akal, bilang saja sebelum direkam.',
 rujukan=[
  (TT('miamiamiaaaa22', '7719296589574999297', '14 Des'), '**3,4 juta tayangan**', 'Penjual sop ayam menolak 30 porsi seharga Rp6.000. Konfliknya langsung di kalimat pertama'),
  (IG('winda_wahdania', 'DhE9V6xx9W2', '18 Des'), '**1,1 juta tayangan**, 49 kali biasanya', 'Menjelaskan ruginya satu per satu: porsi dikurangi dicap tidak enak, porsi biasa malah nombok'),
  (IG('dimsummasgembul', 'DhLHHgLShEH', '20 Des'), '**2,8 juta tayangan**', 'Penjual makanan kecil sebagai tokoh yang dibela penonton'),
  (IG('ardeliadnd', 'DgKKZUWyGc2', '25 Nov'), '**721 ribu tayangan**, 142 kali biasanya', 'Contoh balasan chat yang tinggal disalin'),
 ],
 bedah=[
  ('Emosi', 'kesal ke pembelinya, kasihan ke penjualnya, lalu lega.'),
  ('Rasa penasaran', 'ditolak takut kehilangan, diterima rugi. Terus gimana?'),
  ('Tiga kejutan', 'pesanan besar ternyata nombok Rp105.000, larangan menyebut modal, dan jawaban AI yang ternyata masih harus dihitung ulang.'),
  ('Alasan disimpan', 'dibutuhkan lagi tiap ada yang menawar.'),
  ('Celah yang kita isi', 'video lain membuat penonton marah bareng. Kita memberi kalimat balasannya.'),
 ],
 komentar=[
  ('"dagang ya dagang. sedekah ya sedekah. ga bisa di campur aduk kan bgitu"', '30,2 ribu'),
  ('"mbaknya sabar bgt, gatau lagi kalo aku diposisi mbaknya"', '32,1 ribu'),
  ('"Cara kita menghargai usaha orang lain adalah mengikuti standar mereka yang berlaku…"', '7,5 ribu'),
  ('"bener banget, mending ditolak diawal dari pada boncos 😭"', '68'),
 ],
 fakta=[
  ('Tiap kotak nombok Rp3.500', 'Hitungan contoh: modal Rp11.000 dikurangi tawaran Rp7.500'),
  ('30 kotak nombok Rp105.000', 'Rp3.500 × 30. Dihitung ulang dengan komputer'),
  ('Rp13.500 masih untung', 'Rp2.500 per kotak, Rp75.000 untuk 30 kotak. Harga normal untung Rp120.000'),
  ('Paket hemat Rp10.000 lebih rendah dari modal isi lengkap', 'Jawaban Gemini di HP-mu menawarkan Rp10.000, padahal modalnya Rp11.000. Masih bisa untung kalau isinya dikurangi, jadi modalnya harus dihitung ulang'),
  ('AI bisa salah, jangan langsung dikirim', SALAH),
  ('Gemini bisa dipakai gratis, ada batasnya', GEM),
  ('Isi balasan yang tampil di layar', 'Kamu uji di aplikasi Gemini, 29 Des 2026 pukul 09.26 WIB, lihat bagian 12'),
 ],
 buang=[
  ('"Pembelinya pasti jadi beli."', 'Tidak ada yang bisa menjamin itu.'),
  ('Harga pasaran nasi kotak.', 'Beda tiap kota, jadi angkanya diberi tulisan "contoh".'),
  ('Menyuruh menempel chat pembeli ke AI.', 'Di dalamnya ada nama dan nomor orang.'),
  ('Bu Erna berhijab atau menyebut asal daerah.', 'Perannya menyebalkan, jadi tidak ditempelkan ke kelompok mana pun.'),
  ('Tips isi porsi diam-diam dikurangi.', 'Itu menipu pembeli. Paket hemat harus disebut terang-terangan.'),
 ],
 hook=[
  ('Saya pesan tiga puluh kotak! Masa nggak bisa setengah harga?!', '10 kata. Kalimat yang bikin semua pedagang langsung emosi, orangnya kelihatan'),
  ('Pesanan paling banyak kadang paling bikin rugi.', 'Tentang penonton yang jualan, berlawanan dengan dugaan'),
  ('Pernah ngetik "maaf" ke pembeli, terus dihapus lagi?', 'Tentang penonton, jujur dan akrab'),
  ('Kamu nggak enakan? Pantes jualanmu nombok.', 'Tentang penonton, tapi terdengar menyalahkan'),
  ('Dapat pesanan tiga puluh kotak, kok malah rugi?', 'Bagus, tapi tidak ada lawan bicaranya'),
  ('Modalnya sebelas ribu, ditawar tujuh ribu lima ratus.', 'Angkanya jelas, emosinya kurang'),
  ('Jangan pernah bilang modalmu ke pembeli.', 'Kuat, disimpan untuk tengah video'),
  ('Balas pembeli nawar sadis pakai AI.', 'Mirip video lain'),
  ('Ramah itu gratis. Nasinya nggak.', 'Disimpan untuk kalimat opini di akhir'),
  ('Tetangga pesan banyak, mintanya harga teman.', 'Dekat dengan keseharian, tapi kurang tajam'),
 ],
 alur=[
  ('Hook', '1', 'Bu Erna menawar setengah harga sambil "membelah" tumpukan nasi kotak'),
  ('Latar belakang', '2–4', 'Harga Rp15.000, modal Rp11.000, ditawar Rp7.500 untuk malam tahun baru'),
  ('Permasalahan', '5–10', 'Kelihatan rezeki, ternyata nombok Rp105.000. Mau menolak tapi sungkan'),
  ('Solusi', '11–22', 'Gemini menulis balasannya, modal dirahasiakan. Paket hematnya ternyata di bawah modal, jadi dihitung ulang dulu'),
  ('CTA dan akhir', '23', 'Simpan balasannya, lalu kalimat terakhir menyambung ke teriakan Bu Erna'),
 ],
 vo=[
  '[angry] Saya pesan tiga puluh kotak! Masa nggak bisa setengah harga?!',
  '[curious] Rani jualan nasi kotak. Harganya lima belas ribu, modalnya sebelas ribu. Bu Erna nawar tujuh ribu lima ratus, buat malam tahun baru.',
  '[curious] Tiga puluh kotak, kayaknya rezeki nomplok. [dramatic] Coba hitung. Tiap kotak nombok tiga ribu lima ratus. Kali tiga puluh... seratus lima ribu. Makin laris, makin tekor.',
  '[curious] Mau nolak, nggak enak. Ngetik maaf, dihapus lagi.',
  '[excited] Suruh Gemini yang nulis. Pembeli minta tiga puluh nasi kotak, tujuh ribu lima ratus. Harga normalku lima belas ribu, modalku sebelas ribu. Tulis balasan yang ramah: tolak harganya, tawarkan dua pilihan yang tetap untung. Jangan sebut modalku.',
  '[dramatic] Yang terakhir itu wajib. Sekali modalmu kebaca, nawarnya mulai dari situ.',
  '[curious] Ini jawabannya. Isi lengkap, tiga belas ribu lima ratus. Atau paket hemat, sepuluh ribu. Opsi mana yang paling cocok?',
  '[dramatic] Eits, sepuluh ribu itu di bawah modal tadi. Hitung dulu modal paket hematnya, baru kirim.',
  '[curious] Kalau Bu Erna tetap pergi, ya sudah. Ramah itu gratis. Nasinya nggak.',
  '[excited] Simpan balasannya. [dramatic] Soalnya besok bisa aja ada yang datang terus bilang...',
 ],
 vo_catatan='Kalau hasil rekamannya lewat 85 detik, buang "Makin laris, makin tekor". Yang tidak boleh dibuang: "Jangan sebut modalku" dan "Hitung dulu modal paket hematnya".\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. Subtitle memakai angka: 30 kotak, Rp15.000, Rp11.000, Rp7.500, Rp105.000.',
 shots=[
  ('Saya pesan tiga puluh kotak! Masa nggak bisa setengah harga?!', '**H1** memenuhi layar: tangan Bu Erna seperti mau membelah tumpukan nasi kotak, Rani memeluknya', 'Label harga robek dua: ~~Rp15.000~~ **Rp7.500?!** · kecil "gambar AI, ilustrasi"', 'Tidak terima, sedikit berlebihan supaya lucu'),
  ('Rani jualan nasi kotak.', '**H2**: Rani menata ayam ke kotak', '**NASI KOTAK RANI**', 'Hangat'),
  ('Harganya lima belas ribu, modalnya sebelas ribu.', 'H2 bergeser, dua label turun di samping kotak', 'Harga **Rp15.000** · Modal **Rp11.000** · "contoh"', 'Menerangkan pelan'),
  ('Bu Erna nawar tujuh ribu lima ratus, buat malam tahun baru.', 'Chat pembeli digambar ulang tanpa nama dan nomor', '30 kotak ya, **Rp7.500** aja. Buat malam tahun baru.', 'Menirukan, agak geli'),
  ('Tiga puluh kotak, kayaknya rezeki nomplok.', 'Ikon kotak memenuhi layar satu per satu sampai 30', '**30 KOTAK!**', 'Ikut senang'),
  ('Coba hitung. Tiap kotak nombok tiga ribu lima ratus.', 'Hitungan ditulis tangan di kertas', '7.500 − 11.000 = **−3.500**', 'Turun, mulai curiga'),
  ('Kali tiga puluh... seratus lima ribu.', '**H3**: Rani menarik kantong celemeknya yang kosong, angka merah jatuh di atasnya', '3.500 × 30 = **NOMBOK Rp105.000**', 'Jeda di titik-titik, lalu datar'),
  ('Makin laris, makin tekor.', 'H3 mendekat ke dua kantong kosong', '**MAKIN LARIS, MAKIN TEKOR**', 'Pahit tapi lucu'),
  ('Mau nolak, nggak enak.', '**H4**: Rani menggigit bibir di depan HP', '**NGGAK ENAK NOLAKNYA**', 'Jujur, pelan'),
  ('Ngetik maaf, dihapus lagi.', 'Kolom chat: kata "Maaf Bu" diketik lalu terhapus', 'Maaf Bu, ~~Maaf Bu,~~', 'Cepat, menyindir diri sendiri'),
  ('Suruh Gemini yang nulis.', 'Kolom chat yang gagal tadi digeser pergi, layar Gemini masuk', '**BIAR GEMINI YANG NULIS**', 'Semangat'),
  ('Pembeli minta tiga puluh nasi kotak, tujuh ribu lima ratus.', 'Layar Gemini digambar ulang, kalimat diketik mengikuti suara', '**KETIK INI:** Pembeli minta 30 nasi kotak, Rp7.500 per kotak. · kecil "Gemini gratis bisa, ada batas pakai"', 'Pelan, supaya bisa disalin'),
  ('Harga normalku lima belas ribu, modalku sebelas ribu.', 'Ketikan berlanjut', 'Harga normalku Rp15.000, modalku Rp11.000.', 'Pelan'),
  ('Tulis balasan yang ramah: tolak harganya, tawarkan dua pilihan yang tetap untung.', 'Ketikan berlanjut, "dua pilihan" menyala', 'Tulis balasan yang ramah: tolak harganya, tawarkan dua pilihan yang tetap untung.', 'Pelan, tekan di "dua pilihan"'),
  ('Jangan sebut modalku. Yang terakhir itu wajib.', '**H5**: Rani menaruh telunjuk di bibir, HP ditutup di dada', '**JANGAN SEBUT MODALKU**, distabilo kuning', 'Seperti membisikkan rahasia, tapi suara penuh'),
  ('Sekali modalmu kebaca, nawarnya mulai dari situ.', 'Label "Modal Rp11.000" terbuka, penggeser harga langsung turun ke dekatnya', '**MODAL KEBACA = DITAWAR LAGI**', 'Tegas'),
  ('Ini jawabannya. Isi lengkap, tiga belas ribu lima ratus.', '**H6**: dua nasi kotak berdampingan. Yang kiri menyala, balon chat balasan muncul di atasnya', '**1. ISI LENGKAP Rp13.500** · kecil "jawaban Gemini, dipendekkan"', 'Ramah, seperti membalas pembeli'),
  ('Atau paket hemat, sepuluh ribu. Opsi mana yang paling cocok?', 'H6 bergeser ke kotak kanan, tanda tanya muncul di tengah', '**2. PAKET HEMAT Rp10.000** · nasi, lauk utama, sambal atau lalapan', 'Ramah dan mantap'),
  ('Eits, sepuluh ribu itu di bawah modal tadi.', '**H7**: Rani membandingkan HP dengan kalkulator, alisnya naik', '10.000 − 11.000 = **−1.000?!**', 'Kaget di "eits"'),
  ('Hitung dulu modal paket hematnya, baru kirim.', 'Dua hitungan berdampingan. Isi lengkap dapat centang, paket hemat masih kosong', 'Isi lengkap: 13.500 − 11.000 = **+2.500** ✓ · Paket hemat: 10.000 − **?**', 'Mengingatkan teman'),
  ('Kalau Bu Erna tetap pergi, ya sudah.', '**H8**: Bu Erna berjalan pergi, Rani melambaikan tangan', '**YA SUDAH**', 'Lega, ringan'),
  ('Ramah itu gratis. Nasinya nggak.', 'H8 mendekat ke senyum Rani', '**RAMAH ITU GRATIS. NASINYA NGGAK.**', 'Opini akun ini, yakin dan hangat'),
  ('Simpan balasannya. Soalnya besok bisa aja ada yang datang terus bilang...', 'Balasan lengkap memenuhi layar dan ikon simpan jatuh. Di potongan akhir, bayangan Bu Erna masuk lagi dari kiri', '**SIMPAN SEBELUM ADA YANG NAWAR** · @aikepake', 'Mengajak, lalu menggantung. Menyambung ke kalimat pertama'),
 ],
 visual=[
  'Semua adegan bertokoh diberi tulisan **"gambar AI, ilustrasi"**, semua harga diberi **"contoh"**.',
  'Tidak ada uang rupiah di gambar. Angka dan label harga dibuat lewat kode.',
  'Bu Erna dibuat lucu, bukan jahat. Tidak ada merek di tas atau kacamatanya.',
  'Balasan di adegan 17 dan 18 diambil dari jawaban Gemini di HP-mu, dipendekkan tanpa mengubah maksudnya.',
  LABEL,
 ],
 lembar='2. **Buat dulu dua lembar tokoh**: CS-RANI 2 (baju baru, acuannya lembar lama) dan CS-BU ERNA (tokoh baru). Dapur kosongnya (LOC-DAPUR) sudah pernah dibuat untuk video 02 dan 07, ambil dari riwayat Higgsfield-mu. CS-RANI 2 dipakai lagi di video 13.',
 penanda='**Rani** tetap berikat kepala kuning, sekarang bercelemek merah bata dengan dua kantong. **Bu Erna** berkacamata hitam di atas kepala, blus ungu, tas emas di siku kiri.',
 shopee_judul='ADA (paling kuat dari tiga video)',
 shopee=[
  ('**Kotak nasi kertas** (paling cocok)', 'Adegan 1, 2, 17, 18, dan 21', '`kotak nasi kraft tutup mika`, `lunch box kertas isi 50`'),
  ('**Capitan makanan**', 'Adegan 2', '`capitan makanan stainless`'),
  ('Kalkulator meja', 'Adegan 19 dan 20', '`kalkulator meja 12 digit`'),
  ('Stiker label usaha', 'Tidak tampil, cocok untuk Story', '`stiker label nasi kotak custom`'),
 ],
 shopee_catatan=['Penontonnya penjual makanan yang memang butuh kemasan, jadi produk pertama paling masuk akal ditaruh di bio atau Story.'],
 seo=[
  ('gemini ai', '163.868 (29 Des)', 'VO, layar, caption, hashtag'),
  ('bisnis online', '36.873 (27 Des)', 'hashtag'),
  ('nasi kotak', 'di bawah 750 (29 Des)', 'VO, layar, baris pertama caption, hashtag'),
  ('balas chat pembeli nawar', 'belum ada angkanya, dipakai karena persis masalahnya', 'caption'),
 ],
 alt='Pembeli menawar tiga puluh nasi kotak setengah harga, penjual membalas ramah dengan dua pilihan harga yang ditulis Gemini',
 sampul='PESAN 30, MINTA SETENGAH HARGA?!', sampulA='Bu Erna "membelah" tumpukan nasi kotak yang dipeluk Rani (H1).', sampulB='label harga Rp15.000 yang robek dua dan ditempel selotip.',
 biaya=[
  ('Suara, 1 rekaman', '±620 kredit ElevenLabs'),
  ('10 prompt Muse, 2 hasil per prompt (dua di antaranya lembar tokoh)', '5 kredit Higgsfield (0,25 per gambar 2K)'),
  ('Animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Hasil uji di HP-mu: LOLOS, dengan satu temuan (29 Des 2026, 09.26 WIB)
Perintah yang dites sama persis dengan yang tampil di layar. Jawaban Gemini:
- Menolak Rp7.500 dengan ramah. Angka modal Rp11.000 tidak disebut.
- Pilihan 1: isi lengkap **Rp13.500**, untung Rp2.500 per kotak.
- Pilihan 2: paket hemat **Rp10.000**, isinya nasi, lauk utama porsi ekonomis, dan sambal atau lalapan.
- Ditutup dengan pertanyaan, opsi mana yang paling cocok.

**Temuannya:** Rp10.000 lebih rendah dari modal isi lengkap. Bisa tetap untung kalau modal paket hematnya di bawah itu, tapi Gemini tidak mengingatkan. Jadi adegan 19 dan 20 sekarang memakai temuan ini.''',
 jawab=[
  ('Terus kalau pembelinya kabur gimana?', 'Bisa saja. Tapi di contoh ini, kalau diterima kamu nombok Rp105.000.'),
  ('Paket hemat isinya apa?', 'Terserah kamu, asal disebut jelas ke pembeli dan modalnya dihitung ulang.'),
  ('Aman nggak ngasih tahu modal ke AI?', 'Angka modal saja tidak menunjuk ke siapa-siapa. Nama dan nomor pembeli yang jangan ikut ditempel.'),
  ('Masa pesan banyak nggak boleh minta diskon?', 'Boleh dong. Di contoh ini Rani tetap kasih potongan Rp1.500, yang ditolak cuma setengah harganya.'),
 ],
 caption='''Pesan 30 nasi kotak, terus minta setengah harga. Yang jualan mau nolak, tapi nggak enak.

Padahal kalau modalnya Rp11.000 dan ditawar Rp7.500, tiap kotak nombok Rp3.500. Kali 30 jadi Rp105.000.

Ketik ini di Gemini, versi gratisnya bisa:
"Pembeli minta 30 nasi kotak, Rp7.500 per kotak. Harga normalku Rp15.000, modalku Rp11.000. Tulis balasan yang ramah: tolak harganya, tawarkan dua pilihan yang tetap untung. Jangan sebut modalku."

Jangan langsung dikirim, ya. Di contoh ini Gemini nawarin paket hemat Rp10.000, padahal modal isi lengkapnya Rp11.000. Isinya harus dikurangi dan modalnya dihitung ulang dulu.

Ganti angkanya pakai punyamu, dan nama atau nomor pembeli nggak usah ikut ditempel.

Tawaran paling sadis yang pernah kamu terima berapa?

Suara dan gambar di video ini dibuat dengan AI. Angkanya cuma contoh.

#aikepake #geminiai #nasikotak #bisnisonline #umkm''',
 sematan='Bonus, cek cepat sebelum bilang iya: harga tawaran dikurangi modal, lalu kali jumlah pesanan. Hasilnya minus? Berarti kamu yang bayar pembelinya. Contoh: (7.500 - 11.000) x 30 = minus 105.000.',
 sematan_sumber='hitungan biasa, dicek ulang dengan komputer 29 Des 2026.',
 cadangan='MAKIN LARIS, MAKIN TEKOR',
)

E13 = dict(
 no='13', file='aikepake-13-video-call-palsu-deepfake-telepon-balik',
 judul='Bu, Ini Aku! Masa Nggak Kenal Muka Anak Sendiri?!',
 kelompok='Waspada AI (video call palsu, deepfake)',
 jam='17.00–18.00', kenapa_jam='Orang pulang kerja dan mulai kumpul keluarga menjelang libur tahun baru.',
 masalah='Banyak orang mengira video call sudah cukup jadi bukti. Sekarang muka dan suara di video call pun bisa ditiru.',
 solusi='Solusinya **jangan uji mukanya, uji nomornya**: tutup, lalu telepon balik ke nomor lama yang sudah tersimpan di kontakmu.',
 skor='9,5', skor_catatan='Perkiraan saya, bukan jaminan. Rujukannya 56,8 juta dan 27,2 juta tayangan, peringatan Google baru terbit 10 Desember, pencarian "deepfake" di dunia naik 58,9 persen dalam sehari pada 27 Desember, dan kasus Indonesianya ada.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Anaknya di layar HP, anaknya juga berdiri di belakang ibunya'),
  ('Cermin yang dialami penonton minggu ini', 'Ibu di rumah, anak di perantauan, dan libur akhir tahun'),
  ('Kenapa disimpan?', 'Langkahnya ditonton bareng orang tua'),
  ('Segar?', 'Peringatan Google 10 Desember 2026'),
  ('Sudah dibahas kreator Indonesia?', 'Bahaya deepfake sering dibahas. Yang membongkar saran "video call aja biar yakin" tidak saya temukan di pencarian vidIQ 29 Desember'),
  ('Tanpa suara, gambarnya sudah janggal?', 'Ya. Satu orang ada di dua tempat'),
 ],
 perlu_tahu='mulai video ini Rani jadi anak Bu Tini. Sebelumnya mereka belum pernah satu adegan, jadi tidak bertabrakan dengan cerita lama. Muka palsu di HP sengaja memakai baju lama Rani, karena penipu bisa mengambil bahan dari foto lama.',
 rujukan=[
  (IG('raghav.sharrmmaaa', 'DfpW8RhysQ5', '12 Nov'), '**56,8 juta tayangan**, 2.413 kali biasanya', 'Ibu yang asli berdiri di belakang orangnya. Penonton butuh sedetik untuk sadar'),
  (IG('dadthelawyer', 'DfFEhMqlbey', '29 Okt'), '**27,2 juta tayangan**, 1.067 kali biasanya', 'Suara anak minta uang, lalu satu cara mengecek'),
  (TT('decowahibah', '7706893045114948882', '11 Nov'), '**11,8 juta tayangan**', 'Reaksi orang tua Indonesia saat ditelepon anaknya'),
  (TT('radar.ph', '7720527075500674310', '18 Des'), '**760 ribu tayangan**', 'Berita video call tiruan, sebelas hari sebelum riset ini'),
 ],
 bedah=[
  ('Emosi', 'kaget, ngeri, lalu tenang karena caranya gampang.'),
  ('Rasa penasaran', 'kalau yang di layar Rani, yang berdiri di belakang siapa?'),
  ('Tiga kejutan', 'dua Rani di detik 0, video call ternyata bukan bukti, dan yang membongkar justru nomor telepon.'),
  ('Alasan disimpan', 'mau ditunjukkan ke orang tua.'),
  ('Celah yang kita isi', 'video lain mengajari menebak dari gerak bibir atau tangan. Kita memberi cara yang tidak perlu jago melihat.'),
 ],
 komentar=[
  ('"or just have them facetime you😐" (saran video call saja, yang kita bantah)', '4,3 ribu'),
  ('"Or just save they\'re number so yk they\'re ur child…"', '205,2 ribu'),
  ('"Took me a min to realise that aunty was right there"', '98,9 ribu'),
  ('"What if the AI also knows the safe word?"', '1,5 ribu'),
 ],
 fakta=[
  ('Penipu bisa mengganti muka dan suara langsung saat menelepon', '[Google, 10 Des 2026](https://blog.google/innovation-and-ai/technology/safety-security/fraud-scams-advisory-december-2026/): penipu memakai "real-time face-swapping and voice-cloning software"'),
  ('Google bilang video call sebentar sudah bukan bukti', 'Sumber yang sama: "A brief live video call is no longer proof that someone is who they claim to be."'),
  ('Warga Mempawah kirim Rp3 juta setelah video call dari "bibinya"', '[Suara Kalbar, Mei 2026](https://pontianak.suarakalbar.co.id/2026/05/warga-mempawah-jadi-korban-penipuan.html) dan [Suara Nusantara](https://www.suaranusantara.co.id/2026/05/warga-mempawah-jadi-korban-penipuan.html). Kejadian 16 Mei, lapor polisi 19 Mei. **Dugaan AI datang dari korban, belum dipastikan polisi**, jadi di layar ditulis "menurut korban"'),
  ('Ketahuan setelah dapat nomor asli bibinya', 'Sumber yang sama: nomor aslinya didapat dari keluarga'),
  ('Telepon balik ke nomor yang sudah kamu punya', '[Satgas PASTI OJK, 15 Nov 2025](https://ojk.go.id/id/berita-dan-kegiatan/info-terkini/Pages/Satgas-PASTI-Imbau-Masyarakat-Waspadai-Penipuan-Menggunakan-AI.aspx): verifikasi dulu ke orangnya "melalui saluran komunikasi yang lain". [Security Boulevard, 18 Des 2026](https://securityboulevard.com/2026/12/a-video-call-no-longer-proves-who-youre-talking-to-how-to-spot-this-seasons-ai-scams/) lebih rinci: tutup, lalu telepon ke nomor yang sudah kamu punya'),
  ('Kalau terlanjur transfer, lapor IASC', '[Katadata, 30 Jun 2026](https://katadata.co.id/finansial/keuangan/6a4324b291318/korban-scam-tak-tahu-harus-lapor-ke-mana-kenali-layanan-iasc): iasc.ojk.go.id atau Kontak OJK 157. [OJK, 17 Nov 2026](https://www.rctiplus.com/news/detail/terkini/5518965/masyarakat-diimbau-lapor-kurang-dari-12-jam-jika-alami-penipuan-keuangan): paling lambat 12 jam'),
 ],
 buang=[
  ('"Suruh tutup muka pakai tangan, nanti ketahuan."', '[Vigil Security](https://www.vigilsecurity.io/insights/the-live-call-can-be-faked) menilai uji begini terbatas. Lolos ujian tidak membuktikan apa-apa.'),
  ('Video palsu tokoh politik.', 'Aturan akun: hindari politik.'),
  ('Nama aplikasi pengganti muka.', 'Tidak perlu mengajari caranya.'),
  ('Kasus Morowali Utara (Rp88 juta) dan Sorong (Rp93 juta).', 'Kasusnya ada, tapi satu contoh sudah cukup dan yang di Mempawah paling mirip ceritanya.'),
  ('Angka penipuan ratusan miliar.', 'Itu semua jenis penipuan, bukan cuma yang memakai AI.'),
  ('Nama korban.', 'Dia bukan tokoh publik.'),
 ],
 hook=[
  ('Bu, ini aku! Masa nggak kenal muka anak sendiri?!', '9 kata. Kalimat penipunya sendiri, menekan rasa bersalah ibu. Gambarnya langsung membantah'),
  ('Video call sama anakmu. Yakin itu anakmu?', 'Tentang penonton, pendek, bikin merinding'),
  ('Ibumu bakal transfer kalau mukamu yang minta.', 'Tentang keluarga penonton, terasa benar'),
  ('Udah video call, kok masih ketipu?', 'Tentang keyakinan penonton, cocok untuk judul cadangan'),
  ('Anaknya nelepon. Anaknya juga ada di belakangnya.', 'Kuat, tapi gambarnya sudah bilang begitu'),
  ('Jangan percaya muka di video call.', 'Terdengar seperti spanduk'),
  ('Google: video call bukan bukti lagi.', 'Beritanya jelas, orangnya tidak ada'),
  ('Muka sama, suara sama, orangnya beda.', 'Rapi, terlalu mirip judul berita'),
  ('Tutup telepon anakmu sekarang juga.', 'Mengejutkan, tapi bisa disalahpahami'),
  ('Penipu sekarang bisa pakai mukamu.', 'Menakut-nakuti tanpa cerita'),
 ],
 alur=[
  ('Hook', '1', 'Muka Rani di HP memaksa Bu Tini, Rani yang asli berdiri di belakangnya'),
  ('Latar belakang', '2–4', '"Rani" minta lima juta karena dompetnya hilang'),
  ('Permasalahan', '5–9', 'Deepfake jalan langsung saat menelepon. Google mengingatkan, warga Mempawah sudah kena'),
  ('Solusi', '10–15', 'Tutup, telepon balik ke nomor lama, tanya keluarga lain, uangnya menunggu'),
  ('CTA dan akhir', '16–17', 'Simpan dan tonton bareng ibumu, lalu menyambung lagi ke teriakan di awal'),
 ],
 vo=[
  '[angry] Bu, ini aku! Masa nggak kenal muka anak sendiri?!',
  '[curious] Di video call itu muka Rani, suaranya juga Rani. Katanya dompet hilang, butuh lima juta sekarang. [dramatic] Masalahnya... Rani yang asli lagi berdiri di belakang ibunya.',
  '[curious] Namanya deepfake. Penipu pakai AI buat ganti muka dan suara, langsung pas nelepon. [dramatic] Bulan ini Google ngingetin, video call sebentar udah bukan bukti.',
  '[curious] Mei lalu, warga Mempawah cerita ditelepon bibinya. Mukanya jelas, suaranya sama. Tiga juta terkirim. [dramatic] Ketahuannya baru pas dia dapat nomor asli si bibi.',
  '[excited] Jadi jangan uji mukanya. Uji nomornya. Tutup. Buka kontak, cari nomor lama Rani, telepon dari situ. Nggak diangkat? Tanya keluarga yang lain. Uangnya biar nunggu.',
  '[curious] Nggak enak nutup telepon anak sendiri? [dramatic] Anak yang asli nggak bakal marah kamu telepon balik. Yang maksa malah harus dicurigai.',
  '[excited] Simpan video ini, nanti malam tonton bareng ibumu. [dramatic] Biar siap kalau ada yang nelepon sambil bilang...',
 ],
 vo_catatan='Kalau hasil rekamannya lewat 80 detik, buang "Nggak diangkat? Tanya keluarga yang lain". Yang tidak boleh dibuang: "Uji nomornya" dan "telepon dari situ".\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "deepfake" ditulis **dipfeik** kalau salah baca. "Mempawah" dicek khusus. Subtitle memakai angka: 5 juta, 3 juta.',
 shots=[
  ('Bu, ini aku! Masa nggak kenal muka anak sendiri?!', '**H1** memenuhi layar, layar HP diisi **H2** lewat kode: muka Rani di HP, Rani yang asli di belakang sofa', '**"MASA NGGAK KENAL AKU, BU?!"** · kecil "gambar AI, ilustrasi"', 'Mendesak, agak merengek'),
  ('Di video call itu muka Rani, suaranya juga Rani.', '**H2** satu layar penuh dengan bingkai video call, gambarnya sedikit tersendat', 'Muka ✓ · Suara ✓ · "ilustrasi"', 'Pelan, seperti ikut yakin'),
  ('Katanya dompet hilang, butuh lima juta sekarang.', 'H2 tetap, balon permintaan muncul di bawahnya', '**"5 JUTA. SEKARANG."**', 'Terburu-buru'),
  ('Masalahnya... Rani yang asli lagi berdiri di belakang ibunya.', 'H1 lagi, kamera mundur dari HP lalu berhenti di Rani yang asli', '**INI RANI** · **ITU SIAPA?**', 'Jeda di titik-titik, lalu turun'),
  ('Namanya deepfake. Penipu pakai AI buat ganti muka dan suara, langsung pas nelepon.', '**H3**: orang tanpa wajah mengangkat topeng polos di depan HP. Kamera mendekat ke topeng, muka H2 muncul samar di atasnya lewat kode', '**DEEPFAKE** · ganti muka + suara, saat itu juga', 'Menerangkan, serius'),
  ('Bulan ini Google ngingetin, video call sebentar udah bukan bukti.', 'Kartu kutipan bersih, ikon video call dicoret', '**VIDEO CALL SEBENTAR ≠ BUKTI** · kecil "Google, 10 Des 2026"', 'Tegas'),
  ('Mei lalu, warga Mempawah cerita ditelepon bibinya.', 'Peta sederhana Kalimantan Barat digambar lewat kode, titik Mempawah menyala', '**MEMPAWAH, KALBAR** · 16 Mei 2026', 'Bercerita, hormat ke korbannya'),
  ('Mukanya jelas, suaranya sama. Tiga juta terkirim.', 'Dua centang muncul, lalu uang digital meluncur keluar layar', '**Rp3 JUTA TERKIRIM** · kecil "menurut korban, sudah lapor polisi"', 'Berat'),
  ('Ketahuannya baru pas dia dapat nomor asli si bibi.', 'Dua kartu kontak berdampingan tanpa angka: "Bibi (baru)" merah, "Bibi (asli)" hijau', '**YANG MEMBONGKAR: NOMORNYA**', 'Seperti membuka rahasia'),
  ('Jadi jangan uji mukanya. Uji nomornya.', '**H4**: Bu Tini menatap kamera di atas kacamata, tangannya di atas HP', '~~MUKANYA~~ **NOMORNYA**', 'Tegas, ini kalimat kuncinya'),
  ('Tutup. Buka kontak, cari nomor lama Rani,', 'H4 bergerak ke HP yang tertelungkup, daftar kontak digambar ulang di sampingnya', '**1. TUTUP** · **2. CARI NOMOR LAMA**', 'Pelan, satu per satu'),
  ('telepon dari situ. Nggak diangkat? Tanya keluarga yang lain. Uangnya biar nunggu.', '**H5**: Bu Tini menelusuri buku telepon kecil. Di akhir, gembok jatuh di atas tombol "Kirim"', '**3. TELEPON BIASA KE NOMOR LAMA** · tidak diangkat? tanya keluarga lain · **UANGNYA NUNGGU**', 'Menenangkan, tegas di akhir'),
  ('Nggak enak nutup telepon anak sendiri?', '**H6**: Bu Tini mencubit pipi Rani, memastikan ini yang asli', '**NGGAK ENAK?**', 'Hangat, paham perasaannya'),
  ('Anak yang asli nggak bakal marah kamu telepon balik.', 'H6 mendekat ke tawa mereka berdua', '**ANAK YANG ASLI NGGAK BAKAL MARAH**', 'Opini akun ini, yakin'),
  ('Yang maksa malah harus dicurigai.', 'Layar H2 kembali sebentar, kali ini retak dan berwarna merah', '**YANG MAKSA, CURIGAI**', 'Tegas'),
  ('Simpan video ini, nanti malam tonton bareng ibumu.', '**H7**: Rani dan Bu Tini menonton satu HP. Ikon simpan jatuh', '**SIMPAN, TONTON BARENG IBU** · @aikepake', 'Hangat, mengajak'),
  ('Biar siap kalau ada yang nelepon sambil bilang...', 'HP di H7 bergetar, cahaya panggilan masuk memantul di muka mereka, lalu potong ke H1', '**PANGGILAN VIDEO MASUK...**', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 visual=[
  'Semua adegan bertokoh diberi tulisan **"gambar AI, ilustrasi"**. Bingkai video call dan daftar kontak digambar ulang tanpa merek, nama asli, atau nomor.',
  'Kasus Mempawah cuma memakai peta dan ikon. Tidak ada wajah, supaya tidak dikira foto korban.',
  'Layar HP di H1 sengaja dibuat putih polos, lalu diisi H2 lewat kode. Hasilnya muka di layar pasti sama dengan Rani.',
  LABEL,
 ],
 lembar='2. Lembar baru **tidak ada** di video ini. Unggah CS-BU TINI 2 (`tokoh/aikepake-tokoh-bu-tini-2.jpg`), CS-RANI 2 dari video 12, dan CS-PEMBELI (`tokoh/aikepake-tokoh-pembeli.jpg`). Khusus H2 pakai lembar **lama** Rani, sengaja beda baju. Yang baru cuma ruang tamunya.',
 penanda='**Bu Tini** berkacamata bulat hijau toska dan memegang HP bersarung hijau toska. **Rani yang asli** bercelemek merah bata. **Rani palsu di HP** memakai baju krem yang lama. Ikat kepalanya kuning di dua-duanya.',
 shopee_judul='ADA SATU, TAPI SAYA SARANKAN TIDAK DIPASANG',
 shopee=[
  ('Buku telepon atau buku catatan kecil', 'Adegan 12, dipegang Bu Tini', '`buku telepon alamat`, `buku catatan saku`'),
 ],
 shopee_catatan=['Ini video peringatan penipuan. Menempelkan jualan di sini bisa membuat orang ragu niatnya, dan peluang kliknya juga kecil. Biarkan video ini membangun kepercayaan, afiliasinya di video 11 dan 12.'],
 seo=[
  ('penipuan', '38.082 (29 Des)', 'VO ("penipu"), caption, hashtag'),
  ('deepfake', '4.536, pencarian dunia naik 58,9% sehari (27 Des)', 'VO, layar, baris pertama caption, hashtag'),
  ('deepfake ai', '2.888, naik 81,4% (27 Des)', 'caption'),
  ('video call palsu, nomor lama', 'belum ada angkanya, dipakai karena persis masalahnya', 'VO, layar, caption'),
 ],
 alt='Ibu menerima video call dari wajah anaknya yang minta uang, padahal anak yang asli berdiri di belakangnya, lalu diajarkan menelepon balik ke nomor lama',
 sampul='ANAKNYA DI HP. ANAKNYA DI BELAKANG.', sampulA='Bu Tini memegang HP bermuka Rani, Rani yang asli di belakangnya (H1).', sampulB='layar video call retak dengan tulisan "INI AKU, BU".',
 biaya=[
  ('Suara, 1 rekaman', '±560 kredit ElevenLabs'),
  ('8 prompt Muse, 2 hasil per prompt', '4 kredit Higgsfield (0,25 per gambar 2K)'),
  ('Animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Uji di HP-mu
Tidak ada. Langkahnya cuma menutup telepon dan menelepon kontak lama, jadi tidak bergantung pada aplikasi tertentu.''',
 jawab=[
  ('Kalau WhatsApp anakku yang dibajak gimana?', 'Karena itu telepon baliknya lewat telepon biasa, bukan membalas di WhatsApp yang sama.'),
  ('Anakku emang ganti nomor, gimana dong?', 'Tanya dulu ke saudara atau temannya yang kamu kenal. Selama belum pasti, uangnya tunggu.'),
  ('Suruh aja gerakin tangan di depan muka.', 'Boleh dicoba, tapi jangan jadi patokan. Yang lolos belum tentu asli.'),
  ('Aku udah terlanjur transfer.', 'Langsung hubungi bankmu, simpan buktinya, lalu lapor di iasc.ojk.go.id atau telepon 157. OJK menyarankan paling lambat 12 jam.'),
 ],
 caption='''Video call palsu pakai deepfake AI sekarang bisa meniru muka dan suara anakmu, langsung saat menelepon.

Tanggal 10 Desember 2026 Google mengingatkan, video call sebentar sudah bukan bukti. Di Mempawah, seorang warga mengaku kirim Rp3 juta setelah video call dengan muka bibinya. Ketahuannya baru setelah dia dapat nomor asli si bibi.

Jadi yang diuji nomornya:
1. Tutup.
2. Cari nomor lama yang sudah tersimpan di kontakmu.
3. Telepon balik dari situ, pakai telepon biasa. Nggak diangkat? Tanya keluarga lain, uangnya tunggu dulu.

Terlanjur transfer? Hubungi bank, lalu lapor di iasc.ojk.go.id atau telepon 157 secepatnya.

Orang tuamu udah tahu soal ini belum?

Suara dan gambar di video ini dibuat dengan AI. Adegannya ilustrasi.
Sumber: Google, Suara Kalbar, OJK.

#aikepake #deepfake #penipuan #videocall #waspadapenipuan''',
 sematan='Bonus: bikin kata sandi keluarga malam ini. Satu kata aneh yang cuma kalian tahu, dibagi langsung waktu ketemu, jangan lewat chat. Ada yang minta uang? Tanya kata itu dulu. FBI juga menyarankan cara ini.',
 sematan_sumber='[FBI IC3, 3 Des 2024](https://www.ic3.gov/PSA/2024/PSA241203): "Create a secret word or phrase with your family to verify their identity." Saran jangan lewat chat datang dari saya, menjawab komentar "What if the AI also knows the safe word?".',
 cadangan='UDAH VIDEO CALL, MASIH KETIPU',
)
