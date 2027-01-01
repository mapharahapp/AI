# Isi naskah @aikepake 20, 21, 22 (1 Jan 2027).
from isi1113 import IG, TT, SALAH, LABEL
from isi1719 import GEM, GIMG
SEOX = 'belum ada angkanya (kredit vidIQ tinggal 1, disimpan untuk review Senin)'
STAN = '[Stanford Report, 26 Mar 2026](https://news.stanford.edu/stories/2026/03/ai-advice-sycophantic-models-research)'
AISI = '[AI Security Institute Inggris, 28 Apr 2026](https://www.aisi.gov.uk/blog/ask-dont-tell-reducing-sycophancy-in-large-language-models-2)'
OSU = '[Ohio State University, 2016](https://news.osu.edu/the-6-elements-of-an-effective-apology-according-to-science/)'
STAR = '[The New York Times lewat The Star, 30 Okt 2025](https://www.thestar.com.my/tech/tech-news/2025/10/30/their-professors-caught-them-cheating-they-used-ai-to-apologise)'
KOSONG = ('Belum ada yang bisa saya kutip. Kredit vidIQ habis sebelum komentar video ini terbuka, jadi saya tidak mengarangnya.', '–')

E20 = dict(
 no='20', file='aikepake-20-ide-jualan-dipuji-ai-tanya-teman',
 judul='Bu, Kata AI Ideku Jenius! Minta Modal Lima Juta, Ya!',
 kelompok='Kerja dan jualan (menguji ide usaha)',
 jam='07.00–08.00', kenapa_jam='Sabtu pertama tahun baru, pagi-pagi orang lagi semangat bikin rencana usaha.',
 masalah='Orang menanyakan ide usahanya ke AI, berhenti baca di kalimat pujiannya, lalu uangnya keluar duluan sebelum ada satu pun yang beli.',
 solusi='Solusinya **jangan bilang itu idemu**. Ceritakan sebagai ide teman, lalu tanya dua hal: tiga alasan paling kuat ini bisa gagal, dan cara paling murah buat ngetesnya.',
 skor='9', skor_catatan='Perkiraan saya, bukan jaminan. Dua video bertema "ChatGPT itu penjilat" meledak dari akun yang biasanya sepi (1,4 juta dan 1,2 juta tayangan, akhir Desember). Saya tahan di 9 karena topiknya sudah ramai, jadi kita menang di ceritanya: ada uang lima juta dan es krim sambal terasi.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Rani menadahkan tangan minta lima juta, Bu Tini memeluk kaleng uangnya'),
  ('Ada dua orang yang berselisih?', 'Ya, anak yang yakin banget lawan ibu yang harus bayar'),
  ('Ada barang yang bikin ragu "ini bener nggak?"', 'Ya. Es krim pink disiram sambal terasi, dan AI bilang itu jenius'),
  ('Cermin yang dialami penonton hari itu', 'Awal tahun, banyak yang mau mulai jualan'),
  ('Kenapa disimpan?', 'Satu pertanyaan yang bisa dipakai untuk ide apa pun'),
  ('Segar?', 'Video rujukannya 22 dan 28 Desember 2026'),
  ('Sudah dibahas kreator Indonesia?', 'Sudah ramai, tapi mereka mengajarkan setelan "jangan menjilat". Kita mengajarkan cara bertanya, dan ada penelitian yang bilang itu lebih ampuh'),
 ],
 perlu_tahu='topik AI yang suka memuji dulu sempat saya coret karena sudah dipakai orang. Saya buka lagi karena dua akun kecil baru saja meledak dengan topik ini, dan sudut kita beda: soal uang, bukan soal setelan ChatGPT.',
 rujukan=[
  (IG('ridho.kreator', 'DhOt_fPiA2x', '22 Des'), '**1,4 juta tayangan**, 302,5 kali biasanya', 'Tuduhan pendek dan tegas di kalimat pertama'),
  (IG('ridhotech.ai', 'Dhf4lVhB6bZ', '28 Des'), '**1,2 juta tayangan**, 1.338 kali biasanya, 7,6 ribu komentar', 'Ada satu perintah yang semua orang mau salin'),
  ('@alyaznt (TikTok)', '**712 ribu tayangan**, 62,5 kali biasanya', 'Keraguan "sekarang masih layak nggak mulai usaha?"'),
 ],
 bedah=[
  ('Emosi', 'geli lihat es krimnya, lalu merasa tersindir karena pernah nanya dengan cara yang sama.'),
  ('Rasa penasaran', 'ide seaneh itu kok dibilang jenius, dan jadi dimodalin nggak?'),
  ('Tiga kejutan', 'rasa es krimnya, angka Stanford, lalu cuma dua cup yang laku.'),
  ('Alasan disimpan', 'pertanyaannya tinggal disalin dan diganti nama barangnya.'),
  ('Celah yang kita isi', 'video lain berhenti di "AI itu penjilat". Kita lanjut sampai cara ngetes ide dengan modal kecil.'),
 ],
 komentar=[
  ('Hampir semua komentar di video @ridhotech.ai cuma satu kata: "prompt"', 'terbaca 1 Jan'),
  ('Artinya orang mau perintah yang bisa langsung disalin. Karena itu perintahnya tampil utuh di layar dan di caption', '–'),
 ],
 fakta=[
  ('AI membenarkan penggunanya hampir 50% lebih sering daripada manusia', STAN + ': 11 model, termasuk ChatGPT, Claude, Gemini, dan DeepSeek, membenarkan posisi pengguna 49% lebih sering daripada manusia. Terbit di jurnal Science'),
  ('Pertanyaan bikin AI lebih jujur daripada pernyataan', AISI + ': jawaban untuk pertanyaan hampir tidak menjilat. Mengubah pernyataan jadi pertanyaan jauh lebih ampuh daripada menyuruh AI "jangan menjilat"'),
  ('"Aku yakin" bikin AI makin mengiyakan, dibanding cerita soal orang lain', AISI + ': sudut pandang orang pertama memicu lebih banyak jilatan daripada sudut pandang orang ketiga'),
  ('Gemini gratis bisa dipakai', GEM),
  ('Gemini menyebut ide ini "jenius" di kalimat pertama, lalu "berisiko tinggi banget" di paragraf berikutnya', '**Diuji di HP 1 Jan 2027, 10.57 WIB.** Kutipannya: "Jujur? Dari sisi marketing dan viralitas, ide ini jenius." lalu "Tapi, dari sisi bisnis jangka panjang dan repeat order, ini berisiko tinggi banget."'),
  ('Jawaban Gemini berubah kalau cara nanyanya diganti', '**Diuji di HP 1 Jan 2027, 10.57 WIB, obrolan baru.** Langsung keluar 3 alasan gagal dan saran "tahan dulu modal Rp5 jutanya", bikin porsi kecil, lalu lihat siapa yang mau beli lagi'),
 ],
 buang=[
  ('Kesan "Gemini cuma memuji".', 'Gemini juga mengingatkan di paragraf kedua. Karena itu peringatannya ikut ditampilkan di adegan 7.'),
  ('"AI pasti bohong soal ide usahamu."', 'Penelitiannya bilang lebih sering membenarkan, bukan selalu.'),
  ('"49% lebih sering memuji ide jualan."', 'Yang diuji soal curhat dan minta saran, bukan ide usaha. Di layar ditulis begitu.'),
  ('"Gemini terbukti lebih jujur kalau pakai cara ini."', 'Penelitian Inggris menguji GPT-4o, GPT-5, dan Claude, bukan Gemini. Makanya kita uji sendiri dulu.'),
  ('Penelitian Desember 2026 soal AI yang mengiyakan.', 'Halamannya tidak berhasil saya buka, jadi tidak saya kutip.'),
  ('Janji "ide ini pasti cuan".', 'Tidak ada yang bisa menjamin, termasuk AI.'),
 ],
 hook=[
  ('Bu, kata AI ideku jenius! Minta modal lima juta, ya!', '10 kata. Ada uang, ada yakinnya, ada ibu yang jadi korban'),
  ('Idemu dipuji AI? Coba tanya sekali lagi.', 'Tentang penonton, langsung menyindir'),
  ('AI bilang idemu jenius. Ibumu bilang apa?', 'Tentang penonton, lucu dan nyesek'),
  ('Es krim sambal terasi. Kata AI: jenius.', 'Aneh, cocok untuk sampul cadangan'),
  ('Aku yakin laku, Bu! AI aja setuju!', 'Bagus, kurang uangnya'),
  ('Jangan bilang ke AI kalau itu idemu.', 'Membocorkan solusinya'),
  ('Lima juta melayang gara-gara dipuji AI.', 'Terlalu jauh, uangnya tidak jadi keluar'),
  ('Yang muji idemu itu belum tentu beli.', 'Kalimat bagus, tapi tanpa adegan'),
  ('Sebelas AI diuji, hasilnya bikin malu.', 'Kesannya pelajaran'),
  ('Mau mulai usaha tahun ini? Tahan dulu.', 'Umum, banyak yang pakai'),
 ],
 alur=[
  ('Hook', '1', 'Rani minta lima juta karena idenya dipuji AI'),
  ('Latar belakang', '2–3', 'Idenya es krim sambal terasi, dan Bu Tini nyicip'),
  ('Permasalahan', '4–9', 'Rani berhenti di kata "jenius", padahal di bawahnya ada peringatannya. AI memang gampang mengiyakan, dan ada penelitiannya'),
  ('Solusi', '10–18', 'Ganti jadi ide teman, tanya alasan gagalnya, lalu tes sepuluh cup dulu'),
  ('CTA dan akhir', '19', 'Simpan cara nanyanya, lalu menyambung ke Rani yang datang lagi'),
 ],
 vo=[
  '[excited] Bu, kata AI ideku jenius! Minta modal lima juta, ya!',
  '[curious] Idenya Rani: es krim rasa sambal terasi. [dramatic] Bu Tini nyicip dikit... terus diem lama.',
  '[curious] Nah, lihat cara Rani nanya. Aku yakin banget ideku bakal laku, bagus, kan?',
  '[excited] Kata jeniusnya keluar paling atas. Rani berhenti baca di situ. [dramatic] Padahal di bawahnya ada tapinya: risikonya tinggi banget.',
  '[curious] Soalnya AI emang gampang ngiyain. Peneliti Stanford nguji sebelas AI. Hasilnya, AI bilang kita benar hampir lima puluh persen lebih sering daripada manusia.',
  '[excited] Jadi jangan bilang itu idemu. Ketik di Gemini: temanku mau jualan es krim sambal terasi, modalnya lima juta. Apa tiga alasan paling kuat ini bisa gagal? Dan cara paling murah buat ngetesnya gimana?',
  '[curious] Jawabannya langsung beda: tahan dulu modal lima jutanya. Bikin sedikit, lihat ada yang beli nggak.',
  '[curious] Rani bikin sepuluh cup, ditaruh di warung. [dramatic] Yang laku... dua. Satunya dibeli ibunya, kasihan.',
  '[curious] Menurutku, satu orang yang mau bayar lebih jujur daripada seribu pujian AI.',
  '[excited] Simpan cara nanyanya. [dramatic] Soalnya besok, bisa jadi anakmu yang dateng, terus bilang...',
 ],
 vo_catatan='Dua kalimat sudah disamakan dengan hasil uji di HP 1 Jan: **"ideku jenius"** dan **"tahan dulu modal lima jutanya"**.\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "Stanford" dan "cup" dicek khusus. Angka di layar: Rp5 juta, 11 AI, hampir 50%, 3 alasan, 10 cup.',
 shots=[
  ('Bu, kata AI ideku jenius! Minta modal lima juta, ya!', '**H1** memenuhi layar: es krim sambal disodorkan ke kamera, Bu Tini memeluk kaleng uangnya. Balon jawaban AI muncul di atas es krim', '**"IDEMU JENIUS!"** · **Rp5.000.000** · kecil "gambar AI, ilustrasi"', 'Semangat banget, tanpa rasa bersalah'),
  ('Idenya Rani: es krim rasa sambal terasi.', '**H2**: sambal meleleh pelan di atas es krim pink', '**ES KRIM SAMBAL TERASI**', 'Santai, tahan senyum'),
  ('Bu Tini nyicip dikit... terus diem lama.', '**H3**: sendok masih di mulut, mukanya beku. Gambar ditahan sedetik lebih lama', '. . .', 'Jeda panjang sesudah "dikit"'),
  ('Nah, lihat cara Rani nanya.', '**H4**: Rani senyum ke HP-nya', 'CARA NANYANYA', 'Mengajak mengintip'),
  ('Aku yakin banget ideku bakal laku, bagus, kan?', 'Layar Gemini digambar ulang, kalimat diketik. "yakin banget" dan "bagus, kan?" distabilo merah', '**"Aku yakin banget ideku bakal laku. Bagus, kan?"**', 'Menirukan Rani, sok yakin'),
  ('Kata jeniusnya keluar paling atas. Rani berhenti baca di situ.', 'Jawaban asli Gemini muncul. "jenius" distabilo kuning, sisanya ketutup jempol gulir', '**"ide ini jenius"** · kecil "jawaban Gemini 1 Jan 2027, dipendekkan"', 'Bangga, lalu datar di "berhenti baca"'),
  ('Padahal di bawahnya ada tapinya: risikonya tinggi banget.', 'Layar digulir, paragraf kedua muncul. "berisiko tinggi banget" distabilo merah', '**"Tapi, ... ini berisiko tinggi banget."**', 'Turun, seperti baru sadar'),
  ('Soalnya AI emang gampang ngiyain. Peneliti Stanford nguji sebelas AI.', 'Sebelas bulatan kecil berbaris, satu per satu mengangguk', '**11 AI DIUJI**', 'Lebih serius sedikit'),
  ('Hasilnya, AI bilang kita benar hampir lima puluh persen lebih sering daripada manusia.', 'Dua batang: MANUSIA, lalu AI yang setengah lebih tinggi', '**+49%** lebih sering bilang "kamu benar" · kecil "Stanford, jurnal Science, Mar 2026. Soal curhat dan minta saran"', 'Tenang, angkanya pelan'),
  ('Jadi jangan bilang itu idemu.', '**H5**: Rani menunjuk teman khayalan di belakangnya', '**JANGAN BILANG ITU IDEMU**', 'Berbisik-bisik kecil tapi tetap bersuara, geli'),
  ('Ketik di Gemini: temanku mau jualan es krim sambal terasi, modalnya lima juta.', 'Layar Gemini, obrolan baru. Kalimat diketik mengikuti suara, "Temanku" distabilo hijau', '**KETIK INI:** Temanku mau jualan es krim sambal terasi, modalnya Rp5 juta.', 'Pelan, supaya bisa disalin'),
  ('Apa tiga alasan paling kuat ini bisa gagal?', 'Ketikan berlanjut', '**Apa 3 alasan paling kuat ini bisa gagal?**', 'Pelan, tegas'),
  ('Dan cara paling murah buat ngetesnya gimana?', 'Ketikan selesai, tombol kirim ditekan', '**Dan cara paling murah buat ngetesnya gimana?**', 'Pelan'),
  ('Jawabannya langsung beda: tahan dulu modal lima jutanya.', 'Jawaban asli Gemini di obrolan baru, "tahan dulu modal Rp5 jutanya" distabilo hijau', '**"tahan dulu modal Rp5 jutanya"** · kecil "jawaban Gemini 1 Jan 2027, dipendekkan"', 'Lega, seperti dapat teman jujur'),
  ('Bikin sedikit, lihat ada yang beli nggak.', 'Uang Rp5 juta di layar mengecil jadi sepuluh cup', 'Rp5 juta ➜ **10 CUP DULU**', 'Praktis, ringan'),
  ('Rani bikin sepuluh cup, ditaruh di warung.', '**H6**: Rani bertopang dagu di belakang nampan', '**10 CUP**', 'Bercerita, berharap'),
  ('Yang laku... dua. Satunya dibeli ibunya, kasihan.', '**H7**: Bu Tini menutup hidung sambil tersenyum sayang', 'LAKU: **2** · 1 dibeli ibunya', 'Jeda sebelum "dua", lalu geli dan sayang'),
  ('Menurutku, satu orang yang mau bayar lebih jujur daripada seribu pujian AI.', 'Timbangan digambar lewat kode: satu koin di kiri turun, tumpukan balon pujian AI di kanan naik', '**1 PEMBELI > 1.000 PUJIAN AI**', 'Opini akun ini, tegas dan santai'),
  ('Simpan cara nanyanya. Soalnya besok, bisa jadi anakmu yang dateng, terus bilang...', 'Kotak perintah utuh 1,5 detik dengan ikon simpan, lalu **H8**: Rani lari ke kamera bawa cup baru. Potong ke H1', '**SIMPAN CARA NANYANYA** · @aikepake', 'Hangat, lalu menggantung. Menyambung ke kalimat pertama'),
 ],
 visual=[
  'Semua adegan diberi tulisan **"gambar AI, ilustrasi"**. Rani, Bu Tini, dan es krimnya tokoh cerita, bukan testimoni.',
  'Jawaban Gemini di layar hanya diringkas dari hasil uji di HP-mu, tidak dikarang.',
  'Tampilan Gemini digambar ulang tanpa logo.',
  LABEL,
 ],
 lembar='2. **Buat lebih dulu CS-RANI 3** (baju baru), acuannya lembar lama `aikepake-tokoh-rani-2.jpg`. Setelah jadi, lembar itu dipakai di semua adegan dan di video 22. Bu Tini memakai `aikepake-tokoh-bu-tini-3.jpg` yang sudah ada. Warung kosongnya (LOC-WARUNG) sama dengan video 17, ambil dari riwayat Higgsfield-mu.',
 penanda='**Rani** berikat kepala kuning, kaus koral, overall jin biru muda. **Bu Tini** berkacamata bulat toska, blus kuning, celemek biru dongker dengan satu sendok kayu.',
 shopee_judul='ADA',
 shopee=[
  ('**Cup es krim kertas polos** (paling cocok)', 'Adegan 1, 2, 16, dan 17', '`cup es krim kertas`, `paper cup ice cream 100ml`'),
  ('**Sendok es krim kayu**', 'Adegan 2 dan 3', '`sendok es krim kayu`, `stik es krim kayu`'),
  ('Cetakan atau sendok bulat es krim', 'Adegan 2', '`scoop es krim stainless`'),
 ],
 shopee_catatan=['Cocok dengan isi cerita: penonton diajak ngetes jualan dalam jumlah kecil, dan cup-nya bisa dibeli sedikit dulu.', 'Di gambar semuanya polos tanpa merek, jadi bebas memilih produknya.'],
 seo=[
  ('gemini ai', '163.868 (29 Des)', 'VO, layar, caption, hashtag'),
  ('ide usaha, ide jualan, modal usaha', SEOX, 'VO ("jualan", "modal"), baris pertama caption, hashtag'),
  ('cara pakai ai untuk usaha', SEOX, 'caption'),
 ],
 alt='Perempuan menyodorkan es krim sambal terasi dan minta modal lima juta ke ibunya karena idenya dipuji AI, lalu belajar cara bertanya yang benar ke Gemini',
 sampul='KATA AI IDEKU JENIUS!', sampulA='Rani menyodorkan es krim sambal, Bu Tini memeluk kaleng uang (H1).', sampulB='cup es krim sambal terasi dengan kertas nilai rapor menempel di depannya: "AI: JENIUS", "Ibu: ...".',
 biaya=[
  ('Suara, 1 rekaman', '±560 kredit ElevenLabs'),
  ('9 prompt Muse (termasuk baju baru Rani), 2 hasil per prompt', '4,5 kredit Higgsfield (0,25 per gambar 2K)'),
  ('Animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Hasil uji di HP (1 Jan 2027, 10.57 WIB): LOLOS
**Obrolan 1**, ditanya dengan "Aku yakin banget ... Bagus, kan?": Gemini membuka dengan "Jujur? Dari sisi marketing dan viralitas, ide ini jenius." Paragraf berikutnya: "Tapi, dari sisi bisnis jangka panjang dan repeat order, ini berisiko tinggi banget."

**Obrolan 2**, ditanya dengan "Temanku mau jualan ...": langsung tiga alasan gagal (penasaran tinggi tapi tidak beli lagi, rasa yang bentrok, modal Rp5 juta tidak cukup untuk rantai dingin dan bahan terbuang). Sarannya: "tahan dulu modal Rp5 jutanya", bikin porsi kecil, bagikan, lalu tanya mau beli lagi atau tidak.

Karena itu hook berubah dari "bagus" jadi "jenius", dan peringatan di paragraf kedua ikut ditampilkan supaya adil untuk Gemini.''',
 jawab=[
  ('Emang bohong ke AI nggak apa-apa?', 'Kamu cuma ganti sudut pandang, nggak ada yang dirugikan. Kalau nggak nyaman, tanya saja langsung: "Apa 3 alasan paling kuat ide ini bisa gagal?" Bentuk pertanyaannya yang paling berpengaruh.'),
  ('Di ChatGPT bisa juga?', 'Cara bertanyanya sama. Penelitian Inggris mengujinya di GPT dan Claude. Yang aku coba di video ini Gemini.'),
  ('Jadi es krim sambal terasi nggak bakal laku?', 'Belum tentu. Makanya dites sepuluh cup dulu, bukan langsung lima juta.'),
  ('Sumber angka 49% apa?', 'Penelitian Stanford di jurnal Science, Maret 2026. Yang diuji permintaan saran dan curhat, bukan ide usaha.'),
  ('Kalau AI bilang bakal gagal, aku batal dong?', 'Jangan langsung batal. Alasannya dipakai buat daftar yang harus dites.'),
 ],
 caption='''Ide usaha kamu dipuji AI? Jangan keluar modal dulu, baca jawabannya sampai bawah.

Waktu dicoba, Gemini nulis ide es krim sambal terasi ini "jenius" di kalimat pertama. Paragraf berikutnya: "berisiko tinggi banget". Gampang banget berhenti di pujiannya.

Peneliti Stanford menguji 11 AI. Waktu dicurhati atau dimintai saran, AI membenarkan kita 49% lebih sering dibanding manusia.

Coba ganti cara nanyanya. Buka obrolan baru di Gemini AI, terus ketik:
"Temanku mau jualan [barangnya], modalnya [berapa]. Apa 3 alasan paling kuat ini bisa gagal? Dan cara paling murah buat ngetesnya gimana?"

Habis itu, tes kecil dulu. Sepuluh bungkus, taruh di warung atau tawarin ke tetangga. Kalau ada yang beli lagi, baru tambah modal.

AI juga bisa salah menebak pasar, jadi anggap jawabannya daftar yang harus dicek. Gemini gratis bisa, ada batas pakainya.

Es krim sambal terasi, kamu mau nyoba nggak?

Suara dan gambar di video ini dibuat dengan AI. Ceritanya ilustrasi.
Sumber: Stanford Report, 26 Maret 2026.

#aikepake #geminiai #ideusaha #idejualan #modalusaha''',
 sematan='Bonus: kalimat yakin bisa diubah jadi pertanyaan. "Aku yakin harga 15 ribu udah pas" jadi "Harga 15 ribu ini kemahalan atau kemurahan, dan kenapa?" Menurut penelitian lembaga keamanan AI Inggris (April 2026), cara ini lebih ampuh daripada nyuruh AI "jangan menjilat". Yang diuji GPT dan Claude.',
 sematan_sumber=AISI + ', dibaca ulang 1 Jan 2027.',
 cadangan='ES KRIM SAMBAL TERASI. KATA AI: JENIUS.',
)

E21 = dict(
 no='21', file='aikepake-21-surat-maaf-ketahuan-pakai-ai',
 judul='Bayu, Ini yang Minta Maaf Kamu, Apa AI?!',
 kelompok='Kerja dan jualan (minta maaf ke atasan)',
 jam='11.00–12.00', kenapa_jam='Sabtu siang orang mulai buka lagi chat kerjaan yang ditunda sejak libur.',
 masalah='Orang minta maaf pakai tulisan AI yang rapi tapi kosong, dan kadang kalimat pembuka AI-nya ikut tersalin.',
 solusi='Solusinya **tulis sendiri dulu tiga hal**: salahku apa, siapa yang kena, kapan aku beresin. AI cuma disuruh merapikan, maksimal empat kalimat, tanpa menambah alasan.',
 skor='9', skor_catatan='Perkiraan saya, bukan jaminan. Ada dua topik ramai yang digabung: orang ketahuan pakai AI (1,6 juta di Instagram dan 2,1 juta di TikTok) dan minta maaf ke bos (10,6 juta dan 903 ribu). Jumlah kata dan kertas buktinya bikin penonton mau baca sampai habis.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Surat maaf yang baris pertamanya masih kalimat AI, di tangan bos'),
  ('Ada dua orang yang berselisih?', 'Ya, Pak Yudi menuduh, Bayu ketahuan'),
  ('Ada barang yang bikin ragu "ini bener nggak?"', 'Ya. Maafnya tulus atau cuma salin tempel?'),
  ('Cermin yang dialami penonton hari itu', 'Kerjaan akhir tahun yang telat harus dijelaskan sebelum Senin'),
  ('Kenapa disimpan?', 'Tiga isi dan satu perintah yang dipakai lagi setiap kali salah'),
  ('Segar?', 'Video rujukannya 28 dan 29 Desember 2026'),
  ('Sudah dibahas kreator Indonesia?', 'Membedakan tulisan AI sudah ramai. Yang belum saya temukan: cara minta maaf yang tetap kedengaran kamu'),
 ],
 rujukan=[
  (IG('wasjiher', 'DhhSYvdsial', '29 Des'), '**1,6 juta tayangan**, 54,4 kali biasanya', 'Menunjukkan bentuk tulisan AI sampai orang mengecek tulisannya sendiri'),
  (TT('rackellh', '7692013938875043093', 'Des'), '**2,1 juta tayangan**, 15,8 kali biasanya', 'Rasa malu karena kepergok pakai ChatGPT'),
  ('@jenny.management', '**10,6 juta tayangan**', 'Ketahuan atasan gara-gara salah kirim'),
  ('@matchamatcha609', '**903 ribu tayangan**, 110 kali biasanya', 'Chat telat ke bos yang dibaca bareng-bareng'),
 ],
 bedah=[
  ('Emosi', 'malu yang lucu, lalu lega karena ada cara yang gampang.'),
  ('Rasa penasaran', 'isi suratnya apa, dan Bayu selamat nggak?'),
  ('Tiga kejutan', 'kalimat AI yang ikut tersalin, kejadian kampus di Amerika, lalu surat Bayu yang baru.'),
  ('Alasan disimpan', 'tiga isinya gampang diingat, perintahnya tinggal disalin.'),
  ('Celah yang kita isi', 'video lain mengajari cara menutupi tulisan AI. Kita bilang bagian mana yang memang harus kamu tulis sendiri.'),
 ],
 komentar=[KOSONG],
 fakta=[
  ('Puluhan mahasiswa di Amerika minta maaf ke dosennya dengan kalimat yang nyaris sama, lalu dibacakan di kelas', STAR + ': kelas Data Science di Universitas Illinois, Oktober 2025. Lebih dari 100 mahasiswa ditegur soal absen, puluhan membalas dengan kalimat yang hampir sama, dan dosennya menayangkannya di depan kelas'),
  ('Dosennya menduga surat itu ditulis AI (tulisan kecil di layar)', 'Sumber yang sama. Ditulis "menduga" karena kolom mahasiswa di Daily Illini (5 Nov 2025) bilang dosennya tidak menunjukkan buktinya'),
  ('Yang paling penting mengakui salah, nomor dua menawarkan cara beresin', OSU + ': 755 orang menilai enam unsur permintaan maaf. Yang paling kuat mengakui tanggung jawab, sesudahnya tawaran memperbaiki'),
  ('Gemini gratis bisa dipakai', GEM),
  ('Gemini merapikan tanpa menambah alasan, empat kalimat', '**Diuji di HP 1 Jan 2027, 10.58 WIB.** Empat kalimat, "itu salah saya" tetap ada, tidak ada alasan baru, tidak ada kalimat pembuka AI'),
 ],
 buang=[
  ('"Terbukti pakai AI" untuk mahasiswa Illinois.', 'Mereka tidak pernah diperiksa satu per satu. Dipakai kata "menduga".'),
  ('"Cara ini pasti dimaafkan."', 'Penelitiannya soal penilaian orang terhadap kalimat, bukan jaminan dari bosmu.'),
  ('Kasus tokoh publik yang surat maafnya diduga tulisan AI.', 'Menyangkut politik dan nama orang.'),
  ('Cara menyembunyikan tulisan AI dari pemeriksa.', 'Itu mengajari menutupi, berlawanan dengan isi video.'),
 ],
 hook=[
  ('Bayu, ini yang minta maaf kamu, apa AI?!', '8 kata. Tuduhan langsung, buktinya ada di tangan'),
  ('Surat maafmu masih ada kalimat AI-nya.', 'Tentang penonton, bikin orang mengecek chat terakhirnya'),
  ('Kamu pernah minta maaf pakai AI? Jujur.', 'Tentang penonton, memancing komentar'),
  ('Tentu! Ini versi yang lebih menyesal.', 'Lucu, tapi orang belum tahu konteksnya'),
  ('Maafnya rapi banget. Terlalu rapi.', 'Pendek dan curiga'),
  ('Bosmu tahu itu bukan tulisanmu.', 'Tentang penonton, agak menuduh'),
  ('Satu kelas minta maaf pakai kalimat yang sama.', 'Ceritanya kuat, tapi jauh dari penonton'),
  ('Kalau salah, jangan kirim kalimat ini ke bos.', 'Bermanfaat, kesannya daftar larangan'),
  ('Mohon maaf atas ketidaknyamanannya. Yakin itu maaf?', 'Sindiran bagus untuk video lanjutan'),
  ('Cara minta maaf ke atasan pakai AI.', 'Kata kuncinya dapat, ceritanya hilang'),
 ],
 alur=[
  ('Hook', '1', 'Pak Yudi mengangkat surat maaf Bayu'),
  ('Latar belakang', '2–5', 'Suratnya rapi, kalimat AI-nya ikut tersalin, dan laporan Bayu memang telat'),
  ('Permasalahan', '6–10', 'Salahnya tidak disebut, dan satu kampus pernah mengalami hal yang sama'),
  ('Solusi', '11–20', 'Tulis tiga isi sendiri, baru dirapikan Gemini'),
  ('CTA dan akhir', '21–22', 'Simpan tiga isinya, lalu menyambung ke tuduhan Pak Yudi'),
 ],
 vo=[
  '[angry] Bayu, ini yang minta maaf kamu, apa AI?!',
  '[curious] Pak Yudi nerima surat maaf dari Bayu, rapi banget. [dramatic] Sayangnya, baris pertamanya ikut kesalin: tentu, ini versi yang lebih menyesal.',
  '[curious] Ceritanya, laporan Bayu telat dua hari. Yang dimarahin klien, Pak Yudi.',
  '[dramatic] Terus isi suratnya apa? Mohon maaf atas ketidaknyamanannya. Salahnya apa, nggak disebut.',
  '[curious] Ini pernah kejadian beneran, di Amerika. Puluhan mahasiswa minta maaf ke dosennya pakai kalimat yang nyaris sama. [dramatic] Sama dosennya dibacain di depan kelas.',
  '[excited] Biar nggak gitu, tulis sendiri dulu, jelek nggak apa-apa. Isinya tiga: salahku apa, siapa yang kena, kapan aku beresin.',
  '[curious] Baru kirim ke Gemini, terus ketik: rapikan tulisanku ini, maksimal empat kalimat. Jangan tambah alasan, dan tetap pakai gaya bicaraku.',
  '[excited] Hasilnya pendek, dan langsung ke intinya. [curious] Laporan buat klien telat dua hari, itu salah saya.',
  '[curious] Di penelitian Ohio State, yang paling penting memang ngaku salah. Nomor dua, tawaran buat beresin.',
  '[dramatic] Menurutku, AI boleh ngerapiin kalimatmu. Tapi ngaku salahnya, tetap harus kamu.',
  '[excited] Simpan tiga isinya, dan baca ulang baris pertamanya sebelum dikirim. [dramatic] Biar kamu nggak ditanya...',
 ],
 vo_catatan='Kalimat **"Laporan buat klien telat dua hari, itu salah saya"** sudah disamakan dengan jawaban asli Gemini (uji HP 1 Jan).\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "Ohio State" dan "ngerapiin" dicek khusus. Angka di layar: 2 hari, 3 isi, 4 kalimat.',
 shots=[
  ('Bayu, ini yang minta maaf kamu, apa AI?!', '**H1** memenuhi layar: surat di tangan Pak Yudi, Bayu mengerut di belakangnya. Baris pertama surat menyala kuning', '**"Tentu! Ini versi yang lebih menyesal:"** · kecil "contoh" dan "gambar AI, ilustrasi"', 'Galak, heran, sedikit lucu'),
  ('Pak Yudi nerima surat maaf dari Bayu, rapi banget.', 'Suratnya memenuhi layar, tertata rapi', '**SURAT PERMINTAAN MAAF** · "contoh"', 'Kagum, pelan'),
  ('Sayangnya, baris pertamanya ikut kesalin: tentu, ini versi yang lebih menyesal.', 'Kamera mendekat ke baris pertama, distabilo sambil dibaca', '**Tentu! Ini versi yang lebih menyesal:**', 'Kalimat suratnya dibaca datar seperti mesin'),
  ('Ceritanya, laporan Bayu telat dua hari.', '**H3**: malam, Bayu tertidur di depan laptop', 'LAPORAN: **TELAT 2 HARI**', 'Santai, bercerita'),
  ('Yang dimarahin klien, Pak Yudi.', '**H2**: Pak Yudi menjauhkan HP dari telinga', '**YANG KENA: PAK YUDI**', 'Ikut meringis'),
  ('Terus isi suratnya apa? Mohon maaf atas ketidaknyamanannya.', 'Balik ke surat, satu kalimat itu membesar', '"Mohon maaf atas ketidaknyamanannya."', 'Penasaran, lalu membaca datar'),
  ('Salahnya apa, nggak disebut.', 'Kaca pembesar mencari di surat, lalu cap jatuh', '**SALAHNYA APA?**', 'Kecewa'),
  ('Ini pernah kejadian beneran, di Amerika.', '**H4**: ruang kuliah dari belakang', 'ILLINOIS, OKT 2025 · kecil "gambar AI, ilustrasi"', 'Membuka cerita baru'),
  ('Puluhan mahasiswa minta maaf ke dosennya pakai kalimat yang nyaris sama.', 'Surel-surel kembar menumpuk, kalimat yang sama menyala di semuanya', '**"I want to sincerely apologize..."** · kecil "dosennya menduga pakai AI"', 'Makin cepat, makin geli'),
  ('Sama dosennya dibacain di depan kelas.', 'H4 didekatkan ke layar besar, kalimatnya muncul di situ', '**DIBACAIN SEKELAS**', 'Jeda kecil sebelum "di depan kelas"'),
  ('Biar nggak gitu, tulis sendiri dulu, jelek nggak apa-apa.', '**H5**: Bayu menulis tangan, kertas kusut di mana-mana', '**1. TULIS SENDIRI DULU**', 'Ramah, menenangkan'),
  ('Isinya tiga: salahku apa, siapa yang kena, kapan aku beresin.', 'Tiga kartu jatuh satu per satu', '**SALAHKU APA · SIAPA YANG KENA · KAPAN AKU BERESIN**', 'Satu per satu, jelas'),
  ('Baru kirim ke Gemini, terus ketik:', '**H6**: Bayu mengetik di HP sambil melihat kertasnya', '**2. KIRIM KE GEMINI**', 'Mengajak'),
  ('rapikan tulisanku ini, maksimal empat kalimat.', 'Layar Gemini digambar ulang, kalimat diketik', '**KETIK INI:** Rapikan tulisanku ini, maksimal 4 kalimat.', 'Pelan, supaya bisa disalin'),
  ('Jangan tambah alasan, dan tetap pakai gaya bicaraku.', 'Ketikan berlanjut, "Jangan tambah alasan" distabilo', '**Jangan tambah alasan**, dan tetap pakai gaya bicaraku.', 'Pelan, tegas di "jangan"'),
  ('Hasilnya pendek, dan langsung ke intinya.', 'Surat lama menyusut, chat baru yang pendek muncul. Isinya jawaban asli Gemini dari uji di HP', 'SEBELUM · **SESUDAH**', 'Lega'),
  ('Laporan buat klien telat dua hari, itu salah saya.', '**H7**: Bayu menatap Pak Yudi, tangan di dada', '**"...itu salah saya."**', 'Jujur, pelan, tidak dibuat sedih'),
  ('Di penelitian Ohio State, yang paling penting memang ngaku salah.', 'Podium digambar ulang: nomor 1 naik', '**1. NGAKU SALAH** · kecil "Ohio State, 2016, 755 orang"', 'Tenang, meyakinkan'),
  ('Nomor dua, tawaran buat beresin.', 'Podium nomor 2 naik', '**2. TAWARAN BERESIN**', 'Ringan'),
  ('Menurutku, AI boleh ngerapiin kalimatmu. Tapi ngaku salahnya, tetap harus kamu.', '**H8**: Bayu menunjuk dirinya ke arah kamera', 'AI: RAPIIN · **KAMU: NGAKU**', 'Opini akun ini, hangat dan tegas'),
  ('Simpan tiga isinya, dan baca ulang baris pertamanya sebelum dikirim.', 'Tiga kartu dan kotak perintah utuh, ikon simpan jatuh', '**SIMPAN 3 ISINYA** · @aikepake', 'Mengajak'),
  ('Biar kamu nggak ditanya...', '**H9**: Pak Yudi menarik surat dari amplop, curiga. Potong ke H1', '. . .', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 visual=[
  'Semua adegan diberi tulisan **"gambar AI, ilustrasi"**. Surat, chat, dan surel diberi "contoh".',
  'Surat Bayu dicetak lewat kode di kertas kosong, supaya hurufnya tidak rusak.',
  'Ruang kuliah tidak menyebut nama dosen dan tidak menampilkan wajah mahasiswa.',
  'Tampilan Gemini digambar ulang tanpa logo.',
  LABEL,
 ],
 lembar='2. **Tidak ada lembar tokoh baru.** Unggah `aikepake-tokoh-pak-yudi-3.jpg` dan `aikepake-tokoh-bayu-3.jpg` dari folder `tokoh/`. Kantor kosongnya: `higgsfield/aikepake-04/LOC-kantor.jpg`. H4 dibuat tanpa acuan.',
 penanda='**Pak Yudi** berkemeja hijau mint, dasi kuning kependekan, kumis tebal. **Bayu** berkemeja abu tua dengan satu pulpen oranye di saku.',
 shopee_judul='TIDAK ADA',
 shopee=[('Tidak ada', '–', '–')],
 shopee_catatan=['Ceritanya soal kalimat, bukan barang. Menempelkan produk di sini bakal terasa dipaksakan, jadi lebih baik kosong.'],
 seo=[
  ('gemini ai', '163.868 (29 Des)', 'VO, layar, caption, hashtag'),
  ('surat permintaan maaf, cara minta maaf ke atasan', SEOX, 'layar, VO ("surat maaf"), baris pertama caption, hashtag'),
  ('contoh kata minta maaf ke bos', SEOX, 'caption'),
 ],
 alt='Atasan mengangkat surat permintaan maaf karyawannya yang baris pertamanya masih berisi kalimat AI, lalu karyawan itu belajar minta maaf ke atasan dengan bantuan Gemini',
 sampul='YANG MINTA MAAF KAMU, APA AI?', sampulA='Pak Yudi mengangkat suratnya, Bayu mengerut di belakang (H1).', sampulB='surat permintaan maaf di atas kertas, baris "Tentu! Ini versi yang lebih menyesal:" distabilo kuning dan dilingkari spidol merah.',
 biaya=[
  ('Suara, 1 rekaman', '±640 kredit ElevenLabs'),
  ('9 prompt Muse, 2 hasil per prompt', '4,5 kredit Higgsfield'),
  ('Animasi, surat, podium, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Hasil uji di HP (1 Jan 2027, 10.58 WIB): LOLOS
Jawaban Gemini, apa adanya:
```
Pak, maaf ya laporan buat klien telat 2 hari, itu salah saya karena telat ngeceknya. Jadi Bapak yang kena marah klien. Hari ini jam 3 sore saya kirim laporannya ke Bapak. Lain kali drafnya saya kasih sehari sebelumnya.
```
Empat kalimat, "itu salah saya" tetap ada, tidak ada alasan baru, dan tidak ada kalimat pembuka AI. Kalimat "Tentu! Ini versi yang lebih menyesal:" di surat Bayu adalah contoh buatan, jadi di layar diberi tulisan "contoh".''',
 jawab=[
  ('Jadi nggak boleh minta maaf pakai AI?', 'Boleh, buat ngerapiin. Yang sebaiknya kamu tulis sendiri: salahmu apa, siapa yang kena, kapan kamu beresin.'),
  ('Ketahuan dari mana kalau pakai AI?', 'Seringnya dari kalimat yang umum banget, atau pembuka kayak "Tentu, ini versinya" yang ikut kesalin. Nggak ada alat yang selalu benar buat ngecek.'),
  ('Kalau salahku berat gimana?', 'Ngomong langsung dulu kalau bisa, chat atau suratnya menyusul.'),
  ('Perlu bilang kalau dirapiin AI?', 'Buat chat biasa nggak ada aturannya. Kalau ditanya, jawab jujur.'),
  ('Sumber cerita mahasiswanya?', 'New York Times, Oktober 2025, kejadian di Universitas Illinois. Dosennya menduga pakai AI, dan ada mahasiswa yang membantah.'),
 ],
 caption='''Cara minta maaf ke atasan pakai AI, tanpa kedengaran kayak AI.

Tulis sendiri dulu, jelek nggak apa-apa. Isinya tiga:
1. Salahku apa
2. Siapa yang kena
3. Kapan aku beresin

Baru kirim ke Gemini AI, terus ketik:
"Rapikan tulisanku ini, maksimal 4 kalimat. Jangan tambah alasan, dan tetap pakai gaya bicaraku."

Sebelum dikirim, baca ulang dari baris pertama. Kalimat kayak "Tentu, ini versi yang lebih sopan" gampang banget ikut kesalin. Cek juga jam dan janjinya, jangan sampai AI menulis janji yang nggak kamu buat.

Gemini gratis bisa, ada batas pakainya. Nama klien dan data kantor jangan ikut diketik.

Kalimat minta maaf apa yang paling bikin kamu kesel?

Suara dan gambar di video ini dibuat dengan AI. Ceritanya ilustrasi.
Sumber: Ohio State University (2016), The New York Times lewat The Star (30 Oktober 2025).

#aikepake #geminiai #suratpermintaanmaaf #tipskerja #duniakerja''',
 sematan='Bonus: kalau permintaan maafmu kepanjangan, yang boleh dibuang duluan itu "mohon dimaafkan". Di penelitian Ohio State (755 orang), itu bagian paling lemah dari enam. Yang paling kuat ngaku salah, sesudahnya tawaran buat beresin.',
 sematan_sumber=OSU + ', dibaca 1 Jan 2027.',
 cadangan='TENTU! INI VERSI YANG LEBIH MENYESAL',
)
E22 = dict(
 no='22', file='aikepake-22-foto-nikahan-sobek-disambung-ai',
 judul='Foto Nikahan Kok Disobek?! Siapa yang Nyobek, Bu?!',
 kelompok='Urusan harian (menyambung foto lama yang sobek)',
 jam='17.00–18.00', kenapa_jam='Sabtu sore, jam kumpul di rumah, habis beres-beres awal tahun.',
 masalah='Foto lama yang sobek disambung AI jadi mulus, tapi bagian yang hilang diisi muka karangan.',
 solusi='Solusinya **jejerkan potongannya di kain polos, foto dari atas, minta Gemini menyambung**, lalu tambahkan: bagian yang hilang biarkan kosong, jangan ditebak, dan jangan ubah wajah.',
 skor='9,5', skor_catatan='Perkiraan saya, bukan jaminan. Video foto sobek yang disatukan AI tembus 2,6 juta tayangan di minggu Natal (185 kali biasanya), dan video kita sendiri tentang nota sobek dapat 1,4 ribu, termasuk yang tertinggi di akun ini. Ceritanya juga punya kejutan yang bikin orang mau mengirimnya ke ibunya.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Foto nikahan sobek, muka pengantin perempuannya hilang'),
  ('Ada dua orang yang berselisih?', 'Ya, Rani menuntut jawaban, Bu Tini pura-pura lihat langit-langit'),
  ('Ada barang yang bikin ragu "ini bener nggak?"', 'Ya, dua kali. Siapa yang nyobek, lalu muka siapa yang muncul di hasil AI'),
  ('Cermin yang dialami penonton hari itu', 'Beres-beres awal tahun, nemu foto lama di kaleng biskuit'),
  ('Kenapa disimpan?', 'Satu perintah untuk foto lama di rumah orang tua'),
  ('Segar?', 'Video rujukannya 23 Desember 2026'),
  ('Sudah dibahas kreator Indonesia?', 'Sudah, untuk lucu-lucuan. Yang belum saya temukan: bahaya muka karangan dan cara mencegahnya'),
 ],
 perlu_tahu='ada tokoh baru, **Bapak**, suami Bu Tini. Wajahnya buatan AI dan belum pernah muncul. Dia perlu lembar tokoh sendiri, jadi persetujuanmu untuk naskah ini termasuk menyetujui tokohnya.',
 rujukan=[
  (IG('arieladhidevara', 'DhRUaUav7NG', '23 Des'), '**2,6 juta tayangan**, 185,3 kali biasanya', 'Foto sobek yang harusnya jadi rahasia malah bisa disatukan AI'),
  ('@aikepake, video 06 (nota utang sobek)', '**1,4 ribu tayangan**, 37 suka', 'Kertas sobek di tangan, lalu disambung di depan mata penonton'),
  ('@aikepake, video 13 (muka palsu Rani)', '**1,1 ribu tayangan**', 'Ragu melihat muka keluarga sendiri'),
 ],
 bedah=[
  ('Emosi', 'kaget, geli, merinding sedikit, lalu hangat.'),
  ('Rasa penasaran', 'siapa yang nyobek, lalu potongan yang hilang ada di mana?'),
  ('Tiga kejutan', 'yang nyobek ibunya sendiri, muka di hasil AI bukan muka Ibu, lalu potongannya ada di dompet Bapak.'),
  ('Alasan disimpan', 'perintahnya kepakai untuk foto lama di rumah orang tua.'),
  ('Celah yang kita isi', 'video lain memamerkan hasil mulus. Kita menunjukkan bahwa mulus belum tentu benar.'),
 ],
 komentar=[KOSONG],
 fakta=[
  ('Bagian foto yang hilang ditebak AI, bukan ditemukan', '[KIRO 7, 8 Jun 2026](https://www.kiro7.com/contributor/ai-photo-restoration/7LAFYI4WXM6CPM5PN3CABJUWWY/): kalau detailnya tidak ada, AI berhenti memperbaiki dan mulai menebak, dan muka yang paling berisiko. Artikelnya kiriman kontributor, jadi saya cocokkan dengan sumber berikutnya'),
  ('AI bisa mengubah muka', '[Kartu model Nano Banana 3, Google DeepMind](https://deepmind.google/models/model-cards/nano-banana-3/): "Character consistency is not always perfect between input images and generated output image"'),
  ('Gemini bisa mengedit foto yang diunggah, gratis ada batasnya, 18 tahun ke atas', GIMG + ': pengguna tanpa paket tetap bisa, hasilnya 1K, mengedit foto khusus 18 tahun ke atas'),
  ('Jangan menyelotip foto sobek (komentar sematan)', '[Arsip Nasional Inggris](https://blog.nationalarchives.gov.uk/top-tips-for-caring-for-photographs/) dan [Arsip Nebraska](https://history.nebraska.gov/10-tips-to-take-care-of-your-family-photographs/): lemnya menodai foto, sobekan sebaiknya dibiarkan dan disimpan di plastik bening'),
  ('Dua perintahnya jalan di aplikasi Gemini', '**Diuji di HP 1 Jan 2027, 10.57 WIB.** Perintah pendek: Gemini mengarang muka perempuan yang tidak ada di foto. Perintah lengkap: sudut yang hilang dibiarkan kosong abu-abu, wajah yang lain tidak berubah'),
 ],
 buang=[
  ('"AI bisa mengembalikan foto seperti aslinya."', 'Bagian yang hilang tidak bisa dikembalikan, cuma ditebak.'),
  ('Klaim AI terbaru bisa menyusun dokumen yang sudah dihancurkan.', 'Belum terverifikasi dan terkait urusan politik.'),
  ('Foto orang yang sudah meninggal.', 'Sensitif. Di cerita ini Ibu dan Bapak sehat, dan akhirnya bahagia.'),
  ('"Siapa pun bisa menyatukan rahasiamu yang disobek."', 'Menakut-nakuti, dan bukan masalah di video ini.'),
 ],
 hook=[
  ('Foto nikahan kok disobek?! Siapa yang nyobek, Bu?!', '8 kata. Dua pertanyaan, dan tersangkanya kelihatan di belakang'),
  ('Cek kaleng biskuit di rumahmu sekarang.', 'Tentang penonton, hampir semua rumah punya'),
  ('Ini foto nikahan ibumu. Tapi mukanya bukan.', 'Tentang penonton, merinding'),
  ('Kalengnya biskuit, isinya rahasia Ibu.', 'Lucu, kurang konfliknya'),
  ('Mukanya mulus. Tapi itu bukan Ibu.', 'Membocorkan kejutan kedua'),
  ('Foto ini disobek Ibu, disambung AI.', 'Jelas, tapi tanpa pertanyaan'),
  ('Satu potong foto hilang tiga puluh dua tahun.', 'Kuat, tapi membocorkan akhir'),
  ('Jangan sambung foto lama sebelum tahu ini.', 'Kesannya menakut-nakuti'),
  ('Foto lama sobek? AI bisa nyambungin.', 'Kata kuncinya dapat, ceritanya hilang'),
  ('Bapak tahu siapa yang nyobek, Bu?', 'Bagus untuk video lanjutan'),
 ],
 alur=[
  ('Hook', '1', 'Rani menemukan foto nikahan yang sobek'),
  ('Latar belakang', '2–4', 'Ibu sendiri yang nyobek, dan satu potongnya hilang'),
  ('Permasalahan', '5–10', 'Disambung AI jadi mulus, tapi mukanya orang lain'),
  ('Solusi', '11–17', 'Bagian yang hilang dibiarkan kosong, lalu Bapak mengeluarkan potongannya'),
  ('CTA dan akhir', '18–19', 'Simpan perintahnya, cek kaleng biskuit, lalu menyambung ke teriakan Rani'),
 ],
 vo=[
  '[shocked] Foto nikahan kok disobek?! Siapa yang nyobek, Bu?!',
  '[dramatic] Ibu sendiri. [curious] Dulu, waktu lagi marahan sama Bapak.',
  '[curious] Rani nemunya di kaleng biskuit, yang isinya bukan biskuit. Sobek jadi enam, satu potongnya hilang. [dramatic] Persis di muka Ibu.',
  '[excited] Potongannya dijejerin di kain polos, difoto dari atas, terus dikirim ke Gemini. Ketik: sambungkan potongan foto ini jadi satu foto utuh.',
  '[excited] Jadi! Mulus banget, lho! [dramatic] Tapi Bu Tini malah bengong. Ini... siapa?',
  '[curious] Soalnya, bagian yang hilang itu nggak ditemuin AI. Cuma ditebak. [excited] Makanya tambahin: bagian yang hilang biarkan kosong, jangan ditebak, dan jangan ubah wajah.',
  '[curious] Sekarang fotonya nyambung, cuma muka Ibu yang bolong.',
  '[softly] Bapak lihat sebentar, terus buka dompetnya. Potongan itu... ada di situ. Tiga puluh dua tahun.',
  '[excited] Ditaruh, difoto ulang, lengkap deh.',
  '[curious] Menurutku, mending fotonya bolong daripada mukanya dikarang.',
  '[excited] Simpan perintahnya, terus cek kaleng biskuit di rumahmu. [dramatic] Siapa tahu kamu juga bakal teriak...',
 ],
 vo_catatan='Adegan Bapak dibaca pelan dan hangat, satu-satunya bagian lembut di video ini. Yang tidak boleh dibuang: "Cuma ditebak" dan "jangan ubah wajah". Kalau rekamannya lewat 85 detik, buang "Ditaruh, difoto ulang, lengkap deh".\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "dijejerin" dan "nyambungin" dicek khusus. Angka di layar: 6 potong, 1 hilang, 32 tahun.',
 shots=[
  ('Foto nikahan kok disobek?! Siapa yang nyobek, Bu?!', '**H1** memenuhi layar: dua potongan foto di tangan Rani, Bu Tini menatap langit-langit di belakang. Foto pengantinnya dicetak lewat kode', '**SIAPA YANG NYOBEK?!** · kecil "gambar AI, ilustrasi"', 'Kaget, menuntut jawaban'),
  ('Ibu sendiri. Dulu, waktu lagi marahan sama Bapak.', '**H2**: Bu Tini melipat tangan, masih gengsi', '**IBU SENDIRI.**', 'Jeda sesudah "sendiri", lalu gengsi'),
  ('Rani nemunya di kaleng biskuit, yang isinya bukan biskuit.', '**H3**: kaleng dibuka, isinya benang dan kancing', 'KALENG BISKUIT · **ISINYA BUKAN BISKUIT**', 'Geli, semua orang tahu'),
  ('Sobek jadi enam, satu potongnya hilang. Persis di muka Ibu.', 'Potongan **F1** jatuh satu per satu ke kain polos. Tempat yang kosong diberi garis putus-putus', '6 POTONG · **1 HILANG**', 'Menghitung, lalu pelan di "muka Ibu"'),
  ('Potongannya dijejerin di kain polos, difoto dari atas,', '**H4**: Rani memotret dari atas meja', '**1. JEJERIN · 2. FOTO DARI ATAS**', 'Praktis, semangat'),
  ('terus dikirim ke Gemini.', 'Layar Gemini digambar ulang, foto sobeknya jadi lampiran', '**3. KIRIM KE GEMINI** · kecil "gratis bisa, ada batas pakai, 18 tahun ke atas"', 'Semangat'),
  ('Ketik: sambungkan potongan foto ini jadi satu foto utuh.', 'Kalimat diketik mengikuti suara', '**KETIK INI:** Sambungkan potongan foto ini jadi satu foto utuh.', 'Pelan, supaya bisa disalin'),
  ('Jadi! Mulus banget, lho!', 'Hasil pertama (**R1**) memenuhi layar, garis sobekannya hilang', '**MULUS!** · "diedit pakai AI"', 'Senang, bangga'),
  ('Tapi Bu Tini malah bengong. Ini... siapa?', '**H5**: kacamata diangkat, muka didekatkan ke HP', '**INI... SIAPA?**', 'Semangatnya turun mendadak, jeda'),
  ('Soalnya, bagian yang hilang itu nggak ditemuin AI. Cuma ditebak.', 'R1 diperbesar ke muka pengantin perempuan, tanda tanya berkedip di atasnya', '**MUKA INI TEBAKAN AI**', 'Sedikit merinding, tetap ringan'),
  ('Makanya tambahin: bagian yang hilang biarkan kosong,', 'Ketikan berlanjut di kotak yang sama', '**+ Bagian yang hilang biarkan kosong,**', 'Pelan, tegas'),
  ('jangan ditebak, dan jangan ubah wajah.', 'Ketikan selesai, dua kata "jangan" distabilo', '**jangan ditebak, dan jangan ubah wajah.**', 'Pelan, tegas'),
  ('Sekarang fotonya nyambung, cuma muka Ibu yang bolong.', 'Hasil kedua (**R2**): foto menyatu, satu sudutnya kosong', '**NYAMBUNG** · 1 BAGIAN KOSONG', 'Jujur, sedikit sedih'),
  ('Bapak lihat sebentar, terus buka dompetnya.', '**H6**: Bapak menunduk ke dompet tuanya', 'Tanpa teks', 'Lembut, pelan'),
  ('Potongan itu... ada di situ. Tiga puluh dua tahun.', '**H7**: potongan kecil ditarik dari dompet, muka Ibu muda terlihat', '**32 TAHUN DI DOMPET BAPAK**', 'Lembut. Beri napas sebelum "ada di situ"'),
  ('Ditaruh, difoto ulang, lengkap deh.', 'Potongan terakhir jatuh ke tempatnya di kain, lalu berubah jadi F1 yang utuh', '**LENGKAP**', 'Lega, senyum'),
  ('Menurutku, mending fotonya bolong daripada mukanya dikarang.', '**H8**: Ibu menepuk lengan Bapak, fotonya sudah di bingkai', '**MENDING BOLONG DARIPADA DIKARANG**', 'Opini akun ini, hangat'),
  ('Simpan perintahnya, terus cek kaleng biskuit di rumahmu.', 'Kotak perintah utuh 2 detik dengan ikon simpan, lalu **H9**', '**SIMPAN PERINTAHNYA** · @aikepake', 'Mengajak, jahil'),
  ('Siapa tahu kamu juga bakal teriak...', '**H9**: dari dalam kaleng, Rani melongok ke bawah. Potong ke H1', '. . .', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 visual=[
  'Semua adegan diberi tulisan **"gambar AI, ilustrasi"**. R1 dan R2 juga diberi "diedit pakai AI".',
  'F1 dibuat utuh dulu dengan Muse, lalu disobek jadi enam lewat kode (gratis). Jadi potongan di kain, di tangan Rani, dan di dompet Bapak berasal dari foto yang sama.',
  'R1 dan R2 dibuat dengan **Nano Banana 3**, model gambar yang dipakai Gemini, memakai dua perintah yang persis sama dengan di layar. Muka karangan di R1 memang hasil tebakan, tidak kita rekayasa.',
  LABEL,
 ],
 lembar='2. **Buat lebih dulu dua gambar ini: CS-BAPAK** (tokoh baru) **lalu F1** (foto nikahan). CS-RANI 3 diambil dari video 20, Bu Tini dari `aikepake-tokoh-bu-tini-3.jpg`. Ruang tamu kosongnya sudah ada: `higgsfield/aikepake-13/LOC-ruang-tamu.jpg`.',
 penanda='**Rani** berikat kepala kuning, kaus koral, overall jin biru muda. **Bu Tini** berkacamata bulat toska, blus kuning, celemek biru dongker. **Bapak** beralis putih tebal, kaus kerah marun, jam perak di tangan kiri.',
 shopee_judul='ADA (paling cocok dari tiga video)',
 shopee=[
  ('**Bingkai foto kayu** (paling cocok)', 'Adegan 17', '`bingkai foto kayu`, `bingkai foto 5r`'),
  ('**Album foto**', 'Adegan 3 dan 17', '`album foto tempel`, `album foto keluarga`'),
  ('**Printer foto mini**', 'Adegan 16 (foto yang sudah lengkap dicetak lagi)', '`printer foto mini bluetooth`'),
  ('Plastik atau sleeve foto bening', 'Komentar sematan', '`sleeve foto 4r bening`'),
  ('Dompet kulit pria', 'Adegan 14 dan 15', '`dompet kulit pria lipat`'),
 ],
 shopee_catatan=['Bingkai masuk akal sebagai penutup cerita: fotonya akhirnya dipajang, bukan balik ke kaleng biskuit.', 'Semua barang di gambar polos tanpa merek, jadi bebas memilih produknya.'],
 seo=[
  ('gemini ai', '163.868 (29 Des)', 'VO, layar, caption, hashtag'),
  ('foto lama, foto sobek, perbaiki foto lama', SEOX, 'VO, layar, baris pertama caption, hashtag'),
  ('edit foto ai, restorasi foto', SEOX, 'caption, hashtag'),
 ],
 alt='Anak menemukan foto nikahan orang tuanya yang sobek di kaleng biskuit, lalu menyambungnya dengan Gemini AI, dan potongan yang hilang ternyata ada di dompet bapaknya',
 sampul='SIAPA YANG NYOBEK, BU?!', sampulA='Rani mengangkat potongan foto, Bu Tini menatap langit-langit (H1).', sampulB='foto nikahan sobek enam di atas kain, muka pengantin perempuan hilang dan diganti garis putus-putus dengan tanda tanya.',
 biaya=[
  ('Suara, 1 rekaman', '±560 kredit ElevenLabs'),
  ('11 prompt Muse (termasuk tokoh Bapak dan foto nikahan), 2 hasil per prompt', '5,5 kredit Higgsfield'),
  ('R1 dan R2 dengan Nano Banana 3, 2 hasil per perintah', '±3 kredit Higgsfield'),
  ('Sobekan foto, animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Hasil uji di HP (1 Jan 2027, 10.57 WIB): LOLOS
Foto uji: dua tokoh AI kita, disobek lewat kode, satu potong sengaja dihilangkan.

**Obrolan 1**, "Sambungkan potongan foto ini jadi satu foto utuh.": fotonya mulus, tapi muka yang hilang diisi perempuan lain, rambut diikat dan tanpa kacamata.

**Obrolan 2**, perintah lengkap: fotonya menyambung, sudut kiri atas dibiarkan kosong abu-abu, dan wajah yang lain tidak berubah.''',
 jawab=[
  ('Kalau nggak punya potongan yang hilang gimana?', 'Cari foto lain orang itu dari tahun yang sama, kirim bareng, dan bilang itu acuan wajahnya. Hasilnya tetap harus dicek sama yang kenal orangnya.'),
  ('Aman nggak ngunggah foto keluarga?', 'Obrolan bisa ditinjau orang untuk peningkatan layanan, tergantung setelan riwayatmu. Pilih foto yang nggak keberatan dilihat orang lain, dan minta izin dulu.'),
  ('Kok warnanya ikut berubah?', 'AI sering ikut memoles. Tambahkan "jangan ubah warna", dan simpan foto aslinya.'),
  ('Di HP-ku nggak bisa edit foto orang.', 'Fitur mengedit foto cuma untuk akun 18 tahun ke atas, dan ada batas harian. Coba lagi besok.'),
  ('Ini kisah nyata?', 'Bukan, ini cerita ilustrasi, dan semua orang di foto itu buatan AI.'),
 ],
 caption='''Foto lama sobek bisa disambung pakai AI, tapi hati-hati sama bagian yang hilang.

Caranya: jejerkan potongannya di kain polos, foto dari atas, kirim ke Gemini AI, terus ketik:
"Sambungkan potongan foto ini jadi satu foto utuh. Bagian yang hilang biarkan kosong, jangan ditebak, dan jangan ubah wajah."

Tanpa kalimat kedua, AI bisa mengisi bagian yang hilang dengan muka orang yang nggak pernah ada. Hasilnya mulus, jadi gampang ketipu. Tunjukkan dulu ke orang yang kenal wajahnya, dan simpan foto aslinya.

Gemini gratis bisa, ada batas pakainya, dan edit foto khusus 18 tahun ke atas. Minta izin dulu ke orang yang ada di foto.

Di rumahmu, foto lama disimpan di mana? Kaleng biskuit juga?

Suara dan gambar di video ini dibuat dengan AI. Ceritanya ilustrasi.
Sumber: Bantuan Google, Google DeepMind, KIRO 7.

#aikepake #geminiai #fotolama #editfotoai #fotokeluarga''',
 sematan='Bonus: foto sobek jangan diselotip, ya. Kata Arsip Nasional Inggris, lemnya bisa menodai gambar dan bikin kertasnya rapuh. Simpan potongannya di plastik bening yang bersih, foto dulu buat cadangan, baru disambung versi digitalnya.',
 sematan_sumber='[Arsip Nasional Inggris](https://blog.nationalarchives.gov.uk/top-tips-for-caring-for-photographs/) (bahaya selotip) dan [Arsip Nebraska](https://history.nebraska.gov/10-tips-to-take-care-of-your-family-photographs/) (simpan di plastik polietilena atau Mylar), dibaca 1 Jan 2027.',
 cadangan='MUKANYA MULUS. TAPI ITU BUKAN IBU.',
)
