"""Render a Titik Heran short: Pixabay b-roll + Akram VO + word subtitles + big title cards.
usage: python3 render.py 05|06|07|08|09|10|11|12|13|14|15|16|17|18|19|20|21|22|23|24|25|26|27|28|29|30|31|32|33|34|35|36|37|38|39|40|41|42|43|44|45|46|47|48|49|50|...|68 [plan|subs]   (run in the episode work dir: clips/, img/, voNN.mp3, wNN.json)
From episode 09 on (STYLE 2): long VO pauses are tightened, the VO is mastered louder (two-pass loudnorm),
the spoken caption word turns yellow, title cards pop in, every shot gets a slow push-in and a colour grade,
and shot/title times can be word anchors: "danau#2" = start of the 2nd "danau", "batu>" = its end, "+0.2" shifts.
From episode 26 on every video carries a faint "@titikheran" watermark in the middle of the frame, under the titles and captions.
"plan" prints the shot and title timing (and the words spoken in each shot) without rendering; "subs" writes only the subtitles (segNN/subs.ass and the .srt).
"""
import json, re, subprocess, sys, os

EP = sys.argv[1]
W, H, FPS = 1080, 1920, 30
FONT = "Inter ExtraBold"
TAGFONT = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
# defaults keep episodes 05-08 as they were rendered
STYLE, LUFS, PAD, TIGHT, TARGET = 1, -14, 0.3, None, None

def run(cmd):
    subprocess.run(cmd, check=True)

# shots: (orig_start, orig_end, source, src_offset, kind, ilustrasi[, opts])
# kind: v video (cover crop), r video cropped to right edge, k green-screen keyed on black,
#       i still letterboxed with slow zoom, f still filling the frame with slow zoom,
#       b still over a blurred copy of itself (STYLE 2), s split screen "top|bottom" (STYLE 2)
# opts (STYLE 2): zoom (push amount, "pull" or "punch"), grade, pos (0-1 crop position; "top|bottom" for kind s), tag (text instead of "ilustrasi"),
#       top (kind f: extend the photo upward by this fraction, so the title clears the subject),
#       pan (from, to): the crop slides between two positions over the shot (video only)
if EP == "05":
    TEMPO = 1.18
    AUDIO = "vo05.mp3"
    SHOTS = [
        (0.0, 3.4, "clips/207996.mp4", 0, "v", True),
        (3.4, 6.5, "clips/197826.mp4", 0, "v", False),
        (6.5, 8.0, "clips/211373.mp4", 6, "v", True),
        (8.0, 11.6, "img/201044.jpg", 0, "i", False),
        (11.6, 13.3, "clips/140144.mp4", 0, "k", False),
        (13.3, 16.3, "clips/212499.mp4", 0, "v", False),
        (16.3, 20.0, "clips/288051.mp4", 2, "v", False),
        (20.0, 23.6, "clips/146632.mp4", 1, "v", False),
        (23.6, 26.5, "clips/197826.mp4", 4, "v", False),
        (26.5, 28.6, "clips/211373.mp4", 16, "v", True),
        (28.6, 31.4, "clips/190642.mp4", 3, "v", False),
        (31.4, 33.4, "clips/50570.mp4", 4, "v", False),
        (33.4, 36.0, "clips/31611.mp4", 5, "v", False),
    ]
    TITLES = [  # (orig_start, orig_end, text)
        (0.0, 3.4, "DIKIRA PUNAH,\\NDIJUAL DI PASAR?"),
        (6.5, 8.0, "COELACANTH"),
        (8.0, 11.6, "FOSIL RATUSAN\\NJUTA TAHUN"),
        (13.3, 16.3, "PUNAH 66 JUTA\\NTAHUN LALU?"),
        (16.3, 20.0, "1997 · MANADO"),
        (26.5, 28.6, "SPESIES BARU\\N{\\fs54\\i1}Latimeria menadoensis"),
        (31.4, 33.4, "\"IKAN RAJA LAUT\""),
        (33.4, 36.0, "KAMU PERNAH\\NDENGAR?"),
    ]
    # Scribe spells the TTS respelling; show the real name on screen
    FIX = {"selakan.": "coelacanth."}
elif EP == "07":
    TEMPO = 1.18
    AUDIO = "vo07.mp3"
    SHOTS = [
        (0.0, 4.0, "clips/6681.mp4", 2, "v", True),
        (4.0, 6.1, "clips/311.mp4", 22, "r", True),
        (6.1, 8.5, "clips/105377.mp4", 0, "k", True),
        (8.5, 10.8, "clips/213424.mp4", 0, "v", False),
        (10.8, 14.0, "clips/26452.mp4", 2, "v", False),
        (14.0, 19.5, "img/3212803.jpg", 0, "f", False),
        (19.5, 21.3, "clips/86260.mp4", 4, "v", False),
        (21.3, 24.2, "clips/6681.mp4", 9, "v", True),
        (24.2, 28.8, "clips/105377.mp4", 8, "k", True),
        (28.8, 32.4, "clips/146578.mp4", 2, "v", False),
        (32.4, 36.0, "clips/236893.mp4", 4, "v", False),
    ]
    TITLES = [
        (0.0, 4.0, "HIU INI LAHIR\\NZAMAN VOC?"),
        (6.1, 8.5, "HIU GREENLAND"),
        (8.5, 10.8, "LAUT ARKTIK"),
        (10.8, 14.0, "±1 CM\\NPER TAHUN"),
        (14.0, 19.5, "GIMANA CARA\\NHITUNG UMURNYA?"),
        (19.5, 21.3, "2016\\N{\\fs54}Jurnal Science"),
        (21.3, 24.2, "LENSA MATA"),
        (24.2, 28.8, "±400 TAHUN"),
        (28.8, 32.4, "BARU DEWASA\\NUMUR 150"),
        (32.4, 36.0, "KAMU BARU TAHU?"),
    ]
    FIX = {}
elif EP == "08":
    TEMPO = 1.20
    AUDIO = "vo08.mp3"
    SHOTS = [
        (0.0, 3.7, "img/1840201.jpg", 0, "f", True),
        (3.7, 6.5, "clips/366842.mp4", 3, "v", True),
        (6.5, 8.6, "clips/347.mp4", 4, "v", True),
        (8.6, 11.8, "img/573339.jpg", 0, "f", True),
        (11.8, 13.8, "clips/37712.mp4", 2, "v", False),
        (13.8, 19.5, "clips/270311.mp4", 1, "v", False),
        (19.5, 25.7, "img/9333958.jpg", 0, "i", False),
        (25.7, 27.5, "clips/347.mp4", 0, "v", True),
        (27.5, 31.5, "clips/123272.mp4", 1, "v", False),
        (31.5, 34.0, "clips/218955.mp4", 2, "v", False),
        (34.0, 37.2, "clips/367035.mp4", 2, "v", False),
    ]
    TITLES = [
        (0.0, 3.7, "MANUSIA YANG\\NBEREVOLUSI?"),
        (3.7, 6.5, "SUKU BAJAU\\N{\\fs54}Pengembara laut"),
        (6.5, 11.8, "TANPA TABUNG"),
        (11.8, 13.8, "KENAPA BISA?"),
        (13.8, 19.5, "2018 · SULAWESI\\N{\\fs54}Jurnal Cell"),
        (21.5, 25.7, "LIMPA +50%"),
        (25.7, 27.5, "BAHKAN YANG\\NBUKAN PENYELAM"),
        (27.5, 31.5, "TABUNG OKSIGEN\\NALAMI"),
        (31.5, 34.0, "TERTULIS\\NDI GEN"),
        (34.0, 37.2, "KAMU BARU TAHU?"),
    ]
    FIX = {}
elif EP == "09":
    STYLE, LUFS, PAD, TARGET = 2, -12, 0.6, 30.0
    AUDIO = "vo09.mp3"
    TIGHT = {"mati": 0.24, "batu#2": 0.55, "bukan": 0.42, "anehnya": 0.38, "dunia": 0.5}
    SHOTS = [
        ("ada", "hewan", "clips/239675.mp4", 8, "v", True, {"grade": "pop"}),
        ("hewan", "danau#2", "img/3671600.jpg", 0, "f", True, {"grade": "cold"}),
        ("danau#2", "airnya", "img/4821665.jpg", 0, "b", False, {"tag": "Ol Doinyo Lengai, dekat Danau Natron"}),
        ("airnya", "bisa#2", "clips/352978.mp4", 2, "v", True, {}),
        ("bisa#2", "di#2", "clips/168670.mp4", 4, "v", True, {"grade": "pop", "pos": 0.75}),
        ("di#2", "dan", "img/216412.jpg", 0, "b", True, {"grade": "cold"}),
        ("dan", "tampak", "img/7295230.jpg", 0, "f", True, {"grade": "cold"}),
        ("tampak", "benarkah", "img/276191.jpg", 0, "f", True, {"grade": "cold", "pos": 0.04}),
        ("benarkah", "bukan", "img/3671600.jpg", 0, "f", True, {"grade": "cold", "zoom": "pull"}),
        ("bukan", "garam", "img/6635719.jpg", 0, "f", True, {"zoom": "punch"}),
        ("garam", "mengawetkan", "clips/381413.mp4", 3, "v", True, {"grade": "muted"}),
        ("mengawetkan", "mirip", "img/935258.jpg", 0, "b", True, {"grade": "muted"}),
        ("mirip", "anehnya", "img/4078155.jpg", 0, "f", False, {"grade": "muted"}),
        ("anehnya", "danau#4", "clips/172579.mp4", 3, "v", True, {"grade": "pop"}),
        ("danau#4", "tempat", "clips/239675.mp4", 15, "v", True, {"grade": "pop"}),
        ("tempat", "flamingo", "img/4644652.jpg", 0, "b", True, {"grade": "pop"}),
        ("flamingo", "kamu", "clips/120394.mp4", 6, "v", True, {"grade": "pop"}),
        ("kamu", "end", "clips/345464.mp4", 0, "v", True, {}),
    ]
    TITLES = [
        (0, "danau#2", "HEWAN JADI\\NBATU?"),
        ("danau#2", "airnya", "DANAU NATRON\\N{\\fs60}TANZANIA"),
        ("airnya", "di#2", "pH SAMPAI 10,5\\N{\\fs60}SUHU BISA 60°C"),
        ("di#2", "tampak", "BURUNG &\\NKELELAWAR MATI"),
        ("tampak", "benarkah", "SEPERTI PATUNG"),
        ("benarkah", "bukan", "BENARKAH\\NJADI BATU?"),
        ("bukan", "mirip", "BUKAN BATU..."),
        ("mirip", "anehnya", "TAPI \"MUMI\""),
        ("tempat", "kamu", "±75% FLAMINGO\\N{\\fs60}KECIL DUNIA LAHIR DI SINI"),
        ("kamu", "end", "KAMU BERANI\\NKE SINI?\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {}
elif EP == "10":
    STYLE, LUFS, PAD, TARGET = 2, -12, 0.6, 30.0
    AUDIO = "vo10.mp3"
    TIGHT = {"ini#1": 0.2, "enam#1": 0.12, "pecah": 0.42}
    TOP, BOT = {"style": "Label", "pos": (2, 540, 930)}, {"style": "Label", "pos": (8, 540, 990)}
    SHOTS = [
        ("pulau", "dari", "clips/219241.mp4", 0, "v", True, {}),
        ("dari", "pulau#2", "clips/272511.mp4", 1, "v", False, {"zoom": "punch", "grade": "pop"}),
        ("pulau#2", "banda", "clips/231923.mp4", 0.5, "v", True, {}),
        ("banda", "dulu", "img/5779375.jpg", 0, "b", True, {}),
        ("dulu", "tumbuh", "img/2110848.jpg", 0, "f", False, {}),
        ("tumbuh", "harganya", "img/2110851.jpg", 0, "f", False, {}),
        ("harganya", "masalahnya", "clips/134607.mp4", 0.5, "v", True, {}),
        ("masalahnya", "run#2", "clips/374656.mp4", 1, "v", True, {}),
        ("run#2", "padahal", "clips/1204.mp4", 1, "v", False, {}),
        ("padahal", "memonopoli", "clips/21413.mp4", 2, "v", False, {}),
        ("memonopoli", "perang", "img/7004902.jpg", 0, "f", False, {"pos": 0.58}),
        ("perang", "tahun", "clips/338280.mp4", 6, "v", True, {"zoom": "punch", "grade": "cold"}),
        ("tahun", "perjanjian", "clips/33237.mp4", 1, "v", True, {"grade": "bright"}),
        ("perjanjian", "belanda#2", "clips/325497.mp4", 0, "v", True, {"pan": (0.12, 0.5)}),
        ("belanda#2", "inggris#2", "clips/219241.mp4", 2, "v", True, {}),
        ("inggris#2", "yang#1", "clips/219241.mp4|clips/47335.mp4", "3|2", "s", True, {}),
        ("yang#1", "menurutmu", "clips/1366.mp4", 2, "v", False, {}),
        ("menurutmu", "end", "clips/231923.mp4|clips/272511.mp4", "3|5", "s", True, {}),
    ]
    TITLES = [
        (0, "pulau#2", "LEBIH BERHARGA\\NDARI MANHATTAN?"),
        ("pulau#2", "dulu", "PULAU RUN\\N{\\fs60}BANDA, MALUKU"),
        ("dulu", "harganya", "PALA: DULU CUMA\\NTUMBUH DI BANDA"),
        ("harganya", "masalahnya", "HARGA SELANGIT\\NDI EROPA"),
        ("run#2", "perang", "INGGRIS VS\\NBELANDA"),
        ("perang", "tahun", "PERANG!"),
        ("tahun", "belanda#2", "1667\\N{\\fs60}PERJANJIAN BREDA"),
        ("belanda#2", "yang#1", "BELANDA: PULAU RUN", TOP),
        ("inggris#2", "yang#1", "INGGRIS: MANHATTAN", BOT),
        ("yang#1", "menurutmu", "KINI JADI\\NNEW YORK"),
        ("menurutmu", "end", "SIAPA YANG\\NUNTUNG?\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
        ("menurutmu", "end", "PULAU RUN: < 2.000 JIWA", TOP),
        ("menurutmu", "end", "MANHATTAN: ±1,7 JUTA JIWA", BOT),
    ]
    FIX = {}
elif EP == "11":
    STYLE, LUFS, PAD, TARGET = 2, -12, 0.6, 30.0
    AUDIO = "vo11.mp3"
    # Akram read this one slowly (40 s raw): every sentence and comma pause goes down to its natural minimum
    TIGHT = {"cucu": 0.3, "pulaunya": 0.22, "krakatau#3": 0.22, "sukarno-hatta": 0.22, "baru": 0.22, "luas": 0.2,
             "menghapusnya": 0.24, "tenggelam": 0.18, "bertahan#1": 0.22, "menurutmu": 0.16, "bertahan#2": 0.26,
             "laut": 0.16, "berlanjut": 0.16, "tulis": 0.08}
    # clips/skema1883.mp4 and clips/skema2026.mp4 are the map animations made by skema11.py
    SHOTS = [
        ("krakatau", "dulu", "img/10489207.jpg", 0, "f", True, {"zoom": "punch", "grade": "pop"}),
        ("dulu", "melenyapkan", "img/8879993.jpg", 0, "f", True, {"grade": "sepia", "pos": 0.37}),
        ("melenyapkan", "dari", "clips/skema1883.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.03}),
        ("dari", "lahirlah", "clips/37712.mp4", 2, "v", True, {}),
        ("lahirlah", "september", "img/6001245.jpg", 0, "b", False, {"tag": "foto arsip"}),
        ("september", "dua", "clips/97291.mp4", 3, "v", True, {"zoom": "punch", "grade": "pop"}),
        ("dua", "abunya", "clips/97291.mp4", 12.5, "v", True, {"zoom": 0.1, "grade": "pop", "pos": 0.45}),
        ("abunya", "lalu#2", "clips/3586.mp4", 27, "v", True, {"grade": "ash"}),
        ("lalu#2", "erupsi#2", "clips/skema2026.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.03}),
        ("erupsi#2", "berhenti", "clips/152085.mp4", 2, "v", True, {"pos": 0.42}),
        ("berhenti", "anak#2", "clips/279635.mp4", 3, "v", True, {}),
        ("anak#2", "sebelum", "clips/348909.mp4", 2, "v", True, {}),
        ("sebelum", "menurutmu", "img/6001245.jpg", 0, "b", False, {"tag": "foto arsip", "zoom": "pull"}),
        ("menurutmu", "end", "clips/382760.mp4", 2, "v", True, {}),
    ]
    TITLES = [
        (0, "dulu", "KRAKATAU\\NPUNYA CUCU?"),
        ("dulu", "dari", "1883\\N{\\fs60}LETUSAN KRAKATAU"),
        ("dari", "september", "1927\\N{\\fs60}ANAK KRAKATAU LAHIR"),
        ("september", "dua", "4–6 SEPTEMBER\\N2026"),
        ("dua", "abunya", "25 JAM\\NNONSTOP"),
        ("abunya", "lalu#2", "BANDARA\\NSOEKARNO-HATTA\\NDITUTUP"),
        ("lalu#2", "erupsi#2", "2 DARATAN\\NBARU"),
        ("erupsi#2", "berhenti", "ERUPSI LANJUT:\\NMAKIN LUAS"),
        ("berhenti", "anak#2", "ERUPSI BERHENTI:\\NDIKIKIS OMBAK"),
        ("anak#2", "sebelum", "1927–1930\\N{\\fs60}TIMBUL TENGGELAM"),
        ("sebelum", "menurutmu", "BERTAHAN\\NSEJAK 1930"),
        ("menurutmu", "end", "BERTAHAN ATAU\\NHILANG?\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    # the TTS text spells the airport the way it is said; show its real spelling on screen
    FIX = {"Sukarno-Hatta.": "Soekarno-Hatta."}
elif EP == "12":
    STYLE, LUFS, PAD, TARGET = 2, -12, 0.6, 30.0
    AUDIO = "vo12.mp3"
    TIGHT = {"namanya": 0.3}  # a short beat before the name
    SHOTS = [
        ("dikira", "ternyata", "img/7236420.jpg", 0, "f", True, {"zoom": "punch", "grade": "pop", "top": 0.25}),
        ("ternyata", "seorang", "img/6863538.jpg", 0, "f", True, {"pos": 0.6}),
        ("seorang", "lalu", "clips/132493.mp4", 4, "v", True, {}),
        ("lalu", "sadar", "clips/11716.mp4|clips/11626.mp4", "4|2", "s", True, {}),
        ("sadar", "ia", "clips/27038.mp4", 3, "v", True, {"pos": 0.08}),
        ("ia", "ahli", "img/1200175.jpg", 0, "b", True, {}),
        ("ahli", "tes", "img/6656870.jpg", 0, "b", True, {"zoom": 0.03}),  # a slow push, so the labels stay on the spots and tail
        ("tes", "ia#2", "clips/174944.mp4", 2, "v", False, {"grade": "pop"}),
        ("ia#2", "namanya", "img/10429935.jpg", 0, "f", True, {}),
        ("namanya", "bakal", "clips/265333.mp4", 1, "v", True, {}),
        ("bakal", "end", "img/7222680.jpg", 0, "f", True, {"zoom": "pull"}),
    ]
    TITLES = [
        (0, "ternyata", "DIKIRA KUCING\\NKAMPUNG?"),
        ("ternyata", "seorang", "SPESIES BARU!\\N{\\fs60}PERTAMA DALAM 100+ TAHUN"),
        ("seorang", "lalu", "BOLIVIA, ±2016"),
        ("lalu", "sadar", "DIKASIH MI & NASI\\N{\\fs60}±1 TAHUN"),
        ("sadar", "ia", "TERNYATA\\NKUCING LIAR"),
        ("ia", "ahli", "SUAKA SATWA\\N{\\fs60}SENDA VERDE, BOLIVIA"),
        ("ahli", "tutul", "AHLI BIOLOGI\\NCURIGA"),
        ("tutul", "tes", "TUTUL & EKORNYA\\NTIDAK COCOK"),
        ("tutul", "tes", "TUTUL?", {"style": "Label", "pos": (5, 280, 880)}),
        ("ekornya", "tes", "EKOR?", {"style": "Label", "pos": (5, 170, 1575)}),
        ("tes", "ia#2", "TES DNA\\N{\\fs60}38 GENOM DIBANDINGKAN"),
        ("ia#2", "namanya", "TERPISAH ±1,4\\NJUTA TAHUN LALU"),
        ("namanya", "bakal", "LEOPARDUS\\NTILCAYO\\N{\\fs56}RESMI DINAMAI 17 SEP 2026"),
        ("bakal", "end", "KAMU BAKAL\\NSADAR?\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    # the TTS text spells the name the way it is said; show its real spelling on screen
    FIX = {"tilkayo.": "tilcayo."}
elif EP == "13":
    STYLE, LUFS, PAD, TARGET = 2, -12, 0.6, 30.0
    AUDIO = "vo13.mp3"
    TIGHT = {"benar": 0.55}  # a beat after "Dia benar."
    MID = {"pos": (8, 540, 990)}  # below the laughing faces
    # clips/skema_papua.mp4, skema_es.mp4 and skema_bor.mp4 are the schematic animations made by skema13.py
    SHOTS = [
        ("empat", "ditertawakan", "img/2275399.jpg", 0, "f", True, {"zoom": "punch", "grade": "sepia"}),
        ("ditertawakan", "salju", "img/9035692.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.28}),
        ("salju", "khatulistiwa>+0.12", "img/9035692.jpg", 0, "f", True, {"pos": 0.8}),
        ("khatulistiwa>+0.12", "ada", "clips/22512.mp4", 2, "v", True, {"grade": "pop"}),
        ("ada", "tapi", "clips/skema_papua.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.03}),
        ("tapi", "be", "clips/skema_es.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.03}),
        ("be", "es", "clips/376.mp4", 2, "v", True, {"grade": "cold"}),
        ("es", "paling", "clips/3147.mp4", 5, "v", True, {"grade": "cold"}),
        ("paling", "untungnya", "clips/26452.mp4", 2, "v", False, {}),
        ("untungnya", "dan", "clips/skema_bor.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.03}),
        ("dan", "menurutmu", "clips/192281.mp4", 4, "v", True, {"grade": "cold"}),
        ("menurutmu", "end", "clips/220945.mp4", 19, "v", True, {"zoom": "pull"}),
    ]
    TITLES = [
        (0, "ditertawakan", "1623\\N{\\fs60}PENJELAJAH BELANDA"),
        ("ditertawakan", "salju", "DITERTAWAKAN\\N{\\fs60}DI EROPA", MID),
        ("salju", "khatulistiwa>+0.12", "\"SALJU DI\\NKHATULISTIWA?\"", MID),
        ("dia", "ada", "DIA BENAR!"),
        ("ada", "tapi", "PUNCAK JAYA\\N{\\fs60}PAPUA · 4.884 m"),
        ("tinggal", "be", "TINGGAL ±2%"),
        ("be", "paling", "TEBAL ES\\N{\\fs60}32 m (2010) → ±4 m (2024)"),
        ("paling", "untungnya", "BISA HABIS\\NAKHIR 2026\\N{\\fs56}PERKIRAAN BMKG\\N{\\fs56}STUDI LAIN: ±2030"),
        ("untungnya", "dan", "2010: INTI ES\\NDIBOR SAMPAI DASAR"),
        ("dan", "menurutmu", "DISIMPAN BEKU\\N{\\fs60}JADI CATATAN IKLIM"),
        ("menurutmu", "end", "BERTAHAN\\NSAMPAI KAPAN?\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {}
elif EP == "14":
    STYLE, LUFS, PAD, TARGET = 2, -12, 0.6, 30.0
    AUDIO = "vo14.mp3"  # Eleven v4 with audio tags: its pauses are the direction, so none are tightened
    G, P, Y = "{\\c&H5AFF8C&}", "{\\c&HCF8FFF&}", "{\\c&H00E1FF&}"  # green, pink, back to the title yellow
    # clips/skema_*.mp4 are the schematic animations made by skema14.py
    SHOTS = [
        (0, "tidak", "clips/285663.mp4", 3, "v", False, {"zoom": "punch"}),
        ("tidak", "padahal", "clips/skema_warna.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.03}),
        ("padahal", "paling", "clips/365692.mp4", 1, "v", True, {}),
        ("paling", "tapi", "clips/skema_spektrum.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.03}),
        ("tapi", "jadi", "clips/364908.mp4", 0, "v", False, {"pos": 0.45}),
        ("jadi", "barubaru", "clips/skema_putih.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.03}),
        ("barubaru", "bintang#3", "clips/skema_titik.mp4", 0, "v", False, {"tag": "skema · warna perkiraan", "zoom": 0}),
        ("bintang#3", "menelan", "clips/185459.mp4", 4, "v", True, {"pos": 0.62}),
        ("menelan", "natriumnya", "clips/230767.mp4", 2, "v", True, {"pos": 0.6}),
        ("natriumnya", "kuning", "img/6728600.jpg", 0, "f", False, {"pos": 0.62}),
        ("kuning", "mereka", "clips/skema_serap.mp4", 0, "v", False, {"tag": "skema · warna perkiraan", "zoom": 0.03}),
        ("mereka", "end", "clips/skema_duo.mp4", 0, "v", False, {"tag": "skema · warna perkiraan", "zoom": 0.04}),
    ]
    TITLES = [
        (0, "tidak", "BINTANG HIJAU?"),
        ("tidak", "padahal", "BINTANG HIJAU?\\N{\\fs60}TIDAK ADA SATU PUN"),
        ("padahal", "paling", "CAHAYA\\NMATAHARI"),
        ("paling", "tapi", "PALING KUAT\\NDI HIJAU!\\N{\\fs56}puncaknya ±500 nm"),
        ("tapi", "jadi", "WARNA LAIN\\NIKUT BERCAMPUR"),
        ("jadi", "barubaru", "SEMUA WARNA\\N= PUTIH"),
        ("barubaru", "bintang#3", "BINTANG HIJAU\\NPERTAMA!\\N{\\fs56}Univ. Warwick · Okt 2026"),
        ("bintang#3", "menelan", "BINTANG MATI\\N{\\fs60}KATAI PUTIH"),
        ("menelan", "natriumnya", "MENELAN PUING\\NPLANETNYA"),
        ("natriumnya", "kuning", "NATRIUM (Na)\\N{\\fs56}ADA JUGA DI GARAM DAPUR"),
        ("kuning", "menyisakan", "MENYERAP KUNING\\NSAMPAI MERAH"),
        ("menyisakan", "mereka", f"TINGGAL\\N{G}HIJAU!"),
        ("mereka", "kamu", f"ADA JUGA\\NBINTANG {P}PINK!"),
        ("kamu", "end", f"TIM {G}HIJAU{Y}\\NATAU TIM {P}PINK{Y}?\\N{{\\fs58\\c&HFFFFFF&}}@titikheran"),
    ]
    FIX = {}
elif EP == "15":
    STYLE, LUFS, PAD, TARGET = 2, -12, 0.6, 30.0
    AUDIO = "vo15.mp3"
    TIGHT = {"berdentum": 0.75, "khatulistiwa": 0.85, "indonesia#2": 0.5}  # the v4 [pause] beats stay
    # clips/skema_*.mp4 are the schematic maps made by skema15.py
    SHOTS = [
        (0, "besoknya", "clips/225504.mp4", 1, "v", True, {"zoom": "punch"}),
        ("besoknya", "ditemukan", "clips/333648.mp4", 2, "v", True, {}),
        ("ditemukan", "ternyata", "clips/98437.mp4", 3, "v", True, {}),
        ("ternyata", "sejak", "clips/236.mp4", 38, "v", True, {"pos": 0.57}),
        ("sejak", "semua", "clips/skema_riwayat.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.02}),
        ("semua", "pasti", "clips/1236.mp4", 2, "v", True, {"pos": 0.55}),
        ("pasti", "untungnya", "clips/skema_orbit.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.02}),
        ("untungnya", "negara", "img/96866.jpg", 0, "f", True, {"top": 0.4, "grade": "dim"}),  # "TREATY" below the title
        ("negara", "kalau#2", "clips/236.mp4", 44.5, "v", True, {"pos": 0.33}),
        ("kalau#2", "end", "img/2104784.jpg", 0, "f", True, {"zoom": "pull", "pos": 0.45}),
    ]
    TITLES = [
        (0, "besoknya", "DENTUMAN DI\\NLANGIT SAMPIT\\N{\\fs56}Minggu, 18 Okt 2026"),
        ("besoknya", "ternyata", "LOGAM RAKSASA\\NDI KEBUN SAWIT\\N{\\fs56}Kotawaringin Timur, Kalteng"),
        ("ternyata", "sejak", "SISA ROKET\\NCHINA!\\N{\\fs54}ZhuQue-2E · identifikasi BRIN"),
        ("sejak", "semua", "SEJAK 1981\\N{\\fs60}SUDAH BERKALI-KALI"),
        ("semua", "termasuk", "SEMUA ORBIT\\NMELINTASI\\NKHATULISTIWA"),
        ("termasuk", "untungnya", "{\\fs84}TERMASUK DI ATAS\\N{\\fs92}INDONESIA!"),
        ("untungnya", "negara", "KONVENSI PBB 1972\\N{\\fs54}kerugian akibat benda antariksa"),
        ("negara", "kalau#2", "NEGARA PELUNCUR\\NWAJIB GANTI RUGI\\N{\\fs48}Indonesia ikut sejak 1996 · China sejak 1988"),
        ("kalau#2", "end", "KALAU JATUH DI\\NDEKAT RUMAHMU?\\N{\\fs50\\c&HFFFFFF&}jangan disentuh · lapor petugas"
                            "\\N{\\fs58}@titikheran"),
    ]
    FIX = {"Cina!": "China!"}  # written "Cina" for the Indonesian pronunciation
elif EP == "16":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # -15 LUFS from 16 on: Akram back at the level of 05-08
    AUDIO = "vo16.mp3"
    # the v4 [pause] beats stay, only a little shorter
    TIGHT = {"rumahnya": 0.45, "firaun": 0.35, "mesir": 0.3, "diamdiam": 0.4, "lapor#1": 0.3, "meter#1": 0.25,
             "meter#2": 0.3, "kejujurannya": 0.3}
    G, R, Y = "{\\c&H5AFF8C&}", "{\\c&H5A5AFF&}", "{\\c&H00E1FF&}"  # green, red, back to the title yellow
    # clips/skema_*.mp4 are the size comparisons made by skema16.py
    SHOTS = [
        (0, "batu", "img/1534713.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.7}),
        ("batu", "ternyata", "img/587138.jpg", 0, "f", True, {"zoom": 0.08}),
        ("ternyata", "dia", "img/4283322.jpg", 0, "b", True, {"grade": "dim", "zoom": 0.05, "tag": "ilustrasi · Ramses II di Memphis"}),
        ("dia", "dia#2", "img/5268692.jpg", 0, "f", True, {}),
        ("dia#2", "tapi", "img/587138.jpg", 0, "f", True, {"grade": "dim", "zoom": "pull"}),
        ("tapi", "arkeolog", "img/1534713.jpg", 0, "f", True, {"pos": 0.7, "grade": "pop"}),
        ("arkeolog", "kepala#2", "img/59167.jpg", 0, "f", True, {}),
        ("kepala#2", "patung", "clips/skema_kepala.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),  # no push: it cuts on the same head
        ("patung", "balasan", "clips/skema_patung.mp4", 0, "v", False, {"tag": "skema · ukuran perkiraan", "zoom": 0}),
        ("balasan", "dia#4", "clips/198048.mp4", 3, "v", True, {}),
        ("dia#4", "kalau", "img/2217859.jpg", 0, "f", True, {}),
        ("kalau", "end", "img/2166020.jpg", 0, "f", True, {"zoom": "pull", "tag": "ilustrasi · Ramses II di Luxor"}),
    ]
    TITLES = [
        (0, "ternyata", "BATU ANEH DI\\NDEPAN RUMAH"),
        ("kepala", "dia", "DI BAWAHNYA:\\NKEPALA FIRAUN!"),
        ("dia", "dia#2", "KEBUN TIMUN\\N{\\fs56}Delta Nil, Mesir"),
        ("dia#2", "tapi", "SIMPAN\\NDIAM-DIAM?"),
        ("tapi", "arkeolog", f"DIA MEMILIH\\N{G}LAPOR!"),
        ("arkeolog", "kepala#2", "ARKEOLOG\\NMENGGALI"),
        ("kepala#2", "patung", "KEPALA RAKSASA\\NRAMSES II"),
        ("patung", "balasan", "PATUNG UTUH\\N±8,5 METER\\N{\\fs50}perkiraan, termasuk alas"),
        ("balasan", "dia#4", "BALASAN\\NKEJUJURANNYA?"),
        ("dia#4", "kalau", "HADIAH:\\NUMRAH BERDUA!\\N{\\fs48}dari Menteri Pariwisata & Purbakala Mesir"),
        ("kalau", "end", f"{G}LAPOR{Y} ATAU\\N{R}SIMPAN{Y}?\\N{{\\fs58\\c&HFFFFFF&}}@titikheran"),
    ]
    FIX = {}
elif EP == "17":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.93, 30.0  # the v4 take is 29,07 s: no tightening, no speed-up
    AUDIO = "vo17.mp3"
    R, Y = "{\\c&H5A5AFF&}", "{\\c&H00E1FF&}"
    TOP, BOT = {"style": "Label", "pos": (2, 540, 930)}, {"style": "Label", "pos": (8, 540, 990)}  # either side of the split
    # clips/skema_*.mp4 are the map and cross-sections made by skema17.py
    SHOTS = [
        (0, "ditonton", "img/7814755.jpg", 0, "f", True, {"zoom": "punch"}),
        ("ditonton", "padahal", "img/6679479.jpg", 0, "f", True, {"zoom": "pull"}),
        ("padahal", "itu#2", "clips/338283.mp4", 22, "v", True, {"grade": "bright"}),
        ("itu#2", "selatan", "clips/244188.mp4|clips/32451.mp4", "2|10", "s", True, {"pos": "0.5|0.3"}),
        ("selatan", "kenapa", "clips/skema_jawa.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.02}),
        ("kenapa", "membuat", "clips/skema_upwelling.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("membuat", "hiu#3", "img/1656504.jpg", 0, "f", True, {"zoom": 0.08}),
        ("hiu#3", "lalu", "clips/338283.mp4", 38.6, "v", True, {"grade": "bright"}),
        ("lalu", "kalau", "clips/skema_dangkal.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("kalau", "jujur", "img/207401.jpg", 0, "f", True, {}),
        ("jujur", "end", "img/2575575.jpg", 0, "f", True, {"zoom": "pull"}),
    ]
    TITLES = [
        (0, "ditonton", '"PAUS" TERDAMPAR\\NDI PARANGTRITIS'),
        ("ditonton", "padahal", '"PAUS" TERDAMPAR\\NDI PARANGTRITIS\\N{\\fs62}1,4 JUTA TAYANGAN'),
        ("bukan", "itu#2", f"{R}BUKAN{Y} PAUS!"),
        ("itu#2", "ikan", "HIU PAUS!"),
        ("ikan", "selatan", "IKAN TERBESAR\\NDI DUNIA"),
        ("itu#2", "selatan", "PAUS = MAMALIA", TOP),
        ("itu#2", "selatan", "HIU PAUS = IKAN", BOT),
        ("selatan", "titik", "SELATAN JAWA"),
        ("titik", "kenapa", "TITIK PALING\\NRAWAN!\\N{\\fs50}di Indonesia · studi 2011–2023"),
        ("kenapa", "tiap", "KENAPA?"),
        ("tiap", "membuat", "MUSIM KEMARAU:\\NAIR DINGIN NAIK"),
        ("membuat", "hiu#3", "TERI MELIMPAH\\NDEKAT PANTAI"),
        ("hiu#3", "lalu", "MENGEJAR TERI..."),
        ("lalu", "kalau", "TERJEBAK DI\\NAIR DANGKAL"),
        ("kalau", "jujur", "CEPAT LAPOR\\NPETUGAS!\\N{\\fs48}Buleleng, 15 Okt 2026: berhasil dievakuasi ke laut"),
        ("jujur", "end", "JUJUR, KAMU\\NNGIRA ITU PAUS?\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {}
elif EP == "18":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 29,88 s: no tightening, a 1,6 % speed-up
    AUDIO = "vo18.mp3"
    # clips/751c.mp4 is 751 without its letterbox bars; clips/skema_*.mp4 are the timeline, maps and seabed made by skema18.py
    SHOTS = [
        (0, "di", "clips/751c.mp4", 5.5, "v", True, {"zoom": "punch"}),
        ("di", "umurnya", "img/1839616.jpg", 0, "f", False, {"zoom": 0.08}),
        ("umurnya", "ditemukan", "clips/skema_garis.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("ditemukan", "masalahnya", "clips/skema_kekova.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("masalahnya", "jadi", "clips/skema_dasar.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("jadi", "bentuknya", "img/2671703.jpg", 0, "f", True, {"zoom": 0.1}),
        ("bentuknya", "dan#2", "clips/skema_guci.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("dan#2", "menurutmu", "img/3453311.jpg", 0, "f", True, {"zoom": 0.08, "grade": "dim"}),
        ("menurutmu", "end", "img/3702935.jpg", 0, "f", True, {"zoom": "pull", "tag": "ilustrasi · Pulau Kekova"}),
    ]
    TITLES = [
        (0, "umurnya", "TENGGELAM DI\\NZAMAN PIRAMIDA?"),
        ("umurnya", "diklaim", "±4.400–4.700\\NTAHUN"),
        ("diklaim", "ditemukan", "DIKLAIM TERTUA\\NDI DUNIA"),
        ("ditemukan", "masalahnya", "PULAU KEKOVA,\\NTURKI\\N{\\fs50}±30 m di bawah laut"),
        ("masalahnya", "umurnya#2", "KAYUNYA\\NLENYAP"),
        ("umurnya#2", "jadi", "TAK BISA\\NUJI KARBON"),
        ("jadi", "bentuknya", "ARKEOLOG\\NMEMBACA GUCINYA"),
        ("bentuknya", "dan#2", "COCOK DENGAN GUCI\\NZAMAN PERUNGGU\\N{\\fs46}tanah liat dari Lembah Yordan (analisis awal)"),
        ("masih", "menurutmu", "MASIH ADA\\NSISA ISINYA!"),
        ("menurutmu", "end", "ISINYA APA?\\N{\\fs50\\c&HFFFFFF&}minyak zaitun? anggur? getah pohon?\\N{\\fs58}@titikheran"),
    ]
    FIX = {}
elif EP == "19":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 31,32 s: no tightening, a 6,5 % speed-up
    AUDIO = "vo19.mp3"
    Y, O, R = "{\\c&H00E1FF&}", "{\\c&H0090FF&}", "{\\c&H5A5AFF&}"  # yellow, orange, red
    # clips/skema_*.mp4 are the light scattering and particle animations made by skema19.py
    SHOTS = [
        (0, "siang", "img/4361699.jpg", 0, "f", True, {"zoom": "punch"}),
        ("siang", "normalnya", "clips/225244.mp4", 1.0, "v", True, {}),
        ("normalnya", "tapi", "clips/skema_biru.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("tapi", "menghalangi", "clips/204361.mp4", 5.0, "v", True, {}),
        ("menghalangi", "masalahnya", "clips/skema_asap.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("masalahnya", "masker", "clips/skema_pm25.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("masker", "pakai", "img/5760039.jpg", 0, "f", True, {"zoom": 0.08}),
        ("pakai", "di#2", "img/6313929.jpg", 0, "f", True, {"zoom": 0.06}),
        ("di#2", "end", "clips/158384.mp4", 2.0, "v", True, {"zoom": "pull"}),
    ]
    TITLES = [
        (0, "siang", "INI BUKAN\\NFILTER"),
        ("siang", "seperti", "LANGIT KALIMANTAN\\NJADI ORANYE\\N{\\fs50}Palangka Raya, Okt 2026"),
        ("seperti", "normalnya", "SEPERTI\\NDI MARS!"),
        ("normalnya", "tapi", "NORMALNYA:\\NBIRU DISEBAR UDARA"),
        ("tapi", "menghalangi", "ASAP KARHUTLA"),
        ("menghalangi", "yang", "MENGHALANGI\\NCAHAYA BIRU"),
        ("yang", "masalahnya", f"YANG LOLOS:\\N{Y}KUNING, {O}ORANYE,\\N{R}MERAH"),
        ("partikel", "bisa", "PM2.5: 30x LEBIH\\NKECIL DARI RAMBUT"),
        ("bisa", "masker", "BISA MASUK KE\\NPARU-PARU"),
        ("masker", "pakai", f"MASKER KAIN\\N{R}TAK CUKUP"),
        ("pakai", "di#2", "PAKAI N95/KN95\\N{\\fs54}kurangi keluar rumah"),
        ("di#2", "end", "DI KOTAMU,\\NLANGITNYA\\NMASIH BIRU?\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {}
elif EP == "20":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 32,03 s: sentence pauses trimmed a little, then a small speed-up
    AUDIO = "vo20.mp3"
    TIGHT = {"pergi": 0.8, "sengatnya#1": 0.22}  # the whispered hook keeps its dramatic pauses
    # clips/skema_*.mp4 are the stinger, barb, pump, stopwatch and scraping animations made by skema20.py
    SHOTS = [
        (0, "tapi", "clips/39122.mp4", 5.5, "v", False, {"zoom": "punch", "pos": 0.43}),
        ("tapi", "sengat", "clips/skema_sengat.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("sengat", "saat", "clips/skema_gerigi.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("saat", "sengatnya#2", "clips/37902.mp4", 7.5, "v", False, {"pos": 0.47}),
        ("sengatnya#2", "kamera", "clips/skema_kabur.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("kamera", "sengat#2", "clips/16758.mp4", 6.8, "v", True, {"tag": "ilustrasi · slow motion", "pan": (0.87, 0.68), "grade": "dim"}),
        ("sengat#2", "bisa", "clips/skema_pompa.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("bisa", "saat#2", "clips/skema_menit.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("saat#2", "bau", "clips/375601.mp4", 2.0, "v", False, {}),
        ("bau", "memanggil", "img/3700718.jpg", 0, "f", True, {"zoom": 0.1, "grade": "dim"}),
        ("memanggil", "jadi#2", "clips/119962.mp4", 6.0, "v", False, {"grade": "dim"}),
        ("jadi#2", "kamu", "clips/skema_kerok.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("kamu", "end", "clips/165065.mp4", 17.0, "v", False, {"zoom": "pull"}),
    ]
    TITLES = [
        (0, "tapi", "LEBAHNYA\\NSUDAH PERGI..."),
        ("tapi", "sengat", "TAPI SENGATNYA\\NMASIH\\NMENYERANG!"),
        ("sengat", "jadi", "SENGATNYA\\NBERGERIGI"),
        ("jadi", "saat", "TERSANGKUT\\NDI KULIT"),
        ("saat", "sengatnya#2", "LEBAH KABUR..."),
        ("sengatnya#2", "lebahnya#2", "{\\fs84}SENGAT + KANTONG\\NRACUN TERTINGGAL"),
        ("lebahnya#2", "kamera", "LEBAHNYA\\NMATI"),
        ("kamera", "sengat#2", "KAMERA SUPER\\NCEPAT\\N{\\fs50}100–300 fps · PNAS, 12 Okt 2026"),
        ("sengat#2", "seperti", "TERUS MEMOMPA\\NRACUN SENDIRI"),
        ("seperti", "bisa", "SEPERTI MESIN\\N2 PISTON"),
        ("bisa", "saat#2", "BISA SAMPAI\\N1 MENIT!\\N{\\fs48}pompaan kuat 15–70 detik (UNSW)"),
        ("saat#2", "bau", "SAAT\\NMENYENGAT..."),
        ("bau", "memanggil", "BAU MIRIP\\NPISANG!\\N{\\fs48}feromon alarm (isopentil asetat)"),
        ("memanggil", "jadi#2", "MEMANGGIL\\NLEBAH LAIN"),
        ("jadi#2", "kamu", "{\\fs80}KEROK PAKAI\\NKUKU, SECEPATNYA!\\N{\\fs50}jangan tunggu pinset"),
        ("kamu", "end", "KAMU PERNAH\\NDISENGAT LEBAH?\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {}
elif EP == "21":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 30,51 s: no tightening, a 3,8 % speed-up
    AUDIO = "vo21.mp3"
    TOP, BOT = {"style": "Label", "pos": (2, 540, 930)}, {"style": "Label", "pos": (8, 540, 990)}  # either side of the split
    # img/10214497v.jpg is the loris illustration set on a vertical canvas; clips/2104784k.mp4 is the oil palm photo with a slow push-in;
    # clips/skema_*.mp4 are the Bangka map and the rescue counter made by skema21.py
    SHOTS = [
        (0, "ternyata", "img/10214497v.jpg", 0, "f", True, {"zoom": "punch", "grade": "base"}),
        ("ternyata", "namanya", "clips/160892.mp4", 4.0, "v", True, {}),
        ("namanya", "sepuluh", "clips/skema_bangka.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("sepuluh", "beberapa", "clips/skema_selamat.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("beberapa", "hutannya", "clips/10749.mp4", 0.5, "v", True, {"pos": 0.3, "grade": "cold"}),
        ("hutannya", "kini", "clips/210647.mp4|clips/2104784k.mp4", "26|0", "s", True, {}),
        ("kini", "delapan", "img/10214497v.jpg", 0, "f", True, {"zoom": "pull", "grade": "pop"}),
        ("delapan", "di", "clips/233197.mp4", 30.0, "v", True, {"zoom": 0.1}),
        ("di", "end", "clips/11721.mp4", 12.0, "v", True, {"zoom": "pull"}),
    ]
    TITLES = [
        (0, "dikira", "PRIMATA\\NBERBISA"),
        ("dikira", "ternyata", "DIKIRA PUNAH\\N±100 TAHUN"),
        ("ternyata", "namanya", "TERNYATA ADA DI\\NKEBUN WARGA!"),
        ("namanya", "catatan", "KUKANG BANGKA"),
        ("catatan", "sepuluh", "{\\fs84}CATATAN TERAKHIR:\\NZAMAN BELANDA"),
        ("sepuluh", "sekitar", "10 TAHUN\\NTERAKHIR"),
        ("sekitar", "beberapa", "90+ EKOR\\NDISELAMATKAN"),
        ("beberapa", "hutannya", "KESETRUM\\NKABEL LISTRIK\\N{\\fs48}min. 7 ekor luka bakar"),
        ("hutannya", "tambang", "HUTANNYA\\NTERUS BERUBAH..."),
        ("tambang", "kini", "TAMBANG TIMAH", TOP),
        ("sawit", "kini", "KEBUN SAWIT", BOT),
        ("kini", "ia#2", "ILMUWAN\\NMEMASTIKAN:\\N{\\fs50}Spixiana, Okt 2026"),
        ("ia#2", "delapan", "IA MASIH ADA!"),
        ("delapan", "di", "{\\fs150}86{\\fs92}\\NEKOR KEMBALI\\NKE HUTAN"),
        ("di", "end", "DI DAERAHMU\\NMASIH ADA\\NKUKANG?\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {}
elif EP == "22":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 30,24 s: no tightening, a 3 % speed-up
    AUDIO = "vo22.mp3"
    # clips/142647n.mp4 is the wing and storm cloud graded to night under a taller sky, with a faint red flash above the cloud (skema22.py malam);
    # clips/skema_*.mp4 are the 1989 tape, the altitude diagram, the Calvi reconstruction and the map made by skema22.py
    SHOTS = [
        (0, "kilatan", "clips/47338.mp4", 9.5, "v", True, {"grade": "night", "pos": 0.7, "zoom": "punch"}),
        ("kilatan", "tapi", "clips/142647n.mp4", 0, "v", True, {"zoom": 0.05}),
        ("tapi", "sampai", "clips/125192.mp4", 6.4, "v", True, {}),  # flickers from the start, the long flash lands on "Kilatannya"
        ("sampai", "tak", "clips/24496.mp4", 2.4, "v", True, {"pos": 0.55}),
        ("tak", "namanya", "clips/skema_1989.mp4", 0, "v", False, {"tag": "rekonstruksi", "zoom": 0}),
        ("namanya", "september", "clips/skema_tinggi.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("september", "padahal", "clips/skema_korsika.mp4", 0, "v", False, {"tag": "rekonstruksi · foto kota Calvi, Korsika", "zoom": 0}),
        ("padahal", "kirim", "clips/skema_peta.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("kirim", "end", "clips/226276.mp4", 9.4, "v", True, {"zoom": "pull"}),
    ]
    TITLES = [
        (0, "kilatan", "PULUHAN TAHUN,\\NPARA PILOT\\NMELAPORKAN..."),
        ("kilatan", "tapi", "KILATAN ANEH\\NDI ATAS BADAI"),
        ("tapi", "kilatannya", "TAPI ILMUWAN\\NRAGU"),
        ("kilatannya", "sampai", "CUMA BEBERAPA\\NMILIDETIK"),
        ("sampai", "tak", "SAMPAI SEBUAH\\NKAMERA..."),
        ("tak", "namanya", "JULI 1989\\N{\\fs50}terekam pertama kali\\Noleh Univ. of Minnesota"),
        ("namanya", "kilat", "RED SPRITE"),
        ("kilat", "nyaris", "KILAT MERAH\\NRAKSASA"),
        ("nyaris", "september", "NYARIS DI TEPI\\NLUAR ANGKASA"),
        ("september", "seolah", "16 SEP 2026\\NKORSIKA, PRANCIS\\N{\\fs50}fotografer: Florian Riou"),
        ("seolah", "padahal", "SEOLAH MELAYANG\\NDI ATAS DESA"),
        ("padahal", "kirim", "BADAINYA\\NDI SPANYOL!"),
        ("kirim", "end", "KIRIM KE TEMANMU\\NYANG TAKUT PETIR!\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {"sprait:": "sprite:"}  # sent to the TTS as "red sprait" so Akram reads it the English way
elif EP == "23":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 31,92 s: a few long pauses trimmed, then a small speed-up
    AUDIO = "vo23.mp3"
    TIGHT = {"makannya": 0.3, "hal": 0.48, "main#2": 0.34, "terbakar": 0.42, "diselamatkan": 0.22, "bayinya": 0.30, "pertamamu": 0.22}  # the whispered hook and the turn to the fires keep their pauses
    MID = {"style": "Label", "pos": (5, 540, 960)}  # on the line of the split screen
    # clips/8325935k.mp4 and clips/4703397k.mp4 are the two young orangutan photos as slow push-in clips for the split screen,
    # clips/6055308j.mp4 is the playful young orangutan with a "JADWAL MAIN" calendar sticker popping in (prep23.py);
    # clips/skema_*.mp4 are the Tuanan map, the top-down playdate walk and the rescue counter made by skema23.py
    SHOTS = [
        (0, "teman#1", "clips/180691.mp4", 0.0, "v", True, {"zoom": "punch", "pos": 0.5}),
        ("teman#1", "orangutan#2", "clips/8325935k.mp4|clips/4703397k.mp4", "0|0", "s", True, {}),
        ("orangutan#2", "lima#1", "img/3712512.jpg", 0, "b", True, {"zoom": "pull"}),
        ("lima#1", "induk#2", "clips/skema_tuanan.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("induk#2", "persis", "clips/skema_main.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("persis", "tapi", "clips/6055308j.mp4", 0, "v", True, {"zoom": "punch"}),
        ("tapi", "kembali", "clips/225244.mp4", 1.0, "v", True, {}),
        ("kembali", "lebih#2", "img/62864.jpg", 0, "f", True, {"tag": "ilustrasi · citra satelit lama", "zoom": 0.08}),
        ("lebih#2", "termasuk", "clips/skema_selamat.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("termasuk", "siapa", "img/6230436.jpg", 0, "f", True, {"zoom": 0.08}),
        ("siapa", "end", "img/3985939.jpg", 0, "f", True, {"zoom": "pull", "pos": 0.26}),
    ]
    TITLES = [
        (0, "teman#1", "INDUK ORANGUTAN\\NRELA MENGURANGI\\NWAKTU MAKAN..."),
        ("teman#1", "orangutan#2", "DEMI TEMAN MAIN\\NUNTUK ANAKNYA", MID),
        ("orangutan#2", "lima#1", "KERA BESAR\\NPALING PENYENDIRI"),
        ("lima#1", "induk#2", "15 TAHUN\\NDIAMATI\\N{\\fs50}jurnal PNAS, 6 Okt 2026"),
        ("induk#2", "mendekati", "INDUK BERJALAN\\NLEBIH JAUH"),
        ("mendekati", "persis", "MENDEKATI\\NANAK SEBAYA"),
        ("persis", "tapi", "PERSIS MENGATUR\\NJADWAL MAIN!"),
        ("tapi", "lebih#2", "HUTAN KALIMANTAN\\NKEMBALI TERBAKAR"),
        ("lebih#2", "termasuk", "53 ORANGUTAN\\NDISELAMATKAN"),
        ("termasuk", "siapa", "TERMASUK INDUK\\N& BAYINYA"),
        ("siapa", "end", "SIAPA TEMAN MAIN\\NPERTAMAMU?\\N{\\fs58\\c&HFFFFFF&}Tag dia! @titikheran"),
    ]
    FIX = {}
elif EP == "24":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 31,40 s with short natural pauses: no tightening, a 6,8 % speed-up
    AUDIO = "vo24.mp3"
    G, R, Y = "{\\c&H5AFF8C&}", "{\\c&H5A5AFF&}", "{\\c&H00E1FF&}"  # green, red, back to the title yellow
    # clips/skema_*.mp4 are the map, the CT sweep, the crossed-out senyulong and the missing snout made by skema24.py;
    # clips/1057155c.mp4 is the Sphinx face with a ring drawn round the missing nose (skema24.py hidung)
    SHOTS = [
        (0, "buaya", "img/997632.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.58, "top": 0.15}),
        ("buaya", "hampir", "img/3940781.jpg", 0, "b", True, {"zoom": "punch"}),
        ("hampir", "tengkoraknya", "img/388557.jpg", 0, "f", True, {"grade": "sepia", "pos": 0.19}),
        ("tengkoraknya", "lalu", "clips/223565.mp4", 3.0, "v", False, {"pos": 0.95}),
        ("lalu", "buaya#2", "img/347262.jpg", 0, "b", True, {"tag": "ilustrasi · senyulong"}),
        ("buaya#2", "sampai", "clips/skema_peta.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("sampai", "membongkar", "clips/4122.mp4", 0, "v", True, {"zoom": 0.1}),
        ("membongkar", "ia#2", "clips/skema_scan.mp4", 0, "v", False, {"tag": "skema · tengkorak ilustrasi", "zoom": 0}),
        ("ia#2", "tapi", "clips/skema_coret.mp4", 0, "v", True, {"tag": "ilustrasi · senyulong", "zoom": 0}),
        ("tapi", "namanya", "img/7745715.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.82, "top": 0.25, "tag": "ilustrasi · gharial India"}),
        ("namanya", "sebab", "img/7105523.jpg", 0, "b", False, {"zoom": 0.08}),
        ("sebab", "persis", "clips/skema_moncong.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("persis", "kirim", "clips/1057155c.mp4", 0, "v", False, {"zoom": "punch"}),
        ("kirim", "end", "clips/205415.mp4", 1.0, "v", False, {"zoom": "pull"}),
    ]
    TITLES = [
        (0, "buaya", "BUAYA PURBA\\NDI BATU SPHINX"),
        ("buaya", "hampir", "BUAYA PURBA\\NDI BATU SPHINX\\N{\\fs60}umurnya ±45 juta tahun"),
        ("hampir", "ia", "HAMPIR\\N100 TAHUN..."),
        ("ia", "tengkoraknya", f"{R}SALAH{Y}\\NDIKENALI!"),
        ("tengkoraknya", "lalu", "DIGALI DEKAT\\NKAIRO\\N{\\fs50}1920-an · batu kapur Formasi Mokattam"),
        ("lalu", "buaya#2", "1927: DICAP\\NKERABAT\\NSENYULONG"),
        ("buaya#2", "sampai", "BUAYA MONCONG\\NPANJANG"),
        ("sampai", "ia#2", "CT SCAN\\NMEMBONGKARNYA"),
        ("ia#2", "tapi", f"{R}BUKAN{Y} GOLONGAN\\NSENYULONG"),
        ("tapi", "namanya", f"CABANG AWAL\\NKELUARGA {G}GHARIAL!{Y}\\N{{\\fs50}}pemburu ikan di laut dangkal Mesir"),
        ("namanya", "dewa", "HERUGAVIALIS\\N{\\fs64}CAIRENSIS"),
        ("dewa", "sebab", "HERU = HORUS\\N{\\fs50}Sphinx dipuja sebagai Horus"),
        ("sebab", "persis", "UJUNG MONCONGNYA\\NHILANG..."),
        ("persis", "kirim", "PERSIS HIDUNG\\NSPHINX!"),
        ("kirim", "end", "KIRIM KE TEMANMU\\NYANG SUKA\\NMISTERI MESIR!\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    # sent to the TTS as Akram should say them; the captions show the real spelling
    FIX = {"Sfinks...": "Sphinx...", "Sfinks!": "Sphinx!", "garial!": "gharial!"}
elif EP == "25":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 32,37 s: sentence pauses trimmed a little, then a small speed-up
    AUDIO = "vo25.mp3"
    # the whispered hook, "pertamanya...", "kongres...", "ketiga:" and "satu..." keep their dramatic pauses
    TIGHT = {"pemuda": 0.46, "kertas": 0.30, "pertamanya": 0.22, "belanda": 0.30, "pemuda#2": 0.22, "mengawasi": 0.30,
             "pidato": 0.20, "kongres#2": 0.40, "elegan": 0.32, "setuju": 0.20, "dibacakan": 0.30, "ketiga": 0.32, "satu": 0.31,
             "persatuan": 0.29}
    G, R, Y = "{\\c&H5AFF8C&}", "{\\c&H5A5AFF&}", "{\\c&H00E1FF&}"  # green, red, back to the title yellow
    # clips/skema_*.mp4 are the reconstructed note, the whisper, the initials and the three pledges made by skema25.py
    SHOTS = [
        (0, "dan", "clips/87050.mp4", 1.0, "v", True, {"grade": "sepia", "zoom": 0.1, "pos": 0.55}),
        ("dan", "malam", "clips/skema_tulis.mp4", 0, "v", False, {"tag": "rekonstruksi", "zoom": 0}),
        ("malam", "polisi", "img/1033489.jpg", 0, "f", True, {"grade": "night", "pos": 0.05, "tag": "ilustrasi · gedung kolonial di Kota Tua Jakarta"}),
        ("polisi", "di", "clips/4615.mp4", 2.0, "v", True, {"pos": 0.47}),
        ("di", "saya", "clips/107240.mp4", 2.0, "v", True, {"pos": 0.62}),
        ("saya", "sugondo", "clips/skema_bisik.mp4", 0, "v", False, {"tag": "rekonstruksi", "zoom": 0}),
        ("sugondo", "dan#2", "clips/skema_paraf.mp4", 0, "v", False, {"tag": "rekonstruksi", "zoom": 0}),
        ("dan#2", "tapi", "clips/107243.mp4", 2.0, "v", True, {"pos": 0.32}),
        ("tapi", "kirim", "clips/skema_ikrar.mp4", 0, "v", False, {"tag": "rekonstruksi · ejaan asli", "zoom": 0}),
        ("kirim", "end", "img/2792979.jpg", 0, "f", True, {"zoom": 0.08, "pos": 0.23}),
    ]
    TITLES = [
        (0, "dan", "SUMPAH PEMUDA\\NLAHIR DARI\\NSECARIK KERTAS"),
        ("dan", "bahasa", "BISIKAN\\NPERTAMANYA..."),
        ("bahasa", "malam", "BAHASA\\NBELANDA!"),
        ("malam", "polisi", "28 OKTOBER 1928\\N{\\fs56}malam terakhir Kongres Pemuda II, Batavia"),
        ("polisi", "di", "DIAWASI\\NPOLISI BELANDA"),
        ("di", "yamin", "DI TENGAH\\NPIDATO...\\N{\\fs50}Sunario sedang berpidato"),
        ("yamin", "saya", "MOHAMMAD YAMIN\\N{\\fs56}menyodorkan kertas ke Sugondo,\\Nketua kongres"),
        ("saya", "sugondo", "YAMIN\\NBERBISIK..."),
        ("sugondo", "kertas#3", f"PARAF SUGONDO:\\N{G}\"SETUJU\""),
        ("kertas#3", "dan#2", "KERTAS\\NBEREDAR..."),
        ("dan#2", "tapi", "DIBACAKAN\\NMALAM ITU JUGA!"),
        ("tapi", "bukan", "CEK IKRAR\\NKETIGA!"),
        ("bukan", "melainkan", f"BUKAN\\N{R}\"BERBAHASA SATU\""),
        ("melainkan", "kirim", f"TAPI {G}\"MENJUNJUNG\\NBAHASA PERSATUAN\""),
        ("kirim", "end", "KIRIM KE TEMANMU\\NYANG MASIH HAFAL\\N\"BERBAHASA SATU\"!\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    # the misquote is set in quotes in the captions
    FIX = {"berbahasa": "\"berbahasa", "satu...": "satu\"...", "satu!": "satu\"!"}
elif EP == "26":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 34,27 s: the plain pauses trimmed, then a speed-up
    AUDIO = "vo26.mp3"
    # Scribe stretches each word over the pause after it, so every pause gets its own length here;
    # the dramatic ones ("ini...", "penemuannya...", "makanannya...", "sehat...", "sentuhan...", "milimeter...") are kept whole
    TIGHT = {"ini": 0.4, "sentuhan": 0.32, "penemuannya": 1.0, "sengaja": 0.24, "kepanasan": 0.16, "makanannya": 1.0,
             "memutih": 0.18, "kelaparan": 0.24, "stanford": 0.16, "sehat": 1.0, "memutih#2": 0.24, "sentuhan#2": 1.0,
             "kembali": 0.2, "diuji": 0.16, "minggu": 0.2, "milimeter": 0.32, "mati": 0.22, "menolak": 0.16, "organ": 0.18}
    G, R, Y = "{\\c&H5AFF8C&}", "{\\c&H5A5AFF&}", "{\\c&H00E1FF&}"  # green, red, back to the title yellow
    # clips/skema_*.mp4 are the heat and algae overlay, the reconstructed fall and recovery, the 10-pair test
    # and the rejection made by skema26.py
    SHOTS = [
        (0, "hidup", "img/1354925.jpg", 0, "f", True, {"grade": "cold", "zoom": 0.1, "pos": 0.6}),
        ("hidup", "sentuhan", "img/3628397.jpg", 0, "f", True, {"pos": 0.62}),
        ("sentuhan", "dan", "img/3628397.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.62}),
        ("dan", "kepanasan", "clips/192281.mp4", 1.0, "v", True, {"pan": (0.3, 0.6)}),
        ("kepanasan", "memutih", "clips/skema_panas.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("memutih", "di", "img/7754905.jpg", 0, "f", True, {"grade": "muted", "zoom": 0.08}),
        ("di", "diuji", "clips/skema_sentuh.mp4", 0, "v", False, {"tag": "rekonstruksi", "zoom": 0}),
        ("diuji", "milimeter", "clips/skema_uji.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("milimeter", "mati", "img/20497v.jpg", 0, "f", True, {"zoom": 0.05}),  # prep26.py: the skeleton on black
        ("mati", "tapi", "img/20497v.jpg", 0, "f", True, {"zoom": "punch"}),
        ("tapi", "seperti", "clips/skema_tolak.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("seperti", "kirim", "clips/378726.mp4", 1.0, "v", True, {"pos": 0.56}),
        ("kirim", "end", "clips/273757.mp4", 1.0, "v", False, {"zoom": "pull"}),
    ]
    TITLES = [
        (0, "hidup", "KARANG SEKARAT\\NINI..."),
        ("hidup", "dan", f"{G}HIDUP LAGI{Y}\\NKARENA SATU\\NSENTUHAN"),
        ("dan", "kepanasan", "DITEMUKAN\\NTANPA SENGAJA\\N{\\fs50}studi Stanford, terbit 14 Okt 2026"),
        ("kepanasan", "memutih", "LAUT KEPANASAN,\\NALGA DIUSIR\\N{\\fs50}alga = sampai 90% energi karang"),
        ("memutih", "di", "MEMUTIH,\\NLALU KELAPARAN\\N{\\fs50}84% terumbu dunia kena panas\\Npemutih (2023-2025)"),
        ("di", "di#2", "LAB STANFORD,\\NCALIFORNIA\\N{\\fs50}potongan sehat menimpa\\Nkembarannya (klon)"),
        ("di#2", "warnanya", "DI TITIK\\NSENTUHAN..."),
        ("warnanya", "diuji", f"{G}WARNANYA\\NKEMBALI!{Y}\\N{{\\fs50}}alga terlihat pindah\\Ndalam 3 hari"),
        ("diuji", "pulih", "UJI 10 PASANG\\NKARANG KEMBAR"),
        ("pulih", "yang#3", f"{G}PULIH PENUH{Y}\\NDALAM 7 MINGGU ✓"),
        ("yang#3", "mati", "DIPISAH\\NBEBERAPA MM..."),
        ("mati", "tapi", f"DIPISAH\\NBEBERAPA MM...\\N{R}MATI"),
        ("tapi", "karang#4", "TAPI HARUS\\NKEMBARAN SENDIRI\\N{\\fs50}klon dari koloni yang sama"),
        ("karang#4", "seperti", f"KARANG ASING\\N{R}SALING MENOLAK"),
        ("seperti", "kirim", "SEPERTI TUBUH\\NMENOLAK ORGAN\\NCANGKOKAN"),
        ("kirim", "end", "KIRIM KE\\NSAUDARAMU YANG\\NSELALU MENOLONGMU!\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {}
elif EP == "27":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 30,43 s: no tightening, a small speed-up
    AUDIO = "vo27.mp3"
    G, R, Y = "{\\c&H5AFF8C&}", "{\\c&H5A5AFF&}", "{\\c&H00E1FF&}"  # green, red, back to the title yellow
    # clips/skema_*.mp4 are the 1859 map, the "TIDAK TERJUAL" stamp on the loose diamonds and the 70 -> 38 carat cut made by skema27.py
    SHOTS = [
        (0, "konon", "img/316611.jpg", 0, "f", True, {"zoom": 0.06, "top": 0.25}),  # the whole stone under the title
        ("konon", "ia", "clips/107255.mp4", 1.0, "v", True, {"pos": 0.86}),  # the candle and the compass
        ("ia", "belanda", "img/3713564.jpg", 0, "f", False, {"zoom": 0.08, "tag": "pasar terapung Lok Baintan, hari ini"}),
        ("belanda", "berlian#2", "clips/21413.mp4", 2.0, "v", False, {"grade": "dim"}),
        ("berlian#2", "di", "clips/skema_peta.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("di", "akhirnya", "clips/skema_asah.mp4", 0, "v", True, {"zoom": 0}),
        ("akhirnya", "lebih", "img/1269462.jpg", 0, "f", False, {"zoom": 0.08}),
        ("lebih", "tahun", "img/4825124.jpg", 0, "f", True, {"zoom": 0.06}),
        ("tahun", "indonesia", "clips/24671.mp4", 2.0, "v", False, {}),
        ("indonesia", "tapi", "clips/24671.mp4", 4.37, "v", False, {"zoom": "punch"}),
        ("tapi", "kirim", "clips/skema_karat.mp4", 0, "v", False, {"tag": "skema", "zoom": 0}),
        ("kirim", "end", "img/3569545.jpg", 0, "f", False, {"zoom": "pull"}),
    ]
    TITLES = [
        (0, "tak", "BERLIAN\\NSULTAN BANJAR\\NINI..."),
        ("tak", "konon", f"BERLIAN\\NSULTAN BANJAR\\N{R}TAK PERNAH LAKU"),
        ("konon", "terkutuk", "KONON..."),
        ("terkutuk", "ia", f"KONON...\\N{R}TERKUTUK"),
        ("ia", "belanda", "PUSAKA\\NKESULTANAN BANJAR\\N{\\fs50}milik Sultan Adam, lambang kedaulatan"),
        ("belanda", "berlian#2", "1859: BELANDA\\NMEREBUT\\NBANJARMASIN"),
        ("berlian#2", "di", f"JADI {R}RAMPASAN\\NPERANG{Y}\\N{{\\fs50}}kesultanan Banjar dihapus"),
        ("di", "tetap", "1870: DIASAH\\NDI BELANDA"),
        ("tetap", "akhirnya", f"TETAP\\N{R}TAK LAKU"),
        ("akhirnya", "tahun", "RIJKSMUSEUM,\\NAMSTERDAM\\N{\\fs50}dipajang sejak 1902 (124 tahun)"),
        ("tahun", "tapi", "9 OKTOBER 2026\\NRESMI DISERAHKAN\\NKEMBALI!\\N{\\fs50}bersama 19 benda budaya lain,\\Nfisiknya tiba awal 2027"),
        ("tapi", "dan", "PERGI\\N±70 KARAT..."),
        ("dan", "kirim", f"PULANG\\N{R}38 KARAT{Y}\\N{{\\fs50}}hampir separuh hilang saat diasah"),
        ("kirim", "end", "KIRIM KE TEMANMU\\NYANG URANG\\NBANJAR!\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {}
elif EP == "28":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 32,21 s: the plain pauses trimmed, then a small speed-up
    AUDIO = "vo28.mp3"
    # the dramatic pauses ("perunggu...", "Padahal...", "Sakara...", "raja...", "medis...") are kept whole
    TIGHT = {"perunggu": 1.0, "medis": 0.3, "padahal": 1.0, "dokter": 0.3, "weni": 0.36, "sakara": 1.0, "lebih": 0.3,
             "banyak": 0.3, "raja": 1.0, "dokter#2": 0.3, "mengingatkan": 0.24, "pejabat#2": 0.3, "medis#2": 1.0, "hipokrates": 0.3}
    G, R, Y, WT = "{\\c&H5AFF8C&}", "{\\c&H5A5AFF&}", "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # clips/skema_*.mp4 are the stethoscope crossed out, the tools as grave goods, the tools lighting up and the time line
    # to Hippocrates made by skema28.py
    RELIEF = "ilustrasi: relief pejabat lain di Saqqara"
    SHOTS = [
        (0, "diduga", "img/3326900.jpg", 0, "f", False, {"zoom": 0.06, "top": 0.4, "pos": 0.3, "tag": RELIEF}),
        ("diduga", "padahal", "img/3326900.jpg", 0, "f", False, {"zoom": "punch", "top": 0.4, "pos": 0.3, "tag": RELIEF}),
        ("padahal", "namanya", "clips/skema_coret.mp4", 0, "v", True, {"zoom": 0.04}),
        ("namanya", "usianya", "img/3326950.jpg", 0, "f", False, {"zoom": 0.06, "top": 0.2, "pos": 0.45, "tag": "Saqqara, hari ini"}),
        ("usianya", "gelarnya", "img/7259923.jpg", 0, "f", True, {"zoom": 0.08, "pos": 0.6}),
        ("gelarnya", "ahli", "img/597658.jpg", 0, "f", True, {"grade": "dim", "zoom": 0.05}),
        ("ahli", "tapi", "clips/skema_bekal.mp4", 0, "v", False, {"tag": "ilustrasi + skema", "zoom": 0.03}),
        ("tapi", "seribu", "clips/skema_alat.mp4", 0, "v", False, {"tag": "skema", "zoom": 0.06}),
        ("seribu", "kirim", "clips/skema_waktu.mp4", 0, "v", False, {"tag": "ilustrasi + skema", "zoom": 0.03}),
        ("kirim", "end", "clips/6015.mp4", 1.0, "v", True, {"pos": 0.62}),
    ]
    # "tak ada DOKTER" is struck through with a red bar wiped in from the left (a vector drawing; its box is DOKTER at \fs80)
    STRIKE = ("{\\an7\\pos(%d,%d)\\bord3\\shad0\\3c&H000000&\\c&H3030E8&\\clip(%d,0,%d,1920)\\t(0,180,\\clip(%d,0,%d,1920))\\p1}"
              "m 0 0 l %d 0 %d %d 0 %d{\\p0}")
    SX0, SX1, SY, SH = 384, 698, 752, 15  # DOKTER's letters span x 406-675, y 736-783 (measured on a test frame)
    TITLES = [
        (0, "diduga", "PEJABAT FIRAUN\\NINI..."),
        ("diduga", "padahal", f"{WT}DIKUBUR BERSAMA{Y}\\NALAT MEDIS?"),
        ("padahal", "dokter", "PADAHAL...\\NTAK PERNAH\\NDISEBUT"),
        ("dokter", "namanya", f"PADAHAL...\\NTAK PERNAH\\NDISEBUT {R}DOKTER"),
        ("namanya", "makamnya", "WENI"),
        ("makamnya", "usianya", "WENI\\N{\\fs76}SAQQARA, MESIR\\N{\\fs50}makam diumumkan 26 Okt 2026"),
        ("usianya", "gelarnya", "LEBIH DARI\\N4.000 TAHUN\\N{\\fs50}zaman Kerajaan Lama,\\Ndekat piramida Raja Merenre"),
        ("gelarnya", "ahli", "GELARNYA:"),
        ("wali", "ahli", "{\\fs80}WALI KOTA ✓", {"pos": (8, 540, 420)}),
        ("bendahara", "ahli", "{\\fs80}BENDAHARA RAJA ✓", {"pos": (8, 540, 520)}),
        ("raja+0.45", "ahli", "{\\fs80}PEMIMPIN EKSPEDISI ✓", {"pos": (8, 540, 620)}),
        ("tak#2", "ahli", f"{{\\fs80}}{R}DOKTER", {"pos": (8, 540, 720)}),
        ("dokter#2", "ahli", STRIKE % (SX0, SY, SX0, SX0, SX0, SX1, SX1 - SX0, SX1 - SX0, SH, SH), {"raw": True}),
        ("ahli", "sering", "AHLI\\NMENGINGATKAN..."),
        ("sering", "tapi", "SERING JADI\\NBEKAL KUBUR\\N{\\fs50}fungsi alat Weni masih diteliti,\\Nlogamnya akan diuji"),
        ("tapi", "seribu", "KALAU TERBUKTI\\NALAT MEDIS..."),
        ("seribu", "sebelum", "±1.800 TAHUN..."),
        ("sebelum", "kirim", "±1.800 TAHUN\\NSEBELUM\\NHIPPOCRATES!"),
        ("kirim", "end", "KIRIM KE\\NTEMANMU YANG\\NKULIAH\\NKEDOKTERAN!\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {"Sakara...": "Saqqara...", "Hipokrates!": "Hippocrates!"}
elif EP == "29":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 33,84 s: prep29.py cuts "Kok bisa?" (32,81 s), then the plain pauses trimmed and a speed-up
    AUDIO = "vo29cut.wav"
    # the dramatic pauses ("Banjar...", "ini, belum", "ditangkap...", "Belanda...", "Gana...") are kept whole
    TIGHT = {"banjar": 1.0, "ini": 1.0, "belum": 0.39, "antasari": 0.3, "ditangkap": 1.0, "martapura": 0.32, "belanda#2": 1.0,
             "laiden": 0.32, "pulang": 0.28, "gana": 1.0, "juga": 0.3}
    G, R, Y = "{\\c&H5AFF8C&}", "{\\c&H5A5AFF&}", "{\\c&H00E1FF&}"
    SHOTS = [
        (0, "tapi", "img/316611.jpg", 0, "f", True, {"zoom": 0.06, "top": 0.44}),  # the same stone as #27, below the 5-line title
        ("tapi", "namanya", "img/7555673.jpg", 0, "f", True, {"zoom": 0.04, "top": 0.45, "pos": 0.04, "tag": "ilustrasi: bukan tengkorak Demang Lehman"}),
        ("namanya", "seperjuangan", "img/5907266.jpg", 0, "f", False, {"zoom": 0.06, "pos": 0.2, "tag": "Kalimantan Selatan, hari ini"}),
        ("seperjuangan", "ia", "img/5907266.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.2, "tag": "Kalimantan Selatan, hari ini"}),
        ("ia", "kepalanya", "clips/230528.mp4", 1.0, "v", False, {"grade": "cold"}),
        ("kepalanya", "tercatat", "img/6389684.jpg", 0, "f", False, {"zoom": 0.06, "pos": 0.62, "tag": "Leiden, hari ini"}),
        ("tercatat", "awal", "img/1867707.jpg", 0, "f", True, {"zoom": 0.06, "pos": 0.5}),
        ("awal", "padahal", "clips/24671.mp4", 2.0, "v", False, {}),
        ("padahal", "dari", "clips/21398.mp4", 2.0, "v", False, {}),
        ("dari", "kirim", "img/114290.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "tag": "Leiden, hari ini"}),
        ("kirim", "end", "img/7573238.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.45, "tag": "Banjarmasin, hari ini"}),
    ]
    TITLES = [
        (0, "tapi", "BELANDA RESMI\\NMENGEMBALIKAN\\NBERLIAN SULTAN\\NBANJAR...\\N{\\fs50}9 Okt 2026 (lihat #27)"),
        ("tapi", "belum", "TAPI KEPALA\\NPANGLIMA INI..."),
        ("belum", "namanya", f"TAPI KEPALA\\NPANGLIMA INI...\\N{R}BELUM"),
        ("namanya", "seperjuangan", "DEMANG LEHMAN\\N{\\fs50}panglima Perang Banjar,\\Nlahir ±1832 di Barabai"),
        ("seperjuangan", "ia", "DEMANG LEHMAN\\N{\\fs50}seperjuangan\\NPangeran Antasari"),
        ("ia", "digantung", "DITANGKAP\\NLEWAT TIPU DAYA..."),
        ("digantung", "kepalanya", "27 FEBRUARI 1864\\N{\\fs50}dihukum gantung Belanda\\Ndi Martapura"),
        ("kepalanya", "tercatat", "DIBAWA\\NKE BELANDA\\N{\\fs50}tercatat tiba tahun 1867"),
        ("tercatat", "awal", "KOLEKSI MUSEUM\\NANATOMI LEIDEN\\N{\\fs50}label katalog: \"Demang Lèman,\\NBorneo (Martapoera)\""),
        ("awal", "padahal", "5 OKTOBER 2026:\\NKALSEL MINTA\\NKEPALANYA PULANG\\N{\\fs50}Belanda minta surat resmi,\\NPemprov sedang menyiapkannya"),
        ("padahal", "dari", "2009: KEPALA\\NRAJA GHANA\\NDIPULANGKAN\\N{\\fs50}Raja Badu Bonsu II,\\Ndieksekusi Belanda tahun 1838"),
        ("dari", "kirim", "DARI\\NLEIDEN JUGA!\\N{\\fs50}disimpan di koleksi anatomi\\NLUMC, Leiden"),
        ("kirim", "end", "KIRIM KE TEMANMU,\\NSUPAYA BELIAU\\NTIDAK DILUPAKAN!\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {"Léhman,": "Lehman,", "Laiden.": "Leiden.", "Laiden": "Leiden", "Gana...": "Ghana..."}
elif EP == "30":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 29,81 s: no tightening, a 1,4 % speed-up
    AUDIO = "vo30.mp3"
    G, R, Y, WT = "{\\c&H5AFF8C&}", "{\\c&H5A5AFF&}", "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    O = "{\\c&H1E8CFF&}"  # the orange of the ANAK segment in skema_persen
    XIAN = "Xi'an, China"
    # clips/skema_*.mp4 are the fingerprint glowing on a warrior's cheek, the ridge widths compared and the share bar over the
    # potter photos, made by skema30.py; the hook is 2669203 (faces sit clear of the captions), 4366989 is the cheek close-up
    SHOTS = [
        (0, "sidik", "img/2669203.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.42, "grade": "warm", "tag": XIAN}),
        ("sidik", "ini#2", "clips/skema_sidik.mp4", 0, "v", False, {"zoom": "punch", "grade": "warm", "tag": XIAN + " · sidik jari: ilustrasi"}),
        ("ini#2", "penjaga", "img/6362566.jpg", 0, "f", False, {"zoom": 0.06, "grade": "warm", "tag": XIAN}),
        ("penjaga", "peneliti", "img/4855072.jpg", 0, "b", False, {"zoom": 0.06, "grade": "warm", "tag": XIAN}),
        ("peneliti", "tertinggal", "img/1837073.jpg", 0, "f", True, {"zoom": 0.06}),
        ("tertinggal", "lebar", "img/1837073.jpg", 0, "f", True, {"zoom": "punch"}),
        ("lebar", "hasilnya", "clips/skema_alur.mp4", 0, "v", False, {"zoom": 0.03, "tag": "skema"}),
        ("hasilnya", "dan#2", "clips/skema_persen1.mp4", 0, "v", False, {"zoom": 0.04, "tag": "ilustrasi + skema"}),
        ("dan#2", "tag", "clips/skema_persen2.mp4", 0, "v", False, {"zoom": 0.04, "tag": "ilustrasi + skema"}),
        ("tag", "end", "clips/45455.mp4", 0.5, "v", True, {"grade": "warm"}),
    ]
    TITLES = [
        (0, "tapi", "DIKIRA BUATAN\\NPRIA..."),
        ("tapi", "ini#2", f"{WT}...TAPI {Y}SIDIK\\NJARINYA{WT}\\NBERKATA LAIN"),
        ("ini#2", "penjaga", "PASUKAN TERAKOTA\\N{\\fs50}±8.000 prajurit tanah liat\\Ndekat Xi'an, China"),
        ("penjaga", "peneliti", "PENJAGA MAKAM\\NKAISAR PERTAMA\\NCHINA\\N{\\fs50}Qin Shi Huang, ±2.200 tahun lalu"),
        ("peneliti", "lebar", "79 SIDIK JARI\\N{\\fs50}dari patung di Lubang 1\\NJournal of Cultural Heritage, 2026"),
        ("lebar", "hasilnya", "LEBAR ALUR =\\NPETUNJUK USIA &\\NJENIS KELAMIN"),
        ("hasilnya", "sepertiga", "HASILNYA..."),
        ("sepertiga", "dan#2", "SEPERTIGA\\NDIDUGA PEREMPUAN\\N{\\fs50}±32,7% sidik jari, perkiraan model"),
        ("dan#2", "anak", "LEBIH DARI\\NSEPERLIMA..."),
        ("anak", "tag", f"{O}ANAK{Y} DI BAWAH\\N15 TAHUN!\\N{{\\fs50}}±22,3% · bagian sidik jari,\\Nbukan jumlah pekerja"),
        ("tag", "end", "TAG TEMANMU\\NYANG HOBI MAIN\\NTANAH LIAT!\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {"Cina.": "China."}
elif EP == "31":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 30,51 s: no tightening, a 3,8 % speed-up
    AUDIO = "vo31.mp3"
    G, R, Y, WT = "{\\c&H5AFF8C&}", "{\\c&H5A5AFF&}", "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    BUKAN, BDG = "ilustrasi: bukan Earhart", "Bandung, hari ini"
    # clips/skema_*.mp4 are the Bandung-Surabaya-Bandung flight map, the airliner fading from the sky and the letter on hotel paper,
    # made by skema31.py
    SHOTS = [
        (0, "pilot", "img/808398.jpg", 0, "f", False, {"zoom": 0.07, "top": 0.15, "grade": "aged", "tag": BUKAN}),
        ("pilot", "masih", "img/808398.jpg", 0, "f", False, {"zoom": "punch", "top": 0.15, "grade": "aged", "tag": BUKAN}),
        ("masih", "namanya", "img/1595296.jpg", 0, "b", False, {"zoom": "punch", "tag": BDG}),
        ("namanya", "sedang", "img/808401.jpg", 0, "f", False, {"zoom": 0.06, "grade": "aged", "tag": BUKAN}),
        ("sedang", "di#2", "img/808401.jpg", 0, "f", False, {"zoom": "punch", "grade": "aged", "tag": BUKAN}),
        ("di#2", "sempat", "img/7399896.jpg", 0, "f", True, {"zoom": 0.07, "pos": 0.45, "grade": "aged"}),
        ("sempat", "lalu", "clips/skema_rute.mp4", 0, "v", False, {"zoom": 0.03, "tag": "skema"}),
        ("lalu", "bulan", "clips/skema_lenyap.mp4", 0, "v", False, {"zoom": 0.06, "grade": "night", "tag": "ilustrasi: bukan pesawat Earhart"}),
        ("bulan", "ternyata", "img/7882119.jpg", 0, "f", False, {"zoom": 0.06, "pos": 0.4, "grade": "muted", "tag": "ilustrasi: bukan Nikumaroro"}),
        ("ternyata", "dan", "img/482653.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.3, "grade": "muted"}),
        ("dan", "kirim", "clips/skema_surat.mp4", 0, "v", False, {"zoom": 0.04, "tag": "ilustrasi"}),
        ("kirim", "end", "img/6839388.jpg", 0, "f", False, {"zoom": 0.06, "pos": 0.4, "grade": "warm", "tag": BDG}),
    ]
    TITLES = [
        (0, "pilot", "5 HARI SEBELUM\\NLENYAP..."),
        ("pilot", "masih", "PILOT PEREMPUAN\\NPALING TERKENAL\\NSEDUNIA"),
        ("masih", "bandung", f"{WT}...MASIH DI"),
        ("bandung", "namanya", f"{WT}...MASIH DI\\N{Y}BANDUNG"),
        ("namanya", "sedang", "AMELIA EARHART"),
        ("sedang", "di#2", "AMELIA EARHART\\N{\\fs50}1937: terbang keliling dunia\\Nbersama navigator Fred Noonan"),
        ("di#2", "sempat", "DIPERBAIKI DI ANDIR\\N{\\fs50}lapangan terbang Bandung,\\Noleh mekanik KNILM"),
        ("sempat", "lalu", "BOLAK-BALIK\\NSURABAYA\\N{\\fs50}24–25 Juni 1937: alat terbang\\Njarak jauhnya bermasalah lagi"),
        ("lalu", "bulan", "2 JULI 1937:\\NLENYAP DI ATAS\\NPASIFIK\\N{\\fs50}pesawatnya tak pernah ditemukan"),
        ("bulan", "ternyata", "OKT 2026 ·\\NNIKUMARORO\\N{\\fs50}ekspedisi ke \"Taraia Object\",\\Ndiduga pesawatnya sejak 2020"),
        ("ternyata", "dan", "TERNYATA CUMA\\NTUMPUKAN POHON\\N{\\fs50}Purdue & ALI, 19 Okt 2026:\\N\"kemungkinan besar\""),
        ("dan", "ditulis", "SURAT FRED NOONAN\\N{\\fs50}navigator Earhart, 23 Juni 1937"),
        ("ditulis", "kirim", f"{WT}DITULIS DI {Y}GRAND\\NHOTEL PREANGER\\N{{\\fs50}}{WT}Bandung; hotelnya masih berdiri\\Ndi Jl. Asia Afrika"),
        ("kirim", "end", "KIRIM KE TEMANMU\\NORANG BANDUNG!\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {"Erhart,": "Earhart,"}
elif EP == "32":
    STYLE, LUFS, PAD, TEMPO = 2, -15, 1.161, 1.0  # the v4 take is 28,84 s: natural speed, the CTA card held 1,2 s to land on 30,0 s
    AUDIO = "vo32.mp3"
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    PETI, MAINAN = "ilustrasi: bukan peti aslinya", "ilustrasi: bukan mainan aslinya"
    AYAM2 = 1.067  # where the "Ayam jago itu" shot starts inside skema_ayam (read off `plan`)
    # made by skema32.py: img/5798229v.jpg frames the hook photo with the lid seam above the captions, skema_buka lights the seam
    # on "dibuka", skema_ayam shakes the clay rooster on "kerincingan" and opens a window on its pellets on "butirannya";
    # clips/*s.mp4 are the two toy photos as clips for the split screen
    SHOTS = [
        (0, "dan", "img/5798229v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "dusk", "tag": PETI}),
        ("dan", "ditemukan", "clips/skema_buka.mp4", 0, "v", False, {"zoom": "punch", "grade": "dusk", "tag": PETI}),
        ("ditemukan", "di#3", "img/4150405.jpg", 0, "f", False, {"zoom": 0.06, "tag": "Museum MINAC, Constanța"}),
        ("di#3", "karangan", "img/3610252.jpg", 0, "f", False, {"zoom": 0.07, "top": 0.12, "grade": "cold", "tag": PETI}),
        ("karangan", "bahkan", "img/2354950.jpg", 0, "f", True, {"zoom": 0.06, "grade": "aged"}),
        ("bahkan", "ia", "img/2354950.jpg", 0, "f", True, {"zoom": "punch", "grade": "aged"}),
        ("ia", "kuda", "clips/6252750s.mp4|clips/2505841s.mp4", "0|0", "s", False, {"pos": "0.39|0.95", "grade": "warm", "tag": MAINAN}),
        ("kuda", "ayam", "img/6252750.jpg", 0, "f", False, {"zoom": 0.06, "pos": 0.39, "grade": "warm", "tag": MAINAN}),
        ("ayam", "ayam#2", "clips/skema_ayam.mp4", 0, "v", False, {"zoom": 0.04, "grade": "warm", "tag": MAINAN}),
        ("ayam#2", "kirim", "clips/skema_ayam.mp4", AYAM2, "v", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi + skema"}),
        ("kirim", "end", "img/1799224.jpg", 0, "f", True, {"zoom": 0.06, "pos": 0.05}),
    ]
    TITLES = [
        (0, "dan", "TERSEGEL\\N1.800 TAHUN..."),
        ("dan", "dibuka", f"{WT}...DAN BARU SAJA"),
        ("dibuka", "ditemukan", f"{WT}...DAN BARU SAJA\\N{Y}DIBUKA!\\N{{\\fs50}}{WT}27 Oktober 2026"),
        ("ditemukan", "di#3", "PEMAKAMAN\\NKUNO TOMIS\\N{\\fs50}kini Constanța, Rumania;\\Nmakamnya belum pernah dibongkar"),
        ("di#3", "seorang", "DI DALAMNYA..."),
        ("seorang", "karangan", "SEORANG BOCAH\\N{\\fs50}usianya masih diteliti"),
        ("karangan", "bahkan", "KARANGAN\\NBUNGANYA\\NMASIH ADA..."),
        ("bahkan", "ia", f"{WT}...BAHKAN\\N{Y}RAMBUTNYA\\N{{\\fs50}}{WT}peti kayunya pun hampir utuh"),
        ("ia", "kuda", "DIBEKALI 2 MAINAN\\NTANAH LIAT\\N{\\fs50}catnya pun masih terlihat"),
        ("kuda", "ayam", "KUDA KECIL..."),
        ("ayam", "ayam#2", f"{WT}KUDA KECIL...\\N{Y}& AYAM JAGO"),
        ("ayam#2", "kerincingan", "AYAM JAGO ITU\\NTERNYATA..."),
        ("kerincingan", "butirannya", "KERINCINGAN!"),
        ("butirannya", "kirim", "BUTIRANNYA\\NMASIH ADA\\NDI DALAM!"),
        ("kirim", "end", "KIRIM KE TEMANMU\\NYANG MASIH SIMPAN\\NMAINAN MASA KECIL!\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {}
elif EP == "33":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 32,88 s: plain pauses tightened, then sped up to land on 30,0 s
    AUDIO = "vo33.mp3"
    # the hook, "parah", "utuh", "obat" and "dunia" keep their dramatic pauses
    TIGHT = {"ini": 1.0, "buktinya": 0.30, "parah": 1.0, "aneh": 0.40, "rupanya": 0.30, "utuh": 1.0, "obat": 1.0, "dunia": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema33.py: img/3258364v.jpg frames the hook photo so the cut nuts sit under the title, img/3258364es.jpg adds a frost rim,
    # img/5536858v.jpg sets the man with toothache lower so the title clears his eyes; skema_gigi shows the dental X-ray and, on "lekukan",
    # a molar diagram whose round notch lights up; skema_ukuran frames dried areca nuts higher in the frame and locks a dashed
    # "10-20 mm" circle on one; skema_globe pushes in on Sulawesi and drops a pulsing gold dot on it on "tertua"
    SHOTS = [
        (0, "zaman", "img/3258364v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "pop"}),
        ("zaman", "buktinya", "img/3258364es.jpg", 0, "f", False, {"zoom": "punch", "grade": "cold"}),
        ("buktinya", "berumur", "img/780297.jpg", 0, "f", False, {"zoom": 0.06, "tag": "Bantimurung, Maros"}),
        ("berumur", "giginya", "img/1835825.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.66, "grade": "cold", "tag": "ilustrasi: bukan gua aslinya"}),
        ("giginya", "rupanya", "clips/skema_gigi.mp4", 0, "v", False, {"zoom": 0.04, "tag": "ilustrasi + skema"}),
        ("rupanya", "zat", "clips/skema_ukuran.mp4", 0, "v", False, {"zoom": 0.04, "tag": "skema"}),
        ("zat", "diduga", "img/1817641.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.6, "grade": "bright"}),
        ("diduga", "ini#2", "img/5536858v.jpg", 0, "f", True, {"zoom": 0.06, "grade": "warm"}),
        ("ini#2", "tumbuhan", "clips/skema_globe.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tumbuhan", "tag", "img/241989.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.6, "grade": "pop"}),
        ("tag", "end", "img/4671646.jpg", 0, "f", False, {"zoom": 0.06, "grade": "warm"}),
    ]
    TITLES = [
        (0, "zaman", "PINANG INI..."),
        ("zaman", "buktinya", f"{WT}...SEJAK\\N{Y}ZAMAN ES?!"),
        ("buktinya", "berumur", "GIGI MANUSIA\\NPURBA SULAWESI\\N{\\fs50}gua Leang Bulu Bettue (Maros)\\N& Leang Cappalombo (Bone)"),
        ("berumur", "giginya", "HINGGA\\N25.000 TAHUN\\N{\\fs50}umurnya 16.000–25.000 tahun"),
        ("giginya", "dengan", "GIGINYA\\NRUSAK PARAH..."),
        ("dengan", "rupanya", "...ADA LEKUKAN\\NBULAT ANEH"),
        ("rupanya", "zat", "BEKAS MENGEMUT\\NPINANG UTUH\\N{\\fs50}bukan dikunyah, tapi diemut\\Nbertahun-tahun"),
        ("zat", "diduga", "ZAT PINANGNYA\\NMASIH ADA!\\N{\\fs50}arekolin terdeteksi\\Ndi jaringan gigi"),
        ("diduga", "ini#2", "OBAT\\NSAKIT GIGI?\\N{\\fs50}arekolin bisa meredakan nyeri\\N{\\fs40\\c&HFFFFFF&}*kini pinang diketahui memicu\\Nkanker mulut, jangan ditiru"),
        ("ini#2", "tertua", "INI BUKTI..."),
        ("tertua", "tumbuhan", f"{WT}BUKTI\\N{Y}TERTUA DI DUNIA!\\N{{\\fs50}}{WT}rekor lama: ribuan tahun,\\Nkini hingga 25.000 tahun"),
        ("tumbuhan", "tag", "TUMBUHAN\\NPENGARUH OTAK\\N{\\fs50}pinang kini no. 4 di dunia,\\Nsetelah alkohol, kafein & nikotin"),
        ("tag", "end", "TAG TEMANMU\\NYANG HOBI\\NMAKAN PINANG!\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {}
elif EP == "34":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 33,52 s: prep34.py cuts "Tengah malam," (32,22 s), then plain pauses tightened and a speed-up
    AUDIO = "vo34cut.wav"
    # the dramatic pauses ("Laba-laba ini...", "malam...", "berkedut...", "kita...", "dibuat...", "Besoknya?", "itu...") are kept whole
    TIGHT = {"ini": 1.0, "malam": 1.0, "berkedut": 1.0, "kita": 1.0, "dibuat": 1.0, "besoknya": 1.0, "itu#3": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LABA = "ilustrasi: laba-laba pelompat"  # no Portia fimbriata on Pixabay: every spider is another jumping spider
    # made by skema34.py: img/2150062v.jpg sets the Bonn tower under the title (sky continued above); img/8069142v.jpg sets the
    # sleeping woman lower over a blurred copy so the title clears her face; img/2013929v.jpg frames the man with the phone;
    # skema_ir is the white jumping spider in a night-camera look (green mono, grain, REC, IR, a running clock) with leg twitches
    # on "berkedut"; skema_mata pushes in on the hook spider's eyes in the same look while their inner shine darts left and right;
    # skema_weker shakes the blurred alarm clock as if it rings
    SHOTS = [
        (0, "balas", "img/300437.jpg", 0, "f", False, {"zoom": 0.06, "grade": "pop", "tag": LABA}),
        ("balas", "peneliti", "img/300437.jpg", 0, "f", False, {"zoom": "punch", "grade": "night", "tag": LABA}),
        ("peneliti", "kamera", "img/2150062v.jpg", 0, "f", False, {"zoom": 0.06, "tag": "Universitas Bonn, Jerman"}),
        ("kamera", "matanya", "clips/skema_ir.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + efek"}),
        ("matanya", "mirip", "clips/skema_mata.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + efek"}),
        ("mirip", "tapi", "img/8069142v.jpg", 0, "f", True, {"zoom": 0.06, "grade": "night"}),
        ("tapi", "saat#2", "img/8411355.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.76, "grade": "dim", "tag": LABA}),
        ("saat#2", "lalu", "clips/skema_weker.mp4", 0, "v", True, {"zoom": 0.0}),
        ("lalu", "begadang", "img/6510044.jpg", 0, "f", False, {"zoom": 0.06}),
        ("begadang", "besoknya", "img/6510044.jpg", 0, "f", False, {"zoom": "punch"}),
        ("besoknya", "delapan", "img/3500156.jpg", 0, "f", False, {"zoom": 0.06, "grade": "warm", "tag": LABA}),
        ("delapan", "kirim", "img/3500156.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": LABA}),
        ("kirim", "end", "img/2013929v.jpg", 0, "f", False, {"zoom": 0.06}),
    ]
    TITLES = [
        (0, "balas", "LABA-LABA INI..."),
        ("balas", "peneliti", f"{WT}...BISA {Y}BALAS\\NDENDAM TIDUR?!"),
        ("peneliti", "kamera", "PENELITI\\NUNIVERSITAS BONN\\N{\\fs50}laba-laba pelompat\\N{\\i1}Portia fimbriata{\\i0} (Australia)"),
        ("kamera", "kakinya", "DIREKAM\\NTIAP MALAM\\N{\\fs50}pakai kamera inframerah,\\Nberhari-hari"),
        ("kakinya", "matanya", "KAKI\\NBERKEDUT..."),
        ("matanya", "mirip", f"{WT}...MATA\\N{Y}BERGERAK-GERAK!"),
        ("mirip", "tapi", "MIRIP KITA\\NSAAT BERMIMPI\\N{\\fs50}mirip fase REM, fase tidur\\Nyang penuh mimpi"),
        ("tapi", "saat#2", "TIDUR ATAU\\NCUMA DIAM?"),
        ("tapi>", "saat#2", "{\\fs260\\bord9\\t(0,250,\\fscx118\\fscy118)\\t(250,500,\\fscx100\\fscy100)\\t(500,750,\\fscx118\\fscy118)"
                            "\\t(750,1000,\\fscx100\\fscy100)\\t(1000,1250,\\fscx118\\fscy118)\\t(1250,1500,\\fscx100\\fscy100)}?",
         {"pos": (5, 950, 760)}),
        ("saat#2", "lalu", "PALING SUSAH\\NDIBANGUNKAN\\N{\\fs50}dites pakai suara:\\Nreaksinya paling lambat,\\Nada yang tak bereaksi sama sekali"),
        ("lalu", "besoknya", "DIBUAT BEGADANG\\NSEMALAMAN\\N{\\fs50}tidurnya diganggu lalat buah"),
        ("besoknya", "fase#2", f"{WT}BESOKNYA?\\N{Y}BALAS DENDAM\\NTIDUR!"),
        ("fase#2", "delapan", f"{WT}FASE MIRIP\\NMIMPI ITU..."),
    ]
    # on "delapan puluh persen" the number counts up under the title, then the last step pops
    STEP = 0.03
    TITLES += [(f"delapan+{k * STEP:.2f}", f"delapan+{(k + 1) * STEP:.2f}",
                f"{WT}FASE MIRIP\\NMIMPI ITU...\\N{Y}{{\\fs200}}+{5 * k}%", {"raw": True}) for k in range(16)]
    TITLES += [(f"delapan+{16 * STEP:.2f}", "kirim",
                f"{WT}FASE MIRIP\\NMIMPI ITU...\\N{Y}{{\\fs200\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}+80%"
                f"\\N{{\\fs50}}{WT}lebih lama dari malam biasa", {"raw": True}),
               ("kirim", "end", "KIRIM KE TEMANMU\\NYANG HOBI\\NBEGADANG!\\N{\\fs58\\c&HFFFFFF&}@titikheran")]
    FIX = {"kakinya": "Kakinya"}  # after the cut it opens the sentence (shows in the .srt; the burned-in captions are upper case)
elif EP == "35":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 33,60 s: prep35.py cuts "Lalu," (32,76 s), then plain pauses tightened and a speed-up
    AUDIO = "vo35cut.wav"
    # the dramatic pauses ("yakin...", "Maluku...", "mendarat...", "dijuluki...", "Ternyata...", "ilmiahnya...") are kept whole
    TIGHT = {"yakin": 1.0, "maluku": 1.0, "mendarat": 1.0, "dijuluki": 1.0, "ternyata": 1.0, "ilmiahnya": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    HOOK1, KAKI1 = 3.067, 1.333  # where shots 1 and 10 start inside skema_hook and skema_kaki (read off `plan`)
    # made by skema35.py: img/6527482v.jpg frames the hook bird (a lesser bird-of-paradise) under the title; skema_hook rings the
    # spot where its feet should be and pops a "?" on "tak"; img/6527482k.jpg is the bird cut out as a sepia trade skin with no feet,
    # lying tilted in a dark box; skema_terbang floats that skin up through the sunbeams; skema_bulu runs a soft gold light down the
    # plumes; img/6527482z.jpg is close on the stump; skema_kaki rings both feet of 1540371 and draws dashed cut lines above them on
    # "dipotong"; skema_nama is a museum label card for Paradisaea apoda whose parts light up with their meanings on "Artinya";
    # img/6527482c.jpg frames the whole bird lower for the CTA
    SHOTS = [
        (0, "tak", "clips/skema_hook.mp4", 0, "v", False, {"zoom": 0.06, "grade": "pop"}),
        ("tak", "lima", "clips/skema_hook.mp4", HOOK1, "v", False, {"zoom": "punch", "grade": "pop"}),
        ("lima", "dibawa", "img/5779375.jpg", 0, "b", False, {"zoom": 0.06, "tag": "Maluku Utara"}),
        ("dibawa", "tanpa", "img/1572636.jpg", 0, "f", False, {"zoom": 0.07, "grade": "aged", "tag": "ilustrasi: kapal replika"}),
        ("tanpa", "dikira", "img/6527482k.jpg", 0, "f", False, {"zoom": 0.05, "tag": "ilustrasi + efek"}),
        ("dikira", "hanya", "clips/skema_terbang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + efek"}),
        ("hanya", "ia", "img/8687801.jpg", 0, "b", True, {"zoom": 0.08}),
        ("ia", "ke", "clips/skema_bulu.mp4", 0, "v", False, {"zoom": 0.05, "grade": "warm"}),
        ("ke", "ternyata", "img/6527482z.jpg", 0, "f", False, {"zoom": 0.08, "grade": "dim"}),
        ("ternyata", "dipotong", "clips/skema_kaki.mp4", 0, "v", False, {"zoom": 0.05, "grade": "pop"}),
        ("dipotong", "tapi", "clips/skema_kaki.mp4", KAKI1, "v", False, {"zoom": "punch", "grade": "pop"}),
        ("tapi", "paradisea", "img/850868.jpg", 0, "b", False, {"zoom": 0.06, "tag": "patung Linnaeus, Chicago"}),
        ("paradisea", "tanpa#2", "clips/skema_nama.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tanpa#2", "pernah#2", "img/1540371.jpg", 0, "b", False, {"zoom": "punch", "grade": "pop"}),
        ("pernah#2", "end", "img/6527482c.jpg", 0, "f", False, {"zoom": "pull", "grade": "warm"}),
    ]
    TITLES = [
        (0, "cenderawasih", "DULU, EROPA\\NYAKIN..."),
        ("cenderawasih", "lima", f"{WT}...CENDERAWASIH\\N{Y}TAK PUNYA KAKI?!"),
        ("lima", "tanpa", "SEJAK 1522:\\NDIBAWA DARI MALUKU\\N{\\fs50}pertama lewat kapal ekspedisi Magellan,\\Nhadiah Raja Bacan untuk Raja Spanyol"),
        ("tanpa", "dikira", "...TANPA KAKI\\N{\\fs50}begitu kulit dagangannya tiba di Eropa"),
        ("dikira", "ia", "DIKIRA TAK PERNAH\\NMENDARAT\\N{\\fs50}terbang seumur hidup,\\Nhidup dari embun"),
        ("ia", "burung", "DIJULUKI..."),
        ("burung", "ke", "\"BURUNG SURGA\"\\N{\\fs50}bird of paradise\\N(di Maluku: \"burung dewata\")"),
        ("ke", "ternyata", "KE MANA\\NKAKINYA?"),
        ("ke>", "ternyata", "{\\fs260\\bord9\\t(0,250,\\fscx118\\fscy118)\\t(250,500,\\fscx100\\fscy100)\\t(500,750,\\fscx118\\fscy118)"
                            "\\t(750,1000,\\fscx100\\fscy100)}?", {"pos": (5, 330, 1010)}),
        ("ternyata", "dipotong", "TERNYATA\\NKAKINYA ADA!"),
        ("dipotong", "tapi", "DIPOTONG\\NSEBELUM DIJUAL!\\N{\\fs50}kulit dagangan: kaki (dan sering\\Nsayapnya) dibuang"),
        ("tapi", "tanpa#2", "NAMA ILMIAHNYA\\NSAMPAI SEKARANG:"),
        ("tanpa#2", "pernah#2", f"{WT}BURUNG SURGA\\N{Y}TANPA KAKI!\\N{{\\fs50}}{WT}padahal kakinya ada"),
        ("pernah#2", "end", "PERNAH LIHAT\\NCENDERAWASIH\\NLANGSUNG?\\N{\\fs50}jawab di komentar\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {"Paradisea": "Paradisaea"}  # spelled for the TTS; the real name on screen
elif EP == "36":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.94, 30.0  # the v4 take is 30,40 s: plain pauses tightened to 29,06 s, natural speed, the CTA card held 0,94 s
    AUDIO = "vo36.mp3"
    # the dramatic pauses ("tahun...", "parfum...", "Pemiliknya...", "kain...", "siapa?", "Diduga...") are kept whole, and the
    # sentence breaks after "tersentuh!", "koin.", "membawanya." and "dewasa." keep a little more air than the plain ones
    TIGHT = {"tahun": 1.0, "parfum": 1.0, "pemiliknya": 1.0, "kain": 1.0, "siapa": 1.0, "diduga": 1.0,
             "tersentuh": 0.5, "koin": 0.55, "membawanya": 0.5, "dewasa": 0.55}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LEMARI1 = 3.333  # where shot 1 starts inside skema_lemari (read off `plan`)
    # made by skema36.py: skema_lemari frames the old cupboard door with its key (Pixabay 3886500, a stand-in) and lets a gold light
    # leak out of the door's seam on "isinya"; img/3832301v.jpg sets the glass bottle lower in its case, under the title;
    # skema_kalung is the reconstruction: one cloth pouch (from 1281266) in sepia, then 24 small amulets (hands, feet, pine cones,
    # grapes, Bes, Mercury; bone, glass, pottery, crystal) fly out of it one by one onto a cord; skema_tumbuh dissolves the Roman
    # child statue into the Pompeii fresco while the necklace glows below; img/2458500v.jpg sets the arch under the CTA title
    SHOTS = [
        (0, "isinya", "clips/skema_lemari.mp4", 0, "v", True, {"zoom": 0.06}),
        ("isinya", "arkeolog", "clips/skema_lemari.mp4", LEMARI1, "v", True, {"zoom": "punch"}),
        ("arkeolog", "pinset", "img/4053847.jpg", 0, "b", False, {"zoom": 0.06, "tag": "Pompeii, Italia"}),
        ("pinset", "tiga", "img/3832301v.jpg", 0, "f", True, {"zoom": 0.08, "grade": "dim"}),
        ("tiga", "pemiliknya", "img/4786028.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.875, "grade": "warm"}),
        ("pemiliknya", "di", "img/922764.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.51, "grade": "dusk",
                                                                "tag": "ilustrasi: lukisan dinding Pompeii"}),
        ("di", "milik", "clips/skema_kalung.mp4", 0, "v", False, {"zoom": 0.0, "tag": "rekonstruksi"}),
        ("milik", "diduga", "img/1344300.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.276, "grade": "dim",
                                                               "tag": "ilustrasi: patung anak Romawi"}),
        ("diduga", "kamu", "clips/skema_tumbuh.mp4", 0, "v", False, {"zoom": 0.0, "grade": "warm", "tag": "ilustrasi + rekonstruksi"}),
        ("kamu", "end", "img/2458500v.jpg", 0, "f", False, {"zoom": 0.06, "grade": "dusk", "tag": "Pompeii, Italia"}),
    ]
    TITLES = [
        (0, "isinya", "LEMARI INI TERKUBUR\\N1.947 TAHUN..."),
        ("isinya", "arkeolog", f"{WT}...ISINYA\\N{Y}TAK TERSENTUH!"),
        ("arkeolog", "pinset", "POMPEII, ITALIA\\N{\\fs50}diumumkan 29 Oktober 2026,\\Nrumah di Via dell'Abbondanza"),
        ("pinset", "tiga", "PINSET", {"pos": (8, 540, 300)}),
        ("alat", "tiga", "ALAT RIAS", {"pos": (8, 540, 411)}),
        ("botol", "tiga", "BOTOL PARFUM", {"pos": (8, 540, 522)}),
    ]
    # on "tiga puluh delapan" the coins count up, then the last step pops
    STEP = 0.03
    TITLES += [(f"tiga+{k * STEP:.2f}", f"tiga+{(k + 1) * STEP:.2f}",
                f"{{\\fs200}}{2 * k}\\N{WT}KOIN PERUNGGU", {"raw": True}) for k in range(19)]
    TITLES += [(f"tiga+{19 * STEP:.2f}", "pemiliknya",
                f"{{\\fs200\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}38\\N{WT}KOIN PERUNGGU"
                f"\\N{{\\fs50}}di keranjang anyaman kecil", {"raw": True}),
               ("pemiliknya", "di", "PEMILIKNYA\\NTAK SEMPAT\\NMEMBAWANYA"),
               ("di", "kalung", "DI KANTONG KAIN..."),
               ("kalung", "milik", "KALUNG 24\\NJIMAT ANAK\\N{\\fs50}\"crepundia\": tulang, kaca, gerabah, kristal\\Nsetidaknya 24 buah"),
               ("milik", "diduga", "MILIK SIAPA?"),
               ("milik>", "diduga", "{\\fs260\\bord9\\t(0,250,\\fscx118\\fscy118)\\t(250,500,\\fscx100\\fscy100)"
                                    "\\t(500,750,\\fscx118\\fscy118)\\t(750,1000,\\fscx100\\fscy100)}?", {"pos": (5, 880, 560)}),
               ("diduga", "kamu", "JIMAT MASA\\NKECILNYA SENDIRI\\N{\\fs50}disimpan sampai dewasa\\N(dugaan peneliti)"),
               ("kamu", "end", "KAMU MASIH SIMPAN\\NBARANG MASA KECIL\\NAPA?\\N{\\fs50}jawab di komentar\\N{\\fs58\\c&HFFFFFF&}@titikheran")]
    FIX = {"Pompei": "Pompeii"}  # spelled for the TTS ("pom-pe-i"); the real name on screen
elif EP == "37":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 32,16 s: plain pauses tightened to 31,28 s, then a 6,4 % speed-up
    AUDIO = "vo37.mp3"
    # the dramatic pauses ("dunia...", "tahun...", "rapi.", "anak-anak...") are kept whole; "sembuh." and "sebelumnya:" keep a beat
    TIGHT = {"dunia": 1.0, "tahun": 1.0, "rapi": 1.0, "anak-anak": 1.0, "sembuh": 0.45, "sebelumnya": 0.3}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    ANAK1 = 2.367  # where shot 6 starts inside skema_anak (read off `plan`)
    # made by skema37.py: skema_peta draws Borneo (Natural Earth coastlines) over the dimmed Kapuas river photo (3400179, a stand-in,
    # West Kalimantan) and pops a pulsing dot at Liang Tebo in the Sangkulirang-Mangkalihat karst; skema_kerangka lays a line-art
    # skeleton on the mossy ledge of the cave photo 1835823 (a stand-in), revealed head to toe, its left lower leg (the distal third
    # of the tibia and fibula, and the foot) never drawn; on "tanpa" a red dashed ghost shows the missing part; skema_tulang zooms
    # in on the stump: the clean oblique cut glints on "rapi", a fang sign is struck out on "digigit", and the cut end rounds over
    # on "sembuh"; skema_anak is the reconstruction: a child's silhouette on one leg with a wooden stick, backlit on the same ledge,
    # a warm glow on "selamat"; skema_rekor compares the two records as bars (Kalimantan 31.000, France 7.000, +24.000);
    # skema_hidup grows the child into a teenager and fades in three adults by a fire glow on "dirawat"
    SHOTS = [
        (0, "ternyata", "img/650534.jpg", 0, "f", True, {"zoom": 0.07, "grade": "cold", "pos": 0.35}),
        ("ternyata", "di#3", "img/2289357.jpg", 0, "f", True, {"zoom": "punch", "grade": "pop"}),
        ("di#3", "kerangka", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + skema"}),
        ("kerangka", "potongannya", "clips/skema_kerangka.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("potongannya", "ia#1", "clips/skema_tulang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ia#1", "dan", "clips/skema_anak.mp4", 0, "v", False, {"zoom": 0.04, "tag": "ilustrasi + rekonstruksi"}),
        ("dan", "rekor", "clips/skema_anak.mp4", ANAK1, "v", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi + rekonstruksi"}),
        ("rekor", "ia#2", "clips/skema_rekor.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ia#2", "menurutmu", "clips/skema_hidup.mp4", 0, "v", False, {"zoom": 0.04, "grade": "warm", "tag": "ilustrasi + rekonstruksi"}),
        ("menurutmu", "end", "img/601542.jpg", 0, "f", True, {"zoom": 0.06, "grade": "pop"}),
    ]
    TITLES = [
        (0, "ternyata", "{\\fs88}OPERASI AMPUTASI\\NTERTUA DI DUNIA..."),
        ("ternyata", "di#3", f"{WT}...TERNYATA DI\\N{Y}KALIMANTAN!"),
        ("di#3", "kerangka", "{\\fs84}LIANG TEBO,\\NKALIMANTAN TIMUR\\N{\\fs50}gua kapur, dicapai dengan perahu"),
        ("kerangka", "tiga", "KERANGKA\\NMANUSIA PURBA"),
    ]
    # on "tiga puluh satu ribu" the years count up, then the last step pops
    STEP = 0.03
    TITLES += [(f"tiga+{k * STEP:.2f}", f"tiga+{(k + 1) * STEP:.2f}",
                f"{{\\fs200}}{f'{k}.000' if k else '0'}\\N{WT}TAHUN", {"raw": True}) for k in range(31)]
    TITLES += [(f"tiga+{31 * STEP:.2f}", "tanpa",
                f"{{\\fs200\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}31.000\\N{WT}TAHUN\\N{{\\fs50}}sedikitnya",
                {"raw": True}),
               ("tanpa", "potongannya", "TANPA KAKI\\NKIRI BAWAH!"),
               ("potongannya", "bukan", "POTONGANNYA\\NRAPI & MIRING"),
               ("bukan", "tulangnya", "BUKAN DIGIGIT\\NHEWAN!\\N{\\fs50}juga bukan kecelakaan\\N(kata peneliti)"),
               ("tulangnya", "ia#1", "TULANGNYA\\NSEMBUH"),
               ("ia#1", "dan", "DIAMPUTASI SAAT\\NANAK-ANAK...\\N{\\fs50}(kemungkinan besar, kata peneliti)"),
               ("dan", "rekor", f"{WT}...DAN\\N{Y}SELAMAT!"),
               ("rekor", "ia#2", "REKOR LAMA:\\NPRANCIS"),
               ("ia#2", "dirawat", "HIDUP 6–9\\NTAHUN LAGI"),
               ("dirawat", "menurutmu", "HIDUP 6–9\\NTAHUN LAGI\\N{\\fs50}dirawat kelompoknya\\N(dugaan peneliti)", {"raw": True}),
               ("menurutmu", "end", "MENURUTMU,\\NDIPOTONG\\NPAKAI APA?\\N{\\fs50}tulis di komentar\\N{\\fs58\\c&HFFFFFF&}@titikheran")]
    FIX = {}
elif EP == "38":
    STYLE, LUFS, PAD, TEMPO = 2, -15, 1.2, 1.0  # the v4 take is 28,11 s; prep38.py grows three pauses to 28,80 s; natural speed, the CTA card held 1,2 s
    AUDIO = "vo38pad.wav"
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    NASKAH = "ilustrasi: naskah kuno"
    # made by skema38.py: img/935258v.jpg sets the museum mummy face (935258, a stand-in for the Marburg head) into 9:16 at 1,55x,
    # so the whole face reads (a cover crop shows one eye socket); skema_scan sweeps a green scan line down that face and lights up
    # spots tagged aloin and aloeresin (a schematic: the compounds were found by chemical analysis of samples); skema_apotek
    # pans the black-and-white apothecary shelf (4496863, a stand-in) to its ALOE jar
    SHOTS = [
        (0, "ditemukan", "img/4529704.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.28, "grade": "pop"}),
        ("ditemukan", "berumur", "img/935258v.jpg", 0, "f", False, {"zoom": "punch", "grade": "dim",
                                                                   "tag": "ilustrasi: mumi Mesir di museum"}),
        ("berumur", "penulis", "img/2796707.jpg", 0, "f", True, {"zoom": 0.07, "grade": "dim"}),
        ("penulis", "tapi", "img/2757109.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.22, "grade": "warm", "tag": NASKAH}),
        ("tapi", "universitas", "img/1503029.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.3, "grade": "aged", "tag": NASKAH}),
        ("universitas", "menguji", "img/239201.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.62, "tag": "Marburg, Jerman"}),
        ("menguji", "jejaknya", "img/220005.jpg", 0, "f", True, {"zoom": 0.06, "grade": "cold"}),
        ("jejaknya", "dan", "clips/skema_scan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + skema"}),
        ("dan", "ya", "clips/skema_apotek.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi: apotek tua"}),
        ("ya", "makan", "img/2055130.jpg", 0, "f", True, {"zoom": 0.06, "grade": "warm"}),
        ("makan", "kamu", "img/2055130.jpg", 0, "f", True, {"zoom": "punch", "grade": "warm"}),
        ("kamu", "end", "img/7605895.jpg", 0, "f", False, {"zoom": 0.06, "grade": "pop"}),
    ]
    TITLES = [
        (0, "ditemukan", "JEJAK\\NLIDAH BUAYA..."),
        ("ditemukan", "dua#1", f"{WT}...DI KEPALA\\N{Y}MUMI MESIR!"),
    ]
    # on "dua ribu tujuh ratus" the years count up, then the last step pops; the same for "dua puluh empat" objects
    STEP = 0.03
    TITLES += [(f"dua#1+{k * STEP:.2f}", f"dua#1+{(k + 1) * STEP:.2f}",
                f"{{\\fs200}}{k * 100:,}\\N{WT}TAHUN".replace(",", "."), {"raw": True}) for k in range(27)]
    TITLES += [(f"dua#1+{27 * STEP:.2f}", "penulis",
                f"{{\\fs200\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}2.700\\N{WT}TAHUN"
                f"\\N{{\\fs50}}abad ke-8 SM (penanggalan radiokarbon)", {"raw": True}),
               ("penulis", "tapi", "PENULIS ABAD\\NPERTENGAHAN\\N{\\fs50}sudah menulis: mumi dibalsem\\Ndengan lidah buaya"),
               ("tapi", "universitas", "DIANGGAP\\NCUMA MENEBAK"),
               ("menebak", "universitas", "{\\fs260\\bord9\\t(0,250,\\fscx118\\fscy118)\\t(250,500,\\fscx100\\fscy100)"
                                          "\\t(500,750,\\fscx118\\fscy118)\\t(750,1000,\\fscx100\\fscy100)}?", {"pos": (5, 880, 700)}),
               ("universitas", "dua#2", "UNIVERSITAS\\NMARBURG, JERMAN")]
    TITLES += [(f"dua#2+{k * STEP:.2f}", f"dua#2+{(k + 1) * STEP:.2f}",
                f"{{\\fs200}}{k}\\N{WT}BENDA DIUJI", {"raw": True}) for k in range(24)]
    TITLES += [(f"dua#2+{24 * STEP:.2f}", "jejaknya",
                f"{{\\fs200\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}24\\N{WT}BENDA DIUJI"
                f"\\N{{\\fs50}}perban, sisa balsem, bagian tubuh mumi,\\Nobat dari bubuk mumi", {"raw": True}),
               ("jejaknya", "dan", "JEJAK\\NDITEMUKAN!\\N{\\fs50}senyawa khas lidah buaya\\N(terkait aloin dan aloeresin)"),
               ("dan", "ya", "OBAT BUBUK MUMI,\\NABAD KE-18\\N{\\fs50}\"Mumia vera aegyptiaca\"\\Ndari apotek di Offenbach, Jerman"),
               ("ya", "makan", f"{WT}ORANG EROPA\\NDULU..."),
               ("makan", "kamu", f"{WT}...MAKAN\\N{Y}MUMI!\\N{{\\fs50}}dijual di apotek sebagai \"mumia\"\\N(abad ke-12 sampai ke-18)"),
               ("kamu", "end", "KAMU PAKAI\\NLIDAH BUAYA\\NBUAT APA?\\N{\\fs50}rambut? kulit? diminum?\\Ntulis di komentar"
                               "\\N{\\fs58\\c&HFFFFFF&}@titikheran")]
    FIX = {}
elif EP == "39":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 32,03 s: plain pauses tightened, then a small speed-up
    AUDIO = "vo39.mp3"
    # the dramatic pauses ("Flores...", "Bua...", "punah...") are kept whole
    TIGHT = {"flores": 1.0, "bua": 1.0, "punah": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    BANGKAI = "ilustrasi: komodo & bangkai"
    SHOTS = [
        (0, "ternyata", "img/10518742v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm"}),  # reframed by skema39.py foto()
        ("ternyata", "namanya", "clips/167283.mp4", 0, "v", False, {"zoom": "punch", "pos": 0.55, "grade": "warm", "tag": BANGKAI}),
        ("namanya", "dulu", "clips/skema_ukur.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi: lanskap NTT + skema"}),
        ("dulu", "tapi#1", "clips/skema_dugaan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi: gajah Asia; Stegodon sudah punah"}),
        ("tapi#1", "gigitan", "clips/skema_gua.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi: gua kapur + skema"}),
        ("gigitan", "bagian", "clips/167283.mp4", 4.0, "v", False, {"zoom": 0.05, "pos": 0.58, "grade": "warm", "tag": BANGKAI}),
        ("bagian", "hari", "clips/skema_stegodon.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema + rekonstruksi"}),
        ("hari", "tapi#2", "clips/skema_punah.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + rekonstruksi"}),
        ("tapi#2", "kamu", "img/10518757v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop"}),
        ("kamu", "end", "clips/110536.mp4", 0, "v", False, {"zoom": 0.06, "pan": (0.5, 0.92), "grade": "pop"}),  # open jaws, then the eye
    ]
    TITLES = [
        (0, "ternyata", "{\\fs88}MANUSIA PURBA\\NDI FLORES..."),
        ("ternyata", "namanya", f"{WT}...MAKAN SISA\\NBURUAN {Y}KOMODO!\\N{{\\fs50}}{WT}menurut studi Science Advances 2026"),
        ("namanya", "satu", f"HOMO\\NFLORESIENSIS\\N{{\\fs50}}{WT}dijuluki \"manusia hobbit\",\\Nfosilnya hanya ditemukan di Flores"),
        ("satu", "dulu", f"{WT}TINGGINYA\\N{Y}±1 METER\\N{{\\fs50}}{WT}kerangka LB1: 1,06 meter"),
        ("dulu", "tapi#1", f"{WT}DULU DIKIRA:\\N{Y}PEMBURU\\NGAJAH PURBA\\N{{\\fs50}}{WT}Stegodon, kerabat gajah"),
    ]
    # on "Tapi tulang-tulang" the bone count runs up, then the last step pops
    STEP = 0.03
    TITLES += [(f"tapi#1+{k * STEP:.2f}", f"tapi#1+{(k + 1) * STEP:.2f}",
                f"{{\\fs200}}{k * 100:,}\\N{WT}PECAHAN TULANG".replace(",", "."), {"raw": True}) for k in range(32)]
    TITLES += [(f"tapi#1+{32 * STEP:.2f}", "bercerita",
                f"{{\\fs200\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}3.155\\N{WT}PECAHAN TULANG"
                f"\\N{{\\fs50}}Stegodon dari gua Liang Bua,\\Ndiperiksa ulang", {"raw": True}),
               ("bercerita", "gigitan", f"{WT}...BERCERITA\\N{Y}LAIN\\N{{\\fs50}}{WT}Liang Bua, Flores"),
               ("gigitan", "goresan", f"{{\\fs80}}{WT}BEKAS GIGITAN KOMODO:\\N{Y}BAGIAN PALING\\NBERDAGING"
                                      f"\\N{{\\fs50}}{WT}komodo makan duluan (kata peneliti)"),
               ("goresan", "kebanyakan", f"{{\\fs80}}{WT}GORESAN ALAT\\NBATU {Y}HOBBIT?"),
               ("kebanyakan", "hari", f"{{\\fs80}}{WT}KEBANYAKAN DI\\N{Y}TULANG SISA\\N{{\\fs50}}{WT}rusuk, ruas jari, pecahan tengkorak"),
               ("hari", "tapi#2", f"{WT}HARI INI,\\NHOBBIT {Y}PUNAH...\\N{{\\fs50}}{WT}jejak terakhirnya ±50.000 tahun lalu"),
               ("tapi#2", "kamu", f"{WT}...TAPI KOMODONYA\\N{Y}MASIH ADA!\\N{{\\fs50}}{WT}hidup liar di Flores, Komodo, Rinca"),
               ("kamu", "end", "KAMU BERANI\\NREBUTAN MAKANAN\\NSAMA KOMODO?\\N{\\fs50}jawab di komentar"
                               "\\N{\\fs58\\c&HFFFFFF&}@titikheran")]
    FIX = {"hobit?": "hobbit?", "hobit": "hobbit"}  # the TTS input spells "hobit" so Akram reads it the Indonesian way
elif EP == "40":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 31,71 s: plain pauses tightened, then a small speed-up
    AUDIO = "vo40.mp3"
    # the dramatic pauses ("sejarah...", "hari ini...", "menjauh...", before and inside the greeting) are kept whole;
    # whispered words have quiet gaps between syllables ("Ar-ti-nya" lost its "ti" to a 0,18 s cut) and Scribe stretches
    # "sekalian..." and "berpisah," over their pauses, so they are protected by name
    TIGHT = {"artinya": 1.0, "sejarah": 1.0, "ini": 1.0, "menjauh": 1.0, "sekarat": 0.45, "indonesia": 1.0, "sekalian": 1.0,
             "berpisah": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    SHOTS = [
        (0, "benda", "clips/20042s.mp4", 0, "v", False, {"zoom": 0.05, "pos": 0.56, "grade": "cold", "tag": "ilustrasi 3D"}),
        ("benda", "artinya", "clips/skema_jarak.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + skema"}),
        ("artinya", "balasannya", "clips/skema_kirim.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi: antena radio + skema"}),
        ("balasannya", "hampir", "clips/skema_balas.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi: antena radio + skema"}),
        ("hampir", "tapi", "clips/skema_daya.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + skema"}),
        ("tapi", "selamat#1", "clips/skema_piringan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("selamat#1", "kalau", "clips/skema_sapaan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + skema"}),
        ("kalau", "end", "img/4006343v.jpg", 0, "f", False, {"zoom": 0.06, "grade": "base"}),
    ]
    TITLES = [
        (0, "benda", f"{WT}VOYAGER 1\\NSEBENTAR LAGI\\N{Y}CETAK SEJARAH"),
        ("sebentar", "benda", "{\\3c&H00E1FF&\\c&H141414&}18 NOV 2026", {"style": "Label", "pos": (5, 540, 720)}),
        ("benda", "artinya", f"{{\\fs84}}{WT}BENDA BUATAN MANUSIA\\NPERTAMA SEJAUH\\N{Y}1 HARI CAHAYA"
                             f"\\N{{\\fs50}}{WT}±25,9 miliar km dari Bumi"),
        ("artinya", "balasannya", f"{WT}KIRIM {Y}\"HALO\"\\N{WT}HARI INI..."),
        ("balasannya", "hampir", f"{WT}...BALASANNYA\\NDATANG {Y}LUSA\\N{{\\fs50}}{WT}sinyal radio butuh 24 jam sekali jalan"),
        ("hampir", "kini", f"{WT}HAMPIR {Y}50 TAHUN\\N{WT}TERBANG\\N{{\\fs50}}diluncurkan 5 September 1977"),
        ("kini", "tapi", f"{WT}KINI DAYANYA\\N{Y}SEKARAT\\N{{\\fs50}}{WT}turun ±4 watt per tahun,\\Ntinggal 2 alat sains menyala"),
        ("tapi", "bahasa", f"{WT}PIRINGAN EMAS\\N{Y}(GOLDEN RECORD)\\N{{\\fs50}}{WT}sapaan dalam 55 bahasa"),
        ("bahasa", "selamat#1", f"{WT}SALAH SATUNYA\\N{Y}BAHASA INDONESIA!"),
        ("selamat#1", "selamat#2", f"{{\\i1}}{WT}\"SELAMAT MALAM\\NHADIRIN SEKALIAN...\""),
        ("selamat#2", "kalau", f"{{\\i1}}{WT}\"...SELAMAT BERPISAH,\\N{Y}DAN SAMPAI\\NBERTEMU LAGI.\""
                               f"\\N{{\\i0\\fs50}}{WT}sapaan asli: Ilyas Harun, 1977 (dibacakan ulang)"),
        ("kalau", "end", "KALAU BOLEH\\NTITIP PESAN,\\NKAMU MAU\\NBILANG APA?\\N{\\fs50}tulis di komentar"
                         "\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {"Voyejer": "Voyager"}  # the TTS input spells "Voyejer" so Akram says it the way Indonesians do
elif EP == "41":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.69, 30.0  # the v4 take is 29,31 s: natural speed, no pause tightened, the CTA card held 0,69 s
    AUDIO = "vo41.mp3"
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema41.py: skema_tinggi (the bloom pulled back, a ruler card with a 1,7 m person and the 3,2 m record, smell rings
    # out to 800 m), skema_mekar (the Bonn bud with a 7-year bar that ends in a 2-day sliver, then the photo wilts to grey) and
    # skema_resmi (the Bronx aerial with a gold "BUNGA RESMI" stamp)
    SHOTS = [
        (0, "tapi", "img/2443620.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "pop"}),
        ("tapi", "tingginya", "clips/3627.mp4", 0, "v", True, {"zoom": 0.04, "pos": 0.42, "grade": "warm"}),
        ("tingginya", "masalahnya", "clips/skema_tinggi.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("masalahnya", "di#2", "clips/skema_mekar.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("di#2", "sampai#2", "img/1505672.jpg", 0, "f", False, {"zoom": 0.08, "grade": "bright"}),
        ("sampai#2", "kamu", "clips/skema_resmi.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kamu", "end", "img/2443620.jpg", 0, "f", False, {"zoom": 0.06, "pos": 0.5, "grade": "dusk"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "tapi", f"{{\\fs88}}{WT}BUNGA BANGKAI\\NDARI {Y}SUMATRA"),
        ("busuk", "tapi", f"{LAB_ON}BAUNYA BUSUK!", {"style": "Label", "pos": (5, 540, 600)}),
        ("tapi", "tingginya", f"{WT}TAPI DIANTRE\\N{Y}BERJAM-JAM\\N{WT}DI LUAR NEGERI"
                              f"\\N{{\\fs50}}The Huntington, AS (Juli 2026):\\N±5.000 orang sehari,\\Nada yang antre 3 jam lebih"),
        ("tingginya", "aromanya", f"{WT}BISA LEBIH DARI\\N{Y}3 METER\\N{{\\fs50}}{WT}rekor 3,2 m (Belgia, 2024)"),
        ("aromanya", "masalahnya", f"{WT}BAUNYA TERCIUM\\NSAMPAI {Y}800 M\\N{{\\fs50}}{WT}untuk memanggil\\Nkumbang bangkai dan lalat"),
        ("masalahnya", "layu", f"{WT}MEKARNYA\\N{Y}BERTAHUN-TAHUN\\N{WT}SEKALI\\N{{\\fs50}}biasanya 3–7 tahun sekali"),
        ("layu", "di#2", f"{WT}LALU {Y}LAYU\\N{WT}DALAM 1–2 HARI"),
        ("di#2", "sampai#2", f"{WT}NEW YORK, {Y}1937\\N{{\\fs50}}{WT}pertama mekar di benua Amerika,\\Nrumah kacanya diserbu\\Npengunjung dan wartawan"),
        ("sampai#2", "kamu", f"{Y}1939:\\N{WT}DIJADIKAN\\NBUNGA RESMI\\N{Y}BRONX!\\N{{\\fs50}}{WT}dari hutan Sumatra ke New York"),
        ("kamu", "end", "KAMU BERANI\\NANTRE UNTUK\\NMENCIUMNYA?\\N{\\fs50}jawab di komentar\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    # two answer buttons light up in turn from "berani" to the end
    for k in range(9):
        a, b = f"berani+{k * 0.45:.2f}", f"berani+{(k + 1) * 0.45:.2f}" if k < 8 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}BERANI", {"style": "Label", "pos": (5, 300, 1080), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}NGGAK DEH", {"style": "Label", "pos": (5, 760, 1080), "raw": True})]
    FIX = {}
elif EP == "42":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 31,16 s: plain pauses tightened, then a small speed-up
    AUDIO = "vo42.mp3"
    # the dramatic pauses ("tahun...", "diputar...", "sken...", "terlihat:", between the spelled letters, "artinya...") are kept
    # whole; "mencoba," keeps a short breath before "gagal"
    TIGHT = {"tahun": 1.0, "diputar": 1.0, "mencoba": 0.45, "sken": 1.0, "terlihat": 1.0, "a": 1.0, "en": 1.0, "ce": 1.0,
             "e": 0.5, "artinya": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema42.py (Pixabay + skema only, Arif 2026-11-06): img/hook42v.jpg and img/hook42c.jpg set Pixabay's antique
    # brass padlock (2503865, "ilustrasi") on a dark ground; skema_cincin and skema_kode draw the Ann Francis lock from the
    # museum record (four letter rings between two lettered end plates): rings numbered, spun in vain, a red stamp and a 3,2 cm
    # dimension line on "gagal"; then an X-ray look where each ring turns to A, N, C, E and the shackle lifts
    SHOTS = [
        (0, "dan#1", "img/hook42v.jpg", 0, "f", True, {"zoom": 0.08, "grade": "warm"}),
        ("dan#1", "pemburu", "img/hook42c.jpg", 0, "f", True, {"zoom": "punch", "grade": "warm"}),
        ("pemburu", "tempat", "clips/89527.mp4", 0, "v", True, {"zoom": 0.04, "pos": 0.42, "grade": "warm"}),
        ("tempat", "empat#2", "clips/197525.mp4", 0, "v", True, {"zoom": 0.04, "grade": "cold"}),
        ("empat#2", "sampai", "clips/skema_cincin.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("sampai", "dan#2", "img/3895160.jpg", 0, "b", False, {"zoom": 0.06, "grade": "cold", "tag": "ilustrasi: alat CT scan"}),
        ("dan#2", "tak", "clips/skema_kode.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tak", "end", "clips/145647.mp4", 2, "v", False, {"zoom": 0.05, "pos": 0.6, "grade": "dusk"}),
    ]
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H50&\\fad(0,240)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    SCAN = "{\\an7\\bord0\\shad0\\blur5\\1c&HFFE45A&\\1a&H30&\\move(0,560,0,1340)\\p1}m 0 0 l 1080 0 1080 7 0 7{\\p0}"
    TITLES = [
        (0, "dan#1", f"{{\\fs84}}{WT}GEMBOK {Y}KAPAL KARAM\\N{WT}TERKUNCI {Y}400+ TAHUN"),
        ("kapal", "dan#1", "{\\3c&H00E1FF&\\c&H141414&}KARAM 1583", {"style": "Label", "pos": (5, 540, 580)}),
        ("dan#1", "pemburu", f"{WT}...DAN KODENYA\\N{Y}BARU SAJA\\NDIPECAHKAN!\\N{{\\fs50}}{WT}diumumkan 4 November 2026"),
        ("dipecahkan", "dipecahkan+0.3", FLASH, {"raw": True}),
        ("pemburu", "tempat", f"{{\\fs84}}{WT}DITEMUKAN\\N{Y}PEMBURU HARTA\\N{WT}DI PANTAI {Y}WALES\\N{{\\fs50}}{WT}dengan detektor logam"),
        ("tempat", "empat#2", f"{{\\fs84}}{WT}KAPAL {Y}ANN FRANCIS\\N{WT}KARAM DIHANTAM\\N{Y}BADAI\\N{{\\fs50}}{WT}malam 28 Desember 1583"),
        ("empat#2", "diputar", f"{Y}4 CINCIN HURUF\\N{{\\fs50}}{WT}6 huruf di tiap cincin"),
    ]
    # on "diputar" the combination count runs up, then the last step pops
    STEP = 0.03
    TITLES += [(f"diputar+{k * STEP:.2f}", f"diputar+{(k + 1) * STEP:.2f}",
                f"{Y}4 CINCIN HURUF\\N{WT}= {{\\fs120}}{round(1296 * k / 32):,}\\N{{\\fs72}}KOMBINASI".replace(",", "."), {"raw": True})
               for k in range(32)]
    TITLES += [(f"diputar+{32 * STEP:.2f}", "gagal",
                f"{Y}4 CINCIN HURUF\\N{WT}= {{\\fs120\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}1.296"
                f"\\N{{\\fs72}}KOMBINASI", {"raw": True}),
               ("gagal", "sampai", f"{WT}SEMUA YANG\\NMENCOBA {Y}GAGAL\\N{{\\fs50}}{WT}tingginya cuma 3,2 cm"),
               ("sampai", "dan#2", f"{WT}DIPINDAI DENGAN\\N{Y}MICRO-CT\\N{{\\fs50}}{WT}alat yang biasa dipakai\\Nuntuk memindai tulang\\N(Cardiff University)"),
               ("memindainya", "dan#2", SCAN, {"raw": True}),
               ("dan#2", "a", f"{WT}KODENYA\\NTERLIHAT..."),
               ("a", "en", f"{WT}KODENYA:\\N{{\\fs170}}{Y}A"),
               ("en", "ce", f"{WT}KODENYA:\\N{{\\fs170}}{Y}A N"),
               ("ce", "e", f"{WT}KODENYA:\\N{{\\fs170}}{Y}A N C"),
               ("e", "tak", f"{WT}KODENYA:\\N{{\\fs170}}{Y}A N C E"),
               ("tak", "menurutmu", f"{{\\fs170}}{Y}ANCE = ?\\N{{\\fs84}}{WT}TAK ADA YANG\\NTAHU ARTINYA"),
               ("menurutmu", "end", "MENURUTMU\\NARTINYA APA?\\N{\\fs50}tulis di komentar\\N{\\fs58\\c&HFFFFFF&}@titikheran")]
    FIX = {"Wels,": "Wales,", "En...": "N...", "Ce...": "C..."}  # the TTS input spells "Wels" and the letter names
elif EP == "43":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 29,73 s: no pause tightened, a 1% speed-up lands on 30,0 s
    AUDIO = "vo43.mp3"
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema43.py: img/hook43.jpg and img/hook43c.jpg frame Pixabay's fiery streak over a riverside town (1715020,
    # "ilustrasi") larger than kind b would, the second closer on its bright head; img/11180v.jpg puts Cassiopeia A on black
    # (kind b showed the band's edges on its red blur); skema_swift draws the Swift telescope (shape
    # approximate) above the Earth with a 2004-2026 bar against the planned 2 years; skema_orbit lowers its orbit while the
    # active Sun pulses and the upper air thickens, ending on "275 km"; skema_link sends the LINK robot to 12-15 km, sets it
    # tumbling and drops it into the air with a tail of fire, calendar cards 25 SEP 2026 / 4 NOV 2026
    SHOTS = [
        (0, "bukan", "img/hook43.jpg", 0, "f", True, {"zoom": 0.08, "grade": "pop"}),
        ("bukan", "itu", "img/559641.jpg", 0, "f", True, {"zoom": "punch", "grade": "base"}),
        ("itu", "teleskop", "img/hook43c.jpg", 0, "f", True, {"zoom": 0.1, "grade": "pop"}),
        ("teleskop", "tapi#1", "img/11612.jpg", 0, "f", False, {"zoom": 0.06, "grade": "base", "tag": "ilustrasi: roket Delta II lain"}),
        ("tapi#1", "memburu", "clips/skema_swift.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("memburu", "masalahnya", "img/11180v.jpg", 0, "f", False,
         {"zoom": 0.08, "grade": "base", "tag": "ilustrasi: sisa supernova Cassiopeia A"}),
        ("masalahnya", "nasa#2", "clips/skema_orbit.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("nasa#2", "tapi#2", "img/693224.jpg", 0, "b", False, {"zoom": 0.06, "grade": "base", "tag": "ilustrasi: lengan robot ISS"}),
        ("tapi#2", "kamu", "clips/skema_link.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kamu", "end", "img/5862911.jpg", 0, "b", False, {"zoom": 0.06, "grade": "dusk", "tag": "Masjid Raya Al-Mashun, Medan"}),
    ]
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H50&\\fad(0,240)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # a burst of light from the middle of the supernova remnant on "ledakan"
    BURST = ("{\\an5\\pos(540,870)\\bord0\\shad0\\blur36\\1c&HE8F8FF&\\fscx15\\fscy15\\t(0,260,\\fscx260\\fscy260)\\fad(0,520)\\p1}"
             "m -100 0 b -100 -55 -55 -100 0 -100 b 55 -100 100 -55 100 0 b 100 55 55 100 0 100 b -55 100 -100 55 -100 0{\\p0}")
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "bukan", f"{{\\fs88}}{WT}BOLA API DI\\NLANGIT {Y}SUMATRA"),
        ("rabu", "bukan", f"{LAB_ON}RABU 4 NOV · 19.39 WIB", {"style": "Label", "pos": (5, 540, 575)}),
        ("bukan", "itu", "{\\3c&H2C2CDC&\\c&HFFFFFF&\\fs96\\frz6}BUKAN METEOR!", {"style": "Label", "pos": (5, 540, 690)}),
        ("itu", "teleskop", f"{WT}SATELIT {Y}NASA\\N{WT}YANG JATUH\\NTERBAKAR\\N{{\\fs50}}teleskop Swift, ±1.450 kg"),
        ("terbakar", "terbakar+0.3", FLASH, {"raw": True}),
        ("teleskop", "tapi#1", f"{WT}DIRANCANG\\NUNTUK {Y}2 TAHUN\\N{{\\fs50}}{WT}diluncurkan 20 November 2004"),
        ("tapi#1", "memburu", f"{WT}BERTAHAN\\NHAMPIR {Y}22 TAHUN"),
        ("ledakan", "ledakan+0.6", BURST, {"raw": True}),
    ]
    # on "memburu" the burst count runs up, then the last step pops
    STEP, SUB = 0.03, f"\\N{{\\fs50}}{WT}dan ±1.400 supernova:\\Nledakan terdahsyat di alam semesta"
    TITLES += [(f"memburu+{k * STEP:.2f}", f"memburu+{(k + 1) * STEP:.2f}",
                f"{Y}{round(2000 * k / 30):,}\\N{WT}LEDAKAN\\NSINAR GAMMA{SUB}".replace(",", "."), {"raw": True}) for k in range(30)]
    TITLES += [(f"memburu+{30 * STEP:.2f}", "masalahnya",
                f"{Y}{{\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}2.000+{{\\fscx100\\fscy100}}\\N{WT}LEDAKAN"
                f"\\NSINAR GAMMA{SUB}", {"raw": True}),
               ("masalahnya", "nasa#2", f"{WT}TANPA\\N{Y}MESIN PENDORONG"),
               ("nasa#2", "tapi#2", f"{Y}$30 JUTA\\N{WT}UNTUK ROBOT\\NPENYELAMAT\\N{{\\fs50}}±Rp540 miliar · robot LINK\\Ndari Katalyst Space"),
               ("tapi#2", "dan", f"{WT}ROBOTNYA\\N{Y}HILANG KENDALI"),
               ("dan", "kamu", f"{WT}...DAN MALAH\\NJATUH {Y}DULUAN!\\N{{\\fs50}}{WT}25 September 2026,\\N40 hari sebelum Swift"),
               ("kamu", "end", "KAMU SEMPAT\\NLIHAT\\NCAHAYANYA?\\N{\\fs50}tulis di komentar\\N{\\fs58\\c&HFFFFFF&}@titikheran")]
    # two answer buttons light up in turn from "lihat" to the end
    for k in range(6):
        a, b = f"lihat+{k * 0.45:.2f}", f"lihat+{(k + 1) * 0.45:.2f}" if k < 5 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}SEMPAT LIHAT", {"style": "Label", "pos": (5, 320, 1090), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}NGGAK", {"style": "Label", "pos": (5, 780, 1090), "raw": True})]
    FIX = {"Nasa": "NASA"}  # the TTS input spells "Nasa" so Akram says it as a word
elif EP == "44":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 30,51 s: no pause tightened, a 3,8% speed-up lands on 30,0 s
    AUDIO = "vo44.mp3"
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema44.py: img/dadu44.jpg (Pixabay dice 1502706 framed larger than kind b), img/jung44.jpg (the red-sail junk
    # 2644630 with the Hong Kong skyline blurred into haze and the modern hull name softened), clips/topan.mp4 (typhoon
    # photo 67581 turning slowly about its eye), skema_bangkai (seabed cross-section: the buried stern under 1 m+ of mud at
    # ±18 m, a knife, a mortar bowl and fish bones, then 5 dice) and skema_kepingan (old dominoes 969104 with an inset card of
    # one 3 x 1,5 cm tile beside a 1 cm die on a ruler, shape approximate)
    SHOTS = [
        # 751c = Pixabay 751 without its 2.35:1 letterbox and fade-in, gamma lifted (skema44.py prep)
        (0, "dan#1", "clips/751c.mp4", 0, "v", True, {"zoom": 0.04, "pos": 0.43, "grade": "base"}),
        ("dan#1", "armadanya", "img/dadu44.jpg", 0, "f", True, {"zoom": 0.08, "grade": "warm"}),
        ("armadanya", "tapi", "img/jung44.jpg", 0, "f", False, {"zoom": 0.06, "grade": "sepia", "tag": "ilustrasi: kapal jung Tiongkok"}),
        ("tapi", "badai", "clips/topan.mp4", 0, "v", False, {"zoom": 0.0, "grade": "cold", "tag": "ilustrasi: topan dari satelit"}),
        ("badai", "di#2", "clips/216500.mp4", 20.5, "v", True, {"zoom": 0.04, "grade": "cold"}),
        ("di#2", "dan#3", "clips/skema_bangkai.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dan#3", "sepertinya", "clips/skema_kepingan.mp4", 0, "v", True, {"zoom": 0.0}),
        ("sepertinya", "kalau", "img/5926938.jpg", 0, "b", True, {"zoom": 0.07, "grade": "base"}),
        ("kalau", "end", "clips/28659.mp4", 2.4, "v", False, {"zoom": 0.0, "pan": (0.0, 1.0), "grade": "warm"}),
    ]
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H50&\\fad(0,240)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    LAB = "{\\3c&H00E1FF&\\c&H141414&}"
    TITLES = [
        (0, "dan#1", f"{{\\fs88}}{WT}KAPAL PERANG\\N{Y}MONGOL\\N{WT}TENGGELAM 1281"),
        ("tenggelam", "dan#1", f"{LAB}745 TAHUN DI DASAR LAUT", {"style": "Label", "pos": (5, 540, 690)}),
        ("dadu#1", "armadanya", f"{WT}...DAN DI DALAMNYA\\NADA {Y}DADU!\\N{{\\fs50}}{WT}diumumkan 28 Oktober 2026"),
        ("dadu#1", "dadu#1+0.3", FLASH, {"raw": True}),
        ("armadanya", "menaklukkan", f"{WT}ARMADA\\N{Y}KUBILAI KHAN\\N{{\\fs50}}{WT}cucu Jenghis Khan"),
        ("menaklukkan", "tapi", f"{Y}±4.400 KAPAL\\N±140.000 ORANG\\N{{\\fs50}}{WT}tahun 1281, untuk menaklukkan Jepang"),
        ("tapi", "badai", f"{WT}TOPAN\\NMENENGGELAMKAN\\N{Y}SEBAGIAN BESAR\\N{WT}ARMADA\\N{{\\fs50}}15 Agustus 1281"),
        ("badai", "kamikaze", f"{WT}BADAI YANG\\NDIJULUKI..."),
        ("kamikaze", "di#2", f"{{\\fs150}}{Y}KAMIKAZE\\N{{\\fs50}}{WT}artinya \"angin dewa\""),
        ("di#2", "lima", f"{WT}DI DEKAT\\N{Y}ALAT DAPUR\\N{WT}DAN TULANG IKAN..."),
        ("lima", "dan#3", f"{{\\fs130}}{Y}5 DADU\\N{{\\fs50}}{WT}masing-masing ±1 cm"),
        ("dan#3", "sepertinya", f"{Y}29 KEPINGAN\\N{WT}MIRIP DOMINO\\N{{\\fs50}}benda permainan pertama\\Ndari ±4.000 artefak di situs ini"),
        ("sepertinya", "kalau", f"{WT}DIDUGA\\N{Y}ALAT HIBURAN\\N{WT}AWAK KAPAL\\N{{\\fs50}}kata peneliti Kokugakuin University"),
        ("kalau", "end", "KALAU KAMU,\\NMAU MAIN APA?\\N{\\fs50}tulis di komentar\\N{\\fs58\\c&HFFFFFF&}@titikheran"),
    ]
    FIX = {}
elif EP == "45":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo45.mp3"
    # the v4 take is 32,64 s: plain pauses tightened to 31,11 s, v4's dramatic pauses after "getahnya...", "dongeng..." and
    # "mendunia..." kept whole (the one after "percaya..." is trimmed to keep the hook tight); a 5,8% speed-up lands on 30,0 s
    TIGHT = {"getahnya#1": 1.0, "dongeng#1": 1.0, "mendunia": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema45.py: pohon45 (1037212 tilting up from the buttress roots), tajuk45 (canopy 306357 turning slowly),
    # majalah45 (old pages, sepia, with a typography card THE LONDON MAGAZINE · DESEMBER 1783), dongeng45 (the pages and card
    # in black and white, a red stamp DONGENG! slams on "dongeng"), kapal45 (Soviet submarine U-461 3180636 pushing in, speed
    # lines from "kapal") and anchar45 (navy sonar card, АНЧАР flips into ANCAR, "nama Jawa pohon upas" on "nama")
    SHOTS = [
        (0, "membunuh", "clips/pohon45.mp4", 0, "v", False, {"zoom": 0.0, "grade": "forest", "tag": "ilustrasi: pohon lain"}),
        ("membunuh", "namanya", "clips/157861.mp4", 0, "v", True, {"zoom": 0.07, "grade": "crimson"}),
        ("namanya", "narapidana", "clips/tajuk45.mp4", 0, "v", True, {"zoom": 0.0, "grade": "forest"}),
        ("narapidana", "hampir", "clips/majalah45.mp4", 0, "v", True, {"zoom": 0.0}),
        ("hampir", "ternyata", "img/19176.jpg", 0, "b", True, {"zoom": 0.07, "grade": "bw"}),
        ("ternyata", "getahnya#2", "clips/dongeng45.mp4", 0, "v", True, {"zoom": 0.0}),
        ("getahnya#2", "anehnya", "img/6817925.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.4, "tag": "ilustrasi: getah pohon lain"}),
        ("anehnya", "mendunia", "img/1619740.jpg", 0, "b", False, {"zoom": 0.07, "grade": "sepia", "tag": "ilustrasi: kamus lain"}),
        ("mendunia", "sampai", "img/4013049.jpg", 0, "b", False, {"zoom": 0.08, "tag": "Alexander Pushkin"}),
        ("sampai", "ancar", "clips/kapal45.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi: kapal selam Soviet lain"}),
        ("ancar", "di#3", "clips/anchar45.mp4", 0, "v", False, {"zoom": 0.0}),
        ("di#3", "end", "img/4365774.jpg", 0, "f", False, {"zoom": 0.06, "grade": "morning", "tag": "Gunung Halimun Salak, Jawa Barat"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    # a blood-red flash on "membunuh"
    RFLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&H1E1ED2&\\1a&H58&\\fad(0,320)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    TITLES = [
        (0, "membunuh", f"{{\\fs88}}{WT}POHON {Y}PEMBUNUH\\N{WT}DARI {Y}JAWA?"),
        (0, "namanya", f"{LAB_ON}KATA EROPA, 1783", {"style": "Label", "pos": (5, 540, 235)}),
        ("membunuh", "membunuh+0.32", RFLASH, {"raw": True}),
        ("membunuh", "namanya", f"{WT}BURUNG YANG\\NLEWAT {Y}JATUH\\NMATI?"),
        ("namanya", "narapidana", f"{{\\fs120}}{Y}POHON UPAS\\N{{\\fs56\\i1}}{WT}Antiaris toxicaria\\N{{\\fs50\\i0}}nama Jawa: upas, ancar"),
        ("hampir", "ternyata", f"{WT}KATANYA, HANYA\\N{Y}2 DARI 20\\N{WT}YANG KEMBALI"),
        ("getahnya#2", "tapi", f"{WT}GETAHNYA\\NMEMANG {Y}RACUN\\NANAK SUMPIT"),
        ("tapi", "anehnya", f"{WT}TAPI {Y}TAK MEMBUNUH\\N{WT}DARI JAUH"),
        ("anehnya", "mendunia", f"{WT}DONGENGNYA\\N{Y}MENDUNIA"),
        # the dictionary line sits in a box on the photo (as a title line it ran onto the white page)
        ("anehnya", "mendunia", f"{LAB_OFF}{{\\fs46}}kamus Inggris:\\N{{\\fs52}}{Y}upas = \"pengaruh jahat\"", {"style": "Label", "pos": (5, 540, 1120)}),
        ("mendunia", "sampai", f"{WT}PUISI {Y}PUSHKIN\\N{{\\fs110}}{Y}\"АНЧАР\"\\N{{\\fs50}}{WT}tahun 1828"),
        ("sampai", "kapal", f"{WT}SAMPAI\\N{Y}UNI SOVIET\\N{WT}MENAMAI..."),
    ]
    # on "kapal" the speed counts up from 0 to 82,8 km/jam, then the last step pops
    KT, SUBK = f"{WT}KAPAL SELAM\\N{Y}TERCEPAT DI DUNIA\\N{{\\fs130}}", f"\\N{{\\fs50}}{WT}tahun 1970 · rekornya belum terpecahkan"
    def kmh(v):
        return f"{v:.1f}".replace(".", ",")
    TITLES += [("kapal", "kapal+0.25", f"{KT}0 KM/JAM{SUBK}")]
    TITLES += [(f"kapal+{0.25 + (k - 1) * 0.03:.2f}", f"kapal+{0.25 + k * 0.03:.2f}", f"{KT}{kmh(82.8 * k / 24)} KM/JAM{SUBK}", {"raw": True})
               for k in range(1, 24)]
    TITLES += [("kapal+0.94", "ancar", f"{KT}{{\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}82,8 KM/JAM{SUBK}", {"raw": True}),
               ("di#3", "end", f"{WT}DI DAERAHMU,\\NPOHON INI\\N{Y}DISEBUT APA?\\N{{\\fs50}}{WT}tulis di komentar\\N{{\\fs58\\c&HFFFFFF&}}@titikheran")]
    # three answer buttons light up in turn from "disebut" to the end
    for k in range(8):
        a, b = f"disebut+{k * 0.4:.2f}", f"disebut+{(k + 1) * 0.4:.2f}" if k < 7 else "end"
        for j, (nm, x) in enumerate(zip(("UPAS", "ANCAR", "IPUH"), (262, 540, 818))):
            TITLES.append((a, b, f"{LAB_ON if k % 3 == j else LAB_OFF}{nm}", {"style": "Label", "pos": (5, x, 1112), "raw": True}))
    FIX = {}
elif EP == "46":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # the v4 take is 30,75 s: no pause tightened, a 4,6% speed-up lands on 30,0 s
    AUDIO = "vo46.mp3"
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema46.py: trex46 (T. rex 376989 pushing in toward its skull), kaki46 (the T. rex foot cutout 1700918 on a dark
    # ground, a red line running down the middle toe from "tulang"), allo46.jpg (Allosaurus skull 60588 on black),
    # skema_tulang (bone cross-section, the canal ringed on "saluran", zoom through into it, ovals light up from "ada"),
    # skema_heme (heme skeleton wiped in, Fe on "heme", O2 docking on "oksigen"), api46 (burning building 224206, the foot bone
    # glowing over it from "selamat") and tengkorak46.jpg (dark museum skull 241962 set low under the CTA)
    SHOTS = [
        (0, "di#1", "clips/trex46.mp4", 0, "v", False, {"zoom": 0.0, "grade": "base", "tag": "ilustrasi: kerangka T. rex"}),
        ("di#1", "pemangsa", "clips/kaki46.mp4", 0, "v", False, {"zoom": 0.05, "tag": "ilustrasi: kaki T. rex"}),
        ("pemangsa", "padahal", "img/allo46.jpg", 0, "f", False, {"zoom": 0.07, "tag": "ilustrasi: tengkorak Allosaurus"}),
        ("padahal", "tapi", "img/1757353.jpg", 0, "f", True, {"zoom": 0.08, "grade": "cold", "pos": 0.6}),
        ("tapi", "mirip", "clips/skema_tulang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("mirip", "dengan", "clips/6583.mp4", 2, "v", False, {"zoom": 0.06, "grade": "pop", "tag": "ilustrasi: sel darah merah"}),
        ("dengan", "dan", "clips/skema_heme.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dan", "makanya", "clips/api46.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi: kebakaran gedung lain"}),
        ("makanya", "percaya", "clips/8625.mp4", 2, "v", False, {"zoom": 0.06, "pos": 0.32, "grade": "warm"}),
        ("percaya", "end", "img/tengkorak46.jpg", 0, "f", True, {"zoom": 0.06}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    RPULSE = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&H1E1ED2&\\1a&H68&\\fad(60,380)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H50&\\fad(0,240)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    TITLES = [
        (0, "di#1", f"{WT}JEJAK {Y}DARAH\\N{WT}DINOSAURUS"),
        (0, "di#1", f"{LAB_ON}PNAS · 2 NOV 2026", {"style": "Label", "pos": (5, 540, 235)}),
        ("darah#1", "darah#1+0.4", RPULSE, {"raw": True}),
        ("di#1", "berumur", f"{WT}DI TULANG\\N{Y}DINOSAURUS"),
    ]
    # from "berumur" the age counts up to 115 juta tahun, the last step pops
    AGE = f"\\N{{\\fs92}}{WT}JUTA TAHUN\\N{{\\fs50}}umur fosil tulang kakinya"
    TITLES += [("berumur", "berumur+0.2", f"{{\\fs170}}{Y}0{AGE}")]
    TITLES += [(f"berumur+{0.2 + (k - 1) * 0.03:.2f}", f"berumur+{0.2 + k * 0.03:.2f}", f"{{\\fs170}}{Y}{round(115 * k / 24)}{AGE}", {"raw": True})
               for k in range(1, 24)]
    TITLES += [("berumur+0.89", "pemangsa", f"{{\\fs170}}{Y}{{\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}115{AGE}", {"raw": True}),
               ("pemangsa", "padahal", f"{{\\fs110}}{Y}ARATASAURUS\\N{{\\fs56}}{WT}pemangsa ±3,1 m · ±34 kg\\NCeará, Brasil"),
               ("padahal", "jutaan", f"{WT}DARAH\\NMESTINYA\\N{Y}HANCUR"),
               ("jutaan", "tapi", f"{WT}DARAH\\NMESTINYA\\N{Y}HANCUR\\N{{\\fs50}}{WT}jutaan tahun lalu", {"raw": True}),
               ("tapi", "mirip", f"{WT}DI SALURAN\\N{Y}PEMBULUH DARAH\\N{WT}TULANGNYA..."),
               ("mirip", "dengan", f"{WT}MIRIP SEL\\N{Y}DARAH MERAH"),
               ("dengan", "dan", f"{WT}JEJAK {Y}HEME\\N{{\\fs50}}{WT}pembawa oksigen dalam darah\\N{Y}pertama di dunia, kata peneliti"),
               ("dan", "selamat", f"{WT}MUSEUM NASIONAL\\NBRASIL {Y}TERBAKAR\\N{{\\fs50}}{WT}2 September 2018"),
               ("selamat", "selamat+0.3", FLASH, {"raw": True}),
               ("selamat", "makanya", f"{WT}TULANG INI\\N{Y}SELAMAT!\\N{{\\fs50}}{WT}disimpan di bagian\\Nyang tidak terbakar"),
               ("makanya", "aratasaurus", f"{WT}NAMANYA\\N{{\\fs110}}{Y}ARATASAURUS"),
               ("aratasaurus", "kadal", f"{Y}ARA{WT} = lahir\\N{Y}ATÁ{WT} = api\\N{Y}SAURUS{WT} = kadal\\N{{\\fs50}}dari bahasa Tupi dan Yunani"),
               ("kadal", "percaya", f"{Y}\"KADAL YANG\\NLAHIR DARI API\""),
               ("percaya", "end", f"{WT}PERCAYA, INI\\N{Y}DARAH\\NDINOSAURUS?\\N{{\\fs50}}{WT}tidak semua ilmuwan yakin\\N{{\\fs58\\c&HFFFFFF&}}@titikheran")]
    # two answer buttons light up in turn from "dinosaurus#2" to the end
    for k in range(8):
        a, b = f"dinosaurus#2+{k * 0.45:.2f}", f"dinosaurus#2+{(k + 1) * 0.45:.2f}" if k < 7 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}PERCAYA", {"style": "Label", "pos": (5, 330, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}RAGU", {"style": "Label", "pos": (5, 760, 1175), "raw": True})]
    FIX = {}
elif EP == "47":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0  # v4 take 35,8 s; prep47.py cuts "dan teman-temannya" (34,8 s), pauses tightened
    AUDIO = "vo47cut.wav"
    TIGHT = {"dunia": 0.32, "kemudian": 0.4, "tahun": 1.0, "indonesia": 0.22, "sejarah": 0.22, "panas": 0.24, "swiss": 0.2,
             "menantang": 0.16, "seram": 0.22, "shelley": 0.14, "frankenstein#2": 0.24, "pertama": 0.22, "tambora#2": 0.2}  # the dramatic beats after "dunia" and "kemudian" and the whispered one after "tahun" stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    SHOTS = [
        (0, "tambora#1", "img/4544803.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.62, "grade": "base"}),
        ("tambora#1", "setahun", "img/4543976.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.55, "grade": "base"}),
        ("setahun", "hujan", "clips/108610.mp4", 2, "v", True, {"zoom": 0.05, "grade": "cold"}),
        ("hujan", "bairon#2", "clips/44512.mp4", 2, "v", False, {"zoom": 0.05, "pos": 0.6, "grade": "night", "tag": "ilustrasi: Danau Jenewa"}),
        ("bairon#2", "mary", "clips/107189.mp4", 4, "v", True, {"zoom": 0.06, "pos": 0.55, "grade": "warm"}),
        ("mary", "dari", "clips/325497.mp4", 0, "v", True, {"zoom": 0.06, "pos": 0.72, "grade": "warm"}),
        ("dari", "percaya", "clips/205561.mp4", 0, "v", True, {"zoom": 0.06, "pos": 0.5, "grade": "crimson"}),
        ("percaya", "end", "img/4562844.jpg", 0, "f", False, {"zoom": 0.06, "pos": 0.35, "grade": "dusk"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "lahir#1", f"{{\\fs120}}{WT}FRANKENSTEIN"),
        ("lahir#1", "tambora#1", f"{{\\fs120}}{WT}FRANKENSTEIN\\N{{\\fs76}}{Y}LAHIR GARA-GARA\\NGUNUNG DI\\NINDONESIA?", {"raw": True}),
        ("tambora#1", "setahun", f"{Y}GUNUNG\\NTAMBORA\\N{{\\fs56}}{WT}10 April 1815\\N{{\\fs50}}letusan terbesar\\Nyang pernah tercatat"),
        ("setahun", "hujan", f"{WT}1816:\\N{Y}TAHUN TANPA\\NMUSIM PANAS\\N{{\\fs50}}{WT}salju turun di bulan Juni"),
        ("hujan", "bairon#2", f"{Y}DANAU JENEWA,\\NSWISS\\N{{\\fs50}}{WT}Juni 1816 · hujan tak henti\\NLord Byron, Percy Shelley,\\NMary & John Polidori"),
        ("bairon#2", "mary", f"{WT}TANTANGAN\\NBYRON:\\N{Y}\"TULIS CERITA\\NPALING SERAM!\""),
        ("mary", "frankenstein#2", f"{Y}MARY SHELLEY\\N{{\\fs110}}{WT}18 TAHUN\\N{{\\fs44}}waktu itu masih Mary Godwin"),
        ("frankenstein#2", "dari", f"{{\\fs120}}{Y}FRANKENSTEIN\\N{{\\fs56}}{WT}novelnya terbit 1818"),
        ("dari", "percaya", f"{Y}THE VAMPYRE\\N{{\\fs56}}{WT}John Polidori, 1819\\N{{\\fs50}}disebut cerita vampir\\Nmodern pertama\\N{Y}78 tahun sebelum Dracula"),
        ("percaya", "end", f"{WT}PERCAYA,\\N{Y}FRANKENSTEIN\\NLAHIR DARI\\NTAMBORA?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(8):
        a, b = f"tambora#2+{k * 0.45:.2f}", f"tambora#2+{(k + 1) * 0.45:.2f}" if k < 7 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}PERCAYA", {"style": "Label", "pos": (5, 300, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}KEBETULAN", {"style": "Label", "pos": (5, 770, 1175), "raw": True})]
    FIX = {"Bairon": "Byron", "Bairon,": "Byron,"}
elif EP == "48":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo48.mp3"
    TIGHT = {"mati": 0.5, "artinya": 1.0, "sana": 0.45}  # the hook's beat and the whispered beats stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema48.py: mars48v.jpg (NASA Mars globe 11012 on a black vertical canvas), skema_tgo (orbiter at the limb,
    # HCl dots rising over a fissure), retak48 (Mars surface 11604 with glowing fresh cracks and yellow gas wisps),
    # skema_magma (ground section: ice plug sublimates, gas escapes, a dim magma pocket with "?")
    SHOTS = [
        (0, "di#1", "img/mars48v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base"}),
        ("di#1", "wahana", "img/11607.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base", "tag": "ilustrasi: Olympus Mons, tetangga Alba Mons"}),
        ("wahana", "retakanretakan", "clips/skema_tgo.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("retakanretakan", "zat", "clips/retak48.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi: permukaan Mars + skema"}),
        ("zat", "artinya", "clips/168342.mp4", 3, "v", True, {"zoom": 0.05, "pos": 0.5, "grade": "base"}),
        ("artinya", "mungkin", "clips/skema_magma.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("mungkin", "dan", "clips/62006.mp4", 4, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "warm", "tag": "ilustrasi: lubang gas di Bumi"}),
        ("dan", "menurutmu", "img/11613.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi: kawah Victoria, Mars"}),
        ("menurutmu", "end", "img/mars48v.jpg", 0, "f", False, {"zoom": "pull", "grade": "base"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "ternyata", f"{{\\fs130}}{Y}MARS\\N{WT}BELUM MATI?"),
        (0, "di#1", f"{LAB_ON}SCIENCE ADVANCES · 4 NOV 2026", {"style": "Label", "pos": (5, 540, 235)}),
        ("ternyata", "di#1", f"{{\\fs130}}{Y}MARS\\N{WT}BOCOR GAS\\NGUNUNG API!", {"raw": True}),
        ("di#1", "tidur", f"{{\\fs110}}{Y}ALBA MONS\\N{{\\fs56}}{WT}gunung api terluas di Mars"),
        ("tidur", "wahana", f"{{\\fs110}}{Y}ALBA MONS\\N{{\\fs56}}{WT}gunung api terluas di Mars\\N{{\\fs50}}letusan besar terakhir\\N±3,5 miliar tahun lalu", {"raw": True}),
        ("wahana", "hidrogen", f"{WT}TRACE GAS\\NORBITER\\N{{\\fs56}}{Y}wahana ESA (Eropa)"),
        ("hidrogen", "retakanretakan", f"{Y}HIDROGEN\\NKLORIDA (HCl)\\N{{\\fs50}}{WT}di Bumi, gas ini\\Nkeluar dari magma"),
        ("retakanretakan", "zat", f"{WT}TEPAT DI ATAS\\N{Y}RETAKAN SEGAR\\N{{\\fs50}}{WT}umurnya < 1 juta tahun"),
        ("zat", "artinya", f"{Y}HCl {WT}=\\NBAHAN {Y}ASAM\\NLAMBUNG{WT} KITA!"),
        ("artinya", "dan", f"{WT}MUNGKIN\\NMASIH ADA\\N{Y}MAGMA\\N{{\\fs50}}{WT}belum terbukti"),
        ("dan", "menurutmu", f"{WT}TEMPAT MENCARI\\N{Y}KEHIDUPAN\\N{WT}DI MARS\\N{{\\fs46}}\"would make a lot of sense\"\\NDaniel Mège, peneliti"),
        ("menurutmu", "end", f"{{\\fs120}}{Y}MARS:\\N{WT}HIDUP ATAU\\NMATI?\\N{{\\fs50}}ilmuwan belum sepakat\\N{{\\fs58}}@titikheran"),
    ]
    for k in range(8):
        a, b = f"hidup+{k * 0.45:.2f}", f"hidup+{(k + 1) * 0.45:.2f}" if k < 7 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}HIDUP", {"style": "Label", "pos": (5, 330, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}MATI", {"style": "Label", "pos": (5, 750, 1175), "raw": True})]
    FIX = {}
elif EP == "49":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo49.mp3"
    TIGHT = {"kalah": 1.0, "bayinya": 0.4, "aslinya": 1.0, "london": 0.4}  # the hook's beat and the whispered one stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema49.py: skema_garis (Wallace Line drawn over Natural Earth land, Ternate pulses), skema_rute (an envelope
    # flies Ternate -> London, two papers slide together, the two authors' places stay empty on "tanpa")
    SHOTS = [
        (0, "garagara", "img/62967.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "top": 0.3, "grade": "aged"}),
        ("garagara", "wolles#1", "img/2742643.jpg", 0, "f", True, {"zoom": 0.07, "pos": 0.55, "grade": "warm"}),
        ("wolles#1", "menulisnya", "clips/skema_garis.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("menulisnya", "isinya", "img/2547757.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.42, "grade": "dusk", "tag": "Ternate, kini"}),
        ("isinya", "darwin#2", "clips/107189.mp4", 4, "v", True, {"zoom": 0.06, "pos": 0.8, "grade": "warm"}),
        ("darwin#2", "keduanya", "img/62911.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "top": 0.2, "grade": "aged"}),
        ("keduanya", "darwin#3", "clips/skema_rute.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("darwin#3", "wolles#3", "clips/4926.mp4", 1, "v", True, {"zoom": 0.05, "pos": 0.5, "grade": "warm"}),
        ("wolles#3", "dan", "clips/210305.mp4", 3, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "base", "tag": "ilustrasi: hutan tropis"}),
        ("dan", "menurutmu", "img/447578.jpg", 0, "f", True, {"zoom": 0.07, "pos": 0.6, "grade": "night"}),
        ("menurutmu", "end", "img/62967.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "top": 0.3, "grade": "aged"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "garagara", f"{{\\fs120}}{Y}DARWIN\\N{WT}HAMPIR\\NKALAH?"),
        ("garagara", "wolles#1", f"{WT}GARA-GARA\\NSURAT DARI\\N{Y}TERNATE!"),
        ("wolles#1", "menulisnya", f"{Y}ALFRED RUSSEL\\NWALLACE\\N{{\\fs56}}{WT}penemu Garis Wallace"),
        ("menulisnya", "isinya", f"{Y}TERNATE, 1858\\N{{\\fs56}}{WT}ditulis saat baru\\Nsembuh dari demam"),
        ("isinya", "darwin#2", f"{WT}ISINYA\\N{Y}NYARIS SAMA\\N{WT}DENGAN IDE..."),
        ("darwin#2", "dua", f"{WT}...YANG DARWIN\\N{Y}SIMPAN"),
        ("dua", "keduanya", f"{{\\fs130}}{Y}20 TAHUN!\\N{{\\fs48}}{WT}\"Semua orisinalitasku\\Nakan hancur.\"\\N{{\\fs40}}surat Darwin, 18 Juni 1858"),
        ("keduanya", "tanpa", f"{Y}1 JULI 1858\\N{WT}LONDON\\N{{\\fs56}}dibacakan bersama"),
        ("tanpa", "darwin#3", f"{WT}TANPA\\N{Y}PENULISNYA"),
        ("darwin#3", "wolles#3", f"{WT}DARWIN:\\N{Y}BERDUKA\\N{{\\fs50}}{WT}putranya meninggal 28 Juni"),
        ("wolles#3", "dan", f"{WT}WALLACE:\\N{Y}MASIH DI PAPUA\\N{{\\fs50}}{WT}tak tahu apa-apa"),
        ("dan", "menurutmu", f"{WT}SURAT ASLINYA\\N{Y}HILANG\\N{{\\fs50}}{WT}sampai sekarang"),
        ("menurutmu", "end", f"{WT}DUNIA CUMA\\NINGAT DARWIN.\\N{Y}ADIL?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(8):
        a, b = f"adil+{k * 0.45:.2f}", f"adil+{(k + 1) * 0.45:.2f}" if k < 7 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}ADIL", {"style": "Label", "pos": (5, 330, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}TIDAK ADIL", {"style": "Label", "pos": (5, 740, 1175), "raw": True})]
    FIX = {"Wolles,": "Wallace,", "Wolles": "Wallace"}
elif EP == "50":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo50.mp3"
    TIGHT = {"kan": 0.4, "lidah": 1.0, "belajar": 0.3, "pun": 1.0}  # the beat after "lidah" and the whispered one stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema50.py: skema_jalur (a body outline: the stomach lights on "perut", signal dots climb to the brain, dopamine
    # glows there slowly from "dopamin"), skema_kiri (the brain from above, the left half lights; it dims and a "?" rises on
    # "peneliti"), img/cta50.jpg (black coffee | cappuccino side by side)
    SHOTS = [
        (0, "tapi#1", "clips/236256.mp4", 0, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "warm"}),
        ("tapi#1", "kata", "clips/46989.mp4", 6, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "base"}),
        ("kata", "tapi#2", "clips/31672.mp4", 0, "v", False, {"zoom": 0.05, "pos": 0.36, "grade": "warm"}),
        ("tapi#2", "otak#2", "clips/skema_jalur.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("otak#2", "membawa", "clips/143567.mp4", 0, "v", True, {"zoom": 0.06, "pos": 0.5, "grade": "base"}),
        ("membawa", "jadi", "clips/80134.mp4", 2, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "warm"}),
        ("jadi", "anehnya", "clips/139660.mp4", 1, "v", False, {"zoom": 0.06, "pos": 0.3, "grade": "base", "tag": "ilustrasi: tikus"}),
        ("anehnya", "kamu", "clips/skema_kiri.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kamu", "end", "img/cta50.jpg", 0, "f", False, {"zoom": 0.05, "grade": "warm"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "tapi#1", f"{WT}KENAPA\\N{Y}KOPI PAHIT\\N{WT}JADI ENAK?"),
        (0, "kata", f"{LAB_ON}NATURE · 4 NOV 2026", {"style": "Label", "pos": (5, 540, 235)}),
        ("tapi#1", "kata", f"{WT}KENAPA\\NSEKARANG\\N{Y}KETAGIHAN?"),
        ("kata", "bukan", f"{WT}KATA ILMUWAN\\N{Y}JURNAL NATURE\\N{{\\fs50}}{WT}UC San Francisco"),
        ("bukan", "tapi#2", f"{WT}BUKAN\\N{Y}LIDAH..."),
        ("tapi#2", "saat", f"{WT}TAPI\\N{{\\fs130}}{Y}PERUT!"),
        ("saat", "dopamin", f"{WT}MINUMAN\\NSAMPAI DI\\N{Y}PERUT"),
        ("dopamin", "otak#2", f"{WT}OTAK MELEPAS\\N{Y}DOPAMIN\\N{{\\fs50}}{WT}pelan-pelan, bermenit-menit"),
        ("otak#2", "membawa", f"{WT}OTAK\\N{Y}BELAJAR..."),
        ("membawa", "jadi", f"{WT}RASA INI\\N{Y}= ENERGI"),
        ("jadi", "terasa", f"{WT}PAHIT\\N{Y}JADI ENAK"),
        ("terasa", "anehnya", f"{WT}PAHIT\\N{Y}JADI ENAK\\N{{\\fs50}}{WT}diuji pada tikus,\\Nterlihat juga pada manusia", {"raw": True}),
        ("anehnya", "peneliti", f"{WT}LEBIH KUAT\\NDI {Y}OTAK KIRI"),
        ("peneliti", "kamu", f"{WT}PENELITI\\N{Y}BELUM TAHU\\N{WT}KENAPA"),
        ("kamu", "end", f"{WT}TIM {Y}PAHIT\\N{WT}ATAU TIM\\N{Y}MANIS?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(8):
        a, b = f"tim+{k * 0.45:.2f}", f"tim+{(k + 1) * 0.45:.2f}" if k < 7 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}PAHIT", {"style": "Label", "pos": (5, 270, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}MANIS", {"style": "Label", "pos": (5, 810, 1175), "raw": True})]
    FIX = {"Neicher,": "Nature,"}
elif EP == "51":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.64, 30.0  # the v4 take is 29,36 s: natural speed, no pause tightened, the CTA held
    AUDIO = "vo51.mp3"
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema51.py: skema_peta (Sumatra-Borneo from Natural Earth, Belitung pulses, a dashed route China -> Persian Gulf
    # through the Gelasa Strait), skema_cangkir (an eight-sided gold cup outline turning), skema_label (a museum name card:
    # BELITUNG struck out, TANG SHIPWRECK appears). 749c/750c/751c = Pixabay wreck clips with the 2.35:1 letterbox cropped off.
    SHOTS = [
        (0, "malah", "img/4866775.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.55, "grade": "pop", "tag": "Belitung, kini"}),
        ("malah", "enam", "clips/751c.mp4", 1, "v", True, {"zoom": 0.06, "pos": 0.62, "grade": "cold"}),
        ("enam", "kapal#1", "clips/749c.mp4", 1, "v", True, {"zoom": 0.06, "pos": 0.5, "grade": "cold"}),
        ("kapal#1", "kapalnya", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kapalnya", "sabut", "img/2455049.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.42, "grade": "warm", "tag": "ilustrasi: kapal dhow"}),
        ("sabut", "ada", "img/2554182.jpg", 0, "f", True, {"zoom": 0.08, "pos": 0.5, "grade": "warm"}),
        ("ada", "terbesar", "img/944893.jpg", 0, "f", True, {"zoom": 0.07, "pos": 0.5, "grade": "base"}),
        ("terbesar", "tapi", "clips/skema_cangkir.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tapi", "di#1", "img/430643.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.55, "grade": "base", "tag": "Singapura, kini"}),
        ("di#1", "harus", "clips/skema_label.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("harus", "end", "img/4866775.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.55, "grade": "pop", "tag": "Belitung, kini"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "dinasti#1", f"{WT}HARTA KARUN\\NDI LAUT\\N{Y}BELITUNG"),
        ("dinasti#1", "enam", f"{WT}HARTA KARUN\\N{{\\fs120}}{Y}DINASTI\\NTANG!"),
        ("enam", "kapal#1", f"{{\\fs130}}{Y}60.000\\N{WT}BENDA\\N{{\\fs50}}ditemukan 1998, kedalaman 17 m"),
        ("kapal#1", "kapalnya", f"{WT}KAPAL ARAB\\N{Y}±1.200 TAHUN\\N{{\\fs50}}{WT}karam sekitar tahun 830"),
        ("kapalnya", "tanpa", f"{WT}DIJAHIT\\N{Y}SABUT KELAPA"),
        ("tanpa", "ada", f"{{\\fs130}}{Y}0 PAKU\\N{{\\fs50}}{WT}kapal Arab kuno pertama\\Nyang pernah ditemukan"),
        ("ada", "terbesar", f"{WT}CANGKIR\\N{Y}EMAS\\N{WT}DINASTI TANG"),
        ("terbesar", "tapi", f"{Y}TERBESAR\\N{{\\fs56}}{WT}yang pernah ditemukan"),
        ("tapi", "singapura#1", f"{WT}TAPI\\NKOLEKSINYA\\N{Y}DIJUAL..."),
        ("singapura#1", "di#1", f"{WT}KE {Y}SINGAPURA\\N{{\\fs110}}±US$32 JUTA\\N{{\\fs50}}{WT}tahun 2005"),
        ("di#1", "harus", f"{WT}DI SANA NAMANYA\\N{Y}BUKAN LAGI\\NBELITUNG"),
        ("harus", "end", f"{WT}HARUS\\N{Y}PULANG\\N{WT}ATAU {Y}TETAP?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(8):
        a, b = f"harus+{k * 0.45:.2f}", f"harus+{(k + 1) * 0.45:.2f}" if k < 7 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}PULANG", {"style": "Label", "pos": (5, 290, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}TETAP", {"style": "Label", "pos": (5, 790, 1175), "raw": True})]
    FIX = {}
elif EP == "52":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo52cut.wav"  # prep52.py drops "tersembunyi" and "juga"
    TIGHT = {"meksiko": 1.0, "bernama": 1.0, "itu": 1.0, "siapa": 1.0, "yang#1": 1.0, "belum": 1.0, "ada#2": 1.0, "yang#2": 1.0, "tahu": 1.0}  # the beats and the whisper stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema52.py: skema_lidar (a jungle seen from above, a scan line peels it to a grey relief of plazas and a pyramid),
    # skema_glif (a carved stone block: SAK + AJAW glow, SAKIL forms), skema_peta (Yucatan from Natural Earth, Minanbe and Ocomtun
    # 40 km apart), skema_tawanan (a neutral line drawing of a bound captive lying face down on stone, a glyph box DARI SAKIL)
    SHOTS = [
        (0, "saking", "img/3921773.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.42, "grade": "pop", "tag": "ilustrasi: Calakmul, Campeche"}),
        ("saking", "arkeolog", "clips/35423.mp4", 0, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "forest", "tag": "ilustrasi: situs Maya lain"}),
        ("arkeolog", "nama#1", "clips/skema_lidar.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("nama#1", "kemungkinan", "img/4943698.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.4, "grade": "warm", "tag": "ilustrasi: situs Maya lain"}),
        ("kemungkinan", "rajanya", "clips/skema_glif.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("rajanya", "dan#2", "img/4136563.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.5, "grade": "base"}),
        ("dan#2", "seorang", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("seorang", "siapa", "clips/skema_tawanan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("siapa", "menurutmu", "img/7708716.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "night", "tag": "ilustrasi: situs Maya lain"}),
        ("menurutmu", "end", "img/3921773.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.42, "grade": "pop", "tag": "ilustrasi: Calakmul, Campeche"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "namanya", f"{WT}KOTA\\N{Y}SUKU MAYA\\N{WT}DITEMUKAN"),
        ("namanya", "saking", f"{WT}NAMANYA:\\N{Y}\"TIDAK ADA\\NJALAN\""),
        ("saking", "arkeolog", f"{Y}MINANBÉ\\N{{\\fs56}}{WT}= \"tidak ada jalan\"\\Nbahasa Maya Yukatek"),
        ("arkeolog", "nama#1", f"{{\\fs130}}{Y}5 KM\\N{WT}HUTAN DIBABAT\\N{{\\fs50}}ditemukan Mei 2026"),
        ("nama#1", "kemungkinan", f"{WT}NAMA ASLINYA\\N{Y}BARU TERBACA"),
        ("kemungkinan", "rajanya", f"{WT}KEMUNGKINAN\\N{{\\fs130}}{Y}SAKIL\\N{{\\fs50}}{WT}dari kata sak = \"putih\""),
        ("rajanya", "dan#2", f"{WT}RAJANYA:\\N{Y}SUUTZ'\\N{{\\fs60}}{WT}artinya {Y}\"KELELAWAR\""),
        ("dan#2", "seorang", f"{WT}KOTA MUSUH:\\N{Y}OCOMTÚN\\N{{\\fs50}}{WT}40 km di barat laut"),
        ("seorang", "siapa", f"{WT}TAWANAN\\N{Y}\"DARI SAKIL\""),
        ("siapa", "menurutmu", f"{WT}SIAPA YANG\\N{Y}MENANG?\\N{{\\fs50}}{WT}belum ada yang tahu · ±600–900 M"),
        ("menurutmu", "end", f"{Y}SAKIL:\\N{WT}MENANG ATAU\\NKALAH?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(8):
        a, b = f"menurutmu+{k * 0.45:.2f}", f"menurutmu+{(k + 1) * 0.45:.2f}" if k < 7 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}MENANG", {"style": "Label", "pos": (5, 290, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}KALAH", {"style": "Label", "pos": (5, 790, 1175), "raw": True})]
    FIX = {}
elif EP == "53":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo53.mp3"
    TIGHT = {"berdiri": 1.0, "menulis": 0.4, "itu": 1.0}  # the hook's beat and the beat before Sumedang stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema53.py: skema_konstruksi (the 1887-1889 construction photos of the Eiffel Tower as a stop-motion, Pixabay
    # 349818), skema_peta (Natural Earth: a dashed ship line Java -> Paris, 1889), skema_kutipan (an old newspaper card, the 1913
    # quote word by word, no face), skema_sumedang (West Java from Natural Earth, Sumedang pulses)
    SHOTS = [
        (0, "menara", "img/2386220.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "Paris, kini"}),
        ("menara", "tapi", "clips/skema_konstruksi.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto 1887–1889"}),
        ("tapi", "gamelan#1", "img/1161682.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "base", "tag": "Paris, ±1900"}),
        ("gamelan#1", "ada", "img/5025076.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.5, "grade": "warm"}),
        ("ada", "komposer", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("komposer", "gamelan#2", "clips/146052.mp4", 0, "v", True, {"zoom": 0.06, "pos": 0.45, "grade": "warm"}),
        ("gamelan#2", "sampai", "clips/6875.mp4", 2, "v", True, {"zoom": 0.05, "pos": 0.5, "grade": "warm"}),
        ("sampai", "dia", "img/2412400.jpg", 0, "f", True, {"zoom": 0.08, "pos": 0.5, "grade": "base"}),
        ("dia", "bising", "clips/skema_kutipan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("bising", "salah", "clips/3834.mp4", 3, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "base", "tag": "ilustrasi: pasar malam"}),
        ("salah", "kini", "img/7852175.jpg", 0, "f", True, {"zoom": 0.08, "pos": 0.5, "grade": "warm"}),
        ("kini", "tim", "clips/skema_sumedang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tim", "end", "img/5025076.jpg", 0, "f", True, {"zoom": "pull", "pos": 0.5, "grade": "warm"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "menara", f"{WT}TAHUN\\N{{\\fs150}}{Y}1889"),
        ("menara", "tapi", f"{WT}MENARA\\N{Y}EIFFEL\\N{WT}BARU BERDIRI"),
        ("tapi", "gamelan#1", f"{WT}TAPI PARIS\\N{Y}TERPUKAU..."),
        ("gamelan#1", "ada", f"{Y}GAMELAN\\NJAWA!"),
        ("ada", "komposer", f"{WT}\"KAMPUNG JAWA\"\\NDI PARIS\\N{{\\fs130}}{Y}65 ORANG\\N{{\\fs50}}{WT}dari Jawa (Hindia Belanda)"),
        ("komposer", "gamelan#2", f"{WT}KOMPOSER\\N{Y}CLAUDE\\NDEBUSSY\\N{{\\fs50}}{WT}27 tahun · Prancis"),
        ("gamelan#2", "sampai", f"{WT}GAMELAN\\N{Y}MENGUBAH\\N{WT}MUSIKNYA"),
        ("sampai", "dia", f"{WT}LAHIR LAGU PIANO\\N{Y}\"PAGODES\"\\N{{\\fs50}}{WT}tahun 1903"),
        ("dia", "bising", f"{WT}DIA BAHKAN\\N{Y}MENULIS..."),
        ("bising", "salah", f"{WT}TABUHAN EROPA\\N{Y}CUMA BISING\\NSIRKUS\\N{{\\fs50}}{WT}Claude Debussy, 1913"),
        ("salah", "kini", f"{WT}SALAH SATU\\N{Y}GAMELAN ITU..."),
        ("kini", "tim", f"{WT}KINI DI\\N{{\\fs130}}{Y}SUMEDANG\\N{{\\fs50}}{WT}gamelan Sari Oneng, dibuat 1825"),
        ("tim", "end", f"{WT}TIM {Y}GAMELAN\\N{WT}ATAU TIM\\N{Y}ORKESTRA?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(8):
        a, b = f"tim+{k * 0.45:.2f}", f"tim+{(k + 1) * 0.45:.2f}" if k < 7 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}GAMELAN", {"style": "Label", "pos": (5, 290, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}ORKESTRA", {"style": "Label", "pos": (5, 790, 1175), "raw": True})]
    FIX = {"Aifel": "Eiffel", "Debusi": "Debussy", "Pagod.": "Pagodes."}
elif EP == "54":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo54cut.wav"  # prep54.py drops "burung", "Ya," and "ini:"
    TIGHT = {"tireks": 1.0, "infernogalus": 1.0, "juga": 1.0, "manusia": 0.45}  # the name beat and the reveal beats stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema54.py: skema_siluet (line silhouettes: Infernogallus beside a T. rex for scale, a "±12 KG" pill),
    # skema_rahang (a toothless beaked skull, the jaw arrow swings front-back; a T. rex jaw arrow up-down for contrast),
    # skema_kunyah (a parrot beak and a human jaw side by side with the same front-back arrow)
    SHOTS = [
        (0, "doyan", "img/376989.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "warm", "tag": "T. rex, museum"}),
        ("doyan", "namanya", "img/379893.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.5, "grade": "pop"}),
        ("namanya", "ayam#1", "img/447801.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.4, "grade": "dim", "tag": "T. rex, museum"}),
        ("ayam#1", "dia", "img/9162593.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.5, "grade": "warm"}),
        ("dia", "seukuran", "clips/skema_siluet.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("seukuran", "rahangnya", "clips/31330.mp4", 0, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "base", "tag": "ilustrasi: seukuran kalkun"}),
        ("rahangnya", "mungkin", "clips/skema_rahang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("mungkin", "otot", "img/371233.jpg", 0, "f", True, {"zoom": 0.08, "pos": 0.5, "grade": "pop"}),
        ("otot", "seperti#2", "clips/149105.mp4", 0, "v", True, {"zoom": 0.05, "pos": 0.5, "grade": "base"}),
        ("seperti#2", "dan", "img/7443991.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.4, "grade": "forest", "tag": "nuri kabare, masa kini"}),
        ("dan", "dia#2", "clips/skema_kunyah.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dia#2", "ayam#2", "img/846357.jpg", 0, "f", True, {"zoom": 0.07, "pos": 0.4, "grade": "pop"}),
        ("ayam#2", "end", "img/376989.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.45, "grade": "warm", "tag": "T. rex, museum"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "doyan", f"{WT}HIDUP BARENG\\N{{\\fs130}}{Y}T. REX"),
        ("doyan", "namanya", f"{WT}DINOSAURUS\\N{Y}PEMAKAN\\NBUAH!"),
        ("namanya", "ayam#1", f"{{\\fs84}}{Y}INFERNOGALLUS\\N{{\\fs56}}{WT}jamesi"),
        ("ayam#1", "dia", f"{WT}ARTINYA:\\N{Y}\"AYAM\\NNERAKA\"\\N{{\\fs50}}{WT}dari Hell Creek, AS"),
        ("dia", "seukuran", f"{WT}PEMAKAN BUAH\\N{{\\fs130}}{Y}PERTAMA\\N{{\\fs50}}{WT}yang diketahui · ±66 juta tahun lalu"),
        ("seukuran", "rahangnya", f"{WT}SEUKURAN\\N{Y}KALKUN\\N{{\\fs50}}{WT}±12 kg"),
        ("rahangnya", "mungkin", f"{WT}RAHANG\\N{Y}MAJU-MUNDUR\\N{{\\fs50}}{WT}hasil CT scan tengkorak"),
        ("mungkin", "otot", f"{WT}BUAH BERBIJI\\N{Y}SEPERTI\\NPERSIK\\N{{\\fs50}}{WT}(diduga)"),
        ("otot", "seperti#2", f"{WT}OTOT RAHANG\\N{Y}MIRIP NURI\\N{WT}PEMAKAN BUAH"),
        ("seperti#2", "dan", f"{Y}NURI KABARE\\N{{\\fs56}}{WT}burung pemakan buah\\Ndari Papua"),
        ("dan", "dia#2", f"{WT}DAN...\\N{{\\fs130}}{Y}MANUSIA"),
        ("dia#2", "ayam#2", f"{WT}MENGUNYAH\\N{Y}MIRIP KITA"),
        ("ayam#2", "end", f"{Y}AYAM NERAKA:\\N{WT}SERAM ATAU\\NLUCU?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(8):
        a, b = f"ayam#2+{k * 0.45:.2f}", f"ayam#2+{(k + 1) * 0.45:.2f}" if k < 7 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}SERAM", {"style": "Label", "pos": (5, 290, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}LUCU", {"style": "Label", "pos": (5, 790, 1175), "raw": True})]
    FIX = {"Ti-reks...": "T. rex...", "Infernogalus...": "Infernogallus...", "kabaré": "kabare", "dia": "Dia", "neraka": "neraka:"}
elif EP == "55":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo55.mp3"
    TIGHT = {"borobudur": 0.4, "jam": 0.4}  # the beats before "lalu" and "dan minta" stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema55.py: skema_rute (Java from Natural Earth, the eight carts parked on the north coast, Singosari pulses with
    # "±30 menit"), skema_kutipan (an old paper card, Van Erp's "kekeliruan yang patut disesalkan dari 1896"),
    # skema_gajah (a line-drawn bronze elephant on its pedestal before a columned facade: no photo of it on Pixabay)
    SHOTS = [
        (0, "raja#1", "img/5208489.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.55, "grade": "warm", "tag": "Borobudur, kini"}),
        ("raja#1", "delapan#2", "clips/166320.mp4", 0, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "warm", "tag": "Borobudur, kini"}),
        ("delapan#2", "arca#2", "img/4550840.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.4, "grade": "sepia"}),
        ("arca#2", "singa", "img/1210622.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.55, "grade": "warm", "tag": "Borobudur, kini"}),
        ("singa", "semuanya", "img/2166750.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.6, "grade": "base", "tag": "Borobudur, kini"}),
        ("semuanya", "di#1", "img/2434193.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "warm", "tag": "Borobudur, kini"}),
        ("di#1", "dan#1", "clips/skema_rute.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dan#1", "ganesa", "img/200290.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "base", "tag": "Candi Singosari, kini"}),
        ("ganesa", "dikabulkan", "img/959646.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.5, "grade": "warm"}),
        ("dikabulkan", "sebagian", "img/6467612.jpg", 0, "f", True, {"zoom": "punch", "pos": 0.55, "grade": "warm"}),
        ("sebagian", "bangkok", "img/7997042.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.45, "grade": "pop", "tag": "Bangkok, kini"}),
        ("bangkok", "dan#2", "clips/skema_kutipan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dan#2", "hadiah#2", "clips/skema_gajah.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("hadiah#2", "end", "img/5208489.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.55, "grade": "warm", "tag": "Borobudur, kini"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "raja#1", f"{WT}TAHUN\\N{{\\fs150}}{Y}1896"),
        ("raja#1", "delapan#2", f"{WT}RAJA SIAM\\N{Y}KE BOROBUDUR\\N{{\\fs50}}{WT}Raja Chulalongkorn · Thailand"),
        ("delapan#2", "arca#2", f"{WT}PULANG BAWA\\N{{\\fs150}}{Y}8 GEROBAK\\N{{\\fs92}}{WT}ARCA!"),
        ("arca#2", "singa", f"{Y}ARCA\\NBUDDHA"),
        ("singa", "relief", f"{WT}ARCA BUDDHA\\N{Y}SINGA\\NPENJAGA"),
        ("relief", "semuanya", f"{WT}ARCA BUDDHA\\NSINGA PENJAGA\\N{Y}RELIEF"),
        ("semuanya", "di#1", f"{WT}SEMUANYA\\N{Y}DIIZINKAN\\NBELANDA"),
        ("di#1", "cuma", f"{Y}SINGOSARI\\N{WT}MALANG"),
        ("cuma", "dan#1", f"{WT}CUMA MAMPIR\\N{{\\fs130}}{Y}±30 MENIT"),
        ("dan#1", "ganesa", f"{WT}DAN MINTA\\N{Y}ARCA..."),
        ("ganesa", "dikabulkan", f"{{\\fs130}}{Y}GANESHA"),
        ("dikabulkan", "sebagian", f"{Y}DIKABULKAN!"),
        ("sebagian", "museum#1", f"{WT}SEBAGIAN\\N{Y}KINI DI..."),
        ("museum#1", "dan#2", f"{WT}MUSEUM NASIONAL\\N{Y}BANGKOK,\\NTHAILAND"),
        ("dan#2", "hadiah#1", f"{WT}PATUNG GAJAH\\N{Y}MUSEUM GAJAH\\N{WT}JAKARTA?"),
        ("hadiah#1", "hadiah#2", f"{WT}HADIAH DARI\\N{Y}RAJA\\NYANG SAMA!"),
        ("hadiah#2", "end", f"{Y}HADIAH\\N{WT}ATAU\\N{Y}KEKELIRUAN?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(8):
        a, b = f"hadiah#2+{k * 0.45:.2f}", f"hadiah#2+{(k + 1) * 0.45:.2f}" if k < 7 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}HADIAH", {"style": "Label", "pos": (5, 290, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}KEKELIRUAN", {"style": "Label", "pos": (5, 790, 1175), "raw": True})]
    FIX = {"Ganesa.": "Ganesha."}
elif EP == "56":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo56cut.wav"  # prep56.py drops "kota kuno" and the closing "Berani atau nggak?"
    TIGHT = {"o": 0.4, "lantainya": 0.45, "asklepius#1": 0.22, "dipastikan": 0.22, "teka-teki": 0.22, "asklepius#2": 0.22,
             "mimpi": 0.22, "bebas": 0.25}  # the beats after WHO and before the snakes stay; sentence ends a little shorter
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema56.py: skema_logo (a drawn Star of Life fades and leaves the rod of Asclepius), skema_pausanias (a scroll
    # card with his line, then the Peloponnese from Natural Earth with Epidaurus and a "?"), skema_denah (the Small Theatre and
    # the sanctuary box as a plan, then a sherd with ΑΣΚΛΗΠΙ written letter by letter)
    SHOTS = [
        (0, "we", "img/3266960.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "ambulans, kini"}),
        ("we", "dewa", "clips/skema_logo.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dewa", "kuilnya", "img/884041.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "base", "tag": "patung Asclepius, museum"}),
        ("kuilnya", "akhirnya", "img/2830081.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.4, "grade": "base", "tag": "Epidaurus, kini"}),
        ("akhirnya", "lebih", "img/7259980.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "Epidaurus, kini"}),
        ("lebih", "penjelajah", "img/596233.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "sepia", "tag": "Epidaurus, kini"}),
        ("penjelajah", "kuncinya", "clips/skema_pausanias.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kuncinya", "di#3", "clips/skema_denah.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("di#3", "berharap", "img/3149395.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "dim", "tag": "Epidaurus, kini"}),
        ("berharap", "dan#2", "img/265516.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base", "tag": "tongkat Asclepius, relief"}),
        ("dan#2", "ular#2", "img/1475013.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "dim", "tag": "Epidaurus, kini"}),
        ("ular#2", "berani#1", "clips/279885.mp4", 0, "v", True, {"zoom": 0.05, "pos": 0.5, "grade": "base"}),
        ("berani#1", "end", "img/1511856.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "forest", "tag": "ular Aesculapian, kini"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "we", f"{WT}LOGO ULAR\\N{Y}DI AMBULANS"),
        ("we", "dewa", f"{WT}DAN DI LOGO\\N{{\\fs130}}{Y}WHO"),
        ("dewa", "kuilnya", f"{WT}TONGKAT\\N{Y}ASCLEPIUS\\N{{\\fs50}}{WT}dewa pengobatan Yunani"),
        ("kuilnya", "akhirnya", f"{WT}KUILNYA\\N{Y}HILANG\\N{{\\fs50}}{WT}Epidaurus, Yunani"),
        ("akhirnya", "lebih", f"{WT}AKHIRNYA\\N{Y}DIPASTIKAN!\\N{{\\fs50}}{WT}November 2026"),
        ("lebih", "penjelajah", f"{WT}LEBIH DARI\\N{{\\fs150}}{Y}1.800\\N{{\\fs92}}{WT}TAHUN LALU"),
        ("penjelajah", "lalu#2", f"{WT}PENJELAJAH\\N{Y}PAUSANIAS\\N{WT}MENCATATNYA"),
        ("lalu#2", "kuncinya", f"{WT}LOKASINYA\\N{Y}TEKA-TEKI"),
        ("kuncinya", "bertuliskan", f"{WT}KUNCINYA:\\N{Y}PECAHAN\\NTEMBIKAR"),
        ("bertuliskan", "di#3", f"{WT}BERTULISKAN\\N{Y}ASCLEPIUS"),
        ("di#3", "berharap", f"{WT}ORANG SAKIT\\N{Y}TIDUR\\NSEMALAMAN"),
        ("berharap", "dan#2", f"{WT}BERHARAP\\N{Y}SEMBUH\\NLEWAT MIMPI"),
        ("dan#2", "ular#2", f"{WT}DAN DI\\N{Y}LANTAINYA..."),
        ("ular#2", "berani#1", f"{Y}ULAR\\NSUNGGUHAN\\N{WT}MERAYAP BEBAS!"),
        ("berani#1", "end", f"{WT}BERANI TIDUR\\N{Y}BARENG ULAR?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(6):
        a, b = f"berani#1+{k * 0.45:.2f}", f"berani#1+{(k + 1) * 0.45:.2f}" if k < 5 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}BERANI", {"style": "Label", "pos": (5, 290, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}NGGAK", {"style": "Label", "pos": (5, 790, 1175), "raw": True})]
    FIX = {"Asklepius.": "Asclepius.", "Asklepius,": "Asclepius,", "Asklepius": "Asclepius"}
elif EP == "57":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo57.mp3"
    TIGHT = {"lama": 0.45, "sama": 0.4, "awalnya": 0.3, "komodo#1": 0.25, "york": 0.22, "komodo#3": 0.22, "mati": 0.25,
             "raksasa": 0.22, "komodo#4": 0.25}  # the beats after "tak lama" and "hal yang sama" stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema57.py: skema_peta (Natural Earth world map, a dashed ship line Komodo -> New York, "1926"),
    # skema_koran (a typed 1926-style newspaper card, NYT headline + "38.000 pengunjung"), skema_versus (komodo vs gorila
    # split with a pulsing VS, used to the end under the TIM KOMODO / TIM GORILA labels)
    SHOTS = [
        (0, "pulau", "img/6675010.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "New York, kini"}),
        ("pulau", "tahun", "clips/167283.mp4", 1, "v", False, {"zoom": 0.06, "pos": 0.45, "grade": "pop", "tag": "komodo, kini"}),
        ("tahun", "douglas", "clips/167290.mp4", 1, "v", False, {"zoom": 0.05, "pos": 0.62, "grade": "warm", "tag": "komodo, kini"}),
        ("douglas", "puluhan", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("puluhan", "tapi", "clips/skema_koran.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tapi", "sahabatnya", "img/10518742.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "ash", "tag": "komodo, kini"}),
        ("sahabatnya", "langsung", "clips/272511.mp4", 0, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "cold", "tag": "New York, kini"}),
        ("langsung", "sama", "img/6858030.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "base", "tag": "New York, kini"}),
        ("sama", "rencana", "clips/128698.mp4", 0, "v", False, {"zoom": "punch", "pos": 0.41, "grade": "dim", "tag": "ilustrasi"}),
        ("rencana", "end", "clips/skema_versus.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "pulau", f"{{\\fs130}}{Y}KING KONG"),
        ("pulau", "tahun", f"{WT}LAHIR DARI\\N{Y}PULAU\\NKOMODO"),
        ("tahun", "douglas", f"{{\\fs150}}{Y}1926"),
        ("douglas", "membawa", f"{WT}DOUGLAS\\N{Y}BURDEN\\N{{\\fs50}}{WT}petualang Amerika"),
        ("membawa", "puluhan", f"{Y}2 KOMODO\\NHIDUP\\N{WT}KE NEW YORK"),
        ("puluhan", "tapi", f"{WT}PULUHAN RIBU\\N{Y}ORANG DATANG\\N{{\\fs50}}{WT}38.000 dalam satu hari"),
        ("tapi", "keduanya", f"{WT}TAK LAMA..."),
        ("keduanya", "sahabatnya", f"{WT}TAK LAMA...\\N{Y}KEDUANYA\\NMATI"),
        ("sahabatnya", "langsung", f"{WT}MERIAN C.\\N{Y}COOPER\\N{{\\fs50}}{WT}pembuat film"),
        ("langsung", "dengan", f"{WT}LANGSUNG\\N{Y}MEMBAYANGKAN\\N{WT}HAL YANG SAMA..."),
        ("dengan", "rencana", f"{WT}DENGAN\\N{Y}GORILA\\NRAKSASA"),
        ("rencana", "gorila#2", f"{WT}RENCANA\\N{Y}AWALNYA?"),
        ("gorila#2", "kalau", f"{Y}GORILA\\N{WT}vs\\N{Y}KOMODO!\\N{{\\fs50}}{WT}lahirlah King Kong (1933)"),
        ("kalau", "end", f"{WT}KAMU PILIH\\N{Y}YANG MANA?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(6):
        a, b = f"kalau+{k * 0.5:.2f}", f"kalau+{(k + 1) * 0.5:.2f}" if k < 5 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}TIM KOMODO", {"style": "Label", "pos": (5, 270, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}TIM GORILA", {"style": "Label", "pos": (5, 810, 1175), "raw": True})]
    FIX = {"Nyu": "New", "Merien": "Merian", "Kuper,": "Cooper,"}
elif EP == "58":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo58cut.wav"  # prep58.py drops "ini berjajar", the sentence-opening "Dan" and the CTA's "itu,"
    TIGHT = {"lingkaran": 0.3, "minyak#2": 0.25, "itu": 0.3, "dinosaurus": 0.18, "kilometer": 0.18, "peduli": 0.18,
             "membuktikannya": 0.2, "ciksyulub": 0.18, "maya": 0.2, "asteroid#2": 0.25}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema58.py: skema_cincin (Yucatán from Natural Earth, cenote dots appear along a half circle, then the full dashed
    # 180 km ring round Chicxulub), skema_magnet (contour lines like a 1978 magnetic survey bending into an arc, then the ring),
    # skema_batu (a drill-core card "sumur Pemex" with a stamp "BUKTI HANTAMAN · 1990")
    SHOTS = [
        (0, "setengah", "img/5066180.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "Yucatán, kini"}),
        ("setengah", "bekas", "clips/skema_cincin.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("bekas", "tahun", "clips/350715.mp4", 0, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "base", "tag": "ilustrasi"}),
        ("tahun", "glen", "clips/343874.mp4", 0, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("glen", "malah", "clips/11945.mp4", 2, "v", False, {"zoom": 0.05, "pos": 0.42, "grade": "base", "tag": "ilustrasi"}),
        ("malah", "ia", "clips/skema_magnet.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ia", "dua", "img/1853667.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "sepia", "tag": "ilustrasi"}),
        ("dua", "inilah", "clips/skema_batu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("inilah", "kolamkolam", "clips/trex58.mp4", 0, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "base", "tag": "ilustrasi"}),
        ("kolamkolam", "jadi", "img/2299636.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "base", "tag": "Yucatán, kini"}),
        ("jadi", "asteroid#2", "img/3774303.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "warm", "tag": "Chichén Itzá, kini"}),
        ("asteroid#2", "end", "img/10225212.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "pop", "tag": "Yucatán, kini"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "setengah", f"{WT}KOLAM BIRU\\N{Y}DI MEKSIKO"),
        ("setengah", "bekas", f"{WT}MEMBENTUK\\N{Y}SETENGAH\\NLINGKARAN"),
        ("bekas", "tahun", f"{WT}BEKAS\\N{Y}ASTEROID\\N{{\\fs50}}{WT}pembunuh dinosaurus"),
        ("tahun", "glen", f"{{\\fs150}}{Y}1978"),
        ("glen", "mencari", f"{WT}GLEN\\N{Y}PENFIELD\\N{{\\fs50}}{WT}perusahaan minyak Pemex"),
        ("mencari", "malah", f"{WT}MENCARI\\N{Y}MINYAK..."),
        ("malah", "seratus", f"{WT}MALAH\\N{Y}MENEMUKAN\\NCINCIN"),
        ("seratus", "ia", f"{WT}CINCIN\\N{{\\fs150}}{Y}180 KM"),
        ("ia", "hampir", f"{WT}DILAPORKAN..."),
        ("hampir", "dua", f"{WT}DILAPORKAN...\\N{Y}NYARIS\\NDIABAIKAN"),
        ("dua", "membuktikannya", f"{{\\fs150}}{Y}12{{\\fs92}}{WT}\\NTAHUN KEMUDIAN"),
        ("membuktikannya", "inilah", f"{WT}BATU SUMUR BOR\\N{Y}JADI BUKTI"),
        ("inilah", "kolamkolam", f"{WT}KAWAH\\N{Y}CHICXULUB\\N{{\\fs50}}{WT}66 juta tahun lalu"),
        ("kolamkolam", "jadi", f"{WT}KOLAM INI\\N{Y}BERNAMA\\NCENOTE"),
        ("jadi", "asteroid#2", f"{WT}JADI SUMBER AIR\\N{Y}PERADABAN\\NMAYA"),
        ("asteroid#2", "end", f"{WT}ASTEROID ITU...\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(6):
        a, b = f"asteroid#2+{k * 0.45:.2f}", f"asteroid#2+{(k + 1) * 0.45:.2f}" if k < 5 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}BENCANA", {"style": "Label", "pos": (5, 290, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}BERKAH", {"style": "Label", "pos": (5, 790, 1175), "raw": True})]
    FIX = {"Penfild": "Penfield", "Cik-syulub!": "Chicxulub!", "senote": "cenote", "kolam-kolam": "Kolam-kolam", "Asteroid": "Asteroid,"}
elif EP == "59":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo59.mp3"
    TIGHT = {"jakarta": 0.3, "lumpuh#2": 0.45, "rahasianya": 0.3, "kasar": 0.3, "nobel#1": 0.22, "beri#2": 0.22, "sendiri": 0.22,
             "ayam#2": 0.22, "satu": 0.22, "nobel#2": 0.25}  # the beats after "lumpuh..." and "Rahasianya?" stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema59.py: skema_nobel (a self-drawn medal card "HADIAH NOBEL KEDOKTERAN 1929"), skema_beras (a rice grain in
    # section, the bran layer lights up as "VITAMIN B1", then is polished away), skema_versus (nasi putih vs nasi merah, VS)
    SHOTS = [
        (0, "ayam#1", "clips/11626.mp4", 2, "v", False, {"zoom": "punch", "pos": 0.5, "grade": "pop"}),
        ("ayam#1", "dan", "clips/190144.mp4", 27, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "pop", "tag": "ilustrasi"}),
        ("dan", "di#2", "clips/skema_nobel.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("di#2", "memburu", "img/1033489.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.55, "grade": "sepia", "tag": "Jakarta, kini"}),
        ("memburu", "tibatiba", "clips/86260.mp4", 1, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "aged", "tag": "ilustrasi"}),
        ("tibatiba", "lalu", "clips/147982.mp4", 1, "v", False, {"zoom": 0.05, "pos": 0.35, "grade": "ash", "tag": "ilustrasi"}),
        ("lalu", "rahasianya", "clips/105228.mp4", 0.5, "v", False, {"zoom": 0.06, "pos": 0.62, "grade": "pop", "tag": "ilustrasi"}),
        ("rahasianya", "untuk", "img/1583098.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("untuk", "makanannya", "clips/205365.mp4", 0.3, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "base", "tag": "ilustrasi"}),
        ("makanannya", "yang", "img/4264846.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.3, "grade": "warm"}),
        ("yang", "tahun", "clips/skema_beras.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tahun", "kamu", "clips/skema_nobel.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kamu", "end", "clips/skema_versus.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "ayam#1", f"{{\\fs120}}{Y}NASI PUTIH"),
        ("ayam#1", "dan", f"{WT}BIKIN\\N{Y}AYAM\\NLUMPUH"),
        ("dan", "di#2", f"{WT}BERUJUNG\\N{Y}HADIAH\\NNOBEL!"),
        ("di#2", "memburu", f"{{\\fs110}}{Y}BATAVIA\\N{{\\fs50}}{WT}kini Jakarta · dokter Christiaan Eijkman"),
        ("memburu", "tibatiba", f"{WT}MEMBURU\\N{Y}KUMAN\\NBERI-BERI"),
        ("tibatiba", "lalu", f"{WT}AYAM LAB\\N{Y}LUMPUH..."),
        ("lalu", "rahasianya", f"{WT}LALU\\N{Y}SEMBUH\\NSENDIRI?!"),
        ("rahasianya", "juru", f"{{\\fs110}}{Y}RAHASIANYA?"),
        ("juru", "menolak", f"{WT}JURU MASAK\\N{Y}BARU"),
        ("menolak", "makanannya", f"{WT}MENOLAK MEMBERI\\N{Y}NASI TENTARA\\N{WT}UNTUK AYAM"),
        ("makanannya", "yang", f"{WT}DIGANTI\\N{Y}BERAS KASAR"),
        ("yang", "tahun", f"{WT}KULIT ARI =\\N{Y}VITAMIN B1"),
        ("tahun", "kamu", f"{{\\fs150}}{Y}1929"),
        ("kamu", "end", f"{WT}KAMU\\N{Y}TIM MANA?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(6):
        a, b = f"kamu+{k * 0.45:.2f}", f"kamu+{(k + 1) * 0.45:.2f}" if k < 5 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}NASI PUTIH", {"style": "Label", "pos": (5, 280, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}NASI MERAH", {"style": "Label", "pos": (5, 800, 1175), "raw": True})]
    FIX = {"Kristian": "Christiaan", "Aikman": "Eijkman"}
elif EP == "60":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo60.mp3"
    TIGHT = {"penyakit": 0.45, "inggris": 0.5, "dipuja": 0.35, "menderita": 0.22, "tahun#1": 0.2, "pukulan": 0.22, "dewa": 0.22,
             "puluh#3": 0.15, "pupuk": 0.25, "berdesakan": 0.15}  # the beats before "bahkan" and "untuk dijadikan pupuk" stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema60.py: karnak60.mp4 (video 37997 without its letterbox), skema_hitung (131 small cat-skull icons, 81 of
    # them turn red), skema_peta (Natural Earth, a dashed line Beni Hasan -> Liverpool, "1890", "180.000 mumi kucing")
    SHOTS = [
        (0, "ternyata", "img/5401885.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "patung kucing Mesir kuno"}),
        ("ternyata", "ilmuwan", "img/2072339.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "cold", "tag": "ilustrasi"}),
        ("ilmuwan", "seratus", "clips/karnak60.mp4", 0.3, "v", False, {"zoom": 0.05, "pos": 0.4, "grade": "warm", "tag": "Mesir, kini"}),
        ("seratus", "bahkan", "clips/skema_hitung.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("bahkan", "mereka", "img/3503184.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.45, "grade": "ash", "tag": "ilustrasi"}),
        ("mereka", "lalu", "img/3041236.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.6, "grade": "dim", "tag": "ilustrasi"}),
        ("lalu", "tahun#2", "img/5401858.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "warm", "tag": "patung kucing Mesir kuno"}),
        ("tahun#2", "untuk#2", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("untuk#2", "menurutmu", "img/6135606.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.6, "grade": "sepia", "tag": "ilustrasi"}),
        ("menurutmu", "end", "img/5401885.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "dusk", "tag": "patung kucing Mesir kuno"}),
    ]
    LAB_ON, LAB_OFF = "{\\3c&H00E1FF&\\c&H141414&}", "{\\3c&H20401E0A&\\c&HFFFFFF&}"
    TITLES = [
        (0, "ternyata", f"{WT}KUCING SUCI\\N{Y}MESIR KUNO"),
        ("ternyata", "ilmuwan", f"{WT}TERNYATA\\N{Y}HIDUP\\NMENDERITA"),
        ("ilmuwan", "seratus", f"{WT}ILMUWAN\\N{Y}MEMERIKSA..."),
        ("seratus", "berusia", f"{{\\fs150}}{Y}131{{\\fs92}}{WT}\\NTENGKORAK\\NKUCING MUMI"),
        ("berusia", "lebih#2", f"{WT}BERUSIA\\N{{\\fs130}}{Y}2.000+{{\\fs92}}{WT}\\NTAHUN"),
        ("lebih#2", "bahkan", f"{{\\fs150}}{Y}62%{{\\fs92}}{WT}\\NBEKAS PENYAKIT"),
        ("bahkan", "mereka", f"{WT}BAHKAN\\N{Y}BEKAS\\NPUKULAN"),
        ("mereka", "lalu", f"{WT}DIDUGA\\N{Y}DIKURUNG\\NBERDESAKAN"),
        ("lalu", "tahun#2", f"{WT}DIJADIKAN\\N{Y}MUMI\\NPERSEMBAHAN"),
        ("tahun#2", "seratus#2", f"{{\\fs150}}{Y}1890"),
        ("seratus#2", "untuk#2", f"{{\\fs120}}{Y}180.000\\N{{\\fs80}}{WT}MUMI KUCING"),
        ("untuk#2", "menurutmu", f"{WT}...DIJADIKAN\\N{{\\fs150}}{Y}PUPUK"),
        ("menurutmu", "end", f"{WT}MENURUTMU?\\N{{\\fs58}}{WT}@titikheran"),
    ]
    for k in range(8):
        a, b = f"menurutmu+{k * 0.5:.2f}", f"menurutmu+{(k + 1) * 0.5:.2f}" if k < 7 else "end"
        on = k % 2 == 0
        TITLES += [(a, b, f"{LAB_ON if on else LAB_OFF}DIPUJA", {"style": "Label", "pos": (5, 270, 1175), "raw": True}),
                   (a, b, f"{LAB_OFF if on else LAB_ON}DIMANFAATKAN", {"style": "Label", "pos": (5, 760, 1175), "raw": True})]
    FIX = {}
elif EP == "61":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo61.mp3"
    TIGHT = {"perang": 0.3, "disentri": 0.3, "duluan": 0.3, "tempe#4": 0.3, "tidak": 0.3}  # the beats after "lemah..." and "bisa..." stay
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema61.py: skema_jamur (soybeans wrapped by white mould threads that knit into a tempe block),
    # skema_kesimpulan (an old paper card with van Veen's conclusion, marked as a summary), skema_unesco (a calendar card
    # "1-3 DESEMBER 2026" over the fried-tempe photo and a pulsing "?" stamp, no UNESCO logo)
    SHOTS = [
        (0, "lemah", "img/5966113.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop"}),
        ("lemah", "padahal", "img/4930032.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "warm"}),
        ("padahal", "menyelamatkan", "img/1343291.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.42, "grade": "pop"}),
        ("menyelamatkan", "saat", "img/3460021.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "aged", "tag": "ilustrasi"}),
        ("saat", "tawanan#2", "img/3779159.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.42, "grade": "sepia", "tag": "Jawa, kini"}),
        ("tawanan#2", "kedelai#1", "clips/20465.mp4", 0.5, "v", False, {"zoom": 0.06, "pos": 0.6, "grade": "ash", "tag": "ilustrasi"}),
        ("kedelai#1", "tapi", "img/2039641.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("tapi", "jamurnya", "img/4930032.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.6, "grade": "pop"}),
        ("jamurnya", "ilmuwan", "clips/skema_jamur.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ilmuwan", "banyak", "clips/141636.mp4", 1, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "sepia", "tag": "ilustrasi"}),
        ("banyak", "awal", "clips/skema_kesimpulan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("awal", "yunesko", "img/3298694.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.4, "grade": "pop", "tag": "ilustrasi: tempe di luar negeri"}),
        ("yunesko", "follow", "clips/skema_unesco.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "img/4930032.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "warm"}),
    ]
    TITLES = [
        (0, "padahal", f"{WT}MENTAL TEMPE\\N{{\\fs130}}{Y}= LEMAH?"),
        ("padahal", "tawanan#1", f"{WT}TEMPE PERNAH\\N{Y}SELAMATKAN\\NNYAWA"),
        ("tawanan#1", "saat", f"{{\\fs120}}{Y}TAWANAN\\NPERANG!"),
        ("saat", "tawanan#2", f"{{\\fs120}}{Y}1942–1945\\N{{\\fs60}}{WT}JEPANG MENDUDUKI JAWA"),
        ("tawanan#2", "terkapar", f"{WT}TAWANAN\\N{Y}BELANDA\\N& INGGRIS"),
        ("terkapar", "kedelai#1", f"{WT}TERKAPAR\\N{{\\fs130}}{Y}DISENTRI"),
        ("kedelai#1", "tak", f"{WT}KEDELAI\\N{Y}REBUS?"),
        ("tak", "tapi", f"{WT}TAK BISA\\N{{\\fs130}}{Y}DICERNA"),
        ("tapi", "jamurnya", f"{WT}TAPI\\N{{\\fs130}}{Y}TEMPE BISA!"),
        ("jamurnya", "ilmuwan", f"{WT}JAMUR\\N{Y}\"MENCERNA\"\\N{WT}KEDELAI DULUAN"),
        ("ilmuwan", "banyak", f"{WT}ILMUWAN\\N{Y}IKUT DITAWAN\\N{WT}MENYIMPULKAN..."),
        ("banyak", "awal", f"{WT}BANYAK YANG\\N{Y}SELAMAT\\NBERKAT TEMPE"),
        ("awal", "yunesko", f"{WT}AWAL\\N{{\\fs130}}{Y}DESEMBER"),
        ("yunesko", "tempe#5", f"{{\\fs120}}{Y}UNESCO\\N{{\\fs92}}{WT}MEMUTUSKAN..."),
        ("tempe#5", "follow", f"{WT}TEMPE:\\N{Y}WARISAN\\NDUNIA?"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Yunesko": "UNESCO", "Yunesko,": "UNESCO,"}
elif EP == "62":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo62.mp3"
    TIGHT = {"mereka#2": 0.3, "sinabar#1": 0.3, "merkuri": 0.3, "senote#1": 0.3, "lipat": 0.3, "runtuh": 0.3}  # "sendiri..." and "tahun..." keep their beat
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema62.py: skema_inti (a Lago Coba sediment core, mercury bars climbing from 0,02 to 2,3 ug/g, ">100X",
    # snail and algae icons fading), skema_waktu (a 0-900 M timeline, a red band 535-810 M "CENOTE XCACH")
    SHOTS = [
        (0, "meracuni", "clips/122329.mp4", 1, "v", False, {"zoom": "punch", "pos": 0.45, "grade": "pop", "tag": "Tulum, kini"}),
        ("meracuni", "garagara", "img/2299636.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base", "tag": "cenote, ilustrasi"}),
        ("garagara", "kuil", "img/2924891.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.3, "grade": "pop", "tag": "ilustrasi"}),
        ("kuil", "bahkan", "img/1649598.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "warm", "tag": "Palenque, kini"}),
        ("bahkan", "dari", "img/4909318.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "warm", "tag": "Uxmal, kini"}),
        ("dari", "sinabar#2", "img/2924891.jpg", 0, "f", False, {"zoom": 0.12, "pos": 0.75, "grade": "pop", "tag": "ilustrasi"}),
        ("sinabar#2", "hujan", "img/7259959.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "cold", "tag": "ilustrasi: merkuri"}),
        ("hujan", "danau#1", "clips/181916.mp4", 0.5, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "cold", "tag": "ilustrasi"}),
        ("danau#1", "senote#1", "img/3602207.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.55, "grade": "base", "tag": "laguna Yukatan, ilustrasi"}),
        ("senote#1", "lumpur", "img/10225212.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "base", "tag": "cenote, ilustrasi"}),
        ("lumpur", "di#1", "clips/skema_inti.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("di#1", "sampai", "clips/skema_waktu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("sampai", "follow", "clips/35423.mp4", 1, "v", False, {"zoom": 0.05, "pos": 0.6, "grade": "dusk", "tag": "Tikal, kini"}),
        ("follow", "end", "img/853048.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "dusk", "tag": "Palenque, kini"}),
    ]
    TITLES = [
        (0, "meracuni", f"{WT}SUKU MAYA\\N{{\\fs130}}{Y}TERNYATA..."),
        ("meracuni", "garagara", f"{WT}MERACUNI\\N{Y}AIR\\NSENDIRI!"),
        ("garagara", "kuil", f"{WT}GARA-GARA\\N{Y}WARNA\\NKESAYANGAN"),
        ("kuil", "bahkan", f"{WT}KUIL\\N{Y}PATUNG"),
        ("bahkan", "dari", f"{WT}BAHKAN JENAZAH\\N{Y}DILUMURI\\NMERAH"),
        ("dari", "masalahnya", f"{{\\fs130}}{Y}SINABAR\\N{{\\fs60}}{WT}batu merah menyala"),
        ("masalahnya", "sinabar#2", f"{{\\fs120}}{Y}MASALAHNYA..."),
        ("sinabar#2", "hujan", f"{WT}SINABAR =\\N{Y}BIJIH\\NMERKURI"),
        ("hujan", "danau#1", f"{{\\fs130}}{Y}HUJAN\\N{{\\fs92}}{WT}MENYAPUNYA..."),
        ("danau#1", "lumpur", f"{WT}KE DANAU\\N{Y}& CENOTE"),
        ("lumpur", "merkurinya", f"{WT}LUMPUR DANAU\\N{Y}DITELITI"),
        ("merkurinya", "di#1", f"{WT}MERKURI\\N{{\\fs150}}{Y}>100X\\N{{\\fs80}}{WT}LIPAT!"),
        ("di#1", "hampir", f"{WT}DI SATU\\N{Y}CENOTE..."),
        ("hampir", "sampai", f"{WT}HAMPIR\\N{{\\fs150}}{Y}300\\N{{\\fs92}}{WT}TAHUN"),
        ("sampai", "follow", f"{WT}SAMPAI KEJAYAAN\\N{Y}MAYA\\NRUNTUH"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"se-no-te.": "cenote.", "se-no-te,": "cenote,", "se-no-te": "cenote"}
elif EP == "63":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo63cut.wav"  # prep63.py drops "bahkan" and the sentence-opening "Tapi" (the take ran 35,2 s)
    TIGHT = {"bicara#1": 0.3, "mencatatnya": 0.3, "menit": 0.4, "kerja": 0.25, "manusia#1": 0.25, "bicara#2": 0.25,
             "harimau": 0.25, "anaknya": 0.25, "lalu": 0.25, "diam#1": 0.18, "berteriak": 0.18}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema63.py: skema_catatan (an old paper card "Batavia, ±1631" with the Malays' story as Bontius noted it),
    # skema_homo (a Latin name card "Homo troglodytes · Linnaeus, 1758" over an orangutan face, HOMO = GENUS MANUSIA),
    # skema_jam (a circular timer from "PREDATOR PERGI" past "±7 MENIT rata-rata" to "20 MENIT" over the mother and baby)
    SHOTS = [
        (0, "bisa#1", "img/7760085.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.35, "grade": "pop"}),
        ("bisa#1", "tapi", "img/3508417.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.7, "grade": "pop"}),
        ("tapi", "supaya", "img/5914224.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.7, "grade": "warm"}),
        ("supaya", "dokter", "img/5795183.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.3, "grade": "warm"}),
        ("dokter", "batavia", "img/1033489.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "sepia", "tag": "Kota Tua Jakarta, kini"}),
        ("batavia", "lineus", "clips/skema_catatan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("lineus", "benarkah", "clips/skema_homo.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("benarkah", "di#2", "img/6814771.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base"}),
        ("di#2", "peneliti", "clips/180691.mp4", 1, "v", False, {"zoom": 0.05, "pos": 0.55, "grade": "forest", "tag": "ilustrasi"}),
        ("peneliti", "harimau", "img/2030341.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "base", "tag": "ilustrasi: kain loreng"}),
        ("harimau", "seekor", "img/7844188.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "base", "tag": "harimau Sumatra, ilustrasi"}),
        ("seekor", "baru", "clips/skema_jam.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("baru", "anaknya", "img/3985939.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.45, "grade": "forest", "tag": "ilustrasi"}),
        ("anaknya", "kemampuan", "img/3534153.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("kemampuan", "membicarakan", "img/22054.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "warm"}),
        ("membicarakan", "follow", "img/571462.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm"}),
        ("follow", "end", "img/449561.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "warm"}),
    ]
    TITLES = [
        (0, "bisa#1", f"{WT}ORANGUTAN\\N{{\\fs130}}{Y}TERNYATA..."),
        ("bisa#1", "tapi", f"{{\\fs130}}{Y}BISA\\NBICARA?"),
        ("tapi", "supaya", f"{WT}TAPI\\N{{\\fs130}}{Y}SENGAJA\\NDIAM"),
        ("supaya", "dokter", f"{WT}SUPAYA TIDAK\\N{Y}DISURUH\\NKERJA!"),
        ("dokter", "lineus", f"{WT}DICATAT DI\\N{{\\fs130}}{Y}BATAVIA"),
        ("lineus", "benarkah", f"{WT}LINNAEUS:\\N{Y}GOLONGAN\\NMANUSIA!"),
        ("benarkah", "di#2", f"{WT}BENARKAH\\N{Y}BISA\\N\"BICARA\"?"),
        ("di#2", "peneliti", f"{WT}HUTAN\\N{Y}KETAMBE\\N{{\\fs70}}{WT}ACEH"),
        ("peneliti", "seekor", f"{WT}PENELITI\\N{Y}MENYAMAR JADI\\N\"HARIMAU\""),
        ("seekor", "baru", f"{WT}INDUK\\N{{\\fs130}}{Y}DIAM..."),
        ("baru", "seolah", f"{WT}BARU\\N{{\\fs130}}{Y}BERTERIAK!"),
        ("seolah", "kemampuan", f"{WT}SEOLAH\\N{Y}MEMBERI TAHU\\NANAKNYA"),
        ("kemampuan", "membicarakan", f"{WT}DULU DIKIRA\\N{Y}CUMA\\NMANUSIA"),
        ("membicarakan", "follow", f"{{\\fs84}}{Y}\"MEMBICARAKAN\"\\N{{\\fs110}}{WT}MASA LALU!"),
        ("membicarakan", "follow", "Science Advances, 2018", {"style": "Label", "pos": (5, 540, 1120)}),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Li-ne-us": "Linnaeus"}
elif EP == "64":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo64.mp3"
    TIGHT = {"terjadi": 0.45, "bintang": 0.4, "berdoa": 0.35, "kiamat#2": 0.45, "komet": 0.35, "pasir": 0.35, "sama": 0.35}  # natural speed: keep the beats
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema64.py: skema_tanggal (an old newspaper card "13 NOVEMBER 1833 · AMERIKA UTARA" over meteors),
    # skema_orbit (the Sun, Earth's orbit and the 33-year orbit of comet 55P/Tempel-Tuttle with its dust trail; Earth lights up
    # where it crosses the trail, at NOVEMBER), skema_kecepatan (a meteor streak, "71 KM/DETIK" and a Jakarta-Surabaya line, ±10 s)
    SHOTS = [
        (0, "ternyata#1", "img/3601198.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "base"}),
        ("ternyata#1", "hampir", "img/10156068.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base"}),
        ("hampir", "langit", "clips/skema_tanggal.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("langit", "puluhan", "img/3603454.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base", "tag": "ilustrasi: meteor masa kini"}),
        ("puluhan", "banyak#1", "img/3601198.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.8, "grade": "base", "tag": "ilustrasi: meteor masa kini"}),
        ("banyak#1", "yakin", "img/1868418.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.55, "grade": "dusk", "tag": "ilustrasi"}),
        ("yakin", "ternyata#2", "img/5210922.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base", "tag": "ilustrasi"}),
        ("ternyata#2", "dilewati", "clips/45636.mp4", 2, "v", False, {"zoom": 0.05, "pos": 0.43, "grade": "base", "tag": "ilustrasi: komet NEOWISE"}),
        ("dilewati", "banyak#2", "clips/skema_orbit.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("banyak#2", "tapi", "img/1846729.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "base", "tag": "ilustrasi: butir pasir"}),
        ("tapi", "debu#2", "clips/skema_kecepatan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("debu#2", "follow", "clips/14955.mp4", 1, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "img/5416865.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.4, "grade": "dusk", "tag": "ilustrasi: komet NEOWISE"}),
    ]
    TITLES = [
        (0, "ternyata#1", f"{WT}KIAMAT\\N{{\\fs130}}{Y}13 NOVEMBER"),
        ("ternyata#1", "hampir", f"{WT}TERNYATA PERNAH\\N{{\\fs130}}{Y}\"TERJADI\"?"),
        ("hampir", "langit", f"{WT}HAMPIR\\N{{\\fs130}}{Y}200 TAHUN\\N{{\\fs92}}{WT}LALU"),
        ("langit", "puluhan", f"{WT}LANGIT\\N{Y}HUJAN\\NBINTANG"),
        ("puluhan", "banyak#1", f"{{\\fs120}}{Y}PULUHAN RIBU\\N{{\\fs92}}{WT}METEOR / JAM!"),
        ("puluhan", "banyak#1", "perkiraan 50.000–150.000+ per jam", {"style": "Label", "pos": (5, 540, 1120)}),
        ("banyak#1", "yakin", f"{WT}BANYAK YANG\\N{Y}BERLUTUT\\NBERDOA"),
        ("yakin", "ternyata#2", f"{WT}YAKIN\\N{{\\fs130}}{Y}KIAMAT!"),
        ("ternyata#2", "dilewati", f"{WT}TERNYATA...\\N{{\\fs130}}{Y}DEBU\\NKOMET"),
        ("dilewati", "banyak#2", f"{WT}DILEWATI BUMI\\N{Y}TIAP\\NNOVEMBER"),
        ("banyak#2", "tapi", f"{WT}BANYAK BUTIRNYA\\N{Y}SEBESAR\\NPASIR"),
        ("tapi", "debu#2", f"{WT}MELESAT\\N{{\\fs130}}{Y}71 KM\\N{{\\fs92}}{WT}PER DETIK!"),
        ("debu#2", "melintas", f"{WT}DEBU\\N{{\\fs130}}{Y}YANG SAMA..."),
        ("melintas", "follow", f"{WT}MELINTAS LAGI\\N{{\\fs130}}{Y}MINGGU\\NINI"),
        ("melintas", "follow", "hujan meteor Leonid · 6–30 Nov · kini ±3–15/jam", {"style": "Label", "pos": (5, 540, 1120)}),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {}
elif EP == "65":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo65.mp3"
    TIGHT = {"ekor": 0.42, "lihat": 0.4}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema65.py: skema_catatan (an old paper card "CATATAN MARCO POLO · SUMATRA, ±1292": HAMPIR SEBESAR GAJAH,
    # BULU SEPERTI KERBAU and, on "cula", 1 CULA DI DAHI tick on), skema_cula (a Sumatran rhino head in profile, line drawing
    # with hair strokes, a big front horn and a small back horn labelled, over a dark blurred rhino photo)
    SHOTS = [
        (0, "ditemukan", "img/1932128.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "cold"}),
        ("ditemukan", "tapi#1", "clips/366983.mp4", 2, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "forest", "tag": "Sumatra"}),
        ("tapi#1", "marco", "img/1370898.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.62, "grade": "cold"}),
        ("marco", "hampir", "img/9294935.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.5, "grade": "sepia", "tag": "Venesia, kini"}),
        ("hampir", "bulunya", "img/1822636.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base"}),
        ("bulunya", "satu", "img/1807517.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base"}),
        ("satu", "katanya", "clips/skema_catatan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("katanya", "sama", "img/3602696.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.42, "grade": "forest", "tag": "ilustrasi"}),
        ("sama", "jadi", "img/1778961.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.55, "grade": "base"}),
        ("jadi", "badak#1", "img/4418777d.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.45, "grade": "base"}),
        ("badak#1", "badak#2", "img/4418777.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "base", "tag": "ilustrasi: badak India"}),
        ("badak#2", "kini", "clips/skema_cula.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kini", "tapi#2", "img/6885402.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "ash", "tag": "ilustrasi: badak India"}),
        ("tapi#2", "follow", "img/3798786.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.6, "grade": "warm", "tag": "ilustrasi: badak India"}),
        ("follow", "end", "img/9558888.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
    ]
    TITLES = [
        (0, "ditemukan", f"{{\\fs130}}{Y}UNICORN\\N{{\\fs92}}{WT}TERNYATA..."),
        ("ditemukan", "tapi#1", f"{WT}\"DITEMUKAN\" DI\\N{{\\fs130}}{Y}SUMATRA?!"),
        ("tapi#1", "marco", f"{WT}WUJUD ASLINYA\\N{{\\fs108}}{Y}MENGECEWAKAN!"),
        ("marco", "hampir", f"{WT}CATATAN\\N{{\\fs120}}{Y}MARCO POLO"),
        ("hampir", "bulunya", f"{WT}HAMPIR SEBESAR\\N{{\\fs130}}{Y}GAJAH"),
        ("bulunya", "satu", f"{WT}BULU SEPERTI\\N{{\\fs130}}{Y}KERBAU"),
        ("satu", "katanya", f"{{\\fs130}}{Y}1 CULA\\N{{\\fs92}}{WT}DI DAHI"),
        ("katanya", "suka", f"{WT}KATANYA\\N{{\\fs150}}{Y}JELEK!"),
        ("suka", "sama", f"{WT}SUKA\\N{{\\fs130}}{Y}LUMPUR"),
        ("sama", "jadi", f"{WT}TIDAK MIRIP\\N{{\\fs130}}{Y}DONGENG!"),
        ("jadi", "para", f"{WT}JADI, APA YANG\\N{{\\fs130}}{Y}IA LIHAT?"),
        ("para", "badak#1", f"{WT}PARA AHLI\\N{{\\fs130}}{Y}YAKIN..."),
        ("badak#1", "badak#2", f"{{\\fs130}}{Y}BADAK\\NSUMATRA!"),
        ("badak#2", "kini", f"{WT}BADAK PALING\\N{{\\fs130}}{Y}BERBULU"),
        ("kini", "tapi#2", f"{WT}KINI TINGGAL\\N{{\\fs130}}{Y}PULUHAN\\NEKOR"),
        ("kini", "tapi#2", "perkiraan IUCN: 34–47 ekor di alam", {"style": "Label", "pos": (5, 540, 1120)}),
        ("tapi#2", "dua#1", f"{WT}TAPI\\N{{\\fs130}}{Y}TAHUN INI..."),
        ("dua#1", "follow", f"{{\\fs130}}{Y}2 INDUK\\NHAMIL!"),
        ("dua#1", "follow", "Ratu & Delilah · Way Kambas · Okt 2026", {"style": "Label", "pos": (5, 540, 1120)}),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Yunikorn": "Unicorn"}
elif EP == "66":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo66cut.wav"  # prep66.py drops "dan", "prajurit", "pantai" and "itu" at quiet joints (the take ran 34,9 s)
    TIGHT = {"turki": 0.42, "raksasa": 0.4, "ajaks#3": 0.4, "meter": 0.4}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema66.py: skema_desa (a hill cut by the sea in cross-section, over the dusk Dardanelles photo, little huts and
    # "DESA PURBA? · 2011"), skema_penampang (the same section opened up: stone rows, a green clay cap, a carried-in black fill,
    # a red stamp "TUMULUS"), skema_peta (a not-to-scale sketch: the strait, TROYA inland, the mound on the shore ±10 km away,
    # Rhoiteion), skema_raksasa (a 1,7 m person beside a 5 m skeleton silhouette with a ruler, "11 HASTA ≈ 5 METER")
    SHOTS = [
        (0, "diduga", "img/6665057.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "warm"}),
        ("diduga", "konon", "img/112286.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base", "tag": "Çanakkale, Turki"}),
        ("konon", "ajaks#1", "clips/201766.mp4", 2, "v", False, {"zoom": 0.05, "pos": 0.55, "grade": "night", "tag": "ilustrasi"}),
        ("ajaks#1", "setelah", "img/7781532.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.6, "grade": "warm", "tag": "ilustrasi"}),
        ("setelah", "namanya", "img/1400696.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.55, "grade": "warm", "tag": "patung Achilles, Corfu"}),
        ("namanya", "bukit", "img/1866738.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base", "tag": "ilustrasi"}),
        ("bukit", "ombak", "clips/skema_desa.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ombak", "ternyata", "clips/44973.mp4", 3, "v", False, {"zoom": 0.05, "pos": 0.35, "grade": "cold", "tag": "ilustrasi"}),
        ("ternyata", "dekat", "clips/skema_penampang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dekat", "penulis", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema, tidak berskala"}),
        ("penulis", "laut", "img/6062044.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.55, "grade": "sepia", "tag": "lukisan Perang Troya, Achilleion"}),
        ("laut", "kerangkanya", "clips/201766.mp4", 9, "v", False, {"zoom": 0.05, "pos": 0.4, "grade": "night", "tag": "ilustrasi"}),
        ("kerangkanya", "ahli", "clips/skema_raksasa.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ahli", "fosil", "img/1213775.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.42, "grade": "base", "tag": "ilustrasi: kerangka mamut"}),
        ("fosil", "follow", "img/241964.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "ilustrasi: kerangka mamut"}),
        ("follow", "end", "img/607574.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "warm", "tag": "Çanakkale, Turki"}),
    ]
    TITLES = [
        (0, "diduga", f"{WT}MAKAM PAHLAWAN\\N{{\\fs120}}{Y}PERANG\\NTROYA"),
        ("diduga", "konon", f"{WT}DIDUGA DITEMUKAN\\N{{\\fs120}}{Y}DI PANTAI\\NTURKI"),
        ("konon", "ajaks#1", f"{WT}KONON...\\N{{\\fs130}}{Y}RAKSASA?!"),
        ("ajaks#1", "setelah", f"{{\\fs170}}{Y}AJAX"),
        ("setelah", "namanya", f"{WT}TERKUAT SETELAH\\N{{\\fs120}}{Y}ACHILLES"),
        ("namanya", "bukit", f"{WT}JADI NAMA KLUB\\N{{\\fs110}}{Y}AJAX\\NAMSTERDAM"),
        ("bukit", "ombak", f"{WT}DULU DIKIRA\\N{{\\fs120}}{Y}DESA PURBA"),
        ("ombak", "lalu", f"{WT}OMBAK\\N{{\\fs130}}{Y}MENGIKIS"),
        ("lalu", "ternyata", f"{WT}DIGALI\\N{{\\fs130}}{Y}OKT 2024"),
        ("ternyata", "dekat", f"{WT}TERNYATA\\N{{\\fs110}}{Y}GUNDUKAN\\NBUATAN MANUSIA!"),
        ("dekat", "penulis", f"{WT}DEKAT LOKASI\\N{{\\fs110}}{Y}CATATAN\\NKUNO"),
        ("penulis", "laut", f"{WT}PENULIS KUNO\\N{{\\fs120}}{Y}BERCERITA..."),
        ("laut", "kerangkanya", f"{WT}LAUT MEMBONGKAR\\N{{\\fs110}}{Y}MAKAM AJAX"),
        ("kerangkanya", "ahli", f"{WT}KERANGKANYA\\N{{\\fs150}}{Y}5 METER?!"),
        ("ahli", "fosil", f"{WT}AHLI\\N{{\\fs130}}{Y}MENDUGA..."),
        ("fosil", "follow", f"{WT}FOSIL\\N{{\\fs130}}{Y}GAJAH\\NPURBA!"),
        ("fosil", "follow", "dugaan Adrienne Mayor, sejarawan sains", {"style": "Label", "pos": (5, 540, 1120)}),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Ajaks,": "Ajax,", "Ajaks": "Ajax", "Ajaks...": "Ajax...", "Akiles...": "Achilles..."}
elif EP == "67":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo67.mp3"  # one v4 take, 30,7 s: no cuts, only TIGHT
    TIGHT = {"kabar": 0.42, "baikbaik": 0.36, "bisa": 0.36, "jakarta": 0.3, "amerika": 0.36, "lalu#2": 0.42}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema67.py: skema_call (a video-call mock-up: a dark "IShowSpeed · LIVE" tile with a plain avatar, an Obama
    # tile from the official portrait, the bubble "Apa kabar?" and then "Baik-baik!" from Obama, pill "16 Nov 2026"),
    # skema_pidato (a stage spotlight and a mic; two quote cards from the 12 Nov Streamer Awards speech, "Terima kasih banyak
    # semuanya." and "Aku cinta kalian semuanya."), skema_unesco (the 10 official languages of the UNESCO General Conference
    # listed one by one, Indonesian last as no. 10 in yellow, pill "disetujui bulat · 20 Nov 2023")
    SHOTS = [
        (0, "apa", "img/1199638.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.08, "grade": "warm", "tag": "Barack Obama · foto arsip"}),
        ("apa", "dan#1", "img/1129156.jpg", 0, "f", False, {"zoom": 0.06, "pos": 0.5, "top": 0.45, "grade": "base", "tag": "Barack Obama · foto arsip"}),
        ("dan#1", "kok", "clips/skema_call.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema, bukan tangkapan layar"}),
        ("kok", "obama#3", "img/1166062.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "top": 0.45, "grade": "warm", "tag": "Barack Obama · foto arsip"}),
        ("obama#3", "jajan", "clips/163786.mp4", 3, "v", False, {"zoom": 0.05, "pos": 0.55, "grade": "base", "tag": "Jakarta kini"}),
        ("jajan", "dan#2", "img/2377229.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "warm", "tag": "ilustrasi"}),
        ("dan#2", "spid#2", "img/10168637.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.62, "grade": "warm", "tag": "ilustrasi"}),
        ("spid#2", "film", "clips/201676.mp4", 2, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "base", "tag": "ilustrasi"}),
        ("film", "minggu", "img/2757815.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "base", "tag": "ilustrasi"}),
        ("minggu", "juga", "img/8676528.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("juga", "dan#3", "clips/skema_pidato.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dan#3", "bahasa#3", "clips/24671.mp4", 2, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "base"}),
        ("bahasa#3", "follow", "clips/skema_unesco.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "clips/163786.mp4", 14, "v", False, {"zoom": "pull", "pos": 0.5, "grade": "morning", "tag": "Jakarta"}),
    ]
    TITLES = [
        (0, "apa", f"{{\\fs120}}{Y}IShowSpeed\\N{{\\fs92}}{WT}NYAPA OBAMA..."),
        ("apa", "dan#1", f"{{\\fs150}}{Y}\"APA\\NKABAR?\""),
        ("dan#1", "bahasa#1", f"{WT}OBAMA\\N{{\\fs120}}{Y}TERNYATA\\NJAWAB..."),
        ("bahasa#1", "kok", f"{WT}PAKAI\\N{{\\fs110}}{Y}BAHASA\\NINDONESIA!"),
        ("kok", "obama#3", f"{{\\fs160}}{Y}KOK\\NBISA?"),
        ("obama#3", "jajan", f"{WT}OBAMA KECIL\\N{{\\fs120}}{Y}4 TAHUN\\NDI JAKARTA"),
        ("obama#3", "jajan", "1967–1971 · Menteng Dalam", {"style": "Label", "pos": (5, 540, 1120)}),
        ("jajan", "dan#2", f"{WT}JAJAN\\N{{\\fs150}}{Y}SATE..."),
        ("dan#2", "spid#2", f"{{\\fs150}}{Y}& BAKSO!"),
        ("dan#2", "spid#2", "kenangan Obama · pidato di UI, 2010", {"style": "Label", "pos": (5, 540, 1120)}),
        ("spid#2", "film", f"{WT}KALAU\\N{{\\fs120}}{Y}IShowSpeed?"),
        ("film", "minggu", f"{WT}BELAJAR DARI\\N{{\\fs120}}{Y}FILM\\NINDONESIA"),
        ("film", "minggu", "\"Aku suka nonton film Indonesia.\"", {"style": "Label", "pos": (5, 540, 1120)}),
        ("minggu", "juga", f"{WT}MINGGU LALU\\N{{\\fs110}}{Y}MENANG DI\\NAMERIKA"),
        ("minggu", "juga", "Streamer of the Year · Los Angeles, 12 Nov", {"style": "Label", "pos": (5, 540, 1120)}),
        ("juga", "dan#3", f"{WT}PIDATONYA PAKAI\\N{{\\fs110}}{Y}BAHASA\\NINDONESIA!"),
        ("dan#3", "bahasa#3", f"{WT}TEPAT HARI INI,\\N{{\\fs130}}{Y}3 TAHUN\\NLALU..."),
        ("bahasa#3", "kesepuluh", f"{WT}BAHASA INDONESIA\\N{{\\fs120}}{Y}RESMI JADI..."),
        ("kesepuluh", "follow", f"{{\\fs120}}{Y}BAHASA KE-10\\N{{\\fs80}}{WT}SIDANG UMUM UNESCO!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Spid": "Speed", "Unesko!": "UNESCO!"}
elif EP == "68":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo68cut.wav"  # prep68.py drops the optional "untuk pasukan." and "Masalahnya," at quiet joints (the take ran 34,2 s)
    TIGHT = {"kilometer": 0.42, "gurun": 0.4, "berkeliling": 0.45, "dirahasiakan": 0.45, "bau": 0.45, "baunya": 0.36, "ini#2": 0.4}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema68.py: skema_peta (northern China, the Yellow River loop, a straight yellow road drawn from Xianyang up to
    # Jiuyuan, "700+ KM", the Mu Us sand patch and a red pulse "Huangtuliang, Yulin"), skema_denah (the palace footprint rising
    # out of rippled sand, "±10.000 M²", pills on the rammed-earth base and the kui-pattern tiles), skema_lebar (a road band
    # running into the distance with a "20–60 M" span arrow and little soldiers marching), skema_rute (the same map: the
    # convoy's dashed route Shaqiu -> Jiuyuan, then a cart icon running down the straight road to Xianyang)
    SHOTS = [
        (0, "ternyata", "img/1028104.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "warm", "tag": "Pasukan Terakota, Xi'an"}),
        ("ternyata", "jalan#1", "img/3433932.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.45, "grade": "warm", "tag": "Pasukan Terakota"}),
        ("jalan#1", "dan#1", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema, rute perkiraan"}),
        ("dan#1", "terkubur", "img/7963244.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": "ilustrasi: gurun di China"}),
        ("terkubur", "jalan#2", "clips/skema_denah.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("jalan#2", "dibangun", "clips/skema_lebar.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dibangun", "tapi", "img/2542028.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.55, "grade": "warm", "tag": "Pasukan Terakota, Xi'an"}),
        ("tapi", "dan#2", "img/3806840.jpg", 0, "f", False, {"zoom": 0.07, "pos": 0.62, "grade": "dusk", "tag": "ilustrasi"}),
        ("dan#2", "jenazahnya", "img/4855072.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.6, "grade": "night", "tag": "Pasukan Terakota, Xi'an"}),
        ("jenazahnya", "jadi", "img/2090558.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.4, "grade": "dim", "tag": "Pasukan Terakota, Xi'an"}),
        ("jadi", "untuk", "img/4035638.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "warm", "tag": "ilustrasi"}),
        ("untuk", "lalu#2", "img/2806953.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("lalu#2", "follow", "clips/skema_rute.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema, rute perkiraan"}),
        ("follow", "end", "img/1180910.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "warm", "tag": "Pasukan Terakota, Xi'an"}),
    ]
    TITLES = [
        (0, "ternyata", f"{WT}PASUKAN\\N{{\\fs130}}{Y}TERAKOTA..."),
        ("ternyata", "jalan#1", f"{WT}KAISARNYA\\N{{\\fs110}}{Y}TERNYATA\\NPUNYA..."),
        ("jalan#1", "dan#1", f"{{\\fs120}}{Y}\"JALAN TOL\"\\N{WT}700+ KM!"),
        ("dan#1", "terkubur", f"{{\\fs110}}{Y}\"REST AREA\"-NYA\\N{{\\fs92}}{WT}DIDUGA DITEMUKAN!"),
        ("terkubur", "jalan#2", f"{WT}TERKUBUR\\N{{\\fs120}}{Y}PASIR GURUN"),
        ("jalan#2", "dibangun", f"{WT}LEBARNYA\\N{{\\fs150}}{Y}20–60 M"),
        ("dibangun", "tapi", f"{WT}DIBANGUN\\N{{\\fs130}}{Y}±212 SM"),
        ("dibangun", "tapi", "untuk pasukan · 2.200 tahun lalu", {"style": "Label", "pos": (5, 540, 1120)}),
        ("tapi", "dan#2", f"{WT}KAISAR\\N{{\\fs140}}{Y}WAFAT..."),
        ("tapi", "dan#2", "210 SM · saat berkeliling negeri", {"style": "Label", "pos": (5, 540, 1120)}),
        ("dan#2", "jenazahnya", f"{WT}KEMATIANNYA\\N{{\\fs110}}{Y}DIRAHASIAKAN"),
        ("jenazahnya", "jadi", f"{WT}JENAZAHNYA\\N{{\\fs120}}{Y}MULAI BAU..."),
        ("jadi", "untuk", f"{{\\fs150}}{Y}IKAN\\NASIN!"),
        ("untuk", "lalu#2", f"{WT}UNTUK\\N{{\\fs110}}{Y}MENYAMARKAN\\NBAUNYA"),
        ("untuk", "lalu#2", "menurut catatan sejarah Shiji", {"style": "Label", "pos": (5, 540, 1120)}),
        ("lalu#2", "follow", f"{WT}PULANG LEWAT\\N{{\\fs120}}{Y}JALAN INI!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"lalu,": "lalu.", "jenazahnya": "Jenazahnya"}
elif EP == "70":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo70.mp3"  # one v4 take, 32,8 s (version A of the naskah): no cuts, plain pauses tightened, then a small speed-up
    # the dramatic pauses after "Bumi...", "jantungnya...", "menyembuhkannya..." and "Anehnya..." are kept
    TIGHT = {"bumi": 0.42, "jantungnya": 0.42, "menyembuhkannya": 0.36, "anehnya": 0.45}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema70.py: skema_sakit (Higgsfield H1 Voyager, red glitch bands and scanlines on "sakit"), skema_detak (H3 radio
    # dish at night, a green heartbeat line runs across, a "DATA: —" box blinks red), skema_chip (H4 circuit board with the
    # red chip, small code blocks hop one by one to a healthy chip, pill "2024: KODE DIPINDAH"), skema_kalender (H5 sky dimmed,
    # two calendar sheets 14 NOV 2023 and 14 NOV 2026 drop in side by side, red rings on both 14s)
    SHOTS = [
        (0, "hari#1", "img/67757.jpg", 0, "b", False, {"zoom": "punch", "grade": "warm", "tag": "foto NASA: piringan emas Voyager"}),
        ("hari#1", "tapi", "clips/27770.mp4", 6, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "cold"}),
        ("tapi", "gedung", "clips/skema_sakit.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi"}),
        ("gedung", "masalahnya", "img/H2v.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("masalahnya", "kabar", "clips/skema_detak.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + skema"}),
        ("kabar", "anehnya", "clips/skema_chip.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + skema"}),
        ("anehnya", "follow", "clips/skema_kalender.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "img/H5.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "cold", "tag": "ilustrasi"}),
    ]
    TITLES = [
        (0, "tapi", f"{WT}VOYAGER 1\\N{{\\fs120}}{Y}1 HARI CAHAYA"),
        ("resmi", "hari#1", "benda buatan manusia pertama", {"style": "Label", "pos": (5, 540, 1120)}),
        ("hari#1", "tapi", "18 Nov 2026 · ±25,9 miliar km dari Bumi", {"style": "Label", "pos": (5, 540, 1120)}),
        ("tapi", "gedung", f"{WT}TAPI DIA SEDANG\\N{{\\fs150}}{Y}\"SAKIT\"!"),
        ("gedung", "masalahnya", f"{WT}EMPIRE STATE\\N{{\\fs110}}{Y}MENYALA EMAS"),
        ("gedung", "masalahnya", "17 Nov · untuk Golden Record", {"style": "Label", "pos": (5, 540, 1120)}),
        ("masalahnya", "menangkap", f"{WT}SEJAK\\N{{\\fs150}}{Y}14 NOV..."),
        ("menangkap", "kabar", f"{{\\fs84}}{WT}CUMA \"DETAK JANTUNG\"\\N{{\\fs120}}{Y}TANPA DATA"),
        ("kabar", "memindahkan", f"{WT}NASA PERNAH\\N{{\\fs96}}{Y}MENYEMBUHKANNYA"),
        ("memindahkan", "anehnya", f"{WT}KODENYA DIPINDAH\\N{{\\fs110}}{Y}DARI 24 MILIAR KM"),
        ("anehnya", "sakit#2", f"{{\\fs150}}{Y}ANEHNYA..."),
        ("sakit#2", "follow", f"{WT}SAKIT YANG DULU\\N{{\\fs110}}{Y}JUGA 14 NOV!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Nasa": "NASA"}  # the TTS input spells "Nasa" so v4 does not read it letter by letter; "Voyejer satu" is in NUMS
elif EP == "71":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo71.mp3"  # one v4 take, 30,5 s: no cuts; plain pauses tightened by the defaults
    # the dramatic pauses after "Si...", "sana...", "bantam"..." and "bernama..." are kept
    TIGHT = {"si": 1.0, "sana": 1.0, "bantam#2": 1.0, "bernama": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema71.py: skema_peta (map of Indonesia, a "?" pin pulses on west Java), skema_banten (the same map zooms into
    # west Java, the pin turns red on "Banten"), skema_kamus (Pixabay bantam photo, an old dictionary card slides up:
    # bantam (1749), from Bantam, Java; Bantam = Banten), skema_tinggi (height chart 140-180 cm with a dashed 160 cm line,
    # a tall and a short soldier silhouette, the 147-160 cm band)
    SHOTS = [
        (0, "yu", "clips/52101.mp4", 0.3, "v", False, {"zoom": 0.06, "pos": 0.4, "grade": "pop"}),
        ("yu", "namanya", "clips/52101.mp4", 4.2, "v", False, {"zoom": 0.1, "pos": 0.42, "grade": "pop"}),
        ("namanya", "lebih", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("lebih", "bandar", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("bandar", "konon", "clips/skema_banten.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("konon", "kecil#1", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("kecil#1", "galaknya", "img/H4.jpg", 0, "f", False, {"zoom": 0.06, "pos": 0.5, "tag": "ilustrasi"}),
        ("galaknya", "di#5", "clips/190144.mp4", 7.4, "v", False, {"zoom": 0.08, "pos": 0.5}),
        ("di#5", "lalu#2", "clips/skema_kamus.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("lalu#2", "bahkan", "clips/54875.mp4", 1.0, "v", False, {"zoom": 0.06, "pos": 0.5, "tag": "ilustrasi"}),
        ("bahkan", "pendek", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "tag": "ilustrasi"}),
        ("pendek", "follow", "clips/skema_tinggi.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "img/3894795.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "warm", "tag": "foto: Pantai Anyer, Banten"}),
    ]
    TITLES = [
        (0, "namanya", f"{{\\fs128}}{WT}KELAS BANTAM\\N{{\\fs96}}{Y}TINJU & UFC"),
        ("namanya", "lebih", f"{WT}TERNYATA DARI\\N{{\\fs130}}{Y}INDONESIA?!"),
        ("lebih", "bandar", f"{{\\fs150}}{Y}400+\\N{{\\fs96}}{WT}TAHUN LALU"),
        ("kapal", "bandar", "1596: kapal Belanda pertama tiba", {"style": "Label", "pos": (5, 540, 1120)}),
        ("banten", "konon", f"{WT}BANDAR LADA\\N{{\\fs150}}{Y}BANTEN"),
        ("konon", "kecil#1", f"{{\\fs150}}{Y}KONON..."),
        ("kecil#1", "galaknya", f"{{\\fs140}}{WT}KECIL..."),
        ("galaknya", "di#5", f"{WT}TAPI\\N{{\\fs150}}{Y}GALAK!"),
        ("di#5", "lalu#2", f"{WT}DI INGGRIS\\N{{\\fs130}}{Y}\"BANTAM\""),
        ("lalu#2", "bahkan", f"{WT}1884: KELAS BANTAM\\N{{\\fs110}}{Y}DI TINJU"),
        ("petinju", "bahkan", "kini juga di UFC", {"style": "Label", "pos": (5, 540, 1120)}),
        ("bahkan", "bantam#3", f"{WT}PERANG DUNIA I\\N{{\\fs120}}{Y}1914"),
        ("pasukan", "pendek", "Inggris membentuk pasukan khusus", {"style": "Label", "pos": (5, 540, 1120)}),
        ("bantam#3", "follow", f"{WT}BATALION\\N{{\\fs150}}{Y}BANTAM!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {}  # "Yu Ef Si" (TTS spelling of UFC) and "empat ratus" are in NUMS
elif EP == "91":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo91.mp3"  # one v4 take, 32,8 s (TTS "lima ribu"); plain pauses tightened, the dramatic ones after
    # "dikerahkan...", "jauhnya..." and "menyala..." kept
    TIGHT = {"dikerahkan": 1.0, "jauhnya": 1.0, "menyala": 1.0}
    Y, WT, RD = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}", "{\\c&H3C3CFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    # Higgsfield images generated by Arif from the naskah prompts (91-CS = the invented fire captain, not used): H1 (Rodrigues
    # shore, the police officer seen from behind, face hidden by the telescope), H2 (the engine gallops through a river town
    # under the red sky), H3 (retouched: a fire streak on the hill removed; the captain scratches his helmet on a hilltop),
    # H4 (London Bridge, pedestrians point at the red sky), H4k (H4 cropped on the pointing man), H5 (the captain with a hose
    # nozzle looking up; also the cover). No illustration before 3 s: the hook opens on Anak Krakatau (6001245) and New York
    # (231405). skema91.py: skema_peta (sound rings from Krakatau to Rodrigues), skema_abu (ash belt around the globe)
    SHOTS = [
        (0, "pemadam", "img/6001245.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.42, "grade": "pop", "tag": "foto: Anak Krakatau"}),
        ("pemadam", "pernah", "clips/231405.mp4", 0.5, "v", False, {"zoom": 0.08, "pos": 0.4, "grade": "pop", "tag": "video: New York hari ini"}),
        ("pernah", "padahal", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("padahal", "waktu", "img/573566.jpg", 0, "f", False, {"zoom": 0.12, "pos": 0.5, "grade": "pop", "tag": "foto: langit merah"}),
        ("waktu", "dentumannya", "img/1867439.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "ash", "tag": "foto: letusan gunung lain"}),
        ("dentumannya", "dikira", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dikira", "abunya", "img/H1.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("abunya", "lalu", "img/67668.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "base", "tag": "foto: letusan lain, dari luar angkasa (NASA)"}),
        ("lalu", "tiga", "clips/skema_abu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tiga", "langit#2", "clips/7066.mp4", 0.5, "v", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "video: langit senja"}),
        ("langit#2", "pemadam#2", "clips/231405.mp4", 5.0, "v", False, {"zoom": 0.1, "pos": 0.95, "grade": "pop", "tag": "video: New York hari ini"}),
        ("pemadam#2", "api", "img/H5.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("api", "di#2", "img/H3.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("di#2", "mengira", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("mengira", "follow", "img/H4k.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "clips/15779.mp4", 0.5, "v", False, {"zoom": 0.05, "pos": 0.6, "grade": "pop", "tag": "video: langit senja"}),
    ]
    TITLES = [
        (0, "pemadam", f"{{\\fs190}}{Y}KRAKATAU"),
        (0, "pemadam", "Selat Sunda, Indonesia", LB),
        ("pemadam", "pernah", f"{WT}PEMADAM\\N{{\\fs160}}{Y}AMERIKA"),
        ("pernah", "padahal", f"{WT}PERNAH\\N{{\\fs150}}{Y}DIKERAHKAN?!"),
        ("padahal", "cuma", f"{WT}PADAHAL YANG\\N{{\\fs150}}{Y}TERBAKAR..."),
        ("cuma", "waktu", f"{WT}CUMA\\N{{\\fs190}}{Y}LANGIT!"),
        ("waktu", "dentumannya", f"{WT}KRAKATAU MELETUS\\N{{\\fs150}}{Y}27 AGU 1883"),
        ("dentumannya", "lima", f"{WT}DENTUMANNYA\\N{{\\fs150}}{Y}TERDENGAR..."),
        ("lima", "dikira", f"{WT}HAMPIR\\N{{\\fs170}}{Y}5.000 KM!"),
        ("dikira", "abunya", f"{WT}DIKIRA MERIAM KAPAL\\N{{\\fs150}}{Y}MINTA TOLONG!"),
        ("dikira", "abunya", "Pulau Rodrigues · laporan kepala polisi James Wallis", LB),
        ("abunya", "lalu", f"{WT}ABUNYA\\N{{\\fs150}}{Y}NAIK TINGGI"),
        ("lalu", "tiga", f"{WT}DIBAWA ANGIN\\N{{\\fs130}}{Y}KELILING DUNIA"),  # one line, so the globe shows
    ]
    # on "tiga bulan kemudian" the month counts from August to November 1883, then the last step pops
    MONTHS, STEP = ["AGU", "SEP", "OKT"], 0.32
    TITLES += [(f"tiga+{k * STEP:.2f}", f"tiga+{(k + 1) * STEP:.2f}",
                f"{WT}3 BULAN KEMUDIAN...\\N{Y}{{\\fs150}}27 {m} 1883", {"raw": True}) for k, m in enumerate(MONTHS)]
    TITLES += [(f"tiga+{3 * STEP:.2f}", "langit#2",
                f"{WT}3 BULAN KEMUDIAN...\\N{Y}{{\\fs150\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}27 NOV 1883",
                {"raw": True}),
               ("langit#2", "pemadam#2", f"{WT}LANGIT AMERIKA\\N{{\\fs150}}{RD}MERAH MENYALA"),
               ("langit#2", "di#2", "Poughkeepsie & New Haven, Amerika Serikat, 27 November 1883", LB),
               ("pemadam#2", "api", f"{WT}PEMADAM\\N{{\\fs150}}{Y}CARI API..."),
               ("api", "di#2", f"{WT}YANG\\N{{\\fs170}}{Y}TAK ADA!"),
               ("di#2", "mengira", f"{WT}DI\\N{{\\fs180}}{Y}LONDON"),
               ("mengira", "follow", f"{WT}JUGA DIKIRA\\N{{\\fs150}}{Y}KOTA TERBAKAR!"),
               ("di#2", "follow", "London Bridge, 30 November 1883", LB),
               ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
               ("follow", "end", "gunung kita bikin 2 benua panik", LB)]
    FIX = {}  # numbers are in NUMS
elif EP == "104":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo104.mp3"  # one v4 take, 32,0 s (TTS "Henri kedelapan", "be-a-be", "Henri Noris"); plain pauses tightened, the
    # dramatic ones after "khusus...", "ratu...", "mati." and "bos..." kept; TARGET speeds the rest up a little
    TIGHT = {"khusus": 1.0, "ratu": 1.0, "mati": 1.0, "bos": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    HOL = "lukisan: Henry VIII, bengkel Hans Holbein"
    # Real pictures open the reel (the Holbein-workshop portrait, Hampton Court, an antique chamber pot, an old bedroom
    # with a pot); the Higgsfield images of this batch (generated via MCP, 7 Dec 2026), framed by prep104.py: H1 (the
    # groom kneels by the velvet close stool), H2 (over his shoulder he writes the note, the physician holds up a flask),
    # H3 (nobles crowd him at the door), H4 (the king on the close stool, the groom bends to his ear), H5 (king and groom
    # walk down the gallery), H6 (the groom led through a gate by two yeomen). Nobody's face shows. No skema.
    SHOTS = [
        (0, "menggaji", "img/91067.jpg", 0, "f", False, {"zoom": "punch", "top": 0.25, "grade": "pop", "tag": HOL}),
        ("menggaji", "untuk", "img/2299220.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": "foto: Istana Hampton Court, istana Henry VIII"}),
        ("untuk", "buang", "img/2803939.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "base", "tag": "foto: pispot antik"}),
        ("buang", "tugasnya", "img/1413522.jpg", 0, "b", False, {"zoom": 0.1, "grade": "base", "tag": "foto: kamar tidur kuno"}),
        ("tugasnya", "dan", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dan", "anehnya", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("anehnya", "karena", "img/H3.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("karena", "henri#2", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("henri#2", "jadi", "img/H5.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("jadi", "lalu", "img/4744216.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "foto stok"}),
        ("lalu", "dengan#2", "img/1297149w.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "gravir lama: Henry VIII dan 6 istrinya"}),
        ("dengan#2", "dan#2", "img/H6.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dan#2", "terlalu", "img/1780559.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.45, "grade": "muted", "tag": "foto: Menara London"}),
        ("terlalu", "ternyata", "clips/202135.mp4", 1.0, "v", False, {"zoom": 0.06, "pos": 0.57, "grade": "base", "tag": "video stok"}),
        ("ternyata", "follow", "img/91067.jpg", 0, "f", False, {"zoom": 0.12, "top": 0.1, "grade": "pop", "tag": HOL}),
        ("follow", "end", "img/425568.jpg", 0, "f", False, {"zoom": 0.06, "grade": "pop", "tag": "foto: kaca patri Henry VIII, Katedral Bristol"}),
    ]
    TITLES = [
        (0, "menggaji", f"{{\\fs84}}{WT}RAJA\\N{{\\fs150}}{Y}HENRY VIII"),
        (0, "menggaji", "raja Inggris yang beristri 6", LB),
        ("menggaji", "untuk", f"{{\\fs84}}{WT}MENGGAJI\\N{{\\fs130}}{Y}PEGAWAI\\NKHUSUS..."),
        ("untuk", "buang", f"{{\\fs110}}{WT}UNTUK\\NMENEMANINYA..."),
        ("buang", "tugasnya", f"{{\\fs150}}{Y}BUANG\\NAIR BESAR!"),
        ("besar", "besar+0.2", FLASH, {"raw": True}),
        ("tugasnya", "dan", f"{{\\fs84}}{WT}TUGASNYA MENYIAPKAN\\N{{\\fs140}}{Y}KAIN LAP..."),
        ("tugasnya", "dan", "jabatannya: Groom of the Stool", LB),
        ("dan", "anehnya", f"{{\\fs84}}{WT}MELAPORKAN\\N{{\\fs140}}{Y}BAB RAJA\\N{{\\fs84}}{WT}KE DOKTER!"),
        ("dan", "anehnya", "1539: BAB raja dilaporkan 'sangat bagus'", LB),
        ("anehnya", "karena", f"{{\\fs84}}{WT}BANGSAWAN\\N{{\\fs150}}{Y}BEREBUT\\N{{\\fs84}}{WT}JABATAN INI"),
        ("karena", "henri#2", f"{{\\fs84}}{WT}BISA\\N{{\\fs130}}{Y}BERDUAAN\\NDENGAN RAJA!"),
        ("karena", "henri#2", "akses pribadi ke raja = kekuasaan", LB),
        ("henri#2", "jadi", f"{{\\fs150}}{Y}HENRY\\NNORRIS\\N{{\\fs84}}{WT}SAHABAT RAJA"),
        ("henri#2", "jadi", "Groom of the Stool 1526-1536", LB),
        ("jadi", "lalu", f"{{\\fs84}}{WT}LEBIH KAYA DARI\\N{{\\fs130}}{Y}BANYAK\\NBANGSAWAN"),
        ("jadi", "lalu", "dapat jabatan, tanah, dan rumah dari raja", LB),
        ("lalu", "dengan#2", f"{{\\fs84}}{WT}DITUDUH\\N{{\\fs160}}{Y}SELINGKUH"),
        ("dengan#2", "dan#2", f"{{\\fs84}}{WT}DENGAN\\N{{\\fs120}}{Y}RATU ANNE\\NBOLEYN..."),
        ("dengan#2", "dan#2", "kebanyakan sejarawan: tuduhannya rekayasa", LB),
        ("dan#2", "terlalu", f"{{\\fs84}}{WT}DAN\\N{{\\fs140}}{Y}DIHUKUM\\NMATI."),
        ("dan#2", "terlalu", "Tower Hill, London, 17 Mei 1536", LB),
        ("terlalu", "ternyata", f"{{\\fs84}}{WT}TERLALU DEKAT\\N{{\\fs140}}{Y}DENGAN\\NBOS..."),
        ("ternyata", "follow", f"{{\\fs84}}{WT}TERNYATA\\N{{\\fs170}}{Y}BAHAYA!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"Henri": "Henry", "kedelapan": "VIII", "Noris,": "Norris,", "be-a-be": "BAB"}  # TTS spellings
elif EP == "105":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo105c.wav"  # one v4 take, 33,7 s (TTS "es-de", "Tanjung Balai"), "super red" cut by prep105.py vocut (the
    # optional "cuma" has no quiet edge); plain pauses tightened a little more than the default, the dramatic ones after
    # "Singapura..." and "perdagangannya..." kept; TARGET speeds the rest up
    TIGHT = {"singapura": 1.0, "perdagangannya": 1.0, "esde": 0.24, "melorot": 0.2, "digoreng": 0.26,
             "kenangkenangan": 0.26, "lauk#2": 0.2, "duri": 0.26, "meledak": 0.26}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    ARW = "foto: arwana super red"
    # Real pictures open the reel (a super red arwana side-on and face-on, fish frying in a wok); the Higgsfield images
    # of this batch (generated via MCP, 7 Dec 2026), framed by prep105.py: H1 (gloved hands with tweezers at the eye of
    # the sedated arwana), H2 (the girls from behind at the tank), H3 (small hands net the arwana out), H4 (the father
    # films the fried fish; faces blurred) and H4b (its punch-in on the phone), H5 (a 1970s fisherman, a wild silvery
    # arwana on a basket of common fish). skema105.py: cites (1975, CITES Lampiran I, a red DILARANG DIPERDAGANGKAN stamp
    # over an arwana outline) and harga (the rupiah photo darkened, a price line shooting up, axis without numbers).
    SHOTS = [
        (0, "dioperasi", "img/9086899.jpg", 0, "b", False, {"zoom": "punch", "grade": "pop", "tag": ARW}),
        ("dioperasi", "tapi", "img/7297720.jpg", 0, "f", False, {"zoom": 0.12, "pos": 0.25, "top": 0.2, "grade": "pop", "tag": ARW}),
        # 8 Dec QA: the frying clip alone held 4 s of the hook; split at "jadi" so the golden fried-fish photo lands on
        # "lauk anak SD!", and the frying clip returns on "minta digoreng!" (its later seconds).
        ("tapi", "jadi", "clips/221198.mp4", 0, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "base", "tag": "video: ikan digoreng (bukan arwana)"}),
        ("jadi", "dokter", "img/7581019.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "foto: ikan goreng (bukan arwana)"}),
        ("dokter", "karena", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("karena", "di#3", "clips/198477.mp4", 2.0, "v", False, {"zoom": 0.05, "pos": 0.03, "grade": "pop", "tag": "video: Marina Bay, Singapura"}),
        ("di#3", "menjala", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("menjala", "minta", "img/H3.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("minta", "ayahnya#2", "clips/221198.mp4", 3.0, "v", False, {"zoom": 0.1, "pos": 0.5, "grade": "pop", "tag": "video: ikan digoreng (bukan arwana)"}),
        ("ayahnya#2", "videokan", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("videokan", "padahal", "img/H4b.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("padahal", "hambar", "clips/86180.mp4", 1.0, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "muted", "tag": "video: rawa dan sungai hutan tropis"}),
        ("hambar", "begitu", "img/H5.jpg", 0, "f", False, {"zoom": 0.07, "grade": "muted", "tag": "ilustrasi"}),
        ("begitu", "harganya", "clips/skema_cites.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("harganya", "follow", "clips/skema_harga.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto: uang rupiah · skema"}),
        ("follow", "end", "img/8260979.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": ARW}),
    ]
    TITLES = [
        (0, "dioperasi", f"{{\\fs84}}{WT}IKAN\\N{{\\fs150}}{Y}ARWANA\\NSUPER RED"),
        ("dioperasi", "tapi", f"{{\\fs84}}{WT}DIOPERASI\\N{{\\fs140}}{Y}PLASTIK\\N{{\\fs84}}{WT}DI SINGAPURA..."),
        ("tapi", "dokter", f"{{\\fs84}}{WT}TAPI DI SUMATRA, JADI\\N{{\\fs140}}{Y}LAUK\\NANAK SD!"),
        ("tapi", "dokter", "dua kejadian berbeda, ikan sejenis", LB),
        ("lauk", "lauk+0.2", FLASH, {"raw": True}),
        ("dokter", "karena", f"{{\\fs84}}{WT}DOKTER IKAN\\N{{\\fs120}}{Y}MENGANGKAT\\NMATANYA"),
        ("dokter", "karena", "operasi angkat mata ±90 dolar (NYT 2018)", LB),
        ("karena", "di#3", f"{{\\fs84}}{WT}ARWANA =\\N{{\\fs130}}{Y}LAMBANG\\NSTATUS"),
        ("karena", "di#3", "dan dipercaya membawa hoki", LB),
        ("di#3", "menjala", f"{{\\fs84}}{WT}DI\\N{{\\fs120}}{Y}TANJUNGBALAI\\N{{\\fs76}}{WT}SUMATRA UTARA"),
        ("di#3", "menjala", "Januari 2023", LB),
        ("menjala", "minta", f"{{\\fs120}}{Y}MENJALA\\N{{\\fs84}}{WT}ARWANA SUPER RED\\NAYAHNYA..."),
        ("menjala", "minta", "±Rp 5 juta kata sang ayah", LB),
        ("minta", "ayahnya#2", f"{{\\fs90}}{WT}MINTA\\N{{\\fs160}}{Y}DIGORENG!"),
        ("ayahnya#2", "videokan", f"{{\\fs100}}{WT}AYAHNYA\\NCUMA BILANG:"),
        ("videokan", "padahal", f"{{\\fs90}}{WT}\"VIDEOKAN SAJA,\\N{{\\fs110}}{Y}BUAT\\NKENANG-KENANGAN\""),
        ("videokan", "padahal", "kata sang ayah, Nizam Nababan (detikSumut)", LB),
        ("padahal", "hambar", f"{{\\fs84}}{WT}PADAHAL DULU, ARWANA\\N{{\\fs140}}{Y}CUMA\\NIKAN LAUK"),
        ("padahal", "hambar", "sebelum 1970-an", LB),
        ("hambar", "begitu", f"{{\\fs150}}{Y}HAMBAR,\\NBANYAK\\NDURI!"),
        ("hambar", "begitu", "kata Emily Voigt (National Geographic 2016)", LB),
        # no title on "Begitu dunia melarang...": skema_cites fills the title area (1975, CITES, the stamp)
        ("harganya", "follow", f"{{\\fs84}}{WT}HARGANYA\\N{{\\fs150}}{Y}MALAH\\NMELEDAK!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"es-de!": "SD!", "es-de": "SD"}  # TTS spelling
elif EP == "106":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo106.mp3"  # one v4 take, 32,4 s (TTS "saké"; "malah" dropped from the script before the take); plain pauses
    # tightened, the dramatic ones after "hitam...", "Kenapa?" and "tunggu..." kept; TARGET speeds the rest up a little
    TIGHT = {"hitam": 1.0, "kenapa": 1.0, "tunggu": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    BRIDE = "foto stok: pengantin Jepang, masa kini"
    # Real pictures open the reel (a present-day bride in a white kimono, an Utamaro woodblock print of the Edo period, a
    # rusty nail); the Higgsfield images of this batch (generated via MCP, 8 Dec 2026), framed by prep106.py: H1 (the clay
    # jar of rusty nails with sake, vinegar and rice water), H2 (the bride pinches her nose at the jar), H3 (she paints
    # her teeth at the bronze mirror), H4 (her wide smile, all teeth black; H4c its closer cut), H5 (a Javanese village
    # woman of the 19th century with black teeth). skema106.py: kosong (western Nusantara lights up) and titik (nine
    # dots with names, Zumbroich 2009).
    SHOTS = [
        (0, "mengecat", "img/7486230.jpg", 0, "f", False, {"zoom": "punch", "top": 0.27, "grade": "pop", "tag": BRIDE}),
        ("mengecat", "pakai", "img/74007v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "cetakan kayu: Kitagawa Utamaro, zaman Edo"}),
        ("pakai", "paku", "img/4544466v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto: paku berkarat"}),
        ("paku", "sampai", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("sampai", "lalu", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("lalu", "serbuk", "img/1720391v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "pop", "tag": "foto: puru pohon ek (manjakani)"}),
        ("serbuk", "kenapa", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("kenapa", "hitam#2", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("hitam#2", "tanda", "img/H4c.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("tanda", "semacam", "img/1867933.jpg", 0, "f", False, {"zoom": 0.08, "top": 0.25, "pos": 0.35, "grade": "pop", "tag": BRIDE}),
        ("semacam", "ramuannya", "img/1837148v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("ramuannya", "tapi", "img/1514697v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "foto stok: model gigi"}),
        ("tapi", "nenek", "clips/skema_kosong.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("nenek", "batak", "img/H5.jpg", 0, "f", False, {"zoom": 0.09, "grade": "base", "tag": "ilustrasi"}),
        ("batak", "sampai#2", "img/3801729v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto: rumah Batak, Danau Toba"}),
        ("sampai#2", "juga", "img/3541493v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto: Istana Pagaruyung, Sumatra Barat"}),
        ("juga", "follow", "clips/skema_titik.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "img/H4.jpg", 0, "f", False, {"zoom": "pull", "grade": "base", "tag": "ilustrasi"}),
    ]
    TITLES = [
        (0, "mengecat", f"{{\\fs84}}{WT}PENGANTIN\\N{{\\fs150}}{Y}JEPANG"),
        (0, "mengecat", "zaman Edo (1603-1868)", LBL),
        ("mengecat", "pakai", f"{{\\fs84}}{WT}MENGECAT GIGINYA\\N{{\\fs170}}{Y}HITAM..."),
        ("mengecat", "pakai", "namanya: ohaguro", LBL),
        ("pakai", "besi", f"{{\\fs84}}{WT}PAKAI AIR\\N{{\\fs130}}{Y}RENDAMAN..."),
        ("besi", "paku", f"{{\\fs190}}{Y}BESI TUA!"),
        ("besi", "besi+0.2", FLASH, {"raw": True}),
        ("paku", "sampai", f"{{\\fs84}}{WT}PAKU BERKARAT DIRENDAM\\N{{\\fs140}}{Y}CUKA + SAKE"),
        ("paku", "sampai", "plus air beras dan teh (kanemizu)", LB),
        ("sampai", "lalu", f"{{\\fs84}}{WT}SAMPAI\\N{{\\fs190}}{Y}BUSUK"),
        ("lalu", "serbuk", "puru: benjolan pohon kaya tanin", LBL),
        ("serbuk", "kenapa", f"{{\\fs84}}{WT}SERBUK MIRIP\\N{{\\fs120}}{Y}MANJAKANI"),
        ("serbuk", "kenapa", "fushiko: serbuk puru daun sumak", LBL),
        ("kenapa", "hitam#2", f"{{\\fs190}}{Y}KENAPA?"),
        ("hitam#2", "tanda", f"{{\\fs84}}{WT}HITAM TAK BISA\\N{{\\fs130}}{Y}DIUBAH\\N{{\\fs84}}{WT}JADI WARNA LAIN..."),
        ("tanda", "semacam", f"{{\\fs84}}{WT}TANDA\\N{{\\fs190}}{Y}SETIA"),
        ("tanda", "semacam", "dimulai saat menikah", LBL),
        ("semacam", "ramuannya", f"{{\\fs84}}{WT}SEMACAM\\N{{\\fs110}}{Y}CINCIN KAWIN!"),
        ("ramuannya", "tapi", f"{{\\fs84}}{WT}DIPERCAYA MENCEGAH\\N{{\\fs120}}{Y}GIGI\\NBERLUBANG"),
        ("ramuannya", "tapi", "dipercaya, bukan terbukti: asamnya juga bisa merusak gigi", LBL),
        ("tapi", "nenek", f"{{\\fs84}}{WT}TAPI\\N{{\\fs170}}{Y}TUNGGU..."),
        ("tapi", "tapi+0.2", FLASH, {"raw": True}),
        ("nenek", "batak", f"{{\\fs84}}{WT}NENEK MOYANG KITA\\N{{\\fs150}}{Y}DI JAWA"),
        ("batak", "sampai#2", f"{{\\fs190}}{Y}BATAK"),
        ("sampai#2", "juga", f"{{\\fs84}}{WT}SAMPAI\\N{{\\fs170}}{Y}MINANG"),
        ("juga", "follow", f"{{\\fs84}}{WT}JUGA MENGHITAMKAN\\N{{\\fs170}}{Y}GIGI!"),
        ("juga", "follow", "tercatat di banyak suku (Zumbroich 2009)", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"saké": "sake"}  # TTS spelling
elif EP == "107":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo107.mp3"  # one v4 take, 33,1 s (TTS "Likke"); plain pauses tightened, the dramatic ones after "sekolah...",
    # "kuliahnya..." and "lulus-lulus." kept; TARGET speeds the rest up
    TIGHT = {"sekolah": 1.0, "kuliahnya": 1.0, "luluslulus": 1.0, "dorong": 0.28, "tahun": 0.26, "mainan": 0.28,
             "hutan": 0.28, "tahun#2": 0.28}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    BABY = "foto: bayi orangutan Kalimantan (kebun binatang)"
    # One real photo opens the reel in two cuts (a Bornean orangutan baby close, then wider with the stick at its head); the
    # Higgsfield images of this batch (generated via MCP, 8 Dec 2026), framed by prep107.py: H8 (three babies in the green
    # wheelbarrow, the babysitter's face out of frame), H2 (the babies in a row on a log, the babysitter as teacher), H3
    # (nest building), H4 (her pretend scream at the plastic snake), H5 (a young orangutan climbs out of the crate on the
    # river bank), H6 (the newborn in a blue blanket), H7 (adult Lykke in the canopy). The babysitter is an invented
    # person. No skema.
    SHOTS = [
        (0, "berangkat", "img/2943873v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": BABY}),
        ("berangkat", "naik", "img/2943873w.jpg", 0, "f", False, {"zoom": 0.1, "grade": "pop", "tag": BABY}),
        ("naik", "mereka", "img/H8.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("mereka", "yang", "img/2130974v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "muted", "tag": "foto stok"}),
        ("yang", "sampai", "img/3985939v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto: induk dan anak orangutan di Kalimantan"}),
        ("sampai", "pengasuhnya", "img/3534153v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "foto stok"}),
        ("pengasuhnya", "memanjat", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("memanjat", "bikin", "clips/180691v.mp4", 0, "v", False, {"zoom": 0.06, "grade": "pop", "tag": "video stok"}),
        ("bikin", "sampai#2", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("sampai#2", "menjerit", "clips/212324v.mp4", 0, "v", False, {"zoom": 0.1, "grade": "base", "tag": "video stok"}),
        ("menjerit", "lulus", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("lulus", "baru", "clips/90029.mp4", 2.0, "v", False, {"zoom": 0.06, "pos": 0.43, "grade": "pop", "tag": "video stok"}),
        ("baru", "tapi", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("tapi", "nggak", "img/10524944v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "foto stok (bukan Lykke)"}),
        ("nggak", "likke", "img/10524944c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "foto stok (bukan Lykke)"}),
        ("likke", "baru#2", "img/H6.jpg", 0, "f", False, {"zoom": 0.09, "grade": "base", "tag": "ilustrasi"}),
        ("baru#2", "setelah", "img/H7.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("setelah", "follow", "clips/370206.mp4", 4.0, "v", False, {"zoom": 0.05, "pos": 0.64, "grade": "pop", "tag": "video stok"}),
        ("follow", "end", "img/5088615v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "berangkat", f"{{\\fs84}}{WT}BAYI\\N{{\\fs140}}{Y}ORANGUTAN\\N{{\\fs84}}{WT}DI KALIMANTAN"),
        ("berangkat", "naik", f"{{\\fs84}}{WT}BERANGKAT\\N{{\\fs170}}{Y}SEKOLAH..."),
        ("naik", "mereka", f"{{\\fs84}}{WT}NAIK GEROBAK\\N{{\\fs190}}{Y}DORONG!"),
        ("naik", "naik+0.2", FLASH, {"raw": True}),
        ("naik", "mereka", "julukannya: bus sekolah hutan", LBL),
        ("mereka", "yang", f"{{\\fs84}}{WT}MEREKA\\N{{\\fs120}}{Y}KEHILANGAN\\NINDUK"),
        ("mereka", "yang", "yatim atau terpisah dari induknya", LBL),
        ("yang", "sampai", f"{{\\fs84}}{WT}INDUK MENGAJARI\\N{{\\fs130}}{Y}ANAKNYA"),
        ("sampai", "pengasuhnya", f"{{\\fs84}}{WT}SAMPAI\\N{{\\fs190}}{Y}8 TAHUN"),
        ("pengasuhnya", "memanjat", f"{{\\fs84}}{WT}PENGASUHNYA JADI\\N{{\\fs190}}{Y}GURU"),
        ("memanjat", "bikin", f"{{\\fs130}}{Y}MEMANJAT"),
        ("bikin", "sampai#2", f"{{\\fs84}}{WT}BIKIN\\N{{\\fs160}}{Y}SARANG..."),
        ("sampai#2", "menjerit", f"{{\\fs84}}{WT}SAMPAI\\N{{\\fs130}}{Y}PURA-PURA..."),
        ("sampai#2", "menjerit", "di hutan, ular = bahaya", LBL),
        ("menjerit", "lulus", f"{{\\fs84}}{WT}MENJERIT LIHAT\\N{{\\fs110}}{Y}ULAR MAINAN!"),
        ("menjerit", "lulus", "supaya mereka belajar takut ular", LB),
        ("lulus", "baru", f"{{\\fs84}}{WT}LULUS? LANJUT\\N{{\\fs150}}{Y}\"KULIAH\"\\N{{\\fs84}}{WT}DI PULAU"),
        ("lulus", "baru", "pulau pra-pelepasliaran, mis. Pulau Salat", LBL),
        ("baru", "tapi", f"{{\\fs84}}{WT}BARU DILEPAS\\N{{\\fs150}}{Y}KE HUTAN"),
        ("baru", "tapi", "26 Nov 2026: 7 orangutan dilepas (BOS)", LBL),
        ("tapi", "nggak", f"{{\\fs84}}{WT}TAPI ADA YANG\\N{{\\fs120}}{Y}KULIAHNYA..."),
        ("nggak", "likke", f"{{\\fs110}}{Y}NGGAK\\NLULUS-LULUS"),
        ("likke", "baru#2", f"{{\\fs150}}{Y}LYKKE\\N{{\\fs84}}{WT}MASUK SEJAK BAYI"),
        ("likke", "baru#2", "datang 2003, umur ±1 bulan", LBL),
        ("baru#2", "setelah", f"{{\\fs84}}{WT}BARU LULUS\\N{{\\fs150}}{Y}JUNI 2026"),
        ("baru#2", "setelah", "dilepas ke TN Bukit Baka Bukit Raya", LBL),
        ("setelah", "follow", f"{{\\fs84}}{WT}SETELAH LEBIH DARI\\N{{\\fs190}}{Y}20 TAHUN!"),
        ("setelah", "follow", "hampir 22 tahun rehabilitasi (BOS)", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"Likke": "Lykke"}  # TTS spelling
elif EP == "108":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo108.mp3"  # one v4 take, 33,15 s (TTS "remot tivi", "Jein Snoubol", "Tesko", "kornfleks", "Cé-O-Dé", the year
    # in words); plain pauses tightened, the dramatic ones after "Tapi..." and "Iya..." kept whole, those after
    # "nenek-nenek..." and "kurir..." trimmed to 0,42 s; TARGET speeds the rest up
    TIGHT = {"neneknenek": 0.42, "tapi": 1.0, "kurir": 0.42, "iya": 1.0, "tivi": 0.3, "gimana": 0.3, "telur#2": 0.3,
             "empat": 0.3, "patah": 0.3, "tesko": 0.3}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    GRAN = "foto stok, bukan Jane Snowball"
    # Real pictures open the reel (a stock photo of an older woman, eggs, a TV remote on a British TV guide, the Angel of
    # the North in Gateshead); the Higgsfield images of this batch (generated via MCP, 9 Dec 2026), framed by prep108.py:
    # H1 (the granny from behind at the window), H3 (a technician plugs the adapter box into the phone socket; H3b its
    # closer cut), H2 (over her shoulder, the remote, the TV glowing; H2c its cut on the TV), H4 (the delivery man at the
    # door), H5 (her hand puts notes and coins into his palm). She never shows a face (a real person); the delivery man
    # and the technician are invented. skema108.py: jalur (TV -> phone line -> computer -> supermarket).
    SHOTS = [
        (0, "ternyata", "img/1280445a.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": GRAN}),
        ("ternyata", "belanja", "img/1280445b.jpg", 0, "f", False, {"zoom": 0.1, "grade": "pop", "tag": GRAN}),
        ("belanja", "pakai", "img/6254861a.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("pakai", "namanya", "img/525705v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("namanya", "pinggulnya", "img/2924508v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "foto: Gateshead, Inggris, masa kini"}),
        ("pinggulnya", "pemerintah", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("pemerintah", "memasang", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("memasang", "tersambung", "img/H3b.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("tersambung", "tinggal", "clips/skema_jalur.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tinggal", "margarin", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("margarin", "kornfleks", "img/1920670v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("kornfleks", "telur#2", "img/4907490v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("telur#2", "tapi", "img/6254861b.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("tapi", "belanjaan", "img/H2c.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("belanjaan", "uangnya", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("uangnya", "iya", "img/H5.jpg", 0, "f", False, {"zoom": 0.09, "grade": "base", "tag": "ilustrasi"}),
        ("iya", "tahun", "img/6753797v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok, masa kini"}),
        ("tahun", "follow", "clips/29483v.mp4", 0, "v", False, {"zoom": 0.06, "grade": "base", "tag": "video stok"}),
        ("follow", "end", "img/H2.jpg", 0, "f", False, {"zoom": "pull", "grade": "base", "tag": "ilustrasi"}),
    ]
    TITLES = [
        (0, "ternyata", f"{{\\fs84}}{WT}PEMBELI ONLINE\\N{{\\fs130}}{Y}PERTAMA\\NDI DUNIA"),
        ("ternyata", "belanja", f"{{\\fs84}}{WT}TERNYATA\\N{{\\fs130}}{Y}NENEK\\N72 TAHUN!"),
        ("ternyata", "belanja", "pembeli rumahan pertama yang tercatat", LBL),
        ("belanja", "pakai", f"{{\\fs84}}{WT}BELANJA\\N{{\\fs190}}{Y}TELUR"),
        ("pakai", "namanya", f"{{\\fs84}}{WT}PAKAI\\N{{\\fs150}}{Y}REMOTE TV!"),
        ("remot", "remot+0.2", FLASH, {"raw": True}),
        ("namanya", "pinggulnya", f"{{\\fs84}}{WT}NAMANYA\\N{{\\fs130}}{Y}JANE\\NSNOWBALL"),
        ("namanya", "pinggulnya", "Gateshead, Inggris", LBL),
        ("pinggulnya", "pemerintah", f"{{\\fs84}}{WT}PINGGULNYA\\N{{\\fs190}}{Y}PATAH"),
        ("pinggulnya", "pemerintah", "susah pergi ke toko", LBL),
        ("pemerintah", "memasang", f"{{\\fs84}}{WT}PEMERINTAH KOTA\\N{{\\fs130}}{Y}DI INGGRIS"),
        ("memasang", "tersambung", f"{{\\fs84}}{WT}MEMASANG\\N{{\\fs150}}{Y}TV KHUSUS"),
        ("pemerintah", "tersambung", "uji coba belanja dari rumah untuk lansia", LBL),
        ("tersambung", "tinggal", f"{{\\fs84}}{WT}TERSAMBUNG\\N{{\\fs110}}{Y}KABEL TELEPON"),
        ("tersambung", "tinggal", "sistem Videotex, Michael Aldrich (1979)", LBL),
        ("tinggal", "margarin", f"{{\\fs84}}{WT}TINGGAL\\N{{\\fs190}}{Y}PENCET"),
        ("margarin", "kornfleks", f"{{\\fs150}}{Y}MARGARIN"),
        ("kornfleks", "telur#2", f"{{\\fs130}}{Y}CORNFLAKES"),
        ("telur#2", "tapi", f"{{\\fs190}}{Y}TELUR!"),
        ("tapi", "bayarnya", f"{{\\fs190}}{Y}TAPI..."),
        ("bayarnya", "belanjaan", f"{{\\fs84}}{WT}BAYARNYA\\N{{\\fs170}}{Y}GIMANA?"),
        ("bayarnya", "belanjaan", "belum ada m-banking, belum ada e-wallet", LBL),
        ("belanjaan", "uangnya", f"{{\\fs84}}{WT}BELANJAAN DIANTAR\\N{{\\fs150}}{Y}KE RUMAH"),
        ("uangnya", "iya", f"{{\\fs84}}{WT}UANGNYA DISERAHKAN\\N{{\\fs150}}{Y}KE KURIR..."),
        ("iya", "céodé", f"{{\\fs190}}{Y}IYA..."),
        ("céodé", "tahun", f"{{\\fs240}}{Y}COD!"),
        ("céodé", "céodé+0.2", FLASH, {"raw": True}),
        ("céodé", "tahun", "bayar di tempat", LB),
        ("tahun", "follow", f"{{\\fs84}}{WT}TAHUN\\N{{\\fs240}}{Y}1984!"),
        ("sembilan", "sembilan+0.2", FLASH, {"raw": True}),
        ("tahun", "follow", "42 tahun sebelum Harbolnas 2026", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"remot": "remote", "tivi!": "TV!", "tivi": "TV", "Jein": "Jane", "Snoubol,": "Snowball,", "Tesko.": "Tesco.",
           "kornfleks,": "cornflakes,", "Cé-O-Dé!": "COD!"}  # TTS spelling
elif EP == "109":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo109c.wav"  # one v4 take, 35,84 s (TTS "si-di Békstrit Bois", "Snoubol"): too long even with the naskah's two
    # optional words cut (tempo 1,15), so prep109.py vocut drops one whole sentence at its own pauses ("Gerakannya ada
    # empat belas, nggak pernah dilatih."; its fact stays on screen as a label); plain pauses tightened, the dramatic one
    # after "kakatuanya..." kept whole, those after "penampungan...", "diputar..." and "diperlambat..." trimmed; TARGET
    # speeds the rest up
    TIGHT = {"penampungan": 0.4, "diputar": 0.34, "diperlambat": 0.36, "kakatuanya": 1.0, "bois": 0.3, "joget": 0.3,
             "ketukan": 0.3, "menyesuaikan": 0.3, "maluku": 0.3}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    NOT = "video stok, bukan Snowball"
    # Real footage opens the reel (a cockatoo behind aviary mesh, a CD in a player's tray); the Higgsfield images of this
    # batch (generated via MCP, 9 Dec 2026), framed by prep109.py: H1 (the carrier on the rescue's counter with a plain
    # CD on top), H2 (a hand presses play), H3 (the head bob), H4 (one foot lifted, wings open), H5 (the experiment:
    # camera, speaker, laptop). People appear only as hands; no album art, the song is not played. H3 and H4 alternate
    # fast on "pas di ketukan!" and "joget mengikuti irama!" (the dance). skema109.py: tempo (a metronome arm swings
    # faster, then slower; "+20%" and "-20%", the range of Patel et al. 2009) and peta (Indonesia, a push in to the Aru
    # Islands, Maluku).
    SHOTS = [
        (0, "ke", "clips/48731a.mp4", 0, "v", False, {"zoom": 0.08, "grade": "pop", "tag": NOT}),
        ("ke", "bersama", "clips/48731b.mp4", 0, "v", False, {"zoom": 0.08, "grade": "pop", "tag": NOT}),
        ("bersama", "katanya", "img/864402v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("katanya", "lagunya", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("lagunya", "dan", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("dan", "angkat", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("angkat", "pas", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("pas", "pas+0.35", "img/H3.jpg", 0, "f", False, {"zoom": 0.0, "grade": "base", "tag": "ilustrasi"}),
        ("pas+0.35", "pas+0.7", "img/H4.jpg", 0, "f", False, {"zoom": 0.0, "grade": "base", "tag": "ilustrasi"}),
        ("pas+0.7", "ilmuwan", "img/H3.jpg", 0, "f", False, {"zoom": 0.0, "grade": "base", "tag": "ilustrasi"}),
        ("ilmuwan", "tempo", "img/220005v.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "foto stok"}),
        ("tempo", "dia#2", "clips/skema_tempo.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dia#2", "hewan", "clips/190511v.mp4", 0, "v", False, {"zoom": 0.06, "grade": "pop", "tag": NOT}),
        ("hewan", "bisa", "img/H5.jpg", 0, "f", False, {"zoom": 0.09, "grade": "base", "tag": "ilustrasi"}),
        ("bisa", "bisa+0.38", "img/H4.jpg", 0, "f", False, {"zoom": 0.0, "grade": "base", "tag": "ilustrasi"}),
        ("bisa+0.38", "bisa+0.76", "img/H3.jpg", 0, "f", False, {"zoom": 0.0, "grade": "base", "tag": "ilustrasi"}),
        ("bisa+0.76", "bisa+1.14", "img/H4.jpg", 0, "f", False, {"zoom": 0.0, "grade": "base", "tag": "ilustrasi"}),
        ("bisa+1.14", "bisa+1.52", "img/H3.jpg", 0, "f", False, {"zoom": 0.0, "grade": "base", "tag": "ilustrasi"}),
        ("bisa+1.52", "dan#2", "img/H4.jpg", 0, "f", False, {"zoom": 0.0, "grade": "base", "tag": "ilustrasi"}),
        ("dan#2", "asli", "img/8409655v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "pop", "tag": "foto stok, bukan Snowball"}),
        ("asli", "follow", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "img/H4.jpg", 0, "f", False, {"zoom": "pull", "grade": "base", "tag": "ilustrasi"}),
    ]
    TITLES = [
        (0, "ke", f"{{\\fs84}}{WT}KAKATUA INI\\N{{\\fs120}}{Y}DISERAHKAN\\NPEMILIKNYA"),
        ("ke", "bersama", f"{{\\fs84}}{WT}KE\\N{{\\fs110}}{Y}PENAMPUNGAN..."),
        ("ke", "bersama", "Indiana, Amerika Serikat, 2007", LBL),
        ("bersama", "katanya", f"{{\\fs84}}{WT}BERSAMA CD\\N{{\\fs120}}{Y}BACKSTREET\\NBOYS!"),
        ("sidi", "sidi+0.2", FLASH, {"raw": True}),
        ("katanya", "lagunya", f"{{\\fs84}}{WT}KATANYA:\\N{{\\fs100}}{Y}\"DIA SUKA JOGET\""),
        ("lagunya", "dan", f"{{\\fs84}}{WT}LAGUNYA\\N{{\\fs150}}{Y}DIPUTAR..."),
        ("lagunya", "dan", "\"Everybody (Backstreet's Back)\"", LBL),
        ("dan", "angkat", f"{{\\fs84}}{WT}SNOWBALL\\N{{\\fs110}}{Y}GOYANG KEPALA"),
        ("angkat", "pas", f"{{\\fs84}}{WT}ANGKAT\\N{{\\fs190}}{Y}KAKI"),
        ("pas", "ilmuwan", f"{{\\fs84}}{WT}PAS DI\\N{{\\fs150}}{Y}KETUKAN!"),
        ("pas", "ilmuwan", "videonya ditonton ±7 juta kali (YouTube)", LBL),
        ("ilmuwan", "tempo", f"{{\\fs84}}{WT}ILMUWAN\\N{{\\fs150}}{Y}MENGUJI"),
        ("tempo", "diperlambat", f"{{\\fs84}}{WT}TEMPO LAGUNYA\\N{{\\fs130}}{Y}DIPERCEPAT"),
        ("diperlambat", "dia#2", f"{{\\fs84}}{WT}LALU\\N{{\\fs120}}{Y}DIPERLAMBAT..."),
        ("dia#2", "hewan", f"{{\\fs84}}{WT}DIA IKUT\\N{{\\fs100}}{Y}MENYESUAIKAN!"),
        ("dia#2", "hewan", "tidak selalu pas, tapi berkali-kali sinkron", LBL),
        ("hewan", "terbukti", f"{{\\fs84}}{WT}HEWAN\\N{{\\fs150}}{Y}PERTAMA"),
        ("terbukti", "bisa", f"{{\\fs84}}{WT}YANG TERBUKTI\\N{{\\fs150}}{Y}ILMIAH"),
        ("hewan", "bisa", "bukti eksperimen pertama (Current Biology, 2009)", LBL),
        ("bisa", "dan#2", f"{{\\fs84}}{WT}BISA JOGET\\N{{\\fs130}}{Y}IKUT IRAMA!"),
        ("bisa", "dan#2", "14 gerakan berbeda, tanpa dilatih (Keehn dkk. 2019)", LBL),
        ("dan#2", "asli", f"{{\\fs84}}{WT}DAN JENIS\\N{{\\fs110}}{Y}KAKATUANYA..."),
        ("asli", "follow", f"{{\\fs84}}{WT}ASLI\\N{{\\fs110}}{Y}KEPULAUAN ARU,\\N{{\\fs150}}MALUKU!"),
        ("asli", "asli+0.2", FLASH, {"raw": True}),
        ("asli", "follow", "kakatua koki subspesies Eleonora", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"si-di": "CD", "Békstrit": "Backstreet", "Bois!": "Boys!", "Snoubol": "Snowball"}  # TTS spelling
elif EP == "110":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo110pad.wav"  # one v4 take, 30,56 s (TTS "Wolter Arnold"); prep110.py vo grows the beat between "Dan..."
    # and "ketangkep!" by 0,35 s (30,91 s); plain pauses tightened, the dramatic ones after "ngebut...",
    # "kecepatannya?", "jam...", "Arnold?", "mengejarnya...", "sepeda.", "Dan..." and "ketangkep!" kept whole; TARGET speeds the rest up a little
    TIGHT = {"ngebut": 1.0, "kecepatannya": 1.0, "jam#2": 1.0, "arnold#2": 1.0, "mengejarnya": 1.0, "sepeda": 1.0,
             "dan": 1.0, "ketangkep": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    BENZ = "foto: mobil Benz 1886 (replika), bukan mobil Arnold"
    # Real Pixabay footage opens the reel (a Benz 1886 replica cut-out, a speedometer needle slowed at about 13, feet
    # walking, a British police helmet); the Higgsfield images of this batch (generated via MCP, 10 Dec 2026), framed by
    # prep110.py: H1 (Arnold from behind in his car, a Kent village watching; H1c its cut on the villagers), H2 (a red-flag man walks ahead of a car),
    # H3 (Arnold's car alone on an empty road: no escort), H4c (the constable on his bicycle, face on), H4b (the chase
    # from behind; H4bc its cut on the car ahead), H5 (the constable writes him up). Arnold never shows a face.
    # skema110.py: batas (three speed bars: the 1865 limit in towns, a walker, Arnold).
    SHOTS = [
        (0, "tilang", "img/2448349a.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": BENZ}),
        ("tilang", "ngebutnya", "img/2448349b.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": BENZ}),
        ("ngebutnya", "namanya", "clips/65202v.mp4", 0, "v", False, {"zoom": 0.05, "grade": "pop", "tag": "video stok"}),
        ("namanya", "inggris", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("inggris", "batas", "img/H1c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("batas", "lebih", "clips/skema_batas.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("lebih", "mobil", "clips/157437v.mp4", 0, "v", False, {"zoom": 0.06, "grade": "pop", "tag": "video stok"}),
        ("mobil", "arnold#2", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("arnold#2", "polisi", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("polisi", "naik", "img/1498339v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "pop", "tag": "foto stok: helm polisi Inggris"}),
        ("naik", "sepeda+0.45", "img/H4c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("sepeda+0.45", "dan", "img/H4b.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("dan", "ketangkep", "img/H4bc.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("ketangkep", "follow", "img/H5.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "img/H4c.jpg", 0, "f", False, {"zoom": "pull", "grade": "base", "tag": "ilustrasi"}),
    ]
    TITLES = [
        (0, "tilang", f"{{\\fs84}}{WT}ORANG PERTAMA\\N{{\\fs120}}{Y}KENA TILANG"),
        ("tilang", "ngebutnya", f"{{\\fs84}}{WT}KENA TILANG\\N{{\\fs170}}{Y}NGEBUT..."),
        ("tilang", "ngebutnya", "yang tercatat · versi Guinness World Records", LBL),
        ("ngebutnya", "namanya", f"{{\\fs84}}{WT}NGEBUTNYA CUMA\\N{{\\fs150}}{Y}13 KM/JAM!"),
        ("ngebutnya", "namanya", "8 mil per jam", LBL),
        ("namanya", "inggris", f"{{\\fs84}}{WT}NAMANYA\\N{{\\fs130}}{Y}WALTER\\NARNOLD"),
        ("inggris", "batas", f"{{\\fs84}}{WT}INGGRIS\\N{{\\fs170}}{Y}1896"),
        ("namanya", "batas", "Kent, Inggris · Januari 1896", LBL),
        ("batas", "cuma#2", f"{{\\fs84}}{WT}BATAS\\N{{\\fs120}}{Y}KECEPATANNYA?"),
        ("cuma#2", "lebih", f"{{\\fs84}}{WT}CUMA\\N{{\\fs150}}{Y}3 KM/JAM..."),
        ("lebih", "mobil", f"{{\\fs84}}{WT}LEBIH PELAN DARI\\N{{\\fs120}}{Y}ORANG JALAN\\NKAKI!"),
        ("mobil", "arnold#2", f"{{\\fs84}}{WT}MOBIL WAJIB\\N{{\\fs120}}{Y}DIKAWAL\\NPEJALAN KAKI"),
        ("mobil", "arnold#2", "UU Lokomotif 1865 (\"Red Flag Act\")", LBL),
        ("arnold#2", "tanpa", f"{{\\fs170}}{Y}ARNOLD?"),
        ("tanpa", "polisi", f"{{\\fs84}}{WT}TANPA\\N{{\\fs150}}{Y}PENGAWAL"),
        ("polisi", "naik", f"{{\\fs84}}{WT}POLISI\\N{{\\fs130}}{Y}MENGEJAR..."),
        ("naik", "dan", f"{{\\fs84}}{WT}...NAIK\\N{{\\fs170}}{Y}SEPEDA!"),
        ("naik", "naik+0.2", FLASH, {"raw": True}),
        ("naik", "dan", "±8 km, menurut Guinness World Records", LBL),
        ("dan", "ketangkep", f"{{\\fs190}}{Y}DAN..."),
        ("ketangkep", "follow", f"{{\\fs180}}{Y}KETANGKEP!"),
        ("ketangkep", "ketangkep+0.2", FLASH, {"raw": True}),
        ("ketangkep", "follow", "4 dakwaan, semua terbukti", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"Wolter": "Walter"}  # TTS spelling; the numbers are in NUMS
elif EP == "111":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.5, 30.0  # PAD 0,5 keeps the CTA under 3 s
    AUDIO = "vo111pad.wav"  # one v4 take, 30,64 s (TTS "Wai Kambas", "Sinsinati"); prep111.py vo grows the beats after
    # "Sumatra..." and "nama..." (30,99 s); plain pauses tightened, the dramatic ones after "ngepet...", "Sumatra...",
    # "nama..." and "kini..." kept whole; TARGET speeds the rest up a little
    TIGHT = {"ngepet": 1.0, "sumatra": 1.0, "nama": 1.0, "kini": 1.0, "nenek": 0.42}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # The Higgsfield images of this batch (generated via MCP, 10 Dec 2026, one rhino reference sheet), framed by
    # prep111.py: H2c (the rhino on a Lampung village road at dawn: the hook), H1 (villagers with torches and sticks),
    # H2 (the same road, wide), H3 (her portrait among ferns; H3c its cut on the head), H4 (keepers walk her down a
    # truck's ramp), H5 (Andalas by a cargo plane), H6 (three generations in a wallow; H6c its cut on Ratu). Real
    # footage: a wild boar (Pixabay 203472). skema111.py: langka (a class roll of rhino icons, ±34-47 left) and peta
    # (Cincinnati to Way Kambas).
    SHOTS = [
        (0, "babi", "img/H2c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("babi", "sampai", "clips/203472v.mp4", 0, "v", False, {"zoom": 0.06, "grade": "pop", "tag": "video stok: babi hutan"}),
        ("sampai", "subuhsubuh", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("subuhsubuh", "padahal", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("padahal", "salah", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("salah", "ia#3", "clips/skema_langka.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ia#3", "lalu", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("lalu", "jodohnya", "img/H3c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("jodohnya", "andalas", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("andalas", "dan", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("dan", "si", "img/H6c.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("si", "follow", "img/H6.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "img/H3.jpg", 0, "f", False, {"zoom": "pull", "grade": "base", "tag": "ilustrasi"}),
    ]
    TITLES = [
        (0, "babi", f"{{\\fs84}}{WT}WARGA LAMPUNG\\N{{\\fs110}}{Y}MENGIRA\\NBADAK INI..."),
        ("babi", "sampai", f"{{\\fs84}}{WT}...ADALAH\\N{{\\fs160}}{Y}BABI\\NNGEPET!"),
        ("babi", "babi+0.2", FLASH, {"raw": True}),
        ("sampai", "subuhsubuh", f"{{\\fs84}}{WT}SAMPAI SIAP\\N{{\\fs130}}{Y}BAWA\\NSENJATA!"),
        ("subuhsubuh", "keluyuran", f"{{\\fs84}}{WT}SUBUH-SUBUH\\N{{\\fs150}}{Y}PUKUL 04.00"),
        ("keluyuran", "padahal", f"{{\\fs84}}{WT}KELUYURAN DEKAT\\N{{\\fs120}}{Y}TN WAY\\NKAMBAS"),
        ("subuhsubuh", "padahal", "20 Sep 2005 · dekat Desa Braja Asri, Lampung Timur", LBL),
        ("padahal", "sumatra", f"{{\\fs120}}{Y}PADAHAL..."),
        ("sumatra", "salah", f"{{\\fs84}}{WT}IA\\N{{\\fs150}}{Y}BADAK\\NSUMATRA"),
        ("sumatra", "sumatra+0.2", FLASH, {"raw": True}),
        ("salah", "ia#3", f"{{\\fs84}}{WT}SALAH SATU HEWAN\\N{{\\fs120}}{Y}PALING LANGKA\\NDI DUNIA!"),
        ("ia#3", "lalu", f"{{\\fs84}}{WT}IA\\N{{\\fs130}}{Y}DISELAMATKAN"),
        ("ia#3", "lalu", "dibawa ke Suaka Rhino Sumatra, Way Kambas", LBL),
        ("lalu", "ratu", f"{{\\fs84}}{WT}LALU DIBERI\\N{{\\fs150}}{Y}NAMA..."),
        ("ratu", "jodohnya", f"{{\\fs190}}{Y}\"RATU\""),
        ("ratu", "ratu+0.2", FLASH, {"raw": True}),
        ("ratu", "jodohnya", "dari nama daerah Labuhan Ratu", LBL),
        ("jodohnya", "andalas", f"{{\\fs84}}{WT}JODOHNYA\\N{{\\fs130}}{Y}DARI\\NAMERIKA"),
        ("andalas", "dan", f"{{\\fs84}}{WT}BADAK JANTAN\\N{{\\fs150}}{Y}ANDALAS"),
        ("andalas", "dan", "lahir 2001 di Kebun Binatang Cincinnati · tiba 2007", LBL),
        ("dan", "si", f"{{\\fs84}}{WT}DAN\\N{{\\fs190}}{Y}KINI..."),
        ("si", "follow", f"{{\\fs84}}{WT}SI \"BABI NGEPET\"\\N{{\\fs120}}{Y}SUDAH JADI\\NNENEK!"),
        ("nenek", "nenek+0.2", FLASH, {"raw": True}),
        ("si", "follow", "cucu pertama lahir Nov 2023", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"Wai": "Way", "Sinsinati.": "Cincinnati."}  # TTS spelling
elif EP == "112":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.5, 30.0  # PAD 0,5 keeps the CTA under 3 s
    AUDIO = "vo112.mp3"  # one v4 take, 31,87 s (TTS "Cina", "programer", "onlain", "Fesbuk", "heker"); plain pauses
    # tightened, the dramatic ones after "joki...", "Rahasianya?", the third "Cina..." and "ternyata," kept whole;
    # TARGET speeds the rest up a little
    TIGHT = {"joki": 1.0, "rahasianya": 1.0, "cina#3": 1.0, "ternyata#2": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    STOK = "video stok, bukan Bob"
    # Real Pixabay footage opens the reel (a man at his desk from behind, hands typing on a laptop, an old map with the
    # lettering CHINA); the Higgsfield images of this batch (generated via MCP, 11 Dec 2026), framed by prep112.py:
    # H2b (Bob types at his desk, from behind), H2 (his boss gives a thumbs-up over the partition; H2m its cut on the
    # code monitor, H2c on the boss), H1 (feet on the desk, a kitten video on the left monitor; H1c its cut on the
    # kitten, H1f on the feet and the mug), H5 (the courier box with the login token), H3 (three engineers at night),
    # H4 (the security room's wall map with an arc from China to the US, the city names painted out; H4c its cut on
    # the arc). Bob never shows a face. skema112.py: jadwal (Bob's day as Verizon listed it) and gaji (five blocks of
    # salary, one goes to the firm in China).
    SHOTS = [
        (0, "ternyata", "clips/42305v.mp4", 0, "v", False, {"zoom": 0.05, "grade": "pop", "tag": STOK}),
        ("ternyata", "joki#2", "clips/136268v.mp4", 0, "v", False, {"zoom": 0.05, "grade": "pop", "tag": STOK}),
        ("joki#2", "sebut", "clips/30091v.mp4", 0, "v", False, {"zoom": 0.06, "grade": "pop", "tag": "video stok"}),
        ("sebut", "bosnya", "img/H2b.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("bosnya", "kodenya", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("kodenya", "selalu", "img/H2m.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("selalu", "padahal", "img/H2c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("padahal", "nonton", "img/H1.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("nonton", "belanja", "img/H1c.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("belanja", "rahasianya", "clips/skema_jadwal.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("rahasianya", "dia", "img/H5.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("dia", "cuma", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("cuma", "kantornya", "clips/skema_gaji.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kantornya", "dibobol", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("dibobol", "cina#3", "clips/27706.mp4", 1.0, "v", False, {"zoom": 0.0, "grade": "dim", "tag": "video stok"}),
        ("cina#3", "itu", "img/H4c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("itu", "follow", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "img/H1f.jpg", 0, "f", False, {"zoom": "pull", "grade": "base", "tag": "ilustrasi"}),
    ]
    TITLES = [
        (0, "ternyata", f"{{\\fs84}}{WT}KARYAWAN\\N{{\\fs150}}{Y}TERBAIK"),
        ("ternyata", "joki#2", f"{{\\fs84}}{WT}TERNYATA PAKAI\\N{{\\fs190}}{Y}JOKI..."),
        ("joki#2", "sebut", f"{{\\fs84}}{WT}JOKI DARI\\N{{\\fs190}}{Y}CHINA!"),
        ("joki#2", "joki#2+0.2", FLASH, {"raw": True}),
        ("sebut", "bosnya", f"{{\\fs84}}{WT}SEBUT SAJA\\N{{\\fs190}}{Y}\"BOB\""),
        ("sebut", "bosnya", "kasus nyata · diumumkan tim keamanan Verizon, Jan 2013", LBL),
        ("bosnya", "kodenya", f"{{\\fs84}}{WT}BOSNYA\\N{{\\fs150}}{Y}MEMUJI"),
        ("kodenya", "selalu", f"{{\\fs84}}{WT}KODENYA\\N{{\\fs190}}{Y}RAPI"),
        ("selalu", "padahal", f"{{\\fs84}}{WT}SELALU\\N{{\\fs120}}{Y}TEPAT WAKTU"),
        ("bosnya", "padahal", "penilaian kinerja: \"programmer terbaik di gedung\"", LBL),
        ("padahal", "nonton", f"{{\\fs84}}{WT}PADAHAL\\N{{\\fs130}}{Y}TIAP HARI..."),
        ("padahal", "padahal+0.2", FLASH, {"raw": True}),
        ("nonton", "belanja", f"{{\\fs84}}{WT}NONTON\\N{{\\fs120}}{Y}VIDEO KUCING"),
        ("belanja", "rahasianya", f"{{\\fs84}}{WT}JADWAL HARIAN\\N{{\\fs150}}{Y}\"BOB\""),
        ("belanja", "rahasianya", "jadwal menurut tim keamanan Verizon", LBL),
        ("rahasianya", "dia", f"{{\\fs130}}{Y}RAHASIANYA?"),
        ("rahasianya", "dia", "token login dikirim lewat kurir ke China", LBL),
        ("dia", "cuma", f"{{\\fs84}}{WT}BAYAR PERUSAHAAN\\N{{\\fs150}}{Y}DI CHINA"),
        ("dia", "cuma", "perusahaan konsultan di Shenyang, China", LBL),
        ("cuma", "kantornya", f"{{\\fs84}}{WT}CUMA\\N{{\\fs130}}{Y}1/5 GAJINYA"),
        ("cuma", "kantornya", "kurang dari seperlima, menurut laporan Verizon", LBL),
        ("kantornya", "dibobol", f"{{\\fs84}}{WT}KANTORNYA\\N{{\\fs130}}{Y}MENGIRA..."),
        ("dibobol", "ternyata#2", f"{{\\fs84}}{WT}DIBOBOL\\N{{\\fs130}}{Y}HACKER\\NCHINA!"),
        ("dibobol", "itu", "ada login VPN dari Shenyang, China", LBL),
        ("ternyata#2", "itu", f"{{\\fs130}}{Y}TERNYATA..."),
        ("itu", "follow", f"{{\\fs84}}{WT}ITU\\N{{\\fs150}}{Y}JOKINYA\\NBOB!"),
        ("itu", "itu+0.2", FLASH, {"raw": True}),
        ("itu", "follow", "akhirnya Bob dipecat", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"Cina!": "China!", "Cina,": "China,", "Cina...": "China...", "programer": "programmer", "onlain,": "online,",
           "Fesbuk...": "Facebook...", "heker": "hacker"}  # TTS spelling
elif EP == "113":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.5, 30.0  # PAD 0,5 keeps the CTA under 3 s
    AUDIO = "vo113.mp3"  # one v4 take, 32,84 s (TTS "hape", "lima ribu", "lima sampai sepuluh"); plain pauses
    # tightened, the dramatic ones after the first "HP...", "dewasa?", "mau..." and "sehari..." kept whole; TARGET
    # speeds the rest up a little
    TIGHT = {"hape": 1.0, "dewasa": 1.0, "mau": 1.0, "sehari": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay photos open the reel (a macaque reaching into a visitor's pocket, a macaque eating from its hands,
    # the Uluwatu cliff); the Higgsfield images of this batch (generated via MCP, 11 Dec 2026, one monkey reference
    # sheet), framed by prep113.py: H1 (THE MONKEY hugs a phone on the temple wall), H2 (a young one chews a hair
    # clip), H3 (the keeper, from behind, offers one cracker, the monkey looks away; H3c its cut on the monkey and the
    # phone), H4 (an egg for the phone), H5 (the keeper walks off with a basket of phones; H5c its cut on the basket),
    # H6 (the monkey eats the egg, a hand takes the phone back; H6c its cut on the hand). The keeper never shows a
    # face. skema113.py: hitung (the counter runs to 5.267) and rak (the monkeys' price shelf).
    SHOTS = [
        (0, "lalu", "img/4029536v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok: monyet ekor panjang di Bali"}),
        ("lalu", "di", "img/3541057v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "pop", "tag": "foto stok: monyet ekor panjang"}),
        ("di", "barang", "img/1542569v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok: tebing Uluwatu, Bali"}),
        ("barang", "peneliti", "img/H1.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("peneliti", "monyet#2", "clips/skema_hitung.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("monyet#2", "monyet#3", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("monyet#3", "incarannya", "img/2713264f.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok: monyet ekor panjang"}),
        ("incarannya", "kalau", "clips/skema_rak.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kalau", "dikasih", "img/H3c.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("dikasih", "tunggu", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("tunggu", "pawangnya", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("pawangnya", "lima#2", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("lima#2", "hape#5", "img/H5c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("hape#5", "ditebus", "img/H6c.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("ditebus", "follow", "img/H6.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "img/H1.jpg", 0, "f", False, {"zoom": "pull", "grade": "base", "tag": "ilustrasi"}),
    ]
    TITLES = [
        (0, "lalu", f"{{\\fs84}}{WT}MONYET BALI\\N{{\\fs110}}{Y}MENCURI HP..."),
        ("lalu", "di", f"{{\\fs84}}{WT}LALU NEGO\\N{{\\fs110}}{Y}TEBUSANNYA!"),
        ("nego", "nego+0.2", FLASH, {"raw": True}),
        ("di", "barang", f"{{\\fs84}}{WT}PURA\\N{{\\fs150}}{Y}ULUWATU"),
        ("barang", "peneliti", f"{{\\fs84}}{WT}BARANG CURIAN\\N{{\\fs110}}{Y}DITUKAR\\NMAKANAN"),
        ("peneliti", "monyet#2", f"{{\\fs84}}{WT}PENELITI\\N{{\\fs110}}{Y}MENCATAT..."),
        ("peneliti", "monyet#2", "Leca dkk., 2021 · Univ. Lethbridge & Univ. Udayana", LBL),
        ("monyet#2", "monyet#3", f"{{\\fs84}}{WT}MONYET MUDA\\N{{\\fs130}}{Y}ASAL COMOT"),
        ("monyet#2", "monyet#3", "jepit rambut, gantungan kunci, botol kosong", LBL),
        ("monyet#3", "incarannya", f"{{\\fs84}}{WT}MONYET\\N{{\\fs150}}{Y}DEWASA?"),
        ("incarannya", "kalau", f"{{\\fs84}}{WT}INCARANNYA\\N{{\\fs110}}{Y}BARANG MAHAL"),
        ("incarannya", "kalau", "\"mahal\" = hampir selalu ditebus", LBL),
        ("kalau", "dikasih", f"{{\\fs84}}{WT}KALAU YANG DIPEGANG\\N{{\\fs190}}{Y}HP?"),
        ("dikasih", "nggak", f"{{\\fs84}}{WT}DIKASIH\\N{{\\fs130}}{Y}SEDIKIT?"),
        ("nggak", "tunggu", f"{{\\fs84}}{WT}NGGAK\\N{{\\fs190}}{Y}MAU!"),
        ("tunggu", "pawangnya", f"{{\\fs84}}{WT}TUNGGU MAKANANNYA\\N{{\\fs150}}{Y}NAMBAH!"),
        ("tunggu", "tunggu+0.2", FLASH, {"raw": True}),
        ("tunggu", "pawangnya", "temuan peneliti: barang mahal ditahan sampai tawaran naik", LBL),
        ("pawangnya", "lima#2", f"{{\\fs84}}{WT}PAWANGNYA\\N{{\\fs130}}{Y}MENEBUS..."),
        ("lima#2", "hape#5", f"{{\\fs150}}{Y}5–10 HP\\N{{\\fs84}}{WT}SEHARI"),
        ("pawangnya", "hape#5", "kata pawang Pura Uluwatu (WSJ, 2025)", LBL),
        ("hape#5", "ditebus", f"{{\\fs84}}{WT}HP\\N{{\\fs190}}{Y}JUTAAN"),
        ("ditebus", "follow", f"{{\\fs84}}{WT}DITEBUS\\N{{\\fs120}}{Y}TELUR\\NDAN BUAH!"),
        ("ditebus", "ditebus+0.2", FLASH, {"raw": True}),
        ("ditebus", "follow", "tebusan yang dicatat peneliti: telur mentah, buah, biskuit", LB),  # LB: the fruit stays in view under the captions
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"hape...": "HP...", "hape,": "HP,", "hape?": "HP?", "hape": "HP"}  # TTS spelling; the numbers are in NUMS
elif EP == "116":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.5, 30.0  # PAD 0,5 keeps the CTA under 3 s
    AUDIO = "vo116.mp3"  # one v4 take, 34,08 s (TTS "jam dua pagi"); plain pauses tightened, the dramatic ones after
    # "hewan..." (hook) and the second "Natal..." (before the reveal) kept; TARGET speeds the rest up a little
    TIGHT = {"hewan": 0.4, "natal#2": 0.45}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay videos open the reel (4727: a dog running at the camera; 7544: a brick chimney on a roof); the
    # Higgsfield images of this batch (generated via MCP, 13 Dec 2026, one back/legs/hands reference sheet), framed by
    # prep116.py: H1 (THE MAN IN RED at the chimney of the house with the Christmas lights; H1c its cut on him), H2 (he
    # climbs the side gate), H3 (he has slid into the chimney), H4 (his legs dangle in the fireplace, presents untouched),
    # H5 (firefighters haul a rope over the chimney), H6 (handcuffed wrists in red sleeves), H7 (a wire reindeer on the
    # lawn; H7c its cut), H8 (his legs stick out of the chimney under the moon). He never shows a face.
    SHOTS = [
        (0, "lalu", "clips/4727.mp4", 8.0, "v", False, {"zoom": "punch", "pos": 0.2, "grade": "pop", "tag": "video stok"}),
        ("lalu", "jam", "clips/7544.mp4", 1.0, "v", False, {"zoom": "punch", "pos": 0.42, "grade": "pop", "tag": "video stok"}),
        ("jam", "menjelang", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("menjelang", "dia", "img/H1c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("dia", "lalu#2", "img/H2.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("lalu#2", "nyangkut#2", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("nyangkut#2", "polisi", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("polisi", "ujungnya", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("ujungnya", "diduga", "img/H6.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("diduga", "dikejar#2", "img/H6.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("dikejar#2", "polisi#2", "img/H7.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("polisi#2", "pesan", "img/H7c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("pesan", "kemungkinan", "img/H1.jpg", 0, "f", False, {"zoom": 0.12, "grade": "base", "tag": "ilustrasi"}),
        ("kemungkinan", "follow", "img/H8.jpg", 0, "f", False, {"zoom": 0.05, "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "img/H1c.jpg", 0, "f", False, {"zoom": "pull", "grade": "base", "tag": "ilustrasi"}),
    ]
    TITLES = [
        (0, "lalu", f"{{\\fs84}}{WT}PRIA INI\\N{{\\fs120}}{Y}KABUR\\NDIKEJAR..."),
        (0, "lalu", "ilustrasi kejadian: hewannya tidak disebut", LBL),
        ("lalu", "jam", f"{{\\fs84}}{WT}LALU NYANGKUT\\N{{\\fs120}}{Y}DI CEROBONG!"),
        ("nyangkut", "nyangkut+0.2", FLASH, {"raw": True}),
        ("jam", "menjelang", f"{{\\fs84}}{WT}JAM 2 PAGI\\N{{\\fs120}}{Y}JAKET MERAH"),
        ("jam", "dia", "Santa Clara County, California · 8 Des 2026", LBL),
        ("menjelang", "dia", f"{{\\fs84}}{WT}MENJELANG\\N{{\\fs150}}{Y}NATAL"),
        ("dia", "lalu#2", f"{{\\fs84}}{WT}MANJAT PAGAR\\N{{\\fs120}}{Y}NAIK ATAP..."),
        ("lalu#2", "nyangkut#2", f"{{\\fs84}}{WT}LALU MASUK\\N{{\\fs130}}{Y}CEROBONG"),
        ("nyangkut#2", "naik#2", f"{{\\fs170}}{Y}NYANGKUT!"),
        ("nyangkut#2", "nyangkut#2+0.2", FLASH, {"raw": True}),
        ("naik#2", "polisi", f"{{\\fs84}}{WT}NAIK NGGAK BISA\\N{{\\fs84}}{Y}TURUN NGGAK BISA"),
        ("polisi", "ujungnya", f"{{\\fs84}}{WT}DITARIK\\N{{\\fs130}}{Y}PAKAI TALI"),
        ("polisi", "ujungnya", "deputi sheriff + pemadam kebakaran", LBL),
        ("ujungnya", "dikejar#2", f"{{\\fs84}}{WT}DITANGKAP\\N{{\\fs110}}{Y}DIDUGA MAU\\NMENCURI"),
        ("ujungnya", "dikejar#2", "status: tersangka", LBL),
        ("dikejar#2", "polisi#2", f"{{\\fs84}}{WT}DIKEJAR\\N{{\\fs170}}{Y}APA?"),
        ("polisi#2", "pesan", f"{{\\fs84}}{WT}TEBAKAN POLISI:\\N{{\\fs120}}{Y}RUSA\\NSINTERKLAS"),
        ("polisi#2", "pesan", "\"We'd guess Dancer or Prancer.\" · Kantor Sheriff", LBL),
        ("pesan", "kemungkinan", f"{{\\fs84}}{WT}TURUN CEROBONG\\N{{\\fs84}}{Y}SEBELUM\\NMALAM NATAL?"),
        ("kemungkinan", "follow", f"{{\\fs84}}{WT}KEMUNGKINAN\\N{{\\fs120}}{Y}BUKAN\\NSINTERKLAS!"),
        ("bukan", "bukan+0.2", FLASH, {"raw": True}),
        ("kemungkinan", "follow", "\"...it's probably not Santa.\"", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {}  # "jam dua pagi" is in NUMS
elif EP == "117":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.5, 30.0  # PAD 0,5 keeps the CTA under 3 s
    AUDIO = "vo117c.wav"  # one v4 take, 35,04 s (TTS "Sosro bahu", numbers in words), "Dari situ" and "dan berhasil!"
    # cut by prep117.py vocut (33,5 s; BERHASIL! stays on screen); the pauses tightened, the sentence ends a little closer than usual, the dramatic ones after
    # "mobil..." (hook), "pinggir...", "malam..." and "tiang..." kept short; TARGET speeds the rest up
    TIGHT = {"mobil": 0.32, "pinggir": 0.32, "malam": 0.7, "tiang": 0.32, "tol": 0.26, "oli": 0.26, "dongkrak": 0.26,
             "bahu": 0.26, "derajat": 0.26, "lancar": 0.26, "tumpah": 0.26}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay videos open the reel (177412: a mechanic under an open hood; 220487: drone shot of an elevated road);
    # the Higgsfield images of this batch (generated via MCP, 13 Dec 2026, one engineer-and-car reference sheet),
    # framed by prep117.py: H1 (THE ENGINEER from behind beside THE CAR on a red jack, oil under the wheels; H1c its cut
    # on the jack and the oil), H2 (his hands push the fender, oil smears), H5 (two steel discs with oil between them),
    # H3 (night site, the pier head PARALLEL to the avenue), H4 (the same pier head turned ACROSS; H4b the traffic
    # under it), H6 (a modern elevated toll road in a tropical city), H7 (the car on its jack, a pier head behind).
    # The engineer never shows a face.
    SHOTS = [
        (0, "lalu", "clips/177412.mp4", 0.5, "v", False, {"zoom": "punch", "grade": "pop", "tag": "video stok"}),
        ("lalu", "mobilnya", "clips/220487.mp4", 1.0, "v", False, {"zoom": 0.06, "grade": "pop", "tag": "video stok"}),
        ("mobilnya", "disenggol", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("disenggol", "mobilnya#2", "img/H1c.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("mobilnya#2", "lahir", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("lahir", "lengan", "img/H5.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("lengan", "lalu#2", "img/H3.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("lalu#2", "jalan#2", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("jalan#2", "uji", "img/H4b.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("uji", "malam+0.15", "img/H3.jpg", 0, "f", False, {"zoom": 0.12, "grade": "base", "tag": "ilustrasi"}),
        ("malam+0.15", "manila", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("manila", "berawal", "img/H6.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("berawal", "follow", "img/H1c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "img/H7.jpg", 0, "f", False, {"zoom": "pull", "grade": "base", "tag": "ilustrasi"}),
    ]
    TITLES = [
        (0, "lalu", f"{{\\fs84}}{WT}INSINYUR INI\\N{{\\fs120}}{Y}BENERIN\\NMOBIL..."),
        ("lalu", "mobilnya", f"{{\\fs84}}{WT}LALU MEMUTAR\\N{{\\fs130}}{Y}JALAN TOL?!"),
        ("memutar", "memutar+0.2", FLASH, {"raw": True}),
        ("mobilnya", "disenggol", f"{{\\fs84}}{WT}DIDONGKRAK...\\N{{\\fs110}}{Y}LANTAI LICIN\\NKENA OLI"),
        ("mobilnya", "disenggol", "Tjokorda Raka Sukawati · 1974", LBL),
        ("disenggol", "mobilnya#2", f"{{\\fs84}}{WT}DISENGGOL\\N{{\\fs130}}{Y}SEDIKIT..."),
        ("mobilnya#2", "lahir", f"{{\\fs84}}{WT}MOBILNYA\\N{{\\fs170}}{Y}MUTER!"),
        ("muter", "muter+0.2", FLASH, {"raw": True}),
        ("lahir", "lengan", f"{{\\fs84}}{WT}LAHIR\\N{{\\fs140}}{Y}SOSROBAHU"),
        ("lahir", "lengan", "2 piringan baja Ø 80 cm + oli bertekanan", LBL),
        ("lengan", "lalu#2", f"{{\\fs84}}{WT}LENGAN BETON\\N{{\\fs170}}{Y}480 TON"),
        ("lengan", "lalu#2", "dicetak sejajar jalan", LBL),
        ("lalu#2", "jalan#2", f"{{\\fs84}}{WT}DIPUTAR\\N{{\\fs190}}{Y}90°"),
        ("diputar", "diputar+0.2", FLASH, {"raw": True}),
        ("jalan#2", "uji", f"{{\\fs84}}{WT}LALU LINTAS\\N{{\\fs130}}{Y}TETAP JALAN"),
        ("uji", "malam+0.15", f"{{\\fs84}}{WT}UJI PERTAMA\\N{{\\fs130}}{Y}JAM 10 MALAM"),
        ("uji", "manila", "27 Juli 1988 · tol Cawang–Tanjung Priok", LBL),
        ("malam+0.15", "manila", f"{{\\fs170}}{Y}BERHASIL!"),
        ("malam+0.15", "malam+0.35", FLASH, {"raw": True}),
        ("manila", "berawal", f"{{\\fs84}}{WT}MANILA:\\N{{\\fs150}}{Y}298 TIANG"),
        ("manila", "berawal", "juga Kuala Lumpur, Thailand, Singapura", LBL),
        ("berawal", "follow", f"{{\\fs84}}{WT}BERAWAL DARI\\N{{\\fs140}}{Y}OLI TUMPAH!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"lahir": "Lahir"}  # starts the sentence once "Dari situ" is cut; "Sosro bahu" and the numbers are in NUMS
elif EP == "118":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.5, 30.0  # PAD 0,5 keeps the CTA under 3 s
    AUDIO = "vo118.mp3"  # one v4 take, 32,96 s (TTS "Kolumbus", numbers in words); plain pauses tightened, the
    # dramatic ones after the first "tahun..." (hook), "maaf...", "Dendanya?", "dunianya?" and the third "tahun..."
    # kept short; TARGET speeds the rest up a little
    TIGHT = {"tahun": 0.45, "maaf": 0.4, "dendanya": 0.42, "dunianya": 0.4, "tahun#3": 0.4}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay photos open the reel (791884: hands holding an old closed book; 735075: a library RETURNS slot);
    # the Higgsfield images of this batch (generated via MCP, 14 Dec 2026, one borrower/book/parcel/librarian reference
    # sheet), framed by prep118.py: H1 (THE BORROWER from behind in his armchair, the book open at page three), H2 (he
    # walks away down a wet street, a blue-red glow far off), H3 (THE PARCEL in the return bin; H3c its cut on the
    # parcel), H4 (the librarian's hands unwrap it). The borrower never shows a face. skema118.py: kartu (the loan card
    # stamped MEI 1983, the years run on to 2026) and rekor (1667 -> 1956, 288 years).
    SHOTS = [
        (0, "perpustakaan", "img/791884v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("perpustakaan", "alasannya", "img/735075v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "pop", "tag": "foto stok"}),
        ("alasannya", "dia", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("dia", "bukunya", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("bukunya", "tahun#2", "clips/skema_kartu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tahun#2", "bukunya#2", "clips/1310.mp4", 1.0, "v", False, {"zoom": 0.04, "grade": "cold", "tag": "video stok"}),
        ("bukunya#2", "dibungkus", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("dibungkus", "dendanya", "img/H3c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("dendanya", "rekor", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("rekor", "telat#2", "img/5757815v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "foto stok: Cambridge, Inggris"}),
        ("telat#2", "juga", "clips/skema_rekor.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("juga", "nanti", "img/419254v.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "foto stok"}),
        ("nanti", "end", "clips/371110.mp4", 0.3, "v", False, {"zoom": 0.04, "grade": "pop", "tag": "video stok"}),
    ]
    TITLES = [
        (0, "perpustakaan", f"{{\\fs84}}{WT}ORANG INI\\N{{\\fs120}}{Y}BALIKIN BUKU"),
        ("perpustakaan", "alasannya", f"{{\\fs84}}{WT}TELAT\\N{{\\fs170}}{Y}43 TAHUN"),
        ("tahun", "tahun+0.2", FLASH, {"raw": True}),
        ("alasannya", "dia", f"{{\\fs84}}{WT}ALASANNYA:\\N{{\\fs110}}{Y}\"SAYA PEMBACA\\NLAMBAT!\""),
        ("lambat", "lambat+0.2", FLASH, {"raw": True}),
        ("dia", "bukunya", f"{{\\fs84}}{WT}MINTA MAAF...\\N{{\\fs110}}{Y}BIKIN POLISI\\NREPOT!"),
        ("dia", "bukunya", "isi suratnya, diterjemahkan", LBL),
        ("bukunya", "tahun#2", f"{{\\fs84}}{WT}HARUSNYA KEMBALI\\N{{\\fs150}}{Y}MEI 1983"),
        ("bukunya", "tahun#2", "Burlington Public Library, Massachusetts, AS (Scripps News, 4 Des 2026)", LBL),
        ("tahun#2", "bukunya#2", f"{{\\fs84}}{WT}2019: PERPUSTAKAAN\\N{{\\fs150}}{Y}MENYERAH"),
        ("tahun#2", "bukunya#2", "pencarian bukunya dihentikan", LBL),
        ("bukunya#2", "dendanya", f"{{\\fs84}}{WT}TIBA-TIBA MUNCUL\\N{{\\fs110}}{Y}DIBUNGKUS\\NKERTAS"),
        ("bukunya#2", "dendanya", "di kotak pengembalian buku", LBL),
        ("dendanya", "rekor", f"{{\\fs84}}{WT}DENDANYA?\\N{{\\fs220}}{Y}NOL"),
        ("nol", "nol+0.2", FLASH, {"raw": True}),
        ("dendanya", "rekor", "perpustakaannya sudah bebas denda", LBL),
        ("rekor", "telat#2", f"{{\\fs84}}{WT}REKOR\\N{{\\fs170}}{Y}DUNIA?"),
        ("telat#2", "juga", f"{{\\fs84}}{WT}TELAT\\N{{\\fs170}}{Y}288 TAHUN"),
        ("tahun#3", "tahun#3+0.2", FLASH, {"raw": True}),
        ("telat#2", "juga", "dipinjam 1667-68, kembali 1956 · Guinness World Records", LBL),
        ("juga", "nanti", f"{{\\fs84}}{WT}JUGA\\N{{\\fs120}}{Y}TANPA DENDA!"),
        ("juga", "nanti", "Sidney Sussex College, Cambridge", LBL),
        ("nanti", "follow", f"{{\\fs84}}{WT}NANTI SORE 17.00\\N{{\\fs120}}{Y}COLUMBUS\\NVS CABAI"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Kolumbus": "Columbus"}  # TTS spelling; the numbers are in NUMS
elif EP == "119":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.5, 30.0  # PAD 0,5 keeps the CTA under 3 s
    AUDIO = "vo119c.wav"  # one v4 take, 33,92 s (TTS "Kolumbus", "enam belas"); "Dia nulis:" cut by prep119.py vocut (32,82 s,
    # DIA NULIS: stays on screen); plain pauses tightened, the dramatic
    # ones after "sambal kita...", "Asia...", "Salah." and "cabe jawa..." kept short; TARGET speeds the rest up
    TIGHT = {"kita#2": 0.42, "asia": 0.36, "salah": 0.36, "jawa": 0.4}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (3381359: the bronze Columbus statue in Funchal, Madeira, its base inscribed
    # CRISTOVAO COLOMBO; 371110: real red chillies in a stone cobek, a vertical phone video); then 1305712 (a Borobudur
    # relief), 21198 (black peppercorns in a spoon) and 30090 (an old globe's Caribbean). The Higgsfield images of this
    # batch (generated via MCP, 14 Dec 2026, one admiral/logbook/chilli/cabya/cobek reference sheet), framed by
    # prep119.py: H1 (an ancient sambal ground without a single chilli), H2 (THE ADMIRAL from behind writing his log by
    # a candle, chillies and peppercorns on the table; H2c its cut on the table), H3 (a 16th-century Javanese jetty with
    # baskets of chillies, everyone seen from behind; H3c its cut on the baskets), H4 (cabe jawa spikes beside black
    # pepper). The admiral never shows a face. skema119.py: beda (cabai vs merica, CHILI PEPPER) and marga (cabe jawa and
    # merica in one genus, Piper).
    SHOTS = [
        (0, "terus", "img/3381359v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok: patung Columbus, Madeira"}),
        ("terus", "nenek", "clips/371110.mp4", 0.0, "v", False, {"zoom": 0.05, "grade": "pop", "tag": "video stok"}),
        ("nenek", "dulu", "img/1305712v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "foto stok: relief Borobudur"}),
        ("dulu", "nggak", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("nggak", "kolumbus#2", "img/H1c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("kolumbus#2", "malah", "clips/21198v.mp4", 0, "v", False, {"zoom": 0.05, "grade": "base", "tag": "video stok"}),
        ("malah", "ini", "clips/30090v.mp4", 0, "v", False, {"zoom": 0.05, "grade": "base", "tag": "video stok: bola dunia"}),
        ("ini", "lebih", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("lebih", "salah", "img/H2c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("salah", "abad", "clips/skema_beda.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("abad", "membawanya", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("membawanya", "namanya#2", "img/H3c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("namanya#2", "cabya", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("cabya", "sepupunya", "img/H4c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("sepupunya", "follow", "clips/skema_marga.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "clips/371110.mp4", 6.0, "v", False, {"zoom": "pull", "grade": "pop", "tag": "video stok"}),
    ]
    TITLES = [
        (0, "terus", f"{{\\fs84}}{WT}COLUMBUS NYICIP\\N{{\\fs170}}{Y}CABAI"),
        ("terus", "nenek", f"{{\\fs84}}{WT}TERUS DINAMAI\\N{{\\fs150}}{Y}\"MERICA\"?!"),
        ("merica", "merica+0.2", FLASH, {"raw": True}),
        ("nenek", "dulu", f"{{\\fs84}}{WT}NENEK MOYANG\\N{{\\fs150}}{Y}KITA JUGA!"),
        ("dulu", "kolumbus#2", f"{{\\fs84}}{WT}SAMBAL ZAMAN DULU\\N{{\\fs130}}{Y}TANPA CABAI"),
        ("cabai#2", "cabai#2+0.2", FLASH, {"raw": True}),
        ("dulu", "kolumbus#2", "sebelum abad 16, cabai belum ada di Nusantara", LBL),
        ("kolumbus#2", "malah", f"{{\\fs84}}{WT}1492: BURU\\N{{\\fs130}}{Y}MERICA ASIA"),
        ("malah", "ini", f"{{\\fs84}}{WT}MALAH NYASAR\\N{{\\fs150}}{Y}KE KARIBIA"),
        ("ini", "salah", f"{{\\fs70}}{WT}DIA NULIS:\\N{{\\fs84}}{Y}\"INI MERICA MEREKA,\\NLEBIH BERHARGA\\NDARI MERICA!\""),
        ("ini", "salah", "catatan Columbus, 15 Jan 1493 (diterjemahkan)", LBL),
        ("salah", "tapi", f"{{\\fs190}}{Y}SALAH!"),
        ("salah", "salah+0.2", FLASH, {"raw": True}),
        ("tapi", "abad", f"{{\\fs84}}{WT}NAMANYA NEMPEL:\\N{{\\fs130}}{Y}CHILI PEPPER"),
        ("salah", "abad", "cabai: Capsicum · merica: Piper nigrum", LBL),
        ("abad", "namanya#2", f"{{\\fs84}}{WT}ABAD 16: CABAI\\N{{\\fs130}}{Y}MASUK\\NNUSANTARA"),
        ("abad", "namanya#2", "dibawa pelaut Portugis & Spanyol (Fadly Rahman, Jalur Rempah)", LBL),
        ("namanya#2", "sepupunya", f"{{\\fs84}}{WT}NAMANYA DARI\\N{{\\fs150}}{Y}\"CABYA\""),
        ("namanya#2", "sepupunya", "cabya = cabe jawa · prasasti Jawa Kuno, abad 10", LBL),
        ("sepupunya", "follow", f"{{\\fs84}}{WT}SEPUPUNYA\\N{{\\fs170}}{Y}MERICA!"),
        ("sepupunya", "sepupunya+0.2", FLASH, {"raw": True}),
        ("sepupunya", "follow", "cabe jawa & merica: satu marga, Piper", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"Kolumbus": "Columbus"}  # TTS spelling; "enam belas" is in NUMS
elif EP == "120":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0  # PAD 0,4 keeps the CTA near 3 s
    AUDIO = "vo120.mp3"  # one v4 take, 30,24 s (TTS "dua ratus lima puluh", "Jon Gurden"; Scribe heard "John Gurdon")
    TIGHT = None  # the take is kept whole; TARGET speeds it up about 2 %
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (683553: a 1961 English school exam paper with red BAD marks, names blurred;
    # 215471: a schoolboy writing in class; 1356450: a Nobel medal); later 35103 (real tadpoles), 5757815 (Cambridge
    # from the air) and 144021 (gloved hands on a forearm: the 0-s clip of #121, teased by the CTA). The Higgsfield
    # images of this batch (generated via MCP, 15 Dec 2026, one schoolboy/report reference sheet), framed by
    # prep120.py: H1 (the exam hall from behind), H2/H2c (science taken away, a Latin grammar pushed in), H3 (a young
    # scientist from behind at the Oxford microscope), H3b (a pipette on a frog egg), H4 (the report under a lamp),
    # H5/H5c (the report framed in an empty Cambridge office). No face of Gurdon ever shows. skema120.py: peringkat
    # (250 dots over the darkened exam hall, the last one red) and tukar (a gut-cell nucleus moved into an egg).
    SHOTS = [
        (0, "jadi", "img/683553v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok: kertas ujian Inggris, 1961"}),
        ("jadi", "dia", "clips/215471.mp4", 1.0, "v", False, {"zoom": 0.05, "grade": "pop", "pos": 0.66, "tag": "video stok"}),
        ("dia", "nilai", "img/1356450v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "pop", "tag": "foto stok: medali Nobel"}),
        ("nilai", "dari", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dari", "sains", "clips/skema_peringkat.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("sains", "dia#2", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dia#2", "tapi", "img/H2c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("tapi", "dia#3", "img/H3.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dia#3", "pakai", "img/H3b.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("pakai", "dan", "clips/skema_tukar.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dan", "rapor#2", "clips/35103.mp4", 2.0, "v", False, {"zoom": 0.06, "grade": "pop", "pos": 0.35, "tag": "video stok: kecebong"}),
        ("rapor#2", "dia#4", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("dia#4", "di#2", "img/H5.jpg", 0, "f", False, {"zoom": 0.06, "grade": "base", "tag": "ilustrasi"}),
        ("di#2", "di#3", "img/H5c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("di#3", "follow", "img/5757815v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok: Cambridge, Inggris"}),
        ("follow", "end", "clips/144021.mp4", 0.5, "v", False, {"zoom": "pull", "grade": "pop", "pos": 0.33, "tag": "video stok"}),
    ]
    TITLES = [
        (0, "jadi", f"{{\\fs84}}{WT}GURUNYA NULIS\\N{{\\fs150}}{Y}DI RAPOR:"),
        ("jadi", "dia", f"{{\\fs84}}{WT}\"JADI ILMUWAN?\\N{{\\fs170}}{Y}KONYOL!\""),
        ("jadi", "dia", "rapor 1949: \"...this is quite ridiculous\"", LBL),
        ("konyol", "konyol+0.2", FLASH, {"raw": True}),
        ("dia", "nilai", f"{{\\fs84}}{WT}DIA MALAH\\N{{\\fs130}}{Y}MENANG\\NNOBEL"),
        ("nilai", "dari", f"{{\\fs84}}{WT}NILAI BIOLOGINYA\\N{{\\fs150}}{Y}PALING\\NBUNCIT..."),
        ("nilai", "dari", "Eton, Inggris, 1949", LBL),
        ("dari", "sains", f"{{\\fs84}}{WT}DARI\\N{{\\fs190}}{Y}250\\N{{\\fs84}}{WT}ANAK!"),
        ("dari", "sains", "1 ujiannya: nilai 2 dari 50", LBL),
        ("sains", "dia#2", f"{{\\fs84}}{WT}SAINS\\N{{\\fs170}}{Y}DICABUT"),
        ("dia#2", "tapi", f"{{\\fs84}}{WT}DISURUH BELAJAR\\N{{\\fs170}}{Y}LATIN"),
        ("sains", "tapi", "rapor: \"...sheer waste of time\"", LBL),
        ("tapi", "dia#3", f"{{\\fs84}}{WT}TAPI\\N{{\\fs130}}{Y}JOHN GURDON\\N{{\\fs84}}{WT}NEKAT"),
        ("tapi", "dia#3", "Oxford: pindah ke zoologi", LBL),
        ("dia#3", "pakai", f"{{\\fs84}}{WT}GANTI INTI\\N{{\\fs130}}{Y}TELUR\\NKATAK"),
        ("pakai", "dan", f"{{\\fs84}}{WT}PAKAI INTI\\N{{\\fs130}}{Y}SEL USUS..."),
        ("dia#3", "dan", "Oxford, 1962 · katak Xenopus", LBL),
        ("dan", "rapor#2", f"{{\\fs84}}{WT}TETAP JADI\\N{{\\fs160}}{Y}KECEBONG!"),
        ("kecebong", "kecebong+0.2", FLASH, {"raw": True}),
        ("dan", "rapor#2", "sel dewasa bisa di-\"reset\" → Nobel 2012", LBL),
        ("rapor#2", "dia#4", f"{{\\fs84}}{WT}RAPOR\\N{{\\fs190}}{Y}ITU?"),
        ("dia#4", "di#3", f"{{\\fs84}}{WT}DIA BINGKAI\\N{{\\fs120}}{Y}DI ATAS\\NMEJANYA"),
        ("dia#4", "di#3", "katanya: \"for my amusement\"", LBL),
        ("di#3", "follow", f"{{\\fs84}}{WT}DI INSTITUT\\N{{\\fs120}}{Y}YANG PAKAI\\NNAMANYA!"),
        ("namanya", "namanya+0.2", FLASH, {"raw": True}),
        ("di#3", "follow", "Gurdon Institute, Cambridge (sejak 2004)", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "nanti sore: dokter ngerok lengannya sendiri", LBL),
    ]
    FIX = {"Jon": "John", "Gurden": "Gurdon"}  # TTS spelling; "dua ratus lima puluh" is in NUMS
elif EP == "121":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.5, 30.0
    AUDIO = "vo121.mp3"  # one v4 take, 33,52 s (TTS "U-En-Es", "beta endorfin"; Scribe heard "UNS", "Vietnam" right);
    # plain pauses tightened, the dramatic ones after "sendiri...", "diadili!", "kita?" and "merembes..." kept short;
    # TARGET speeds the rest up
    TIGHT = {"sendiri": 0.3, "diteliti": 0.26, "diadili": 0.3, "kita": 0.3, "angin": 0.26, "merembes": 0.3,
             "lainnya": 0.22, "naik": 0.26, "enak": 0.28}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (144021: gloved hands on a forearm; 262188: a petri dish under a microscope);
    # later 28236 (rain on a window), 2090575 (coconut oil), 275984 (microscope objectives); the CTA returns to 144021
    # so the end runs into the start. The Higgsfield images of this batch (generated via MCP, 15 Dec 2026, one
    # doctor's-arm/coin/saucer/sarong reference sheet), framed by prep121.py: H1/H1c (a 1970s American exam room, a
    # child's T-shirt, a coin and oil on the couch; no child), H2 (the courtroom, a couple from behind), H3 (kerokan on a
    # rainy night, from behind), H4 (the doctor scraping his own upper arm), H6 (resting after kerokan). No face shows.
    # skema121.py: kulit (skin cross-section: capillaries widen, red cells seep out), stempel (KULIT TIDAK RUSAK on
    # H4c), endorfin (beta-endorphin with a rising arrow on the darkened H6).
    SHOTS = [
        (0, "lalu", "clips/144021.mp4", 0.3, "v", False, {"zoom": "punch", "grade": "pop", "pos": 0.33, "tag": "video stok, bukan dr. Didik"}),
        ("lalu", "di", "clips/262188.mp4", 2.0, "v", False, {"zoom": 0.06, "grade": "base", "pos": 0.5, "tag": "video stok"}),
        ("di", "dikira", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dikira", "orang", "img/H1c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("orang", "buat#2", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("buat#2", "obat", "clips/28236.mp4", 2.0, "v", False, {"zoom": 0.05, "grade": "base", "tag": "video stok"}),
        ("obat", "dokter#2", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("dokter#2", "minyak", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("minyak", "bukan", "img/2090575v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok: minyak kelapa"}),
        ("bukan", "pembuluh", "img/275984v.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "foto stok: mikroskop"}),
        ("pembuluh", "tapi", "clips/skema_kulit.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tapi", "riset", "clips/skema_stempel.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("riset", "pantesan", "clips/skema_endorfin.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("pantesan", "follow", "img/H6.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("follow", "end", "clips/144021.mp4", 0.0, "v", False, {"zoom": "pull", "grade": "pop", "pos": 0.33, "tag": "video stok"}),
    ]
    TITLES = [
        (0, "lalu", f"{{\\fs84}}{WT}DOKTER INI\\N{{\\fs130}}{Y}NGEROKIN\\N{{\\fs76}}{WT}LENGANNYA SENDIRI"),
        ("lalu", "di", f"{{\\fs84}}{WT}LALU KULITNYA\\N{{\\fs130}}{Y}DIBOLONGIN\\N{{\\fs76}}{WT}BUAT DITELITI!"),
        ("dibolongin", "dibolongin+0.2", FLASH, {"raw": True}),
        ("di", "orang", f"{{\\fs76}}{WT}DI AMERIKA, KEROKAN\\N{{\\fs110}}{Y}DIKIRA\\NPENYIKSAAN ANAK"),
        ("di", "orang", "kerokan ala Vietnam (cạo gió) · Pediatrics 1976", LBL),
        ("orang", "buat#2", f"{{\\fs84}}{WT}ORANG TUANYA\\N{{\\fs170}}{Y}DIADILI!"),
        ("diadili", "diadili+0.2", FLASH, {"raw": True}),
        ("orang", "buat#2", "dilaporkan majalah TIME, 29 Des 1980", LBL),
        ("buat#2", "obat", f"{{\\fs170}}{Y}BUAT KITA?"),
        ("obat", "dokter#2", f"{{\\fs84}}{WT}OBAT\\N{{\\fs150}}{Y}MASUK ANGIN"),
        ("dokter#2", "minyak", f"{{\\fs84}}{WT}DR. DIDIK\\N{{\\fs110}}{Y}GUNAWAN\\NTAMTOMO"),
        ("dokter#2", "minyak", "FK UNS Solo · lengan atasnya sendiri, 2004", LBL),
        ("minyak", "bukan", f"{{\\fs84}}{WT}KOIN +\\N{{\\fs130}}{Y}MINYAK\\NKELAPA"),
        ("bukan", "pembuluh", f"{{\\fs190}}{Y}BUKAN\\NANGIN!"),
        ("bukan", "pembuluh", "1 jam setelah dikerok: biopsi kulit 8 mm", LBL),
        ("pembuluh", "darah", f"{{\\fs84}}{WT}PEMBULUH KAPILER\\N{{\\fs150}}{Y}MELEBAR"),
        ("darah", "tapi", f"{{\\fs84}}{WT}DARAH\\N{{\\fs150}}{Y}MEREMBES..."),
        ("pembuluh", "tapi", "plus radang ringan", LBL),
        ("tapi", "riset", f"{{\\fs84}}{WT}TAPI KULIT\\N{{\\fs150}}{Y}NGGAK\\NRUSAK"),
        ("tapi", "riset", "Tamtomo, Cermin Dunia Kedokteran 160 (2008)", LBL),
        ("riset", "pantesan", f"{{\\fs84}}{WT}RISET LAIN:\\N{{\\fs110}}{Y}BETA-ENDORFIN\\N{{\\fs84}}{WT}NAIK"),
        ("riset", "pantesan", "pereda nyeri alami tubuh · 38 perempuan, 2005", LBL),
        ("pantesan", "follow", f"{{\\fs84}}{WT}PANTESAN HABIS\\N{{\\fs130}}{Y}DIKEROK\\NENAK!"),
        ("enak", "enak+0.2", FLASH, {"raw": True}),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"U-En-Es": "UNS"}  # TTS spelling
elif EP == "122":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo122.mp3"  # one v4 take, 32,48 s (TTS "Seratus dua puluh", "Ikea"; Scribe heard "120", "IKEA" right);
    # plain pauses tightened, the beats after "maraton...", "Medalinya?" and "mini..." kept; TARGET speeds the rest up
    TIGHT = {"maraton": 0.3, "ikea": 0.3, "putaran": 0.2, "kasir": 0.3, "aneh": 0.22, "piring": 0.26, "pecah": 0.2,
             "ganti": 0.3, "capek": 0.24, "pajangan": 0.3, "juaranya": 0.24, "sendiri": 0.3, "medalinya": 0.3,
             "mini": 0.3, "sendiri#2": 0.3}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (15741: a city marathon from behind; 4864033: a furniture showroom, under the
    # red dot that falls on Croydon in skema_toko); later 197209 (a real warehouse aisle of flat-pack boxes), 2269591 (a
    # bedroom display, wall text blurred), 3684076 (a marathon medal) and 110536 (a Komodo close-up: the 0-s clip of
    # #123, teased by the CTA). The Higgsfield images of this batch (generated via MCP, 16 Dec 2026, one runner/winner/
    # medal reference sheet), framed by prep122.py: H1 (runners from behind past bedroom displays), H2/H2c/H2b (the
    # tableware aisle, single file), H3 (plates wobbling, orange shoes rushing past), H4 (face down on a display bed),
    # H5 (the winner from behind breaks the tape at the tills), H6 (the mini chair in a palm), kit (the flat-pack
    # medal kit from the reference sheet), H6b (the assembled chair on the yellow vest). No runner's face shows.
    # skema122.py: toko (showroom + UK inset, red dot on Croydon) and putaran (store plan, route, lap counter 1 -> 34).
    SHOTS = [
        (0, "di", "clips/15741.mp4", 2.0, "v", False, {"zoom": "punch", "grade": "pop", "pos": 0.5, "tag": "video stok: lomba maraton lain"}),
        ("di", "empat", "clips/skema_toko.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok: showroom, bukan IKEA Croydon · skema"}),
        ("empat", "lewat", "clips/skema_putaran.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("lewat", "dapur", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("dapur", "gudang", "img/H2c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("gudang", "aturannya", "clips/197209.mp4", 3.0, "v", False, {"zoom": 0.06, "grade": "pop", "pos": 0.5, "tag": "video stok: gudang furnitur"}),
        ("aturannya", "dilarang", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dilarang", "barang", "img/H2b.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("barang", "capek", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("capek", "boleh", "img/2269591v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "foto stok: kamar pajangan"}),
        ("boleh", "juaranya", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("juaranya", "medalinya", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi, bukan Marcus Forsman"}),
        ("medalinya", "kursi", "img/3684076v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok: medali maraton lain"}),
        ("kursi", "yang", "img/H6.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("yang", "sendiri#2", "img/kit.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("sendiri#2", "follow", "img/H6b.jpg", 0, "f", False, {"zoom": 0.06, "grade": "warm", "tag": "ilustrasi"}),
        ("follow", "end", "clips/110536.mp4", 0.0, "v", False, {"zoom": "pull", "grade": "pop", "pos": 0.55, "tag": "video stok"}),
    ]
    TITLES = [
        (0, "di", f"{{\\fs150}}{Y}120 ORANG\\N{{\\fs84}}{WT}LARI MARATON..."),
        ("di", "empat", f"{{\\fs84}}{WT}DI DALAM\\N{{\\fs150}}{Y}TOKO IKEA!"),
        ("ikea", "ikea+0.2", FLASH, {"raw": True}),
        ("di", "empat", "IKEA Croydon, London · 13 Des 2026", LBL),
        ("empat", "lewat", f"{{\\fs84}}{WT}42 KILOMETER\\N{{\\fs150}}{Y}34 PUTARAN"),
        ("empat", "lewat", "toko 25.000 m² · total 42,2 km", LBL),
        ("lewat", "dapur", f"{{\\fs84}}{WT}LEWAT\\N{{\\fs170}}{Y}KASUR"),
        ("dapur", "gudang", f"{{\\fs170}}{Y}DAPUR"),
        ("gudang", "kasir", f"{{\\fs170}}{Y}GUDANG"),
        ("kasir", "aturannya", f"{{\\fs84}}{WT}SAMPAI\\N{{\\fs170}}{Y}KASIR!"),
        ("aturannya", "dilarang", f"{{\\fs84}}{WT}ATURANNYA\\N{{\\fs170}}{Y}ANEH"),
        ("dilarang", "barang", f"{{\\fs84}}{WT}DILARANG\\N{{\\fs150}}{Y}NYALIP\\N{{\\fs76}}{WT}DI AREA PIRING"),
        ("dilarang", "barang", "di bagian dapur & pecah belah", LBL),
        ("barang", "capek", f"{{\\fs84}}{WT}BARANG PECAH?\\N{{\\fs150}}{Y}WAJIB\\NGANTI!"),
        ("ganti", "ganti+0.2", FLASH, {"raw": True}),
        ("barang", "capek", "peserta tanda tangan formulir", LBL),
        ("capek", "boleh", f"{{\\fs170}}{Y}CAPEK?"),
        ("boleh", "juaranya", f"{{\\fs84}}{WT}BOLEH REBAHAN\\N{{\\fs120}}{Y}DI KASUR\\NPAJANGAN"),
        ("boleh", "juaranya", "sofa, kursi & kasur pajangan boleh dipakai istirahat", LBL),
        ("juaranya", "mantan", f"{{\\fs170}}{Y}JUARANYA?"),
        ("mantan", "medalinya", f"{{\\fs84}}{WT}MANTAN\\N{{\\fs130}}{Y}KARYAWAN\\NIKEA"),
        ("mantan", "medalinya", "Marcus Forsman (Swedia) · 3 jam 17 menit 40 detik", LBL),
        ("medalinya", "kursi", f"{{\\fs160}}{Y}MEDALINYA?"),
        ("kursi", "yang", f"{{\\fs84}}{WT}KURSI\\N{{\\fs170}}{Y}MINI..."),
        ("yang", "follow", f"{{\\fs84}}{WT}YANG HARUS\\N{{\\fs150}}{Y}DIRAKIT\\NSENDIRI!"),
        ("sendiri#2", "sendiri#2+0.2", FLASH, {"raw": True}),
        ("yang", "follow", "+ semua yang finis ditraktir bakso khas IKEA", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "nanti sore: komodo ngajak tarik-tarikan", LBL),
    ]
    FIX = {"Ikea!": "IKEA!", "Ikea": "IKEA"}  # TTS spelling (captions are upper case anyway); the numbers are in NUMS
elif EP == "123":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.3  # 30,3 s keeps the tempo under 1,08
    AUDIO = "vo123.mp3"  # one v4 take, 34,88 s (TTS "Frisbi", "Dua tahun"; Scribe heard "Frisbee", "Kraken", "Sobat" right);
    # plain pauses tightened, the beats after "penjaganya...", "direkam..." and "tuanya?" kept short; TARGET speeds the rest up
    TIGHT = {"penjaganya": 0.3, "tarik-tarikan": 0.22, "anjing": 0.24, "frisbi": 0.12, "sepatu": 0.12, "ember": 0.2,
             "mainin": 0.24, "kerbau": 0.26, "kira": 0.12, "berburu": 0.26, "direkam": 0.26, "kesimpulannya": 0.16,
             "main": 0.26, "kraken": 0.16, "indonesia": 0.26, "tuanya": 0.26, "indonesia#2": 0.22, "sobat": 0.26}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (110536: a Komodo close-up, tongue out; 2324160: a handkerchief in a back
    # pocket); later 2556820 (two retrievers in a tug-of-war), 167283 (a Komodo at a carcass), 167290 (a Komodo resting),
    # 167285 (a Komodo in a zoo); the CTA returns to 110536 so the end runs into the start. The Higgsfield images of this
    # batch (generated via MCP, 16 Dec 2026, one dragon/keeper/toys/hatchling reference sheet), framed by prep123.py:
    # H1 (tug-of-war with the keeper's handkerchief), H2/H2c (the dragon carries a red Frisbee), H3 (a 1990s camcorder
    # films the dragon nudging a bucket), H4 (the dragon pulls the handkerchief from the keeper's back pocket), H5 (a
    # hatchling on its egg). No keeper's face shows. skema123.py: dc (world map, red dot falls on Washington DC, 1992)
    # and hadiah (red dot falls on Indonesia, a dashed arc to Washington DC, cards FRIENDTY and SOBAT; SOBAT lights up).
    SHOTS = [
        (0, "sapu", "clips/110536.mp4", 0.0, "v", False, {"zoom": "punch", "grade": "pop", "pos": 0.55, "tag": "video stok, bukan Kraken"}),
        ("sapu", "lalu", "img/2324160v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "pop", "tag": "foto stok"}),
        ("lalu", "kayak", "img/H1.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("kayak", "frisbi", "img/2556820v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok"}),
        ("frisbi", "semua", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("semua", "padahal", "img/H2c.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("padahal", "ilmuwan", "clips/167283.mp4", 1.0, "v", False, {"zoom": 0.06, "grade": "pop", "pos": 0.55, "tag": "video stok: komodo liar"}),
        ("ilmuwan", "dua", "clips/167290.mp4", 2.0, "v", False, {"zoom": 0.06, "grade": "pop", "pos": 0.45, "tag": "video stok"}),
        ("dua", "kesimpulannya", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("kesimpulannya", "namanya", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("namanya", "yang", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("yang", "orang", "clips/skema_dc.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("orang", "hadiah", "clips/167285.mp4", 3.0, "v", False, {"zoom": 0.06, "grade": "pop", "pos": 0.45, "tag": "video stok: komodo di kebun binatang"}),
        ("hadiah", "follow", "clips/skema_hadiah.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "clips/110536.mp4", 0.0, "v", False, {"zoom": "pull", "grade": "pop", "pos": 0.55, "tag": "video stok"}),
    ]
    TITLES = [
        (0, "sapu", f"{{\\fs84}}{WT}KOMODO INI\\N{{\\fs170}}{Y}NYOLONG..."),
        ("sapu", "lalu", f"{{\\fs84}}{WT}SAPU TANGAN DARI\\N{{\\fs120}}{Y}SAKU\\NPENJAGANYA"),
        ("lalu", "kayak", f"{{\\fs84}}{WT}LALU NGAJAK\\N{{\\fs130}}{Y}TARIK-\\NTARIKAN!"),
        ("tarik-tarikan", "tarik-tarikan+0.2", FLASH, {"raw": True}),
        ("lalu", "kayak", "Kebun Binatang Nasional Smithsonian, Washington DC", LBL),
        ("kayak", "frisbi", f"{{\\fs84}}{WT}KAYAK\\N{{\\fs150}}{Y}ANAK\\NANJING!"),
        ("frisbi", "semua", f"{{\\fs110}}{Y}FRISBEE,\\NSEPATU,\\NEMBER..."),
        ("semua", "padahal", f"{{\\fs84}}{WT}SEMUA\\N{{\\fs150}}{Y}DIA\\NMAININ"),
        ("padahal", "ilmuwan", f"{{\\fs84}}{WT}PADAHAL BISA\\N{{\\fs120}}{Y}MEMANGSA\\NKERBAU"),
        ("padahal", "ilmuwan", "Smithsonian: mangsanya bisa sebesar kuda & kerbau", LBL),
        ("ilmuwan", "dua", f"{{\\fs84}}{WT}ILMUWAN KIRA REPTIL\\N{{\\fs110}}{Y}CUMA MIKIR\\NBERBURU"),
        ("dua", "kesimpulannya", f"{{\\fs150}}{Y}2 TAHUN\\N{{\\fs84}}{WT}DIREKAM..."),
        ("dua", "namanya", "Burghardt dkk., 2002 · 31 sesi", LBL),
        ("kesimpulannya", "namanya", f"{{\\fs76}}{WT}KESIMPULANNYA: KOMODO\\N{{\\fs130}}{Y}JUGA BISA\\NMAIN!"),
        ("main", "main+0.2", FLASH, {"raw": True}),
        ("namanya", "yang", f"{{\\fs84}}{WT}NAMANYA\\N{{\\fs170}}{Y}KRAKEN"),
        ("yang", "orang", f"{{\\fs76}}{WT}KOMODO PERTAMA YANG MENETAS\\N{{\\fs120}}{Y}DI LUAR\\NINDONESIA"),
        ("namanya", "orang", "13 Sep 1992, Amerika Serikat", LBL),
        ("orang", "hadiah", f"{{\\fs84}}{WT}ORANG\\N{{\\fs170}}{Y}TUANYA?"),
        ("hadiah", "salah", f"{{\\fs84}}{WT}HADIAH DARI\\N{{\\fs140}}{Y}INDONESIA"),
        ("salah", "follow", f"{{\\fs76}}{WT}SALAH SATUNYA BERNAMA\\N{{\\fs170}}{Y}SOBAT!"),
        ("sobat", "sobat+0.2", FLASH, {"raw": True}),
        ("hadiah", "follow", "1988: Friendty & Sobat", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok pagi: fakta unik baru", LBL),
    ]
    FIX = {"Frisbi,": "Frisbee,"}  # TTS spelling; "dua tahun" is in NUMS
elif EP == "124":
    STYLE, LUFS, PAD, TIGHT, TARGET = 2, -15, 0.4, None, 30.0
    AUDIO = "vo124.mp3"  # one v4 take, 30,04 s (TTS "nge-sken", "barkod", "di-sken", "hape"; Scribe heard "nge-scan",
    # "barcode", "di-scan", "hp" right); the take's own pauses stay (TIGHT None), TARGET speeds it up about 1,5 %
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (21117: a supermarket checkout, the shop signs blurred; 5983140: a gloved hand
    # with a handheld scanner, under the red dot that falls on Troy, Ohio in skema_troy; 3671507: gum pellets from a foil
    # bag); later 35591 (a person drawing lines in sand), 159164 (busy checkouts) and 50628 (hands counting dollars,
    # under skema_paten); the CTA ends on 31701 (a long queue behind railings), the 0-s clip of #125, at the frame #125
    # opens on. The Higgsfield images of this batch (generated via MCP, 17 Dec 2026, one cashier/gum/sand reference
    # sheet), framed by prep124.py: H1 (four finger grooves in Miami sand), H2 (a 1950s workbench, codes on graph paper,
    # a dead reader), H3 (the 1974 checkout from behind), H4 (the gum pack, barcode end to camera), H5/H5c (the pack
    # over the red laser window). No face shows. skema124.py: troy (US map card, red dot on Troy), tahun (1949 -> 1974),
    # miliar (counter 0 -> 6.000.000.000) and paten (a "TERJUAL · Philco 1952" stamp over the dollars).
    SHOTS = [
        (0, "barkod", "clips/21117v.mp4", 0.6, "v", False, {"zoom": "punch", "grade": "pop", "tag": "video stok, bukan Ohio 1974"}),
        ("barkod", "barangnya", "clips/skema_troy.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok · skema"}),
        ("barangnya", "padahal", "img/3671507v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("padahal", "di", "clips/35591.mp4", 2.0, "v", False, {"zoom": 0.06, "grade": "warm", "pos": 0.38, "tag": "video stok: orang lain menggambar di pasir"}),
        ("di", "tapi", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("tapi", "dua", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("dua", "sampai", "clips/skema_tahun.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("sampai", "kenapa", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("kenapa", "tak", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("tak", "sekecil", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("sekecil", "kini", "img/H5c.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("kini", "enam", "clips/159164.mp4", 1.0, "v", False, {"zoom": 0.06, "grade": "pop", "pos": 0.5, "tag": "video stok"}),
        ("enam", "patennya", "clips/skema_miliar.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("patennya", "follow", "clips/skema_paten.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("follow", "ribuan", "img/365058c.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok"}),
        ("ribuan", "end", "clips/31701v.mp4", 0.87, "v", False, {"zoom": "pull", "grade": "pop", "tag": "video stok"}),
    ]
    TITLES = [
        (0, "barkod", f"{{\\fs84}}{WT}KASIR INI\\N{{\\fs150}}{Y}NGE-SCAN..."),
        ("barkod", "barangnya", f"{{\\fs84}}{WT}BARCODE MODERN\\N{{\\fs150}}{Y}PERTAMA..."),
        ("barkod", "barangnya", "barcode UPC · Troy, Ohio · 26 Juni 1974", LBL),
        ("barangnya", "padahal", f"{{\\fs84}}{WT}BARANGNYA CUMA\\N{{\\fs150}}{Y}PERMEN\\NKARET!"),
        ("karet", "karet+0.2", FLASH, {"raw": True}),
        ("padahal", "di", f"{{\\fs84}}{WT}LAHIR DARI\\N{{\\fs170}}{Y}JARI..."),
        ("di", "tapi", f"{{\\fs84}}{WT}DI\\N{{\\fs150}}{Y}PASIR\\NPANTAI"),
        ("di", "tapi", "Joseph Woodland · Miami, 1949 · terinspirasi kode Morse", LBL),
        ("tapi", "dua", f"{{\\fs84}}{WT}MESIN PEMBACANYA\\N{{\\fs150}}{Y}BELUM\\NADA"),
        ("tapi", "dua", "laser baru ditemukan tahun 1960", LBL),
        ("dua", "sampai", f"{{\\fs150}}{Y}25 TAHUN\\N{{\\fs84}}{WT}MENUNGGU..."),
        ("sampai", "kenapa", f"{{\\fs84}}{WT}SAMPAI\\N{{\\fs130}}{Y}KASIR INI\\NMEMAKAINYA"),
        ("sampai", "kenapa", "26 Juni 1974, 08.01 · Marsh Supermarket, Troy, Ohio", LBL),
        ("kenapa", "tak", f"{{\\fs84}}{WT}KENAPA\\N{{\\fs170}}{Y}PERMEN?"),
        ("kenapa", "tak", "10 bungkus Juicy Fruit · 67 sen", LBL),
        ("tak", "sekecil", f"{{\\fs84}}{WT}TAK ADA YANG YAKIN\\N{{\\fs150}}{Y}BARCODE\\NMUAT..."),
        ("sekecil", "kini", f"{{\\fs84}}{WT}DI BARANG\\N{{\\fs150}}{Y}SEKECIL\\NITU"),
        ("tak", "kini", "menurut pembelinya, Clyde Dawson", LBL),
        ("kini", "enam", f"{{\\fs84}}{WT}KINI BARCODE\\N{{\\fs150}}{Y}DI-SCAN..."),
        ("enam", "patennya", f"{{\\fs150}}{Y}6 MILIAR\\N{{\\fs84}}{WT}KALI SEHARI"),
        ("enam", "patennya", "lebih dari 6 miliar scan per hari (GS1)", LBL),
        ("patennya", "follow", f"{{\\fs84}}{WT}PATENNYA CUMA LAKU\\N{{\\fs170}}{Y}$15.000!"),
        ("dolar", "dolar+0.2", FLASH, {"raw": True}),
        ("patennya", "follow", "paten 1952, dijual ke perusahaan Philco", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "nanti sore: ribuan orang antre HP sampai pingsan", LBL),
    ]
    FIX = {"nge-sken": "nge-scan", "barkod": "barcode", "di-sken": "di-scan", "hape": "HP"}  # TTS spellings; numbers in NUMS
elif EP == "125":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo125.mp3"  # one v4 take, 31,95 s (TTS "Blekberi", "ngantre", "hape"; Scribe heard "BlackBerry" right);
    # plain pauses tightened, the beats after "harga...", "dibayar...", "dorong...", "dihentikan...", "Ironisnya?" and
    # "begini..." kept; TARGET speeds the rest up a little
    TIGHT = {"harga": 0.45, "dibayar": 1.0, "dorong": 1.0, "dihentikan": 1.0, "ironisnya": 1.0, "begini": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (31701: a long queue behind railings, not Jakarta; 365058: a real white
    # BlackBerry Bold, the second phone cropped out; 30745: a packed mall atrium seen from above, under the red dot that
    # falls on Jakarta in skema_jakarta; 7304261: a hand holding rupiah notes); later 2202189 (a real black BlackBerry
    # Bold, "verizon" blurred, under skema_harga), 57128 (a busy mall, under skema_kuota) and 3627 (crowded feet); the
    # CTA returns to 31701 and ends on the frame the reel opens on, so the end runs into the start. The Higgsfield
    # images of this batch (generated via MCP, 17 Dec 2026, one queue/phone/guard reference sheet with the logo key
    # painted out), framed by prep125.py: H1 (the night queue on folding stools, cash held out; faces softened), H2 (the
    # crowd pressing on the railings at the doors; the newspapers' pseudo-text softened), H3 (a sandal left on the
    # floor), H4 (two guards from behind close the glass doors), H5b (an empty executive chair, a sealed envelope and
    # the white phone), H6 (the white phone in a dusty drawer; the receipts softened). No face shows clearly.
    # skema125.py: jakarta (Indonesia map card, red dot on Jakarta), harga (Rp 4,6 jt struck out -> Rp 2,3 jt), kuota
    # (5 person icons, 1 = 1.000 orang) and 2022 (the phone, its call/SMS/signal icons struck out, "4 JAN 2022").
    SHOTS = [
        (0, "blekberi", "clips/31701v.mp4", 4.0, "v", False, {"zoom": 0.06, "grade": "pop", "tag": "video stok, bukan Jakarta 2011"}),
        ("blekberi", "sampai", "img/365058v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("sampai", "ada", "clips/skema_jakarta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok: mal lain · skema"}),
        ("ada", "cuma", "img/7304261v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok"}),
        ("cuma", "jakarta", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("jakarta", "yang#2", "clips/skema_harga.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok · skema"}),
        ("yang#2", "saling", "clips/skema_kuota.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok: mal lain · skema"}),
        ("saling", "ada#2", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("ada#2", "tulang", "clips/3627.mp4", 3.0, "v", False, {"zoom": 0.06, "grade": "pop", "pos": 0.5, "tag": "video stok"}),
        ("tulang", "acara", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("acara", "bos", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("bos", "ironisnya", "img/H5b.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi, bukan kantor aslinya"}),
        ("ironisnya", "blekberi#3", "img/365058c.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("blekberi#3", "sejak", "img/H6.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("sejak", "follow", "clips/skema_2022.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "clips/31701v.mp4", 1.67, "v", False, {"zoom": "pull", "grade": "pop", "tag": "video stok"}),
    ]
    TITLES = [
        (0, "blekberi", f"{{\\fs84}}{WT}RIBUAN ORANG\\N{{\\fs170}}{Y}ANTRE..."),
        ("blekberi", "sampai", f"{{\\fs84}}{WT}BLACKBERRY\\N{{\\fs150}}{Y}SETENGAH\\NHARGA"),
        ("sampai", "ada", f"{{\\fs84}}{WT}SAMPAI\\N{{\\fs150}}{Y}90 ORANG\\NPINGSAN!"),
        ("pingsan", "pingsan+0.2", FLASH, {"raw": True}),
        ("sampai", "ada", "Pacific Place, Jakarta · 25 Nov 2011 · menurut The Jakarta Post", LBL),
        ("ada", "cuma", f"{{\\fs84}}{WT}ADA YANG\\N{{\\fs170}}{Y}DIBAYAR..."),
        ("cuma", "jakarta", f"{{\\fs84}}{WT}CUMA BUAT\\N{{\\fs160}}{Y}NGANTRE!"),
        ("cuma", "jakarta", "joki antre ditawarkan Rp 250–600 ribu (detikInet)", LBL),
        ("jakarta", "promonya", f"{{\\fs84}}{WT}JAKARTA\\N{{\\fs170}}{Y}2011"),
        ("promonya", "yang#2", f"{{\\fs84}}{WT}PROMONYA CUMA BUAT\\N{{\\fs150}}{Y}1.000\\N{{\\fs84}}{WT}PEMBELI PERTAMA"),
        ("jakarta", "yang#2", "BlackBerry Bold 9790 'Bellagio'", LBL),
        ("yang#2", "saling", f"{{\\fs84}}{WT}YANG DATANG\\N{{\\fs170}}{Y}±5.000"),
        ("yang#2", "saling", "perkiraan media saat itu", LBL),
        ("saling", "ada#2", f"{{\\fs84}}{WT}SALING\\N{{\\fs170}}{Y}DORONG..."),
        ("ada#2", "acara", f"{{\\fs84}}{WT}ADA YANG\\N{{\\fs150}}{Y}PATAH\\NTULANG"),
        ("acara", "bos", f"{{\\fs84}}{WT}ACARA\\N{{\\fs150}}{Y}DIHENTIKAN"),
        ("bos", "ironisnya", f"{{\\fs76}}{WT}BOS BLACKBERRY INDONESIA\\N{{\\fs130}}{Y}JADI\\NTERSANGKA!"),
        ("tersangka", "tersangka+0.2", FLASH, {"raw": True}),
        ("bos", "ironisnya", "Presiden Direktur RIM Indonesia · Pasal 360 KUHP (kelalaian)", LBL),
        ("ironisnya", "blekberi#3", f"{{\\fs170}}{Y}IRONISNYA?"),
        ("blekberi#3", "sejak", f"{{\\fs84}}{WT}BLACKBERRY\\N{{\\fs150}}{Y}JADUL\\NBEGINI..."),
        ("sejak", "follow", f"{{\\fs84}}{WT}SEJAK 2022 TAK BISA\\N{{\\fs110}}{Y}DIANDALKAN\\NBUAT NELPON"),
        ("sejak", "follow", "4 Jan 2022: layanan BlackBerry OS 7.1 ke bawah dimatikan", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "kirim ke temanmu yang dulu pamer PIN BB", LBL),
    ]
    FIX = {"Blekberi": "BlackBerry"}  # TTS spelling; the numbers are in NUMS
elif EP == "126":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo126.mp3"  # one v4 take, 31,24 s (TTS spelling as written: "Ferrero", "TikTok", "Endingnya"; Scribe heard
    # all three right); plain pauses tightened, the beats after the first "bekas...", "balik...", "Endingnya?" and
    # "kucing..." kept; TARGET speeds the rest up a little
    TIGHT = {"bekas": 1.0, "balik": 1.0, "endingnya": 0.45, "kucing#2": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (213870: a kitten in a cardboard box, not her cat; 7688476: a tabby in an open
    # kraft box); later 174003 (hands on a phone, the face out of frame, under the Mexico map of skema_titik), 1292162
    # (a Mexican banknote cut without its "50", under skema_peso), 202987 (a thumb scrolling a phone, then under the
    # counter of skema_juta), 5543222 (an orange cat in a parcel box, its printed labels softened), 133587 (kittens
    # eating) and 198890 (a hand signing papers, the gavel and scales cut out, under the green DAMAI stamp of
    # skema_damai); the CTA ends on 2570438 (a plane cabin seen from behind), the frame #127 opens on. The Higgsfield
    # images of this batch (generated via MCP, 18 Dec 2026, one owner/cats/display reference sheet with its text labels
    # painted out), framed by prep126.py: H1b (the pharmacy's back door, she takes the empty gold display from beside
    # the bins, from behind), H2 (the cats on the display at home, she films them from behind), H3 (a man from behind
    # carries the display out of her door; the cats watch), H4 (the HR desk from above: a letter slid toward her, her
    # hands with the red bracelet; the letter's pseudo-text softened; H4c its close cut), H5 (a new plain display, cat
    # food sacks, toys and gifts at the door), H2c (H2's close cut). No face shows.
    # skema126.py: dipecat (H4 with the red DIPECAT stamp on "dipecat"), titik (174003 with a Mexico map card, the red
    # dot falls on Nuevo León), peso (a "500 PESO" price tag swings onto the note), hrd (H4c, a "4 DES" chip and the
    # DIPECAT stamp again), juta (counter 0 -> 150.000.000) and damai (green "DAMAI" stamp on "pesangon").
    SHOTS = [
        (0, "kardus", "clips/213870.mp4", 1.0, "v", False, {"zoom": "punch", "grade": "pop", "pos": 0.2, "tag": "video stok, bukan kucingnya"}),
        ("kardus", "majikannya", "img/7688476v.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "foto stok"}),
        ("majikannya", "padahal", "clips/skema_dipecat.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("padahal", "karyawati", "img/H1b.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("karyawati", "rak", "clips/skema_titik.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("rak", "dijual", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("dijual", "pemasok", "clips/skema_peso.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok · skema"}),
        ("pemasok", "lalu", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("lalu", "kasusnya", "clips/skema_hrd.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("kasusnya", "seratus", "clips/202987.mp4", 1.0, "v", False, {"zoom": 0.06, "grade": "pop", "pos": 0.5, "tag": "video stok"}),
        ("seratus", "endingnya", "clips/skema_juta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("endingnya", "merek", "img/5543222v.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "foto stok"}),
        ("merek", "makanan", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("makanan", "dan", "clips/133587.mp4", 2.0, "v", False, {"zoom": 0.06, "grade": "warm", "pos": 0.5, "tag": "video stok"}),
        ("dan", "follow", "clips/skema_damai.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("follow", "penumpang", "img/H2c.jpg", 0, "f", False, {"zoom": "pull", "grade": "warm", "tag": "ilustrasi"}),
        ("penumpang", "end", "img/2570438v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "kardus", f"{{\\fs84}}{WT}KUCING INI\\N{{\\fs170}}{Y}MAIN..."),
        ("kardus", "majikannya", f"{{\\fs84}}{WT}DI KARDUS\\N{{\\fs140}}{Y}COKELAT\\NBEKAS..."),
        ("majikannya", "padahal", f"{{\\fs84}}{WT}MAJIKANNYA\\N{{\\fs150}}{Y}MALAH\\NDIPECAT!"),
        ("dipecat", "dipecat+0.2", FLASH, {"raw": True}),
        ("padahal", "karyawati", f"{{\\fs84}}{WT}PADAHAL DARI\\N{{\\fs150}}{Y}TEMPAT\\NSAMPAH!"),
        ("karyawati", "rak", f"{{\\fs84}}{WT}KARYAWATI APOTEK\\N{{\\fs130}}{Y}BERCANDA\\NDI TIKTOK"),
        ("karyawati", "rak", "Nuevo León, Meksiko · Desember 2026", LBL),
        ("rak", "dijual", f"{{\\fs84}}{WT}RAK\\N{{\\fs150}}{Y}FERRERO\\NBEKAS..."),
        ("dijual", "pemasok", f"{{\\fs84}}{WT}DIJUAL\\N{{\\fs170}}{Y}500 PESO!"),
        ("dijual", "pemasok", "cuma bercanda", LBL),
        ("pemasok", "lalu", f"{{\\fs84}}{WT}KARDUSNYA\\N{{\\fs150}}{Y}DIMINTA\\NBALIK..."),
        ("pemasok", "lalu", "diambil pemasok dari rumahnya", LBL),
        ("lalu", "kasusnya", f"{{\\fs84}}{WT}LALU\\N{{\\fs170}}{Y}DIPECAT"),
        ("dipecat#2", "dipecat#2+0.2", FLASH, {"raw": True}),
        ("lalu", "kasusnya", "4 Des · alasan: aturan internal · Ferrero: tidak ikut memutuskan", LBL),
        ("kasusnya", "seratus", f"{{\\fs84}}{WT}KASUSNYA\\N{{\\fs160}}{Y}MUNCUL..."),
        ("seratus", "endingnya", f"{{\\fs150}}{Y}150 JUTA\\N{{\\fs84}}{WT}KALI DI MEDSOS!"),
        ("seratus", "endingnya", "150,6 juta impresi, 4–7 Des (DINAMIC via Expansión)", LBL),
        ("endingnya", "merek", f"{{\\fs160}}{Y}ENDINGNYA?"),
        ("merek", "makanan", f"{{\\fs84}}{WT}MEREK LAIN KIRIM\\N{{\\fs150}}{Y}KARDUS\\NBARU"),
        ("merek", "dan", "dikirim Scrub Daddy, Dulces Kalú, dll.", LBL),
        ("makanan", "dan", f"{{\\fs84}}{WT}PLUS\\N{{\\fs150}}{Y}MAKANAN\\NKUCING"),
        ("dan", "follow", f"{{\\fs84}}{WT}DAN DIA DAPAT\\N{{\\fs150}}{Y}PESANGON!"),
        ("pesangon", "pesangon+0.2", FLASH, {"raw": True}),
        ("dan", "follow", "12 Des · damai: pesangon + surat rekomendasi", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "nanti sore: penumpang mogok terbang gara-gara durian", LBL),
    ]
    FIX = {}  # the take was read as written; numbers in NUMS
elif EP == "127":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo127.mp3"  # one v4 take, 32,37 s ("Bengkulu", "jotos", "pandan" read right, Scribe heard every word);
    # plain pauses tightened, the beats after the first "terbang...", the second "pesawat...", "kopi...",
    # "diturunkan..." and the second "bagasi..." kept; TARGET speeds the rest up
    TIGHT = {"terbang": 1.0, "pesawat#2": 1.0, "kopi": 1.0, "diturunkan": 1.0, "bagasi#2": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (2570438: a full plane cabin seen from behind, not that flight; 314915: a pile
    # of durians, under the "LEBIH DARI 2 TON" weight tag of skema_ton; 519008: passengers in blue seats from behind,
    # under the green smell wisps of skema_bau), then the Bengkulu map of skema_peta; later 10834 (a plane window over
    # clouds), 262735 (pandan leaves), 6487114 (ground coffee) and 176930 (a plane on a runway at dusk, no logo readable,
    # under the clock of skema_jam); the CTA returns to 2570438 and ends on the frame the reel opens on. The airline is
    # never named. The Higgsfield images of this batch (generated via MCP, 18 Dec 2026, one passenger/attendant/sack/
    # plane reference sheet), framed by prep127.py: H1/H1c (the cabin row, the attendant from behind with raised palms,
    # passengers pinching noses; faces softened), H2b (the batik passenger walks down the stairs from the door), H3
    # (ground crew unload the white durian sacks, pandan on top), H4b/H4c (hands tape a box of film-wrapped durians).
    # skema127.py: ton (weight tag on the durian pile), bau (smell wisps rise between the seats), peta (Sumatra map card,
    # the red dot falls on Bengkulu, a dashed route to Jakarta), jam (a clock face sweeps one hour) and boleh (a green
    # tick box "BOLEH" over the wrapped durians).
    SHOTS = [
        (0, "gara-gara", "img/2570438v.jpg", 0, "f", False, {"zoom": 0.06, "grade": "pop", "tag": "foto stok, bukan pesawat itu"}),
        ("gara-gara", "baunya", "clips/skema_ton.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok · skema"}),
        ("baunya", "bengkulu", "clips/skema_bau.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok · efek: skema"}),
        ("bengkulu", "penumpang#2", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("penumpang#2", "hampir", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("hampir", "kata", "img/H1c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("kata", "bau", "clips/10834.mp4", 1.5, "v", False, {"zoom": 0.06, "grade": "cold", "pos": 0.28, "tag": "video stok"}),
        ("bau", "dan", "img/262735v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok"}),
        ("dan", "penumpang#3", "img/6487114v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "foto stok"}),
        ("penumpang#3", "durian#2", "img/H2b.jpg", 0, "f", False, {"zoom": 0.08, "grade": "bright", "tag": "ilustrasi"}),
        ("durian#2", "pesawat#3", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "bright", "tag": "ilustrasi"}),
        ("pesawat#3", "padahal", "clips/skema_jam.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("padahal", "asal", "clips/skema_boleh.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("asal", "follow", "img/H4c.jpg", 0, "f", False, {"zoom": "punch", "grade": "bright", "tag": "ilustrasi"}),
        ("follow", "end", "img/2570438v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "gara-gara", f"{{\\fs76}}{WT}PENUMPANG PESAWAT INI\\N{{\\fs150}}{Y}MOGOK\\NTERBANG..."),
        ("gara-gara", "baunya", f"{{\\fs84}}{WT}GARA-GARA\\N{{\\fs150}}{Y}2 TON\\NDURIAN!"),
        ("bagasi", "bagasi+0.2", FLASH, {"raw": True}),
        ("baunya", "bengkulu", f"{{\\fs84}}{WT}BAUNYA NEMBUS\\N{{\\fs150}}{Y}SAMPAI\\NKE KABIN!"),
        ("bengkulu", "penumpang#2", f"{{\\fs150}}{Y}BENGKULU\\N{{\\fs110}}{WT}2018"),
        ("bengkulu", "penumpang#2", "Bengkulu → Jakarta · Senin, 5 Nov 2018", LBL),
        ("penumpang#2", "hampir", f"{{\\fs84}}{WT}PENUMPANG RIBUT\\N{{\\fs150}}{Y}DENGAN\\NAWAK..."),
        ("hampir", "kata", f"{{\\fs84}}{WT}HAMPIR\\N{{\\fs150}}{Y}ADU\\NJOTOS!"),
        ("hampir", "kata", "kata wartawan Antara yang ikut di pesawat", LBL),
        ("kata", "bau", f"{{\\fs84}}{WT}KATA MASKAPAI, BAUNYA\\N{{\\fs130}}{Y}HILANG\\NSAAT TERBANG"),
        ("bau", "dan", f"{{\\fs84}}{WT}DIREDAM PAKAI\\N{{\\fs150}}{Y}DAUN\\NPANDAN"),
        ("dan", "penumpang#3", f"{{\\fs84}}{WT}DAN\\N{{\\fs150}}{Y}BUBUK\\NKOPI..."),
        ("kata", "penumpang#3", "kata maskapainya (Al Jazeera)", LBL),
        ("penumpang#3", "durian#2", f"{{\\fs84}}{WT}PENUMPANG\\N{{\\fs150}}{Y}TETAP\\NMENOLAK!"),
        ("menolak", "menolak+0.2", FLASH, {"raw": True}),
        ("durian#2", "pesawat#3", f"{{\\fs84}}{WT}DURIAN AKHIRNYA\\N{{\\fs140}}{Y}DITURUN-\\NKAN"),
        ("pesawat#3", "padahal", f"{{\\fs84}}{WT}PESAWAT\\N{{\\fs150}}{Y}TELAT\\N±1 JAM"),
        ("pesawat#3", "padahal", "terbang tanpa durian", LBL),
        ("padahal", "asal", f"{{\\fs84}}{WT}PADAHAL DURIAN\\N{{\\fs150}}{Y}BOLEH\\N{{\\fs84}}{WT}MASUK BAGASI"),
        ("asal", "follow", f"{{\\fs84}}{WT}ASAL\\N{{\\fs140}}{Y}DIBUNGKUS\\NRAPAT!"),
        ("padahal", "follow", "kata maskapainya (2018) · aturan tiap maskapai beda, cek dulu", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "fakta unik lagi besok pagi", LBL),
    ]
    FIX = {}  # the take was read as written; numbers in NUMS
elif EP == "128":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo128.mp3"  # one v4 take, 32,24 s; Scribe heard "HP", "coding", "iPhone", "Apple", "Tim Cook", "Pak RT"
    # right (TTS spellings hape, koding, aifon, Epel, Kuk, Erte); plain pauses tightened, the beats after "hape...",
    # "lansia..." and "memeluknya..." kept; TARGET speeds the rest up
    TIGHT = {"hape": 1.0, "lansia": 1.0, "memeluknya": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (4130253: an old woman's hands holding an iPhone, the app icons softened, not
    # Masako Wakamiya; 11317: fingers playing a block puzzle on a phone; 3188: fingers on a white keyboard, then the age
    # counter of skema_umur over it). The Higgsfield images of this batch (generated via MCP, 19 Dec 2026, one
    # grandmother/home reference sheet; THE GRANNY is invented and never shows her face), framed by prep128.py:
    # H1 (1990s CRT at night, a folded futon), H2b (waiting at a blank laptop at a quarter to midnight), H3 (hands
    # coding, a pencil sketch of the doll stand), H4 (hands holding a phone with a hina doll game), H5/H5c (a hug from
    # behind, the man's head hidden; an ear tip softened), H6 (her back to a golden stage). 4733 (scrolling code) and
    # 6135627 (a real hina doll) are Pixabay; the CTA returns to 4130253 and ends on 7106312, the frame #129 opens on, so
    # the two reels run into each other. skema128.py: umur (a counter 18 -> 60 and a CRT icon), tokyo (a map card of Japan, the red dot falls
    # on Tokyo), surat (envelopes fly off unanswered, a "0 balasan" chip), lencana (a gold badge spins in).
    SHOTS = [
        (0, "biar", "img/4130253v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "pop", "tag": "foto stok, bukan Masako Wakamiya"}),
        ("biar", "padahal", "clips/11317.mp4", 2.0, "v", False, {"zoom": 0.06, "grade": "pop", "pos": 0.45, "tag": "video stok"}),
        ("padahal", "hampir", "clips/3188.mp4", 1.0, "v", False, {"zoom": 0.06, "grade": "bright", "pos": 0.38, "tag": "video stok"}),
        ("hampir", "masako", "clips/skema_umur.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("masako", "minta", "clips/skema_tokyo.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("minta", "jadi", "clips/skema_surat.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("jadi", "koding", "clips/4733.mp4", 3.0, "v", False, {"zoom": 0.08, "grade": "cold", "pos": 0.3, "tag": "video stok"}),
        ("koding", "umur#2", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "bright", "tag": "ilustrasi"}),
        ("umur#2", "rilis", "img/6135627v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "foto stok"}),
        ("rilis", "bos", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("bos", "sampai", "img/H5.jpg", 0, "f", False, {"zoom": 0.07, "grade": "warm", "tag": "ilustrasi"}),
        ("sampai", "dan", "img/H5c.jpg", 0, "f", False, {"zoom": 0.07, "grade": "warm", "tag": "ilustrasi"}),
        ("dan", "follow", "clips/skema_lencana.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("follow", "pak", "img/4130253v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
        ("pak", "end", "img/7106312v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "biar", f"{{\\fs84}}{WT}NENEK 81 TAHUN\\N{{\\fs150}}{Y}BIKIN\\NGAME HP"),
        ("biar", "padahal", f"{{\\fs84}}{WT}BIAR BISA\\N{{\\fs140}}{Y}NGALAHIN\\NANAK MUDA!"),
        ("padahal", "masako", f"{{\\fs84}}{WT}BARU KENAL KOMPUTER\\N{{\\fs150}}{Y}HAMPIR\\NUMUR 60!"),
        ("hampir", "masako", "kerja di bank 43 tahun, mulai umur 18", LBL),
        ("masako", "minta", f"{{\\fs120}}{Y}MASAKO\\NWAKAMIYA\\N{{\\fs76}}{WT}PENSIUNAN BANK"),
        ("masako", "minta", "81 tahun (2017) · Tokyo, Jepang", LBL),
        ("minta", "nggak", f"{{\\fs76}}{WT}MINTA DEVELOPER BIKIN\\N{{\\fs130}}{Y}APLIKASI\\NLANSIA..."),
        ("nggak", "jadi", f"{{\\fs170}}{Y}NGGAK\\N{{\\fs120}}DIGUBRIS"),
        ("nggak", "jadi", "berulang kali tak ditanggapi (AFP)", LBL),
        ("jadi", "umur#2", f"{{\\fs84}}{WT}JADI DIA\\N{{\\fs150}}{Y}BELAJAR\\NCODING"),
        ("umur#2", "rilis", f"{{\\fs84}}{WT}UMUR 81, GAME\\N{{\\fs130}}{Y}IPHONE-NYA\\NRILIS"),
        ("rilis", "bos", f"{{\\fs170}}{Y}HINADAN!"),
        ("hinadan", "hinadan+0.2", FLASH, {"raw": True}),
        ("rilis", "bos", "Feb 2017 · susun 12 boneka festival Hinamatsuri", LBL),
        ("bos", "dan", f"{{\\fs76}}{WT}BOS APPLE, TIM COOK\\N{{\\fs130}}{Y}SAMPAI\\NMEMELUKNYA"),
        ("bos", "dan", "WWDC 2017 · San Jose, AS", LBL),
        ("dan", "follow", f"{{\\fs84}}{WT}DAN MENYEBUTNYA\\N{{\\fs150}}{Y}TERTUA\\NDI DUNIA!"),
        ("tertua", "tertua+0.2", FLASH, {"raw": True}),
        ("dan", "follow", "kata Tim Cook · WWDC 2017", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "nanti sore: Pak RT warisan tentara Jepang?", LBL),
    ]
    FIX = {"hape...": "HP...", "koding.": "coding.", "aifon-nya": "iPhone-nya", "Epel,": "Apple,", "Kuk,": "Cook,",
           "Erte": "RT"}  # TTS spellings; the numbers are in NUMS
elif EP == "129":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo129.mp3"  # one v4 take, 31,84 s; Scribe heard "Pak RT", "Tonarigumi", "1944", "1947", "grup WA RT" right
    # (TTS spellings Erte, we-a erte); plain pauses tightened, the beats after "iuran...", "awalnya?", "jatah...",
    # "terus..." and "tujuh..." kept; TARGET speeds the rest up
    TIGHT = {"iuran": 1.0, "awalnya": 1.0, "jatah": 1.0, "terus": 1.0, "tujuh": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (7106312: a smiling man in a peci holding a phone, a stock model standing in
    # for "Pak RT", the frame #128 ends on; 3431772: rupiah notes; then skema_cap: a red 隣組 seal slams onto old paper;
    # 1283234: an eye peeking through wooden planks). The Higgsfield images of this batch (generated via MCP, 19 Dec
    # 2026, one group-head/kampung reference sheet; THE GROUP HEAD is invented and never shows his face), framed by
    # prep129.py: H1/H1c (1944 dusk, he pins a sheet on the notice board, villagers from behind; two cheeks softened),
    # H2 (night porch meeting, blank coupons by an oil lamp), H3b (top-down: his hands write in a ledger, the scribbles
    # softened), H4 (late 1945, the same lane with a small red-and-white flag), H5a/H5b (Tokyo 1947: a lane, the
    # neighbourhood board taken down). 2553104 (an old handwritten ledger), 211414 (Jakarta rooftops today, vertical;
    # it replaced 187690, an alley that turned out not to be in Indonesia), 130706 (a painted Yogyakarta lane) and 9490
    # (thumbs on a phone) are Pixabay; the CTA returns to 7106312 and ends on the
    # frame the reel opens on. skema129.py: cap (the 隣組 seal and "1944"), jawa (map card of Java, the red dot falls),
    # hari (a calendar of 35 days, day 35 ringed), rt (the seal gives way to an "RT 05 / RW 03" sign over the rooftops),
    # larang (a red "DILARANG" stamp over the faded seal on the Tokyo board), grup (a plain chat card "Grup RT 05" and a
    # "99+" badge).
    SHOTS = [
        (0, "iuran", "img/7106312v.jpg", 0, "f", False, {"zoom": 0.06, "grade": "pop", "tag": "foto stok, ilustrasi Pak RT"}),
        ("iuran", "padahal", "img/3431772v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("padahal", "tugas", "clips/skema_cap.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tugas", "tahun", "img/1283234v.jpg", 0, "f", False, {"zoom": "punch", "grade": "bw", "tag": "foto stok"}),
        ("tahun", "tonarigumi", "img/H1c.jpg", 0, "f", False, {"zoom": 0.08, "grade": "aged", "tag": "ilustrasi"}),
        ("tonarigumi", "kumpul", "clips/skema_jawa.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("kumpul", "bagi", "clips/skema_hari.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("bagi", "dan", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "aged", "tag": "ilustrasi"}),
        ("dan", "soal", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "aged", "tag": "ilustrasi"}),
        ("soal", "jepang#3", "img/2553104v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "sepia", "tag": "foto stok"}),
        ("jepang#3", "jadi", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "aged", "tag": "ilustrasi"}),
        ("jadi", "di#2", "clips/skema_rt.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("di#2", "dilarang", "img/H5a.jpg", 0, "f", False, {"zoom": 0.08, "grade": "cold", "tag": "ilustrasi"}),
        ("dilarang", "di#3", "clips/skema_larang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("di#3", "sampai", "clips/130706.mp4", 4.0, "v", False, {"zoom": 0.06, "grade": "pop", "pos": 0.75, "tag": "video stok"}),
        ("sampai", "follow", "clips/skema_grup.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("follow", "end", "img/7106312v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "padahal", f"{{\\fs84}}{WT}PAK RT\\N{{\\fs116}}{Y}NAGIH IURAN..."),
        ("padahal", "tugas", f"{{\\fs76}}{WT}PADAHAL JABATANNYA\\N{{\\fs120}}{Y}WARISAN\\N{{\\fs110}}TENTARA JEPANG!"),
        ("jepang", "jepang+0.2", FLASH, {"raw": True}),
        ("tugas", "mengawasi", f"{{\\fs84}}{WT}TUGAS\\N{{\\fs150}}{Y}AWALNYA?"),
        ("mengawasi", "tahun", f"{{\\fs150}}{Y}MENGAWASI\\N{{\\fs110}}TETANGGA!"),
        ("tahun", "kumpul", f"{{\\fs84}}{WT}JAWA, 1944:\\N{{\\fs140}}{Y}TONARIGUMI"),
        ("tahun", "kumpul", "10–20 keluarga per kelompok · Jawa Hokokai", LBL),
        ("kumpul", "bagi", f"{{\\fs84}}{WT}KUMPUL TIAP\\N{{\\fs170}}{Y}35 HARI"),
        ("bagi", "dan", f"{{\\fs84}}{WT}BAGI\\N{{\\fs150}}{Y}KUPON\\NJATAH..."),
        ("dan", "jepang#3", f"{{\\fs84}}{WT}DAN\\N{{\\fs130}}{Y}MELAPOR\\NSOAL WARGA"),
        ("jepang#3", "jadi", f"{{\\fs84}}{WT}JEPANG KALAH,\\N{{\\fs130}}{Y}SISTEMNYA\\NJALAN TERUS"),
        ("jepang#3", "jadi", "28 Agu 1945: penjagaan tonarigumi diminta tetap jalan", LBL),
        ("jadi", "di#2", f"{{\\fs84}}{WT}JADI\\N{{\\fs130}}{Y}RUKUN\\NTETANGGA"),
        ("di#2", "dilarang", f"{{\\fs84}}{WT}DI JEPANG\\N{{\\fs150}}{Y}SENDIRI?"),
        ("dilarang", "di#3", f"{{\\fs84}}{WT}DI JEPANG?\\N{{\\fs150}}{Y}DILARANG\\N1947"),
        ("dilarang", "dilarang+0.2", FLASH, {"raw": True}),
        ("dilarang", "di#3", "perintah pendudukan Sekutu · hidup lagi setelah 1951", LBL),
        ("di#3", "follow", f"{{\\fs84}}{WT}DI SINI AWET SAMPAI\\N{{\\fs150}}{Y}GRUP\\NWA RT!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "fakta unik lagi besok pagi", LBL),
    ]
    FIX = {"Erte": "RT", "we-a": "WA", "erte!": "RT!"}  # TTS spellings; the numbers are in NUMS
elif EP == "130":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo130.mp3"  # one v4 take, 32,72 s; Scribe heard "orca", "Prancis", "seratus tujuh puluh lima" right (TTS
    # spelling orka, so v4 does not read the c as "ch"); plain pauses tightened, the beats after "ini...", "merekam...",
    # "panas..." and "makan..." kept; TARGET speeds the rest up
    TIGHT = {"ini": 1.0, "merekam": 1.0, "panas": 1.0, "makan": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (1469753: a caught yellowfin tuna held up on a boat, the angler's face and the
    # outboard logo cut away, not the tuna of the study; 9125058: a wild orca pod; 110314: an orca opening its mouth and
    # 110312: an orca's white belly, both in an aquarium). The Higgsfield images of this batch (generated via MCP, 20 Dec
    # 2026, one tuna/tag reference sheet; the tuna, the tag and the orca are invented), framed by prep130.py: H1 (gloved
    # hands hold the tag over the tuna in a sling, no face), H2 (the tuna races up to the full moon), H3 (an orca's fin in
    # the moonlit sea, the tuna fading below; no blood), H4 (the tag on a sunrise beach), H5 (a hand picks it up; the
    # engraved line cannot be read). 2434070 (two orcas in a marine park) is Pixabay; the CTA ends on 34672 (real laron on
    # a stump), the frame #131 opens on, so the pagi reel runs into the sore one. skema130.py: cornwall (2683 Cornwall
    # cliffs, a map card of western Europe, the red dot falls on Cornwall), suhu (a temperature line 18,4 -> 32,4 °C in 20
    # seconds over the darkened H2), makan (a counter 0 -> 77 over the darkened orca belly), prancis (H5 with a map card,
    # a red dot falls on the French Atlantic coast).
    SHOTS = [
        (0, "yang", "img/1469753v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "pop", "tag": "foto stok, bukan tuna di kisah ini"}),
        ("yang", "perut", "img/9125058v.jpg", 0, "f", False, {"zoom": "punch", "grade": "cold", "tag": "foto stok"}),
        ("perut", "pelacaknya", "clips/110314.mp4", 4.0, "v", False, {"zoom": 0.06, "grade": "cold", "pos": 0.42, "tag": "video stok, orca akuarium"}),
        ("pelacaknya", "tuna#2", "clips/110312.mp4", 3.0, "v", False, {"zoom": 0.07, "grade": "cold", "pos": 0.35, "tag": "video stok, orca akuarium"}),
        ("tuna#2", "dipasangi", "clips/skema_cornwall.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("dipasangi", "suatu", "img/H1.jpg", 0, "f", False, {"zoom": "punch", "grade": "cold", "tag": "ilustrasi"}),
        ("suatu", "melonjak", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "night", "tag": "ilustrasi"}),
        ("melonjak", "artinya", "clips/skema_suhu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("artinya", "diduga", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "cold", "tag": "ilustrasi"}),
        ("diduga", "sebelas", "img/2434070v.jpg", 0, "f", False, {"zoom": "punch", "grade": "cold", "tag": "foto stok"}),
        ("sebelas", "lalu", "clips/skema_makan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("lalu", "hanyut", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("hanyut", "follow", "clips/skema_prancis.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("follow", "end", "img/34672v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "yang", f"{{\\fs84}}{WT}ILMUWAN MELACAK\\N{{\\fs150}}{Y}IKAN\\NTUNA..."),
        (0, "pelacaknya", "diduga kuat orca · Scientific Reports 2024", LBL),
        ("yang", "pelacaknya", f"{{\\fs76}}{WT}YANG TEREKAM MALAH\\N{{\\fs150}}{Y}PERUT\\NORCA!"),
        ("perut", "perut+0.2", FLASH, {"raw": True}),
        ("pelacaknya", "dari", f"{{\\fs84}}{WT}PELACAKNYA\\N{{\\fs130}}{Y}TERUS\\NMEREKAM..."),
        ("dari", "tuna#2", f"{{\\fs84}}{WT}DARI\\N{{\\fs170}}{Y}DALAM!"),
        ("tuna#2", "suatu", f"{{\\fs84}}{WT}TUNA {Y}175 CM{WT}\\N{{\\fs130}}{Y}DIPASANGI\\NPELACAK"),
        ("tuna#2", "suatu", "Cornwall, Inggris · 2 Nov 2018", LBL),
        ("suatu", "melonjak", f"{{\\fs84}}{WT}SUATU\\N{{\\fs150}}{Y}MALAM..."),
        ("suatu", "artinya", "Teluk Biskaya · 7 Agu 2019", LBL),
        ("melonjak", "artinya", f"{{\\fs84}}{WT}SUHU PELACAK\\N{{\\fs150}}{Y}MELONJAK!"),
        ("artinya", "diduga", f"{{\\fs84}}{WT}DITELAN HEWAN\\N{{\\fs130}}{Y}BERDARAH\\NPANAS..."),
        ("diduga", "sebelas", f"{{\\fs84}}{WT}DIDUGA KUAT\\N{{\\fs170}}{Y}ORCA"),
        ("orka#2", "orka#2+0.2", FLASH, {"raw": True}),
        ("diduga", "sebelas", "hiu putih tidak sehangat itu (35,9 °C)", LBL),
        ("sebelas", "lalu", f"{{\\fs84}}{WT}11 HARI\\N{{\\fs130}}{Y}77 KALI\\NMAKAN"),
        ("sebelas", "lalu", "±7 kali sehari · tercatat dari dalam perut", LBL),
        ("lalu", "hanyut", f"{{\\fs84}}{WT}LALU\\N{{\\fs130}}{Y}DIMUNTAH-\\NKAN..."),
        ("hanyut", "follow", f"{{\\fs84}}{WT}HANYUT KE\\N{{\\fs130}}{Y}PANTAI\\NPRANCIS!"),
        ("hanyut", "follow", "dikembalikan warga yang menemukannya", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "nanti sore: rahasia laron di lampu rumahmu", LBL),
    ]
    FIX = {"orka!": "orca!", "orka.": "orca."}  # TTS spelling; the numbers are in NUMS
elif EP == "131":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo131.mp3"  # one v4 take, 32,00 s; Scribe heard "ngerubungin", "matiin", "Titik Heran" right; plain pauses
    # tightened, the beats after "hujan...", "terbalik...", "terang..." and "mendekat..." kept; TARGET speeds the rest up
    TIGHT = {"hujan": 1.0, "terbalik": 1.0, "terang": 1.0, "mendekat": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay footage opens the reel (34672: real laron on a stump, the frame #130 ends on; 102: a glowing bulb;
    # 3418630: a heap of shed termite wings; 27452: a red dragonfly taking off in slow motion, not footage of the study).
    # The Higgsfield images of this batch (generated via MCP, 20 Dec 2026, one laron/terrace reference sheet; no people),
    # framed by prep131.py: H1 (the terrace bulb after rain, a swarm of laron, the blue basin), H2 (laron flying over wet
    # rice fields at dusk, backs to the sky), H3b (the retake of H3: a laron flying upside down just above the bulb), H4
    # (the next morning: shed wings on the tiles, a palm-fibre broom), H5 (long-exposure trails circling the bulb).
    # The CTA ends on 34672, the frame the reel opens on. skema131.py: kosta (27452 with a map card of Central America,
    # the red dot falls on Monteverde, Costa Rica), balik (a laron icon flies over a bulb icon, flips belly-up and
    # tumbles), punggung (a laron in side view with its back arrow to the moon, then tilting to a bulb beside it),
    # gerak (three traces round a bulb: BERPUTAR, MOGOK, TERBALIK).
    SHOTS = [
        (0, "tiap", "img/34672v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "pop", "tag": "foto stok"}),
        ("tiap", "padahal", "clips/102.mp4", 3.0, "v", False, {"zoom": 0.06, "grade": "warm", "pos": 0.5, "tag": "video stok"}),
        ("padahal", "kamera", "img/3418630v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("kamera", "terbalik", "clips/skema_kosta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok, bukan rekaman studi · skema"}),
        ("terbalik", "ternyata", "clips/skema_balik.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ternyata", "serangga#2", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("serangga#2", "di", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "dusk", "tag": "ilustrasi"}),
        ("di", "lampu#2", "clips/skema_punggung.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("lampu#2", "atau", "clips/skema_gerak.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("atau", "jadi", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("jadi", "kirim", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("kirim", "follow", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "bright", "tag": "ilustrasi"}),
        ("follow", "end", "img/34672v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "tiap", f"{{\\fs150}}{Y}LARON\\N{{\\fs84}}{WT}NGERUBUNGIN LAMPU"),
        ("tiap", "padahal", f"{{\\fs84}}{WT}TIAP\\N{{\\fs130}}{Y}HABIS\\NHUJAN..."),
        ("padahal", "kamera", f"{{\\fs84}}{WT}PADAHAL ITU\\N{{\\fs150}}{Y}JEBAKAN!"),
        ("jebakan", "jebakan+0.2", FLASH, {"raw": True}),
        ("kamera", "terbalik", f"{{\\fs76}}{WT}KAMERA SUPER CEPAT\\N{{\\fs120}}{Y}MENANGKAP..."),
        ("kamera", "terbalik", "Imperial College London · Kosta Rika · Nature Communications 2024", LBL),
        ("terbalik", "ternyata", f"{{\\fs120}}{Y}TERBANG\\NTERBALIK...\\N{{\\fs84}}{WT}LALU JATUH!"),
        ("ternyata", "serangga#2", f"{{\\fs84}}{WT}TERNYATA\\N{{\\fs170}}{Y}BUKAN\\N{{\\fs84}}{WT}TERTARIK CAHAYA"),
        ("serangga#2", "di", f"{{\\fs76}}{WT}PUNGGUNGNYA SELALU KE\\N{{\\fs130}}{Y}ARAH\\NPALING TERANG"),
        ("serangga#2", "di", "studi pada ngengat, capung & serangga malam lain", LBL),
        ("di", "lampu#2", f"{{\\fs84}}{WT}DI ALAM, ITU\\N{{\\fs170}}{Y}LANGIT"),
        ("lampu#2", "atau", f"{{\\fs84}}{WT}LAMPU DIKIRA\\N{{\\fs150}}{Y}LANGIT!"),
        ("atau", "jadi", f"{{\\fs84}}{WT}ATAU\\N{{\\fs150}}{Y}TERBALIK!"),
        ("jadi", "mereka#4", f"{{\\fs84}}{WT}JADI MEREKA\\N{{\\fs130}}{Y}BUKAN\\NMENDEKAT..."),
        ("mereka#4", "kirim", f"{{\\fs84}}{WT}MEREKA\\N{{\\fs150}}{Y}TERJEBAK!"),
        ("terjebak", "terjebak+0.2", FLASH, {"raw": True}),
        ("kirim", "follow", f"{{\\fs76}}{WT}KIRIM KE TEMAN YANG\\N{{\\fs120}}{Y}LANGSUNG\\NMATIIN LAMPU"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "fakta unik lagi besok pagi", LBL),
    ]
    FIX = {}  # the TTS input says "Titik Heran"; prep131.py vo merges the two words into "@titikheran!" in w131.json
elif EP == "132":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo132.mp3"  # one v4 take, 30,93 s; Scribe heard "Lopburi", "Thailand", "lebay" right; plain pauses
    # tightened, the beats after "gigi...", "nonton..." and "dulu..." kept
    TIGHT = {"gigi": 1.0, "nonton": 1.0, "dulu": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # the series pill (Arif, 21 Dec 2026: every animal-acting-like-us reel is "Satwa Kayak Kita"), top left, under the
    # shot tags (y 60) and above the titles (y 300)
    PILL = "{\\fs30\\bord10\\shad0\\3c&H2D32EB&\\3a&H00&\\1c&HFFFFFF&}SATWA KAYAK KITA\\N{\\fs22}SPESIAL HARI IBU"
    # Real Pixabay photos open the reel (4550160: a long-tailed macaque in Ubud, Bali, holding a thread at its teeth,
    # not a Lopburi monkey; 2811047: a mother and baby at a laterite wall in Lopburi). The Higgsfield images of this
    # batch (generated via MCP, 21 Dec 2026, one mother/infant reference sheet; the monkeys and the tourist are
    # invented), framed by prep132.py: H1 (the mother on a tourist's head pulling one hair up, the tourist from behind),
    # H2 (flossing on a laterite block, the infant staring), H3 (the exaggerated pose, the hair between her teeth),
    # H4 (a mother's hand puts toothpaste on a child's brush; hands only). 1710828 (a family hugging at a laterite
    # wall), 145303 and 180674 (mothers with babies in trees) are Pixabay; the CTA ends on 5606205 (a male great
    # hornbill tossing fruit), the frame #133 opens on. skema132.py: lopburi (3219514, the Buddha at Prang Sam Yot with
    # monkeys, then a map card of Southeast Asia: Thailand lit, the red dot falls on Lopburi, a small dot on Bali) and
    # banding (two columns TANPA ANAK / ANAKNYA NONTON, three rows lebih lama, diulang-ulang, banyak jeda; no numbers).
    SHOTS = [
        (0, "ngajarin", "img/4550160v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "pop", "tag": "foto stok: monyet ekor panjang di Bali"}),
        ("ngajarin", "bersihin", "img/2811047v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "warm", "tag": "foto stok: Lopburi, Thailand"}),
        ("bersihin", "pakai", "img/4550160t.jpg", 0, "f", False, {"zoom": 0.06, "grade": "pop", "tag": "foto stok: monyet ekor panjang di Bali"}),
        ("pakai", "rambutnya", "img/4550160t.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok: monyet ekor panjang di Bali"}),
        ("rambutnya", "dan", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("dan", "gayanya", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("gayanya", "ini#2", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("ini#2", "tujuh", "clips/skema_lopburi.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok · skema"}),
        ("tujuh", "di#2", "img/1710828v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "foto stok"}),
        ("di#2", "peneliti", "clips/skema_banding.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("peneliti", "persis", "clips/145303.mp4", 2.0, "v", False, {"zoom": 0.05, "grade": "base", "pos": 0.5, "tag": "video stok"}),
        ("persis", "yang", "clips/180674v.mp4", 0, "v", False, {"zoom": 0.05, "grade": "base", "tag": "video stok"}),
        ("yang", "follow", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "warm", "tag": "ilustrasi"}),
        ("follow", "end", "img/5606205v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "end", PILL, {"style": "Label", "pos": (7, 40, 112)}),
        (0, "ngajarin", f"{{\\fs84}}{WT}IBU MONYET INI"),
        ("ngajarin", "bersihin", f"{{\\fs84}}{WT}NGAJARIN\\N{{\\fs150}}{Y}ANAKNYA"),
        ("bersihin", "pakai", f"{{\\fs84}}{WT}BERSIHIN\\N{{\\fs150}}{Y}GIGI..."),
        ("pakai", "rambutnya", f"{{\\fs84}}{WT}PAKAI RAMBUT\\N{{\\fs150}}{Y}MANUSIA!"),
        ("manusia", "manusia+0.2", FLASH, {"raw": True}),
        ("rambutnya", "dan", f"{{\\fs76}}{WT}DICABUT DARI\\N{{\\fs130}}{Y}KEPALA\\NTURIS!"),
        ("rambutnya", "dan", "tercatat sejak 2004 di Lopburi", LBL),
        ("dan", "gayanya", f"{{\\fs84}}{WT}KALAU ANAKNYA\\N{{\\fs130}}{Y}NONTON..."),
        ("gayanya", "ini#2", f"{{\\fs84}}{WT}GAYANYA JADI\\N{{\\fs170}}{Y}LEBAY!"),
        ("lebay", "lebay+0.2", FLASH, {"raw": True}),
        ("ini#2", "tujuh", f"{{\\fs84}}{WT}MONYET DI\\N{{\\fs130}}{Y}LOPBURI,\\NTHAILAND"),
        ("ini#2", "tujuh", "monyet ekor panjang, sejenis monyet Uluwatu", LBL),
        ("tujuh", "di#2", f"{{\\fs170}}{Y}7 INDUK\\N{{\\fs84}}{WT}DIAMATI"),
        ("tujuh", "di#2", "PLoS ONE 2009 · Lopburi, Feb 2008", LBL),
        ("di#2", "peneliti", f"{{\\fs84}}{WT}DI DEPAN\\N{{\\fs150}}{Y}ANAKNYA:"),
        ("peneliti", "persis", f"{{\\fs76}}{WT}PENELITI MENDUGA\\N{{\\fs130}}{Y}MEREKA\\NMENGAJARI"),
        ("persis", "yang", f"{{\\fs84}}{WT}PERSIS\\N{{\\fs150}}{Y}IBU KITA\\NDULU..."),
        ("yang", "follow", f"{{\\fs72}}{WT}TIAP MALAM NYURUH\\N{{\\fs130}}{Y}SIKAT\\NGIGI!"),
        ("tiap", "follow", "kirim ke ibumu yang dulu\\Ntiap malam nyuruh kamu sikat gigi", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "nanti sore: burung antar makanan ke tembok", LBL),
    ]
    FIX = {}
elif EP == "133":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo133.mp3"  # one v4 take, 29,73 s; Scribe heard "rangkong papan", "Sumatera", "menembok" right; the beats
    # after "istrinya...", "dari...", "rontok..." and "keluar..." kept, plain pauses tightened only a little
    TIGHT = {"istrinya": 1.0, "dari": 1.0, "rontok": 1.0, "keluar": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    PILL = "{\\fs30\\bord10\\shad0\\3c&H2D32EB&\\3a&H00&\\1c&HFFFFFF&}SATWA KAYAK KITA\\N{\\fs22}SPESIAL HARI IBU"
    # Real Pixabay photos open the reel (5606205: a male great hornbill tossing a piece of fruit, the frame #132 ends on;
    # 7996382: an Indian grey hornbill beside its open nest hole, another species, labelled so). The Higgsfield images of
    # this batch (generated via MCP, 21 Dec 2026, one reference sheet of the female, the male and the sealed nest),
    # framed by prep133.py: H1/H1t (the sealed entrance, her bill tip in the slit; cut close to the dry plaster), H2/H2t
    # (inside the hollow among shed feathers, one egg), H3 (the male passes a fruit into the slit), H4 (the opened nest,
    # the female stretching a new wing), H5 (the half-grown chick at the opening with a lump of plaster). 214669 (a great
    # hornbill on a canopy) is Pixabay. The reel ends on 5606205, the frame it opens on. skema133.py: sumatra (214669
    # with a map card of Indonesia, the red dot falls on Sumatra), sarang (a cross-section of the trunk: the hollow, the
    # female on her eggs, the wall and the slit), bulan (weeks 1 -> 10 counted while fruit drops through the slit).
    SHOTS = [
        (0, "yang", "img/5606205v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "pop", "tag": "foto stok"}),
        ("yang", "pohon", "img/7996382v.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "foto stok: rangkong kelabu India di lubang sarangnya"}),
        ("pohon", "kotoran", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("kotoran", "di#2", "img/H1t.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("di#2", "dia", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("dia", "ini#2", "img/H2t.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("ini#2", "betinanya", "clips/skema_sumatra.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("betinanya", "lebih", "clips/skema_sarang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("lebih", "diantar", "clips/skema_bulan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("diantar", "begitu", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("begitu", "anaknya", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "morning", "tag": "ilustrasi"}),
        ("anaknya", "follow", "img/H5.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "img/5606205v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "end", PILL, {"style": "Label", "pos": (7, 40, 112)}),
        (0, "yang", f"{{\\fs76}}{WT}BURUNG INI ANTAR\\N{{\\fs130}}{Y}MAKANAN\\N{{\\fs76}}{WT}BUAT ISTRINYA..."),
        ("yang", "temboknya", f"{{\\fs84}}{WT}YANG MENEMBOK\\N{{\\fs150}}{Y}DIRI DI\\NPOHON!"),
        ("temboknya", "kotoran", f"{{\\fs84}}{WT}TEMBOKNYA\\N{{\\fs150}}{Y}DARI..."),
        ("kotoran", "di#2", f"{{\\fs84}}{WT}TEMBOKNYA DARI\\N{{\\fs150}}{Y}KOTORAN!"),
        ("kotoran", "kotoran+0.2", FLASH, {"raw": True}),
        ("kotoran", "di#2", "kotoran si betina + kotoran pasangannya", LBL),
        ("di#2", "dia", f"{{\\fs84}}{WT}DI DALAM,\\N{{\\fs130}}{Y}BULUNYA\\NRONTOK..."),
        ("dia", "ini#2", f"{{\\fs84}}{WT}DIA NGGAK BISA\\N{{\\fs150}}{Y}TERBANG!"),
        ("dia", "ini#2", "ganti bulu total selama di sarang", LBL),
        ("ini#2", "betinanya", f"{{\\fs84}}{WT}INI\\N{{\\fs130}}{Y}RANGKONG\\NPAPAN"),
        ("ini#2", "betinanya", "Buceros bicornis · di Indonesia hanya di Sumatra", LBL),
        ("betinanya", "pintunya", f"{{\\fs84}}{WT}MENGERAM DI\\N{{\\fs130}}{Y}LUBANG\\NPOHON"),
        ("pintunya", "lebih", f"{{\\fs76}}{WT}PINTUNYA TINGGAL\\N{{\\fs130}}{Y}CELAH\\NSEMPIT"),
        ("betinanya", "lebih", "1–2 telur · mengeram 38–40 hari", LBL),
        ("lebih", "diantar", f"{{\\fs84}}{WT}LEBIH DARI\\N{{\\fs170}}{Y}2 BULAN"),
        ("diantar", "begitu", f"{{\\fs76}}{WT}SEMUA MAKANAN\\N{{\\fs150}}{Y}LEWAT\\NCELAH!"),
        ("begitu", "anaknya", f"{{\\fs84}}{WT}BEGITU\\N{{\\fs130}}{Y}IBUNYA\\NKELUAR..."),
        ("anaknya", "follow", f"{{\\fs76}}{WT}ANAKNYA MENEMBOK\\N{{\\fs130}}{Y}LAGI\\NSENDIRI!"),
        ("sendiri", "sendiri+0.2", FLASH, {"raw": True}),
        ("anaknya", "follow", "kirim ke suami (atau ayahmu)\\Nyang hari ini lupa Hari Ibu", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "Satwa Kayak Kita: masih ada lagi minggu ini", LBL),
    ]
    FIX = {}
elif EP == "134":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo134.mp3"  # one v4 take, 33,96 s (TTS "annyong"); Scribe heard "annyeong", "Koshik", "Everland" right; the
    # take runs long, so every pause is shortened to about 0,2 s and the dramatic ones to 0,3-0,42 s, which keeps TEMPO low
    TIGHT = {"korea": 0.42, "nyesek": 0.24, "caranya": 0.24, "mulut": 0.2, "dites": 0.2, "jelas": 0.22, "annyeong": 0.24,
             "koshik": 0.14, "selatan": 0.22, "lain": 0.3, "manusia": 0.24, "menduga": 0.18, "penjaganya": 0.22,
             "akrab": 0.24, "drakor": 0.26, "teman": 0.22, "gajah#3": 0.2, "udara": 0.24, "follow": 0.14, "sore": 0.14}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    PILL = "{\\fs30\\bord10\\shad0\\3c&H2D32EB&\\3a&H00&\\1c&HFFFFFF&}SATWA KAYAK KITA"
    # Real Pixabay photos open the reel (stock Asian elephants, not Koshik: 4292973 the trunk curled into its mouth, 4738276
    # facing the camera, mouth open, our own "annyeong" balloon beside it). The Higgsfield images of this batch
    # (generated via MCP, 22 Dec 2026, one reference sheet CS of the elephant, the same elephant young and the keeper),
    # framed by prep134.py: H1/H1t (the trunk tip inside his mouth), H2 (the young elephant alone at dusk, the keeper
    # walking off), H3/H3t (the elephant and the keeper, seen from behind), H4 (hands writing in bed next to a phone).
    # 5810995 (hands writing Hangul, turned upright) and 4658095 (two Asian elephants) are Pixabay. The CTA ends on 3509788
    # (an orangutan under a sheet of paper), the frame #135 opens on. skema134.py: kartu (the five words as a flashcard), everland
    # (photo of the park, map card of the Korean peninsula, the red dot falls on Yongin), tahun (one elephant per year,
    # 1995-2002, over clip 128477: a single elephant; 147029 from the storyboard shows a second one behind it).
    SHOTS = [
        (0, "bahasa", "img/4292973v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "pop", "tag": "foto stok: gajah Asia"}),
        ("bahasa", "alasannya", "img/4738276v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok: gajah Asia"}),
        ("alasannya", "caranya", "img/4292973t.jpg", 0, "f", False, {"zoom": 0.08, "grade": "muted", "tag": "foto stok: gajah Asia"}),
        ("caranya", "dimasukin", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dimasukin", "enam", "img/H1t.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("enam", "yang", "img/5810995v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "foto stok"}),
        ("yang", "namanya", "clips/skema_kartu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("namanya", "tujuh", "clips/skema_everland.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok · skema"}),
        ("tujuh", "temannya", "clips/skema_tahun.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("temannya", "peneliti", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("peneliti", "biar", "img/H3.jpg", 0, "f", False, {"zoom": 0.07, "grade": "warm", "tag": "ilustrasi"}),
        ("biar", "temanmu", "img/H3t.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("temanmu", "koshik#2", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "warm", "tag": "ilustrasi"}),
        ("koshik#2", "kini", "img/H1.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("kini", "follow", "img/4658095v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok: gajah Asia"}),
        ("follow", "end", "img/3509788v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "end", PILL, {"style": "Label", "pos": (7, 40, 112)}),
        (0, "bahasa", f"{{\\fs84}}{WT}GAJAH INI BELAJAR\\N{{\\fs150}}{Y}NGOMONG..."),
        ("bahasa", "alasannya", f"{{\\fs150}}{Y}BAHASA\\NKOREA!"),
        ("alasannya", "caranya", f"{{\\fs84}}{WT}ALASANNYA BIKIN\\N{{\\fs170}}{Y}NYESEK!"),
        ("nyesek", "nyesek+0.2", FLASH, {"raw": True}),
        ("caranya", "enam", f"{{\\fs84}}{WT}BELALAINYA MASUK\\N{{\\fs150}}{Y}KE MULUT!"),
        ("enam", "yang", f"{{\\fs150}}{Y}16 ORANG\\N{{\\fs84}}{WT}KOREA DITES"),
        ("enam", "yang", "disuruh menulis apa yang mereka dengar", LBL),
        ("yang", "namanya", f"{{\\fs76}}{WT}YANG PALING JELAS:\\N{{\\fs130}}{Y}ANNYEONG!"),
        ("namanya", "tujuh", f"{{\\fs84}}{WT}NAMANYA\\N{{\\fs150}}{Y}KOSHIK"),
        ("everland", "tujuh", "Everland, Korea Selatan", LBL),
        ("tujuh", "temannya", f"{{\\fs170}}{Y}7 TAHUN\\N{{\\fs84}}{WT}TANPA GAJAH LAIN"),
        ("temannya", "peneliti", f"{{\\fs84}}{WT}TEMANNYA CUMA\\N{{\\fs150}}{Y}MANUSIA"),
        ("peneliti", "biar", f"{{\\fs76}}{WT}PENELITI MENDUGA:\\N{{\\fs130}}{Y}IA NIRU\\NPENJAGANYA"),
        ("biar", "temanmu", f"{{\\fs84}}{WT}BIAR\\N{{\\fs170}}{Y}AKRAB"),
        ("temanmu", "koshik#2", f"{{\\fs84}}{WT}TEMANMU:\\N{{\\fs130}}{Y}DEMI DRAKOR"),
        ("koshik#2", "kini", f"{{\\fs84}}{WT}KOSHIK:\\N{{\\fs130}}{Y}DEMI TEMAN!"),
        ("belajar#2", "kini", "kirim ke temanmu yang belajar Korea\\Ngara-gara drakor", LBL),
        ("kini", "follow", f"{{\\fs84}}{WT}KINI BARENG\\N{{\\fs130}}{Y}HATI & UDARA"),
        ("hati", "follow", "iya, itu nama asli kedua gajahnya", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "nanti sore: orangutan yang upload foto", LBL),
    ]
    FIX = {}
elif EP == "135":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo135.mp3"  # one v4 take, 29,81 s (TTS "Fesbuk", "Nonya"); Scribe heard "Facebook", "Wina, Austria" right and
    # wrote "Nona" for Nonja; the pauses fit, so none is cut
    TIGHT = {"facebook": 1.0, "fans-nya": 1.0, "tahu": 1.0, "temanmu": 1.0, "dilelang": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    PILL = "{\\fs30\\bord10\\shad0\\3c&H2D32EB&\\3a&H00&\\1c&HFFFFFF&}SATWA KAYAK KITA"
    # Real Pixabay photos open the reel (3509788: a zoo orangutan under a sheet of brown paper, a stock photo,
    # not Nonja; 5612149 raisins; 4473134 an orangutan, finger at its lip). The Higgsfield images of this batch
    # (generated via MCP, 22 Dec 2026, one reference sheet CS of the orangutan and the camera box), framed by
    # prep135.py: H1/H1t (she presses the button, one raisin falls), H2 (she holds the camera, puzzled), H3 (the canvases;
    # the thumbprint is ours, drawn over the AI's handprint), H4 (hands framing a plate of fried rice). The reel ends on 3509788, the frame it
    # opens on. skema135.py: post (the photo shrinks into a plain post card, KIRIM), fans (a counter to 75.000+), wina
    # (Schönbrunn 7205048 and a map card, the red dot falls on Vienna), kirim (three blurry snapshots fly off), bantu
    # (dashed line Vienna -> East Kalimantan over the forest clip 233197).
    SHOTS = [
        (0, "upload", "img/3509788v.jpg", 0, "f", False, {"zoom": 0.05, "grade": "pop", "tag": "foto stok"}),
        ("upload", "dibayar", "clips/skema_post.mp4", 0, "v", False, {"zoom": 0.0, "grade": "pop", "tag": "foto stok · reka ulang"}),
        ("dibayar", "fans-nya", "img/5612149v.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "foto stok"}),
        ("fans-nya", "padahal", "clips/skema_fans.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok · skema"}),
        ("padahal", "kalau", "img/4473134v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "foto stok"}),
        ("kalau", "namanya", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("namanya", "tiap", "clips/skema_wina.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok · skema"}),
        ("tiap", "keluar", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("keluar", "fotonya", "img/H1t.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("fotonya", "persis", "clips/skema_kirim.mp4", 0, "v", False, {"zoom": 0.0, "tag": "reka ulang"}),
        ("persis", "tapi", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "warm", "tag": "ilustrasi"}),
        ("tapi", "buat", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("buat", "follow", "clips/skema_bantu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("follow", "end", "img/3509788v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "end", PILL, {"style": "Label", "pos": (7, 40, 112)}),
        (0, "upload", f"{{\\fs130}}{Y}ORANGUTAN\\N{{\\fs84}}{WT}KALIMANTAN INI..."),
        ("upload", "dibayar", f"{{\\fs84}}{WT}UPLOAD FOTO\\N{{\\fs130}}{Y}KE FACEBOOK"),
        ("dibayar", "fans-nya", f"{{\\fs84}}{WT}DIBAYAR\\N{{\\fs170}}{Y}KISMIS!"),
        ("kismis", "kismis+0.2", FLASH, {"raw": True}),
        ("fans-nya", "padahal", f"{{\\fs84}}{WT}FANS-NYA\\N{{\\fs150}}{Y}TEMBUS..."),
        ("fans-nya", "padahal", "halaman Facebook, 2009–2011", LBL),
        ("padahal", "kalau", f"{{\\fs84}}{WT}PADAHAL IA\\N{{\\fs130}}{Y}NGGAK TAHU..."),
        ("kalau", "namanya", f"{{\\fs84}}{WT}KALAU LAGI\\N{{\\fs150}}{Y}MOTRET!"),
        ("namanya", "tiap", f"{{\\fs150}}{Y}NONJA\\N{{\\fs84}}{WT}DARI WINA, AUSTRIA"),
        ("kebun", "tiap", "jenis: orangutan Kalimantan · lahir di Wina, 1976", LBL),
        ("tiap", "fotonya", f"{{\\fs130}}{Y}1 TOMBOL\\N{{\\fs84}}{WT}= 1 KISMIS"),
        ("fotonya", "persis", f"{{\\fs84}}{WT}FOTONYA?\\N{{\\fs130}}{Y}TERKIRIM\\NSENDIRI!"),
        ("persis", "tapi", f"{{\\fs84}}{WT}PERSIS\\N{{\\fs150}}{Y}TEMANMU"),
        ("yang", "tapi", "kirim ke temanmu\\Nyang posting cuma demi like", LBL),
        ("tapi", "buat", f"{{\\fs150}}{Y}20 FOTO\\N{{\\fs84}}{WT}TERBAIK DILELANG"),
        ("dua", "buat", "eBay, Januari 2010 · 155 foto diunggah", LBL),
        ("buat", "follow", f"{{\\fs76}}{WT}BUAT BANTU SAUDARANYA\\N{{\\fs120}}{Y}DI KALIMANTAN!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("masih", "end", "masih ada satwa yang kelakuannya kayak kita", LBL),
    ]
    FIX = {}
elif EP == "136":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo136.mp3"  # one v4 take, 31,79 s (TTS "cet" for chat); Scribe heard every word right; plain pauses are
    # shortened to about 0,24 s, the ones after "sambung...", "dikerjain..." and "malam..." are kept
    TIGHT = {"sambung": 1.0, "dikerjain": 1.0, "malam": 1.0, "nanya": 0.24, "militer": 0.24, "bukan": 0.24, "udara": 0.24,
             "koran": 0.24, "nangis": 0.24, "pelacak": 0.24, "lagi": 0.2, "chat": 0.22}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay photos open the reel (stock pictures, not the people of the story: 7701573 and 7701574, one boy with a
    # rotary phone, our own balloon on the second; 79529, a radar screen and lit keys, cut so that no face shows). The Muse
    # Image 2.0 images of this batch (Higgsfield, 23 Dec 2026, one character sheet and one empty room as references), framed
    # by prep136.py: H1/H1t (the colonel from behind, the glass map), H2 (the boy dials), H3 (he cries on the floor), H4 (the
    # colonel plays Santa), H5/H5t (the sleigh on the plotting board). The CTA ends on 3262715 (an octopus, one arm raised),
    # the frame #137 opens on. skema136.py: iklan (the newspaper ad, the red dot falls and becomes the ring around the small
    # print), kartu (the save card with tonight's hours over clip 119507), chat (a message lands in the family group).
    SHOTS = [
        (0, "yang", "img/7701573v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("yang", "dia", "img/79529v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("dia", "ini#2", "img/7701574v.jpg", 0, "f", False, {"zoom": 0.04, "grade": "pop", "tag": "foto stok"}),
        ("ini#2", "padahal", "img/7701574b.jpg", 0, "f", False, {"zoom": 0.05, "grade": "pop", "tag": "foto stok"}),
        ("padahal", "tahun", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("tahun", "nomornya", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "warm", "tag": "ilustrasi"}),
        ("nomornya", "kata", "clips/skema_iklan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kata", "sampai", "img/H1t.jpg", 0, "f", False, {"zoom": 0.09, "grade": "base", "tag": "ilustrasi"}),
        ("sampai", "akhirnya", "img/H3.jpg", 0, "f", False, {"zoom": 0.05, "grade": "warm", "tag": "ilustrasi"}),
        ("akhirnya", "anak", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("anak", "kereta", "img/H5.jpg", 0, "f", False, {"zoom": 0.06, "grade": "base", "tag": "ilustrasi"}),
        ("kereta", "dan", "img/H5t.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("dan", "kirim", "clips/skema_kartu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("kirim", "follow", "clips/skema_chat.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "img/3262715v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "yang", f"{{\\fs84}}{WT}BOCAH INI\\N{{\\fs108}}{Y}SALAH SAMBUNG..."),
        ("yang", "dia", f"{{\\fs84}}{WT}YANG ANGKAT:\\N{{\\fs150}}{Y}MARKAS\\NMILITER!"),
        ("markas", "markas+0.2", FLASH, {"raw": True}),
        ("dia", "ini#2", f"{{\\fs130}}{Y}DIA NANYA..."),
        ("padahal", "tahun", f"{{\\fs84}}{WT}TUGAS MEREKA: MANTAU\\N{{\\fs130}}{Y}SERANGAN\\NUDARA!"),
        ("tugas", "tahun", "CONAD, komando pertahanan udara\\Nmasa Perang Dingin", LBL),
        ("tahun", "nomornya", f"{{\\fs190}}{Y}1955\\N{{\\fs76}}{WT}COLORADO, AMERIKA"),
        ("nomornya", "kata", f"{{\\fs84}}{WT}NOMORNYA DARI\\N{{\\fs130}}{Y}IKLAN KORAN"),
        ("nomornya", "kata", "saduran iklan toko, 1955", LBL),
        ("kata", "sampai", f"{{\\fs84}}{WT}KOLONELNYA KIRA\\N{{\\fs130}}{Y}DIKERJAIN..."),
        ("kata", "sampai", "menurut cerita keluarganya (NPR, 2014)", LBL),
        ("sampai", "akhirnya", f"{{\\fs84}}{WT}BOCAHNYA\\N{{\\fs150}}{Y}NANGIS..."),
        ("akhirnya", "anak", f"{{\\fs150}}{Y}“HO HO HO!”\\N{{\\fs76}}{WT}SATU RUANGAN MELONGO"),
        ("anak", "kereta", f"{{\\fs84}}{WT}ANAK BUAHNYA\\N{{\\fs130}}{Y}IKUTAN!"),
        ("kereta", "dan", f"{{\\fs84}}{WT}DI PAPAN PELACAK\\N{{\\fs150}}{Y}PESAWAT!"),
        ("dan", "kirim", f"{{\\fs84}}{WT}BUKA NANTI MALAM\\N{{\\fs130}}{Y}18.00 WIB"),
        ("kirim", "follow", f"{{\\fs76}}{WT}TEMANMU YANG SUKA\\N{{\\fs100}}{Y}SALAH KIRIM CHAT"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "nanti sore: gurita nonjok ikan", LBL),
    ]
    FIX = {}  # "lima lima" is in NUMS
elif EP == "137":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo137.mp3"  # one v4 take, 31,24 s; Scribe heard every word right ("ngebales" for "ngebalas", both are said);
    # plain pauses are shortened to about 0,24-0,28 s, the ones after "ikan...", "ikut..." and "lagi..." are kept
    TIGHT = {"ikan": 1.0, "ikut": 1.0, "lagi": 1.0, "kelompok": 0.26, "makanan": 0.26, "tonjok": 0.26, "merekamnya": 0.28,
             "mutusin": 0.26, "berhenti": 0.28, "ngebalas": 0.28, "makan": 0.24, "indonesia": 0.24, "nama#2": 0.24}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    PILL = "{\\fs30\\bord10\\shad0\\3c&H2D32EB&\\3a&H00&\\1c&HFFFFFF&}SATWA KAYAK KITA"
    # Real Pixabay photos open the reel (stock animals, not the ones of the study: 3262715 an octopus with one arm raised,
    # 1886582 a grouper seen from below with our own name sticker, 1118892 a red grouper on the coral). The Muse Image 2.0
    # images of this batch (Higgsfield, 23 Dec 2026, one character sheet and one empty reef as references), framed by
    # prep137.py: H1 (the grouper hangs around while two goatfish dig), H4/H4t (all move on), H5t (the grouper keeps off).
    # 1198 is an octopus walking off (Pixabay). The reel ends on 3262715, the frame it opens on. skema137.py: tonjok (H5,
    # then the punch H2 with a jolt), laut (reef clip 123272 filmed in the Red Sea, the red dot falls on the map), tugas (H3,
    # then the task card to save), indo (red dots on Wakatobi and Banggai), laporan (the report cover, stamp NUMPANG NAMA).
    SHOTS = [
        (0, "yang", "img/3262715v.jpg", 0, "f", False, {"zoom": 0.10, "grade": "pop", "tag": "foto stok"}),
        ("yang", "nama", "img/1886582v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("nama", "kerapu", "img/1886582s.jpg", 0, "f", False, {"zoom": 0.06, "grade": "pop", "tag": "foto stok"}),
        ("kerapu", "cuma", "img/1118892v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "bright", "tag": "foto stok"}),
        ("cuma", "hampir", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "pop", "tag": "ilustrasi"}),
        ("hampir", "peneliti", "clips/skema_tonjok.mp4", 0, "v", False, {"zoom": 0.0, "grade": "pop", "tag": "ilustrasi"}),
        ("peneliti", "ikan#2", "clips/skema_laut.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("ikan#2", "begitu", "clips/skema_tugas.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("begitu", "tonjokannya", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "pop", "tag": "ilustrasi"}),
        ("tonjokannya", "ikannya", "img/H4t.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "ilustrasi"}),
        ("ikannya", "kalau", "img/H5t.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "ilustrasi"}),
        ("kalau", "jenis", "clips/1198v.mp4", 0, "v", False, {"zoom": 0.04, "grade": "pop", "tag": "video stok"}),
        ("jenis", "kirim", "clips/skema_indo.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kirim", "follow", "clips/skema_laporan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok · skema"}),
        ("follow", "end", "img/3262715v.jpg", 0, "f", False, {"zoom": "pull", "grade": "pop", "tag": "foto stok"}),
    ]
    TITLES = [
        (0, "end", PILL, {"style": "Label", "pos": (7, 40, 112)}),
        (0, "yang", f"{{\\fs84}}{WT}GURITA INI\\N{{\\fs120}}{Y}NONJOK IKAN..."),
        ("yang", "di", f"{{\\fs84}}{WT}YANG\\N{{\\fs120}}{Y}NUMPANG NAMA"),
        ("di", "kerapu", f"{{\\fs84}}{WT}DI KERJA\\N{{\\fs140}}{Y}KELOMPOK!"),
        ("kerapu", "cuma", f"{{\\fs84}}{WT}KERAPU INI\\N{{\\fs120}}{Y}JARANG NYARI"),
        ("cuma", "hampir", f"{{\\fs84}}{WT}YANG LAIN NYARI,\\N{{\\fs112}}{Y}DIA NUNGGUIN!"),
        ("hampir", "kena", f"{{\\fs84}}{WT}HAMPIR SEPARUH\\N{{\\fs120}}{Y}WAKTU IKUT..."),
        ("kena", "peneliti", f"{{\\fs84}}{WT}KENA\\N{{\\fs170}}{Y}TONJOK!"),
        ("peneliti", "ikan#2", f"{{\\fs84}}{WT}DIREKAM DI\\N{{\\fs130}}{Y}LAUT MERAH"),
        ("ikan#2", "gurita#2", f"{{\\fs84}}{WT}IKAN LAIN\\N{{\\fs130}}{Y}NYARI"),
        ("gurita#2", "begitu", f"{{\\fs84}}{WT}GURITA YANG\\N{{\\fs130}}{Y}MUTUSIN"),
        ("begitu", "tonjokannya", f"{{\\fs84}}{WT}KELOMPOKNYA\\N{{\\fs120}}{Y}GERAK LAGI?"),
        ("tonjokannya", "ikannya", f"{{\\fs84}}{WT}TONJOKANNYA\\N{{\\fs130}}{Y}BERHENTI"),
        ("ikannya", "kalau", f"{{\\fs84}}{WT}IKANNYA\\N{{\\fs112}}{Y}NGGAK NGEBALAS"),
        ("kalau", "jenis", f"{{\\fs84}}{WT}GURITA PERGI ="),
        ("semua", "jenis", f"{{\\fs84}} \\N{{\\fs100}}{Y}SEMUA\\NNGGAK MAKAN!"),
        ("pergi", "jenis", "kata penelitinya", LBL),
        ("jenis", "kirim", f"{{\\fs84}}{WT}BANYAK DI LAUT\\N{{\\fs130}}{Y}INDONESIA!"),
        ("gurita#3", "kirim", "gurita siang (Octopus cyanea)", LBL),
        ("kirim", "follow", f"{{\\fs76}}{WT}TEMANMU YANG CUMA\\N{{\\fs120}}{Y}NUMPANG NAMA"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("masih", "end", "masih banyak satwa kayak kita", LBL),
    ]
    FIX = {}
elif EP == "138":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo138.mp3"  # one v4 take, 32,99 s (TTS "Niil" for Neil); Scribe heard every word right; plain pauses are
    # shortened to about 0,2-0,24 s, the ones after "sembarangan...", "orang...", "main..." and "aturan..." are kept
    TIGHT = {"sembarangan": 1.0, "orang": 1.0, "main": 1.0, "aturan": 1.0, "tangan": 0.24, "kerja": 0.22, "neil": 0.2,
             "digeser": 0.22, "ton": 0.2, "ini#2": 0.2, "tasmania": 0.22, "peneliti": 0.18, "gulat": 0.22, "manusianya": 0.24,
             "sembarangan#2": 0.22}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    PILL = "{\\fs30\\bord10\\shad0\\3c&H2D32EB&\\3a&H00&\\1c&HFFFFFF&}SATWA KAYAK KITA"
    # Real Pixabay photos open the reel (stock elephant seals, not Neil: 3873680 with our own cone and no-parking stickers,
    # 5027743 the side-eye, 5027744 asleep on its back; later 337608 with its mouth open and 3175407 two of them sparring).
    # The Muse Image 2.0 images of this batch (Higgsfield, 24 Dec 2026, one character sheet and one empty street as
    # references), framed by prep138.py: H1 (asleep across the driveway), H2 (chin on a fallen post), H4 (alone on the road),
    # H3 (leans on the car). skema138.py: stiker (the stickers drop), timbangan (a dial hits 1.000 kg), tasmania (drone clip
    # 208945 filmed in Tasmania, the red dot falls on the map), tagihan (the bill), aturan (the rules board), manusia (H5: the
    # camera pans from the sleeping seal to the three cars behind the cones), tilang (the joke parking ticket to send). The CTA
    # ends on 105226 (a black rooster, beak shut), the frame #139 opens on.
    SHOTS = [
        (0, "sampai", "clips/skema_stiker.mp4", 0, "v", False, {"zoom": 0.0, "grade": "pop", "tag": "foto stok"}),
        ("sampai", "pernah", "img/5027743v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("pernah", "pemiliknya", "img/5027744v.jpg", 0, "f", False, {"zoom": 0.06, "grade": "pop", "tag": "foto stok"}),
        ("pemiliknya", "namanya", "img/H1.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("namanya", "beratnya", "img/337608v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok"}),
        ("beratnya", "tengah", "clips/skema_timbangan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("tengah", "neil#2", "clips/skema_tasmania.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video stok · skema"}),
        ("neil#2", "tiang", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("tiang", "kata", "clips/skema_tagihan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kata", "ia", "img/3175407v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok"}),
        ("ia", "jadi", "img/H4.jpg", 0, "f", False, {"zoom": 0.05, "grade": "base", "tag": "ilustrasi"}),
        ("jadi", "akhirnya", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("akhirnya", "yang", "clips/skema_aturan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("yang", "kirim", "clips/skema_manusia.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi"}),
        ("kirim", "follow", "clips/skema_tilang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "clips/105226v.mp4", 0, "v", False, {"zoom": 0.0, "grade": "pop", "tag": "video stok"}),
    ]
    TITLES = [
        (0, "end", PILL, {"style": "Label", "pos": (7, 40, 112)}),
        (0, "sampai", f"{{\\fs84}}{WT}ANJING LAUT INI\\N{{\\fs100}}{Y}PARKIR\\NSEMBARANGAN..."),
        ("sampai", "pernah", f"{{\\fs84}}{WT}SAMPAI\\N{{\\fs120}}{Y}PEMERINTAH\\NTURUN TANGAN!"),
        ("pernah", "pemiliknya", f"{{\\fs84}}{WT}NGALANGIN\\N{{\\fs120}}{Y}MOBIL ORANG..."),
        ("pemiliknya", "namanya", f"{{\\fs84}}{WT}PEMILIKNYA\\N{{\\fs130}}{Y}BATAL KERJA!"),
        ("pemiliknya", "namanya", "NPR, 2023", LBL),
        ("namanya", "mau", f"{{\\fs84}}{WT}NAMANYA\\N{{\\fs190}}{Y}NEIL"),
        ("mau", "beratnya", f"{{\\fs84}}{WT}MAU\\N{{\\fs150}}{Y}DIGESER?"),
        ("beratnya", "tengah", f"{{\\fs84}}{WT}BERATNYA\\N{{\\fs170}}{Y}1 TON!"),
        ("tengah", "neil#2", f"{{\\fs84}}{WT}TENGAH TAHUN INI\\N{{\\fs120}}{Y}DI TASMANIA"),
        ("neil#2", "tiang", f"{{\\fs84}}{WT}NEIL ROBOHIN\\N{{\\fs150}}{Y}10 TIANG!"),
        ("tiang", "kata", f"{{\\fs84}}{WT}TAGIHANNYA\\N{{\\fs130}}{Y}±Rp380 JUTA"),
        ("kata", "ia", f"{{\\fs84}}{WT}BIASANYA GULAT\\N{{\\fs130}}{Y}SAMA TEMAN"),
        ("ia", "jadi", f"{{\\fs84}}{WT}NEIL?\\N{{\\fs140}}{Y}SENDIRIAN..."),
        ("jadi", "akhirnya", f"{{\\fs84}}{WT}LAWANNYA\\N{{\\fs170}}{Y}MOBIL!"),
        ("akhirnya", "yang", f"{{\\fs84}}{WT}PEMERINTAH\\N{{\\fs120}}{Y}BIKIN ATURAN"),
        ("yang", "malah", f"{{\\fs84}}{WT}YANG PARKIRNYA\\N{{\\fs130}}{Y}DIBATASI..."),
        ("malah", "malah+0.2", FLASH, {"raw": True}),
        ("malah", "kirim", f"{{\\fs84}}{WT}MALAH\\N{{\\fs130}}{Y}MANUSIANYA!"),
        ("kirim", "follow", f"{{\\fs76}}{WT}TEMANMU YANG PARKIR\\N{{\\fs112}}{Y}SEMBARANGAN"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("nanti", "end", "nanti sore: ayam jago takut sama bos", LBL),
    ]
    FIX = {}
elif EP == "139":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.4, 30.0
    AUDIO = "vo139.mp3"  # one v4 take, 30,28 s; Scribe heard every word right; plain pauses are shortened a little, the ones
    # after "berkokok...", "seruangan..." and "berkokok..." are kept
    TIGHT = {"berkokok": 1.0, "berkokok#2": 1.0, "seruangan": 1.0, "telat": 1.0, "dipindahin": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LBL = {"style": "Label", "pos": (5, 540, 1500)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    PILL = "{\\fs30\\bord10\\shad0\\3c&H2D32EB&\\3a&H00&\\1c&HFFFFFF&}SATWA KAYAK KITA"
    # Real Pixabay pictures open the reel (stock animals, not the ones of the study: 105226 a black rooster with its beak
    # shut, 10558011 a red rooster crowing, 6804328 an office at night, 3919446 chickens in a row; later 154675 a rooster
    # crowing on a trunk and 5494052 a red junglefowl). The Muse Image 2.0 images of this batch (Higgsfield, 24 Dec 2026, one
    # character sheet and one empty yard as references), framed by prep139.py: H2 (the boss asleep, three wait), H3 (number two
    # crows), H5 (four cages, one crows), H4 (two keep their beaks shut). skema139.py: diam (a thought cloud with three dots), pindah
    # (the boss is lifted off his perch, a dashed outline stays), bagan (the coop's organisation chart to save), peta (red dots
    # on Sumatra and Java), grup (the coop's group chat). The reel ends on the frame it opens on.
    SHOTS = [
        (0, "kalau", "clips/skema_diam.mp4", 0, "v", False, {"zoom": 0.0, "grade": "pop", "tag": "video stok"}),
        ("kalau", "mirip", "img/10558011v.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "foto stok"}),
        ("mirip", "bosnya#2", "img/6804328v.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok"}),
        ("bosnya#2", "semua", "img/3919446v.jpg", 0, "f", False, {"zoom": 0.05, "grade": "pop", "tag": "foto stok"}),
        ("semua", "bosnya#3", "img/H2.jpg", 0, "f", False, {"zoom": 0.06, "grade": "base", "tag": "ilustrasi"}),
        ("bosnya#3", "nomor", "clips/skema_pindah.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi"}),
        ("nomor", "peneliti", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("peneliti", "urutannya", "img/H5.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("urutannya", "padahal", "clips/skema_bagan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("padahal", "tapi", "clips/154675v.mp4", 0, "v", False, {"zoom": 0.04, "grade": "pop", "tag": "video stok"}),
        ("tapi", "leluhur", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("leluhur", "liar", "img/5494052v.jpg", 0, "f", False, {"zoom": 0.07, "grade": "pop", "tag": "foto stok"}),
        ("liar", "kirim", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto stok · skema"}),
        ("kirim", "follow", "clips/skema_grup.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "clips/105226l.mp4", 0, "v", False, {"zoom": 0.0, "grade": "pop", "tag": "video stok"}),
    ]
    TITLES = [
        (0, "end", PILL, {"style": "Label", "pos": (7, 40, 112)}),
        (0, "kalau", f"{{\\fs84}}{WT}AYAM JAGO NGGAK\\N{{\\fs100}}{Y}BERANI BERKOKOK..."),
        ("kalau", "mirip", f"{{\\fs84}}{WT}KALAU BOSNYA\\N{{\\fs130}}{Y}BELUM MULAI!"),
        ("mirip", "bosnya#2", f"{{\\fs84}}{WT}MIRIP KITA\\N{{\\fs100}}{Y}NUNGGUIN\\NBOS PULANG"),
        ("bosnya#2", "semua", f"{{\\fs84}}{WT}BOSNYA\\N{{\\fs170}}{Y}TELAT?"),
        ("semua", "bosnya#3", f"{{\\fs84}}{WT}SEMUA\\N{{\\fs130}}{Y}IKUT NUNGGU!"),
        ("bosnya#3", "nomor", f"{{\\fs84}}{WT}BOSNYA\\N{{\\fs140}}{Y}DIPINDAHIN?"),
        ("nomor", "peneliti", f"{{\\fs84}}{WT}NO. 2 LANGSUNG\\N{{\\fs140}}{Y}AMBIL ALIH!"),
        ("peneliti", "urutannya", f"{{\\fs84}}{WT}PENELITI JEPANG UJI\\N{{\\fs104}}{Y}4 JAGO SERUANGAN"),
        ("peneliti", "urutannya", "Scientific Reports, 2015", LBL),
        ("urutannya", "padahal", f"{{\\fs68}}{WT}URUTANNYA HAMPIR SELALU\\N{{\\fs110}}{Y}SESUAI PANGKAT!"),
        ("padahal", "tapi", f"{{\\fs84}}{WT}YANG LAIN\\N{{\\fs104}}{Y}SEBENARNYA BISA"),
        ("tapi", "leluhur", f"{{\\fs84}}{WT}TAPI\\N{{\\fs140}}{Y}PILIH SABAR!"),
        ("leluhur", "liar", f"{{\\fs84}}{WT}LELUHURNYA\\N{{\\fs98}}{Y}AYAM HUTAN MERAH"),
        ("leluhur", "liar", "Gallus gallus", LBL),
        ("liar", "kirim", f"{{\\fs84}}{WT}MASIH LIAR DI\\N{{\\fs120}}{Y}SUMATRA & JAWA"),
        ("kirim", "follow", f"{{\\fs76}}{WT}TEMANMU YANG PALING\\N{{\\fs112}}{Y}TAKUT SAMA BOS"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("masih#2", "end", "masih banyak satwa kayak kita", LBL),
    ]
    FIX = {}
elif EP == "102":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo102.mp3"  # one v4 take, 32,13 s (TTS "Pitagoras"); plain pauses tightened, the dramatic ones after
    # "mati...", "kabur...", the third "kacang..." and "Konyol?" kept; TARGET speeds the rest up a little
    TIGHT = {"mati": 1.0, "kabur": 1.0, "kacang#3": 1.0, "konyol": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}   # under the captions, clear of the sandals in H5 and the bust's face
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay photos open the reel (the "PITAGORA" bust in Rome, a chalkboard a²+b²=c², the Samos monument, a bean
    # plant); the Higgsfield images of this batch (generated via MCP, 6 Dec 2026), framed by prep102.py: H1 (courtyard,
    # Pythagoras from behind forbidding the bowl of fava beans), H2 (a bean before a glowing gate of the underworld),
    # H3 (the burning house, torch-bearers, Pythagoras walking off; H3b its punch-in), H4 (he stops at the edge of the
    # moonlit bean field), H5 (his heels and robe hem from behind at the first bean plants, torchlight and the pursuers' shadows). He never shows a face.
    # skema102.py: sel (3D blood cells darkened, cells crack and burst) and peta (Mediterranean, coasts glow red,
    # FAVISME chip, then a push to southern Italy: KROTON pin lit, small SAMOS pin).
    SHOTS = [
        (0, "pemilik", "img/4670070.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "foto: patung dada Pythagoras di Roma"}),
        ("pemilik", "konon", "img/5974278.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": "foto stok"}),
        ("konon", "daripada", "img/3754825.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.6, "grade": "pop", "tag": "foto: monumen Pythagoras di Samos, Yunani"}),
        ("daripada", "muridnya", "clips/21476.mp4", 0, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "pop", "tag": "video: tanaman kacang hari ini"}),
        ("muridnya", "katanya", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("katanya", "musuh", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("musuh", "dia", "img/H3.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dia", "lalu", "img/H3b.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("lalu", "dan", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dan", "konyol", "img/H5.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("konyol", "ternyata", "img/9400499.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "foto: kacang fava"}),
        ("ternyata", "menghancurkan", "img/5479434.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.75, "grade": "pop", "tag": "foto: kacang fava"}),
        ("menghancurkan", "namanya", "clips/skema_sel.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi 3D · skema"}),
        ("namanya", "follow", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "img/4670070.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": "foto: patung dada Pythagoras di Roma"}),
    ]
    TITLES = [
        (0, "pemilik", f"{{\\fs160}}{Y}PYTHAGORAS"),
        ("pemilik", "konon", f"{{\\fs84}}{WT}PEMILIK RUMUS\\N{{\\fs140}}{Y}a² + b² = c²"),
        ("konon", "daripada", f"{{\\fs84}}{WT}KONON\\N{{\\fs140}}{Y}MEMILIH\\NMATI..."),
        ("konon", "daripada", "salah satu versi legenda kuno", LB),
        ("daripada", "muridnya", f"{{\\fs84}}{WT}DARIPADA MENGINJAK\\N{{\\fs140}}{Y}KEBUN\\NKACANG!"),
        ("kacang", "kacang+0.2", FLASH, {"raw": True}),
        ("muridnya", "katanya", f"{{\\fs84}}{WT}MURIDNYA\\N{{\\fs120}}{Y}DILARANG\\NMAKAN KACANG"),
        ("katanya", "musuh", f"{{\\fs84}}{WT}KATANYA MIRIP\\N{{\\fs120}}{Y}GERBANG\\NALAM BAKA!"),
        ("katanya", "musuh", "salah satu alasan, dicatat Aristoteles", LB),
        ("musuh", "dia", f"{{\\fs84}}{WT}MUSUH\\N{{\\fs130}}{Y}MEMBAKAR\\NRUMAH"),
        ("musuh", "dia", "rumah Milo di Kroton, Italia selatan", LB),
        ("dia", "lalu", f"{{\\fs84}}{WT}DIA\\N{{\\fs170}}{Y}KABUR..."),
        ("lalu", "dan", f"{{\\fs84}}{WT}BERHENTI DI DEPAN\\N{{\\fs140}}{Y}KEBUN\\NKACANG..."),
        ("dan", "konyol", f"{{\\fs84}}{WT}DAN MEMILIH\\N{{\\fs130}}{Y}TERTANGKAP."),
        ("dan", "konyol", "ada versi lain: mati kelaparan di Metapontum", LBL),
        ("konyol", "ternyata", f"{{\\fs180}}{Y}KONYOL?"),
        ("ternyata", "menghancurkan", f"{{\\fs84}}{WT}TERNYATA\\N{{\\fs130}}{Y}KACANG FAVA\\N{{\\fs84}}{WT}BISA..."),
        ("menghancurkan", "namanya", f"{{\\fs84}}{WT}MENGHANCURKAN\\N{{\\fs110}}{Y}SEL DARAH MERAH\\N{{\\fs76}}{WT}SEBAGIAN ORANG!"),
        ("menghancurkan", "namanya", "pada orang yang kekurangan enzim G6PD", LB),
        ("namanya", "banyak", f"{{\\fs84}}{WT}NAMANYA\\N{{\\fs170}}{Y}FAVISME"),
        ("banyak", "tempat", f"{{\\fs84}}{WT}BANYAK DI SEKITAR\\N{{\\fs140}}{Y}LAUT\\NTENGAH..."),
        ("tempat", "follow", f"{{\\fs84}}{WT}TEMPAT\\N{{\\fs120}}{Y}PYTHAGORAS\\NTINGGAL!"),
        ("tempat", "follow", "dugaan sebagian dokter (BMJ 2005), belum terbukti", LB),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LBL),
    ]
    FIX = {"Pitagoras,": "Pythagoras,", "Pitagoras": "Pythagoras"}  # TTS spelling
elif EP == "103":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.7, 30.0
    AUDIO = "vo103.mp3"  # 7 Dec re-cut: new v4 take, 29,28 s, person-first hook ("Pangeran dari Tidore ini menulis
    # Al-Qur'an dari ingatan... di pulau penjara yang kelak mengurung Nelson Mandela!"), no pause tightened.
    # (6 Dec take: 30,04 s, opened "Pulau penjara Nelson Mandela...")
    TIGHT = None  # the 29,28 s take is kept whole (natural pauses), PAD 0,7 lands it on 30,0 s
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}   # under the captions, clear of the pages in H4 and the case in H5
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    BK = "foto: Bo-Kaap, Cape Town hari ini"
    # Real Pixabay photos open the reel (the Robben Island cell block, Mandela's statue, Tidore, Robben Island seen from
    # Table Mountain); the Higgsfield images of this batch (generated via MCP, 6 Dec 2026), framed by prep103.py: H1 (Tuan
    # Guru from behind writing in his cell, the pages blurred), H2 (rowing boat to the island), H3 (at the mosque door,
    # 1794), H4 (attic: hands lifting the pages from a paper bag; H4b its punch-in, pages blurred), H5 (the open
    # manuscript in a thick glass case, blurred). Tuan Guru never shows a face; no AI script can be read.
    # skema103.py: peta (Indian Ocean, Tidore pin, dashed arc to Cape Town, 1780 chip, ±11.800 km).
    SHOTS = [
        # 7 Dec hook: the person first (H1b punch on Tuan Guru writing, then H1 wide), the prison and Mandela as the twist
        (0, "menulis", "img/H1b.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("menulis", "di", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("di", "yang", "img/589020.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "bw", "tag": "foto: penjara Pulau Robben hari ini"}),
        ("yang", "belanda", "img/997563.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.3, "grade": "pop", "tag": "foto: patung Nelson Mandela"}),
        ("belanda", "mengira", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("mengira", "setelah", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("setelah", "dan", "img/8683881.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": BK}),
        ("dan", "alquran#2", "img/H3.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("alquran#2", "ditemukan", "img/5385906.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.6, "grade": "base", "tag": "foto: mushaf modern, bukan tulisan Tuan Guru"}),
        ("ditemukan", "dalam", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dalam", "kini", "img/H4b.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("kini", "dijaga", "img/3349542.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.4, "grade": "pop", "tag": BK}),
        ("dijaga", "follow", "img/H5.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "img/5004905.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "foto: Table Mountain, Cape Town"}),
    ]
    TITLES = [
        (0, "menulis", f"{{\\fs84}}{WT}PANGERAN\\N{{\\fs130}}{Y}DARI TIDORE"),
        ("menulis", "di", f"{{\\fs84}}{WT}MENULIS\\N{{\\fs140}}{Y}AL-QUR'AN\\N{{\\fs84}}{WT}DARI {Y}INGATAN..."),
        ("menulis", "di", "menurut riwayat", LB),
        ("di", "yang", f"{{\\fs84}}{WT}DI PULAU\\N{{\\fs150}}{Y}PENJARA..."),
        ("yang", "nelson", f"{{\\fs84}}{WT}YANG KELAK\\N{{\\fs110}}{Y}MENGURUNG..."),
        ("nelson", "belanda", f"{{\\fs120}}{Y}NELSON\\NMANDELA!"),
        ("mandela", "mandela+0.2", FLASH, {"raw": True}),
        ("belanda", "mengira", f"{{\\fs76}}{WT}DIBUANG {Y}BELANDA (VOC)\\N{{\\fs110}}{Y}KE UJUNG\\NAFRIKA"),
        ("mengira", "setelah", f"{{\\fs84}}{WT}MENGIRA RIWAYATNYA\\N{{\\fs140}}{Y}BAKAL\\NTAMAT..."),
        ("setelah", "dan", f"{{\\fs76}}{WT}SETELAH BEBAS (1793)\\NDIPANGGIL\\N{{\\fs130}}{Y}\"TUAN GURU\""),
        ("setelah", "dan", "bahasa Melayu: guru yang dihormati", LB),
        ("dan", "alquran#2", f"{{\\fs84}}{WT}MENDIRIKAN\\N{{\\fs120}}{Y}MASJID PERTAMA\\N{{\\fs84}}{WT}DI AFRIKA SELATAN!"),
        ("dan", "alquran#2", "Masjid Auwal, Bo-Kaap, 1794 · ia imam pertamanya", LB),
        ("alquran#2", "ditemukan", f"{{\\fs130}}{Y}AL-QUR'AN\\N{{\\fs84}}{WT}TULISAN TANGANNYA..."),
        ("ditemukan", "dalam", f"{{\\fs84}}{WT}DITEMUKAN DI\\N{{\\fs130}}{Y}LOTENG\\NMASJID"),
        ("ditemukan", "dalam", "pertengahan 1980-an, saat renovasi", LBL),
        ("dalam", "kini", f"{{\\fs84}}{WT}DALAM\\N{{\\fs140}}{Y}KANTONG\\NKERTAS!"),
        ("kini", "dijaga", f"{{\\fs180}}{Y}KINI..."),
        ("dijaga", "follow", f"{{\\fs84}}{WT}DIJAGA DALAM\\N{{\\fs130}}{Y}KOTAK\\NANTIPELURU!"),
        ("antipeluru", "antipeluru+0.2", FLASH, {"raw": True}),
        ("dijaga", "follow", "tahan api dan antipeluru · dipajang di Masjid Auwal", LBL),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "besok ada yang lebih aneh", LB),
    ]
    FIX = {}
elif EP == "101":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo101.mp3"  # one v4 take, 31,56 s; plain pauses tightened, the dramatic ones after "Bengkulu...",
    # "ngambek?" and "inilah..." kept; TARGET speeds the rest up a little
    TIGHT = {"bengkulu": 1.0, "ngambek": 1.0, "inilah": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1500)}   # under the captions
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    BH = "foto: beruang madu hari ini"
    # Real Pixabay photos open the reel (Raffles' statue in Singapore, a Rafflesia, a sun bear's face); the Higgsfield
    # images of this batch (generated via MCP, 5 Dec 2026), framed by prep101.py: H1 (the bear at the candlelit table with
    # a champagne flute, only Raffles' hand), H2 (nursery: the bear on its back, the dog, two children from behind), H3
    # (family lunch, Raffles and his wife from behind), H4 (bear, dog, cat and lory at one dish), H5 (the sulk, an empty
    # unlabelled bottle, Raffles' hand offering a mangosteen). No face of Raffles or his family is ever shown.
    # skema101.py: london (Regent's Park darkened, a gold "1826" seal for the Zoological Society of London).
    SHOTS = [
        (0, "yang", "img/1419597.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.18, "grade": "pop", "tag": "foto: patung Raffles di Singapura"}),
        ("yang", "memelihara", "img/2780849.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.95, "grade": "pop", "tag": "foto: bunga Rafflesia (Thailand)"}),
        ("memelihara", "dan", "img/19360.jpg", 0, "b", False, {"zoom": 0.1, "grade": "pop", "tag": BH}),  # kind b: the eyes sit under the title
        ("dan", "selain", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("selain", "beruangnya", "img/H1.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("beruangnya", "dan#2", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dan#2", "buah", "img/H3.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("buah", "dia", "img/2126750.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.47, "grade": "pop", "tag": "foto: manggis hari ini"}),
        ("dia", "kucing", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("kucing", "satusatunya", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("satusatunya", "waktu", "img/1421786.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.46, "grade": "pop", "tag": BH}),
        ("waktu", "dan#4", "img/H5.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dan#4", "dan#5", "img/1419597.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": "foto: patung Raffles di Singapura"}),
        ("dan#5", "follow", "clips/skema_london.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · foto: Regent's Park, London"}),
        ("follow", "end", "img/10229820.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": BH}),
    ]
    TITLES = [
        (0, "yang", f"{{\\fs170}}{Y}RAFFLES"),
        ("yang", "memelihara", f"{{\\fs84}}{WT}NAMANYA JADI\\N{{\\fs120}}{Y}BUNGA\\NRAFFLESIA"),
        ("memelihara", "dan", f"{{\\fs84}}{WT}MEMELIHARA\\N{{\\fs124}}{Y}BERUANG MADU\\N{{\\fs84}}{WT}DI {Y}BENGKULU..."),
        ("dan", "selain", f"{{\\fs84}}{WT}DAN BERUANG ITU\\N{{\\fs100}}{Y}OGAH MINUM\\NANGGUR..."),
        ("selain", "beruangnya", f"{{\\fs84}}{WT}SELAIN\\N{{\\fs170}}{Y}SAMPANYE!"),
        ("sampanye", "sampanye+0.2", FLASH, {"raw": True}),
        ("dan", "beruangnya", "ditulis Raffles sendiri di laporan ilmiahnya, 1821", LBL),  # under the captions, clear of the glass
        ("beruangnya", "dan#2", f"{{\\fs84}}{WT}DIBESARKAN BARENG\\N{{\\fs120}}{Y}ANAK-ANAK\\NRAFFLES"),
        ("dan#2", "buah", f"{{\\fs84}}{WT}DAN DIAJAK\\N{{\\fs130}}{Y}MAKAN\\NSEMEJA"),
        ("buah", "cuma", f"{{\\fs160}}{Y}BUAH?"),
        ("cuma", "dia", f"{{\\fs84}}{WT}CUMA MAU\\N{{\\fs160}}{Y}MANGGIS"),
        ("dia", "kucing", f"{{\\fs84}}{WT}DIA MAKAN\\N{{\\fs150}}{Y}SEPIRING..."),
        ("kucing", "satusatunya", f"{{\\fs84}}{WT}DENGAN\\N{{\\fs110}}{Y}KUCING, ANJING,\\NDAN NURI!"),
        ("satusatunya", "waktu", f"{{\\fs84}}{WT}SATU-SATUNYA SAAT\\N{{\\fs150}}{Y}DIA NGAMBEK?"),
        ("waktu", "dan#4", f"{{\\fs84}}{WT}WAKTU SAMPANYENYA\\N{{\\fs150}}{Y}TIDAK ADA!"),
        ("tidak", "tidak+0.2", FLASH, {"raw": True}),
        ("dan#4", "pendiri", f"{{\\fs84}}{WT}DAN RAFFLES\\N{{\\fs130}}{Y}INILAH..."),
        ("pendiri", "dan#5", f"{{\\fs84}}{WT}PENDIRI\\N{{\\fs150}}{Y}SINGAPURA"),
        ("pendiri", "dan#5", "mendirikan pos dagang Inggris di Singapura, 1819", LB),
        ("dan#5", "follow", f"{{\\fs84}}{WT}DAN {Y}KEBUN BINATANG\\N{{\\fs150}}{Y}LONDON!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "beruang madu satwa dilindungi · jangan dipelihara\\Nalkohol berbahaya untuk hewan", LBL),
    ]
    FIX = {}
elif EP == "100":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo100.mp3"  # one v4 take, 31,32 s (TTS "pe-er", "Jorj Dantsig", "Bérkli"); plain pauses tightened, the
    # dramatic ones after "pe-er...", "rumahnya:" and the third "itu..." (before the thesis reveal) kept
    TIGHT = {"peer": 1.0, "rumahnya": 1.0, "itu#3": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay photos open the reel (a man from behind at a board of formulas, a blackboard); the Higgsfield images of
    # this batch (generated via MCP, 5 Dec 2026), framed by prep100.py: H1 (the student from behind copying the two chalk
    # blocks), H2 (the professor's back at the window, the heap of papers, the student's hands with his pages), H3 (the
    # couple from behind in the hallway, the professor a shadow behind frosted glass), H4 (hands passing the pages at the
    # door). Dantzig, his wife Anne and Neyman never show a face.
    # skema100.py: belum (SOAL 1 + SOAL 2 on the dark blackboard, a red "BELUM TERPECAHKAN!" stamp) and disertasi (two
    # "PR" sheets fly into a thesis book over the darkened Berkeley library).
    SHOTS = [
        (0, "kelas", "img/2853022.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.47, "grade": "base", "tag": "foto stok"}),
        ("kelas", "papan", "img/4855963.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "base", "tag": "foto stok"}),
        ("papan", "padahal", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("padahal", "namanya", "clips/skema_belum.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · foto stok"}),
        ("namanya", "dia", "img/989035.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "pop", "tag": "foto: kampus Berkeley hari ini"}),
        ("dia", "soalnya", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("soalnya", "enam", "img/3259455.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.55, "grade": "base", "tag": "foto stok"}),
        ("enam", "menggedor", "img/H3.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("menggedor", "jawabanmu", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("jawabanmu", "dan#2", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dan#2", "follow", "clips/skema_disertasi.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · foto: perpustakaan Berkeley hari ini"}),
        ("follow", "end", "img/1014231.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "foto: kampus Berkeley hari ini"}),
    ]
    TITLES = [
        (0, "kelas", f"{{\\fs84}}{WT}MAHASISWA\\N{{\\fs150}}{Y}TELAT\\N{{\\fs84}}{WT}MASUK KELAS"),
        ("kelas", "papan", f"{{\\fs84}}{WT}DAN MENGIRA\\N{{\\fs170}}{Y}2 SOAL..."),
        ("papan", "peer", f"{{\\fs84}}{WT}DI PAPAN TULIS\\N{{\\fs110}}{Y}ITU..."),
        ("peer", "padahal", f"{{\\fs84}}{WT}DIKIRA\\N{{\\fs200}}{Y}PR!"),
        ("padahal", "namanya", f"{{\\fs84}}{WT}PADAHAL ITU\\N{{\\fs130}}{Y}SOAL..."),
        ("namanya", "dia", f"{{\\fs76}}{WT}NAMANYA\\N{{\\fs110}}{Y}GEORGE\\NDANTZIG"),
        ("namanya", "dia", "mahasiswa doktoral UC Berkeley, Amerika · 1939", LB),
        ("dia", "peernya", f"{{\\fs84}}{WT}DIA MALAH\\N{{\\fs140}}{Y}MINTA MAAF"),
        ("peernya", "soalnya", f"{{\\fs140}}{Y}PR-NYA\\N{{\\fs110}}{WT}TELAT..."),
        ("dia", "soalnya", "kata dosennya: \"taruh saja di meja\"", LB),
        ("soalnya", "enam", f"{{\\fs76}}{WT}\"SOALNYA AGAK\\N{{\\fs110}}{Y}LEBIH SUSAH\\N{{\\fs76}}{WT}DARI BIASANYA\""),
        ("soalnya", "enam", "kata Dantzig sendiri (wawancara 1986)", LB),
        ("enam", "dosennya", f"{{\\fs150}}{Y}6 MINGGU\\N{{\\fs84}}{WT}KEMUDIAN..."),
        ("dosennya", "jawabanmu", f"{{\\fs84}}{WT}DOSENNYA\\N{{\\fs120}}{Y}MENGGEDOR\\NPINTU RUMAHNYA!"),
        ("menggedor", "menggedor+0.2", FLASH, {"raw": True}),
        ("pagipagi", "jawabanmu", "Minggu, sekitar jam 8 pagi", LB),
        ("jawabanmu", "dan#2", f"{{\\fs76}}{WT}\"JAWABANMU MAU LANGSUNG\\N{{\\fs100}}{Y}SAYA TERBITKAN!\""),
        ("jawabanmu", "dan#2", "kata Jerzy Neyman, dosennya (diceritakan Dantzig)", LB),
        ("dan#2", "jadi", f"{{\\fs84}}{WT}DAN\\N{{\\fs150}}{Y}2 PR ITU..."),
        ("jadi", "follow", f"{{\\fs84}}{WT}JADI {Y}DISERTASI\\N{{\\fs120}}{Y}DOKTORNYA!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "kerjakan PR-mu, siapa tahu...", LB),
    ]
    FIX = {"pe-er...": "PR...", "pe-ernya": "PR-nya", "Jorj": "George", "Dantsig,": "Dantzig,", "Bérkli.": "Berkeley."}  # TTS spellings
elif EP == "99":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo99.mp3"  # one v4 take, 32,16 s (TTS "Sayens"); plain pauses tightened, the dramatic ones after "Maluku...",
    # "terdekat..." and "menyebutnya..." kept; TARGET speeds the rest up a little
    TIGHT = {"maluku": 1.0, "terdekat": 1.0, "menyebutnya": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBL = {"style": "Label", "pos": (5, 540, 1490)}   # under the captions, clear of the wallabies in H1
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay photos open the reel (an agile wallaby today, Maluku islands); the Higgsfield images of this batch,
    # framed by prep99.py: H1 (the raft at sea, two wallabies in a cage), H2 (wading ashore with a wallaby), H3 (feeding
    # wallabies at the rock shelter, dusk), H4 (the cliff at sunset). All people in them are made up.
    # skema99.py: peta (Fordata on a Natural Earth map, 42.000 TAHUN chips), jarak (ice-age Sahul shelf, >100 km arrow,
    # the 10 km a wallaby can swim), rekor (a timeline over H4: Tanimbar 42.000 years ago, the old record ±20.000 later).
    SHOTS = [
        (0, "menyeberangi", "img/9341341.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.42, "grade": "pop", "tag": "foto: walabi lincah hari ini"}),
        ("menyeberangi", "diduga", "img/5779375.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.3, "grade": "pop", "tag": "foto: pulau-pulau Maluku hari ini"}),
        ("diduga", "tulang", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("tulang", "umurnya", "img/5969049.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.4, "grade": "pop", "tag": "foto: Larat, Tanimbar Utara, hari ini"}),
        ("umurnya", "padahal", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · peta"}),
        ("padahal", "lebih", "clips/33194.mp4", 1.0, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "base", "tag": "video: laut lepas"}),
        ("lebih", "satu-satunya", "clips/skema_jarak.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · garis pantai zaman es: perkiraan"}),
        ("satu-satunya", "studi", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("studi", "menyebutnya", "img/10277256.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.55, "grade": "pop", "tag": "foto: pademelon hari ini (kerabat walabi Fordata)"}),
        ("menyebutnya", "bukti", "img/H3.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("bukti", "follow", "clips/skema_rekor.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("follow", "end", "clips/119508.mp4", 0.5, "v", False, {"zoom": 0.05, "pos": 0.5, "grade": "pop", "tag": "video: walabi hari ini"}),
    ]
    TITLES = [
        (0, "menyeberangi", f"{{\\fs76}}{WT}PELAUT ZAMAN ES BAWA\\N{{\\fs120}}{Y}KANGURU KECIL"),
        ("menyeberangi", "diduga", f"{{\\fs76}}{WT}MENYEBERANGI LAUT KE\\N{{\\fs160}}{Y}MALUKU..."),
        ("diduga", "tulang", f"{{\\fs84}}{WT}DIDUGA JADI\\N{{\\fs96}}{Y}KULKAS BERJALAN!"),
        ("kulkas", "kulkas+0.2", FLASH, {"raw": True}),
        ("diduga", "tulang", "= stok daging yang masih hidup (dugaan kuat peneliti)", LBL),
        ("tulang", "pulau", f"{{\\fs84}}{WT}TULANG {Y}WALABI\\N{WT}DITEMUKAN DI..."),
        ("tulang", "pulau", "walabi = kerabat kanguru yang lebih kecil", LB),
        ("pulau", "umurnya", f"{{\\fs84}}{WT}PULAU\\N{{\\fs150}}{Y}FORDATA"),
        ("pulau", "umurnya", "Kepulauan Tanimbar, Maluku", LB),
        ("umurnya", "42", f"{{\\fs84}}{WT}UMURNYA..."),
        ("42", "padahal", f"{{\\fs84}}{WT}UMURNYA\\N{{\\fs124}}{Y}42.000 TAHUN!"),
        ("42", "42+0.2", FLASH, {"raw": True}),
        ("padahal", "lebih", f"{{\\fs84}}{WT}PADAHAL WALABI\\N{{\\fs120}}{Y}LIAR TERDEKAT..."),
        ("lebih", "satu-satunya", f"{{\\fs84}}{WT}LEBIH DARI\\N{{\\fs150}}{Y}100 KM\\N{{\\fs76}}{WT}DI SEBERANG LAUT"),
        ("satu-satunya", "manusia", f"{{\\fs84}}{WT}SATU-SATUNYA\\N{{\\fs130}}{Y}PENJELASAN:"),
        ("manusia", "studi", f"{{\\fs84}}{WT}MANUSIA\\N{{\\fs130}}{Y}MEMBAWANYA!"),
        ("manusia", "studi", "minimal sepasang, kemungkinan bolak-balik berkali-kali", LB),
        ("studi", "menyebutnya", f"{{\\fs84}}{WT}STUDI DI JURNAL\\N{{\\fs150}}{Y}SCIENCE"),
        ("studi", "menyebutnya", "terbit 3 Des 2026 · tim ANU (Australia) + BRIN (Indonesia)", LB),
        ("menyebutnya", "bukti", f"{{\\fs84}}{WT}MINGGU INI\\N{{\\fs130}}{Y}MENYEBUTNYA..."),
        ("bukti", "manusia#2", f"{{\\fs84}}{WT}BUKTI {Y}TERTUA\\N{{\\fs150}}{Y}DI DUNIA!"),
        ("bukti", "bukti+0.2", FLASH, {"raw": True}),
        ("manusia#2", "follow", f"{{\\fs84}}{WT}MANUSIA SENGAJA\\N{{\\fs110}}{Y}MEMINDAHKAN\\NHEWAN!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "walabi di Tanimbar punah sekitar abad 17–19", LB),
    ]
    FIX = {"Sayens": "Science"}  # TTS spelling
elif EP == "98":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo98.mp3"  # one v4 take, 30,96 s (TTS "Di-Dei", "Kamembér"); plain pauses tightened, the dramatic ones after
    # "Prancis...", "ini..." and "kadaverin..." kept
    TIGHT = {"prancis": 1.0, "ini": 1.0, "kadaverin": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay photos open the reel (the archive photo of Omaha Beach, 6 June 1944, then a camembert); the Higgsfield
    # images of this batch, prepped by prep98.py: H1 (three GIs pinching their noses in a cheese cellar), H2 (a GI leaning
    # in, wide-eyed), H5 (a GI facing the camera, pinching his nose), H3 (the toppled shelf, cheeses rolling), H4 (outside,
    # a GI holding a cheese at arm's length, the cheesemaker laughing). All people in them are made up.
    # skema98.py: kadaverin (the molecule chain over a darkened brie, "cadaver = MAYAT") and bangkai (a red "BAU BANGKAI!"
    # stamp and wavy smell lines over a camembert).
    SHOTS = [
        (0, "pabrik", "img/63137.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "base", "tag": "foto arsip: Pantai Omaha, 6 Juni 1944"}),
        ("pabrik", "karena", "img/2068748.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "pop", "tag": "foto: camembert hari ini"}),
        ("karena", "setelah", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("setelah", "kampung", "img/203495.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.38, "grade": "pop", "tag": "foto: Pantai Omaha hari ini"}),
        ("kampung", "bagi", "img/630511.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.62, "grade": "pop", "tag": "foto: camembert hari ini"}),
        ("bagi", "bau#2", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("bau#2", "seperti", "img/2786.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "foto: rak keju (bukan di Normandia)"}),
        ("seperti", "solusinya", "img/H5.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("solusinya", "lucunya", "img/H3.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("lucunya", "keju#4", "img/H4.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("keju#4", "zat", "clips/skema_kadaverin.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · foto: keju brie hari ini"}),
        ("zat", "follow", "clips/skema_bangkai.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · foto: camembert hari ini"}),
        ("follow", "end", "img/975976.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.12, "grade": "pop", "tag": "foto: sapi Normandia hari ini"}),
    ]
    TITLES = [
        (0, "pabrik", f"{{\\fs84}}{WT}TENTARA\\N{{\\fs170}}{Y}AMERIKA"),
        ("pabrik", "karena", f"{{\\fs76}}{WT}MENGHANCURKAN\\N{{\\fs120}}{Y}PABRIK KEJU\\N{{\\fs84}}{WT}DI PRANCIS..."),
        ("karena", "setelah", f"{{\\fs80}}{WT}KARENA BAUNYA DIKIRA\\N{{\\fs150}}{Y}BAU MAYAT!"),
        ("mayat", "mayat+0.2", FLASH, {"raw": True}),
        ("karena", "setelah", "dicatat antropolog Claude Lévi-Strauss (1966)", LB),
        ("setelah", "normandia", f"{{\\fs84}}{WT}SETELAH PENDARATAN\\N{{\\fs150}}{Y}D-DAY"),
        ("normandia", "kampung", f"{{\\fs84}}{WT}DI\\N{{\\fs150}}{Y}NORMANDIA"),
        ("setelah", "kampung", "Prancis, 6 Juni 1944", LB),
        ("kampung", "bagi", f"{{\\fs84}}{WT}KAMPUNG HALAMAN\\N{{\\fs130}}{Y}KEJU\\NCAMEMBERT"),
        ("bagi", "bau#2", f"{{\\fs84}}{WT}BARU LEWAT\\N{{\\fs120}}{Y}MEDAN PERANG..."),
        ("bau#2", "seperti", f"{{\\fs84}}{WT}BAU GUDANG\\N{{\\fs140}}{Y}KEJU INI..."),
        ("seperti", "solusinya", f"{{\\fs84}}{WT}SEPERTI\\N{{\\fs150}}{Y}BAU MAYAT?!"),
        ("mayat#2", "mayat#2+0.2", FLASH, {"raw": True}),
        ("solusinya", "hancurkan", f"{{\\fs140}}{WT}SOLUSINYA?"),
        ("hancurkan", "lucunya", f"{{\\fs170}}{Y}HANCURKAN!"),
        ("hancurkan", "hancurkan+0.2", FLASH, {"raw": True}),
        ("hancurkan", "lucunya", "kata Lévi-Strauss: \"kadang-kadang\"", LB),
        ("lucunya", "hidung", f"{{\\fs150}}{Y}LUCUNYA..."),
        ("hidung", "keju#4", f"{{\\fs76}}{WT}HIDUNG MEREKA TIDAK\\N{{\\fs104}}{Y}SEPENUHNYA SALAH"),
        ("keju#4", "kadaverin", f"{{\\fs84}}{WT}KEJU SEPERTI INI\\N{{\\fs96}}{Y}BISA MENGANDUNG..."),
        ("kadaverin", "zat", f"{{\\fs84}}{WT}BISA MENGANDUNG\\N{{\\fs150}}{Y}KADAVERIN"),
        ("zat", "follow", f"{{\\fs84}}{WT}ZAT YANG IKUT BIKIN..."),   # skema98 bangkai stamps "BAU BANGKAI!" on the word
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "untung mereka belum kenal durian", LB),
    ]
    FIX = {"Di-Dei": "D-Day", "Kamembér.": "Camembert."}  # TTS spellings
elif EP == "97":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo97pad.wav"  # one v4 take (vo97.mp3, 28,96 s; TTS "Holiwud", "Syeron Ston") with the pauses after the first
    # "kakinya!" (+0,15 s) and "kakinya..." (+0,25 s, before the sock reveal) grown in their own room tone by prep97.py
    TIGHT = None
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    MID = {"pos": (8, 540, 600)}   # H1: under the keeper's waving hand (y ~300), over his legs
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    KH = "foto: komodo hari ini (bukan komodo yang sama)"
    # Real Pixabay photos open the reel (a Komodo today, sneakers, a white rat); Arif's Higgsfield images, prepped by
    # prep97.py: H5 (the Komodo's tongue at the white sneakers), H1 (the husband from behind, barefoot, shoes in hand, the
    # keeper waving him in), H2 (the keeper crouching with a hand on the Komodo), H3 (his hands forcing the jaws open),
    # H4 (the wife's hands tying the sock; faces cut off). The bite itself is a real open-mouth clip (no blood anywhere),
    # and a real calm Komodo clip (167285) sits under "anak-anak biasa mengelusnya". 110536 is cropped to the front of
    # the open mouth (pos 0.35): further right, dark-red marks on its lip could pass for blood.
    # skema97.py: kaki (foot outline, big toe flashing: tendon, operasi) and kaus (the sock turned inside out = torniket).
    SHOTS = [
        (0, "disuruh", "img/10532631.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.42, "grade": "pop", "tag": KH}),
        ("disuruh", "di", "img/7103597.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.34, "grade": "base", "tag": "foto: bukan sepatunya"}),
        ("di", "supaya", "img/H5.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("supaya", "dia", "img/6848160v.jpg", 0, "f", False, {"zoom": 0.1, "grade": "pop", "tag": "foto: tikus putih"}),
        ("dia", "dan", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dan", "itu#2", "clips/110536.mp4", 0.2, "v", False, {"zoom": "punch", "pos": 0.35, "grade": "pop", "tag": KH.replace("foto", "video")}),
        ("itu#2", "padahal", "img/3782913.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": "foto: Hollywood, Los Angeles"}),
        ("padahal", "anak-anak", "img/H2.jpg", 0, "f", False, {"zoom": 0.06, "grade": "base", "tag": "ilustrasi"}),
        ("anak-anak", "jempol", "clips/167285.mp4", 4.0, "v", False, {"zoom": 0.05, "pos": 0.12, "grade": "base", "tag": KH.replace("foto", "video")}),
        ("jempol", "dia#2", "clips/skema_kaki.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dia#2", "dan#2", "img/H3.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("dan#2", "pakai", "img/H4.jpg", 0, "f", False, {"zoom": 0.06, "grade": "base", "tag": "ilustrasi"}),
        ("pakai", "follow", "clips/skema_kaus.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("follow", "end", "img/10518741.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.41, "grade": "pop", "tag": "foto: komodo di Pulau Rinca, NTT"}),
    ]
    TITLES = [
        (0, "disuruh", f"{{\\fs84}}{WT}SUAMI {Y}SHARON STONE\\N{{\\fs130}}{WT}vs {Y}KOMODO"),
        ("disuruh", "di", f"{{\\fs84}}{WT}DISURUH LEPAS\\N{{\\fs120}}{Y}SEPATU PUTIH"),
        ("di", "supaya", f"{{\\fs84}}{WT}DI KANDANG\\N{{\\fs140}}{Y}KOMODO..."),
        ("supaya", "dia", f"{{\\fs84}}{WT}SUPAYA TIDAK\\NDIKIRA {{\\fs130}}{Y}TIKUS!"),
        ("supaya", "dia", "kata penjaga: sepatu putih bisa dikira\\Ntikus putih, makanannya", LB),
        ("dia", "dan", f"{{\\fs84}}{WT}DIA {{\\fs120}}{Y}MENURUT...", MID),
        ("dan", "menggigit", f"{{\\fs84}}{WT}DAN KOMODO ITU {Y}MALAH...", ),
        ("menggigit", "itu#2", f"{{\\fs120}}{Y}MENGGIGIT\\NKAKINYA!"),
        ("menggigit", "menggigit+0.2", FLASH, {"raw": True}),
        ("itu#2", "padahal", f"{{\\fs84}}{WT}ITU KADO\\N{{\\fs130}}{Y}HARI AYAH\\N{{\\fs84}}{WT}DARI {Y}SHARON STONE"),
        ("itu#2", "padahal", "Kebun Binatang Los Angeles, 9 Juni 2001\\Nsuaminya: Phil Bronstein, pemimpin redaksi koran", {"style": "Label", "pos": (5, 540, 735)}),
        ("padahal", "anak-anak", f"{{\\fs84}}{WT}PADAHAL KATA\\N{{\\fs120}}{Y}PENJAGANYA..."),
        ("anak-anak", "jempol", f"{{\\fs84}}{WT}\"ANAK-ANAK BIASA\\N{{\\fs120}}{Y}MENGELUSNYA\""),
        ("anak-anak", "jempol", "menurut cerita Sharon Stone", LB),
        ("jempol", "dia#2", f"{{\\fs84}}{WT}JEMPOL KAKINYA\\N{{\\fs150}}{Y}REMUK..."),
        ("dia#2", "dengan", f"{{\\fs84}}{WT}DIA MEMBUKA\\N{{\\fs120}}{Y}RAHANG KOMODO"),
        ("dengan", "dan#2", f"{{\\fs84}}{WT}DENGAN\\N{{\\fs120}}{Y}TANGANNYA\\NSENDIRI!"),
        ("dan#2", "pakai", f"{{\\fs84}}{WT}SHARON STONE\\N{{\\fs120}}{Y}MENGIKAT\\NKAKINYA..."),
        ("dan#2", "pakai", "wajah Sharon Stone dan suaminya\\Nsengaja tidak ditampilkan", {"style": "Label", "pos": (5, 540, 1560)}),
        ("pakai", "follow", f"{{\\fs84}}{WT}PAKAI\\N{{\\fs120}}{Y}KAUS KAKI\\NSUAMINYA!"),
        ("pakai", "pakai+0.2", FLASH, {"raw": True}),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "komodo: kadal terbesar di dunia, liarnya hanya di Indonesia\\Nkomodo di kejadian itu tidak terluka", LB),
    ]
    FIX = {"Holiwud": "Hollywood", "Syeron": "Sharon", "Ston": "Stone", "Ston.": "Stone."}  # TTS spellings
elif EP == "96":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo96.mp3"  # one v4 take, 31,0 s (TTS "Cina"); plain pauses tightened, the dramatic ones after "bersujud...",
    # "lembut..." and the third "jerapah..." (before "kirin!") kept
    TIGHT = {"bersujud": 1.0, "lembut": 1.0, "jerapah#3": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    MID = {"pos": (8, 540, 640)}   # H1: between the giraffe's head (y ~300-420) and the kneeling official (y ~1080)
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay photos open the reel (a giraffe today, the Forbidden City); Arif's Higgsfield images framed by
    # prep96.py: H5 (the giraffe among kneeling rows), H1 (led through the gate, the crane-badge official looking up), H2
    # (on a treasure junk's deck), H3 (the official's amazed close-up), H4 (the emperor from behind, face never shown).
    # skema96.py: qilin (the qilin stamp 9972066 = the giraffe 5739828?), takhta (nephew's crown slides to the uncle),
    # kirin (キリン = KIRIN over the Asahikawa giraffe).
    SHOTS = [
        (0, "pernah", "img/8435292.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "foto: jerapah hari ini"}),
        ("pernah", "bersujud", "img/8385647.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "foto: Kota Terlarang, Beijing (istana Dinasti Ming)"}),
        ("bersujud", "karena", "img/H5.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("karena", "jerapah#2", "img/H1.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("jerapah#2", "tanduknya", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("tanduknya", "pejabat#2", "img/5739828.jpg", 0, "b", False, {"zoom": 0.1, "grade": "pop", "tag": "foto: jerapah hari ini"}),
        ("pejabat#2", "hewan#2", "img/H3.jpg", 0, "f", False, {"zoom": 0.06, "grade": "base", "tag": "ilustrasi"}),
        ("hewan#2", "padahal", "clips/skema_qilin.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · ilustrasi qilin · foto: jerapah"}),
        ("padahal", "dari#2", "img/H4.jpg", 0, "f", False, {"zoom": 0.06, "grade": "base", "tag": "ilustrasi"}),
        ("dari#2", "dan", "clips/skema_takhta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · ilustrasi"}),
        ("dan", "orang", "img/2988411.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "base", "tag": "foto: Jembatan Nihonbashi, Tokyo"}),
        ("orang", "jerapah#3", "img/856839.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.34, "grade": "base", "tag": "foto: jerapah di Asahikawa, Jepang"}),
        ("jerapah#3", "follow", "clips/skema_kirin.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto: jerapah di Asahikawa, Jepang · skema"}),
        ("follow", "end", "img/850984.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "foto: jerapah hari ini"}),
    ]
    TITLES = [
        (0, "pernah", f"{{\\fs84}}{WT}SEEKOR {Y}JERAPAH\\N{WT}DARI AFRIKA"),
        ("pernah", "bersujud", f"{{\\fs76}}{WT}PERNAH BIKIN SELURUH\\N{{\\fs104}}{Y}PEJABAT ISTANA\\NCHINA..."),
        ("bersujud", "karena", f"{{\\fs170}}{Y}BERSUJUD!"),
        ("bersujud", "bersujud+0.2", FLASH, {"raw": True}),
        ("bersujud", "karena", "memberi selamat kepada kaisar · 20 Desember 1415", LB),
        ("karena", "jerapah#2", f"{{\\fs84}}{WT}KARENA DIKIRA\\N{{\\fs130}}{Y}HEWAN SUCI!", MID),
        ("jerapah#2", "tanduknya", f"{{\\fs84}}{WT}DIBAWA ARMADA\\N{{\\fs112}}{Y}LAKSAMANA\\NCHENG HO"),
        ("jerapah#2", "tanduknya", "1414–1415 · armada ini juga singgah di Jawa & Sumatra", LB),
        ("tanduknya", "sifatnya", f"{{\\fs84}}{WT}TANDUKNYA\\N{{\\fs120}}{Y}BERBALUT KULIT"),
        ("sifatnya", "pejabat#2", f"{{\\fs84}}{WT}SIFATNYA\\N{{\\fs150}}{Y}LEMBUT..."),
        ("pejabat#2", "ini#2", f"{{\\fs84}}{WT}PEJABAT ISTANA {Y}YAKIN..."),
        ("ini#2", "hewan#2", f"{{\\fs120}}{WT}INI {Y}QILIN!"),
        ("ini#2", "hewan#2", "qilin (dibaca chi-lin; di Indonesia: kilin)", {"style": "Label", "pos": (5, 540, 470)}),
        ("hewan#2", "padahal", f"{{\\fs84}}{WT}HEWAN SUCI\\N{{\\fs110}}{Y}TANDA RAJA\\NBIJAKSANA"),
        ("padahal", "merebut", f"{{\\fs84}}{WT}PADAHAL\\N{{\\fs110}}{Y}KAISARNYA..."),
        ("merebut", "dari#2", f"{{\\fs84}}{WT}MEREBUT\\N{{\\fs130}}{Y}TAKHTA"),
        ("padahal", "dari#2", "Kaisar Yongle · wajahnya sengaja tidak ditampilkan", LB),
        ("dari#2", "dan", f"{{\\fs84}}{WT}DARI\\N{{\\fs112}}{Y}KEPONAKANNYA\\NSENDIRI!"),
        ("dan", "orang", f"{{\\fs84}}{WT}DAN SAMPAI\\N{{\\fs130}}{Y}HARI INI,"),
        ("orang", "menyebut", f"{{\\fs84}}{WT}ORANG\\N{{\\fs140}}{Y}JEPANG"),
        ("menyebut", "kirin", f"{{\\fs84}}{WT}MENYEBUT\\N{{\\fs130}}{Y}JERAPAH..."),
        ("kirin", "follow", f"{{\\fs200}}{Y}\"KIRIN!\""),
        ("kirin", "kirin+0.2", FLASH, {"raw": True}),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "kaisarnya malah merendah:\\N\"ini berkat kebajikan mendiang ayahku\"", LB),
    ]
    FIX = {"Cina": "China", "kilin:": "qilin:"}  # TTS spellings ("kilin" is how Akram should say qilin here)
elif EP == "95":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo95c.wav"  # one v4 take, 33,9 s (TTS "Peta" and "ei-ai"); prep95.py vocut drops the optional "Kini,"
    # (-0,76 s); plain pauses tightened, the dramatic ones after "sendiri...", "itu..." and "contoh..." kept
    TIGHT = {"sendiri": 1.0, "itu": 1.0, "contoh": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    LBH = {"style": "Label", "pos": (5, 540, 760)}   # H2: the yaki's face sits at y ~1110
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H40&\\fad(0,200)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    # Real Pixabay yaki photos (all labelled "bukan Naruto"; the real selfie is never shown) open the reel; Arif's Higgsfield
    # images framed by prep95.py: H1 (the photographer from behind, the yaki touching the camera on its tripod), H2 (the yaki
    # in the plaintiff's chair, a made-up lawyer), H3 (the yaki before a laptop showing a digital painting; letterbox cut),
    # H4 (the yaki behind a judge's bench, cover only). skema95.py: hapus (the takedown request card), ditolak (DITOLAK stamp,
    # then "PEMILIK HAK CIPTA: TIDAK ADA"), lineup (three real yakis in a police line-up), ai (an "AI image" frame stamped).
    SHOTS = [
        (0, "lalu", "img/8222038.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.29, "grade": "pop", "tag": "foto: yaki (bukan Naruto)"}),
        ("lalu", "fotografernya#2", "img/898931.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.52, "grade": "warm", "tag": "foto: ruang sidang di AS (bukan sidang aslinya)"}),
        ("fotografernya#2", "menghapus", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("menghapus", "ditolak", "clips/skema_hapus.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · foto: kamera di tripod"}),
        ("ditolak", "peta", "clips/skema_ditolak.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · foto: yaki (bukan Naruto)"}),
        ("peta", "naruto", "img/H2.jpg", 0, "f", False, {"zoom": 0.07, "grade": "base", "tag": "ilustrasi"}),
        ("naruto", "pengacara", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("pengacara", "hakim", "clips/skema_lineup.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · foto: yaki lain (bukan Naruto)"}),
        ("hakim", "monyet#4", "img/898931.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "warm", "tag": "foto: ruang sidang di AS (bukan sidang aslinya)"}),
        ("monyet#4", "kasus", "img/1587300.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.67, "grade": "warm", "tag": "foto: palu sidang"}),
        ("kasus", "untuk", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("untuk", "follow", "clips/skema_ai.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · ilustrasi"}),
        ("follow", "end", "img/7430422.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.52, "grade": "pop", "tag": "foto: yaki (bukan Naruto)"}),
    ]
    TITLES = [
        (0, "lalu", f"{{\\fs84}}{WT}MONYET SULAWESI INI\\N{{\\fs120}}{Y}MEMOTRET\\NDIRINYA SENDIRI"),
        ("memotret", "memotret+0.22", FLASH, {"raw": True}),
        ("lalu", "di", f"{WT}LALU\\N{{\\fs140}}{Y}\"MENGGUGAT\"\\N{{\\fs84}}{WT}FOTOGRAFERNYA"),
        ("di", "fotografernya#2", f"{WT}DI PENGADILAN\\N{{\\fs150}}{Y}AMERIKA!"),
        ("fotografernya#2", "menghapus", f"{{\\fs84}}{WT}FOTOGRAFER INGGRIS\\N{{\\fs130}}{Y}DAVID SLATER"),
        ("fotografernya#2", "menghapus", "2011 · hutan Sulawesi Utara · kamera di tripod", LB),
        ("menghapus", "ditolak", f"{{\\fs84}}{WT}MINTA {Y}WIKIPEDIA\\N{WT}MENGHAPUS FOTONYA"),
        ("ditolak", "yang", f"{{\\fs190}}{Y}DITOLAK!"),
        ("yang", "peta", f"{{\\fs80}}{WT}YANG MEMOTRET MONYET\\N{{\\fs130}}{Y}TAK ADA\\NPEMILIKNYA!"),
        ("peta", "naruto", f"{{\\fs84}}{WT}PETA MENGGUGAT\\N{{\\fs120}}{Y}ATAS NAMA\\NSI MONYET"),
        ("peta", "naruto", "PETA = organisasi pembela hewan · 2015, pengadilan federal AS", LBH),
        ("naruto", "pengacara", f"{WT}NAMANYA\\N{{\\fs170}}{Y}\"NARUTO\""),
        ("pengacara", "janganjangan", f"{WT}PENGACARA LAWAN\\N{{\\fs150}}{Y}CURIGA..."),
        ("janganjangan", "hakim", f"{{\\fs84}}{WT}\"JANGAN-JANGAN\\N{{\\fs96}}{Y}MONYETNYA SALAH!\""),
        ("hakim", "monyet#4", f"{WT}HAKIM\\N{{\\fs140}}{Y}MEMUTUSKAN:"),
        ("monyet#4", "kasus", f"{WT}MONYET {Y}TIDAK BISA\\N{WT}PUNYA {Y}HAK CIPTA"),
        ("monyet#4", "kasus", "Januari 2016 · dikuatkan pengadilan banding AS, April 2018", LB),
        ("kasus", "untuk", f"{{\\fs84}}{WT}KASUS MONYET INI\\N{{\\fs134}}{Y}JADI CONTOH..."),
        ("kasus", "untuk", "panduan Kantor Hak Cipta AS, Maret 2023", {"style": "Label", "pos": (5, 540, 1182)}),  # under the screen
        ("untuk", "follow", f"{{\\fs84}}{WT}UNTUK MENOLAK\\N{{\\fs120}}{Y}HAK CIPTA\\NGAMBAR AI!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "yaki kini berstatus Kritis (terancam punah)", LB),
    ]
    FIX = {"Peta": "PETA", "ei-ai!": "AI!", "kasus": "Kasus"}  # TTS spellings
elif EP == "94":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo94.mp3"  # one v4 take, 31,1 s (TTS "Huan Puhol" and "dua puluh tujuh"); plain pauses tightened, the
    # dramatic ones after "palsu...", "meninggal...", "tipuan..." and "Besi..." kept
    TIGHT = {"palsu": 1.0, "meninggal": 1.0, "tipuan": 1.0, "besi": 1.0}
    Y, WT, RD = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}", "{\\c&H3C3CFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    # Higgsfield images generated by Arif from the naskah prompts (the spy only from behind, his face never shown), framed
    # by prep94.py: H1d (the desk side of the Lisbon room: cards, guidebook, typewriter, hands; the profile is cut away),
    # H2 (the British official says no), H3 (obituary + pension envelope, fake lettering blurred), H5 (radio at night, the
    # profile pressed into shadow), H4 (soldiers waiting at Calais; the chest eagle and helmet decals filled in), H6 (the
    # wall of cards; skema agen27 background and the cover). No illustration before 4 s: the hook opens on a real hen
    # (10585412) and a real typewriter (50826). skema94.py: agen27 (27 cards stamped PALSU, then DIGAJI), tolak (three
    # DITOLAK stamps over H2), pensiun (a "PENSIUN JANDA" card stamped DIBAYAR JERMAN over H3), medali (the Iron Cross photo
    # and a line-drawn MBE side by side)
    SHOTS = [
        (0, "mengarang", "img/10585412.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "foto: ayam"}),
        ("mengarang", "dan", "clips/50826.mp4", 3.0, "v", False, {"zoom": 0.06, "pos": 0.05, "grade": "warm", "tag": "video: mesin ketik"}),
        ("dan", "namanya", "clips/skema_agen27.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("namanya", "ditolak", "img/8352473.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.4, "grade": "pop", "tag": "foto: Lisbon hari ini"}),
        ("ditolak", "dia", "clips/skema_tolak.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("dia", "waktu", "img/H1d.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("waktu", "jerman#2", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("jerman#2", "setelah", "clips/skema_pensiun.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi · skema"}),
        ("setelah", "dia#2", "img/1046105.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.4, "grade": "base", "tag": "foto: monumen D-Day, Normandia"}),
        ("dia#2", "itu", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("itu", "hitler", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("hitler", "dan#2", "img/1398738c.jpg", 0, "b", False, {"zoom": 0.08, "grade": "base", "tag": "foto: Salib Besi kelas 2 (bukan miliknya)"}),
        ("dan#2", "follow", "clips/skema_medali.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto: Salib Besi · skema"}),
        ("follow", "end", "img/3616188.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.42, "grade": "pop", "tag": "foto: ayam"}),
    ]
    TITLES = [
        (0, "mengarang", f"{WT}MANTAN\\N{{\\fs120}}{Y}PETERNAK AYAM"),
        ("mengarang", "dan", f"{{\\fs92}}{WT}MENGARANG\\N{{\\fs120}}{Y}27 MATA-MATA\\NPALSU"),
        ("dan", "namanya", f"{{\\fs84}}{WT}DAN NAZI MENGGAJI\\N{{\\fs140}}{Y}SEMUANYA!"),
        ("namanya", "ditolak", f"{WT}NAMANYA\\N{{\\fs150}}{Y}JUAN PUJOL"),
        ("namanya", "ditolak", "kode MI5: GARBO · orang Spanyol", LB),
        ("ditolak", "dia", f"{WT}DITOLAK INGGRIS\\N{{\\fs190}}{Y}3 KALI!"),
        ("dia", "waktu", f"{{\\fs84}}{WT}MALAH MELAMAR JADI\\N{{\\fs120}}{Y}MATA-MATA\\NJERMAN"),
        ("dia", "waktu", "...untuk menipu dari dalam · laporannya dari buku panduan wisata", LB),
        ("waktu", "jerman#2", f"{WT}AGEN PALSUNYA\\N{{\\fs130}}{Y}\"MENINGGAL\"..."),
        ("waktu", "jerman#2", "agen rekaan di Liverpool · berita dukanya dipasang di koran", LB),
        ("jerman#2", "setelah", f"{{\\fs84}}{WT}JERMAN BAYAR PENSIUN\\N{{\\fs118}}{Y}JANDA PALSUNYA!"),
        ("setelah", "dia#2", f"{WT}SEKUTU MENDARAT\\N{{\\fs130}}{Y}DI NORMANDIA"),
        ("setelah", "dia#2", "6 Juni 1944 (D-Day)", LB),
        ("dia#2", "itu", f"{WT}DIA MEYAKINKAN\\N{{\\fs150}}{Y}JERMAN..."),
        ("dia#2", "itu", "pesan radio 9 Juni 1944, tiga hari setelah D-Day", LB),
        ("itu", "hitler", f"{WT}\"ITU CUMA\\N{{\\fs160}}{Y}TIPUAN!\""),
        ("itu", "hitler", "21 divisi Jerman menunggu di Calais, Juli–Agustus 1944", LB),
        ("hitler", "medali", f"{WT}HITLER SAMPAI\\N{{\\fs130}}{Y}MEMBERINYA..."),
        ("medali", "dan#2", f"{WT}MEDALI\\N{{\\fs160}}{Y}SALIB BESI"),
        ("hitler", "dan#2", "29 Juli 1944 · disetujui Hitler sendiri", LB),
        ("dan#2", "follow", f"{WT}...DAN\\N{{\\fs150}}{Y}INGGRIS JUGA!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "1949 dia memalsukan kematiannya sendiri", LB),
    ]
    FIX = {"Huan": "Juan", "Puhol.": "Pujol."}  # TTS spelling; "dua puluh tujuh" and "tiga" are in NUMS
elif EP == "93":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo93.mp3"  # one v4 take, 31,4 s (Scribe heard every word right: "Ken Allen" twice, "San Diego", "empat puluh
    # ribu dolar"); plain pauses tightened, the dramatic ones after "kali...", "turis...", "benci..." and "pijakan..." kept
    TIGHT = {"kali": 1.0, "turis": 1.0, "benci": 1.0, "pijakan": 1.0}
    Y, WT, RD = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}", "{\\c&H3C3CFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    # Higgsfield images generated by Arif from the naskah prompts (93-CS/CS2 not used), framed by prep93.py: H1 (strolling by
    # the flamingos), H2 (the invented keeper in disguise peeking over his map), H3 ("I know you're watching", set smaller on a
    # blurred copy so the keeper behind clears the title), H4 (the pebble toss at Otis), H5 (climbers chalk the holds, smaller
    # on a blurred copy), H6 (peeking over the wall; also the cover). No illustration before 3 s: the hook opens on real
    # orangutan photos (455863, 3508417, 3747587), all tagged "bukan Ken Allen". skema93.py: skema_hitung ($0 -> $40.000 over
    # Pixabay 84594 dollars), skema_kaus (a "FREE KEN ALLEN" shirt and bumper sticker over Pixabay 3532181, blurred).
    SHOTS = [
        (0, "kabur", "img/455863.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "base", "tag": "foto: orangutan (bukan Ken Allen)"}),
        ("kabur", "tiga", "img/3508417.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.69, "grade": "base", "tag": "foto: orangutan (bukan Ken Allen)"}),
        ("tiga", "tapi", "img/3747587.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.3, "grade": "base", "tag": "foto: orangutan (bukan Ken Allen)"}),
        ("tapi", "namanya", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("namanya", "penjaga", "img/H6.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("penjaga", "sampai", "img/742904.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "pop", "tag": "foto: San Diego hari ini"}),
        ("sampai", "tapi#2", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi · tokoh rekaan"}),
        ("tapi#2", "sekali", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("sekali", "orangutan#2", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("orangutan#2", "pakai", "img/22054.jpg", 0, "b", False, {"zoom": 0.06, "grade": "base", "tag": "foto: orangutan lain (bukan Otis)"}),
        ("pakai", "kebun#2", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("kebun#2", "menutup", "clips/skema_hitung.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto: dolar AS · skema"}),
        ("menutup", "penggemarnya", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("penggemarnya", "follow", "clips/skema_kaus.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · foto: pengunjung kebun binatang"}),
        ("follow", "end", "img/7760085s.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "foto: orangutan jantan (bukan Ken Allen)"}),
    ]
    TITLES = [
        (0, "kabur", f"{WT}ORANGUTAN\\N{{\\fs150}}{Y}KALIMANTAN"),
        ("kabur", "tiga", f"{WT}KABUR DARI KANDANG\\N{{\\fs150}}{Y}DI AMERIKA!"),
        ("tiga", "tapi", f"{{\\fs220}}{Y}3 KALI!"),
        ("tiga", "namanya", "3 kali dalam 2 bulan, 1985", LB),
        ("tapi", "namanya", f"{WT}TAPI CUMA UNTUK...\\N{{\\fs140}}{Y}JALAN-JALAN!"),
        ("namanya", "penjaga", f"{WT}NAMANYA\\N{{\\fs190}}{Y}KEN ALLEN"),
        ("namanya", "penjaga", "lahir 1971 di Kebun Binatang San Diego", LB),
        ("penjaga", "sampai", f"{WT}KEBUN BINATANG\\N{{\\fs160}}{Y}SAN DIEGO"),
        ("penjaga", "sampai", "California, Amerika Serikat", LB),
        ("sampai", "tapi#2", f"{WT}PENJAGA MENYAMAR\\N{{\\fs150}}{Y}JADI TURIS..."),
        ("tapi#2", "tahu", f"{WT}TAPI DIA..."),
        ("tahu", "sekali", f"{WT}TAPI DIA...\\N{{\\fs140}}{Y}TAHU DIAWASI!"),
        ("sekali", "orangutan#2", f"{{\\fs130}}{Y}SEKALI KABUR..."),
        ("orangutan#2", "pakai", f"{{\\fs86}}{WT}MELEMPARI ORANGUTAN\\N{{\\fs118}}{Y}YANG DIA BENCI..."),
        ("orangutan#2", "pakai", "namanya Otis", LB),
        ("pakai", "kebun#2", f"{{\\fs170}}{Y}PAKAI BATU!"),
        ("pakai", "kebun#2", "13 Agustus 1985", LB),
        ("kebun#2", "menutup", f"{WT}KEBUN BINATANG\\N{{\\fs150}}{Y}HABISKAN..."),
        ("menutup", "penggemarnya", f"{WT}UNTUK MENUTUP\\N{{\\fs130}}{Y}SETIAP PIJAKAN"),
        ("menutup", "penggemarnya", "1987: sewa pemanjat tebing", LB),
        ("penggemarnya", "bebaskan", f"{{\\fs86}}{WT}PENGGEMARNYA MALAH\\N{{\\fs150}}{Y}BIKIN KAUS..."),
        ("bebaskan", "follow", f"{WT}\"BEBASKAN\\N{{\\fs150}}{Y}KEN ALLEN!\""),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "Ken Allen wafat 1 Des 2000, umur 29", LB),
    ]
    FIX = {}
elif EP == "92":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo92.mp3"  # one v4 take, 33,2 s (Scribe heard every word right, "Isaac Newton" and "Cambridge" included);
    # plain pauses tightened, the dramatic ones after "sendiri...", "ditekan...", "matahari..." kept
    TIGHT = {"sendiri": 0.45, "ditekan": 0.4, "matahari": 1.0, "menggambarnya": 0.28, "wabah": 0.16, "berasal": 0.26,
            "warna-warni": 0.26, "puas": 0.18, "matanya#3": 0.26, "besarnya": 0.22, "warna#2": 0.26, "sekarang": 0.26, "follow": 0.16}
    Y, WT, RD = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}", "{\\c&H3C3CFF&}"
    LB = {"style": "Label", "pos": (5, 540, 1120)}
    # Higgsfield images generated by Arif from the naskah prompts (the young scholar, only from behind or as a
    # silhouette): H1 (candlelit desk, quill, prism, brass needle on the desk), H2 (silhouette at a window with a hand
    # mirror; prep92.py darkens the faint profile so no face shows), H3 (dark room, sunbeam through a shutter hole,
    # spectrum on the wall), H4 (holding a prism up, a rainbow across the notebook; also the cover). skema92.py: sketsa
    # (eye + bodkin line art redrawn after Newton's notebook), lingkaran (rings pulse out of the pupil of 3348431),
    # bayangan (a blue-red afterimage blob fades on black), arsip (the sketch on old paper + a catalogue card)
    SHOTS = [
        (0, "jarum", "img/4807089.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "base", "tag": "foto: patung Isaac Newton"}),
        ("jarum", "lalu", "img/4103308.jpg", 0, "f", False, {"zoom": 0.12, "pos": 0.5, "grade": "base", "tag": "foto: mata manusia"}),
        ("lalu", "kampusnya", "clips/skema_sketsa.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kampusnya", "dia", "img/5757815.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.55, "grade": "pop", "tag": "foto: Cambridge hari ini"}),
        ("dia", "saat", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("saat", "belum", "clips/skema_lingkaran.mp4", 0, "v", False, {"zoom": 0.0, "tag": "foto: mata manusia · skema"}),
        ("belum", "sampai", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("sampai", "tertinggal", "clips/128666.mp4", 2.0, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "pop", "tag": "video: matahari"}),
        ("tertinggal", "dari#2", "clips/skema_bayangan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dari#2", "cahaya", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("cahaya", "campuran", "img/6174502.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.55, "grade": "pop", "tag": "foto: prisma"}),
        ("campuran", "dan#2", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("dan#2", "masih", "clips/111281.mp4", 3.0, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "warm", "tag": "video: buku kuno"}),
        ("masih", "follow", "clips/skema_arsip.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "img/1657557.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "foto: pelangi dari prisma"}),
    ]
    TITLES = [
        (0, "jarum", f"{WT}ISAAC\\N{{\\fs180}}{Y}NEWTON"),
        ("jarum", "lalu", f"{{\\fs82}}{WT}JARUM KE BELAKANG\\N{{\\fs130}}{Y}BOLA MATA?!"),
        ("jarum", "kampusnya", f"{RD}JANGAN DITIRU!", LB),
        ("lalu", "kampusnya", f"{WT}LALU SANTAI\\N{{\\fs88}}{Y}MENGGAMBARNYA!"),
        ("kampusnya", "dia", f"{WT}KAMPUS TUTUP:\\N{{\\fs170}}{Y}WABAH"),
        ("kampusnya", "dia", "Wabah Besar, 1665–1666", LB),
        ("dia", "saat", f"{WT}DARI MANA\\N{{\\fs170}}{Y}WARNA{WT}\\N{{\\fs92}}BERASAL?"),
        ("saat", "muncul", f"{WT}MATANYA\\N{{\\fs160}}{Y}DITEKAN..."),
        ("muncul", "belum", f"{{\\fs84}}{WT}MUNCUL LINGKARAN\\N{{\\fs114}}{Y}WARNA-WARNI"),
        ("muncul", "belum", "catatan Newton no. 58: \"white, dark & coloured circles\"", LB),
        ("belum", "sampai", f"{WT}BELUM PUAS...\\N{{\\fs120}}{Y}MENATAP\\NMATAHARI"),
        ("belum", "dari#2", f"{RD}JANGAN DITIRU: merusak mata!", LB),
        ("sampai", "dari#2", f"{WT}BAYANGANNYA\\N{{\\fs132}}{Y}TERTINGGAL!"),
        ("dari#2", "cahaya", f"{{\\fs84}}{WT}DARI PENELITIAN ITU:\\N{{\\fs120}}{Y}TEMUAN\\NBESARNYA"),
        ("cahaya", "dan#2", f"{WT}CAHAYA PUTIH =\\N{{\\fs114}}{Y}CAMPURAN\\NSEMUA WARNA"),
        ("dan#2", "masih", f"{WT}GAMBAR\\N{{\\fs130}}{Y}JARUMNYA..."),
        ("masih", "follow", f"{WT}MASIH DISIMPAN\\N{{\\fs140}}{Y}CAMBRIDGE!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "Newton wafat di usia 84 tahun", LB),
    ]
    FIX = {}
elif EP == "90":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo90.mp3"  # one v4 take, 31,2 s (TTS "empat sapi", "dua belas domba", "tiga ratus"); plain pauses tightened,
    # the dramatic ones after "rumah...", "terkubur...", "menghilang..." and "itu..." kept
    TIGHT = {"rumah": 1.0, "terkubur": 1.0, "menghilang": 1.0, "itu": 1.0}
    Y, WT, RD = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}", "{\\c&H3C3CFF&}"
    TB = "foto: tulip bergaris modern"
    # Higgsfield images generated by Arif from the naskah prompts (90-CS = the invented tulip merchant, not used in the
    # video): H1c (tavern, raising a glass and shaking hands; cropped to drop a modern-looking pen and a tulip drawing
    # whose stem caught real flames), H1k (H1 cropped on his face, the glass and the handshake), H2 (frosty garden, he
    # points at bare soil while a buyer looks), H3 (empty auction room, a bulb on his palm). 10373179 is a watercolour
    # microscope (stand-in for Cayley's lab). skema90.py: skema_runtuh (price line climbs, then drops at "runtuh"),
    # skema_virus (7884877, the flames glow red and virus particles pop in on "virus")
    SHOTS = [
        (0, "membayar", "img/3352676.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.4, "grade": "pop", "tag": TB}),
        ("membayar", "padahal", "clips/22789.mp4", 4.0, "v", False, {"zoom": 0.06, "pos": 0.15, "grade": "pop", "tag": "video: Amsterdam hari ini"}),
        ("padahal", "tulip#2", "img/10434260.jpg", 0, "f", False, {"zoom": 0.12, "pos": 0.34, "grade": "pop", "tag": TB}),
        ("tulip#2", "jadi", "img/4625913.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": TB}),
        ("jadi", "umbinya", "img/H1c.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("umbinya", "di", "img/H2.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("di", "satu#2", "img/H1k.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("satu#2", "dua", "img/4322118.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.4, "grade": "pop", "tag": "foto: Belanda hari ini"}),
        ("dua", "dan", "img/3437467.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "warm", "tag": "foto: domba"}),
        ("dan", "pembeli", "img/8437668.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "foto: keju Belanda"}),
        ("pembeli", "harganya", "img/H3.jpg", 0, "f", False, {"zoom": 0.1, "grade": "cold", "tag": "ilustrasi"}),
        ("harganya", "hampir", "clips/skema_runtuh.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("hampir", "ilmuwan", "img/3352676.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.4, "grade": "aged", "tag": TB}),
        ("ilmuwan", "corak", "img/10373179.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.3, "grade": "warm", "tag": "ilustrasi"}),
        ("corak", "ditularkan", "clips/skema_virus.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · " + TB}),
        ("ditularkan", "follow", "clips/138441.mp4", 2.0, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "pop", "tag": "video: kutu daun"}),
        ("follow", "end", "clips/209517.mp4", 4.0, "v", False, {"zoom": 0.04, "grade": "pop", "tag": "video: kebun tulip, Belanda"}),
    ]
    TITLES = [
        (0, "membayar", f"{WT}1 UMBI\\N{{\\fs180}}{Y}TULIP"),
        (0, "membayar", "Belanda, tahun 1630-an", {"style": "Label", "pos": (5, 540, 1120)}),
        ("membayar", "padahal", f"{WT}SEHARGA\\N{{\\fs160}}{Y}1 RUMAH?!"),
        ("membayar", "padahal", "1.100 gulden, kira-kira harga rumah bagus (sejarawan Anne Goldgar)", {"style": "Label", "pos": (5, 540, 1120)}),
        ("padahal", "tulip#2", f"{WT}PADAHAL BUNGANYA...\\N{{\\fs180}}{Y}SAKIT!"),
        ("tulip#2", "jadi", f"{WT}TULIP\\N{{\\fs150}}{Y}CORAK API"),
        ("jadi", "umbinya", f"{WT}JADI\\N{{\\fs160}}{Y}REBUTAN"),
        ("umbinya", "di", f"{WT}DIJUAL SAAT MASIH\\N{{\\fs150}}{Y}TERKUBUR..."),
        ("umbinya", "satu#2", "orang Belanda menyebutnya windhandel, \"dagang angin\"", {"style": "Label", "pos": (5, 540, 1120)}),
        ("di", "satu#2", f"{WT}DI\\N{{\\fs150}}{Y}KEDAI MINUM!"),
        ("satu#2", "empat", f"{WT}1 UMBI\\N{{\\fs150}}{Y}SEHARGA..."),
        ("empat", "dua", f"{WT}1 UMBI =\\N{{\\fs180}}{Y}4 SAPI"),
        ("dua", "dan", f"{WT}4 SAPI +\\N{{\\fs170}}{Y}12 DOMBA"),
        ("dan", "pembeli", f"{WT}4 SAPI + 12 DOMBA +\\N{{\\fs140}}{Y}1.000 PON\\NKEJU!"),
        ("satu#2", "pembeli", "daftar harga 1 umbi tulip \"Viceroy\", versi Mackay 1841", {"style": "Label", "pos": (5, 540, 1120)}),
        ("pembeli", "harganya", f"{WT}PEMBELI\\N{{\\fs140}}{Y}MENGHILANG..."),
        ("pembeli", "harganya", "Februari 1637", {"style": "Label", "pos": (5, 540, 1120)}),
        ("harganya", "hampir", f"{WT}HARGANYA\\N{{\\fs170}}{Y}RUNTUH"),
    ]
    # on "tiga ratus" the year counts from 1637 to 1928, then the last step pops
    STEP = 0.03
    TITLES += [(f"tiga+{k * STEP:.2f}", f"tiga+{(k + 1) * STEP:.2f}",
                f"{WT}HAMPIR 300 TAHUN\\NKEMUDIAN...\\N{Y}{{\\fs190}}{1637 + round(291 * k / 30)}", {"raw": True}) for k in range(30)]
    TITLES += [(f"tiga+{30 * STEP:.2f}", "ilmuwan",
                f"{WT}HAMPIR 300 TAHUN\\NKEMUDIAN...\\N{Y}{{\\fs190\\t(0,110,\\fscx116\\fscy116)\\t(110,220,\\fscx100\\fscy100)}}1928",
                {"raw": True}),
               ("hampir", "ilmuwan", "1637 → 1928", {"style": "Label", "pos": (5, 540, 1120)}),
               ("ilmuwan", "corak", f"{WT}ILMUWAN\\N{{\\fs150}}{Y}BARU TAHU:"),
               ("ilmuwan", "corak", "Dorothy Cayley, John Innes, Inggris, 1927–1928", {"style": "Label", "pos": (5, 540, 1120)}),
               ("corak", "virus", f"{WT}CORAK API\\N{{\\fs160}}{Y}ITU..."),
               ("virus", "ditularkan", f"{{\\fs200}}{RD}VIRUS!"),
               ("ditularkan", "follow", "virus pematah warna tulip (tulip breaking virus)", {"style": "Label", "pos": (5, 540, 1120)}),
               ("ditularkan", "follow", f"{WT}DITULARKAN\\N{{\\fs150}}{Y}KUTU DAUN!"),
               ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
               ("follow", "end", "tulip bergaris zaman sekarang hasil pemuliaan, bukan virus", {"style": "Label", "pos": (5, 540, 1120)})]
    FIX = {}  # numbers are in NUMS
elif EP == "88":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo88.mp3"  # one v4 take, 32,8 s (TTS "delapan puluh tujuh", "sepuluh kilo"); plain pauses tightened, the
    # dramatic ones after "karat...", "zirah...", "lebih..." and "kaisar..." kept
    TIGHT = {"karat": 1.0, "zirah#3": 1.0, "lebih#1": 1.0, "kaisar": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    TK = "foto: Pasukan Terakota, Xi'an"
    PM = "foto: patung prajurit terakota (pameran)"
    # Higgsfield images generated by Claude for Arif (Seedream 4.5; 88-CS = the invented general and his armour, 88-H2 =
    # the armour on a stand as the anchor): H1 (rust heap in loess, gloved hand with a brush; cropped to drop a stray face
    # at the top edge), H2 (the new armour on a T stand, spotlight), H3 (stone armour vest and hood helmet in a pit, third
    # try: the first two came out as stone statues and a knight's helmet), H4 (Qin forge, craftsman, baskets of plates),
    # H5 (the general in a tomb corridor by one oil lamp). skema88.py: skema_keping (one plate vs a Rp1.000 coin, then
    # rows of plates fill an armour outline while a counter runs to 1.000)
    SHOTS = [
        (0, "arkeolog", "img/1028104.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "warm", "tag": TK}),
        ("arkeolog", "tapi", "img/2090558.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.58, "grade": "warm", "tag": TK}),
        ("tapi", "baju", "img/H1.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("baju", "kebanyakan", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("kebanyakan", "ada", "img/3180520.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "foto: patung prajurit terakota"}),
        ("ada", "tapi#2", "img/H3.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("tapi#2", "sekitar", "img/3397227.jpg", 0, "f", False, {"zoom": 0.12, "pos": 0.5, "grade": "base", "tag": "foto: karat besi"}),
        ("sekitar", "membuatnya", "clips/skema_keping.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("membuatnya", "setahun", "img/H4.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("setahun", "dan", "img/550622.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.82, "grade": "warm", "tag": "ilustrasi"}),
        ("dan", "atau", "img/H5.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("atau", "masih", "img/1864972.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": TK}),
        ("masih", "follow", "img/3074828.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "cold", "tag": PM}),
        ("follow", "end", "img/4720198.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": PM}),
    ]
    TITLES = [
        (0, "arkeolog", f"{{\\fs150}}{Y}PASUKAN\\NTERAKOTA"),
        (0, "arkeolog", "kompleks makam Kaisar Pertama Qin, Xi'an, Tiongkok", {"style": "Label", "pos": (5, 540, 1120)}),
        ("arkeolog", "tapi", f"{WT}ARKEOLOG MENEMUKAN...\\N{{\\fs130}}{Y}SEGUMPAL\\NKARAT?"),
        ("tapi", "baju", f"{{\\fs150}}{Y}TERNYATA..."),
        ("baju", "kebanyakan", f"{WT}BAJU ZIRAH BESI\\N{{\\fs130}}{Y}TERTUA DI\\NTIONGKOK!"),
        ("baju", "kebanyakan", "diduga · baju zirah besi lengkap · jurnal Antiquity, 26 Nov 2026", {"style": "Label", "pos": (5, 540, 1120)}),
        ("kebanyakan", "ada", f"{WT}KEBANYAKAN PAKAI\\N{{\\fs140}}{Y}ZIRAH KULIT"),
        ("kebanyakan", "ada", "patungnya meniru zirah kulit", {"style": "Label", "pos": (5, 540, 1120)}),
        ("ada", "dari", f"{WT}ADA JUGA\\N{{\\fs160}}{Y}87 ZIRAH..."),
        ("dari", "tapi#2", f"{WT}87 ZIRAH...\\N{{\\fs150}}{Y}DARI BATU!"),
        ("ada", "tapi#2", "lubang K9801, kompleks yang sama", {"style": "Label", "pos": (5, 540, 1120)}),
        ("tapi#2", "sekitar", f"{WT}YANG INI\\N{{\\fs150}}{Y}BESI ASLI"),
        ("sekitar", "beratnya", f"{{\\fs160}}{Y}±1.000\\N{{\\fs100}}{WT}KEPING"),
        ("beratnya", "membuatnya", f"{WT}BERATNYA\\N{{\\fs170}}{Y}±10 KG"),
        ("membuatnya", "dan", f"{{\\fs150}}{Y}1 BENGKEL\\N{{\\fs110}}{WT}SETAHUN LEBIH"),
        ("membuatnya", "dan", "perkiraan peneliti · zirah kulit saja 168–224 hari kerja (hukum Qin)", {"style": "Label", "pos": (5, 540, 1120)}),
        ("dan", "atau", f"{{\\fs140}}{Y}PEMILIKNYA?\\N{{\\fs100}}{WT}JENDERAL..."),
        ("atau", "masih", f"{WT}ATAU\\N{{\\fs120}}{Y}KELUARGA\\NKAISAR?"),
        ("dan", "masih", "makam M1, makam Qin terkaya yang pernah digali", {"style": "Label", "pos": (5, 540, 1120)}),
        ("masih", "follow", f"{{\\fs150}}{Y}MASIH\\NMISTERI"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "tebak: jenderal atau pangeran? tulis di komentar", {"style": "Label", "pos": (5, 540, 1120)}),
    ]
    FIX = {}  # numbers are in NUMS
elif EP == "89":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo89c.wav"  # one v4 take (vo89.mp3, 33,0 s, TTS "sembilan belas dua puluh tujuh") with "Bahkan," cut by
    # `prep89.py vocut`, as the naskah allows over 33 s; plain pauses tightened, the dramatic ones after "London...",
    # "kerbau..." and "jalan-jalan..." kept
    TIGHT = {"london": 1.0, "kerbau": 1.0, "jalanjalan": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    KV = "video: komodo"
    # Higgsfield images generated by Claude for Arif (Seedream 4.5; 89-CS = the curator from behind, cropped to drop a
    # "THE CURATOR" caption the model drew; 89-H2 = the anchor): H1 (1927 zoo yard, keepers from behind lift a crate lid,
    # one Komodo peeks out, a second one on the cobbles), H1k (H1 cropped on the crate and keepers), H2 (the curator,
    # face hidden by her hat, offers an egg on her palm and strokes the Komodo's head), H2k (H2 cropped on the stroking
    # hand), H3 (gravel path, she holds the tip of its tail), H3k (H3 cropped on the hand, tail and head).
    # skema89.py: skema_pulau (Nusa Tenggara, green dots where wild Komodos live, red crosses on Sumba and Sumbawa)
    SHOTS = [
        (0, "london", "clips/110536.mp4", 0.3, "v", False, {"zoom": 0.06, "pos": 0.95, "grade": "warm", "tag": KV}),
        ("london", "dan", "clips/18792.mp4", 1.0, "v", False, {"zoom": 0.06, "pos": 0.16, "grade": "cold", "tag": "video: London"}),
        ("dan", "seperti", "clips/167285.mp4", 2.0, "v", False, {"zoom": 0.06, "pos": 0.4, "grade": "warm", "tag": KV}),
        ("seperti", "tahun", "img/3832513.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.42, "grade": "pop", "tag": "ilustrasi"}),
        ("tahun", "dua#2", "img/H1.jpg", 0, "f", False, {"zoom": 0.1, "grade": "aged", "tag": "ilustrasi"}),
        ("dua#2", "dinamai", "img/H1k.jpg", 0, "f", False, {"zoom": "punch", "grade": "aged", "tag": "ilustrasi"}),
        ("dinamai", "padahal", "img/2392146.jpg", 0, "f", False, {"zoom": 0.1, "pos": 1.0, "grade": "warm", "tag": "foto: komodo"}),
        ("padahal", "gigitannya", "clips/skema_pulau.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("gigitannya", "kerbau", "clips/167290.mp4", 1.0, "v", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": KV}),
        ("kerbau", "tapi", "clips/369157.mp4", 2.0, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "warm", "tag": "video: kerbau"}),
        ("tapi", "ayam", "img/H2.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("ayam", "sambil", "img/7766375.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.55, "grade": "warm", "tag": "foto: komodo di kebun binatang"}),
        ("sambil", "komodo#4", "img/H2k.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("komodo#4", "disetir", "img/H3.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("disetir", "follow", "img/H3k.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "img/10532631.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "foto: komodo"}),
    ]
    TITLES = [
        (0, "dibawa", f"{{\\fs170}}{Y}KOMODO"),
        ("dibawa", "dan", f"{WT}PERNAH DIBAWA KE\\N{{\\fs150}}{Y}LONDON?!"),
        ("dan", "seperti", f"{WT}DAN MALAH\\N{{\\fs160}}{Y}JINAK..."),
        ("seperti", "tahun", f"{WT}SEPERTI\\N{{\\fs150}}{Y}ANJING?!"),
        ("tahun", "dinamai", f"{{\\fs170}}{Y}1927\\N{{\\fs90}}{WT}2 KOMODO TIBA"),
        ("tahun", "dinamai", "Kebun Binatang London (ZSL), Regent's Park", {"style": "Label", "pos": (5, 540, 1120)}),
        ("dinamai", "padahal", f"{WT}DINAMAI\\N{{\\fs120}}{Y}\"SUMBA\" &\\N\"SUMBAWA\""),
        ("padahal", "gigitannya", f"{WT}PADAHAL DI SANA...\\N{{\\fs120}}{Y}TAK ADA\\NKOMODO!"),
        ("padahal", "gigitannya", "komodo liar hanya di Komodo, Rinca, Flores, Gili Motang, Gili Dasami", {"style": "Label", "pos": (5, 540, 1172)}),
        ("gigitannya", "tapi", f"{WT}GIGITANNYA BISA\\N{{\\fs110}}{Y}ROBOHKAN\\NKERBAU"),
        ("tapi", "ayam", f"{WT}TAPI SEORANG\\N{{\\fs130}}{Y}KURATOR\\NWANITA..."),
        ("tapi", "sambil", "Joan Procter, kurator reptil Kebun Binatang London · laporan 1928", {"style": "Label", "pos": (5, 540, 1120)}),
        ("ayam", "sambil", f"{WT}DISUAPI\\N{{\\fs120}}{Y}AYAM & TELUR\\N{{\\fs90}}{WT}DARI TANGAN"),
        ("sambil", "komodo#4", f"{WT}SAMBIL\\N{{\\fs160}}{Y}DIELUS"),
        ("komodo#4", "disetir", f"{WT}DIAJAK\\N{{\\fs130}}{Y}JALAN-JALAN..."),
        ("disetir", "follow", f"{WT}DISETIR LEWAT\\N{{\\fs150}}{Y}EKORNYA!"),
        ("disetir", "follow", "1928: komodo ini bahkan dibawa ke rapat para ilmuwan", {"style": "Label", "pos": (5, 540, 1120)}),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "komodo kita, bikin heboh London", {"style": "Label", "pos": (5, 540, 1120)}),
    ]
    FIX = {}  # "sembilan belas dua puluh tujuh" is in NUMS
elif EP == "87":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.77, 30.0
    AUDIO = "vo87pad.wav"  # one v4 take (vo87.mp3, 28,1 s, TTS "seratus pound", "dua puluh sembilan"); prep87.py grew six
    # pauses by 1,15 s in their own room tone (before "Tapi," and before "dan buahnya" most); no cuts, no tightening
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    MG = "foto: buah manggis"
    # Higgsfield images generated by Claude for Arif (Seedream 4.5, 87-CS as the reference for the invented gardener):
    # H1 (a crate of rotting mangosteens in a ship's hold), H2 (the gardener cups a ripe fruit on a tree in a tub in a
    # Victorian glasshouse), H3 (the gardener behind an exhibition table: silver platter of mangosteens, a plain gold
    # medal in a case). skema87.py: skema_garis (reign 1837-1901, 1901 ratu wafat, 1930 kisah muncul, arc 29 TAHUN),
    # skema_medali (1855 inside the reign, gold medal card "Medali Emas Banksian")
    SHOTS = [
        (0, "ratu", "img/2126750.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.47, "grade": "pop", "tag": MG}),
        ("ratu", "padahal", "img/2568487.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.52, "grade": "pop", "tag": "foto: Victoria Memorial, London"}),
        ("padahal", "dijual", "img/2637541.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": MG}),
        ("dijual", "katanya", "img/811154.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.69, "grade": "warm", "tag": MG}),
        ("katanya", "london", "img/H1.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("london", "tapi", "clips/18792.mp4", 1.0, "v", False, {"zoom": 0.06, "pos": 0.16, "grade": "cold", "tag": "video: London"}),
        ("tapi", "kisahnya", "img/3855089.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "cold", "tag": "foto: patung Ratu Victoria"}),
        ("kisahnya", "yang", "clips/skema_garis.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("yang", "tukang", "img/2818709.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.55, "grade": "pop", "tag": "foto: Palm House, Kew Gardens (rumah kaca era Victoria)"}),
        ("tukang", "rumah", "img/H2.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("rumah", "dan", "img/4717778.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.29, "grade": "pop", "tag": "foto: buah manggis di pohon"}),
        ("dan", "medali", "img/H3.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("medali", "follow", "clips/skema_medali.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · The Horticulturist (1855)"}),
        ("follow", "end", "img/1534511.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": MG}),
    ]
    TITLES = [
        (0, "ratu", f"{{\\fs150}}{Y}BUAH\\NMANGGIS"),
        ("ratu", "padahal", f"{WT}RATU INGGRIS\\N{{\\fs110}}RELA BAYAR\\N{{\\fs150}}{Y}£100?!"),
        ("ratu", "padahal", "konon · Ratu Victoria, bertakhta 1837–1901", {"style": "Label", "pos": (5, 540, 1120)}),
        ("padahal", "dijual", f"{WT}PADAHAL\\N{{\\fs140}}{Y}DI SINI..."),
        ("dijual", "katanya", f"{WT}DIJUAL\\N{{\\fs160}}{Y}KILOAN!"),
        ("katanya", "london", f"{WT}KATANYA SELALU\\N{{\\fs160}}{Y}BUSUK"),
        ("katanya", "london", "legenda", {"style": "Label", "pos": (5, 540, 1120)}),
        ("london", "tapi", f"{WT}SEBELUM SAMPAI\\N{{\\fs150}}{Y}LONDON"),
        ("tapi", "kisahnya", f"{WT}BUKTINYA\\N{{\\fs120}}{Y}TAK PERNAH\\NADA"),
        ("tapi", "kisahnya", "tak tercatat di dokumen sejarah mana pun yang diketahui", {"style": "Label", "pos": (5, 540, 1120)}),
        ("kisahnya", "yang", f"{WT}KISAHNYA BARU\\N{{\\fs130}}{Y}MUNCUL 1930"),
        ("yang", "tukang", f"{WT}YANG TERCATAT\\N{{\\fs170}}{Y}1855"),
        ("tukang", "dan", f"{WT}MANGGIS PERTAMA\\N{{\\fs110}}{Y}BERBUAH DI\\NINGGRIS"),
        ("tukang", "dan", "rumah kaca Syon House, milik Duke of Northumberland", {"style": "Label", "pos": (5, 540, 1120)}),
        ("dan", "follow", f"{WT}DIGANJAR\\N{{\\fs140}}{Y}MEDALI EMAS!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "di Inggris dapat medali, di sini sekilo berapa?", {"style": "Label", "pos": (5, 540, 1120)}),
    ]
    FIX = {}  # numbers are in NUMS
elif EP == "86":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.66, 30.0
    AUDIO = "vo86.mp3"  # one v4 take, 31,1 s (TTS spelling "Kolosus", numbers as words); default tightening keeps
    # the dramatic pauses after "Baru..." and "mustahil."
    TIGHT = {"baru": 1.0, "mustahil": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LIB = "foto: Patung Liberty, New York"
    # Higgsfield images generated by Claude for Arif (Seedream 4.5, 86-CS as the reference): H1 (legend: the statue
    # astride the harbour mouth, a trireme between its legs), H1b (H1 cropped on the legs and ship), H2 (the statue on a
    # marble pedestal on the shore), H3 (it snaps at the knees in the earthquake), H4 (the fallen head and hand in the
    # grass), H5 (merchants load bronze pieces onto a long camel caravan; regenerated once because the first try still
    # showed the statue standing). skema86.py: skema_tinggi (Colossus +-33 m vs Liberty 46 m vs a person), skema_mustahil
    # (harbour mouth hundreds of metres wide vs feet +-8 m apart, red cross), skema_unta (900 camel icons over Pixabay 112040)
    SHOTS = [
        (0, "ternyata", "img/198887.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": LIB}),
        ("ternyata", "karena", "img/202218.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "pop", "tag": LIB}),
        ("karena", "konon", "img/3759260.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.0, "grade": "warm", "tag": "foto: pintu pelabuhan Mandraki, Rhodes, Yunani"}),
        ("konon", "patung#2", "img/H1.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi: versi legenda"}),
        ("patung#2", "kapalkapal", "clips/skema_tinggi.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kapalkapal", "tapi", "img/H1b.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi: versi legenda"}),
        ("tapi", "ia", "clips/skema_mustahil.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ia", "lalu", "img/H2.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("lalu", "reruntuhannya", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("reruntuhannya", "sampai", "img/H4.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("sampai", "diangkut", "img/H5.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("diangkut", "follow", "clips/skema_unta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "video: kafilah unta · skema"}),
        ("follow", "end", "clips/1366.mp4", 1.0, "v", False, {"zoom": 0.08, "pos": 0.47, "grade": "pop", "tag": "video: Patung Liberty, New York"}),
    ]
    TITLES = [
        (0, "ternyata", f"{{\\fs150}}{Y}PATUNG\\NLIBERTY"),
        ("ternyata", "karena", f"{WT}DIJULUKI\\N{{\\fs120}}{Y}\"COLOSSUS\\NBARU\"?"),
        ("ternyata", "karena", "judul puisi Emma Lazarus (1883) di alas patung", {"style": "Label", "pos": (5, 540, 1120)}),
        ("karena", "konon", f"{{\\fs120}}{Y}COLOSSUS\\NLAMA\\N{{\\fs70}}{WT}(Rhodes, Yunani)"),
        ("konon", "patung#2", f"{WT}KONON BERDIRI\\N{{\\fs130}}{Y}MENGANGKANG?!"),
        ("patung#2", "kapalkapal", f"{WT}DEWA MATAHARI\\N{{\\fs150}}{Y}±33 M"),
        ("patung#2", "kapalkapal", "salah satu 7 keajaiban dunia kuno", {"style": "Label", "pos": (5, 540, 1180)}),
        ("kapalkapal", "tapi", f"{WT}KAPAL LEWAT\\N{{\\fs120}}{Y}DI BAWAH\\NKAKINYA"),
        ("tapi", "ia", f"{{\\fs170}}{Y}MUSTAHIL!"),
        ("ia", "lalu", f"{WT}KEMUNGKINAN BERDIRI\\N{{\\fs120}}{Y}DI TEPI\\NPELABUHAN"),
        ("lalu", "reruntuhannya", f"{{\\fs150}}{Y}ROBOH\\N{{\\fs90}}{WT}KARENA GEMPA"),
        ("lalu", "reruntuhannya", "±226 SM, hanya ±54 tahun setelah selesai", {"style": "Label", "pos": (5, 540, 1120)}),
        ("reruntuhannya", "sampai", f"{WT}TERGELETAK\\N{{\\fs170}}{Y}800+\\N{{\\fs90}}{WT}TAHUN"),
        ("reruntuhannya", "sampai", "Plinius: jempolnya saja tak bisa dipeluk orang dewasa", {"style": "Label", "pos": (5, 540, 1120)}),
        ("sampai", "diangkut", f"{WT}KONON DIJUAL\\N{{\\fs130}}{Y}RONGSOKAN"),
        ("diangkut", "follow", f"{WT}DIANGKUT\\N{{\\fs150}}{Y}900 UNTA!"),
        ("diangkut", "follow", "konon · kronik Theophanes · Britannica: \"supposedly\"", {"style": "Label", "pos": (5, 540, 1195)}),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
        ("follow", "end", "puisi di alas Liberty: \"astride from land to land\"", {"style": "Label", "pos": (5, 540, 1120)}),
    ]
    FIX = {"\"Kolosus": "\"Colossus", "Kolosus": "Colossus"}  # numbers are in NUMS
elif EP == "85":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.69, 30.0
    AUDIO = "vo85.mp3"  # one v4 take, 29,3 s, read right (Scribe check: "kakak tua", "delapan ratus", "Tiongkok");
    # no cuts and no tightening: the pauses are natural, PAD lands it on 30,0 s at tempo 1,00
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    KK = "foto: kakaktua jambul kuning"
    # Arif's Higgsfield images: H1 (open falconry manuscript, a painted white cockatoo with a yellow crest in the
    # margin, candle), H2 (Java harbour, a merchant from behind with the cockatoo on his forearm, trading ship, volcano),
    # H3 (camel caravan from behind, a brass cage with the cockatoo hanging from the nearest saddle), H4 (a second
    # caravan, closer on the cage), H5 (the envoy hands the golden cage to the seated emperor; the emperor's face shows,
    # so skema85.py prep crops it to H5k: the envoy and the cage only). skema85.py: skema_garis (timeline +-1230 /
    # 1292 Marco Polo / 1512 Portugis di Maluku), skema_peta (home range -> Jawa -> Kanton, then the faint rest of the
    # route: Jalur Sutra -> Kairo -> Italia selatan), skema_kartu (hadiah "Sultan Babilonia" untuk Kaisar Frederick II)
    SHOTS = [
        (0, "istana", "img/6604629.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.44, "top": 0.25, "grade": "pop", "tag": KK}),
        ("istana", "sekitar", "img/4624874.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "foto: Castel del Monte, kastil Kaisar Frederick II, Italia"}),
        ("sekitar", "ia", "clips/skema_garis.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ia", "dan", "img/H1.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi · kitab aslinya kini di Vatikan"}),
        ("dan", "tapi", "clips/190511.mp4", 6.0, "v", False, {"zoom": "punch", "pos": 0.38, "tag": KK}),
        ("tapi", "ilmuwan", "img/7928413.jpg", 0, "f", False, {"zoom": 0.12, "pos": 0.1, "top": 0.3, "tag": KK}),
        ("ilmuwan", "ke#2", "img/H2.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("ke#2", "lewat", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · rute dugaan Dalton dkk. (2018)"}),
        ("lewat", "ke#3", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("ke#3", "lalu#3", "img/H4.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("lalu#3", "sebagai", "img/H5k.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("sebagai", "follow", "clips/skema_kartu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · Dalton dkk., Parergon 2018"}),
        ("follow", "end", "img/10480051.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.85, "tag": KK}),
    ]
    TITLES = [
        (0, "hinggap", f"{{\\fs170}}{Y}KAKAKTUA"),
        ("hinggap", "sekitar", f"{WT}HINGGAP DI\\N{{\\fs110}}{Y}ISTANA KAISAR\\NEROPA?!"),
        ("sekitar", "jauh", f"{{\\fs170}}{Y}±800\\N{{\\fs100}}{WT}TAHUN LALU"),
        ("jauh", "ia", f"{{\\fs72}}{WT}SEBELUM ORANG EROPA\\N{{\\fs86}}{Y}SAMPAI KE NUSANTARA!"),  # 2 lines: the timeline starts at y ~640
        ("ia", "dan", f"{WT}DIGAMBAR DI\\N{{\\fs116}}{Y}KITAB SANG\\NKAISAR"),
        ("dan", "bisa", f"{{\\fs150}}{WT}KATANYA..."),
        ("bisa", "tapi", f"{WT}KATANYA...\\N{{\\fs150}}{Y}BISA BICARA!"),
        ("tapi", "ilmuwan", f"{WT}BAGAIMANA BISA\\N{{\\fs170}}{Y}SAMPAI?"),
        ("ilmuwan", "dibawa", f"{WT}ILMUWAN\\N{{\\fs140}}{Y}MENDUGA..."),
        ("dibawa", "jawa", f"{WT}DIBAWA\\N{{\\fs150}}{Y}PERAHU"),
        ("jawa", "lalu#2", f"{WT}KE\\N{{\\fs170}}{Y}JAWA"),
        ("lalu#2", "lewat", f"{WT}LALU\\N{{\\fs150}}{Y}TIONGKOK"),
        ("lewat", "ke#3", f"{WT}LEWAT\\N{{\\fs140}}{Y}JALUR SUTRA"),
        ("ke#3", "lalu#3", f"{WT}KE\\N{{\\fs170}}{Y}MESIR..."),
        ("lalu#3", "sebagai", f"{WT}DIHADIAHKAN\\N{{\\fs130}}{Y}SULTAN MESIR"),
        ("sebagai", "follow", f"{WT}SEBAGAI\\N{{\\fs140}}{Y}TANDA DAMAI!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {}  # "delapan ratus" is in NUMS
elif EP == "84":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.66, 30.0
    AUDIO = "vo84pad.wav"  # one v4 take (vo84.mp3, 28,9 s) with the pauses after "kaisar?" (+0,2 s) and "Ternyata..."
    # (+0,3 s) grown in their own room tone by prep84.py; no cuts (TTS spelling "Hagia Sofia", "tiga ribu")
    TIGHT = {"berabadabad": 1.0, "kaisar": 1.0, "ternyata": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    HS = "foto: Hagia Sophia, Istanbul"
    # Arif's Higgsfield images: H1 (two workers in hard hats shovel mud in a brick tunnel, work lamps), H2 (Medusa head
    # under a column in the cistern), H3 (vaulted junction with mud piles, a wheelbarrow and a steel prop), H4 (Byzantine
    # emperor in purple seen from behind, running down a torch-lit tunnel), H5 (clear water in a stone channel, terracotta
    # pipes, one work lamp). skema84.py prep: H5k (H5 cropped on the falling water). skema84.py: skema_peta (Sultanahmet:
    # Hagia Sophia, the tunnel toward the Basilica Cistern, a dashed "KONON" line to Topkapi), skema_kartu (420 m,
    # 9 lorong, 6 ruang; ministry 20 Nov 2026), skema_penampang (cross-section: rain runs off the roof into the
    # tunnels below; saluran air, got air hujan, ventilasi; diperkirakan +-1.600 tahun)
    SHOTS = [
        (0, "yang", "clips/77138.mp4", 0, "v", False, {"zoom": "punch", "pos": 0.4, "grade": "warm", "tag": HS}),
        ("yang", "akhirnya", "img/1932558.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.47, "grade": "warm", "tag": HS}),
        ("akhirnya", "dan", "img/H1.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("dan", "berkepala", "img/70657.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "foto: Basilica Cistern (Yerebatan), ±150 m dari Hagia Sophia"}),
        ("berkepala", "konon", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("konon", "tembus", "img/4564023.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm", "tag": "foto: Istana Topkapı, Istanbul"}),
        ("tembus", "bahkan", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema (disederhanakan)"}),
        ("bahkan", "pekerja", "img/1337421.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.42, "grade": "pop", "tag": "foto: Büyükada, Kepulauan Pangeran"}),
        ("pekerja", "lumpur", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("lumpur", "jalur", "clips/skema_kartu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("jalur", "ternyata", "img/H4.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi · legenda"}),
        ("ternyata", "tapi", "clips/skema_penampang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · Menteri Kebudayaan Turki"}),
        ("tapi", "sampai", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("sampai", "follow", "img/H5k.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi · sumber airnya masih diteliti"}),
        ("follow", "end", "img/6786611.jpg", 0, "b", False, {"zoom": 0.08, "grade": "warm", "tag": HS}),
    ]
    TITLES = [
        (0, "dirumorkan", f"{{\\fs86}}{WT}TEROWONGAN RAHASIA\\N{{\\fs130}}{Y}HAGIA SOPHIA"),
        ("dirumorkan", "akhirnya", f"{WT}DIRUMORKAN\\N{{\\fs120}}{Y}BERABAD-ABAD..."),
        ("akhirnya", "dan", f"{WT}AKHIRNYA\\N{{\\fs170}}{Y}DIGALI!"),
        ("dan", "istana", f"{WT}SALAH SATUNYA\\N{{\\fs120}}{Y}MENGARAH KE..."),
        ("istana", "berkepala", f"{WT}ISTANA\\N{{\\fs130}}{Y}BAWAH TANAH"),
        ("berkepala", "konon", f"{WT}BERKEPALA\\N{{\\fs170}}{Y}MEDUSA!"),
        ("konon", "tembus", f"{{\\fs150}}{WT}KONON..."),
        ("tembus", "bahkan", f"{WT}TEMBUS KE\\N{{\\fs120}}{Y}ISTANA SULTAN"),
        ("bahkan", "pekerja", f"{WT}BAHKAN KE PULAU\\N{{\\fs120}}{Y}DI TENGAH\\NLAUT"),
        ("pekerja", "tiga", f"{WT}PEKERJA\\N{{\\fs120}}{Y}MENGANGKUT..."),
        ("tiga", "lumpur", f"{WT}HAMPIR\\N{{\\fs190}}{Y}±3.000\\N{{\\fs110}}TON LUMPUR"),
        ("lumpur", "jalur", f"{WT}LUMPUR & TANAH\\N{{\\fs120}}{Y}DIANGKUT"),
        ("jalur", "ternyata", f"{WT}JALUR KABUR\\N{{\\fs130}}{Y}PARA KAISAR?"),
        ("ternyata", "cuma", f"{{\\fs150}}{WT}TERNYATA..."),
        ("cuma", "tapi", f"{WT}CUMA\\N{{\\fs150}}{Y}GOT KUNO!"),
        ("tapi", "sampai", f"{WT}TAPI AIRNYA\\N{{\\fs130}}{Y}MASIH\\NMENGALIR"),
        ("sampai", "follow", f"{{\\fs150}}{Y}SAMPAI\\NSEKARANG!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Sofia": "Sophia"}  # TTS spelling; "tiga ribu" is in NUMS
elif EP == "83":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo83c.wav"  # one v4 take (vo83.mp3, 33,5 s) with "tua" (2nd line) and "pun" cut by `skema83.py vocut`, as the naskah allows
    # ("Paser" read right; quotes around "orang buntut" left out of the TTS text); the dramatic pauses stay, a bit shorter
    TIGHT = {"berekor": 0.5, "paser": 0.5, "hasilnya": 0.45}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # Arif's Higgsfield images: H1 (the envoy with a letter in yellow cloth in a long boat on a misty river), H2 (empty
    # carved throne under yellow drapes), H3 (plank floor with one round hole, mat pulled aside), H4 (rolled letter tied
    # with yellow cord beside a rattan cane and an oil lamp), H5 (sultan in yellow under a yellow umbrella, attendants in
    # a file beside and behind him). skema83.py prep: H4k (H4 cropped on the cane and the letter, used on "dicambuk"),
    # H2k (H2 cropped on the throne). skema83.py: skema_peta (East Kalimantan, Tenggarong and Paser), skema_kartu (source
    # card: Carl Bock's book reviewed by Wallace in Nature), skema_balik (letter Kutai -> Paser, "DIUSIR", back empty-
    # handed), skema_reveal (H5 with labels: "sultan" and the file of attendants = "orang buntut")
    MH = "foto: Sungai Mahakam, Samarinda (wilayah Kesultanan Kutai)"
    SHOTS = [
        (0, "mengutus", "img/614418.jpg", 0, "b", False, {"zoom": "punch", "grade": "aged", "tag": MH}),
        ("mengutus", "dan", "img/3400179.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.35, "grade": "warm", "tag": "foto: Sungai Kapuas, Kalimantan Barat"}),
        ("dan", "dicambuk", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("dicambuk", "abdi", "img/H4k.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("abdi", "mereka", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("mereka", "katanya", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("katanya", "lantai", "img/H3.jpg", 0, "f", False, {"zoom": 0.06, "grade": "warm", "tag": "ilustrasi"}),
        ("lantai", "penjelajah", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi · katanya ekornya 5–10 cm"}),
        ("penjelajah", "tapi", "clips/skema_kartu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tapi", "abdi#2", "img/H2k.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("abdi#2", "hasilnya", "img/H1.jpg", 0, "f", False, {"zoom": 0.1, "grade": "warm", "tag": "ilustrasi"}),
        ("hasilnya", "ternyata#2", "clips/skema_balik.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ternyata#2", "orang", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "top": 0.1, "grade": "warm", "tag": "ilustrasi"}),
        ("orang", "follow", "clips/skema_reveal.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi + skema · jawaban Sultan Paser (ulasan Wallace, Nature 1881)"}),
        ("follow", "end", "img/614418.jpg", 0, "b", False, {"zoom": 0.08, "grade": "aged", "tag": MH}),
    ]
    TITLES = [
        (0, "mengutus", f"{WT}KESULTANAN\\N{{\\fs170}}{Y}KUTAI"),
        ("mengutus", "dan", f"{WT}MENJEMPUT\\N{{\\fs130}}{Y}2 MANUSIA\\NBEREKOR?!"),
        ("dan", "dicambuk", f"{WT}UTUSANNYA\\N{{\\fs150}}{Y}DIANCAM..."),
        ("dicambuk", "abdi", f"{{\\fs150}}{Y}DICAMBUK!"),
        ("abdi", "di", f"{WT}ABDI TUA ITU\\N{{\\fs120}}{Y}MENGAKU\\NPERNAH LIHAT"),
        ("di", "katanya", f"{WT}DI NEGERI\\N{{\\fs170}}{Y}PASER"),
        ("katanya", "lantai", f"{{\\fs150}}{WT}KATANYA..."),
        ("lantai", "penjelajah", f"{WT}LANTAI\\N{{\\fs150}}{Y}DILUBANGI\\N{{\\fs70}}{WT}BIAR BISA DUDUK"),
        ("penjelajah", "tapi", f"{{\\fs86}}{WT}PENJELAJAH EROPA\\N{{\\fs125}}{Y}TAK PERCAYA"),
        ("tapi", "abdi#2", f"{WT}TAPI SULTAN\\N{{\\fs150}}{Y}TERKESAN"),
        ("abdi#2", "hasilnya", f"{WT}DIUTUS\\N{{\\fs120}}{Y}MEMBAWA\\NSURAT"),
        ("hasilnya", "diusir", f"{{\\fs150}}{WT}HASILNYA?"),
        ("diusir", "pulang", f"{{\\fs170}}{Y}DIUSIR!"),
        ("pulang", "ternyata#2", f"{WT}PULANG\\N{{\\fs130}}{Y}TANGAN\\NKOSONG"),
        ("ternyata#2", "orang", f"{WT}TERNYATA\\N{{\\fs150}}{Y}DI PASER..."),
        ("orang", "pengiring", f"{{\\fs96}}{Y}\"ORANG BUNTUT\"\\N{{\\fs92}}{WT}CUMA SEBUTAN..."),
        ("pengiring", "follow", f"{WT}UNTUK\\N{{\\fs100}}{Y}PENGIRING\\NPRIBADI SULTAN!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"orang": "\"orang", "buntut": "buntut\""}  # quotes as in the naskah; TTS text had none
elif EP == "82":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo82.mp3"  # one v4 take, 32,3 s: no cuts (TTS spelling "Apofis", "empat puluh", "seribu", "dua ribu dua puluh sembilan")
    # the dramatic pauses after "kuil..." and "Apofis..." are kept
    TIGHT = {"kuil": 1.0, "apofis": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    KR = "foto: kuil Karnak, Luxor"
    NASA = "ilustrasi · NASA: tidak ada risiko tabrakan"
    # Arif's Higgsfield images: H1 (red-ink serpent on papyrus pierced by a bronze knife), H2 (charred papyrus fragments
    # on black velvet), H3 (giant serpent blocking the sun boat), H4 (dig on the rubbish mound by a ruined temple),
    # H5 (asteroid passing a satellite above Earth). skema82.py prep: H1k (H1 cropped on the knife and the papyrus),
    # H2c (H2 without the bottom rows, where one fragment carries Latin-looking marks), clips/191150f.mp4 (the fire clip
    # cropped on the flames, its modern wall and cardboard box in shadow). skema82.py: skema_garis_waktu
    # (40 fragments +-3.400 years ago -> the one known manual +-1.000 years later), skema_jarak (Earth, the ring of
    # geosynchronous satellites at +-36.000 km, Apophis passing at +-32.000 km on 13 April 2029, NASA: no impact risk)
    SHOTS = [
        (0, "sampah", "img/4381946.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "top": 0.3, "grade": "warm", "tag": KR}),
        ("sampah", "tapi", "img/3804402.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": "foto: tepi barat Luxor (Thebes)"}),
        ("tapi", "ular", "clips/143409.mp4", 2, "v", False, {"zoom": 0.06, "pos": 0.53, "grade": "dusk", "tag": "ilustrasi"}),
        ("ular", "ular#2", "clips/143409.mp4", 14, "v", False, {"zoom": "punch", "pos": 0.6, "grade": "dusk", "tag": "ilustrasi"}),
        ("ular#2", "dewa", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "top": 0.2, "grade": "base", "tag": "ilustrasi · mitologi Mesir kuno"}),
        ("dewa", "gambarnya", "img/21157.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "top": 0.2, "grade": "warm", "tag": "foto: Sungai Nil"}),
        ("gambarnya", "diinjak", "img/H1.jpg", 0, "f", False, {"zoom": 0.1, "grade": "warm", "tag": "ilustrasi"}),
        ("diinjak", "dibakar", "img/H1k.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("dibakar", "kini", "clips/191150f.mp4", 1.5, "v", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("kini", "empat", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("empat", "seribu", "img/H2c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi · studi: Univ. Kopenhagen, jurnal ZÄS (Nov 2026)"}),
        ("seribu", "nama", "clips/skema_garis_waktu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("nama", "dan", "img/7883891.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "dim", "tag": "ilustrasi"}),
        ("dan", "lewat", "img/H5.jpg", 0, "f", False, {"zoom": 0.12, "top": 0.1, "grade": "base", "tag": NASA}),
        ("lewat", "follow", "clips/skema_jarak.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · NASA"}),
        ("follow", "end", "img/420749.jpg", 0, "b", False, {"zoom": 0.08, "grade": "base", "tag": KR}),
    ]
    TITLES = [
        (0, "di", f"{WT}KUTUKAN\\N{{\\fs140}}{Y}MESIR KUNO"),
        ("di", "tapi", f"{WT}DI TEMPAT SAMPAH\\N{{\\fs170}}{Y}KUIL"),
        ("tapi", "ular", f"{WT}SASARANNYA\\N{{\\fs100}}{Y}BUKAN MANUSIA"),
        ("ular", "ular#2", f"{WT}ULAR\\N{{\\fs170}}{Y}RAKSASA!"),
        ("ular#2", "menghadang", f"{WT}DIPERCAYA\\N{{\\fs140}}{Y}TIAP MALAM"),
        ("menghadang", "gambarnya", f"{WT}MENGHADANG\\N{{\\fs105}}{Y}DEWA MATAHARI"),
        ("gambarnya", "ditusuk", f"{{\\fs120}}{WT}GAMBARNYA..."),
        ("ditusuk", "diinjak", f"{{\\fs170}}{Y}DITUSUK"),
        ("diinjak", "diludahi", f"{{\\fs170}}{Y}DIINJAK"),
        ("diludahi", "lalu", f"{{\\fs170}}{Y}DILUDAHI"),
        ("lalu", "kini", f"{WT}LALU\\N{{\\fs170}}{Y}DIBAKAR!"),
        ("kini", "empat", f"{{\\fs120}}{WT}KINI MUNCUL..."),
        ("empat", "seribu", f"{{\\fs200}}{Y}40\\N{{\\fs110}}SERPIHAN\\N{{\\fs64}}{WT}±3.400 TAHUN LALU"),
        ("seribu", "nama", f"{{\\fs135}}{Y}1.000 TAHUN\\N{WT}LEBIH TUA"),
        ("nama", "apofis", f"{WT}NAMA ULAR ITU..."),
        ("apofis", "dan", f"{{\\fs190}}{Y}APOPHIS"),
        ("dan", "asteroid", f"{WT}TAHUN\\N{{\\fs200}}{Y}2029"),
        ("asteroid", "lebih#2", f"{WT}ASTEROID\\N{{\\fs160}}{Y}APOPHIS\\N{{\\fs64}}{WT}13 APRIL 2029"),
        ("lebih#2", "follow", f"{WT}LEBIH DEKAT DARI\\N{{\\fs100}}{Y}BANYAK SATELIT!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Apofis...": "Apophis...", "Apofis": "Apophis"}  # TTS spelling; the numbers are in NUMS
elif EP == "81":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo81.mp3"  # one v4 take, 31,6 s: no cuts (TTS spelling "seribu sembilan ratus", "empat ribu kilometer")
    # the dramatic pauses after "bau mulut...", "racun!", "mati...", "racun itu..." and "Maluku..." are kept
    TIGHT = {"mulut": 1.0, "racun": 1.0, "mati": 1.0, "itu#2": 1.0, "maluku#2": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    CK = "foto: cengkeh"
    KT = "foto: istana kaisar Tiongkok, Beijing (era kemudian)"
    # Arif's Higgsfield images: H1 (old official covers his mouth, two colleagues grimace), H2 (he stares at a clove in
    # his palm), H3 (he bows farewell to his weeping family), H4 (colleagues laugh with cloves, he looks relieved),
    # H5 (clove branch, Gamalama and the sea), H6 (red lacquer box of cloves, cover).
    # skema81.py: skema_pulau (North Maluku close-up: Ternate, Tidore, Moti, Makian, Bacan pop in, Halmahera), skema_peta
    # (East Asia: dashed straight line from North Maluku to Luoyang, the Eastern Han capital, "jarak garis lurus")
    SHOTS = [
        (0, "cengkeh", "img/4428912.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "warm", "tag": KT}),
        ("cengkeh", "ke", "img/1049598.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": CK}),
        ("ke", "tapi", "img/892365.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "foto: patung pejabat, makam Dinasti Ming"}),
        ("tapi", "mengira", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("mengira", "lidahnya", "img/H2.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("lidahnya", "dia#2", "img/6475374.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "warm", "tag": CK}),
        ("dia#2", "lalu", "img/7504392.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.75, "grade": "dusk", "tag": KT}),
        ("lalu", "rekanrekannya", "img/H3.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("rekanrekannya", "ternyata", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi · kisah dari catatan istana Dinasti Han"}),
        ("ternyata", "pengharum", "img/H6.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("pengharum", "padahal", "img/2485102.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": CK}),
        ("padahal", "tahun", "img/5779375.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.4, "grade": "pop", "tag": "foto: pulau-pulau Maluku Utara"}),
        ("tahun", "cengkeh#3", "img/2547757.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "foto: Ternate, Maluku Utara"}),
        ("cengkeh#3", "pulaupulau", "img/H5.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("pulaupulau", "empat", "clips/skema_pulau.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("empat", "follow", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · jarak garis lurus"}),
        ("follow", "end", "img/2547776.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": "foto: Tidore, Maluku Utara"}),
    ]
    TITLES = [
        (0, "memberi", f"{WT}KAISAR\\N{{\\fs150}}{Y}TIONGKOK"),
        ("memberi", "ke", f"{WT}MEMBERI\\N{{\\fs150}}{Y}CENGKEH\\N{{\\fs90}}{WT}DARI MALUKU"),
        ("ke", "tapi", f"{WT}KE PEJABAT TUA\\N{{\\fs140}}{Y}BAU MULUT"),
        ("tapi", "mengira", f"{{\\fs150}}{WT}TAPI..."),
        ("mengira", "lidahnya", f"{WT}DIKIRA\\N{{\\fs170}}{Y}RACUN?!"),
        ("lidahnya", "dia#2", f"{WT}LIDAHNYA\\N{{\\fs140}}{Y}PEDAS\\NMENYENGAT"),
        ("dia#2", "lalu", f"{WT}TAKUT\\N{{\\fs140}}{Y}DIHUKUM\\NMATI..."),
        ("lalu", "rekanrekannya", f"{WT}PAMIT KE\\N{{\\fs130}}{Y}KELUARGANYA"),
        ("rekanrekannya", "ternyata", f"{WT}REKAN-REKANNYA\\NMENCICIPI\\N{{\\fs150}}{Y}\"RACUN\"..."),
        ("ternyata", "pengharum", f"{WT}TERNYATA CUMA\\N{{\\fs170}}{Y}CENGKEH!"),
        ("pengharum", "padahal", f"{WT}PENGHARUM\\N{{\\fs160}}{Y}NAPAS"),
        ("padahal", "cengkeh#3", f"{WT}HAMPIR\\N{{\\fs160}}{Y}1.900\\N{{\\fs110}}TAHUN LALU"),
        ("cengkeh#3", "pulaupulau", f"{WT}CENGKEH SEDUNIA\\N{{\\fs120}}{Y}CUMA TUMBUH\\NDI MALUKU"),
        ("pulaupulau", "empat", f"{WT}PULAU-PULAU KECIL\\N{{\\fs150}}{Y}MALUKU"),
        ("empat", "follow", f"{WT}DARI MALUKU KE ISTANA\\N{{\\fs160}}{Y}±4.000 KM"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {}
elif EP == "80":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo80.mp3"  # one v4 take, 31,9 s: no cuts (TTS spelling "seribu enam ratus", "Agustus")
    # the dramatic pauses after "Mesir...", "konon,", "menyentuhnya...", "lenyap...", "kota..." and "jasadnya..." are kept
    TIGHT = {"mesir": 1.0, "konon": 1.0, "menyentuhnya": 1.0, "lenyap": 1.0, "kota": 1.0, "jasadnya#2": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    AL = "foto: patung Alexander Agung, Thessaloniki"
    LOW = {"pos": (8, 540, 860)}  # over H2k the titles sit on the glass, under the hand on the wrapped head
    FLASH = "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\1a&H50&\\fad(0,240)\\p1}m 0 0 l 1080 0 1080 1920 0 1920{\\p0}"
    AX = "foto: Aleksandria, Mesir (kini)"
    # Arif's Higgsfield images: H1 (dig in a city park), H2 (the emperor lays a gold wreath and touches the wrapped
    # head), H3 (tunnel), H4 (gold wreath in the pit; its grey band sits under the title), H5 (marble head, chipped nose).
    # skema80.py: H5c (H5 with the wall shadow at the lower left painted out), H2k (H2 cropped on the hand and the
    # wrapped head, no face), H3c (H3 cropped past the torch); skema_lini (timeline 323 SM -> 30 SM -> +-400 M ->
    # 140+ pencarian gagal -> 2026?), skema_penampang (park above, limestone foundations +-10 m down, >=36 m, walls,
    # tunnel to the north), skema_peta (Alexandria coast, Qaitbay, ancient royal quarter, Taman Shallalat dot,
    # "makam raja-raja Ptolemaios (Sema)?", "perkiraan")
    SHOTS = [
        (0, "hilang", "img/2932349.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": AL}),
        ("hilang", "diduga", "img/2710649.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": AL}),
        ("diduga", "dan", "img/1446962.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": AX}),
        ("dan", "mematahkan", "img/955274.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "warm", "tag": "foto: patung Kaisar Augustus, Roma"}),
        ("mematahkan", "kaisar#2", "img/H5c.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi"}),
        ("kaisar#2", "krek", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("krek", "lalu", "img/H2k.jpg", 0, "f", False, {"zoom": "punch", "grade": "base", "tag": "ilustrasi · kisah menurut Cassius Dio"}),
        ("lalu", "berabadabad", "img/1289488.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "aged", "tag": AX}),
        ("berabadabad", "kini", "clips/skema_lini.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kini", "fondasi", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("fondasi", "diduga#2", "clips/skema_penampang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · Kementerian Pariwisata & Purbakala Mesir, 24 Nov 2026"}),
        ("diduga#2", "tempat", "clips/skema_peta.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema (perkiraan)"}),
        ("tempat", "tapi", "img/H4.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("tapi", "follow", "img/H3c.jpg", 0, "f", False, {"zoom": 0.12, "grade": "base", "tag": "ilustrasi"}),
        ("follow", "end", "img/5343320.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": AL}),
    ]
    TITLES = [
        (0, "hilang", f"{WT}MAKAM\\N{{\\fs130}}{Y}ALEXANDER\\NAGUNG"),
        ("hilang", "diduga", f"{WT}HILANG\\N{{\\fs150}}{Y}±1.600\\NTAHUN"),
        ("diduga", "dan", f"{WT}DIDUGA DITEMUKAN\\N{{\\fs150}}{Y}DI MESIR"),
        ("dan", "kaisar", f"{WT}DAN\\N{{\\fs150}}{Y}KONON..."),
        ("kaisar", "mematahkan", f"{WT}KAISAR\\N{{\\fs150}}{Y}ROMAWI"),
        ("mematahkan", "kaisar#2", f"{WT}MEMATAHKAN\\N{{\\fs130}}{Y}HIDUNGNYA?!"),
        ("kaisar#2", "krek", f"{WT}KAISAR\\N{{\\fs140}}{Y}AUGUSTUS\\N{{\\fs70}}{WT}30 SM"),
        ("krek", "krek+0.3", FLASH, {"raw": True}),
        ("krek", "sepotong", f"{{\\fs190}}{Y}KREK!", LOW),
        ("sepotong", "lalu", f"{WT}{{\\fs80}}SEPOTONG HIDUNGNYA\\N{{\\fs150}}{Y}PATAH!", LOW),
        ("lalu", "berabadabad", f"{WT}MAKAMNYA\\N{{\\fs150}}{Y}LENYAP..."),
        ("berabadabad", "tak", f"{WT}BERABAD-ABAD\\N{{\\fs140}}{Y}DICARI"),
        ("tak", "kini", f"{{\\fs150}}{Y}TAK KETEMU"),
        ("kini", "fondasi", f"{WT}KINI, ARKEOLOG\\N{{\\fs140}}{Y}YUNANI"),
        ("fondasi", "di#2", f"{WT}FONDASI\\N{{\\fs150}}{Y}RAKSASA"),
        ("di#2", "diduga#2", f"{WT}DI BAWAH\\N{{\\fs140}}{Y}TAMAN KOTA"),
        ("diduga#2", "tempat", f"{WT}DIDUGA\\N{{\\fs130}}{Y}MAKAM RAJA"),
        ("tempat", "tapi", f"{WT}TEMPAT JASAD\\N{{\\fs130}}{Y}ALEXANDER\\N{{\\fs60}}{WT}dulu disemayamkan (menurut Strabo)"),
        ("tapi", "masih", f"{WT}TAPI\\N{{\\fs150}}{Y}JASADNYA..."),
        ("masih", "follow", f"{WT}MASIH\\N{{\\fs150}}{Y}DI SANA?"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Agustus": "Augustus"}  # TTS spelling; the number is in NUMS
elif EP == "79":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo79.mp3"  # one v4 take, 32,6 s: no cuts (TTS spelling "Fe O Se" for VOC, "empat hari tujuh jam")
    # the dramatic pauses after "VOC...", "jam...", "Kini,", "dugong..." and "disebut..." are kept
    TIGHT = {"se": 1.0, "jam": 1.0, "kini": 1.0, "dugong": 1.0, "disebut": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    DG = "foto: dugong (Laut Merah)"
    # made by skema79.py: skema_jam (Higgsfield H1 dimmed; counter "4 HARI 7 JAM" with an hourglass, fish and shell
    # icons struck out on "menolak makan", the window light fades on "mati"), skema_buku (old paper title card
    # "Poissons, Ecrevisses et Crabes", Amsterdam +-1719, Louis Renard / lukisan Samuel Fallours; a red stamp
    # "DIKARANG?" drops on "dikarang", pill "menurut peneliti (Pietsch)"), skema_kbbi (white dictionary card:
    # du.yung (n), binatang laut yang menyusui, = DUGONG, KBBI)
    SHOTS = [
        (0, "pernah", "img/4821693.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "foto: patung Little Mermaid, Kopenhagen"}),
        ("pernah", "zaman", "img/3424221.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": "foto: pelabuhan Ambon, kini"}),
        ("zaman", "suaranya", "img/7917858.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "foto: replika kapal VOC (Amsterdam)"}),
        ("suaranya", "pelukis", "img/9971558.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.6, "grade": "pop", "tag": "foto: tikus panen"}),
        ("pelukis", "memeliharanya", "img/1869579.jpg", 0, "b", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("memeliharanya", "empat", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("empat", "lukisannya", "clips/skema_jam.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("lukisannya", "bikin", "img/9936659.jpg", 0, "b", False, {"zoom": 0.08, "grade": "warm", "tag": "foto: Amsterdam, kini"}),
        ("bikin", "kini", "img/H2c.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("kini", "mitos", "clips/skema_buku.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("mitos", "dari", "img/10212406.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "foto: dugong"}),
        ("dari", "yang", "img/1305773.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": DG}),
        ("yang", "duyung#3", "clips/skema_kbbi.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("duyung#3", "follow", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": "ilustrasi"}),
        ("follow", "end", "img/5779375.jpg", 0, "b", False, {"zoom": 0.08, "grade": "pop", "tag": "foto: Ternate, Maluku Utara (kini)"}),
    ]
    TITLES = [
        (0, "ditangkap", f"{WT}PUTRI\\N{{\\fs150}}{Y}DUYUNG"),
        ("ditangkap", "zaman", f"{{\\fs120}}{Y}\"DITANGKAP\"\\N{{\\fs92}}{WT}DI MALUKU?!"),
        ("zaman", "dan", f"{WT}ZAMAN\\N{{\\fs170}}{Y}VOC..."),
        ("dan", "suaranya", f"{WT}DAN\\N{{\\fs150}}{Y}KONON..."),
        ("suaranya", "seperti", f"{WT}SUARANYA\\N{{\\fs140}}{Y}MENCICIT"),
        ("seperti", "pelukis", f"{WT}SEPERTI\\N{{\\fs170}}{Y}TIKUS!"),
        ("pelukis", "memeliharanya", f"{WT}PELUKIS\\N{{\\fs170}}{Y}VOC"),
        ("memeliharanya", "ambon", f"{WT}DIPELIHARA DI\\N{{\\fs140}}{Y}BAK AIR"),
        ("ambon", "empat", f"{WT}DI\\N{{\\fs160}}{Y}AMBON"),
        ("empat", "ia", f"{{\\fs150}}{Y}4 HARI\\N7 JAM..."),
        ("ia", "lalu", f"{WT}MENOLAK\\N{{\\fs150}}{Y}MAKAN"),
        ("lalu", "lukisannya", f"{WT}LALU\\N{{\\fs160}}{Y}MATI"),
        ("lukisannya", "bikin", f"{WT}TERBIT DI\\N{{\\fs130}}{Y}AMSTERDAM\\N{{\\fs70}}{WT}±1719"),
        ("bikin", "kini", f"{WT}EROPA\\N{{\\fs140}}{Y}BERDEBAT"),
        ("kini", "dikarang", f"{WT}KINI, PENELITI\\N{{\\fs140}}{Y}MENDUGA..."),
        ("dikarang", "mitos", f"{{\\fs140}}{Y}DIKARANG?!"),
        ("mitos", "diduga", f"{WT}MITOS\\N{{\\fs130}}{Y}PUTRI DUYUNG"),
        ("diduga", "yang", f"{WT}DIDUGA DARI\\N{{\\fs150}}{Y}DUGONG..."),
        ("yang", "duyung#3", f"{WT}YANG DI SINI\\N{{\\fs140}}{Y}DISEBUT..."),
        ("duyung#3", "follow", f"{{\\fs170}}{Y}DUYUNG!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {}  # VOC and "4 hari 7 jam" are in NUMS
elif EP == "78":
    STYLE, LUFS, PAD, TEMPO = 2, -15, 1.0, 1.0  # the v4 take is 28,3 s; prep78.py grows two pauses to 28,8 s; natural speed, CTA held 1 s
    AUDIO = "vo78pad.wav"
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    PV = "foto: Pompeii & Vesuvius, Italia"
    # made by skema78.py: skema_turun (Pixabay 26830, an animated sunlit sea, darkens to black while a depth pill counts
    # 0 -> 6.148 m), h3turun (Arif's Higgsfield H3: the camera slides from Pompeii down to the robot on the trench wall),
    # skema_dalam (cross-section of the trench: the eruption marker at +-6 km on the wall, Challenger Deep 10.935 m,
    # Everest 8.849 m to scale), skema_tekanan (Pixabay 31611 bubbles on black; counter 1x -> 600x, "dibanding di
    # permukaan"), skema_gas (a gas bubble in magma tries to grow, arrows of water pressure push it back; a burst icon
    # is struck out on "meledak"), skema_rekor (two depth bars: rekor lama +-4.000 m Arktik 2008, temuan baru +-6.100 m;
    # bracket "+2 KM"; pill "Frontiers in Earth Science, 23 Nov 2026"), h1gelap (Higgsfield H1, lower wall, the lights
    # fade and a vignette closes in). H1t.jpg = H1 with 25% more dark water on top (skema78.py pad_h1), so the robot
    # sits under the title. The CTA returns to Pompeii.
    SHOTS = [
        (0, "ternyata", "img/2458500.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "warm", "tag": PV}),
        ("ternyata", "enam+0.15", "img/4635882.jpg", 0, "b", False, {"zoom": 0.08, "grade": "warm", "tag": PV}),
        ("enam+0.15", "di#2", "clips/skema_turun.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi"}),
        ("di#2", "padahal", "clips/h3turun.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi"}),
        ("padahal", "tekanan", "clips/skema_dalam.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tekanan", "gas", "clips/skema_tekanan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("gas", "mengembang", "clips/152174.mp4", 3.0, "v", False, {"zoom": "punch", "pos": 0.55, "grade": "pop", "tag": "foto: letusan gunung api di darat (Islandia)"}),
        ("mengembang", "tapi", "clips/skema_gas.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tapi", "menemukan", "img/5537040.jpg", 0, "b", False, {"zoom": 0.08, "grade": "cold", "tag": "foto: kapal riset lain (ilustrasi)"}),
        ("menemukan", "dua", "img/H1t.jpg", 0, "f", False, {"zoom": 0.08, "grade": "base", "tag": "ilustrasi"}),
        ("dua", "dan", "clips/skema_rekor.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema · Frontiers in Earth Science, 23 Nov 2026"}),
        ("dan", "sampai", "img/H2.jpg", 0, "f", False, {"zoom": 0.1, "grade": "base", "tag": "ilustrasi"}),
        ("sampai", "follow", "clips/h1gelap.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi"}),
        ("follow", "ada", "img/2823908.jpg", 0, "b", False, {"zoom": 0.06, "grade": "warm", "tag": PV}),
        ("ada", "end", "img/4053847.jpg", 0, "b", False, {"zoom": 0.08, "grade": "warm", "tag": PV}),
    ]
    TITLES = [
        (0, "ternyata", f"{WT}LETUSAN\\N{{\\fs130}}{Y}ALA POMPEII"),
        ("ternyata", "enam", f"{WT}TERNYATA\\N{{\\fs120}}{Y}DITEMUKAN..."),
        ("enam", "di#2", f"{{\\fs170}}{Y}6 KM\\N{{\\fs92}}{WT}DI BAWAH LAUT"),
        ("di#2", "padahal", f"{WT}PALUNG\\N{{\\fs150}}{Y}MARIANA"),
        ("padahal", "tekanan", f"{WT}PADAHAL\\N{{\\fs150}}{Y}MUSTAHIL?!"),
        ("tekanan", "gas", f"{WT}TEKANAN\\N{{\\fs130}}{Y}AIRNYA"),
        ("gas", "mengembang", f"{WT}GAS\\N{{\\fs140}}{Y}DI MAGMA..."),
        ("mengembang", "jadi", f"{WT}TAK BISA\\N{{\\fs120}}{Y}MENGEMBANG"),
        ("jadi", "tapi", f"{WT}JADI TAK MUNGKIN\\N{{\\fs140}}{Y}MELEDAK"),
        ("tapi", "robot", f"{{\\fs150}}{Y}TAPI..."),
        ("robot", "menemukan", f"{WT}ROBOT\\N{{\\fs140}}{Y}PENYELAM"),
        ("menemukan", "dua", f"{WT}MENEMUKAN\\N{{\\fs110}}{Y}BEKAS ALIRAN\\NPANASNYA"),
        ("dua", "dan", f"{{\\fs150}}{Y}+2 KM\\N{{\\fs80}}{WT}DARI REKOR LAMA!"),
        ("dan", "sampai", f"{WT}SUMBER\\N{{\\fs130}}{Y}LETUSANNYA..."),
        ("sampai", "follow", f"{WT}SAMPAI SEKARANG\\N{{\\fs140}}{Y}BELUM KETEMU"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Pompei": "Pompeii"}  # TTS spelling; the numbers are in NUMS
elif EP == "77":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo77.wav"  # one v4 take, 33,5 s; prep77.py cuts the optional "Peneliti menemukan:" (-> 32,0 s)
    # the dramatic pauses after "monyet Belanda...", "itu?", "badannya..." and "mancung..." are kept
    TIGHT = {"belanda": 1.0, "itu": 1.0, "badannya": 1.0, "mancung": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    LOW = {"pos": (8, 540, 660)}  # under the monkey's head (H1, H2): the title sits on the river / the chest
    BK = "foto: bekantan, Kalimantan"
    # made by skema77.py: skema_penggaris (Pixabay 212825 side view; a yellow ruler grows beside the nose, "10+ cm",
    # a dashed line at the mouth and an arrow "melewati mulut"), skema_makin (three bars rise in turn: HIDUNG, BADAN with
    # "jantan +-20 kg, betina +-separuhnya", BETINA with female icons 1 -> 4; pill "Science Advances, 2018"; shown in two
    # parts around the group photo 10376925), skema_suara (10547221 dimmed; two sound waves: "hidung kecil" thin and
    # high, "hidung besar" wide and low, label "lebih berat")
    SHOTS = [
        (0, "maskot", "img/4738507.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": BK}),
        ("maskot", "dijuluki", "img/3712521.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": BK}),
        ("dijuluki", "garagara", "img/H1c.jpg", 0, "f", False, {"zoom": 0.05, "grade": "warm", "tag": "ilustrasi"}),
        ("garagara", "mirip", "img/6814823.jpg", 0, "f", False, {"zoom": "punch", "grade": "pop", "tag": BK}),
        ("mirip", "hidung#2", "img/7917858.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "foto: replika kapal VOC (Amsterdam)"}),
        ("hidung#2", "menggantung", "img/10547222.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.62, "grade": "pop", "tag": BK}),
        ("menggantung", "buat", "clips/skema_penggaris.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("buat", "makin", "img/6814825.jpg", 0, "f", False, {"zoom": 0.1, "grade": "pop", "tag": BK}),
        ("makin", "makin#2", "img/2422094.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.45, "grade": "pop", "tag": BK}),
        ("makin#2", "dan", "clips/skema_makin.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dan", "betina", "img/10376925.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.3, "grade": "pop", "tag": BK}),
        ("betina", "hidungnya#2", "clips/skema_makin.mp4", 2.667, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("hidungnya#2", "suara", "img/10547221.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.6, "grade": "pop", "tag": BK}),
        ("suara", "jadi", "clips/skema_suara.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("jadi", "makin#4", "img/6814822.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": BK}),
        ("makin#4", "makin#5", "img/2422095.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.42, "grade": "pop", "tag": BK}),
        ("makin#5", "follow", "img/H2c.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("follow", "end", "img/10495663.jpg", 0, "f", False, {"zoom": 0.06, "pos": 0.45, "grade": "morning", "tag": BK}),
    ]
    TITLES = [
        (0, "maskot", f"{{\\fs150}}{Y}BEKANTAN"),
        ("maskot", "dijuluki", f"{WT}MASKOT\\N{{\\fs150}}{Y}DUFAN"),
        ("dijuluki", "garagara", f"{WT}DIJULUKI\\N{{\\fs100}}{Y}\"MONYET BELANDA\"", LOW),
        ("garagara", "mirip", f"{WT}GARA-GARA\\N{{\\fs140}}{Y}HIDUNGNYA"),
        ("mirip", "zaman", f"{WT}MIRIP\\N{{\\fs120}}{Y}ORANG BELANDA"),
        ("zaman", "hidung#2", f"{WT}ZAMAN\\N{{\\fs120}}{Y}PENJAJAHAN!"),
        ("hidung#2", "sepuluh", f"{WT}HIDUNG\\N{{\\fs130}}{Y}JANTANNYA"),
        ("sepuluh", "menggantung", f"{WT}LEBIH DARI\\N{{\\fs170}}{Y}10 CM"),
        ("menggantung", "buat", f"{WT}MENGGANTUNG\\N{{\\fs110}}{Y}MELEWATI MULUT"),
        ("buat", "makin", f"{{\\fs150}}{Y}BUAT APA?!"),
        ("makin", "makin#2", f"{WT}MAKIN BESAR\\N{{\\fs140}}{Y}HIDUNGNYA"),
        ("makin#2", "dan", f"{WT}MAKIN BESAR\\N{{\\fs140}}{Y}BADANNYA"),
        ("dan", "hidungnya#2", f"{WT}MAKIN BANYAK\\N{{\\fs150}}{Y}BETINA"),
        ("hidungnya#2", "suara", f"{WT}HIDUNGNYA\\N{{\\fs140}}{Y}BIKIN..."),
        ("suara", "saat", f"{WT}SUARA\\N{{\\fs130}}{Y}LEBIH BERAT"),
        ("saat", "jadi", f"{WT}SAAT\\N{{\\fs150}}{Y}MERAYU"),
        ("jadi", "makin#4", f"{WT}JADI BUAT\\N{{\\fs140}}{Y}BEKANTAN..."),
        ("makin#4", "makin#5", f"{WT}MAKIN\\N{{\\fs140}}{Y}\"MANCUNG\"..."),
        ("makin#5", "follow", f"{WT}MAKIN\\N{{\\fs180}}{Y}LAKU!", LOW),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {}  # "sepuluh senti" is in NUMS
elif EP == "76":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo76.wav"  # one v4 take, 33,9 s; prep76.py cuts "orang kaya zaman Romawi." and "lagi" (-> 31,7 s)
    # the dramatic pauses after "Romawi...", "hilang..." and "biara..." are kept; "Amandinus." now ends a sentence;
    # "belas" keeps its pause whole: its "s" hisses at 7 kHz down to -45 dB (19,60-19,80 s in the raw take)
    TIGHT = {"romawi": 1.0, "hilang": 1.0, "biara": 1.0, "amandinus": 0.4, "belas": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    WA = "foto: Westminster Abbey, London"
    LAIN = "foto: sarkofagus Romawi lain (bukan peti Westminster)"
    # made by skema76.py: skema_numpang (outline of a stone coffin, the name VALERIUS AMANDINUS struck through, "???"
    # pops in, yellow stamp NUMPANG), skema_prasasti (cream stone card: the translated inscription, orang kaya Romawi,
    # abad ke-4 M), skema_karbon (year counter rolls up to 987-1052 M, "uji karbon (radiokarbon)"; then a timeline
    # +-300-400 M peti dibuat -> 987-1052 M dikubur, bracket "+-600-700 TAHUN"), skema_tulang (line-drawn body, no
    # bones or skull: an orange dot pulses at the big toe "asam urat? (kemungkinan)", small dots "radang sendi")
    SHOTS = [
        (0, "gereja", "img/3273830.jpg", 0, "f", False, {"zoom": 0.08, "grade": "pop", "tag": WA}),
        ("gereja", "ternyata", "img/21646.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.62, "grade": "pop", "tag": WA}),
        ("ternyata", "tapi", "img/3610252.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": LAIN}),
        ("tapi", "tulisannya", "clips/skema_numpang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tulisannya", "valérius", "img/2835957.jpg", 0, "f", False, {"zoom": 0.08, "pos": 0.3, "grade": "warm", "tag": LAIN}),
        ("valérius", "kerangkanya", "clips/skema_prasasti.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("kerangkanya", "sampai", "img/1123795.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "cold", "tag": WA}),
        ("sampai", "uji", "img/H1.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("uji", "setelah", "clips/skema_karbon.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("setelah", "diduga", "img/H3.jpg", 0, "f", False, {"zoom": "punch", "grade": "warm", "tag": "ilustrasi"}),
        ("diduga", "yang#2", "img/H2.jpg", 0, "f", False, {"zoom": 0.08, "grade": "warm", "tag": "ilustrasi"}),
        ("yang#2", "follow", "clips/skema_tulang.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "img/2666.jpg", 0, "f", False, {"zoom": 0.06, "pos": 0.5, "grade": "pop", "tag": WA}),
    ]
    TITLES = [
        (0, "gereja", f"{WT}WESTMINSTER\\N{{\\fs140}}{Y}ABBEY"),
        ("gereja", "ternyata", f"{WT}GEREJA PENOBATAN\\N{{\\fs130}}{Y}RAJA INGGRIS"),
        ("ternyata", "peti", f"{WT}TERNYATA\\N{{\\fs130}}{Y}MENYIMPAN..."),
        ("peti", "tapi", f"{WT}PETI MATI\\N{{\\fs150}}{Y}ROMAWI"),
        ("tapi", "tulisannya", f"{WT}ISINYA ORANG LAIN\\N{{\\fs130}}{Y}\"NUMPANG\"?!"),
        ("tulisannya", "kerangkanya", f"{WT}TULISANNYA\\N{{\\fs130}}{Y}UNTUK..."),
        ("kerangkanya", "sampai", f"{WT}KERANGKANYA\\N{{\\fs120}}{Y}DIKIRA HILANG"),
        ("sampai", "dua", f"{WT}SAMPAI TUTUPNYA\\N{{\\fs140}}{Y}DIBUKA..."),
        ("dua", "uji", f"{WT}TAHUN 2016:\\N{{\\fs140}}{Y}MASIH ADA!"),
        ("uji", "dia", f"{WT}UJI KARBON\\N{{\\fs120}}{Y}MEMBUKTIKAN..."),
        ("dia", "ratusan", f"{WT}WAFAT SEKITAR\\N{{\\fs130}}{Y}TAHUN 1000"),
        ("ratusan", "setelah", f"{WT}RATUSAN\\N{{\\fs150}}{Y}TAHUN..."),
        ("setelah", "diduga", f"{WT}SETELAH PETINYA\\N{{\\fs150}}{Y}DIBUAT!"),
        ("diduga", "kepala", f"{{\\fs150}}{Y}DIDUGA..."),
        ("kepala", "yang#2", f"{WT}KEPALA\\N{{\\fs150}}{Y}BIARA..."),
        ("yang#2", "asam", f"{WT}YANG\\N{{\\fs120}}{Y}KEMUNGKINAN..."),
        ("asam", "follow", f"{WT}KENA\\N{{\\fs140}}{Y}ASAM URAT!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Ebi,": "Abbey,", "Valérius": "Valerius"}  # TTS spellings; the numbers are in NUMS
elif EP == "75":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo75.mp3"  # one v4 take, 31,2 s: no cuts (TTS spelling "Ouk", "Mainkraf"; re-transcribed: Java, Oak, Minecraft)
    # the dramatic pauses after "kamu...", "dunia...", "Ouk..." and "kopi..." are kept
    TIGHT = {"kamu": 1.0, "dunia": 1.0, "ouk": 1.0, "kopi": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema75.py: skema_jawa (JAVA = JAWA: the V and W light up, pill "Java = nama Inggris Pulau Jawa"), skema_oak
    # (Pixabay 2018822 oak tree with a slow push; on "Ouk" a name card "OAK" pops up, on "ditolak" a red stamp DITOLAK
    # slams onto it; the first part with no card runs as the photo), skema_kamus (dictionary-style card, no logo:
    # Merriam-Webster, java = kopi, from Java, Indonesia), skema_minecraft (text card, no logo and no blocks: MINECRAFT,
    # game terlaris sepanjang masa, versi asli dibuat dengan bahasa JAVA)
    SHOTS = [
        (0, "kamu", "clips/90.mp4", 0.5, "v", False, {"zoom": 0.05, "pos": 0.18}),
        ("kamu", "bahasa", "clips/4733.mp4", 2.0, "v", False, {"zoom": 0.08, "pos": 0.25, "grade": "cold"}),
        ("bahasa", "namanya", "clips/37660.mp4", 1.0, "v", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "foto: Gunung Batok, Bromo (Jawa Timur)"}),
        ("namanya", "bahasa#2", "clips/skema_jawa.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("bahasa#2", "dan", "clips/348042.mp4", 1.0, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "cold"}),
        ("dan", "nama", "clips/140897.mp4", 2.0, "v", False, {"zoom": 0.08, "pos": 0.5, "grade": "warm"}),
        ("nama", "ouk", "clips/skema_oak.mp4", 0, "v", False, {"zoom": 0.0, "grade": "pop", "tag": "foto: pohon ek"}),
        ("ouk", "sambil", "clips/skema_oak.mp4", 1.033, "v", False, {"zoom": 0.0, "grade": "pop", "tag": "skema"}),
        ("sambil", "java#2", "img/H1.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("java#2", "amerika", "clips/3158.mp4", 3.0, "v", False, {"zoom": 0.08, "pos": 0.58, "grade": "warm"}),
        ("amerika", "dari", "clips/skema_kamus.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dari", "bahkan", "img/3408135.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.62, "grade": "warm", "tag": "foto: kopi Indonesia"}),
        ("bahkan", "game", "clips/44224.mp4", 1.0, "v", False, {"zoom": 0.08, "pos": 0.4, "tag": "ilustrasi"}),
        ("game", "follow", "clips/skema_minecraft.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "clips/80138.mp4", 5.0, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "warm", "tag": "foto: biji kopi"}),
    ]
    TITLES = [
        (0, "ternyata", f"{WT}APLIKASI DI\\N{{\\fs140}}{Y}HP ANDROID"),
        ("ternyata", "bahasa", f"{WT}TERNYATA\\N{{\\fs110}}{Y}DITULIS PAKAI..."),
        ("bahasa", "namanya", f"{WT}\"BAHASA\\N{{\\fs150}}{Y}JAWA\"?!"),
        ("namanya", "bahasa#2", f"{{\\fs120}}{WT}NAMANYA..."),
        ("bahasa#2", "dan", f"{WT}BAHASA PEMROGRAMAN\\N{{\\fs110}}{Y}TERKENAL DUNIA"),
        ("dan", "nama", f"{WT}NAMANYA\\N{{\\fs110}}{Y}BUKAN KEBETULAN"),
        ("nama", "tapi", f"{WT}NAMA AWALNYA\\N{{\\fs150}}{Y}\"OAK\""),
        ("tapi", "karena", f"{WT}DITOLAK\\N{{\\fs130}}{Y}PENGACARA!"),
        ("karena", "sambil", f"{WT}SUDAH DIPAKAI\\N{{\\fs110}}{Y}PERUSAHAAN LAIN"),
        ("sambil", "timnya", f"{WT}SAMBIL\\N{{\\fs150}}{Y}NGOPI..."),
        ("timnya", "sebutan", f"{WT}TIMNYA MEMILIH\\N{{\\fs160}}{Y}\"JAVA\""),
        ("sebutan", "dari", f"{WT}SEBUTAN AMERIKA\\N{{\\fs120}}{Y}UNTUK KOPI"),
        ("dari", "bahkan", f"{WT}DARI\\N{{\\fs140}}{Y}PULAU JAWA!"),
        ("bahkan", "game", f"{WT}BAHKAN\\N{{\\fs140}}{Y}MINECRAFT"),
        ("game", "lahir", f"{WT}GAME TERLARIS\\N{{\\fs110}}{Y}SEPANJANG MASA"),
        ("lahir", "follow", f"{WT}LAHIR DARI\\N{{\\fs150}}{Y}JAVA!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"\"Ouk\"...": "\"Oak\"...", "Mainkraf,": "Minecraft,"}
elif EP == "74":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo74.mp3"  # one v4 take, 31,7 s: no cuts ("Nature" spelled Neicer for TTS)
    # the dramatic pauses after the second "tahun...", "lain..." and "benua..." are kept
    TIGHT = {"tahun#2": 1.0, "lain": 1.0, "benua": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema74.py: skema_garis (Pixabay 7924473, right side: a glowing yellow line is drawn along the base of the
    # Tapeats cliff over the dark inner-gorge rock, pill "THE GREAT UNCONFORMITY"; position approximate; the first part
    # with no line runs as the photo), skema_kontak (Higgsfield H1 close-up, the contact glows, pill "1,7 MILIAR TAHUN" on
    # the dark rock), skema_buku (a book of Earth's history: bottom block 1,7 MILIAR, top block 500 JUTA, the pages
    # between are torn out and fly away, "±1,2 MILIAR TAHUN HILANG"), skema_kartu (journal-style card, no logo: Nature,
    # Nov 2026, Univ. of Wollongong), skema_mantel (cross-section: red mantle arrows push the crust up into a dome),
    # skema_kikis (the dome's upper layers wash away grain by grain until it is flat)
    SHOTS = [
        (0, "ada", "img/4397689.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "warm", "tag": "foto: Grand Canyon"}),
        ("ada", "yang", "clips/380.mp4", 1.0, "v", False, {"zoom": 0.06, "pos": 0.3, "grade": "warm", "tag": "foto: Grand Canyon"}),
        ("yang", "lebih", "clips/skema_garis.mp4", 0, "v", False, {"zoom": 0.0, "grade": "warm", "tag": "foto: Grand Canyon"}),
        ("lebih", "di#2", "clips/skema_garis.mp4", 0.533, "v", False, {"zoom": 0.0, "grade": "warm", "tag": "skema"}),
        ("di#2", "di#3", "clips/skema_kontak.mp4", 0, "v", False, {"zoom": 0.0, "grade": "warm", "tag": "ilustrasi"}),
        ("di#3", "siapa", "clips/skema_buku.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("siapa", "tersangka", "clips/381.mp4", 2.0, "v", False, {"zoom": 0.08, "pos": 0.55, "tag": "foto: Grand Canyon"}),
        ("tersangka", "saat", "clips/364730.mp4", 5.0, "v", False, {"zoom": 0.06, "pos": 0.42, "grade": "cold", "tag": "foto: gletser Aletsch (Swiss)"}),
        ("saat", "tapi", "img/H2.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "tag": "ilustrasi"}),
        ("tapi", "dalang", "clips/skema_kartu.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("dalang", "panasnya", "clips/219833.mp4", 3.0, "v", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "foto: lava (Islandia)"}),
        ("panasnya", "lalu", "clips/skema_mantel.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("lalu", "mengikisnya", "img/H3.jpg", 0, "f", False, {"zoom": 0.12, "pos": 0.5, "tag": "ilustrasi"}),
        ("mengikisnya", "follow", "clips/skema_kikis.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "img/1083745.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.55, "grade": "warm", "tag": "foto: Grand Canyon"}),
    ]
    TITLES = [
        (0, "ada", f"{{\\fs150}}{Y}GRAND\\N{{\\fs150}}CANYON"),
        ("ada", "lebih", f"{WT}ADA GARIS BATU\\N{{\\fs110}}{Y}YANG MENELAN..."),
        ("lebih", "di#2", f"{WT}LEBIH DARI\\N{{\\fs120}}{Y}1 MILIAR TAHUN\\N{{\\fs120}}HILANG?!"),
        ("di#2", "di#3", f"{WT}BATU DI BAWAH\\N{{\\fs110}}{Y}1,7 MILIAR TAHUN"),
        ("di#3", "siapa", f"{WT}BATU DI ATAS\\N{{\\fs110}}{Y}±500 JUTA TAHUN"),
        ("siapa", "tersangka", f"{WT}SIAPA\\N{{\\fs140}}{Y}PELAKUNYA?"),
        ("tersangka", "saat", f"{WT}TERSANGKA:\\N{{\\fs150}}{Y}GLETSER"),
        ("saat", "tapi", f"{WT}BUMI\\N{{\\fs130}}{Y}BOLA SALJU"),
        ("tapi", "dalang", f"{WT}STUDI TERBARU\\N{{\\fs110}}{Y}JURNAL NATURE"),
        ("dalang", "perut", f"{{\\fs120}}{WT}DALANGNYA..."),
        ("perut", "panasnya", f"{WT}PERUT\\N{{\\fs160}}{Y}BUMI!"),
        ("panasnya", "lalu", f"{WT}PANASNYA\\N{{\\fs100}}{Y}MENGANGKAT BENUA"),
        ("lalu", "mengikisnya", f"{WT}LALU HUJAN\\N{{\\fs120}}{Y}DAN ANGIN..."),
        ("mengikisnya", "follow", f"{WT}TERKIKIS\\N{{\\fs150}}{Y}HABIS!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"Neicer": "Nature"}
elif EP == "73":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo73.mp3"  # one v4 take, 31,0 s: no cuts
    # the dramatic pauses after "kita...", "Solo...", "Cina..." and the whispered "Jadi..." are kept
    TIGHT = {"kita": 1.0, "solo": 1.0, "cina": 1.0, "jadi": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema73.py: skema_dunia (world map: Homo erectus sites light up from Africa to Georgia, China and Java, then
    # go dark one by one until only Java glows), skema_jawa (Java from Natural Earth, the Bengawan Solo drawn from Wonogiri
    # to Gresik, pin "NGANDONG, BLORA"), skema_fosil (Higgsfield H2 with 12 skull-cap icons and "digali 1931-1933"),
    # skema_nature (journal-style card, no logo: Nature, 18 Nov 2026, Baxian & Naxian caves, Guangxi, 324-184 ribu tahun)
    SHOTS = [
        (0, "manusia", "img/2242425.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.47, "grade": "warm", "tag": "foto: replika tengkorak Homo erectus (museum)"}),
        ("manusia", "ternyata", "clips/76775.mp4", 0.2, "v", False, {"zoom": 0.06, "pos": 0.5, "grade": "sepia"}),
        ("ternyata", "setelah", "clips/skema_dunia.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("setelah", "bengawan", "img/H1.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("bengawan", "seratus", "clips/skema_jawa.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("seratus", "ilmuwan", "clips/skema_fosil.mp4", 0, "v", False, {"zoom": 0.0, "tag": "ilustrasi"}),
        ("ilmuwan", "tapi", "img/4350845.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.55, "grade": "dim", "tag": "foto: hutan hujan Jawa (G. Salak)"}),
        ("tapi", "menemukan", "clips/skema_nature.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("menemukan", "justru", "clips/206371.mp4", 2.0, "v", False, {"zoom": 0.08, "pos": 0.5, "grade": "pop", "tag": "foto: karst Yangshuo, Guangxi"}),  # 207393 is hazy grey
        ("justru", "jadi", "img/4350845.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.78, "grade": "pop", "tag": "foto: hutan hujan Jawa (G. Salak)"}),
        ("jadi", "follow", "img/H3.jpg", 0, "f", False, {"zoom": 0.12, "pos": 0.5, "grade": "cold", "tag": "ilustrasi"}),
        ("follow", "end", "img/2242425.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.47, "grade": "warm", "tag": "foto: replika tengkorak Homo erectus (museum)"}),
    ]
    TITLES = [
        (0, "manusia", f"{{\\fs150}}{Y}HOMO\\N{{\\fs150}}ERECTUS"),
        ("manusia", "ternyata", f"{WT}MANUSIA PURBA\\N{{\\fs100}}{Y}DI BUKU SEJARAH"),
        ("ternyata", "setelah", f"{WT}TERAKHIR DI DUNIA:\\N{{\\fs130}}{Y}INDONESIA?!"),
        ("setelah", "yang", f"{WT}HAMPIR\\N{{\\fs150}}{Y}2 JUTA TAHUN"),
        ("yang", "bengawan", f"{WT}YANG TERAKHIR\\N{{\\fs120}}{Y}HIDUP DI..."),
        ("bengawan", "seratus", f"{WT}TEPI\\N{{\\fs120}}{Y}BENGAWAN SOLO"),
        ("seratus", "ilmuwan", f"{WT}±110 RIBU\\N{{\\fs130}}{Y}TAHUN LALU"),
        ("ilmuwan", "hutan", f"{{\\fs120}}{WT}ILMUWAN MENDUGA..."),
        ("hutan", "tapi", f"{WT}DIMUSNAHKAN\\N{{\\fs130}}{Y}HUTAN HUJAN?"),
        ("tapi", "menemukan", f"{WT}STUDI BARU\\N{{\\fs140}}{Y}NATURE"),
        ("menemukan", "justru", f"{WT}HOMO ERECTUS\\N{{\\fs130}}{Y}DI CHINA"),
        ("justru", "jadi", f"{WT}JUSTRU BETAH\\N{{\\fs110}}{Y}DI HUTAN HUJAN!"),
        ("jadi", "follow", f"{{\\fs150}}{Y}MISTERI..."),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {"erektus,": "erectus,", "erektus": "erectus", "Neicer": "Nature", "Cina...": "China..."}
elif EP == "72":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo72.mp3"  # one v4 take, 30,1 s: no cuts
    # the dramatic pauses after "babun...", the first "kilo...", "Masalahnya..." and "tahun..." are kept
    TIGHT = {"babun": 1.0, "kilo": 1.0, "masalahnya": 1.0, "tahun": 1.0}
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema72.py: skema_tbabun (line drawing of a baboon skull, two red marks pulse at the holes), skema_timbangan
    # (seesaw: baboon 26 KG vs eagle +-4 KG, tips to the baboon), skema_batas (bar chart: old limit 13 KG, the 26 KG bar
    # rises past it and the limit is struck through), skema_taung (child hominin skull outline and info card), skema_mata
    # (the same skull closer, red ring and scratch marks at the eye socket)
    SHOTS = [
        (0, "ilmuwan", "img/5317409.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "warm", "tag": "foto: Gurun Sahara (Aljazair)"}),
        ("ilmuwan", "babun+0.1", "clips/174260.mp4", 0.5, "v", False, {"zoom": 0.08, "pos": 0.38, "tag": "foto: babun (bukan dari studi)"}),
        ("babun+0.1", "cakar", "clips/skema_tbabun.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("cakar", "babunnya", "clips/143823.mp4", 1.0, "v", False, {"zoom": "punch", "pos": 0.42, "grade": "pop", "tag": "foto: elang stepa"}),
        ("babunnya", "elangnya", "img/7235681.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "foto: babun zaitun"}),
        ("elangnya", "empat", "clips/179583.mp4", 0.5, "v", False, {"zoom": 0.08, "pos": 0.62, "grade": "pop", "tag": "foto: elang ekor-baji"}),
        ("empat", "padahal", "clips/skema_timbangan.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("padahal", "primata", "img/H1.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("primata", "masalahnya", "clips/skema_batas.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("masalahnya", "seukuran", "img/414543.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.42, "grade": "dim", "tag": "foto: museum"}),
        ("seukuran", "bahkan", "img/H2.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.5, "grade": "warm", "tag": "ilustrasi"}),
        ("bahkan", "punya", "clips/skema_taung.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("punya", "rongga", "clips/748.mp4", 16.9, "v", False, {"zoom": "punch", "pos": 0.62, "grade": "pop", "tag": "foto: elang botak"}),
        ("rongga", "follow", "clips/skema_mata.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("follow", "end", "img/2796916.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.5, "grade": "warm", "tag": "foto: Tassili, Sahara (Aljazair)"}),
    ]
    TITLES = [
        (0, "ilmuwan", f"{WT}DI GURUN\\N{{\\fs150}}{Y}SAHARA..."),
        ("ilmuwan", "berlubang", f"{WT}TENGKORAK\\N{{\\fs140}}{Y}BABUN"),
        ("berlubang", "babunnya", f"{WT}BEKAS\\N{{\\fs120}}{Y}CAKAR ELANG?!"),
        ("babunnya", "elangnya", f"{WT}BABUN\\N{{\\fs170}}{Y}26 KG"),
        ("elangnya", "padahal", f"{WT}ELANG\\N{{\\fs170}}{Y}±4 KG"),
        ("padahal", "masalahnya", f"{WT}DULU DIKIRA\\N{{\\fs120}}{Y}MAKS 13 KG"),
        ("masalahnya", "nenek", f"{{\\fs120}}{WT}MASALAHNYA..."),
        ("nenek", "seukuran", f"{WT}NENEK MOYANG\\N{{\\fs120}}{Y}MANUSIA"),
        ("seukuran", "bahkan", f"{WT}SEUKURAN\\N{{\\fs140}}{Y}BABUN!"),
        ("bahkan", "punya", f"{WT}TENGKORAK\\N{{\\fs130}}{Y}ANAK TAUNG"),
        ("punya", "follow", f"{WT}BEKAS CAKAR\\N{{\\fs110}}{Y}DI RONGGA MATA!"),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {}  # the numbers are in NUMS
elif EP == "69":
    STYLE, LUFS, PAD, TARGET = 2, -15, 0.6, 30.0
    AUDIO = "vo69.wav"  # one v4 take, 34,7 s; prep69.py cuts the optional "sampai" and "Dan" (33,8 s)
    # the dramatic pauses after "tembok...", "dilipat..." and "ukirannya..." are kept
    TIGHT = {"tembok": 1.0, "dilipat": 1.0, "ukirannya": 1.0, "berukir": 0.3, "polisi": 0.3, "kuno": 0.3, "sentimeter": 0.3,
             "muat": 0.3, "kandungan": 0.3, "manusia": 0.3, "jahat": 0.3}  # sentence pauses 0,30 s (default 0,36) to keep the tempo near 1,08
    Y, WT = "{\\c&H00E1FF&}", "{\\c&HFFFFFF&}"
    # made by skema69.py: skema_peti (a carved brown stone chest rises from the soil and cracks in two), skema_sarko (the
    # same chest, labels "diduga kuat sarkofagus" and +-125 x 90 x 60 cm), skema_ukuran (125 cm ruler next to a 165 cm adult
    # silhouette that does not fit, "?"), skema_lipat (cross-section, a soft line figure folds into a foetal position),
    # skema_wajah (dark, a torch beam sweeps the side and a mask-like face carving lights up)
    SHOTS = [
        (0, "gali", "img/8788501.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.5, "grade": "pop", "tag": "Karangasem, Bali"}),
        ("gali", "malah", "img/1459416.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.38, "grade": "pop", "tag": "Karangasem, Bali"}),
        ("malah", "peti#1", "img/7875726.jpg", 0, "f", False, {"zoom": "punch", "pos": 0.82, "grade": "warm", "tag": "ilustrasi"}),
        ("peti#1", "lokasinya", "clips/skema_peti.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("lokasinya", "diduga", "img/3953745.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.42, "grade": "cold", "tag": "ilustrasi"}),
        ("diduga", "tapi", "clips/skema_sarko.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("tapi", "di#2", "clips/skema_ukuran.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("di#2", "ukirannya", "clips/skema_lipat.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("ukirannya", "konon", "clips/skema_wajah.mp4", 0, "v", False, {"zoom": 0.0, "tag": "skema"}),
        ("konon", "follow", "img/4550161.jpg", 0, "f", False, {"zoom": 0.1, "pos": 0.36, "grade": "dim", "tag": "ilustrasi: arca batu Bali"}),
        ("follow", "end", "img/211559.jpg", 0, "f", False, {"zoom": "pull", "pos": 0.45, "grade": "morning", "tag": "foto: Gunung Agung, Karangasem"}),
    ]
    TITLES = [
        (0, "gali", f"{WT}TUKANG BANGUNAN\\N{{\\fs140}}{Y}DI BALI..."),
        ("gali", "malah", f"{WT}GALI TANAH\\N{{\\fs120}}{Y}UNTUK TEMBOK"),
        ("malah", "lokasinya", f"{WT}MALAH MENEMUKAN\\N{{\\fs110}}{Y}PETI BATU\\NBERUKIR!"),
        ("lokasinya", "diduga", f"{{\\fs130}}{Y}GARIS\\NPOLISI"),
        ("diduga", "peti#2", f"{WT}DIDUGA\\N{{\\fs120}}{Y}SARKOFAGUS"),
        ("peti#2", "tapi", f"{WT}PETI MATI\\N{{\\fs120}}{Y}BATU KUNO"),
        ("tapi", "kok", f"{WT}PANJANG CUMA\\N{{\\fs150}}{Y}±125 CM"),
        ("kok", "di#2", f"{{\\fs130}}{Y}KOK BISA\\NMUAT?"),
        ("di#2", "seperti", f"{WT}JENAZAH\\N{{\\fs140}}{Y}DILIPAT..."),
        ("seperti", "ukirannya", f"{WT}SEPERTI BAYI\\N{{\\fs100}}{Y}DALAM KANDUNGAN"),
        ("ukirannya", "ternyata", f"{{\\fs120}}{WT}UKIRANNYA..."),
        ("ternyata", "konon", f"{WT}MIRIP\\N{{\\fs120}}{Y}WAJAH MANUSIA!"),
        ("konon", "follow", f"{WT}KONON\\N{{\\fs110}}{Y}MENJAGA ARWAH\\N{{\\fs80}}{WT}DARI ROH JAHAT"),
        ("menjaga", "follow", "tafsiran peneliti untuk sarkofagus Bali", {"style": "Label", "pos": (5, 540, 1120)}),
        ("follow", "end", f"{{\\fs130}}{Y}FOLLOW\\N{{\\fs58}}{WT}@titikheran"),
    ]
    FIX = {}  # "seratus dua puluh lima" is in NUMS
else:
    TEMPO = 1.10
    AUDIO = "vo06.mp3"
    SHOTS = [
        (0.0, 2.2, "clips/254367.mp4", 0, "v", False),
        (2.2, 5.2, "clips/311626.mp4", 9, "v", True),
        (5.2, 9.7, "clips/373489.mp4", 3, "v", True),
        (9.7, 13.1, "clips/2150.mp4", 4, "v", False),
        (13.1, 19.0, "clips/173799.mp4", 5, "v", False),
        (19.0, 25.6, "clips/22619.mp4", 3, "v", False),
        (25.6, 27.9, "img/9528384.jpg", 0, "i", True),
        (27.9, 29.6, "clips/269567.mp4", 10, "v", False),
        (29.6, 33.2, "img/6620258.jpg", 0, "i", False),
    ]
    TITLES = [
        (0.0, 5.2, "DANAU TOBA =\\NBEKAS LETUSAN?"),
        (5.2, 9.7, "74.000\\NTAHUN LALU"),
        (9.7, 13.1, "ABU SAMPAI\\NINDIA & AFRIKA"),
        (13.1, 19.0, "HAMPIR PUNAH?"),
        (19.0, 25.6, "2018 · AFRIKA SELATAN\\N{\\fs54}Jurnal Nature"),
        (25.6, 27.9, "ALAT BATU MANUSIA"),
        (27.9, 29.6, "MANUSIA BERTAHAN"),
        (29.6, 33.2, "KAMU BARU TAHU?"),
    ]
    FIX = {}

words = [w for w in json.load(open(f"w{EP}.json"))["words"] if w["type"] == "word"]
os.makedirs(f"seg{EP}", exist_ok=True)

def drop_tags(words, audio):
    """Eleven v4 audio tags ([pause], [short pause], [curious] ...) come back from Scribe as words with a sliver of time,
    often taken from the start of the next word: drop them and start that word where the voice does."""
    import numpy as np
    x = np.frombuffer(subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", "44100", "-f", "f32le", "-"]), np.float32)
    n = len(x) // 441
    act = 20 * np.log10(np.sqrt((x[:n * 441].reshape(n, 441) ** 2).mean(1)) + 1e-9) > -40  # 10 ms frames
    out, tag0 = [], None
    for w in words:
        if w["text"].startswith("[") or w["text"].endswith("]"):
            tag0 = w["start"] if tag0 is None else tag0
            continue
        if tag0 is not None:
            on = np.flatnonzero(act[int(tag0 * 100):]) if int(tag0 * 100) < n else []
            if len(on):
                w["start"] = min(w["start"], max(tag0, (int(tag0 * 100) + on[0]) / 100))
            tag0 = None
        out.append(w)
    return out
if any(w["text"].startswith("[") for w in words):
    words = drop_tags(words, AUDIO)

def norm(t):
    return re.sub(r"\W", "", t.lower())

def word_index(name):
    """'danau#2' -> index of the 2nd word reading 'danau' (case and punctuation ignored)"""
    base, _, k = name.partition("#")
    hits = [i for i, w in enumerate(words) if norm(w["text"]) == norm(base)]
    if len(hits) < int(k or 1):
        raise SystemExit(f"anchor not found: {name}")
    return hits[int(k or 1) - 1]

def tighten(audio, keep):
    """Shorten long VO pauses (breaths included) to a natural length; shift the word times to match."""
    import numpy as np, wave
    sr, hang = 44100, 6  # 10 ms frames; speech keeps 60 ms of air on each side
    x = np.frombuffer(subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"]), np.float32)
    n = len(x) // 441
    db = 20 * np.log10(np.sqrt((x[:n * 441].reshape(n, 441) ** 2).mean(1)) + 1e-9)
    act, loud = db > -40, db > -26

    def runs(a, v):
        edges = np.flatnonzero(np.diff(np.r_[False, a == v, False].astype(int)))
        return list(zip(edges[::2], edges[1::2]))
    for s, e in runs(act, True):  # a short quiet sound away from any word is a breath, not speech
        if e - s < 15 and not loud[max(0, s - 10):e + 10].any():
            act[s:e] = False
    sp = act.copy()
    for s, e in runs(act, True):
        sp[max(0, s - hang):e + hang] = True
    want_at = {word_index(k): v for k, v in keep.items()}
    cuts = []
    for s, e in runs(sp, False):
        t0, t1 = s / 100, e / 100
        prev = [i for i, w in enumerate(words) if w["start"] <= t0]
        if not prev or e >= n or e - s < 8:
            continue
        i = prev[-1]
        quiet0, quiet1 = t0 - hang / 100, t1 + hang / 100  # where the voice really stops and starts again
        if t1 < words[i]["end"] - 0.03:  # a stretched stop inside a word
            want = want_at.get(i, 0.10)
        else:  # a pause between words: stay clear of the span Scribe heard as each word
            if i not in want_at:  # a word with its own length: Scribe's end can run into the pause (#26), so trust the level
                t0 = max(t0, words[i]["end"] + 0.05)
            if i + 1 < len(words):
                t1 = min(t1, words[i + 1]["start"] - 0.04)
            end = words[i]["text"][-1]
            want = want_at.get(i, 0.36 if end in ".?!" else 0.24 if end in ",;:" else 0.16)
        k = max(0.0, want - (t0 - quiet0) - (quiet1 - t1))
        if t1 - t0 > k + 0.03:
            cuts.append((t0 + 0.6 * k, t1 - 0.4 * k))
    if sys.argv[2:] == ["plan"]:  # where the cuts fall, so a whispered word cut in half shows up before the render
        for c0, c1 in cuts:
            i = [k for k, w in enumerate(words) if w["start"] <= c0][-1]
            print(f"  cut {c0:6.2f}-{c1:6.2f} ({c1 - c0:.2f}s) after \"{words[i]['text']}\"")
    xf = 441  # 10 ms crossfade at each joint
    ramp = np.linspace(0, 1, xf, dtype=np.float32)
    y, last = None, 0
    for c0, c1 in cuts + [(len(x) / sr, None)]:
        p = x[last:int(c0 * sr)]
        y = p if y is None else np.concatenate([y[:-xf], y[-xf:] * (1 - ramp) + p[:xf] * ramp, p[xf:]])
        last = int(c1 * sr) if c1 else 0

    def shift(t):
        d = 0.0
        for c0, c1 in cuts:
            d += c1 - c0 + xf / sr if t >= c1 else max(0.0, t - c0)
        return t - d
    for w in words:
        w["start"], w["end"] = shift(w["start"]), shift(w["end"])
    out = f"seg{EP}/vo_tight.wav"
    with wave.open(out, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    print(f"VO pauses tightened at {len(cuts)} spots: {len(x) / sr:.2f}s -> {len(y) / sr:.2f}s")
    return out

if TIGHT is not None:
    AUDIO = tighten(AUDIO, TIGHT)
AUD_LEN = float(subprocess.check_output(
    ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", AUDIO]).decode())
if TARGET:  # the tempo that lands the video on TARGET seconds
    TEMPO = round(min(max(AUD_LEN / (TARGET - PAD), 1.0), 1.2), 3)
OUT_LEN = AUD_LEN / TEMPO + PAD
NF = round(OUT_LEN * FPS)

def at(a, lead=0.0):
    """shot/title time (seconds or word anchor) -> seconds in the output video"""
    if a == "end":
        return OUT_LEN
    if isinstance(a, str):
        m = re.fullmatch(r"(.+?)(>)?([+-]\d*\.?\d+)?", a)
        w = words[word_index(m.group(1))]
        a = (w["end"] if m.group(2) else w["start"] - lead) + float(m.group(3) or 0)
    return max(a, 0) / TEMPO

# shots cut a frame or so before the word lands; titles appear on the word
FR = [0] + [round(at(s[0], 0.04) * FPS) for s in SHOTS[1:]] + [NF]
TT = []
for t in TITLES:
    a, b = at(t[0]), at(t[1])
    if not isinstance(t[1], str) and t[1] >= SHOTS[-1][1]:
        b = OUT_LEN
    TT.append((a, b) + tuple(t[2:]))
if sys.argv[2:] == ["plan"]:
    print(f"TEMPO {TEMPO}  audio {AUD_LEN:.2f}s  video {OUT_LEN:.2f}s")
    for n, s in enumerate(SHOTS):
        print(f"shot {n:02d} {FR[n] / FPS:6.2f}-{FR[n + 1] / FPS:6.2f} ({(FR[n + 1] - FR[n]) / FPS:4.2f}s) {s[2]}")
        t0, t1 = FR[n] / FPS, FR[n + 1] / FPS
        print("    " + " ".join(f"{w['text']}@{w['start'] / TEMPO - t0:.2f}" for w in words if t0 <= w["start"] / TEMPO < t1))
    for t in TT:
        print(f"title {t[0]:6.2f}-{t[1]:6.2f} {t[2]}")
    sys.exit()

# ---------- ASS: word-chunk captions + title cards ----------
def ts(t):
    t = max(t, 0)
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

# show spoken numbers as digits in the captions
NUMS = {"05": [("enam puluh enam juta", "66 juta"), ("sembilan belas sembilan puluh tujuh,", "1997,")],
        "06": [("tujuh puluh empat ribu", "74.000"), ("dua ribu delapan belas,", "2018,")],
        "07": [("v o c.", "VOC."), ("satu sentimeter", "1 sentimeter"), ("dua ribu enam belas,", "2016,"),
               ("empat ratus", "400"), ("seratus lima puluh.", "150.")],
        "08": [("dua ribu delapan belas,", "2018,"), ("lima puluh persen", "50 persen")],
        "09": [("tiga perempat", "3/4")],
        "10": [("seribu enam ratus enam puluh tujuh,", "1667,")],
        "11": [("dua puluh lima", "25")],
        "12": [("seratus", "100"), ("de en a", "DNA"), ("satu koma empat juta", "1,4 juta")],
        "13": [("empat ratus", "400"), ("dua persen.", "2 persen."), ("be em ka ge", "BMKG"),
               ("dua ribu dua puluh enam.", "2026.")],
        "14": [],
        "15": [("seribu sembilan ratus delapan puluh satu,", "1981,")],
        "16": [("ramses kedua,", "Ramses II,"), ("satu koma enam meter!", "1,6 meter!"), ("delapan setengah meter.", "8,5 meter.")],
        "17": [("sejuta", "1 juta")],
        "18": [("empat ribu tujuh ratus", "4.700")],
        "19": [("tiga puluh", "30"), ("en sembilan lima,", "N95,")],
        "20": [("satu menit!", "1 menit!"), ("dua piston.", "2 piston.")],
        "21": [("seratus", "100"), ("sepuluh", "10"), ("sembilan puluh", "90"), ("delapan puluh enam", "86")],
        "22": [("lima ratus", "500")],
        "23": [("lima belas", "15"), ("lima puluh", "50")],
        "24": [("seratus", "100"), ("si ti sken", "CT scan")],
        "25": [],
        "26": [("tujuh minggu!", "7 minggu!")],
        "27": [("tujuh puluh karat...", "70 karat..."), ("tiga puluh delapan.", "38.")],
        "28": [("empat ribu", "4.000"), ("seribu delapan ratus", "1.800")],
        "29": [],
        "30": [("delapan ribu", "8.000"), ("lima belas", "15")],
        "31": [("lima hari", "5 hari")],
        "32": [("seribu delapan ratus", "1.800"), ("dua", "2")],
        "33": [("dua puluh lima ribu", "25.000")],
        "34": [("delapan puluh persen!", "80%!")],
        "35": [("lima abad", "5 abad")],
        "36": [("dua ribu tahun...", "2.000 tahun..."), ("tiga puluh delapan koin.", "38 koin."), ("dua puluh empat", "24")],
        "37": [("tiga puluh satu ribu", "31.000"), ("tujuh ribu", "7.000"), ("enam", "6"), ("sembilan", "9")],
        "38": [("dua ribu tujuh ratus tahun.", "2.700 tahun."), ("dua puluh empat", "24"), ("kedelapan belas.", "ke-18.")],
        "39": [("satu meter.", "1 meter.")],
        "40": [("voyejer satu", "Voyager 1"), ("satu hari", "1 hari"), ("lima puluh tahun", "50 tahun")],
        "41": [("tiga meter...", "3 meter..."), ("delapan ratus meter.", "800 meter."), ("dua hari.", "2 hari.")],
        "42": [("empat ratus tahun...", "400 tahun..."), ("empat cincin", "4 cincin"), ("si ti sken...", "CT scan...")],
        "43": [("dua tahun...", "2 tahun..."), ("dua puluh dua tahun,", "22 tahun,"), ("tiga puluh juta dolar", "30 juta dolar")],
        "44": [("tujuh abad", "7 abad"), ("lima dadu...", "5 dadu..."), ("dua puluh sembilan", "29")],
        "45": [],
        "46": [("seratus lima belas juta tahun!", "115 juta tahun!"), ("tiga meter", "3 meter")],
        "47": [("delapan belas tahun...", "18 tahun...")],
        "48": [],
        "49": [("dua puluh tahun!", "20 tahun!")],
        "50": [],
        "51": [("enam puluh ribu", "60.000"), ("seribu dua ratus", "1.200"), ("tiga puluh dua juta", "32 juta")],
        "52": [("lima kilometer.", "5 kilometer.")],
        "53": [("delapan belas delapan puluh sembilan,", "1889,"), ("enam puluh lima", "65")],
        "54": [],
        "55": [("delapan belas sembilan puluh enam,", "1896,")],
        "56": [("we ha o...", "WHO..."), ("seribu delapan ratus", "1.800")],
        "57": [("seribu sembilan ratus dua puluh enam,", "1926,")],
        "58": [("seribu sembilan ratus tujuh puluh delapan,", "1978,"), ("seratus delapan puluh", "180")],
        "59": [("beri beri.", "beri-beri."), ("b satu.", "B1."), ("seribu sembilan ratus dua puluh sembilan,", "1929,")],
        "60": [("seratus tiga puluh satu", "131"), ("dua ribu", "2.000"), ("seribu delapan ratus sembilan puluh,", "1890,"),
               ("seratus delapan puluh ribu", "180.000")],
        "61": [],
        "62": [("seratus", "100"), ("tiga ratus", "300")],
        "63": [("dua puluh", "20")],
        "64": [("tiga belas", "13"), ("dua ratus", "200"), ("tujuh puluh satu", "71")],
        "65": [("satu cula", "1 cula"), ("dua induknya", "2 induknya")],
        "66": [("lima meter!", "5 meter!")],
        "67": [("ai show spid", "IShowSpeed"), ("empat tahun", "4 tahun"), ("tiga tahun", "3 tahun"), ("kesepuluh", "ke-10")],
        "68": [("tujuh ratus kilometer...", "700 kilometer..."), ("dua ribu dua ratus tahun", "2.200 tahun")],
        "71": [("yu ef si...", "UFC..."), ("empat ratus", "400")],
        "69": [("seratus dua puluh lima", "125")],
        "73": [("dua juta", "2 juta"), ("seratus sepuluh", "110")],
        "74": [("satu miliar", "1 miliar"), ("satu koma tujuh", "1,7"), ("lima ratus", "500")],
        "75": [],
        "85": [("delapan ratus", "800")],
        "87": [("seratus", "100"), ("dua puluh sembilan", "29")],
        "88": [("delapan puluh tujuh", "87"), ("seribu", "1.000"), ("sepuluh", "10")],
        "89": [("sembilan belas dua puluh tujuh,", "1927,")],
        "91": [("lima ribu", "5.000"), ("tiga", "3")],
        "93": [("empat puluh ribu dolar", "$40.000"), ("tiga", "3")],
        "94": [("dua puluh tujuh", "27"), ("tiga", "3")],
        "96": [],
        "97": [],
        "98": [],
        "99": [],
        "100": [("dua soal", "2 soal"), ("enam minggu", "6 minggu"), ("dua pe-er", "2 PR")],
        "101": [],
        "102": [],
        "103": [],
        "104": [],
        "105": [],
        "106": [],
        "107": [("delapan", "8"), ("dua puluh", "20")],
        "108": [("sembilan belas delapan puluh empat!", "1984!")],
        "109": [],
        "110": [("tiga belas kilometer per jam!", "13 km/jam!"), ("delapan belas sembilan puluh enam.", "1896."),
                ("tiga kilometer per jam...", "3 km/jam...")],
        "111": [],
        "112": [],
        "113": [("lima ribu", "5.000"), ("lima sampai sepuluh", "5 sampai 10")],
        "116": [("jam dua pagi,", "Jam 2 pagi,")],
        "118": [("empat puluh tiga tahun...", "43 tahun..."), ("sembilan belas delapan puluh tiga.", "1983."),
                ("dua ribu sembilan belas,", "2019,"), ("dua ratus delapan puluh delapan tahun...", "288 tahun...")],
        "119": [("abad enam belas,", "Abad 16,")],
        "120": [("dua ratus lima puluh", "250")],
        "121": [],
        "122": [("seratus dua puluh", "120"), ("empat puluh dua", "42"), ("tiga puluh empat", "34")],
        "123": [("dua tahun", "2 tahun")],
        "124": [("dua puluh lima", "25"), ("enam miliar", "6 miliar"), ("lima belas ribu dolar!", "15.000 dolar!")],
        "125": [("sembilan puluh", "90"), ("dua ribu sebelas.", "2011."), ("seribu", "1.000"), ("lima ribu.", "5.000."),
                ("dua ribu dua puluh dua", "2022")],
        "126": [("lima ratus peso!", "500 peso!"), ("seratus lima puluh juta", "150 juta")],
        "127": [("dua ton", "2 ton"), ("dua ribu delapan belas.", "2018."), ("satu jam.", "1 jam.")],
        "128": [("delapan puluh satu", "81"), ("enam puluh!", "60!"), ("delapan puluh satu,", "81,")],
        "130": [("seratus tujuh puluh lima", "175"), ("delapan belas", "18"), ("tiga puluh dua", "32"),
                ("tujuh puluh tujuh", "77"), ("sebelas", "11")],
        "131": [],
        "132": [("tujuh", "7")],
        "133": [("dua bulan,", "2 bulan,")],
        "134": [("enam belas", "16"), ("tujuh tahun", "7 tahun"), ("dua gajah:", "2 gajah:")],
        "135": [("tujuh puluh lima ribu!", "75 ribu!"), ("satu kismis.", "1 kismis."), ("dua puluh", "20")],
        "136": [("lima lima,", "1955,")],
        "137": [],
        "138": [("satu ton!", "1 ton!"), ("sepuluh", "10")],
        "139": [("nomor dua", "nomor 2"), ("empat", "4")],
        "129": [("sembilan belas empat puluh empat,", "1944,"), ("tiga puluh lima", "35"),
                ("sembilan belas empat puluh tujuh...", "1947...")],
        "117": [("sosro bahu.", "Sosrobahu."), ("empat ratus delapan puluh ton", "480 ton"),
                ("sembilan puluh derajat!", "90 derajat!"), ("jam sepuluh malam...", "jam 10 malam..."),
                ("dua ratus sembilan puluh delapan tiang...", "298 tiang...")],
        "95": [],
        "92": [],
        "90": [("empat", "4"), ("dua belas", "12"), ("seribu", "1.000"), ("tiga ratus", "300")],
        "86": [("tiga puluh tiga", "33"), ("delapan ratus", "800"), ("sembilan ratus", "900")],
        "84": [("tiga ribu", "3.000")],
        "83": [("dua", "2")],
        "82": [("empat puluh", "40"), ("seribu", "1.000"), ("dua ribu dua puluh sembilan,", "2029,")],
        "81": [("seribu sembilan ratus", "1.900"), ("empat ribu", "4.000")],
        "80": [("seribu enam ratus", "1.600")],
        "79": [("fe o se...", "VOC..."), ("fe o se", "VOC"), ("empat hari tujuh jam...", "4 hari 7 jam...")],
        "78": [("enam kilometer", "6 kilometer"), ("enam ratus", "600"), ("dua kilometer", "2 kilometer")],
        "77": [("sepuluh senti,", "10 senti,")],
        "76": [("dua ribu enam belas.", "2016."), ("seribu,", "1000,")],
        "72": [("dua puluh enam", "26"), ("empat", "4"), ("tiga belas", "13"), ("tiga juta", "3 juta")],
        "70": [("voyejer satu", "Voyager 1"), ("satu hari", "1 hari"), ("empat belas november,", "14 November,"),
               ("dua puluh empat miliar", "24 miliar"), ("empat belas november!", "14 November!")]}[EP]
for phrase, digits in NUMS:
    p = phrase.split()
    for i in range(len(words) - len(p) + 1):
        if [w["text"].lower() for w in words[i:i + len(p)]] == p:
            words[i:i + len(p)] = [{"text": digits, "type": "word",
                                    "start": words[i]["start"], "end": words[i + len(p) - 1]["end"]}]
            break
    else:
        raise SystemExit(f"number phrase not found: {phrase}")
chunks, cur = [], []
for w in words:
    cur.append(w)
    end_sentence = w["text"].rstrip("\"'”)")[-1:] in tuple(".,?:!")  # a closing quote still ends the clause (#40: lagi.")
    if len(cur) == 3 or end_sentence:
        chunks.append(cur); cur = []
if cur:
    chunks.append(cur)

ass = [
    "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "",
    "[V4+ Styles]",
    "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    f"Style: Cap,{FONT},78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,6,2,2,80,80,520,1",
    f"Style: Title,{FONT},92,&H0000E1FF,&H0000E1FF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,7,3,8,70,70,300,1",
    f"Style: Label,{FONT},56,&H0000E1FF,&H0000E1FF,&H20401E0A,&H00000000,0,0,0,0,100,100,0,0,3,14,0,5,40,40,0,1",
    "", "[Events]",
    "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
]
for i, c in enumerate(chunks):
    st = c[0]["start"] / TEMPO
    en = (chunks[i + 1][0]["start"] / TEMPO) if i + 1 < len(chunks) else OUT_LEN
    en = min(en, c[-1]["end"] / TEMPO + 0.6)
    txt = [FIX.get(w["text"], w["text"]).upper() for w in c]
    if STYLE < 2:
        ass.append(f"Dialogue: 1,{ts(st)},{ts(en)},Cap,,0,0,0,,{' '.join(txt)}")
        continue
    for k, w in enumerate(c):  # the word being spoken turns yellow; each new chunk pops in
        a = st if k == 0 else w["start"] / TEMPO
        b = c[k + 1]["start"] / TEMPO if k + 1 < len(c) else en
        line = " ".join(f"{{\\c&H00E1FF&}}{t}{{\\c&HFFFFFF&}}" if j == k else t for j, t in enumerate(txt))
        pop = "{\\fscx86\\fscy86\\t(0,90,\\fscx100\\fscy100)}" if k == 0 else ""
        ass.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{pop}{line}")
for a, b, t, *rest in TT:
    o = rest[0] if rest else {}
    if STYLE < 2:
        ass.append(f"Dialogue: 2,{ts(a)},{ts(b)},Title,,0,0,0,,{{\\fad(120,0)}}{t}")
        continue
    pos = "\\an{}\\pos({},{})".format(*o["pos"]) if "pos" in o else ""
    # raw: the text brings its own override tags (a vector drawing such as a strike-through), so no pop-in
    pop = "" if a == 0 or o.get("raw") else "\\fad(60,0)\\fscx70\\fscy70\\t(0,110,\\fscx108\\fscy108)\\t(110,200,\\fscx100\\fscy100)"
    # from #138 on titles break only at \\N: the 108 % of the pop-in used to push a wide line onto two lines for a few frames
    nowrap = "\\q2" if EP.isdigit() and int(EP) >= 138 else ""
    ass.append(f"Dialogue: 2,{ts(a)},{ts(b)},{o.get('style', 'Title')},,0,0,0,,{{{nowrap}{pos}{pop}}}{t}")
open(f"seg{EP}/subs.ass", "w").write("\n".join(ass) + "\n")

# ---------- SRT for the upload: one clause per cue, on two balanced lines when it is long ----------
def srt_ts(t):
    ms = round(max(t, 0) * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
def srt_text(c):
    ws = [FIX.get(w["text"], w["text"]) for w in c]
    if len(" ".join(ws)) <= 42:
        return " ".join(ws)
    k = min(range(1, len(ws)), key=lambda i: abs(len(" ".join(ws[:i])) - len(" ".join(ws[i:]))))
    return " ".join(ws[:k]) + "\n" + " ".join(ws[k:])
cues, cur = [], []
for w in words:
    if cur and len(" ".join(x["text"] for x in cur + [w])) > 84:
        cues.append(cur); cur = []
    cur.append(w)
    if w["text"].rstrip("\"'”)")[-1:] in tuple(".,?!:"):
        cues.append(cur); cur = []
if cur:
    cues.append(cur)
srt = []
for i, c in enumerate(cues):
    st = c[0]["start"] / TEMPO
    en = min(cues[i + 1][0]["start"] / TEMPO if i + 1 < len(cues) else OUT_LEN, c[-1]["end"] / TEMPO + 0.5)
    srt.append(f"{i + 1}\n{srt_ts(st)} --> {srt_ts(en)}\n{srt_text(c)}\n")
open(f"titik-heran-{EP}.srt", "w").write("\n".join(srt))
if sys.argv[2:] == ["subs"]:
    sys.exit()

COVER = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1"
GRADES = {"base": "eq=contrast=1.06:saturation=1.12", "pop": "eq=contrast=1.08:saturation=1.35",
          "cold": "eq=contrast=1.1:saturation=0.3:brightness=-0.02,colorbalance=rs=-0.05:rm=-0.03:bs=0.07:bm=0.05",
          "muted": "eq=contrast=1.05:saturation=0.65", "bright": "eq=gamma=1.45:contrast=1.15:saturation=1.2",
          "sepia": "colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:.272:.534:.131,eq=contrast=1.08",
          "ash": "curves=all='0/0 0.5/0.34 1/0.68',eq=contrast=1.15:saturation=0.4,colorbalance=rm=0.04:gm=0.02:bm=-0.04",
          "dim": "eq=brightness=-0.12:contrast=1.05:saturation=0.9",
          # warm: terracotta and clay a little warmer; aged: half-way to sepia, for the 1937 scenes
          "warm": "eq=contrast=1.06:saturation=1.12,colorbalance=rs=0.05:rm=0.06:rh=0.03:bs=-0.05:bm=-0.05:bh=-0.02",
          "aged": "colorchannelmixer=.6965:.3845:.0945:0:.1745:.843:.084:0:.136:.267:.5655,eq=contrast=1.06",
          # dusk: twilight with bluish shadows and warm light on the stone, brighter than dim (the #32 hook)
          "dusk": "eq=brightness=-0.03:contrast=1.1:saturation=1.1,colorbalance=bs=0.06:bm=0.03:rh=0.05:rm=0.03",
          # forest: deep green shade for the #45 hook; crimson: blood-red duotone; bw: black and white; morning: fresh green light
          "forest": "eq=brightness=-0.07:contrast=1.12:saturation=0.85,colorbalance=rs=-0.04:gs=0.02:bs=-0.02:rm=-0.04:gm=0.03:bm=-0.03:rh=-0.03:bh=-0.03",
          "crimson": "hue=s=0.15,eq=contrast=1.2:brightness=-0.1,colorbalance=rs=0.3:rm=0.24:rh=0.14:gs=-0.06:gm=-0.1:gh=-0.06:bs=-0.08:bm=-0.12:bh=-0.08",
          "bw": "hue=s=0,eq=contrast=1.12:brightness=-0.02",
          "morning": "eq=contrast=1.06:saturation=1.12:gamma=1.06,colorbalance=rh=0.04:gh=0.03:bh=-0.02:gm=0.02",
          # day for night: highlights pulled down to moonlight, colour drained, shadows pushed blue
          "night": "curves=all='0/0 0.35/0.11 0.7/0.32 1/0.56',eq=saturation=0.5,colorbalance=bs=0.16:bm=0.1:bh=0.05:rs=-0.06:rm=-0.05:gs=-0.02,"
                   "eq=contrast=1.06:saturation=1.12"}

def cover(pos=0.5, h=H):
    return (f"scale={W}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={W}:{h}:(iw-{W})*{pos}:(ih-{h})/2,setsar=1")

def zoom(kind, frames):
    """smooth sub-pixel zoom through the perspective filter (zoompan moves in whole-pixel steps)"""
    N = max(frames - 1, 1)
    z = {"pull": f"1+0.07*(1-on/{N})", "punch": f"1+0.14*exp(-on/4)+0.03*on/{N}"}.get(kind, f"1+{kind}*on/{N}")
    m = f"(1-1/({z}))/2"
    return (f"perspective=x0='W*{m}':y0='H*{m}':x1='W-W*{m}':y1='H*{m}':x2='W*{m}':y2='H-H*{m}'"
            f":x3='W-W*{m}':y3='H-H*{m}':interpolation=cubic:eval=frame")

segs = []
for n, (a, b, src, off, kind, ilu, *rest) in enumerate(SHOTS):
    o = rest[0] if rest else {}
    frames = FR[n + 1] - FR[n]
    dur = frames / FPS
    out = f"seg{EP}/{n:02d}.mp4"
    if STYLE >= 2:
        tag = ""
        if o.get("tag") or ilu:
            open(f"seg{EP}/tag{n:02d}.txt", "w").write(o.get("tag", "ilustrasi"))
            tag = (f",drawtext=fontfile={TAGFONT}:textfile=seg{EP}/tag{n:02d}.txt:fontsize=30:fontcolor=white@0.8"
                   f":shadowcolor=black@0.6:shadowx=2:shadowy=2:x=w-tw-40:y=60")
        look = f"{GRADES[o.get('grade', 'base')]},vignette=angle=PI/6"
        move = f",{zoom(o.get('zoom', 0.06), frames)}" if o.get("zoom", 0.06) else ""
        if kind == "s":
            ins, pt, pb = [], *str(o.get("pos", "0.5|0.5")).split("|")
            for p, t in zip(src.split("|"), str(off).split("|")):
                ins += ["-ss", t, "-stream_loop", "-1", "-i", p]
            vf = (f"[0:v]{cover(pt, H // 2)},fps={FPS}[t];[1:v]{cover(pb, H // 2)},fps={FPS}[u];[t][u]vstack,"
                  f"drawbox=x=0:y={H // 2 - 4}:w={W}:h=8:color=0x0A1E40:t=fill,{look}{tag}")
        elif kind == "v":
            ins = ["-ss", str(off), "-stream_loop", "-1", "-i", src]
            pos = o.get("pos", 0.5)
            if "pan" in o:  # eased (smoothstep) slide of the crop window; quoted so the commas survive the filtergraph
                p0, p1 = o["pan"]
                e = f"clip(t/{dur:.3f},0,1)"
                pos = f"'({p0}+({p1}-{p0})*{e}*{e}*(3-2*{e}))'"
            vf = f"[0:v]{cover(pos)},fps={FPS},{look}{move}{tag}"
        elif kind == "f":
            ins = ["-loop", "1", "-framerate", str(FPS), "-i", src]
            # top: room above the subject for the title, the photo's top edge stretched upward and blurred
            pre = (f"format=rgb24,split[m][n];[n]crop=iw:ih*0.04:0:0,scale=iw:ih*{o['top'] / 0.04:g},gblur=sigma=20[e];"
                   f"[e][m]vstack,") if "top" in o else ""
            vf = f"[0:v]{pre}{cover(o.get('pos', 0.5))},{look}{move}{tag}"
        else:  # b: sharp still in the middle, its own blurred copy behind
            ins = ["-loop", "1", "-framerate", str(FPS), "-i", src]
            vf = (f"[0:v]split[s][t];[s]{cover()},gblur=sigma=30,eq=brightness=-0.12:saturation=0.8[bg];"
                  f"[t]scale={W}:-2:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,{look}{move}{tag}")
        cmd = ["ffmpeg", "-v", "error", "-y"] + ins + ["-frames:v", str(frames), "-filter_complex", vf + ",format=yuv420p"]
    else:
        tag = (f",drawtext=fontfile={TAGFONT}:text=ilustrasi:"
               f"fontsize=30:fontcolor=white@0.75:x=w-tw-40:y=60") if ilu else ""
        if kind in ("v", "r"):
            cover1 = COVER if kind == "v" else f"scale=-2:{H},crop={W}:{H}:iw-{W}:0,setsar=1"  # r: keep right edge
            vf = f"{cover1},fps={FPS}{tag}"
            cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(off), "-stream_loop", "-1", "-i", src,
                   "-t", f"{dur:.3f}", "-vf", vf]
        elif kind == "k":
            vf = (f"color=c=0x05070a:s={W}x{H}:r={FPS}[bg];[0:v]chromakey=0x00ff00:0.25:0.08,"
                  f"scale={W}:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2:shortest=1,fps={FPS}{tag}")
            cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(off), "-stream_loop", "-1", "-i", src,
                   "-t", f"{dur:.3f}", "-filter_complex", vf]
        else:
            vf = (f"[0:v]scale={W*2}:{H*2}:force_original_aspect_ratio=decrease,"
                  f"pad={W*2}:{H*2}:(ow-iw)/2:(oh-ih)/2:color=0x05070a,format=yuv420p,"
                  f"zoompan=z='1+0.12*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}{tag}")
            if kind == "f" or src.endswith("6620258.jpg"):  # vertical aerial: fill the frame instead of letterboxing
                vf = (f"[0:v]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
                      f"zoompan=z='1+0.12*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}{tag}")
            cmd = ["ffmpeg", "-v", "error", "-y", "-i", src, "-frames:v", str(frames),
                   "-filter_complex", vf]
    cmd += ["-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out]
    run(cmd)
    segs.append(out)

with open(f"seg{EP}/list.txt", "w") as f:
    for s in segs:
        f.write(f"file '{os.path.basename(s)}'\n")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"seg{EP}/list.txt",
     "-c", "copy", f"seg{EP}/video.mp4"])

# ---------- audio: tempo, then loudness (two-pass and a little louder from 09 on) ----------
af = f"atempo={TEMPO},apad=pad_dur={PAD}"
if STYLE >= 2:
    af += ",acompressor=threshold=-30dB:ratio=4:attack=1:release=60:knee=4"
    ln = f"loudnorm=I={LUFS}:TP=-1.0:LRA=7"
    def stats(chain):
        err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", AUDIO, "-af", f"{chain},{ln}:print_format=json",
                              "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
        return json.loads(err[err.rindex("{"):err.rindex("}") + 1])
    # lift the voice to the target and shave consonant peaks, so loudnorm can stay linear (no pumping)
    af += f",volume={LUFS - float(stats(af)['input_i']) + 0.3:.2f}dB,alimiter=limit=0.79:attack=2:release=50:level=0"
    m = stats(af)
    af += (f",{ln}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
           f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
           ",alimiter=limit=0.83:attack=1:release=40:level=0")  # loudnorm's make-up gain can push peaks back over -1 dBTP
else:
    af += ",loudnorm=I=-14:TP=-1.5:LRA=11"


def watermark(path):
    """a thin, see-through "@titikheran" centred on the frame, with a soft shadow so it still reads on white coral or sky"""
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Regular.otf", 96)  # drawn at 2x, then scaled down
    text, track = "@titikheran", 6
    x = W - (sum(f.getlength(c) for c in text) + track * (len(text) - 1)) / 2
    _, y0, _, y1 = f.getbbox(text)
    y = H - (y0 + y1) / 2
    fg, sh = Image.new("RGBA", (2 * W, 2 * H)), Image.new("RGBA", (2 * W, 2 * H))
    for c in text:
        ImageDraw.Draw(sh).text((x + 2, y + 3), c, font=f, fill=(0, 0, 0, 56))
        ImageDraw.Draw(fg).text((x, y), c, font=f, fill=(255, 255, 255, 61))
        x += f.getlength(c) + track
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    sh.alpha_composite(fg)
    sh.resize((W, H), Image.LANCZOS).save(path)


vf = f"[0:v]ass=seg{EP}/subs.ass[v]"
if int(EP) >= 26:  # anti-theft watermark (Arif, 2026-10-28): drawn before the titles and captions, so it never covers them
    watermark(f"seg{EP}/wm.png")
    vf = f"movie=seg{EP}/wm.png[wm];[0:v][wm]overlay=0:0,ass=seg{EP}/subs.ass[v]"
out = f"titik-heran-{EP}.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"seg{EP}/video.mp4", "-i", AUDIO,
     "-filter_complex", f"{vf};[1:a]{af},aresample=48000[a]",
     "-map", "[v]", "-map", "[a]", "-t", f"{OUT_LEN:.3f}",
     "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
     "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out])
print(out, OUT_LEN, TEMPO)
