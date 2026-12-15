# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　TOETS EN ANTWOORDEN", "La Lucerna", "Pagina 8　La grande prova della settimana + tutte le risposte　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "De Supercoppa-finale is op dinsdag 22 december",
     "La finale di Supercoppa è martedì ___ dicembre. (A. 22 · B. 21)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "De finale wordt in San Siro gespeeld, in Milaan",
     "La finale si gioca a ___. (A. San Siro · B. Roma)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Lazio heeft 39 punten na 15 speeldagen",
     "La Lazio ha ___ punti dopo 15 giornate. (A. 39 · B. 34)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Lazio–Roma eindigt 2–1",
     "Lazio–Roma finisce ___. (A. 2–1 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Kerstmis is op vrijdag 25 december",
     "Natale è venerdì ___ dicembre. (A. 25 · B. 26)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "De Campioni van Sanremo 2027 zijn er 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Er zijn ongeveer 6.558 amendementen op de manovra",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Drie nieuwe films komen op 25 december uit",
     "Tre film nuovi escono il ___ dicembre. (A. 25 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "B", "Santo Stefano is op zaterdag 26 december",
     "Santo Stefano è... A. venerdì 25 dicembre · B. sabato 26 dicembre · C. domenica 27 dicembre", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Sanremo 2027 is van 16 tot 20 februari",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Panettone is onmisbaar voor 42,0%",
     "Il panettone è irrinunciabile per... A. il 42,0% · B. il 38,8% · C. il 53%", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "De slalom in Alta Badia is op maandag 21 december",
     "Lo slalom in notturna in Alta Badia è... A. martedì 22 dicembre · B. lunedì 21 dicembre · C. mercoledì 23 dicembre", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "De manovra moet uiterlijk op 31 december worden goedgekeurd",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 31 dicembre · C. il 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Meerkeuze", "B", "«Il governo propone» is nog geen wet",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "De meest gezochte sporter is Jannik Sinner",
     "Lo sportivo più cercato del 2026 è... A. Valentino Rossi · B. Jannik Sinner · C. Alex Vinatzer", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "De Serie A begint weer op zaterdag 2 januari",
     "La Serie A riprende... A. sabato 2 gennaio · B. sabato 26 dicembre · C. giovedì 7 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: martedì 22 dicembre guarda la finale di Supercoppa in televisione con suo fratello, tifoso della Lazio. Marco vive a Milano: martedì sera va a San Siro con sua madre. Venerdì 25 dicembre Giulia va al cinema a vedere «Salute!», Marco prepara il pandoro. Sabato 26 dicembre Giulia guarda la pallavolo, Marco va a trovare i nonni con gli avanzi del pranzo.", 16.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Giulia kijkt de finale op televisie",
     "Chi guarda la finale in televisione? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Marco gaat dinsdagavond naar San Siro",
     "Marco, martedì sera, va... A. a San Siro · B. al cinema · C. a scuola", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Santo Stefano is op zaterdag 26 december",
     "Santo Stefano è sabato... A. 26 dicembre · B. 25 dicembre · C. 27 dicembre", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "De beste titel is «Una settimana di Natale»",
     "Il titolo migliore è... A. «Una settimana di Natale» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Zinnen vormen", "Martedì è il 22 dicembre.", "De weekdag komt eerst",
     "martedì / è / il 22 dicembre → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.ex("B1", "Zinnen vormen", "La finale è martedì.", "Soggetto + verbo + giorno",
     "la finale / è / martedì → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.ex("B1", "Zinnen vormen", "A che ora è la finale?", "De vraag begint met «a che ora»",
     "a che ora / è / la finale / ? → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.ex("B1", "Zinnen vormen", "Il mercatino chiude a Bolzano.", "Soggetto + verbo + luogo",
     "il mercatino / chiude / a Bolzano → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Vind de fout", "Martedì", "22 december 2026 is een dinsdag, geen maandag",
     "«La finale è lunedì 22 dicembre.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.ex("A2", "Vind de fout", "La manovra", "«manovra» is vrouwelijk: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.ex("B1", "Vind de fout", "Venerdì", "Kerstmis is op vrijdag 25 december, niet zaterdag",
     "«Natale è sabato 25 dicembre.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.ex("B2", "Vind de fout", "39 punti", "Lazio heeft 39 punten, geen 34",
     "«La Lazio ha 34 punti.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Woorden koppelen",
            ["la finale secca", "la capolista", "gli avanzi", "il solstizio"],
            ["il giorno più corto dell'anno",
             "una sola partita decide il trofeo",
             "il cibo che resta dopo il pranzo di Natale",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ["finale secca = één wedstrijd (b)", "capolista = eerste in de stand (d)",
             "avanzi = eten dat overblijft (c)", "solstizio = de kortste dag (a)"],
            instr="Woorden koppelen")
f.head("G　DIALOGO ALLO STADIO", 22, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "biglietti = de plaatsen in het stadion",
     "— Cerco due ___ per Inter–Lazio. (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "alle 21 = het tijdstip van de wedstrijd",
     "— La partita comincia ___. (A. alle 21 · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "quanto costa? = de prijs",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "pagare con carta = met de kaart betalen",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "De finale is op 22 december in San Siro",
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
f.bridge(f"Schrijfopdracht (zonder één juist antwoord); de modeltekst ({NWORDS} woorden) staat hieronder.")
f.ex("B1", "Schrijven", "(open opdracht, modeltekst hieronder)", f"Modeltekst in kader H ({NWORDS} woorden)",
     "«Una sera a San Siro» Scrivi 80–100 parole: la finale, le due squadre, il tuo pronostico.", instr="Schrijven", size=15.5, gap=1)
f.para("Modeltekst: " + MODELO, 16, lh=1.3, split=False)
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
p.text(MX, 1382, "RISPOSTE — Alle antwoorden, pagina voor pagina", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Elk antwoord met een korte toelichting · ✓ = schrijfopdracht", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schrijven":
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
