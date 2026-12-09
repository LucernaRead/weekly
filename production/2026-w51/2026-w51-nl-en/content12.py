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
p.text(MX, 92, "VOL.8", 17, "sans", True, OLIVE, spacing=1.7)
p.text(950, 92, "ELKE WEEK IN HET NEDERLANDS　REAL DUTCH WEEKLY", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK VAN 14 DECEMBER TOT EN MET 20 DECEMBER 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "De Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "DUTCH WEEKLY　VOL.8　BUMA　TOP 2000", 36, "serif", True, OLIVE, anchor="middle", spacing=8)
p.text(975, 372, "TEXT IN DUTCH　EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "BUMA HAALT 17 DECEMBER NIET!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Het advies komt pas rond 15 januari.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "NO ADVICE ON THURSDAY", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "This week: the full Top 2000 list　Eredivisie round 17", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
# "Buma haalt 17 december niet!" = 24 non-whitespace characters ≤ 56 (LIMITS.headline).
hy = 590
p.text(MX, hy + 26, "HET NIEUWS　Top story", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Buma haalt 17 december niet!", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Van de redactie van De Lucerna　Leesniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Sybrand Buma haalt de deadline van donderdag 17 december niet. Dat schrijft hij in een brief aan premier Rob Jetten. Zijn advies over samenwerking tussen het minderheidskabinet en de Tweede Kamer komt pas rond 15 januari.")
f.para("Jetten vroeg Buma op 20 november om advies. Het kabinet van D66, VVD en CDA heeft geen meerderheid in de Tweede Kamer. Daarom zoekt het kabinet steun bij andere partijen. Buma begon op 23 november met zijn werk.")
f.para("De aanleiding is de crisis rond het Belastingplan. D66 en CDA steunden het plan, maar de VVD stemde tegen het eigen kabinetsplan. Daarom vroeg Jetten aan Buma: hoe kan een minderheidskabinet samenwerken met de oppositie?")
f.para("Buma praat met de fractievoorzitters van D66, VVD, CDA, PRO, PVV, JA21, SP en de Partij voor de Dieren. Ook onderwijsminister Rianne Letschert komt langs — zij was informateur bij de formatie van dit kabinet.")
f.para("D66-fractievoorzitter Jan Paternotte en CDA-leider Henri Bontenbal verwachten dat Buma verder gaat dan advies alleen. Donderdag 17 december gebeurt er dus niets in Den Haag — geen advies vóór het kerstreces. En dinsdag 15 december stemt de Eerste Kamer eerst nog over het Belastingplan (pagina 6).")
f.bridge("Note | het minderheidskabinet minority cabinet · de deadline deadline · de oppositie opposition · het kerstreces Christmas recess.")
f.box("DE WEEK IN CIJFERS　Figures", [
    ("17 — december: de deadline die Buma niet haalt (the deadline Buma will miss)", "serif", False, INK, 20, 1.35),
    ("15 — januari: het advies komt rond 15 januari (the advice comes around then)", "serif", False, INK, 20, 1.35),
    ("3 — partijen in het minderheidskabinet: D66, VVD en CDA (three parties)", "serif", False, INK, 20, 1.35),
    ("20 — november: Jetten vroeg Buma om advies (Jetten asked Buma for advice)", "serif", False, INK, 20, 1.35),
])
f.head("NU JIJ　Now you try", 25)
f.ex("A2", "Sentence completion", "17", "Buma will miss the 17 December deadline",
     "Buma haalt de deadline van ___ december niet.", size=19.5, gap=6)
f.ex("A2", "Sentence completion", "15", "The advice comes around 15 January",
     "Het advies komt rond ___ januari.", size=19.5, gap=6)
f.ex("A2", "Sentence completion", "meerderheid", "The minority cabinet has no majority",
     "Het kabinet van D66, VVD en CDA heeft geen ___ in de Tweede Kamer.", size=19.5, gap=6)
f.ex("A2", "Sentence completion", "20", "Jetten asked Buma for advice on 20 November",
     "Jetten vroeg Buma op ___ november om advies.", size=19.5, gap=6)
f.ex("A2", "Sentence completion", "23", "Buma started work on 23 November",
     "Buma begon op ___ november met zijn werk.", size=19.5, gap=6)
f.ex("B1", "Sentence completion", "15", "The Senate votes on the tax plan on 15 December",
     "De Eerste Kamer stemt over het Belastingplan op ___ december.", size=19.5, gap=6)
f.end_report()

# ---- deze week agenda (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "DEZE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "　This week", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Agenda van de week　This week's big events", 19, "sans", False, GREY)
gt = [
    ("MA 14", "Top 2000: hele lijst"),
    ("DI 15", "Eerste Kamer: Belastingplan"),
    ("WO 16", "GVVV – Feyenoord, beker"),
    ("DO 17", "Buma-deadline: geen advies"),
    ("VR 18", "Serious Request start"),
]
byy = gy + 150
for i, (lab, vol) in enumerate(gt):
    p.text(gx + 22, byy + 22, lab, 20, "serif", True, OLIVE)
    p.text(gx + 110, byy + 22, vol, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "Alle data en tijden staan ook", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in de artikelen op pagina 2–6.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "See pages 2–6 for this week's agenda", 19, "sans", False, GREY)

# ---- inhoud (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DEZE EDITIE　In this issue", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Kerstmarkten en treinen", "A2"),
    ("Pag. 3", "Top 2000 en licht", "A2→B1"),
    ("Pag. 4", "Voetbal en darts", "B1"),
    ("Pag. 5", "Serious Request en Wrapped", "B1"),
    ("Pag. 6", "Fatbike en cadeaukaarten", "B2"),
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
p.text(gx, my + 76, "«het minderheidskabinet»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "een kabinet zonder meerderheid in de Tweede Kamer.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 26, "A minority cabinet: a cabinet with no majority in the House of Representatives.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1853, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "binnenhof.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Het Binnenhof in Den Haag in 1934. Hier werkt de Tweede Kamer — en hier praat Buma met de fractievoorzitters. (meer op pagina 6)",
        "Foto: Berit Wallenberg / Zweeds Rijksantikvarieämbetet, via Wikimedia Commons — publiek domein")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-extra")
f2.head("WAT IS DE RAAD VAN STATE?", 25)
f2.para("De Raad van State is de belangrijkste adviseur van de regering. De vicepresident leidt de Raad. Sybrand Buma is vicepresident.", 22.5)
f2.para("En de Tweede Kamer? Daar zitten 150 Kamerleden. Het kabinet heeft er geen meerderheid.", 22.5)
f2.end_report()
# col 3 IN HET KORT
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN HET KORT　In brief", 24, "sans", True, OLIVE)
brefs = [
    ("TOP 2000 · P.3", "De hele lijst hoor je maandag 14 december. De top 10 hoor je maandagavond 7 december, 17:00 uur."),
    ("BELASTINGPLAN · P.6", "De Eerste Kamer stemt dinsdag 15 december. Alleen aannemen of verwerpen — niet wijzigen."),
    ("VOETBAL · P.4", "Speelronde 17: Feyenoord – Twente op zondag 20 december, 14:30 uur."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- quiz bliksem ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLIKSEMQUIZ　Lightning quiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Read the front page and choose the right answer　Answers on page 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Multiple choice", "B", "Buma will miss the 17 December deadline",
      "Buma haalt de deadline van... A. 15 december · B. 17 december · C. 15 januari", size=21)
qf.ex("A2", "Multiple choice", "B", "The advice comes around 15 January",
      "Het advies van Buma komt rond... A. 17 december · B. 15 januari · C. 1 januari", size=21)
qf.ex("A2", "Multiple choice", "A", "The minority cabinet is made up of D66, VVD and CDA",
      "Het minderheidskabinet bestaat uit... A. D66, VVD en CDA · B. D66, PVV en JA21 · C. VVD, CDA en SP", size=21)
qf.ex("A2", "Multiple choice", "B", "The Senate votes on the tax plan on 15 December",
      "De Eerste Kamer stemt over het Belastingplan op... A. 14 december · B. 15 december · C. 17 december", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-voorpagina.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LEVEN (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEVEN　Life", "De Lucerna", "NIVEAU A2　Kerstmarkten, treinen en vakantie　Christmas markets, trains and holidays")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("De kerstvakantie begint — en de trein krijgt een nummer", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2")
f.para("Zaterdag 19 december begint de kerstvakantie. Tot zondag 3 januari zijn de scholen dicht. Het is de laatste week vóór Kerstmis — en het drukste kerstmarktweekend van het jaar is zaterdag 19 en zondag 20 december.")
f.para("In Leiden is er een kerstmarkt van 17 tot 20 december — de tweede keer deze maand. In Maastricht is Magisch Maastricht op het Vrijthof, tot 27 december: gratis, met een ijsbaan en een reuzenrad van 45 meter. In Valkenburg is er een kerstmarkt in de grotten, tot 30 december (gesloten op 25 december; een kaartje kost 9 tot 11,30 euro).")
f.para("En het licht? Het Amsterdam Light Festival hangt tot 17 januari 19 lichtkunstwerken boven de grachten — elke avond van 16:30 tot 23:00 uur. Zaterdag 19 december is er een Light Night met extra programma. In Deventer was het Dickens Festijn op 12 en 13 december: de 34e editie, van 10:00 tot 17:00 uur in het Bergkwartier. Ruim 950 personages uit de boeken van Charles Dickens liepen door de straten. Nieuw dit jaar: toegang alleen met een kaartje met tijdslot — 7,50 euro online, 9 euro aan de deur; kinderen tot 7 jaar gratis.")
f.para("Zondag 13 december gaat de nieuwe dienstregeling van NS in. Vanaf dan heeft elke trein een lijnnummer: IC voor Intercity, ICD voor Intercity Direct en S voor Sprinter. De IC6 rijdt van Leeuwarden naar Den Haag, de IC5 van Groningen naar Den Haag. Nieuw is ook een Intercity Direct van Rotterdam naar Groningen, via de hogesnelheidslijn. En de rechtstreekse Intercity van Amsterdam naar Enschede komt terug in de spits.")
f.para("Let op: de treinen zijn viezer dan normaal. Sinds 10 november staken de schoonmakers van NS — ongeveer 35 procent staakt. NS haalde ongeveer tien te vieze treinen uit de dienst en deelt schoonmaakkitjes uit. Goed nieuws voor forenzen: de regionale ov-stakingen van 14, 15 en 18 december gaan niet door. Er is een voorlopig loonakkoord: 9,5 procent erbij in twee jaar.")
f.para("Op zaterdag 12 en 19 december zijn er Light Nights in Amsterdam: extra programma bij de lichtkunstwerken langs de grachten. De route is te lopen — en overal brandt licht in de donkerste maand van het jaar.")
f.para("Meer treinen dus: met de nieuwe dienstregeling rijdt NS ongeveer 20.000 kilometer per week extra. Wie met Kerstmis familie bezoekt, heeft meer keuze — kijk wel naar het lijnnummer, niet alleen naar de bestemming.")
f.head("DRIE DINGEN VOOR KERST", 23)
f.para("Eén: kies een markt — Maastricht is gratis en groot. Twee: neem de trein — kijk naar het lijnnummer, niet alleen naar de bestemming. Drie: kom op tijd — de leukste kramen zijn snel vol.")
f.box("ZO ONTHOUD JE HET　Recall", [
    ("«Op 19 december begint de kerstvakantie, op 13 december krijgt elke trein een lijnnummer — en op 19 december is het Light Night in Amsterdam.»", "serif", False, INK, 21.5, 1.4),
])
f.gloss("de kerstvakantie Christmas holiday · het lijnnummer line number · de dienstregeling timetable · de staking strike · de ijsbaan ice rink")
f.end_report()

# col 3: image + facts + en jij (sequential, measured)
ix = COLX[3]
image(p, "westertoren.jpg", ix, 200, CW, 272)
cy3 = caption(p, ix, 472, CW, "De Westertoren in Amsterdam. Zaterdag 19 december is het Light Night: extra licht boven de grachten — en in het weekend zijn de kerstmarkten open.",
              "Foto: Wim van Rossem / Anefo, Nationaal Archief — CC0")
facts = ["Leiden: kerstmarkt van 17 tot 20 december.",
         "Magisch Maastricht: tot 27 december, gratis, ijsbaan + reuzenrad van 45 meter.",
         "Valkenburg: kerstmarkt in de grotten, kaartje 9 tot 11,30 euro.",
         "Nieuwe dienstregeling NS: vanaf zondag 13 december, met lijnnummers IC, ICD en S."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 56
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WIST JE DAT?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Wat doe jij in de kerstvakantie — een kerstmarkt, of de trein naar familie? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie: de mooiste komen in VOL.9 (pagina 7, «Brieven van lezers»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("What are you doing in the Christmas holidays — visiting a Christmas market, or taking the train to family? Write two sentences in Dutch and send them in.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　Your turn", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "What are you doing in the Christmas holidays — visiting a Christmas market, or taking the train to family? Write two sentences in Dutch and send them in.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- kerstmarkt row: 4 boxes ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "KERSTVAKANTIE IN VIER WOORDEN　Four key words", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Wat hoort bij de kerstvakantie?　Which words belong to the Christmas holidays?", 20, "sans", False, GREY, anchor="end")
codes = [
    ("VAKANTIE", "de kerstvakantie", "Christmas holiday: school is out for two weeks"),
    ("TREIN", "de trein", "Train: it has a line number now"),
    ("LIJN", "het lijnnummer", "Line number: IC, ICD or S plus a number"),
    ("LICHT", "het lichtfestival", "Light festival: light art brightens the canals"),
]
for i, (t, lab, cn) in enumerate(codes):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 110, t, 32, "serif", True, OLIVE)
    lx = bx + 22 + text_w(t, "serif", True, 32) + 14
    lw = bx + CW - 22 - lx
    yy = p.para(lx, dy + 92, lab, 21.5, "serif", False, INK, lw, 1.36)
    p.para(lx, yy + 20, cn, 19, "sans", False, GREY, lw, 1.3)
p.para(MX, dy + 234, "Let op: de kerstvakantie begint op zaterdag 19 december. Meer over het Glazen Huis in Arnhem lees je op pagina 5.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Page 2 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed; find answers by number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Read the page 2 article and choose the correct answer.")
e.ex("A2", "Multiple choice", "B", "The Christmas holidays begin on Saturday 19 December",
     "De kerstvakantie begint op... A. 18 december · B. 19 december · C. 20 december", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "Magisch Maastricht runs until 27 December",
     "Magisch Maastricht is tot... A. 20 december · B. 27 december · C. 30 december", size=20, gap=8)
e.ex("A2", "Multiple choice", "A", "The Valkenburg market is in the caves",
     "De kerstmarkt in Valkenburg is in... A. de grotten · B. het centrum · C. een kerk", size=20, gap=8)
e.ex("A2", "Multiple choice", "A", "The new timetable starts on 13 December",
     "De nieuwe dienstregeling van NS gaat in op... A. 13 december · B. 14 december · C. 19 december", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "The strikes of 14, 15 and 18 December are cancelled",
     "De regionale ov-stakingen van 14, 15 en 18 december... A. gaan door · B. gaan niet door · C. beginnen pas in januari", size=20, gap=8)
e.head("B　WOORDEN", 25)
e.bridge("Fill in with a word from page 2.")
e.ex("A2", "Sentence completion", "kerstvakantie", "kerstvakantie = Christmas holiday",
     "Op 19 december begint de ___.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "lijnnummer", "lijnnummer = line number",
     "Elke trein heeft nu een ___, zoals IC6.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "dienstregeling", "dienstregeling = timetable",
     "De nieuwe ___ van NS gaat in op 13 december.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "staking", "staking = strike",
     "Sinds 10 november is er een ___ van de schoonmakers.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "ijsbaan", "ijsbaan = ice rink",
     "In Maastricht is er een ___ op het Vrijthof.", instr="Fill in", size=20, gap=8)
e.head("C　CIJFERS", 25)
e.bridge("Fill in with a number from page 2.")
e.ex("A2", "Sentence completion", "45", "The Maastricht wheel is 45 metres high",
     "Het reuzenrad in Maastricht is ___ meter hoog.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "9,5", "Regional public-transport pay rises 9.5% over two years",
     "Het loonakkoord is ___ procent erbij in twee jaar.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "35", "About 35% of NS cleaners are on strike",
     "Ongeveer ___ procent van de schoonmakers staakt.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "3", "The Christmas holidays run until 3 January",
     "De kerstvakantie duurt tot ___ januari.", instr="Fill in", size=20, gap=8)
e.head("D　WOORDEN", 25)
e.match_set("A2", "Vocabulary matching",
            ["de kerstvakantie", "het lijnnummer", "de dienstregeling", "de staking"],
            ["het nummer van een treinlijn, zoals IC6",
             "de tijd dat de scholen dicht zijn met Kerstmis",
             "werknemers die stoppen met werken uit protest",
             "het schema met alle vertrektijden van de treinen"],
            ["b", "a", "d", "c"],
            ["kerstvakantie=Christmas holiday b", "lijnnummer=line number a", "dienstregeling=timetable d", "staking=strike c"],
            instr="Match word to definition")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leven.svg")
print("P2 saved, exercises so far:", len(REG))
