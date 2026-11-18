# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　청소년", "De Lucerna", "NIVEAU B1　Robinson, de surprise en het gedicht　로빈슨, 변장 선물과 짧은 시")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Robinson op zondag — en de surprises", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Elke zondag om 20:00 uur is Expeditie Robinson te zien op RTL 4. Negentien bekende Nederlanders en Vlamingen leven 34 dagen op een onbewoond eiland in Maleisië. Nicolette Kluijver en Edson da Graça presenteren het programma, Camille Vanuxem is de verslaggever.")
f.para("De kandidaten slapen buiten en moeten alles zelf doen: vuur maken, eten zoeken, proeven winnen. Wie een proef verliest, kan naar huis worden gestemd. Wie het langst blijft, wint de expeditie. Het seizoen begon op zondag 1 november — en elke week wordt het spel harder. Zondag 29 november is er een nieuwe aflevering.")
f.para("Zondagavond is ook de avond van de surprises: over zes dagen is het pakjesavond, op zaterdag 5 december. Jongeren maken een surprise voor een vriend of vriendin: een cadeau in een gekke verpakking, met een gedicht erbij. Een surprise maken is ook Nederlands oefenen: schrijf het gedicht in het Nederlands.")
f.para("Een gedicht hoeft niet lang te zijn: vier regels zijn genoeg. Vertel in het gedicht wie het cadeau krijgt, waarom juist die persoon, en wat erin zit — maar verklap de surprise niet te snel. Sinterklaas leest Nederlands, zeggen kinderen — en de redactie ook.")
f.head("JONGEREN EN DE SURPRISE", 25)
f.para("Een surprise is niet alleen voor kleine kinderen. Jongeren maken surprises met een wortel voor het paard, een tekening — of een gedicht van vier regels. Klein of groot, een gedicht op papier is het begin van pakjesavond.")
f.box("ZO KIJK JE ROBINSON", [
    ("1. Kijk zondag om 20:00 uur op RTL 4(일요일 20:00에 RTL 4에서 보기)", "serif", False, INK, 21, 1.36),
    ("2. Let op de proeven: daar worden de punten verdeeld(경기에 주목: 점수는 거기서 결정된다)", "serif", False, INK, 21, 1.36),
    ("3. Raad met vrienden wie het langst blijft(친구들과 누가 가장 오래 남을지 맞춰 보세요)", "serif", False, INK, 21, 1.36),
    ("4. Schrijf daarna een gedicht voor je surprise(그리고 변장 선물에 시를 써 보세요)", "serif", False, INK, 21, 1.36),
])
f.gloss("de surprise 변장 선물 · de aflevering (한) 회 · het gedicht 시 · de verslaggever 기자 · de proef 대결, 시험.")  # order: de aflevering moved 2nd — at iw 386.5 the text-order list wraps with '）集。' alone on line 4 (orphan sweep class b); this order wraps 4 clean lines ending '项目、考验。' with （一）集 whole. All senses kept.
f.end_report()

# col 3: facts + en jij + photo (sequential, measured)
ix = COLX[3]
facts = ["Expeditie Robinson: 19 kandidaten; elke zondag 20:00 uur, RTL 4.",
         "34 dagen op een onbewoond eiland in Maleisië; presentatie: Nicolette Kluijver en Edson da Graça.",
         "Pakjesavond is op zaterdag 5 december — nog 6 dagen vanaf zondag 29 november."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JONGEREN IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Kijk jij zondag naar Expeditie Robinson, of maak je liever een surprise met een gedicht? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("일요일에 '익스페디티 로빈슨'을 볼 건가요, 아니면 변장 선물과 짧은 시를 만들 건가요? 네덜란드어로 두 문장을 써서 보내세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "일요일에 '익스페디티 로빈슨'을 볼 건가요, 아니면 변장 선물과 짧은 시를 만들 건가요? 네덜란드어로 두 문장을 써서 보내세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "strand.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Een tropische baai met palmen — net als het eiland in Maleisië waar Expeditie Robinson wordt opgenomen.",
              "Foto: Elise Iovenko / Unsplash — CC0")
print("P5 col3 ends", cy5)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　5면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에　수준이 섞여 있으니 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("5면 기사를 읽고 정답을 고르세요.")
e.ex("B1", "객관식", "B", "로빈슨은 매주 일요일 20:00에 RTL 4에서 방송해요",
     "Expeditie Robinson is elke zondag om... A. 18:00 uur · B. 20:00 uur · C. 12:00 uur", size=20, gap=8)
e.ex("B1", "객관식", "A", "참가자 19명",
     "Expeditie Robinson heeft ___ kandidaten. A. 19 · B. 34 · C. 88", size=20, gap=8)
e.ex("B1", "객관식", "C", "이 프로그램은 말레이시아의 무인도에서 촬영해요",
     "De kandidaten leven op een eiland in... A. Spanje · B. Grave · C. Maleisië", size=20, gap=8)
e.ex("B1", "객관식", "B", "참가자들은 섬에서 34일을 보내요",
     "De kandidaten blijven ___ dagen op het eiland. A. 19 · B. 34 · C. 88", size=20, gap=8)
e.ex("B1", "객관식", "A", "서프리즈 안에는 시가 있다",
     "Bij een surprise hoort... A. een gedicht · B. een boek · C. een lampion", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("상자 속 단어로 채우세요.")
e.para("surprise · gedicht · verslaggever · proef · aflevering · kandidaat", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "문장 완성", "surprise", "surprise = 변장 선물(de)",
     "Ik maak een ___ voor mijn vriendin.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "verslaggever", "verslaggever = 리포터 (de)",
     "Camille Vanuxem is de ___ van het programma.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "proef", "proef = 트라이얼, 도전 (de)",
     "Wie een ___ verliest, kan naar huis gaan.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "gedicht", "gedicht = 시(het)",
     "In vier regels schrijf ik een ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "aflevering", "aflevering = 회차",
     "Zondag is er een nieuwe ___ van Robinson.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "kandidaten", "kandidaat 복수형: kandidaten",
     "Er zijn 19 ___ op het eiland.", instr="빈칸 채우기", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("gaan + 부정사로 미래에 대해 말해 보세요.")
e.ex("B1", "문장 완성", "gaat winnen", "gaat winnen = 이길 거예요(그냥 추측)",
     "Wie ___ (winnen) Expeditie Robinson, denk je?", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "gaan kijken", "wij → gaan + 부정사 kijken",
     "Wij ___ (kijken) zondag naar de nieuwe aflevering.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "gaat maken", "zij → gaat maken",
     "Zij ___ (maken) zondag een surprise voor pakjesavond.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "gaan schrijven", "zij (복수) → gaan schrijven",
     "De kinderen ___ (schrijven) een gedicht van vier regels.", instr="빈칸 채우기", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "참/거짓 판단", "Waar", "참: 이 프로그램은 11월 1일에 시작했어요",
     "Expeditie Robinson begon op 1 november. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.ex("B1", "참/거짓 판단", "Niet waar", "거짓: 이 프로그램은 말레이시아에서 촬영해요",
     "Expeditie Robinson speelt in Spanje. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.ex("B2", "참/거짓 판단", "Niet waar", "거짓: 시는 네 줄이면 충분하다",
     "Een gedicht voor een surprise moet minstens twintig regels hebben. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　심층 읽기", "De Lucerna", "NIVEAU B2　Kopen of zelf maken?　살까, 직접 만들까?")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Kopen of zelf maken? Black Friday en pakjesavond", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Vrijdag 27 november is het Black Friday: winkels geven korting op speelgoed, boeken en elektronica. De acties beginnen vaak al op maandag 23 november — de hele week is het Black Week. Veel mensen kopen dan alvast een cadeau voor pakjesavond, op zaterdag 5 december.")
f.para("Maar is kopen de enige manier? Vroeger kreeg je een cadeau in een doos; nu maken veel families een surprise: het cadeau zit verstopt in iets geks, met een gedicht erbij. Het gedicht is vaak het leukste van de avond — grappig, lief of een beetje plagend.")
f.para("Een surprise maken kost tijd, maar geen geld voor een duur cadeau. Wie koopt, betaalt voor het cadeau — en soms voor de haast. Wie maakt, betaalt met tijd en aandacht. Een cadeau met een gedicht blijft vaak langer hangen dan een cadeau uit de winkel.")
f.para("Let op bij Black Friday: vergelijk de prijs met vorige week. Een korting is pas echt als de oude prijs ook echt was. En denk aan de levertijd: wie online bestelt voor pakjesavond, moet op tijd bestellen.")
f.para("Een traditie leeft als mensen haar blijven vieren. Op straat, in de huiskamer of allebei: de schoen staat klaar als het donker wordt, en het gedicht klinkt op pakjesavond bij elk cadeau.")
f.head("VOOR OF TEGEN KOPEN?", 25)
f.para("Voorstanders van kopen zeggen: zo krijgt iedereen precies wat hij wil, en snel. Tegenstanders zeggen: een surprise met een gedicht is persoonlijker dan een doos uit de winkel. De krant kiest niet: koop of maak — maar schrijf het gedicht in het Nederlands.")
f.gloss("de korting 할인 · de surprise 변장 선물 · het gedicht 시 · de levertijd 배송 시간 · de traditie 전통.")
f.end_report()

# col 3: OEFENDATA chart + pro/contra box (sequential, measured)
ix = COLX[3]
rows = [
    ("Ik maak zelf een surprise", "42", 168),
    ("Ik koop een cadeau op Black Friday", "31", 124),
    ("Ik koop een cadeaubon", "15", 60),
    ("Nog niets", "12", 48),
]
cap = "OEFENDATA — verzonnen cijfers om mee te oefenen, geen echte enquête. Vraag: wat doe jij voor pakjesavond? (100 jongeren)"
capcn = "연습 데이터: 가상의 숫자예요, 연습용일 뿐 진짜 조사가 아니에요. 질문: 팍예스아폰트에는 무엇을 할 거예요? (젊은이 100명)"
# W48 fan-out: capcn_w = CW-44 (width scan).
capcn_w = CW - 44
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　그래프(연습 데이터)", 24, "sans", True, OLIVE)
yy3 += 58
for lab, val, bw in rows:
    p.text(ix + 22, yy3 + 20, lab, 19.5, "serif", True, INK)
    p.text(ix + CW - 22, yy3 + 20, val, 19.5, "sans", True, OLIVE, anchor="end")
    p.rect(ix + 22, yy3 + 30, bw, 18, fill=OLIVE)
    yy3 += 58
yy3 += 14
yy3 = p.para(ix + 22, yy3 + 19, cap, 19, "serif", False, GREY, CW - 44, 1.36)
yy3 = p.para(ix + 22, yy3 + 18.5, capcn, 18.5, "sans", False, GREY, capcn_w, 1.32) + 6  # W47 fix4 D8: capcn_w, see above
print("P6 chart ends", 200 + ch, "content to", yy3)
by6 = 200 + ch + 26
bt = [
    ("Voor kopen: zo krijgt iedereen precies wat hij wil, en snel.", "serif", False, INK, 21, 1.4),
    ("Tegen kopen: een surprise met een gedicht is persoonlijker.", "serif", False, INK, 21, 1.4),
    ("De krant kiest niet: koop of maak — en schrijf in het Nederlands.", "serif", False, INK, 21, 1.4),
]
bh = 62 + sum(len(wrap(t, "serif", False, 21, CW - 44)) * 29.5 + 8 for t, *_ in bt) + 16 + 30
p.rect(ix, by6, CW, bh, fill="#f0eee5")
yy3 = by6 + 16
p.text(ix + 22, yy3 + 26, "VOOR OF TEGEN?　찬성? 반대?", 21, "sans", True, OLIVE)
yy3 += 52
for t, k, b, fl, s, lh in bt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends", by6 + bh)

# ---- P6 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　6면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에　수준이 섞여 있으니 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("6면 그래프(연습용 데이터)에서 답하세요.")
e.ex("B2", "문장 완성", "42", "42명의 젊은이가 직접 서프라이즈를 만들어요",
     "___ van de 100 jongeren maken zelf een surprise.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "31", "31명은 블랙프라이데이에 선물을 사요",
     "___ jongeren kopen een cadeau op Black Friday.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "73", "42 + 31 = 73",
     "Surprise en Black Friday samen: ___ jongeren.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "15", "15명은 상품권을 사요",
     "___ jongeren kopen een cadeaubon.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "100", "그래프는 모두 100명이에요: 42+31+15+12",
     "De grafiek telt in totaal ___ jongeren.", instr="빈칸 채우기", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("6면 기사를 읽고 정답을 고르세요.")
e.ex("B2", "객관식", "B", "블랙프라이데이는 11월 27일 금요일이에요",
     "Black Friday is op... A. maandag 23 november · B. vrijdag 27 november · C. zaterdag 5 december", size=21.5, gap=9)
e.ex("B2", "객관식", "B", "서프리즈는 이상한 포장 속에 숨긴 선물",
     "Een surprise is een cadeau... A. in een doos van de winkel · B. verstopt in iets geks · C. zonder gedicht", size=21.5, gap=9)
e.ex("B2", "객관식", "C", "신터클라스 뉴스는 매일 18:00",
     "Het Sinterklaasjournaal is elke dag om... A. 12:00 uur · B. 20:00 uur · C. 18:00 uur", size=21.5, gap=9)
e.ex("B2", "객관식", "B", "전통은 사람들이 계속 기념할 때 살아남아요",
     "Een traditie leeft als... A. ze oud is · B. mensen haar blijven vieren · C. ze op televisie is", size=21.5, gap=9)
e.ex("B2", "객관식", "A", "팍예스아폰트 선물을 온라인으로 주문하려면 제때 주문해야 해요",
     "Wie online bestelt voor pakjesavond, moet... A. op tijd bestellen · B. nooit bestellen · C. alleen op zondag bestellen", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("상자 속 단어로 채우세요.")
e.para("korting · surprise · gedicht · kopen", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "문장 완성", "korting", "korting = 할인",
     "Op Black Friday is er ___ in de winkels.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "surprise", "surprise = 변장 선물(de)",
     "Het cadeau zit verstopt in een ___.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "gedicht", "gedicht = 시(het)",
     "Bij het cadeau hoort een ___ van vier regels.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "kopen", "kopen = 사다",
     "Veel mensen ___ (kopen) hun cadeau op Black Friday.", instr="빈칸 채우기", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("단어를 올바른 순서로 배열해 문장을 만드세요.")
e.ex("B2", "문장 만들기", "Black Friday is op vrijdag 27 november.", "주어·동사·시간",
     "black friday / is / op vrijdag 27 november → ___", instr="문장 만들기", size=21.5, gap=9)
e.ex("B2", "문장 만들기", "Veel mensen kopen een cadeau voor pakjesavond.", "주어 + 동사 + 목적어 + 목적",
     "veel mensen / kopen / een cadeau / voor pakjesavond → ___", instr="문장 만들기", size=21.5, gap=9)
e.ex("B2", "문장 만들기", "Een traditie leeft als mensen haar blijven vieren.", "als 절은 마지막에 와요",
     "een traditie / leeft / als mensen haar blijven vieren → ___", instr="문장 만들기", size=21.5, gap=9)
e.ex("B2", "문장 만들기", "De schoen staat klaar als het donker wordt.", "주어 + 동사 + 시간 부사절",
     "de schoen / staat klaar / als het donker wordt → ___", instr="문장 만들기", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
