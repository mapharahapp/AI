"""Sampul @aikepake 17, 18 dan 19, gaya A dan B (templat skill flyer-carousel).
Pakai: python3 build-aikepake-17-19.py FOLDER_ASET KELUARAN.html
FOLDER_ASET berisi a17/H1.jpg, a18/H1.jpg, a18/F1.jpg, a19/H1.jpg (hasil siapkan1719.py) dan a19/layar.png (hasil layar19.js)."""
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


H17, H17_H = pic('a17/H1.jpg')
H18, H18_H = pic('a18/H1.jpg', turun=70)
H19, H19_H = pic('a19/H1.jpg')
F18, _ = pic('a18/F1.jpg', width=900)
LAYAR, _ = pic('a19/layar.png', width=500)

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


def latar(c, dalam):
    return (f'<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:{c}"></div>'
            f'<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 36%,rgba(255,255,255,.3),{dalam} 78%)"></div>')


def kembang(x, y, r, c, n=14):
    """Kembang api garis di kartu ucapan."""
    import math
    g = ''.join(f'<path d="M{x + r * .34 * math.cos(a):.0f} {y + r * .34 * math.sin(a):.0f}L{x + r * math.cos(a):.0f} {y + r * math.sin(a):.0f}"/>'
                f'<circle cx="{x + r * 1.16 * math.cos(a):.0f}" cy="{y + r * 1.16 * math.sin(a):.0f}" r="7" fill="{c}" stroke="none"/>'
                for a in (2 * math.pi * i / n for i in range(n)))
    return f'<g stroke="{c}" stroke-width="8" stroke-linecap="round">{g}</g>'


def bawah(tag):
    return f'<div class="t" style="left:70px;top:1614px">{tag}</div><div class="n pill" style="right:70px;top:1606px">@aikepake</div>'


SLIDES = {
    'aikepake-17-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H17_H}px;background-image:{H17}"></div>
<div class="h" style="top:270px;font-size:164px"><span class="k">Ini bukan</span></div>
<div class="h" style="top:480px;font-size:176px"><span class="r">ucapan, Bu!</span></div>
{KAKI.format('gambar AI, ilustrasi')}""",
    'aikepake-17-B': f"""
{latar('#6B3FA0', 'rgba(30,8,60,.5)')}
<div class="a" style="left:130px;top:268px;width:820px;height:560px;background:#13294B;border-radius:18px;transform:rotate(-2.4deg);box-shadow:0 34px 60px rgba(20,4,44,.55)">
<div class="svg" style="left:0;top:0;width:820px;height:560px"><svg viewBox="0 0 820 560"><rect x="22" y="22" width="776" height="516" rx="10" fill="none" stroke="#E9B949" stroke-width="5"/>{kembang(130, 140, 74, '#FFD23F')}{kembang(700, 130, 62, '#FF8A5C', 12)}{kembang(706, 420, 70, '#FFD23F')}{kembang(116, 424, 56, '#9ad7f5', 12)}</svg></div>
<div class="hand" style="left:0;top:126px;width:820px;text-align:center;font-size:112px;color:#FFE9A8">Selamat</div>
<div class="hand" style="left:0;top:222px;width:820px;text-align:center;font-size:112px;color:#FFE9A8">Tahun Baru</div>
<div class="a" style="left:0;top:344px;width:820px;text-align:center;font-family:Anton;font-size:140px;line-height:1;color:#fff">2027</div></div>
<div class="a" style="left:90px;top:800px;width:900px;height:330px;border-radius:40px;background:#fff;box-shadow:0 30px 60px rgba(20,4,44,.5)">
<div class="a" style="left:40px;top:40px;width:140px;height:140px;border-radius:28px;background:#E6332D;color:#fff;font-family:Anton;font-size:62px;line-height:132px;text-align:center">APK</div>
<div class="a" style="left:214px;top:44px;font-weight:800;font-size:46px;line-height:1.3;white-space:nowrap">Ucapan_Tahun_Baru</div>
<div class="a" style="left:214px;top:106px;font-weight:800;font-size:46px;line-height:1.3;white-space:nowrap">_2027<span style="background:#FFD23F;padding:0 10px">.apk</span></div>
<div class="a" style="left:40px;top:212px;width:820px;height:86px;border-radius:43px;background:#1E9E5A;color:#fff;font-weight:800;font-size:46px;line-height:80px;text-align:center;box-sizing:border-box;padding-right:330px">Pasang</div></div>
<div class="st" style="left:590px;top:1010px;font-size:112px;transform:rotate(-6deg)">Jangan!</div>
<div class="h" style="top:1212px;font-size:130px"><span class="c">Ini bukan ucapan</span></div>
<div class="h" style="top:1378px;font-size:150px"><span class="r">Ini aplikasi!</span></div>
{bawah('contoh, digambar ulang')}""",
    'aikepake-18-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H18_H}px;background-image:{H18}"></div>
<div class="h" style="top:246px;font-size:158px"><span class="y">40 foto</span></div>
<div class="h" style="top:452px;font-size:158px"><span class="r">Aku: 0</span></div>
{KAKI.format('gambar AI, ilustrasi')}""",
    'aikepake-18-B': f"""
{latar('#2F7A5A', 'rgba(4,40,26,.5)')}
<div class="a" style="left:130px;top:276px;width:820px;height:860px;background:#FFFDF6;transform:rotate(-2.6deg);box-shadow:0 34px 60px rgba(2,28,18,.55)">
<div class="p" style="left:36px;top:36px;width:748px;height:700px;background-image:{F18};background-position:center 40%"></div>
<div class="svg" style="left:530px;top:270px;width:240px;height:466px"><svg viewBox="0 0 240 466"><path d="M14 466V318c0-66 40-100 84-110a72 72 0 1 1 46 0c44 10 84 44 84 110v148z" fill="#FFFDF6" stroke="#E6332D" stroke-width="10" stroke-dasharray="26 18" stroke-linejoin="round"/></svg></div>
<div class="hand" style="left:566px;top:560px;font-size:104px;color:#E6332D">aku?</div>
<div class="hand" style="left:44px;top:752px;font-size:76px;color:#1d3a86">Bakar-bakar 31 Desember</div></div>
<div class="a" style="left:424px;top:244px;width:230px;height:66px;background:rgba(255,226,140,.9);transform:rotate(2deg)"></div>
<div class="h" style="top:1204px;font-size:150px"><span class="y">40 foto,</span></div>
<div class="h" style="top:1392px;font-size:138px"><span class="k">aku nggak ada!</span></div>
{bawah('gambar AI, ilustrasi')}""",
    'aikepake-19-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H19_H}px;background-image:{H19}"></div>
<div class="h" style="top:246px;font-size:122px"><span class="r">Hilang 1 Januari?</span></div>
<div class="h" style="top:1090px;font-size:119px"><span class="y">Ini udah tanggal 1!</span></div>
<div class="t" style="left:70px;top:1614px">gambar AI, ilustrasi</div><div class="n pill" style="left:70px;top:1536px">@aikepake</div>""",
    'aikepake-19-B': f"""
{latar('#F07F4A', 'rgba(110,34,4,.42)')}
<div class="a" style="left:90px;top:272px;width:620px;height:840px;background:#fff;border-radius:18px;transform:rotate(-3deg);box-shadow:0 34px 60px rgba(90,24,0,.45);text-align:center">
<div class="a" style="left:0;top:0;width:620px;height:170px;border-radius:18px 18px 0 0;background:#DE2C26;color:#fff;font-family:Anton;font-size:88px;line-height:162px;white-space:nowrap;text-align:left;box-sizing:border-box;padding-left:44px">JANUARI 2027</div>
<div class="a" style="left:0;top:180px;width:560px;font-family:Anton;font-size:500px;line-height:1;color:#17181C">1</div></div>
<div class="a" style="left:612px;top:340px;width:390px;height:810px;border-radius:52px;background:#17181C;transform:rotate(6deg);box-shadow:0 34px 60px rgba(90,24,0,.5)"><div class="p" style="left:16px;top:16px;width:358px;height:778px;border-radius:38px;background-image:{LAYAR}"></div></div>
<div class="st" style="left:300px;top:930px;font-size:150px;color:#1E9E5A;border-color:#1E9E5A;transform:rotate(-6deg)">Masih ada!</div>
<div class="h" style="top:1204px;font-size:124px"><span class="k">Hilang 1 Januari?</span></div>
<div class="h" style="top:1372px;font-size:118px"><span class="y">Ini udah tanggal 1!</span></div>
{bawah('contoh, digambar sendiri')}""",
}

CELLS = ''.join(
    f'<figure style="margin:0"><div class="cell"><div class="slide" data-name="{k}">{v}</div></div>'
    f'<figcaption class="cap">{k}</figcaption></figure>' for k, v in SLIDES.items())

HTML = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul aikepake 17, 18 dan 19</title>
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
