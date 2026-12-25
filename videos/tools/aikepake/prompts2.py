# Prompt versi tokoh orang nyata (25 Des 2026). Blok yang sama disisipkan kata per kata.
import json
REAL = "Look: realistic documentary photograph of everyday life in Indonesia, real people with natural skin texture and ordinary proportions, real materials, natural light, true-to-life colours, slight background blur."
NO = "No text, no letters, no numbers, no logos, no brand marks, no watermark, no extra people, no extra hands."
PHONE = "There is exactly one phone in the picture, a plain dark-grey smartphone with no logo."
RANI = "RANI: an Indonesian woman aged about 30, round friendly face, light-brown skin, dark-brown eyes, black hair in one low bun, a mustard-yellow cloth headband with a small knot on top, a cream long-sleeved shirt, a cocoa-brown canvas apron with exactly one big sky-blue button in the centre of the chest, dark-green trousers, brown slippers."
TINI = "BU TINI: an Indonesian woman aged about 57, plump round face with laugh lines, warm brown skin, short curly black hair with grey streaks, big round turquoise-framed glasses, a navy short-sleeved blouse, a red-and-white checked apron with one wooden spoon standing in its front pocket, black sandals."
NADIA = "NADIA: an Indonesian woman aged about 24, slim oval face, light-brown skin, long black hair in one ponytail, an orange zip-up hoodie, grey ankle-length trousers, a teal backpack with exactly one round yellow badge, white sneakers."
KIT = "KITCHEN: a small Indonesian home kitchen with sage-green wall tiles, one wooden worktable in the centre, one wooden shelf with exactly three glass jars, one small window on the right with a white curtain, one round paper lamp above the table."
BOX = "CAKE BOX: a plain kraft cardboard cake box tied with one red twine bow."
WAR = "STALL: a small roadside Indonesian food stall with a wooden counter, exactly two red plastic stools, a yellow-and-green striped awning, one glass food cabinet on the left end of the counter, a pale-blue wall behind, and one large blank cream cloth banner hanging above the counter."
BAN = "The banner is completely empty plain cream cloth, flat and facing the camera, and fills the upper half of the frame."
COR = "COOKING CORNER: the cooking corner behind the stall with a pale-blue wall, one small wooden table, one window with a wooden frame on the left, one bare light bulb hanging above the table, one shelf with two metal pots."

def K(*b): return "KEEP IDENTICAL:\n" + "\n".join(b)
def sheet(block): return f"Character reference sheet of one real woman on a plain light-grey studio background, three views of the same person side by side: on the left a large head-and-shoulders portrait facing the camera; in the middle her full body from the front; on the right her full body in three-quarter view. Neutral friendly expression, arms relaxed, empty hands. Even soft studio light, camera at chest height, 50 mm lens.\n\n{block}\n\n{REAL}\nThe three views must be the same person with the same face, clothes and colours. No text, no letters, no labels, no logos, no watermark, no other objects."
def loc(block, light): return f"Empty place, vertical 9:16, nobody in the picture. {light}\n\n{block}\n\n{REAL}\nNo people, no animals, no phone. No text, no letters, no logos, no watermark."

# kode, rasio, acuan, kegunaan, prompt
cast = [
 ("CS-RANI", "1:1", "tanpa acuan", "lembar tokoh Rani (penjual online)", sheet(RANI)),
 ("CS-TINI", "1:1", "tanpa acuan", "lembar tokoh Bu Tini (pemilik warung)", sheet(TINI)),
 ("CS-NADIA", "1:1", "tanpa acuan", "lembar tokoh Nadia (pembeli, karyawan muda)", sheet(NADIA)),
]
one = [
 ("LOC-A", "9:16", "tanpa acuan", "depan warung kosong", loc(WAR + "\n" + BAN, "Bright late-morning light from the right, camera at chest height, 35 mm lens.")),
 ("LOC-B", "9:16", "tanpa acuan", "pojok dapur warung kosong", loc(COR, "Soft daylight from the window on the left, camera at table height, 35 mm lens. The upper third of the frame is plain wall.")),
 ("H1", "9:16", "1 = CS-NADIA, 2 = LOC-A", "adegan 1, dasar spanduk", f"NADIA from @Image1 walks past the food stall from @Image2 toward the right edge of the frame. She leans away from the stall and looks back up at the banner with one raised eyebrow and a doubtful mouth, both hands in her hoodie pockets. She stands in the lower third of the frame, full body. Nobody is behind the counter. Bright late-morning light from the right, camera at chest height, 35 mm lens.\n{BAN}\n\n{K(NADIA, WAR)}\n\n{REAL}\n{NO} No phone."),
 ("H3", "9:16", "1 = CS-TINI, 2 = LOC-A", "adegan 3, niat penjual", f"BU TINI from @Image1 stands in front of the food stall from @Image2, reaches up and proudly smooths the lower edge of the banner with both hands, seen from the side, smiling, chin up. Full body in the lower half of the frame. Bright late-morning light from the right, camera at chest height, 35 mm lens.\n{BAN}\n\n{K(TINI, WAR)}\n\n{REAL}\n{NO} No phone."),
 ("H4", "9:16", "1 = CS-TINI, 2 = LOC-B", "adegan 4, foto gelap dan meja berantakan", f"BU TINI from @Image1 stands at the small table in the cooking corner from @Image2 at night. The window is dark and only the bare bulb gives weak yellow light. The table is messy with onion skins, a crumpled cloth and three dirty bowls around one plate of fried chicken with rice. She holds one phone with both hands above the plate, its back facing the camera, and frowns at it with a worried mouth. Medium shot, camera at table height, 50 mm lens. The upper third of the frame is plain dim wall.\n\n{K(TINI, COR)}\n\n{PHONE}\n{REAL}\n{NO}"),
 ("H10", "9:16", "1 = CS-TINI, 2 = LOC-B", "adegan 13, tempat produk Shopee", f"BU TINI from @Image1 stands at the small table in the cooking corner from @Image2 in the morning. The table is clean, with one plain light-wood board and one plate of fried chicken with rice on it, close to the window. One phone is clipped to a small black tabletop tripod and points at the plate. A plain white card stands behind the plate and bounces the window light back. She taps the phone with one finger and smiles. Medium shot, camera at table height, 50 mm lens, bright soft daylight from the window on the left. The upper third of the frame is plain wall.\n\n{K(TINI, COR)}\n\n{PHONE}\n{REAL}\n{NO}"),
 ("H16", "9:16", "1 = CS-NADIA, 2 = CS-TINI, 3 = H1", "adegan 19, spanduk penutup", f"The same stall, light, framing and banner as @Image3. NADIA from @Image1 now sits on the right red stool at the counter with a plate of fried chicken and rice in front of her and smiles while chewing. BU TINI from @Image2 stands behind the counter with folded arms and a proud smile. Both are in the lower half of the frame. Bright late-morning light from the right, camera at chest height, 35 mm lens.\n{BAN}\n\n{K(NADIA, TINI, WAR)}\n\n{REAL}\nExactly two people. No phone. No text, no letters, no numbers, no logos, no brand marks, no watermark."),
]
two = [
 ("LOC", "9:16", "tanpa acuan", "dapur rumah kosong", loc(KIT, "Soft morning light from the window on the right, warm lamp glow, camera at table height, 35 mm lens. The upper third of the frame is plain tiled wall.")),
 ("H3", "9:16", "1 = CS-RANI, 2 = LOC", "adegan 4 dan 22", f"RANI from @Image1 stands behind the worktable in the kitchen from @Image2. She holds one phone in her right hand at chest height, its back facing the camera, and covers her open mouth with her left hand. Raised eyebrows, wide shocked eyes looking down at the phone. Medium shot from the waist up, camera at her eye level, 50 mm lens, soft morning light from the window on the right. The upper third of the frame is plain tiled wall.\n\n{K(RANI, KIT)}\n\n{PHONE}\n{REAL}\n{NO}"),
 ("H6", "9:16", "1 = CS-NADIA, 2 = E0", "adegan 11", f"NADIA from @Image1 sits at a small birthday table with two balloons behind her, one red and one yellow. She wears a small red-and-white striped paper party hat. In front of her is an open kraft cardboard cake box with the chocolate brownie cake from @Image2 inside, one side crushed and leaning, dark-brown crumb showing in the dent. She looks down at it with a sad, disappointed face, both hands flat on the table. Medium shot, camera slightly above the table, 50 mm lens, warm evening light from the left. The upper third of the frame is a plain peach-coloured wall.\n\n{K(NADIA)}\n\n{REAL}\n{NO} No candles, no phone."),
 ("H7", "9:16", "1 = CS-RANI, 2 = LOC, 3 = H3", "adegan 12", f"RANI from @Image1 stands behind the worktable in the kitchen from @Image2, with the same light and framing as @Image3. The phone now lies face down on the table. She has her eyes closed, breathes out calmly, and holds one open palm up toward the camera like a gentle stop sign. Her other hand rests on the table. Medium shot from the waist up, camera at her eye level, 50 mm lens. The upper third of the frame is plain tiled wall.\n\n{K(RANI, KIT)}\n\n{PHONE}\n{REAL}\n{NO}"),
 ("H11", "9:16", "1 = CS-RANI, 2 = LOC", "adegan 19", f"RANI from @Image1 stands at the open front door of the home from @Image2, with the same sage-green tiles visible behind her. She receives the cake box with both hands from a courier who is outside the frame: only the courier's two forearms in plain grey sleeves enter from the left edge. The box is slightly scuffed on one corner. She looks at the box with a calm, attentive face. Medium shot, camera at chest height, 50 mm lens, bright morning light from the doorway on the left.\n\n{K(RANI, BOX)}\n\n{REAL}\nNo phone. No text, no letters, no numbers, no logos, no brand marks, no watermark, no third person."),
 ("H12", "9:16", "1 = CS-RANI, 2 = CS-NADIA, 3 = LOC", "adegan 20", f"RANI from @Image1 stands on the left and hands a new cake box to NADIA from @Image2, who stands on the right, in the kitchen from @Image3. Both hold the box with both hands between them. Both smile with relief and look at each other. Full-body shot, camera at chest height, 35 mm lens, soft morning light from the window on the right. The upper third of the frame is plain tiled wall.\n\n{K(RANI, NADIA, KIT, BOX)}\n\n{REAL}\nExactly two people. No phone. No text, no letters, no numbers, no logos, no brand marks, no watermark."),
 ("H13", "9:16", "1 = CS-RANI, 2 = LOC, 3 = E0", "adegan 21, tempat produk Shopee", f"RANI from @Image1 packs an order at the worktable in the kitchen from @Image2. On the table, one phone is clipped to a small black gooseneck holder and points straight down at an open kraft cardboard cake box with the whole chocolate brownie cake from @Image3 inside, five strawberries on top, undamaged. A roll of clear tape and a strip of bubble wrap lie next to the box. RANI presses the phone with one finger and holds the box steady with the other hand, pleased and focused. Medium-wide shot, camera slightly above the table, 35 mm lens, soft morning light from the window on the right.\n\n{K(RANI, KIT)}\n\n{PHONE}\n{REAL}\n{NO}"),
]
def out(items):
    r = []
    for code, ratio, refs, use, pr in items:
        r.append(f"#### {code} · {use}\n- Rasio: **{ratio}** · Acuan: **{refs}**\n\n```\n{pr}\n```\n")
    return "\n".join(r)

if __name__ == '__main__':
    P = {}
    for ep, items in (('00', cast), ('01', one), ('02', two)):
        for code, ratio, refs, use, pr in items:
            P[f'{ep}-{code}'] = (ratio, pr)
    json.dump(P, open('P2.json', 'w'), indent=1)
    use = {'CS': 'characters', 'LO': 'places'}
    first = ['00-CS-RANI', '00-CS-TINI', '00-CS-NADIA', '01-LOC-A', '01-LOC-B', '02-LOC']
    R = [{'index': i, 'params': {'model': 'muse_image_2_0', 'resolution': '2k', 'aspect_ratio': P[k][0], 'use_case': use[k[3:5]], 'prompt': P[k][1]}} for i, k in enumerate(first)]
    json.dump({'a': R, 'idx': first}, open('w3.json', 'w'))
    open('p00.md', 'w').write(out(cast)); open('p01b.md', 'w').write(out(one)); open('p02b.md', 'w').write(out(two))
    print(len(P), [len(v[1]) for v in P.values()])
