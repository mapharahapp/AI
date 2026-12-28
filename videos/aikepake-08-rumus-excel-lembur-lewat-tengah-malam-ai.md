# @aikepake 08: Lemburku Empat Jam, Kok Ditulis Minus Dua Puluh?!

Niche: **AI untuk masalah nyata**, kelompok **Kerja (rumus Excel, rekap lembur)**.
Tayang: **Selasa 29 Desember 2026, 07.00–08.00 WIB.** Orang kantor berangkat kerja di minggu rekap akhir bulan.
Durasi: **63,7 detik** (batas 90), vertikal 9:16. Suara kloning milikmu di ElevenLabs. Tanpa wajah asli, musik, atau efek suara. Subtitle per kata, tanda air tipis **@aikepake**, master -15 LUFS.
Status: **video dan subtitle selesai 28 Des 2026, sampul A kamu pilih, dan suaranya sudah kamu dengarkan (28 Des 14.02 WIB). Siap tayang.** Naskah dan biaya kamu setujui 28 Des 12.17 WIB. Belum ada yang diunggah atau dijadwalkan.

---

## 1. Masalah yang dipilih

**Yang lembur lewat tengah malam jamnya jadi minus di rekap. Yang ngerekap panik, lalu tergoda mengirim file berisi nama dan gaji satu kantor ke AI.**

Solusinya: **jangan kirim datanya, ceritakan kasusnya.** AI cukup diberi tahu letak kolom dan satu kejadian anehnya, "ada yang pulang lewat tengah malam". Rumusnya dites di satu baris yang jawabannya sudah kamu tahu.

**Skor: 8,5/10.** Perkiraan saya, bukan jaminan. Video 04 dulu saya beri 9 dan tayangannya cuma 200, tapi dikirim 6 kali. Topiknya dibutuhkan, pembukanya yang kalah. Sekarang pembukanya orang yang dirugikan, bukan tumpukan map.

| Saringan topik | Jawaban |
|---|---|
| Taruhannya kelihatan di detik 0? | Ya. Bayu memegang rekap bertuliskan −20 JAM dan protes |
| Cermin yang dialami penonton minggu ini | Rekap lembur Desember, stok opname, dan tutup buku |
| Kenapa disimpan? | Perintahnya tinggal disalin tiap akhir bulan |
| Segar? | Video rumus Excel karyawan masih ramai 21 sampai 25 Desember 2026 |
| Sudah dibahas kreator Indonesia? | Rumus jam kerja sering. Kasus "lewat tengah malam jadi minus" tidak saya temukan di pencarian vidIQ 28 Desember |
| Tanpa suara, gambarnya sudah janggal? | Ya. Lembur kok minus |

**Satu hal yang perlu kamu tahu:** ini lanjutan video 04, jenis yang menurut review Senin layak digandakan. Nadia dan kantornya sama, jadi penonton lama langsung kenal.

## 2. Bedah viral

| Rujukan | Angka (vidIQ, 28 Des 2026) | Yang ditiru, strukturnya saja |
|---|---|---|
| [@dewimalini_, 21 Des](https://www.instagram.com/reel/DhMKi9zIztT) | **5,1 juta tayangan** | Satu tugas kantor musiman, satu rumus, langsung kelihatan hasilnya |
| [@dewimalini_, 9 Des](https://www.instagram.com/reel/DguegOMKf4q) | **3 juta tayangan** | Jumlah orangnya disebut di awal supaya terasa beratnya |
| [@sarmani_sasmita, 15 Okt](https://www.instagram.com/reel/Dege3zQR2nK) | **1 juta tayangan** | Rumus rentang waktu, tiap langkah berhenti sebentar |
| [@fokus.excel, 29 Nov](https://www.instagram.com/reel/DgVvvfdBFr-) | **534 ribu tayangan**, 152 kali biasanya | Akun kecil bisa meledak dari satu lembar jadwal shift |
| [@pulangtepat.waktu, 25 Des](https://www.instagram.com/reel/DhUwZ1MS9Jp) | **112 ribu tayangan** dalam 3 hari | Jadwal shift, tiga hari sebelum riset ini |

- **Emosi:** tidak terima, bingung, lega.
- **Rasa penasaran:** kok bisa orang kerja empat jam ditulis minus?
- **Tiga kejutan:** angka −20 di detik 0, alasan Excel salah hitung, dan AI yang ternyata tidak butuh file-nya.
- **Alasan disimpan:** satu perintah yang dipakai tiap akhir bulan.
- **Celah yang kita isi:** video lain memberi rumus jadi. Kita mengajari cara menceritakan kasusnya, supaya kepakai juga di masalah Excel yang lain.

### Kata-kata penonton (nama disamarkan)
| Komentar | Suka |
|---|---|
| "tinggal di foto/kirim file, kirim ke ai suruh hitung ai + langsung jadiin file excel, and finish" (video THR, dipotong) | 211 |
| "PERUSAHAAN MANA ADA JOBDESK SEPELE GINI" (video umur 500 karyawan) | 709 |
| "ga berlaku di tempat kerja saya" (video kerja di tanggal merah) | 1,8 ribu |

## 3. Fakta yang sudah dicek

| Klaim di video | Sumber |
|---|---|
| Selesai pukul 01.00 dikurangi mulai pukul 21.00 jadi minus 20 | [Exceljet](https://exceljet.net/formulas/time-difference-in-hours-as-decimal-value): kalau jam selesai lebih kecil dari jam mulai, hasilnya negatif. Saya uji di LibreOffice: `=(C2-B2)*24` menghasilkan −20 |
| Rumus yang benar menghasilkan 4 | Exceljet: `=MOD(C2-B2,1)` atau bentuk IF, dikali 24 untuk jam desimal. Saya uji di 45 baris contoh dan acak, sebagian lewat tengah malam. Kedua rumus benar di semua baris, rumus biasa minus tiap kali lewat tengah malam |
| "Excel nggak tahu itu udah ganti hari" | Selnya cuma berisi jam tanpa tanggal, jadi 01.00 dibaca lebih awal dari 21.00. Exceljet menjelaskan hal yang sama |
| Kadang yang muncul malah ##### | Exceljet: Excel menampilkan # untuk waktu negatif kalau selnya berformat jam |
| Contoh lembur 4 jam masih wajar | [iNews, 10 Nov 2026](https://www.rctiplus.com/news/detail/inews/5513345/uu-pelindungan-ketenagakerjaan--waktu-kerja-40-jam--lembur-maksimal-4-jam-sehari): UU 27/2026 Pasal 116, lembur paling lama 4 jam sehari dan 18 jam seminggu. Tidak disebut di VO |
| Gemini bisa dipakai gratis, ada batas pakainya | [Bantuan Google](https://support.google.com/gemini/answer/16275805), dicek 27 Des 2026: pengguna tanpa paket mendapat batas standar |
| Jawaban Gemini untuk perintah di layar | Kamu uji di aplikasi Gemini, 28 Des 2026 pukul 12.17 WIB: `=MOD(C2-B2, 1)*24`. Benar di 45 dari 45 baris, lihat bagian 12 |

### Sengaja tidak dipakai
- **Tarif upah lembur.** Beda aturan hari kerja dan hari libur. Itu satu video sendiri.
- **Lembur di tanggal merah.** Sudah penuh: ada video 1,2 juta dan 1,1 juta tayangan dari akun Indonesia.
- **"AI pasti salah kalau tidak diberi tahu."** Belum tentu. Jadi VO cuma bilang kalimatnya jangan sampai ketinggalan.
- **Menyuruh kirim file ke AI.** Isinya data orang lain.
- **Istirahat dipotong otomatis.** Tiap kantor beda, jadi disebut sebagai batasan rumusnya.

## 4. Sepuluh hook, tiga dipilih

| # | Hook | Catatan |
|---|---|---|
| **1 (dipakai)** | **"Lemburku empat jam, kok ditulis minus dua puluh?!"** | 8 kata. Orang yang dirugikan bicara langsung, angkanya absurd, dan bendanya ada di tangannya |
| **2 (uji berikutnya)** | **"Pernah lembur, terus jamnya malah dipotong?"** | Tentang penonton. Semua yang pernah lembur langsung ingat slipnya sendiri |
| **3 (uji berikutnya)** | **"Jangan kirim data gaji sekantor ke AI."** | Tentang kebiasaan penonton, menahan orang di detik pertama |
| 4 | "Rekap lemburmu udah dicek belum bulan ini?" | Tentang penonton, tapi gambarnya kurang mengejutkan |
| 5 | "Pulang jam satu pagi, dibayar minus." | Lucu dan pedih, tapi "dibayar" tidak tepat karena baru rekapnya |
| 6 | "Excel ngira kamu pulang sebelum berangkat." | Lucu, cocok untuk judul sampul cadangan |
| 7 | "Empat puluh orang lembur, satu rumus salah." | Rapi, tapi belum ada orangnya |
| 8 | "Rumus Excel ini bikin orang lembur rugi." | Mirip video lain |
| 9 | "AI bisa bikin rumus lembur dalam semenit." | Terdengar seperti iklan, waktunya juga belum diuji |
| 10 | "Lewat tengah malam, Excel langsung bingung." | Benar, tapi baru terasa setelah dijelaskan |

## 5. Alur cerita

| Bagian | Adegan | Isi |
|---|---|---|
| **Hook** | 1 | Bayu protes sambil menunjukkan rekap bertuliskan −20 jam |
| **Latar belakang** | 2–4 | Hitung stok sampai pukul satu pagi, lalu Nadia merekap 40 orang |
| **Permasalahan** | 5–9 | Excel tidak tahu harinya berganti. Nadia hampir mengirim data satu kantor ke AI |
| **Solusi** | 10–17 | Ceritakan kasusnya, minta rumusnya, tes di baris Bayu, baru tarik |
| **CTA dan akhir** | 18–19 | Simpan untuk rekap bulan ini. Kalimat penutup kembali ke "minus dua puluh" |

## 6. Naskah VO (siap direkam di ElevenLabs)

```
[angry] Lemburku empat jam, kok ditulis minus dua puluh?!
[curious] Bayu ikut hitung stok akhir tahun. Mulai jam sembilan malam, pulang jam satu pagi.
[curious] Yang ngerekap Nadia. Empat puluh orang, harus beres sore ini. Di Excel, dia cuma ngurangin jam selesai sama jam mulai.
[dramatic] Masalahnya, Excel nggak tahu itu udah ganti hari. Satu dikurang dua puluh satu... ya minus dua puluh.
[excited] Nadia hampir ngirim file-nya ke AI. Eits! [dramatic] Isinya nama sama gaji orang sekantor.
[curious] Padahal AI nggak butuh datanya. Dia butuh ceritanya.
[curious] Ketik gini di Gemini: buatkan rumus Excel buat hitung lembur. Mulai di kolom B, selesai di kolom C. Ada yang pulang lewat tengah malam. Hasilnya angka jam.
[dramatic] Kalimat tengah malam itu jangan sampai ketinggalan. AI cuma sepintar cerita yang kamu kasih.
[excited] Rumusnya keluar? Coba dulu di baris Bayu. Harusnya empat. Pas? Baru tarik ke bawah. [curious] Istirahatnya kurangin sendiri, ya.
[excited] Simpan video ini buat rekap lembur bulan ini. [dramatic] Biar nggak ada lagi yang kerja empat jam... dihitung minus dua puluh.
```

**159 kata**, hasil rekamannya 63,7 detik.

Kalau hasil rekamannya lewat 80 detik, buang "Istirahatnya kurangin sendiri, ya" dan pindahkan ke teks layar. Yang tidak boleh dibuang: "Isinya nama sama gaji orang sekantor" dan "Coba dulu di baris Bayu".

Ejaan untuk mesin suara: "AI" ditulis **/ˌeɪˈaɪ/** supaya dibaca ei-ai. "file" ditulis **fail** kalau salah baca. Subtitle memakai angka: 4 jam, −20, 21.00, 01.00.

## 7. Storyboard

Ini storyboard yang kamu setujui, detiknya masih perkiraan. Versi yang sama persis dengan video ada di bagian **Shot list final** paling bawah.

| # | Detik | VO | Visual | Teks layar | Arahan suara |
|---|---|---|---|---|---|
| 1 | 0:00,0–0:03,6 | Lemburku empat jam, kok ditulis minus dua puluh?! | **H1** memenuhi layar: Bayu menyodorkan kertas rekap, Nadia di belakangnya memegang pipi. Isi kertas ditulis lewat kode | Di kertas: **LEMBUR BAYU: −20 JAM**, angkanya dilingkari merah · kecil "gambar AI, ilustrasi" | Tidak terima, setengah ketawa karena angkanya konyol |
| 2 | 0:03,6–0:06,4 | Bayu ikut hitung stok akhir tahun. | **H2**: Bayu menguap di antara rak gudang | **STOK OPNAME AKHIR TAHUN** | Santai, mulai bercerita |
| 3 | 0:06,4–0:10,0 | Mulai jam sembilan malam, pulang jam satu pagi. | H2 mendekat, jam digital di layar berputar dari 21.00 ke 01.00 | **21.00 → 01.00 = 4 JAM** | Capek, seperti ikut begadang |
| 4 | 0:10,0–0:14,5 | Yang ngerekap Nadia. Empat puluh orang, harus beres sore ini. | **H3**: Nadia menopang dagu di depan laptop, daftar 40 baris kosong turun di sampingnya | **40 ORANG · SORE INI** | Agak terburu-buru |
| 5 | 0:14,5–0:19,1 | Di Excel, dia cuma ngurangin jam selesai sama jam mulai. | Lembar Excel digambar ulang. Kolom A Nama, B Mulai, C Selesai, D Lembur. Rumusnya diketik di D2 | **=(C2-B2)*24** · "contoh data" | Biasa saja, seolah tidak ada yang salah |
| 6 | 0:19,1–0:22,7 | Masalahnya, Excel nggak tahu itu udah ganti hari. | Garis waktu: 21.00 di ujung kanan, 01.00 di ujung kiri, garis tengah malam menyala | **EXCEL CUMA LIHAT JAMNYA** | Seperti membuka rahasia |
| 7 | 0:22,7–0:27,0 | Satu dikurang dua puluh satu... ya minus dua puluh. | Hitungan muncul satu per satu, sel D2 berubah merah | 1 − 21 = **−20** | Jeda di titik-titik, lalu datar |
| 8 | 0:27,0–0:30,2 | Nadia hampir ngirim file-nya ke AI. Eits! | **H4**: Nadia menahan pergelangan tangannya sendiri | **EITS!** | Kaget di "eits" |
| 9 | 0:30,2–0:32,9 | Isinya nama sama gaji orang sekantor. | Lembar Excel dengan kolom nama dan gaji diburamkan, cap jatuh di atasnya | **JANGAN DIKIRIM** · nama dan gaji itu data orang | Turun, serius |
| 10 | 0:32,9–0:36,5 | Padahal AI nggak butuh datanya. Dia butuh ceritanya. | **H5**: Nadia bercerita ke laptop seperti ke teman dekat | ~~DATANYA~~ **CERITANYA** | Ringan, seperti baru sadar |
| 11 | 0:36,5–0:41,1 | Ketik gini di Gemini: buatkan rumus Excel buat hitung lembur. | Kolom chat digambar ulang, kalimat diketik mengikuti suara | **KETIK INI:** Buatkan rumus Excel buat hitung lembur. · kecil "Gemini gratis bisa, ada batas pakai" | Pelan, supaya bisa disalin |
| 12 | 0:41,1–0:44,7 | Mulai di kolom B, selesai di kolom C. | Chat di atas, lembar Excel kecil di bawah. Kepala kolom B dan C menyala bergantian | Mulai di kolom B, selesai di kolom C. | Pelan |
| 13 | 0:44,7–0:48,8 | Ada yang pulang lewat tengah malam. Hasilnya angka jam. | Kalimat "Ada yang pulang lewat tengah malam" distabilo kuning | Ada yang pulang lewat tengah malam. Hasilnya angka jam. | Tekan di "lewat tengah malam" |
| 14 | 0:48,8–0:52,0 | Kalimat tengah malam itu jangan sampai ketinggalan. | Kalimat stabilo membesar memenuhi layar | **INI KUNCINYA** | Tegas |
| 15 | 0:52,0–0:55,2 | AI cuma sepintar cerita yang kamu kasih. | H5 mendekat ke wajah Nadia | **AI CUMA SEPINTAR CERITA YANG KAMU KASIH** | Opini akun ini, yakin dan hangat |
| 16 | 0:55,2–0:59,3 | Rumusnya keluar? Coba dulu di baris Bayu. Harusnya empat. | Kartu jawaban Gemini digambar ulang, rumusnya masuk ke D2, hasilnya 4 | **=MOD(C2-B2,1)*24** · hasil **4** ✓ | Semangat, lalu menunggu hasilnya |
| 17 | 0:59,3–1:03,4 | Pas? Baru tarik ke bawah. Istirahatnya kurangin sendiri, ya. | Gagang sel ditarik turun, kolom D terisi. Catatan kecil muncul di samping | **BARU TARIK** · untuk lembur di bawah 24 jam · istirahat belum dipotong | Puas, lalu mengingatkan |
| 18 | 1:03,4–1:07,0 | Simpan video ini buat rekap lembur bulan ini. | **H6**: Bayu mengangkat empat jari, Nadia tertawa lega. Ikon simpan jatuh | **SIMPAN BUAT REKAP AKHIR BULAN** · @aikepake | Hangat, mengajak |
| 19 | 1:07,0–1:12,6 | Biar nggak ada lagi yang kerja empat jam... dihitung minus dua puluh. | H1 kembali dengan bingkai yang sama. Di kertas, 4 berubah lagi jadi −20 | **4 JAM ≠ −20 JAM** | Pelan. Menyambung ke kalimat pertama |

Catatan visual:
- Semua adegan bertokoh diberi tulisan **"gambar AI, ilustrasi"**, isi tabel diberi **"contoh data"**.
- Tulisan di kertas Bayu dibuat lewat kode. Model gambar tidak pernah diminta menulis angka.
- Huruf kolom A, B, C, D selalu kelihatan besar, karena "kolom B" gampang bikin bingung.
- Usulan review Senin yang belum kamu putuskan: label seri kecil **"AI YANG KEPAKE"** di pojok selama 3 detik pertama. Saya siapkan, tinggal bilang kalau tidak mau.

## 8. Prompt gambar Muse Image 2.0 (Higgsfield)

**Cara pakai supaya tokohnya tetap sama:**
1. Pilih model **Muse Image 2.0**, resolusi **2K**, rasio sesuai yang tertulis di tiap prompt.
2. Lembar tokohnya **tidak perlu dibuat lagi**. Unggah berkas yang sudah kamu setujui: `tokoh/aikepake-tokoh-bayu.jpg` (CS-BAYU) dan `tokoh/aikepake-tokoh-nadia.jpg` (CS-NADIA). Kantor kosongnya (LOC-KANTOR) juga sudah ada: `higgsfield/aikepake-04/LOC-kantor.jpg`. Yang baru cuma gudangnya.
3. Unggah acuan **sesuai urutan** yang tertulis. Gambar pertama jadi @Image1, kedua jadi @Image2, dan seterusnya.
4. Blok **KEEP IDENTICAL** jangan diubah satu kata pun. Blok itu yang menjaga wajah, baju, tempat, dan bendanya dari satu prompt ke prompt berikutnya.
5. Buat 2 hasil per prompt, pilih satu. Cek cepat penandanya: **Bayu** berkemeja hijau tua dengan satu pulpen oranye di saku. **Nadia** berjaket oranye, ransel hijau toska berpin kuning tergantung di kursi.
6. Cacat kecil tidak perlu diulang dari nol. Unggah hasil itu saja, lalu tulis: `Edit @Image1: [yang salah]. Keep everything else exactly the same.`


#### LOC-GUDANG · gudang kosong malam hari
- Rasio: **9:16** · Acuan: **tanpa acuan**

```
Empty place, vertical 9:16, nobody in the picture. Night, cold white light from the tube lamp, camera at chest height, 35 mm lens. The upper third of the frame is plain ceiling and wall.

STOCKROOM: a small Indonesian stockroom with plain grey metal shelves on both sides, about thirty plain brown cardboard boxes with no labels on the shelves, a bare concrete floor, one white tube lamp on the ceiling, one small dark window at the back.

Look: realistic documentary photograph of everyday life in Indonesia, real people with natural skin texture and ordinary proportions, real materials, natural light, true-to-life colours, slight background blur.
No people, no animals, no phone. No text, no letters, no logos, no watermark.
```

#### H1 · adegan 1 dan 19 (gambar pembuka)
- Rasio: **9:16** · Acuan: **1 = CS-BAYU, 2 = CS-NADIA, 3 = LOC-KANTOR**

```
BAYU from @Image1 stands in the centre of the office from @Image3, close to the camera, and holds one large empty white sheet of paper flat toward the camera with both hands at chest height, below his chin. His face is fully visible above the paper: mouth open in outrage, eyebrows raised, tired eyes with dark circles, looking into the camera. Behind him on the left NADIA from @Image2 sits at the white desk with both hands on her cheeks and a horrified face. Medium shot, camera at chest height, 35 mm lens, warm late-afternoon light from the window on the right. The upper third of the frame is plain light-grey wall.

KEEP IDENTICAL:
BAYU: an Indonesian man aged about 28, square friendly face, warm brown skin, short black hair with a side part, thin moustache, a forest-green short-sleeved work shirt with exactly one orange pen standing in the chest pocket, black trousers, black work shoes.
NADIA: an Indonesian woman aged about 24, slim oval face, light-brown skin, long black hair in one ponytail, an orange zip-up hoodie, grey ankle-length trousers, a teal backpack with exactly one round yellow badge, white sneakers.
OFFICE: a small Indonesian office with a light-grey wall, one white desk with a plain dark-green desk mat, one grey metal filing cabinet on the left, one small cactus in an orange pot on top of the cabinet, one large window on the right with late-afternoon light.
RECAP SHEET: one large white sheet of paper, completely empty on both sides.

Exactly two people. Exactly one sheet of paper, completely blank, not bent, all four corners visible. NADIA's teal backpack hangs on the back of her chair. No phone.
Look: realistic documentary photograph of everyday life in Indonesia, real people with natural skin texture and ordinary proportions, real materials, natural light, true-to-life colours, slight background blur.
No text, no letters, no numbers, no logos, no brand marks, no watermark, no extra people, no extra hands.
```

#### H2 · adegan 2 dan 3
- Rasio: **9:16** · Acuan: **1 = CS-BAYU, 2 = LOC-GUDANG**

```
BAYU from @Image1 stands between the shelves of the stockroom from @Image2 late at night and counts boxes: his right index finger points at a box on the shelf, his left arm holds one plain brown clipboard with blank paper against his body. He yawns with one eye closed, his shoulders hang. Medium-wide shot, camera at chest height, 35 mm lens, cold white light from the tube lamp. The upper third of the frame is plain ceiling and wall.

KEEP IDENTICAL:
BAYU: an Indonesian man aged about 28, square friendly face, warm brown skin, short black hair with a side part, thin moustache, a forest-green short-sleeved work shirt with exactly one orange pen standing in the chest pocket, black trousers, black work shoes.
STOCKROOM: a small Indonesian stockroom with plain grey metal shelves on both sides, about thirty plain brown cardboard boxes with no labels on the shelves, a bare concrete floor, one white tube lamp on the ceiling, one small dark window at the back.

Exactly one person. Exactly one clipboard, its paper completely blank. No phone, no clock.
Look: realistic documentary photograph of everyday life in Indonesia, real people with natural skin texture and ordinary proportions, real materials, natural light, true-to-life colours, slight background blur.
No text, no letters, no numbers, no logos, no brand marks, no watermark, no extra people, no extra hands.
```

#### H3 · adegan 4, tempat produk Shopee
- Rasio: **9:16** · Acuan: **1 = CS-NADIA, 2 = LOC-KANTOR**

```
NADIA from @Image1 sits at the white desk in the office from @Image2 behind one open laptop, seen from the front, so only the plain silver lid of the laptop faces the camera. Her chin rests on her left fist, her right hand types on the small black number pad, and she stares at the laptop with tired, overwhelmed eyes. Medium shot, camera at desk height, 50 mm lens, warm late-afternoon light from the window on the right. The upper third of the frame is plain light-grey wall.

KEEP IDENTICAL:
NADIA: an Indonesian woman aged about 24, slim oval face, light-brown skin, long black hair in one ponytail, an orange zip-up hoodie, grey ankle-length trousers, a teal backpack with exactly one round yellow badge, white sneakers.
OFFICE: a small Indonesian office with a light-grey wall, one white desk with a plain dark-green desk mat, one grey metal filing cabinet on the left, one small cactus in an orange pot on top of the cabinet, one large window on the right with late-afternoon light.
LAPTOP: one plain silver laptop with a smooth lid and no logo.
NUMBER PAD: one small plain black USB number pad with blank keys, next to the laptop.

Exactly one person. Exactly one laptop. NADIA's teal backpack hangs on the back of her chair. No phone, no paper.
Look: realistic documentary photograph of everyday life in Indonesia, real people with natural skin texture and ordinary proportions, real materials, natural light, true-to-life colours, slight background blur.
No text, no letters, no numbers, no logos, no brand marks, no watermark, no extra people, no extra hands.
```

#### H4 · adegan 8
- Rasio: **9:16** · Acuan: **1 = CS-NADIA, 2 = LOC-KANTOR, 3 = H3**

```
The same desk, laptop, light and framing as @Image3. NADIA from @Image1 stops herself at the last second in the office from @Image2: her right index finger hovers just above the laptop keyboard, and her own left hand grabs her right wrist and pulls it back. Wide alarmed eyes, lips pressed together, a comic face. Medium shot from the front, camera at desk height, 50 mm lens. The upper third of the frame is plain light-grey wall.

KEEP IDENTICAL:
NADIA: an Indonesian woman aged about 24, slim oval face, light-brown skin, long black hair in one ponytail, an orange zip-up hoodie, grey ankle-length trousers, a teal backpack with exactly one round yellow badge, white sneakers.
OFFICE: a small Indonesian office with a light-grey wall, one white desk with a plain dark-green desk mat, one grey metal filing cabinet on the left, one small cactus in an orange pot on top of the cabinet, one large window on the right with late-afternoon light.
LAPTOP: one plain silver laptop with a smooth lid and no logo.
NUMBER PAD: one small plain black USB number pad with blank keys, next to the laptop.

Exactly one person with exactly two hands. Exactly one laptop. NADIA's teal backpack hangs on the back of her chair. No phone.
Look: realistic documentary photograph of everyday life in Indonesia, real people with natural skin texture and ordinary proportions, real materials, natural light, true-to-life colours, slight background blur.
No text, no letters, no numbers, no logos, no brand marks, no watermark, no extra people, no extra hands.
```

#### H5 · adegan 10 dan 15
- Rasio: **9:16** · Acuan: **1 = CS-NADIA, 2 = LOC-KANTOR, 3 = H3**

```
The same desk, laptop and light as @Image3. NADIA from @Image1 leans toward the open laptop in the office from @Image2 as if she were telling a story to a close friend: both hands open in the air in a lively gesture, raised eyebrows, a warm half smile. Medium shot from the side in three-quarter view, camera at desk height, 50 mm lens. The upper third of the frame is plain light-grey wall.

KEEP IDENTICAL:
NADIA: an Indonesian woman aged about 24, slim oval face, light-brown skin, long black hair in one ponytail, an orange zip-up hoodie, grey ankle-length trousers, a teal backpack with exactly one round yellow badge, white sneakers.
OFFICE: a small Indonesian office with a light-grey wall, one white desk with a plain dark-green desk mat, one grey metal filing cabinet on the left, one small cactus in an orange pot on top of the cabinet, one large window on the right with late-afternoon light.
LAPTOP: one plain silver laptop with a smooth lid and no logo.
NUMBER PAD: one small plain black USB number pad with blank keys, next to the laptop.

Exactly one person with exactly two hands. Exactly one laptop, its screen turned away from the camera. NADIA's teal backpack hangs on the back of her chair. No phone.
Look: realistic documentary photograph of everyday life in Indonesia, real people with natural skin texture and ordinary proportions, real materials, natural light, true-to-life colours, slight background blur.
No text, no letters, no numbers, no logos, no brand marks, no watermark, no extra people, no extra hands.
```

#### H6 · adegan 18
- Rasio: **9:16** · Acuan: **1 = CS-BAYU, 2 = CS-NADIA, 3 = LOC-KANTOR**

```
BAYU from @Image1 stands next to the white desk in the office from @Image3 and proudly holds up his open right hand with exactly four fingers raised and the thumb folded in. NADIA from @Image2 sits at the desk behind the open laptop and points at his hand with a relieved laugh. Medium shot from the front, camera at desk height, 35 mm lens, warm late-afternoon light from the window on the right. The upper third of the frame is plain light-grey wall.

KEEP IDENTICAL:
BAYU: an Indonesian man aged about 28, square friendly face, warm brown skin, short black hair with a side part, thin moustache, a forest-green short-sleeved work shirt with exactly one orange pen standing in the chest pocket, black trousers, black work shoes.
NADIA: an Indonesian woman aged about 24, slim oval face, light-brown skin, long black hair in one ponytail, an orange zip-up hoodie, grey ankle-length trousers, a teal backpack with exactly one round yellow badge, white sneakers.
OFFICE: a small Indonesian office with a light-grey wall, one white desk with a plain dark-green desk mat, one grey metal filing cabinet on the left, one small cactus in an orange pot on top of the cabinet, one large window on the right with late-afternoon light.
LAPTOP: one plain silver laptop with a smooth lid and no logo.
NUMBER PAD: one small plain black USB number pad with blank keys, next to the laptop.

Exactly two people. Exactly four raised fingers. Exactly one laptop, only its plain lid faces the camera. NADIA's teal backpack hangs on the back of her chair. No phone, no paper.
Look: realistic documentary photograph of everyday life in Indonesia, real people with natural skin texture and ordinary proportions, real materials, natural light, true-to-life colours, slight background blur.
No text, no letters, no numbers, no logos, no brand marks, no watermark, no extra people, no extra hands.
```

## 9. Produk Shopee: ADA (cocok, tapi paling lemah dari tiga video)

| Produk | Muncul di | Kata kunci pencarian di Shopee |
|---|---|---|
| **Numpad USB** (paling cocok, buat input angka di laptop) | Adegan 4 dan 18, tergeletak di samping laptop | `numpad usb`, `keyboard numerik laptop` |
| Papan jalan | Adegan 2 dan 3, dipegang Bayu di gudang | `papan jalan a4`, `clipboard kayu a4` |
| Penyangga laptop | Tidak tampil, cocok untuk Story | `stand laptop aluminium` |

- Penontonnya datang untuk rumus, jadi jangan berharap banyak klik dari video ini.
- Produk tidak diberi ajakan beli di VO, supaya ajakan penutupnya tetap satu.
- Beri tulisan **"tautan afiliasi"** di mana pun tautannya ditaruh. Harga, stok, dan mutunya belum saya cek.

## 10. SEO

| Kata kunci | Pencarian per bulan di YouTube Indonesia (vidIQ) | Dipakai di |
|---|---|---|
| gemini ai | 154.921 (27 Des) | VO, layar, caption, hashtag |
| belajar excel | 23.748, naik 104,7% (28 Des) | caption, hashtag |
| rumus excel lembur | di bawah 750 (28 Des) | VO, layar, baris pertama caption, hashtag |
| rekap lembur, jam lembur lewat tengah malam | belum ada angkanya, dipakai karena persis masalahnya | VO, caption |

Teks alternatif: "Karyawan protes karena lembur empat jam tertulis minus dua puluh jam di rekap Excel, lalu diperbaiki dengan rumus dari Gemini".

## 11. Judul sampul, caption, komentar sematan

- Judul sampul: **"LEMBUR 4 JAM, DIHITUNG −20?"** di gaya A dan B.
- Sampul gaya A: Bayu menyodorkan rekap −20 JAM, Nadia panik di belakangnya (H1). Sampul gaya B: rekap lembur contoh ditempel lakban di kardus gudang, −20 dilingkari, tulisan tangan "kok minus?!".
- Caption lengkap: `/mnt/project-files/caption/aikepake-08-rumus-excel-lembur-lewat-tengah-malam-ai.md`

## 12. Biaya dan catatan produksi

| Yang dibayar | Perkiraan awal (angka nyatanya di Shot list final) |
|---|---|
| Suara, 1 rekaman | ±600 kredit ElevenLabs |
| 7 prompt Muse, 2 hasil per prompt | 3,5 kredit Higgsfield (0,25 per gambar 2K) |
| Animasi, subtitle, sampul A dan B | Gratis |

### Hasil uji di HP-mu (28 Des 2026, 12.17 WIB, aplikasi Gemini)
Perintahnya sama persis dengan yang tampil di layar. Gemini menjawab `=MOD(C2-B2, 1)*24`, menyuruh mengganti koma jadi titik koma kalau perlu, dan memberi cara lain dengan IF. Kedua rumusnya saya coba di 45 baris contoh, termasuk lembur 21.00 sampai 01.00, dan semuanya benar. Rumus itu yang dipakai di shot 16. Di tangkapan layarmu tertulis "Gemini Helium". Saya tidak tahu itu paket gratis atau berbayar, jadi di layar hanya ditulis tanggal ujinya.

Waktu mengunggah: pastikan **label AI Instagram menyala**.

### Jawaban siap pakai kalau ada yang bertanya
- **"Kok hasilnya error?"** Ganti koma di rumusnya jadi titik koma. Excel mengikuti pengaturan wilayah komputermu.
- **"Hasilnya malah 04:00 atau 0,17."** Ubah format selnya ke Angka, dan pastikan rumusnya dikali 24.
- **"Kenapa nggak kirim file-nya aja, kan cepat?"** Boleh kalau datanya punyamu sendiri. Kalau ada nama dan gaji orang lain, cukup kirim ceritanya.
- **"Tarif lemburnya gimana?"** Itu hitungan lain dan beda antara hari kerja dan hari libur. Rumus ini cuma menghitung jam.

## Shot list final

Sesuai video jadi (63,7 detik). Jumlah adegannya sama dengan storyboard yang kamu setujui. Bedanya dua: rumus di shot 16 disalin dari jawaban Gemini di HP-mu, dan shot 3 memakai gambar gudang versi lebar supaya tidak mengulang shot 2.

| # | Waktu | VO | Arahan suara | Visual | Sumber gambar | Teks layar |
|---|---|---|---|---|---|---|
| 1 | 0:00,0–0:03,2 | Lemburku empat jam, kok ditulis minus dua puluh?! | Tidak terima, setengah ketawa | Bayu menyodorkan kertas rekap ke kamera, Nadia di belakangnya memegang pipi. Tulisan di kertas ditempel lewat kode | H1, Muse Image 2.0 | LEMBUR BAYU: −20 JAM (dilingkari merah) · AI YANG KEPAKE, 3 detik pertama |
| 2 | 0:03,2–0:05,6 | Bayu ikut hitung stok akhir tahun. | Santai, mulai bercerita | Bayu menghitung kardus di gudang | H2, Muse Image 2.0 | STOK OPNAME AKHIR TAHUN |
| 3 | 0:05,6–0:08,6 | Mulai jam sembilan malam, pulang jam satu pagi. | Capek, seperti ikut begadang | Gudang dari jauh, jam digital berputar | H2 versi lebar, Muse Image 2.0 | 21.00 → 01.00 · = 4 JAM |
| 4 | 0:08,6–0:12,7 | Yang ngerekap Nadia. Empat puluh orang, harus beres sore ini. | Agak terburu-buru | Nadia menopang dagu di depan laptop, daftar 40 baris turun di sampingnya | H3, Muse Image 2.0 | 40 ORANG · SORE INI! |
| 5 | 0:12,7–0:16,3 | Di Excel, dia cuma ngurangin jam selesai sama jam mulai. | Biasa saja, seolah tidak ada yang salah | Lembar Excel digambar ulang, rumus biasa diketik di D2 | Animasi | =(C2-B2)*24 · contoh data |
| 6 | 0:16,3–0:19,9 | Masalahnya, Excel nggak tahu itu udah ganti hari. | Seperti membuka rahasia | Garis waktu satu hari: 01.00 di kiri, 21.00 di kanan. Lalu garis sebenarnya, dua hari yang bersambung | Animasi | EXCEL CUMA LIHAT JAMNYA · SEBENARNYA: hari kerja, besoknya, 4 jam |
| 7 | 0:19,9–0:23,8 | Satu dikurang dua puluh satu... ya minus dua puluh. | Jeda di titik-titik, lalu datar | Hitungan muncul satu per satu, sel lembur Bayu jadi merah | Animasi | 1 − 21 = −20 |
| 8 | 0:23,8–0:26,6 | Nadia hampir ngirim file-nya ke AI. Eits! | Kaget di "eits" | File rekap bergerak ke lingkaran AI, Nadia menahan pergelangan tangannya sendiri | H4, Muse Image 2.0 | EITS! |
| 9 | 0:26,6–0:29,7 | Isinya nama sama gaji orang sekantor. | Turun, serius | Lembar nama dan gaji diburamkan, cap merah jatuh | Animasi | INI DATA ORANG LAIN · JANGAN DIKIRIM |
| 10 | 0:29,7–0:33,6 | Padahal AI nggak butuh datanya. Dia butuh ceritanya. | Ringan, seperti baru sadar | Nadia bercerita ke laptop seperti ke teman dekat | H5, Muse Image 2.0 | DATANYA (dicoret) · CERITANYA |
| 11 | 0:33,6–0:37,5 | Ketik gini di Gemini: buatkan rumus Excel buat hitung lembur. | Pelan, supaya bisa disalin | Kolom chat digambar ulang, kalimat pertama diketik | Animasi | KETIK INI: Buatkan rumus Excel buat hitung lembur. · Gemini bisa gratis, ada batas pakai |
| 12 | 0:37,5–0:40,2 | Mulai di kolom B, selesai di kolom C. | Pelan | Kalimat kedua diketik, kolom B dan C di lembar Excel menyala bergantian | Animasi | Mulai di kolom B, selesai di kolom C. |
| 13 | 0:40,2–0:43,5 | Ada yang pulang lewat tengah malam. Hasilnya angka jam. | Tekan di "lewat tengah malam" | Kalimat ketiga diketik dan distabilo kuning | Animasi | Ada yang pulang lewat tengah malam. Hasilnya angka jam. |
| 14 | 0:43,5–0:46,5 | Kalimat tengah malam itu jangan sampai ketinggalan. | Tegas | Kalimat berstabilo memenuhi layar | Animasi | INI KUNCINYA! · Ada yang pulang lewat tengah malam. |
| 15 | 0:46,5–0:49,2 | AI cuma sepintar cerita yang kamu kasih. | Opini akun ini, yakin dan hangat | Kamera mendekat ke wajah Nadia | H5 | AI CUMA SEPINTAR CERITA YANG KAMU KASIH |
| 16 | 0:49,2–0:52,9 | Rumusnya keluar? Coba dulu di baris Bayu. Harusnya empat. | Semangat, lalu menunggu hasilnya | Rumus dari jawaban Gemini di HP-mu digambar ulang, masuk ke D2, hasilnya 4 | Animasi | =MOD(C2-B2, 1)*24 · 4 JAM · Muncul error? Ganti koma jadi titik koma. · jawaban Gemini 28 Des 2026, digambar ulang |
| 17 | 0:52,9–0:56,5 | Pas? Baru tarik ke bawah. Istirahatnya kurangin sendiri, ya. | Puas, lalu mengingatkan | Sel ditarik ke bawah, kolom Lembur terisi semua | Animasi | PAS? BARU TARIK · ISTIRAHAT BELUM DIPOTONG · untuk lembur di bawah 24 jam |
| 18 | 0:56,5–0:59,1 | Simpan video ini buat rekap lembur bulan ini. | Hangat, mengajak | Bayu mengangkat empat jari, Nadia tertawa lega, ikon simpan jatuh | H6, Muse Image 2.0 | SIMPAN BUAT REKAP AKHIR BULAN · @aikepake |
| 19 | 0:59,1–1:03,7 | Biar nggak ada lagi yang kerja empat jam... dihitung minus dua puluh. | Pelan. Menyambung ke kalimat pertama | Kembali ke gambar pembuka. Di kertas, 4 JAM berubah lagi jadi −20 JAM, bingkai akhirnya sama dengan detik 0 | H1 | LEMBUR BAYU: 4 JAM, lalu −20 JAM |

**Cek pengucapan:** pengenal ucapan membaca semua kata sesuai naskah, dan ukuran bunyi "AI" cocok dengan "ei-ai" di semua tempat. Kamu sudah mendengarkan ketiganya pada 28 Des 2026. Titik yang paling rawan: "AI" di sekitar 0:25, 0:30, dan 0:46, "Gemini" di 0:34, "file" di 0:25.

**Biaya nyata untuk tiga video:** **13 kredit Higgsfield** (52 gambar Muse 2K, batas 14) dan **1.635 kredit ElevenLabs** (560 untuk 08, 558 untuk 09, 517 untuk 10, batas 2.400). Satu rekaman utuh per video, tidak ada yang direkam ulang.

**Berkas:** `video/aikepake-08-rumus-excel-lembur-lewat-tengah-malam-ai.mp4` dan `.srt`, `sampul/flyer-carousel/aikepake-08-A.png` dan `-B.png`, gambar adegan di `higgsfield/aikepake-08/`, lembar tokoh di `tokoh/`.
