# Isi naskah @aikepake 17, 18, 19 (31 Des 2026).
from isi1113 import IG, TT, SALAH, LABEL
GEM = '[Bantuan Google](https://support.google.com/gemini/answer/16275805): pengguna tanpa paket mendapat batas standar yang diisi ulang tiap 5 jam sampai batas mingguan. Dibaca 30 Des 2026'
GIMG = '[Bantuan Google](https://support.google.com/gemini/answer/14286560)'
YPP = '[Bantuan YouTube](https://support.google.com/youtube/answer/12843009?hl=en)'
SEOX = 'belum ada angkanya (kredit vidIQ habis untuk riset topik)'

E17 = dict(
 no='17', file='aikepake-17-ucapan-tahun-baru-file-apk-whatsapp-ai',
 judul='Jangan Dibuka, Bu! Itu Bukan Ucapan, Itu Aplikasi!',
 kelompok='Waspada AI dan orang tua (file .apk yang nyamar jadi ucapan tahun baru di WhatsApp)',
 jam='07.00–08.00', kenapa_jam='Jam orang membuka WhatsApp yang semalaman penuh ucapan tahun baru.',
 masalah='Pagi tahun baru, WhatsApp penuh kiriman ucapan. Di antaranya bisa ada file .apk, dan orang membukanya karena nggak enak sama pengirimnya.',
 solusi='Solusinya **tangkap layar chatnya tanpa menyentuh filenya, kirim ke Gemini, lalu tanya file apa itu**. Sesudah itu telepon biasa ke pengirimnya, karena akunnya bisa saja sudah dibajak.',
 skor='9,5', skor_catatan='Perkiraan saya, bukan jaminan. Topik "jangan buka file ini di WhatsApp" sedang meledak di Indonesia bulan ini (4,8 juta di Instagram, 3,2 juta di TikTok), dan video kita tayang tepat di jam orang menerima ucapannya. Pembukanya juga memakai pola pemenang kita: ada barang yang bikin ragu (foto kue AI, nota sobek, bukti transfer, muka di video call), dan penonton ingin tahu asli atau tidak.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Jari Bu Tini tinggal sedikit lagi dari tombol BUKA'),
  ('Ada dua orang yang berselisih?', 'Ya, Nadia menahan tangan Bu Tini'),
  ('Ada barang yang bikin ragu "ini bener nggak?"', 'Ya. Filenya bernama ucapan tahun baru, dikirim teman sendiri'),
  ('Cermin yang dialami penonton hari itu', 'Pagi 1 Januari, WhatsApp penuh ucapan'),
  ('Kenapa disimpan?', 'Buat ditunjukkan ke orang tua yang nggak bisa diajari lewat chat'),
  ('Segar?', 'BRI mengingatkan lagi soal file APK pada 30 Desember 2026, dua hari sebelum tayang'),
  ('Sudah dibahas kreator Indonesia?', 'Soal ZIP, IMG, dan ISO sudah ramai. Yang belum saya temukan: ucapan tahun baru, rasa nggak enak sama pengirim, dan cara mengeceknya dengan AI'),
 ],
 perlu_tahu='minggu ini jatah video waspada sebenarnya sudah terpakai (10, 13, dan 16), sedangkan aturan empat minggu pertama cuma satu per minggu. Saya tetap mengusulkan yang ini karena harinya cuma sekali setahun dan video 13 yang sejenis menembus 1,1 ribu tayangan. Minggu depan porsinya saya kembalikan ke kerja dan jualan.',
 rujukan=[
  (IG('realmrbert', 'Dg03CB_hxpX', '11 Des'), '**4,8 juta tayangan**, 17,2 kali biasanya (versi TikTok-nya 3,2 juta, 35,8 kali)', 'Satu file kecil di chat jadi pusat bahaya, akibatnya langsung diperagakan'),
  (TT('whyusatriaaa', '7719060682448145682', '14 Des'), '**1,2 juta tayangan**, 10,3 kali biasanya', 'Nama file diperbesar, penonton disuruh melihat ujungnya'),
  ('@ashliydienbakir, 16 Des (Instagram)', '**508,6 ribu tayangan**', 'Satu setelan HP yang bisa langsung dicek'),
  ('@serialpendek.id, 20 Des', '**295,5 ribu tayangan**', 'Cerita dulu, baru peringatannya'),
 ],
 bedah=[
  ('Emosi', 'kaget, geli waktu Bu Tini bilang saldonya cuma dua belas ribu, lalu merinding.'),
  ('Rasa penasaran', 'kalau yang mengirim teman sendiri, masa berbahaya?'),
  ('Tiga kejutan', 'yang diincar bukan saldonya aja, tapi namanya. Yang rugi kenalannya. Dan Bu Erna ternyata masih tidur.'),
  ('Alasan disimpan', 'gampang ditunjukkan ke ibu atau bapak di rumah, hari itu juga.'),
  ('Celah yang kita isi', 'komentar paling disukai di video rujukan bilang "mau ngambil apaan, nggak ada duit gua". Video lain tidak menjawabnya, kita jadikan titik balik cerita.'),
 ],
 komentar=[
  ('"mau ngambil apaan Ga ada duit gua😹" (jadi titik balik ceritanya)', '2,4 ribu'),
  ('"kalo berbentuk apk gmna bg, gua pernah ke download tulisannya \'UNDANGAN PERNIKAHAN\'…"', 'tidak dicatat'),
  ('"dulu ayah aku sama temennya di kirimin itu pas mau di buka aku liat terus aku larang" (persis adegan pembuka kita)', 'tidak dicatat'),
  ('"pas mau hapus, takut kepencet 😭"', 'tidak dicatat'),
  ('"Kalo iPhone bisa tetep kebuka ngga ya?" (dijawab di bagian 12)', 'tidak dicatat'),
 ],
 fakta=[
  ('Ada file APK yang ngaku kartu ucapan tahun baru', '[Uzone, 28 Des 2026](https://uzone.id/waspada-penipuan-jelang-nataru-ini-modus-modus-yang-perlu-diwaspadai): "file APK yang diklaim sebagai kartu ucapan Natal, Tahun Baru, atau dokumen lainnya". Kemkomdigi juga mengingatkan soal APK berbahaya pada 24 Des ([Medcom](https://www.medcom.id/teknologi/news-teknologi/MkM5eOOk-kemkomdigi-minta-operator-siaga-serangan-siber-nataru-2026-antisipasi-ddos-hingga-apk-palsu))'),
  ('Titik APK artinya aplikasi', '[Kaspersky](https://www.kaspersky.com/resource-center/definitions/what-is-apk): APK singkatan dari Android Package Kit, berkas untuk memasang aplikasi Android'),
  ('BRI baru saja mengingatkan lagi (tulisan kecil di layar)', '[RMOL, 30 Des 2026](https://rmol.id/read/2026/12/30/733571/waspada-file-apk-palsu-saat-liburan-ini-tips-aman-dari-bri) dan [Kaki News, 30 Des 2026](https://kakinews.id/bri-ingatkan-masyarakat-waspadai-penipuan-file-apk-jelang-libur-tahun-baru/). Penyamaran yang disebut BRI: dokumen resmi, tagihan pajak, undangan'),
  ('Di Sulawesi Selatan ada yang mengeklik undangan APK, WhatsApp-nya dibajak, kenalannya ditagih, Rp50 juta hilang', '[Media Indonesia, 12 Okt 2026](https://mediaindonesia.com/nusantara/943347/penipuan-apk-undangan-di-whatsapp-warga-sulsel-rugi-rp50-juta), keterangan Polda Sulsel: pelaku memakai akun itu untuk meminta pembayaran utang, korban mentransfer dua kali Rp25 juta. Pelakunya sudah ditangkap'),
  ('Akun yang dibajak dipakai minta uang ke kontaknya', '[Kaspersky, 3 Feb 2025](https://me-en.kaspersky.com/blog/tria-stealer-wedding-scam/23769): APK undangan nikah berbahasa Indonesia mencuri SMS, membajak WhatsApp, lalu mengirim pesan minta uang ke kontak korban'),
  ('Gemini bisa membaca tangkapan layar, gratis dengan batas', GEM + '. Membaca foto sudah lolos uji di video 06 dan 15'),
  ('AI bisa salah', SALAH),
  ('Gemini mengenali file ini sebagai aplikasi', '**Uji di HP 31 Des 2026: lolos.** "Bu, jangan dibuka ya, file itu tidak aman." Gemini juga menyebut akhiran .apk dan menyarankan menelepon Bu Erna lewat telepon biasa'),
 ],
 buang=[
  ('"Sekali klik, rekening langsung ludes."', 'Berlebihan. Yang berbahaya kalau filenya dipasang dan diberi izin, jadi VO bilang "minta dipasang".'),
  ('"HP baru sudah kebal, Android memblokir APK."', 'Belum. Sejak 30 September 2026 Google mulai mewajibkan verifikasi pembuat aplikasi di Indonesia, tapi tahap ini baru untuk aplikasi dari tujuh toko. File APK yang dipasang langsung belum tercakup ([Bitcritiq](https://bitcritiq.com/android-sideloading-developer-verification/), mengutip panduan Google).'),
  ('File ZIP, IMG, dan EXE.', 'Itu mengincar laptop Windows. Dipindah ke komentar sematan supaya videonya tetap satu masalah.'),
  ('Inisial korban dan nama desa pelaku.', 'Tidak menambah pelajaran.'),
  ('"BRI bilang ada ucapan tahun baru palsu."', 'BRI menyebut dokumen resmi, tagihan pajak, dan undangan. Yang menyebut kartu ucapan itu Uzone, jadi sumbernya ditulis terpisah.'),
  ('Mengirim filenya ke Gemini.', 'Bahaya kepencet. Yang dikirim cuma tangkapan layarnya.'),
 ],
 hook=[
  ('Jangan dibuka, Bu! Itu bukan ucapan, itu aplikasi!', '8 kata. Orangnya, barangnya, dan bahayanya langsung ada'),
  ('Ibumu pagi ini dapat ucapan. Yakin itu ucapan?', 'Tentang penonton, bikin langsung ingat rumah'),
  ('Ambil aja, saldo Ibu paling dua belas ribu.', 'Lucu dan diambil dari komentar penonton asli'),
  ('Yang dipakai bukan saldomu. Namamu.', 'Kuat, tapi kurang tepat (saldo juga bisa kena). Versi betulnya dipakai di tengah'),
  ('Kamu buka karena nggak enak sama yang ngirim, kan?', 'Tentang penonton, jujur, sedikit lambat'),
  ('Ucapan tahun baru ini minta dipasang.', 'Janggal, bagus untuk sampul'),
  ('Bu Erna masih tidur. Terus ini siapa yang ngirim?', 'Bagus, tapi membocorkan kejutan akhir'),
  ('Lihat tiga huruf di ujung file ini.', 'Sudah dipakai video lain yang ramai'),
  ('Jangan klik ini di WhatsApp.', 'Terlalu umum'),
  ('Ucapan tahun baru paling mahal: lima puluh juta.', 'Angkanya kuat, tapi kasusnya undangan, bukan ucapan'),
 ],
 alur=[
  ('Hook', '1', 'Nadia menahan tangan Bu Tini tepat sebelum filenya dibuka'),
  ('Latar belakang', '2–4', 'Kiriman ucapan dari Bu Erna. Nggak dibuka, nggak enak'),
  ('Permasalahan', '5–11', 'Ujungnya .apk. Bu Tini merasa aman karena saldonya kecil, padahal namanya juga dipakai. Kasus Rp50 juta'),
  ('Solusi', '12–17', 'Jangan disentuh, tangkap layar, tanya Gemini, telepon biasa. Bu Erna ternyata tidak mengirim apa-apa'),
  ('CTA dan akhir', '18–19', 'Simpan dan tunjukkan ke orang tua, lalu menyambung ke teriakan Nadia'),
 ],
 vo=[
  '[angry] Jangan dibuka, Bu! Itu bukan ucapan, itu aplikasi!',
  '[curious] Pagi ini Bu Tini dapat kiriman dari Bu Erna. Nama filenya, ucapan tahun baru dua ribu dua puluh tujuh. Nggak dibuka, nggak enak.',
  '[curious] Nadia lihat buntutnya: titik APK. [dramatic] Ucapan itu gambar, video, atau tulisan. Kalau minta dipasang, itu aplikasi.',
  '[curious] Kata Bu Tini, ambil aja, saldo Ibu paling dua belas ribu. [dramatic] Bu... yang diincar bukan saldo Ibu aja. Nama Ibu juga.',
  '[curious] Di Sulawesi Selatan, ada yang ngeklik undangan APK. WhatsApp-nya dibajak, terus kenalannya ditagih pakai namanya. [dramatic] Yang hilang, lima puluh juta.',
  '[excited] Jadi kalau ragu, jangan disentuh. Tangkap layar chatnya, kirim ke Gemini, terus tanya: ini file apa, aman dibuka nggak? Jelasin singkat, kayak ke ibu umur lima puluh tujuh.',
  '[curious] Jawabannya, jangan dibuka ya, Bu. Tapi AI bisa salah, jadi telepon biasa juga orangnya. [dramatic] Bu Erna ditelepon, jawabnya... ucapan apa? Aku aja baru bangun!',
  '[excited] Simpan ini, terus tunjukin ke orang tuamu hari ini juga. [dramatic] Sebelum kamu yang teriak...',
 ],
 vo_catatan='Kalau rekamannya lewat 85 detik, buang "Jelasin singkat, kayak ke ibu umur lima puluh tujuh" dari VO dan biarkan di layar. Yang tidak boleh dibuang: "jangan disentuh" dan "telepon biasa juga orangnya".\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "APK" ditulis **a pe ka** dan dicek khusus di dua tempat. "Gemini" dibaca biasa. Subtitle memakai angka dan singkatan: 2027, .APK, Rp12.000, Rp50 juta, umur 57.',
 shots=[
  ('Jangan dibuka, Bu! Itu bukan ucapan, itu aplikasi!', '**H1** memenuhi layar: Nadia menahan tangan Bu Tini. Kartu file melayang di atas, tombol BUKA berkedip', '**Ucapan_Tahun_Baru_2027.apk** · tombol **BUKA** · kecil "gambar AI, ilustrasi"', 'Teriak panik, cepat'),
  ('Pagi ini Bu Tini dapat kiriman dari Bu Erna.', '**H2**: Bu Tini tersenyum membaca HP', '1 JANUARI, PAGI', 'Hangat, mulai bercerita'),
  ('Nama filenya, ucapan tahun baru dua ribu dua puluh tujuh.', 'Chat digambar ulang: pesan "Selamat Tahun Baru, dibuka ya Bu" dan satu kartu file', 'Ucapan_Tahun_Baru_2027 · "contoh"', 'Manis, seperti membacakan'),
  ('Nggak dibuka, nggak enak.', 'H2 mendekat ke wajah Bu Tini', '**NGGAK DIBUKA, NGGAK ENAK**', 'Serba salah, geli'),
  ('Nadia lihat buntutnya: titik APK.', 'Kartu file diperbesar, ujung namanya dilingkari kuning', 'Ucapan_Tahun_Baru_2027**.apk**', 'Curiga, pelan di "a pe ka"'),
  ('Ucapan itu gambar, video, atau tulisan. Kalau minta dipasang, itu aplikasi.', 'Tiga kartu hijau (gambar, video, tulisan), lalu kartu keempat merah bertuliskan PASANG', '**UCAPAN NGGAK MINTA DIPASANG** · kecil "BRI ngingetin lagi soal file APK, 30 Des 2026"', 'Tegas, satu per satu'),
  ('Kata Bu Tini, ambil aja, saldo Ibu paling dua belas ribu.', '**H3**: Bu Tini tertawa sambil memamerkan toples berisi tiga koin', '**SALDO: Rp12.000** · "contoh"', 'Menirukan Bu Tini, santai'),
  ('Bu... yang diincar bukan saldo Ibu aja. Nama Ibu juga.', '**H4**: Nadia serius, tawa Bu Tini berhenti. Foto profil Bu Tini lalu berlipat ganda ke belasan chat', 'SALDO IBU + **NAMA IBU**', 'Jeda di titik-titik, lalu pelan. Ini titik baliknya'),
  ('Di Sulawesi Selatan, ada yang ngeklik undangan APK.', 'Garis peta Sulawesi digambar lewat kode, satu kartu undangan jatuh di atasnya', 'KASUS NYATA · kecil "Polda Sulsel, Media Indonesia, 12 Okt 2026"', 'Serius, bercerita'),
  ('WhatsApp-nya dibajak, terus kenalannya ditagih pakai namanya.', 'Chat digambar ulang: akun teman menagih utang. Tanpa nama, tanpa nomor', 'Akun teman: "Yang kemarin tolong ditransfer ya" · "ilustrasi"', 'Makin rendah'),
  ('Yang hilang, lima puluh juta.', 'Angka berputar lalu berhenti', '**Rp50.000.000**', 'Datar, berat'),
  ('Jadi kalau ragu, jangan disentuh.', '**H5**: Bu Tini mengangkat dua tangan menjauh dari HP', '**RAGU? JANGAN DISENTUH.**', 'Tegas, sedikit lucu'),
  ('Tangkap layar chatnya, kirim ke Gemini, terus tanya:', 'Bingkai kamera menutup di atas chat, lalu gambarnya pindah ke layar Gemini yang digambar ulang', '**1. TANGKAP LAYAR · 2. KIRIM KE GEMINI** · kecil "gratis bisa, ada batas pakai"', 'Semangat, membimbing'),
  ('ini file apa, aman dibuka nggak?', 'Kalimat diketik mengikuti suara', '**KETIK INI:** Ini file apa? Aman dibuka nggak?', 'Pelan, supaya bisa disalin'),
  ('Jelasin singkat, kayak ke ibu umur lima puluh tujuh.', 'Ketikan berlanjut, lalu tombol kirim ditekan', 'Jelasin singkat, kayak ke ibu umur 57.', 'Pelan, lalu lega'),
  ('Jawabannya, jangan dibuka ya, Bu.', 'Jawaban Gemini muncul di layar yang digambar ulang (hasil uji 31 Des 2026, dipendekkan)', '**"Bu, jangan dibuka ya, file itu tidak aman."**', 'Lega, menirukan'),
  ('Tapi AI bisa salah, jadi telepon biasa juga orangnya.', '**H6**: Bu Tini menelepon, Nadia ikut menguping', '**3. TELEPON BIASA, BUKAN CHAT**', 'Mengingatkan teman'),
  ('Bu Erna ditelepon, jawabnya... ucapan apa? Aku aja baru bangun!', '**H7**: Bu Erna di kasur, rambut berantakan, kacamata hitam masih di kepala', '**"UCAPAN APA?!"**', 'Jeda, lalu menirukan suara orang baru bangun'),
  ('Simpan ini, terus tunjukin ke orang tuamu hari ini juga.', '**H8**: Nadia menunjukkan HP ke Bu Tini. Tiga langkah tadi jadi satu kartu, ikon simpan jatuh', '**SIMPAN, TUNJUKIN KE ORANG TUAMU** · @aikepake', 'Hangat, mengajak'),
  ('Sebelum kamu yang teriak...', 'H1 mendekat pelan ke jari Bu Tini, lalu potong ke awal', '**SEBELUM KAMU YANG TERIAK...**', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 visual=[
  'Semua adegan bertokoh diberi tulisan **"gambar AI, ilustrasi"**. Chat dan layar Gemini digambar ulang tanpa logo, tanpa nomor, tanpa foto orang asli.',
  'Kasus Sulawesi Selatan nyata, tapi chatnya ilustrasi dan ditandai begitu. Cerita Bu Tini dan Bu Erna dibuat-buat.',
  'Bu Tini tidak dibuat bodoh. Alasannya masuk akal, dan dia yang menelepon.',
  'Tulisan di spanduk warung dicetak lewat kode, caranya sama dengan video 09.',
  LABEL,
 ],
 lembar='2. **Baju baru mulai di sini (set 3).** Bu Tini dan Nadia sudah memakai baju lama di 8 video (09 sampai 16). Buat **CS-BU TINI 3** dan **CS-NADIA 3** lebih dulu dari lembar lamanya di folder `tokoh/`. Warung kosongnya (LOC-WARUNG) sama dengan video 01, 06, dan 09, ambil dari riwayat Higgsfield-mu.',
 penanda='**Bu Tini** berkacamata bulat hijau toska dengan sendok kayu di celemek, sekarang blus kuning dan celemek biru dongker. **Nadia** beransel hijau toska dengan satu lencana kuning, sekarang kemeja merah muda. **Bu Erna** berkacamata hitam di atas kepala, khusus adegan ini berpiyama ungu.',
 shopee_judul='TIDAK ADA',
 shopee=[('Tidak ada yang cocok', 'Yang tampil cuma HP dan toples koin', 'tidak perlu dicari')],
 shopee_catatan=['Ini video peringatan soal file yang dikirim orang. Menempelkan tautan belanja di bawahnya malah bikin orang curiga. Tautan afiliasinya taruh di video 18.'],
 seo=[
  ('gemini ai', '163.868 (29 Des)', 'VO, layar, caption'),
  ('penipuan', '38.082 (29 Des)', 'caption, hashtag'),
  ('file apk, whatsapp, ucapan tahun baru', SEOX, 'VO, layar, baris pertama caption, nama file, hashtag'),
 ],
 alt='Perempuan muda menahan tangan ibu pemilik warung yang hampir membuka file APK berkedok ucapan tahun baru 2027 di WhatsApp',
 sampul='INI BUKAN UCAPAN, BU!', sampulA='Nadia menahan tangan Bu Tini, kartu file .apk di atasnya (H1).', sampulB='kartu ucapan tahun baru yang ujungnya robek, dari sobekannya kelihatan tulisan ".apk" dan tombol PASANG merah.',
 biaya=[
  ('Suara, 1 rekaman', '±620 kredit ElevenLabs'),
  ('2 lembar tokoh baru dan 8 adegan Muse, 2 hasil per prompt', '5 kredit Higgsfield (0,25 per gambar 2K)'),
  ('Animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Hasil uji di HP, 31 Desember 2026: LOLOS
Gemini menjawab: "Bu, jangan dibuka ya, file itu tidak aman." Ia menunjuk akhiran .apk, menyebutnya modus yang sering terjadi, menyuruh menghapus pesannya, dan menyarankan menelepon Bu Erna lewat telepon biasa. Kalimat pertamanya dipakai di adegan 16.

### Langkah yang diuji
1. Unggah `uji-hp/aikepake-17-contoh-chat-apk.jpg` ke Gemini. Itu gambar contoh buatan saya, bukan file APK, jadi aman.
2. Tempel perintah ini:
```
Ini file apa? Aman dibuka nggak? Jelasin singkat, kayak ke ibu umur 57.
```''',
 jawab=[
  ('Kalau iPhone gimana?', 'iPhone nggak bisa memasang file .apk langsung. Tapi tautan palsu dan orang yang minta kode OTP tetap bisa kena siapa saja.'),
  ('Bukannya Android sekarang sudah ngeblokir APK?', 'Baru sebagian. Sejak 30 September 2026 pengecekan pembuat aplikasi di Indonesia berlaku untuk aplikasi dari tujuh toko dulu. File .apk yang dipasang langsung belum tercakup.'),
  ('Aku udah telanjur download, belum dibuka.', 'Hapus filenya dari folder unduhan, jangan dipencet. Terus matikan izin memasang aplikasi dari WhatsApp di setelan HP.'),
  ('Udah telanjur kepasang!', 'Nyalakan mode pesawat, cabut izin SMS dan aksesibilitasnya, hapus aplikasinya. Lalu hubungi bankmu dari HP lain, ganti kata sandi, dan lapor di iasc.ojk.go.id.'),
  ('Semua APK berbahaya?', 'Nggak semua. Tapi ucapan, undangan, dan resi paket nggak pernah perlu dipasang.'),
 ],
 caption='''File APK yang ngaku ucapan tahun baru di WhatsApp itu bukan ucapan. Itu aplikasi.

Yang diincar juga bukan cuma saldo. Di Sulawesi Selatan ada yang ngeklik undangan APK, WhatsApp-nya dibajak, dan kenalannya yang transfer Rp50 juta.

Cara ngeceknya:
1. Lihat ujung nama filenya. Kalau .apk, jangan dibuka.
2. Ragu? Tangkap layar chatnya, kirim ke Gemini AI, tanya: "Ini file apa? Aman dibuka nggak? Jelasin singkat, kayak ke ibu umur 57."
3. Telepon biasa ke pengirimnya, bukan lewat chat. Akunnya bisa saja lagi dipakai orang lain.

AI bisa salah, jadi nomor 1 dan 3 jangan dilewat.

Telanjur kepasang? Mode pesawat, hapus aplikasinya, hubungi bankmu dari HP lain, lalu lapor di iasc.ojk.go.id.

Pagi ini siapa yang paling rajin ngirim ucapan di grup keluargamu?

Suara dan gambar di video ini dibuat dengan AI. Ceritanya ilustrasi, kasus Rp50 jutanya nyata.
Sumber: Uzone, BRI, Polda Sulsel lewat Media Indonesia, Kaspersky, Suara.com.

#aikepake #whatsapp #fileapk #penipuan #tahunbaru2027''',
 sematan='Bonus buat yang buka WhatsApp di laptop: hati-hati juga sama kiriman .zip, .img, atau .exe yang nggak kamu minta. Sasarannya laptop Windows, dan pengirimnya bisa saja temanmu sendiri yang akunnya sudah dibajak. Sama kayak .apk, tanya dulu orangnya lewat telepon.',
 sematan_sumber='[Owrite, 14 Des 2026](https://www.owrite.id/cari-tahu/2026/12/14/waspada-hacker-bisa-bajak-whatsapp-dan-kirim-file-berbahaya-ke-kontak-anda-begini-modusnya/) mengutip pakar keamanan siber Alfons Tanujaya (ZIP dan EXE), dan [bedah teknis tegal1337, 13 Des 2026](https://github.com/tegal1337/blog/blob/main/content/posts/file-img-zip-whatsapp-malware/index.md) (IMG dan ZIP).',
 cadangan='SALDONYA CUMA 12 RIBU, TETAP KENA',
)

E18 = dict(
 no='18', file='aikepake-18-tukang-foto-nggak-ada-di-foto-keluarga-ai',
 judul='Empat Puluh Foto, Aku Nggak Ada Satu Pun!',
 kelompok='Urusan harian (edit foto keluarga)',
 jam='11.00–12.00', kenapa_jam='Orang baru bangun, foto semalam mulai masuk ke grup, dan yang motoin baru sadar dia nggak ada.',
 masalah='Satu orang di tiap keluarga selalu kebagian motoin, dan dia nggak pernah ada di fotonya.',
 solusi='Solusinya **kirim dua foto ke Gemini**: satu foto rame-rame, satu foto kamu dari malam yang sama. Satu perintah untuk memasukkanmu, lalu cek jumlah orang, muka, dan jarinya sebelum dikirim.',
 skor='9', skor_catatan='Perkiraan saya, bukan jaminan. Keluhan "yang motoin dilupakan" baru saja meledak di akun berpengikut 3,3 ribu (331 ribu tayangan, 24 Desember), dan tayangnya pas foto semalam sedang dikirim-kirim. Saya tahan di 9 karena hasil editannya baru terbukti setelah kamu uji di HP.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Galeri penuh foto, dan di tiap foto ada garis putus-putus berbentuk Rani'),
  ('Ada dua orang yang berselisih?', 'Ya. Rani protes, Bu Erna mengangkat bahu'),
  ('Ada barang yang bikin ragu "ini bener nggak?"', 'Ya, di bagian hasil: Rani di foto itu asli atau tempelan?'),
  ('Cermin yang dialami penonton hari itu', 'Siang 1 Januari, foto semalam masuk grup'),
  ('Kenapa disimpan?', 'Satu perintah yang dipakai lagi di Lebaran, nikahan, dan arisan'),
  ('Segar?', 'Video rujukannya 24 Desember 2026, model gambar Gemini yang baru dirilis 8 Desember 2026'),
  ('Sudah dibahas kreator Indonesia?', 'Tren foto keluarga pakai AI sudah ramai. Yang belum saya temukan: khusus si tukang foto, dan batas jujurnya di mana'),
 ],
 perlu_tahu='ini lanjutan malam yang sama dengan video 15. Karena itu Rani, Bayu, Nadia, dan Bu Erna sengaja masih memakai baju yang sama. Untuk Rani dan Bayu, ini video ke-8 sejak baju set 2 dibuat, jadi sesudah ini mereka ganti baju.',
 rujukan=[
  (IG('babang_kassbon', 'DhVF5GMTxB1', '24 Des'), '**331,2 ribu tayangan**, 6,2 kali biasanya, pengikutnya cuma 3,3 ribu', 'Giliran foto keluarga, yang paling sibuk malah dilupakan. Sakitnya kecil tapi semua orang kenal'),
  ('@rei0oo (TikTok)', '**3 juta tayangan**, 9,9 kali biasanya', 'Orang yang selalu muncul di posisi yang sama di foto keluarga'),
  ('@hnfnswnqa3 (TikTok)', '**2,2 juta tayangan**', 'Foto keluarga dibuat dengan AI, hasilnya langsung ditunjukkan'),
  ('@yunisampurno01', '104,6 ribu tayangan, **38,6 kali** biasanya', 'Ajakan "ayo foto bareng, difotoin"'),
 ],
 bedah=[
  ('Emosi', 'kesal kecil, kasihan, lalu senang waktu Rani akhirnya masuk.'),
  ('Rasa penasaran', 'hasilnya bakal kelihatan asli nggak?'),
  ('Tiga kejutan', 'Bu Erna merasa tidak bersalah, Rani muncul di foto, lalu pertanyaan "bohong nggak, sih?"'),
  ('Alasan disimpan', 'perintahnya tinggal disalin di acara berikutnya.'),
  ('Celah yang kita isi', 'video lain cuma pamer hasil. Kita kasih tahu apa yang harus dicek dan apa yang jangan dilakukan.'),
 ],
 komentar=[
  ('"Ngerasain bnget kaya gini klo sodara hajatan..manusia segitu banyaknya kalo apa apa gw melulu yg pangil"', 'tidak dicatat'),
 ],
 fakta=[
  ('Gemini bisa membuat gambar baru dari beberapa foto yang diunggah', GIMG + ': "Upload multiple images and ask Gemini to create a new image based on your uploaded images"'),
  ('Bisa tanpa bayar, ada batasnya, dan harus 18 tahun ke atas', GIMG + ': pengguna tanpa paket tetap bisa, hasilnya 1K, dan mengedit foto khusus 18 tahun ke atas'),
  ('AI bisa mengubah muka orang', '[Kartu model Nano Banana 3, Google DeepMind](https://deepmind.google/models/model-cards/nano-banana-3/): "Character consistency is not always perfect between input images and generated output image"'),
  ('Hasilnya punya tanda tersembunyi bahwa itu buatan AI (caption)', '[Google, 8 Des 2026](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/): semua gambarnya membawa tanda SynthID yang tidak kelihatan mata'),
  ('Minta izin orang yang ada di foto (caption)', '[Pusat Privasi Gemini](https://support.google.com/gemini/answer/13594961): unggah dan edit hanya konten yang kamu punya hak dan izinnya'),
  ('Perintahnya benar-benar memasukkan Rani tanpa mengubah yang lain', '**Uji di HP 31 Des 2026: lolos.** Rani berdiri paling kanan, muka dan baju dua orang lainnya tetap sama'),
 ],
 buang=[
  ('"Hasilnya pasti nggak ketahuan."', 'Belum tentu, dan bukan itu tujuannya.'),
  ('Menambahkan orang yang sudah meninggal.', 'Banyak yang ramai begitu, tapi urusannya sensitif dan bukan masalah di video ini.'),
  ('Video promosi Google Photos (129,3 juta) dan sejenisnya.', 'Itu iklan berbayar, tidak bisa jadi bukti topiknya ramai.'),
  ('"Obrolan Sementara bikin fotomu aman."', 'Google tetap menyimpannya sekitar dua bulan, jadi kata "aman" terlalu jauh.'),
  ('Foto dengan anak kecil.', 'Contoh kita dewasa semua. Di caption diingatkan untuk tidak mengunggah foto anak orang.'),
 ],
 hook=[
  ('Empat puluh foto, aku nggak ada satu pun!', '8 kata. Angkanya jelas, sakitnya langsung kerasa'),
  ('Kamu yang motoin, kamu yang nggak ada di foto.', 'Tentang penonton, kena banget'),
  ('Cek galerimu. Ada kamunya nggak?', 'Tentang penonton, menyuruh orang membuka galeri'),
  ('Ya kan kamu yang megang HP-nya!', 'Jawaban Bu Erna, bagus sebagai pembuka kedua'),
  ('Tiap keluarga punya satu korban kayak gini.', 'Lucu, versi lembutnya dipakai di tengah'),
  ('Foto keluargamu kurang satu orang.', 'Pendek, cocok untuk sampul cadangan'),
  ('Yang paling rajin motoin, paling nggak ada.', 'Bagus, tapi tanpa orangnya'),
  ('Rani ada di foto ini. Padahal nggak.', 'Membocorkan hasil'),
  ('Edit foto keluarga pakai AI, gampang.', 'Kata kuncinya dapat, ceritanya hilang'),
  ('Tukang foto keluarga, ini buat kamu.', 'Hangat, kurang tajam'),
 ],
 alur=[
  ('Hook', '1', 'Rani mengangkat HP, Bu Erna cuma mengangkat bahu'),
  ('Latar belakang', '2–3', 'Semalam bakar-bakar, yang motoin Rani terus'),
  ('Permasalahan', '4–6', 'Tiap keluarga punya satu orang kayak gini, dan mengulang fotonya sudah terlambat'),
  ('Solusi', '7–17', 'Dua foto, satu perintah, Rani masuk. Lalu dicek, dan batas jujurnya disebut'),
  ('CTA dan akhir', '18–19', 'Simpan perintahnya, lalu menyambung ke omelan Rani'),
 ],
 vo=[
  '[angry] Empat puluh foto, aku nggak ada satu pun!',
  '[curious] Semalam bakar-bakar, yang motoin Rani terus. [dramatic] Kata Bu Erna, ya kan kamu yang megang HP-nya.',
  '[curious] Tiap keluarga punya satu orang kayak gini. Paling rajin motoin, paling nggak ada di foto.',
  '[curious] Mau foto ulang? Arangnya udah dingin, orangnya udah pulang.',
  '[excited] Nah, ini bisa ditolong AI. Pilih satu foto rame-rame, sama satu foto kamu dari malam itu. Kirim dua-duanya ke Gemini, terus ketik: masukkan orang di foto dua ke foto satu, berdiri paling kanan. Jangan ubah wajah, baju, dan posisi orang lain. Samakan cahayanya.',
  '[excited] Dan... Rani akhirnya ikut foto!',
  '[curious] Tapi jangan langsung dikirim ke grup. Hitung orangnya, cek mukanya, lihat jarinya. AI bisa ngubah muka orang tanpa bilang.',
  '[dramatic] Bohong nggak, sih? Menurutku nggak, soalnya kamu memang ada di sana. [curious] Yang bohong itu masukin orang yang nggak datang. Dan bilang aja kalau fotonya diedit.',
  '[excited] Simpan perintahnya, nanti pasti kepake lagi. [dramatic] Soalnya di grup keluargamu, pasti ada yang lagi ngomel...',
 ],
 vo_catatan='Kalau rekamannya lewat 85 detik, buang "Paling rajin motoin, paling nggak ada di foto". Yang tidak boleh dibuang: "cek mukanya" dan "bilang aja kalau fotonya diedit".\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "motoin" dan "kepake" dicek khusus. Subtitle memakai angka: 40 foto, foto 1, foto 2.',
 shots=[
  ('Empat puluh foto, aku nggak ada satu pun!', '**H1** memenuhi layar: Rani menunjuk dirinya, Bu Erna mengangkat bahu. Hitungan foto di sudut berjalan 1 sampai 40', '**40 FOTO. AKU: 0.** · kecil "gambar AI, ilustrasi"', 'Tidak terima, sedikit merajuk'),
  ('Semalam bakar-bakar, yang motoin Rani terus.', '**H2**: Rani dari belakang, tiga orang bergaya di depannya', 'YANG MOTOIN: **RANI**', 'Santai, bercerita'),
  ('Kata Bu Erna, ya kan kamu yang megang HP-nya.', 'H1 digeser ke Bu Erna yang mengangkat bahu', '**"YA KAN KAMU YANG MEGANG HP-NYA"**', 'Menirukan Bu Erna, polos'),
  ('Tiap keluarga punya satu orang kayak gini.', 'Galeri digambar ulang: sembilan potongan **F1**. Di tiap foto muncul garis putus-putus berbentuk orang', '**TIAP KELUARGA PUNYA SATU**', 'Mengajak penonton mengingat'),
  ('Paling rajin motoin, paling nggak ada di foto.', '**H3**: Rani berjinjit di bangku plastik demi satu foto', 'PALING RAJIN MOTOIN · **PALING NGGAK ADA**', 'Geli, sayang'),
  ('Mau foto ulang? Arangnya udah dingin, orangnya udah pulang.', '**H4**: Rani sendirian di sebelah panggangan dingin', '**UDAH TELAT**', 'Turun, agak sedih'),
  ('Nah, ini bisa ditolong AI.', '**F1** dan **F2** masuk dari kiri dan kanan', '**2 FOTO + 1 PERINTAH**', 'Naik lagi, cerah'),
  ('Pilih satu foto rame-rame, sama satu foto kamu dari malam itu.', 'F1 diberi label FOTO 1, F2 diberi label FOTO 2', '**FOTO 1** rame-rame · **FOTO 2** kamu sendiri · kecil "nggak punya? foto sekarang, pakai baju yang sama"', 'Pelan, menunjuk satu per satu'),
  ('Kirim dua-duanya ke Gemini, terus ketik:', 'Layar Gemini digambar ulang, dua foto jadi lampiran kecil', '**KIRIM KE GEMINI** · kecil "gratis bisa, ada batas pakai, 18 tahun ke atas"', 'Semangat'),
  ('masukkan orang di foto dua ke foto satu, berdiri paling kanan.', 'Kalimat diketik mengikuti suara', '**KETIK INI:** Masukkan orang di foto 2 ke foto 1, berdiri paling kanan.', 'Pelan, supaya bisa disalin'),
  ('Jangan ubah wajah, baju, dan posisi orang lain. Samakan cahayanya.', 'Ketikan berlanjut, kata "Jangan ubah" distabilo', '**Jangan ubah** wajah, baju, dan posisi orang lain. Samakan cahayanya.', 'Pelan, tegas di "jangan ubah"'),
  ('Dan... Rani akhirnya ikut foto!', 'F1 digeser seperti tirai menjadi **F3**, foto berempat dengan Rani di ujung kanan', '**SEBELUM · SESUDAH** · "diedit pakai AI"', 'Jeda, lalu lega dan senang'),
  ('Tapi jangan langsung dikirim ke grup. Hitung orangnya, cek mukanya, lihat jarinya.', 'Tiga lingkaran berurutan di F3: jumlah orang, muka, tangan', '**1. JUMLAH ORANG · 2. MUKA · 3. JARI**', 'Mengingatkan, satu per satu'),
  ('AI bisa ngubah muka orang tanpa bilang.', 'Muka Bu Erna di F1 dan F3 disandingkan, diperbesar', '**BANDINGIN MUKANYA**', 'Sedikit misterius'),
  ('Bohong nggak, sih? Menurutku nggak, soalnya kamu memang ada di sana.', '**H5**: Rani mengangkat tangan kanan seperti bersumpah', '**KAMU MEMANG ADA DI SANA**', 'Opini akun ini, jujur dan ringan'),
  ('Yang bohong itu masukin orang yang nggak datang.', 'F3 lagi. Potongan Pak Yudi (dari lembar tokoh lama) ditempel miring di belakang, lalu dicoret merah', '**YANG NGGAK DATANG, JANGAN DITEMPEL**', 'Geli, lalu tegas'),
  ('Dan bilang aja kalau fotonya diedit.', 'Chat grup digambar ulang: F3 terkirim dengan tulisan pengantarnya', '"Aku nyusul masuk foto ya, diedit pakai AI 😄" · "contoh"', 'Enteng'),
  ('Simpan perintahnya, nanti pasti kepake lagi.', '**H6**: HP di tripod, akhirnya berempat dan Rani memegang remote. Ikon simpan jatuh', '**SIMPAN PERINTAHNYA** · @aikepake', 'Hangat, mengajak'),
  ('Soalnya di grup keluargamu, pasti ada yang lagi ngomel...', 'Chat grup: foto-foto terus masuk, lalu tulisan "Rani sedang mengetik". Potong ke H1', '**Rani sedang mengetik...**', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 visual=[
  'Semua adegan diberi tulisan **"gambar AI, ilustrasi"**. F3 juga diberi "diedit pakai AI", karena itu memang pelajarannya.',
  'F3 bukan buatan Muse. Setelah F1 dan F2 jadi, F3 dibuat dengan **Nano Banana 3**, model yang sama dengan yang dipakai Gemini, memakai perintah yang persis sama dengan di layar. Jadi yang ditunjukkan memang hasil perintahnya.',
  'Kalau muka orang lain di F3 berubah, perubahannya ditunjukkan di adegan 14, tidak ditutupi.',
  'Chat grup dan galeri digambar ulang tanpa logo dan tanpa foto orang asli.',
  LABEL,
 ],
 lembar='2. **Tidak ada lembar tokoh baru.** Unggah `aikepake-tokoh-rani-2.jpg`, `aikepake-tokoh-bayu-2.jpg`, `aikepake-tokoh-nadia-2.jpg`, dan `aikepake-tokoh-bu-erna.jpg` dari folder `tokoh/`, ditambah `higgsfield/aikepake-15/LOC-halaman.jpg`. **Buat F1 lebih dulu**, karena F2 memakainya sebagai acuan cahaya.',
 penanda='**Rani** berikat kepala kuning dan bercelemek merah bata. **Bu Erna** berkacamata hitam di atas kepala, blus ungu, gelang emas di kanan. **Bayu** berkemeja biru dongker dengan satu pulpen oranye. **Nadia** berkardigan merah bata.',
 shopee_judul='ADA (paling cocok dari tiga video)',
 shopee=[
  ('**Tripod HP dengan remote Bluetooth** (paling cocok)', 'Adegan 18', '`tripod hp remote bluetooth`, `tongsis tripod 3 in 1`'),
  ('**Printer foto mini**', 'Adegan 12 dan 17 (fotonya layak dicetak)', '`printer foto mini bluetooth`'),
  ('Album atau bingkai foto keluarga', 'Adegan 12', '`bingkai foto keluarga`, `album foto tempel`'),
 ],
 shopee_catatan=['Tripod masuk akal di cerita ini: AI menolong foto yang sudah lewat, tripod menolong foto berikutnya.', 'Remote yang tampil di gambar polos tanpa merek, jadi bebas memilih produknya.'],
 seo=[
  ('gemini ai', '163.868 (29 Des)', 'VO, layar, caption, hashtag'),
  ('edit foto ai, foto keluarga', SEOX, 'layar, baris pertama caption, hashtag'),
  ('foto tahun baru', SEOX, 'caption'),
 ],
 alt='Perempuan yang memotret semua orang di acara bakar-bakar protes karena dirinya tidak ada di satu foto pun, lalu dimasukkan ke foto keluarga dengan Gemini AI',
 sampul='40 FOTO, AKU: 0', sampulA='Rani menunjuk dirinya, Bu Erna mengangkat bahu (H1).', sampulB='foto keluarga tercetak yang ditempel selotip, di ujung kanannya ada bentuk orang yang digunting bolong dengan tulisan "AKU?".',
 biaya=[
  ('Suara, 1 rekaman', '±640 kredit ElevenLabs'),
  ('8 prompt Muse, 2 hasil per prompt', '4 kredit Higgsfield (0,25 per gambar 2K)'),
  ('F3 dengan Nano Banana 3, 2 hasil', '±1,5 kredit Higgsfield'),
  ('Animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Hasil uji di HP, 31 Desember 2026: LOLOS
Rani muncul berdiri paling kanan. Muka, baju, dan posisi dua orang lainnya tetap sama. Gambar hasil di video dibuat ulang dengan perintah yang sama persis, memakai dua foto contoh dari cerita ini.

### Langkah yang diuji
1. Unggah dua gambar ke Gemini, urutannya jangan terbalik: `uji-hp/aikepake-18-foto-1-rame-rame.jpg`, lalu `uji-hp/aikepake-18-foto-2-sendiri.jpg`. Semua orang di situ tokoh buatan AI, bukan orang asli.
2. Tempel perintah ini:
```
Masukkan orang di foto 2 ke foto 1, berdiri paling kanan. Jangan ubah wajah, baju, dan posisi orang lain. Samakan cahayanya.
```''',
 jawab=[
  ('Bukannya itu manipulasi?', 'Iya, itu editan, makanya bilang. Kalau orangnya memang ada di sana, menurutku wajar. Buat bukti atau dokumen resmi, jangan.'),
  ('Mukaku jadi beda!', 'Pakai foto yang lebih terang dan menghadap depan, lalu tambahkan: "Samakan wajahnya persis dengan foto 2."'),
  ('Aman nggak ngunggah foto keluarga?', 'Obrolan bisa ditinjau orang untuk peningkatan layanan, tergantung setelan riwayatmu. Pilih foto yang nggak keberatan dilihat orang lain, dan minta izin dulu.'),
  ('Di HP-ku nggak bisa edit foto orang.', 'Fitur mengedit foto cuma untuk akun 18 tahun ke atas, dan ada batas harian. Coba lagi besok.'),
  ('Pakai ChatGPT bisa?', 'Yang aku coba di sini Gemini. Aplikasi lain mungkin bisa, tapi belum aku uji.'),
 ],
 caption='''Edit foto pakai AI buat si tukang foto keluarga, yang motoin semua orang tapi nggak pernah ada di fotonya.

Siapkan dua foto: satu yang rame-rame, satu fotomu sendiri dari malam yang sama. Kirim dua-duanya ke Gemini AI, terus ketik:
"Masukkan orang di foto 2 ke foto 1, berdiri paling kanan. Jangan ubah wajah, baju, dan posisi orang lain. Samakan cahayanya."

Sebelum dikirim ke grup, hitung orangnya, cek mukanya, lihat jarinya. AI bisa mengubah muka orang tanpa bilang.

Yang datang tapi megang HP, boleh masuk. Yang nggak datang, jangan ditempel. Minta izin dulu ke yang ada di foto, jangan unggah foto anak orang, dan bilang kalau itu hasil edit. Gambar buatan Gemini juga punya tanda tersembunyi bahwa itu buatan AI.

Gemini gratis bisa, ada batas pakainya, dan khusus 18 tahun ke atas.

Di keluargamu, siapa yang selalu kebagian motoin?

Suara dan gambar di video ini dibuat dengan AI. Ceritanya ilustrasi.
Sumber: Bantuan Google, Google DeepMind.

#aikepake #geminiai #editfotoai #fotokeluarga #tahunbaru2027''',
 sematan='Bonus biar lain kali kamu ikut foto dari awal: buka kamera, pencet ikon jam, pilih 10 detik, sandarkan HP-nya, lalu lari. Pakai Samsung? Nyalakan fitur telapak tangan di setelan kamera. Tinggal buka telapak ke kamera depan, hitung mundurnya jalan sendiri.',
 sematan_sumber='[Tom\'s Guide](https://www.tomsguide.com/how-to/how-to-use-the-iPhone-camera-self-timer) (timer iPhone) dan [Samsung Support](https://www.samsung.com/au/support/mobile-devices/palm-gesture-selfie) (Show Palm), dibaca 31 Des 2026.',
 cadangan='FOTO KELUARGAMU KURANG SATU ORANG',
)

E19 = dict(
 no='19', file='aikepake-19-cuan-kartun-anak-ai-syarat-youtube-2027',
 judul='Buruan, Bay! Videonya Hilang Tanggal Satu Januari!',
 kelompok='Kabar AI dan kerja sampingan (janji uang dari kartun AI, syarat baru YouTube)',
 jam='17.00–18.00', kenapa_jam='Sore hari libur, orang rebahan sambil scroll, dan niat cari tambahan uang tahun ini lagi tinggi-tingginya.',
 masalah='Video yang menjanjikan uang dari kartun anak buatan AI ditonton jutaan kali. Orang buru-buru ikut karena katanya videonya mau dihapus 1 Januari.',
 solusi='Solusinya **suruh AI membantah, bukan mengiyakan**. Satu perintah meminta Gemini mengecek syarat resminya, menyebut tanggal dan tautan, lalu menyebutkan apa yang tidak dikatakan videonya.',
 skor='9,5', skor_catatan='Perkiraan saya, bukan jaminan. Ini topik dengan bukti ramai paling kuat dari tiga video: satu video janji cuannya 4,2 juta tayangan (995 kali biasanya) dalam seminggu, tiga lainnya di atas sejuta. Leluconnya juga pas dengan tanggal tayangnya. Risikonya: setelah lewat beberapa hari, pembukanya jadi kurang lucu.',
 saringan=[
  ('Taruhannya kelihatan di detik 0?', 'Ya. Video "hilang 1 Januari" di HP Pak Yudi, kalender di meja'),
  ('Ada dua orang yang berselisih?', 'Ya. Pak Yudi menarik-narik, Bayu tidak percaya'),
  ('Ada barang yang bikin ragu "ini bener nggak?"', 'Ya, videonya sendiri'),
  ('Cermin yang dialami penonton hari itu', 'Tahun baru, pengin punya penghasilan tambahan, dan videonya lewat terus di beranda'),
  ('Kenapa disimpan?', 'Perintahnya bisa dipakai untuk semua janji cuan berikutnya'),
  ('Segar?', 'Video janjinya 23 Desember 2026, syarat baru YouTube berlaku 1 Februari 2027'),
  ('Sudah dibahas kreator Indonesia?', 'Janjinya ramai sekali. Bantahannya, apalagi yang memakai syarat baru YouTube, belum saya temukan di pencarian vidIQ 31 Desember'),
 ],
 perlu_tahu='di video rujukannya ada 53,3 ribu komentar, tapi yang saya baca isinya cuma satu kata kunci yang diminta pembuatnya, bukan obrolan sungguhan. Jadi angkanya membuktikan orang tergiur, bukan bukti orang berhasil. Nama akun dan mereknya tidak kita sebut di video atau caption.',
 rujukan=[
  (IG('digitalintan', 'DhSat6sRFCY', '23 Des'), '**4,2 juta tayangan**, 995 kali biasanya, 53,3 ribu komentar', 'Tenggat palsu di layar sejak detik 0. Kita pakai tenggatnya sebagai lelucon, bukan sebagai tekanan'),
  (IG('synzhustler', 'DhUok1HN5M_', 'Des'), '**1,3 juta tayangan**, 451 kali biasanya', 'Janji satu cara gampang untuk tahun 2027'),
  ('@fajarthehustler', '**1,4 juta tayangan**', 'Langkahnya dibuat terlihat tiga menit selesai'),
  ('@raegis.editor', '357 ribu tayangan, **154 kali** biasanya', 'Contoh kartunnya langsung diputar'),
 ],
 bedah=[
  ('Emosi', 'geli, tergiur sebentar, lalu merasa tidak gampang dibohongi.'),
  ('Rasa penasaran', 'jadi sebenarnya bisa dapat uang nggak?'),
  ('Tiga kejutan', 'sudah tanggal 1 dan videonya masih ada, syaratnya malah naik dua kali lipat, dan bikin kartun pakai AI ternyata boleh.'),
  ('Alasan disimpan', 'satu perintah untuk semua janji cuan.'),
  ('Celah yang kita isi', 'di dua video rujukan yang transkripnya saya baca, syarat resminya tidak disebut sama sekali. Kita yang menyebutkannya, lengkap dengan tanggal dan sumber.'),
 ],
 komentar=[
  ('Yang terbaca isinya cuma satu kata kunci pemancing (misalnya "mcp" atau "Earn"), jadi tidak ada kata-kata penonton yang bisa dipakai', '53,3 ribu komentar'),
 ],
 fakta=[
  ('Ada video janji cuan kartun AI yang ditonton 4 juta kali', IG('digitalintan', 'DhSat6sRFCY', '23 Des') + ', vidIQ 31 Des 2026: 4,2 juta. Di layar ditulis "satu video, 4,2 juta tayangan" tanpa nama akun'),
  ('Videonya tidak menyebut syarat itu', 'Transkrip dua video rujukan, dibaca 31 Des 2026: isinya langkah membuat dan mengunggah, tanpa syarat 1.000 subscriber atau jam tonton'),
  ('Mulai 1 Februari 2027 syarat untuk channel baru naik jadi 8.000 jam tonton setahun atau 20 juta tayangan Shorts dalam 90 hari, tetap plus 1.000 subscriber', YPP + ' dan [blog resmi YouTube, 10 Agu 2026](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/)'),
  ('Syarat yang sekarang 4.000 jam atau 10 juta tayangan Shorts', '[Bantuan YouTube](https://support.google.com/youtube/answer/72851?hl=en), dibaca 31 Des 2026. Jadi betul naik dua kali lipat'),
  ('Channel yang sudah masuk program tidak kena', YPP + ': "If you are already in YPP, your status is not impacted by this update"'),
  ('Kartun yang dicetak massal pakai templat bisa ditolak', '[Kebijakan YouTube](https://support.google.com/youtube/answer/1311392): "AI-generated content made with generic or unoriginal templates giving the impression of mass production" termasuk yang tidak bisa dibayar'),
  ('Bikin kartun pakai AI itu boleh', 'Halaman yang sama: seri dengan tokoh yang sama antar episode termasuk contoh yang boleh, dan AI boleh dipakai untuk tokoh serta cerita buatanmu sendiri'),
  ('Konten anak penghasilannya bisa lebih kecil (caption)', '[Bantuan YouTube](https://support.google.com/youtube/answer/9527654): tidak ada iklan yang dipersonalisasi, komentar dimatikan, dan "may result in a decrease in revenue for some creators"'),
  ('AI bisa ngarang', SALAH),
  ('Perintahnya membuat Gemini menemukan syarat baru itu', 'Uji 31 Des 2026, 10.52 WIB: jawabannya menyebut 1 Februari 2027, 1.000 subscriber, 8.000 jam tayang (sebelumnya 4.000), 20 juta tayangan Shorts, dan tautan Bantuan YouTube. **Cocok dengan sumber resminya.** Perintah versi pertama tidak lolos (bagian 12)'),
 ],
 buang=[
  ('"Penghasilannya setara 2 kali UMR Jakarta."', 'Itu janji di video rujukan, tidak ada buktinya. Mengulangnya pun kita hindari.'),
  ('Nama akun dan nama aplikasi yang dipromosikan.', 'Yang kita bahas janjinya, bukan orangnya.'),
  ('"Video AI nggak bisa dapat uang di YouTube."', 'Salah. Yang ditolak itu yang dicetak massal dan tidak orisinal.'),
  ('"Semua syarat YouTube naik."', 'Jalur 500 subscriber untuk dukungan penggemar tidak berubah, jadi VO menyebut "syarat uang iklan". Rinciannya di komentar sematan.'),
  ('Perkiraan penghasilan per seribu tayangan.', 'Beda-beda, dan bisa terdengar seperti janji baru.'),
 ],
 hook=[
  ('Buruan, Bay! Videonya hilang tanggal satu Januari!', '7 kata. Ditonton tanggal 1 Januari, jadi langsung lucu'),
  ('Kamu juga dapat video cuan yang mau dihapus?', 'Tentang penonton, bikin orang ingat berandanya'),
  ('Katanya tinggal nunggu uang. Kamu nunggu berapa lama?', 'Tentang penonton, agak menyindir'),
  ('Pak, ini udah tanggal satu.', 'Kering dan lucu, dipakai sebagai balasan'),
  ('Syarat YouTube naik dua kali lipat, mereka diam aja.', 'Beritanya kuat, orangnya tidak ada'),
  ('Kalau segampang itu, kenapa dikasih tahu ke kamu?', 'Tentang penonton, sudah sering dipakai'),
  ('Suruh AI ngebantah, jangan cuma ngiyain.', 'Langsung ke solusi'),
  ('Bikin kartun pakai AI boleh. Yang ini nggak.', 'Butuh penjelasan'),
  ('4,2 juta orang nonton janji ini.', 'Angkanya bagus untuk layar, bukan pembuka'),
  ('Jangan percaya video cuan AI.', 'Terdengar seperti spanduk'),
 ],
 alur=[
  ('Hook', '1', 'Pak Yudi menyodorkan video yang "hilang 1 Januari"'),
  ('Latar belakang', '2–5', 'Sudah tanggal 1 dan videonya masih ada. Isinya janji uang dari kartun AI, dan jutaan orang menontonnya'),
  ('Permasalahan', '6–9', 'Syarat uang iklan YouTube naik dua kali lipat mulai 1 Februari, dan kartun cetakan massal bisa ditolak'),
  ('Solusi', '10–16', 'Suruh Gemini membantah, buka tautannya, dan tetap adil: bikin kartun pakai AI itu boleh'),
  ('CTA dan akhir', '17–18', 'Simpan untuk janji berikutnya, lalu Pak Yudi datang lagi'),
 ],
 vo=[
  '[excited] Buruan, Bay! Videonya hilang tanggal satu Januari!',
  '[curious] Bayu nengok kalender. [dramatic] Pak... ini udah tanggal satu. Videonya masih ada.',
  '[curious] Isinya manis: bikin kartun anak pakai AI, unggah ke YouTube, tinggal nunggu uang. Satu video kayak gini aja ditonton empat juta kali.',
  '[dramatic] Yang nggak disebut: mulai Februari, syarat uang iklan YouTube naik dua kali lipat. [curious] Buat channel baru, dari empat ribu jadi delapan ribu jam tonton setahun, plus seribu subscriber.',
  '[curious] Kartun yang dicetak massal pakai templat juga bisa ditolak.',
  '[excited] Jadi sebelum ikut, suruh AI ngebantah dulu. Buka Gemini, ketik: ada video janjiin uang dari YouTube, modalnya kartun anak buatan AI. Jangan setuju dulu. Cek syarat uang iklan YouTube terbaru, sebut tanggal dan tautannya, terus kasih tahu apa yang nggak disebut.',
  '[curious] Nama aplikasinya wajib ditulis. Waktu dites tanpa itu, jawabannya nyasar. [dramatic] Tautannya juga dibuka ya, AI bisa ngarang.',
  '[dramatic] Bikin kartun pakai AI itu boleh. Yang ngawur, janji tinggal nunggu.',
  '[excited] Simpan perintahnya buat janji cuan berikutnya. [dramatic] Soalnya sebentar lagi pasti ada yang bilang...',
 ],
 vo_catatan='Kalau rekamannya lewat 85 detik, buang "Waktu dites tanpa itu, jawabannya nyasar". Yang tidak boleh dibuang: "Buat channel baru" dan "Tautannya juga dibuka ya".\n\nPerintah di layar sedikit lebih panjang daripada yang dibacakan ("termasuk yang berubah 2027"), karena versi di layar itulah yang lolos uji.\n\nEjaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "YouTube", "channel", "subscriber", dan "templat" dicek khusus. Subtitle memakai angka: 1 Januari, 4 juta, 1 Februari, 4.000, 8.000, 1.000.',
 shots=[
  ('Buruan, Bay! Videonya hilang tanggal satu Januari!', '**H1** memenuhi layar: Pak Yudi menyodorkan HP. Layarnya diisi lewat kode: video tegak dengan tulisan besar', '**"VIDEO INI HILANG 1 JANUARI 2027"** · "contoh" · kecil "gambar AI, ilustrasi"', 'Heboh, tergesa-gesa'),
  ('Bayu nengok kalender. Pak... ini udah tanggal satu. Videonya masih ada.', '**H2**: Bayu memegang kalender. Tanggalnya dicetak lewat kode, lalu potongan H1 dengan video yang masih berputar', '**JUMAT, 1 JANUARI 2027**', 'Datar sekali. Jeda di titik-titik'),
  ('Isinya manis: bikin kartun anak pakai AI,', 'Kartun bebek sederhana digambar lewat kode, melompat-lompat di layar HP', '1. BIKIN KARTUN ANAK PAKAI AI · "contoh"', 'Manis, seperti iklan'),
  ('unggah ke YouTube, tinggal nunggu uang.', '**H3**: Pak Yudi melamun dengan mata terpejam. Koin digambar lewat kode berjatuhan', '2. UNGGAH · 3. **TINGGAL NUNGGU UANG**', 'Makin manis, mulai menyindir'),
  ('Satu video kayak gini aja ditonton empat juta kali.', 'Penghitung tayangan berputar sampai 4,2 juta', '**4,2 JUTA TAYANGAN** · kecil "satu video, vidIQ, 31 Des 2026"', 'Heran'),
  ('Yang nggak disebut: mulai Februari, syarat uang iklan YouTube naik dua kali lipat.', 'Lembar kalender jatuh ke 1 Februari, lalu mistar pengukur melompat ke atas', '**MULAI 1 FEB 2027: SYARATNYA 2X LIPAT**', 'Rendah, seperti membuka rahasia'),
  ('Buat channel baru, dari empat ribu', 'Batang pertama tumbuh', '4.000 JAM · "sampai 31 Jan 2027"', 'Menerangkan'),
  ('jadi delapan ribu jam tonton setahun, plus seribu subscriber.', 'Batang kedua tumbuh dua kali lebih tinggi sampai lewat judul', '**8.000 JAM** + 1.000 SUBSCRIBER · kecil "atau 20 juta tayangan Shorts per 90 hari. Yang sudah gabung nggak kena. Sumber: YouTube"', 'Pelan di angkanya'),
  ('Kartun yang dicetak massal pakai templat juga bisa ditolak.', 'Kartun bebek tadi keluar berderet dari mesin, persis sama semua. Cap merah jatuh', '**BISA DITOLAK** · kecil "kebijakan konten tidak autentik YouTube"', 'Tegas'),
  ('Jadi sebelum ikut, suruh AI ngebantah dulu.', '**H4**: Bayu menahan HP Pak Yudi di meja', '**SURUH AI NGEBANTAH**', 'Naik, yakin'),
  ('Buka Gemini, ketik: ada video janjiin uang dari YouTube, modalnya kartun anak buatan AI.', 'Layar Gemini digambar ulang, kalimat diketik mengikuti suara', '**KETIK INI:** Ada video janjiin uang dari YouTube, modalnya kartun anak buatan AI. · kecil "Gemini gratis bisa, ada batas pakai"', 'Pelan, supaya bisa disalin'),
  ('Jangan setuju dulu. Cek syarat uang iklan YouTube terbaru,', 'Ketikan berlanjut, "Jangan setuju dulu" distabilo', '**Jangan setuju dulu.** Cek syarat uang iklan YouTube terbaru, termasuk yang berubah 2027.', 'Tegas di "jangan setuju dulu"'),
  ('sebut tanggal dan tautannya, terus kasih tahu apa yang nggak disebut.', 'Kalimat terakhir selesai diketik, tombol kirim ditekan', 'Sebut tanggal dan tautannya, terus kasih tahu apa yang biasanya nggak disebut di video kayak gitu.', 'Pelan, lalu penasaran'),
  ('Nama aplikasinya wajib ditulis. Waktu dites tanpa itu, jawabannya nyasar.', 'Dua jawaban Gemini digambar ulang dan dipendekkan: tanpa kata YouTube malah membahas hoaks bagi-bagi uang, dengan kata YouTube menemukan syarat barunya', 'TANPA "YOUTUBE": hoaks dan modus penipuan ✗ · PAKAI "YOUTUBE": **berlaku 1 Februari 2027, 8.000 jam tayang** ✓', 'Mengingatkan, sedikit geli'),
  ('Tautannya juga dibuka ya, AI bisa ngarang.', '**H5**: Bayu dan Pak Yudi membaca HP yang sama', '**BUKA TAUTANNYA** · support.google.com/youtube', 'Mengingatkan teman'),
  ('Bikin kartun pakai AI itu boleh. Yang ngawur, janji tinggal nunggu.', '**H6**: Pak Yudi menunggu di depan HP sampai ada sarang laba-laba', 'BIKIN KARTUN: BOLEH · ~~TINGGAL NUNGGU~~', 'Opini akun ini. Adil, lalu menyindir'),
  ('Simpan perintahnya buat janji cuan berikutnya.', '**H7**: Bayu menatap kamera. Perintahnya jadi satu kartu, ikon simpan jatuh', '**SIMPAN BUAT JANJI BERIKUTNYA** · @aikepake', 'Hangat, mengajak'),
  ('Soalnya sebentar lagi pasti ada yang bilang...', '**H8**: Pak Yudi berlari ke arah kamera sambil melambaikan HP, lalu potong ke H1', '**PASTI ADA YANG BILANG...**', 'Menggantung. Menyambung ke kalimat pertama'),
 ],
 visual=[
  'Semua adegan bertokoh diberi tulisan **"gambar AI, ilustrasi"**. Video janji cuan di layar HP digambar sendiri dan ditandai "contoh", bukan tangkapan layar video orang.',
  'Kartun bebeknya digambar lewat kode, tidak meniru tokoh kartun mana pun.',
  'Pak Yudi tetap disayang penonton: semangat, gampang tergiur, tapi mau diajak mengecek.',
  'Logo YouTube tidak dipasang. Namanya cukup ditulis.',
  LABEL,
 ],
 lembar='2. **Baju baru mulai di sini (set 3).** Bayu dan Pak Yudi memakai baju lama sejak video 11 sampai 18. Buat **CS-BAYU 3** dan **CS-PAK YUDI 3** lebih dulu dari lembar lamanya di folder `tokoh/`. Kafe kosongnya sudah jadi: `higgsfield/aikepake-10/LOC-kafe.jpg`.',
 penanda='**Bayu** punya satu pulpen oranye di saku, sekarang kemeja abu-abu tua dan celana jin. **Pak Yudi** berdasi kependekan, sekarang kemeja hijau mint dan dasi kuning.',
 shopee_judul='TIDAK ADA',
 shopee=[('Tidak ada yang cocok', 'Yang tampil cuma HP, kalender, dan cangkir kopi', 'tidak perlu dicari')],
 shopee_catatan=['Video ini membongkar janji uang gampang. Kalau di bawahnya ada tautan jualan, pesannya jadi berbalik. Kalender 2027 sudah dapat tempat di video 14.'],
 seo=[
  ('gemini ai', '163.868 (29 Des)', 'VO, layar, caption, hashtag'),
  ('syarat monetisasi youtube 2027', SEOX, 'baris pertama caption, layar, hashtag'),
  ('kartun ai, cuan dari ai', SEOX, 'VO, caption'),
 ],
 alt='Bos menyodorkan video janji uang dari kartun anak buatan AI yang katanya hilang tanggal 1 Januari, sementara karyawannya memegang kalender yang sudah menunjukkan 1 Januari 2027',
 sampul='HILANG 1 JANUARI? INI UDAH TANGGAL 1', sampulA='Pak Yudi menyodorkan HP, Bayu memegang kalender (H1 dan H2).', sampulB='lembar kalender sobek "1 JANUARI" yang menempel di layar HP, dengan cap merah "MASIH ADA".',
 biaya=[
  ('Suara, 1 rekaman', '±640 kredit ElevenLabs'),
  ('2 lembar tokoh baru dan 8 adegan Muse, 2 hasil per prompt', '5 kredit Higgsfield (0,25 per gambar 2K)'),
  ('Animasi, subtitle, sampul A dan B', 'Gratis'),
 ],
 uji='''### Hasil uji di HP, 31 Desember 2026: LOLOS di percobaan kedua
**Percobaan pertama tidak lolos.** Perintahnya belum menyebut YouTube, jadi Gemini menjawab "nama akun/platform yang menyebarkan video itu belum disebutkan" lalu membahas hoaks bagi-bagi uang.

**Percobaan kedua lolos.** Ini perintah yang dipakai di video:
```
Ada video janjiin uang dari YouTube, modalnya kartun anak buatan AI. Jangan setuju dulu. Cek syarat uang iklan YouTube terbaru, termasuk yang berubah 2027. Sebut tanggal dan tautannya, terus kasih tahu apa yang biasanya nggak disebut di video kayak gitu.
```
Jawabannya menyebut syarat baru yang berlaku 1 Februari 2027 (1.000 subscriber plus 8.000 jam tayang, sebelumnya 4.000, atau 20 juta tayangan Shorts), lengkap dengan tautan Bantuan YouTube dan blog resminya. Angkanya sama dengan halaman resmi yang saya baca.

Gemini juga menulis beberapa hal yang tidak saya pakai di video karena belum saya cek sendiri, misalnya syarat menjaga status aktif dan gelombang pencabutan monetisasi.''',
 jawab=[
  ('Berarti bikin kartun AI nggak bisa dapat uang?', 'Bisa, asal tokoh dan ceritanya buatanmu sendiri dan nggak dicetak massal. Yang nggak bener itu janji "tinggal nunggu".'),
  ('Aku udah masuk program YouTube, kena juga?', 'Nggak. Kata YouTube, yang sudah gabung statusnya nggak berubah. Tapi cek YouTube Studio, ada syarat baru yang harus disetujui sampai 31 Januari 2027.'),
  ('Kalau daftar sebelum 1 Februari?', 'Syarat sekarang masih 4.000 jam atau 10 juta tayangan Shorts. Soal pendaftaran yang masih diproses saat aturannya berganti, YouTube belum menjelaskan di halaman yang aku baca.'),
  ('Akun mana yang kamu maksud?', 'Nggak perlu disebut. Janjinya mirip-mirip, yang penting cara ngeceknya.'),
 ],
 caption='''Syarat monetisasi YouTube 2027 naik dua kali lipat, dan video "cuan dari kartun AI" jarang menyebutnya.

Mulai 1 Februari 2027, channel baru butuh 1.000 subscriber plus 8.000 jam tonton setahun, atau 20 juta tayangan Shorts dalam 90 hari, buat dapat uang iklan. Sekarang masih 4.000 jam atau 10 juta. Konten anak juga nggak dapat iklan yang dipersonalisasi, jadi pendapatannya bisa lebih kecil.

Bikin kartun pakai AI tetap boleh. Yang bisa ditolak itu yang dicetak massal pakai templat.

Sebelum ikut janji cuan apa pun, buka Gemini AI, ketik:
"Ada video janjiin uang dari YouTube, modalnya kartun anak buatan AI. Jangan setuju dulu. Cek syarat uang iklan YouTube terbaru, termasuk yang berubah 2027. Sebut tanggal dan tautannya, terus kasih tahu apa yang biasanya nggak disebut di video kayak gitu."

Nama aplikasinya jangan dihapus. Pas dites tanpa kata "YouTube", jawabannya malah soal hoaks bagi-bagi uang. Tautannya juga dibuka, karena AI bisa ngarang.

Janji cuan paling aneh yang lewat di berandamu apa?

Suara dan gambar di video ini dibuat dengan AI. Ceritanya ilustrasi.
Sumber: Bantuan YouTube, blog resmi YouTube 10 Agustus 2026.

#aikepake #geminiai #monetisasiyoutube #kartunai #penghasilantambahan''',
 sematan='Bonus: ada jalur yang nggak ikut naik. Dengan 500 subscriber plus 3.000 jam tonton setahun (atau 3 juta tayangan Shorts dalam 90 hari), channel kecil bisa pakai fitur dukungan penggemar. Itu bukan uang iklan, tapi lebih dekat buat pemula. Sudah gabung program YouTube? Setujui syarat barunya di YouTube Studio paling lambat 31 Januari 2027.',
 sematan_sumber=YPP + ' dan [syarat program](https://support.google.com/youtube/answer/72851?hl=en), dibaca 31 Des 2026.',
 cadangan='TINGGAL NUNGGU UANG? NUNGGU APA?',
)
