"""Build the flyer-carousel storyboard for the Titik Heran #124/#125 Reels covers (1080x1920).
Same template as build.py (#120/#121): fonts and pictures are embedded as data URLs so the page exports anywhere.
Usage: python3 build-122-123.py && node render.js sampul-122-123.html png
(measure.js sampul-122-123.html prints headline widths; keep every line within 960 px.)
Backgrounds in src/: 124A = the cashier's hand slides the gum over the red laser window (H5c), 124B = the gum pack on
the 1974 counter (H4, moved down 260 px), 125A = the crowd pressing on the railings at the mall doors (H2), 125B = the
night queue on folding stools (H1, faces softened, moved down 200 px). All four are Higgsfield illustrations made for
these videos. The receipt (124B) and the queue ticket (125B) are drawn here, not by the AI, and carry "rekonstruksi"."""
import base64
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sampul-124-125.html"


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
BG = {k: data(HERE / "src" / f"{k}.jpg", "image/jpeg") for k in ("124A", "124B", "125A", "125B")}

# a decorative barcode for the receipt (124B): random bars, not a real code
BARCODE = """<svg viewBox="0 0 522 90" width="100%" height="100%" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="6" height="90" fill="#151515"/><rect x="9" y="0" width="3" height="90" fill="#151515"/><rect x="15" y="0" width="9" height="90" fill="#151515"/><rect x="30" y="0" width="6" height="90" fill="#151515"/><rect x="39" y="0" width="6" height="90" fill="#151515"/><rect x="51" y="0" width="9" height="90" fill="#151515"/><rect x="66" y="0" width="9" height="90" fill="#151515"/><rect x="78" y="0" width="9" height="90" fill="#151515"/><rect x="96" y="0" width="3" height="90" fill="#151515"/><rect x="105" y="0" width="3" height="90" fill="#151515"/><rect x="111" y="0" width="9" height="90" fill="#151515"/><rect x="126" y="0" width="3" height="90" fill="#151515"/><rect x="135" y="0" width="9" height="90" fill="#151515"/><rect x="150" y="0" width="6" height="90" fill="#151515"/><rect x="162" y="0" width="9" height="90" fill="#151515"/><rect x="177" y="0" width="3" height="90" fill="#151515"/><rect x="189" y="0" width="3" height="90" fill="#151515"/><rect x="201" y="0" width="9" height="90" fill="#151515"/><rect x="213" y="0" width="9" height="90" fill="#151515"/><rect x="225" y="0" width="3" height="90" fill="#151515"/><rect x="237" y="0" width="3" height="90" fill="#151515"/><rect x="246" y="0" width="9" height="90" fill="#151515"/><rect x="258" y="0" width="9" height="90" fill="#151515"/><rect x="276" y="0" width="6" height="90" fill="#151515"/><rect x="291" y="0" width="3" height="90" fill="#151515"/><rect x="300" y="0" width="3" height="90" fill="#151515"/><rect x="306" y="0" width="3" height="90" fill="#151515"/><rect x="315" y="0" width="3" height="90" fill="#151515"/><rect x="327" y="0" width="9" height="90" fill="#151515"/><rect x="345" y="0" width="3" height="90" fill="#151515"/><rect x="357" y="0" width="3" height="90" fill="#151515"/><rect x="369" y="0" width="3" height="90" fill="#151515"/><rect x="381" y="0" width="3" height="90" fill="#151515"/><rect x="390" y="0" width="3" height="90" fill="#151515"/><rect x="399" y="0" width="6" height="90" fill="#151515"/><rect x="414" y="0" width="9" height="90" fill="#151515"/><rect x="429" y="0" width="9" height="90" fill="#151515"/><rect x="444" y="0" width="6" height="90" fill="#151515"/><rect x="453" y="0" width="3" height="90" fill="#151515"/><rect x="462" y="0" width="9" height="90" fill="#151515"/><rect x="474" y="0" width="3" height="90" fill="#151515"/><rect x="486" y="0" width="3" height="90" fill="#151515"/><rect x="495" y="0" width="9" height="90" fill="#151515"/><rect x="510" y="0" width="3" height="90" fill="#151515"/><rect x="516" y="0" width="3" height="90" fill="#151515"/></svg>"""


HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul Reels: Titik Heran #124 dan #125</title>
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
<h1>Sampul Reels Titik Heran #124 dan #125</h1>
<p class="note">Empat sampul 1080x1920 untuk Reels Jumat 18 Des. Gaya A: judul besar kuning-putih di area gelap atas, di atas gambar dari videonya. Gaya B: benda dari ceritanya yang membawa hook, yaitu struk belanja 26 Juni 1974 berisi satu barang, permen karet Juicy Fruit 67 sen (#124), dan kertas nomor antrean 1001 yang kehabisan kuota 1.000 (#125). Struk dan kertas antrean dibuat di sini sebagai rekonstruksi, bukan foto asli. Semua teks penting ada di area tengah 3:4 (y 240 sampai 1680) supaya tidak terpotong di grid profil. Gambar latar: ilustrasi AI dari video yang sama.</p>
<div class="bar">
  <button id="all">Export all slides as PNG</button>
</div>
<div class="board">

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="124A-scan-pertama-permen-karet-gaya-judul">
      <div class="bg" style="background-image:url({BG['124A']})"></div>
      <div class="shade" style="top:0;height:1050px;background:linear-gradient(to bottom, rgba(0,0,0,.7) 0%, rgba(0,0,0,.55) 66%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">Troy, Ohio · 26 Juni 1974</div>
      <div class="t anton" style="top:316px;font-size:132px"><span class="w">Barang pertama</span></div>
      <div class="t anton" style="top:466px;font-size:132px"><span class="w">yang di-scan:</span></div>
      <div class="t anton" style="top:616px;font-size:160px"><span class="y">permen karet!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#124 gaya A: judul di atas laser kasir dan bungkus permen</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="124B-scan-pertama-permen-karet-struk-1974">
      <div class="bg" style="background-image:url({BG['124B']})"></div>
      <div class="shade" style="top:0;height:1260px;background:linear-gradient(to bottom, rgba(0,0,0,.7) 0%, rgba(0,0,0,.6) 74%, rgba(0,0,0,0) 100%)"></div>
      <div class="box" style="left:230px;top:268px;width:620px;height:600px;transform:rotate(-3deg);background:#fbf8ef;box-shadow:10px 16px 0 rgba(0,0,0,.45);
           clip-path:polygon(0 2%,5% 0,10% 2%,15% 0,20% 2%,25% 0,30% 2%,35% 0,40% 2%,45% 0,50% 2%,55% 0,60% 2%,65% 0,70% 2%,75% 0,80% 2%,85% 0,90% 2%,95% 0,100% 2%,100% 98%,95% 100%,90% 98%,85% 100%,80% 98%,75% 100%,70% 98%,65% 100%,60% 98%,55% 100%,50% 98%,45% 100%,40% 98%,35% 100%,30% 98%,25% 100%,20% 98%,15% 100%,10% 98%,5% 100%,0 98%)">
        <div class="mono ctr" style="top:34px;font-size:40px;font-weight:700;letter-spacing:2px">MARSH SUPERMARKET</div>
        <div class="mono ctr" style="top:88px;font-size:30px;font-weight:500">TROY, OHIO</div>
        <div class="mono ctr" style="top:130px;font-size:30px;font-weight:500">26-06-1974 &nbsp; 08:01</div>
        <div class="mono ctr" style="top:176px;font-size:30px;font-weight:500;color:#777">--------------------------</div>
        <div class="mono" style="left:44px;top:216px;font-size:33px;font-weight:700">JUICY FRUIT 10 PK</div>
        <div class="mono" style="right:44px;top:216px;font-size:33px;font-weight:700">0.67</div>
        <div class="mono ctr" style="top:262px;font-size:30px;font-weight:500;color:#777">--------------------------</div>
        <div class="mono" style="left:44px;top:304px;font-size:38px;font-weight:700">TOTAL</div>
        <div class="mono" style="right:44px;top:304px;font-size:38px;font-weight:700;background:#f8d100;padding:0 8px">0.67</div>
        <div class="box" style="left:50px;top:384px;width:520px;height:90px">{BARCODE}</div>
        <div class="mono ctr" style="top:486px;font-size:26px;font-weight:500;letter-spacing:6px">BARANG KE-1</div>
        <div class="mono ctr" style="top:536px;font-size:22px;font-weight:500;color:#888">rekonstruksi</div>
      </div>
      <div class="t anton" style="top:900px;font-size:124px"><span class="w">Barang pertama</span></div>
      <div class="t anton" style="top:1044px;font-size:124px"><span class="w">yang di-scan:</span></div>
      <div class="t anton" style="top:1188px;font-size:160px"><span class="y">permen karet!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#124 gaya B: struk belanja 26 Juni 1974 (rekonstruksi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="125A-antre-blackberry-gaya-judul">
      <div class="bg" style="background-image:url({BG['125A']})"></div>
      <div class="shade" style="top:0;height:1050px;background:linear-gradient(to bottom, rgba(0,0,0,.72) 0%, rgba(0,0,0,.58) 66%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">Pacific Place, Jakarta · 2011</div>
      <div class="t anton" style="top:316px;font-size:132px"><span class="w">Antre BlackBerry</span></div>
      <div class="t anton" style="top:474px;font-size:132px"><span class="y">sampai 90 orang</span></div>
      <div class="t anton" style="top:632px;font-size:160px"><span class="y">pingsan!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#125 gaya A: judul di atas kerumunan di pintu mal</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="125B-antre-blackberry-nomor-antrean-1001">
      <div class="bg" style="background-image:url({BG['125B']})"></div>
      <div class="shade" style="top:0;height:1300px;background:linear-gradient(to bottom, rgba(0,0,0,.72) 0%, rgba(0,0,0,.6) 74%, rgba(0,0,0,0) 100%)"></div>
      <div class="box" style="left:180px;top:272px;width:720px;height:560px;transform:rotate(-3deg);background:linear-gradient(135deg,#f6f1e4 0%,#e9e2d0 38%,#f7f3e8 52%,#e4dcc8 100%);border-radius:10px;box-shadow:10px 16px 0 rgba(0,0,0,.45)">
        <div style="position:absolute;left:0;top:0;width:720px;height:86px;background:#1d1d1f;border-radius:10px 10px 0 0"></div>
        <div class="mono ctr" style="top:20px;font-size:38px;font-weight:700;color:#fff;letter-spacing:4px">NOMOR ANTREAN</div>
        <div class="flat" style="left:44px;top:104px;font-size:240px;color:#1d1d1f;letter-spacing:8px">1001</div>
        <div class="mono" style="left:150px;top:384px;font-size:30px;font-weight:700">PROMO BLACKBERRY</div><div class="mono" style="left:150px;top:426px;font-size:30px;font-weight:700">SETENGAH HARGA</div>
        <div class="mono" style="left:150px;top:474px;font-size:27px;font-weight:500">kuota: 1.000 pembeli pertama</div>
        <div class="mono" style="right:24px;top:520px;font-size:20px;font-weight:500;color:#888">rekonstruksi</div>
        <div class="box" style="left:-50px;top:360px;width:190px;height:190px;border-radius:50%;background:#f8d100;transform:rotate(-12deg);box-shadow:4px 8px 0 rgba(0,0,0,.35)">
          <div class="flat ctr" style="top:32px;font-size:52px;color:#111">DISKON</div>
          <div class="flat ctr" style="top:90px;font-size:68px;color:#d0271f">50%</div>
        </div>
        <div class="box" style="left:420px;top:150px;width:300px;height:132px;transform:rotate(-12deg);border:10px solid #d6221c;border-radius:18px;background:rgba(250,246,236,.88);box-shadow:3px 5px 0 rgba(0,0,0,.25)">
          <div class="flat ctr" style="top:6px;font-size:100px;color:#d6221c;letter-spacing:8px">HABIS</div>
        </div>
      </div>
      <div class="t anton" style="top:900px;font-size:132px"><span class="w">Antre BlackBerry</span></div>
      <div class="t anton" style="top:1058px;font-size:132px"><span class="y">sampai 90 orang</span></div>
      <div class="t anton" style="top:1216px;font-size:160px"><span class="y">pingsan!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#125 gaya B: kertas nomor antrean 1001 yang kehabisan kuota (rekonstruksi)</figcaption>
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
