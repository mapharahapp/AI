"""Sampul @aikepake 20, 21 dan 22, gaya A dan B (templat skill flyer-carousel).
Pakai: python3 build-aikepake-20-22.py FOLDER_ASET KELUARAN.html
FOLDER_ASET berisi a20/H1.jpg, a20/H2.jpg, a21/H1S.jpg, a22/H1S.jpg (siapkan2022.py + cetak2022.py)
dan a22/P01..P12.png + a22/sobek.json (sobek22.py)."""
import base64
import io
import json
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


H20, H20_H = pic('a20/H1.jpg')
E20, E20_H = pic('a20/H2.jpg', width=1120)
H21, H21_H = pic('a21/H1S.jpg', turun=216)
H22, H22_H = pic('a22/H1S.jpg', turun=112)


def potongan(skala, x0, y0):
    """Lima potongan foto nikahan (tanpa P00, muka Ibu) + garis putus-putus di tempat yang hilang."""
    info = json.loads((src / 'a22/sobek.json').read_text())
    rot = {'P10': -2.4, 'P01': 2.6, 'P11': -1.6, 'P02': -2.2, 'P12': 2.2}
    ges = {'P10': (34, -30), 'P01': (-30, 10), 'P11': (36, 12), 'P02': (-26, 52), 'P12': (32, 50)}
    h = ''
    for k, r in rot.items():
        x, y, w, t = (v * skala for v in info[k])
        im = f"url(data:image/png;base64,{b64((src / f'a22/{k}.png').read_bytes())})"
        h += (f'<div class="a" style="left:{x0 + x + ges[k][0] * skala:.0f}px;top:{y0 + y + ges[k][1] * skala:.0f}px;width:{w:.0f}px;height:{t:.0f}px;'
              f'background-image:{im};background-size:100% 100%;transform:rotate({r}deg);filter:drop-shadow(8px 14px 10px rgba(40,6,12,.5))"></div>')
    x, y, w, t = (v * skala for v in info['P00'])
    x, y = x0 + x - 34 * skala, y0 + y - 30 * skala
    h += (f'<div class="svg" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{t:.0f}px"><svg viewBox="0 0 {w:.0f} {t:.0f}"><rect x="8" y="8" width="{w - 16:.0f}" height="{t - 16:.0f}" rx="10" '
          f'fill="rgba(255,255,255,.1)" stroke="#FFD23F" stroke-width="9" stroke-dasharray="30 20"/></svg></div>'
          f'<div class="a" style="left:{x:.0f}px;top:{y + t * .5 - 190:.0f}px;width:{w:.0f}px;text-align:center;font-family:Anton;font-size:330px;line-height:1;color:#FFD23F">?</div>')
    return h


CSS = f"""
{font('Anton', 'anton.woff2')}{font('Caveat', 'caveat700.woff2', 700)}{font('Kalam', 'kalam700.woff2', 700)}{font('Plex', 'plex500.woff2', 500)}{font('Plex', 'plex700.woff2', 700)}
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


def latar(c, dalam):
    return (f'<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:{c}"></div>'
            f'<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 36%,rgba(255,255,255,.3),{dalam} 78%)"></div>')


def bawah(tag):
    return f'<div class="t" style="left:70px;top:1614px">{tag}</div><div class="n pill" style="right:70px;top:1606px">@aikepake</div>'


SLIDES = {
    'aikepake-20-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H20_H}px;background-image:{H20}"></div>
<div class="h" style="top:246px;font-size:150px"><span class="k">Kata AI ideku</span></div>
<div class="h" style="top:440px;font-size:170px"><span class="y">jenius!</span></div>
{KAKI.format('gambar AI, ilustrasi')}""",
    'aikepake-20-B': f"""
<div class="p" style="left:0;top:-76px;width:1120px;height:{E20_H}px;background-image:{E20}"></div>
<div class="h" style="top:246px;font-size:140px"><span class="k">Es krim sambal</span></div>
<div class="h" style="top:428px;font-size:150px"><span class="r">terasi?!</span></div>
<div class="a" style="left:150px;top:1214px;width:780px;height:376px;background:#FFFDF6;border-radius:8px;transform:rotate(-3deg);box-shadow:0 30px 54px rgba(50,18,0,.55)">
<div class="svg" style="left:0;top:0;width:780px;height:400px"><svg viewBox="0 0 780 400"><g stroke="#b9cfe6" stroke-width="3"><path d="M0 104H780M0 236H780M0 368H780"/></g><path d="M86 0V400" stroke="#f0a3a0" stroke-width="4"/></svg></div>
<div class="a" style="left:112px;top:24px;font-family:Kalam;font-weight:700;font-size:58px;line-height:1.25;color:#17181C">Nilai ide usahaku</div>
<div class="a" style="left:112px;top:112px;font-family:Kalam;font-weight:700;font-size:104px;line-height:1.25;color:#1E9E5A;white-space:nowrap">AI: jenius!</div>
<div class="a" style="left:112px;top:238px;font-family:Kalam;font-weight:700;font-size:104px;line-height:1.25;color:#E6332D;white-space:nowrap">Ibu: . . .</div></div>
<div class="a" style="left:430px;top:1182px;width:220px;height:62px;background:rgba(255,226,140,.92);transform:rotate(-1deg)"></div>
{bawah('gambar AI, ilustrasi')}""",
    'aikepake-21-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H21_H}px;background-image:{H21}"></div>
<div class="h" style="top:246px;font-size:136px"><span class="k">Yang minta maaf</span></div>
<div class="h" style="top:424px;font-size:140px"><span class="r">kamu, apa AI?!</span></div>
{KAKI.format('gambar AI, surat contoh')}""",
    'aikepake-21-B': f"""
{latar('#1F6F78', 'rgba(2,34,40,.55)')}
<div class="a" style="left:120px;top:262px;width:840px;height:980px;background:#fff;transform:rotate(-2deg);box-shadow:0 36px 64px rgba(0,22,28,.6);font-family:'DejaVu Serif',serif;color:#17181C">
<div class="a" style="left:60px;top:64px;width:720px;white-space:nowrap;font-weight:700;font-size:57px;line-height:1.5"><span style="background:#FFD23F">Tentu! Ini versi yang</span><br><span style="background:#FFD23F">lebih menyesal:</span></div>
<div class="a" style="left:60px;top:326px;font-size:37px;line-height:1.5;width:720px">Yth. Pak Yudi,<br><br>Dengan segala kerendahan hati, saya menyampaikan permohonan maaf yang setulus-tulusnya.<br><br>Mohon maaf atas ketidaknyamanannya.<br><br>Hormat saya,<br>Bayu</div>
<div class="svg" style="left:14px;top:26px;width:812px;height:270px"><svg viewBox="0 0 812 270"><path d="M420 18C180 2 16 50 14 136c-2 92 190 122 400 120 220-2 388-40 386-126C798 46 610 8 330 26" fill="none" stroke="#E6332D" stroke-width="13" stroke-linecap="round"/></svg></div>
<div class="hand" style="left:400px;top:770px;font-size:118px;color:#E6332D;transform:rotate(-7deg)">siapa ini?!</div></div>
<div class="h" style="top:1276px;font-size:132px"><span class="c">Yang minta maaf</span></div>
<div class="h" style="top:1444px;font-size:132px"><span class="r">kamu, apa AI?!</span></div>
<div class="t" style="left:70px;top:1632px">surat contoh</div><div class="n pill" style="right:70px;top:1624px">@aikepake</div>""",
    'aikepake-22-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H22_H}px;background-image:{H22}"></div>
<div class="h" style="top:246px;font-size:150px"><span class="k">Siapa yang</span></div>
<div class="h" style="top:432px;font-size:150px"><span class="r">nyobek, Bu?!</span></div>
{KAKI.format('gambar AI, ilustrasi')}""",
    'aikepake-22-B': f"""
{latar('#9C2F43', 'rgba(44,4,16,.55)')}
{potongan(.77, 169, 276)}
<div class="h" style="top:1290px;font-size:138px"><span class="c">Foto nikahan</span></div>
<div class="h" style="top:1456px;font-size:138px"><span class="y">kok disobek?!</span></div>
<div class="t" style="left:70px;top:1640px">gambar AI, ilustrasi</div><div class="n pill" style="right:70px;top:1632px">@aikepake</div>""",
}

CELLS = ''.join(
    f'<figure style="margin:0"><div class="cell"><div class="slide" data-name="{k}">{v}</div></div>'
    f'<figcaption class="cap">{k}</figcaption></figure>' for k, v in SLIDES.items())

HTML = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul aikepake 20, 21 dan 22</title>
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
