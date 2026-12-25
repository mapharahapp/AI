"""Sampul @aikepake 01 dan 02, gaya A dan B (templat skill flyer-carousel).
Pakai: python3 build-aikepake-01-02.py FOLDER_ASET KELUARAN.html"""
import base64
import io
import pathlib
import sys

from PIL import Image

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


H1 = pic('01/H1.jpg', 1500)
BANNER = pic('art-ai.png', 1400)
E1 = pic('02/E1.jpg', 1530)
E1_CROP = pic('02/E1.jpg', 1336, (0, .30, 1, .822))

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
.eye{{position:absolute;width:34px;height:34px;box-sizing:border-box;border-radius:50%;background:#d8d4c8;border:9px solid #8c887c}}
"""

EYES = ''.join(f'<div class="eye" style="left:{x}px;top:{y}px"></div>' for x, y in ((16, 14), (914, 14), (16, 642), (914, 642)))

SLIDES = {
    'aikepake-01-A': f"""
<div class="p" style="left:-190px;top:-20px;width:1460px;height:2600px;background-image:{H1}"></div>
<div class="h" style="top:272px;font-size:158px"><span class="k">Spanduknya</span></div>
<div class="h" style="top:480px;font-size:158px"><span class="k">pakai AI?</span></div>
<div class="st" style="left:56px;top:1000px;font-size:292px;transform:rotate(-8deg)">Skip!</div>
<div class="t" style="left:70px;top:1610px">gambar AI, ilustrasi</div>
<div class="n pill" style="right:70px;top:1602px">@aikepake</div>""",
    'aikepake-01-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:880px;background:#8fb3ba"></div>
<div class="p" style="left:0;top:872px;width:1080px;height:14px;background:#5d7f86"></div>
<div style="position:absolute;left:58px;top:300px;width:964px;height:690px;transform:rotate(-3deg);box-shadow:0 26px 50px rgba(23,24,28,.38)">
<div class="p" style="left:0;top:0;width:964px;height:690px;background-image:{BANNER}"></div>{EYES}</div>
<div style="position:absolute;left:560px;top:760px;width:400px;height:360px;background:#FFD23F;transform:rotate(5deg);box-shadow:0 18px 34px rgba(23,24,28,.34)">
<div style="position:absolute;left:130px;top:-26px;width:140px;height:50px;background:rgba(255,255,255,.62);transform:rotate(-3deg)"></div>
<div class="hand" style="left:34px;top:60px;font-size:86px">fotonya AI?<br>gue skip<br>warungnya!</div></div>
<div class="h" style="top:1180px;font-size:146px"><span class="k">Spanduknya AI?</span></div>
<div class="h" style="top:1374px;font-size:196px"><span class="r">Skip!</span></div>
<div class="t" style="left:70px;top:1622px">gambar AI, ilustrasi</div>
<div class="n" style="right:70px;top:1616px">@aikepake</div>""",
    'aikepake-02-A': f"""
<div class="p" style="left:-200px;top:-280px;width:1500px;height:2667px;background-image:{E1}"></div>
<div class="h" style="top:272px;font-size:164px"><span class="k">Kuenya</span></div>
<div class="h" style="top:486px;font-size:200px"><span class="r">hancur?</span></div>
<div style="position:absolute;left:375px;top:1062px;width:420px;height:420px;box-sizing:border-box;border:20px solid #FFD23F;border-radius:50%"></div>
<div class="h" style="top:1444px;font-size:134px"><span class="y">Cek dulu!</span></div>
<div class="t" style="left:70px;top:1622px">gambar AI, ilustrasi</div>
<div class="n pill" style="right:70px;top:1612px">@aikepake</div>""",
    'aikepake-02-B': f"""
<div class="p" style="left:0;top:0;width:1080px;height:1920px;background:#3f6b52"></div>
<div style="position:absolute;left:170px;top:276px;width:740px;height:830px;background:#fffdf6;transform:rotate(-3deg);box-shadow:0 28px 54px rgba(0,0,0,.42)">
<div class="p" style="left:36px;top:36px;width:668px;height:620px;background-image:{E1_CROP}"></div>
<div class="hand" style="left:0;width:740px;text-align:center;top:708px;font-size:96px">kok dalamnya putih?</div>
<div style="position:absolute;left:290px;top:-30px;width:170px;height:58px;background:rgba(255,233,150,.85);transform:rotate(2deg)"></div></div>
<div class="st" style="left:214px;top:728px;font-size:112px;transform:rotate(-9deg)">Asli atau AI?</div>
<div class="h" style="top:1156px;font-size:150px"><span class="c">Kuenya hancur?</span></div>
<div class="h" style="top:1360px;font-size:190px"><span class="y">Cek dulu!</span></div>
<div class="t" style="left:70px;top:1622px">gambar AI, ilustrasi</div>
<div class="n" style="right:70px;top:1616px;color:#F4EFE4">@aikepake</div>""",
}

CELLS = ''.join(
    f'<figure style="margin:0"><div class="cell"><div class="slide" data-name="{k}">{v}</div></div>'
    f'<figcaption class="cap">{k}</figcaption></figure>' for k, v in SLIDES.items())

HTML = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sampul aikepake 01 dan 02</title>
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
