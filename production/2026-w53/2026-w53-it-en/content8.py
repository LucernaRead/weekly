# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　TEST AND ANSWERS", "La Lucerna", "Page 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Multiple choice", "A", "New Year's Eve in the piazza is on Thursday 31 December",
     "Il Capodanno in piazza è giovedì ___ dicembre. (A. 31 · B. 30)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Rai broadcasts from Palermo",
     "La Rai trasmette da ___. (A. Palermo · B. Alghero)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "In Milan there are 20,000 places",
     "A Milano i posti in piazza sono ___. (A. 20.000 · B. 2.000)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The Bormio downhill is on 28 December",
     "La discesa libera di Bormio è il ___ dicembre. (A. 28 · B. 29)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "New Year's Day is on Friday 1 January",
     "Capodanno è venerdì ___ gennaio. (A. 1 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "There are 25 Campioni at Sanremo 2027",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The classic cenone costs 57.78 euro",
     "Il cenone classico costa ___ euro. (A. 57,78 · B. 33,27)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Three new films come out on 1 January",
     "Tre film nuovi escono il ___ gennaio. (A. 1 · B. 31)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "B", "Epiphany is on Wednesday 6 January",
     "L'Epifania è... A. venerdì 1 gennaio · B. mercoledì 6 gennaio · C. sabato 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Sanremo 2027 runs from 16 to 20 February",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "91% of those who travel for the holidays as a whole stay in Italy",
     "Di chi parte per tutte le feste, resta in Italia... A. il 91% · B. il 33,5% · C. il 27,3%", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The Coppa Italia quarter-finals are on 29 and 30 December",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The budget bill must be approved by 31 December",
     "La manovra deve essere approvata entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=15.5, gap=1)
f.ex("B2", "Multiple choice", "B", "«Il governo propone» is not yet law",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The Fenice concert on 1 January is at 11.15",
     "Il concerto della Fenice del 1 gennaio è... A. alle 16 · B. alle 11.15 · C. alle 20", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Serie A resumes on Saturday 2 January",
     "La Serie A riprende... A. sabato 2 gennaio · B. giovedì 31 dicembre · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Palermo: giovedì 31 dicembre va in piazza Ruggero Settimo per lo spettacolo Rai con sua sorella. Marco vive a Milano: giovedì sera resta a casa per il cenone con i genitori, lenticchie e cotechino. Venerdì 1 gennaio Giulia guarda il concerto della Fenice in televisione, Marco va al cinema a vedere «Angry Birds 3». Sabato 2 gennaio Giulia guarda Cagliari–Genoa, Marco prepara la calza per la Befana.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Giulia goes to the piazza in Palermo",
     "Chi va in piazza la notte di Capodanno? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "On Thursday evening Marco stays at home for the cenone",
     "Marco, giovedì sera, resta... A. a casa per il cenone · B. in piazza a Palermo · C. al cinema", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "La Befana is on 6 January",
     "La Befana è mercoledì... A. 6 gennaio · B. 1 gennaio · C. 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "The best headline is «Una settimana di Capodanno»",
     "Il titolo migliore è... A. «Una settimana di Capodanno» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Make sentences", "Giovedì è il 31 dicembre.", "The day of the week comes first",
     "giovedì / è / il 31 dicembre → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "Il concerto è giovedì.", "Subject + verb + day",
     "il concerto / è / giovedì → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "A che ora è il brindisi?", "The question starts with «a che ora»",
     "a che ora / è / il brindisi / ? → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "La Serie A riprende sabato.", "Subject + verb + day",
     "la Serie A / riprende / sabato → ___", instr="Make sentences", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Find the error", "Giovedì", "31 December 2026 is a Thursday, not a Friday",
     "«Capodanno è venerdì 31 dicembre.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("A2", "Find the error", "La manovra", "«manovra» is feminine: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("B1", "Find the error", "2 gennaio", "Serie A resumes on 2 January, not 31 December",
     "«La Serie A riprende il 31 dicembre.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("B2", "Find the error", "25", "There are 25 Sanremo Campioni, not 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Match words",
            ["il brindisi", "il cenone", "il ponte", "l'esercizio provvisorio"],
            ["two days of leave, six days at home",
             "at midnight you raise your glass",
             "the state spends one twelfth a month",
             "the big dinner on 31 December"],
            ["b", "d", "a", "c"],
            ["brindisi = a glass at midnight (b)", "cenone = dinner on 31 December (d)",
             "ponte = leave between two holidays (a)", "esercizio provvisorio = one twelfth (c)"],
            instr="Match words to definitions")
f.head("G　DIALOGO IN PIAZZA", 22, OLIVE, 5)
f.ex("B1", "Multiple choice", "A", "prenotazione = the reserved place",
     "— Per Milano serve la ___ gratuita. (A. prenotazione · B. lenticchia)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "a mezzanotte = the time of the toast",
     "— Il brindisi è ___. (A. a mezzanotte · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "quanto costa? = how much does it cost?",
     "— Quanto ___ il cenone classico? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "pagare con carta = to pay by card",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The piazza party is on 31 December",
     "— La festa in piazza è il ___ dicembre. (A. 31 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Giovedì 31 dicembre festeggio il Capodanno in piazza con i miei amici. "
          "La sera comincia con il cenone a casa di mia sorella: lenticchie, cotechino e un dolce. "
          "Alle undici andiamo in piazza per il concerto: c'è tanta gente e la musica è bellissima. "
          "A mezzanotte facciamo il conto alla rovescia e brindiamo con lo spumante: «Buon anno!» "
          "Il mio proposito per il 2027 è semplice: leggere un libro in italiano ogni mese. "
          "Il primo gennaio dormo fino a tardi e guardo il concerto della Fenice in televisione.")
NWORDS = len(MODELO.split())
f.bridge(f"Writing task (no single right answer); the model text ({NWORDS} words) is below.")
f.ex("B1", "Writing", "(open task, model text below)", f"Model text in box H ({NWORDS} words)",
     "«La mia notte di Capodanno» Scrivi 80–100 parole: la cena, la piazza, il tuo proposito.", instr="Write", size=15.5, gap=1)
f.para("Model text: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Writing and reading a letter: writing is the last exercise of the week.",
            "Photo: Johannes Vermeer — Wikimedia Commons, public domain")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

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
