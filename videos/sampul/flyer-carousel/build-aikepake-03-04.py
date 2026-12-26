"""Sampul @aikepake 03 dan 04, gaya A dan B (templat skill flyer-carousel).
Pakai: python3 build-aikepake-03-04.py FOLDER_ASET KELUARAN.html"""
import base64
import io
import pathlib
import sys

from PIL import Image, ImageFilter

src, out = pathlib.Path(sys.argv[1]), sys.argv[2]
FONTS = pathlib.Path(__file__).resolve().parents[2] / 'tools/aikepake/fonts'


def b64(b):
    return base64.b64encode(b).decode()


def pic(name, width, box=None):
    im = Image.open(src / name).convert('RGB')
    if box:
        im = im.crop([int(v * (im.width if i % 2 == 0 else im.height)) for i, v in enumerate(box)])
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=90)
    return f"url(data:image/jpeg;base64,{b64(buf.getvalue())})"


def font(name, file, weight=400):
    data = b64((FONTS / file).read_bytes())
    return f"@font-face{{font-family:{name};font-weight:{weight};src:url(data:font/woff2;base64,{data}) format('woff2')}}"


def tinggi(name, width, tambah):
    """Gambar dengan dinding atas diperpanjang (baris atas dipantulkan lalu diburamkan)."""
    im = Image.open(src / name).convert('RGB')
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    top = im.crop((0, 0, width, tambah)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(12))
    full = Image.new('RGB', (width, im.height + tambah))
    full.paste(top, (0, 0))
    full.paste(im, (0, tambah))
    buf = io.BytesIO()
    full.save(buf, 'JPEG', quality=90)
    return f"url(data:image/jpeg;base64,{b64(buf.getvalue())})", full.height


H3 = pic('03/H1.jpg', 1536)
H4, H4_H = tinggi('04/H1.jpg', 1242, 70)

CSS = f"""
{font('Anton', 'anton.woff2')}{font('Caveat', 'caveat700.woff2', 700)}
.slide{{background:#F4EFE4;font-family:Inter,system-ui,sans-serif;color:#17181C}}
.p{{position:absolute;background-size:cover;background-position:center}}
.h{{position:absolute;left:0;width:1080px;text-align:center;font-family:Anton;text-transform:uppercase;line-height:1;white-space:nowrap}}
.h span{{display:inline-block;padding:18px 34px 24px}}
.k{{background:#17181C;color:#F4EFE4}} .c{{background:#F4EFE4;color:#17181C}} .r{{background:#E6332D;color:#fff}} .y{{background:#FFD23F;color:#17181C}}
.st{{position:absolute;font-family:Anton;text-transform:uppercase;line-height:1;white-space:nowrap;color:#E6332D;border:16px solid #E6332D;background:rgba(244,239,228,.94);padding:16px 40px 24px}}
.t{{position:absolute;font-weight:600;font-size:28px;color:#fff;background:rgba(23,24,28,.78);padding:9px 18px 10px;border-radius:8px;white-space:nowrap}}
.n{{position:absolute;font-weight:800;font-size:40px;white-space:nowrap}}
.pill{{background:#17181C;color:#fff;padding:8px 24px 10px;border-radius:40px}}
.hand{{position:absolute;font-family:Caveat;font-weight:700;line-height:1.02;white-space:nowrap}}
.ker{{position:absolute;background:#fffdf8;box-shadow:0 28px 54px rgba(23,24,28,.36)}}
.gr{{height:16px;border-radius:8px;background:#e4ddcd;margin-top:16px}}
.brs{{position:absolute;left:0;width:964px;height:118px;display:flex;align-items:center;border-bottom:3px solid #e6e1d5;font-weight:700;font-size:50px;white-space:nowrap}}
.brs span{{padding-left:34px;box-sizing:border-box}}
.svg{{position:absolute}} .svg svg{{width:100%;height:100%;display:block;overflow:visible}}
"""

def garis(*w):
    return ''.join(f'<div class="gr" style="width:{x}%"></div>' for x in w)


def baris(y, a, b, c, x=''):
    return (f'<div class="brs" style="top:{y}px;{x}"><span style="width:390px">{a}</span>'
            f'<span style="width:330px">{b}</span><span style="width:244px;padding:0;text-align:center;font-weight:800">{c}</span></div>')


SLIDES = {
    'aikepake-03-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background-image:{H3}"></div>
<div class="h" style="top:262px;font-size:122px"><span class="k">Jangan</span></div>
<div class="h" style="top:432px;font-size:156px"><span class="k">tanda tangan</span></div>
<div class="st" style="left:52px;top:1090px;font-size:250px;transform:rotate(-8deg)">Dulu!</div>
<div class="t" style="left:70px;top:1610px">gambar AI, ilustrasi</div>
<div class="n pill" style="right:70px;top:1602px">@aikepake</div>""",
    'aikepake-03-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#F2B632"></div>
<div class="ker" style="left:130px;top:280px;width:800px;height:850px;transform:rotate(-3deg);padding:52px 62px;box-sizing:border-box">
<div style="font-weight:800;font-size:46px;text-align:center">PERJANJIAN KERJA</div>
<div style="font-weight:600;font-size:28px;text-align:center;color:#77756d;margin-top:8px">kontrak contoh</div>
<div style="margin-top:36px">{garis(100, 94, 60)}</div>
<div style="font-weight:800;font-size:34px;margin-top:40px">Pasal 4</div>
<div style="font-weight:700;font-size:46px;line-height:1.36;margin-top:12px">Pekerja <span style="background:#ffc9c5">tidak mendapatkan uang kompensasi</span> dalam bentuk apa pun.</div>
<div style="margin-top:34px">{garis(100, 90, 96)}</div>
<div style="position:absolute;left:62px;bottom:46px;font-weight:600;font-size:30px;color:#77756d">Tanda tangan: ......................</div></div>
<div style="position:absolute;left:626px;top:790px;width:370px;height:330px;background:#ff9fb4;transform:rotate(6deg);box-shadow:0 18px 34px rgba(23,24,28,.34)">
<div style="position:absolute;left:120px;top:-26px;width:140px;height:50px;background:rgba(255,255,255,.62);transform:rotate(-3deg)"></div>
<div class="hand" style="left:0;width:370px;text-align:center;top:72px;font-size:86px">isinya<br>sama, kok!</div></div>
<div class="h" style="top:1180px;font-size:134px"><span class="k">Tanda tangan?</span></div>
<div class="h" style="top:1366px;font-size:166px"><span class="r">Jangan dulu!</span></div>
<div class="n" style="right:70px;top:1616px">@aikepake</div>""",
    'aikepake-04-A': f"""
<div class="p" style="left:-108px;top:0;width:1242px;height:{H4_H}px;background-image:{H4}"></div>
<div class="h" style="top:262px;font-size:132px"><span class="k">Jangan suruh AI</span></div>
<div class="h" style="top:442px;font-size:170px"><span class="r">ngitung!</span></div>
<div class="t" style="left:70px;top:1610px">gambar AI, ilustrasi</div>
<div class="n pill" style="right:70px;top:1602px">@aikepake</div>""",
    'aikepake-04-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#F07A2B"></div>
<div class="ker" style="left:58px;top:290px;width:964px;height:668px;transform:rotate(-2.5deg);border-radius:18px;overflow:hidden">
{baris(0, 'NAMA', 'TGL MASUK', 'TAHUN', 'background:#1E9E5A;color:#fff;font-weight:800;font-size:42px;border:0')}
{baris(118, 'Karyawan 6', '16/06/2022', '4')}{baris(236, 'Karyawan 7', '27/06/2015', '11')}
{baris(354, 'Karyawan 8', '29/12/2021', '', 'background:#fff0b8;height:196px;font-size:48px')}
{baris(550, 'Karyawan 9', '09/11/2014', '12', 'border:0')}
<div class="svg" style="left:718px;top:352px;width:240px;height:196px"><svg viewBox="0 0 270 220"><text x="62" y="146" text-anchor="middle" font-family="Anton" font-size="118" fill="#17181C">5</text><path d="M14 148L112 38M18 44L108 150" stroke="#E6332D" stroke-width="16" stroke-linecap="round" fill="none"/><text x="196" y="154" text-anchor="middle" font-family="Anton" font-size="140" fill="#1E9E5A">4</text><path d="M196 4C262 6 272 70 262 116C252 176 214 192 184 184C132 172 128 110 136 68C142 28 168 4 214 10" stroke="#1E9E5A" stroke-width="12" stroke-linecap="round" fill="none"/></svg></div></div>
<div style="position:absolute;left:90px;top:884px;width:440px;height:260px;background:#FFD23F;transform:rotate(-5deg);box-shadow:0 18px 34px rgba(23,24,28,.34)">
<div style="position:absolute;left:150px;top:-26px;width:140px;height:50px;background:rgba(255,255,255,.62);transform:rotate(3deg)"></div>
<div class="hand" style="left:0;width:440px;text-align:center;top:60px;font-size:72px">genap 5 tahun<br>baru besok!</div></div>
<div class="h" style="top:1196px;font-size:138px"><span class="k">Jangan suruh AI</span></div>
<div class="h" style="top:1388px;font-size:176px"><span class="c">ngitung!</span></div>
<div class="t" style="left:70px;top:1622px">data contoh</div>
<div class="n" style="right:70px;top:1616px">@aikepake</div>""",
}

CELLS = ''.join(
    f'<figure style="margin:0"><div class="cell"><div class="slide" data-name="{k}">{v}</div></div>'
    f'<figcaption class="cap">{k}</figcaption></figure>' for k, v in SLIDES.items())

HTML = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul aikepake 03 dan 04</title>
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
