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
f.ex("B1", "Multiple choice", "A", "The Supercoppa final is on Tuesday 22 December",
     "La finale di Supercoppa è martedì ___ dicembre. (A. 22 · B. 21)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The final is played at San Siro, in Milan",
     "La finale si gioca a ___. (A. San Siro · B. Roma)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Lazio have 39 points after 15 rounds",
     "La Lazio ha ___ punti dopo 15 giornate. (A. 39 · B. 34)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Lazio–Roma ends 2–1",
     "Lazio–Roma finisce ___. (A. 2–1 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Christmas Day is on Friday 25 December",
     "Natale è venerdì ___ dicembre. (A. 25 · B. 26)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "There are 25 Campioni at Sanremo 2027",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "There are about 6,558 amendments to the budget bill",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Three new films come out on 25 December",
     "Tre film nuovi escono il ___ dicembre. (A. 25 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "B", "Santo Stefano is on Saturday 26 December",
     "Santo Stefano è... A. venerdì 25 dicembre · B. sabato 26 dicembre · C. domenica 27 dicembre", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Sanremo 2027 runs from 16 to 20 February",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Panettone is a must for 42.0%",
     "Il panettone è irrinunciabile per... A. il 42,0% · B. il 38,8% · C. il 53%", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The Alta Badia slalom is on Monday 21 December",
     "Lo slalom in notturna in Alta Badia è... A. martedì 22 dicembre · B. lunedì 21 dicembre · C. mercoledì 23 dicembre", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The budget bill must be approved by 31 December",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 31 dicembre · C. il 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Multiple choice", "B", "«Il governo propone» is not yet law",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The most searched sportsperson is Jannik Sinner",
     "Lo sportivo più cercato del 2026 è... A. Valentino Rossi · B. Jannik Sinner · C. Alex Vinatzer", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Serie A resumes on Saturday 2 January",
     "La Serie A riprende... A. sabato 2 gennaio · B. sabato 26 dicembre · C. giovedì 7 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: martedì 22 dicembre guarda la finale di Supercoppa in televisione con suo fratello, tifoso della Lazio. Marco vive a Milano: martedì sera va a San Siro con sua madre. Venerdì 25 dicembre Giulia va al cinema a vedere «Salute!», Marco prepara il pandoro. Sabato 26 dicembre Giulia guarda la pallavolo, Marco va a trovare i nonni con gli avanzi del pranzo.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Giulia watches the final on television",
     "Chi guarda la finale in televisione? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "On Tuesday evening Marco goes to San Siro",
     "Marco, martedì sera, va... A. a San Siro · B. al cinema · C. a scuola", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Santo Stefano is on Saturday 26 December",
     "Santo Stefano è sabato... A. 26 dicembre · B. 25 dicembre · C. 27 dicembre", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "The best headline is «Una settimana di Natale»",
     "Il titolo migliore è... A. «Una settimana di Natale» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Make sentences", "Martedì è il 22 dicembre.", "The day of the week comes first",
     "martedì / è / il 22 dicembre → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "La finale è martedì.", "Subject + verb + day",
     "la finale / è / martedì → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "A che ora è la finale?", "The question starts with «a che ora»",
     "a che ora / è / la finale / ? → ___", instr="Make sentences", size=15.5, gap=1)
f.ex("B1", "Make sentences", "Il mercatino chiude a Bolzano.", "Subject + verb + place",
     "il mercatino / chiude / a Bolzano → ___", instr="Make sentences", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Find the error", "Martedì", "22 December 2026 is a Tuesday, not a Monday",
     "«La finale è lunedì 22 dicembre.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("A2", "Find the error", "La manovra", "«manovra» is feminine: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("B1", "Find the error", "Venerdì", "Christmas Day is Friday 25 December, not Saturday",
     "«Natale è sabato 25 dicembre.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.ex("B2", "Find the error", "39 punti", "Lazio have 39 points, not 34",
     "«La Lazio ha 34 punti.» L'errore è: ___", instr="Correct", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Match words",
            ["la finale secca", "la capolista", "gli avanzi", "il solstizio"],
            ["the shortest day of the year",
             "a single match decides the trophy",
             "the food left over after Christmas lunch",
             "top of the table, the leading team"],
            ["b", "d", "c", "a"],
            ["finale secca = a single match (b)", "capolista = top of the table (d)",
             "avanzi = leftover food (c)", "solstizio = the shortest day (a)"],
            instr="Match words to definitions")
f.head("G　DIALOGO ALLO STADIO", 22, OLIVE, 5)
f.ex("B1", "Multiple choice", "A", "biglietti = seats at the stadium",
     "— Cerco due ___ per Inter–Lazio. (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "alle 21 = the time of the match",
     "— La partita comincia ___. (A. alle 21 · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "quanto costa? = how much does it cost?",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "pagare con carta = to pay by card",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The final is on 22 December at San Siro",
     "— La finale è il ___ dicembre. (A. 22 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Martedì 22 dicembre vado a San Siro con mia madre a vedere la finale di Supercoppa. "
          "Alle 21 la partita comincia: Inter e Lazio, una sola sera, un solo trofeo. "
          "Mia madre tifa Lazio, perché è prima in classifica e non ha mai perso. "
          "Io dico che l'Inter è più forte nelle finali: ha già vinto campionato e Coppa. "
          "Alla fine, chi vince alza la coppa sotto le luci di Milano. "
          "Il biglietto costa poco, e la sera è fredda ma bellissima. "
          "Una finale, due squadre, una sola notte: la Supercoppa è tornata a casa.")
NWORDS = len(MODELO.split())
f.bridge(f"Writing task (no single right answer); the model text ({NWORDS} words) is below.")
f.ex("B1", "Writing", "(open task, model text below)", f"Model text in box H ({NWORDS} words)",
     "«Una sera a San Siro» Scrivi 80–100 parole: la finale, le due squadre, il tuo pronostico.", instr="Write", size=15.5, gap=1)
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
