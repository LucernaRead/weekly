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
f.ex("B1", "Mehrfachauswahl", "A", "Das Supercoppa-Finale: Dienstag, 22. Dezember",
     "La finale di Supercoppa è martedì ___ dicembre. (A. 22 · B. 21)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Das Finale ist in San Siro, Mailand",
     "La finale si gioca a ___. (A. San Siro · B. Roma)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Lazio hat nach 15 Spieltagen 39 Punkte",
     "La Lazio ha ___ punti dopo 15 giornate. (A. 39 · B. 34)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Lazio–Roma endet 2:1",
     "Lazio–Roma finisce ___. (A. 2–1 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Weihnachten ist Freitag, 25. Dezember",
     "Natale è venerdì ___ dicembre. (A. 25 · B. 26)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "Sanremo 2027 hat 25 Campioni",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Änderungsanträge zur manovra: etwa 6.558",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Drei neue Filme kommen am 25. Dezember",
     "Tre film nuovi escono il ___ dicembre. (A. 25 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Mehrfachauswahl", "B", "Stephanstag ist Samstag, 26. Dezember",
     "Santo Stefano è... A. venerdì 25 dicembre · B. sabato 26 dicembre · C. domenica 27 dicembre", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Sanremo 2027: vom 16. bis 20. Februar",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Panettone ist für 42,0 % unverzichtbar",
     "Il panettone è irrinunciabile per... A. il 42,0% · B. il 38,8% · C. il 53%", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "Nachtslalom Alta Badia: Montag, 21. Dezember",
     "Lo slalom in notturna in Alta Badia è... A. martedì 22 dicembre · B. lunedì 21 dicembre · C. mercoledì 23 dicembre", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "Die manovra muss bis 31. Dezember beschlossen sein",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 31 dicembre · C. il 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Mehrfachauswahl", "B", "«Il governo propone» ist noch kein Gesetz",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "Meistgesuchter Sportler: Jannik Sinner",
     "Lo sportivo più cercato del 2026 è... A. Valentino Rossi · B. Jannik Sinner · C. Alex Vinatzer", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Die Serie A geht Samstag, 2. Januar, weiter",
     "La Serie A riprende... A. sabato 2 gennaio · B. sabato 26 dicembre · C. giovedì 7 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: martedì 22 dicembre guarda la finale di Supercoppa in televisione con suo fratello, tifoso della Lazio. Marco vive a Milano: martedì sera va a San Siro con sua madre. Venerdì 25 dicembre Giulia va al cinema a vedere «Salute!», Marco prepara il pandoro. Sabato 26 dicembre Giulia guarda la pallavolo, Marco va a trovare i nonni con gli avanzi del pranzo.", 16.5, lh=1.3, split=False)
f.ex("A2", "Mehrfachauswahl", "B", "Giulia sieht das Finale im Fernsehen",
     "Chi guarda la finale in televisione? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Marco geht Dienstagabend nach San Siro",
     "Marco, martedì sera, va... A. a San Siro · B. al cinema · C. a scuola", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Stephanstag ist Samstag, 26. Dezember",
     "Santo Stefano è sabato... A. 26 dicembre · B. 25 dicembre · C. 27 dicembre", size=15.5, gap=1)
f.ex("A2", "Mehrfachauswahl", "A", "Beste Schlagzeile: «Una settimana di Natale»",
     "Il titolo migliore è... A. «Una settimana di Natale» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Sätze bilden", "Martedì è il 22 dicembre.", "Der Wochentag steht zuerst",
     "martedì / è / il 22 dicembre → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "La finale è martedì.", "Soggetto + verbo + giorno",
     "la finale / è / martedì → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "A che ora è la finale?", "Die Frage beginnt mit «a che ora»",
     "a che ora / è / la finale / ? → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "Il mercatino chiude a Bolzano.", "Soggetto + verbo + luogo",
     "il mercatino / chiude / a Bolzano → ___", instr="Sätze bilden", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Finde den Fehler", "Martedì", "Der 22. Dezember 2026 ist Dienstag, nicht Montag",
     "«La finale è lunedì 22 dicembre.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("A2", "Finde den Fehler", "La manovra", "«manovra» ist feminin: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("B1", "Finde den Fehler", "Venerdì", "Weihnachten: Freitag, 25. Dezember, nicht Samstag",
     "«Natale è sabato 25 dicembre.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("B2", "Finde den Fehler", "39 punti", "Lazio hat 39 Punkte, nicht 34",
     "«La Lazio ha 34 punti.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Wörter zuordnen",
            ["la finale secca", "la capolista", "gli avanzi", "il solstizio"],
            ["il giorno più corto dell'anno",
             "una sola partita decide il trofeo",
             "il cibo che resta dopo il pranzo di Natale",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ["finale secca = ein einziges Spiel (b)", "capolista = Tabellenführer (d)",
             "avanzi = das Essen, das übrig bleibt (c)", "solstizio = der kürzeste Tag (a)"],
            instr="Wörter zuordnen")
f.head("G　DIALOGO ALLO STADIO", 22, OLIVE, 5)
f.ex("B1", "Mehrfachauswahl", "A", "biglietti = die Plätze im Stadion",
     "— Cerco due ___ per Inter–Lazio. (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "alle 21 = die Uhrzeit des Spiels",
     "— La partita comincia ___. (A. alle 21 · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "B", "quanto costa? = Wie viel kostet es?",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "pagare con carta = mit Karte zahlen",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Mehrfachauswahl", "A", "Das Finale ist am 22. Dezember in San Siro",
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
f.bridge(f"Schreibaufgabe (ohne eine einzige richtige Antwort); der Mustertext ({NWORDS} Wörter) steht unten.")
f.ex("B1", "Schreiben", "(offene Aufgabe, Mustertext unten)", f"Mustertext in Kasten H ({NWORDS} Wörter)",
     "«Una sera a San Siro» Scrivi 80–100 parole: la finale, le due squadre, il tuo pronostico.", instr="Schreiben", size=15.5, gap=1)
f.para("Mustertext: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Scrivere e leggere una lettera: la scrittura è l'ultimo esercizio della settimana.",
            "Foto: Johannes Vermeer — Wikimedia Commons, dominio pubblico")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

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
