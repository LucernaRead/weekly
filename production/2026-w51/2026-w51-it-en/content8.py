# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　TEST AND ANSWERS", "La Lucerna", "Page 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Multiple choice", "A", "The Dunesday in Italy is on Wednesday 16 December",
     "Il Dunesday in Italia è mercoledì ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "«Dune – Parte Tre» is by Villeneuve",
     "«Dune – Parte Tre» è di ___. (A. Villeneuve · B. Özpetek)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Lazio has 36 points after 14 rounds",
     "La Lazio ha ___ punti dopo 14 giornate. (A. 36 · B. 33)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Bologna–Roma ends 1–0",
     "Bologna–Roma finisce ___. (A. 1–0 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The IMU balance falls due on 16 December",
     "Il saldo IMU scade il ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "«Sarà Sanremo» is on 11 December",
     "«Sarà Sanremo» è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "There are about 6,558 amendments to the budget bill",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The Özpetek film comes out on 17 December",
     "Il film di Özpetek esce il ___ dicembre. (A. 17 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "B", "The Dunesday in the United States is on Friday 18 December",
     "Il Dunesday negli Stati Uniti è... A. mercoledì 16 dicembre · B. venerdì 18 dicembre · C. domenica 20 dicembre", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Sanremo 2027 runs from 16 to 20 February",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "The Moretti film is first for number of viewers",
     "Il film di Moretti è primo per... A. numero di spettatori · B. incassi · C. durata", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The Duomo market closes on 6 January",
     "Il Mercatino in Duomo chiude... A. il 20 dicembre · B. il 6 gennaio · C. il 25 dicembre", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The budget bill must be approved by 30–31 December",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 30–31 dicembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "Multiple choice", "B", "«Il governo propone» is not yet law",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "Alex Fontana was on Jake La Furia's team",
     "Alex Fontana era nella squadra di... A. Emma Marrone · B. Jake La Furia · C. Stefano De Martino", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The Christmas truce lasts until 7 January",
     "La tregua di Natale dura fino a... A. giovedì 7 gennaio · B. domenica 20 dicembre · C. venerdì 25 dicembre", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: mercoledì 16 dicembre va al cinema a vedere «Dune – Parte Tre» con suo fratello. Marco vive a Milano: giovedì 17 dicembre va a vedere il film di Özpetek con sua madre. Venerdì 18 dicembre Giulia compra i regali al mercatino, Marco prepara il panettone. Sabato 19 dicembre Giulia guarda la finale di «Ballando», Marco guarda Roma–Juventus.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Giulia is going to see Dune",
     "Chi va a vedere Dune? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "On Thursday 17 December Marco goes to the cinema to see Özpetek",
     "Marco, giovedì 17 dicembre, va... A. al cinema a vedere Özpetek · B. al mercatino · C. a scuola", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "The «Ballando» final is on Saturday 19 December",
     "La finale di «Ballando» è sabato... A. 19 dicembre · B. 17 dicembre · C. 16 dicembre", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "The best headline is «Una settimana al cinema»",
     "Il titolo migliore è... A. «Una settimana al cinema» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Make sentences", "Mercoledì è il 16 dicembre.", "The day of the week comes first",
     "mercoledì / è / il 16 dicembre → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "Il Dunesday è mercoledì.", "Soggetto + verbo + giorno",
     "il Dunesday / è / mercoledì → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "A che ora è la finale?", "The question starts with «a che ora»",
     "a che ora / è / la finale / ? → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "Il mercatino apre a Milano.", "Soggetto + verbo + luogo",
     "il mercatino / apre / a Milano → ___", instr="Make sentences", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Find the error", "Mercoledì", "16 December 2026 is a Wednesday, not a Tuesday",
     "«Il Dunesday è martedì 16 dicembre.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("A2", "Find the error", "La manovra", "«manovra» is feminine: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("B1", "Find the error", "18 dicembre", "The strike is on Friday 18 December, not the 19th",
     "«Lo sciopero è venerdì 19 dicembre.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("B2", "Find the error", "36 punti", "Lazio has 36 points, not 33",
     "«La Lazio ha 33 punti.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Match words",
            ["il Dunesday", "la capolista", "la tredicesima", "l'Avvento"],
            ["the four Sundays before Christmas",
             "the day Dune and Avengers come out together",
             "the extra month's pay that arrives in December",
             "top of the table, the leading team"],
            ["b", "d", "c", "a"],
            ["Dunesday = the day of Dune and Avengers (b)", "capolista = top of the table (d)", "tredicesima = the extra month's pay (c)", "Avvento = the four Sundays before Christmas (a)"],
            instr="Match words to definitions")
f.head("G　DIALOGO AL CINEMA", 22, OLIVE, 5)
f.ex("B1", "Multiple choice", "A", "biglietti = cinema seats",
     "— Cerco due ___ per «Dune – Parte Tre». (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "due ore e mezza = the length of the film",
     "— Il film dura ___. (A. due ore e mezza · B. tre euro)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "quanto costa? = how much does it cost?",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "pagare con carta = to pay by card",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "«Dune» comes out on 16 December in Italy",
     "— «Dune» esce il ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 16 dicembre vado al cinema con mio fratello a vedere «Dune – Parte Tre». "
          "Alle 20.45 il film comincia: il deserto di Arrakis, la sabbia, le dune. "
          "Mio fratello, invece, vuole vedere «Avengers: Doomsday»: dice che i supereroi sono più divertenti. "
          "Io dico che Dune è più bello: la storia, le immagini, la musica. "
          "Alla fine vediamo Dune, e giovedì torniamo per il film di Özpetek. "
          "Il biglietto costa poco, e il popcorn è buono. "
          "Una sera al cinema, due film, un solo giorno: il Dunesday.")
NWORDS = len(MODELO.split())
f.bridge(f"Writing task (no single right answer); the model text ({NWORDS} words) is below.")
f.ex("B1", "Writing", "(open task, model text below)", f"Model text in box H ({NWORDS} words)",
     "«Una sera al cinema» Scrivi 80–100 parole: una sera al cinema, i film, il tuo pronostico.", instr="Write", size=15.5, gap=1)
f.para("Model text: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
# ---- Vermeer image under the exercises flow (measured slot, col 3) ----
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Una donna scrive una lettera: la scrittura è l'ultimo esercizio della settimana.",
            "Foto: Johannes Vermeer — Wikimedia Commons, dominio pubblico")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

# ================= RISPOSTE =================
p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　ANSWERS — page by page, find them by number", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Every answer with a short note · ✓ = writing task", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Writing":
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
