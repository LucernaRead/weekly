# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　Культура", "De Lucerna", "NIVEAU A2 → B1　De Top 2000: de top 10　Десятка Top 2000")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("De top 10 is bekend: Jolene springt", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2 → B1")
f.para("Het is bekend: de top 10 van de 28e Top 2000. Maandag 7 december maakte NPO Radio 2 de tien liedjes bekend en maandag 14 december volgde de hele lijst met alle 2000 nummers. Bovenaan staat opnieuw «Bohemian Rhapsody» van Queen — voor de 23e keer.")
f.para("De top 10: 1. «Bohemian Rhapsody» (Queen), 2. «Piano Man» (Billy Joel), 3. «Hotel California» (Eagles), 4. «Fix You» (Coldplay), 5. «Black» (Pearl Jam), 6. «Avond» (Boudewijn de Groot), 7. «Roller Coaster» (Danny Vera), 8. «Stairway to Heaven» (Led Zeppelin), 9. «Wish You Were Here» (Pink Floyd), 10. «Jolene» (Dolly Parton).")
f.para("De grootste sprong is van «Jolene»: vorig jaar plek 98, nu plek 10 — 88 plekken omhoog, voor het eerst in de top 10. Dolly Parton overleed in augustus; veel luisteraars stemden daarna op haar lied. Twee Nederlanders staan in de top 10: Boudewijn de Groot op 6 en Danny Vera op 7.")
f.para("De uitzending begint op donderdag 24 december om 23:00 uur met de Openingsshow op NPO 1. Om middernacht start de lijst met nummer 2000, «Touch Me» van The Doors, en hij loopt tot oudejaarsavond. Nieuw dit jaar: op tv is de uitzending voor het eerst de hele week continu te volgen via NPO 3.")
f.para("Het Top 2000 Café in Beeld & Geluid in Hilversum is al vol: zaterdag 12 december waren de kaarten voor alle 168 uur binnen drie kwartier uitverkocht. Er is plaats voor ongeveer 25.200 bezoekers. Volgens de organisatie kijken en luisteren er elk jaar circa 10 miljoen mensen naar de Top 2000.")
f.para("En buiten? De kerstmarkten sluiten dit weekend: Magisch Maastricht op het Vrijthof en de Christmas Village op het Museumplein in Amsterdam zijn open tot zondag 27 december. Het Amsterdam Light Festival blijft langer: tot 17 januari hangen er 19 lichtkunstwerken boven de grachten, elke avond van 16:30 tot 23:00 uur.")
f.para("Nog een getal uit de hele lijst: er staan 265 Nederlandstalige liedjes in, geteld in de volledige lijst van 14 december. Het hoogste is «Avond» van Boudewijn de Groot, op plek 6.")
f.head("WAAROM STEEDS QUEEN?", 25)
f.para("Waarom staat «Bohemian Rhapsody» bijna elk jaar bovenaan? Het lied is lang, iedereen kent de woorden en het past bij december: samen zingen in de keuken. De top 4 is dit jaar precies dezelfde als vorig jaar. Alleen «Jolene» breekt de vaste volgorde — dat maakt de lijst dit jaar bijzonder.")
f.head("MEER LICHT IN DECEMBER", 25)
f.para("December is de donkerste maand — en de maand met het meeste licht: kerstmarkten, lichtkunst boven de grachten en een radio die de hele week aan staat.")
f.para("De lijst is meer dan muziek: luisteraars vertellen waarom een liedje belangrijk voor hen is. Elk liedje heeft een verhaal.")
f.head("LUISTEREN EN MEEZINGEN", 25)
f.para("Twee dingen deze week: donderdagavond naar de Openingsshow kijken — en vrijdag om middernacht het eerste liedje horen. Leer de woorden: de lijst, de plek, de sprong.")
f.gloss("de lijst список, чарт · de plek место · de sprong рывок вверх · uitverkocht распродано · het lichtkunstwerk инсталляция света.")
f.end_report()

# col 3: image + facts box (sequential, measured)
ix = COLX[3]
image(p, "fietsen.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Fietsen in Amsterdam in de winter. Het Light Festival hangt 19 lichtkunstwerken boven de grachten — elke avond van 16:30 tot 23:00 uur.",
              "Foto: Dersh / Wikimedia Commons — publiek domein")
facts = ["28e editie van de Top 2000.",
         "Top 10 bekend: maandag 7 december. Hele lijst: maandag 14 december.",
         "Nummer 1: «Bohemian Rhapsody» — voor de 23e keer.",
         "«Jolene»: van plek 98 naar plek 10.",
         "Nummer 2000: «Touch Me» van The Doors."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 76
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "TOP 2000 IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Упражнения, с. 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на с. 8　Уровни перемешаны; ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Прочитайте статью на с. 3 и выберите верный ответ.")
e.ex("A2", "Выбор ответа", "B", "Полный список — в понедельник, 14 декабря",
     "De hele Top 2000-lijst werd bekend op... A. 7 december · B. 14 december · C. 24 december", size=20, gap=8)
e.ex("A2", "Выбор ответа", "B", "Шоу открытия 24 декабря в 23:00",
     "De Openingsshow is op... A. 14 december · B. 24 december, 23:00 uur · C. 31 december", size=20, gap=8)
e.ex("A2", "Выбор ответа", "B", "На фестивале света 19 инсталляций",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=20, gap=8)
e.ex("A2", "Выбор ответа", "B", "Jolene поднялась с 98-го места на 10-е",
     "«Jolene» steeg van plek 98 naar plek... A. 1 · B. 10 · C. 88", size=20, gap=8)
e.ex("A2", "Выбор ответа", "B", "Bohemian Rhapsody — № 1 в 23-й раз",
     "«Bohemian Rhapsody» staat op nummer 1 voor de... A. 22e keer · B. 23e keer · C. 28e keer", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Заполните пропуски словами из рамки.")
e.para("lijst · lichtkunstwerken · plek · sprong · café", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Дополните предложение", "lijst", "lijst = список, чарт",
     "De hele ___ met 2000 liedjes is bekend sinds 14 december.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "lichtkunstwerken", "Мн. ч. от lichtkunstwerk: lichtkunstwerken",
     "Boven de grachten hangen 19 ___.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "plek", "plek = место, позиция",
     "«Jolene» staat nu op ___ 10.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "sprong", "sprong = рывок вверх",
     "Van 98 naar 10: dat is een grote ___.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "café", "café = кафе (здесь: Top 2000 Café)",
     "Het Top 2000 ___ in Hilversum is uitverkocht.", instr="Заполните пропуск", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("Дополните перфектом (hebben/zijn).")
e.ex("B1", "Дополните предложение", "hebben gestemd", "Перфект от stemmen: hebben gestemd",
     "Veel luisteraars ___ (stemmen) op «Jolene».", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "heeft gestaan", "Перфект от staan: heeft gestaan",
     "Queen ___ (staan) al 23 keer op nummer 1.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "zijn uitverkocht", "Перфект от uitverkopen: zijn uitverkocht",
     "De kaarten voor het café ___ (uitverkopen) binnen drie kwartier.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "hebben meegezongen", "Перфект от zingen: hebben meegezongen",
     "Veel kinderen ___ (zingen) mee met de liedjes van de Top 2000.", instr="Заполните пропуск", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("Посчитайте: отвечайте числами со с. 3.")
e.ex("B1", "Дополните предложение", "28", "Top 2000 проходит в 28-й раз",
     "De Top 2000 is de ___e editie.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "19", "На фестивале света 19 инсталляций",
     "Het Light Festival heeft ___ lichtkunstwerken.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "88", "98 минус 10 равно 88",
     "«Jolene» stijgt 98 − 10 = ___ plekken.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B2", "Дополните предложение", "1981", "2000 минус 19 равно 1981",
     "2000 − 19 = ___.", instr="Заполните пропуск", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　Спорт", "De Lucerna", "NIVEAU B1　Schaatsen, voetbal en darts　Коньки, футбол и дартс")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1630, tag="P4-feature")
f.title("Winterstop voor voetbal, ijs in Thialf", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Speelronde 16, op zaterdag 12 en zondag 13 december, gaf een uitslag om te onthouden: FC Groningen – Feyenoord werd 6–5. Elf doelpunten in één wedstrijd! PSV won met 4–1 van Telstar en Ajax met 2–1 van SC Cambuur. AZ verloor thuis met 0–1 van NEC.")
f.para("Alle uitslagen van speelronde 16: FC Utrecht – Fortuna Sittard 1–0, sc Heerenveen – Go Ahead Eagles 3–0, PEC Zwolle – Excelsior 0–2, PSV – Telstar 4–1, FC Groningen – Feyenoord 6–5, Willem II – ADO Den Haag 0–0, AZ – NEC 0–1 en Ajax – SC Cambuur 2–1. FC Twente – Sparta Rotterdam is uitgesteld vanwege het Europese programma van Twente.")
f.para("De stand na speelronde 16: PSV 38 punten, Ajax 35 en sc Heerenveen 33. FC Twente heeft 30 punten, maar speelde één wedstrijd minder. In acht wedstrijden vielen 26 doelpunten — meer dan drie per wedstrijd.")
f.para("Speelronde 17, van vrijdag 18 tot zondag 20 december, was de laatste ronde vóór de winterstop. Daarna is er tot vrijdag 8 januari geen Eredivisie. PSV gaat als koploper de winterstop in, met 41 punten; Ajax heeft er 36 en sc Heerenveen 34. Deze week is het voetbal dus stil — en dat is goed nieuws voor het schaatsen.")
f.para("Zondag 27 december begint in Thialf in Heerenveen het NK Allround & Sprint. De allrounders rijden zondag de 500 meter, de vrouwen ook de 3.000 meter en de mannen de 5.000 meter. De sprinters rijden hun eerste 500 en 1.000 meter. Maandag 28 december volgen de finales, met onder meer de 1.500 meter en de 10.000 meter voor de mannen.")
f.para("Er staat meer op het spel dan de Nederlandse titels: in Thialf zijn ook startbewijzen te verdienen voor het EK Allround & Sprint, van 8 tot 10 januari op dezelfde baan. Sprinter Jenning de Boo, die eerder een sleutelbeen brak, richt zich op dit NK. Na de eerste dag, zondag 27 december, leiden Gioya Lancee en Marcel Bosker het allroundklassement, voor Joy Beune en Chris Huizinga. Bij de sprinters leiden Angel Daleman (74,030 punten) en Jenning de Boo, voor Suzanne Schulting en Joep Wennemars.")
f.para("En darts: het WK in Alexandra Palace in Londen duurt tot zondag 3 januari. Er doen 18 Nederlanders mee, met Gian van Veen als tweede geplaatste en Michael van Gerwen als zesde. De tweede ronde liep van zondag 20 tot woensdag 23 december; met Kerstmis is er pauze en zondag 27 december gaat het verder met de derde ronde. Zes Nederlanders zijn door naar ronde 3: Gian van Veen, Michael van Gerwen, Kevin Doets, Jermaine Wattimena, Niels Zonneveld en Raymond van Barneveld.")
f.para("Zo ziet de sportweek eruit: maandag tot woensdag darts, donderdag tot zaterdag kerst aan tafel — en zondag schaatsen in Thialf én darts in Londen. Het voetbal slaapt tot 8 januari.")
f.para("Waarom is schaatsen zo groot in Nederland? Het land heeft veel water: kanalen en meren. Thialf is de bekendste baan: wereldbeker, NK en EK op dezelfde baan.")
f.para("Allround of sprint: wat is het verschil? Een allrounder rijdt alle afstanden, van 500 meter tot 10.000 meter, en de punten van alle afstanden tellen samen. Een sprinter rijdt alleen de korte afstanden: twee keer 500 en twee keer 1.000 meter. Snel of lang — in Thialf kan het allebei.")
f.para("Het voetbal begint weer op vrijdag 8 januari met speelronde 18.")
f.gloss("de speelronde тур чемпионата · de stand турнирная таблица · de winterstop зимняя пауза · de schaatsbaan каток · de finale финал.")
f.end_report()

# col 3: image + TO-FILL results box (sequential, measured)
ix = COLX[3]
image(p, "elftal1912.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Het Nederlands elftal in 1912. Deze week is het voetbal stil: de Eredivisie heeft winterstop tot 8 januari.",
              "Foto: Spaarnestad Photo / Wikimedia Commons — publiek domein")
facts = ["Zaterdag 12 december: Utrecht – Fortuna 1–0, Heerenveen – Go Ahead 3–0, PEC – Excelsior 0–2.",
         "Zondag 13 december: PSV – Telstar 4–1, Groningen – Feyenoord 6–5, Willem II – ADO 0–0.",
         "Ook zondag: AZ – NEC 0–1 en Ajax – Cambuur 2–1.",
         "FC Twente – Sparta: uitgesteld (Europees programma).",
         "16-й тур: «Гронинген» — «Фейеноорд» 6:5, PSV лидирует с 38 очками."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32 + 30
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "UITSLAGEN RONDE 16", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

# ---- P4 exercises ----
ey = 1680
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Упражнения, с. 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на с. 8　Уровни перемешаны; ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Прочитайте статью на с. 4 и выберите верный ответ.")
e.ex("B1", "Выбор ответа", "B", "«Гронинген» обыграл «Фейеноорд» 6:5",
     "FC Groningen – Feyenoord werd... A. 5–6 · B. 6–5 · C. 6–6", size=20, gap=8)
e.ex("B1", "Выбор ответа", "A", "PSV обыграл «Телстар» 4:1",
     "PSV won van Telstar met... A. 4–1 · B. 1–4 · C. 4–0", size=20, gap=8)
e.ex("B1", "Выбор ответа", "B", "«Аякс» обыграл «Камбюр» 2:1",
     "Ajax won van SC Cambuur met... A. 2–0 · B. 2–1 · C. 1–2", size=20, gap=8)
e.ex("B1", "Выбор ответа", "A", "NK по конькам стартует 27 декабря в Thialf",
     "Het NK schaatsen begint op... A. 27 december · B. 28 december · C. 8 januari", size=20, gap=8)
e.ex("B1", "Выбор ответа", "B", "Финал ЧМ по дартсу — 3 января",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Заполните пропуски словами из рамки.")
e.para("speelronde · stand · winterstop · schaatsbaan · finale", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Дополните предложение", "speelronde", "speelronde = тур чемпионата",
     "Groningen – Feyenoord 6–5 was in ___ 16.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "stand", "stand = турнирная таблица",
     "Na 16 ronden staat PSV bovenaan op de ___.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "winterstop", "winterstop = зимняя пауза",
     "Tot 8 januari heeft de Eredivisie ___.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "schaatsbaan", "schaatsbaan = каток",
     "Thialf in Heerenveen is een bekende ___.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "finales", "finales = мн. ч. от finale (финал)",
     "Maandag 28 december zijn de ___ van het NK schaatsen.", instr="Заполните пропуск", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("Дополните прошедшим временем.")
e.ex("B1", "Дополните предложение", "won", "Прошедшее от winnen: won",
     "PSV ___ (winnen) met 4–1 van Telstar.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "verloor", "Прошедшее от verliezen: verloor",
     "Feyenoord ___ (verliezen) met 6–5 in Groningen.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополните предложение", "scoorde", "Прошедшее от scoren: scoorde",
     "Groningen ___ (scoren) zes keer tegen Feyenoord.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B2", "Дополните предложение", "reed", "Прошедшее от rijden: reed",
     "De allrounder ___ (rijden) de 5.000 meter in Thialf.", instr="Заполните пропуск", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Верно или неверно", "Waar", "Верно: у PSV 38 очков после 16 туров",
     "PSV heeft na 16 ronden 38 punten. Waar of niet waar?", instr="Верно или неверно", size=20, gap=8)
e.ex("B1", "Верно или неверно", "Niet waar", "Неверно: «Гронинген» выиграл 6:5",
     "Feyenoord won met 6–5 van Groningen. Waar of niet waar?", instr="Верно или неверно", size=20, gap=8)
e.ex("B1", "Верно или неверно", "Waar", "Верно: матч «Твенте» — «Спарта» отложен",
     "FC Twente – Sparta is uitgesteld. Waar of niet waar?", instr="Верно или неверно", size=20, gap=8)
e.ex("B1", "Верно или неверно", "Waar", "Верно: ЧМ по дартсу длится по 3 января",
     "Het WK darts duurt tot 3 januari. Waar of niet waar?", instr="Верно или неверно", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
