# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　Kultur", "De Lucerna", "NIVEAU A2 → B1　Gouda bij Kaarslicht en Dickens　Gouda bij Kaarslicht und Dickens")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Licht in de donkerste maand", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2 → B1")
f.para("Vrijdag 11 december is het Gouda bij Kaarslicht: de 71e editie. Van 14:00 tot 22:00 uur is de binnenstad vol muziek, zang en kaarsen. Duizenden kaarsen staan in de ramen rond de Markt.")
f.para("Het hoogtepunt is de ceremonie bij de kerstboom: van 19:00 tot 20:00 uur, dit jaar voor de Waag — het stadhuis wordt gerenoveerd tot medio 2027. Rond 19:50 uur tellen we samen af, dan ontsteken we de lichtjes in de boom.")
f.para("De boom is een geschenk van de Noorse zusterstad Kongsberg, 20 tot 30 meter hoog. De traditie is er sinds 1956: het oudste lichtfeest van Nederland. Elk jaar komen er ongeveer 20.000 bezoekers.")
f.para("Zaterdag 12 en zondag 13 december is er ook het Dickens Festijn in Deventer: de 34e editie, van 10:00 tot 17:00 uur in het Bergkwartier. Honderden personages uit de boeken van Charles Dickens lopen door de straten. Een kaartje kost 7,50 euro online, 9 euro aan de deur; kinderen tot 7 jaar zijn gratis.")
f.para("En de muziek? In de hitlijst van week 48, de Nederlandse Top 40, staat Babydoll van Jamie Miller nog steeds op nummer 1. Flower In A Hurricane stijgt tien plaatsen naar nummer 7. Last Christmas van Wham! en All I Want for Christmas Is You van Mariah Carey staan deze week nog niet in de Top 40. Op Spotify stond Babydoll op 28 november ook op nummer 1 — met Last Christmas op 4 en Mariah Carey op 5. December klinkt als Kerstmis.")
f.head("DICKENS LEZEN", 25)
f.para("Lees A Christmas Carol van Charles Dickens — het kerstverhaal uit 1843. Ebenezer Scrooge is een vrek die Kerstmis haat, tot de geest van zijn oude zakenpartner Jacob Marley hem bezoekt — en daarna drie geesten: van het Verleden, het Heden en de Toekomst. Op kerstochtend wordt Scrooge wakker als een ander mens. Dickens schreef het boek in zes weken; het verscheen op 19 december 1843.")
f.head("MEER LICHT IN DECEMBER", 25)
f.para("En na Gouda? Het licht gaat door. Het Amsterdam Light Festival hangt tot 17 januari lichtkunstwerken boven de grachten. En in Valkenburg is er een kerstmarkt in de grotten, tot 30 december. December is de donkerste maand — en de maand met het meeste licht.")
f.head("LEZEN EN LUISTEREN", 25)
f.para("Twee dingen in december: vrijdagavond naar Gouda kijken — de ceremonie is ook live te zien op Omroep West — en onderweg een liedje zingen. Lees A Christmas Carol van Dickens — en leer de woorden: kaarslicht, zusterstad, kerstboom.")
f.gloss("de kaars = Kerze · het kaarslicht = Kerzenlicht · ontsteken = anzünden · de zusterstad = Partnerstadt · de hitlijst = Hitliste.")
f.end_report()

# col 3: image + facts box (sequential, measured)
ix = COLX[3]
image(p, "gracht.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Een boot in een Amsterdamse gracht. In december is het licht overal: op het water, in de ramen — en vrijdag in Gouda.",
              "Foto: W. Punt / Anefo, Nationaal Archief — CC0")
facts = ["Gouda bij Kaarslicht: vrijdag 11 december, 14:00–22:00 uur, 71e editie.",
         "Ceremonie bij de boom: 19:00–20:00 uur, voor de Waag; de lichtjes gaan rond 19:50 uur aan.",
         "Boom uit Kongsberg (Noorwegen): 20 tot 30 meter; ongeveer 20.000 bezoekers.",
         "Dickens Festijn Deventer: 12 en 13 december, 10:00–17:00 uur, 34e editie.",
         "Kaartje Dickens: 7,50 euro online, 9 euro aan de deur; kinderen tot 7 jaar gratis."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 76
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "GOUDA IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Übungen Seite 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Die Aufgaben können Niveaus mischen; nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lesen Sie den Artikel auf Seite 3 und wählen Sie die richtige Antwort.")
e.ex("A2", "Mehrfachauswahl", "B", "Gouda bij Kaarslicht ist am Freitag, 11. Dezember",
     "Gouda bij Kaarslicht is op... A. 10 december · B. 11 december · C. 13 december", size=20, gap=8)
e.ex("A2", "Mehrfachauswahl", "B", "Die Zeremonie ist dieses Jahr vor dem Waag",
     "De ceremonie bij de boom is... A. voor het stadhuis · B. voor de Waag · C. in de kerk", size=20, gap=8)
e.ex("A2", "Mehrfachauswahl", "C", "Der Baum kommt aus Kongsberg in Norwegen",
     "De boom komt uit... A. Zweden · B. Denemarken · C. Noorwegen", size=20, gap=8)
e.ex("A2", "Mehrfachauswahl", "B", "Das Dickens-Festijn ist in Deventer",
     "Het Dickens Festijn is in... A. Gouda · B. Deventer · C. Haarlem", size=20, gap=8)
e.ex("A2", "Mehrfachauswahl", "A", "Eine Karte für Dickens kostet online 7,50 Euro",
     "Een kaartje voor Dickens kost online... A. 7,50 euro · B. 9 euro · C. 10 euro", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Ergänzen Sie mit den Wörtern aus dem Kasten.")
e.para("kaars · kaarslicht · ontsteken · zusterstad · hitlijst", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Sätze vervollständigen", "kaarsen", "kaars, Plural: kaarsen",
     "In de ramen staan duizenden ___.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "Kaarslicht", "kaarslicht = Kerzenlicht",
     "Gouda bij ___ is het oudste lichtfeest van Nederland.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "af", "aftellen: tellen af (trennbares Verb)",
     "Rond 19:50 uur tellen wij samen ___ (aftellen).", instr="Ergänzen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "zusterstad", "zusterstad = Partnerstadt",
     "Kongsberg is de ___ van Gouda.", instr="Ergänzen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "hitlijst", "hitlijst = Hitliste",
     "Babydoll staat op nummer 1 in de ___.", instr="Ergänzen", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("Ergänzen Sie im Perfekt (hebben/zijn).")
e.ex("B1", "Sätze vervollständigen", "heeft gevierd", "Perfekt von vieren: heeft gevierd",
     "Gouda ___ (vieren) dit feest al 71 keer.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "is gekomen", "komen mit zijn: is gekomen",
     "De boom ___ (komen) uit Noorwegen.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "is geklommen", "klimmen mit zijn: is geklommen",
     "Flower In A Hurricane ___ (klimmen) naar nummer 7.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "hebben meegezongen", "Perfekt von zingen: hebben meegezongen",
     "Veel kinderen ___ (zingen) mee met de liedjes.", instr="Ergänzen", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("Rechnen Sie: Antworten Sie mit den Zahlen von Seite 3.")
e.ex("B1", "Sätze vervollständigen", "71", "Gouda bij Kaarslicht ist die 71. Ausgabe",
     "Gouda bij Kaarslicht is de ___e editie.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "34", "Das Dickens-Festijn ist die 34. Ausgabe",
     "Het Dickens Festijn is de ___e editie.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "6", "Vom 7. auf den 1. Platz sind es 6 Plätze",
     "Het verschil tussen nummer 7 en nummer 1 is ___ plaatsen.", instr="Ergänzen", size=20, gap=8)
e.ex("B2", "Sätze vervollständigen", "37", "71 minus 34 ist 37",
     "71 − 34 = ___.", instr="Ergänzen", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　Sport", "De Lucerna", "NIVEAU B1　Speelronde 16 en Europa　Der 16. Spieltag und Europa")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P4-feature")
f.title("Een Europese week en speelronde 16", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Speelronde 14 was een weekend met negen wedstrijden — en de Klassieker: Feyenoord – Ajax 1–1 in De Kuip. Julian Brandt maakte in de 4e minuut 0–1, Luciano Valente maakte in de 8e minuut gelijk. In de 67e minuut stopte Maarten Paes een strafschop van Nacho Ferri.")
f.para("PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten. FC Twente won met 0–1 bij NEC en heeft 30 punten. Ajax heeft 29 punten, AZ 27 en Feyenoord 26 — zesde.")
f.para("Verder in speelronde 14: FC Groningen – Willem II 1–1, Excelsior – Telstar 1–0, SC Cambuur – Sparta 2–2, ADO Den Haag – FC Utrecht 3–4, Fortuna Sittard – Heerenveen 1–2 en PEC Zwolle – AZ 1–1.")
f.para("In Europa was het een zwarte dinsdag: Real Madrid – PSV 5–1 en Feyenoord – FC Porto 0–1. PSV stond bij rust nog met 0–1 voor, door een strafschop van Ivan Perišić — daarna scoorde Real vijf keer. Feyenoord verloor door een eigen doelpunt in de 2e minuut. Donderdag was beter: Sparta Praag – AZ 2–4, een comeback van 0–2 naar 2–4! en NEC – Stade Rennais 3–1. NEC heeft nu 10 punten, AZ 9.")
f.para("Speelronde 15 is dit weekend, van vrijdag 4 tot zondag 6 december. Zaterdagavond om 20:00 uur is de topper AZ – PSV in Alkmaar. Zondag om 14:30 uur speelt Ajax thuis tegen FC Utrecht. De uitslagen stonden bij het ter perse gaan nog niet vast — zie het kader hiernaast.")
f.para("Speelronde 16 is volgend weekend, van zaterdag 12 tot zondag 13 december. Zaterdag: FC Utrecht – Fortuna Sittard 16:30 uur, Heerenveen – Go Ahead Eagles 18:45 uur, PEC Zwolle – Excelsior 21:00 uur. Zondag: PSV – Telstar 12:15 uur, FC Groningen – Feyenoord 14:30 uur, Willem II – ADO Den Haag 14:30 uur, AZ – NEC 16:45 uur en Ajax – SC Cambuur 20:00 uur. FC Twente – Sparta hoort ook bij speelronde 16, maar die wedstrijd is uitgesteld naar begin februari 2027 — de exacte speeldatum volgt eind december.")
f.para("Europees voetbal in december: dinsdag 8 december speelt Feyenoord in Stavanger tegen Viking (18:45 uur), woensdag 9 december speelt PSV thuis tegen Atlético Madrid (21:00 uur). Donderdag 10 december is de Europa League: AZ – Sturm Graz en Ararat-Armenia – NEC, allebei om 18:45 uur.")
f.head("DE STAND NA 14 RONDEN", 25)
f.para("PSV 32 punten, FC Twente 30, Ajax 29, AZ 27, SC Heerenveen 27, Feyenoord 26. Zes clubs, zes punten verschil. Zondag in Groningen kan de top veranderen — als Feyenoord wint en PSV punten morst, komt Feyenoord dichterbij.")
f.gloss("de speelronde = Spieltag · de stand = Tabelle · de topper = Spitzenspiel · de strafschop = Elfmeter · de comeback = Aufholjagd.")
f.end_report()

# col 3: image + TO-FILL results box (sequential, measured)
ix = COLX[3]
image(p, "elftal1912.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Het Nederlands elftal in 1912. Oranje speelt al meer dan honderd jaar in het oranje — deze week is het Europees voetbal en speelronde 16.",
              "Foto: Spaarnestad Photo / Wikimedia Commons — publiek domein")
facts = ["Speelronde 15 (4–6 december): wordt gespeeld na het ter perse gaan. Uitslagen: nog niet bekend. Topper: AZ – PSV, zaterdag 5 december, 20:00 uur.",
         "Wereldbeker schaatsen, Thialf (4–6 december): uitslagen ter perse nog niet bekend. Jenning de Boo mist Thialf: gebroken sleutelbeen.",
         "Formule 1-finale, Abu Dhabi (zondag 6 december): uitslag ter perse nog niet bekend. Antonelli is al kampioen (427 punten); Verstappen is tweede (316 punten).",
         "3voor12 Song van het Jaar (vrijdag 4 december): de winnaar wordt op het festival bekend — ter perse nog niet bekend.",
         "Bis Redaktionsschluss standen diese Ergebnisse noch nicht fest; sie werden nachgetragen, sobald sie bekannt sind."]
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
p.text(MX, ey + 28, "OEFENINGEN　Übungen Seite 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Die Aufgaben können Niveaus mischen; nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lesen Sie den Artikel auf Seite 4 und wählen Sie die richtige Antwort.")
e.ex("B1", "Mehrfachauswahl", "C", "Der PSV führt nach 14 Spieltagen mit 32 Punkten",
     "PSV staat bovenaan met... A. 29 punten · B. 30 punten · C. 32 punten", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "B", "Das niederländische Derby endete 1–1",
     "Feyenoord – Ajax eindigde in... A. 0–0 · B. 1–1 · C. 2–2", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "B", "Real Madrid hat den PSV mit 5–1 geschlagen",
     "Real Madrid – PSV eindigde in... A. 1–5 · B. 5–1 · C. 0–1", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "A", "AZ hat auswärts bei Sparta Prag mit 4–2 gewonnen",
     "AZ won in Praag met... A. 2–4 · B. 4–2 · C. 0–2", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "B", "PSV–Atlético ist am Mittwoch, 9. Dezember, 21:00 Uhr",
     "PSV – Atlético is op... A. dinsdag 8 december · B. woensdag 9 december, 21:00 uur · C. donderdag 10 december", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Ergänzen Sie mit den Wörtern aus dem Kasten.")
e.para("speelronde · stand · topper · strafschop · comeback", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Sätze vervollständigen", "topper", "topper = Spitzenspiel",
     "AZ – PSV is de ___ van zaterdagavond.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "stand", "stand = Tabelle",
     "Na 14 ronden staat PSV bovenaan op de ___.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "speelronde", "speelronde = Spieltag",
     "Feyenoord – Ajax was de wedstrijd van ___ 14.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "strafschop", "strafschop = Elfmeter",
     "Maarten Paes stopte een ___ van Nacho Ferri.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "comeback", "comeback = Aufholjagd",
     "AZ maakte in Praag een ___: van 0–2 naar 2–4.", instr="Ergänzen", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("Ergänzen Sie in der Vergangenheit.")
e.ex("B1", "Sätze vervollständigen", "won", "Vergangenheit von winnen: won",
     "PSV ___ (winnen) met 4–0 van Go Ahead Eagles.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "maakte", "Vergangenheit von maken: maakte",
     "Julian Brandt ___ (maken) in de 4e minuut 0–1.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "verloor", "Vergangenheit von verliezen: verloor",
     "Feyenoord ___ (verliezen) met 0–1 van FC Porto.", instr="Ergänzen", size=20, gap=8)
e.ex("B2", "Sätze vervollständigen", "scoorde", "Vergangenheit von scoren: scoorde",
     "Real Madrid ___ (scoren) vijf keer na rust.", instr="Ergänzen", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Richtig oder falsch", "Waar", "Richtig: Der PSV hat nach 14 Spieltagen 32 Punkte",
     "PSV heeft na 14 ronden 32 punten. Waar of niet waar?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Niet waar", "Falsch: 1–1 ist ein Unentschieden, kein Sieg",
     "Feyenoord won met 1–1 van Ajax. Waar of niet waar?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Waar", "Richtig: NEC hat nach fünf Europapokalspielen 10 Punkte",
     "NEC heeft na vijf Europese wedstrijden 10 punten. Waar of niet waar?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Waar", "Richtig: Der Weltcup in Thialf ist vom 4. bis 6. Dezember",
     "De wereldbeker in Thialf is van 4 tot 6 december. Waar of niet waar?", instr="Richtig oder falsch", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
