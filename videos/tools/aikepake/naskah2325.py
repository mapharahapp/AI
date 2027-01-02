# Menyusun naskah dan caption @aikepake 23, 24, 25. Jalankan: python3 naskah2325.py FOLDER_NASKAH FOLDER_CAPTION
import re, sys, os
from prompts2325 import ep23, ep24, ep25, md

KATA = 2.2   # kata per detik, rata-rata suara di video 05-07

def waktu(shots):
    t, r = 0.0, []
    for s in shots:
        d = len(s[0].split()) / KATA + 0.18 * len(re.findall(r'\.\.\.', s[0]))
        r.append((t, t + d)); t += d
    return r, t

def jam(x): return f"{int(x // 60)}:{x % 60:04.1f}".replace('.', ',')

def naskah(d):
    vo = [re.sub(r'^\[\w+\] ', '', l) for l in d['vo']]
    vo = [re.sub(r' \[\w+\]', '', l) for l in vo]
    a, b = ' '.join(vo).split(), ' '.join(s[0] for s in d['shots']).split()
    assert a == b, [(x, y) for x, y in zip(a, b) if x != y][:3]
    n = len(a); w, tot = waktu(d['shots'])
    for s, (x, y) in zip(d['shots'], w):
        if not 1.7 <= y - x <= 6.05: print(d['no'], 'durasi shot', round(y - x, 1), s[0])
    o = []
    o.append(f"# @aikepake {d['no']}: {d['judul']}\n")
    o.append(f"Niche: **AI untuk masalah nyata**, kelompok **{d['kelompok']}**.")
    o.append(f"Tayang: **Minggu 3 Januari 2027, {d['jam']} WIB.** {d['kenapa_jam']}")
    o.append(f"Durasi: **sekitar {round(tot)} detik** (batas 90), vertikal 9:16. Suara kloning milikmu di ElevenLabs. Tanpa wajah asli, musik, atau efek suara. Subtitle per kata, tanda air tipis **@aikepake**, master -15 LUFS.")
    o.append("Status: **naskah menunggu persetujuanmu, ditulis 2 Jan 2027.** Belum diuji di HP. Belum ada suara atau gambar berbayar yang dibuat.\n\n---\n")
    o.append(f"## 1. Masalah yang dipilih\n\n**{d['masalah']}**\n\n{d['solusi']}\n\n**Skor: {d['skor']}/10.** {d['skor_catatan']}\n")
    o.append("| Saringan topik | Jawaban |\n|---|---|\n" + '\n'.join(f"| {x} | {y} |" for x, y in d['saringan']) + "\n")
    if d.get('perlu_tahu'): o.append(f"**Satu hal yang perlu kamu tahu:** {d['perlu_tahu']}\n")
    o.append("## 2. Bedah viral\n\n| Rujukan | Angka (vidIQ, 2 Jan 2027) | Yang ditiru, strukturnya saja |\n|---|---|---|\n" + '\n'.join(f"| {x} | {y} | {z} |" for x, y, z in d['rujukan']) + "\n")
    o.append('\n'.join(f"- **{x}:** {y}" for x, y in d['bedah']) + "\n")
    o.append("### Kata-kata penonton (nama disamarkan)\n| Komentar | Suka |\n|---|---|\n" + '\n'.join(f"| {x} | {y} |" for x, y in d['komentar']) + "\n")
    o.append("## 3. Fakta yang sudah dicek\n\n| Klaim di video | Sumber |\n|---|---|\n" + '\n'.join(f"| {x} | {y} |" for x, y in d['fakta']) + "\n")
    o.append("### Sengaja tidak dipakai\n" + '\n'.join(f"- **{x}** {y}" for x, y in d['buang']) + "\n")
    o.append("## 4. Sepuluh hook, tiga dipilih\n\n| # | Hook | Catatan |\n|---|---|---|")
    for i, (h, c) in enumerate(d['hook'], 1):
        jml = len(re.sub(r'[\"]', '', h).split())
        assert jml < 12, (h, jml)
        lab = {1: '**1 (dipakai)**', 2: '**2 (uji berikutnya)**', 3: '**3 (uji berikutnya)**'}.get(i, str(i))
        o.append(f"| {lab} | {'**' if i < 4 else ''}\"{h}\"{'**' if i < 4 else ''} | {c} |")
    o.append("\n## 5. Alur cerita\n\n| Bagian | Adegan | Isi |\n|---|---|---|\n" + '\n'.join(f"| **{x}** | {y} | {z} |" for x, y, z in d['alur']) + "\n")
    o.append("## 6. Naskah VO (siap direkam di ElevenLabs)\n\n```\n" + '\n'.join(d['vo']) + f"\n```\n\n**{n} kata**, perkiraan {round(tot)} detik.\n\n{d['vo_catatan']}\n")
    o.append("## 7. Storyboard\n\nDetiknya perkiraan dari jumlah kata, nanti dikunci mengikuti rekaman suara.\n\n| # | Detik | VO | Visual | Teks layar | Arahan suara |\n|---|---|---|---|---|---|")
    for i, (s, (x, y)) in enumerate(zip(d['shots'], w), 1):
        o.append(f"| {i} | {jam(x)}–{jam(y)} | {s[0]} | {s[1]} | {s[2]} | {s[3]} |")
    o.append("\nCatatan visual:\n" + '\n'.join('- ' + x for x in d['visual']) + "\n")
    o.append("## 8. Prompt gambar Muse Image 2.0 (Higgsfield)\n\n" + d['cara'] + "\n")
    o.append(md(d['prompt']))
    o.append(f"## 9. Produk Shopee: {d['shopee_judul']}\n\n| Produk | Muncul di | Kata kunci pencarian di Shopee |\n|---|---|---|\n" + '\n'.join(f"| {x} | {y} | {z} |" for x, y, z in d['shopee']) + "\n")
    aturan = "\n- Produk tidak diberi ajakan beli di VO, supaya ajakan penutupnya tetap satu.\n- Beri tulisan **\"tautan afiliasi\"** di mana pun tautannya ditaruh. Harga, stok, dan mutunya belum saya cek.\n" if d['shopee_judul'].startswith('ADA') else '\n'
    o.append('\n'.join('- ' + x for x in d['shopee_catatan']) + aturan)
    o.append("## 10. SEO\n\n| Kata kunci | Pencarian per bulan di YouTube Indonesia (vidIQ) | Dipakai di |\n|---|---|---|\n" + '\n'.join(f"| {x} | {y} | {z} |" for x, y, z in d['seo']) + f"\n\nTeks alternatif: \"{d['alt']}\".\n")
    o.append(f"## 11. Judul sampul, caption, komentar sematan\n\n- Judul sampul: **\"{d['sampul']}\"** di gaya A dan B.\n- Sampul gaya A: {d['sampulA']} Sampul gaya B: {d['sampulB']}\n- Caption lengkap: `/mnt/project-files/caption/{d['file']}.md`\n")
    o.append("## 12. Biaya dan catatan produksi\n\n| Yang dibayar | Perkiraan |\n|---|---|\n" + '\n'.join(f"| {x} | {y} |" for x, y in d['biaya']) + "\n")
    o.append(d['uji'] + "\n")
    o.append("### Jawaban siap pakai kalau ada yang bertanya\n" + '\n'.join(f"- **\"{x}\"** {y}" for x, y in d['jawab']) + "\n")
    print(d['no'], n, 'kata', round(tot, 1), 'detik,', len(d['shots']), 'shot')
    return '\n'.join(o)

def caption(d):
    assert 3 <= len(re.findall(r'#\w+', d['caption'].split('\n')[-1])) <= 5
    return f"""# Caption @aikepake {d['no']}: {d['judul']}

**Judul:** "{d['sampul']}"

**Caption:**
```
{d['caption']}
```

**Komentar tersemat (bonus yang sudah dicek):**
```
{d['sematan']}
```
Sumber bonus: {d['sematan_sumber']}

**Judul cadangan:** {d['cadangan']}

**Sampul:** dibuat dua gaya (A dan B) setelah naskah disetujui.

**Jadwal:** Minggu 3 Januari 2027, {d['jam']} WIB.

**Label AI Instagram:** nyalakan.
"""

CARA = """**Cara pakai supaya tokohnya tetap sama:**
1. Pilih model **Muse Image 2.0**, resolusi **2K**, rasio sesuai yang tertulis di tiap prompt.
{lembar}
3. Unggah acuan **sesuai urutan** yang tertulis. Gambar pertama jadi @Image1, kedua jadi @Image2, dan seterusnya.
4. Blok **KEEP IDENTICAL** jangan diubah satu kata pun. Blok itu yang menjaga wajah, baju, tempat, dan bendanya dari satu prompt ke prompt berikutnya.
5. Buat 2 hasil per prompt, pilih satu. Cek cepat penandanya: {penanda}
6. Cacat kecil tidak perlu diulang dari nol. Unggah hasil itu saja, lalu tulis: `Edit @Image1: [yang salah]. Keep everything else exactly the same.`
"""

from isi2325 import E23, E24, E25
E23['prompt'], E24['prompt'], E25['prompt'] = ep23, ep24, ep25
for d in (E23, E24, E25): d['cara'] = CARA.format(lembar=d['lembar'], penanda=d['penanda'])

if __name__ == '__main__':
    a, b = sys.argv[1:3]
    for d in (E23, E24, E25):
        for f, t in ((os.path.join(a, d['file'] + '.md'), naskah(d)), (os.path.join(b, d['file'] + '.md'), caption(d))):
            assert '—' not in t, f
            open(f, 'w').write(t)
