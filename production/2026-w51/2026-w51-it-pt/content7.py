# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LINGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　LÍNGUA", "La Lucerna", "Foco na língua　Tre livelli, tre strumenti　Três níveis, três ferramentas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　IL FUTURO SEMPLICE", 24)
a.para("Per parlare del futuro usiamo il futuro semplice: andremo, vedremo, uscirà. «Mercoledì andremo al cinema» vuol dire che andremo, di sicuro. Il futuro è il tempo dei programmi: «Mercoledì vedremo Dune, giovedì vedremo Özpetek».", 21.5)
a.para("Attenzione: con «andare» il futuro è «andrò, andrai, andrà»; con «vedere» è «vedrò». E per questa settimana: «Sabato vedremo la finale di Ballando, domenica guarderemo Atalanta–Napoli».", 21.5)
a.bridge("Nota — o futuro semplice fala de planos e de coisas certas: andremo, vedremo, uscirà.")
a.ex("A2", "Completa a frase", "andremo", "andare al futuro, noi: andremo",
     "Mercoledì noi ___ (andare) al cinema a vedere Dune.", instr="Completa a frase", size=20.5, gap=10)
a.ex("A2", "Completa a frase", "vedremo", "vedere al futuro, noi: vedremo",
     "Giovedì noi ___ (vedere) il film di Özpetek.", instr="Completa a frase", size=20.5, gap=10)
a.ex("A2", "Completa a frase", "vincerà", "vincere al futuro, lui/lei: vincerà",
     "Chi ___ (vincere) la finale di «Ballando»?", instr="Completa a frase", size=20.5, gap=10)
a.ex("A2", "Escolha múltipla", "B", "Para o futuro usa-se o futuro semplice: vedrò",
     "Sabato ___ la finale. A. vedo · B. vedrò · C. vedevo", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONGIUNTIVO", 24)
b.para("Dopo «è bello che» e «spero che» usiamo il congiuntivo: sia, porti, vinca. «È bello che il Natale porti i regali»: ci piace, lo speriamo.", 21.5)
b.para("Con «pensare che» serve il congiuntivo: «Penso che la Lazio vinca lo scudetto». Ma con «so che» no: «So che la Lazio è prima».", 21.5)
b.bridge("Nota — depois de «è bello che», «spero che», «penso che» usa-se o presente do congiuntivo: sia, porti, vinca.")
b.ex("B1", "Completa a frase", "porti", "è bello che + congiuntivo: porti",
     "È bello che il Natale ___ (portare) i regali ai bambini.", instr="Completa a frase", size=20.5, gap=10)
b.ex("B1", "Completa a frase", "vinca", "pensare che + congiuntivo: vinca",
     "Penso che la Lazio ___ (vincere) lo scudetto.", instr="Completa a frase", size=20.5, gap=10)
b.ex("B1", "Completa a frase", "sia", "spero che + congiuntivo: sia",
     "Spero che il Dunesday ___ (essere) bellissimo.", instr="Completa a frase", size=20.5, gap=10)
b.ex("B1", "Escolha múltipla", "B", "Depois de «pensare che» usa-se o congiuntivo: vinca",
     "«Penso che la Lazio ___.» A. vince · B. vinca · C. vincerà", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + congiuntivo imperfetto usiamo il condizionale presente: «Se la manovra passasse, cambierebbero le tasse». È il periodo ipotetico dell'irrealtà: la condizione non è vera, è solo un'ipotesi.", 21.5)
c.para("Ma attenzione: «Se avessi tempo, leggerei di più» — il congiuntivo imperfetto dopo «se», il condizionale nella conseguenza. Non si dice «Se avrei tempo»: dopo «se» non va il condizionale.", 21.5)
c.bridge("Nota — se + imperfeito do congiuntivo → presente do condizionale; depois de «se» nunca se usa o condizionale.")
c.ex("B2", "Completa a frase", "cambierebbero", "se + congiuntivo → condizionale",
     "Se la manovra passasse, le tasse ___ (cambiare).", instr="Completa a frase", size=20.5, gap=10)
c.ex("B2", "Completa a frase", "leggeremmo", "se + congiuntivo → condizionale: leggeremmo",
     "Se avessimo tempo, noi ___ (leggere) di più.", instr="Completa a frase", size=20.5, gap=10)
c.ex("B2", "Completa a frase", "avessi", "avere al congiuntivo imperfetto, io: avessi",
     "Se io ___ (avere) tempo, andrei alla Scala.", instr="Completa a frase", size=20.5, gap=10)
c.ex("B2", "Escolha múltipla", "B", "Depois de «se» + congiuntivo usa-se o condizionale: resterei",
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
    ("«Il Dunesday è martedì 16 dicembre.»", "→ «Il Dunesday è mercoledì 16 dicembre.»", "É quarta-feira, não terça-feira."),
    ("«Il manovra è legge.»", "→ «La manovra è legge.»", "Feminino, não masculino."),
    ("«Lo sciopero è venerdì 19 dicembre.»", "→ «Lo sciopero è venerdì 18 dicembre.»", "É o 18, não o 19."),
    ("«La Lazio ha 33 punti.»", "→ «La Lazio ha 36 punti.»", "São 36, não 33."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 194
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERRORI TIPICI　ERROS", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 26
wt = "« la tredicesima » è la mensilità in più che arriva a dicembre."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("A tredicesima isenta de impostos não entrou na manovra: ver página 6.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "A tredicesima isenta de impostos não entrou na manovra: ver página 6.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Questa settimana vado al cinema a vedere Dune con mio fratello. E voi?» — esempio della redazione"
li = "Exemplo da redação: nenhuma carta verdadeira chegou a tempo. Enviem as vossas: as melhores saem no VOL.9."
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
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　FRASES DA SEMANA", 27, "sans", True, OLIVE)
quotes = [
    ("«Mercoledì 16 dicembre: due film, un solo giorno!»", "O dia do Dunesday, em Itália.", "Página 1"),
    ("«Caro Natale!»", "Quando tudo custa mais, diz-se assim.", "Página 2"),
    ("«la tregua di Natale»", "De 17–18 de dezembro não há greves nos transportes de passageiros.", "Página 2"),
    ("«sono indiscrezioni, non l'elenco ufficiale»", "Os nomes dos Big só se conhecem na sexta-feira, 11 de dezembro.", "Página 3"),
    ("«la Lazio resta l'unica squadra imbattuta»", "A líder nunca perdeu: 11 vitórias e 3 empates.", "Página 4"),
    ("«dieci anni di prove, poi il palco»", "Alex Fontana ganha o X Factor após dez anos de ensaios.", "Página 5"),
    ("«il calendario è stretto»", "Poucos dias, muitos votos: o calendário é apertado.", "Página 6"),
    ("«approvato dal governo non vuol dire già legge»", "Uma proposta do governo ainda não é uma lei.", "Página 6"),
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
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　A PRÓXIMA SEMANA (VOL.9)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "Il bilancio del Dunesday al botteghino; Natale venerdì 25 dicembre e Santo Stefano; Capodanno; la ripresa della Serie A a gennaio; le vostre lettere vere e i testi migliori della pagina 8. A lunedì!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
