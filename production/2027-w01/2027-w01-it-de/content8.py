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
f.ex("B1", "Multiple Choice", "A", "Epifania ist am Mittwoch, 6. Januar",
     "L'Epifania è mercoledì ___ gennaio. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Nationales Befana-Fest in Urbania",
     "La Festa Nazionale della Befana è a ___. (A. Urbania · B. Milano)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Erster Lotteria-Preis: 5 Millionen",
     "Il primo premio della Lotteria è di ___ milioni. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Der Schlussverkauf beginnt am 5. Januar",
     "I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Schule beginnt wieder am Donnerstag, 7. Januar",
     "Si torna a scuola giovedì ___ gennaio. (A. 7 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "B", "Die Campioni von Sanremo 2027 sind 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Ein Los der Lotteria kostet 5 Euro",
     "Un biglietto della Lotteria costa ___ euro. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "«Cambiare l'acqua ai fiori» startet am 5. Januar",
     "«Cambiare l'acqua ai fiori» esce il ___ gennaio. (A. 5 · B. 13)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Multiple Choice", "B", "Epifania ist am Mittwoch, 6. Januar",
     "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "Sanremo 2027 läuft vom 16. bis 20. Februar",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 gennaio · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "Vorheriger Preis: niedrigster der letzten 30 Tage",
     "Il prezzo «prima» ai saldi è... A. il più basso degli ultimi 30 giorni · B. il più alto · C. inventato", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "B", "Juventus–Torino ist am 6. Januar um 12.30 Uhr",
     "Il derby Juventus–Torino è... A. il 5 gennaio · B. il 6 gennaio · C. il 10 gennaio", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "B", "Die Abfahrt im Val di Fassa ist am Samstag, 9. Januar",
     "La discesa libera femminile in Val di Fassa è... A. domenica 10 gennaio · B. sabato 9 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Multiple Choice", "B", "«Il governo propone» ist noch kein Gesetz",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "B", "De Martino moderiert Sanremo zum ersten Mal",
     "Stefano De Martino conduce Sanremo... A. da dieci anni · B. per la prima volta · C. mai", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Inter–Juventus ist am Sonntag, 10. Januar",
     "Inter–Juventus si gioca... A. domenica 10 gennaio · B. sabato 9 gennaio · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Urbania: martedì 5 gennaio va in piazza per la Festa della Befana e guarda la vecchina che scende dalla torre. Marco vive a Milano: mercoledì 6 gennaio guarda il Corteo dei Re Magi con i genitori. Giovedì 7 gennaio Giulia torna a scuola, Marco comincia a studiare per un esame all'università. Domenica 10 gennaio i due guardano Inter–Juventus in televisione.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple Choice", "B", "Giulia sieht die Befana vom Turm herabkommen",
     "Chi guarda la Befana che scende dalla torre? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "Marco sieht den Corteo dei Re Magi in Mailand",
     "Marco, mercoledì 6 gennaio, guarda... A. il Corteo dei Re Magi · B. la regata a Venezia · C. un film", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "Die Befana ist am 6. Januar",
     "La Befana è mercoledì... A. 6 gennaio · B. 5 gennaio · C. 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "Der beste Titel ist «Una settimana di Epifania»",
     "Il titolo migliore è... A. «Una settimana di Epifania» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Sätze ordnen", "Mercoledì è il 6 gennaio.", "Der Wochentag kommt zuerst",
     "mercoledì / è / il 6 gennaio → ___", instr="Ordne", size=15.5, gap=1)
f.ex("B1", "Sätze ordnen", "Il corteo è mercoledì.", "Subjekt + Verb + Tag",
     "il corteo / è / mercoledì → ___", instr="Ordne", size=15.5, gap=1)
f.ex("B1", "Sätze ordnen", "A che ora è l'estrazione?", "Die Frage beginnt mit «a che ora»",
     "a che ora / è / l'estrazione / ? → ___", instr="Ordne", size=15.5, gap=1)
f.ex("B1", "Sätze ordnen", "I saldi cominciano martedì.", "Subjekt + Verb + Tag",
     "i saldi / cominciano / martedì → ___", instr="Ordne", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Fehler finden", "Mercoledì", "Der 6. Januar 2027 ist Mittwoch, nicht Donnerstag",
     "«L'Epifania è giovedì 6 gennaio.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("A2", "Fehler finden", "5 gennaio", "Der Schlussverkauf beginnt am 5. Januar, nicht am 6.",
     "«I saldi cominciano il 6 gennaio.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("B1", "Fehler finden", "7 gennaio", "Schule beginnt am 7. Januar, nicht am 6.",
     "«Si torna a scuola il 6 gennaio.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.ex("B2", "Fehler finden", "25", "Die Campioni von Sanremo sind 25, nicht 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Korrigiere", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Wörter zuordnen",
            ["la calza", "il cartellino", "il derby", "l'imponibile"],
            ["das Spiel zwischen zwei Teams derselben Stadt",
             "der Strumpf mit den Süßigkeiten der Befana",
             "die Basis, auf der die Steuer berechnet wird",
             "das kleine Schild mit dem Preis"],
            ["b", "d", "a", "c"],
            ["calza = Süßigkeiten der Befana (b)", "cartellino = Preisschild (d)",
             "derby = dieselbe Stadt (a)", "imponibile = Bemessungsgrundlage (c)"],
            instr="Ordne zu")
f.head("G　DIALOGO AI SALDI", 22, OLIVE, 5)
f.ex("B1", "Multiple Choice", "A", "taglia = die Größe des Kleidungsstücks",
     "— Scusi, avete la ___ M di questo cappotto? (A. taglia · B. calza)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "sconto = die Preissenkung",
     "— Che ___ c'è su questo capo? (A. sconto · B. derby)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "B", "quanto costa? = der Preis",
     "— Quanto ___ questo cappotto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "pagare con carta = mit Karte zahlen",
     "— Pago con ___. (A. carta · B. carbone)", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Der Schlussverkauf beginnt am 5. Januar",
     "— I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. "
          "La mattina trovo la calza con i dolci vicino alla finestra: cioccolato, caramelle e un pezzo di carbone di zucchero. "
          "Poi vado in centro con la mia famiglia per guardare il corteo dei Re Magi: ci sono costumi belli e tanta gente. "
          "Il pomeriggio andiamo al cinema a vedere un film nuovo. "
          "La sera guardiamo la Lotteria Italia in televisione, ma il nostro biglietto non vince. "
          "Giovedì si torna a scuola: le feste sono finite, ma gennaio è appena cominciato.")
NWORDS = len(MODELO.split())
f.bridge(f"Schreibaufgabe (keine einzige richtige Antwort); der Mustertext ({NWORDS} Wörter) steht unten.")
f.ex("B1", "Schreiben", "(offene Aufgabe, Mustertext unten)", f"Mustertext in Kasten H ({NWORDS} Wörter)",
     "«La mia Epifania» Scrivi 80–100 parole: la calza, la piazza, la sera.", instr="Schreib", size=15.5, gap=1)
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
