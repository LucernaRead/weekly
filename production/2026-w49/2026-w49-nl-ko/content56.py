# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　청소년", "De Lucerna", "NIVEAU B1　Stemweek, Robinson en de surprise　투표 주간, 로빈슨과 서프라이즈")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Stemmen voor de Top 2000 — en de laatste surprise", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Maandag 30 november begint de Stemweek van de Top 2000: vanaf 08:45 uur kun je stemmen op NPO Radio 2. Stemmen kan tot maandag 7 december 16:00 uur; die avond tussen 17:00 en 18:00 uur hoor je de top 10. De hele lijst hoor je pas op 14 december.")
f.para("De Top 2000 Stembus rijdt een week lang door Nederland: elke dag van 12:00 tot 16:00 uur staat de bus op een andere plek. Maandag in Delft, dinsdag in Middelburg, woensdag in Heusden, donderdag in Harderwijk, vrijdag in Volendam, zaterdag in Groningen en zondag in Diepenheim.")
f.para("Elke werkdagochtend is er ook live radio uit een café: van 06:00 tot 09:00 uur. Dinsdag 1 december zingt Ilse DeLange in Café Baarends in Goes, donderdag 3 december MEAU in Café de Generaal in Baarn, zondag 6 december Hiigo in Café Bennies in Zwolle.")
f.para("Zondagavond om 20:00 uur is er een nieuwe aflevering van Expeditie Robinson op RTL 4: aflevering 6. Negentien kandidaten begonnen op 1 november op een eiland in Maleisië; tot nu toe zijn er drie uit: Maxime Meiland, Eliyha Altena en Omar Souidi. De finale is pas op 28 februari 2027.")
f.para("En tussendoor is er de surprise: zaterdag 5 december is het pakjesavond. Maak je surprise op tijd — met een gedicht van vier regels. Een surprise maken is ook Nederlands oefenen: schrijf het gedicht in het Nederlands.")
f.head("JONGEREN EN DE STEMWEEK", 25)
f.para("Stemmen is kiezen: welke drie liedjes horen in jouw Top 2000? Vraag het je vrienden — en stem samen. Wie het eerst stemt, kiest het eerst.")
f.box("ZO STEM JE MEE", [
    ("1. Stem van 30 november tot 7 december op NPO Radio 2 (11월 30일부터 12월 7일까지 NPO Radio 2에서 투표해요)", "serif", False, INK, 21, 1.36),
    ("2. Bezoek de stembus tussen 12:00 en 16:00 uur (12:00–16:00에 투표 버스를 방문해요)", "serif", False, INK, 21, 1.36),
    ("3. Luister 's ochtends naar het caféconcert (아침에 카페 콘서트를 들어요)", "serif", False, INK, 21, 1.36),
    ("4. Hoor de top 10 op maandag 7 december, 17:00 uur (12월 7일 17:00에 톱 10을 들어요)", "serif", False, INK, 21, 1.36),
])
f.gloss("stemmen 투표하다 · de stembus 투표 버스 · de aflevering 회 · de kandidaat 참가자 · de finale 결승.")
f.end_report()

# col 3: facts + en jij + photo (sequential, measured)
ix = COLX[3]
facts = ["Top 2000 Stemweek: 30 november 08:45 uur tot 7 december 16:00 uur.",
         "Stembus: elke dag 12:00–16:00 uur; zaterdag Groningen, zondag Diepenheim.",
         "Expeditie Robinson: aflevering 6, zondag 6 december, 20:00 uur, RTL 4.",
         "Spotify Nederland, 21 november: Babydoll op 1; Last Christmas op 19; Pepernoot op 22."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JONGEREN IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Welke drie liedjes staan in jouw Top 2000? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("당신의 Top 2000에는 어떤 세 곡이 있나요? 네덜란드어로 두 문장을 써서 보내요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "당신의 Top 2000에는 어떤 세 곡이 있나요? 네덜란드어로 두 문장을 써서 보내요.", 20, "sans", False, GREY, CW - 44, 1.42)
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
e.ex("B1", "객관식", "B", "투표 주간은 11월 30일에 시작해요",
     "Stemmen voor de Top 2000 kan vanaf... A. 24 november · B. 30 november · C. 7 december", size=20, gap=8)
e.ex("B1", "객관식", "B", "투표 버스는 매일 12:00–16:00에 운행해요",
     "De stembus staat elke dag van... A. 08:45 tot 12:00 uur · B. 12:00 tot 16:00 uur · C. 18:00 tot 20:00 uur", size=20, gap=8)
e.ex("B1", "객관식", "A", "Ilse DeLange는 12월 1일에 후스에서 공연해요",
     "Ilse DeLange zingt op dinsdag 1 december in... A. Goes · B. Baarn · C. Zwolle", size=20, gap=8)
e.ex("B1", "객관식", "C", "로빈슨 6회는 12월 6일 일요일이에요",
     "Aflevering 6 van Expeditie Robinson is op... A. zondag 29 november · B. zaterdag 5 december · C. zondag 6 december", size=20, gap=8)
e.ex("B1", "객관식", "C", "Pepernoot은 네덜란드 Spotify 일간 차트 22위예요",
     "Op Spotify Nederland staat Pepernoot op... A. nummer 1 · B. nummer 19 · C. nummer 22", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("상자 속 단어로 채우세요.")
e.para("stemmen · stembus · aflevering · kandidaat · finale · surprise", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "문장 완성", "stemmen", "stemmen = 투표하다",
     "Van 30 november tot 7 december kun je ___ voor de Top 2000.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "stembus", "stembus = 투표 버스",
     "De ___ rijdt van Delft naar Diepenheim.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "aflevering", "aflevering = 회차",
     "Zondag is er een nieuwe ___ van Robinson.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "kandidaten", "kandidaat 복수형: kandidaten",
     "Er zijn 19 ___ op het eiland.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "finale", "finale = 결승",
     "De ___ van Robinson is pas op 28 februari 2027.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "surprise", "surprise = 변장 선물(de)",
     "Ik maak een ___ met een gedicht van vier regels.", instr="빈칸 채우기", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("미래를 말할 때는 gaan + 부정사를 써요. 부정사는 문장 끝에 와요.")
e.ex("B1", "문장 완성", "winnen", "winnen의 부정사는 문장 끝에 와요: gaat … winnen",
     "Wie gaat Expeditie Robinson ___ (winnen), denk je?", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "stemmen", "stemmen의 부정사는 문장 끝에 와요: gaan … stemmen",
     "Wij gaan maandag voor de Top 2000 ___ (stemmen).", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "zingen", "zingen의 부정사는 문장 끝에 와요: gaat … zingen",
     "Zij gaat dinsdag in Café Baarends ___ (zingen).", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "maken", "maken의 부정사는 문장 끝에 와요: gaan … maken",
     "De kinderen gaan een surprise ___ (maken).", instr="빈칸 채우기", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "참/거짓 판단", "Waar", "맞음: 톱 10은 12월 7일에 발표돼요",
     "De top 10 hoor je op maandag 7 december. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.ex("B1", "참/거짓 판단", "Niet waar", "틀림: 토요일은 흐로닝언, 일요일은 디펜하임이에요",
     "De stembus is zaterdag in Diepenheim. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.ex("B2", "참/거짓 판단", "Niet waar", "틀림: 결승은 2027년 2월 28일이에요",
     "De finale van Expeditie Robinson is met Kerstmis. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　심층 읽기", "De Lucerna", "NIVEAU B2　Het minderheidskabinet in crisis　위기에 처한 소수 내각")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Kan het kabinet-Jetten blijven?", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Op 12 november was er crisis in Den Haag: D66 en CDA maakten een belastingplan met de oppositie — PRO en Volt — zonder hun regeringspartner VVD. De Tweede Kamer stemde eerst met 79 tegen 71 stemmen voor de aanpassing, en daarna met 76 tegen 74 voor het hele belastingplan. De VVD stemde tegen het plan van het eigen kabinet.")
f.para("VVD-leider Dilan Yesilgöz noemde het minderheidskabinet een «mislukt experiment» en eiste een nieuwe start. Vier dagen lang was er crisisoverleg: op het ministerie van Algemene Zaken, op landgoed Zwaluwenberg in Hilversum en in het Catshuis. Maandagavond 16 november was het vertrouwen hersteld: D66, VVD en CDA gaan samen door — zonder een vierde regeringspartij.")
f.para("Sybrand Buma, vicevoorzitter van de Raad van State en oud-leider van het CDA, wordt ongeveer een maand adviseur: hij helpt het kabinet en de Kamer om afspraken te maken over de begroting. Hij onderhandelt zelf niet. Er komt een pakket voor het midden- en kleinbedrijf, maar het bedrag staat nog niet vast.")
f.para("Het probleem blijft: de drie partijen hebben in de Tweede Kamer maar 66 van de 150 zetels. Voor elke begroting moeten zij stemmen zoeken bij de oppositie. En het belastingplan moet voor het einde van het jaar ook nog door de Eerste Kamer — daar hebben de drie partijen ook geen meerderheid.")
f.para("Tegelijk is er een ander verhaal in Nederland: het Sinterklaasfeest komt terug. Miljoenen mensen kijken naar het Sinterklaasjournaal, en de nieuwe Sinterklaas trekt een recordaantal kijkers. Een traditie leeft als mensen haar blijven vieren — zo schreef deze krant vorige week. December is een maand van twee verhalen: crisis in Den Haag, en feest in de huiskamer.")
f.head("WAT GEBEURT ER NU?", 25)
f.para("Half december stemt de Eerste Kamer over het belastingplan. De VVD-fractie daar heeft al laten weten vóór te willen stemmen. Het mkb-pakket krijgt pas cijfers bij de Voorjaarsnota van 2027, met een ruimere winstvrijstelling en een hogere energie- en milieu-aftrek.")
f.gloss("het minderheidskabinet 소수 내각 · de begroting 예산 · de meerderheid 다수 · het vertrouwen 신뢰 · de oppositie 야당.")
f.end_report()

# col 3: OEFENDATA chart + pro/contra box (sequential, measured)
ix = COLX[3]
rows = [
    ("Ik maak zelf een surprise", "38", 152),
    ("Ik koop een cadeau", "27", 108),
    ("Ik stem voor de Top 2000", "21", 84),
    ("Ik kijk Robinson", "14", 56),
]
cap = "OEFENDATA — verzonnen cijfers om mee te oefenen, geen echte enquête. Vraag: wat doe jij op pakjesavond? (100 jongeren)"
capcn = "연습용 데이터: 지어낸 숫자예요. 연습용일 뿐, 진짜 조사가 아니에요."
capcn_w = CW - 25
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
yy3 = p.para(ix + 22, yy3 + 18.5, capcn, 18.5, "sans", False, GREY, capcn_w, 1.32) + 6
print("P6 chart ends", 200 + ch, "content to", yy3)
by6 = 200 + ch + 26
bt = [
    ("Voor een minderheidskabinet: drie partijen beslissen snel, zonder een vierde partij.", "serif", False, INK, 21, 1.4),
    ("Tegen een minderheidskabinet: voor elke stemming moet je steun zoeken bij de oppositie.", "serif", False, INK, 21, 1.4),
    ("De krant kiest niet: lees, denk mee, en vorm je eigen mening.", "serif", False, INK, 21, 1.4),
]
bh = 62 + sum(len(wrap(t, "serif", False, 21, CW - 44)) * 29.5 + 8 for t, *_ in bt) + 16 + 30
p.rect(ix, by6, CW, bh, fill="#f0eee5")
yy3 = by6 + 16
p.text(ix + 22, yy3 + 26, "VOOR OF TEGEN?　찬성인가 반대인가", 21, "sans", True, OLIVE)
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
e.bridge("6면 그래프 (연습용 데이터)를 보고 답해요.")
e.ex("B2", "문장 완성", "38", "38명의 젊은이들이 직접 서프라이즈를 만들어요",
     "___ van de 100 jongeren maken zelf een surprise.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "27", "27명이 선물을 사요",
     "___ jongeren kopen een cadeau.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "65", "38 + 27 = 65",
     "Surprise en cadeau samen: ___ jongeren.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "21", "21명이 Top 2000에 투표해요",
     "___ jongeren stemmen voor de Top 2000.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "100", "그래프는 100명을 대상으로 해요: 38+27+21+14",
     "De grafiek telt in totaal ___ jongeren.", instr="빈칸 채우기", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("6면 기사를 읽고 올바른 답을 골라요.")
e.ex("B2", "객관식", "B", "하원은 76대 74로 세제 계획 전체를 통과시켰어요",
     "De Tweede Kamer stemde met 76 tegen 74 voor... A. het Sinterklaasjournaal · B. het belastingplan · C. de Top 2000", size=21.5, gap=9)
e.ex("B2", "객관식", "B", "VVD는 자기 내각의 예산에 반대 투표를 했어요",
     "De VVD stemde... A. voor het plan · B. tegen het plan · C. niet mee", size=21.5, gap=9)
e.ex("B2", "객관식", "C", "신뢰는 11월 16일 월요일 밤에 회복됐어요",
     "Het vertrouwen was hersteld op... A. 12 november · B. 13 november · C. maandag 16 november", size=21.5, gap=9)
e.ex("B2", "객관식", "A", "세 정당은 하원 150석 중 66석만을 차지하고 있어요",
     "De drie partijen hebben in de Tweede Kamer... A. 66 van de 150 zetels · B. 76 van de 150 zetels · C. 100 van de 150 zetels", size=21.5, gap=9)
e.ex("B2", "객관식", "B", "부마는 약 한 달 고문으로 채용됐어요",
     "Sybrand Buma wordt... A. minister · B. adviseur voor ongeveer een maand · C. leider van de VVD", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("상자 속 단어로 채우세요.")
e.para("minderheidskabinet · begroting · meerderheid · vertrouwen", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "문장 완성", "minderheidskabinet", "minderheidskabinet = 소수 내각",
     "D66, VVD en CDA vormen een ___: zij hebben geen meerderheid.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "begroting", "begroting = 예산",
     "Voor elke ___ moeten zij stemmen zoeken bij de oppositie.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "meerderheid", "meerderheid = 다수",
     "In de Eerste Kamer hebben de drie partijen ook geen ___.", instr="빈칸 채우기", size=21.5, gap=9)
e.ex("B2", "문장 완성", "vertrouwen", "vertrouwen = 신뢰",
     "Maandagavond 16 november was het ___ hersteld.", instr="빈칸 채우기", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("단어를 모아 올바른 문장을 만들어요.")
e.ex("B2", "문장 만들기", "Het kabinet blijft tot het einde van het jaar.", "주어 + 동사 + 시간",
     "het kabinet / blijft / tot het einde van het jaar → ___", instr="문장 만들기", size=21.5, gap=9)
e.ex("B2", "문장 만들기", "De VVD stemde tegen het belastingplan.", "주어 + 동사 + 목적어",
     "de vvd / stemde / tegen het belastingplan → ___", instr="문장 만들기", size=21.5, gap=9)
e.ex("B2", "문장 만들기", "Een traditie leeft als mensen haar blijven vieren.", "als절은 문장 끝에 와요",
     "een traditie / leeft / als mensen haar blijven vieren → ___", instr="문장 만들기", size=21.5, gap=9)
e.ex("B2", "문장 만들기", "Sybrand Buma wordt adviseur voor een maand.", "주어 + 동사 + 보어",
     "sybrand buma / wordt / adviseur voor een maand → ___", instr="문장 만들기", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
