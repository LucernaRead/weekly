# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("EVALUACIÓN Y RESPUESTAS", "La Lucerna", "La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Elige la respuesta", "A", "La Epifanía es el miércoles 6 de enero",
     "L'Epifania è mercoledì ___ gennaio. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "A", "La Festa Nazionale della Befana es en Urbania",
     "La Festa Nazionale della Befana è a ___. (A. Urbania · B. Milano)", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "A", "El primer premio de la Lotteria es de 5 millones",
     "Il primo premio della Lotteria è di ___ milioni. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "A", "Las rebajas empiezan el 5 de enero",
     "I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "A", "Se vuelve al cole el jueves 7 de enero",
     "Si torna a scuola giovedì ___ gennaio. (A. 7 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "B", "Los Campioni de Sanremo 2027 son 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "A", "El billete de la Lotteria cuesta 5 euros",
     "Un biglietto della Lotteria costa ___ euro. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "A", "«Cambiare l'acqua ai fiori» se estrena el 5 de enero",
     "«Cambiare l'acqua ai fiori» esce il ___ gennaio. (A. 5 · B. 13)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Elige la respuesta", "B", "La Epifanía es el miércoles 6 de enero",
     "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Elige la respuesta", "A", "Sanremo 2027 se celebra del 16 al 20 de febrero",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 gennaio · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Elige la respuesta", "A", "El precio anterior es el más bajo de los últimos 30 días",
     "Il prezzo «prima» ai saldi è... A. il più basso degli ultimi 30 giorni · B. il più alto · C. inventato", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "B", "Juventus–Torino es el 6 de enero a las 12.30",
     "Il derby Juventus–Torino è... A. il 5 gennaio · B. il 6 gennaio · C. il 10 gennaio", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "B", "El descenso en Val di Fassa es el sábado 9 de enero",
     "La discesa libera femminile in Val di Fassa è... A. domenica 10 gennaio · B. sabato 9 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Elige la respuesta", "B", "«Il governo propone» todavía no es ley",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "B", "De Martino presenta Sanremo por primera vez",
     "Stefano De Martino conduce Sanremo... A. da dieci anni · B. per la prima volta · C. mai", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "A", "Inter–Juventus es el domingo 10 de enero",
     "Inter–Juventus si gioca... A. domenica 10 gennaio · B. sabato 9 gennaio · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Urbania: martedì 5 gennaio va in piazza per la Festa della Befana e guarda la vecchina che scende dalla torre. Marco vive a Milano: mercoledì 6 gennaio guarda il Corteo dei Re Magi con i genitori. Giovedì 7 gennaio Giulia torna a scuola, Marco comincia a studiare per un esame all'università. Domenica 10 gennaio i due guardano Inter–Juventus in televisione.", 16.5, lh=1.3, split=False)
f.ex("A2", "Elige la respuesta", "B", "Giulia mira a la Befana que baja de la torre",
     "Chi guarda la Befana che scende dalla torre? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Elige la respuesta", "A", "Marco mira el Corteo dei Re Magi en Milán",
     "Marco, mercoledì 6 gennaio, guarda... A. il Corteo dei Re Magi · B. la regata a Venezia · C. un film", size=15.5, gap=1)
f.ex("A2", "Elige la respuesta", "A", "La Befana es el 6 de enero",
     "La Befana è mercoledì... A. 6 gennaio · B. 5 gennaio · C. 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Elige la respuesta", "A", "El mejor título es «Una settimana di Epifania»",
     "Il titolo migliore è... A. «Una settimana di Epifania» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Ordena", "Mercoledì è il 6 gennaio.", "El día de la semana va primero",
     "mercoledì / è / il 6 gennaio → ___", instr="Ordena", size=15.5, gap=1)
f.ex("B1", "Ordena", "Il corteo è mercoledì.", "Sujeto + verbo + día",
     "il corteo / è / mercoledì → ___", instr="Ordena", size=15.5, gap=1)
f.ex("B1", "Ordena", "A che ora è l'estrazione?", "La pregunta empieza con «a che ora»",
     "a che ora / è / l'estrazione / ? → ___", instr="Ordena", size=15.5, gap=1)
f.ex("B1", "Ordena", "I saldi cominciano martedì.", "Sujeto + verbo + día",
     "i saldi / cominciano / martedì → ___", instr="Ordena", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Encuentra el error", "Mercoledì", "El 6 de enero de 2027 es miércoles, no jueves",
     "«L'Epifania è giovedì 6 gennaio.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("A2", "Encuentra el error", "5 gennaio", "Las rebajas empiezan el 5 de enero, no el 6",
     "«I saldi cominciano il 6 gennaio.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B1", "Encuentra el error", "7 gennaio", "Se vuelve al cole el 7 de enero, no el 6",
     "«Si torna a scuola il 6 gennaio.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B2", "Encuentra el error", "25", "Los Campioni de Sanremo son 25, no 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Une",
            ["la calza", "il cartellino", "il derby", "l'imponibile"],
            ["el partido entre dos equipos de la misma ciudad",
             "el calcetín con los dulces de la Befana",
             "la base sobre la que se calcula el impuesto",
             "la pequeña etiqueta con el precio"],
            ["b", "d", "a", "c"],
            ["calza = dulces de la Befana (b)", "cartellino = etiqueta con el precio (d)",
             "derby = misma ciudad (a)", "imponibile = base del impuesto (c)"],
            instr="Une las palabras")
f.head("G　DIALOGO AI SALDI", 22, OLIVE, 5)
f.ex("B1", "Elige la respuesta", "A", "taglia = la talla de la prenda",
     "— Scusi, avete la ___ M di questo cappotto? (A. taglia · B. calza)", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "A", "sconto = la reducción del precio",
     "— Che ___ c'è su questo capo? (A. sconto · B. derby)", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "B", "quanto costa? = ¿cuánto cuesta?",
     "— Quanto ___ questo cappotto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "A", "pagare con carta = pagar con tarjeta",
     "— Pago con ___. (A. carta · B. carbone)", size=15.5, gap=1)
f.ex("B1", "Elige la respuesta", "A", "Las rebajas empiezan el 5 de enero",
     "— I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. "
          "La mattina trovo la calza con i dolci vicino alla finestra: cioccolato, caramelle e un pezzo di carbone di zucchero. "
          "Poi vado in centro con la mia famiglia per guardare il corteo dei Re Magi: ci sono costumi belli e tanta gente. "
          "Il pomeriggio andiamo al cinema a vedere un film nuovo. "
          "La sera guardiamo la Lotteria Italia in televisione, ma il nostro biglietto non vince. "
          "Giovedì si torna a scuola: le feste sono finite, ma gennaio è appena cominciato.")
NWORDS = len(MODELO.split())
f.bridge(f"Tema de escritura (sin una única respuesta correcta); el texto modelo ({NWORDS} palabras) está aquí abajo.")
f.ex("B1", "Escritura", "(tema abierto, texto modelo abajo)", f"Texto modelo en el recuadro H ({NWORDS} palabras)",
     "«La mia Epifania» Scrivi 80–100 parole: la calza, la piazza, la sera.", instr="Escribe", size=15.5, gap=1)
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Escribir y leer una carta: la escritura es el último ejercicio de la semana.",
            "Foto: Johannes Vermeer — Wikimedia Commons, dominio público")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　RESPUESTAS — página a página, búscalas por el número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Cada respuesta con una nota breve · ✓ = tema de escritura", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Escritura":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13, lh=1.14, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-valutazione.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
