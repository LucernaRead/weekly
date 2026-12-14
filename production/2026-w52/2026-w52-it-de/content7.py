# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　SPRACHE", "La Lucerna", "Sprachfokus　Tre livelli, tre strumenti　Drei Stufen, drei Werkzeuge")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　IL FUTURO SEMPLICE", 24)
a.para("Per parlare del futuro usiamo il futuro semplice: andremo, vedremo, uscirà. «Martedì andremo a San Siro» vuol dire che andremo, di sicuro. Il futuro è il tempo dei programmi: «Martedì vedremo la finale, venerdì vedremo un film».", 21.5)
a.para("Attenzione: con «andare» il futuro è «andrò, andrai, andrà»; con «vedere» è «vedrò». E per questa settimana: «Venerdì mangeremo il panettone, sabato giocheremo a pallavolo».", 21.5)
a.bridge("Hinweis — Das futuro semplice spricht von Programmen und sicheren Dingen: andremo, vedremo, uscirà.")
a.ex("A2", "Vervollständige den Satz", "andremo", "andare al futuro, noi: andremo",
     "Martedì noi ___ (andare) a San Siro per la finale.", instr="Einsetzen", size=20.5, gap=10)
a.ex("A2", "Vervollständige den Satz", "vedremo", "vedere al futuro, noi: vedremo",
     "Venerdì noi ___ (vedere) una commedia al cinema.", instr="Einsetzen", size=20.5, gap=10)
a.ex("A2", "Vervollständige den Satz", "vincerà", "vincere al futuro, lui/lei: vincerà",
     "Chi ___ (vincere) la Supercoppa martedì sera?", instr="Einsetzen", size=20.5, gap=10)
a.ex("A2", "Mehrfachauswahl", "B", "Für die Zukunft steht das futuro semplice: vedrò",
     "Martedì ___ la finale. A. vedo · B. vedrò · C. vedevo", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONGIUNTIVO", 24)
b.para("Dopo «è bello che» e «spero che» usiamo il congiuntivo: sia, porti, vinca. «È bello che il Natale porti i regali»: ci piace, lo speriamo.", 21.5)
b.para("Con «pensare che» serve il congiuntivo: «Penso che la Lazio vinca la Supercoppa». Ma con «so che» no: «So che la Lazio è prima».", 21.5)
b.bridge("Hinweis — Nach «è bello che», «spero che», «penso che» steht der presente congiuntivo: sia, porti, vinca.")
b.ex("B1", "Vervollständige den Satz", "porti", "è bello che + Konjunktiv: porti",
     "È bello che il Natale ___ (portare) i regali ai bambini.", instr="Einsetzen", size=20.5, gap=10)
b.ex("B1", "Vervollständige den Satz", "vinca", "pensare che + Konjunktiv: vinca",
     "Penso che la Lazio ___ (vincere) la Supercoppa.", instr="Einsetzen", size=20.5, gap=10)
b.ex("B1", "Vervollständige den Satz", "sia", "spero che + Konjunktiv: sia",
     "Spero che la finale ___ (essere) bellissima.", instr="Einsetzen", size=20.5, gap=10)
b.ex("B1", "Mehrfachauswahl", "B", "Nach «pensare che» steht der Konjunktiv: vinca",
     "«Penso che la Lazio ___.» A. vince · B. vinca · C. vincerà", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + congiuntivo imperfetto usiamo il condizionale presente: «Se la manovra passasse, cambierebbero le tasse». È il periodo ipotetico dell'irrealtà: la condizione non è vera, è solo un'ipotesi.", 21.5)
c.para("Ma attenzione: «Se avessi tempo, leggerei di più» — il congiuntivo imperfetto dopo «se», il condizionale nella conseguenza. Non si dice «Se avrei tempo»: dopo «se» non va il condizionale.", 21.5)
c.bridge("Hinweis — se + congiuntivo imperfetto → condizionale presente; nach «se» steht nie der Konditional.")
c.ex("B2", "Vervollständige den Satz", "cambierebbero", "se + Konjunktiv → Konditional",
     "Se la manovra passasse, le tasse ___ (cambiare).", instr="Einsetzen", size=20.5, gap=10)
c.ex("B2", "Vervollständige den Satz", "leggeremmo", "se + Konjunktiv: leggeremmo",
     "Se avessimo tempo, noi ___ (leggere) di più.", instr="Einsetzen", size=20.5, gap=10)
c.ex("B2", "Vervollständige den Satz", "avessi", "avere al congiuntivo imperfetto, io: avessi",
     "Se io ___ (avere) un biglietto, andrei a San Siro.", instr="Einsetzen", size=20.5, gap=10)
c.ex("B2", "Mehrfachauswahl", "B", "Nach «se» + Konjunktiv steht der Konditional: resterei",
     "«Se piovesse, ___ a casa.» A. resto · B. resterei · C. restavo", size=20.5, gap=10)
c.end_report()

dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 280 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 280)
    caption(p, COLX[1] + 81, dy0 + 280, 260, "Alessandro Manzoni, l'autore dei «Promessi sposi»: la lingua italiana è anche la sua.",
            "Foto: Francesco Hayez — Wikimedia Commons, dominio pubblico")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

bx = COLX[3]
errs = [
    ("«La finale è lunedì 22 dicembre.»", "→ «La finale è martedì 22 dicembre.»", "Es ist Dienstag, nicht Montag."),
    ("«Il manovra è legge.»", "→ «La manovra è legge.»", "Feminin, nicht maskulin."),
    ("«Natale è sabato 25 dicembre.»", "→ «Natale è venerdì 25 dicembre.»", "Es ist Freitag, nicht Samstag."),
    ("«La Lazio ha 34 punti.»", "→ «La Lazio ha 39 punti.»", "Es sind 39, nicht 34."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 194
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERRORI TIPICI　FEHLER", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 26
wt = "« la finale secca » è una sola partita che decide il trofeo."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Dienstag, 22. Dezember, Inter–Lazio in San Siro: siehe Seite 1.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Dienstag, 22. Dezember, Inter–Lazio in San Siro: siehe Seite 1.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! A Natale scelgo il pandoro, come i più giovani. E voi?» — esempio della redazione"
li = "Beispiel der Redaktion: Es ist kein echter Brief rechtzeitig angekommen. Schickt eure Briefe: Die besten erscheinen in VOL.10."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
print("P7 col3 ends", ly + lh)

fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　SÄTZE DER WOCHE", 27, "sans", True, OLIVE)
quotes = [
    ("«La Supercoppa torna a casa»", "Nach vier Ausgaben in Riad ist das Finale in San Siro.", "Pagina 1"),
    ("«la finale secca»", "Ein einziges Spiel entscheidet die Trophäe.", "Pagina 1"),
    ("«Panettone o pandoro?»", "Zu Weihnachten müssen sich in Italien alle entscheiden.", "Pagina 2"),
    ("«il giorno più corto dell'anno»", "Die Sonnenwende, Montag, 21. Dezember.", "Pagina 2"),
    ("«i Campioni di Sanremo 2027 sono 25»", "Zwei Giovani-Sieger: eine Überraschung.", "Pagina 3"),
    ("«prima e imbattuta»", "Lazio hat 39 Punkte und nie verloren.", "Pagina 4"),
    ("«il pallone è quello della pallavolo»", "Am Stephanstag kein Serie-A-Fußball.", "Pagina 4"),
    ("«approvato dal governo non vuol dire già legge»", "Ein Regierungsvorschlag ist noch kein Gesetz.", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 158
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　NÄCHSTE WOCHE (VOL.10)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "Capodanno giovedì 31 dicembre; lo sci di Bormio il 28 e 29; la Serie A riprende sabato 2 gennaio; l'Epifania il 6 gennaio; le vostre lettere vere e i testi migliori della pagina 8. Buon anno!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
