"""Cetak surat, layar kuliah (21) dan potongan foto nikahan (22) ke gambar yang kertasnya sengaja dikosongkan.
Jalankan sesudah siapkan2022.py. Pakai: python3 cetak2022.py FOLDER_KERJA FOLDER_SOBEK [21|22]"""
import pathlib
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

from warp import coef

K, SOBEK = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
MANA = sys.argv[3] if len(sys.argv) > 3 else '2122'
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
TEBAL = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
huruf = ImageFont.truetype


def cetak(foto, im, q, halus=.7, masker=None):
    """tinta di atas kertas: dikalikan supaya cahaya dan jari tetap kelihatan"""
    w, h = im.size
    lay = ImageChops.invert(im).transform(foto.size, Image.PERSPECTIVE, coef(q, [(0, 0), (w, 0), (w, h), (0, h)]), Image.BICUBIC)
    lay = lay.filter(ImageFilter.GaussianBlur(halus))
    if masker:
        m = Image.new('L', foto.size, 0)
        ImageDraw.Draw(m).polygon(masker, fill=255)
        lay = Image.composite(lay, Image.new('RGB', foto.size), m.filter(ImageFilter.GaussianBlur(1)))
    return ImageChops.multiply(foto, ImageChops.invert(lay))


def surat(w, h, kiri, baris, fs, isi_dari, fs2=34):
    """baris pertama (pembuka AI yang ikut kesalin) distabilo, sisanya isi surat yang umum"""
    im = Image.new('RGB', (w, h), 'white')
    d = ImageDraw.Draw(im)
    y = int(h * .035)
    for t in baris:
        f = huruf(TEBAL, fs)
        d.rectangle((kiri - 10, y + fs * .12, kiri + d.textlength(t, font=f) + 12, y + fs * 1.22), fill=(255, 211, 63))
        d.text((kiri, y), t, font=f, fill=(20, 20, 24))
        y += int(fs * 1.3)
    f = huruf(SERIF, fs2)
    y = int(h * isi_dari)
    for t in ('Yth. Pak Yudi,', '', 'Dengan segala kerendahan hati,', 'saya menyampaikan permohonan', 'maaf yang setulus-tulusnya.', '',
              'Mohon maaf atas', 'ketidaknyamanannya.', '', 'Hormat saya,', 'Bayu'):
        d.text((w * .1, y), t, font=f, fill=(40, 40, 46))
        y += int(fs2 * 1.42)
    return im


if '21' in MANA:
    a = K / 'a21'
    h1 = Image.open(a / 'H1.jpg').convert('RGB')
    cetak(h1, surat(900, 1560, 262, ('Tentu! Ini', 'versi yang', 'lebih', 'menyesal:'), 104, .49, 46),
          [(540, 1011), (991, 1008), (1033, 1780), (597, 1843)]).save(a / 'H1S.jpg', quality=94)
    h9 = Image.open(a / 'H9.jpg').convert('RGB')
    cetak(h9, surat(900, 1400, 70, ('Tentu! Ini versi', 'yang lebih', 'menyesal:'), 92, .36, 46),
          [(363, 1925), (566, 1823), (775, 2140), (572, 2242)],
          masker=[(363, 1925), (566, 1823), (664, 1972), (632, 2030), (640, 2098), (478, 2094)]).save(a / 'H9S.jpg', quality=94)
    layar = Image.new('RGB', (1374, 852), 'white')
    d = ImageDraw.Draw(layar)
    for i in range(8):
        y, f1, f2 = 36 + i * 102, huruf(SERIF, 40), huruf(TEBAL, 46)
        d.text((40, y + 4), 'Dear Professor, I want to', font=f1, fill=(120, 120, 126))
        x = 60 + d.textlength('Dear Professor, I want to', font=f1)
        d.rectangle((x, y - 8, x + d.textlength('sincerely apologize', font=f2) + 30, y + 64), fill=(255, 211, 63))
        d.text((x + 15, y), 'sincerely apologize', font=f2, fill=(20, 20, 24))
    h4 = Image.open(a / 'H4.jpg').convert('RGB')
    cetak(h4, layar, [(441, 700), (1128, 701), (1118, 1127), (446, 1126)], .5).save(a / 'H4S.jpg', quality=94)

if '22' in MANA:
    a = K / 'a22'
    F1 = Image.open(SOBEK / 'F1.jpg').convert('RGB')
    KOTAK = {'P00': (0, 0, 491, 642), 'P01': (0, 576, 472, 985), 'P02': (0, 924, 492, 1264), 'P10': (434, 0, 964, 626),
             'P11': (432, 576, 964, 948), 'P12': (454, 912, 964, 1264)}

    def bagian(*nama):
        """gabungan potongan di atas putih, jadi garis sobeknya tetap kelihatan"""
        b = [KOTAK[n] for n in nama]
        k = (min(x[0] for x in b), min(x[1] for x in b), max(x[2] for x in b), max(x[3] for x in b))
        im = Image.new('RGB', (k[2] - k[0], k[3] - k[1]), 'white')
        for n, x in zip(nama, b):
            p = Image.open(SOBEK / f'{n}.png').convert('RGBA')
            im.paste(p, (x[0] - k[0], x[1] - k[1]), p)
        return im

    def tempel(foto, im, q, poli, inset, terang=0, kulit=0):
        """cetak im di dalam poligon kertas, menyisakan serat putih di tepi; terang / kulit = lewati jari (gelap, atau jingga R-B di atas batas)"""
        w, h = im.size
        lay = im.transform(foto.size, Image.PERSPECTIVE, coef(q, [(0, 0), (w, 0), (w, h), (0, h)]), Image.BICUBIC, fillcolor=(255, 255, 255))
        m = Image.new('L', foto.size, 0)
        ImageDraw.Draw(m).polygon(poli, fill=255)
        for _ in range(inset // 4):
            m = m.filter(ImageFilter.MinFilter(9))
        if terang:
            m = ImageChops.multiply(m, foto.convert('L').filter(ImageFilter.MedianFilter(5)).point(lambda v: 255 if v > terang else 0))
        if kulit:
            R, _, B = foto.split()
            jari = ImageChops.subtract(R, B).filter(ImageFilter.GaussianBlur(3)).point(lambda v: 255 if v > kulit else 0)
            jari = jari.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(13))
            m = ImageChops.multiply(m, ImageChops.invert(jari))
        cetakan = ImageChops.multiply(foto.point(lambda v: min(255, int(v * 1.12 + 8))), lay)
        return Image.composite(cetakan, foto, m.filter(ImageFilter.GaussianBlur(1.2)))

    b = lambda h: Image.open(a / f'{h}.jpg').convert('RGB')
    # H1: dua bagian di tangan Rani, muka Ibu tidak ada
    im = b('H1')
    im = tempel(im, bagian('P01', 'P02'), [(100, 1335), (505, 1335), (480, 1914), (108, 1910)],
                [(102, 1345), (150, 1342), (300, 1342), (400, 1345), (490, 1345), (507, 1405), (498, 1470), (475, 1540), (472, 1600), (448, 1660), (450, 1700),
                 (485, 1790), (480, 1860), (468, 1910), (108, 1910), (110, 1750), (120, 1670),
                 (105, 1610), (120, 1540), (105, 1470), (110, 1400)], 16, kulit=82)
    kanan = bagian('P10', 'P11')
    im = tempel(im, kanan.crop((0, 0, 530, 815)), [(566, 1332), (938, 1350), (884, 1906), (530, 1892)],
                [(600, 1340), (700, 1337), (800, 1347), (928, 1357), (935, 1395), (922, 1500), (903, 1550), (913, 1590), (903, 1700), (890, 1780), (876, 1906),
                 (735, 1906), (600, 1888), (547, 1883), (543, 1820), (538, 1730), (530, 1680), (547, 1620), (576, 1560),
                 (565, 1480), (570, 1410), (588, 1360)], 16, kulit=82)
    im.save(a / 'H1S.jpg', quality=94)
    # H7: muka Ibu muda dari dompet Bapak
    tempel(b('H7'), bagian('P00'), [(492, 1215), (1066, 1290), (1034, 2056), (388, 1966)],
           [(504, 1226), (660, 1232), (679, 1254), (791, 1260), (816, 1288), (847, 1270), (955, 1300), (962, 1332), (1008, 1360), (1056, 1352), (1058, 1400),
            (1054, 1505), (1045, 1592), (1016, 1617), (1045, 1661), (1043, 1792), (1016, 1830), (1039, 1880), (1027, 2034), (947, 2050), (735, 2028),
            (547, 1997), (393, 1959), (399, 1899), (410, 1822), (440, 1822), (494, 1798), (500, 1767), (445, 1667), (434, 1611), (462, 1580), (443, 1530),
            (449, 1492), (481, 1474), (468, 1417), (481, 1330)], 16).save(a / 'H7S.jpg', quality=94)
    # H8: foto utuh di bingkai
    q8 = [(867, 1694), (1218, 1690), (1222, 2144), (867, 2148)]
    tempel(b('H8'), F1, q8, q8, 4, 120).save(a / 'H8S.jpg', quality=94)
    # H3: dua potongan di kaleng, H4: lima potongan di kain
    im = b('H3')
    for n, q in (('P10', [(1080, 1617), (1172, 1572), (1250, 1687), (1123, 1692)]), ('P02', [(1068, 1700), (1297, 1692), (1307, 1797), (1085, 1797)])):
        im = tempel(im, bagian(n), q, q, 4)
    im.save(a / 'H3S.jpg', quality=94)
    im = b('H4')
    for n, q in (('P01', [(731, 2088), (814, 2076), (881, 2113), (802, 2142)]), ('P10', [(947, 2090), (1039, 2076), (1122, 2116), (1030, 2134)]),
                 ('P11', [(896, 2173), (993, 2147), (1075, 2188), (968, 2234)]), ('P02', [(825, 2270), (943, 2238), (1031, 2295), (916, 2342)]),
                 ('P12', [(1079, 2242), (1189, 2202), (1281, 2265), (1160, 2307)])):
        im = tempel(im, bagian(n), q, q, 4)
    im.save(a / 'H4S.jpg', quality=94)
