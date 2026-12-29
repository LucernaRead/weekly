# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　TOETS EN ANTWOORDEN", "La Lucerna", "Pagina 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "Epifania is op woensdag 6 januari",
     "L'Epifania è mercoledì ___ gennaio. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Nationaal Befana-feest in Urbania",
     "La Festa Nazionale della Befana è a ___. (A. Urbania · B. Milano)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Eerste Lotteria-prijs: 5 miljoen",
     "Il primo premio della Lotteria è di ___ milioni. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "De uitverkoop begint op 5 januari",
     "I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "School begint weer op donderdag 7 januari",
     "Si torna a scuola giovedì ___ gennaio. (A. 7 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "De Campioni van Sanremo 2027 zijn er 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Een Lotteria-lot kost 5 euro",
     "Un biglietto della Lotteria costa ___ euro. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "«Cambiare l'acqua ai fiori» komt uit op 5 januari",
     "«Cambiare l'acqua ai fiori» esce il ___ gennaio. (A. 5 · B. 13)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "B", "Epifania is op woensdag 6 januari",
     "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Sanremo 2027 loopt van 16 tot 20 februari",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 gennaio · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Vorige prijs: laagste van de laatste 30 dagen",
     "Il prezzo «prima» ai saldi è... A. il più basso degli ultimi 30 giorni · B. il più alto · C. inventato", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "Juventus–Torino is op 6 januari om 12.30 uur",
     "Il derby Juventus–Torino è... A. il 5 gennaio · B. il 6 gennaio · C. il 10 gennaio", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "De afdaling in Val di Fassa is op zaterdag 9 januari",
     "La discesa libera femminile in Val di Fassa è... A. domenica 10 gennaio · B. sabato 9 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Meerkeuze", "B", "«Il governo propone» is nog geen wet",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "De Martino presenteert Sanremo voor het eerst",
     "Stefano De Martino conduce Sanremo... A. da dieci anni · B. per la prima volta · C. mai", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Inter–Juventus is op zondag 10 januari",
     "Inter–Juventus si gioca... A. domenica 10 gennaio · B. sabato 9 gennaio · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Urbania: martedì 5 gennaio va in piazza per la Festa della Befana e guarda la vecchina che scende dalla torre. Marco vive a Milano: mercoledì 6 gennaio guarda il Corteo dei Re Magi con i genitori. Giovedì 7 gennaio Giulia torna a scuola, Marco comincia a studiare per un esame all'università. Domenica 10 gennaio i due guardano Inter–Juventus in televisione.", 16.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Giulia ziet de Befana van de toren afdalen",
     "Chi guarda la Befana che scende dalla torre? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Marco ziet de Corteo dei Re Magi in Milaan",
     "Marco, mercoledì 6 gennaio, guarda... A. il Corteo dei Re Magi · B. la regata a Venezia · C. un film", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "De Befana is op 6 januari",
     "La Befana è mercoledì... A. 6 gennaio · B. 5 gennaio · C. 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "De beste titel is «Una settimana di Epifania»",
     "Il titolo migliore è... A. «Una settimana di Epifania» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Zinnen ordenen", "Mercoledì è il 6 gennaio.", "De weekdag komt eerst",
     "mercoledì / è / il 6 gennaio → ___", instr="Orden", size=15.5, gap=1)
f.ex("B1", "Zinnen ordenen", "Il corteo è mercoledì.", "Onderwerp + werkwoord + dag",
     "il corteo / è / mercoledì → ___", instr="Orden", size=15.5, gap=1)
f.ex("B1", "Zinnen ordenen", "A che ora è l'estrazione?", "De vraag begint met «a che ora»",
     "a che ora / è / l'estrazione / ? → ___", instr="Orden", size=15.5, gap=1)
f.ex("B1", "Zinnen ordenen", "I saldi cominciano martedì.", "Onderwerp + werkwoord + dag",
     "i saldi / cominciano / martedì → ___", instr="Orden", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Fout vinden", "Mercoledì", "6 januari 2027 is woensdag, niet donderdag",
     "«L'Epifania è giovedì 6 gennaio.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.ex("A2", "Fout vinden", "5 gennaio", "De uitverkoop begint op 5 januari, niet op de 6e",
     "«I saldi cominciano il 6 gennaio.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.ex("B1", "Fout vinden", "7 gennaio", "School begint op 7 januari, niet op de 6e",
     "«Si torna a scuola il 6 gennaio.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.ex("B2", "Fout vinden", "25", "De Campioni van Sanremo zijn er 25, niet 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Verbeter", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Woorden koppelen",
            ["la calza", "il cartellino", "il derby", "l'imponibile"],
            ["de wedstrijd tussen twee teams uit dezelfde stad",
             "de kous met het snoep van de Befana",
             "de basis waarop de belasting wordt berekend",
             "het kleine kaartje met de prijs"],
            ["b", "d", "a", "c"],
            ["calza = snoep van de Befana (b)", "cartellino = prijskaartje (d)",
             "derby = dezelfde stad (a)", "imponibile = heffingsgrondslag (c)"],
            instr="Koppel")
f.head("G　DIALOGO AI SALDI", 22, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "taglia = de maat van het kledingstuk",
     "— Scusi, avete la ___ M di questo cappotto? (A. taglia · B. calza)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "sconto = de prijsverlaging",
     "— Che ___ c'è su questo capo? (A. sconto · B. derby)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "B", "quanto costa? = de prijs",
     "— Quanto ___ questo cappotto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "pagare con carta = met kaart betalen",
     "— Pago con ___. (A. carta · B. carbone)", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "De uitverkoop begint op 5 januari",
     "— I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. "
          "La mattina trovo la calza con i dolci vicino alla finestra: cioccolato, caramelle e un pezzo di carbone di zucchero. "
          "Poi vado in centro con la mia famiglia per guardare il corteo dei Re Magi: ci sono costumi belli e tanta gente. "
          "Il pomeriggio andiamo al cinema a vedere un film nuovo. "
          "La sera guardiamo la Lotteria Italia in televisione, ma il nostro biglietto non vince. "
          "Giovedì si torna a scuola: le feste sono finite, ma gennaio è appena cominciato.")
NWORDS = len(MODELO.split())
f.bridge(f"Schrijfopdracht (geen enkel juist antwoord); de voorbeeldtekst ({NWORDS} woorden) staat hieronder.")
f.ex("B1", "Schrijven", "(open opdracht, voorbeeldtekst hieronder)", f"Voorbeeldtekst in kader H ({NWORDS} woorden)",
     "«La mia Epifania» Scrivi 80–100 parole: la calza, la piazza, la sera.", instr="Schrijf", size=15.5, gap=1)
f.para("Voorbeeldtekst: " + MODELO, 16, lh=1.3, split=False)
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
p.text(MX, 1382, "RISPOSTE　ANTWOORDEN — pagina voor pagina, zoek op nummer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Elk antwoord met korte uitleg · ✓ = schrijfopdracht", 19.5, "sans", False, GREY, anchor="end")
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
