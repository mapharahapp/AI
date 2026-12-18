"""Build the flyer-carousel storyboard for the Titik Heran #126/#127 Reels covers (1080x1920).
Same template as build.py (#120/#121): fonts and pictures are embedded as data URLs so the page exports anywhere.
Usage: python3 build-126-127.py && node render.js sampul-126-127.html png
(measure.js sampul-126-127.html prints headline widths; keep every line within 960 px.)
Backgrounds in src/ (made by prep126.py / prep127.py `sampul`): 126A = a real orange cat in a parcel box (Pixabay
5543222, its printed labels softened, moved down 520 px), 126B = the two cats on the gold display at home (H2, not moved), 127A =
the cabin row with standing, arguing passengers (H1, faces softened, moved down 200 px), 127B = durian sacks unloaded
from the hold (H3, moved down 260 px). The price tag (126B) and the baggage tag (127B) are drawn here, not by the AI,
and carry "rekonstruksi"; the baggage tag uses the city code JKT (all Jakarta airports), not an airport, and names no
airline."""
import base64
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sampul-126-127.html"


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
BG = {k: data(HERE / "src" / f"{k}.jpg", "image/jpeg") for k in ("126A", "126B", "127A", "127B")}

# a decorative barcode for the baggage tag (127B): random bars, not a real code
BARCODE = """<svg viewBox="0 0 522 90" width="100%" height="100%" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="6" height="90" fill="#151515"/><rect x="9" y="0" width="3" height="90" fill="#151515"/><rect x="15" y="0" width="9" height="90" fill="#151515"/><rect x="30" y="0" width="6" height="90" fill="#151515"/><rect x="39" y="0" width="6" height="90" fill="#151515"/><rect x="51" y="0" width="9" height="90" fill="#151515"/><rect x="66" y="0" width="9" height="90" fill="#151515"/><rect x="78" y="0" width="9" height="90" fill="#151515"/><rect x="96" y="0" width="3" height="90" fill="#151515"/><rect x="105" y="0" width="3" height="90" fill="#151515"/><rect x="111" y="0" width="9" height="90" fill="#151515"/><rect x="126" y="0" width="3" height="90" fill="#151515"/><rect x="135" y="0" width="9" height="90" fill="#151515"/><rect x="150" y="0" width="6" height="90" fill="#151515"/><rect x="162" y="0" width="9" height="90" fill="#151515"/><rect x="177" y="0" width="3" height="90" fill="#151515"/><rect x="189" y="0" width="3" height="90" fill="#151515"/><rect x="201" y="0" width="9" height="90" fill="#151515"/><rect x="213" y="0" width="9" height="90" fill="#151515"/><rect x="225" y="0" width="3" height="90" fill="#151515"/><rect x="237" y="0" width="3" height="90" fill="#151515"/><rect x="246" y="0" width="9" height="90" fill="#151515"/><rect x="258" y="0" width="9" height="90" fill="#151515"/><rect x="276" y="0" width="6" height="90" fill="#151515"/><rect x="291" y="0" width="3" height="90" fill="#151515"/><rect x="300" y="0" width="3" height="90" fill="#151515"/><rect x="306" y="0" width="3" height="90" fill="#151515"/><rect x="315" y="0" width="3" height="90" fill="#151515"/><rect x="327" y="0" width="9" height="90" fill="#151515"/><rect x="345" y="0" width="3" height="90" fill="#151515"/><rect x="357" y="0" width="3" height="90" fill="#151515"/><rect x="369" y="0" width="3" height="90" fill="#151515"/><rect x="381" y="0" width="3" height="90" fill="#151515"/><rect x="390" y="0" width="3" height="90" fill="#151515"/><rect x="399" y="0" width="6" height="90" fill="#151515"/><rect x="414" y="0" width="9" height="90" fill="#151515"/><rect x="429" y="0" width="9" height="90" fill="#151515"/><rect x="444" y="0" width="6" height="90" fill="#151515"/><rect x="453" y="0" width="3" height="90" fill="#151515"/><rect x="462" y="0" width="9" height="90" fill="#151515"/><rect x="474" y="0" width="3" height="90" fill="#151515"/><rect x="486" y="0" width="3" height="90" fill="#151515"/><rect x="495" y="0" width="9" height="90" fill="#151515"/><rect x="510" y="0" width="3" height="90" fill="#151515"/><rect x="516" y="0" width="3" height="90" fill="#151515"/></svg>"""


HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul Reels: Titik Heran #126 dan #127</title>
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
<h1>Sampul Reels Titik Heran #126 dan #127</h1>
<p class="note">Empat sampul 1080x1920 untuk Reels Sabtu 19 Des. Gaya A: judul besar kuning-putih di area gelap atas, di atas gambar dari videonya. Gaya B: benda dari ceritanya yang membawa hook, yaitu label harga kertas "500 PESO" bertulisan tangan dengan cap DIPECAT (#126) dan label bagasi "BKS → JKT · DURIAN · lebih dari 2 ton" dengan stiker "PENUMPANG MENOLAK" (#127). Label dibuat di sini sebagai rekonstruksi, bukan foto asli, dan tidak menyebut maskapai. Semua teks penting ada di area tengah 3:4 (y 240 sampai 1680) supaya tidak terpotong di grid profil. Gambar latar: foto Pixabay (126A) dan ilustrasi AI dari video yang sama.</p>
<div class="bar">
  <button id="all">Export all slides as PNG</button>
</div>
<div class="board">

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="126A-kardus-kucing-dipecat-gaya-judul">
      <div class="bg" style="background-image:url({BG['126A']})"></div>
      <div class="shade" style="top:0;height:1120px;background:linear-gradient(to bottom, rgba(0,0,0,.72) 0%, rgba(0,0,0,.58) 66%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">Nuevo León, Meksiko · Des 2026</div>
      <div class="t anton" style="top:316px;font-size:126px"><span class="w">Dipecat gara-gara</span></div>
      <div class="t anton" style="top:466px;font-size:140px"><span class="y">kardus bekas</span></div>
      <div class="t anton" style="top:632px;font-size:160px"><span class="y">buat kucing!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#126 gaya A: judul di atas kucing oranye dalam kardus (foto Pixabay)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="126B-kardus-kucing-dipecat-label-500-peso">
      <div class="bg" style="background-image:url({BG['126B']})"></div>
      <div class="shade" style="top:0;height:820px;background:linear-gradient(to bottom, rgba(0,0,0,.66) 0%, rgba(0,0,0,.5) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1150px;height:770px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.66) 30%, rgba(0,0,0,.8) 100%)"></div>
      <div style="position:absolute;left:226px;top:0;width:6px;height:512px;background:#c9a24a;transform:rotate(-1deg);transform-origin:top"></div>
      <div class="box" style="left:150px;top:272px;width:700px;height:430px;transform:rotate(-6deg);background:linear-gradient(135deg,#f3e3bd 0%,#e8d29f 55%,#f1dfb3 100%);
           clip-path:polygon(9% 0,100% 0,100% 100%,9% 100%,0 82%,0 18%);box-shadow:10px 16px 0 rgba(0,0,0,.45)">
        <div style="position:absolute;left:34px;top:190px;width:44px;height:44px;border-radius:50%;background:#3b2a12;box-shadow:inset 0 0 0 7px #d9b866"></div>
        <div class="flat" style="left:120px;top:30px;font-family:'Caveat',cursive;font-weight:700;font-size:92px;color:#1f2a6b">dijual:</div>
        <div class="flat" style="left:112px;top:128px;font-family:'Caveat',cursive;font-weight:700;font-size:168px;color:#1f2a6b;letter-spacing:2px">500 peso</div>
        <div class="mono" style="right:30px;top:388px;font-size:22px;font-weight:500;color:#7a6a45">rekonstruksi</div>
      </div>
      <div class="box" style="left:110px;top:618px;width:380px;height:150px;transform:rotate(-12deg);border:10px solid #d6221c;border-radius:18px;background:rgba(250,246,236,.86);box-shadow:3px 5px 0 rgba(0,0,0,.25)">
        <div class="flat ctr" style="top:14px;font-size:110px;color:#d6221c;letter-spacing:6px">DIPECAT</div>
      </div>
      <div class="t anton" style="top:1290px;font-size:112px"><span class="w">Dipecat gara-gara</span></div>
      <div class="t anton" style="top:1420px;font-size:118px"><span class="y">kardus bekas</span></div>
      <div class="t anton" style="top:1550px;font-size:120px"><span class="y">buat kucing!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#126 gaya B: label harga "500 peso" tulisan tangan + cap DIPECAT (rekonstruksi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="127A-durian-2-ton-mogok-terbang-gaya-judul">
      <div class="bg" style="background-image:url({BG['127A']})"></div>
      <div class="shade" style="top:0;height:1100px;background:linear-gradient(to bottom, rgba(0,0,0,.72) 0%, rgba(0,0,0,.58) 66%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">Bengkulu → Jakarta · 2018</div>
      <div class="t anton" style="top:316px;font-size:124px"><span class="w">Penumpang mogok</span></div>
      <div class="t anton" style="top:462px;font-size:124px"><span class="w">terbang gara-gara</span></div>
      <div class="t anton" style="top:610px;font-size:160px"><span class="y">2 ton durian!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#127 gaya A: judul di atas penumpang yang ribut di lorong kabin</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="127B-durian-2-ton-mogok-terbang-label-bagasi">
      <div class="bg" style="background-image:url({BG['127B']})"></div>
      <div class="shade" style="top:0;height:1420px;background:linear-gradient(to bottom, rgba(0,0,0,.72) 0%, rgba(0,0,0,.6) 76%, rgba(0,0,0,0) 100%)"></div>
      <div style="position:absolute;left:250px;top:0;width:8px;height:320px;background:#d42a1f;transform:rotate(-4deg);transform-origin:top"></div>
      <div class="box" style="left:170px;top:276px;width:740px;height:560px;transform:rotate(-4deg);background:#fbfbf7;border-radius:14px;box-shadow:10px 16px 0 rgba(0,0,0,.45)">
        <div style="position:absolute;left:0;top:0;width:740px;height:84px;background:#1d3557;border-radius:14px 14px 0 0"></div>
        <div style="position:absolute;left:66px;top:22px;width:40px;height:40px;border-radius:50%;background:#fbfbf7;box-shadow:inset 0 0 0 6px #9aa5b5"></div>
        <div class="mono" style="left:130px;top:20px;font-size:36px;font-weight:700;color:#fff;letter-spacing:6px">LABEL BAGASI</div>
        <div class="flat ctr" style="top:104px;font-size:160px;color:#151515;letter-spacing:4px">BKS → JKT</div>
        <div class="mono" style="left:44px;top:296px;font-size:40px;font-weight:700">ISI: DURIAN</div>
        <div class="mono" style="left:44px;top:350px;font-size:34px;font-weight:700"><span style="background:#f8d100;padding:0 8px">LEBIH DARI 2 TON</span></div>
        <div class="box" style="left:44px;top:420px;width:420px;height:80px">{BARCODE}</div>
        <div class="mono" style="left:44px;top:512px;font-size:22px;font-weight:500;color:#888">rekonstruksi</div>
      </div>
      <div class="box" style="left:600px;top:700px;width:330px;height:170px;transform:rotate(8deg);background:#ff8a00;border-radius:22px;box-shadow:4px 8px 0 rgba(0,0,0,.35)">
        <div class="flat ctr" style="top:18px;font-size:64px;color:#111">PENUMPANG</div>
        <div class="flat ctr" style="top:88px;font-size:64px;color:#111">MENOLAK!</div>
      </div>
      <div class="t anton" style="top:930px;font-size:124px"><span class="w">Penumpang mogok</span></div>
      <div class="t anton" style="top:1076px;font-size:124px"><span class="w">terbang gara-gara</span></div>
      <div class="t anton" style="top:1224px;font-size:160px"><span class="y">2 ton durian!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#127 gaya B: label bagasi "BKS → JKT · DURIAN · lebih dari 2 ton" + stiker PENUMPANG MENOLAK (rekonstruksi)</figcaption>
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
