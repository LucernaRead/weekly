# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　TEST UND ANTWORTEN", "La Lucerna", "Seite 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Multiple Choice", "A", "Silvester Piazza: Donnerstag, 31. Dezember",
     "Il Capodanno in piazza è giovedì ___ dicembre. (A. 31 · B. 30)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Rai sendet aus Palermo",
     "La Rai trasmette da ___. (A. Palermo · B. Alghero)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "In Mailand gibt es 20.000 Plätze",
     "A Milano i posti in piazza sono ___. (A. 20.000 · B. 2.000)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Die Abfahrt von Bormio ist am 28. Dezember",
     "La discesa libera di Bormio è il ___ dicembre. (A. 28 · B. 29)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Neujahr ist am Freitag, 1. Januar",
     "Capodanno è venerdì ___ gennaio. (A. 1 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "B", "Die Campioni von Sanremo 2027 sind 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Das klassische cenone kostet 57,78 Euro",
     "Il cenone classico costa ___ euro. (A. 57,78 · B. 33,27)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Drei neue Filme starten am 1. Januar",
     "Tre film nuovi escono il ___ gennaio. (A. 1 · B. 31)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Multiple Choice", "B", "Epifania ist am Mittwoch, 6. Januar",
     "L'Epifania è... A. venerdì 1 gennaio · B. mercoledì 6 gennaio · C. sabato 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "Sanremo 2027 läuft vom 16. bis 20. Februar",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "91 % derer, die über alle Feiertage verreisen, bleiben in Italien",
     "Di chi parte per tutte le feste, resta in Italia... A. il 91% · B. il 33,5% · C. il 27,3%", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "B", "Coppa-Viertelfinals am 29. und 30. Dezember",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "B", "Haushaltsgesetz bis 31. Dezember beschließen",
     "La manovra deve essere approvata entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=15.5, gap=1)
f.ex("B2", "Multiple Choice", "B", "«Il governo propone» ist noch kein Gesetz",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "B", "Fenice-Konzert 1. Januar, 11.15 Uhr",
     "Il concerto della Fenice del 1 gennaio è... A. alle 16 · B. alle 11.15 · C. alle 20", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Serie A startet Samstag, 2. Januar",
     "La Serie A riprende... A. sabato 2 gennaio · B. giovedì 31 dicembre · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Palermo: giovedì 31 dicembre va in piazza Ruggero Settimo per lo spettacolo Rai con sua sorella. Marco vive a Milano: giovedì sera resta a casa per il cenone con i genitori, lenticchie e cotechino. Venerdì 1 gennaio Giulia guarda il concerto della Fenice in televisione, Marco va al cinema a vedere «Angry Birds 3». Sabato 2 gennaio Giulia guarda Cagliari–Genoa, Marco prepara la calza per la Befana.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple Choice", "B", "Giulia geht auf die Piazza in Palermo",
     "Chi va in piazza la notte di Capodanno? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "Marco bleibt Donnerstag zum cenone zu Hause",
     "Marco, giovedì sera, resta... A. a casa per il cenone · B. in piazza a Palermo · C. al cinema", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "La Befana ist am 6. Januar",
     "La Befana è mercoledì... A. 6 gennaio · B. 1 gennaio · C. 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "Die beste Überschrift ist «Una settimana di Capodanno»",
     "Il titolo migliore è... A. «Una settimana di Capodanno» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Sätze bilden", "Giovedì è il 31 dicembre.", "Der Wochentag kommt zuerst",
     "giovedì / è / il 31 dicembre → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "Il concerto è giovedì.", "Subjekt + Verb + Tag",
     "il concerto / è / giovedì → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "A che ora è il brindisi?", "Die Frage beginnt mit «a che ora»",
     "a che ora / è / il brindisi / ? → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "La Serie A riprende sabato.", "Subjekt + Verb + Tag",
     "la Serie A / riprende / sabato → ___", instr="Sätze bilden", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Fehler finden", "Giovedì", "31. Dezember 2026: Donnerstag, nicht Freitag",
     "«Capodanno è venerdì 31 dicembre.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("A2", "Fehler finden", "La manovra", "«manovra» ist feminin: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("B1", "Fehler finden", "2 gennaio", "Serie A ab 2. Januar, nicht 31. Dezember",
     "«La Serie A riprende il 31 dicembre.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("B2", "Fehler finden", "25", "Die Campioni von Sanremo sind 25, nicht 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Wörter zuordnen",
            ["il brindisi", "il cenone", "il ponte", "l'esercizio provvisorio"],
            ["zwei Tage Urlaub, sechs Tage zu Hause",
             "um Mitternacht hebt man das Glas",
             "der Staat gibt ein Zwölftel pro Monat aus",
             "das große Essen am 31. Dezember"],
            ["b", "d", "a", "c"],
            ["brindisi = Anstoßen um Mitternacht (b)", "cenone = Essen am 31. Dezember (d)",
             "ponte = Urlaub zwischen zwei Feiertagen (a)", "esercizio provvisorio = ein Zwölftel (c)"],
            instr="Ordne die Wörter zu")
f.head("G　DIALOGO IN PIAZZA", 22, OLIVE, 5)
f.ex("B1", "Multiple Choice", "A", "prenotazione = der reservierte Platz",
     "— Per Milano serve la ___ gratuita. (A. prenotazione · B. lenticchia)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "a mezzanotte = die Zeit des Anstoßens",
     "— Il brindisi è ___. (A. a mezzanotte · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "B", "quanto costa? = was kostet es?",
     "— Quanto ___ il cenone classico? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "pagare con carta = mit Karte zahlen",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Das Fest auf der Piazza ist am 31. Dezember",
     "— La festa in piazza è il ___ dicembre. (A. 31 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Giovedì 31 dicembre festeggio il Capodanno in piazza con i miei amici. "
          "La sera comincia con il cenone a casa di mia sorella: lenticchie, cotechino e un dolce. "
          "Alle undici andiamo in piazza per il concerto: c'è tanta gente e la musica è bellissima. "
          "A mezzanotte facciamo il conto alla rovescia e brindiamo con lo spumante: «Buon anno!» "
          "Il mio proposito per il 2027 è semplice: leggere un libro in italiano ogni mese. "
          "Il primo gennaio dormo fino a tardi e guardo il concerto della Fenice in televisione.")
NWORDS = len(MODELO.split())
f.bridge(f"Schreibaufgabe (keine einzige richtige Antwort); der Mustertext ({NWORDS} Wörter) steht unten.")
f.ex("B1", "Schreiben", "(offene Aufgabe, Mustertext unten)", f"Mustertext in Kasten H ({NWORDS} Wörter)",
     "«La mia notte di Capodanno» Scrivi 80–100 parole: la cena, la piazza, il tuo proposito.", instr="Schreib", size=15.5, gap=1)
f.para("Mustertext: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Einen Brief schreiben und lesen: Schreiben ist die letzte Übung der Woche.",
            "Foto: Johannes Vermeer — Wikimedia Commons, gemeinfrei")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　ANTWORTEN — Seite für Seite, nach Nummer suchen", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Jede Antwort mit kurzer Erklärung · ✓ = Schreibaufgabe", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— SEITE {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schreiben":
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
