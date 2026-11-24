# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · VOORPAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL.6", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "ELKE WEEK IN HET NEDERLANDS　OGNI SETTIMANA", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK VAN 30 NOVEMBER TOT EN MET 6 DECEMBER 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "De Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SETTIMANALE OLANDESE　VOL.6　PAKJESAVOND　TOP 2000", 36, "serif", True, OLIVE, anchor="middle", spacing=8)
p.text(975, 372, "DE WEKELIJKSE KRANT OM NEDERLANDS TE LEREN — HET ECHTE NEDERLAND, IN HET NEDERLANDS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "PAKJESAVOND!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Zaterdag 5 december: de schoen, de surprises en de gedichten.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Sabato, Pakjesavond: scarpa, sorprese e poesie", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Questa settimana: finisce il Sinterklaasjournaal　Settimana di voto della Top 2000", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
# "Zaterdag is het pakjesavond!" = 28 non-whitespace chars ≤ 56 (LIMITS.headline).
hy = 590
p.text(MX, hy + 26, "HET NIEUWS　NOTIZIA PRINCIPALE", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Zaterdag is het pakjesavond!", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Van de redactie van De Lucerna　Leesniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Op zaterdag 5 december is het pakjesavond: de avond met de grote cadeaus. Kinderen zetten hun schoen bij de deur, met een wortel voor het paard Ozosnel en een verlanglijstje erin. In veel families hoort er een surprise bij: een cadeau in een gekke verpakking met een gedicht.")
f.para("Het Sinterklaasjournaal is er elke dag om 18:00 uur op NPO Zapp, met presentatrice Merel Westrik. Vrijdag 4 december is de laatste gewone aflevering; op pakjesavond zelf volgt een langer jaaroverzicht. Zondag 6 december is het Sinterklaasdag: dan vertrekt Sinterklaas weer naar Spanje.")
f.para("Dit jaar is er een nieuwe Sinterklaas: acteur Gijs Naber. Hij volgt Stefan de Walle op, die de rol vijftien jaar speelde. De eerste aflevering trok 2,3 miljoen kijkers — een record.")
f.para("Maandag 30 november begint ook de Stemweek van de Top 2000: vanaf 08:45 uur kun je stemmen op NPO Radio 2. Stemmen kan tot maandag 7 december 16:00 uur; die avond tussen 17:00 en 18:00 uur hoor je de top 10.")
f.para("En het voetbal? Speelronde 14 is dit weekend, met zondag 29 november om 14:30 uur Feyenoord – Ajax in De Kuip. De uitslagen stonden bij het ter perse gaan nog niet vast — je leest ze op pagina 4. Dinsdag 24 november speelden PSV en Feyenoord in de Champions League: Real Madrid – PSV en Feyenoord – FC Porto.")
f.bridge("Nota — pakjesavond sera dei regali · de surprise regalo travestito · het gedicht poesia · stemmen votare.")
f.box("DE WEEK IN CIJFERS　IN CIFRE", [
    ("5 — december: pakjesavond, zaterdag (sabato 5 dicembre: Pakjesavond)", "serif", False, INK, 20, 1.35),
    ("4 — december, 18:00 uur: laatste Sinterklaasjournaal (4 dicembre)", "serif", False, INK, 20, 1.35),
    ("30 — november, 08:45 uur: de Stemweek begint (30 novembre: inizia la settimana di voto)", "serif", False, INK, 20, 1.35),
    ("2,3 — miljoen kijkers voor de eerste aflevering (2,3 milioni di spettatori per la prima puntata)", "serif", False, INK, 20, 1.35),
])
f.head("NU JIJ　ORA TOCCA A TE", 25)
f.ex("A2", "Completa la frase", "5", "Pakjesavond cade sabato 5 dicembre",
     "Pakjesavond is op zaterdag ___ december.", size=19.5, gap=6)
f.ex("A2", "Completa la frase", "18:00", "Il notiziario di Sinterklaas è tutti i giorni alle 18:00",
     "Het Sinterklaasjournaal is elke dag om ___ uur.", size=19.5, gap=6)
f.ex("A2", "Completa la frase", "Gijs Naber", "Il nuovo Sinterklaas è l'attore Gijs Naber",
     "De nieuwe Sinterklaas heet ___.", size=19.5, gap=6)
f.ex("A2", "Completa la frase", "30", "La settimana di voto inizia lunedì 30 novembre",
     "De Stemweek begint op maandag ___ november.", size=19.5, gap=6)
f.ex("A2", "Completa la frase", "2,3", "Prima puntata: 2,3 milioni di spettatori, un record",
     "De eerste aflevering trok ___ miljoen kijkers.", size=19.5, gap=6)
f.ex("B1", "Completa la frase", "Spanje", "Sinterklaas torna in Spagna il 6 dicembre",
     "Sinterklaas vertrekt op zondag 6 december naar ___.", size=19.5, gap=6)
f.end_report()

# ---- deze week agenda (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "DEZE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "　QUESTA SETTIMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Agenda van de week　GLI APPUNTAMENTI", 19, "sans", False, GREY)
gt = [
    ("MA 30", "Top 2000: stemmen open, 08:45"),
    ("DI 1", "Stembus in Middelburg"),
    ("VR 4", "Laatste Sinterklaasjournaal 18:00"),
    ("ZA 5", "Pakjesavond!"),
    ("ZO 6", "2e advent; stembus Diepenheim"),
]
byy = gy + 150
for i, (lab, vol) in enumerate(gt):
    p.text(gx + 22, byy + 22, lab, 20, "serif", True, OLIVE)
    p.text(gx + 110, byy + 22, vol, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "Alle data en tijden staan ook", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in de artikelen op pagina 2–6.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "Date e orari: articoli di pagina 2–6.", 19, "sans", False, GREY)

# ---- inhoud (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DEZE EDITIE　L'EDIZIONE", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Lichten en kerstmarkten", "A2"),
    ("Pag. 3", "Sinterklaasliedjes", "A2→B1"),
    ("Pag. 4", "Speelronde 15 en Thialf", "B1"),
    ("Pag. 5", "Stemmen en Robinson", "B1"),
    ("Pag. 6", "Kan het kabinet blijven?", "B2"),
    ("Pag. 7", "Drie gereedschappen", "A2→B2"),
    ("Pag. 8", "Oefeningen en antwoorden", "alle"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- woord van de week (col 3) ----
my = 1652
p.text(gx, my + 24, "HET WOORD VAN DE WEEK", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "«pakjesavond»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "de avond van 5 december met de grote cadeaus.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 26, "Pakjesavond: la sera del 5 dicembre, la notte dei grandi regali.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1853, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "sint-oud.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Sinterklaas te paard in Amsterdam (oude foto uit het archief). Na de intocht op 14 en 15 november reed hij te paard door de stad — nu tellen de kinderen af naar pakjesavond. (Pagina 2)",
        "Foto: Anefo, Nationaal Archief — CC0")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-extra")
f2.head("DE LAATSTE SCHOEN", 25)
f2.para("De schoen staat nog tot vrijdag bij de deur, met een wortel voor Ozosnel en een verlanglijstje erin. Zaterdag gaan de surprises open en klinken de gedichten.", 22.5)
f2.para("En zondag? Dan is Sinterklaas alweer weg: 6 december is zijn naamdag. Maandag begint de kersttijd pas echt — met de lichten in de stad.", 22.5)
f2.end_report()
# col 3 IN HET KORT
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN HET KORT　IN BREVE", 24, "sans", True, OLIVE)
brefs = [
    ("PAKJESAVOND · P.7", "Zaterdag 5 december: de schoen, de surprises en de gedichten."),
    ("TOP 2000 · P.5", "Stemmen vanaf maandag 30 november, 08:45 uur. De stembus rijdt van Delft naar Diepenheim."),
    ("VOETBAL · P.4", "Speelronde 14: uitslagen ter perse nog niet bekend — zie pagina 4."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- quiz bliksem ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLIKSEMQUIZ　QUIZ LAMPO", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Leggi la prima pagina, scegli la risposta giusta　Risposte a pagina 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Scelta multipla", "B", "Pakjesavond cade il 5 dicembre",
      "Pakjesavond is op... A. 4 december · B. 5 december · C. 6 december", size=21)
qf.ex("A2", "Scelta multipla", "B", "Il notiziario di Sinterklaas è tutti i giorni alle 18:00",
      "Het Sinterklaasjournaal is elke dag om... A. 12:00 uur · B. 18:00 uur · C. 20:00 uur", size=21)
qf.ex("A2", "Scelta multipla", "A", "La settimana di voto inizia il 30 novembre",
      "Stemmen voor de Top 2000 kan vanaf... A. 30 november · B. 5 december · C. 7 december", size=21)
qf.ex("A2", "Scelta multipla", "C", "Il nuovo Sinterklaas è Gijs Naber",
      "De nieuwe Sinterklaas is... A. Stefan de Walle · B. Merel Westrik · C. Gijs Naber", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-voorpagina.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LEVEN (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEVEN　VITA", "De Lucerna", "NIVEAU A2　Lichten en kerstmarkten　Luci e mercatini di Natale")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Van Sinterklaas naar Kerstmis: de lichten gaan aan", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2")
f.para("Zaterdag 5 december is het pakjesavond — en zondag 6 december vertrekt Sinterklaas. Diezelfde zondag is het de tweede zondag van de advent: de kersttijd begint. In de steden gaan de lichten aan en openen de kerstmarkten.")
f.para("In Amsterdam is het Amsterdam Light Festival: de 15e editie, van 26 november tot 17 januari, met ongeveer twintig lichtkunstwerken langs de grachten. Wandelen langs de werken is gratis. Op het Museumplein is er van 3 tot 27 december een Christmas Village — ook gratis.")
f.para("In Den Haag is de Royal Christmas Fair op het Lange Voorhout, van 3 tot 23 december, elke dag van 12:00 tot 21:00 uur, gratis. In Maastricht is het Magisch Maastricht op het Vrijthof, van 27 november tot 27 december, met een reuzenrad van 45 meter en een ijsbaan — de toegang is gratis.")
f.para("In Valkenburg is er een kerstmarkt in de grotten, van 13 november tot 30 december. Een kaartje kost 9 tot 11 euro; je moet op tijd boeken. In Rotterdam begint het kerstweekend in de Markthal op zaterdag 5 december.")
f.para("En de kerstvakantie? Die is pas van 19 december tot 3 januari — nog twee weken. Eerst pakjesavond, dan pas Kerstmis.")
f.head("DRIE DINGEN VOOR DECEMBER", 23)
f.para("Eén: kijk naar de lichten — in Amsterdam, Den Haag of Maastricht. Twee: bezoek een kerstmarkt — de meeste zijn gratis. Drie: boek op tijd voor Valkenburg — de grotten zijn populair.")
f.box("ZO ONTHOUD JE HET　NOTA", [
    ("«Op 5 december pakjesavond, op 6 december de tweede advent — dan gaan de lichten aan.»", "serif", False, INK, 21.5, 1.4),
])
f.gloss("de kerstmarkt mercatino di Natale · het lichtkunstwerk opera d'arte luminosa · de ijsbaan pista di pattinaggio · het reuzenrad ruota panoramica · de advent Avvento.")
f.end_report()

# col 3: image + facts + en jij (sequential, measured)
ix = COLX[3]
image(p, "westertoren.jpg", ix, 200, CW, 272)
cy3 = caption(p, ix, 472, CW, "De Westertoren in Amsterdam. In december hangen er lichtkunstwerken boven de grachten — het Light Festival duurt tot 17 januari.",
              "Foto: Wim van Rossem / Anefo, Nationaal Archief — CC0")
facts = ["Light Festival: 15e editie, 26 november tot 17 januari, ongeveer 20 werken.",
         "Christmas Village, Museumplein: 3 tot 27 december, gratis.",
         "Royal Christmas Fair, Den Haag: 3 tot 23 december, 12:00–21:00 uur, gratis.",
         "Valkenburg: kerstmarkt in de grotten, kaartje 9 tot 11 euro."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 40
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WIST JE DAT?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Ga jij naar een kerstmarkt, of kijk je liever naar de lichten? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie: de mooiste komen in VOL.7 (pagina 7, «Brieven van lezers»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Vai a un mercatino di Natale, o preferisci guardare le luci? Scrivi due frasi in olandese e inviale alla redazione.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　E TU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Vai a un mercatino di Natale, o preferisci guardare le luci? Scrivi due frasi in olandese e inviale alla redazione.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- kerstmarkt row: 4 boxes ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "KERSTMARKT IN VIER WOORDEN　Quattro parole chiave", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Wat hoort bij de kerstmarkt?　Quali parole appartengono al mercatino di Natale?", 20, "sans", False, GREY, anchor="end")
codes = [
    ("MARKT", "de kerstmarkt", "Mercatino di Natale: luci, regali"),
    ("LICHT", "het lichtkunstwerk", "Opera d'arte luminosa: opere che illuminano i canali"),
    ("IJSBAAN", "de ijsbaan", "Pista di pattinaggio: Piazza della Libertà"),
    ("ADVENT", "de advent", "Avvento: le quattro domeniche prima di Natale"),
]
for i, (t, lab, cn) in enumerate(codes):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 110, t, 32, "serif", True, OLIVE)
    lx = bx + 22 + text_w(t, "serif", True, 32) + 14
    lw = bx + CW - 22 - lx
    yy = p.para(lx, dy + 92, lab, 21.5, "serif", False, INK, lw, 1.36)
    p.para(lx, yy + 20, cn, 19, "sans", False, GREY, lw, 1.3)
p.para(MX, dy + 234, "Let op: de kerstvakantie begint pas op 19 december. Meer over de liedjes van Sinterklaas lees je op pagina 3.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　ESERCIZI DI PAGINA 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　I livelli sono mescolati; trova il tuo numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Leggi l'articolo a pagina 2 e scegli la risposta giusta.")
e.ex("A2", "Scelta multipla", "B", "Sinterklaas parte il 6 dicembre",
     "Sinterklaas vertrekt op... A. 5 december · B. 6 december · C. 19 december", size=20, gap=8)
e.ex("A2", "Scelta multipla", "C", "La seconda domenica di Avvento è il 6 dicembre",
     "De tweede zondag van de advent is op... A. 29 november · B. 5 december · C. 6 december", size=20, gap=8)
e.ex("A2", "Scelta multipla", "B", "Il Festival delle luci dura fino al 17 gennaio",
     "Het Light Festival duurt tot... A. 27 december · B. 17 januari · C. 3 januari", size=20, gap=8)
e.ex("A2", "Scelta multipla", "B", "La Royal Christmas Fair è a L'Aia",
     "De Royal Christmas Fair is in... A. Amsterdam · B. Den Haag · C. Maastricht", size=20, gap=8)
e.ex("A2", "Scelta multipla", "B", "I biglietti del mercato delle grotte di Valkenburg costano 9–11 euro",
     "Een kaartje voor Valkenburg kost... A. 5 euro · B. 9 tot 11 euro · C. 20 euro", size=20, gap=8)
e.head("B　WOORDEN", 25)
e.bridge("Completa con le parole di pagina 2.")
e.ex("A2", "Completa la frase", "kerstmarkt", "kerstmarkt = mercatino di Natale",
     "In december bezoeken veel mensen een ___.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "lichtkunstwerk", "lichtkunstwerk = opera d'arte luminosa",
     "Een ___ hangt boven de gracht.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "reuzenrad", "reuzenrad = ruota panoramica",
     "Op het Vrijthof is er een ___ van 45 meter.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "ijsbaan", "ijsbaan = pista di pattinaggio",
     "In Maastricht kun je schaatsen op de ___.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "advent", "advent = Avvento",
     "Zondag 6 december is de tweede zondag van de ___.", instr="Completa", size=20, gap=8)
e.head("C　CIJFERS", 25)
e.bridge("Riempi con i numeri di pagina 2.")
e.ex("A2", "Completa la frase", "15", "Il Festival delle luci è alla sua 15ª edizione",
     "Het Light Festival is de ___e editie.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "27", "Il villaggio di Natale di Museumplein è aperto fino al 27 dicembre",
     "De Christmas Village is open tot ___ december.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "21:00", "La Royal Christmas Fair è aperta ogni giorno fino alle 21:00",
     "De Royal Christmas Fair is elke dag open tot ___ uur.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "19", "Le vacanze di Natale iniziano il 19 dicembre",
     "De kerstvakantie begint op ___ december.", instr="Completa", size=20, gap=8)
e.head("D　WOORDEN", 25)
e.match_set("A2", "Abbinamento",
            ["de kerstmarkt", "het lichtkunstwerk", "de ijsbaan", "het reuzenrad"],
            ["een markt met lichtjes en cadeaus in december",
             "een werk van licht boven de gracht",
             "ijs om op te schaatsen",
             "een groot rad met uitzicht over de stad"],
            ["a", "b", "c", "d"],
            ["kerstmarkt=mercatino di Natale a", "lichtkunstwerk=opera d'arte luminosa b", "ijsbaan=pista di pattinaggio c", "reuzenrad=ruota panoramica d"],
            instr="Parola e significato")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leven.svg")
print("P2 saved, exercises so far:", len(REG))
