# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　TEST UND ANTWORTEN", "La Lucerna", "Seite 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Mehrfachauswahl", "A", "Der Dunesday ist in Italien am Mittwoch, 16. Dezember",
     "Il Dunesday in Italia è mercoledì ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "«Dune – Parte Tre» ist von Villeneuve",
     "«Dune – Parte Tre» è di ___. (A. Villeneuve · B. Özpetek)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Lazio hat nach 14 Spieltagen 36 Punkte",
     "La Lazio ha ___ punti dopo 14 giornate. (A. 36 · B. 33)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Bologna–Roma endet 1:0",
     "Bologna–Roma finisce ___. (A. 1–0 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Der IMU-Saldo ist am 16. Dezember fällig",
     "Il saldo IMU scade il ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "«Sarà Sanremo» ist am 11. Dezember",
     "«Sarà Sanremo» è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Es gibt etwa 6.558 Änderungsanträge zur manovra",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Der Özpetek-Film kommt am 17. Dezember ins Kino",
     "Il film di Özpetek esce il ___ dicembre. (A. 17 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Mehrfachauswahl", "B", "Der Dunesday ist in den USA am Freitag, 18. Dezember",
     "Il Dunesday negli Stati Uniti è... A. mercoledì 16 dicembre · B. venerdì 18 dicembre · C. domenica 20 dicembre", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Sanremo 2027 findet vom 16. bis 20. Februar statt",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Der Moretti-Film führt nach Zuschauerzahl",
     "Il film di Moretti è primo per... A. numero di spettatori · B. incassi · C. durata", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "Der Duomo-Markt schließt am 6. Januar",
     "Il Mercatino in Duomo chiude... A. il 20 dicembre · B. il 6 gennaio · C. il 25 dicembre", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "Die manovra muss bis 30.–31. Dezember beschlossen sein",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 30–31 dicembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "Mehrfachauswahl", "B", "«Il governo propone» ist noch kein Gesetz",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "Alex Fontana war im Team von Jake La Furia",
     "Alex Fontana era nella squadra di... A. Emma Marrone · B. Jake La Furia · C. Stefano De Martino", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Die Weihnachtspause dauert bis zum 7. Januar",
     "La tregua di Natale dura fino a... A. giovedì 7 gennaio · B. domenica 20 dicembre · C. venerdì 25 dicembre", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: mercoledì 16 dicembre va al cinema a vedere «Dune – Parte Tre» con suo fratello. Marco vive a Milano: giovedì 17 dicembre va a vedere il film di Özpetek con sua madre. Venerdì 18 dicembre Giulia compra i regali al mercatino, Marco prepara il panettone. Sabato 19 dicembre Giulia guarda la finale di «Ballando», Marco guarda Roma–Juventus.", 16.5, lh=1.3, split=False)
f.ex("A2", "Mehrfachauswahl", "B", "Giulia geht Dune sehen",
     "Chi va a vedere Dune? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Marco sieht am Donnerstag, 17. Dezember, Özpetek im Kino",
     "Marco, giovedì 17 dicembre, va... A. al cinema a vedere Özpetek · B. al mercatino · C. a scuola", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Das «Ballando»-Finale ist am Samstag, 19. Dezember",
     "La finale di «Ballando» è sabato... A. 19 dicembre · B. 17 dicembre · C. 16 dicembre", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Die beste Schlagzeile ist «Una settimana al cinema»",
     "Il titolo migliore è... A. «Una settimana al cinema» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Sätze bilden", "Mercoledì è il 16 dicembre.", "Der Wochentag steht zuerst",
     "mercoledì / è / il 16 dicembre → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "Il Dunesday è mercoledì.", "Soggetto + verbo + giorno",
     "il Dunesday / è / mercoledì → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "A che ora è la finale?", "Die Frage beginnt mit «a che ora»",
     "a che ora / è / la finale / ? → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "Il mercatino apre a Milano.", "Soggetto + verbo + luogo",
     "il mercatino / apre / a Milano → ___", instr="Sätze bilden", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Finde den Fehler", "Mercoledì", "Der 16. Dezember 2026 ist Mittwoch, nicht Dienstag",
     "«Il Dunesday è martedì 16 dicembre.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("A2", "Finde den Fehler", "La manovra", "«manovra» ist feminin: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("B1", "Finde den Fehler", "18 dicembre", "Der Streik ist Freitag, 18. Dezember, nicht am 19.",
     "«Lo sciopero è venerdì 19 dicembre.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("B2", "Finde den Fehler", "36 punti", "Lazio hat 36 Punkte, nicht 33",
     "«La Lazio ha 33 punti.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Wörter zuordnen",
            ["il Dunesday", "la capolista", "la tredicesima", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il giorno in cui escono Dune e Avengers insieme",
             "la mensilità in più che arriva a dicembre",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ["Dunesday = der Tag von Dune und Avengers (b)", "capolista = Tabellenführer (d)", "tredicesima = das zusätzliche Monatsgehalt (c)", "Avvento = die vier Sonntage vor Weihnachten (a)"],
            instr="Wörter zuordnen")
f.head("G　DIALOGO AL CINEMA", 22, OLIVE, 5)
f.ex("B1", "Mehrfachauswahl", "A", "biglietti = die Plätze im Kino",
     "— Cerco due ___ per «Dune – Parte Tre». (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "due ore e mezza = die Dauer des Films",
     "— Il film dura ___. (A. due ore e mezza · B. tre euro)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "quanto costa? = Wie viel kostet es?",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "pagare con carta = mit Karte zahlen",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "«Dune» kommt am 16. Dezember in Italien ins Kino",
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
f.bridge(f"Schreibaufgabe (ohne eine einzige richtige Antwort); der Mustertext ({NWORDS} Wörter) steht unten.")
f.ex("B1", "Schreiben", "(offene Aufgabe, Mustertext unten)", f"Mustertext in Kasten H ({NWORDS} Wörter)",
     "«Una sera al cinema» Scrivi 80–100 parole: una sera al cinema, i film, il tuo pronostico.", instr="Schreiben", size=15.5, gap=1)
f.para("Mustertext: " + MODELO, 16, lh=1.3, split=False)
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
p.text(MX, 1382, "RISPOSTE　ANTWORTEN — Seite für Seite, nach Nummern suchen", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Jede Antwort mit einer kurzen Notiz · ✓ = Schreibaufgabe", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— SEITE {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] in ("Scrittura", "Schreiben"):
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
