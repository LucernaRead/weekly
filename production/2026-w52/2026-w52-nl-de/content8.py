# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　Übungen und Antworten", "De Lucerna", "Seite 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "Cloze-Auswahl", "B", "Glashaus schließt am 24. Dez.",
     "Het Glazen Huis sluit op donderdag ___ december. (A. 23 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Cloze-Auswahl", "A", "Top 2000 startet 25. Dez., 0:00 Uhr",
     "De Top 2000 begint op vrijdag ___ december om 00:00 uur. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Cloze-Auswahl", "A", "Kürzester Tag: Montag, 21. Dez.",
     "De kortste dag is op maandag ___ december. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Cloze-Auswahl", "B", "Jolene von 98 auf 10",
     "«Jolene» steeg van plek 98 naar plek ___. (A. 1 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Cloze-Auswahl", "B", "PSV führt nach 16 Spieltagen mit 38 Punkten",
     "PSV staat bovenaan met ___ punten. (A. 35 · B. 38)", size=13.8, gap=0)
f.ex("B1", "Cloze-Auswahl", "B", "Erste Kammer stimmt Dienstag, 15. Dez., ab",
     "De Eerste Kamer stemde op dinsdag ___ december. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Cloze-Auswahl", "A", "NK Eisschnelllauf ab Sonntag, 27. Dez.",
     "Het NK schaatsen begint op zondag ___ december. (A. 27 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Cloze-Auswahl", "A", "Darts-WM endet am 3. Januar",
     "Het WK darts eindigt op ___ januari. (A. 3 · B. 11)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Mehrfachauswahl", "B", "Gesamtliste: Montag, 14. Dez.",
     "De hele Top 2000-lijst werd bekend op... A. maandag 7 december · B. maandag 14 december · C. donderdag 24 december", size=13.8, gap=0)
f.ex("A2", "Mehrfachauswahl", "B", "Lichtfestival: 19 Lichtkunstwerke",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=13.8, gap=0)
f.ex("A2", "Mehrfachauswahl", "B", "Efteling-Abendticket: 33 Euro",
     "Het avondticket voor de Winter Efteling kost... A. 10 euro · B. 33 euro · C. 56 euro", size=13.8, gap=0)
f.ex("B1", "Mehrfachauswahl", "A", "Groningen schlägt Feyenoord 6–5",
     "FC Groningen won van Feyenoord met... A. 6–5 · B. 5–6 · C. 6–6", size=13.8, gap=0)
f.ex("B1", "Mehrfachauswahl", "B", "Darts-WM-Finale am 3. Januar",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=13.8, gap=0)
f.ex("B1", "Mehrfachauswahl", "B", "Platz 2000 ist Touch Me",
     "Nummer 2000 van de lijst is... A. «Jolene» · B. «Touch Me» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "Mehrfachauswahl", "B", "Nur F1-Feuerwerk ist noch erlaubt",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("B2", "Mehrfachauswahl", "B", "Feuerwerksverbot seit 1. August",
     "Het vuurwerkverbod geldt sinds... A. 1 juli · B. 1 augustus · C. 1 december", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Amsterdam. Op maandag 21 december is het de kortste dag: om 16:29 uur gaat de zon onder. Op donderdag 24 december kijkt zij om 23:00 uur naar de Openingsshow van de Top 2000. Op vrijdag 25 december eet zij met haar familie: zij gaan gourmetten. Haar nummer één is Bohemian Rhapsody.", 15, lh=1.3, split=False)
f.ex("A2", "Mehrfachauswahl", "B", "Lisa wohnt in Amsterdam",
     "Waar woont Lisa? A. in Maastricht · B. in Amsterdam · C. in Arnhem", size=13.8, gap=0)
f.ex("A2", "Mehrfachauswahl", "B", "Sie sieht am 24. Dez. die Openingsshow",
     "Wat doet Lisa op donderdag 24 december? A. Zij gaat gourmetten · B. Zij kijkt naar de Openingsshow · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "Mehrfachauswahl", "C", "Am 25. Dez. gibt es bei ihr Gourmetten mit der Familie",
     "Wanneer gaat Lisa gourmetten? A. op 21 december · B. op 24 december · C. op 25 december", size=13.8, gap=0)
f.ex("B1", "Mehrfachauswahl", "B", "21. Dez.: Sonnenuntergang 16:29 Uhr",
     "Hoe laat gaat de zon onder op 21 december? A. om 08:48 uur · B. om 16:29 uur · C. om 21:50 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Sätze bilden", "Nederland luistert de kerst door.", "Subjekt + Verb + Objekt",
     "nederland / luistert / de kerst door → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Wij gaan vrijdag gourmetten.", "Subjekt + Verb + Zeit + Infinitiv",
     "wij / gaan / vrijdag / gourmetten → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Ik kijk zondag naar het schaatsen.", "Subjekt + Verb + Zeit + Objekt",
     "ik / kijk / zondag / naar het schaatsen → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Lisa luistert vrijdag naar de Top 2000.", "Subjekt + Verb + Zeit + Objekt",
     "lisa / luistert / vrijdag / naar de top 2000 → ___", instr="Sätze bilden", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Übersetzen", "Die Niederlande hören zu Weihnachten Radio.", "Vergleiche den Artikel auf Seite 1",
     "Nederland luistert de kerst door. → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "PSV führt mit 38 Punkten.", "Satz von Seite 4",
     "PSV staat bovenaan met 38 punten. → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "De Top 2000 begint op vrijdag 25 december om middernacht.", "Achte auf om middernacht",
     "Die Top 2000 beginnt am Freitag, 25. Dezember, um Mitternacht. → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B2", "Übersetzen", "Sterretjes mogen nog wel, maar vuurpijlen zijn verboden.", "mogen / verboden im Gegensatz",
     "Wunderkerzen dürfen noch, aber Raketen sind verboten. → ___", instr="Übersetzen", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Wörter zuordnen",
            ["gourmetten", "de kerststol", "het Glazen Huis", "sterretjes"],
            ["brood met vruchten en amandelspijs",
             "klein F1-vuurwerk dat vonken geeft",
             "aan tafel je eigen pannetje bakken",
             "de glazen radiostudio van Serious Request"],
            ["c", "a", "d", "b"],
            ["gourmetten=Pfännchen am Tisch c", "kerststol=Weihnachtsbrot a", "Glazen Huis=Glashaus d", "sterretjes=Wunderkerzen b"],
            instr="Wörter zuordnen")
f.head("G　DIALOOG IN HET GLAZEN HUIS", 21, OLIVE, 5)
f.ex("B1", "Cloze-Auswahl", "B", "Glashaus steht dieses Jahr in Arnhem",
     "— Waar staat het Glazen Huis dit jaar? (A. in Amsterdam · B. in Arnhem)", size=13.8, gap=0)
f.ex("B1", "Cloze-Auswahl", "A", "Die drei Moderatoren: Barend, Wijnand und Nellie",
     "— Wie zijn de dj's? (A. Barend, Wijnand en Nellie · B. Tim en Ruud)", size=13.8, gap=0)
f.ex("B1", "Cloze-Auswahl", "B", "Serious Request endet am 24. Dez.",
     "— Wanneer eindigt Serious Request? (A. op 18 december · B. op 24 december)", size=13.8, gap=0)
f.ex("B1", "Cloze-Auswahl", "B", "Spenden für die Brandwonden Stichting",
     "— Voor wie is het geld? (A. voor de Top 2000 · B. voor de Brandwonden Stichting)", size=13.8, gap=0)
f.ex("B1", "Cloze-Auswahl", "B", "24 Stunden Radio pro Tag",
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
f.bridge("Schreibaufgabe (keine einzige richtige Antwort); Mustertext unten.")
f.ex("B1", "Schreiben", "(offene Aufgabe, Mustertext unten)", f"Mustertext in Abschnitt H ({NWORDS} Wörter)",
     "«Mijn kerstweek met radio en gourmetten» Schrijf 80–100 woorden: wat doe jij deze week, luister jij naar de Top 2000, en wat eet jij met Kerstmis?", instr="Schreiben", size=13.8, gap=0)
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
p.text(MX, 1302, "ANTWOORDEN　Alle Antworten mit kurzen Hinweisen (Seiten 1–8)", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Jede Antwort mit kurzem Hinweis　✓ = Mustertext-Aufgabe", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schreiben":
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
