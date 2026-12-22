"""Build the flyer-carousel storyboard for the Titik Heran #134/#135 Reels covers (1080x1920), series "Satwa Kayak Kita"
(the red series pill sits on both styles). Same template as build-132-133.py: fonts and pictures are embedded as data
URLs so the page exports anywhere.
Usage: python3 build-134-135.py && node render.js sampul-134-135.html png
(measure.js sampul-134-135.html prints headline widths; keep every line within 960 px.)
Backgrounds in src/ (made by prep134.py / prep135.py `sampul`): 134A = the elephant with the trunk tip in his mouth (H1,
moved down 420 px under a dark band), 134B = keeper and elephant (H3), 135A = the orangutan pressing the button of the
camera box (H1, moved down 330 px), 135B = the orangutan holding the camera (H2). All four are AI illustrations from the
videos. src/jempol135.png is prep135.thumbprint(), fonts/wqy-annyeong.ttf a 3-glyph subset of WenQuanYi Zen Hei.
The objects are our own graphics, not artefacts of the story: a vocabulary flashcard (134B) and a pay slip marked
"rekonstruksi" (135B; no real company, no Facebook or camera logo). Every line on them is from the script: "annyeong"
is one of the five words Koshik imitates (Stoeger et al. 2012), Nonja's camera gave one raisin per photo (2009) and her
thumbprint signed the auctioned prints (Jan 2010)."""
import base64
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sampul-134-135.html"


def data(path, mime):
    return f"data:{mime};base64," + base64.b64encode(Path(path).read_bytes()).decode()


F = HERE / "fonts"
FONTS = f"""
@font-face {{ font-family: 'Anton'; src: url({data(F / 'anton.woff2', 'font/woff2')}) format('woff2'); }}
@font-face {{ font-family: 'Caveat'; font-weight: 700; src: url({data(F / 'caveat700.woff2', 'font/woff2')}) format('woff2'); }}
@font-face {{ font-family: 'Plex Mono'; font-weight: 500; src: url({data(F / 'plex500.woff2', 'font/woff2')}) format('woff2'); }}
@font-face {{ font-family: 'Plex Mono'; font-weight: 700; src: url({data(F / 'plex700.woff2', 'font/woff2')}) format('woff2'); }}
@font-face {{ font-family: 'Inter XB'; src: url({data('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 'font/otf')}) format('opentype'); }}
@font-face {{ font-family: 'Hangul'; src: url({data(F / 'wqy-annyeong.ttf', 'font/ttf')}) format('truetype'); }}
"""
BG = {k: data(HERE / "src" / f"{k}.jpg", "image/jpeg") for k in ("134A", "134B", "135A", "135B")}

JEMPOL = data(HERE / "src" / "jempol135.png", "image/png")

HA, HB, HC, HD = (128, 150, 118, 150), (126, 146, 108, 140), (138, 148, 142, 128), (132, 140, 134, 122)  # headline sizes (measure.js: each line within 960 px)

HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul Reels: Titik Heran #134 dan #135</title>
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
  .hangul {{ font-family: 'Hangul', sans-serif; -webkit-text-stroke: 5px currentColor; }}
  .flat {{ font-family: 'Anton', Impact, sans-serif; position: absolute; white-space: nowrap; line-height: 1; }}
</style>
</head>
<body>
<h1>Sampul Reels Titik Heran #134 dan #135</h1>
<p class="note">Empat sampul 1080x1920 untuk Reels Rabu 23 Des, seri "Satwa Kayak Kita" (label merah di kedua gaya). Gaya A: judul besar di area gelap atas, di atas gambar dari videonya. Gaya B: benda yang membawa hook, yaitu kartu kosakata "안녕 · ANNYEONG" milik murid bernama Koshik (#134) dan slip gaji Nonja, fotografer yang diupah 1 kismis per foto (#135). Kedua benda grafis buatan kita. Semua teks penting ada di area tengah 3:4 (y 240 sampai 1680) supaya tidak terpotong di grid profil. Gambar latar: ilustrasi AI dari video yang sama.</p>
<div class="bar">
  <button id="all">Export all slides as PNG</button>
</div>
<div class="board">

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="134A-gajah-belajar-bahasa-korea-gaya-judul">
      <div class="bg" style="background-image:url({BG['134A']})"></div>
      <div class="shade" style="top:0;height:1100px;background:linear-gradient(to bottom, rgba(0,0,0,.45) 0%, rgba(0,0,0,.3) 75%, rgba(0,0,0,0) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA</div>
      <div class="t anton" style="top:366px;font-size:{HA[0]}px"><span class="w">Gajah ini belajar</span></div>
      <div class="t anton" style="top:520px;font-size:{HA[1]}px"><span class="y">bahasa Korea.</span></div>
      <div class="t anton" style="top:700px;font-size:{HA[2]}px"><span class="w">Alasannya</span></div>
      <div class="t anton" style="top:842px;font-size:{HA[3]}px"><span class="y">bikin nyesek!</span></div>
      <div class="box" style="left:640px;top:1400px">
        <svg viewBox="0 0 400 220" width="400" height="220" xmlns="http://www.w3.org/2000/svg">
          <path d="M66 74 L4 100 L74 122 Z" fill="#fff"/><rect x="50" y="10" width="340" height="180" rx="80" fill="#fff"/>
        </svg>
        <div class="hangul" style="position:absolute;left:50px;top:34px;width:340px;text-align:center;font-size:112px;line-height:1.15;color:#111">안녕!</div>
      </div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#134 gaya A: judul di atas gajah yang memasukkan belalai ke mulutnya, balon "안녕!" (halo) (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="134B-gajah-belajar-bahasa-korea-kartu-kosakata">
      <div class="bg" style="background-image:url({BG['134B']});background-size:1242px 2208px;background-position:0 -260px"></div>
      <div class="shade" style="top:0;height:900px;background:linear-gradient(to bottom, rgba(0,0,0,.4) 0%, rgba(0,0,0,.18) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1000px;height:920px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.68) 24%, rgba(0,0,0,.86) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA</div>
      <div class="box" style="left:44px;top:400px;width:470px;height:590px;transform:rotate(-5deg)">
        <div style="position:absolute;left:14px;top:14px;width:470px;height:590px;background:#e4dfd0;border-radius:26px;transform:rotate(3deg);box-shadow:10px 16px 0 rgba(0,0,0,.4)"></div>
        <div style="position:absolute;left:0;top:0;width:470px;height:590px;background:#fffdf6;border-radius:26px;overflow:hidden">
          <div style="position:absolute;left:0;top:0;width:470px;height:84px;background:#10264a"></div>
          <div class="mono ctr" style="top:23px;font-size:29px;font-weight:700;color:#fff;letter-spacing:2px">KARTU KOSAKATA #1</div>
          <div class="hangul ctr" style="position:absolute;top:104px;font-size:180px;line-height:1.1;color:#111;white-space:nowrap">안녕</div>
          <div class="flat ctr" style="top:322px;font-size:72px;color:#d6262b;letter-spacing:2px">ANNYEONG</div>
          <div class="mono ctr" style="top:406px;font-size:32px;font-weight:700">= halo</div>
          <div style="position:absolute;left:36px;top:462px;width:398px;height:3px;background:#dcd8ca"></div>
          <div class="mono" style="left:40px;top:480px;font-size:29px;font-weight:700">Murid : Koshik</div>
          <div class="mono" style="left:40px;top:524px;font-size:29px;font-weight:700">Kelas : <span style="background:#f8d100;padding:0 10px">gajah</span></div>
        </div>
      </div>
      <div class="t anton" style="top:1104px;font-size:{HB[0]}px"><span class="w">Gajah ini belajar</span></div>
      <div class="t anton" style="top:1246px;font-size:{HB[1]}px"><span class="y">bahasa Korea.</span></div>
      <div class="t anton" style="top:1414px;font-size:{HB[2]}px"><span class="w">Alasannya</span></div>
      <div class="t anton" style="top:1534px;font-size:{HB[3]}px"><span class="y">bikin nyesek!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#134 gaya B: kartu kosakata "안녕 · ANNYEONG = halo", murid: Koshik, kelas: gajah, di samping gajah dan penjaganya (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="135A-orangutan-upload-foto-dibayar-kismis-gaya-judul">
      <div class="bg" style="background-image:url({BG['135A']})"></div>
      <div class="shade" style="top:0;height:1100px;background:linear-gradient(to bottom, rgba(0,0,0,.45) 0%, rgba(0,0,0,.3) 75%, rgba(0,0,0,0) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA</div>
      <div class="t anton" style="top:366px;font-size:{HC[0]}px"><span class="w">Orangutan ini</span></div>
      <div class="t anton" style="top:526px;font-size:{HC[1]}px"><span class="y">upload foto</span></div>
      <div class="t anton" style="top:696px;font-size:{HC[2]}px"><span class="w">ke Facebook,</span></div>
      <div class="t anton" style="top:860px;font-size:{HC[3]}px"><span class="y">dibayar kismis!</span></div>
      <div class="box" style="left:150px;top:1520px;width:430px;height:104px;transform:rotate(-4deg);background:#fffdf4;box-shadow:4px 8px 0 rgba(0,0,0,.35)">
        <div class="flat ctr" style="top:16px;font-family:'Caveat',cursive;font-weight:700;font-size:66px;color:#1d1d1d">upah: 1 kismis!</div>
      </div>
      <div class="box" style="left:560px;top:1590px">
        <svg viewBox="0 0 170 230" width="170" height="230" xmlns="http://www.w3.org/2000/svg">
          <path d="M20 20 C90 30 120 90 126 190 M96 160 L128 198 L152 154" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
      </div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#135 gaya A: judul di atas orangutan yang memencet tombol kotak kamera, catatan "upah: 1 kismis!" (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="135B-orangutan-upload-foto-dibayar-kismis-slip-gaji">
      <div class="bg" style="background-image:url({BG['135B']});background-size:1350px 2400px;background-position:0 -480px"></div>
      <div class="shade" style="top:0;height:900px;background:linear-gradient(to bottom, rgba(0,0,0,.4) 0%, rgba(0,0,0,.18) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1000px;height:920px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.68) 24%, rgba(0,0,0,.86) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA</div>
      <div class="box" style="left:40px;top:392px;width:490px;height:620px;transform:rotate(-4deg);background:#fdfcf6;box-shadow:10px 16px 0 rgba(0,0,0,.45);overflow:hidden">
        <div class="flat ctr" style="top:26px;font-size:80px;color:#111;letter-spacing:3px">SLIP GAJI</div>
        <div class="mono ctr" style="top:120px;font-size:24px;font-weight:700;color:#777;letter-spacing:1px">Wina, Desember 2009</div>
        <div style="position:absolute;left:32px;top:166px;width:426px;height:0;border-top:4px dashed #bbb"></div>
        <div class="mono" style="left:34px;top:188px;font-size:29px;font-weight:700">Nama&nbsp;&nbsp;&nbsp; : Nonja</div>
        <div class="mono" style="left:34px;top:234px;font-size:29px;font-weight:700">Jabatan : fotografer</div>
        <div class="mono" style="left:34px;top:280px;font-size:29px;font-weight:700">Upah&nbsp;&nbsp;&nbsp; :</div>
        <div class="flat ctr" style="top:340px;font-size:74px;color:#111"><span style="display:inline-block;background:#f8d100;padding:6px 18px">1 KISMIS</span></div>
        <div class="mono ctr" style="top:436px;font-size:29px;font-weight:700">per foto</div>
        <div class="mono" style="left:34px;top:500px;font-size:24px;font-weight:700;color:#777">Tanda terima:</div>
        <div class="mono" style="left:34px;top:572px;font-size:20px;color:#999">rekonstruksi</div>
        <img alt="cap jempol" src="{JEMPOL}" style="position:absolute;left:330px;top:470px;height:140px;transform:rotate(10deg)">
      </div>
      <div class="t anton" style="top:1110px;font-size:{HD[0]}px"><span class="w">Orangutan ini</span></div>
      <div class="t anton" style="top:1256px;font-size:{HD[1]}px"><span class="y">upload foto</span></div>
      <div class="t anton" style="top:1410px;font-size:{HD[2]}px"><span class="w">ke Facebook,</span></div>
      <div class="t anton" style="top:1558px;font-size:{HD[3]}px"><span class="y">dibayar kismis!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#135 gaya B: slip gaji Nonja (jabatan fotografer, upah 1 kismis per foto, cap jempol; rekonstruksi) di samping orangutan yang memegang kamera (ilustrasi)</figcaption>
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
