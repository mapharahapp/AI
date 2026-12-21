"""Build the flyer-carousel storyboard for the Titik Heran #132/#133 Reels covers (1080x1920), series "Satwa Kayak Kita ·
Spesial Hari Ibu" (Arif, 21 Dec 2026: the series pill sits on both styles).
Same template as build.py (#120/#121): fonts and pictures are embedded as data URLs so the page exports anywhere.
Usage: python3 build-132-133.py && node render.js sampul-132-133.html png
(measure.js sampul-132-133.html prints headline widths; keep every line within 960 px.)
Backgrounds in src/ (made by prep132.py / prep133.py `sampul`): 132A = the mother macaque with the hair between her
teeth (H3, moved down 540 px under a dark band), 132B = the mother flossing with the infant watching (H2), 133A = the
male hornbill passing a fruit into the slit (H3, moved down 420 px), 133B = the sealed entrance with the female's bill
in the slit (H1). All four are AI illustrations from the videos.
The objects are our own graphics, not artefacts of the story: a dental-floss pack "BENANG GIGI · RAMBUT TURIS" with one
long hair coming out of it (132B; no real brand) and a food-delivery order card "PESANAN ANTAR MAKANAN" (133B; no app's
name or colours: navy, not the green or orange of Indonesian delivery apps). Every line on them is from the script:
the hair is pulled from tourists' heads at Lopburi (Watanabe et al. 2007; Masataka et al. 2009), the female stays
walled in more than 2 months and the male brings her food (ADW)."""
import base64
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sampul-132-133.html"


def data(path, mime):
    return f"data:{mime};base64," + base64.b64encode(Path(path).read_bytes()).decode()


F = HERE / "fonts"
FONTS = f"""
@font-face {{ font-family: 'Anton'; src: url({data(F / 'anton.woff2', 'font/woff2')}) format('woff2'); }}
@font-face {{ font-family: 'Caveat'; font-weight: 700; src: url({data(F / 'caveat700.woff2', 'font/woff2')}) format('woff2'); }}
@font-face {{ font-family: 'Plex Mono'; font-weight: 500; src: url({data(F / 'plex500.woff2', 'font/woff2')}) format('woff2'); }}
@font-face {{ font-family: 'Plex Mono'; font-weight: 700; src: url({data(F / 'plex700.woff2', 'font/woff2')}) format('woff2'); }}
@font-face {{ font-family: 'Inter XB'; src: url({data('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 'font/otf')}) format('opentype'); }}
"""
BG = {k: data(HERE / "src" / f"{k}.jpg", "image/jpeg") for k in ("132A", "132B", "133A", "133B")}

HA, HB, HC, HD = (114, 112, 150, 186), (112, 108, 136, 150), (128, 128, 146, 150), (120, 120, 140, 140)  # headline sizes (measure.js: each line within 960 px)

HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul Reels: Titik Heran #132 dan #133</title>
<!-- Fonts: Anton, Caveat and IBM Plex Mono (Google Fonts) and Inter ExtraBold, embedded below -->
<style>
  {FONTS}
  :root {{ --w: 1080px; --h: 1920px; --scale: .3; }} /* slide size: change it here and in W, H below */
  body {{ margin: 0; padding: 32px; background: #f2f3f5; font-family: system-ui, sans-serif; color: #111; }}
  h1 {{ font-size: 20px; margin: 0 0 8px; }}
  .note {{ max-width: 70ch; margin: 0 0 24px; line-height: 1.5; }}
  .bar {{ display: flex; gap: 12px; margin: 0 0 24px; flex-wrap: wrap; }}
  .bar button {{ font: inherit; font-weight: 600; padding: 12px 18px; border: 0; background: #111; color: #fff; cursor: pointer; }}
  .board {{ display: flex; flex-wrap: wrap; gap: 20px; }}
  .cell {{ width: calc(var(--w) * var(--scale)); height: calc(var(--h) * var(--scale)); overflow: hidden; position: relative; }}
  .cell .slide {{ transform: scale(var(--scale)); transform-origin: 0 0; }}
  .cap {{ font-size: 13px; margin-top: 6px; }}
  /* Every slide: one fixed size, its own background, everything positioned inside it. */
  .slide {{ width: var(--w); height: var(--h); position: relative; overflow: hidden; box-sizing: border-box; }}
  #out {{ display: flex; flex-wrap: wrap; gap: 16px; margin-top: 32px; }}
  #out img {{ width: 216px; height: auto; display: block; }}
  #out a {{ font-size: 13px; }}

  /* ---- cover styles ---- */
  .bg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background-size: cover; background-position: center; }}
  .shade {{ position: absolute; left: 0; width: 1080px; }}
  .t {{ position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; }}
  .anton {{ font-family: 'Anton', Impact, sans-serif; text-transform: uppercase; line-height: 1.15;
            text-shadow: 0 4px 14px rgba(0,0,0,.55), 0 2px 3px rgba(0,0,0,.6); }}
  .y {{ color: #f8d100; }}
  .w {{ color: #ffffff; }}
  .tag {{ font-size: 46px; letter-spacing: 6px; color: #fff; }}
  .handle {{ font-family: 'Inter XB', system-ui, sans-serif; font-size: 42px; color: #fff;
             text-shadow: 0 2px 8px rgba(0,0,0,.7); }}
  .box {{ position: absolute; }}
  .box > svg, .box > div > svg {{ display: block; }}
  .mono {{ font-family: 'Plex Mono', ui-monospace, monospace; position: absolute; white-space: nowrap; color: #111; }}
  .ctr {{ left: 0; right: 0; text-align: center; }}
  .pill {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; padding: 12px 30px 10px; background: #eb322d;
           border-radius: 14px; color: #fff; font-family: 'Inter XB', system-ui, sans-serif; font-size: 34px; letter-spacing: 3px;
           text-align: center; line-height: 1.1; box-shadow: 0 6px 18px rgba(0,0,0,.45); }}
  .pill span {{ display: block; font-size: 24px; letter-spacing: 4px; opacity: .95; }}
  .flat {{ font-family: 'Anton', Impact, sans-serif; position: absolute; white-space: nowrap; line-height: 1; }}
</style>
</head>
<body>
<h1>Sampul Reels Titik Heran #132 dan #133</h1>
<p class="note">Empat sampul 1080x1920 untuk Reels Selasa 22 Des (Hari Ibu), seri "Satwa Kayak Kita · Spesial Hari Ibu" (label merah di kedua gaya). Gaya A: judul besar kuning-putih di area gelap atas, di atas gambar dari videonya. Gaya B: benda yang membawa hook, yaitu kemasan "BENANG GIGI · RAMBUT TURIS" dengan sehelai rambut panjang (#132) dan kartu "PESANAN ANTAR MAKANAN" dari suami ke celah tembok (#133). Kedua benda grafis buatan kita, tanpa merek asli. Semua teks penting ada di area tengah 3:4 (y 240 sampai 1680) supaya tidak terpotong di grid profil. Gambar latar: ilustrasi AI dari video yang sama.</p>
<div class="bar">
  <button id="all">Export all slides as PNG</button>
</div>
<div class="board">

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="132A-ibu-monyet-benang-gigi-rambut-turis-gaya-judul">
      <div class="bg" style="background-image:url({BG['132A']})"></div>
      <div class="shade" style="top:0;height:1100px;background:linear-gradient(to bottom, rgba(0,0,0,.45) 0%, rgba(0,0,0,.3) 75%, rgba(0,0,0,0) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA<span>SPESIAL HARI IBU</span></div>
      <div class="t anton" style="top:366px;font-size:{HA[0]}px"><span class="w">Ibu monyet ngajarin</span></div>
      <div class="t anton" style="top:502px;font-size:{HA[1]}px"><span class="w">anaknya bersihin gigi</span></div>
      <div class="t anton" style="top:640px;font-size:{HA[2]}px"><span class="y">pakai rambut</span></div>
      <div class="t anton" style="top:812px;font-size:{HA[3]}px"><span class="y">turis!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#132 gaya A: judul di atas induk monyet yang menggigit sehelai rambut seperti benang gigi (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="132B-ibu-monyet-benang-gigi-rambut-turis-kemasan">
      <div class="bg" style="background-image:url({BG['132B']})"></div>
      <div class="shade" style="top:0;height:900px;background:linear-gradient(to bottom, rgba(0,0,0,.45) 0%, rgba(0,0,0,.25) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1000px;height:920px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.68) 24%, rgba(0,0,0,.86) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA<span>SPESIAL HARI IBU</span></div>
      <div class="box" style="left:70px;top:370px;width:460px;height:600px;transform:rotate(-5deg)">
        <div style="position:absolute;left:0;top:0;width:460px;height:600px;background:#f6fbfa;border-radius:30px;box-shadow:10px 16px 0 rgba(0,0,0,.45);overflow:hidden">
          <div style="position:absolute;left:0;top:0;width:460px;height:176px;background:#139b8f"></div>
          <div style="position:absolute;left:150px;top:18px;width:160px;height:20px;border-radius:10px;background:#c9d3d6;border:3px solid #8a979c"></div>
          <div class="flat ctr" style="top:56px;font-size:96px;color:#fff;letter-spacing:3px">BENANG GIGI</div>
          <div class="mono ctr" style="top:200px;font-size:40px;font-weight:700;color:#139b8f;letter-spacing:2px">RAMBUT TURIS</div>
          <div class="flat ctr" style="top:256px;font-size:62px;color:#111;letter-spacing:2px">100% ASLI</div>
          <div style="position:absolute;left:36px;top:350px;width:388px;height:3px;background:#d5dedd"></div>
          <div class="mono" style="left:36px;top:372px;font-size:27px;font-weight:700">Asal&nbsp;&nbsp;&nbsp;: kepala turis</div>
          <div class="mono" style="left:36px;top:414px;font-size:27px;font-weight:700">Lokasi : Lopburi</div>
          <div class="mono" style="left:36px;top:456px;font-size:27px;font-weight:700">Isi&nbsp;&nbsp;&nbsp;&nbsp;: 1 helai</div>
          <div class="mono" style="left:36px;top:498px;font-size:27px;font-weight:700">Pemakai: <span style="background:#f8d100;padding:0 6px">ibu + anak</span></div>
        </div>
        <div style="position:absolute;left:200px;top:-60px">
          <svg viewBox="0 0 560 200" width="560" height="200" xmlns="http://www.w3.org/2000/svg">
            <path d="M30 88 C50 60 120 50 200 66 S330 112 420 82 S520 58 548 78" fill="none" stroke="#3b2416" stroke-width="6" stroke-linecap="round"/>
            <path d="M30 88 C50 60 120 50 200 66 S330 112 420 82 S520 58 548 78" fill="none" stroke="#d8b48a" stroke-width="1.8" stroke-linecap="round" opacity=".85"/>
          </svg>
        </div>
      </div>
      <div class="box" style="left:300px;top:930px;width:330px;height:96px;transform:rotate(6deg);background:#fffdf4;box-shadow:4px 8px 0 rgba(0,0,0,.35)">
        <div style="position:absolute;left:110px;top:-18px;width:110px;height:34px;background:rgba(230,225,200,.85);transform:rotate(-4deg)"></div>
        <div class="flat ctr" style="top:14px;font-family:'Caveat',cursive;font-weight:700;font-size:62px;color:#1d1d1d">dicabut langsung!</div>
      </div>
      <div class="t anton" style="top:1088px;font-size:{HB[0]}px"><span class="w">Ibu monyet ngajarin</span></div>
      <div class="t anton" style="top:1220px;font-size:{HB[1]}px"><span class="w">anaknya bersihin gigi</span></div>
      <div class="t anton" style="top:1352px;font-size:{HB[2]}px"><span class="y">pakai rambut</span></div>
      <div class="t anton" style="top:1510px;font-size:{HB[3]}px"><span class="y">turis!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#132 gaya B: kemasan "BENANG GIGI · RAMBUT TURIS · 100% ASLI" dengan sehelai rambut panjang + catatan "dicabut langsung!" di atas induk monyet yang flossing di depan anaknya (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="133A-rangkong-menembok-diri-gaya-judul">
      <div class="bg" style="background-image:url({BG['133A']})"></div>
      <div class="shade" style="top:0;height:1100px;background:linear-gradient(to bottom, rgba(0,0,0,.45) 0%, rgba(0,0,0,.3) 75%, rgba(0,0,0,0) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA<span>SPESIAL HARI IBU</span></div>
      <div class="t anton" style="top:366px;font-size:{HC[0]}px"><span class="w">Burung ini antar</span></div>
      <div class="t anton" style="top:510px;font-size:{HC[1]}px"><span class="w">makanan ke istri</span></div>
      <div class="t anton" style="top:654px;font-size:{HC[2]}px"><span class="y">yang menembok</span></div>
      <div class="t anton" style="top:826px;font-size:{HC[3]}px"><span class="y">diri di pohon!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#133 gaya A: judul di atas rangkong jantan yang menyuapkan buah ke celah tembok sarang (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="133B-rangkong-menembok-diri-kartu-pesanan">
      <div class="bg" style="background-image:url({BG['133B']})"></div>
      <div class="shade" style="top:0;height:900px;background:linear-gradient(to bottom, rgba(0,0,0,.45) 0%, rgba(0,0,0,.25) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1000px;height:920px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.68) 24%, rgba(0,0,0,.86) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA<span>SPESIAL HARI IBU</span></div>
      <div class="box" style="left:420px;top:380px;width:600px;height:590px;transform:rotate(4deg);background:#fbfbf7;border-radius:22px;box-shadow:10px 16px 0 rgba(0,0,0,.45);overflow:hidden">
        <div style="position:absolute;left:0;top:0;width:600px;height:96px;background:#10264a"></div>
        <div class="mono ctr" style="top:28px;font-size:31px;font-weight:700;color:#fff;letter-spacing:3px">PESANAN ANTAR MAKANAN</div>
        <div class="flat" style="left:36px;top:122px;font-size:76px;color:#111;letter-spacing:1px">BUAT ISTRI</div>
        <div style="position:absolute;left:470px;top:118px">
          <svg viewBox="0 0 96 96" width="96" height="96" xmlns="http://www.w3.org/2000/svg">
            <path d="M48 20 C52 8 64 4 72 6" fill="none" stroke="#2f6b2f" stroke-width="6" stroke-linecap="round"/>
            <circle cx="48" cy="56" r="34" fill="#de4628" stroke="#111" stroke-width="5"/>
            <circle cx="36" cy="44" r="8" fill="#ffb9a0"/>
          </svg>
        </div>
        <div style="position:absolute;left:36px;top:224px;width:528px;height:3px;background:#dcdcd4"></div>
        <div class="mono" style="left:36px;top:246px;font-size:28px;font-weight:700">Pengantar : Suami</div>
        <div class="mono" style="left:36px;top:292px;font-size:28px;font-weight:700">Pesanan&nbsp;&nbsp; : buah hutan</div>
        <div class="mono" style="left:36px;top:338px;font-size:28px;font-weight:700">Tujuan&nbsp;&nbsp;&nbsp; : lubang pohon</div>
        <div class="mono" style="left:36px;top:384px;font-size:28px;font-weight:700">Lewat&nbsp;&nbsp;&nbsp;&nbsp; : celah tembok</div>
        <div class="mono" style="left:36px;top:430px;font-size:28px;font-weight:700">Lama&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; : <span style="background:#f8d100;padding:0 8px">2 bulan lebih</span></div>
        <div class="mono" style="left:36px;top:500px;font-size:24px;font-weight:700;color:#fff;background:#d6262b;padding:6px 14px;border-radius:8px">PINTU DITEMBOK DARI DALAM</div>
      </div>
      <div class="t anton" style="top:1088px;font-size:{HD[0]}px"><span class="w">Burung ini antar</span></div>
      <div class="t anton" style="top:1228px;font-size:{HD[1]}px"><span class="w">makanan ke istri</span></div>
      <div class="t anton" style="top:1368px;font-size:{HD[2]}px"><span class="y">yang menembok</span></div>
      <div class="t anton" style="top:1532px;font-size:{HD[3]}px"><span class="y">diri di pohon!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#133 gaya B: kartu "PESANAN ANTAR MAKANAN · BUAT ISTRI" (pengantar suami, buah hutan, lewat celah tembok, 2 bulan lebih) di samping pintu sarang yang ditembok (ilustrasi)</figcaption>
  </figure>

</div>
<div id="out"></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
<script>
// Export: renders each slide at full size into a PNG, offers a download,
// and also shows the image so it can be right-clicked or long-pressed and saved.
const W = 1080, H = 1920, SCALE = 1; // Reels covers are exactly 1080x1920, so SCALE stays 1
async function exportSlide(slide, i) {{
  const holder = document.createElement('div');
  holder.style.cssText = `position:fixed;left:-20000px;top:0;width:${{W}}px;height:${{H}}px;`;
  const copy = slide.cloneNode(true);
  copy.style.transform = 'none';
  holder.appendChild(copy);
  document.body.appendChild(holder);
  await document.fonts.ready;
  const canvas = await html2canvas(copy, {{ width: W, height: H, scale: SCALE, backgroundColor: null, useCORS: true }});
  holder.remove();
  const url = canvas.toDataURL('image/png');
  const name = `${{String(i + 1).padStart(2, '0')}}-${{slide.dataset.name || 'slide'}}.png`;
  const out = document.getElementById('out');
  const box = document.createElement('div');
  box.innerHTML = `<img alt="${{name}}" src="${{url}}"><a href="${{url}}" download="${{name}}">${{name}}</a>`;
  out.appendChild(box);
  try {{ const a = document.createElement('a'); a.href = url; a.download = name; a.click(); }} catch (e) {{}}
}}
document.getElementById('all').addEventListener('click', async (e) => {{
  const btn = e.currentTarget; btn.disabled = true; btn.textContent = 'Exporting…';
  document.getElementById('out').innerHTML = '';
  const slides = [...document.querySelectorAll('.slide:not(.preview)')];
  for (let i = 0; i < slides.length; i++) await exportSlide(slides[i], i);
  btn.disabled = false; btn.textContent = 'Export all slides as PNG';
}});
</script>
</body>
</html>
"""
OUT.write_text(HTML)
print(OUT, len(HTML) // 1024, "KB")
