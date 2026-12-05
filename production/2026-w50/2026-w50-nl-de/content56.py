# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　Jugend", "De Lucerna", "NIVEAU B1　Elmer, de Top 2000 en Robinson　Elmer, die Top 2000 und Robinson")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Stemmen, zingen, overleven", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Vrijdag 4 december is het 3voor12 Song van het Jaar-festival in TivoliVredenburg in Utrecht: IJSLAND, De Staat, J.Bernardt, IDA en Milolaathetlukken spelen live. Stemmen kan vanaf 9 november — op het festival hoor je welk liedje het Song van het Jaar is.")
f.para("De 3voor12 Award 2026, de juryprijs voor het beste Nederlandse album, ging naar Elmer — voor het album MAN, OH MAN! Elmer is de 23e winnaar van de prijs. Een album winnen is iets anders dan een liedje winnen: de Song van het Jaar kies jij, de Award kiest een jury.")
f.para("En de Top 2000? Stemmen kan tot maandag 7 december 16:00 uur. Zaterdag 12 december om 10:00 uur begint de kaartverkoop voor het Top 2000 Café in Hilversum. Vorig jaar waren de kaarten snel weg — wil je erbij zijn, zet dan je wekker.")
f.para("Zondagavond om 20:00 uur is er een nieuwe aflevering van Expeditie Robinson op RTL 4: aflevering 7. Negentien kandidaten begonnen op 1 november op een eiland in Maleisië; na vier afleveringen zijn er drie uit: Maxime Meiland, Eliyha Altena en Omar Souidi. De finale is pas op 28 februari 2027.")
f.para("Wie wint er, denk je? Praat erover met je vrienden — in het Nederlands. Overleven op een eiland is ook een gesprek: wie is sterk, wie is slim, wie vertrouw je?")
f.head("JONGEREN EN DE MUZIEK", 25)
f.para("Stemmen is kiezen: welk liedje hoort in jouw Top 2000? En welk album is het beste van het jaar? Vraag het je vrienden — en stem samen.")
f.box("ZO STEM JE MEE", [
    ("1. Stem tot 7 december op NPO Radio 2 (bis 7. Dezember bei NPO Radio 2 abstimmen)", "serif", False, INK, 21, 1.36),
    ("2. Koop je kaartje voor het Café op 12 december, 10:00 uur (Karte für das Café am 12. Dezember, 10:00 Uhr, kaufen)", "serif", False, INK, 21, 1.36),
    ("3. Luister maandag 17:00 uur naar de top 10 (am Montag um 17:00 Uhr den Top 10 hören)", "serif", False, INK, 21, 1.36),
    ("4. Kijk zondag 20:00 uur naar Robinson (am Sonntag um 20:00 Uhr Robinson schauen)", "serif", False, INK, 21, 1.36),
])
f.gloss("het album = Album · de prijs = Preis · de aflevering = Folge · overleven = überleben · de finale = Finale.")
f.end_report()

# col 3: facts + en jij + photo (sequential, measured)
ix = COLX[3]
facts = ["3voor12 Song van het Jaar: vrijdag 4 december, TivoliVredenburg Utrecht.",
         "3voor12 Award 2026: Elmer — MAN, OH MAN! (23e winnaar).",
         "Top 2000 Café: kaartverkoop vanaf zaterdag 12 december, 10:00 uur.",
         "Expeditie Robinson: aflevering 7, zondag 13 december, 20:00 uur, RTL 4."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JONGEREN IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Wat is jouw nummer 1 aller tijden? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Was ist deine Nummer 1 aller Zeiten? Schreibe zwei Sätze auf Niederländisch und schicke sie ein.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Was ist deine Nummer 1 aller Zeiten? Schreibe zwei Sätze auf Niederländisch und schicke sie ein.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "strand.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Een tropische baai met palmen — net als het eiland in Maleisië waar Expeditie Robinson wordt opgenomen.",
              "Foto: Elise Iovenko / Unsplash — CC0")
print("P5 col3 ends", cy5)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Übungen Seite 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Die Aufgaben können Niveaus mischen; nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lesen Sie den Artikel auf Seite 5 und wählen Sie die richtige Antwort.")
e.ex("B1", "Mehrfachauswahl", "A", "Das Festival zum Song des Jahres ist am 4. Dezember",
     "Het Song van het Jaar-festival is op... A. 4 december · B. 7 december · C. 12 december", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "B", "Der 3voor12-Preis ging an Elmer",
     "De 3voor12 Award ging naar... A. De Staat · B. Elmer · C. IJSLAND", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "C", "Der Kartenvorverkauf für das Café beginnt am 12. Dezember um 10:00 Uhr",
     "De kaartverkoop voor het Top 2000 Café begint op... A. 7 december · B. 10 december · C. 12 december, 10:00 uur", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "B", "Folge 7 von Robinson ist am Sonntag, 13. Dezember",
     "Aflevering 7 van Expeditie Robinson is op... A. zondag 6 december · B. zondag 13 december · C. zondag 28 februari", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "A", "Nach vier Folgen sind schon drei raus",
     "Na vier afleveringen zijn er in Robinson... A. drie kandidaten uit · B. zes kandidaten uit · C. geen kandidaten uit", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Ergänzen Sie mit den Wörtern aus dem Kasten.")
e.para("stemmen · album · prijs · aflevering · overleven · finale", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Sätze vervollständigen", "stemmen", "stemmen = abstimmen",
     "Tot maandag 7 december kun je ___ op de Top 2000.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "album", "album = Album",
     "Elmer won de Award voor het ___ MAN, OH MAN!", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "prijs", "prijs = Preis",
     "De 3voor12 Award is een ___ voor het beste album.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "aflevering", "aflevering = Folge",
     "Zondag is er een nieuwe ___ van Robinson.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "overleven", "overleven = überleben",
     "Op het eiland moeten de kandidaten ___.", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "finale", "finale = Finale",
     "De ___ van Robinson is pas op 28 februari 2027.", instr="Ergänzen", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("Verwenden Sie gaan + Infinitiv für die Zukunft; der Infinitiv steht am Satzende.")
e.ex("B1", "Sätze vervollständigen", "winnen", "Infinitiv von winnen am Ende: gaat … winnen",
     "Wie gaat Expeditie Robinson ___ (winnen), denk je?", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "stemmen", "Infinitiv von stemmen am Ende: gaan … stemmen",
     "Wij gaan maandag op de Top 2000 ___ (stemmen).", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "zingen", "Infinitiv von zingen am Ende: gaat … zingen",
     "De Staat gaat vrijdag in Utrecht ___ (zingen).", instr="Ergänzen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "kopen", "Infinitiv von kopen am Ende: gaat … kopen",
     "Ik ga zaterdag een kaartje voor het Café ___ (kopen).", instr="Ergänzen", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Richtig oder falsch", "Waar", "Richtig: Der Top 10 kommt am 7. Dezember",
     "De top 10 hoor je op maandag 7 december. Waar of niet waar?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Niet waar", "Falsch: Der Preis ist für das beste Album, nicht für den besten Song",
     "De 3voor12 Award is de prijs voor het beste liedje. Waar of niet waar?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("B2", "Richtig oder falsch", "Niet waar", "Falsch: Das Finale ist am 28. Februar 2027",
     "De finale van Expeditie Robinson is met Kerstmis. Waar of niet waar?", instr="Richtig oder falsch", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　Vertiefung", "De Lucerna", "NIVEAU B2　Het Belastingplan in de Eerste Kamer　Der Steuerplan in der Ersten Kammer")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Kan het Belastingplan door de Eerste Kamer?", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Maandag 7 en dinsdag 8 december debatteert de Eerste Kamer over het Pakket Belastingplan 2027. De stemming is op dinsdag 15 december. De Tweede Kamer nam het plan al aan op 12 november, met 76 tegen 74 stemmen.")
f.para("De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen. Daarom is de stemming zo spannend: als de Eerste Kamer nee zegt, valt het hele plan.")
f.para("De VVD-fractie in de Eerste Kamer, met negen senatoren, liet op 17 november al weten vóór te willen stemmen. Daarmee lijkt het plan verzekerd van een meerderheid — maar de stemming is pas op 15 december.")
f.para("Er komt ook een pakket voor het midden- en kleinbedrijf, maar het bedrag staat nog niet vast. De cijfers komen pas met de Voorjaarsnota van 2027: een ruimere winstvrijstelling en een hogere energie- en milieu-aftrek.")
f.para("Wat betekent dit voor jou? Belasting gaat over loon, sparen en kopen. Wie werkt, betaalt belasting over het loon. Wie spaart, betaalt belasting over het spaargeld. Een plan over belasting is dus een plan over je eigen geld.")
f.head("WAT GEBEURT ER NU?", 25)
f.para("Half december stemt de Eerste Kamer. Als het plan wordt aangenomen, geldt het vanaf 1 januari 2027. Als het wordt verworpen, moet het kabinet opnieuw naar de tekentafel — midden in de kersttijd.")
f.head("VOOR WIE IS DIT BELANGRIJK?", 25)
f.para("Voor wie is dit belangrijk? Voor iedereen die werkt: belasting gaat over je loon. Voor iedereen die spaart: belasting gaat over je spaargeld. En voor ondernemers: het mkb-pakket moet het leven van kleine bedrijven makkelijker maken — maar hoeveel steun er komt, weet niemand nog.")
f.para("Daarom kijkt heel Nederland naar 15 december. Op die dag stemt de Eerste Kamer. Een ja betekent: het plan geldt vanaf 1 januari 2027. Een nee betekent: het kabinet moet opnieuw onderhandelen — en de kersttijd wordt een werktijd.")
f.gloss("aannemen = annehmen · verwerpen = ablehnen · wijzigen = ändern · de stemming = Abstimmung · de senator = Senator.")
f.end_report()

# col 3: OEFENDATA chart + pro/contra box (sequential, measured)
ix = COLX[3]
rows = [
    ("Ik bezoek een kerstmarkt", "34", 136),
    ("Ik stem op de Top 2000", "28", 112),
    ("Ik kijk Gouda bij Kaarslicht", "22", 88),
    ("Ik kijk Robinson", "16", 64),
]
cap = "OEFENDATA — verzonnen cijfers om mee te oefenen, geen echte enquête. Vraag: wat doe jij in december? (100 jongeren)"
capcn = "Übungsdaten: erfundene Zahlen, nur zum Üben, keine echte Umfrage."
capcn_w = CW - 25
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　Diagramm", 24, "sans", True, OLIVE)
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
    ("Voor het plan: de Eerste Kamer stemt snel, nog vóór het nieuwe jaar.", "serif", False, INK, 21, 1.4),
    ("Tegen het plan: een meerderheid van twee stemmen is wel erg krap.", "serif", False, INK, 21, 1.4),
    ("De krant kiest niet: lees, denk mee, en vorm je eigen mening.", "serif", False, INK, 21, 1.4),
]
bh = 62 + sum(len(wrap(t, "serif", False, 21, CW - 44)) * 29.5 + 8 for t, *_ in bt) + 16 + 30
p.rect(ix, by6, CW, bh, fill="#f0eee5")
yy3 = by6 + 16
p.text(ix + 22, yy3 + 26, "VOOR OF TEGEN?　Pro oder kontra?", 21, "sans", True, OLIVE)
yy3 += 52
for t, k, b, fl, s, lh in bt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends", by6 + bh)
# M4 fix (proofread round 1): col 3 ended at y≈974, ~674px void to the
# exercises — fill it with a sourced explainer box (Eerste Kamer facts:
# 75 seats, 4-year term, elected by the Provinciale Staten, meets on
# Tuesdays; Wikipedia "Eerste Kamer der Staten-Generaal", checked 2026-11-30).
ky = by6 + bh + 26
kt = [
    "75 senatoren — de Tweede Kamer heeft er 150.",
    "De senatoren worden gekozen door de Provinciale Staten — niet rechtstreeks door de burgers.",
    "Zittingstermijn: vier jaar.",
    "De Kamer vergadert in principe op dinsdag.",
    "Een wetsvoorstel kan alleen worden aangenomen of verworpen — niet gewijzigd.",
]
# Box height from the real draw math: title block 68 + per item (first-line
# offset 21 + lines x pitch 29.4) + 15px below the last baseline. Verified
# against the shipped VOOR OF TEGEN box (6 lines / 3 items -> 309.0). The
# old +8/item formula undercounts ~21px per item and spills the last lines
# below the box (build 7: last line 47px under the box bottom).
_nl = sum(len(wrap(t, "serif", False, 21, CW - 44)) for t in kt)
kh = 74.6 + 29.4 * _nl + 29 * (len(kt) - 1)
p.rect(ix, ky, CW, kh, fill=BOX)
yy3 = ky + 16
p.text(ix + 22, yy3 + 26, "DE EERSTE KAMER　Erste Kammer", 21, "sans", True, OLIVE)
yy3 += 52
for t in kt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends (met kamer-kader)", ky + kh)

# ---- P6 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Übungen Seite 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Die Aufgaben können Niveaus mischen; nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("Antworten Sie mit dem Diagramm auf Seite 6 (Übungsdaten).")
e.ex("B2", "Sätze vervollständigen", "34", "34 Jugendliche besuchen einen Weihnachtsmarkt",
     "___ van de 100 jongeren bezoeken een kerstmarkt.", instr="Ergänzen", size=21.5, gap=9)
e.ex("B2", "Sätze vervollständigen", "28", "28 stimmen für die Top 2000 ab",
     "___ jongeren stemmen op de Top 2000.", instr="Ergänzen", size=21.5, gap=9)
e.ex("B2", "Sätze vervollständigen", "62", "34 + 28 = 62",
     "Kerstmarkt en Top 2000 samen: ___ jongeren.", instr="Ergänzen", size=21.5, gap=9)
e.ex("B2", "Sätze vervollständigen", "22", "22 schauen Gouda bij Kaarslicht",
     "___ jongeren kijken Gouda bij Kaarslicht.", instr="Ergänzen", size=21.5, gap=9)
e.ex("B2", "Sätze vervollständigen", "100", "Das Diagramm zählt insgesamt 100 Jugendliche: 34+28+22+16",
     "De grafiek telt in totaal ___ jongeren.", instr="Ergänzen", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("Lesen Sie den Artikel auf Seite 6 und wählen Sie die richtige Antwort.")
e.ex("B2", "Mehrfachauswahl", "A", "Die Erste Kammer debattiert am 7. und 8. Dezember über den Steuerplan",
     "De Eerste Kamer debatteert over het Belastingplan op... A. 7 en 8 december · B. 14 december · C. 15 december", size=21.5, gap=9)
e.ex("B2", "Mehrfachauswahl", "C", "Die Abstimmung ist am 15. Dezember",
     "De stemming over het Belastingplan is op... A. 8 december · B. 12 december · C. 15 december", size=21.5, gap=9)
e.ex("B2", "Mehrfachauswahl", "A", "Die Zweite Kammer hat den Plan mit 76–74 angenommen",
     "De Tweede Kamer nam het plan aan met... A. 76 tegen 74 · B. 79 tegen 71 · C. 75 tegen 75", size=21.5, gap=9)
e.ex("B2", "Mehrfachauswahl", "B", "Die Erste Kammer kann nur annehmen oder ablehnen, nicht ändern",
     "De Eerste Kamer kan een wetsvoorstel... A. wijzigen · B. alleen aannemen of verwerpen · C. negeren", size=21.5, gap=9)
e.ex("B2", "Mehrfachauswahl", "A", "Die VVD-Fraktion in der Ersten Kammer hat 9 Senatoren",
     "De VVD-fractie in de Eerste Kamer heeft... A. 9 senatoren · B. 66 senatoren · C. 75 senatoren", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("Ergänzen Sie mit den Wörtern aus dem Kasten.")
e.para("aannemen · verwerpen · wijzigen · stemming", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "Sätze vervollständigen", "aannemen", "aannemen = annehmen",
     "De Eerste Kamer kan het plan ___ of verwerpen.", instr="Ergänzen", size=21.5, gap=9)
e.ex("B2", "Sätze vervollständigen", "verwerpt", "Gegenwart von verwerpen: verwerpt",
     "Als de Eerste Kamer nee zegt, ___ zij het plan.", instr="Ergänzen", size=21.5, gap=9)
e.ex("B2", "Sätze vervollständigen", "wijzigen", "wijzigen = ändern",
     "De Eerste Kamer kan een wetsvoorstel niet ___.", instr="Ergänzen", size=21.5, gap=9)
e.ex("B2", "Sätze vervollständigen", "stemming", "stemming = Abstimmung",
     "De ___ over het Belastingplan is op 15 december.", instr="Ergänzen", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("Bilden Sie aus den Wörtern richtige Sätze.")
e.ex("B2", "Sätze bilden", "De Eerste Kamer debatteert op 7 december.", "Subjekt + Verb + Zeit",
     "de eerste kamer / debatteert / op 7 december → ___", instr="Sätze bilden", size=21.5, gap=9)
e.ex("B2", "Sätze bilden", "Het Belastingplan geldt vanaf 1 januari 2027.", "Subjekt + Verb + Zeit",
     "het belastingplan / geldt / vanaf 1 januari 2027 → ___", instr="Sätze bilden", size=21.5, gap=9)
e.ex("B2", "Sätze bilden", "De VVD stemt vóór het Belastingplan.", "Subjekt + Verb + Objekt",
     "de vvd / stemt / vóór het belastingplan → ___", instr="Sätze bilden", size=21.5, gap=9)
e.ex("B2", "Sätze bilden", "De Eerste Kamer kan het plan niet wijzigen.", "Modalverb + Infinitiv am Ende",
     "de eerste kamer / kan / het plan niet wijzigen → ___", instr="Sätze bilden", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
