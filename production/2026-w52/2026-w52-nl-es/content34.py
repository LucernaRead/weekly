# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　CULTURA", "De Lucerna", "NIVEAU A2 → B1　De Top 2000: de top 10　El top 10 del Top 2000")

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
f.gloss("de lijst la lista · de plek el puesto · de sprong el salto · uitverkocht agotado · het lichtkunstwerk la obra de arte lumínico.")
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
p.text(MX, ey + 28, "OEFENINGEN　EJERCICIOS DE LA PÁGINA 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　niveles mezclados: busca tu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lee el artículo de la página 3 y elige la respuesta correcta.")
e.ex("A2", "Opción única", "B", "La lista completa se anuncia el lunes 14 de diciembre",
     "De hele Top 2000-lijst werd bekend op... A. 7 december · B. 14 december · C. 24 december", size=20, gap=8)
e.ex("A2", "Opción única", "B", "La Openingsshow: el 24 de diciembre a las 23:00",
     "De Openingsshow is op... A. 14 december · B. 24 december, 23:00 uur · C. 31 december", size=20, gap=8)
e.ex("A2", "Opción única", "B", "Festival de la Luz: 19 obras lumínicas",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=20, gap=8)
e.ex("A2", "Opción única", "B", "«Jolene» pasa del 98 al 10",
     "«Jolene» steeg van plek 98 naar plek... A. 1 · B. 10 · C. 88", size=20, gap=8)
e.ex("A2", "Opción única", "B", "«Bohemian Rhapsody», n.º 1 por 23.ª vez",
     "«Bohemian Rhapsody» staat op nummer 1 voor de... A. 22e keer · B. 23e keer · C. 28e keer", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Completa con las palabras del recuadro.")
e.para("lijst · lichtkunstwerken · plek · sprong · café", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completar frases", "lijst", "lijst = la lista",
     "De hele ___ met 2000 liedjes is bekend sinds 14 december.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "lichtkunstwerken", "Plural de lichtkunstwerk: lichtkunstwerken",
     "Boven de grachten hangen 19 ___.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "plek", "plek = el puesto",
     "«Jolene» staat nu op ___ 10.", instr="Completar", size=20, gap=8)
e.ex("A2", "Completar frases", "sprong", "sprong = el salto",
     "Van 98 naar 10: dat is een grote ___.", instr="Completar", size=20, gap=8)
e.ex("A2", "Completar frases", "café", "café = el café (aquí, el Top 2000 Café)",
     "Het Top 2000 ___ in Hilversum is uitverkocht.", instr="Completar", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("Completa en perfecto (hebben/zijn + participio).")
e.ex("B1", "Completar frases", "hebben gestemd", "Perfecto de stemmen: hebben gestemd",
     "Veel luisteraars ___ (stemmen) op «Jolene».", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "heeft gestaan", "Perfecto de staan: heeft gestaan",
     "Queen ___ (staan) al 23 keer op nummer 1.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "zijn uitverkocht", "Perfecto de uitverkopen: zijn uitverkocht",
     "De kaarten voor het café ___ (uitverkopen) binnen drie kwartier.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "hebben meegezongen", "Perfecto: hebben meegezongen",
     "Veel kinderen ___ (zingen) mee met de liedjes van de Top 2000.", instr="Completar", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("Calcula con las cifras de la página 3.")
e.ex("B1", "Completar frases", "28", "El Top 2000 va por su 28.ª edición",
     "De Top 2000 is de ___e editie.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "19", "El Festival de la Luz tiene 19 obras",
     "Het Light Festival heeft ___ lichtkunstwerken.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "88", "98 menos 10 es 88",
     "«Jolene» stijgt 98 − 10 = ___ plekken.", instr="Completar", size=20, gap=8)
e.ex("B2", "Completar frases", "1981", "2000 menos 19 es 1981",
     "2000 − 19 = ___.", instr="Completar", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　DEPORTE", "De Lucerna", "NIVEAU B1　Schaatsen, voetbal en darts　Patinaje, fútbol y dardos")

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
f.gloss("de speelronde la jornada de liga · de stand la clasificación · de winterstop el parón invernal · de schaatsbaan la pista de patinaje · de finale la final.")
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
         "Jornada 16: Groningen 6–5 Feyenoord, el PSV lidera con 38 puntos."]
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
p.text(MX, ey + 28, "OEFENINGEN　EJERCICIOS DE LA PÁGINA 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　niveles mezclados: busca tu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lee el artículo de la página 4 y elige la respuesta correcta.")
e.ex("B1", "Opción única", "B", "Groningen venció al Feyenoord 6–5",
     "FC Groningen – Feyenoord werd... A. 5–6 · B. 6–5 · C. 6–6", size=20, gap=8)
e.ex("B1", "Opción única", "A", "El PSV venció al Telstar 4–1",
     "PSV won van Telstar met... A. 4–1 · B. 1–4 · C. 4–0", size=20, gap=8)
e.ex("B1", "Opción única", "B", "El Ajax venció al Cambuur 2–1",
     "Ajax won van SC Cambuur met... A. 2–0 · B. 2–1 · C. 1–2", size=20, gap=8)
e.ex("B1", "Opción única", "A", "Patinaje: empieza el 27 de diciembre en Thialf",
     "Het NK schaatsen begint op... A. 27 december · B. 28 december · C. 8 januari", size=20, gap=8)
e.ex("B1", "Opción única", "B", "Final de dardos: el 3 de enero",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Completa con las palabras del recuadro.")
e.para("speelronde · stand · winterstop · schaatsbaan · finale", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completar frases", "speelronde", "speelronde = la jornada de liga",
     "Groningen – Feyenoord 6–5 was in ___ 16.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "stand", "stand = la clasificación",
     "Na 16 ronden staat PSV bovenaan op de ___.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "winterstop", "winterstop = el parón invernal",
     "Tot 8 januari heeft de Eredivisie ___.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "schaatsbaan", "schaatsbaan = la pista de patinaje",
     "Thialf in Heerenveen is een bekende ___.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "finales", "finales = plural de finale",
     "Maandag 28 december zijn de ___ van het NK schaatsen.", instr="Completar", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("Completa en pasado (imperfecto neerlandés).")
e.ex("B1", "Completar frases", "won", "Pasado de winnen: won",
     "PSV ___ (winnen) met 4–1 van Telstar.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "verloor", "Pasado de verliezen: verloor",
     "Feyenoord ___ (verliezen) met 6–5 in Groningen.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "scoorde", "Pasado de scoren: scoorde",
     "Groningen ___ (scoren) zes keer tegen Feyenoord.", instr="Completar", size=20, gap=8)
e.ex("B2", "Completar frases", "reed", "Pasado de rijden: reed",
     "De allrounder ___ (rijden) de 5.000 meter in Thialf.", instr="Completar", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Verdadero o falso", "Waar", "Verdadero: el PSV tiene 38 puntos tras 16 jornadas",
     "PSV heeft na 16 ronden 38 punten. Waar of niet waar?", instr="Verdadero o falso", size=20, gap=8)
e.ex("B1", "Verdadero o falso", "Niet waar", "Falso: Groningen venció al Feyenoord 6–5",
     "Feyenoord won met 6–5 van Groningen. Waar of niet waar?", instr="Verdadero o falso", size=20, gap=8)
e.ex("B1", "Verdadero o falso", "Waar", "Verdadero: Twente–Sparta se aplazó",
     "FC Twente – Sparta is uitgesteld. Waar of niet waar?", instr="Verdadero o falso", size=20, gap=8)
e.ex("B1", "Verdadero o falso", "Waar", "Verdadero: el Mundial de dardos dura hasta el 3 de enero",
     "Het WK darts duurt tot 3 januari. Waar of niet waar?", instr="Verdadero o falso", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
