"""Sampul @aikepake 23, 24 dan 25, gaya A dan B (templat skill flyer-carousel).
Pakai: python3 build-aikepake-23-25.py FOLDER_ASET KELUARAN.html
FOLDER_ASET berisi a23/H1.jpg, a23/K1.jpg, a24/H1S.jpg, a24/H2.jpg, a25/H1.jpg (siapkan2325.py + cetak2325.py)."""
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


def potong(name, kotak, width):
    im = Image.open(src / name).convert('RGB').crop(kotak)
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    return url(im), im.height


H23, H23_H = pic('a23/H1.jpg')
K23, _ = pic('a23/K1.jpg', width=1100)
H24, H24_H = pic('a24/H2.jpg')
KD, KD_H = potong('a24/H1S.jpg', (364, 1024, 1480, 2330), 900)
H25, H25_H = pic('a25/H1.jpg', turun=150)
MUKA = ('<path d="M50 20c20 0 30 14 30 32S68 84 50 84 20 70 20 52s10-32 30-32z" fill="#FFE2B8" stroke="#17181C" stroke-width="5"/><path d="M19 50c-4-34 66-34 62 0-12-14-46-16-62 0z" fill="#17181C"/>'
        '<circle cx="39" cy="56" r="5"/><circle cx="61" cy="56" r="5"/><path d="M40 68c6 6 14 6 20 0" fill="none" stroke="#17181C" stroke-width="5" stroke-linecap="round"/>')


def ikon(x, y, s):
    return f'<div class="svg" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px"><svg viewBox="0 0 100 100"><rect width="100" height="100" rx="24" fill="#F0568B"/>{MUKA}</svg></div>'


def bintang(x, y, s):
    d = 'M50 5l14 30 33 4-24 23 6 33-29-16-29 16 6-33L3 39l33-4z'
    return f'<div class="svg" style="left:{x}px;top:{y}px;width:{s * 5.6:.0f}px;height:{s}px"><svg viewBox="0 0 560 100">' + ''.join(
        f'<path transform="translate({i * 112} 0)" d="{d}" fill="{"#F2B01E" if i == 0 else "#d9d4c8"}"/>' for i in range(5)) + '</svg></div>'


def ubin():
    """Dinding dapur Bu Tini, digambar ulang sebagai pola ubin."""
    return ('<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#8FA47E"></div><div class="svg" style="left:0;top:0;width:1080px;height:1920px"><svg viewBox="0 0 1080 1920">'
            '<g stroke="#b9c7a6" stroke-width="7">' + ''.join(f'<path d="M{x} 0V1920"/>' for x in range(0, 1081, 180)) + ''.join(f'<path d="M0 {y}H1080"/>' for y in range(60, 1921, 180))
            + '</g></svg></div><div class="a" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 38%,rgba(255,255,255,.16),rgba(20,34,12,.5) 80%)"></div>')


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
    'aikepake-23-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H23_H}px;background-image:{H23}"></div>
<div class="h" style="top:246px;font-size:146px"><span class="k">Bintang satu?!</span></div>
<div class="h" style="top:428px;font-size:136px"><span class="r">Tinggal tulang!</span></div>
<div class="a" style="left:596px;top:1196px;width:400px;height:390px;background:#fff;transform:rotate(4deg);box-shadow:0 24px 50px rgba(20,10,0,.6)">
<div class="a" style="left:18px;top:18px;width:364px;height:354px;background-image:{K23};background-size:470px 470px;background-position:-20px -72px"></div>
<div class="svg" style="left:18px;top:18px;width:364px;height:354px"><svg viewBox="0 0 364 354"><path d="M176 92C96 74 62 126 74 176c12 54 96 66 142 32 44-34 26-106-60-116" fill="none" stroke="#E6332D" stroke-width="14" stroke-linecap="round"/></svg></div></div>
{KAKI.format('gambar AI, ilustrasi')}""",
    'aikepake-23-B': f"""
{ubin()}
<div class="a" style="left:130px;top:280px;width:820px;height:980px;background:#fff;border-radius:22px;transform:rotate(-2deg);box-shadow:0 34px 60px rgba(14,26,6,.6)">
{bintang(46, 44, 104)}
<div class="a" style="left:46px;top:168px;font-weight:800;font-size:66px;line-height:1.2;white-space:nowrap">Ayamnya dikit banget.</div>
<div class="a" style="left:46px;top:278px;width:728px;height:656px;border-radius:14px;background-image:{K23};background-size:900px 900px;background-position:-60px -116px"></div>
<div class="svg" style="left:46px;top:278px;width:728px;height:656px"><svg viewBox="0 0 728 656"><path d="M330 206C196 160 112 232 124 344c12 108 176 128 262 62 84-66 48-190-106-206" fill="none" stroke="#E6332D" stroke-width="17" stroke-linecap="round"/><path d="M420 392c30 34 50 58 66 92" fill="none" stroke="#E6332D" stroke-width="13" stroke-linecap="round"/></svg></div>
<div class="hand" style="left:236px;top:776px;font-size:100px;color:#E6332D;background:rgba(255,255,255,.9);padding:0 18px 10px;transform:rotate(-4deg)">ayamnya mana?</div></div>
<div class="a" style="left:410px;top:236px;width:250px;height:72px;background:rgba(255,226,140,.94);transform:rotate(-4deg)"></div>
<div class="h" style="top:1296px;font-size:134px"><span class="k">Bintang satu?!</span></div>
<div class="h" style="top:1462px;font-size:132px"><span class="r">Tinggal tulang!</span></div>
<div class="t" style="left:70px;top:1646px">ulasan contoh, gambar AI</div><div class="n pill" style="right:70px;top:1638px">@aikepake</div>""",
    'aikepake-24-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H24_H}px;background-image:{H24}"></div>
<div class="h" style="top:262px;font-size:164px"><span class="k">QRIS kok</span></div>
<div class="h" style="top:462px;font-size:134px"><span class="r">nambah seribu?!</span></div>
<div class="a" style="left:610px;top:1216px;width:380px;height:424px;background-image:{KD};background-size:405px auto;background-position:-16px -10px;clip-path:polygon(1% 1%,96% 1%,98% 100%,0 96%);transform:rotate(3deg)"></div>
<div class="t" style="left:70px;top:1610px">gambar AI, ilustrasi</div><div class="n pill" style="right:70px;top:1602px">@aikepake</div>""",
    'aikepake-24-B': f"""
{latar('#1F57A8', 'rgba(3,18,54,.6)')}
<div class="a" style="left:64px;top:236px;width:900px;height:{KD_H}px;filter:drop-shadow(0 26px 30px rgba(0,10,40,.6));transform:rotate(-5deg)"><div class="a" style="left:0;top:0;width:900px;height:{KD_H}px;background-image:{KD};clip-path:polygon(3% 2%,52% 2%,47% 12%,53% 22%,46% 33%,52% 44%,45% 56%,51% 68%,44% 80%,49% 97%,16% 96%,13% 88%,8% 84%,2% 78%)"></div></div>
<div class="a" style="left:150px;top:268px;width:900px;height:{KD_H}px;filter:drop-shadow(0 26px 30px rgba(0,10,40,.6));transform:rotate(6deg)"><div class="a" style="left:0;top:0;width:900px;height:{KD_H}px;background-image:{KD};clip-path:polygon(53% 2%,94% 2%,96% 97%,50% 97%,45% 80%,52% 68%,46% 56%,53% 44%,47% 33%,54% 22%,48% 12%)"></div></div>
<div class="a" style="left:280px;top:930px;width:520px;height:330px;background:#fff;transform:rotate(-3deg);box-shadow:0 24px 46px rgba(0,10,40,.6);font-family:Plex;font-weight:700">
<div class="a" style="left:0;top:26px;width:520px;text-align:center;font-size:38px">struk QRIS</div><div class="a" style="left:36px;top:92px;width:448px;border-top:5px dashed #b9b4a7"></div>
<div class="a" style="left:36px;top:112px;font-size:44px">potongan:</div><div class="a" style="left:0;top:156px;width:520px;text-align:center;font-family:Anton;font-weight:400;font-size:136px;line-height:1.1;color:#1E9E5A">Rp0</div></div>
<div class="a" style="left:446px;top:898px;width:190px;height:58px;background:rgba(255,226,140,.94);transform:rotate(-6deg)"></div>
<div class="h" style="top:1296px;font-size:140px"><span class="c">QRIS kok</span></div>
<div class="h" style="top:1464px;font-size:134px"><span class="r">nambah seribu?!</span></div>
<div class="t" style="left:70px;top:1648px">gambar AI, struk contoh</div><div class="n pill" style="right:70px;top:1640px">@aikepake</div>""",
    'aikepake-25-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H25_H}px;background-image:{H25}"></div>
<div class="h" style="top:246px;font-size:140px"><span class="k">Saldoku kok</span></div>
<div class="h" style="top:420px;font-size:150px"><span class="r">kepotong?!</span></div>
<div class="a" style="left:80px;top:1262px;width:920px;height:300px;background:#fff;border-radius:46px;box-shadow:0 26px 60px rgba(30,12,0,.6)">{ikon(40, 50, 200)}
<div class="a" style="left:276px;top:34px;font-weight:800;font-size:44px;white-space:nowrap">FotoKartun Pro</div><div class="a" style="left:276px;top:84px;font-family:Anton;font-size:136px;line-height:1.1;color:#E6332D;white-space:nowrap">Rp129.000</div><div class="a" style="left:276px;top:232px;font-weight:700;font-size:38px;color:#55544e;white-space:nowrap">berhasil dibayar</div></div>
<div class="t" style="left:70px;top:1610px">contoh, gambar AI</div><div class="n pill" style="right:70px;top:1602px">@aikepake</div>""",
    'aikepake-25-B': f"""
{latar('#5B3B8C', 'rgba(20,6,48,.6)')}
<div class="a" style="left:180px;top:150px;width:720px;height:1130px;filter:drop-shadow(0 30px 34px rgba(14,2,36,.6));transform:rotate(1.6deg)"><div class="a" style="left:0;top:0;width:720px;height:1130px;background:#fff;clip-path:polygon(0 0,100% 0,100% 98%,95% 100%,90% 98%,85% 100%,80% 98%,75% 100%,70% 98%,65% 100%,60% 98%,55% 100%,50% 98%,45% 100%,40% 98%,35% 100%,30% 98%,25% 100%,20% 98%,15% 100%,10% 98%,5% 100%,0 98%)"></div></div>
<div class="a" style="left:180px;top:150px;width:720px;height:1130px;transform:rotate(1.6deg);font-family:Plex;font-weight:700">
{ikon(54, 126, 130)}<div class="a" style="left:212px;top:134px;font-size:52px;white-space:nowrap">FotoKartun Pro</div><div class="a" style="left:212px;top:200px;font-size:36px;font-weight:500;color:#77756d;white-space:nowrap">struk langganan</div>
<div class="a" style="left:54px;top:292px;width:612px;border-top:5px dashed #b9b4a7"></div>
<div class="a" style="left:54px;top:320px;width:612px;font-size:46px;line-height:1.62"><div>Aplikasi:</div><div style="text-align:right;color:#1E9E5A;font-size:54px;line-height:1.3">sudah dihapus</div><div style="margin-top:22px">Tagihan:</div><div style="text-align:right;color:#E6332D;font-size:62px;line-height:1.3">jalan terus</div></div>
<div class="svg" style="left:196px;top:526px;width:510px;height:170px"><svg viewBox="0 0 510 170"><path d="M270 16C110 4 12 42 14 92c2 52 120 64 250 62 134-2 236-26 234-76C496 28 372 8 214 22" fill="none" stroke="#E6332D" stroke-width="11" stroke-linecap="round"/></svg></div>
<div class="a" style="left:54px;top:736px;width:612px;border-top:5px dashed #b9b4a7"></div>
<div class="a" style="left:54px;top:762px;width:612px;font-size:44px;line-height:1.5"><div style="display:flex;justify-content:space-between"><span>minggu 1</span><span>Rp129.000</span></div><div style="display:flex;justify-content:space-between"><span>minggu 2</span><span>Rp129.000</span></div><div style="display:flex;justify-content:space-between"><span>minggu 3</span><span>Rp129.000</span></div><div style="display:flex;justify-content:space-between;color:#a8a296"><span>minggu 4</span><span>. . .</span></div></div></div>
<div class="h" style="top:1296px;font-size:136px"><span class="c">Saldoku kok</span></div>
<div class="h" style="top:1462px;font-size:140px"><span class="y">kepotong?!</span></div>
<div class="t" style="left:70px;top:1646px">struk contoh</div><div class="n pill" style="right:70px;top:1638px">@aikepake</div>""",
}

CELLS = ''.join(
    f'<figure style="margin:0"><div class="cell"><div class="slide" data-name="{k}">{v}</div></div>'
    f'<figcaption class="cap">{k}</figcaption></figure>' for k, v in SLIDES.items())

HTML = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul aikepake 23, 24 dan 25</title>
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
