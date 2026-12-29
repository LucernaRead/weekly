# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PRIMA PAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 11　UNDÉCIMA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "OGNI SETTIMANA IN ITALIANO　CADA SEMANA EN ITALIANO", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DEL 4 AL 10 DE ENERO DE 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANARIO ITALIANO　VOL.11　EPIFANIA　SALDI　SERIE A", 36, "serif", True, OLIVE, anchor="middle", spacing=8.5)
p.text(975, 372, "EL PERIÓDICO SEMANAL PARA APRENDER — LA ITALIA DE VERDAD, EN ITALIANO, DESDE ITALIA", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "MERCOLEDÌ 6 GENNAIO: L'EPIFANIA E LA BEFANA!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Calze con i dolci, cortei in costume e l'ultima festa di Natale.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "La calza", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Lotteria Italia in serata su Rai 1", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "LA NOTIZIA　LA NOTICIA", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "La Befana chiude le feste: calze, saldi e Lotteria", 44, "serif", True, INK, 1388, 1.2)
p.text(MX, hy + 28, "De la redacción de La Lucerna　Nivel: A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. Nella notte tra il 5 e il 6 gennaio la Befana lascia dolci nelle calze dei bambini buoni e carbone di zucchero a chi ha fatto i capricci.")
f.para("La festa più grande è a Urbania, nelle Marche: la Festa Nazionale della Befana arriva alla trentesima edizione, il 5 e 6 gennaio. Martedì alle 10 il sindaco consegna alla Befana la chiave della città; poi la vecchina sulla scopa scende dalla Torre Campanaria e lancia dolci alla gente.")
f.para("A Milano, mercoledì mattina, il Corteo dei Re Magi parte dal Duomo alle 11 e arriva a Sant'Eustorgio verso le 12.45. A Venezia le Befane remano sul Canal Grande, e a Roma il mercatino di piazza Navona chiude il 6 gennaio.")
f.para("E poi? Giovedì 7 gennaio si torna a scuola e la settimana normale ricomincia. L'Epifania tutte le feste porta via: è il proverbio, ed è vero!")
f.bridge("Nota — la calza: el calcetín grande con los dulces de la Befana. I capricci: cuando los niños dicen «¡no!» a todo.")
f.head("CHI VINCE LA LOTTERIA?", 25)
f.para("Mercoledì 6 gennaio, dopo le 21, su Rai 1 si estraggono i biglietti vincenti della Lotteria Italia: il primo premio è di 5 milioni di euro. I biglietti vincenti sono TO-FILL: li sapremo solo mercoledì sera, durante «Affari Tuoi».", 23.5)
f.para("Il biglietto costa 5 euro, fino alle 20.30 del 6 gennaio. A pagina 2 i saldi; a pagina 4 il calcio.", 23.5)
f.box("LA SETTIMANA IN CIFRE", [
    ("5 — gennaio, martedì: cominciano i saldi in quasi tutta Italia", "serif", False, INK, 20.5, 1.35),
    ("6 — gennaio, mercoledì: Epifania, festa nazionale", "serif", False, INK, 20.5, 1.35),
    ("5 milioni — il primo premio della Lotteria Italia", "serif", False, INK, 20.5, 1.35),
    ("7 — gennaio, giovedì: si torna a scuola (in Sicilia l'8)", "serif", False, INK, 20.5, 1.35),
], tsize=17.5)
f.para("La Befana è una festa per i bambini, ma anche per i grandi: una calza, un dolce e l'ultimo giorno di festa prima del rientro. Buona Epifania da La Lucerna!", 23.5)
f.head("ADESSO TU　AHORA TÚ", 25)
f.ex("A2", "Completa la frase", "6", "La Epifanía es el 6 de enero",
     "L'Epifania è mercoledì ___ gennaio.", size=20, gap=7)
f.ex("A2", "Completa la frase", "calze", "La Befana deja dulces en los calcetines",
     "La Befana lascia i dolci nelle ___ dei bambini.", size=20, gap=7)
f.ex("A2", "Completa la frase", "Urbania", "La Festa Nazionale della Befana es en Urbania",
     "La Festa Nazionale della Befana è a ___, nelle Marche.", size=20, gap=7)
f.ex("A2", "Completa la frase", "5 milioni", "El primer premio de la Lotteria es de 5 millones",
     "Il primo premio della Lotteria Italia è di ___ di euro.", size=20, gap=7)
f.ex("A2", "Completa la frase", "5", "Las rebajas empiezan el 5 de enero",
     "I saldi invernali cominciano martedì ___ gennaio.", size=20, gap=7)
f.ex("B1", "Completa la frase", "chiave", "El alcalde entrega la llave de la ciudad",
     "A Urbania il sindaco consegna alla Befana la ___ della città.", size=20, gap=7)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "LA SETTIMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "GIORNO PER GIORNO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Qué pasa, día a día", 19, "sans", False, GREY)
sett = [
    "LUN 4 — Ultimi giorni di festa: a Urbania si aspetta la Befana.",
    "MAR 5 — Saldi in quasi tutta Italia; Serie A: Milan–Fiorentina 20.45.",
    "MER 6 — Epifania: cortei, regata a Venezia, Lotteria Italia la sera.",
    "GIO 7 — Si torna a scuola; Serie A: Napoli–Cagliari 20.45.",
    "VEN 8 — In Sicilia primo giorno di scuola; prove di sci in Val di Fassa.",
    "SAB 9 — Sci: discesa femminile in Val di Fassa; Roma–Milan 18.00.",
    "DOM 10 — Sci: super-G in Val di Fassa; Inter–Juventus 20.45.",
]
byy = gy + 148
for t in sett:
    byy = p.para(gx + 22, byy + 12, t, 19, "serif", False, INK, gw - 44, 1.36) + 2
byy = p.para(gx + 22, byy + 12, "Las fechas y los horarios pueden cambiar.", 18.5, "sans", False, GREY, gw - 44, 1.36) + 4
print("P1 settimana ends", byy)

sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "EN ESTE NÚMERO", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Saldi e rientro a scuola", "A2"),
    ("Pag. 3", "Cinema della Befana", "A2→B1"),
    ("Pag. 4", "Sport: Serie A e sci", "B1"),
    ("Pag. 5", "Giovani: esami e Sanremo", "B1"),
    ("Pag. 6", "La manovra e i numeri", "B2"),
    ("Pag. 7", "Frasi della settimana", "A2→B2"),
    ("Pag. 8", "Esercizi e risposte", "todos"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 104, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "LA PAROLA DELLA SETTIMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "« la calza » : el calcetín grande con los dulces que la Befana deja a los niños", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "En la noche del 5 al 6 de enero: ¿dulces o carbón?", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1864, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "duomo.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Piazza del Duomo de Milán en una foto antigua: el miércoles 6 de enero sale de aquí el Corteo dei Re Magi.",
        "Foto: Rijksmuseum — Wikimedia Commons, CC0")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-lotteria")
f2.head("LA LOTTERIA IN CIFRE", 25)
f2.para("Un biglietto costa 5 euro; il primo premio vale 5 milioni di euro. L'estrazione è mercoledì 6 gennaio dopo le 21, su Rai 1. A pagina 2 i saldi e le loro regole.", 22.5)
f2.para("Il consiglio: il biglietto è un gioco, non un piano per diventare ricchi!", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN BREVE　EN BREVE", 24, "sans", True, OLIVE)
brefs = [
    ("SALDI", "Desde el 5 de enero, rebajas en casi toda Italia; en el Valle de Aosta desde el 2. (Página 2)"),
    ("SERIE A", "Del 5 al 7 de enero, diez partidos, también el día de la Befana. (Página 4)"),
    ("SANREMO", "Stefano De Martino y 25 Campioni: el Festival se acerca. (Página 5)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.30) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ LAMPO　PREGUNTAS RÁPIDAS", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lee la primera página y elige la respuesta correcta　Las respuestas están en la página 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Elige la respuesta", "B", "La Epifanía es el miércoles 6 de enero",
      "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=21)
qf.ex("A2", "Elige la respuesta", "A", "La fiesta de la Befana es en Urbania",
      "La Festa Nazionale della Befana è a... A. Urbania · B. Milano · C. Venezia", size=21)
qf.ex("A2", "Elige la respuesta", "C", "El billete de la Lotteria cuesta 5 euros",
      "Un biglietto della Lotteria Italia costa... A. 50 euro · B. 1 euro · C. 5 euro", size=21)
qf.ex("A2", "Elige la respuesta", "A", "Las rebajas empiezan el 5 de enero",
      "I saldi cominciano... A. il 5 gennaio · B. il 6 gennaio · C. il 7 gennaio", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-prima.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VITA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VITA　VIDA", "La Lucerna", "NIVEL A2　Saldi e rientro a scuola　Rebajas y vuelta al cole")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Saldi dal 5 gennaio: sconti veri, regole chiare", 37)
f.byline("De la redacción de La Lucerna　Nivel: A2")
f.para("Martedì 5 gennaio cominciano i saldi invernali in quasi tutta Italia: è il primo giorno feriale prima dell'Epifania, come dice la regola delle Regioni. Solo la Valle d'Aosta comincia prima, sabato 2 gennaio. I saldi durano settimane: nel Lazio fino al 1 marzo, in Lombardia fino al 5 marzo, in Veneto fino al 28 febbraio.")
f.para("Ma lo sconto è vero? La legge dice: sul cartellino deve esserci il prezzo precedente, cioè il prezzo più basso degli ultimi trenta giorni. Se un cappotto costava 120 euro a novembre e 90 euro a dicembre, il prezzo «prima» è 90 euro, non 120. Lo sconto si calcola da lì.")
f.para("E il cambio? Se la taglia è sbagliata ma il capo è perfetto, in negozio il cambio non è un diritto: decide il negozio. Chiedete prima di pagare! Se invece il capo è difettoso, la garanzia legale di due anni vale anche in saldo. Online, invece, avete 14 giorni per restituire la merce.")
f.para("E giovedì 7 gennaio si torna a scuola in quasi tutta Italia, dopo le vacanze di Natale. Solo in Sicilia si rientra venerdì 8 gennaio. Zaino pronto, calza della Befana quasi vuota: la settimana normale ricomincia.")
f.head("COME COMPRARE BENE", 25)
f.para("Tre consigli semplici: fate una lista prima di entrare in negozio; guardate il prezzo precedente, non solo la percentuale; provate il capo e chiedete le regole del cambio. Un cappotto al 50% è un affare solo se vi serve davvero.", 23.5)
f.para("Attenzione anche alle date: ogni regione decide il suo calendario dei saldi. A Trento, per esempio, ogni negozio sceglie il suo periodo, per sessanta giorni al massimo.", 23.5)
f.bridge("Nota — il cartellino: la pequeña etiqueta con el precio. La taglia: la talla de la prenda, por ejemplo M o L.")
f.box("LA FRASE PER RICORDARE", [
    ("«L'Epifania tutte le feste porta via»: dopo il 6 gennaio, le feste di Natale sono finite.", "serif", False, INK, 21.5, 1.4),
], tsize=21.5)
f.para("E la calza? Nella notte tra il 5 e il 6 gennaio i bambini appendono la calza vicino al camino o alla finestra. La mattina trovano dolci, cioccolato e, per scherzo, un pezzo di carbone di zucchero.", 23.5)
f.para("Il carbone vero, una volta, era per i bambini cattivi. Oggi è quasi sempre di zucchero nero: si mangia, ed è buono. La Befana moderna è severa solo per finta.", 23.5)
f.para("E gli adulti? Molti comprano la calza già pronta al supermercato, con dolci e cioccolatini. Altri la preparano a casa, con le loro mani: è più lenta, ma è più bella.", 23.5)
f.para("Intanto i negozi preparano le vetrine: «Saldi!», «-30%», «-50%». Le percentuali sono grandi, ma la domanda giusta è piccola: quanto costava prima, negli ultimi trenta giorni?", 23.5)
f.para("E i saldi online? La regola del prezzo precedente vale anche online, e avete sempre 14 giorni per restituire la merce, anche in saldo.", 23.5)
f.para("Un ultimo consiglio: conservate lo scontrino. Senza scontrino, anche la garanzia per un capo difettoso diventa difficile. Lo scontrino è piccolo, ma vale come un contratto.", 23.5)
f.gloss("i saldi (rebajas) · il cartellino (etiqueta) · il prezzo precedente (precio anterior) · la taglia (talla) · il cambio · la garanzia (garantía).")
f.end_report()

ix = COLX[3]
image(p, "negozio.jpg", ix, 200, CW, 270)
cy3 = caption(p, ix, 470, CW, "Una tienda de ropa en Trieste en una foto antigua: desde el 5 de enero hay rebajas en casi toda Italia.",
              "Foto: Cooperative Operaie di Trieste — Wikimedia Commons, dominio público")
facts = ["5 gennaio: i saldi in quasi tutta Italia (Valle d'Aosta dal 2).",
         "Prezzo precedente: il più basso degli ultimi 30 giorni.",
         "7 gennaio: si torna a scuola; in Sicilia l'8 gennaio."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LO SAPEVI?　¿LO SABÍAS?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Che cosa cerchi ai saldi? Escribe dos frases en italiano y envíalas a la redacción: las mejores salen en el VOL.12 (página 7, «Lettere dei lettori»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "IL RIENTRO: SCUOLA, LAVORO E BUONI PROPOSITI", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Desde el 7 de enero", 20, "sans", False, GREY, anchor="end")
p.para(MX, dy + 72, "Giovedì 7 gennaio le scuole riaprono in quasi tutta Italia; in Sicilia venerdì 8. Per molti adulti è anche il primo giorno di lavoro dopo le feste: il calendario normale ricomincia, con la sveglia presto e il traffico del mattino.", 22.5, "serif", False, INK, RIGHT - MX, 1.45)
p.para(MX, dy + 196, "I buoni propositi di Capodanno sono ancora giovani: più sport, meno telefono, un libro in italiano al mese. A pagina 5 leggiamo gli studenti e gli esami di gennaio.", 21, "serif", False, INK, RIGHT - MX, 1.45)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EJERCICIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8 · Busca el ejercicio por su número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　I NUMERI DEI SALDI", 25)
e.bridge("Completa las frases con los números del texto.")
e.ex("A2", "Completa la frase", "5", "Las rebajas empiezan el 5 de enero",
     "I saldi cominciano martedì ___ gennaio.", instr="Rellena", size=20, gap=8)
e.ex("A2", "Completa la frase", "2", "En el Valle de Aosta las rebajas empiezan el 2 de enero",
     "In Valle d'Aosta i saldi cominciano il ___ gennaio.", instr="Rellena", size=20, gap=8)
e.ex("A2", "Completa la frase", "trenta", "El precio anterior es el más bajo de los últimos treinta días",
     "Il prezzo precedente è il più basso degli ultimi ___ giorni.", instr="Rellena", size=20, gap=8)
e.ex("A2", "Completa la frase", "14", "Por internet tenéis 14 días para devolver la mercancía",
     "Online avete ___ giorni per restituire la merce.", instr="Rellena", size=20, gap=8)
e.ex("A2", "Completa la frase", "8", "En Sicilia se vuelve al cole el 8 de enero",
     "In Sicilia si torna a scuola venerdì ___ gennaio.", instr="Rellena", size=20, gap=8)
e.keep_next(200)
e.head("B　IL PRESENTE", 25)
e.bridge("Completa con el verbo en presente.")
e.ex("A2", "Completa la frase", "cominciano", "cominciare: i saldi cominciano il 5 gennaio",
     "I saldi ___ (cominciare) il 5 gennaio.", instr="Rellena", size=20, gap=8)
e.ex("A2", "Completa la frase", "costa", "costare: il biglietto costa 5 euro",
     "Un biglietto della Lotteria ___ (costare) 5 euro.", instr="Rellena", size=20, gap=8)
e.ex("A2", "Completa la frase", "torniamo", "tornare: giovedì torniamo a scuola",
     "Giovedì 7 gennaio noi ___ (tornare) a scuola.", instr="Rellena", size=20, gap=8)
e.ex("A2", "Completa la frase", "appendono", "appendere: i bambini appendono la calza",
     "I bambini ___ (appendere) la calza vicino al camino.", instr="Rellena", size=20, gap=8)
e.ex("A2", "Completa la frase", "decide", "decidere: ogni regione decide il calendario",
     "Ogni regione ___ (decidere) il suo calendario dei saldi.", instr="Rellena", size=20, gap=8)
e.keep_next(200)
e.head("C　COMPRENSIONE", 25)
e.bridge("Lee la página 2 y elige la respuesta correcta.")
e.ex("A2", "Elige la respuesta", "B", "El precio anterior es el más bajo de los últimos 30 días",
     "Il prezzo «prima» sul cartellino è... A. il più alto · B. il più basso degli ultimi 30 giorni · C. un prezzo inventato", size=20, gap=8)
e.ex("A2", "Elige la respuesta", "A", "En la tienda, cambiar la talla no es un derecho",
     "In negozio, il cambio di taglia... A. non è un diritto · B. è sempre obbligatorio · C. è vietato", size=20, gap=8)
e.ex("A2", "Elige la respuesta", "B", "La garantía legal dura dos años, también en rebajas",
     "La garanzia per un capo difettoso dura... A. 14 giorni · B. due anni · C. trenta giorni", size=20, gap=8)
e.ex("B1", "Elige la respuesta", "A", "Las rebajas empiezan el primer día laborable antes de la Epifanía",
     "I saldi cominciano... A. il primo giorno feriale prima dell'Epifania · B. il giorno di Natale · C. il 1 febbraio", size=20, gap=8)
e.keep_next(520)
e.head("D　LE PAROLE DEI SALDI", 22)
e.match_set("A2", "Une",
            ["i saldi", "il cartellino", "la taglia", "la calza"],
            ["la talla de la prenda: S, M, L",
             "el calcetín con los dulces de la Befana",
             "los descuentos de fin de temporada",
             "la pequeña etiqueta con el precio"],
            ["c", "d", "a", "b"],
            ["saldi = descuentos de fin de temporada (c)", "cartellino = etiqueta con el precio (d)",
             "taglia = talla de la prenda (a)", "calza = dulces de la Befana (b)"],
            instr="Une las palabras")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vita.svg")
print("P2 saved, exercises so far:", len(REG))
