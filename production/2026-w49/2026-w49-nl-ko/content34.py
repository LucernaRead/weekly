# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　문화", "De Lucerna", "NIVEAU A2 → B1　Sinterklaasliedjes en een nieuwe Sint　신터클라스 노래와 새로운 신터클라스")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Sinterklaasliedjes in de hitlijst", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2 → B1")
f.para("In de Single Top 100 van week 47 hoor je Sinterklaas: Pepernoot van Pietje Fernando en De Club van Sinterklaas staat op nummer 41. Pietengym, van De Club van Sinterklaas en Danspiet, komt nieuw binnen op nummer 57. En Zie ginds komt de stoomboot van Alles Kids staat op nummer 94.")
f.para("Ook de kerstliedjes klimmen: Last Christmas van Wham! gaat van nummer 20 naar nummer 13, en All I Want for Christmas Is You van Mariah Carey van nummer 38 naar nummer 30. Bovenaan staat nog steeds Babydoll van Jamie Miller.")
f.para("De liedjes horen bij het Sinterklaasjournaal: elke dag om 18:00 uur op NPO Zapp, met presentatrice Merel Westrik. Dit jaar is er een nieuwe Sinterklaas: acteur Gijs Naber. Hij volgt Stefan de Walle op, die de rol vijftien jaar speelde.")
f.para("De eerste aflevering trok 2,3 miljoen kijkers — een record. Vorig jaar keken er 1,7 miljoen mensen naar de eerste aflevering. Het is het 26e seizoen van het Sinterklaasjournaal. Op vrijdag 4 december is de laatste gewone aflevering; zaterdag 5 december volgt het jaaroverzicht.")
f.para("En na pakjesavond? Dan is het tijd voor de kerstlichten: de Winter Efteling is open van 16 november tot 31 januari, en het Amsterdam Light Festival toont lichtkunst boven de grachten. December begint met muziek — en eindigt met licht.")
f.head("LEZEN EN LUISTEREN", 25)
f.para("Twee dingen in december: 's avonds om 18:00 uur het Sinterklaasjournaal kijken, en onderweg een liedje zingen. Zing Pepernoot mee — en leer de woorden: pepernoot, stoomboot, verlanglijstje.")
f.gloss("de hitlijst 차트 · klimmen 오르다 · binnenkomen 차트에 새로 진입하다 · de presentatrice 여성 진행자 · het seizoen 시즌.")
f.end_report()

# col 3: image + facts box (sequential, measured)
ix = COLX[3]
image(p, "gracht.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Een boot in een Amsterdamse gracht. Boven de grachten hangen in december de lichtkunstwerken van het Light Festival.",
              "Foto: W. Punt / Anefo, Nationaal Archief — CC0")
facts = ["Pepernoot: nummer 41 in de Single Top 100 (week 47).",
         "Pietengym: nieuw op nummer 57; Zie ginds komt de stoomboot: nummer 94.",
         "Eerste aflevering Sinterklaasjournaal: 2,3 miljoen kijkers — een record (vorig jaar 1,7 miljoen).",
         "Stefan de Walle speelde Sinterklaas vijftien jaar; Gijs Naber volgt hem op.",
         "Winter Efteling: 16 november tot 31 januari."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "SINTERKLAAS IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　3면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에　수준이 섞여 있으니 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("3면 기사를 읽고 정답을 고르세요.")
e.ex("A2", "객관식", "B", "Pepernoot은 47주 차트 41위예요",
     "Pepernoot staat in week 47 op... A. nummer 13 · B. nummer 41 · C. nummer 94", size=20, gap=8)
e.ex("A2", "객관식", "B", "Pietengym은 57위로 새로 진입했어요",
     "Pietengym komt nieuw binnen op... A. nummer 41 · B. nummer 57 · C. nummer 30", size=20, gap=8)
e.ex("A2", "객관식", "A", "Last Christmas는 20위에서 13위로 올랐어요",
     "Last Christmas gaat van nummer 20 naar... A. nummer 13 · B. nummer 30 · C. nummer 41", size=20, gap=8)
e.ex("A2", "객관식", "C", "Jamie Miller의 Babydoll이 여전히 1위예요",
     "Bovenaan de Single Top 100 staat... A. Mariah Carey · B. Wham! · C. Jamie Miller", size=20, gap=8)
e.ex("A2", "객관식", "B", "첫 회는 230만 명이 시청했고, 기록이에요",
     "De eerste aflevering trok... A. 1,7 miljoen kijkers · B. 2,3 miljoen kijkers · C. 3 miljoen kijkers", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("상자 속 단어로 채우세요.")
e.para("hitlijst · klimmen · binnenkomen · presentatrice · seizoen", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "문장 완성", "hitlijst", "hitlijst = 차트",
     "Pepernoot staat in de ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "klimt", "klimmen의 현재형: klimt",
     "Last Christmas ___ van nummer 20 naar nummer 13.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "komt", "binnenkomen: komt binnen",
     "Pietengym ___ nieuw binnen op nummer 57.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "presentatrice", "presentatrice = 여성 진행자",
     "Merel Westrik is de ___ van het Sinterklaasjournaal.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "seizoen", "seizoen = 시즌",
     "Het is het 26e ___ van het Sinterklaasjournaal.", instr="빈칸 채우기", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("현재완료로 채워요 (hebben/zijn).")
e.ex("B1", "문장 완성", "is opgevolgd", "opvolgen의 수동태 현재완료: is opgevolgd",
     "Stefan de Walle ___ (opvolgen) door Gijs Naber.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "getrokken", "trekken의 현재완료: heeft getrokken",
     "De eerste aflevering heeft 2,3 miljoen kijkers ___ (trekken).", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "is geklommen", "klimmen은 zijn을 써요: is geklommen",
     "Last Christmas ___ (klimmen) van nummer 20 naar nummer 13.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "meegezongen", "zingen의 현재완료: hebben meegezongen",
     "Veel kinderen hebben Pepernoot ___ (zingen).", instr="빈칸 채우기", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("계산해 보세요: 3면 숫자로 답하세요.")
e.ex("B1", "문장 완성", "7", "7계단 상승, 20위에서 13위로",
     "Van nummer 20 naar nummer 13: ___ plaatsen omhoog.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "8", "8계단 상승, 38위에서 30위로",
     "Van nummer 38 naar nummer 30: ___ plaatsen omhoog.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "0,6", "2.3 − 1.7 = 0.6",
     "Van 1,7 naar 2,3 miljoen kijkers: ___ miljoen meer.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장 완성", "98", "41 + 57 = 98",
     "Pepernoot (41) en Pietengym (57): samen ___.", instr="빈칸 채우기", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　스포츠", "De Lucerna", "NIVEAU B1　Speelronde 15, de beker en Thialf　15라운드, 컵 대회와 티알프")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P4-feature")
f.title("Speelronde 15 en schaatsen in Thialf", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Speelronde 13 was een doelpuntrijk weekend: 36 doelpunten in negen wedstrijden, en geen enkel gelijkspel. PSV won met 1–4 bij NEC en staat bovenaan met 29 punten. Ajax won met 3–0 van ADO en heeft 28 punten. FC Twente heeft 27 punten, AZ 26 en Feyenoord 25.")
f.para("De grootste verrassing was Feyenoord – Excelsior: 2–3 in De Kuip. Ook Sparta verloor ruim: 1–5 tegen AZ. Verder: FC Utrecht – Cambuur 2–3, Telstar – PEC Zwolle 1–3, FC Groningen – Heerenveen 1–3, FC Twente – Willem II 2–1 en Go Ahead Eagles – Fortuna Sittard 0–1.")
f.para("Speelronde 14 is dit weekend, van vrijdag 27 tot zondag 29 november. Zondag om 14:30 uur is het Feyenoord – Ajax in De Kuip: de Klassieker. De uitslagen stonden bij het ter perse gaan nog niet vast — zie het kader hiernaast.")
f.para("Speelronde 15 is volgend weekend, van vrijdag 4 tot zondag 6 december. Zaterdagavond om 20:00 uur is de topper AZ – PSV in Alkmaar — op pakjesavond. Zondag om 14:30 uur speelt Ajax thuis tegen FC Utrecht.")
f.para("Ook de KNVB-beker gaat door: de tweede ronde is van dinsdag 1 tot donderdag 3 december. Donderdag om 21:00 uur speelt Ajax thuis tegen FC Den Bosch. Feyenoord, AZ, PSV en NEC spelen later, op 16 en 17 december, omdat zij in Europa spelen.")
f.para("En in Heerenveen is het schaatsen: van vrijdag 4 tot zondag 6 december is de wereldbeker in Thialf. Er zijn de 500, 1000 en 1500 meter, de massastart en de gemengde aflossing — en als enige keer dit seizoen de 5000 meter voor vrouwen en de 10000 meter voor mannen.")
f.para("Europees voetbal in december is pas daarna: dinsdag 8 december speelt Feyenoord in Stavanger tegen Viking (18:45 uur), woensdag 9 december speelt PSV thuis tegen Atlético Madrid (21:00 uur). Donderdag 10 december is de Europa League: AZ – Sturm Graz en Ararat-Armenia – NEC, allebei om 18:45 uur.")
f.head("DE STAND NA 13 RONDEN", 25)
f.para("PSV 29 punten, Ajax 28, FC Twente 27, AZ 26, Feyenoord 25. Vijf clubs, vier punten verschil. Zondag in De Kuip kan de top veranderen — als Ajax wint en PSV punten morst, is Ajax de nieuwe koploper.")
f.gloss("de speelronde 라운드 · de stand 순위표 · de topper 빅매치 · de massastart 매스스타트 · de beker 컵 대회.")
f.end_report()

# col 3: image + TO-FILL results box (sequential, measured)
ix = COLX[3]
image(p, "elftal1912.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Het Nederlands elftal in 1912. Oranje speelt al meer dan honderd jaar in het oranje — deze week is het schaatsen in Thialf en voetbal in de Eredivisie.",
              "Foto: Spaarnestad Photo / Wikimedia Commons — publiek domein")
facts = ["Speelronde 14 (27–29 november): uitslagen ter perse nog niet bekend. Feyenoord – Ajax: zondag 29 november, 14:30 uur, De Kuip.",
         "Champions League, speelronde 5 (dinsdag 24 november): Real Madrid – PSV; Feyenoord – FC Porto. Uitslagen: nog niet bekend.",
         "Europa League, speelronde 5 (donderdag 26 november): Sparta Praag – AZ; NEC – Stade Rennais. Uitslagen: nog niet bekend.",
         "Speelronde 15 (4–6 december): wordt gespeeld na het ter perse gaan. Uitslagen: nog niet bekend.",
         "이 결과들은 마감 때까지 아직 나오지 않았어요. 발표되면 추가할게요."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32 + 30
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "UITSLAGEN: NOG ONBEKEND", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

# ---- P4 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　4면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에　수준이 섞여 있으니 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("4면 기사를 읽고 정답을 고르세요.")
e.ex("B1", "객관식", "C", "PSV는 13라운드 뒤 29점으로 에레디비시 선두예요",
     "PSV staat bovenaan met... A. 25 punten · B. 28 punten · C. 29 punten", size=20, gap=8)
e.ex("B1", "객관식", "B", "페예노르트는 같은 도시 라이벌 엑셀시오르에게 2–3으로 졌어요",
     "Feyenoord verloor met 2–3 van... A. Ajax · B. Excelsior · C. AZ", size=20, gap=8)
e.ex("B1", "객관식", "A", "AZ는 원정에서 스파르타를 5–1로 크게 이겼어요",
     "AZ won met 1–5 van... A. Sparta · B. Twente · C. Cambuur", size=20, gap=8)
e.ex("B1", "객관식", "B", "네덜란드 더비는 11월 29일 일요일이에요",
     "De Klassieker is op... A. zaterdag 28 november · B. zondag 29 november · C. zaterdag 5 december", size=20, gap=8)
e.ex("B1", "객관식", "B", "AZ–PSV는 팍예스아폰트 토요일 20:00예요",
     "AZ – PSV is op... A. vrijdag 4 december · B. zaterdag 5 december, 20:00 uur · C. zondag 6 december", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("상자 속 단어로 채우세요.")
e.para("speelronde · stand · topper · beker · massastart", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "문장 완성", "topper", "topper = 빅매치",
     "AZ – PSV is de ___ van zaterdagavond.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "stand", "stand = 순위표",
     "Na 13 ronden staat PSV bovenaan op de ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "speelronde", "speelronde = 라운드",
     "Feyenoord – Ajax is de wedstrijd van ___ 14.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "beker", "beker = 컵 대회",
     "Ajax speelt donderdag in de ___ tegen FC Den Bosch.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "massastart", "massastart = 매스스타트",
     "In Thialf is er ook de ___: alle schaatsers starten samen.", instr="빈칸 채우기", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("과거형으로 채워요.")
e.ex("B1", "문장 완성", "won", "winnen 과거형: won",
     "PSV ___ (winnen) met 1–4 bij NEC.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "verloor", "verliezen의 과거형: verloor",
     "Feyenoord ___ (verliezen) met 2–3 van Excelsior.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "speelde", "spelen 과거형: speelde",
     "Ajax ___ (spelen) 3–0 tegen ADO.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장 완성", "scoorde", "scoren의 과거형: scoorde",
     "PSV ___ (scoren) vier keer bij NEC.", instr="빈칸 채우기", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "참/거짓 판단", "Waar", "맞음: PSV는 13라운드 뒤 29점이에요",
     "PSV heeft na 13 ronden 29 punten. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.ex("B1", "참/거짓 판단", "Niet waar", "틀림: 페예노르트는 2–3으로 졌어요",
     "Feyenoord won met 2–3 van Excelsior. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.ex("B1", "참/거짓 판단", "Waar", "맞음: AZ–PSV, 12월 5일 토요일 20:00",
     "AZ – PSV is op zaterdag 5 december om 20:00 uur. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.ex("B1", "참/거짓 판단", "Waar", "맞음: 티알프 월드컵은 12월 4–6일이에요",
     "De wereldbeker in Thialf is van 4 tot 6 december. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
