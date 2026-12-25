"""python3 srt.py WORDS.json KELUARAN.srt
Subtitle per frasa dari waktu kata: dipotong di tanda baca, frasa yang panjang dibagi rata supaya tidak ada satu kata tertinggal."""
import json
import math
import re
import sys

MAX = 40
words = json.load(open(sys.argv[1]))['words']


def text(ws):
    return ' '.join(w['w'] for w in ws)


phrases, cur = [], []
for w in words:
    cur.append(w)
    if re.search(r'[.!?]$', w['w']) or (re.search(r'[,:;]$', w['w']) and len(text(cur)) > 14):
        phrases.append(cur)
        cur = []
if cur:
    phrases.append(cur)

cues = []
for p in phrases:
    n = math.ceil(len(text(p)) / MAX)
    target = len(text(p)) / n
    part = []
    for w in p:
        if part and n > 1 and len(text(part + [w])) > target + len(w['w']) / 2:
            cues.append(part)
            part, n = [], n - 1
        part.append(w)
    cues.append(part)


def stamp(t):
    ms = round(t * 1000)
    return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'


with open(sys.argv[2], 'w') as f:
    for i, c in enumerate(cues):
        end = c[-1]['e'] + .25
        if i + 1 < len(cues):
            end = min(end, cues[i + 1][0]['s'] - .02)
        f.write(f"{i + 1}\n{stamp(c[0]['s'])} --> {stamp(end)}\n{text(c)}\n\n")
