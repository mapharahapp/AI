# Prompt Muse Image 2.0 untuk @aikepake 05, 06, 07 (27 Des 2026). Blok tokoh dan tempat disisipkan kata per kata.
import json
from prompts2 import REAL, NO, PHONE, RANI, TINI, KIT, WAR, BAN, COR, K, loc

BAYU = "BAYU: an Indonesian man aged about 28, square friendly face, warm brown skin, short black hair with a side part, thin moustache, a forest-green short-sleeved work shirt with exactly one orange pen standing in the chest pocket, black trousers, black work shoes."
YUDI = "PAK YUDI: an Indonesian man aged about 52, broad face with a thick black moustache, medium-brown skin, neatly combed black hair greying at the temples, a white short-sleeved shirt, a maroon tie that is clearly too short and ends well above his belt, black trousers with a brown belt, black shoes."
OFF = "OFFICE: a small Indonesian office with a light-grey wall, one white desk with a plain dark-green desk mat, one grey metal filing cabinet on the left, one small cactus in an orange pot on top of the cabinet, one large window on the right with late-afternoon light."
RING = "SWIM RING: one inflated plain coral-pink swimming ring with no pattern and no print."
SLIP = "PAPER SLIP: small torn pieces of plain cream paper with ragged edges, completely blank on both sides."
PARCEL = "PARCELS: plain brown cardboard boxes, all the same size, closed with clear tape, with no labels."
CHIPS = "CHIPS POUCH: a clear plastic stand-up pouch filled with golden thin cassava chips, with no label."
WALL = "The upper third of the frame is plain light-grey wall."
TILE = "The upper third of the frame is plain tiled wall."

def p(scene, blocks, extra): return f"{scene}\n\n{K(*blocks)}\n\n{extra}\n{REAL}\n{NO}"

ep05 = [
 ("LOC-KANTOR", "9:16", "sudah jadi: `higgsfield/aikepake-04/LOC-kantor.jpg`", "kantor kosong, tidak perlu dibuat lagi",
  loc(OFF, "Warm late-afternoon light from the window on the right, camera at desk height, 35 mm lens. The upper third of the frame is plain wall.")),
 ("H1", "9:16", "1 = CS-BAYU, 2 = CS-PAK YUDI, 3 = LOC-KANTOR", "adegan 1 (gambar pembuka)",
  p(f"BAYU from @Image1 stands on the left side of the white desk in the office from @Image3, wearing the coral-pink swimming ring around his waist over his work shirt. He leans forward a little with a hopeful, slightly nervous smile and both hands pressed together in front of his chest, looking at his boss. PAK YUDI from @Image2 sits behind the desk on the right and looks up at BAYU with a flat, unimpressed face, lips closed. Medium-wide shot from the front, camera at desk height, 35 mm lens, warm late-afternoon light from the window on the right. {WALL}", [BAYU, YUDI, OFF, RING], "Exactly two people. Exactly one swimming ring, worn by BAYU. No phone, no laptop, no paper, no clock.")),
 ("H2", "9:16", "1 = CS-PAK YUDI, 2 = LOC-KANTOR, 3 = H1", "adegan 2",
  p(f"Close shot of PAK YUDI from @Image1 sitting behind the same desk in the office from @Image2, with the same light as @Image3. He looks straight ahead with a stern, flat face and holds his right palm up toward the camera like a stop sign. A blurred curve of the coral-pink swimming ring is visible in the lower left corner of the foreground. Camera at his eye level, 50 mm lens. {WALL}", [YUDI, OFF, RING], "Exactly one person in the picture. Exactly one raised hand. No phone, no laptop, no paper.")),
 ("H3", "9:16", "1 = CS-BAYU, 2 = LOC-KANTOR, 3 = H1", "adegan 3",
  p(f"BAYU from @Image1 walks away from the desk in the office from @Image2 toward the camera, with drooping shoulders and a sad, comic face. The coral-pink swimming ring from @Image3 is still around his waist but has lost most of its air and hangs down soft and wrinkled over his hips. Full-body shot, camera at chest height, 35 mm lens, warm late-afternoon light from the window on the right. {WALL}", [BAYU, OFF, RING], "Exactly one person. The ring is half deflated. No phone, no paper.")),
 ("H4", "9:16", "1 = CS-PAK YUDI, 2 = LOC-KANTOR", "adegan 9",
  p(f"PAK YUDI from @Image1 stands behind the white desk in the office from @Image2 and hugs a leaning tower of about fifteen plain manila folders with both arms, his chin pressed on top of it to stop it from falling. Wide panicked eyes, raised eyebrows. Two folders have already slipped onto the desk. Medium shot from the front, camera at desk height, 35 mm lens, warm late-afternoon light from the window on the right. {WALL}", [YUDI, OFF], "Exactly one person. The folders are completely blank. No phone, no laptop.")),
 ("H5", "9:16", "1 = CS-BAYU, 2 = LOC-KANTOR", "adegan 10 dan 17, tempat produk Shopee",
  p(f"BAYU from @Image1 sits at the white desk in the office from @Image2 and types on one phone with both thumbs, its back facing the camera. He smiles a little, relaxed and focused. A blank white tent-style desk calendar stands on the desk next to him. The coral-pink swimming ring hangs on the back of his chair. Medium shot from the front, slightly from the left, camera at desk height, 50 mm lens, warm late-afternoon light from the window on the right. {WALL}", [BAYU, OFF, RING], f"Exactly one person. {PHONE} The desk calendar is completely blank, with no dates.")),
 ("H6", "9:16", "tanpa acuan, tokoh sekali muncul", "adegan 13",
  f"NENEK, a cheerful and very healthy Indonesian grandmother, does morning aerobics alone in a sunny front yard. She lifts one knee high and raises two small light-blue dumbbells above her head, laughing. Full-body shot, camera at chest height, 35 mm lens, bright morning light. Green plants in pots and a low white fence behind her.\n\nNENEK: an Indonesian woman aged about 72, slim wrinkled face, brown skin, white hair in a small bun, a bright purple tracksuit, white sneakers.\n\nExactly one person, exactly two dumbbells. No phone.\n{REAL}\n{NO}"),
 ("H7", "9:16", "1 = CS-BAYU, 2 = CS-PAK YUDI, 3 = LOC-KANTOR", "adegan 15 dan 16",
  p(f"PAK YUDI from @Image2 sits behind the white desk in the office from @Image3 and reads one phone he holds in his left hand, its back facing the camera. His eyebrows are raised, half impressed. BAYU from @Image1 stands beside the desk on the left with straight posture and a polite, confident smile, one open hand pointing gently toward the phone. Medium-wide shot from the front, camera at desk height, 35 mm lens, warm late-afternoon light from the window on the right. {WALL}", [BAYU, YUDI, OFF], f"Exactly two people. {PHONE} No swimming ring, no paper.")),
 ("H8", "9:16", "1 = CS-PAK YUDI, 2 = LOC-KANTOR, 3 = H1", "adegan 18 dan 19 (penutup, menyambung ke awal)",
  p(f"Night in the same office from @Image2: the window is dark and only a warm desk lamp lights the room. PAK YUDI from @Image1 stands alone at the desk, now wearing the coral-pink swimming ring from @Image3 around his own waist over his shirt and tie. He holds one phone with both hands at chest height, its back facing the camera, and looks at it with a hopeful, nervous smile. Medium-wide shot from the front, camera at desk height, 35 mm lens. {WALL}", [YUDI, OFF, RING], f"Exactly one person. Exactly one swimming ring, fully inflated. {PHONE} No paper.")),
]

ep06 = [
 ("LOC-WARUNG", "9:16", "tanpa acuan", "depan warung kosong (sama dengan video 01)",
  loc(WAR + "\n" + BAN, "Bright late-morning light from the right, camera at chest height, 35 mm lens.")),
 ("LOC-DAPUR WARUNG", "9:16", "tanpa acuan", "pojok dapur warung kosong (sama dengan video 01)",
  loc(COR, "Soft daylight from the window on the left, camera at table height, 35 mm lens. The upper third of the frame is plain wall.")),
 ("H1", "9:16", "1 = CS-PAK YUDI, 2 = CS-BU TINI, 3 = LOC-WARUNG", "adegan 1 dan 18 (gambar pembuka)",
  p(f"PAK YUDI from @Image1 stands in front of the counter of the food stall from @Image3 and holds up two halves of one torn cream paper, one half in each raised hand, next to his face. He grins with fake innocence, eyebrows high, looking at the stall owner. BU TINI from @Image2 stands behind the counter with both hands on her hips and stares at him over the top of her turquoise glasses, mouth slightly open. Both are in the lower half of the frame. Medium-wide shot, camera at chest height, 35 mm lens, bright late-morning light from the right.\n{BAN}", [YUDI, TINI, WAR, SLIP], "Exactly two people. Exactly two pieces of paper, completely blank. No phone.")),
 ("H2", "9:16", "1 = CS-BU TINI, 2 = LOC-WARUNG", "adegan 2",
  p(f"BU TINI from @Image1 stands behind the counter of the food stall from @Image2 and holds one phone flat with both hands above four small torn pieces of cream paper that lie neatly in two rows on the wooden counter. The back of the phone faces the camera. She is calm and concentrated, looking down at the phone over her glasses. Medium shot from the front, slightly above the counter, 50 mm lens, bright late-morning light from the right.", [TINI, WAR, SLIP], f"Exactly one person. {PHONE} Exactly four pieces of paper on the counter, completely blank.")),
 ("H3", "9:16", "1 = CS-PAK YUDI, 2 = CS-BU TINI, 3 = LOC-WARUNG", "adegan 12",
  p(f"PAK YUDI from @Image1 stands in front of the counter of the food stall from @Image3, seen from behind in three-quarter view. He turns his smug smiling face to the side, chin up, and points at the counter with his left hand. Behind his back, clearly visible to the camera, his right hand is closed in a tight fist with a tiny corner of cream paper sticking out between the fingers. BU TINI from @Image2 stands behind the counter and frowns at him; she cannot see the fist. Medium shot, camera at waist height, 50 mm lens, bright late-morning light from the right.", [YUDI, TINI, WAR, SLIP], "Exactly two people. PAK YUDI has exactly two hands: one pointing, one closed behind his back. No phone.")),
 ("H4", "9:16", "1 = CS-BU TINI, 2 = LOC-WARUNG", "adegan 13, tempat produk Shopee",
  p(f"BU TINI from @Image1 stands behind the counter of the food stall from @Image2 and looks straight into the camera over the top of her turquoise glasses with a knowing little smile, holding up her right index finger. On the counter in front of her lie one plain black calculator with blank keys and one small blank receipt pad with a cream cover. Medium shot from the front, camera at chest height, 50 mm lens, bright late-morning light from the right.", [TINI, WAR], "Exactly one person. The calculator display is blank and the receipt pad is completely blank. No phone.")),
 ("H5", "9:16", "1 = CS-PAK YUDI, 2 = LOC-WARUNG, 3 = H3", "adegan 16",
  p(f"PAK YUDI from @Image1 stands in front of the food stall from @Image2 and holds his open right palm out toward the camera, close to the lens and in sharp focus. One small crumpled piece of torn cream paper lies flat in the middle of the palm, facing the camera. Behind the hand his face is slightly blurred: a caught, embarrassed smile with his eyes looking sideways. Close shot, camera at chest height, 50 mm lens, bright late-morning light from the right.", [YUDI, WAR, SLIP], "Exactly one person, exactly one hand in the picture with five fingers. Exactly one piece of paper, completely blank. No phone.")),
 ("H6", "9:16", "1 = CS-PAK YUDI, 2 = CS-BU TINI, 3 = LOC-DAPUR WARUNG", "adegan 17",
  p(f"PAK YUDI from @Image1 stands at the small table in the cooking corner from @Image3 and washes dishes in a big blue plastic basin, sleeves wet, soap foam up to his elbows, with a sulky face. A tall tower of clean white plates stands next to the basin. BU TINI from @Image2 stands behind him on the right with folded arms and a satisfied smile. Medium-wide shot from the front, camera at table height, 35 mm lens, soft daylight from the window on the left. The upper third of the frame is plain wall.", [YUDI, TINI, COR], "Exactly two people. No phone, no paper.")),
]

ep07 = [
 ("LOC-DAPUR", "9:16", "tanpa acuan", "dapur rumah kosong (sama dengan video 02)",
  loc(KIT, "Soft morning light from the window on the right, warm lamp glow, camera at table height, 35 mm lens. The upper third of the frame is plain tiled wall.")),
 ("H1", "9:16", "1 = CS-RANI, 2 = LOC-DAPUR", "adegan 1 dan 17 (gambar pembuka)",
  p(f"RANI from @Image1 stands behind the worktable in the kitchen from @Image2, almost buried behind a high wall of about thirty plain brown parcels stacked on the table; only her head, shoulders and one arm are visible through a gap in the middle. She stretches her open right palm toward the camera with exactly three plain silver coins on it and looks down at the coins with wide, disbelieving eyes and a crooked mouth. Medium shot from the front, camera at chest height, 35 mm lens, soft morning light from the window on the right. {TILE}", [RANI, KIT, PARCEL], "Exactly one person. Exactly three coins, completely smooth. No phone, no banknotes.")),
 ("H2", "9:16", "1 = CS-RANI, 2 = LOC-DAPUR", "adegan 2 dan 3",
  p(f"RANI from @Image1 stands behind the worktable in the kitchen from @Image2 and proudly holds up one chips pouch with both hands next to her face, smiling widely with bright eyes. A big round bamboo tray full of golden cassava chips lies on the table. Medium shot from the waist up, camera at her eye level, 50 mm lens, soft morning light from the window on the right. {TILE}", [RANI, KIT, CHIPS], "Exactly one person. Exactly one pouch in her hands. No phone.")),
 ("H3", "9:16", "1 = CS-RANI, 2 = LOC-DAPUR", "adegan 6, tempat produk Shopee",
  p(f"RANI from @Image1 stands behind the worktable in the kitchen from @Image2. Four rolls of clear packing tape are pushed onto her left forearm like bracelets, a strip of bubble wrap lies over her shoulder, and she stares at her own arm with a surprised, slightly guilty face, as if seeing the tape for the first time. On the table lie one tape dispenser, a stack of flat brown boxes and a small pile of empty clear pouches. Medium shot from the front, camera at table height, 50 mm lens, soft morning light from the window on the right. {TILE}", [RANI, KIT], "Exactly one person. Exactly four tape rolls on one arm. No phone, no labels.")),
 ("H4", "9:16", "1 = CS-RANI, 2 = LOC-DAPUR", "adegan 7 dan 8",
  p(f"A funny job-interview scene in the kitchen from @Image2. RANI from @Image1 sits upright on a wooden chair on the left side of the worktable with both hands on her knees, looking nervously at one phone that stands on a small black tabletop tripod on the right side of the table, as if the phone were interviewing her. The back of the phone faces the camera. Medium-wide side view, camera at table height, 35 mm lens, soft morning light from the window on the right. {TILE}", [RANI, KIT], f"Exactly one person. {PHONE} No other objects on the table except one chips pouch without a label.")),
 ("H5", "9:16", "1 = CS-RANI, 2 = LOC-DAPUR, 3 = H4", "adegan 10",
  p(f"Close shot of RANI from @Image1 on the same chair in the kitchen from @Image2, with the same light as @Image3. She is stuck on a question: one finger on her closed lips, eyes looking up to the side, eyebrows raised, one small drop of sweat on her temple. Camera at her eye level, 50 mm lens. {TILE}", [RANI, KIT], "Exactly one person. No phone in the picture.")),
 ("H6", "9:16", "1 = CS-RANI, 2 = LOC-DAPUR", "adegan 15 dan 16, tempat produk Shopee",
  p(f"RANI from @Image1 sits at the worktable in the kitchen from @Image2 and presses a key on one plain white desk calculator with her right index finger, while her left hand holds a yellow pencil over an open blank notebook. She smiles with relief. One chips pouch and one closed brown parcel stand on the table. Medium shot from the front, camera slightly above the table, 50 mm lens, soft morning light from the window on the right. {TILE}", [RANI, KIT, CHIPS, PARCEL], "Exactly one person. The calculator display and the notebook pages are completely blank. No phone.")),
]

def md(items):
    r = []
    for code, ratio, refs, use, pr in items:
        r.append(f"#### {code} · {use}\n- Rasio: **{ratio}** · Acuan: **{refs}**\n\n```\n{pr}\n```\n")
    return "\n".join(r)

if __name__ == '__main__':
    P = {f'{e}-{c}': {'ratio': r, 'refs': a, 'prompt': t} for e, L in (('05', ep05), ('06', ep06), ('07', ep07)) for c, r, a, u, t in L}
    json.dump(P, open('/tmp/w/P567.json', 'w'), indent=1)
    for k, v in P.items(): print(k, len(v['prompt']))
