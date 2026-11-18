# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-it-de/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　TEST UND ANTWORTEN", "La Lucerna", "Seite 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Lückentext-Auswahl", "A", "Italien schlägt Frankreich 3–1",
     "L'Italia batte 3–1 la ___ a San Siro. (A. Francia · B. Belgio)", size=15.5, gap=1)
f.ex("B1", "Lückentext-Auswahl", "B", "Belgien schlägt Italien 4–1",
     "Il Belgio vince ___ contro l'Italia. (A. 3–1 · B. 4–1)", size=15.5, gap=1)
f.ex("B1", "Lückentext-Auswahl", "A", "Frankreich führt die Gruppe mit 13 Punkten an",
     "La Francia chiude il girone con ___ punti. (A. 13 · B. 10)", size=15.5, gap=1)
f.ex("B1", "Lückentext-Auswahl", "B", "Die BookCity eröffnet in Mailand",
     "BookCity apre lunedì 23 novembre a ___. (A. Torino · B. Milano)", size=15.5, gap=1)
f.ex("B1", "Lückentext-Auswahl", "B", "Das Torino Film Festival eröffnet am 24. November",
     "Il Torino Film Festival apre martedì ___ novembre. (A. 23 · B. 24)", size=15.5, gap=1)
f.ex("B1", "Lückentext-Auswahl", "A", "Die Frist für Änderungsanträge endet am 17. November",
     "Il termine per gli emendamenti è il ___ novembre. (A. 17 · B. 23)", size=15.5, gap=1)
f.ex("B1", "Lückentext-Auswahl", "A", "Der Advent beginnt am 29. November",
     "L'Avvento comincia domenica ___ novembre. (A. 29 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Lückentext-Auswahl", "A", "Black Friday ist Freitag, der 27. November",
     "Il Black Friday è venerdì ___ novembre. (A. 27 · B. 30)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Mehrfachauswahl", "B", "Italien Dritter in der Gruppe mit 10 Punkten",
     "L'Italia ha chiuso il girone con... A. 13 punti · B. 10 punti · C. 12 punti", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "B", "Pio Esposito schießt zwei Tore gegen Frankreich",
     "Pio Esposito segna contro la Francia... A. un gol · B. due gol · C. tre gol", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "BookCity ist in seiner 15. Ausgabe",
     "BookCity è alla sua... A. 15ª edizione · B. 44ª edizione · C. 32ª edizione", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "C", "Die Hilfenummer gegen Gewalt ist die 1522",
     "Il numero contro la violenza è... A. 112 · B. 97 · C. 1522", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "Der Bozner Markt hat 112 Holzhütten",
     "Il mercatino di Bolzano ha... A. 97 casette · B. 112 casette · C. 443 casette", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Bis 31. Dezember verabschieden",
     "La manovra deve essere approvata entro... A. il 31 dicembre · B. il 17 novembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "Mehrfachauswahl", "B", "Ein Regierungsvorschlag ist noch kein Gesetz",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "Die erste rote Bank stand in Turin",
     "La prima panchina rossa nasce... A. a Roma · B. a Torino · C. a Milano", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Sara vive a Milano: lunedì 23 novembre va all'apertura di BookCity e ascolta Colson Whitehead. Marco vive a Torino: martedì 24 novembre va all'apertura del Torino Film Festival e vede il film di Roland Joffé. Venerdì 27 novembre, Sara compra un libro in sconto e Marco compra un biglietto per il cinema: è il Black Friday, ma la cultura non va in sconto.", 16.5, lh=1.3, split=False)
f.ex("A2", "Mehrfachauswahl", "B", "Sara geht zur Eröffnung der BookCity",
     "Chi va all'apertura di BookCity? A. Marco · B. Sara · C. i due", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Marco geht am Dienstag zum Torino Film Festival",
     "Marco, martedì, va... A. al Torino Film Festival · B. a BookCity · C. al mercatino", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "B", "Das reduzierte Buch kauft Sara",
     "Il libro in sconto è comprato da... A. Marco · B. Sara · C. nessuno", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Der Titel fasst zwei Städte und zwei Eröffnungen zusammen",
     "Il titolo migliore è... A. «Due città, due aperture» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Sätze bilden", "Lunedì è il 23 novembre.", "Zeitangabe zuerst",
     "lunedì / è / il 23 novembre → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "BookCity apre a Milano il 23 novembre.", "Subjekt + Verb + Ort + Datum",
     "BookCity / apre / a Milano / il 23 novembre → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "A che ora apre il festival?", "Fragewortgruppe am Satzanfang",
     "a che ora / apre / il festival / ? → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "Il libro si legge a Milano.", "Subjekt + Verb + Ort",
     "il libro / si legge / a Milano → ___", instr="Sätze bilden", size=15.5, gap=1)
f.head("E　TRADUCI", 22, OLIVE, 5)
f.ex("A2", "Übersetzen", "Für den 25. November braucht man die Nummer 1522.", "Vergleiche mit dem Original",
     "Per il 25 novembre serve il numero 1522. → ___", instr="Ins Deutsche übersetzen", size=15.5, gap=1)
f.ex("B1", "Übersetzen", "Am Montag eröffnet die BookCity in Mailand.", "Vergleiche mit dem Original",
     "Lunedì apre BookCity a Milano. → ___", instr="Ins Deutsche übersetzen", size=15.5, gap=1)
f.ex("B1", "Übersetzen", "Freitag ist Black Friday.", "Vergleiche mit dem Original",
     "Venerdì è il Black Friday. → ___", instr="Ins Deutsche übersetzen", size=15.5, gap=1)
f.ex("B2", "Übersetzen", "Der Text kann sich noch ändern.", "Vergleiche mit dem Original",
     "Il testo può ancora cambiare. → ___", instr="Ins Deutsche übersetzen", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Wörter zuordnen",
            ["la rimonta", "il girone", "la panchina rossa", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il recupero di una squadra che va sotto",
             "il simbolo delle donne uccise",
             "il gruppo di squadre in un torneo"],
            ["b", "d", "c", "a"],
            ["rimonta = Aufholjagd, b", "girone = Gruppe, d", "panchina rossa = rote Bank, c", "Avvento = Advent, a"],
            instr="Wörter zuordnen")
f.head("G　DIALOGO A BOOKCITY", 22, OLIVE, 5)
f.ex("B1", "Lückentext-Auswahl", "B", "libro = Buch",
     "— Cerco un ___ di Ariosto. (A. biglietto · B. libro)", size=15.5, gap=1)
f.ex("B1", "Lückentext-Auswahl", "A", "poema = langes Gedicht",
     "— L'Orlando furioso è un ___. (A. poema · B. film)", size=15.5, gap=1)
f.ex("B1", "Lückentext-Auswahl", "B", "quanto costa? = Wie viel kostet es?",
     "— Quanto ___ questo libro? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Lückentext-Auswahl", "A", "pagare con carta = mit Karte zahlen",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Lückentext-Auswahl", "B", "Die BookCity dauert bis zum 29. November",
     "— BookCity dura fino al ___. (A. 6 dicembre · B. 29 novembre)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Lunedì 23 novembre vado a BookCity, a Milano: è il primo giorno della festa dei libri e ascolto Colson Whitehead al Teatro Dal Verme. "
          "Martedì guardo un film a Torino, al festival del cinema: 120 titoli, e io ne scelgo uno solo. "
          "Mercoledì leggo in piazza, con un libro nuovo. Venerdì compro un libro in sconto: è il Black Friday, ma la lettura non va in sconto. "
          "Domenica 29 novembre torno a casa, accendo la prima candela dell'Avvento e finisco il libro: una settimana di libri, cinema e calcio, come nel giornale.")
NWORDS = len(MODELO.split())
f.bridge(f"Schreibaufgabe (keine eindeutige Antwort); Modelltext ({NWORDS} Wörter) unten.")
f.ex("B1", "Schreiben", "(Offene Aufgabe — Modelltext unten)", f"Modelltext in Abschnitt H unten ({NWORDS} Wörter)",
     "«La tua settimana di libri» Scrivi 80–100 parole: un libro, un film, un mercatino.", instr="Schreiben", size=15.5, gap=1)
f.para("Testo modello: " + MODELO, 16, lh=1.3, split=False)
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
p.text(MX, 1382, "RISPOSTE　LÖSUNGEN — NACH SEITEN GEORDNET: NUMMER SUCHEN", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Jede Antwort hat eine einzeilige Notiz auf Deutsch　✓ = Modelltext-Aufgabe", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
