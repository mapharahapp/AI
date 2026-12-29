"""Sampul @aikepake 11, 12 dan 13, gaya A dan B (templat skill flyer-carousel).
Pakai: python3 build-aikepake-11-13.py FOLDER_ASET KELUARAN.html
FOLDER_ASET berisi 11/H1.jpg, 12/H1.jpg, 13/H1.jpg (layar HP sudah diisi lewat siapkan1113.py) dan 13/H2.jpg."""
import base64
import io
import pathlib
import sys

from PIL import Image, ImageFilter

src, out = pathlib.Path(sys.argv[1]), sys.argv[2]
FONTS = pathlib.Path(__file__).resolve().parents[2] / 'tools/aikepake/fonts'


def b64(b):
    return base64.b64encode(b).decode()


def url(im):
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=90)
    return f"url(data:image/jpeg;base64,{b64(buf.getvalue())})"


def pic(name, lapis=(), turun=0, width=1080):
    """Foto + lapisan tulisan. turun = piksel dinding tambahan di atas (baris atas dipantulkan lalu diburamkan)."""
    im = Image.open(src / name).convert('RGB')
    for k in lapis:
        p = Image.open(src / k).convert('RGBA')
        im.paste(p, (0, 0), p)
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    if turun:
        top = im.crop((0, 0, width, turun)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(12))
        full = Image.new('RGB', (width, im.height + turun))
        full.paste(top, (0, 0))
        full.paste(im, (0, turun))
        im = full
    return url(im), im.height


def font(name, file, weight=400):
    data = b64((FONTS / file).read_bytes())
    return f"@font-face{{font-family:{name};font-weight:{weight};src:url(data:font/woff2;base64,{data}) format('woff2')}}"


H11, H11_H = pic('11/H1.jpg', turun=70)
H12, H12_H = pic('12/H1.jpg')
H13, H13_H = pic('13/H1.jpg')
H13B, H13B_H = pic('13/H2.jpg', width=760)

CSS = f"""
{font('Anton', 'anton.woff2')}{font('Caveat', 'caveat700.woff2', 700)}{font('Plex', 'plex500.woff2', 500)}{font('Plex', 'plex700.woff2', 700)}
.slide{{background:#F4EFE4;font-family:Inter,system-ui,sans-serif;color:#17181C}}
.p{{position:absolute;background-size:cover;background-position:center}}
.h{{position:absolute;left:0;width:1080px;text-align:center;font-family:Anton;text-transform:uppercase;line-height:1;white-space:nowrap}}
.h span{{display:inline-block;padding:18px 34px 24px}}
.k{{background:#17181C;color:#F4EFE4}} .c{{background:#F4EFE4;color:#17181C}} .r{{background:#E6332D;color:#fff}} .y{{background:#FFD23F;color:#17181C}}
.st{{position:absolute;font-family:Anton;text-transform:uppercase;line-height:1;white-space:nowrap;color:#E6332D;border:13px solid #E6332D;background:rgba(244,239,228,.95);padding:14px 34px 20px}}
.t{{position:absolute;font-weight:600;font-size:28px;color:#fff;background:rgba(23,24,28,.78);padding:9px 18px 10px;border-radius:8px;white-space:nowrap}}
.n{{position:absolute;font-weight:800;font-size:40px;white-space:nowrap}}
.pill{{background:#17181C;color:#fff;padding:8px 24px 10px;border-radius:40px}}
.hand{{position:absolute;font-family:Caveat;font-weight:700;line-height:1.02;white-space:nowrap}}
.a{{position:absolute}}
.svg{{position:absolute}} .svg svg{{width:100%;height:100%;display:block;overflow:visible}}
"""

KAKI = '<div class="t" style="left:70px;top:1610px">{}</div><div class="n pill" style="right:70px;top:1602px">@aikepake</div>'
CEK = ('<svg viewBox="0 0 48 48"><circle cx="24" cy="24" r="24" fill="#1E9E5A"/><path d="M12 25l8.5 8.5L36 16" fill="none" '
       'stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# 11-B: catatan tempel di alas meja hijau, "tempat makan" punya dua arti
RESTO = ('<svg viewBox="0 0 300 220"><path d="M20 96h260l-26 70H46z" fill="#E6332D" stroke="#17181C" stroke-width="7" stroke-linejoin="round"/>'
         '<path d="M96 88a54 46 0 0 1 108 0z" fill="#F4EFE4" stroke="#17181C" stroke-width="7"/><circle cx="150" cy="34" r="9" fill="#17181C"/>'
         '<path d="M70 166v44M230 166v44" stroke="#17181C" stroke-width="12" stroke-linecap="round"/>'
         '<path d="M10 40v28c0 14 22 14 22 0V40M21 40v52" fill="none" stroke="#17181C" stroke-width="7" stroke-linecap="round"/>'
         '<path d="M286 92V34c-20 8-22 26-18 42h18" fill="none" stroke="#17181C" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
BEKAL = ('<svg viewBox="0 0 300 220"><path d="M34 84h232l-18 112a14 14 0 0 1-14 12H66a14 14 0 0 1-14-12z" fill="#2BB3A8" stroke="#17181C" stroke-width="7" stroke-linejoin="round"/>'
         '<rect x="18" y="50" width="264" height="44" rx="18" fill="#FFD23F" stroke="#17181C" stroke-width="7"/>'
         '<rect x="126" y="84" width="48" height="40" rx="10" fill="#F4EFE4" stroke="#17181C" stroke-width="6"/><path d="M84 32h132" stroke="#17181C" stroke-width="7" stroke-linecap="round"/></svg>')
KOTAK = ('<svg viewBox="0 0 138 116"><path d="M8 46h122l-10 62H18z" fill="#c99a63" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/>'
         '<path d="M14 46 26 8h86l12 38z" fill="#dcb380" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/>'
         '<path d="M24 46c4-20 40-24 46-2z" fill="#fff" stroke="#17181C" stroke-width="4"/><path d="M74 46c2-22 38-22 42 0z" fill="#d9822b" stroke="#17181C" stroke-width="4"/></svg>')
UBIN = ''.join(f'<div class="a" style="left:0;top:{y}px;width:1080px;height:5px;background:rgba(255,255,255,.16)"></div>' for y in range(116, 1920, 216)) + \
       ''.join(f'<div class="a" style="left:{x}px;top:0;width:5px;height:1920px;background:rgba(255,255,255,.16)"></div>' for x in range(108, 1080, 216))
TEL = '<svg viewBox="0 0 150 150"><path d="M30 88c0-34 90-34 90 0v10c0 6-24 6-24 0V86c-12-5-30-5-42 0v12c0 6-24 6-24 0z" fill="#fff"{}/></svg>'

SLIDES = {
    'aikepake-11-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H11_H}px;background-image:{H11}"></div>
<div class="h" style="top:252px;font-size:108px"><span class="k">Minta tempat makan,</span></div>
<div class="h" style="top:394px;font-size:122px"><span class="y">datangnya begini?!</span></div>
{KAKI.format('gambar AI, ilustrasi')}""",
    'aikepake-11-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#1F5A45"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 36%,rgba(150,220,180,.34),rgba(8,30,22,.34) 78%)"></div>
<div class="a" style="left:140px;top:286px;width:800px;height:820px;transform:rotate(-2.2deg)">
<div class="a" style="left:0;top:0;width:800px;height:820px;background:linear-gradient(170deg,#FFE27A,#FFD23F);box-shadow:0 34px 56px rgba(6,22,16,.45)"></div>
<div class="a" style="left:270px;top:-34px;width:260px;height:72px;background:rgba(244,239,228,.72);transform:rotate(-2deg)"></div>
<div class="hand" style="left:60px;top:66px;font-size:112px;color:#17181C">Carikan</div>
<div class="hand" style="left:64px;top:190px;font-size:128px;color:#17181C">tempat makan</div>
<div class="hand" style="left:60px;top:348px;font-size:112px;color:#17181C">buat 20 orang</div>
<div class="svg" style="left:22px;top:172px;width:772px;height:176px"><svg viewBox="0 0 750 190"><path d="M120 24C300 -2 690 4 728 84C760 164 520 184 330 182C130 180 10 156 18 92C26 34 180 14 330 14" stroke="#E6332D" stroke-width="11" stroke-linecap="round" fill="none"/></svg></div>
<div class="svg" style="left:66px;top:540px;width:252px;height:185px">{RESTO}</div>
<div class="svg" style="left:492px;top:540px;width:252px;height:185px">{BEKAL}</div>
<div class="hand" style="left:338px;top:590px;font-size:84px;color:#E6332D">atau</div>
<div class="hand" style="left:84px;top:728px;font-size:72px;color:#17181C">restoran?</div><div class="hand" style="left:534px;top:728px;font-size:72px;color:#17181C">wadah?</div></div>
<div class="h" style="top:1210px;font-size:140px"><span class="c">AI salah nebak?</span></div>
<div class="h" style="top:1398px;font-size:112px"><span class="r">Perintahnya kurang</span></div>
<div class="n pill" style="right:70px;top:1604px">@aikepake</div>""",
    'aikepake-12-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H12_H}px;background-image:{H12}"></div>
<div class="h" style="top:252px;font-size:124px"><span class="k">Pesan 30 kotak,</span></div>
<div class="h" style="top:414px;font-size:126px"><span class="y">setengah harga?!</span></div>
{KAKI.format('gambar AI, ilustrasi')}""",
    'aikepake-12-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#8FA98A"></div>{UBIN}
<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 36%,rgba(255,255,255,.3),rgba(24,44,26,.36) 78%)"></div>
<div class="svg" style="left:440px;top:0;width:200px;height:372px"><svg viewBox="0 0 200 372"><path d="M100 0C70 130 130 230 100 366" fill="none" stroke="#8b2c22" stroke-width="9"/></svg></div>
<div class="a" style="left:160px;top:276px;width:760px;height:800px;transform:rotate(2deg)">
<div class="svg" style="left:0;top:0;width:760px;height:800px"><svg viewBox="0 0 760 800"><path d="M200 0H560L760 170V770a30 30 0 0 1-30 30H30a30 30 0 0 1-30-30V170z" fill="#D9B583"/><path d="M200 0H560L760 170V770a30 30 0 0 1-30 30H30a30 30 0 0 1-30-30V170z" fill="none" stroke="#b58c55" stroke-width="6"/><circle cx="380" cy="86" r="40" fill="#F4EFE4" stroke="#a67d47" stroke-width="10"/><circle cx="380" cy="86" r="20" fill="#5f7a5c"/></svg></div>
<div class="hand" style="left:0;width:760px;text-align:center;top:154px;font-size:92px">Nasi kotak</div>
<div class="hand" style="left:0;width:760px;text-align:center;top:252px;font-size:170px;color:#6b5836">Rp15.000</div>
<div class="svg" style="left:120px;top:290px;width:520px;height:110px"><svg viewBox="0 0 520 110"><path d="M10 84C160 50 340 44 508 18" stroke="#E6332D" stroke-width="15" stroke-linecap="round" fill="none"/></svg></div>
<div class="hand" style="left:0;width:760px;text-align:center;top:412px;font-size:220px;color:#E6332D">Rp7.500</div>
<div class="svg" style="left:182px;top:640px;width:110px;height:92px">{KOTAK}</div><div class="hand" style="left:316px;top:632px;font-size:110px">x 30 kotak</div></div>
<div class="st" style="left:206px;top:1050px;font-size:112px;transform:rotate(-4deg)">Nombok 105.000</div>
<div class="h" style="top:1236px;font-size:140px"><span class="k">Pesan 30 kotak,</span></div>
<div class="h" style="top:1420px;font-size:140px"><span class="y">malah rugi?!</span></div>
<div class="t" style="left:70px;top:1618px">harga contoh</div><div class="n pill" style="right:70px;top:1610px">@aikepake</div>""",
    'aikepake-13-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H13_H}px;background-image:{H13}"></div>
<div class="h" style="top:250px;font-size:116px"><span class="k">Video call anakmu,</span></div>
<div class="h" style="top:402px;font-size:148px"><span class="r">itu penipu?!</span></div>
{KAKI.format('gambar AI, ilustrasi')}""",
    'aikepake-13-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#5A1512"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 34%,rgba(255,120,90,.5),rgba(26,4,4,.5) 76%)"></div>
<div class="a" style="left:230px;top:262px;width:620px;height:900px;border-radius:74px;background:#101114;box-shadow:0 34px 60px rgba(20,4,4,.6)"></div>
<div class="p" style="left:248px;top:280px;width:584px;height:864px;border-radius:58px;background-image:{H13B};background-size:700px auto;background-position:50% 52%"></div>
<div class="a" style="left:248px;top:280px;width:584px;height:864px;border-radius:58px;background:linear-gradient(rgba(10,12,18,.72),rgba(10,12,18,0) 34%,rgba(10,12,18,0) 62%,rgba(10,12,18,.7))"></div>
<div class="a" style="left:248px;width:584px;top:312px;text-align:center;font-weight:800;font-size:76px;color:#fff;line-height:1.1">Anakku</div>
<div class="a" style="left:248px;width:584px;top:398px;text-align:center;font-weight:600;font-size:36px;color:#fff">panggilan video masuk...</div>
<div class="a" style="left:330px;top:990px;width:124px;height:124px;border-radius:50%;background:#E6332D"></div><div class="svg" style="left:330px;top:990px;width:124px;height:124px">{TEL.format('')}</div>
<div class="a" style="left:626px;top:990px;width:124px;height:124px;border-radius:50%;background:#1E9E5A"></div><div class="svg" style="left:626px;top:990px;width:124px;height:124px">{TEL.format(' transform="rotate(-135 75 78)"')}</div>
<div class="st" style="left:600px;top:872px;font-size:112px;transform:rotate(-7deg)">Palsu!</div>
<div class="h" style="top:1204px;font-size:122px"><span class="c">Video call anakmu,</span></div>
<div class="h" style="top:1366px;font-size:160px"><span class="y">itu penipu?!</span></div>
<div class="t" style="left:70px;top:1614px">gambar AI, ilustrasi</div><div class="n pill" style="right:70px;top:1606px">@aikepake</div>""",
}

CELLS = ''.join(
    f'<figure style="margin:0"><div class="cell"><div class="slide" data-name="{k}">{v}</div></div>'
    f'<figcaption class="cap">{k}</figcaption></figure>' for k, v in SLIDES.items())

HTML = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul aikepake 11, 12 dan 13</title>
<style>
:root{{--w:1080px;--h:1920px;--scale:.3}}
body{{margin:0;padding:32px;background:#f2f3f5;font-family:system-ui,sans-serif;color:#111}}
.board{{display:flex;flex-wrap:wrap;gap:20px}}
.cell{{width:calc(var(--w)*var(--scale));height:calc(var(--h)*var(--scale));overflow:hidden;position:relative}}
.cell .slide{{transform:scale(var(--scale));transform-origin:0 0}}
.cap{{font-size:13px;margin-top:6px}}
.slide{{width:var(--w);height:var(--h);position:relative;overflow:hidden;box-sizing:border-box}}
{CSS}
</style></head><body><div class="board">{CELLS}</div></body></html>"""
pathlib.Path(out).write_text(HTML)
