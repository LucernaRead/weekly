# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　Cultura", "De Lucerna", "NIVEAU A2 → B1　De Top 2000 en het licht　O Top 2000 e a luz")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Maandag: de hele Top 2000-lijst", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2 → B1")
f.para("Maandag 14 december is het zover: dan hoor je de hele Top 2000-lijst — alle 2000 liedjes. De stembus sloot op maandag 7 december om 16:00 uur. Diezelfde avond, tussen 17:00 en 18:00 uur, hoorde je de top 10.")
# NOTE (build-time): the top 10 itself is announced Mon 7 Dec 17:00 CET —
# after this file was written. If the list is fetched before the final
# render, replace the paragraph below with the actual top 10 (W50 promise 1).
f.para("De top 10 zelf stond bij het ter perse gaan nog niet vast — je leest hem in VOL.9. Wel vast: het is de 28e editie van de lijst der lijsten.")
f.para("De stembus reed door Nederland: van maandag 30 november 08:45 uur tot maandag 7 december 16:00 uur kon je stemmen — minimaal vijf en maximaal 35 nummers naar eigen keuze. De stembus haalde stemmen en verhalen op in het hele land.")
f.para("De uitzending begint op donderdag 24 december om 23:00 uur met de Openingsshow op NPO 1 — en loopt tot oudejaarsavond. Nieuw dit jaar: de tv-uitzending is voor het eerst continu te volgen via NPO 3. Vorig jaar stond «Bohemian Rhapsody» van Queen voor de 22e keer bovenaan.")
f.para("De Openingsshow heeft liveoptredens: Jett Rebel, Hannah Mae, Samuel Welten, Ladies of Soul, Sharon den Adel, Triggerfinger en CLOUSEAU brengen covers uit de Top 2000. Bart Arens verzorgt voor de tiende en laatste keer zijn mash-up. Elk jaar kijken en luisteren er circa 10 miljoen mensen naar de Top 2000.")
f.para("En het licht? Het Amsterdam Light Festival is de 15e editie: 19 lichtkunstwerken langs de grachten, elke avond verlicht van 16:30 tot 23:00 uur. Zaterdag 19 december is er een Light Night met extra programma. Ook in Maastricht en Valkenburg is het licht overal (pagina 2).")
f.para("En een afscheid: Jeroen Kramer (70) stopte op vrijdag 4 december na ruim twintig jaar als verslaggever van het Sinterklaasjournaal. «Het is mooi geweest», zei hij — en daarna kort: «Adios». Hij werkte met drie Sinterklazen en richt zich nu volledig op zijn muziek. Presentatrice Merel Westrik noemde het zijn «pepernoten-pensioen».")
f.head("DICKENS IN DECEMBER", 25)
f.para("Dickens in december: lees A Christmas Carol — het kerstverhaal uit 1843. Scrooge haat Kerstmis, tot drie geesten hem in één nacht laten zien wat hij was, wat hij is en wat hij kan worden. Op kerstochtend wordt hij wakker als een ander mens. Het boek verscheen op 19 december 1843 — Dickens schreef het in zes weken.")
f.head("MEER LICHT IN DECEMBER", 25)
f.para("En na het Light Festival? Het licht gaat door tot 17 januari in Amsterdam. En in Valkenburg branden de kaarsen in de grotten tot 30 december. December is de donkerste maand — en de maand met het meeste licht.")
f.head("LEZEN EN LUISTEREN", 25)
f.para("Twee dingen in december: maandag de hele Top 2000-lijst horen — en onderweg een liedje zingen. Lees A Christmas Carol van Dickens — en leer de woorden: de lijst, het lichtkunstwerk, het tijdslot.")
f.gloss("de lijst lista · het lichtkunstwerk obra de arte luminosa · het tijdslot faixa horária · het afscheid despedida · de stembus autocarro do voto.")
f.end_report()

# col 3: image + facts box (sequential, measured)
ix = COLX[3]
image(p, "gracht.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Een boot in een Amsterdamse gracht. Het Light Festival hangt 19 lichtkunstwerken boven het water — elke avond van 16:30 tot 23:00 uur.",
              "Foto: W. Punt / Anefo, Nationaal Archief — CC0")
facts = ["28e editie van de Top 2000.",
         "Top 10: maandag 7 december, 17:00–18:00 uur.",
         "Hele lijst: maandag 14 december.",
         "Uitzending: 24 december (23:00 uur) tot oudejaarsavond.",
         "Vorig jaar: «Bohemian Rhapsody» van Queen op nummer 1 — voor de 22e keer."]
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
p.text(MX, ey + 28, "OEFENINGEN　Exercícios da página 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Os níveis estão misturados; procura as respostas pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lê o artigo da página 3 e escolhe a resposta certa.")
e.ex("A2", "Escolha múltipla", "B", "A lista completa sai na segunda-feira, 14 de dezembro",
     "De hele Top 2000-lijst hoor je op... A. 7 december · B. 14 december · C. 24 december", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "A emissão começa a 24 de dezembro às 23:00",
     "De uitzending begint op... A. 14 december · B. 24 december, 23:00 uur · C. 31 december", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "O festival da luz tem 19 obras de arte luminosa",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "O festival Dickens é em Deventer",
     "Het Dickens Festijn is in... A. Gouda · B. Deventer · C. Haarlem", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "Jeroen Kramer foi repórter do Sinterklaasjournaal durante mais de vinte anos",
     "Jeroen Kramer stopte na... A. 10 jaar · B. ruim 20 jaar · C. 30 jaar", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Preencha com uma palavra da caixa.")
e.para("lijst · lichtkunstwerken · tijdslot · afscheid · stembus", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completar a frase", "lijst", "lijst = lista",
     "De ___ met 2000 liedjes hoor je op 14 december.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "lichtkunstwerken", "lichtkunstwerk plural: lichtkunstwerken",
     "Boven de grachten hangen 19 ___.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "tijdslot", "tijdslot = faixa horária",
     "Voor het Dickens Festijn heb je een kaartje met een ___ nodig.", instr="Preencher", size=20, gap=8)
e.ex("A2", "Completar a frase", "afscheid", "afscheid = despedida",
     "Jeroen Kramer nam ___ van het Sinterklaasjournaal.", instr="Preencher", size=20, gap=8)
e.ex("A2", "Completar a frase", "stembus", "stembus = autocarro do voto",
     "De ___ reed door Nederland: je kon er stemmen.", instr="Preencher", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("Completa com o presente perfeito (hebben/zijn).")
e.ex("B1", "Completar a frase", "heeft geschreven", "presente perfeito de schrijven",
     "Dickens ___ (schrijven) A Christmas Carol in zes weken.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "heeft gewerkt", "presente perfeito de werken: heeft gewerkt",
     "Jeroen Kramer ___ (werken) ruim twintig jaar bij het Sinterklaasjournaal.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "heeft gestaan", "presente perfeito de staan",
     "Queen ___ (staan) vorig jaar voor de 22e keer op nummer 1.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "hebben meegezongen", "presente perfeito de zingen",
     "Veel kinderen ___ (zingen) mee met de liedjes van de Top 2000.", instr="Preencher", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("Faz as contas: responde com os números da página 3.")
e.ex("B1", "Completar a frase", "28", "O Top 2000 vai na 28.ª edição",
     "De Top 2000 is de ___e editie.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "19", "O festival da luz tem 19 obras",
     "Het Light Festival heeft ___ lichtkunstwerken.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "34", "O festival Dickens vai na 34.ª edição",
     "Het Dickens Festijn is de ___e editie.", instr="Preencher", size=20, gap=8)
e.ex("B2", "Completar a frase", "1981", "2000 menos 19 é 1981",
     "2000 − 19 = ___.", instr="Preencher", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　Desporto", "De Lucerna", "NIVEAU B1　Speelronde 15, 16 en 17　Jornadas 15, 16 e 17")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P4-feature")
f.title("Speelronde 17: de laatste vóór de winterstop", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Speelronde 15 was een weekend met verrassingen. Koploper PSV won pas in de slotfase bij AZ: 1–2. Sven Mijnans maakte 0–1 tegen zijn oude club, Mexx Meerdink leek AZ in de blessuretijd nog een punt te bezorgen — en in de 98e minuut viel toch nog de 1–2.")
f.para("Feyenoord verloor verrassend met 1–0 bij hekkensluiter Willem II. Uitgerekend oud-Feyenoorder Devin Haen maakte de enige goal. Feyenoord wacht nu al negen officiële wedstrijden op een overwinning. Ajax won makkelijk met 4–0 van FC Utrecht — twee doelpunten van Tolu Arokodare.")
f.para("Verder in speelronde 15: Telstar – FC Groningen 1–1, Sparta – NEC 0–3, Fortuna Sittard – PEC Zwolle 0–0 en sc Heerenveen – SC Cambuur 2–1. ADO Den Haag – Excelsior ging niet door: afgelast.")
f.para("De stand na 15 ronden: PSV 35 punten, Ajax 32, FC Twente 30, sc Heerenveen 30, AZ 27 en Feyenoord 26. Zes clubs, negen punten verschil. Speelronde 16 is dit weekend, van zaterdag 12 tot zondag 13 december: zaterdag FC Utrecht – Fortuna Sittard (16:30 uur), sc Heerenveen – Go Ahead Eagles (18:45 uur) en PEC Zwolle – Excelsior (21:00 uur); zondag PSV – Telstar (12:15 uur), FC Groningen – Feyenoord en Willem II – ADO Den Haag (allebei 14:30 uur), AZ – NEC (16:45 uur) en Ajax – SC Cambuur (20:00 uur). FC Twente – Sparta is uitgesteld naar begin februari 2027.")
f.para("Speelronde 17 is volgend weekend, van vrijdag 18 tot zondag 20 december — de laatste volledige ronde vóór de winterstop. Vrijdag: Telstar – Willem II (20:00 uur). Zaterdag: Excelsior – AZ (16:30 uur), Fortuna Sittard – Sparta (18:45 uur) en FC Utrecht – sc Heerenveen (21:00 uur). Zondag: NEC – ADO Den Haag (12:15 uur), SC Cambuur – FC Groningen en Feyenoord – FC Twente (allebei 14:30 uur), Go Ahead Eagles – Ajax (16:45 uur) en PSV – PEC Zwolle (20:00 uur).")
f.para("Ook in december: de KNVB-beker. Woensdag 16 december: GVVV – Feyenoord (18:45 uur, in Veenendaal), HSV Hoek – AZ (20:00 uur) en PSV – Vitesse (21:00 uur). Donderdag 17 december: Excelsior '31 – NEC (18:45 uur). Eerder in de tweede ronde: Ajax won met 5–2 van FC Den Bosch. De loting voor de achtste finales was al op vrijdag 4 december.")
f.para("En darts: het WK in Alexandra Palace in Londen begon op vrijdag 11 december en duurt tot zondag 3 januari. Titelverdediger Luke Littler opent tegen Christian Kist. Er doen 18 Nederlanders mee. In deze week: Raymond van Barneveld tegen Gemma Hayter (woensdag 16 december, avondsessie), Dirk van Duijvenbode tegen Rudie van Staden (donderdag 17 december, middagsessie) en Michael van Gerwen tegen José Marques (vrijdag 18 december, avondsessie).")
f.para("Formule 1: Max Verstappen won zondag 6 december de Grand Prix van Abu Dhabi — zijn vijfde zege van het seizoen en zijn 76e Grand Prix-zege. Oscar Piastri werd tweede, kampioen Kimi Antonelli derde. Antonelli is kampioen met 442 punten, Verstappen tweede met 341. Schaatsen: in Thialf won Merel Conijn de 5.000 meter (6.49,92) en Isabel Grevelt verrassend de 1.000 meter — haar eerste wereldbekerzege. Metoděj Jílek reed een wereldrecord op de 10 kilometer: 12.23,47.")
f.gloss("de speelronde jornada · de stand classificação · de hekkensluiter último classificado · de blessuretijd tempo de compensação · de winterstop pausa de inverno.")
f.end_report()

# col 3: image + TO-FILL results box (sequential, measured)
ix = COLX[3]
image(p, "elftal1912.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Het Nederlands elftal in 1912. Oranje speelt al meer dan honderd jaar in het oranje — deze week is het speelronde 17, de laatste vóór de winterstop.",
              "Foto: Spaarnestad Photo / Wikimedia Commons — publiek domein")
facts = ["Speelronde 16 (12–13 december): wordt gespeeld na het ter perse gaan. Uitslagen: nog niet bekend.",
         "Zaterdag: FC Utrecht – Fortuna Sittard, sc Heerenveen – Go Ahead Eagles, PEC Zwolle – Excelsior.",
         "Zondag: PSV – Telstar, FC Groningen – Feyenoord, Willem II – ADO Den Haag, AZ – NEC, Ajax – SC Cambuur.",
         "De uitslagen lees je in VOL.9.",
         "À hora do fecho, a jornada 16 ainda não tinha começado; os resultados saem no próximo número, VOL.9."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32 + 30
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "SPEELRONDE 16: NOG ONBEKEND", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

# ---- P4 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Exercícios da página 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Os níveis estão misturados; procura as respostas pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lê o artigo da página 4 e escolhe a resposta certa.")
e.ex("B1", "Escolha múltipla", "B", "O PSV ganhou 2–1 fora ao AZ",
     "PSV won bij AZ met... A. 1–0 · B. 1–2 · C. 2–1", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "O Feyenoord perdeu 1–0 fora com o Willem II",
     "Feyenoord verloor bij Willem II met... A. 0–1 · B. 1–0 · C. 1–1", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "O Ajax venceu o Utrecht por 4–0",
     "Ajax won van FC Utrecht met... A. 2–0 · B. 4–0 · C. 4–2", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "O jogo da taça GVVV–Feyenoord é a 16 de dezembro",
     "GVVV – Feyenoord in de beker is op... A. 16 december · B. 17 december · C. 20 december", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "A final do mundial de dardos é a 3 de janeiro",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Preencha com uma palavra da caixa.")
e.para("speelronde · stand · hekkensluiter · blessuretijd · winterstop", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completar a frase", "speelronde", "speelronde = jornada",
     "Feyenoord – FC Twente is de topper van ___ 17.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "stand", "stand = classificação",
     "Na 15 ronden staat PSV bovenaan op de ___.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "hekkensluiter", "hekkensluiter = último classificado",
     "Willem II is de ___: de laatste van de competitie.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "blessuretijd", "blessuretijd = tempo de compensação",
     "Meerdink maakte in de ___ nog 1–1.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "winterstop", "winterstop = pausa de inverno",
     "Speelronde 17 is de laatste ronde vóór de ___.", instr="Preencher", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("Completa com o passado.")
e.ex("B1", "Completar a frase", "won", "passado de winnen: won",
     "PSV ___ (winnen) pas in de slotfase bij AZ.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "maakte", "passado de maken: maakte",
     "Devin Haen ___ (maken) de enige goal tegen Feyenoord.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "scoorde", "passado de scoren: scoorde",
     "Tolu Arokodare ___ (scoren) twee keer tegen FC Utrecht.", instr="Preencher", size=20, gap=8)
e.ex("B2", "Completar a frase", "reed", "passado de rijden: reed",
     "Jílek ___ (rijden) een wereldrecord op de 10 kilometer.", instr="Preencher", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Verdadeiro: o PSV tem 35 pontos após 15 jornadas",
     "PSV heeft na 15 ronden 35 punten. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Niet waar", "Falso: o Feyenoord perdeu 0–1, não ganhou",
     "Feyenoord won met 1–0 van Willem II. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Verdadeiro: o jogo ADO Den Haag–Excelsior foi cancelado",
     "ADO Den Haag – Excelsior is afgelast. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Verdadeiro: o mundial de dardos dura até 3 de janeiro",
     "Het WK darts duurt tot 3 januari. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
