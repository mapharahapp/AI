"""Build the flyer-carousel storyboard for the Titik Heran #120/#121 Reels covers (1080x1920).
Fonts and pictures are embedded as data URLs so the page exports anywhere.
Usage: python3 build.py && node render.js sampul-120-121.html png   (Playwright renders each .slide to a 1080x1920 PNG;
measure.js prints headline widths so lines can be sized to stay within 960 px). Fonts: Anton, Caveat, IBM Plex Mono (SIL OFL)."""
import base64
import random
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sampul-120-121.html"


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
BG = {k: data(HERE / "src" / f"{k}.jpg", "image/jpeg") for k in ("120A", "120B", "121A", "121B")}

# torn school paper for the teacher's note (120B): paper with ruled lines, a red margin, a ragged bottom edge
random.seed(7)
pts = [(0, 0), (860, 0), (860, 300)]
x = 860
while x > 0:
    x = max(0, x - random.randint(18, 34))
    pts.append((x, 300 + random.randint(-14, 14)))
poly = " ".join(f"{a},{b}" for a, b in pts)
shadow = " ".join(f"{a + 10},{b + 14}" for a, b in pts)
lines = "".join(f'<line x1="0" y1="{y}" x2="860" y2="{y}" stroke="#9db4cf" stroke-width="2"/>' for y in range(78, 300, 54))
NOTE_SVG = f"""<svg viewBox="-10 -10 890 340" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
<polygon points="{shadow}" fill="rgba(0,0,0,.45)"/>
<polygon points="{poly}" fill="#f6efdf"/>
<clipPath id="pc"><polygon points="{poly}"/></clipPath>
<g clip-path="url(#pc)">{lines}<line x1="96" y1="0" x2="96" y2="330" stroke="#e39a9a" stroke-width="3"/></g>
</svg>"""
UNDERLINE = """<svg viewBox="0 0 400 40" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
<path d="M6 26 C 90 12, 190 30, 290 16 S 380 18, 394 10" fill="none" stroke="#c4102b" stroke-width="7" stroke-linecap="round"/>
<path d="M30 34 C 120 24, 230 38, 360 24" fill="none" stroke="#c4102b" stroke-width="4" stroke-linecap="round"/>
</svg>"""

# decorative barcode for the specimen label (121B)
random.seed(3)
bx, bars = 0, []
while bx < 300:
    w = random.choice((3, 3, 5, 7))
    bars.append(f'<rect x="{bx}" y="0" width="{w}" height="70" fill="#111"/>')
    bx += w + random.choice((3, 4, 6))
BARCODE = f'<svg viewBox="0 0 306 70" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">{"".join(bars)}</svg>'

HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul Reels: Titik Heran #120 dan #121</title>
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
  .head {{ font-size: 140px; }}
  .handle {{ font-family: 'Inter XB', system-ui, sans-serif; font-size: 42px; color: #fff;
             text-shadow: 0 2px 8px rgba(0,0,0,.7); }}
  .box {{ position: absolute; }}
  .box > svg, .box > div > svg {{ display: block; }}
  .ink {{ font-family: 'Caveat', cursive; font-weight: 700; color: #c4102b; position: absolute; white-space: nowrap; }}
  .mono {{ font-family: 'Plex Mono', ui-monospace, monospace; position: absolute; white-space: nowrap; color: #111; }}
</style>
</head>
<body>
<h1>Sampul Reels Titik Heran #120 dan #121 (tes skill flyer-carousel)</h1>
<p class="note">Empat sampul 1080x1920 untuk Reels Rabu 16 Des. Gaya A meniru sampul Canva yang sudah dipakai (judul dua baris kuning-putih di area gelap atas). Gaya B memakai benda dari ceritanya: sobekan kertas dengan komentar guru bertinta merah untuk #120, dan label spesimen biopsi untuk #121. Semua teks penting ada di area tengah 3:4 (y 240 sampai 1680) supaya tidak terpotong di grid profil.</p>
<div class="bar">
  <button id="all">Export all slides as PNG</button>
</div>
<div class="board">

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="120A-rapor-konyol-gaya-canva">
      <div class="bg" style="background-image:url({BG['120A']})"></div>
      <div class="shade" style="top:0;height:800px;background:linear-gradient(to bottom, rgba(0,0,0,.35) 0%, rgba(0,0,0,.3) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">Rapor sekolah, 1949</div>
      <div class="t anton" style="top:312px;font-size:112px"><span class="w">Kata guru: </span><span class="y">Konyol!</span></div>
      <div class="t anton" style="top:441px;font-size:112px"><span class="w">Malah </span><span class="y">menang Nobel</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#120 gaya A: seperti sampul Canva</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="120B-rapor-konyol-tinta-merah">
      <div class="bg" style="background-image:url({BG['120B']})"></div>
      <div class="shade" style="top:0;height:1100px;background:linear-gradient(to bottom, rgba(0,0,0,.62) 0%, rgba(0,0,0,.5) 55%, rgba(0,0,0,0) 100%)"></div>
      <div class="box" style="left:100px;top:272px;width:880px;height:340px;transform:rotate(-3deg)">
        <div style="position:absolute;left:0;top:0;width:880px;height:340px">{NOTE_SVG}</div>
        <div class="ink" style="left:128px;top:26px;font-size:92px">Jadi ilmuwan?</div>
        <div class="ink" style="left:150px;top:118px;font-size:138px">Konyol!</div>
        <div class="box" style="left:140px;top:262px;width:420px;height:42px">{UNDERLINE}</div>
        <div class="ink" style="left:560px;top:236px;font-size:40px;color:#7a2a2a">rapor biologi, 1949</div>
      </div>
      <div class="t anton" style="top:664px;font-size:112px"><span class="w">Malah </span><span class="y">menang Nobel</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#120 gaya B: komentar guru bertinta merah</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="121A-dokter-ngerok-gaya-canva">
      <div class="bg" style="background-image:url({BG['121A']})"></div>
      <div class="shade" style="top:0;height:820px;background:linear-gradient(to bottom, rgba(0,0,0,.3) 0%, rgba(0,0,0,.3) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">FK UNS Solo</div>
      <div class="t anton" style="top:310px;font-size:132px"><span class="w">Dokter </span><span class="y">ngerokin</span></div>
      <div class="t anton" style="top:462px;font-size:132px"><span class="w">Lengannya </span><span class="y">sendiri</span></div>
      <div class="t handle" style="top:628px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#121 gaya A: seperti sampul Canva</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="121B-dokter-ngerok-label-biopsi">
      <div class="bg" style="background-image:url({BG['121B']})"></div>
      <div class="shade" style="top:0;height:700px;background:linear-gradient(to bottom, rgba(0,0,0,.7) 0%, rgba(0,0,0,.45) 60%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1080px;height:840px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.72) 45%, rgba(0,0,0,.82) 100%)"></div>
      <div class="box" style="left:150px;top:250px;width:780px;height:300px;transform:rotate(-4deg);background:#fbfbf8;border-radius:18px;box-shadow:10px 16px 0 rgba(0,0,0,.45)">
        <div style="position:absolute;left:0;top:0;width:780px;height:74px;background:#c4102b;border-radius:18px 18px 0 0"></div>
        <div class="mono" style="left:36px;top:12px;font-size:40px;font-weight:700;color:#fff;letter-spacing:2px">SPESIMEN BIOPSI</div>
        <div class="mono" style="left:36px;top:98px;font-size:33px;font-weight:500">Kulit lengan atas penelitinya</div>
        <div class="mono" style="left:36px;top:144px;font-size:33px;font-weight:500">Dikerok koin + minyak kelapa</div>
        <div class="mono" style="left:36px;top:190px;font-size:33px;font-weight:500">Diambil 1 jam kemudian, 8 mm</div>
        <div class="mono" style="left:36px;top:246px;font-size:26px;font-weight:700;color:#555">FK UNS SOLO · SEPT 2004</div>
        <div class="box" style="left:520px;top:236px;width:220px;height:46px">{BARCODE}</div>
      </div>
      <div class="t anton" style="top:1290px;font-size:132px"><span class="w">Dokter </span><span class="y">ngerokin</span></div>
      <div class="t anton" style="top:1442px;font-size:132px"><span class="w">lengannya </span><span class="y">sendiri</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#121 gaya B: label spesimen biopsi</figcaption>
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
