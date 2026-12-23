"""Build the flyer-carousel storyboard for the Titik Heran #136/#137 Reels covers (1080x1920); #137 carries the red
"Satwa Kayak Kita" series pill on both styles. Same template as build-134-135.py: fonts and pictures are embedded as data
URLs so the page exports anywhere.
Usage: python3 build-136-137.py && node render.js sampul-136-137.html png
(measure.js sampul-136-137.html prints headline widths; keep every line within 960 px.)
Backgrounds in src/ (made by prep136.py / prep137.py `sampul`): 136A = the boy with a rotary phone (Pixabay 7701573, a
stock photo, the reel's first frame), 136B = the colonel in front of the glass map (H1), 137A = the punch (H2, moved down
430 px under a dark band), 137B = the grouper hanging around the crevice (H5). 136B, 137A and 137B are AI illustrations
from the videos. src/gurita137.png is the octopus of the character sheet, cut out by skema137.cutout().
The objects are our own graphics, not artefacts of the story: a telephone note of 1955 marked "rekonstruksi" (136B; no
real unit, no emblem) and the cover page of a group report (137B). Every line on them is from the script."""
import base64
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sampul-136-137.html"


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
BG = {k: data(HERE / "src" / f"{k}.jpg", "image/jpeg") for k in ("136A", "136B", "137A", "137B")}

GURITA = data(HERE / "src" / "gurita137.png", "image/png")

HA, HB, HC, HD = (170, 154, 124), (150, 150, 118), (170, 132, 146), (150, 126, 138)  # headline sizes (measure.js: each line within 960 px)

HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul Reels: Titik Heran #136 dan #137</title>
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
<h1>Sampul Reels Titik Heran #136 dan #137</h1>
<p class="note">Empat sampul 1080x1920 untuk Reels Kamis 24 Des (#137 memakai label seri merah "Satwa Kayak Kita"). Gaya A: judul besar di atas gambar adegan. Gaya B: benda yang membawa hook, yaitu catatan telepon 1955 yang dicap SALAH SAMBUNG (#136, rekonstruksi) dan halaman depan laporan kelompok yang nama kerapunya dicoret (#137). Kedua benda grafis buatan kita. Semua teks penting ada di area tengah 3:4 (y 240 sampai 1680) supaya tidak terpotong di grid profil.</p>
<div class="bar">
  <button id="all">Export all slides as PNG</button>
</div>
<div class="board">

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="136A-bocah-salah-sambung-markas-militer-gaya-judul">
      <div class="bg" style="background-image:url({BG['136A']})"></div>
      <div class="t anton" style="top:262px;font-size:{HA[0]}px"><span class="w">Bocah ini</span></div>
      <div class="t anton" style="top:446px;font-size:{HA[1]}px"><span class="y">salah sambung</span></div>
      <div class="t anton" style="top:626px;font-size:{HA[2]}px"><span class="w">ke markas militer!</span></div>
      <div class="box" style="left:96px;top:1500px;width:560px;height:110px;transform:rotate(-4deg);background:#fffdf4;box-shadow:4px 8px 0 rgba(0,0,0,.35)">
        <div class="flat ctr" style="top:18px;font-family:'Caveat',cursive;font-weight:700;font-size:66px;color:#1d1d1d">yang dicari: Sinterklas</div>
      </div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#136 gaya A: judul di atas bocah yang memegang telepon putar, catatan "yang dicari: Sinterklas" (foto stok Pixabay)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="136B-bocah-salah-sambung-markas-militer-catatan-telepon">
      <div class="bg" style="background-image:url({BG['136B']});background-size:1296px 2304px;background-position:-60px -250px"></div>
      <div class="shade" style="top:1000px;height:920px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.72) 24%, rgba(0,0,0,.88) 100%)"></div>
      <div class="box" style="left:44px;top:290px;width:560px;height:660px;transform:rotate(-5deg);background:#f7edc9;box-shadow:10px 16px 0 rgba(0,0,0,.45);overflow:hidden">
        <div style="position:absolute;left:0;top:0;width:560px;height:96px;background:#b9382f"></div>
        <div class="mono ctr" style="top:26px;font-size:34px;font-weight:700;color:#fff;letter-spacing:1px">CATATAN TELEPON 1955</div>
        <div class="mono" style="left:36px;top:126px;font-size:26px;font-weight:700;color:#8a7a4a">DARI:</div>
        <div class="flat" style="left:36px;top:158px;font-family:'Caveat',cursive;font-weight:700;font-size:78px;color:#17306b">seorang bocah</div>
        <div style="position:absolute;left:36px;top:244px;width:488px;height:3px;background:#d3c492"></div>
        <div class="mono" style="left:36px;top:262px;font-size:26px;font-weight:700;color:#8a7a4a">MENCARI:</div>
        <div class="flat" style="left:36px;top:294px;font-family:'Caveat',cursive;font-weight:700;font-size:78px;color:#17306b">Sinterklas</div>
        <div style="position:absolute;left:36px;top:380px;width:488px;height:3px;background:#d3c492"></div>
        <div class="mono" style="left:36px;top:398px;font-size:26px;font-weight:700;color:#8a7a4a">TERSAMBUNG KE:</div>
        <div class="flat" style="left:36px;top:430px;font-family:'Caveat',cursive;font-weight:700;font-size:78px;color:#17306b">markas militer</div>
        <div class="mono" style="right:30px;top:622px;font-size:20px;color:#8a7a4a">rekonstruksi</div>
        <div class="flat" style="left:48px;top:530px;font-size:62px;color:#d6262b;border:7px solid #d6262b;border-radius:10px;padding:8px 20px 12px;transform:rotate(-4deg);letter-spacing:3px;opacity:.92">SALAH SAMBUNG</div>
      </div>
      <div class="t anton" style="top:1120px;font-size:{HB[0]}px"><span class="w">Bocah ini</span></div>
      <div class="t anton" style="top:1294px;font-size:{HB[1]}px"><span class="y">salah sambung</span></div>
      <div class="t anton" style="top:1474px;font-size:{HB[2]}px"><span class="w">ke markas militer!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#136 gaya B: catatan telepon 1955 dicap SALAH SAMBUNG (rekonstruksi) di depan kolonel di ruang komando (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="137A-gurita-nonjok-ikan-numpang-nama-gaya-judul">
      <div class="bg" style="background-image:url({BG['137A']})"></div>
      <div class="shade" style="top:0;height:1100px;background:linear-gradient(to bottom, rgba(0,0,0,.4) 0%, rgba(0,0,0,.25) 75%, rgba(0,0,0,0) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA</div>
      <div class="t anton" style="top:362px;font-size:{HC[0]}px"><span class="w">Gurita ini</span></div>
      <div class="t anton" style="top:556px;font-size:{HC[1]}px"><span class="w">nonjok ikan yang</span></div>
      <div class="t anton" style="top:716px;font-size:{HC[2]}px"><span class="y">numpang nama!</span></div>
      <div class="box" style="left:690px;top:1000px;width:300px;height:92px;transform:rotate(5deg);background:#fffdf4;box-shadow:4px 8px 0 rgba(0,0,0,.35)">
        <div class="flat ctr" style="top:14px;font-family:'Caveat',cursive;font-weight:700;font-size:60px;color:#1d1d1d">nebeng mulu!</div>
      </div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#137 gaya A: judul di atas gurita yang menonjok ikan kerapu (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="137B-gurita-nonjok-ikan-numpang-nama-laporan-kelompok">
      <div class="bg" style="background-image:url({BG['137B']});background-size:1404px 2496px;background-position:-324px -330px"></div>
      <div class="shade" style="top:0;height:500px;background:linear-gradient(to bottom, rgba(0,0,0,.35) 0%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1000px;height:920px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.7) 24%, rgba(0,0,0,.88) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA</div>
      <div class="box" style="left:44px;top:392px;width:560px;height:640px;transform:rotate(-4deg);background:#fdfcf6;box-shadow:10px 16px 0 rgba(0,0,0,.45);overflow:hidden">
        <div style="position:absolute;left:18px;top:18px;right:18px;bottom:18px;border:3px solid #333"></div>
        <div class="flat ctr" style="top:44px;font-size:60px;color:#111;letter-spacing:1px">LAPORAN KELOMPOK</div>
        <div class="mono ctr" style="top:124px;font-size:29px;font-weight:700">Tugas: berburu bareng</div>
        <div style="position:absolute;left:44px;top:176px;width:472px;height:3px;background:#333"></div>
        <div class="mono" style="left:44px;top:196px;font-size:28px;font-weight:700;color:#777">Anggota:</div>
        <div class="mono" style="left:44px;top:246px;font-size:37px;font-weight:700">1. Ikan biji nangka</div>
        <div class="mono" style="left:44px;top:312px;font-size:37px;font-weight:700">2. Gurita</div>
        <div class="mono" style="left:44px;top:378px;font-size:37px;font-weight:700">3. Kerapu</div>
        <svg viewBox="0 0 560 640" width="560" height="640" xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:0;top:0">
          <path d="M100 408 C150 396 200 412 252 400" fill="none" stroke="#d6262b" stroke-width="7" stroke-linecap="round"/>
        </svg>
        <div class="flat" style="left:50px;top:466px;font-size:62px;color:#d6262b;border:7px solid #d6262b;border-radius:10px;padding:8px 16px 12px;transform:rotate(-6deg);letter-spacing:2px;opacity:.92">NUMPANG NAMA</div>
        <img alt="gurita" src="{GURITA}" style="position:absolute;right:26px;top:300px;width:170px">
      </div>
      <div class="t anton" style="top:1106px;font-size:{HD[0]}px"><span class="w">Gurita ini</span></div>
      <div class="t anton" style="top:1282px;font-size:{HD[1]}px"><span class="w">nonjok ikan yang</span></div>
      <div class="t anton" style="top:1438px;font-size:{HD[2]}px"><span class="y">numpang nama!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#137 gaya B: halaman depan laporan kelompok, nama Kerapu dicoret dan dicap NUMPANG NAMA, di samping si kerapu (ilustrasi)</figcaption>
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
