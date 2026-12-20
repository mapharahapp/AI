"""Build the flyer-carousel storyboard for the Titik Heran #130/#131 Reels covers (1080x1920).
Same template as build.py (#120/#121): fonts and pictures are embedded as data URLs so the page exports anywhere.
Usage: python3 build-130-131.py && node render.js sampul-130-131.html png
(measure.js sampul-130-131.html prints headline widths; keep every line within 960 px.)
Backgrounds in src/ (made by prep130.py / prep131.py `sampul`): 130A = the orca's fin in the moonlit sea with the tuna
below (H3, moved down 250 px), 130B = the tag on the sunrise beach (H4), 131A = the terrace bulb and its swarm of laron
(H1, moved down 420 px), 131B = the next morning's shed wings on the tiles round the basin (H4).
The tag's data card (130B) is drawn here, not by the AI, and carries "rekonstruksi": its numbers are the paper's
(18,4 -> 32,4 °C in 20 s, 11 days, 77 feeding events; Rudd et al. 2024), the line's shape is schematic, the red stamp
says "DIDUGA ORCA" because the paper says "most likely". The warning sign (131B) is our own graphic, not an object of
the story: a bulb with a looping arrow and a laron flying belly up."""
import base64
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sampul-130-131.html"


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
BG = {k: data(HERE / "src" / f"{k}.jpg", "image/jpeg") for k in ("130A", "130B", "131A", "131B")}

HA, HB, HC, HD = (130, 140, 186), (120, 128, 150), (126, 156, 186), (120, 132, 156)  # headline sizes (measure.js: each line within 960 px)

HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul Reels: Titik Heran #130 dan #131</title>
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
<h1>Sampul Reels Titik Heran #130 dan #131</h1>
<p class="note">Empat sampul 1080x1920 untuk Reels Senin 21 Des. Gaya A: judul besar kuning-putih di area gelap atas, di atas gambar dari videonya. Gaya B: benda yang membawa hook, yaitu kartu data pelacak tuna "18,4 → 32,4 °C · 11 hari · 77 kali makan" dengan cap merah "DIDUGA ORCA" (#130) dan papan peringatan kuning "AWAS! JEBAKAN LARON" (#131). Kartu data dibuat di sini sebagai rekonstruksi (angkanya dari paper, bentuk grafiknya skema); papan peringatan adalah grafis kita sendiri. Semua teks penting ada di area tengah 3:4 (y 240 sampai 1680) supaya tidak terpotong di grid profil. Gambar latar: ilustrasi AI dari video yang sama.</p>
<div class="bar">
  <button id="all">Export all slides as PNG</button>
</div>
<div class="board">

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="130A-pelacak-tuna-perut-orca-gaya-judul">
      <div class="bg" style="background-image:url({BG['130A']})"></div>
      <div class="shade" style="top:0;height:1000px;background:linear-gradient(to bottom, rgba(0,0,0,.7) 0%, rgba(0,0,0,.55) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">Teluk Biskaya · 2019</div>
      <div class="t anton" style="top:316px;font-size:{HA[0]}px"><span class="w">Pelacak tuna ini</span></div>
      <div class="t anton" style="top:476px;font-size:{HA[1]}px"><span class="y">malah merekam</span></div>
      <div class="t anton" style="top:644px;font-size:{HA[2]}px"><span class="y">perut orca!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#130 gaya A: judul di atas sirip orca di laut malam, tuna di bawahnya (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="130B-pelacak-tuna-perut-orca-kartu-data">
      <div class="bg" style="background-image:url({BG['130B']})"></div>
      <div class="shade" style="top:0;height:960px;background:linear-gradient(to bottom, rgba(0,0,0,.55) 0%, rgba(0,0,0,.35) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1080px;height:840px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.68) 26%, rgba(0,0,0,.84) 100%)"></div>
      <div class="box" style="left:140px;top:286px;width:800px;height:590px;transform:rotate(-4deg);background:#fbfbf7;border-radius:22px;box-shadow:10px 16px 0 rgba(0,0,0,.45);overflow:hidden">
        <div style="position:absolute;left:0;top:0;width:800px;height:104px;background:#10264a"></div>
        <div class="mono ctr" style="top:30px;font-size:34px;font-weight:700;color:#fff;letter-spacing:5px">DATA PELACAK · TUNA 175 CM</div>
        <div style="position:absolute;left:40px;top:128px">
          <svg viewBox="0 0 720 230" width="720" height="230" xmlns="http://www.w3.org/2000/svg">
            <path d="M14 8 L14 212 L716 212" fill="none" stroke="#9aa3b2" stroke-width="4"/>
            <path d="M14 188 L716 188" stroke="#7aa7d8" stroke-width="3" stroke-dasharray="12 10"/>
            <path d="M14 44 L716 44" stroke="#e8807c" stroke-width="3" stroke-dasharray="12 10"/>
            <path d="M16 188 C40 184 60 192 84 188 S128 184 152 188 S196 192 220 188 S264 184 288 188 S320 190 330 188" fill="none" stroke="#3b82d6" stroke-width="9" stroke-linecap="round"/>
            <path d="M330 188 C360 186 372 52 410 46 C460 40 520 48 560 44 S640 40 700 44" fill="none" stroke="#d6262b" stroke-width="10" stroke-linecap="round"/>
            <circle cx="700" cy="44" r="12" fill="#d6262b" stroke="#fff" stroke-width="4"/>
          </svg>
        </div>
        <div class="mono" style="left:58px;top:276px;font-size:28px;font-weight:700;color:#3b82d6">18,4 °C</div>
        <div class="mono" style="left:600px;top:132px;font-size:28px;font-weight:700;color:#d6262b">32,4 °C</div>
        <div class="mono" style="left:300px;top:300px;font-size:26px;font-weight:700;color:#111;background:#f8d100;padding:2px 10px">20 detik</div>
        <div class="mono" style="left:44px;top:388px;font-size:40px;font-weight:700">SUHU: 18,4 → <span style="color:#d6262b">32,4 °C</span></div>
        <div class="mono" style="left:44px;top:448px;font-size:38px;font-weight:700">11 HARI · <span style="background:#f8d100;padding:0 8px">77 KALI MAKAN</span></div>
        <div class="mono" style="left:44px;top:530px;font-size:22px;font-weight:500;color:#888">rekonstruksi</div>
      </div>
      <div class="box" style="left:600px;top:812px;width:380px;height:220px;transform:rotate(-12deg);border:10px solid #d6262b;border-radius:16px;background:rgba(255,250,242,.9);box-shadow:4px 8px 0 rgba(0,0,0,.3)">
        <div class="flat ctr" style="top:18px;font-size:58px;color:#d6262b;letter-spacing:6px">DIDUGA</div>
        <div class="flat ctr" style="top:80px;font-size:118px;color:#d6262b;letter-spacing:4px">ORCA</div>
      </div>
      <div class="t anton" style="top:1226px;font-size:{HB[0]}px"><span class="w">Pelacak tuna ini</span></div>
      <div class="t anton" style="top:1368px;font-size:{HB[1]}px"><span class="y">malah merekam</span></div>
      <div class="t anton" style="top:1510px;font-size:{HB[2]}px"><span class="y">perut orca!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#130 gaya B: kartu data pelacak (18,4 → 32,4 °C, 11 hari, 77 kali makan) + cap DIDUGA ORCA di atas pelacak di pantai (rekonstruksi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="131A-laron-di-lampu-terjebak-gaya-judul">
      <div class="bg" style="background-image:url({BG['131A']})"></div>
      <div class="shade" style="top:0;height:920px;background:linear-gradient(to bottom, rgba(0,0,0,.74) 0%, rgba(0,0,0,.6) 66%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">Tiap habis hujan</div>
      <div class="t anton" style="top:316px;font-size:{HC[0]}px"><span class="w">Laron di lampumu</span></div>
      <div class="t anton" style="top:476px;font-size:{HC[1]}px"><span class="y">sebenarnya</span></div>
      <div class="t anton" style="top:648px;font-size:{HC[2]}px"><span class="y">terjebak!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#131 gaya A: judul di atas lampu teras yang dikerubungi laron (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="131B-laron-di-lampu-terjebak-papan-awas">
      <div class="bg" style="background-image:url({BG['131B']})"></div>
      <div class="shade" style="top:0;height:960px;background:linear-gradient(to bottom, rgba(0,0,0,.5) 0%, rgba(0,0,0,.3) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1080px;height:840px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.7) 26%, rgba(0,0,0,.86) 100%)"></div>
      <div class="box" style="left:150px;top:290px;width:780px;height:600px;transform:rotate(-3deg);background:#f8d100;border:16px solid #111;border-radius:26px;box-shadow:10px 16px 0 rgba(0,0,0,.45);overflow:hidden">
        <div style="position:absolute;left:0;top:0;width:780px;height:64px;background:repeating-linear-gradient(-45deg,#111 0 34px,#f8d100 34px 68px)"></div>
        <div class="flat" style="left:40px;top:100px;font-size:176px;color:#111;letter-spacing:4px">AWAS!</div>
        <div class="flat" style="left:40px;top:300px;font-size:84px;color:#111;letter-spacing:2px">JEBAKAN</div>
        <div class="flat" style="left:40px;top:398px;font-size:84px;color:#111;letter-spacing:2px">LARON</div>
        <div style="position:absolute;left:452px;top:96px">
          <svg viewBox="0 0 290 440" width="290" height="440" xmlns="http://www.w3.org/2000/svg">
            <line x1="145" y1="0" x2="145" y2="150" stroke="#111" stroke-width="6"/>
            <rect x="122" y="140" width="46" height="44" rx="6" fill="#111"/>
            <circle cx="145" cy="232" r="58" fill="#fff8d8" stroke="#111" stroke-width="10"/>
            <path d="M145 210 L145 248 M130 230 L160 230" stroke="#111" stroke-width="0"/>
            <ellipse cx="145" cy="232" rx="128" ry="74" fill="none" stroke="#111" stroke-width="9" stroke-dasharray="26 14"/>
            <path d="M38 270 L18 300 L52 300 Z" fill="#111"/>
            <g transform="translate(145 132) rotate(180)">
              <ellipse cx="-28" cy="-14" rx="50" ry="11" fill="#fff" stroke="#111" stroke-width="4" transform="rotate(-14 -10 -10)"/>
              <ellipse cx="-14" cy="0" rx="34" ry="12" fill="#c98a44" stroke="#111" stroke-width="4"/>
              <circle cx="24" cy="-2" r="11" fill="#111"/>
              <path d="M-4 10 L-10 24 M6 10 L8 26 M14 9 L24 22" stroke="#111" stroke-width="4" stroke-linecap="round"/>
            </g>
          </svg>
        </div>
      </div>
      <div class="box" style="left:470px;top:880px;width:470px;height:104px;transform:rotate(5deg);background:#fffdf4;box-shadow:4px 8px 0 rgba(0,0,0,.35)">
        <div style="position:absolute;left:170px;top:-18px;width:130px;height:36px;background:rgba(230,225,200,.85);transform:rotate(-4deg)"></div>
        <div class="flat ctr" style="top:18px;font-family:'Caveat',cursive;font-weight:700;font-size:66px;color:#1d1d1d">lampu dikira langit</div>
      </div>
      <div class="t anton" style="top:1226px;font-size:{HD[0]}px"><span class="w">Laron di lampumu</span></div>
      <div class="t anton" style="top:1368px;font-size:{HD[1]}px"><span class="y">sebenarnya</span></div>
      <div class="t anton" style="top:1510px;font-size:{HD[2]}px"><span class="y">terjebak!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#131 gaya B: papan kuning AWAS! JEBAKAN LARON (lampu, lintasan melingkar, laron terbalik) + catatan "lampu dikira langit" di atas lantai penuh sayap laron (ilustrasi)</figcaption>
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
