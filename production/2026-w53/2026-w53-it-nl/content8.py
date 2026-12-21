# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　ANTWOORDEN", "La Lucerna", "Pagina 8　Oefeningen en alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "Oud en nieuw op het plein is op donderdag 31 december",
     "Il Capodanno in piazza è giovedì ___ dicembre. (A. 31 · B. 30)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "De Rai zendt uit vanuit Palermo",
     "La Rai trasmette da ___. (A. Palermo · B. Alghero)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "In Milaan zijn er 20.000 plaatsen",
     "A Milano i posti in piazza sono ___. (A. 20.000 · B. 2.000)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "De afdaling in Bormio is op 28 december",
     "La discesa libera di Bormio è il ___ dicembre. (A. 28 · B. 29)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Nieuwjaar is op vrijdag 1 januari",
     "Capodanno è venerdì ___ gennaio. (A. 1 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "Er zijn 25 Campioni in Sanremo 2027",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Het klassieke cenone kost 57,78 euro",
     "Il cenone classico costa ___ euro. (A. 57,78 · B. 33,27)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Drie nieuwe films komen uit op 1 januari",
     "Tre film nuovi escono il ___ gennaio. (A. 1 · B. 31)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "B", "Driekoningen is op woensdag 6 januari",
     "L'Epifania è... A. venerdì 1 gennaio · B. mercoledì 6 gennaio · C. sabato 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Sanremo 2027 is van 16 tot en met 20 februari",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "91% van de feestdagvertrekkers blijft in Italië",
     "Di chi parte per tutte le feste, resta in Italia... A. il 91% · B. il 33,5% · C. il 27,3%", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "De Coppa Italia-kwartfinales zijn op 29 en 30 december",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "De manovra moet uiterlijk op 31 december worden goedgekeurd",
     "La manovra deve essere approvata entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=15.5, gap=1)
f.ex("B2", "Meerkeuze", "B", "«Il governo propone» is nog geen wet",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "Het Fenice-concert op 1 januari is om 11.15 uur",
     "Il concerto della Fenice del 1 gennaio è... A. alle 16 · B. alle 11.15 · C. alle 20", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "De Serie A gaat op zaterdag 2 januari weer verder",
     "La Serie A riprende... A. sabato 2 gennaio · B. giovedì 31 dicembre · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Palermo: giovedì 31 dicembre va in piazza Ruggero Settimo per lo spettacolo Rai con sua sorella. Marco vive a Milano: giovedì sera resta a casa per il cenone con i genitori, lenticchie e cotechino. Venerdì 1 gennaio Giulia guarda il concerto della Fenice in televisione, Marco va al cinema a vedere «Angry Birds 3». Sabato 2 gennaio Giulia guarda Cagliari–Genoa, Marco prepara la calza per la Befana.", 16.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Giulia gaat naar het plein in Palermo",
     "Chi va in piazza la notte di Capodanno? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Marco blijft donderdagavond thuis voor het cenone",
     "Marco, giovedì sera, resta... A. a casa per il cenone · B. in piazza a Palermo · C. al cinema", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "De Befana is op 6 januari",
     "La Befana è mercoledì... A. 6 gennaio · B. 1 gennaio · C. 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "De beste titel is «Una settimana di Capodanno»",
     "Il titolo migliore è... A. «Una settimana di Capodanno» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Maak zinnen", "Giovedì è il 31 dicembre.", "De weekdag komt eerst",
     "giovedì / è / il 31 dicembre → ___", instr="Maak zinnen", size=15.5, gap=1)
f.ex("B1", "Maak zinnen", "Il concerto è giovedì.", "Onderwerp + werkwoord + dag",
     "il concerto / è / giovedì → ___", instr="Maak zinnen", size=15.5, gap=1)
f.ex("B1", "Maak zinnen", "A che ora è il brindisi?", "De vraag begint met «a che ora»",
     "a che ora / è / il brindisi / ? → ___", instr="Maak zinnen", size=15.5, gap=1)
f.ex("B1", "Maak zinnen", "La Serie A riprende sabato.", "Onderwerp + werkwoord + dag",
     "la Serie A / riprende / sabato → ___", instr="Maak zinnen", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Vind de fout", "Giovedì", "31 december 2026 is een donderdag, geen vrijdag",
     "«Capodanno è venerdì 31 dicembre.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.ex("A2", "Vind de fout", "La manovra", "«manovra» is vrouwelijk: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.ex("B1", "Vind de fout", "2 gennaio", "De Serie A gaat op 2 januari verder, niet op 31 december",
     "«La Serie A riprende il 31 dicembre.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.ex("B2", "Vind de fout", "25", "Er zijn 25 Campioni in Sanremo, geen 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Koppel de woorden",
            ["il brindisi", "il cenone", "il ponte", "l'esercizio provvisorio"],
            ["twee verlofdagen, zes dagen thuis",
             "om middernacht hef je het glas",
             "de staat geeft per maand een twaalfde uit",
             "het grote diner op 31 december"],
            ["b", "d", "a", "c"],
            ["brindisi = glas om middernacht (b)", "cenone = diner op 31 december (d)",
             "ponte = verlof tussen twee feesten (a)", "esercizio provvisorio = een twaalfde (c)"],
            instr="Koppel de woorden")
f.head("G　DIALOGO IN PIAZZA", 22, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "prenotazione = de gereserveerde plaats",
     "— Per Milano serve la ___ gratuita. (A. prenotazione · B. lenticchia)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "a mezzanotte = het uur van de toast",
     "— Il brindisi è ___. (A. a mezzanotte · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "quanto costa? = de prijs",
     "— Quanto ___ il cenone classico? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "pagare con carta = met de kaart betalen",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Het feest op het plein is op 31 december",
     "— La festa in piazza è il ___ dicembre. (A. 31 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Giovedì 31 dicembre festeggio il Capodanno in piazza con i miei amici. "
          "La sera comincia con il cenone a casa di mia sorella: lenticchie, cotechino e un dolce. "
          "Alle undici andiamo in piazza per il concerto: c'è tanta gente e la musica è bellissima. "
          "A mezzanotte facciamo il conto alla rovescia e brindiamo con lo spumante: «Buon anno!» "
          "Il mio proposito per il 2027 è semplice: leggere un libro in italiano ogni mese. "
          "Il primo gennaio dormo fino a tardi e guardo il concerto della Fenice in televisione.")
NWORDS = len(MODELO.split())
f.bridge(f"Schrijfopdracht (geen één juist antwoord); de modeltekst ({NWORDS} woorden) staat hieronder.")
f.ex("B1", "Schrijven", "(open opdracht, modeltekst hieronder)", f"Modeltekst in kader H ({NWORDS} woorden)",
     "«La mia notte di Capodanno» Scrivi 80–100 parole: la cena, la piazza, il tuo proposito.", instr="Schrijf", size=15.5, gap=1)
f.para("Modeltekst: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Een brief schrijven en lezen: schrijven is de laatste oefening van de week.",
            "Foto: Johannes Vermeer — Wikimedia Commons, publiek domein")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　ANTWOORDEN — pagina voor pagina", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Elk antwoord met een korte uitleg · ✓ = schrijfopdracht", 19.5, "sans", False, GREY, anchor="end")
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
