# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　Test e soluzioni", "De Lucerna", "Pagina 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "Testo a buchi", "B", "Casa di Vetro chiude il 24 dicembre",
     "Het Glazen Huis sluit op donderdag ___ december. (A. 23 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "A", "Top 2000 inizia il 25 dic. a mezzanotte",
     "De Top 2000 begint op vrijdag ___ december om 00:00 uur. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "A", "Giorno più corto: lunedì 21 dicembre",
     "De kortste dag is op maandag ___ december. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "B", "Jolene sale dal 98° al 10°",
     "«Jolene» steeg van plek 98 naar plek ___. (A. 1 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "B", "PSV in testa con 38 punti dopo 16 giornate",
     "PSV staat bovenaan met ___ punten. (A. 35 · B. 38)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "B", "Il Senato ha votato martedì 15 dicembre",
     "De Eerste Kamer stemde op dinsdag ___ december. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "A", "NK di pattinaggio inizia domenica 27 dicembre",
     "Het NK schaatsen begint op zondag ___ december. (A. 27 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "A", "Mondiali di freccette finiscono il 3 gennaio",
     "Het WK darts eindigt op ___ januari. (A. 3 · B. 11)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Scelta unica", "B", "Classifica completa uscita lunedì 14 dicembre",
     "De hele Top 2000-lijst werd bekend op... A. maandag 7 december · B. maandag 14 december · C. donderdag 24 december", size=13.8, gap=0)
f.ex("A2", "Scelta unica", "B", "Festival delle luci: 19 opere di luce",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=13.8, gap=0)
f.ex("A2", "Scelta unica", "B", "Biglietto serale Efteling: 33 euro",
     "Het avondticket voor de Winter Efteling kost... A. 10 euro · B. 33 euro · C. 56 euro", size=13.8, gap=0)
f.ex("B1", "Scelta unica", "A", "Il Groningen ha battuto il Feyenoord 6–5",
     "FC Groningen won van Feyenoord met... A. 6–5 · B. 5–6 · C. 6–6", size=13.8, gap=0)
f.ex("B1", "Scelta unica", "B", "Finale dei Mondiali di freccette il 3 gennaio",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=13.8, gap=0)
f.ex("B1", "Scelta unica", "B", "Al n. 2000 c'è Touch Me",
     "Nummer 2000 van de lijst is... A. «Jolene» · B. «Touch Me» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "Scelta unica", "B", "Solo i fuochi F1 sono ancora permessi",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("B2", "Scelta unica", "B", "Divieto di fuochi dal 1° agosto",
     "Het vuurwerkverbod geldt sinds... A. 1 juli · B. 1 augustus · C. 1 december", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Amsterdam. Op maandag 21 december is het de kortste dag: om 16:29 uur gaat de zon onder. Op donderdag 24 december kijkt zij om 23:00 uur naar de Openingsshow van de Top 2000. Op vrijdag 25 december eet zij met haar familie: zij gaan gourmetten. Haar nummer één is Bohemian Rhapsody.", 15, lh=1.3, split=False)
f.ex("A2", "Scelta unica", "B", "Lisa abita ad Amsterdam",
     "Waar woont Lisa? A. in Maastricht · B. in Amsterdam · C. in Arnhem", size=13.8, gap=0)
f.ex("A2", "Scelta unica", "B", "Guarda l'Openingsshow il 24 dicembre",
     "Wat doet Lisa op donderdag 24 december? A. Zij gaat gourmetten · B. Zij kijkt naar de Openingsshow · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "Scelta unica", "C", "Gourmetten in famiglia il 25 dicembre",
     "Wanneer gaat Lisa gourmetten? A. op 21 december · B. op 24 december · C. op 25 december", size=13.8, gap=0)
f.ex("B1", "Scelta unica", "B", "Tramonto alle 16:29 il 21 dicembre",
     "Hoe laat gaat de zon onder op 21 december? A. om 08:48 uur · B. om 16:29 uur · C. om 21:50 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Formare frasi", "Nederland luistert de kerst door.", "Soggetto + verbo + complemento oggetto",
     "nederland / luistert / de kerst door → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formare frasi", "Wij gaan vrijdag gourmetten.", "Soggetto + verbo + tempo + infinito",
     "wij / gaan / vrijdag / gourmetten → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formare frasi", "Ik kijk zondag naar het schaatsen.", "Soggetto + verbo + tempo + complemento oggetto",
     "ik / kijk / zondag / naar het schaatsen → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formare frasi", "Lisa luistert vrijdag naar de Top 2000.", "Soggetto + verbo + tempo + complemento oggetto",
     "lisa / luistert / vrijdag / naar de top 2000 → ___", instr="Forma la frase", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Traduzione", "I Paesi Bassi passano il Natale ascoltando la radio.", "Vedi l'articolo di pagina 1",
     "Nederland luistert de kerst door. → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B1", "Traduzione", "Il PSV è in testa con 38 punti.", "Frase di pagina 4",
     "PSV staat bovenaan met 38 punten. → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B1", "Traduzione", "De Top 2000 begint op vrijdag 25 december om middernacht.", "Attenzione a om middernacht (a mezzanotte)",
     "La Top 2000 inizia venerdì 25 dicembre a mezzanotte. → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B2", "Traduzione", "Sterretjes mogen nog wel, maar vuurpijlen zijn verboden.", "mogen (è permesso) contro verboden (vietato)",
     "Le stelline scintillanti sono ancora permesse, ma i razzi pirotecnici sono vietati. → ___", instr="Traduci", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Abbinare le parole",
            ["gourmetten", "de kerststol", "het Glazen Huis", "sterretjes"],
            ["brood met vruchten en amandelspijs",
             "klein F1-vuurwerk dat vonken geeft",
             "aan tafel je eigen pannetje bakken",
             "de glazen radiostudio van Serious Request"],
            ["c", "a", "d", "b"],
            ["gourmetten = grigliare a tavola c", "kerststol = pane natalizio a", "Glazen Huis = Casa di Vetro d", "sterretjes = stelline scintillanti b"],
            instr="Abbina le coppie")
f.head("G　DIALOOG IN HET GLAZEN HUIS", 21, OLIVE, 5)
f.ex("B1", "Testo a buchi", "B", "Casa di Vetro ad Arnhem quest'anno",
     "— Waar staat het Glazen Huis dit jaar? (A. in Amsterdam · B. in Arnhem)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "A", "I dj sono Barend, Wijnand e Nellie",
     "— Wie zijn de dj's? (A. Barend, Wijnand en Nellie · B. Tim en Ruud)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "B", "Serious Request finisce il 24 dicembre",
     "— Wanneer eindigt Serious Request? (A. op 18 december · B. op 24 december)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "B", "Fondi alla Nederlandse Brandwonden Stichting",
     "— Voor wie is het geld? (A. voor de Top 2000 · B. voor de Brandwonden Stichting)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "B", "Radio 24 ore al giorno",
     "— Hoe lang maken de dj's radio per dag? (A. 12 uur per dag · B. 24 uur per dag)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 21 december is de kortste dag: om half vijf is het al donker. "
          "Ik ga met vrienden naar een korte film in de bioscoop. "
          "Donderdagavond kijk ik naar de Openingsshow van de Top 2000 op NPO 1. "
          "Om middernacht hoor ik het eerste liedje: Touch Me van The Doors. "
          "Vrijdag eet ik met mijn familie: wij gaan gourmetten en er is kerststol. "
          "Mijn nummer één is Bohemian Rhapsody, maar Jolene vind ik ook mooi. "
          "Zondag kijk ik naar het schaatsen in Thialf. "
          "Wat een week vol muziek, licht en lekker eten!")
NWORDS = len(MODELO.split())
f.bridge("Compito di scrittura (nessuna risposta unica); testo modello qui sotto.")
f.ex("B1", "Scrittura", "(compito aperto, testo modello qui sotto)", f"Vedi il testo modello nella sezione H di questa pagina ({NWORDS} parole)",
     "«Mijn kerstweek met radio en gourmetten» Schrijf 80–100 woorden: wat doe jij deze week, luister jij naar de Top 2000, en wat eet jij met Kerstmis?", instr="Scrivi", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
if f.ci == 3 and f.y + 16 + 200 + 78 <= 1252:
    _px = COLX[f.ci]
    _py = f.y + 16
    image(p, "pen.jpg", _px, _py, CW, 200)
    _cy = caption(p, _px, _py + 200, CW, "Een vulpen op een schrift. Schrijf je opstel eerst met de hand — dan in het net.",
                  "Foto: Aaron Burden / Unsplash — CC0")
    print("P8 photo placed at", _px, _py, "ends", _cy)
else:
    print("!! P8 photo NOT placed: flow ended col", f.ci, "y", round(f.y, 1))

# ================= ANTWOORDEN =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ANTWOORDEN　Soluzioni: ordinate per pagina, cerca il numero", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Una breve nota per ogni risposta　✓ segna il compito con testo modello", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Scrittura":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
