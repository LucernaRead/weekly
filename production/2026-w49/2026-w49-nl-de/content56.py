# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　JUGENDLICHE", "De Lucerna", "NIVEAU B1　Stemweek, Robinson en de surprise　Abstimmungswoche, Robinson und die Surprise")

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
    ("1. Stem van 30 november tot 7 december op NPO Radio 2 (vom 30. November bis 7. Dezember auf NPO Radio 2 abstimmen)", "serif", False, INK, 21, 1.36),
    ("2. Bezoek de stembus tussen 12:00 en 16:00 uur (den Wahlbus zwischen 12:00 und 16:00 Uhr besuchen)", "serif", False, INK, 21, 1.36),
    ("3. Luister 's ochtends naar het caféconcert (morgens das Caféconcert hören)", "serif", False, INK, 21, 1.36),
    ("4. Hoor de top 10 op maandag 7 december, 17:00 uur (die Top 10 am Montag, 7. Dezember, um 17:00 Uhr hören)", "serif", False, INK, 21, 1.36),
])
f.gloss("stemmen abstimmen · de stembus Wahlbus · de aflevering Folge · de kandidaat Teilnehmer · de finale Finale.")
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Welche drei Lieder sind in deinen Top 2000? Schreib zwei Sätze auf Niederländisch und schick sie ein.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　UND DU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Welche drei Lieder sind in deinen Top 2000? Schreib zwei Sätze auf Niederländisch und schick sie ein.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "strand.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Een tropische baai met palmen — net als het eiland in Maleisië waar Expeditie Robinson wordt opgenomen.",
              "Foto: Elise Iovenko / Unsplash — CC0")
print("P5 col3 ends", cy5)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　ÜBUNGEN AUF SEITE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Niveaus sind gemischt; suche deine Nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lies den Artikel auf Seite 5 und wähle die richtige Antwort.")
e.ex("B1", "wählen", "B", "Die Abstimmungswoche beginnt am 30. November",
     "Stemmen voor de Top 2000 kan vanaf... A. 24 november · B. 30 november · C. 7 december", size=20, gap=8)
e.ex("B1", "wählen", "B", "Der Wahlbus fährt täglich von 12:00 bis 16:00 Uhr",
     "De stembus staat elke dag van... A. 08:45 tot 12:00 uur · B. 12:00 tot 16:00 uur · C. 18:00 tot 20:00 uur", size=20, gap=8)
e.ex("B1", "wählen", "A", "Ilse DeLange tritt am 1. Dezember in Goes auf",
     "Ilse DeLange zingt op dinsdag 1 december in... A. Goes · B. Baarn · C. Zwolle", size=20, gap=8)
e.ex("B1", "wählen", "C", "Robinson-Folge 6 ist am Sonntag, 6. Dezember",
     "Aflevering 6 van Expeditie Robinson is op... A. zondag 29 november · B. zaterdag 5 december · C. zondag 6 december", size=20, gap=8)
e.ex("B1", "wählen", "C", "Pepernoot ist Nummer 22 in den niederländischen Spotify-Tagescharts",
     "Op Spotify Nederland staat Pepernoot op... A. nummer 1 · B. nummer 19 · C. nummer 22", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Ergänze mit den Wörtern aus dem Kasten.")
e.para("stemmen · stembus · aflevering · kandidaat · finale · surprise", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "ergänzen", "stemmen", "stemmen = abstimmen",
     "Van 30 november tot 7 december kun je ___ voor de Top 2000.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "ergänzen", "stembus", "stembus = Wahlbus",
     "De ___ rijdt van Delft naar Diepenheim.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "ergänzen", "aflevering", "aflevering = Folge",
     "Zondag is er een nieuwe ___ van Robinson.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "ergänzen", "kandidaten", "kandidaat, Plural: kandidaten",
     "Er zijn 19 ___ op het eiland.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "ergänzen", "finale", "finale = das Finale",
     "De ___ van Robinson is pas op 28 februari 2027.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "ergänzen", "surprise", "surprise = verkleidetes Geschenk (de)",
     "Ik maak een ___ met een gedicht van vier regels.", instr="Einsetzen", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("Benutze gaan + Infinitiv für die Zukunft; der Infinitiv steht am Ende.")
e.ex("B1", "ergänzen", "winnen", "Der Infinitiv von winnen steht am Ende: gaat … winnen",
     "Wie gaat Expeditie Robinson ___ (winnen), denk je?", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "ergänzen", "stemmen", "Der Infinitiv von stemmen steht am Ende: gaan … stemmen",
     "Wij gaan maandag voor de Top 2000 ___ (stemmen).", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "ergänzen", "zingen", "Der Infinitiv von zingen steht am Ende: gaat … zingen",
     "Zij gaat dinsdag in Café Baarends ___ (zingen).", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "ergänzen", "maken", "Der Infinitiv von maken steht am Ende: gaan … maken",
     "De kinderen gaan een surprise ___ (maken).", instr="Einsetzen", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "richtig/falsch", "Waar", "Richtig: Die Top 10 werden am 7. Dezember bekannt gegeben",
     "De top 10 hoor je op maandag 7 december. Waar of niet waar?", instr="Richtig oder falsch?", size=20, gap=8)
e.ex("B1", "richtig/falsch", "Niet waar", "Falsch: Am Samstag in Groningen, am Sonntag in Diepenheim",
     "De stembus is zaterdag in Diepenheim. Waar of niet waar?", instr="Richtig oder falsch?", size=20, gap=8)
e.ex("B2", "richtig/falsch", "Niet waar", "Falsch: Das Finale ist am 28. Februar 2027",
     "De finale van Expeditie Robinson is met Kerstmis. Waar of niet waar?", instr="Richtig oder falsch?", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　VERTIEFUNG", "De Lucerna", "NIVEAU B2　Het minderheidskabinet in crisis　Das Minderheitskabinett in der Krise")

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
f.gloss("het minderheidskabinet Minderheitskabinett · de begroting Haushalt · de meerderheid Mehrheit · het vertrouwen Vertrauen · de oppositie Opposition.")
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
capcn = "Übungsdaten: erfundene Zahlen, nur zum Üben, keine echte Umfrage."
capcn_w = CW - 25
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　ÜBUNGSDATEN", 24, "sans", True, OLIVE)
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
p.text(ix + 22, yy3 + 26, "VOOR OF TEGEN?　Dafür oder dagegen?", 19, "sans", True, OLIVE)
yy3 += 52
for t, k, b, fl, s, lh in bt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends", by6 + bh)

# ---- P6 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　ÜBUNGEN AUF SEITE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Niveaus sind gemischt; suche deine Nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("Antworte mit der Grafik auf Seite 6 (Übungsdaten).")
e.ex("B2", "ergänzen", "38", "38 junge Menschen machen selbst eine Surprise",
     "___ van de 100 jongeren maken zelf een surprise.", instr="Einsetzen", size=21.5, gap=9)
e.ex("B2", "ergänzen", "27", "27 Menschen kaufen Geschenke",
     "___ jongeren kopen een cadeau.", instr="Einsetzen", size=21.5, gap=9)
e.ex("B2", "ergänzen", "65", "38 + 27 = 65",
     "Surprise en cadeau samen: ___ jongeren.", instr="Einsetzen", size=21.5, gap=9)
e.ex("B2", "ergänzen", "21", "21 Menschen stimmen für die Top 2000 ab",
     "___ jongeren stemmen voor de Top 2000.", instr="Einsetzen", size=21.5, gap=9)
e.ex("B2", "ergänzen", "100", "Die Grafik umfasst 100 Menschen: 38+27+21+14",
     "De grafiek telt in totaal ___ jongeren.", instr="Einsetzen", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("Lies den Artikel auf Seite 6 und wähle die richtige Antwort.")
e.ex("B2", "wählen", "B", "Das Unterhaus verabschiedet den gesamten Steuerplan mit 76 zu 74 Stimmen",
     "De Tweede Kamer stemde met 76 tegen 74 voor... A. het Sinterklaasjournaal · B. het belastingplan · C. de Top 2000", size=21.5, gap=9)
e.ex("B2", "wählen", "B", "Die VVD stimmt gegen den Haushalt ihres eigenen Kabinetts",
     "De VVD stemde... A. voor het plan · B. tegen het plan · C. niet mee", size=21.5, gap=9)
e.ex("B2", "wählen", "C", "Das Vertrauen ist am Montagabend, 16. November, wiederhergestellt",
     "Het vertrouwen was hersteld op... A. 12 november · B. 13 november · C. maandag 16 november", size=21.5, gap=9)
e.ex("B2", "wählen", "A", "Die drei Parteien halten nur 66 von 150 Sitzen im Unterhaus",
     "De drie partijen hebben in de Tweede Kamer... A. 66 van de 150 zetels · B. 76 van de 150 zetels · C. 100 van de 150 zetels", size=21.5, gap=9)
e.ex("B2", "wählen", "B", "Buma wird für etwa einen Monat als Berater eingestellt",
     "Sybrand Buma wordt... A. minister · B. adviseur voor ongeveer een maand · C. leider van de VVD", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("Ergänze mit den Wörtern aus dem Kasten.")
e.para("minderheidskabinet · begroting · meerderheid · vertrouwen", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "ergänzen", "minderheidskabinet", "minderheidskabinet = Minderheitskabinett",
     "D66, VVD en CDA vormen een ___: zij hebben geen meerderheid.", instr="Einsetzen", size=21.5, gap=9)
e.ex("B2", "ergänzen", "begroting", "begroting = Haushalt",
     "Voor elke ___ moeten zij stemmen zoeken bij de oppositie.", instr="Einsetzen", size=21.5, gap=9)
e.ex("B2", "ergänzen", "meerderheid", "meerderheid = Mehrheit",
     "In de Eerste Kamer hebben de drie partijen ook geen ___.", instr="Einsetzen", size=21.5, gap=9)
e.ex("B2", "ergänzen", "vertrouwen", "vertrouwen = Vertrauen",
     "Maandagavond 16 november was het ___ hersteld.", instr="Einsetzen", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("Setze die Wörter zu richtigen Sätzen zusammen.")
e.ex("B2", "Sätze bilden", "Het kabinet blijft tot het einde van het jaar.", "Subjekt + Verb + Zeit",
     "het kabinet / blijft / tot het einde van het jaar → ___", instr="Bilde den Satz", size=21.5, gap=9)
e.ex("B2", "Sätze bilden", "De VVD stemde tegen het belastingplan.", "Subjekt + Verb + Objekt",
     "de vvd / stemde / tegen het belastingplan → ___", instr="Bilde den Satz", size=21.5, gap=9)
e.ex("B2", "Sätze bilden", "Een traditie leeft als mensen haar blijven vieren.", "Der als-Satz steht am Ende des Satzes",
     "een traditie / leeft / als mensen haar blijven vieren → ___", instr="Bilde den Satz", size=21.5, gap=9)
e.ex("B2", "Sätze bilden", "Sybrand Buma wordt adviseur voor een maand.", "Subjekt + Verb + Prädikativ",
     "sybrand buma / wordt / adviseur voor een maand → ___", instr="Bilde den Satz", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
