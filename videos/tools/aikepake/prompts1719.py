# Prompt Muse Image 2.0 untuk @aikepake 17, 18, 19 (31 Des 2026). Blok tokoh dan tempat disisipkan kata per kata.
# Baju set 3 mulai di sini: Bu Tini dan Nadia di video 17, Bayu dan Pak Yudi di video 19. Wajah, rambut, dan penandanya tetap.
# Video 18 masih malam yang sama dengan video 15, jadi Rani, Bayu, Nadia, dan Bu Erna memakai baju set 2 untuk terakhir kali.
import json
from prompts2 import PHONE, WAR
from prompts567 import p, md
from prompts0810 import NADIA2, HERS, CAFE, CREAM, sheet2
from prompts1113 import BAYU2, RANI2, ERNA
from prompts1416 import YARD, GRILL, NIGHT

TINI3 = "BU TINI: an Indonesian woman aged about 57, plump round face with laugh lines, warm brown skin, short curly black hair with grey streaks, big round turquoise-framed glasses, a plain sunflower-yellow blouse with three-quarter sleeves, a plain navy-blue apron with one wooden spoon standing in its front pocket, black sandals."
NADIA3 = "NADIA: an Indonesian woman aged about 24, slim oval face, light-brown skin, long black hair in one ponytail, a plain soft-pink oversized button-up shirt worn open over a plain white T-shirt, dark-blue jeans, a teal backpack with exactly one round yellow badge, white sneakers."
BAYU3 = "BAYU: an Indonesian man aged about 28, square friendly face, warm brown skin, short black hair with a side part, thin moustache, a plain charcoal-grey short-sleeved shirt with exactly one orange pen standing in the chest pocket, blue jeans, black canvas shoes."
YUDI3 = "PAK YUDI: an Indonesian man aged about 52, broad face with a thick black moustache, medium-brown skin, neatly combed black hair greying at the temples, a plain mint-green short-sleeved shirt, a mustard-yellow tie that is clearly too short and ends well above his belt, dark-brown trousers with a black belt, black shoes."
ERNAPAGI = "BU ERNA: an Indonesian woman aged about 45, long face with high cheekbones and thin arched eyebrows, light-brown skin, straight chin-length black hair that is now messy from sleep, big black sunglasses still pushed up on top of her head, plain purple satin pyjamas, one thick gold bangle on her right wrist."

PAGI = "bright early-morning light from the right"
ATAS = "The upper third of the frame is the plain pale-blue wall and the empty lower part of the blank cream banner."
JAR = "COIN JAR: one clear glass jar with exactly three small silver coins at the bottom, no label."
KAMAR = "BEDROOM: a small simple bedroom with a plain light-peach wall, one bed with plain white sheets and one lilac blanket, one window with a thin white curtain on the right."
BAGK = "NADIA wears her teal backpack on both shoulders."

RP = "RANI'S PHONE: exactly one plain dark-grey smartphone with no case and no logo."
SISA = "Late night in the same yard after the barbecue: the bulbs are still on, the charcoal is cold and grey, no smoke, a few empty white plates and corn cobs lie on the low table"
TRIPOD = "TRIPOD: one plain black phone tripod with thin legs, chest high, with exactly one dark-grey smartphone clipped upright on top."
REMOTE = "REMOTE: one tiny plain black round camera remote."

YP = "PAK YUDI'S PHONE: exactly one plain black smartphone with no case and no logo."
CAL = "DESK CALENDAR: one tent-style desk calendar with one completely blank white page facing the camera, no dates."
CORONG = "MEGAPHONE: one small plain white paper-cone megaphone with no print."
SIANG = "warm late-afternoon light through the wooden slats on the right"

ep17 = [
 ("CS-BU TINI 3", "1:1", "1 = `tokoh/aikepake-tokoh-bu-tini-2.jpg`", "lembar tokoh Bu Tini, baju baru",
  sheet2(TINI3, "woman", "her face, hair, body shape and turquoise glasses")),
 ("CS-NADIA 3", "1:1", "1 = `tokoh/aikepake-tokoh-nadia-2.jpg`", "lembar tokoh Nadia, baju baru",
  sheet2(NADIA3, "woman", "her face, hair, body shape and teal backpack with one yellow badge")),
 ("H1", "9:16", "1 = CS-NADIA 3, 2 = CS-BU TINI 3, 3 = LOC-WARUNG", "adegan 1 dan 19 (gambar pembuka)",
  p(f"BU TINI from @Image2 stands behind the wooden counter of the food stall from @Image3 on the right. She holds her phone in her left hand, the back of the phone facing the camera, and her right index finger is stretched out and about to tap the screen. NADIA from @Image1 stands in front of the counter on the left, lunges across it and grabs BU TINI's right wrist with both hands at the very last second. NADIA's mouth is wide open in a shout, her eyes are huge. BU TINI looks up over the top of her turquoise glasses, startled. Medium shot, close to the two women, camera at chest height, 35 mm lens, {PAGI}. {ATAS}", [NADIA3, TINI3, WAR, HERS], f"Exactly two people with exactly four hands in total. Exactly one phone, in BU TINI's left hand. {BAGK}")),
 ("H2", "9:16", "1 = CS-BU TINI 3, 2 = LOC-WARUNG", "adegan 2 dan 4",
  p(f"BU TINI from @Image1 stands behind the counter of the food stall from @Image2 early in the morning and reads a message on her phone with a warm, touched smile. She holds the phone in her right hand, its back facing the camera, and her left hand rests on her heart. A steaming glass of tea stands on the counter. Medium shot from the front, camera at chest height, 50 mm lens, {PAGI}. {ATAS}", [TINI3, WAR, HERS], "Exactly one person with exactly two hands. Exactly one phone.")),
 ("H3", "9:16", "1 = CS-BU TINI 3, 2 = LOC-WARUNG", "adegan 7",
  p(f"BU TINI from @Image1 stands behind the counter of the food stall from @Image2, laughs out loud and shows the camera an almost empty coin jar with her right hand, as if saying go ahead and take it. Her left hand waves carelessly in the air. Medium shot from the front, camera at chest height, 50 mm lens, {PAGI}. {ATAS}", [TINI3, WAR, JAR], "Exactly one person with exactly two hands. Exactly one jar with exactly three coins. No phone.")),
 ("H4", "9:16", "1 = CS-NADIA 3, 2 = CS-BU TINI 3, 3 = LOC-WARUNG", "adegan 8",
  p(f"A sudden quiet moment at the food stall from @Image3. NADIA from @Image1 stands on the left in front of the counter, leans on it with both forearms and looks straight at the older woman with a calm, very serious face. BU TINI from @Image2 stands behind the counter on the right, her laughter just frozen, eyebrows raised, the almost empty coin jar held in both hands in front of her chest. Medium shot from the side, camera at chest height, 50 mm lens, {PAGI}. {ATAS}", [NADIA3, TINI3, WAR, JAR], f"Exactly two people. Exactly one jar. {BAGK} No phone.")),
 ("H5", "9:16", "1 = CS-BU TINI 3, 2 = LOC-WARUNG", "adegan 12",
  p(f"BU TINI from @Image1 stands behind the counter of the food stall from @Image2. Her phone lies face down on the counter in front of her. She holds both open palms up next to her shoulders, as if a police officer had told her not to move, leans back and looks down at the phone with wide, comic eyes. Medium shot from the front, camera at chest height, 50 mm lens, {PAGI}. {ATAS}", [TINI3, WAR, HERS], "Exactly one person with exactly two hands. Exactly one phone, lying on the counter, nobody touches it.")),
 ("H6", "9:16", "1 = CS-BU TINI 3, 2 = CS-NADIA 3, 3 = LOC-WARUNG", "adegan 16",
  p(f"BU TINI from @Image1 stands behind the counter of the food stall from @Image3 on the right, holds her phone to her right ear and listens with narrowed, suspicious eyes. NADIA from @Image2 stands on the left in front of the counter, leans in very close and tries to listen along, one hand behind her ear. Medium shot from the front, camera at chest height, 50 mm lens, {PAGI}. {ATAS}", [TINI3, NADIA3, WAR, HERS], f"Exactly two people. Exactly one phone, at BU TINI's ear. {BAGK}")),
 ("H7", "9:16", "1 = `tokoh/aikepake-tokoh-bu-erna.jpg`", "adegan 17",
  p(f"The same woman as in @Image1, BU ERNA, has just been woken up by a phone call. Change only her clothes, as described below. She sits up in bed in a small bedroom, holds one phone to her left ear, one eye still closed, her mouth open in confusion, her hair standing out on one side. Medium shot from the front, camera at her eye level, 50 mm lens, soft morning light from the window on the right. The upper third of the frame is plain light-peach wall.", [ERNAPAGI, KAMAR], f"Exactly one person. {PHONE} No handbag.")),
 ("H8", "9:16", "1 = CS-NADIA 3, 2 = CS-BU TINI 3, 3 = LOC-WARUNG", "adegan 18",
  p(f"NADIA from @Image1 and BU TINI from @Image2 sit side by side on the two red stools in front of the food stall from @Image3, facing the camera. NADIA holds BU TINI's phone between them, its back facing the camera, and points at it with her right index finger. BU TINI bends toward it, looks through her turquoise glasses and nods with a relieved smile. Medium shot, camera at their eye level, 50 mm lens, {PAGI}. {ATAS}", [NADIA3, TINI3, WAR, HERS], "Exactly two people. Exactly one phone. NADIA's teal backpack stands on the ground next to her.")),
]

ep18 = [
 ("H1", "9:16", "1 = CS-RANI 2, 2 = CS-BU ERNA, 3 = LOC-HALAMAN", "adegan 1, 3, dan 19 (gambar pembuka)",
  p(f"RANI from @Image1 stands on the left in the yard from @Image3, close to the camera, holds up one phone in her right hand, its back facing the camera, and points at her own chest with her left index finger. Her mouth is open in protest, eyebrows high, really offended. BU ERNA from @Image2 stands on the right and shrugs with both palms turned up and a sweet, innocent smile, as if the answer were obvious. Medium shot from the front, camera at chest height, 35 mm lens. {GRILL}. {NIGHT}", [RANI2, ERNA, YARD, RP], "Exactly two people. Exactly one phone, in RANI's hand. BU ERNA's hands are empty.")),
 ("F1", "1:1", "1 = CS-BU ERNA, 2 = CS-NADIA 2, 3 = CS-BAYU 2, 4 = LOC-HALAMAN", "FOTO 1, foto rame-rame tanpa Rani (adegan 4, 7, 8, 12, 14, 16)",
  p(f"A casual group photo taken with a phone at a family barbecue in the yard from @Image4. Three people stand close together in front of the grill and look into the camera, from left to right: BU ERNA from @Image1, NADIA from @Image2 with two fingers raised in a peace sign, BAYU from @Image3 holding a grilled corn cob. Everyone smiles. There is an empty space, as wide as one person, on the right side of the picture. Straight frontal shot, the three people visible from the knees up, camera at eye level, 28 mm lens. {GRILL}.", [ERNA, NADIA2, BAYU2, YARD], "Exactly three people, every face fully visible and sharp. NADIA does not wear her backpack. No phone.")),
 ("F2", "1:1", "1 = CS-RANI 2, 2 = LOC-HALAMAN, 3 = F1", "FOTO 2, foto Rani sendiri (adegan 7, 8, 14)",
  p(f"A casual photo of one woman taken with a phone on the same evening, with the same light and the same background as @Image3. RANI from @Image1 stands alone in the yard from @Image2, visible from the knees up, arms relaxed at her sides, and smiles into the camera. Straight frontal shot, camera at eye level, 28 mm lens. {GRILL}.", [RANI2, YARD], "Exactly one person, her face fully visible and sharp. No phone, no tongs.")),
 ("H2", "9:16", "1 = CS-RANI 2, 2 = CS-BU ERNA, 3 = CS-NADIA 2, 4 = CS-BAYU 2, 5 = LOC-HALAMAN", "adegan 2",
  p(f"RANI from @Image1 stands in the foreground on the left, seen from behind over her shoulder, and takes a photo with one phone that she holds up with both hands. A few metres in front of her, in focus, three people pose in front of the grill in the yard from @Image5 and laugh into her phone, from left to right: BU ERNA from @Image2, NADIA from @Image3, BAYU from @Image4. Wide shot, camera at RANI's shoulder height, 28 mm lens. {GRILL}. {NIGHT}", [RANI2, ERNA, NADIA2, BAYU2, YARD, RP], "Exactly four people: one from behind, three from the front. Exactly one phone, its screen dark. NADIA does not wear her backpack.")),
 ("H3", "9:16", "1 = CS-RANI 2, 2 = LOC-HALAMAN", "adegan 5",
  p(f"RANI from @Image1 works far too hard for one good picture in the yard from @Image2: she stands on tiptoe on a red plastic stool, stretches both arms high above her head and holds one phone tilted down, its back facing the camera. She squints with one eye and the tip of her tongue sticks out in concentration. Full-body shot from the front, camera at knee height looking slightly up, 28 mm lens. {GRILL}. {NIGHT}", [RANI2, YARD, RP], "Exactly one person with exactly two hands. Exactly one stool, all four legs stand firmly on the ground. Exactly one phone.")),
 ("H4", "9:16", "1 = CS-RANI 2, 2 = LOC-HALAMAN", "adegan 6",
  p(f"{SISA}. RANI from @Image1 sits alone on a red plastic stool next to the cold grill in the yard from @Image2, her chin on her left fist, and swipes through pictures on one phone in her right hand, its back facing the camera. A tired, slightly hurt face. Medium-wide shot from the front, camera at chest height, 35 mm lens, dim warm light from the bulbs. {NIGHT}", [RANI2, YARD, RP], "Exactly one person with exactly two hands. Exactly one phone. No fire, no smoke.")),
 ("H5", "9:16", "1 = CS-RANI 2, 2 = LOC-HALAMAN", "adegan 15",
  p(f"RANI from @Image1 stands in the yard from @Image2, presses one phone flat against her chest with her left hand to hide its screen, and raises her open right hand as if she were taking an oath. She looks into the camera with raised eyebrows and a small guilty smile. Medium shot from the waist up, camera at her eye level, 50 mm lens. {GRILL}. {NIGHT}", [RANI2, YARD, RP], "Exactly one person with exactly two hands. Exactly one phone.")),
 ("H6", "9:16", "1 = CS-RANI 2, 2 = CS-BU ERNA, 3 = CS-NADIA 2, 4 = CS-BAYU 2, 5 = LOC-HALAMAN", "adegan 18, tempat produk Shopee",
  p(f"In the foreground on the left one phone stands on a thin black tripod, seen from behind. A few metres in front of it four people pose together in the yard from @Image5 and laugh into it, from left to right: BU ERNA from @Image2, NADIA from @Image3, BAYU from @Image4 and RANI from @Image1, who stands proudly at the right end and presses a tiny black remote in her raised right hand. Wide shot, camera at chest height, 28 mm lens. {GRILL}. {NIGHT}", [RANI2, ERNA, NADIA2, BAYU2, YARD, TRIPOD, REMOTE], "Exactly four people, every face visible. Exactly one phone, on the tripod, its screen dark. NADIA does not wear her backpack.")),
]

ep19 = [
 ("CS-BAYU 3", "1:1", "1 = `tokoh/aikepake-tokoh-bayu-2.jpg`", "lembar tokoh Bayu, baju baru",
  sheet2(BAYU3, "man", "his face, hair, moustache and body shape")),
 ("CS-PAK YUDI 3", "1:1", "1 = `tokoh/aikepake-tokoh-pak-yudi-2.jpg`", "lembar tokoh Pak Yudi, baju baru",
  sheet2(YUDI3, "man", "his face, hair, moustache and body shape")),
 ("H1", "9:16", "1 = CS-PAK YUDI 3, 2 = CS-BAYU 3, 3 = LOC-KAFE", "adegan 1 dan 17 (gambar pembuka, layar HP diisi lewat kode)",
  p(f"PAK YUDI from @Image1 stands on the left in the cafe from @Image3, close to the camera, in a big hurry: he holds his phone up next to his face with his right hand, its screen turned straight toward the camera, and pulls BAYU's sleeve with his left hand. His eyes are wide with excitement, his mouth is open in a shout. The phone is large and in sharp focus, and its screen is one even, bright, completely empty white surface. BAYU from @Image2 sits at the table on the right with a cup of coffee and looks at him from the side with a flat, unimpressed face. One blank desk calendar stands on the table. Medium shot from the front, camera at chest height, 35 mm lens, {SIANG}. {CREAM}", [YUDI3, BAYU3, CAFE, YP, CAL], "Exactly two people. Exactly one phone, its screen completely blank white with no icons and not covered by fingers. Exactly one calendar.")),
 ("H2", "9:16", "1 = CS-BAYU 3, 2 = LOC-KAFE", "adegan 2 (kalender kosong, tanggalnya dicetak lewat kode)",
  p(f"BAYU from @Image1 sits at the table in the cafe from @Image2 and holds one desk calendar with both hands at chest height, its blank page flat toward the camera. He looks into the camera over the top of it with a dry, tired face, one eyebrow raised. Medium shot from the front, camera at his eye level, 50 mm lens, {SIANG}. {CREAM}", [BAYU3, CAFE, CAL], "Exactly one person with exactly two hands. The calendar page is large, flat, fully visible and completely blank. No phone.")),
 ("H3", "9:16", "1 = CS-PAK YUDI 3, 2 = LOC-KAFE", "adegan 4",
  p(f"PAK YUDI from @Image1 sits at the table in the cafe from @Image2 and daydreams: his chin rests on both hands, his eyes are closed, a blissful wide smile under his moustache. His phone lies in front of him, next to a small white paper megaphone like a film director's. Medium shot from the front, camera at table height, 50 mm lens, {SIANG}. {CREAM}", [YUDI3, CAFE, YP, CORONG], "Exactly one person with exactly two hands. Exactly one phone, lying flat, its screen dark. No money.")),
 ("H4", "9:16", "1 = CS-BAYU 3, 2 = CS-PAK YUDI 3, 3 = LOC-KAFE", "adegan 10",
  p(f"BAYU from @Image1 and PAK YUDI from @Image2 sit opposite each other at the table in the cafe from @Image3. PAK YUDI on the left reaches for his phone in the middle of the table with his right hand, but BAYU on the right has put his flat hand on top of the phone and holds it down. BAYU looks at him calmly and raises the index finger of his other hand. PAK YUDI looks up, caught. Medium shot from the side, camera at table height, 35 mm lens, {SIANG}. {CREAM}", [BAYU3, YUDI3, CAFE, YP], "Exactly two people with exactly four hands in total. Exactly one phone, under BAYU's hand.")),
 ("H5", "9:16", "1 = CS-BAYU 3, 2 = CS-PAK YUDI 3, 3 = LOC-KAFE", "adegan 14",
  p(f"BAYU from @Image1 and PAK YUDI from @Image2 sit shoulder to shoulder at the table in the cafe from @Image3, facing the camera. BAYU holds one phone in front of both of them, its back facing the camera, and taps it with his thumb. PAK YUDI leans in with narrowed eyes and reads along, his mouth slightly open. Medium shot from the front, camera at their eye level, 50 mm lens, {SIANG}. {CREAM}", [BAYU3, YUDI3, CAFE, YP], "Exactly two people. Exactly one phone.")),
 ("H6", "9:16", "1 = CS-PAK YUDI 3, 2 = LOC-KAFE", "adegan 15",
  p(f"Night in the cafe from @Image2: the window is dark and only the brass lamp above the table is on. PAK YUDI from @Image1 sits stiffly at the table and stares at his phone, which leans against an empty glass, waiting for money that does not come. A thin cobweb stretches from his shoulder to the lamp, and a little dust lies on his hair. His face is hopeful and very tired. Medium shot from the front, camera at table height, 50 mm lens. {CREAM}", [YUDI3, CAFE, YP], "Exactly one person with both hands on his knees. Exactly one phone, its back facing the camera. No spider, no money.")),
 ("H7", "9:16", "1 = CS-BAYU 3, 2 = LOC-KAFE", "adegan 16",
  p(f"BAYU from @Image1 sits at the table in the cafe from @Image2, looks into the camera with a warm half smile and holds up one phone next to his shoulder, its back facing the camera, his thumb on its edge. His other hand rests on the table next to a cup of coffee. Medium shot from the front, camera at his eye level, 50 mm lens, {SIANG}. {CREAM}", [BAYU3, CAFE], f"Exactly one person with exactly two hands. {PHONE}")),
 ("H8", "9:16", "1 = CS-PAK YUDI 3, 2 = LOC-KAFE", "adegan 17 (penutup, menyambung ke awal)",
  p(f"PAK YUDI from @Image1 rushes toward the camera through the cafe from @Image2, waves his phone high above his head with his right hand and carries the small white paper megaphone in his left hand. His short mustard tie flies over his shoulder, his mouth is open, his eyes shine. Medium-wide shot from the front, camera at chest height, 35 mm lens, slight motion blur on his arms, {SIANG}. {CREAM}", [YUDI3, CAFE, YP, CORONG], "Exactly one person with exactly two hands. Exactly one phone, its screen dark. Exactly one megaphone.")),
]

if __name__ == '__main__':
    import sys
    P = {f'{e}-{c}': {'ratio': r, 'refs': a, 'prompt': t} for e, L in (('17', ep17), ('18', ep18), ('19', ep19)) for c, r, a, u, t in L}
    print(len(P), 'prompt')
    if len(sys.argv) > 1: json.dump(P, open(sys.argv[1], 'w'), indent=1)
