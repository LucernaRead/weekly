# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　TEST ET RÉPONSES", "De Lucerna", "Page 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "Texte à trous", "B", "Maison de verre : 24 déc.",
     "Het Glazen Huis sluit op donderdag ___ december. (A. 23 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Top 2000 : 25 déc., minuit",
     "De Top 2000 begint op vrijdag ___ december om 00:00 uur. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Jour le plus court : lundi 21 déc.",
     "De kortste dag is op maandag ___ december. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "«Jolene» passe de 98 à 10",
     "«Jolene» steeg van plek 98 naar plek ___. (A. 1 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "PSV en tête : 38 points, 16 journées",
     "PSV staat bovenaan met ___ punten. (A. 35 · B. 38)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Sénat : mardi 15 déc.",
     "De Eerste Kamer stemde op dinsdag ___ december. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Patinage NK : dimanche 27 déc.",
     "Het NK schaatsen begint op zondag ___ december. (A. 27 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Fléchettes : fin le 3 jan.",
     "Het WK darts eindigt op ___ januari. (A. 3 · B. 11)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Choix unique", "B", "Liste complète : lundi 14 déc.",
     "De hele Top 2000-lijst werd bekend op... A. maandag 7 december · B. maandag 14 december · C. donderdag 24 december", size=13.8, gap=0)
f.ex("A2", "Choix unique", "B", "Festival des lumières : 19 œuvres",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=13.8, gap=0)
f.ex("A2", "Choix unique", "B", "Efteling, billet du soir : 33 €",
     "Het avondticket voor de Winter Efteling kost... A. 10 euro · B. 33 euro · C. 56 euro", size=13.8, gap=0)
f.ex("B1", "Choix unique", "A", "Groningen bat Feyenoord 6–5",
     "FC Groningen won van Feyenoord met... A. 6–5 · B. 5–6 · C. 6–6", size=13.8, gap=0)
f.ex("B1", "Choix unique", "B", "Finale fléchettes : 3 jan.",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=13.8, gap=0)
f.ex("B1", "Choix unique", "B", "Numéro 2000 : «Touch Me»",
     "Nummer 2000 van de lijst is... A. «Jolene» · B. «Touch Me» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "Choix unique", "B", "Seuls les F1 restent autorisés",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("B2", "Choix unique", "B", "Interdiction depuis le 1er août",
     "Het vuurwerkverbod geldt sinds... A. 1 juli · B. 1 augustus · C. 1 december", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Amsterdam. Op maandag 21 december is het de kortste dag: om 16:29 uur gaat de zon onder. Op donderdag 24 december kijkt zij om 23:00 uur naar de Openingsshow van de Top 2000. Op vrijdag 25 december eet zij met haar familie: zij gaan gourmetten. Haar nummer één is Bohemian Rhapsody.", 15, lh=1.3, split=False)
f.ex("A2", "Choix unique", "B", "Lisa habite à Amsterdam",
     "Waar woont Lisa? A. in Maastricht · B. in Amsterdam · C. in Arnhem", size=13.8, gap=0)
f.ex("A2", "Choix unique", "B", "24 déc. : elle regarde l’Openingsshow",
     "Wat doet Lisa op donderdag 24 december? A. Zij gaat gourmetten · B. Zij kijkt naar de Openingsshow · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "Choix unique", "C", "25 déc. : gourmetten en famille",
     "Wanneer gaat Lisa gourmetten? A. op 21 december · B. op 24 december · C. op 25 december", size=13.8, gap=0)
f.ex("B1", "Choix unique", "B", "21 déc. : coucher du soleil 16 h 29",
     "Hoe laat gaat de zon onder op 21 december? A. om 08:48 uur · B. om 16:29 uur · C. om 21:50 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Faire des phrases", "Nederland luistert de kerst door.", "Sujet + verbe + complément",
     "nederland / luistert / de kerst door → ___", instr="Faire des phrases", size=13.8, gap=0)
f.ex("B1", "Faire des phrases", "Wij gaan vrijdag gourmetten.", "Sujet + verbe + moment + inf.",
     "wij / gaan / vrijdag / gourmetten → ___", instr="Faire des phrases", size=13.8, gap=0)
f.ex("B1", "Faire des phrases", "Ik kijk zondag naar het schaatsen.", "Sujet + verbe + moment + compl.",
     "ik / kijk / zondag / naar het schaatsen → ___", instr="Faire des phrases", size=13.8, gap=0)
f.ex("B1", "Faire des phrases", "Lisa luistert vrijdag naar de Top 2000.", "Sujet + verbe + moment + compl.",
     "lisa / luistert / vrijdag / naar de top 2000 → ___", instr="Faire des phrases", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Traduction", "Les Pays-Bas passent Noël à écouter la radio.", "Voir l'article de la page 1",
     "Nederland luistert de kerst door. → ___", instr="Traduire en français", size=13.8, gap=0)
f.ex("B1", "Traduction", "Le PSV mène avec 38 points.", "Phrase de la page 4",
     "PSV staat bovenaan met 38 punten. → ___", instr="Traduire en français", size=13.8, gap=0)
f.ex("B1", "Traduction", "De Top 2000 begint op vrijdag 25 december om middernacht.", "Attention : om middernacht = à minuit",
     "Le Top 2000 commence le vendredi 25 décembre à minuit. → ___", instr="Traduire en néerlandais", size=13.8, gap=0)
f.ex("B2", "Traduction", "Sterretjes mogen nog wel, maar vuurpijlen zijn verboden.", "Contraste mogen (pouvoir) / verboden (interdit)",
     "Les cierges magiques sont encore autorisés, mais les fusées sont interdites. → ___", instr="Traduire en néerlandais", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Associer les mots",
            ["gourmetten", "de kerststol", "het Glazen Huis", "sterretjes"],
            ["brood met vruchten en amandelspijs",
             "klein F1-vuurwerk dat vonken geeft",
             "aan tafel je eigen pannetje bakken",
             "de glazen radiostudio van Serious Request"],
            ["c", "a", "d", "b"],
            ["gourmetten = petite poêle, c", "kerststol = pain de Noël, a", "Glazen Huis = Maison de verre, d", "sterretjes = cierges magiques, b"],
            instr="Associe les paires")
f.head("G　DIALOOG IN HET GLAZEN HUIS", 21, OLIVE, 5)
f.ex("B1", "Texte à trous", "B", "Maison de verre à Arnhem",
     "— Waar staat het Glazen Huis dit jaar? (A. in Amsterdam · B. in Arnhem)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Animateurs : Barend, Wijnand, Nellie",
     "— Wie zijn de dj's? (A. Barend, Wijnand en Nellie · B. Tim en Ruud)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Serious Request finit le 24 déc.",
     "— Wanneer eindigt Serious Request? (A. op 18 december · B. op 24 december)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Dons pour la fondation des brûlés",
     "— Voor wie is het geld? (A. voor de Top 2000 · B. voor de Brandwonden Stichting)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Radio 24 heures sur 24",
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
f.bridge("Exercice d'écriture (pas de réponse unique) ; texte modèle ci-dessous.")
f.ex("B1", "Écriture", "(exercice libre, texte modèle ci-dessous)", f"Voir le texte modèle, partie H ({NWORDS} mots)",
     "«Mijn kerstweek met radio en gourmetten» Schrijf 80–100 woorden: wat doe jij deze week, luister jij naar de Top 2000, en wat eet jij met Kerstmis?", instr="Écrire", size=13.8, gap=0)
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
p.text(MX, 1302, "ANTWOORDEN　CORRIGÉ — classé par page : trouve ton numéro", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Une courte note par exercice　✓ = exercice d'écriture", 19.5, "sans", False, GREY, anchor="end")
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
