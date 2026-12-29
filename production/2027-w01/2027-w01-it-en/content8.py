# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　TEST AND ANSWERS", "La Lucerna", "The big test of the week + all the answers")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Multiple choice", "A", "Epiphany is on Wednesday 6 January",
     "L'Epifania è mercoledì ___ gennaio. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The Festa Nazionale della Befana is in Urbania",
     "La Festa Nazionale della Befana è a ___. (A. Urbania · B. Milano)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The Lotteria first prize is 5 million",
     "Il primo premio della Lotteria è di ___ milioni. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The sales start on 5 January",
     "I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "School starts again on Thursday 7 January",
     "Si torna a scuola giovedì ___ gennaio. (A. 7 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "There are 25 Sanremo 2027 Campioni",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "A Lotteria ticket costs 5 euro",
     "Un biglietto della Lotteria costa ___ euro. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "«Cambiare l'acqua ai fiori» opens on 5 January",
     "«Cambiare l'acqua ai fiori» esce il ___ gennaio. (A. 5 · B. 13)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "B", "Epiphany is on Wednesday 6 January",
     "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Sanremo 2027 is held from 16 to 20 February",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 gennaio · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "The previous price is the lowest of the last 30 days",
     "Il prezzo «prima» ai saldi è... A. il più basso degli ultimi 30 giorni · B. il più alto · C. inventato", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "Juventus–Torino is on 6 January at 12.30",
     "Il derby Juventus–Torino è... A. il 5 gennaio · B. il 6 gennaio · C. il 10 gennaio", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "The downhill in Val di Fassa is on Saturday 9 January",
     "La discesa libera femminile in Val di Fassa è... A. domenica 10 gennaio · B. sabato 9 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Multiple choice", "B", "«Il governo propone» is not yet law",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "De Martino hosts Sanremo for the first time",
     "Stefano De Martino conduce Sanremo... A. da dieci anni · B. per la prima volta · C. mai", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Inter–Juventus is on Sunday 10 January",
     "Inter–Juventus si gioca... A. domenica 10 gennaio · B. sabato 9 gennaio · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Urbania: martedì 5 gennaio va in piazza per la Festa della Befana e guarda la vecchina che scende dalla torre. Marco vive a Milano: mercoledì 6 gennaio guarda il Corteo dei Re Magi con i genitori. Giovedì 7 gennaio Giulia torna a scuola, Marco comincia a studiare per un esame all'università. Domenica 10 gennaio i due guardano Inter–Juventus in televisione.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Giulia watches the Befana come down from the tower",
     "Chi guarda la Befana che scende dalla torre? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Marco watches the Corteo dei Re Magi in Milan",
     "Marco, mercoledì 6 gennaio, guarda... A. il Corteo dei Re Magi · B. la regata a Venezia · C. un film", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "The Befana is on 6 January",
     "La Befana è mercoledì... A. 6 gennaio · B. 5 gennaio · C. 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "The best title is «Una settimana di Epifania»",
     "Il titolo migliore è... A. «Una settimana di Epifania» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Put in order", "Mercoledì è il 6 gennaio.", "The day of the week comes first",
     "mercoledì / è / il 6 gennaio → ___", instr="Put in order", size=15.5, gap=1)
f.ex("B1", "Put in order", "Il corteo è mercoledì.", "Subject + verb + day",
     "il corteo / è / mercoledì → ___", instr="Put in order", size=15.5, gap=1)
f.ex("B1", "Put in order", "A che ora è l'estrazione?", "The question starts with «a che ora»",
     "a che ora / è / l'estrazione / ? → ___", instr="Put in order", size=15.5, gap=1)
f.ex("B1", "Put in order", "I saldi cominciano martedì.", "Subject + verb + day",
     "i saldi / cominciano / martedì → ___", instr="Put in order", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Find the mistake", "Mercoledì", "6 January 2027 is a Wednesday, not Thursday",
     "«L'Epifania è giovedì 6 gennaio.» L'errore è: ___", instr="Correct it", size=15.5, gap=1)
f.ex("A2", "Find the mistake", "5 gennaio", "The sales start on 5 January, not the 6th",
     "«I saldi cominciano il 6 gennaio.» L'errore è: ___", instr="Correct it", size=15.5, gap=1)
f.ex("B1", "Find the mistake", "7 gennaio", "School starts again on 7 January, not the 6th",
     "«Si torna a scuola il 6 gennaio.» L'errore è: ___", instr="Correct it", size=15.5, gap=1)
f.ex("B2", "Find the mistake", "25", "There are 25 Sanremo Campioni, not 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Correct it", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Match words",
            ["la calza", "il cartellino", "il derby", "l'imponibile"],
            ["the match between two teams from the same city",
             "the stocking with the Befana sweets",
             "the base on which the tax is calculated",
             "the small tag with the price"],
            ["b", "d", "a", "c"],
            ["calza = Befana sweets (b)", "cartellino = tag with the price (d)",
             "derby = same city (a)", "imponibile = base of the tax (c)"],
            instr="Match the words")
f.head("G　DIALOGO AI SALDI", 22, OLIVE, 5)
f.ex("B1", "Multiple choice", "A", "taglia = the size of the garment",
     "— Scusi, avete la ___ M di questo cappotto? (A. taglia · B. calza)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "sconto = the price reduction",
     "— Che ___ c'è su questo capo? (A. sconto · B. derby)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "quanto costa? = how much does it cost?",
     "— Quanto ___ questo cappotto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "pagare con carta = to pay by card",
     "— Pago con ___. (A. carta · B. carbone)", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "The sales start on 5 January",
     "— I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. "
          "La mattina trovo la calza con i dolci vicino alla finestra: cioccolato, caramelle e un pezzo di carbone di zucchero. "
          "Poi vado in centro con la mia famiglia per guardare il corteo dei Re Magi: ci sono costumi belli e tanta gente. "
          "Il pomeriggio andiamo al cinema a vedere un film nuovo. "
          "La sera guardiamo la Lotteria Italia in televisione, ma il nostro biglietto non vince. "
          "Giovedì si torna a scuola: le feste sono finite, ma gennaio è appena cominciato.")
NWORDS = len(MODELO.split())
f.bridge(f"Writing task (no single right answer); the model text ({NWORDS} words) is below.")
f.ex("B1", "Writing", "(open task, model text below)", f"Model text in box H ({NWORDS} words)",
     "«La mia Epifania» Scrivi 80–100 parole: la calza, la piazza, la sera.", instr="Write", size=15.5, gap=1)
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
    af.para(f"— PAGE {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
