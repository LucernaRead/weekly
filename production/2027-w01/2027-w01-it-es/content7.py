# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　LENGUA", "La Lucerna", "Lengua　Tre livelli, tre strumenti　Tres niveles, tres herramientas")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　PREZZI E PERCENTUALI", 24)
a.para("Ai saldi leggiamo le percentuali: «sconto del 30%», «sconto del 50%». Un cappotto da 100 euro con lo sconto del 30% costa 70 euro; con lo sconto del 50% costa 50 euro, la metà.", 21.5)
a.para("Attenzione alla parola «metà»: è femminile e non cambia. «La metà di 100 è 50». E per i prezzi diciamo «costa 70 euro», «costa 5 euro»: il verbo è costare.", 21.5)
a.bridge("Nota — sconto del 30% = pagas el 70%. Sconto del 50% = pagas la mitad (la metà).")
a.para("Esempi dalla settimana: «Il biglietto della Lotteria costa 5 euro», «Il bonus mamme è di 100 euro al mese», «Lo sconto si calcola dal prezzo più basso degli ultimi trenta giorni».", 21.5)
a.ex("A2", "Completa la frase", "70", "Con 100 euros y un descuento del 30% pagas 70 euros",
     "Un cappotto da 100 euro, sconto del 30%: costa ___ euro.", instr="Rellena", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "50", "Con 100 euros y un descuento del 50% pagas 50 euros",
     "Un cappotto da 100 euro, sconto del 50%: costa ___ euro.", instr="Rellena", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "costa", "costare: il biglietto costa 5 euro",
     "Un biglietto della Lotteria ___ 5 euro.", instr="Rellena", size=20.5, gap=10)
a.ex("A2", "Elige la respuesta", "B", "La mitad de 100 es 50",
     "«La metà di 100 euro è ___ euro.» A. 30 · B. 50 · C. 70", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL FUTURO SEMPLICE", 24)
b.para("Per i piani di gennaio usiamo il futuro semplice: comincerò, studierò, ascolterò. «A febbraio ascolteremo le canzoni di Sanremo»: è un piano, una promessa al futuro.", 21.5)
b.para("Attenzione ai verbi irregolari: essere → sarà, esserci → ci sarà, condurre → condurrà, andare → andrà. «Ci saranno 25 Campioni a Sanremo».", 21.5)
b.bridge("Nota — futuro semplice: -erò, -erai, -erà; irregulares: sarà, ci sarà, condurrà.")
b.ex("B1", "Completa la frase", "studierò", "studiare en futuro, io: studierò",
     "A gennaio io ___ (studiare) un po' ogni giorno.", instr="Rellena", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "ascolteremo", "ascoltare en futuro, noi: ascolteremo",
     "A febbraio noi ___ (ascoltare) le canzoni nuove.", instr="Rellena", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "ci saranno", "esserci en futuro, plural: ci saranno",
     "A Sanremo ___ (esserci) 25 Campioni.", instr="Rellena", size=20.5, gap=10)
b.ex("B1", "Elige la respuesta", "B", "condurre en futuro: condurrà",
     "«De Martino ___ il Festival.» A. conduceva · B. condurrà · C. condusse", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　CONSIGLI GENTILI", 24)
c.para("Per dare un consiglio gentile usiamo il condizionale presente: dovresti, sarebbe meglio, converrebbe. «Dovresti guardare il prezzo precedente, non solo la percentuale»: è un consiglio, non un ordine.", 21.5)
c.para("E per un desiderio: «Vorrei vincere la Lotteria» — vorrei è il condizionale di volere. Con «potrei» diciamo una possibilità: «Potrei comprare il cappotto, ma non mi serve».", 21.5)
c.bridge("Nota — consejos amables: dovresti, sarebbe meglio; deseos: vorrei, potrei.")
c.para("Esempi dalla settimana: «Sarebbe meglio fare una lista prima dei saldi», «Dovresti chiedere le regole del cambio prima di pagare». Il condizionale rende il consiglio più gentile.", 21.5)
c.ex("B2", "Completa la frase", "Dovresti", "dovere en condicional, tu: dovresti",
     "___ (dovere) guardare il prezzo precedente.", instr="Rellena", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "Vorrei", "volere en condicional, io: vorrei",
     "___ (volere) vincere la Lotteria Italia!", instr="Rellena", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "sarebbe", "essere en condicional: sarebbe meglio",
     "___ (essere) meglio fare una lista prima dei saldi.", instr="Rellena", size=20.5, gap=10)
c.ex("B2", "Elige la respuesta", "B", "Consejo amable: dovresti",
     "«___ chiedere prima di pagare.» A. Devi subito · B. Dovresti · C. Hai dovuto", size=20.5, gap=10)
c.end_report()

dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 280 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 280)
    caption(p, COLX[1] + 81, dy0 + 280, 260, "Alessandro Manzoni, el autor de «I promessi sposi»: la lengua italiana también es la suya.",
            "Foto: Francesco Hayez — Wikimedia Commons, dominio público")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

bx = COLX[3]
errs = [
    ("«L'Epifania è giovedì 6 gennaio.»", "→ «L'Epifania è mercoledì 6 gennaio.»", "Es miércoles, no jueves."),
    ("«I saldi cominciano il 6 gennaio.»", "→ «I saldi cominciano il 5 gennaio.»", "Empiezan el 5, en casi toda Italia."),
    ("«Si torna a scuola il 6 gennaio.»", "→ «Si torna a scuola il 7 gennaio.»", "El 7; en Sicilia el 8 de enero."),
    ("«I Campioni di Sanremo sono 24.»", "→ «I Campioni di Sanremo sono 25.»", "Son 25, no 24."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 194
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERRORES TÍPICOS", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 26
wt = "« la calza » el calcetín grande con los dulces que la Befana deja a los niños"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("En la noche del 5 al 6 de enero: mira la página 1.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "En la noche del 5 al 6 de enero: mira la página 1.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Il mio piano per gennaio è studiare italiano ogni giorno. E voi?» — esempio della redazione"
li = "Ejemplo de la redacción: ninguna carta de verdad llegó a tiempo. Enviad las vuestras: las mejores salen en el VOL.12."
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
    ("«L'Epifania tutte le feste porta via»", "El proverbio del 6 de enero.", "Página 1"),
    ("«la chiave della città»", "En Urbania, en la Befana.", "Página 1"),
    ("«Lo sconto si calcola da lì»", "Desde el precio más bajo de treinta días.", "Página 2"),
    ("«la settimana normale ricomincia»", "Jueves 7 de enero, en el cole.", "Página 2"),
    ("«Due storie diverse, la stessa mattina»", "La Befana y los Reyes Magos.", "Página 3"),
    ("«l'Epifania porta via le feste, ma non lo sport»", "Serie A también el 6 de enero.", "Página 4"),
    ("«Prima il dovere, poi il Festival»", "Los estudiantes y Sanremo.", "Página 5"),
    ("«una legge esiste solo alla fine dell'iter»", "La manovra y la Gazzetta.", "Página 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 158
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA (VOL.12)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "La Coppa Italia il 12 e 13 gennaio; lo sci a Wengen e Cortina; la Serie A continua; Sanremo si avvicina; le vostre lettere vere e i testi migliori della pagina 8.", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
