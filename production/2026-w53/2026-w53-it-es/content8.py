# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　EJERCICIOS Y RESPUESTAS", "La Lucerna", "Página 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Opción múltiple", "A", "El Año Nuevo en la plaza es el jueves 31 de diciembre",
     "Il Capodanno in piazza è giovedì ___ dicembre. (A. 31 · B. 30)", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "A", "La Rai transmite desde Palermo",
     "La Rai trasmette da ___. (A. Palermo · B. Alghero)", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "A", "En Milán hay 20.000 plazas",
     "A Milano i posti in piazza sono ___. (A. 20.000 · B. 2.000)", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "A", "El descenso libre de Bormio es el 28 de diciembre",
     "La discesa libera di Bormio è il ___ dicembre. (A. 28 · B. 29)", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "A", "El Año Nuevo es el viernes 1 de enero",
     "Capodanno è venerdì ___ gennaio. (A. 1 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "B", "Los Campioni de Sanremo 2027 son 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "A", "El cenone clásico cuesta 57,78 euros",
     "Il cenone classico costa ___ euro. (A. 57,78 · B. 33,27)", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "A", "Tres películas nuevas se estrenan el 1 de enero",
     "Tre film nuovi escono il ___ gennaio. (A. 1 · B. 31)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Opción múltiple", "B", "La Epifanía es el miércoles 6 de enero",
     "L'Epifania è... A. venerdì 1 gennaio · B. mercoledì 6 gennaio · C. sabato 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Opción múltiple", "A", "Sanremo 2027 se celebra del 16 al 20 de febrero",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Opción múltiple", "A", "El 91% de quienes viajan en fiestas se queda en Italia",
     "Di chi parte per tutte le feste, resta in Italia... A. il 91% · B. il 33,5% · C. il 27,3%", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "B", "Los cuartos de la Coppa Italia son el 29 y el 30 de diciembre",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "B", "La manovra debe aprobarse antes del 31 de diciembre",
     "La manovra deve essere approvata entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=15.5, gap=1)
f.ex("B2", "Opción múltiple", "B", "«Il governo propone» aún no es ley",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "B", "El concierto de la Fenice del 1 de enero es a las 11.15",
     "Il concerto della Fenice del 1 gennaio è... A. alle 16 · B. alle 11.15 · C. alle 20", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "A", "La Serie A vuelve el sábado 2 de enero",
     "La Serie A riprende... A. sabato 2 gennaio · B. giovedì 31 dicembre · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Palermo: giovedì 31 dicembre va in piazza Ruggero Settimo per lo spettacolo Rai con sua sorella. Marco vive a Milano: giovedì sera resta a casa per il cenone con i genitori, lenticchie e cotechino. Venerdì 1 gennaio Giulia guarda il concerto della Fenice in televisione, Marco va al cinema a vedere «Angry Birds 3». Sabato 2 gennaio Giulia guarda Cagliari–Genoa, Marco prepara la calza per la Befana.", 16.5, lh=1.3, split=False)
f.ex("A2", "Opción múltiple", "B", "Giulia va a la plaza en Palermo",
     "Chi va in piazza la notte di Capodanno? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Opción múltiple", "A", "Marco el jueves por la noche se queda en casa para el cenone",
     "Marco, giovedì sera, resta... A. a casa per il cenone · B. in piazza a Palermo · C. al cinema", size=15.5, gap=1)
f.ex("A2", "Opción múltiple", "A", "La Befana es el 6 de enero",
     "La Befana è mercoledì... A. 6 gennaio · B. 1 gennaio · C. 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Opción múltiple", "A", "El mejor título es «Una settimana di Capodanno»",
     "Il titolo migliore è... A. «Una settimana di Capodanno» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Ordena las palabras", "Giovedì è il 31 dicembre.", "El día de la semana va primero",
     "giovedì / è / il 31 dicembre → ___", instr="Ordena las palabras", size=15.5, gap=1)
f.ex("B1", "Ordena las palabras", "Il concerto è giovedì.", "Sujeto + verbo + día",
     "il concerto / è / giovedì → ___", instr="Ordena las palabras", size=15.5, gap=1)
f.ex("B1", "Ordena las palabras", "A che ora è il brindisi?", "La pregunta empieza por «a che ora»",
     "a che ora / è / il brindisi / ? → ___", instr="Ordena las palabras", size=15.5, gap=1)
f.ex("B1", "Ordena las palabras", "La Serie A riprende sabato.", "Sujeto + verbo + día",
     "la Serie A / riprende / sabato → ___", instr="Ordena las palabras", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Encuentra el error", "Giovedì", "El 31 de diciembre de 2026 es jueves, no viernes",
     "«Capodanno è venerdì 31 dicembre.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("A2", "Encuentra el error", "La manovra", "«manovra» es femenino: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B1", "Encuentra el error", "2 gennaio", "La Serie A vuelve el 2 de enero, no el 31 de diciembre",
     "«La Serie A riprende il 31 dicembre.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B2", "Encuentra el error", "25", "Los Campioni de Sanremo son 25, no 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Relaciona las palabras",
            ["il brindisi", "il cenone", "il ponte", "l'esercizio provvisorio"],
            ["dos días libres, seis días en casa",
             "a medianoche se levanta la copa",
             "el Estado gasta un doceavo al mes",
             "la gran cena del 31 de diciembre"],
            ["b", "d", "a", "c"],
            ["brindisi = una copa a medianoche (b)", "cenone = cena del 31 de diciembre (d)",
             "ponte = días libres entre dos fiestas (a)", "esercizio provvisorio = un doceavo (c)"],
            instr="Relaciona con la definición")
f.head("G　DIALOGO IN PIAZZA", 22, OLIVE, 5)
f.ex("B1", "Opción múltiple", "A", "prenotazione = la plaza reservada",
     "— Per Milano serve la ___ gratuita. (A. prenotazione · B. lenticchia)", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "A", "a mezzanotte = la hora del brindisi",
     "— Il brindisi è ___. (A. a mezzanotte · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "B", "quanto costa? = el precio",
     "— Quanto ___ il cenone classico? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "A", "pagare con carta = pagar con tarjeta",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Opción múltiple", "A", "La fiesta en la plaza es el 31 de diciembre",
     "— La festa in piazza è il ___ dicembre. (A. 31 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Giovedì 31 dicembre festeggio il Capodanno in piazza con i miei amici. "
          "La sera comincia con il cenone a casa di mia sorella: lenticchie, cotechino e un dolce. "
          "Alle undici andiamo in piazza per il concerto: c'è tanta gente e la musica è bellissima. "
          "A mezzanotte facciamo il conto alla rovescia e brindiamo con lo spumante: «Buon anno!» "
          "Il mio proposito per il 2027 è semplice: leggere un libro in italiano ogni mese. "
          "Il primo gennaio dormo fino a tardi e guardo il concerto della Fenice in televisione.")
NWORDS = len(MODELO.split())
f.bridge(f"Redacción (sin respuesta única); el texto modelo ({NWORDS} palabras) está abajo.")
f.ex("B1", "Redacción", "(tema libre, texto modelo abajo)", f"Texto modelo en el recuadro H ({NWORDS} palabras)",
     "«La mia notte di Capodanno» Scrivi 80–100 parole: la cena, la piazza, il tuo proposito.", instr="Escribe", size=15.5, gap=1)
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Escribir y leer una carta: la redacción es el último ejercicio de la semana.",
            "Foto: Johannes Vermeer — Wikimedia Commons, dominio público")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　RESPUESTAS — página a página", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Cada respuesta con una nota breve · ✓ = redacción", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Redacción":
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
