"""Sampul @aikepake 05, 06 dan 07, gaya A dan B (templat skill flyer-carousel).
Pakai: python3 build-aikepake-05-07.py FOLDER_ASET KELUARAN.html
FOLDER_ASET berisi 05/H1.jpg, 06/H1.jpg, 06/nota.jpg dan 07/H1.jpg.
06/nota.jpg adalah nota06.html di atas meja kayu (1080x1920); salinannya ada di folder ini: aikepake-06-nota-meja.jpg."""
import base64
import io
import pathlib
import sys

from PIL import Image, ImageFilter

src, out = pathlib.Path(sys.argv[1]), sys.argv[2]
FONTS = pathlib.Path(__file__).resolve().parents[2] / 'tools/aikepake/fonts'


def b64(b):
    return base64.b64encode(b).decode()


def pic(name, width):
    im = Image.open(src / name).convert('RGB')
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


H5 = pic('05/H1.jpg', 1080)
H6 = pic('06/H1.jpg', 1080)
NOTA = pic('06/nota.jpg', 1080)
H7, H7_H = tinggi('07/H1.jpg', 1080, 80)

CSS = f"""
{font('Anton', 'anton.woff2')}{font('Caveat', 'caveat700.woff2', 700)}{font('Plex', 'plex500.woff2', 500)}{font('Plex', 'plex700.woff2', 700)}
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
.a{{position:absolute}}
.svg{{position:absolute}} .svg svg{{width:100%;height:100%;display:block;overflow:visible}}
.rw{{display:flex;justify-content:space-between;align-items:center;height:76px;font-family:Plex;font-weight:500;font-size:38px;white-space:nowrap}}
.rw b{{font-weight:700}}
.dash{{height:0;border-top:4px dashed #17181C;margin:14px 0}}
"""

# kalender Desember 2026: tanggal 1 jatuh hari Selasa; 24 cuti bersama, 25 libur nasional (SKB 3 Menteri)
KW, CH = 860, 98
CW = KW / 7


def kalender():
    h = (f'<div class="a" style="left:0;top:0;width:{KW}px;height:104px;background:#E6332D;color:#fff;font-family:Anton;'
         f'font-size:62px;line-height:102px;text-align:center;letter-spacing:1px">DESEMBER 2026</div>')
    for j, x in enumerate(['Min', 'Sen', 'Sel', 'Rab', 'Kam', 'Jum', 'Sab']):
        h += (f'<div class="a" style="left:{j * CW:.1f}px;top:104px;width:{CW:.1f}px;height:60px;line-height:60px;'
              f'text-align:center;font-weight:800;font-size:30px;color:{"#77756d" if j else "#E6332D"}">{x}</div>')
    for d in range(1, 32):
        k = d + 1
        c, r = k % 7, k // 7
        merah = c == 0 or d == 25
        h += (f'<div class="a" style="left:{c * CW:.1f}px;top:{164 + r * CH}px;width:{CW:.1f}px;height:{CH}px;'
              f'border-top:2px solid #e6e1d5;box-sizing:border-box;text-align:center;font-family:Anton;font-size:56px;'
              f'line-height:{CH - 2}px;color:{"#E6332D" if merah else "#17181C"};{"background:#ffe9a6;" if d == 24 else ""}">{d}</div>')
    return h


def struk(rows):
    return ''.join(f'<div class="rw"><span>{a}</span><b style="color:{"#E6332D" if i else "#17181C"}">{b}</b></div>'
                   for i, (a, b) in enumerate(rows))


ZIG = ''.join(f'L{x} {24 if i % 2 else 0}' for i, x in enumerate(range(0, 681, 34)))

SLIDES = {
    'aikepake-05-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1924px;background-image:{H5}"></div>
<div class="h" style="top:262px;font-size:140px"><span class="k">&ldquo;Tanggal 31</span></div>
<div class="h" style="top:444px;font-size:150px"><span class="y">libur, nggak?&rdquo;</span></div>
<div class="st" style="left:372px;top:1276px;font-size:190px;transform:rotate(-6deg)">Kerja!</div>
<div class="t" style="left:70px;top:1610px">gambar AI, ilustrasi</div>
<div class="n pill" style="right:70px;top:1602px">@aikepake</div>""",
    'aikepake-05-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#1E8F5A"></div>
<div class="ker" style="left:110px;top:262px;width:{KW}px;height:{164 + 5 * CH}px;transform:rotate(-2.5deg);border-radius:18px;overflow:hidden">
{kalender()}
<div class="svg" style="left:{4.5 * CW - 84:.0f}px;top:{164 + 4.5 * CH - 62:.0f}px;width:168px;height:124px"><svg viewBox="0 0 168 124"><path d="M40 22C76 2 146 10 156 56C164 98 112 120 70 116C26 112 2 80 12 48C20 24 50 10 84 12" stroke="#17181C" stroke-width="10" stroke-linecap="round" fill="none"/></svg></div></div>
<div class="a" style="left:84px;top:968px;width:470px;height:212px;background:#FFD23F;border:6px solid #17181C;border-radius:20px;box-sizing:border-box;transform:rotate(-5deg);box-shadow:0 18px 34px rgba(23,24,28,.34)">
<div class="a" style="left:118px;top:14px;height:172px;border-left:5px dashed #17181C"></div>
<div class="a" style="left:0;top:58px;width:118px;text-align:center;font-family:Anton;font-size:72px;line-height:1">1</div>
<div class="a" style="left:146px;top:18px;font-weight:800;font-size:30px;letter-spacing:3px">KUPON</div>
<div class="a" style="left:144px;top:50px;font-family:Anton;font-size:104px;line-height:1">CUTI</div>
<div class="a" style="left:146px;top:156px;font-weight:800;font-size:28px">1 hari kerja</div></div>
<div class="hand" style="left:606px;top:984px;font-size:88px;color:#fff;transform:rotate(4deg)">tanggal 31<br>masih kerja!</div>
<div class="h" style="top:1210px;font-size:136px"><span class="k">Nanya libur?</span></div>
<div class="h" style="top:1398px;font-size:166px"><span class="y">Ajukan cuti!</span></div>
<div class="n" style="right:70px;top:1616px;color:#fff">@aikepake</div>""",
    'aikepake-06-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1924px;background-image:{H6}"></div>
<div class="h" style="top:300px;font-size:132px"><span class="k">&ldquo;Notanya sobek,</span></div>
<div class="h" style="top:476px;font-size:152px"><span class="r">utang lunas?&rdquo;</span></div>
<div class="t" style="left:70px;top:1610px">gambar AI, ilustrasi</div>
<div class="n pill" style="right:70px;top:1602px">@aikepake</div>""",
    'aikepake-06-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background-image:{NOTA}"></div>
<div class="svg" style="left:640px;top:772px;width:250px;height:170px"><svg viewBox="0 0 250 170"><path d="M58 30C110 4 214 12 234 74C248 132 172 164 108 158C44 152 6 112 18 66C28 34 72 14 126 16" stroke="#E6332D" stroke-width="13" stroke-linecap="round" fill="none"/></svg></div>
<div class="st" style="left:178px;top:1012px;font-size:96px;border-width:13px;padding:14px 34px 20px;transform:rotate(-4deg)">Tidak terbaca</div>
<div class="h" style="top:1214px;font-size:132px"><span class="k">Notanya sobek,</span></div>
<div class="h" style="top:1398px;font-size:164px"><span class="y">utang lunas?</span></div>
<div class="t" style="left:70px;top:1622px">nota contoh</div>
<div class="n pill" style="right:70px;top:1614px">@aikepake</div>""",
    'aikepake-07-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H7_H}px;background-image:{H7}"></div>
<div class="h" style="top:262px;font-size:120px"><span class="k">&ldquo;Laku 50 bungkus,</span></div>
<div class="h" style="top:426px;font-size:140px"><span class="r">untung segini?&rdquo;</span></div>
<div class="t" style="left:70px;top:1610px">gambar AI, ilustrasi</div>
<div class="n pill" style="right:70px;top:1602px">@aikepake</div>""",
    'aikepake-07-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#FFD23F"></div>
<div class="a" style="left:200px;top:250px;width:680px;transform:rotate(2.5deg)">
<div style="background:#fffdf8;padding:34px 44px 30px;box-shadow:0 28px 54px rgba(23,24,28,.3)">
<div style="font-family:Plex;font-weight:700;font-size:44px;text-align:center">KERIPIK, 1 BUNGKUS</div>
<div style="font-family:Plex;font-weight:500;font-size:30px;text-align:center;color:#77756d;margin-top:4px">hitungan contoh</div>
<div class="dash"></div>
{struk([('Harga jual', '20.000'), ('Bahan', '-9.000'), ('Kemasan', '-2.000'), ('Admin 10%', '-2.000'), ('Gratis ongkir 9,5%', '-1.900'), ('Proses pesanan', '-1.250')])}
<div class="dash"></div>
<div style="display:flex;justify-content:space-between;align-items:center;height:170px"><span style="font-family:Plex;font-weight:700;font-size:56px">SISA</span><span style="font-family:Anton;font-size:128px;line-height:1;color:#E6332D;margin-right:30px">3.850</span></div></div>
<div style="height:24px"><svg viewBox="0 0 680 24" width="680" height="24" style="display:block"><path d="M0 0{ZIG}L680 0Z" fill="#fffdf8"/></svg></div>
<div class="svg" style="left:262px;top:640px;width:410px;height:206px"><svg viewBox="0 0 400 190"><path d="M86 30C170 2 350 14 382 86C400 150 280 184 178 178C76 172 8 130 22 76C34 38 110 16 206 18" stroke="#17181C" stroke-width="12" stroke-linecap="round" fill="none"/></svg></div></div>
<div class="h" style="top:1200px;font-size:124px"><span class="k">Laku 50 bungkus,</span></div>
<div class="h" style="top:1376px;font-size:150px"><span class="r">untung segini?</span></div>
<div class="n" style="right:70px;top:1616px">@aikepake</div>""",
}

CELLS = ''.join(
    f'<figure style="margin:0"><div class="cell"><div class="slide" data-name="{k}">{v}</div></div>'
    f'<figcaption class="cap">{k}</figcaption></figure>' for k, v in SLIDES.items())

HTML = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul aikepake 05, 06 dan 07</title>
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
