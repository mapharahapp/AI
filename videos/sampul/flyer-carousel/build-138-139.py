"""Build the flyer-carousel storyboard for the Titik Heran #138/#139 Reels covers (1080x1920); all four carry the red
"Satwa Kayak Kita" series pill. Same template as build-136-137.py: fonts and pictures are embedded as data URLs so the page
exports anywhere.
Usage: python3 build-138-139.py && node render.js sampul-138-139.html png
(measure.js sampul-138-139.html prints headline widths; keep every line within 960 px.)
Backgrounds in src/ (made by prep138.py / prep139.py `sampul`): 138A = Neil lying in front of the green car (H1, moved down
120 px under a dark band), 138B = the empty street (LOC), 139A = the boss crows while three roosters wait
(H1, moved down 150 px under a dark band), 139B = the empty perch before dawn (LOC). All are AI illustrations from the videos.
src/neil138.png is Neil of the character sheet, cut out by skema138.neil(), src/sirip138.png the flipper stamp of
skema138.flipper_stamp(), src/jago139-1..4.jpg the rooster portraits of skema139.head().
The objects are our own graphics, not artefacts of the story: the "Surat Tilang ala Neil" (138B, marked "bukan surat resmi")
and the "Struktur Organisasi Kandang" chart (139B). Every line on them is from the script."""
import base64
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sampul-138-139.html"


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
BG = {k: data(HERE / "src" / f"{k}.jpg", "image/jpeg") for k in ("138A", "138B", "139A", "139B")}

NEIL = data(HERE / "src" / "neil138.png", "image/png")
SIRIP = data(HERE / "src" / "sirip138.png", "image/png")
JAGO = [data(HERE / "src" / f"jago139-{k}.jpg", "image/jpeg") for k in (1, 2, 3, 4)]

HA, HB, HC, HD = (150, 176, 150), (138, 164, 138), (150, 104, 138), (132, 102, 128)  # headline sizes (measure.js: each line within 960 px)


def kartu(x, y, w, k, title, note, crown=False):
    """one box of the org chart (139B): portrait, job title, remark"""
    edge = "#f8d100" if crown else "#1b1b1b"
    top = ('<svg viewBox="0 0 60 36" width="60" height="36" xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:28px;top:-26px;z-index:2">'
           '<path d="M4 34 L2 8 L18 20 L30 2 L42 20 L58 8 L56 34 Z" fill="#f8d100" stroke="#1b1b1b" stroke-width="3" stroke-linejoin="round"/></svg>') if crown else ""
    return f"""<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:124px;box-sizing:border-box;border:5px solid {edge};border-radius:14px;background:#fff;box-shadow:0 4px 0 rgba(0,0,0,.18)">{top}
          <img alt="ayam jago" src="{JAGO[k]}" style="position:absolute;left:8px;top:7px;width:100px;height:100px;border-radius:10px">
          <div class="flat" style="left:126px;top:14px;font-size:44px;color:#111">{title}</div>
          <div class="mono" style="left:126px;top:70px;font-size:27px;font-weight:700;color:#b0261f">{note}</div>
        </div>"""


HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul Reels: Titik Heran #138 dan #139</title>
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
<h1>Sampul Reels Titik Heran #138 dan #139</h1>
<p class="note">Empat sampul 1080x1920 untuk Reels Jumat 25 Des, semuanya memakai label seri merah "Satwa Kayak Kita". Gaya A: judul besar di atas gambar adegan. Gaya B: benda yang membawa hook, yaitu Surat Tilang ala Neil (#138) dan bagan Struktur Organisasi Kandang (#139). Kedua benda grafis buatan kita. Semua teks penting ada di area tengah 3:4 (y 240 sampai 1680) supaya tidak terpotong di grid profil.</p>
<div class="bar">
  <button id="all">Export all slides as PNG</button>
</div>
<div class="board">

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="138A-anjing-laut-parkir-sembarangan-gaya-judul">
      <div class="bg" style="background-image:url({BG['138A']})"></div>
      <div class="shade" style="top:0;height:1050px;background:linear-gradient(to bottom, rgba(0,0,0,.38) 0%, rgba(0,0,0,.24) 76%, rgba(0,0,0,0) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA</div>
      <div class="t anton" style="top:352px;font-size:{HA[0]}px"><span class="w">Anjing laut ini</span></div>
      <div class="t anton" style="top:520px;font-size:{HA[1]}px"><span class="w">parkir</span></div>
      <div class="t anton" style="top:718px;font-size:{HA[2]}px"><span class="y">sembarangan!</span></div>
      <div class="box" style="left:96px;top:1480px;width:480px;height:104px;transform:rotate(-4deg);background:#fffdf4;box-shadow:4px 8px 0 rgba(0,0,0,.35)">
        <div class="flat ctr" style="top:18px;font-family:'Caveat',cursive;font-weight:700;font-size:64px;color:#1d1d1d">bentar doang kok!</div>
      </div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#138 gaya A: judul di atas Neil yang rebahan di depan mobil (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="138B-anjing-laut-parkir-sembarangan-surat-tilang">
      <div class="bg" style="background-image:url({BG['138B']})"></div>
      <div class="shade" style="top:0;height:1920px;background:rgba(0,0,0,.18)"></div>
      <div class="shade" style="top:980px;height:940px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.72) 22%, rgba(0,0,0,.9) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA</div>
      <div class="box" style="left:150px;top:388px;width:780px;height:560px;transform:rotate(-3deg);background:#fff6d6;box-shadow:10px 16px 0 rgba(0,0,0,.45)">
        <div style="position:absolute;left:0;top:0;width:780px;height:100px;background:#d6262b"></div>
        <div class="flat ctr" style="top:20px;font-size:60px;color:#fff;letter-spacing:1px">SURAT TILANG ALA NEIL</div>
        <div class="mono" style="left:40px;top:126px;font-size:31px;font-weight:700">Nama:</div>
        <div style="position:absolute;left:150px;top:164px;width:330px;height:4px;background:#1b1b1b"></div>
        <div class="mono" style="left:40px;top:192px;font-size:31px;font-weight:700;color:#8a7a4a">Pelanggaran:</div>
        <div style="position:absolute;left:40px;top:244px;width:34px;height:34px;border:4px solid #1b1b1b;border-radius:6px;background:#fff"></div><svg viewBox="0 0 60 56" width="60" height="56" xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:36px;top:230px"><path d="M8 28 L22 46 L52 6" fill="none" stroke="#d6262b" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <div class="mono" style="left:98px;top:245px;font-size:31px;font-weight:700">nutupin pagar orang</div>
        <div style="position:absolute;left:40px;top:306px;width:34px;height:34px;border:4px solid #1b1b1b;border-radius:6px;background:#fff"></div><svg viewBox="0 0 60 56" width="60" height="56" xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:36px;top:292px"><path d="M8 28 L22 46 L52 6" fill="none" stroke="#d6262b" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <div class="mono" style="left:98px;top:307px;font-size:31px;font-weight:700">makan dua slot</div>
        <div style="position:absolute;left:40px;top:368px;width:34px;height:34px;border:4px solid #1b1b1b;border-radius:6px;background:#fff"></div>
        <div class="mono" style="left:98px;top:369px;font-size:31px;font-weight:700">rebahan di depan mobil</div>
        <div class="mono" style="left:40px;top:436px;font-size:35px;font-weight:700">Denda: <span style="color:#d6262b">traktir kopi</span></div>
        <div class="mono" style="left:40px;top:504px;font-size:22px;color:#8a7a4a">bukan surat resmi</div>
        <img alt="cap sirip Neil" src="{SIRIP}" style="position:absolute;left:540px;top:120px;width:220px">
      </div>
      <img alt="Neil" src="{NEIL}" style="position:absolute;left:600px;top:792px;width:420px">
      <div class="t anton" style="top:1126px;font-size:{HB[0]}px"><span class="w">Anjing laut ini</span></div>
      <div class="t anton" style="top:1280px;font-size:{HB[1]}px"><span class="w">parkir</span></div>
      <div class="t anton" style="top:1464px;font-size:{HB[2]}px"><span class="y">sembarangan!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#138 gaya B: Surat Tilang ala Neil dengan cap sirip, Neil nongol di sudutnya (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="139A-ayam-jago-nunggu-bos-berkokok-gaya-judul">
      <div class="bg" style="background-image:url({BG['139A']})"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA</div>
      <div class="t anton" style="top:352px;font-size:{HC[0]}px"><span class="w">Ayam jago</span></div>
      <div class="t anton" style="top:1216px;font-size:{HC[1]}px"><span class="w">nggak berani berkokok</span></div>
      <div class="t anton" style="top:1344px;font-size:{HC[2]}px"><span class="y">sebelum bosnya!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#139 gaya A: judul di atas si bos yang berkokok sendirian, tiga jago lain menunggu (ilustrasi)</figcaption>
  </figure>

  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="139B-ayam-jago-nunggu-bos-berkokok-bagan-kandang">
      <div class="bg" style="background-image:url({BG['139B']})"></div>
      <div class="shade" style="top:980px;height:940px;background:linear-gradient(to bottom, rgba(0,0,0,0) 0%, rgba(0,0,0,.6) 24%, rgba(0,0,0,.85) 100%)"></div>
      <div class="pill" style="top:258px">SATWA KAYAK KITA</div>
      <div class="box" style="left:120px;top:384px;width:840px;height:690px;transform:rotate(-2deg);background:#fdfcf6;box-shadow:10px 16px 0 rgba(0,0,0,.45)">
        <div class="flat ctr" style="top:28px;font-size:58px;color:#111;letter-spacing:1px">STRUKTUR ORGANISASI KANDANG</div>
        <div style="position:absolute;left:40px;top:108px;width:760px;height:4px;background:#1b1b1b"></div>
        <svg viewBox="0 0 840 690" width="840" height="690" xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:0;top:0">
          <path d="M84 270 V336 H150 M184 402 V468 H250 M284 534 V600 H350" fill="none" stroke="#1b1b1b" stroke-width="7"/>
        </svg>
{kartu(40, 146, 500, 0, "BOS", "kokok duluan", True)}
{kartu(140, 278, 500, 1, "WAKIL", "nunggu bos")}
{kartu(240, 410, 500, 2, "SENIOR", "nunggu wakil")}
{kartu(340, 542, 460, 3, "ANAK BARU", "paling akhir")}
      </div>
      <div class="t anton" style="top:1130px;font-size:{HD[0]}px"><span class="w">Ayam jago</span></div>
      <div class="t anton" style="top:1286px;font-size:{HD[1]}px"><span class="w">nggak berani berkokok</span></div>
      <div class="t anton" style="top:1414px;font-size:{HD[2]}px"><span class="y">sebelum bosnya!</span></div>
      <div class="t handle" style="top:1805px">@titikheran</div>
    </div></div>
    <figcaption class="cap">#139 gaya B: bagan Struktur Organisasi Kandang di depan tenggeran kosong (ilustrasi)</figcaption>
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
