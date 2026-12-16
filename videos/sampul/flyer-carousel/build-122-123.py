"""Build the flyer-carousel storyboard for the Titik Heran #122/#123 Reels covers (1080x1920).
Same template as build.py (#120/#121): fonts and pictures are embedded as data URLs so the page exports anywhere.
Usage: python3 build-122-123.py && node render.js sampul-122-123.html png
(measure.js sampul-122-123.html prints headline widths; keep every line within 960 px.)
Backgrounds in src/: 122A = runners through the bedroom showroom (H1), 122B = runner flopped on a display bed (H4, moved
down 260 px), 123A = Kraken taking the handkerchief from the keeper's hand (H1), 123B = handkerchief in the keeper's back
pocket with the komodo sniffing it (H4, moved down 300 px). All four are Higgsfield illustrations made for these videos."""
import base64
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sampul-122-123.html"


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
BG = {k: data(HERE / "src" / f"{k}.jpg", "image/jpeg") for k in ("122A", "122B", "123A", "123B")}

# safety pin for the race bib corners (122B): a grey ring with a pin bar across it
PIN = """<svg viewBox="0 0 90 40" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
<circle cx="14" cy="20" r="9" fill="#1b1b1b" opacity=".25"/>
<path d="M14 26 L 80 14 Q 88 13 86 20 Q 84 26 76 26 L 22 26" fill="none" stroke="#c9ccd1" stroke-width="4" stroke-linecap="round"/>
<path d="M14 26 L 80 14" fill="none" stroke="#8d9299" stroke-width="2"/>
<circle cx="14" cy="22" r="6" fill="none" stroke="#b5b9bf" stroke-width="4"/>
</svg>"""


def pins(w, h):
    spots = [(18, 18, -8), (w - 108, 18, 8), (18, h - 58, 8), (w - 108, h - 58, -8)]
    return "".join(f'<div class="box" style="left:{x}px;top:{y}px;width:90px;height:40px;transform:rotate({r}deg)">{PIN}</div>'
                   for x, y, r in spots)


HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul Reels: Titik Heran #122 dan #123</title>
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
<h1>Sampul Reels Titik Heran #122 dan #123</h1>
<p class="note">Empat sampul 1080x1920 untuk Reels Kamis 17 Des. Gaya A: judul dua baris kuning-putih di area gelap atas, di atas gambar dari videonya. Gaya B: benda dari ceritanya yang membawa hook, yaitu nomor dada pelari "42 KM" untuk maraton di dalam IKEA (#122) dan papan nama kandang Kraken di kebun binatang (#123). Semua teks penting ada di area tengah 3:4 (y 240 sampai 1680) supaya tidak terpotong di grid profil. Gambar latar: ilustrasi AI dari video yang sama.</p>
<div class="bar">
  <button id="all">Export all slides as PNG</button>
</div>
<div class="board">

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="122A-maraton-ikea-gaya-judul">
      <div class="bg" style="background-image:url({BG['122A']})"></div>
      <div class="shade" style="top:0;height:900px;background:linear-gradient(to bottom, rgba(0,0,0,.62) 0%, rgba(0,0,0,.5) 62%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">IKEA Croydon, London</div>
      <div class="t anton" style="top:316px;font-size:118px"><span class="w">Lari </span><span class="y">maraton 42 km</span></div>
      <div class="t anton" style="top:452px;font-size:118px"><span class="w">di dalam </span><span class="y">toko IKEA!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#122 gaya A: judul di atas gambar pelari di showroom</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="122B-maraton-ikea-nomor-dada">
      <div class="bg" style="background-image:url({BG['122B']})"></div>
      <div class="shade" style="top:0;height:1180px;background:linear-gradient(to bottom, rgba(0,0,0,.66) 0%, rgba(0,0,0,.58) 72%, rgba(0,0,0,0) 100%)"></div>
      <div class="box" style="left:150px;top:276px;width:780px;height:500px;transform:rotate(-3deg);background:#fbfbf8;border-radius:16px;box-shadow:10px 16px 0 rgba(0,0,0,.45)">
        <div style="position:absolute;left:0;top:0;width:780px;height:100px;background:#f8d100;border-radius:16px 16px 0 0"></div>
        <div class="mono ctr" style="top:24px;font-size:42px;font-weight:700;letter-spacing:3px">MARATON DALAM TOKO</div>
        <div class="flat ctr" style="top:112px;font-size:250px;color:#111;letter-spacing:4px">42 KM</div>
        <div class="mono ctr" style="top:372px;font-size:36px;font-weight:700">34 PUTARAN KELILING TOKO</div>
        <div class="mono ctr" style="top:426px;font-size:27px;font-weight:500;color:#555">CROYDON, LONDON · 13.12.2026</div>
        {pins(780, 500)}
      </div>
      <div class="t anton" style="top:812px;font-size:150px"><span class="w">120 orang </span><span class="y">lari</span></div>
      <div class="t anton" style="top:984px;font-size:150px"><span class="w">di dalam </span><span class="y">IKEA!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#122 gaya B: nomor dada pelari "42 KM"</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="123A-komodo-tarik-tarikan-gaya-judul">
      <div class="bg" style="background-image:url({BG['123A']})"></div>
      <div class="shade" style="top:0;height:900px;background:linear-gradient(to bottom, rgba(0,0,0,.5) 0%, rgba(0,0,0,.4) 62%, rgba(0,0,0,0) 100%)"></div>
      <div class="t anton tag" style="top:262px">Kebun binatang Washington DC</div>
      <div class="t anton" style="top:316px;font-size:132px"><span class="w">Komodo ngajak</span></div>
      <div class="t anton" style="top:466px;font-size:150px"><span class="y">tarik-tarikan!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#123 gaya A: judul di atas Kraken merebut sapu tangan</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="123B-komodo-tarik-tarikan-papan-kandang">
      <div class="bg" style="background-image:url({BG['123B']})"></div>
      <div class="shade" style="top:0;height:820px;background:linear-gradient(to bottom, rgba(0,0,0,.7) 0%, rgba(0,0,0,.45) 70%, rgba(0,0,0,0) 100%)"></div>
      <div class="shade" style="top:1180px;height:740px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.72) 40%, rgba(0,0,0,.82) 100%)"></div>
      <div class="box" style="left:140px;top:266px;width:800px;height:500px;transform:rotate(-2.5deg);background:#f4efe1;border-radius:18px;border:8px solid #1e4a2c;box-shadow:10px 16px 0 rgba(0,0,0,.45)">
        <div style="position:absolute;left:0;top:0;width:800px;height:78px;background:#1e4a2c;border-radius:10px 10px 0 0"></div>
        <div class="mono ctr" style="top:16px;font-size:34px;font-weight:700;color:#fff;letter-spacing:2px">KOMODO · VARANUS KOMODOENSIS</div>
        <div class="flat ctr" style="top:96px;font-size:150px;color:#1e4a2c;letter-spacing:6px">KRAKEN</div>
        <div class="mono" style="left:40px;top:262px;font-size:31px;font-weight:500">Menetas: 13 Sep 1992, Washington DC</div>
        <div class="mono" style="left:40px;top:308px;font-size:31px;font-weight:500">Orang tua: Friendty &amp; Sobat,</div>
        <div class="mono" style="left:40px;top:354px;font-size:31px;font-weight:500">hadiah dari Indonesia, 1988</div>
        <div class="mono" style="left:30px;top:410px;font-size:31px;font-weight:700;background:#f8d100;padding:6px 12px">Hobi: nyolong sapu tangan penjaga</div>
      </div>
      <div class="t anton" style="top:1322px;font-size:132px"><span class="w">Komodo ngajak</span></div>
      <div class="t anton" style="top:1472px;font-size:150px"><span class="y">tarik-tarikan!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#123 gaya B: papan nama kandang Kraken</figcaption>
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
