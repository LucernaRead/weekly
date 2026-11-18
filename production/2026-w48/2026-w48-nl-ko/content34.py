# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　문화", "De Lucerna", "NIVEAU A2 → B1　Een week na de intocht　도착 일주일 후")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Een week na de intocht: de schoen en het boek", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2 → B1")
f.para("Een week geleden kwam Sinterklaas aan in Nederland: zaterdag 14 november in Grave, een vestingstad aan de Maas in Noord-Brabant, en zondag 15 november in Amsterdam — de 88e editie. Burgemeester Marieke Moorman ontving hem in Grave; in Amsterdam kreeg hij de sleutel van de stad.")
f.para("Nu is het de tijd van de schoen: elke avond een wortel voor het paard Ozosnel en een verlanglijstje in de schoen. Het Sinterklaasjournaal is er elke dag om 18:00 uur op NPO Zapp, met presentatrice Merel Westrik.")
f.para("November is ook de maand van Heel Nederland Leest: heel Nederland leest dit jaar Het diner van Herman Koch, uit 2009. Het boek is gratis af te halen in de bibliotheek, ook als je geen lid bent. Er is ook een grootletterboek, een Makkelijk Lezen-editie, een e-book en een luisterboek.")
f.para("En zondag 29 november is het de eerste zondag van de advent: vier zondagen tot Kerstmis, op vrijdag 25 december. In de bibliotheek zijn er leeskringen — ook voor mensen die Nederlands leren.")
f.head("LEZEN EN KIJKEN", 25)
f.para("Twee dingen in november: 's avonds om 18:00 uur het Sinterklaasjournaal kijken, en overdag een boek lezen. Neem Het diner mee naar huis en praat erover met vrienden: samen lezen is leuker dan alleen lezen.")
f.para("En wie zijn schoen zet, kan er een verlanglijstje in doen — of een tekening. Sinterklaas leest alles.")
f.gloss("de vestingstad 요새 도시 · ontvangen 맞이하다 · de sleutel 열쇠 · de editie 회 · de advent 대림절.")
f.end_report()

# col 3: image + facts box (sequential, measured)
ix = COLX[3]
image(p, "gracht.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Een boot in een Amsterdamse gracht. In Amsterdam begon de intocht bij De Omval en reed Sinterklaas te paard naar het Leidseplein.",
              "Foto: W. Punt / Anefo, Nationaal Archief — CC0")
facts = ["Landelijke intocht: zaterdag 14 november, Grave, Maaskade, vanaf 12:00 uur op tv.",
         "Amsterdam: zondag 15 november, boot 10:15 uur, stoet 13:00 uur, 88e editie.",
         "Sinterklaasjournaal: elke dag 18:00 uur, NPO Zapp, met Merel Westrik.",
         "Eerste zondag van de advent: zondag 29 november; Kerstmis is op vrijdag 25 december."]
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
e.ex("A2", "객관식", "B", "전국 도착은 흐라버에서 열려요",
     "De landelijke intocht was in... A. Amsterdam · B. Grave · C. Utrecht", size=20, gap=8)
e.ex("A2", "객관식", "B", "흐라버 도착은 12:00부터 TV에서 봐요",
     "De intocht in Grave is op tv vanaf... A. 18:00 uur · B. 12:00 uur · C. 20:45 uur", size=20, gap=8)
e.ex("A2", "객관식", "C", "암스테르담 배는 10:15에 데 옴발에 도착해요",
     "De boot in Amsterdam kwam aan om... A. 12:00 uur · B. 13:00 uur · C. 10:15 uur", size=20, gap=8)
e.ex("A2", "객관식", "A", "암스테르담 도착은 88회째예요",
     "De intocht in Amsterdam was de... A. 88e editie · B. 26e editie · C. 30e editie", size=20, gap=8)
e.ex("A2", "객관식", "B", "『Het diner』는 도서관에서 무료로 가져갈 수 있어요",
     "Het diner is gratis af te halen in... A. de boekwinkel · B. de bibliotheek · C. het museum", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("상자 속 단어로 채우세요.")
e.para("vestingstad · ontvangen · sleutel · editie · advent", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "문장 완성", "vestingstad", "vestingstad = 요새 도시",
     "Grave is een oude ___ aan de Maas.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "ontving", "ontvangen의 과거형: ontving",
     "Burgemeester Moorman ___ Sinterklaas in Grave.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "sleutel", "sleutel = 열쇠",
     "Sinterklaas kreeg de ___ van de stad.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "editie", "editie = 회",
     "Het was de 88e ___ van de Amsterdamse intocht.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "advent", "advent = 대림절",
     "Zondag 29 november is de eerste zondag van de ___.", instr="빈칸 채우기", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("현재완료로 채우세요. 조동사 hebben/zijn에 주의하세요.", w=358.75)  # W47 fix3 D6: 窄 40px 使句末 。 回上一行（原断行 。 独占一行）
e.ex("B1", "문장 완성", "is aangekomen", "aankomen은 zijn을 써요: is aangekomen",
     "Sinterklaas ___ (aankomen) in Grave.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "heeft ontvangen", "ontvangen의 완료형: heeft ontvangen",
     "De burgemeester ___ (ontvangen) Sinterklaas.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "is gevaren", "varen은 zijn과 함께: is gevaren",
     "De boot ___ (varen) van De Omval naar het Scheepvaartmuseum.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "hebben gelezen", "lezen 완료형: hebben gelezen",
     "Veel mensen ___ (lezen) Het diner in november.", instr="빈칸 채우기", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("계산해 보세요: 3면 숫자로 답하세요.")
e.ex("B1", "문장 완성", "1", "11월 14일부터 15일까지는 1일",
     "Van zaterdag 14 tot zondag 15 november: ___ dag.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "5", "13:00 퍼레이드부터 18:00 뉴스까지 5시간이에요",
     "Van 13:00 tot 18:00 uur: ___ uur.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "12", "11월 23일부터 12월 5일까지 12일이 걸려요",
     "Van 23 november tot 5 december: ___ dagen.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장 완성", "17", "『Het diner』는 2009년 작품: 2026년이면 17년 전이에요",
     "Het diner is uit 2009; in 2026 is dat ___ jaar geleden.", instr="빈칸 채우기", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　스포츠", "De Lucerna", "NIVEAU B1　Europees voetbal en de Klassieker　유럽 축구와 네덜란드 더비")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P4-feature")
f.title("Europees voetbal en de Klassieker", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Op dinsdag 24 november is het Europees voetbal: PSV speelt in Madrid tegen Real Madrid en Feyenoord speelt thuis in De Kuip tegen FC Porto. Beide wedstrijden beginnen om 21:00 uur. Het is de vijfde wedstrijd in de groepsfase van de Champions League.")
f.para("Voor Feyenoord is het een drukke week in De Kuip: zaterdag 21 november thuis tegen Excelsior, dinsdag tegen FC Porto en zondag 29 november thuis tegen Ajax. Drie wedstrijden in negen dagen — allemaal in Rotterdam.")
f.para("Zondag 29 november om 14:30 uur is het Feyenoord – Ajax: de Klassieker, de grootste wedstrijd van Nederland. Na twaalf wedstrijden staat PSV bovenaan met 26 punten; Feyenoord en Ajax hebben allebei 25 punten. De winnaar van de Klassieker doet bovenaan mee.")
f.para("Speelronde 14 begint vrijdag 27 november: Groningen speelt om 20:00 uur thuis tegen Willem II. Zaterdag speelt PSV om 18:45 uur thuis tegen Go Ahead Eagles en speelt Excelsior om 16:30 uur thuis tegen Telstar. Zondag speelt ADO om 12:15 uur thuis tegen Utrecht. Maandagavond 16 november viel in Berlijn de beslissing in groep 2 van de Nations League: Oranje speelde tegen Duitsland.")
f.head("DE STAND IN DE EREDIVISIE", 25)
f.para("PSV 26 punten, Feyenoord 25, Ajax 25. Drie clubs, één punt verschil. Zondag in De Kuip is dus bijna een finale — de Klassieker beslist wie bovenaan blijft.")
f.gloss("de groepsfase 조별 리그 · de klassieker 네덜란드 더비 · thuis 홈 · uit 원정 · de stand 순위표.")
f.end_report()

# col 3: image + programme box (sequential, measured)
ix = COLX[3]
image(p, "kinderdijk.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "De molens van Kinderdijk, in Zuid-Holland — dezelfde provincie als De Kuip in Rotterdam, waar zondag de Klassieker is.",
              "Foto: Nationaal Archief — CC0")
facts = ["Dinsdag 24 november, 21:00 uur: Real Madrid – PSV, Madrid; Feyenoord – FC Porto, Rotterdam.",
         "Feyenoord speelt drie keer in De Kuip: 21 november Excelsior, 24 november FC Porto, 29 november Ajax.",
         "Speelronde 12: Heerenveen – Feyenoord 5–3; Cambuur – PSV 2–5; Twente – Ajax 2–2.",
         "Stand Eredivisie na 12 ronden: PSV 26, Feyenoord 25, Ajax 25 punten.",
         "Speelronde 14: zaterdag Excelsior – Telstar 16:30 uur; zondag Feyenoord – Ajax 14:30 uur."]
sy3 = cy3 + 24
# W47 fix5 D11: top reserve was 62 but box-top -> first baseline is really
# 16 (pad) + 52 (title block) + 21 (para y-offset) = 89; the 27px shortfall
# put the last baseline 6.89px below the box bottom. With 89 the simulated
# last baseline sits 617.89 below the top and sh=638 leaves 20.11px below it.
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32 + 30
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "HET PROGRAMMA", 24, "sans", True, OLIVE)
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
e.ex("B1", "객관식", "B", "레알 마드리드–PSV는 11월 24일 화요일이에요",
     "Real Madrid – PSV is op... A. maandag 23 november · B. dinsdag 24 november · C. zondag 29 november", size=20, gap=8)
e.ex("B1", "객관식", "C", "화요일에 페예노르트는 홈에서 포르투와 맞붙어요",
     "Feyenoord speelt dinsdag thuis tegen... A. Ajax · B. Excelsior · C. FC Porto", size=20, gap=8)
e.ex("B1", "객관식", "B", "페예노르트–아약스는 11월 29일 일요일이에요",
     "Feyenoord – Ajax is op... A. zaterdag 28 november · B. zondag 29 november · C. dinsdag 24 november", size=20, gap=8)
e.ex("B1", "객관식", "A", "에레디비시 14라운드는 11월 27일 금요일에 시작해요",
     "Speelronde 14 begint op... A. vrijdag 27 november · B. zaterdag 28 november · C. maandag 23 november", size=20, gap=8)
e.ex("B1", "객관식", "B", "PSV는 캄뷔르에 2–5로 이겼다",
     "PSV won met 2–5 van... A. Feyenoord · B. Cambuur · C. Ajax", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("상자 속 단어로 채우세요. 동사 형태에 주의하세요.")
e.para("groepsfase · klassieker · thuis · uit · stand", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "문장 완성", "groepsfase", "groepsfase = 조별 리그",
     "Dinsdag is de vijfde wedstrijd in de ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "klassieker", "klassieker = 네덜란드 더비",
     "Feyenoord – Ajax heet de ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "thuis", "thuis = 홈",
     "Feyenoord speelt ___ in De Kuip.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "uit", "uit = 원정",
     "PSV speelt dinsdag ___ in Madrid.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "stand", "stand = 순위표",
     "Op de ___ staat PSV bovenaan met 26 punten.", instr="빈칸 채우기", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("과거형이나 완료형으로 채우세요.")
e.ex("B1", "문장 완성", "speelde", "spelen 과거형: speelde",
     "Cambuur ___ (spelen) 2–5 tegen PSV.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "won", "winnen 과거형: won",
     "PSV ___ (winnen) met 2–5 van Cambuur.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "verloor", "verliezen의 과거형: verloor",
     "Feyenoord ___ (verliezen) met 5–3 bij Heerenveen.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장 완성", "speelden", "spelen의 과거형 복수: speelden",
     "Twente en Ajax ___ (spelen) 2–2 gelijk.", instr="빈칸 채우기", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "참/거짓 판단", "Waar", "맞아요: 레알 마드리드–PSV는 화요일 21:00예요",
     "Real Madrid – PSV begint dinsdag om 21:00 uur. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.ex("B1", "참/거짓 판단", "Niet waar", "틀렸어요: 페예노르트는 일요일에 아약스와 경기해요",
     "Feyenoord speelt zondag tegen Real Madrid. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.ex("B1", "참/거짓 판단", "Niet waar", "거짓: PSV는 26점으로 에레디비시 선두",
     "PSV staat onderaan in de Eredivisie. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.ex("B1", "참/거짓 판단", "Waar", "참: 헤렌베인은 페예노르트에 5–3으로 이겼다",
     "Heerenveen won met 5–3 van Feyenoord. Waar of niet waar?", instr="참 / 거짓", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
