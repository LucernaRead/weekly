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
f.ex("B1", "Multiple choice", "A", "The draw is on Sunday 6 December",
     "Il sorteggio è domenica ___ dicembre. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "Italy are top seeds",
     "L'Italia è ___ di serie. (A. seconda · B. testa)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Lazio has 35 points after 13 rounds",
     "La Lazio ha ___ punti dopo 13 giornate. (A. 35 · B. 33)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Como–Juventus ends 3–0",
     "Como–Juventus finisce ___. (A. 3–0 · B. 1–5)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The Duomo market opens on 1 December",
     "Il mercatino del Duomo apre il ___ dicembre. (A. 1º · B. 8)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The Sanremo Giovani final is on 11 December",
     "La finale di Sanremo Giovani è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "There are about 6,558 amendments to the budget bill",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The Immacolata is on 8 December",
     "L'Immacolata è l'___ dicembre. (A. 7 · B. 8)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "B", "The Euro 2028 draw is in Belfast",
     "Il sorteggio di Euro 2028 è... A. a Roma · B. a Belfast · C. a Milano", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "The Euro 2028 qualifiers start in March 2027",
     "Le qualificazioni a Euro 2028 cominciano... A. a marzo 2027 · B. a dicembre 2026 · C. a giugno 2028", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "BookCity is in its 15th edition",
     "BookCity è alla sua... A. 15ª edizione · B. 44ª edizione · C. 12ª edizione", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The Bolzano market has 112 stalls",
     "Il mercatino di Bolzano ha... A. 97 casette · B. 112 casette · C. 443 casette", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "Approval is expected by 30–31 December",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 30–31 dicembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "Multiple choice", "B", "«Il governo propone» is not yet law",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The winner is chosen by the jury",
     "Il vincitore di Sanremo Giovani è scelto... A. dal televoto · B. dalla commissione musicale · C. dal pubblico", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "Sant'Ambrogio is a holiday only in Milan",
     "Sant'Ambrogio è festa... A. in tutta Italia · B. solo a Milano · C. solo a Roma", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Luca vive a Milano: lunedì 7 dicembre non va a scuola, è Sant'Ambrogio, e va a vedere la Prima Diffusa con suo padre. Anna vive a Roma: martedì 8 dicembre, festa dell'Immacolata, va al mercatino di piazza Navona con sua madre. Venerdì 11 dicembre, alle 21.30, Luca e Anna guardano «Sarà Sanremo» in televisione. Domenica 13 dicembre Luca guarda il derby Lazio–Roma, Anna prepara la cuccìa per Santa Lucia.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Luca is going to see the Prima Diffusa",
     "Chi va a vedere la Prima Diffusa? A. Anna · B. Luca · C. i due", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "On Tuesday 8 December Anna goes to the market in Piazza Navona",
     "Anna, martedì 8 dicembre, va... A. al mercatino di piazza Navona · B. a scuola · C. a Bolzano", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "«Sarà Sanremo» is on Friday 11 December",
     "«Sarà Sanremo» è venerdì... A. 11 dicembre · B. 7 dicembre · C. 13 dicembre", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "The best headline is «Due città, una settimana»",
     "Il titolo migliore è... A. «Due città, una settimana» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Make sentences", "Venerdì è l'11 dicembre.", "The day of the week comes first",
     "venerdì / è / l'11 dicembre → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "Il sorteggio è a Belfast.", "Soggetto + verbo + luogo",
     "il sorteggio / è / a Belfast → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "A che ora è la Prima?", "The question starts with «a che ora»",
     "a che ora / è / la Prima / ? → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "Il mercatino apre a Bolzano.", "Soggetto + verbo + luogo",
     "il mercatino / apre / a Bolzano → ___", instr="Make sentences", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Find the error", "Il sorteggio", "«sorteggio» is masculine: il sorteggio",
     "«La sorteggio è domenica.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("A2", "Find the error", "le ferie", "«ferie» is feminine plural: le ferie",
     "«Non serve la ferie.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("B1", "Find the error", "Domenica", "13 December 2026 is a Sunday, not a Saturday",
     "«Sabato 13 dicembre è Santa Lucia.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("B2", "Find the error", "avessi", "After «se» use the imperfect subjunctive: avessi",
     "«Se avrei tempo, leggerei.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Match words",
            ["il sorteggio", "la capolista", "il presepe", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il momento in cui si decide chi gioca contro chi",
             "il simbolo di Natale, a Napoli un'arte",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ["sorteggio = who plays whom (b)", "capolista = top of the table (d)", "presepe = Christmas symbol (c)", "Avvento = the four Sundays before Christmas (a)"],
            instr="Match words to definitions")
f.head("G　DIALOGO AL MERCATINO", 22, OLIVE, 5)
f.ex("B1", "Multiple choice", "A", "regalo = present",
     "— Cerco un ___ di Natale. (A. regalo · B. biglietto)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "arte = art",
     "— Il presepe è un'___. (A. arte · B. film)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "quanto costa? = how much does it cost?",
     "— Quanto ___ questa candela? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "pagare con carta = to pay by card",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "In Bolzano there are 112 stalls",
     "— A Bolzano le casette sono ___. (A. 112 · B. 443)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Venerdì 11 dicembre resto a casa e guardo «Sarà Sanremo» in televisione con mia sorella. "
          "Alle 21.30, dal Teatro del Casinò, sei giovani cantano per un solo posto tra i Big di Sanremo 2027. "
          "Io tifo per Florinda: la sua canzone «Senza 'e te» mi piace molto. "
          "Mia sorella, invece, preferisce Petit. "
          "Non c'è il televoto: decide solo la commissione musicale. "
          "Alle 23 il direttore artistico svela i 23 Big: io aspetto Emma Marrone, la più pronosticata al TotoFestival, con il 30,7% delle schedine. "
          "Una sera di musica, pronostici e risate.")
NWORDS = len(MODELO.split())
f.bridge(f"Writing task (no single right answer); the model text ({NWORDS} words) is below.")
f.ex("B1", "Writing", "(open task, model text below)", f"Model text in box H ({NWORDS} words)",
     "«La sera di Sanremo» Scrivi 80–100 parole: una sera davanti alla televisione, i finalisti, il tuo pronostico.", instr="Write", size=15.5, gap=1)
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
        if e_["type"] == "Scrittura":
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
