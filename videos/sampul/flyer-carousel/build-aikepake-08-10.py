"""Sampul @aikepake 08, 09 dan 10, gaya A dan B (templat skill flyer-carousel).
Pakai: python3 build-aikepake-08-10.py FOLDER_ASET KELUARAN.html
FOLDER_ASET berisi 08/H1.jpg + 08/K_judul.png, K_min20.png, K_lingkar.png (dari tools/aikepake/lapisan/08),
09/H1.jpg dan 10/H1.jpg."""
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


H8, H8_H = pic('08/H1.jpg', ['08/K_judul.png', '08/K_min20.png', '08/K_lingkar.png'], 70)
H9, H9_H = pic('09/H1.jpg')
H10, H10_H = pic('10/H1.jpg')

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

# 08-B: rekap lembur sobek, ditempel lakban di kardus gudang
KOL = [('Nama', 210), ('Mulai', 200), ('Selesai', 210), ('Lembur', 220)]
BARIS = [('Rian', '17.00', '20.00', '3'), ('Bayu', '21.00', '01.00', '−20'), ('Sari', '18.00', '21.00', '3')]


def rekap():
    h, x = '', 0
    for nama, w in KOL:
        h += (f'<div class="a" style="left:{x}px;top:0;width:{w}px;height:84px;background:#1E9E5A;color:#fff;font-weight:800;font-size:38px;'
              f'line-height:84px;text-align:center;border-right:3px solid #fff;box-sizing:border-box">{nama}</div>')
        x += w
    for r, baris in enumerate(BARIS):
        x, besar = 0, r == 1
        top, hi = [84, 184, 404][r], [100, 220, 100][r]
        for (nama, w), isi in zip(KOL, baris):
            merah = isi.startswith('−')
            fs = 168 if merah else (56 if besar else 40)
            h += (f'<div class="a" style="left:{x}px;top:{top}px;width:{w}px;height:{hi}px;border-right:3px solid #d9d2c3;border-bottom:3px solid #d9d2c3;'
                  f'box-sizing:border-box;text-align:center;line-height:{hi - 4}px;white-space:nowrap;'
                  f'font-family:{"Anton" if merah else "Inter"};font-weight:{400 if merah else 800 if besar else 600};font-size:{fs}px;'
                  f'color:{"#E6332D" if merah else "#17181C" if besar else "#77756d"};{"background:#fff3cf;" if besar else ""}">{isi}</div>')
            x += w
    return h


SOBEK = 'M0 0' + ''.join(f'L{x} {[6, 40, 14, 52, 22, 46][i % 6]}' for i, x in enumerate(range(0, 921, 46))) + 'L920 0Z'

# 10-B: papan PIN di HP, jejak jempol 5-2-8-0
TOMBOL = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '', '0', '']
PIN = '5280'


def papan():
    h = ''
    for i, n in enumerate(TOMBOL):
        if not n:
            continue
        x, y, kena = 46 + (i % 3) * 206, 176 + (i // 3) * 142, n in PIN
        h += (f'<div class="a" style="left:{x}px;top:{y}px;width:188px;height:128px;border-radius:32px;background:{"#FFD23F" if kena else "#2b2f38"};'
              f'color:{"#17181C" if kena else "#8b909b"};font-family:Anton;font-size:82px;line-height:118px;text-align:center">{n}</div>')
        if kena:
            h += (f'<div class="a" style="left:{x + 142}px;top:{y - 14}px;width:58px;height:58px;border-radius:50%;background:#E6332D;color:#fff;'
                  f'font-weight:800;font-size:34px;line-height:57px;text-align:center">{PIN.index(n) + 1}</div>')
    return h


SLIDES = {
    'aikepake-08-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H8_H}px;background-image:{H8}"></div>
<div class="h" style="top:254px;font-size:120px"><span class="k">Lembur 4 jam,</span></div>
<div class="h" style="top:412px;font-size:140px"><span class="r">dihitung &minus;20?</span></div>
<div class="t" style="left:70px;top:626px">gambar AI, contoh data</div><div class="n pill" style="right:70px;top:1748px">@aikepake</div>""",
    'aikepake-08-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#C99A66"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:linear-gradient(160deg,rgba(255,235,205,.28),rgba(90,55,20,.22))"></div>
<div class="a" style="left:470px;top:0;width:140px;height:1920px;background:rgba(240,214,170,.55)"></div>
<div class="a" style="left:80px;top:290px;width:920px;transform:rotate(-2.5deg)">
<div class="a" style="left:0;top:0;width:920px;height:770px;background:#fffdf8;box-shadow:0 28px 54px rgba(23,24,28,.36)"></div>
<div class="a" style="left:0;top:769px;width:920px;height:54px"><svg viewBox="0 0 920 54" width="920" height="54" style="display:block"><path d="{SOBEK}" fill="#fffdf8"/></svg></div>
<div class="a" style="left:40px;top:62px;font-family:Anton;font-size:78px;line-height:1;white-space:nowrap">REKAP LEMBUR</div>
<div class="a" style="right:40px;top:88px;font-family:Plex;font-weight:500;font-size:32px;color:#77756d">contoh data</div>
<div class="a" style="left:40px;top:180px;width:840px;height:504px">{rekap()}</div>
<div class="svg" style="left:632px;top:352px;width:270px;height:232px"><svg viewBox="0 0 270 232"><path d="M60 34C126 2 236 20 256 96C272 178 186 222 112 214C44 206 4 158 14 100C24 46 80 16 150 18" stroke="#E6332D" stroke-width="13" stroke-linecap="round" fill="none"/></svg></div>
<div class="a" style="left:-60px;top:-34px;width:260px;height:72px;background:rgba(236,206,150,.9);transform:rotate(-24deg)"></div>
<div class="a" style="left:726px;top:-40px;width:260px;height:72px;background:rgba(236,206,150,.9);transform:rotate(22deg)"></div>
<div class="hand" style="left:260px;top:688px;font-size:92px;color:#E6332D;transform:rotate(1deg)">kok minus?!</div></div>
<div class="h" style="top:1202px;font-size:142px"><span class="k">Lembur 4 jam,</span></div>
<div class="h" style="top:1390px;font-size:160px"><span class="r">dihitung &minus;20?</span></div>
<div class="n pill" style="right:70px;top:1610px">@aikepake</div>""",
    'aikepake-09-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H9_H}px;background-image:{H9}"></div>
<div class="h" style="top:330px;font-size:138px"><span class="k">Buktinya ada,</span></div>
<div class="h" style="top:512px;font-size:138px"><span class="r">uangnya nggak</span></div>
<div class="svg" style="left:548px;top:1010px;width:130px;height:130px">{CEK}</div>
{KAKI.format('gambar AI, ilustrasi')}""",
    'aikepake-09-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#7DBDBA"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 34%,rgba(255,255,255,.42),rgba(20,60,64,.3) 78%)"></div>
<div class="svg" style="left:390px;top:0;width:300px;height:270px"><svg viewBox="0 0 300 270"><path d="M10 270L150 0L290 270" fill="none" stroke="#5b4a2c" stroke-width="7"/></svg></div>
<div class="a" style="left:200px;top:258px;width:680px;height:800px;background:linear-gradient(135deg,#E9C467,#B07C22 48%,#F0D27E);box-shadow:0 34px 60px rgba(23,40,44,.42)"></div>
<div class="a" style="left:224px;top:282px;width:632px;height:752px;background:linear-gradient(315deg,#E9C467,#A9771F 52%,#F3D98C)"></div>
<div class="a" style="left:256px;top:314px;width:568px;height:688px;background:#8A5F17"></div>
<div class="a" style="left:264px;top:322px;width:552px;height:672px;background:#fff">
<div class="a" style="left:0;top:0;width:552px;height:230px;background:#E6F7EC"></div>
<div class="svg" style="left:201px;top:42px;width:150px;height:150px">{CEK}</div>
<div class="a" style="left:0;width:552px;top:262px;text-align:center;font-weight:700;font-size:40px">Transfer berhasil</div>
<div class="a" style="left:0;width:552px;top:316px;text-align:center;font-weight:800;font-size:84px;letter-spacing:-2px">Rp250.000</div>
<div class="a" style="left:44px;right:44px;top:446px;border-top:4px dashed #ddd5c4"></div>
<div class="a" style="left:44px;top:470px;font-size:34px;font-weight:600;color:#77756d">Jam</div><div class="a" style="right:44px;top:470px;font-size:34px;font-weight:800">11.42</div>
<div class="a" style="left:44px;top:526px;font-size:34px;font-weight:600;color:#77756d">Untuk</div><div class="a" style="right:44px;top:526px;font-size:34px;font-weight:800">Nasi kotak</div>
<div class="a" style="left:0;width:552px;top:584px;text-align:center;font-family:Anton;font-size:50px;letter-spacing:6px;color:#cfc8b8;line-height:1">CONTOH</div></div>
<div class="st" style="left:352px;top:984px;font-size:104px;transform:rotate(-6deg)">Cuma gambar</div>
<div class="h" style="top:1204px;font-size:148px"><span class="k">Buktinya ada,</span></div>
<div class="h" style="top:1396px;font-size:148px"><span class="r">uangnya nggak</span></div>
<div class="n pill" style="right:70px;top:1606px">@aikepake</div>""",
    'aikepake-10-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H10_H}px;background-image:{H10}"></div>
<div class="h" style="top:258px;font-size:122px"><span class="k">PIN-mu ketahuan</span></div>
<div class="h" style="top:418px;font-size:142px"><span class="y">dari jempol?</span></div>
<div class="a" style="left:0;top:618px;width:1080px;text-align:center;font-size:0">{''.join(f'<span style="display:inline-block;width:132px;height:138px;margin:0 9px;border-radius:24px;background:#E6332D;border:6px solid #17181C;box-sizing:border-box;color:#fff;font-family:Anton;font-size:100px;line-height:118px">{d}</span>' for d in PIN)}</div>
{KAKI.format('gambar AI, PIN contoh')}""",
    'aikepake-10-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#1F3F7A"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 34%,rgba(120,170,255,.42),rgba(10,20,48,.35) 76%)"></div>
<div class="a" style="left:188px;top:256px;width:704px;height:960px;border-radius:72px;background:#101114;border:10px solid #3a3e48;box-sizing:border-box;box-shadow:0 34px 60px rgba(5,10,28,.5)">
<div class="a" style="left:0;width:684px;top:44px;text-align:center;font-weight:800;font-size:44px;color:#fff">Masukkan PIN</div>
<div class="a" style="left:0;width:684px;top:112px;text-align:center;font-size:0">{'<i style="display:inline-block;width:26px;height:26px;margin:0 12px;border-radius:50%;background:#fff"></i>' * 4}</div>
{papan()}</div>
<div class="st" style="left:196px;top:1058px;font-size:98px;transform:rotate(-5deg)">Belum terbukti</div>
<div class="h" style="top:1236px;font-size:126px"><span class="c">PIN-mu ketahuan</span></div>
<div class="h" style="top:1402px;font-size:154px"><span class="y">dari jempol?</span></div>
<div class="t" style="left:70px;top:1614px">PIN contoh</div>
<div class="n pill" style="right:70px;top:1606px">@aikepake</div>""",
}

CELLS = ''.join(
    f'<figure style="margin:0"><div class="cell"><div class="slide" data-name="{k}">{v}</div></div>'
    f'<figcaption class="cap">{k}</figcaption></figure>' for k, v in SLIDES.items())

HTML = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul aikepake 08, 09 dan 10</title>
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
