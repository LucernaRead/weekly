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
p.text(MX, 92, "VOL.7", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "ELKE WEEK IN HET NEDERLANDS　CHAQUE SEMAINE", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK VAN 7 DECEMBER TOT EN MET 13 DECEMBER 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "De Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "HEBDOMADAIRE NÉERLANDAIS　VOL.7　TOP 2000　GOUDA", 36, "serif", True, OLIVE, anchor="middle", spacing=8)
p.text(975, 372, "DE WEKELIJKSE KRANT OM NEDERLANDS TE LEREN — HET ECHTE NEDERLAND, IN HET NEDERLANDS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "DE TOP 10 WORDT MAANDAG BEKEND!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Maandag 7 december, 17:00 uur: de tien beste liedjes aller tijden.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Le top 10 sera annoncé lundi", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Cette semaine: Gouda bij Kaarslicht　Le débat sur le Belastingplan", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
# "Maandag hoor je de top 10!" = 22 non-whitespace characters ≤ 56 (LIMITS.headline).
hy = 590
p.text(MX, hy + 26, "HET NIEUWS　À LA UNE", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Maandag hoor je de top 10!", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Van de redactie van De Lucerna　Leesniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Op maandag 7 december om 17:00 uur hoor je de top 10 van de Top 2000 op NPO Radio 2. Stemmen kan tot 16:00 uur — dan sluit de stemming. Het is de 28e editie van de lijst der lijsten: de lijst met de 2000 beste liedjes aller tijden.")
f.para("De hele lijst hoor je pas op maandag 14 december. De uitzending begint op vrijdag 25 december om 00:00 uur — voor het eerst helemaal op televisie, op NPO 3.")
f.para("Vorig jaar stond Bohemian Rhapsody van Queen op nummer 1, gevolgd door Piano Man van Billy Joel en Hotel California van de Eagles. Welke liedjes staan er dit jaar in de top 10? Maandagavond weet je het.")
f.para("De stembus reed vorige week door Nederland: zaterdag in Groningen, zondag in Diepenheim. Elke dag van 12:00 tot 16:00 uur kon je er stemmen: kies minimaal vijf en maximaal 35 liedjes — jouw Top 2000.")
f.para("En zaterdag 12 december om 10:00 uur begint de kaartverkoop voor het Top 2000 Café in Hilversum. Vorig jaar waren de kaarten snel weg — zet je wekker. De top 10 zelf stond bij het ter perse gaan nog niet vast — je hoort hem maandagavond, en je leest hem in VOL.8.")
f.bridge("Note — de top 10 le top 10 · stemmen voter · de stembus le bus de vote.")
f.box("DE WEEK IN CIJFERS　EN CHIFFRES", [
    ("7 — december, 17:00 uur: de top 10 wordt bekend (7 décembre 17 h 00 : le top 10 est annoncé)", "serif", False, INK, 20, 1.35),
    ("28 — e editie (28e édition)", "serif", False, INK, 20, 1.35),
    ("14 — december: de hele lijst (14 décembre : la liste complète)", "serif", False, INK, 20, 1.35),
    ("25 — december, 00:00 uur: de uitzending begint (25 décembre 00 h 00 : l'émission commence)", "serif", False, INK, 20, 1.35),
], tsize=20)
f.head("NU JIJ　À TOI DE JOUER", 25)
f.ex("A2", "Compléter les phrases", "7", "Le top 10 est annoncé le 7 décembre",
     "De top 10 hoor je op maandag ___ december.", size=19.5, gap=6)
f.ex("A2", "Compléter les phrases", "16:00", "Le vote se termine à 16 h 00",
     "Stemmen kan tot ___ uur.", size=19.5, gap=6)
f.ex("A2", "Compléter les phrases", "28", "C'est la 28e édition du Top 2000",
     "Het is de ___e editie van de Top 2000.", size=19.5, gap=6)
f.ex("A2", "Compléter les phrases", "14", "La liste complète est annoncée le 14 décembre",
     "De hele lijst hoor je op ___ december.", size=19.5, gap=6)
f.ex("A2", "Compléter les phrases", "00:00", "L'émission commence le 25 décembre à 00 h 00",
     "De uitzending begint op 25 december om ___ uur.", size=19.5, gap=6)
f.ex("B1", "Compléter les phrases", "Bohemian Rhapsody", "Le numéro 1 de l'an dernier était Bohemian Rhapsody de Queen",
     "Vorig jaar stond ___ van Queen op nummer 1.", size=19.5, gap=6)
f.end_report()

# ---- deze week agenda (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "DEZE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "　CETTE SEMAINE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Agenda van de week　CETTE SEMAINE", 19, "sans", False, GREY)
gt = [
    ("MA 7", "Top 2000: top 10, 17:00"),
    ("DI 8", "Eerste Kamer: Belastingplan"),
    ("WO 9", "PSV – Atlético, 21:00"),
    ("VR 11", "Gouda bij Kaarslicht, 19:50"),
    ("ZA 12", "Dickens Festijn Deventer"),
]
byy = gy + 150
for i, (lab, vol) in enumerate(gt):
    p.text(gx + 22, byy + 22, lab, 20, "serif", True, OLIVE)
    p.text(gx + 110, byy + 22, vol, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "Alle data en tijden staan ook", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in de artikelen op pagina 2–6.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "Voir pages 2–6 pour les dates et heures.", 19, "sans", False, GREY)

# ---- inhoud (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DEZE EDITIE　SOMMAIRE", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Kerstmarkten en afscheid", "A2"),
    ("Pag. 3", "Gouda bij Kaarslicht", "A2→B1"),
    ("Pag. 4", "Europees voetbal", "B1"),
    ("Pag. 5", "Elmer en Robinson", "B1"),
    ("Pag. 6", "Het Belastingplan", "B2"),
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
p.text(gx, my + 76, "«de top 10»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "de tien beste liedjes aller tijden.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 26, "Le top 10: les dix meilleures chansons de tous les temps.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1853, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "zakhorloge.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Een zakhorloge. Maandagmiddag telt Nederland af: om 16:00 uur sluit de stemming, om 17:00 uur hoor je de top 10. (meer op pagina 5)",
        "Foto: photo-nic.co.uk nic chiro / Unsplash — CC0")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-extra")
f2.head("NOG ÉÉN DAG STEMMEN", 25)
f2.para("Maandag tot 16:00 uur kun je nog stemmen: kies minimaal vijf liedjes voor jouw Top 2000. Daarna is het wachten — een uur later hoor je de top 10.", 22.5)
f2.para("En de hele lijst? Die hoor je pas op maandag 14 december. Tot die tijd is de top 10 een geheim — behalve voor de stemmers zelf.", 22.5)
f2.end_report()
# col 3 IN HET KORT
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN HET KORT　EN BREF", 24, "sans", True, OLIVE)
brefs = [
    ("TOP 2000 · P.5", "Stemmen tot maandag 7 december, 16:00 uur. De top 10 hoor je die avond, 17:00 uur."),
    ("BELASTINGPLAN · P.6", "De Eerste Kamer debatteert maandag en dinsdag; de stemming is op 15 december."),
    ("VOETBAL · P.4", "Speelronde 14: PSV blijft bovenaan met 32 punten — zie pagina 4."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- quiz bliksem ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLIKSEMQUIZ　QUIZ ÉCLAIR", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lis la page 1 et choisis la bonne réponse　Réponses page 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Choix unique", "B", "Le top 10 est annoncé le 7 décembre",
      "De top 10 hoor je op... A. 5 december · B. 7 december · C. 14 december", size=21)
qf.ex("A2", "Choix unique", "B", "Le vote se termine à 16 h 00",
      "Stemmen kan tot... A. 12:00 uur · B. 16:00 uur · C. 20:00 uur", size=21)
qf.ex("A2", "Choix unique", "C", "C'est la 28e édition du Top 2000",
      "De Top 2000 is dit jaar de... A. 26e editie · B. 27e editie · C. 28e editie", size=21)
qf.ex("A2", "Choix unique", "C", "Le numéro 1 de l'an dernier était Bohemian Rhapsody",
      "Vorig jaar stond op nummer 1... A. Piano Man · B. Hotel California · C. Bohemian Rhapsody", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-voorpagina.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LEVEN (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEVEN　LA VIE", "De Lucerna", "NIVEAU A2　Kerstmarkten en afscheid　Marchés de Noël et adieux")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Van Sinterklaas naar Kerstmis: de kerstmarkten zijn open", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2")
f.para("Zondag 6 december vertrekt Sinterklaas weer naar Spanje. In Muiden zwaaien de kinderen hem uit bij het Muiderslot: verzamelen om 17:15 uur, de boot vertrekt rond 17:45 uur. In Coevorden is er rond 18:30 uur een uitzwaaimoment. Daarna begint de kersttijd pas echt.")
f.para("Zondag 13 december is het de derde zondag van de advent. In de steden gaan de lichten aan en openen de kerstmarkten — het drukste kerstmarktweekend van het jaar is zaterdag 12 en zondag 13 december.")
f.para("In Haarlem is er van 11 tot 13 december een kerstmarkt met ongeveer 350 kramen — gratis. In Dordrecht is de Decembermarkt rond de Grote Kerk, van 10 tot 13 december. In Leiden is er een kerstmarkt van 11 tot 13 december — en nog een keer van 17 tot 20 december.")
f.para("In Groningen is de Zweedse kerstmarkt, op 12 en 13 december, voor 10 euro. In Utrecht is er een kerstmarkt bij Molen de Ster, ook op 12 en 13 december. In Zeist is Kerststad Zeist op 13 december, met meer dan 250 kramen.")
f.para("En de markten die al open zijn? Valkenburg in de grotten (tot 30 december, 9 tot 11 euro), het Amsterdam Light Festival (tot 17 januari) en de Winter Efteling (tot 31 januari). Kerstmis is overal.")
f.head("DRIE DINGEN VOOR DECEMBER", 23)
f.para("Eén: kies een markt — Haarlem is gratis en groot. Twee: neem de trein — in het weekend is het druk op de weg. Drie: kom op tijd — de leukste kramen zijn snel vol.")
f.box("ZO ONTHOUD JE HET　À RETENIR", [
    ("«Op 6 december zwaaien we Sinterklaas uit, op 13 december is het de derde advent — dan zijn de kerstmarkten open.»", "serif", False, INK, 21.5, 1.4),
], tsize=21)
f.gloss("de kerstmarkt marché de Noël · de kraam stand · uitzwaaien dire au revoir · de advent l'Avent · gratis gratuit.")
f.end_report()

# col 3: image + facts + en jij (sequential, measured)
ix = COLX[3]
image(p, "westertoren.jpg", ix, 200, CW, 272)
cy3 = caption(p, ix, 472, CW, "De Westertoren in Amsterdam. In december hangen er lichtkunstwerken boven de grachten — en in het weekend zijn de kerstmarkten open.",
              "Foto: Wim van Rossem / Anefo, Nationaal Archief — CC0")
facts = ["Haarlem: 11 tot 13 december, ongeveer 350 kramen, gratis.",
         "Dordrecht: Decembermarkt rond de Grote Kerk, 10 tot 13 december.",
         "Zweedse kerstmarkt Groningen: 12 en 13 december, 10 euro.",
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
etvous = "En jij? Ga jij naar een kerstmarkt, of kijk je liever naar de lichten? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie: de mooiste komen in VOL.8 (pagina 7, «Brieven van lezers»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Vas-tu au marché de Noël, ou préfères-tu regarder les lumières ? Écris deux phrases en néerlandais et envoie-les à la rédaction.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　ET TOI?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Vas-tu au marché de Noël, ou préfères-tu regarder les lumières ? Écris deux phrases en néerlandais et envoie-les à la rédaction.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- kerstmarkt row: 4 boxes ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "KERSTMARKT IN VIER WOORDEN　Quatre mots-clés", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Wat hoort bij de kerstmarkt?　Quels mots appartiennent au marché de Noël?", 20, "sans", False, GREY, anchor="end")
codes = [
    ("MARKT", "de kerstmarkt", "Marché de Noël : lumières, cadeaux"),
    ("KRAAM", "de kraam", "Stand : artisanat et gourmandises"),
    ("LICHT", "het kaarslicht", "Lueur des bougies : la lumière des bougies"),
    ("ADVENT", "de advent", "L'Avent : les quatre dimanches avant Noël"),
]
for i, (t, lab, cn) in enumerate(codes):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 110, t, 32, "serif", True, OLIVE)
    lx = bx + 22 + text_w(t, "serif", True, 32) + 14
    lw = bx + CW - 22 - lx
    yy = p.para(lx, dy + 92, lab, 21.5, "serif", False, INK, lw, 1.36)
    p.para(lx, yy + 20, cn, 19, "sans", False, GREY, lw, 1.3)
p.para(MX, dy + 234, "Let op: Sinterklaas vertrekt op 6 december. Meer over Gouda bij Kaarslicht lees je op pagina 3.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　EXERCICES DE LA PAGE 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés ; trouve ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lis l'article de la page 2 et choisis la bonne réponse.")
e.ex("A2", "Choix unique", "B", "Sinterklaas part le 6 décembre",
     "Sinterklaas vertrekt op... A. 5 december · B. 6 december · C. 13 december", size=20, gap=8)
e.ex("A2", "Choix unique", "C", "Le troisième dimanche de l'Avent est le 13 décembre",
     "De derde zondag van de advent is op... A. 6 december · B. 12 december · C. 13 december", size=20, gap=8)
e.ex("A2", "Choix unique", "B", "Le marché de Noël de Haarlem compte environ 350 stands",
     "De kerstmarkt in Haarlem heeft ongeveer... A. 250 kramen · B. 350 kramen · C. 450 kramen", size=20, gap=8)
e.ex("A2", "Choix unique", "B", "Le marché de Noël suédois de Groningue coûte 10 euros",
     "De Zweedse kerstmarkt in Groningen kost... A. gratis · B. 10 euro · C. 20 euro", size=20, gap=8)
e.ex("A2", "Choix unique", "A", "Le marché de Valkenburg est dans les grottes",
     "De kerstmarkt in Valkenburg is in... A. de grotten · B. het centrum · C. een kerk", size=20, gap=8)
e.head("B　WOORDEN", 25)
e.bridge("Complète avec les mots de la page 2.")
e.ex("A2", "Compléter les phrases", "kerstmarkt", "kerstmarkt = marché de Noël",
     "In december bezoeken veel mensen een ___.", instr="Compléter", size=20, gap=8)
e.ex("A2", "Compléter les phrases", "kraam", "kraam = stand",
     "Op de markt koop je lekkers bij een ___.", instr="Compléter", size=20, gap=8)
e.ex("A2", "Compléter les phrases", "uitzwaaien", "uitzwaaien = dire au revoir",
     "Wij gaan Sinterklaas ___ bij het Muiderslot.", instr="Compléter", size=20, gap=8)
e.ex("A2", "Compléter les phrases", "advent", "advent = l'Avent",
     "Zondag 13 december is de derde zondag van de ___.", instr="Compléter", size=20, gap=8)
e.ex("A2", "Compléter les phrases", "gratis", "gratis = gratuit",
     "De kerstmarkt in Haarlem is ___.", instr="Compléter", size=20, gap=8)
e.head("C　CIJFERS", 25)
e.bridge("Complète avec les chiffres de la page 2.")
e.ex("A2", "Compléter les phrases", "350", "Le marché de Haarlem compte environ 350 stands",
     "De kerstmarkt in Haarlem heeft ongeveer ___ kramen.", instr="Compléter", size=20, gap=8)
e.ex("A2", "Compléter les phrases", "10", "Le marché suédois de Groningue coûte 10 euros",
     "De Zweedse kerstmarkt in Groningen kost ___ euro.", instr="Compléter", size=20, gap=8)
e.ex("A2", "Compléter les phrases", "250", "Kerststad Zeist compte plus de 250 stands",
     "Kerststad Zeist heeft meer dan ___ kramen.", instr="Compléter", size=20, gap=8)
e.ex("A2", "Compléter les phrases", "13", "Le troisième dimanche de l'Avent est le 13 décembre",
     "De derde zondag van de advent is op ___ december.", instr="Compléter", size=20, gap=8)
e.head("D　WOORDEN", 25)
e.match_set("A2", "Associer les mots",
            ["de kerstmarkt", "de kraam", "uitzwaaien", "de advent"],
            ["een kleine winkel op de markt",
             "afscheid nemen van iemand die vertrekt",
             "de vier zondagen voor Kerstmis",
             "een markt met lichtjes en cadeaus in december"],
            ["d", "a", "b", "c"],
            ["kerstmarkt=marché de Noël d", "kraam=stand a", "uitzwaaien=dire au revoir b", "advent=l'Avent c"],
            instr="Associe les paires")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leven.svg")
print("P2 saved, exercises so far:", len(REG))
