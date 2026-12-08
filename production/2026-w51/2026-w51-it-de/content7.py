# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LINGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　SPRACHE", "La Lucerna", "Sprachfokus　Tre livelli, tre strumenti　Drei Stufen, drei Werkzeuge")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　IL FUTURO SEMPLICE", 24)
a.para("Per parlare del futuro usiamo il futuro semplice: andremo, vedremo, uscirà. «Mercoledì andremo al cinema» vuol dire che andremo, di sicuro. Il futuro è il tempo dei programmi: «Mercoledì vedremo Dune, giovedì vedremo Özpetek».", 21.5)
a.para("Attenzione: con «andare» il futuro è «andrò, andrai, andrà»; con «vedere» è «vedrò». E per questa settimana: «Sabato vedremo la finale di Ballando, domenica guarderemo Atalanta–Napoli».", 21.5)
a.bridge("Hinweis — Das futuro semplice spricht von Programmen und sicheren Dingen: andremo, vedremo, uscirà.")
a.ex("A2", "Vervollständige den Satz", "andremo", "andare al futuro, noi: andremo",
     "Mercoledì noi ___ (andare) al cinema a vedere Dune.", instr="Einsetzen", size=20.5, gap=10)
a.ex("A2", "Vervollständige den Satz", "vedremo", "vedere al futuro, noi: vedremo",
     "Giovedì noi ___ (vedere) il film di Özpetek.", instr="Einsetzen", size=20.5, gap=10)
a.ex("A2", "Vervollständige den Satz", "vincerà", "vincere al futuro, lui/lei: vincerà",
     "Chi ___ (vincere) la finale di «Ballando»?", instr="Einsetzen", size=20.5, gap=10)
a.ex("A2", "Mehrfachauswahl", "B", "Für die Zukunft steht das futuro semplice: vedrò",
     "Sabato ___ la finale. A. vedo · B. vedrò · C. vedevo", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONGIUNTIVO", 24)
b.para("Dopo «è bello che» e «spero che» usiamo il congiuntivo: sia, porti, vinca. «È bello che il Natale porti i regali»: ci piace, lo speriamo.", 21.5)
b.para("Con «pensare che» serve il congiuntivo: «Penso che la Lazio vinca lo scudetto». Ma con «so che» no: «So che la Lazio è prima».", 21.5)
b.bridge("Hinweis — Nach «è bello che», «spero che», «penso che» steht der presente congiuntivo: sia, porti, vinca.")
b.ex("B1", "Vervollständige den Satz", "porti", "è bello che + Konjunktiv: porti",
     "È bello che il Natale ___ (portare) i regali ai bambini.", instr="Einsetzen", size=20.5, gap=10)
b.ex("B1", "Vervollständige den Satz", "vinca", "pensare che + Konjunktiv: vinca",
     "Penso che la Lazio ___ (vincere) lo scudetto.", instr="Einsetzen", size=20.5, gap=10)
b.ex("B1", "Vervollständige den Satz", "sia", "spero che + Konjunktiv: sia",
     "Spero che il Dunesday ___ (essere) bellissimo.", instr="Einsetzen", size=20.5, gap=10)
b.ex("B1", "Mehrfachauswahl", "B", "Nach «pensare che» steht der Konjunktiv: vinca",
     "«Penso che la Lazio ___.» A. vince · B. vinca · C. vincerà", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + congiuntivo imperfetto usiamo il condizionale presente: «Se la manovra passasse, cambierebbero le tasse». È il periodo ipotetico dell'irrealtà: la condizione non è vera, è solo un'ipotesi.", 21.5)
c.para("Ma attenzione: «Se avessi tempo, leggerei di più» — il congiuntivo imperfetto dopo «se», il condizionale nella conseguenza. Non si dice «Se avrei tempo»: dopo «se» non va il condizionale.", 21.5)
c.bridge("Hinweis — se + congiuntivo imperfetto → condizionale presente; nach «se» steht nie der Konditional.")
c.ex("B2", "Vervollständige den Satz", "cambierebbero", "se + Konjunktiv → Konditional",
     "Se la manovra passasse, le tasse ___ (cambiare).", instr="Einsetzen", size=20.5, gap=10)
c.ex("B2", "Vervollständige den Satz", "leggeremmo", "se + Konjunktiv → Konditional: leggeremmo",
     "Se avessimo tempo, noi ___ (leggere) di più.", instr="Einsetzen", size=20.5, gap=10)
c.ex("B2", "Vervollständige den Satz", "avessi", "avere al congiuntivo imperfetto, io: avessi",
     "Se io ___ (avere) tempo, andrei alla Scala.", instr="Einsetzen", size=20.5, gap=10)
c.ex("B2", "Mehrfachauswahl", "B", "Nach «se» + Konjunktiv steht der Konditional: resterei",
     "«Se piovesse, ___ a casa.» A. resto · B. resterei · C. restavo", size=20.5, gap=10)
c.end_report()

# ---- Manzoni image under the B1 column (measured below the flow end) ----
dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 320 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 320)
    caption(p, COLX[1] + 81, dy0 + 320, 260, "Alessandro Manzoni, l'autore dei «Promessi sposi»: la lingua italiana è anche la sua.",
            "Foto: Francesco Hayez — Wikimedia Commons, dominio pubblico")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

# ---- col 3: errori tipici + parola + lettori ----
bx = COLX[3]
errs = [
    ("«Il Dunesday è martedì 16 dicembre.»", "→ «Il Dunesday è mercoledì 16 dicembre.»", "Es ist Mittwoch, nicht Dienstag."),
    ("«Il manovra è legge.»", "→ «La manovra è legge.»", "Feminin, nicht maskulin."),
    ("«Lo sciopero è venerdì 19 dicembre.»", "→ «Lo sciopero è venerdì 18 dicembre.»", "Es ist der 18., nicht der 19."),
    ("«La Lazio ha 33 punti.»", "→ «La Lazio ha 36 punti.»", "Es sind 36, nicht 33."),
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
wt = "« la tredicesima » è la mensilità in più che arriva a dicembre."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Die steuerfreie tredicesima ist nicht in die manovra aufgenommen worden: siehe Seite 6.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Die steuerfreie tredicesima ist nicht in die manovra aufgenommen worden: siehe Seite 6.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Questa settimana vado al cinema a vedere Dune con mio fratello. E voi?» — esempio della redazione"
li = "Beispiel der Redaktion: Es ist kein echter Brief rechtzeitig angekommen. Schickt eure Briefe: Die besten erscheinen in VOL.9."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
print("P7 col3 ends", ly + lh)

# ---- frasi della settimana (verbatim from this issue) ----
fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　SÄTZE DER WOCHE", 27, "sans", True, OLIVE)
quotes = [
    ("«Mercoledì 16 dicembre: due film, un solo giorno!»", "Der Tag des Dunesday, in Italien.", "Pagina 1"),
    ("«Caro Natale!»", "Wenn alles teurer wird, sagt man so.", "Pagina 2"),
    ("«la tregua di Natale»", "Vom 17.–18. Dezember an keine Streiks im Personenverkehr.", "Pagina 2"),
    ("«sono indiscrezioni, non l'elenco ufficiale»", "Die Namen der Big erfährt man erst am Freitag, 11. Dezember.", "Pagina 3"),
    ("«la Lazio resta l'unica squadra imbattuta»", "Der Tabellenführer hat nie verloren: 11 Siege und 3 Unentschieden.", "Pagina 4"),
    ("«dieci anni di prove, poi il palco»", "Alex Fontana gewinnt X Factor nach zehn Jahren Proben.", "Pagina 5"),
    ("«il calendario è stretto»", "Wenige Tage, viele Abstimmungen: Der Kalender ist eng.", "Pagina 6"),
    ("«approvato dal governo non vuol dire già legge»", "Ein Regierungsvorschlag ist noch kein Gesetz.", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 158
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- prossima settimana ----
py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　NÄCHSTE WOCHE (VOL.9)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "Il bilancio del Dunesday al botteghino; Natale venerdì 25 dicembre e Santo Stefano; Capodanno; la ripresa della Serie A a gennaio; le vostre lettere vere e i testi migliori della pagina 8. A lunedì!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
