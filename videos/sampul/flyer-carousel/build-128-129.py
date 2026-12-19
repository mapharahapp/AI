"""Build the flyer-carousel storyboard for the Titik Heran #128/#129 Reels covers (1080x1920).
Same template as build.py (#120/#121): fonts and pictures are embedded as data URLs so the page exports anywhere.
Usage: python3 build-128-129.py && node render.js sampul-128-129.html png
(measure.js sampul-128-129.html prints headline widths; keep every line within 960 px.)
Backgrounds in src/ (made by prep128.py / prep129.py `sampul`): 128A = THE GRANNY's back to the golden stage (H6, moved
down 160 px), 128B = her hands coding beside the red glasses and the doll sketch (H3), 129A = the 1944 notice board with
the villagers from behind (H1c, a cheek softened, moved down 120 px), 129B = the ledger and the oil lamp from above (H3b,
the writing softened). seal129.png is the 隣組 seal of skema129.py (PIL, IPAGothic), so the page needs no CJK font.
The conference pass (128B) and the coupon (129B) are drawn here, not by the AI, and carry "rekonstruksi"; the pass has
no Apple logo or WWDC text, and no face: its photo box holds a plain silhouette of a silver bob seen from behind."""
import base64
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sampul-128-129.html"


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
NG_A, NG_B = 112, 112  # "ngalahin anak muda!" sized to stay within 960 px (measure.js)
BG = {k: data(HERE / "src" / f"{k}.jpg", "image/jpeg") for k in ("128A", "128B", "129A", "129B")}
SEAL = data(HERE / "src" / "seal129.png", "image/png")

HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul Reels: Titik Heran #128 dan #129</title>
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
  .flat {{ font-family: 'Anton', Impact, sans-serif; position: absolute; white-space: nowrap; line-height: 1; }}
</style>
</head>
<body>
<h1>Sampul Reels Titik Heran #128 dan #129</h1>
<p class="note">Empat sampul 1080x1920 untuk Reels Minggu 20 Des. Gaya A: judul besar kuning-putih di area gelap atas, di atas gambar dari videonya. Gaya B: benda dari ceritanya yang membawa hook, yaitu kartu peserta konferensi "DEVELOPER · umur 81" dengan stiker emas "TERTUA DI DUNIA" (#128) dan kupon jatah 1944 bercap merah 隣組 (tonarigumi) yang ditimpa notifikasi "Grup RT 05" (#129). Kartu dan kupon dibuat di sini sebagai rekonstruksi, bukan benda asli; tidak ada logo Apple, tulisan WWDC, atau wajah. Semua teks penting ada di area tengah 3:4 (y 240 sampai 1680) supaya tidak terpotong di grid profil. Gambar latar: ilustrasi AI dari video yang sama.</p>
<div class="bar">
  <button id="all">Export all slides as PNG</button>
</div>
<div class="board">

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="128A-nenek-81-tahun-game-hp-gaya-judul">
      <div class="bg" style="background-image:url({BG['128A']})"></div>
      <div class="shade" style="top:0;height:1060px;background:linear-gradient(to bottom, rgba(0,0,0,.74) 0%, rgba(0,0,0,.6) 66%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">Tokyo, Jepang · 2017</div>
      <div class="t anton" style="top:316px;font-size:140px"><span class="w">Nenek 81 tahun</span></div>
      <div class="t anton" style="top:478px;font-size:150px"><span class="y">bikin game HP</span></div>
      <div class="t anton" style="top:650px;font-size:{NG_A}px"><span class="y">ngalahin anak muda!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#128 gaya A: judul di atas nenek (dari belakang) di depan panggung keemasan (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="128B-nenek-81-tahun-game-hp-kartu-developer">
      <div class="bg" style="background-image:url({BG['128B']})"></div>
      <div class="shade" style="top:0;height:1000px;background:linear-gradient(to bottom, rgba(0,0,0,.62) 0%, rgba(0,0,0,.42) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1080px;height:840px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.68) 26%, rgba(0,0,0,.82) 100%)"></div>
      <div style="position:absolute;left:470px;top:0;width:34px;height:330px;background:#c8102e;transform:rotate(-14deg);transform-origin:top"></div>
      <div style="position:absolute;left:576px;top:0;width:34px;height:330px;background:#c8102e;transform:rotate(10deg);transform-origin:top"></div>
      <div class="box" style="left:160px;top:300px;width:760px;height:600px;transform:rotate(-4deg);background:#fbfbf7;border-radius:24px;box-shadow:10px 16px 0 rgba(0,0,0,.45)">
        <div style="position:absolute;left:0;top:0;width:760px;height:120px;background:#1d3557;border-radius:24px 24px 0 0"></div>
        <div style="position:absolute;left:320px;top:22px;width:120px;height:26px;border-radius:13px;background:#fbfbf7"></div>
        <div class="mono ctr" style="top:62px;font-size:32px;font-weight:700;color:#fff;letter-spacing:6px">PESERTA KONFERENSI</div>
        <div style="position:absolute;left:44px;top:160px;width:210px;height:250px;background:#dfe5ee;border-radius:10px;overflow:hidden">
          <svg viewBox="0 0 210 250" width="210" height="250" xmlns="http://www.w3.org/2000/svg">
            <path d="M18 250 C22 196 52 176 105 176 C158 176 188 196 192 250 Z" fill="#b9a3d6"/>
            <path d="M52 120 C48 62 74 34 105 34 C136 34 162 62 158 120 C160 150 150 168 132 172 L78 172 C60 168 50 150 52 120 Z" fill="#c9ccd2"/>
            <path d="M60 116 C58 70 80 46 105 46 C130 46 152 70 150 116" fill="none" stroke="#a9adb5" stroke-width="5"/>
            <rect x="62" y="40" width="38" height="18" rx="7" fill="none" stroke="#c8102e" stroke-width="5"/><rect x="110" y="40" width="38" height="18" rx="7" fill="none" stroke="#c8102e" stroke-width="5"/><path d="M100 48 L110 48" stroke="#c8102e" stroke-width="4"/>
          </svg>
        </div>
        <div class="flat" style="left:282px;top:166px;font-size:100px;color:#151515;letter-spacing:2px">DEVELOPER</div>
        <div class="mono" style="left:286px;top:296px;font-size:36px;font-weight:700">UMUR: <span style="background:#f8d100;padding:0 8px">81 TAHUN</span></div>
        <div class="mono" style="left:286px;top:350px;font-size:32px;font-weight:700">GAME: HINADAN (2017)</div>
        <div class="mono" style="left:44px;top:446px;font-size:32px;font-weight:700">ASAL: TOKYO, JEPANG</div>
        <div class="mono" style="left:44px;top:552px;font-size:22px;font-weight:500;color:#888">rekonstruksi</div>
      </div>
      <div class="box" style="left:640px;top:690px;width:290px;height:290px;transform:rotate(10deg);border-radius:50%;background:radial-gradient(circle at 38% 32%, #ffe58a 0%, #f2c230 45%, #c9921a 100%);box-shadow:4px 8px 0 rgba(0,0,0,.35), inset 0 0 0 12px #b07c10, inset 0 0 0 20px #ffd75a">
        <div class="flat ctr" style="top:52px;font-size:34px;color:#5a3608;letter-spacing:3px">DEVELOPER</div>
        <div class="flat ctr" style="top:96px;font-size:84px;color:#5a3608">TERTUA</div>
        <div class="flat ctr" style="top:192px;font-size:40px;color:#5a3608;letter-spacing:2px">DI DUNIA</div>
      </div>
      <div class="t anton" style="top:1230px;font-size:124px"><span class="w">Nenek 81 tahun</span></div>
      <div class="t anton" style="top:1372px;font-size:132px"><span class="y">bikin game HP</span></div>
      <div class="t anton" style="top:1522px;font-size:{NG_B}px"><span class="y">ngalahin anak muda!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#128 gaya B: kartu peserta "DEVELOPER · umur 81" + stiker emas TERTUA DI DUNIA (rekonstruksi, tanpa logo, tanpa wajah)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="129A-pak-rt-warisan-tentara-jepang-gaya-judul">
      <div class="bg" style="background-image:url({BG['129A']})"></div>
      <div class="shade" style="top:0;height:1080px;background:linear-gradient(to bottom, rgba(0,0,0,.74) 0%, rgba(0,0,0,.6) 66%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">Jawa · 1944</div>
      <div class="t anton" style="top:316px;font-size:132px"><span class="w">Pak RT ternyata</span></div>
      <div class="t anton" style="top:470px;font-size:140px"><span class="y">warisan tentara</span></div>
      <div class="t anton" style="top:634px;font-size:170px"><span class="y">Jepang!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#129 gaya A: judul di atas warga 1944 (dari belakang) di papan pengumuman (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="129B-pak-rt-warisan-tentara-jepang-kupon-tonarigumi">
      <div class="bg" style="background-image:url({BG['129B']})"></div>
      <div class="shade" style="top:0;height:1000px;background:linear-gradient(to bottom, rgba(0,0,0,.5) 0%, rgba(0,0,0,.35) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1080px;height:840px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.68) 26%, rgba(0,0,0,.84) 100%)"></div>
      <div class="box" style="left:140px;top:296px;width:780px;height:470px;transform:rotate(-5deg);background:linear-gradient(135deg,#f1e4c2 0%,#e3d09f 60%,#efdeb5 100%);border-left:14px dashed #c9b27a;box-shadow:10px 16px 0 rgba(0,0,0,.45)">
        <div class="mono" style="left:40px;top:34px;font-size:32px;font-weight:700;color:#3a2f22;letter-spacing:3px">TONARIGUMI · JAWA 1944</div>
        <div class="flat" style="left:38px;top:96px;font-size:136px;color:#2b241b;letter-spacing:2px">KUPON</div>
        <div class="flat" style="left:40px;top:236px;font-size:96px;color:#2b241b;letter-spacing:2px">JATAH</div>
        <div class="mono" style="left:40px;top:358px;font-size:34px;font-weight:700;color:#3a2f22">Kelompok No. 05</div>
        <div class="mono" style="left:40px;top:414px;font-size:22px;font-weight:500;color:#7a6a45">rekonstruksi</div>
        <img src="{SEAL}" style="position:absolute;left:420px;top:44px;width:340px;height:340px;opacity:.92">
      </div>
      <div class="box" style="left:320px;top:806px;width:620px;height:236px;transform:rotate(4deg);background:#ece5dd;border-radius:26px;box-shadow:6px 10px 0 rgba(0,0,0,.4)">
        <div style="position:absolute;left:0;top:0;width:620px;height:92px;background:#128060;border-radius:26px 26px 0 0"></div>
        <div style="position:absolute;left:22px;top:16px;width:60px;height:60px;border-radius:50%;background:#c8e6d6;color:#128060;font:800 24px 'Inter XB',sans-serif;display:flex;align-items:center;justify-content:center">RT</div>
        <div class="flat" style="left:100px;top:20px;font-family:'Inter XB',sans-serif;font-size:44px;color:#fff">Grup RT 05</div>
        <div style="position:absolute;left:22px;top:112px;width:470px;height:100px;background:#d6f6c8;border-radius:18px"></div>
        <div class="flat" style="left:44px;top:128px;font-family:'Inter XB',sans-serif;font-size:32px;color:#1e2422">Bapak/Ibu, iuran</div>
        <div class="flat" style="left:44px;top:168px;font-family:'Inter XB',sans-serif;font-size:32px;color:#1e2422">bulan ini ya</div>
        <div style="position:absolute;left:478px;top:-34px;width:126px;height:74px;border-radius:37px;background:#e2322c;border:5px solid #fff;color:#fff;font:800 40px 'Inter XB',sans-serif;display:flex;align-items:center;justify-content:center">99+</div>
      </div>
      <div class="t anton" style="top:1226px;font-size:124px"><span class="w">Pak RT ternyata</span></div>
      <div class="t anton" style="top:1368px;font-size:132px"><span class="y">warisan tentara</span></div>
      <div class="t anton" style="top:1514px;font-size:144px"><span class="y">Jepang!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#129 gaya B: kupon jatah 1944 bercap 隣組 (tonarigumi) + notifikasi "Grup RT 05" (rekonstruksi)</figcaption>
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
