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
f.ex("B1", "Lückentext", "B", "Der Top 10 kommt am 7. Dezember",
     "De top 10 hoor je op maandag ___ december. (A. 5 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Die Abstimmung endet um 16:00 Uhr",
     "Stemmen kan tot ___ uur. (A. 12:00 · B. 16:00)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Gouda bij Kaarslicht ist am 11. Dezember",
     "Gouda bij Kaarslicht is op vrijdag ___ december. (A. 11 · B. 13)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Der Baum kommt aus Norwegen",
     "De boom in Gouda komt uit ___. (A. Noorwegen · B. Zweden)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Der PSV führt mit 32 Punkten",
     "PSV staat bovenaan met ___ punten. (A. 30 · B. 32)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Die Abstimmung in der Ersten Kammer ist am 15. Dezember",
     "De Eerste Kamer stemt op dinsdag ___ december. (A. 8 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Der 3voor12-Preis ging an Elmer",
     "De 3voor12 Award ging naar ___. (A. De Staat · B. Elmer)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Folge 7 von Robinson ist am 13. Dezember",
     "Expeditie Robinson, aflevering 7, is op zondag ___ december. (A. 6 · B. 13)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Mehrfachauswahl", "B", "Das Boot mit dem Sinterklaas fährt gegen 17:45 Uhr aus Muiden ab",
     "De boot met Sinterklaas vertrekt uit Muiden om... A. 17:15 uur · B. 17:45 uur · C. 18:30 uur", size=13.8, gap=0)
f.ex("A2", "Mehrfachauswahl", "C", "Die Verabschiedung in Coevorden ist gegen 18:30 Uhr",
     "In Coevorden is het uitzwaaimoment om... A. 17:15 uur · B. 17:45 uur · C. 18:30 uur", size=13.8, gap=0)
f.ex("A2", "Mehrfachauswahl", "A", "Der Dezembermarkt in Dordrecht ist vom 10. bis 13. Dezember",
     "De Decembermarkt in Dordrecht is van... A. 10 tot 13 december · B. 11 tot 13 december · C. 17 tot 20 december", size=13.8, gap=0)
f.ex("B1", "Mehrfachauswahl", "B", "Babydoll ist auf Platz 1 der Top 40",
     "Babydoll staat in de Top 40 op... A. nummer 21 · B. nummer 1 · C. nummer 26", size=13.8, gap=0)
f.ex("B1", "Mehrfachauswahl", "B", "Das niederländische Derby endete 1–1",
     "Feyenoord – Ajax eindigde in... A. 0–1 · B. 1–1 · C. 5–1", size=13.8, gap=0)
f.ex("A2", "Mehrfachauswahl", "A", "Der Top 10 kommt am 7. Dezember",
     "De top 10 van de Top 2000 hoor je op... A. maandag 7 december · B. zaterdag 12 december · C. maandag 14 december", size=13.8, gap=0)
f.ex("B2", "Mehrfachauswahl", "B", "Die Erste Kammer kann nur annehmen oder ablehnen, nicht ändern",
     "De Eerste Kamer kan een wetsvoorstel... A. wijzigen · B. alleen aannemen of verwerpen · C. negeren", size=13.8, gap=0)
f.ex("B1", "Mehrfachauswahl", "C", "Das Finale von Robinson ist am 28. Februar 2027",
     "De finale van Expeditie Robinson is op... A. 13 december · B. 25 december · C. 28 februari 2027", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Sanne woont in Utrecht. Op maandag 7 december luistert zij om 17:00 uur naar de top 10 van de Top 2000: haar nummer één is Bohemian Rhapsody. Vrijdag 11 december gaat zij naar Gouda bij Kaarslicht: om 19:50 uur gaan de lichtjes in de boom aan. Zaterdag 12 december gaat zij naar de kerstmarkt in Haarlem. Zondag 13 december is de derde zondag van de advent. Op zondagavond kijkt zij ook naar Expeditie Robinson.", 15, lh=1.3, split=False)
f.ex("A2", "Mehrfachauswahl", "B", "Sanne wohnt in Utrecht",
     "Waar woont Sanne? A. in Gouda · B. in Utrecht · C. in Haarlem", size=13.8, gap=0)
f.ex("A2", "Mehrfachauswahl", "B", "Sie hört den Top 10 am 7. Dezember",
     "Wat doet Sanne op maandag 7 december? A. Zij kijkt naar Robinson · B. Zij luistert naar de top 10 · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "Mehrfachauswahl", "B", "Die Lichter am Baum gehen um 19:50 Uhr an",
     "Wanneer gaan de lichtjes in de boom aan? A. om 17:00 uur · B. om 19:50 uur · C. om 22:00 uur", size=13.8, gap=0)
f.ex("B1", "Mehrfachauswahl", "B", "Sie schaut Robinson am Sonntagabend",
     "Wanneer kijkt Sanne naar Expeditie Robinson? A. op zaterdagavond · B. op zondagavond · C. op maandagavond", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Sätze bilden", "De top 10 is op 7 december.", "Subjekt + Verb + Zeit",
     "de top 10 / is / op 7 december → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Wij gaan zaterdag naar de kerstmarkt.", "Subjekt + Verb + Zeit + Ort",
     "wij / gaan / zaterdag / naar de kerstmarkt → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Ik kijk vrijdag naar Gouda bij Kaarslicht.", "Subjekt + Verb + Zeit + Objekt",
     "ik / kijk / vrijdag / naar gouda bij kaarslicht → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Sanne luistert maandag naar de top 10.", "Subjekt + Verb + Zeit + Objekt",
     "sanne / luistert / maandag / naar de top 10 → ___", instr="Sätze bilden", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "übersetzen", "Den Top 10 hörst du am Montag, 7. Dezember, um 17:00 Uhr.", "Mit dem Artikel auf Seite 1 vergleichen",
     "De top 10 hoor je op maandag 7 december om 17:00 uur. → ___", instr="Ins Deutsche übersetzen", size=13.8, gap=0)
f.ex("B1", "übersetzen", "Der PSV hat zu Hause mit 4–0 gegen Go Ahead Eagles gewonnen und führt mit 32 Punkten.", "Originalsatz von Seite 4",
     "PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten. → ___", instr="Ins Deutsche übersetzen", size=13.8, gap=0)
f.ex("B1", "übersetzen", "De ceremonie van Gouda bij Kaarslicht is voor de Waag.", "Achte auf die Stellung von ceremonie",
     "Die Zeremonie von Gouda bij Kaarslicht findet vor dem Waag statt. → ___", instr="Ins Niederländische übersetzen", size=13.8, gap=0)
f.ex("B2", "übersetzen", "De Eerste Kamer kan het Belastingplan alleen aannemen of verwerpen, niet wijzigen.", "aannemen/verwerpen/wijzigen — drei Verben",
     "Die Erste Kammer kann den Steuerplan nur annehmen oder ablehnen, nicht ändern. → ___", instr="Ins Niederländische übersetzen", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "zuordnen",
            ["de top 10", "het kaarslicht", "de stembus", "de stemming"],
            ["het licht van kaarsen in het donker",
             "de bus die stemmen ophaalt in het land",
             "de tien beste liedjes aller tijden",
             "het moment waarop de Kamer ja of nee zegt"],
            ["c", "a", "b", "d"],
            ["top 10=Top 10 c", "kaarslicht=Kerzenlicht a", "stembus=Stimm-Bus b", "stemming=Abstimmung d"],
            instr="Wort und Bedeutung")
f.head("G　DIALOOG OP DE KERSTMARKT", 21, OLIVE, 5)
f.ex("B1", "Lückentext", "A", "kraam = Stand",
     "— Mama, wat is dat? (A. een kraam · B. een boek)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "lichtjes = Lichter",
     "— Een kraam met ___ en cadeaus. (A. lichtjes · B. boeken)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "kaars = Kerze",
     "— Mag ik een ___ kopen? (A. kaars · B. schoen)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Gouda bij Kaarslicht ist in Gouda",
     "— Ja. En daarna gaan we naar Gouda bij ___. (A. Kaarslicht · B. Robinson)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "17:00 Uhr = die Zeit des Top 10",
     "— Maandag luisteren we om ___ uur naar de top 10. (A. 17:00 · B. 20:45)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 7 december luister ik om 17:00 uur naar de top 10 van de Top 2000: mijn nummer één is Bohemian Rhapsody. "
          "Op woensdag kijk ik naar PSV – Atlético Madrid. "
          "Op vrijdag ga ik naar Gouda bij Kaarslicht: rond 19:50 uur gaan de lichtjes in de boom aan. "
          "Zaterdag ga ik naar de kerstmarkt in Haarlem. "
          "Zondag is de derde zondag van de advent. "
          "'s Avonds kijk ik naar Expeditie Robinson, aflevering 7. "
          "Ik heb gestemd op de Top 2000 — en ik heb een kaartje voor het Top 2000 Café gekocht. "
          "Wat een week vol muziek en licht!")
NWORDS = len(MODELO.split())
f.bridge("Schreibaufgabe (ohne eine einzige richtige Antwort); Mustertext unten.")
f.ex("B1", "Schreiben", "(Offene Aufgabe, Mustertext unten)", f"Mustertext in Abschnitt H auf dieser Seite ({NWORDS} Wörter)",
     "«Mijn week met de Top 2000 en Gouda bij Kaarslicht» Schrijf 80–100 woorden: wat doe jij deze week, stem jij op de Top 2000, en ga jij naar een kerstmarkt?", instr="Schreiben", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
# Placed in the final exercise column, below the flow, only if it fits
# above the answers rule at y=1264 (image + caption must end by 1252).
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
p.text(MX, 1302, "ANTWOORDEN　Antworten — nach Seiten geordnet: Nummer suchen", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Jede Aufgabe mit kurzer Erklärung　✓ markiert den Mustertext", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
# fix1 2026-12-02 (W49 nl-de precedent 2026-11-23): German notes run longer
# than the core Chinese notes; at lh=1.16 the keys flow overflowed the
# 2560 bottom (6 entries, last column ended y=2590). lh 1.16 -> 1.05 keeps
# the 13.5pt face (P8 min font stays 10.125pt).
for pg in sorted(by_page):
    af.para(f"— SEITE {pg} —", 14, "sans", True, OLIVE, lh=1.05, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schreiben":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.05, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
