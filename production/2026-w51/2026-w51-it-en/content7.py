# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LINGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　LANGUAGE", "La Lucerna", "Language focus　Tre livelli, tre strumenti　Three levels, three tools")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　IL FUTURO SEMPLICE", 24)
a.para("Per parlare del futuro usiamo il futuro semplice: andremo, vedremo, uscirà. «Mercoledì andremo al cinema» vuol dire che andremo, di sicuro. Il futuro è il tempo dei programmi: «Mercoledì vedremo Dune, giovedì vedremo Özpetek».", 21.5)
a.para("Attenzione: con «andare» il futuro è «andrò, andrai, andrà»; con «vedere» è «vedrò». E per questa settimana: «Sabato vedremo la finale di Ballando, domenica guarderemo Atalanta–Napoli».", 21.5)
a.bridge("Note — the futuro semplice talks about plans and sure things: andremo, vedremo, uscirà.")
a.ex("A2", "Complete the sentence", "andremo", "andare al futuro, noi: andremo",
     "Mercoledì noi ___ (andare) al cinema a vedere Dune.", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Complete the sentence", "vedremo", "vedere al futuro, noi: vedremo",
     "Giovedì noi ___ (vedere) il film di Özpetek.", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Complete the sentence", "vincerà", "vincere al futuro, lui/lei: vincerà",
     "Chi ___ (vincere) la finale di «Ballando»?", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Multiple choice", "B", "For the future use the futuro semplice: vedrò",
     "Sabato ___ la finale. A. vedo · B. vedrò · C. vedevo", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONGIUNTIVO", 24)
b.para("Dopo «è bello che» e «spero che» usiamo il congiuntivo: sia, porti, vinca. «È bello che il Natale porti i regali»: ci piace, lo speriamo.", 21.5)
b.para("Con «pensare che» serve il congiuntivo: «Penso che la Lazio vinca lo scudetto». Ma con «so che» no: «So che la Lazio è prima».", 21.5)
b.bridge("Note — after «è bello che», «spero che», «penso che» the present subjunctive is used: sia, porti, vinca.")
b.ex("B1", "Complete the sentence", "porti", "è bello che + subjunctive: porti",
     "È bello che il Natale ___ (portare) i regali ai bambini.", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Complete the sentence", "vinca", "pensare che + subjunctive: vinca",
     "Penso che la Lazio ___ (vincere) lo scudetto.", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Complete the sentence", "sia", "spero che + subjunctive: sia",
     "Spero che il Dunesday ___ (essere) bellissimo.", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Multiple choice", "B", "After «pensare che» use the subjunctive: vinca",
     "«Penso che la Lazio ___.» A. vince · B. vinca · C. vincerà", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + congiuntivo imperfetto usiamo il condizionale presente: «Se la manovra passasse, cambierebbero le tasse». È il periodo ipotetico dell'irrealtà: la condizione non è vera, è solo un'ipotesi.", 21.5)
c.para("Ma attenzione: «Se avessi tempo, leggerei di più» — il congiuntivo imperfetto dopo «se», il condizionale nella conseguenza. Non si dice «Se avrei tempo»: dopo «se» non va il condizionale.", 21.5)
c.bridge("Note — se + imperfect subjunctive → present conditional; after «se» the conditional is never used.")
c.ex("B2", "Complete the sentence", "cambierebbero", "se + subjunctive → conditional",
     "Se la manovra passasse, le tasse ___ (cambiare).", instr="Fill in", size=20.5, gap=10)
c.ex("B2", "Complete the sentence", "leggeremmo", "se + subjunctive → conditional: leggeremmo",
     "Se avessimo tempo, noi ___ (leggere) di più.", instr="Fill in", size=20.5, gap=10)
c.ex("B2", "Complete the sentence", "avessi", "avere al congiuntivo imperfetto, io: avessi",
     "Se io ___ (avere) tempo, andrei alla Scala.", instr="Fill in", size=20.5, gap=10)
c.ex("B2", "Multiple choice", "B", "After «se» + subjunctive use the conditional: resterei",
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
    ("«Il Dunesday è martedì 16 dicembre.»", "→ «Il Dunesday è mercoledì 16 dicembre.»", "It's Wednesday, not Tuesday."),
    ("«Il manovra è legge.»", "→ «La manovra è legge.»", "Feminine, not masculine."),
    ("«Lo sciopero è venerdì 19 dicembre.»", "→ «Lo sciopero è venerdì 18 dicembre.»", "It's the 18th, not the 19th."),
    ("«La Lazio ha 33 punti.»", "→ «La Lazio ha 36 punti.»", "It's 36, not 33."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 194
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERRORI TIPICI　MISTAKES", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 26
wt = "« la tredicesima » è la mensilità in più che arriva a dicembre."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("The tax-free thirteenth month's pay is not in the budget bill: see page 6.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "The tax-free thirteenth month's pay is not in the budget bill: see page 6.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Questa settimana vado al cinema a vedere Dune con mio fratello. E voi?» — esempio della redazione"
li = "Editors' example: no real letter arrived in time. Send yours: the best ones appear in VOL.9."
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
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　SENTENCES OF THE WEEK", 27, "sans", True, OLIVE)
quotes = [
    ("«Mercoledì 16 dicembre: due film, un solo giorno!»", "Dunesday in Italy.", "Pagina 1"),
    ("«Caro Natale!»", "What you say when everything costs more.", "Pagina 2"),
    ("«la tregua di Natale»", "No passenger-transport strikes from 17–18 December.", "Pagina 2"),
    ("«l'elenco ufficiale è arrivato venerdì 11 dicembre»", "The official list arrived on Friday 11 December.", "Pagina 3"),
    ("«la Lazio resta l'unica squadra imbattuta»", "The league leaders have never lost: 11 wins and 3 draws.", "Pagina 4"),
    ("«dieci anni di prove, poi il palco»", "Alex Fontana wins X Factor after ten years of practice.", "Pagina 5"),
    ("«il calendario è stretto»", "Few days, many votes: the schedule is tight.", "Pagina 6"),
    ("«approvato dal governo non vuol dire già legge»", "A government proposal is not yet a law.", "Pagina 6"),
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
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　NEXT WEEK (VOL.9)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "Il bilancio del Dunesday al botteghino; Natale venerdì 25 dicembre e Santo Stefano; Capodanno; la ripresa della Serie A a gennaio; le vostre lettere vere e i testi migliori della pagina 8. A lunedì!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
