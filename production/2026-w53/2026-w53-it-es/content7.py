# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　LENGUA", "La Lucerna", "La lengua en detalle　Tre livelli, tre strumenti　Tres niveles, tres recursos")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　LE DATE E LE ORE", 24)
a.para("Per le date usiamo «il»: il 31 dicembre, il 1 gennaio, il 6 gennaio. Per le ore usiamo «alle»: alle 11.30, alle 20.45. Ma a mezzanotte e a mezzogiorno non usiamo «alle»: «il brindisi è a mezzanotte», «il tuffo è a mezzogiorno».", 21.5)
a.para("E i giorni della settimana? «Giovedì 31 dicembre» e «venerdì 1 gennaio»: prima il giorno, poi la data. Attenzione: il primo gennaio si dice «il primo gennaio», non «il uno gennaio».", 21.5)
a.bridge("Nota — il + fecha, alle + hora; pero a mezzanotte, a mezzogiorno.")
a.para("Esempi dalla settimana: «La discesa libera è lunedì 28 dicembre alle 11.30», «Il concerto della Fenice è venerdì 1 gennaio alle 11.15», «Il brindisi è a mezzanotte». Date, ore e giorni: con tre parole — il, alle, a — si dice tutto il calendario.", 21.5)
a.ex("A2", "Completa la frase", "il", "Para las fechas: il 31 dicembre",
     "La festa in piazza è ___ 31 dicembre.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "alle", "Para las horas: alle 11.30",
     "La discesa libera a Bormio è ___ 11.30.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "a", "A mezzanotte, sin «alle»",
     "Il brindisi è ___ mezzanotte.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Opción múltiple", "B", "Se dice «il primo gennaio»",
     "«___ gennaio è festa.» A. Il uno · B. Il primo · C. Alle uno", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　SPERO CHE + CONGIUNTIVO", 24)
b.para("Dopo «spero che» e «è bello che» usiamo il congiuntivo: sia, faccia, vinca. «Spero che il 2027 sia un anno sereno»: è un desiderio, non una certezza. I buoni propositi cominciano così.", 21.5)
b.para("Ma con «so che» no: «So che il 1 gennaio è festa». La certezza usa l'indicativo, la speranza usa il congiuntivo.", 21.5)
b.bridge("Nota — tras «spero che» y «è bello che», subjuntivo presente: sia, faccia, vinca.")
b.ex("B1", "Completa la frase", "sia", "spero che + subjuntivo: sia",
     "Spero che il 2027 ___ (essere) un anno sereno.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "faccia", "spero che + subjuntivo: faccia",
     "Spero che il 31 dicembre ___ (fare) bel tempo in piazza.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "vinca", "spero che + subjuntivo: vinca",
     "Spero che la mia squadra ___ (vincere) il 2 gennaio.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Opción múltiple", "B", "Tras «spero che» se usa el subjuntivo: sia",
     "«Spero che il concerto ___ bello.» A. è · B. sia · C. sarà", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + congiuntivo imperfetto usiamo il condizionale presente: «Se la manovra non passasse, scatterebbe l'esercizio provvisorio». È il periodo ipotetico dell'irrealtà: la condizione non è vera, è solo un'ipotesi.", 21.5)
c.para("Ma attenzione: «Se avessi tempo, andrei a Orvieto per il jazz» — il congiuntivo imperfetto dopo «se», il condizionale nella conseguenza. Non si dice «Se avrei tempo»: dopo «se» non va il condizionale.", 21.5)
c.bridge("Nota — se + subjuntivo imperfecto → condicional presente; tras «se» nunca se usa el condicional.")
c.para("Esempi dalla settimana: «Se fossi a Palermo, andrei in piazza Ruggero Settimo», «Se avessimo i biglietti, ascolteremmo il concerto della Fenice». L'ipotesi è irreale, ma la grammatica è vera.", 21.5)
c.ex("B2", "Completa la frase", "scatterebbe", "se + subjuntivo: condicional",
     "Se la manovra non passasse, ___ (scattare) l'esercizio provvisorio.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "andremmo", "se + subjuntivo: condicional, andremmo",
     "Se avessimo tempo, noi ___ (andare) a Orvieto per il jazz.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "avessi", "avere en el subjuntivo imperfecto, io: avessi",
     "Se io ___ (avere) un biglietto, andrei alla Fenice.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Opción múltiple", "B", "Tras «se» + subjuntivo se usa el condicional: resterei",
     "«Se piovesse il 31 dicembre, ___ a casa.» A. resto · B. resterei · C. restavo", size=20.5, gap=10)
c.end_report()

dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 280 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 280)
    caption(p, COLX[1] + 81, dy0 + 280, 260, "Alessandro Manzoni, el autor de «Promessi sposi»: la lengua italiana es también la suya.",
            "Foto: Francesco Hayez — Wikimedia Commons, dominio público")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

bx = COLX[3]
errs = [
    ("«Capodanno è venerdì 31 dicembre.»", "→ «Capodanno è giovedì 31 dicembre.»", "Es jueves, no viernes."),
    ("«Il manovra è legge.»", "→ «La manovra è legge.»", "Femenino, no masculino."),
    ("«La Serie A riprende il 31 dicembre.»", "→ «La Serie A riprende il 2 gennaio.»", "Vuelve el 2 de enero."),
    ("«I Campioni di Sanremo sono 24.»", "→ «I Campioni di Sanremo sono 25.»", "Son 25, no 24."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 194
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERRORI TIPICI　ERRORES", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 26
wt = "« il brindisi » a mezzanotte si alza il bicchiere e si dice «Buon anno!»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Jueves 31 de diciembre, en la plaza o en casa: mira la página 1.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Jueves 31 de diciembre, en la plaza o en casa: mira la página 1.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Il mio proposito per il 2027 è leggere un libro in italiano. E voi?» — esempio della redazione"
li = "Ejemplo de la redacción: ninguna carta verdadera llegó a tiempo. Envía la tuya: las mejores saldrán en el VOL.11."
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
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　FRASES DE LA SEMANA", 27, "sans", True, OLIVE)
quotes = [
    ("«l'Italia festeggia il Capodanno in piazza»", "Jueves 31 de diciembre, conciertos en toda Italia.", "Página 1"),
    ("«il brindisi è per tutti»", "En la plaza o en casa, a medianoche.", "Página 1"),
    ("«Lenticchie a Capodanno, soldi tutto l'anno»", "El refrán de la mesa italiana.", "Página 2"),
    ("«fare il ponte»", "Dos días libres, seis días en casa.", "Página 2"),
    ("«Una città intera che suona per cinque giorni»", "Orvieto y Umbria Jazz Winter.", "Página 3"),
    ("«la Coppa del Mondo torna a casa»", "El esquí en Bormio, en la Stelvio.", "Página 4"),
    ("«Prima il Capodanno in piazza, poi le canzoni nuove a febbraio»", "Los cantantes de Sanremo en las plazas.", "Página 5"),
    ("«approvato dal governo non vuol dire già legge»", "Una propuesta del gobierno aún no es una ley.", "Página 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 158
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　LA SEMANA QUE VIENE (VOL.11)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "L'Epifania mercoledì 6 gennaio e la Befana; i saldi dal 5 gennaio; la Lotteria Italia; la Serie A del 5, 6 e 7 gennaio; le vostre lettere vere e i testi migliori della pagina 8. Buon anno!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
