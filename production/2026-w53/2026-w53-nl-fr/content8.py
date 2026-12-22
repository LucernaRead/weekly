# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　Test et réponses", "De Lucerna", "Page 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "Texte à trous", "A", "Finales NK de patinage : lundi 28 déc.",
     "De finales van het NK schaatsen zijn op maandag ___ december. (A. 28 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Saint-Sylvestre : jeudi 31 déc.",
     "Oudejaarsavond is op donderdag ___ december. (A. 25 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Bain : vendredi 1er janv. à midi",
     "De Nieuwjaarsduik is op vrijdag ___ januari om 12:00 uur. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "La Taupe commence samedi 2 janv.",
     "«Wie is de Mol?» begint op zaterdag ___ januari. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Finale de fléchettes : dimanche 3 janv.",
     "De finale van het WK darts is op zondag ___ januari. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Rentrée lundi 4 janv.",
     "De school begint weer op maandag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Patinage européen dès le 8 janv.",
     "Het EK schaatsen begint op vrijdag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Interdiction depuis le 1er août",
     "Het vuurwerkverbod geldt sinds ___ augustus 2026. (A. 1 · B. 31)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Choix unique", "B", "Seuls les feux F1 sont encore permis",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("A2", "Choix unique", "A", "Le bain est à Scheveningen",
     "De Nieuwjaarsduik is in... A. Scheveningen · B. Rotterdam · C. Leeuwarden", size=13.8, gap=0)
f.ex("A2", "Choix unique", "C", "Sucre glace sur les oliebollen",
     "Op oliebollen zit... A. kaas · B. zout · C. poedersuiker", size=13.8, gap=0)
f.ex("B1", "Choix unique", "B", "Claudia de Breij : quatrième spectacle",
     "Claudia de Breij doet de conference voor de... A. eerste keer · B. vierde keer · C. twaalfde keer", size=13.8, gap=0)
f.ex("B1", "Choix unique", "B", "Finale de fléchettes : 3 janv., 21 h",
     "De finale van het WK darts is op... A. 28 december · B. 3 januari om 21:00 uur · C. 8 januari", size=13.8, gap=0)
f.ex("B1", "Choix unique", "A", "Top 2000 n° 1 : Bohemian Rhapsody",
     "Op nummer 1 van de Top 2000 staat... A. «Bohemian Rhapsody» · B. «Jolene» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "Choix unique", "B", "Le Sénat a adopté la loi le 1er juill. 2025",
     "De Eerste Kamer nam de wet aan op... A. 1 augustus 2026 · B. 1 juli 2025 · C. 31 december 2026", size=13.8, gap=0)
f.ex("B2", "Choix unique", "C", "Gros lot, billet entier : 30 millions",
     "De hoofdprijs van de Oudejaarstrekking is... A. 15 miljoen euro · B. 25 miljoen euro · C. 30 miljoen euro", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Utrecht. Op donderdag 31 december koopt zij oliebollen bij de bakker en kijkt zij 's avonds naar de oudejaarsconference. Om 23:00 uur zet zij de radio aan voor het laatste uur van de Top 2000. Op vrijdag 1 januari om 12:00 uur doet zij mee aan de Nieuwjaarsduik in Scheveningen. Daarna eet zij erwtensoep.", 15, lh=1.3, split=False)
f.ex("A2", "Choix unique", "B", "Lisa habite à Utrecht",
     "Waar woont Lisa? A. in Scheveningen · B. in Utrecht · C. in Rotterdam", size=13.8, gap=0)
f.ex("A2", "Choix unique", "B", "Elle regarde le cabaret",
     "Wat doet Lisa op oudejaarsavond? A. Zij duikt de zee in · B. Zij kijkt naar de conference · C. Zij schaatst in Thialf", size=13.8, gap=0)
f.ex("A2", "Choix unique", "C", "Elle participe au bain le 1er janv.",
     "Wanneer doet Lisa mee aan de Nieuwjaarsduik? A. op 31 december · B. op 2 januari · C. op 1 januari", size=13.8, gap=0)
f.ex("B1", "Choix unique", "B", "Radio à 23 h pour la dernière heure",
     "Hoe laat zet Lisa de radio aan? A. om 20:30 uur · B. om 23:00 uur · C. om 12:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Faire des phrases", "Nederland steekt zelf geen vuurwerk af.", "Sujet + verbe + complément",
     "nederland / steekt / zelf geen vuurwerk af → ___", instr="Faire des phrases", size=13.8, gap=0)
f.ex("B1", "Faire des phrases", "Wij eten op 31 december oliebollen.", "Sujet + verbe + temps + complément",
     "wij / eten / op 31 december / oliebollen → ___", instr="Faire des phrases", size=13.8, gap=0)
f.ex("B1", "Faire des phrases", "Ik kijk zaterdag naar Wie is de Mol?", "Sujet + verbe + temps + complément",
     "ik / kijk / zaterdag / naar wie is de mol → ___", instr="Faire des phrases", size=13.8, gap=0)
f.ex("B1", "Faire des phrases", "Lisa duikt op 1 januari de zee in.", "Sujet + verbe + temps + complément",
     "lisa / duikt / op 1 januari / de zee in → ___", instr="Faire des phrases", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Traduction", "Cette année, les Pays-Bas ne tirent pas leurs propres feux d'artifice.", "Compare avec l'article page 1",
     "Dit jaar steekt Nederland zelf geen vuurwerk af. → ___", instr="Traduction", size=13.8, gap=0)
f.ex("B1", "Traduction", "Les cierges magiques sont permis, les fusées non.", "Phrase de la page 2",
     "Sterretjes mogen, pijlen niet. → ___", instr="Traduction", size=13.8, gap=0)
f.ex("B1", "Traduction", "De Nieuwjaarsduik is op vrijdag 1 januari om 12:00 uur in Scheveningen.", "Attention : om 12:00 uur (à midi)",
     "Le bain du Nouvel An a lieu le vendredi 1er janvier à midi à Scheveningen. → ___", instr="Traduction", size=13.8, gap=0)
f.ex("B2", "Traduction", "De burgemeester kan een vereniging een ontheffing geven.", "kan + infinitif en fin de phrase",
     "Le maire peut accorder une dérogation à une association. → ___", instr="Traduction", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Associer les mots",
            ["de oliebol", "sterretjes", "de Nieuwjaarsduik", "de ontheffing"],
            ["klein F1-vuurwerk dat vonken geeft",
             "toestemming van de burgemeester om iets toch te mogen",
             "een ronde bol van deeg met poedersuiker",
             "op 1 januari om 12:00 uur de koude zee in"],
            ["c", "a", "d", "b"],
            ["oliebol = beignet rond c", "sterretjes = cierges magiques a", "Nieuwjaarsduik = bain du Nouvel An d", "ontheffing = dérogation b"],
            instr="Associer")
f.head("G　DIALOOG BIJ DE KRAAM", 21, OLIVE, 5)
f.ex("B1", "Texte à trous", "B", "Le plus de monde les 30 et 31 déc.",
     "— Wanneer is het hier het drukst? (A. op 25 december · B. op 30 en 31 december)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Nature, et aux raisins secs",
     "— Welke oliebollen zijn er? (A. zonder vulling en met krenten en rozijnen · B. met kaas en met vis)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Sucre glace sur les oliebollen",
     "— Wat zit er bovenop? (A. zout · B. poedersuiker)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Souvent épuisés l'après-midi ; commande à l'avance",
     "— Moet ik bestellen? (A. Ja, in de middag is alles vaak op · B. Nee, er is altijd genoeg)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Oliebollen et spectacle, pas de fusées",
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
f.bridge("Écriture (pas de réponse unique) ; texte modèle ci-dessous.")
f.ex("B1", "Écriture", "(tâche ouverte ; texte modèle ci-dessous)", f"Texte modèle section H ({NWORDS} mots)",
     "«Mijn oudejaarsavond» Schrijf 80–100 woorden: wat eet jij op oudejaarsavond, kijk jij naar de conference of de Top 2000, en wat is jouw voornemen voor januari?", instr="Écriture", size=13.8, gap=0)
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
p.text(MX, 1302, "ANTWOORDEN　Réponses — classées par page ; trouve ton numéro", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Une courte note pour chaque réponse　✓ signale le texte modèle", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Écriture":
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
