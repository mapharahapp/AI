"""Sampul @aikepake 14, 15 dan 16, gaya A dan B (templat skill flyer-carousel).
Pakai: python3 build-aikepake-14-16.py FOLDER_ASET KELUARAN.html
FOLDER_ASET berisi a14/H1.jpg, a15/H1.jpg, a15/P_jagung.jpg, a15/P_daging.jpg, dan a16/H1.jpg (hasil siapkan1416.py)."""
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


H14, H14_H = pic('a14/H1.jpg')
H15, H15_H = pic('a15/H1.jpg')
H16, H16_H = pic('a16/H1.jpg', turun=210)
JAGUNG, _ = pic('a15/P_jagung.jpg', width=400)
DAGING, _ = pic('a15/P_daging.jpg', width=400)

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

def baris(y, bulan, isi='', c='#1d3a86'):
    """Satu baris formulir hasil kerja: nama bulan cetak, isinya tulisan tangan."""
    return (f'<div class="a" style="left:56px;top:{y}px;font-weight:700;font-size:44px;white-space:nowrap">{bulan}</div>'
            f'<div class="a" style="left:290px;top:{y + 56}px;width:440px;height:4px;background:#b9b2a1"></div>'
            f'<div class="hand" style="left:310px;top:{y - 24}px;font-size:80px;color:{c}">{isi}</div>')


def beli(y, nama, rp):
    return (f'<div class="a" style="left:52px;top:{y}px;font-family:Plex;font-weight:700;font-size:44px;white-space:nowrap">{nama}</div>'
            f'<div class="a" style="right:52px;top:{y}px;font-family:Plex;font-weight:700;font-size:44px;white-space:nowrap">{rp}</div>')


KOTAKMEJA = ''.join(f'<div class="a" style="left:0;top:{y}px;width:1080px;height:90px;background:rgba(255,255,255,.1)"></div>' for y in range(0, 1920, 180)) + \
            ''.join(f'<div class="a" style="left:{x}px;top:0;width:90px;height:1920px;background:rgba(255,255,255,.1)"></div>' for x in range(0, 1080, 180))
NO = '08&bull;&bull; &bull;&bull;&bull;&bull; &bull;&bull;&bull;&bull;'
BINTANG = '<svg viewBox="0 0 48 48"><path d="M24 3c2 13 8 19 21 21-13 2-19 8-21 21-2-13-8-19-21-21 13-2 19-8 21-21z" fill="#17181C"/></svg>'

SLIDES = {
    'aikepake-14-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H14_H}px;background-image:{H14}"></div>
<div class="h" style="top:246px;font-size:128px"><span class="k">Setahun ini</span></div>
<div class="h" style="top:410px;font-size:150px"><span class="y">ngapain aja?!</span></div>
{KAKI.format('gambar AI, ilustrasi')}""",
    'aikepake-14-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#1D3557"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 36%,rgba(140,185,235,.42),rgba(6,14,30,.42) 78%)"></div>
<div class="a" style="left:560px;top:270px;width:440px;height:620px;background:#C99A5B;transform:rotate(9deg);box-shadow:0 24px 50px rgba(4,10,22,.5)"></div>
<div class="a" style="left:120px;top:262px;width:790px;height:830px;background:#FFFDF6;transform:rotate(-2.4deg);box-shadow:0 34px 60px rgba(4,10,22,.55)">
<div class="a" style="left:56px;top:44px;font-family:Anton;font-size:78px;line-height:1.1;white-space:nowrap">HASIL KERJA 2026</div>
<div class="a" style="left:56px;top:148px;width:678px;height:8px;background:#17181C"></div>
{baris(186, 'Januari', 'hmm...')}{baris(278, 'Maret', '???', '#E6332D')}{baris(370, 'Juni', 'lupa')}{baris(462, 'Agustus', '???', '#E6332D')}{baris(554, 'Oktober', 'lupa juga')}{baris(646, 'Desember', 'minggu lalu')}
</div>
<div class="st" style="left:566px;top:1002px;font-size:118px;transform:rotate(-5deg)">Kosong!</div>
<div class="h" style="top:1204px;font-size:130px"><span class="c">Minta naik gaji?</span></div>
<div class="h" style="top:1378px;font-size:104px"><span class="y">Setahun ngapain aja?!</span></div>
<div class="t" style="left:70px;top:1614px">contoh</div><div class="n pill" style="right:70px;top:1606px">@aikepake</div>""",
    'aikepake-15-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H15_H}px;background-image:{H15}"></div>
<div class="h" style="top:246px;font-size:132px"><span class="k">1 jagung =</span></div>
<div class="h" style="top:414px;font-size:166px"><span class="y">R<span style="padding:0;text-transform:none">p</span>75.000?!</span></div>
{KAKI.format('gambar AI, ilustrasi · harga contoh')}""",
    'aikepake-15-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#1F9C93"></div>{KOTAKMEJA}
<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 36%,rgba(255,255,255,.26),rgba(2,40,38,.42) 78%)"></div>
<div class="a" style="left:120px;top:262px;width:640px;height:880px;background:#FFFEFA;transform:rotate(-3deg);box-shadow:0 34px 60px rgba(2,30,28,.5)">
<div class="a" style="left:0;top:40px;width:640px;text-align:center;font-family:Plex;font-weight:700;font-size:50px">BAKAR-BAKAR</div>
<div class="a" style="left:52px;top:122px;width:536px;height:5px;background:#17181C"></div>
{beli(156, 'DAGING 2 PAK', '220.000')}{beli(232, 'JAGUNG 4', '20.000')}{beli(308, 'ARANG, SAUS', '35.000')}{beli(384, 'MINUMAN 2', '25.000')}
<div class="a" style="left:52px;top:468px;width:536px;height:5px;background:#17181C"></div>
<div class="a" style="left:52px;top:496px;font-family:Plex;font-weight:700;font-size:64px">TOTAL</div><div class="a" style="right:52px;top:496px;font-family:Plex;font-weight:700;font-size:64px">300.000</div>
<div class="hand" style="left:48px;top:596px;font-size:118px;color:#1d3a86">&divide; 4 orang</div>
<div class="hand" style="left:48px;top:712px;font-size:150px;color:#E6332D">= 75.000?!</div></div>
<div class="p" style="left:778px;top:300px;width:250px;height:250px;border-radius:50%;border:12px solid #fff;background-image:{DAGING};box-shadow:0 20px 40px rgba(2,30,28,.5)"></div>
<div class="p" style="left:778px;top:810px;width:250px;height:250px;border-radius:50%;border:12px solid #FFD23F;background-image:{JAGUNG};box-shadow:0 20px 40px rgba(2,30,28,.5)"></div>
<div class="h" style="top:1204px;font-size:136px"><span class="k">Makan 1 jagung,</span></div>
<div class="h" style="top:1378px;font-size:124px"><span class="y">bayar R<span style="padding:0;text-transform:none">p</span>75.000?!</span></div>
<div class="t" style="left:70px;top:1614px">gambar AI, struk contoh</div><div class="n pill" style="right:70px;top:1606px">@aikepake</div>""",
    'aikepake-16-A': f"""
<div class="p" style="left:0;top:0;width:1080px;height:{H16_H}px;background-image:{H16}"></div>
<div class="h" style="top:246px;font-size:116px"><span class="k">Dari Google,</span></div>
<div class="h" style="top:392px;font-size:132px"><span class="r">kok penipu?!</span></div>
{KAKI.format('gambar AI, ilustrasi')}""",
    'aikepake-16-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#E8AE1B"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 36%,rgba(255,244,200,.6),rgba(120,70,0,.34) 80%)"></div>
<div class="a" style="left:80px;top:262px;width:920px;height:124px;border-radius:62px;background:#fff;box-shadow:0 16px 36px rgba(80,48,0,.3)"></div>
<div class="svg" style="left:118px;top:292px;width:64px;height:64px"><svg viewBox="0 0 64 64"><circle cx="27" cy="27" r="18" fill="none" stroke="#77756d" stroke-width="7"/><path d="M41 41l16 16" stroke="#77756d" stroke-width="7" stroke-linecap="round"/></svg></div>
<div class="a" style="left:206px;top:292px;font-weight:700;font-size:48px;white-space:nowrap">nomor cs aplikasi pembayaran</div>
<div class="a" style="left:80px;top:424px;width:920px;height:640px;border-radius:44px;background:#fff;box-shadow:0 30px 60px rgba(80,48,0,.36)"></div>
<div class="svg" style="left:132px;top:476px;width:62px;height:62px">{BINTANG}</div>
<div class="a" style="left:216px;top:472px;font-weight:800;font-size:58px;white-space:nowrap">Ringkasan AI</div>
<div class="a" style="left:132px;top:580px;width:820px;font-weight:700;font-size:58px;line-height:1.3">Untuk masalah saldo, hubungi CS di nomor:</div>
<div class="a" style="left:132px;top:770px;width:816px;height:180px;border-radius:32px;background:#e2f4e6;border:8px solid #1E9E5A;font-family:Plex;font-weight:700;font-size:74px;line-height:160px;text-align:center;white-space:nowrap">{NO}</div>
<div class="st" style="left:390px;top:880px;font-size:180px;border-width:16px;transform:rotate(-6deg)">Penipu!</div>
<div class="h" style="top:1204px;font-size:136px"><span class="k">Dari Google,</span></div>
<div class="h" style="top:1378px;font-size:150px"><span class="r">kok penipu?!</span></div>
<div class="t" style="left:70px;top:1614px">contoh, digambar ulang</div><div class="n pill" style="right:70px;top:1606px">@aikepake</div>""",
}

CELLS = ''.join(
    f'<figure style="margin:0"><div class="cell"><div class="slide" data-name="{k}">{v}</div></div>'
    f'<figcaption class="cap">{k}</figcaption></figure>' for k, v in SLIDES.items())

HTML = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul aikepake 14, 15 dan 16</title>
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
