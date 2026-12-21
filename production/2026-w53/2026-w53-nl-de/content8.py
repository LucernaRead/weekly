# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　Test und Antworten", "De Lucerna", "Seite 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "Lückentext", "A", "NK-Eisfinals: Mo., 28. Dez.",
     "De finales van het NK schaatsen zijn op maandag ___ december. (A. 28 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Silvester: Do., 31. Dez.",
     "Oudejaarsavond is op donderdag ___ december. (A. 25 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Anbaden: Fr., 1. Jan., mittags",
     "De Nieuwjaarsduik is op vrijdag ___ januari om 12:00 uur. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Wie is de Mol? ab Sa., 2. Jan.",
     "«Wie is de Mol?» begint op zaterdag ___ januari. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Dartsfinale: So., 3. Jan.",
     "De finale van het WK darts is op zondag ___ januari. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Schule wieder ab Mo., 4. Jan.",
     "De school begint weer op maandag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "EM Eisschnelllauf ab 8. Jan.",
     "Het EK schaatsen begint op vrijdag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Verbot gilt seit 1. Aug.",
     "Het vuurwerkverbod geldt sinds ___ augustus 2026. (A. 1 · B. 31)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Auswahl", "B", "Nur F1-Feuerwerk ist noch erlaubt",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("A2", "Auswahl", "A", "Das Anbaden ist in Scheveningen",
     "De Nieuwjaarsduik is in... A. Scheveningen · B. Rotterdam · C. Leeuwarden", size=13.8, gap=0)
f.ex("A2", "Auswahl", "C", "Puderzucker auf den Oliebollen",
     "Op oliebollen zit... A. kaas · B. zout · C. poedersuiker", size=13.8, gap=0)
f.ex("B1", "Auswahl", "B", "Claudia de Breij: vierte Show",
     "Claudia de Breij doet de conference voor de... A. eerste keer · B. vierde keer · C. twaalfde keer", size=13.8, gap=0)
f.ex("B1", "Auswahl", "B", "Dartsfinale: 3. Jan., 21.00 Uhr",
     "De finale van het WK darts is op... A. 28 december · B. 3 januari om 21:00 uur · C. 8 januari", size=13.8, gap=0)
f.ex("B1", "Auswahl", "A", "Top 2000 Platz 1: Bohemian Rhapsody",
     "Op nummer 1 van de Top 2000 staat... A. «Bohemian Rhapsody» · B. «Jolene» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "Auswahl", "B", "Senat beschloss das Gesetz am 1. Juli 2025",
     "De Eerste Kamer nam de wet aan op... A. 1 augustus 2026 · B. 1 juli 2025 · C. 31 december 2026", size=13.8, gap=0)
f.ex("B2", "Auswahl", "C", "Hauptgewinn, ganzes Los: 30 Mio.",
     "De hoofdprijs van de Oudejaarstrekking is... A. 15 miljoen euro · B. 25 miljoen euro · C. 30 miljoen euro", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Utrecht. Op donderdag 31 december koopt zij oliebollen bij de bakker en kijkt zij 's avonds naar de oudejaarsconference. Om 23:00 uur zet zij de radio aan voor het laatste uur van de Top 2000. Op vrijdag 1 januari om 12:00 uur doet zij mee aan de Nieuwjaarsduik in Scheveningen. Daarna eet zij erwtensoep.", 15, lh=1.3, split=False)
f.ex("A2", "Auswahl", "B", "Lisa wohnt in Utrecht",
     "Waar woont Lisa? A. in Scheveningen · B. in Utrecht · C. in Rotterdam", size=13.8, gap=0)
f.ex("A2", "Auswahl", "B", "Sie sieht an Silvester die Kabarettshow",
     "Wat doet Lisa op oudejaarsavond? A. Zij duikt de zee in · B. Zij kijkt naar de conference · C. Zij schaatst in Thialf", size=13.8, gap=0)
f.ex("A2", "Auswahl", "C", "Sie badet am 1. Jan. an",
     "Wanneer doet Lisa mee aan de Nieuwjaarsduik? A. op 31 december · B. op 2 januari · C. op 1 januari", size=13.8, gap=0)
f.ex("B1", "Auswahl", "B", "Um 23.00 Uhr Radio an für die letzte Stunde",
     "Hoe laat zet Lisa de radio aan? A. om 20:30 uur · B. om 23:00 uur · C. om 12:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Satz bilden", "Nederland steekt zelf geen vuurwerk af.", "Subjekt + Verb + Objekt",
     "nederland / steekt / zelf geen vuurwerk af → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("B1", "Satz bilden", "Wij eten op 31 december oliebollen.", "Subjekt + Verb + Zeit + Objekt",
     "wij / eten / op 31 december / oliebollen → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("B1", "Satz bilden", "Ik kijk zaterdag naar Wie is de Mol?", "Subjekt + Verb + Zeit + Objekt",
     "ik / kijk / zaterdag / naar wie is de mol → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("B1", "Satz bilden", "Lisa duikt op 1 januari de zee in.", "Subjekt + Verb + Zeit + Objekt",
     "lisa / duikt / op 1 januari / de zee in → ___", instr="Satz bilden", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Übersetzen", "Dieses Jahr zünden die Niederländer kein eigenes Feuerwerk mehr.", "Vergleiche den Artikel auf Seite 1",
     "Dit jaar steekt Nederland zelf geen vuurwerk af. → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "Wunderkerzen sind erlaubt, Raketen nicht.", "Satz von Seite 2",
     "Sterretjes mogen, pijlen niet. → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "De Nieuwjaarsduik is op vrijdag 1 januari om 12:00 uur in Scheveningen.", "Achte auf om 12:00 uur (mittags)",
     "Das Neujahrsanbaden ist am Freitag, 1. Januar, um 12.00 Uhr mittags in Scheveningen. → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B2", "Übersetzen", "De burgemeester kan een vereniging een ontheffing geven.", "kan + Infinitiv am Satzende",
     "Der Bürgermeister kann einem Verein eine Ausnahmegenehmigung geben. → ___", instr="Übersetzen", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Zuordnen",
            ["de oliebol", "sterretjes", "de Nieuwjaarsduik", "de ontheffing"],
            ["klein F1-vuurwerk dat vonken geeft",
             "toestemming van de burgemeester om iets toch te mogen",
             "een ronde bol van deeg met poedersuiker",
             "op 1 januari om 12:00 uur de koude zee in"],
            ["c", "a", "d", "b"],
            ["oliebol = Fettgebäck c", "sterretjes = Wunderkerzen a", "Nieuwjaarsduik = Neujahrsanbaden d", "ontheffing = Ausnahmegenehmigung b"],
            instr="Wörter zuordnen")
f.head("G　DIALOOG BIJ DE KRAAM", 21, OLIVE, 5)
f.ex("B1", "Lückentext", "B", "Am 30. und 31. Dez. am vollsten",
     "— Wanneer is het hier het drukst? (A. op 25 december · B. op 30 en 31 december)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Natur und mit Korinthen und Rosinen",
     "— Welke oliebollen zijn er? (A. zonder vulling en met krenten en rozijnen · B. met kaas en met vis)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Puderzucker auf den Oliebollen",
     "— Wat zit er bovenop? (A. zout · B. poedersuiker)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Nachmittags oft ausverkauft; vorbestellen",
     "— Moet ik bestellen? (A. Ja, in de middag is alles vaak op · B. Nee, er is altijd genoeg)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Oliebollen und Show statt Raketen",
     "— Wat doe jij op oudejaarsavond? (A. Ik steek pijlen af · B. Ik eet oliebollen en kijk naar de show)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Donderdag 31 december is oudejaarsavond. "
          "Overdag sta ik in de rij bij de oliebollenkraam. "
          "Ik koop tien oliebollen met poedersuiker voor mijn familie. "
          "'s Avonds kijken wij naar de oudejaarsconference op tv. "
          "Om 23:00 uur zetten wij de radio aan voor het laatste uur van de Top 2000. "
          "Wij steken alleen sterretjes aan, want pijlen mogen niet meer. "
          "Om middernacht tellen wij af: tien, negen, acht … gelukkig nieuwjaar! "
          "Op 1 januari kijk ik naar de Nieuwjaarsduik in Scheveningen. "
          "Zelf duik ik niet, maar de erwtensoep eet ik graag mee.")
NWORDS = len(MODELO.split())
f.bridge("Schreibaufgabe (keine einzige richtige Lösung); Modelltext unten.")
f.ex("B1", "Schreiben", "(offene Aufgabe; Modelltext unten)", f"Modelltext in Abschnitt H ({NWORDS} Wörter)",
     "«Mijn oudejaarsavond» Schrijf 80–100 woorden: wat eet jij op oudejaarsavond, kijk jij naar de conference of de Top 2000, en wat is jouw voornemen voor januari?", instr="Schreiben", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo ----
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
p.text(MX, 1302, "ANTWOORDEN　Antworten — nach Seite geordnet; Nummer suchen", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Ein kurzer Hinweis zu jeder Antwort　✓ markiert die Modellaufgabe", 19.5, "sans", False, GREY, anchor="end")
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
