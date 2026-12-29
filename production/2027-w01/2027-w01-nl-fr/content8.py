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
f.ex("B1", "Trou à choix", "A", "Cours dès lun. 4 janv.",
     "De school begint weer op maandag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Trou à choix", "B", "Épiphanie : mer. 6 janv.",
     "Driekoningen is op woensdag ___ januari. (A. 4 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Trou à choix", "A", "Championnats d’Europe dès ven. 8 janv.",
     "Het EK schaatsen begint op vrijdag ___ januari. (A. 8 · B. 9)", size=13.8, gap=0)
f.ex("B1", "Trou à choix", "B", "Eredivisie dès le 8 janv.",
     "De Eredivisie start weer op vrijdag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Trou à choix", "B", "Taupe épisode 2 : sam. 9 janv.",
     "Aflevering 2 van «Wie is de Mol?» is op zaterdag ___ januari. (A. 2 · B. 9)", size=13.8, gap=0)
f.ex("B1", "Trou à choix", "A", "Feyenoord–PSV dim. 10 janv.",
     "Feyenoord–PSV is op zondag ___ januari. (A. 10 · B. 9)", size=13.8, gap=0)
f.ex("B1", "Trou à choix", "B", "Festival de la Lumière jusqu’au 17 janv.",
     "Het lichtfestival in Amsterdam loopt tot en met ___ januari. (A. 10 · B. 17)", size=13.8, gap=0)
f.ex("B1", "Trou à choix", "A", "Salaire minimum dès le 1er janv. : 15,29 euros",
     "Het nieuwe minimumloon geldt vanaf ___ januari. (A. 1 · B. 4)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Choix", "B", "Résolution : petite et concrète",
     "Een voornemen werkt het best als het... A. groot is · B. klein en concreet is · C. geheim is", size=13.8, gap=0)
f.ex("A2", "Choix", "A", "Sapin dehors à l’Épiphanie",
     "De kerstboom gaat de deur uit op... A. Driekoningen · B. Nieuwjaarsdag · C. 31 januari", size=13.8, gap=0)
f.ex("A2", "Choix", "C", "Fève : roi pour un jour",
     "Wie de boon vindt, is... A. de Mol · B. kampioen · C. koning voor een dag", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Championnats d’Europe à Thialf",
     "Het EK schaatsen is in... A. Gemert · B. Thialf in Heerenveen · C. Amsterdam", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Reprise : Twente–Fortuna",
     "De Eredivisie start weer met... A. Feyenoord–PSV · B. FC Twente–Fortuna Sittard · C. AZ–Heerenveen", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "Wie is de Mol? en Angleterre",
     "«Wie is de Mol?» speelt dit seizoen in... A. Engeland · B. Nederland · C. België", size=13.8, gap=0)
f.ex("B2", "Choix", "B", "Salaire minimum adulte : 15,29 euros",
     "Het minimumuurloon vanaf 21 jaar is... A. 14,99 euro · B. 15,29 euro · C. 11,47 euro", size=13.8, gap=0)
f.ex("B2", "Choix", "C", "Franchise : 400 euros",
     "Het eigen risico in de zorg is... A. 140 euro · B. 385 euro · C. 400 euro", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Utrecht. Op maandag 4 januari begint haar school weer. Haar voornemen voor januari: elke dag tien minuten lopen. Woensdag 6 januari haalt zij met haar familie de kerstboom uit huis. Zaterdagavond kijkt zij naar «Wie is de Mol?» en schrijft zij haar verdenking op. Zondag kijkt zij naar het schaatsen in Thialf.", 15, lh=1.3, split=False)
f.ex("A2", "Choix", "B", "Lisa habite à Utrecht",
     "Waar woont Lisa? A. in Heerenveen · B. in Utrecht · C. in Amsterdam", size=13.8, gap=0)
f.ex("A2", "Choix", "B", "Sa résolution : marcher dix minutes par jour",
     "Wat is Lisa's voornemen? A. geen tv kijken · B. elke dag tien minuten lopen · C. vroeg schaatsen", size=13.8, gap=0)
f.ex("A2", "Choix", "C", "Samedi soir : Wie is de Mol?",
     "Wanneer kijkt Lisa naar «Wie is de Mol?» A. op maandag · B. op woensdag · C. op zaterdagavond", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Mercredi : sapin dehors",
     "Wanneer haalt Lisa de kerstboom uit huis? A. op 4 januari · B. op 6 januari · C. op 10 januari", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Forme la phrase", "Maandag begint de school weer.", "Temps d’abord, verbe en deuxième place",
     "maandag / begint / de school / weer → ___", instr="Forme la phrase", size=13.8, gap=0)
f.ex("B1", "Forme la phrase", "Ik ga elke dag tien minuten lopen.", "gaan + infinitif à la fin",
     "ik / ga / elke dag tien minuten / lopen → ___", instr="Forme la phrase", size=13.8, gap=0)
f.ex("B1", "Forme la phrase", "Ik kijk zaterdag naar Wie is de Mol?", "Sujet + verbe + temps + objet",
     "ik / kijk / zaterdag / naar wie is de mol → ___", instr="Forme la phrase", size=13.8, gap=0)
f.ex("B1", "Forme la phrase", "Woensdag gaat de kerstboom de deur uit.", "Temps d’abord, verbe en deuxième place",
     "woensdag / gaat / de kerstboom / de deur uit → ___", instr="Forme la phrase", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Traduis", "Le lundi 4 janvier, les cours reprennent.", "Compare la page 1",
     "Maandag 4 januari begint de school weer. → ___", instr="Traduis", size=13.8, gap=0)
f.ex("B1", "Traduis", "Commencer petit marche mieux que promettre beaucoup.", "Phrase de la page 1",
     "Klein beginnen werkt beter dan groot beloven. → ___", instr="Traduis", size=13.8, gap=0)
f.ex("B1", "Traduis", "Het EK schaatsen begint op vrijdag 8 januari in Thialf.", "Attention : op vrijdag 8 januari",
     "Les championnats d’Europe de patinage commencent le vendredi 8 janvier à Thialf. → ___", instr="Traduis", size=13.8, gap=0)
f.ex("B2", "Traduis", "Het minimumuurloon is vanaf 1 januari 15,29 euro bruto.", "Attention : vanaf 1 januari",
     "Le salaire minimum horaire est de 15,29 euros bruts depuis le 1er janvier. → ___", instr="Traduis", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Relier",
            ["het voornemen", "de wekker", "de boon", "de winterstop"],
            ["hij maakt je vroeg wakker op maandag",
             "pauze van het voetbal in de winter",
             "een plan dat je maakt voor jezelf",
             "wie hem vindt, is koning voor een dag"],
            ["c", "a", "d", "b"],
            ["voornemen=résolution c", "wekker=réveil a", "boon=fève d", "winterstop=trêve hivernale b"],
            instr="Relie mot et sens")
f.head("G　DIALOOG OP SCHOOL", 21, OLIVE, 5)
f.ex("B1", "Trou à choix", "B", "Cours de nouveau dès lundi",
     "— Wanneer begint de school weer? (A. op zondag · B. op maandag 4 januari)", size=13.8, gap=0)
f.ex("B1", "Trou à choix", "A", "Résolution : marcher dix minutes par jour",
     "— Wat is jouw voornemen? (A. Elke dag tien minuten lopen · B. Nooit meer slapen)", size=13.8, gap=0)
f.ex("B1", "Trou à choix", "B", "Samedi soir : Wie is de Mol?",
     "— Wat doe jij zaterdagavond? (A. Ik schaats in Thialf · B. Ik kijk naar Wie is de Mol?)", size=13.8, gap=0)
f.ex("B1", "Trou à choix", "A", "Sapin dehors mercredi",
     "— Wanneer gaat de kerstboom eruit? (A. Op woensdag 6 januari · B. Op 31 januari)", size=13.8, gap=0)
f.ex("B1", "Trou à choix", "B", "Dimanche : finales de patinage",
     "— En zondag? (A. Dan begint de school · B. Dan kijk ik naar de schaatsfinales)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 4 januari begint mijn school weer. "
          "Mijn voornemen voor januari is klein: ik loop elke dag tien minuten. "
          "Ook drink ik in januari geen alcohol. "
          "Woensdag haal ik met mijn familie de kerstboom uit huis. "
          "Vrijdagavond kijk ik naar het schaatsen in Thialf. "
          "Zaterdag kijk ik naar Wie is de Mol? en schrijf ik mijn verdenking op. "
          "Zondag speelt Feyenoord tegen PSV. "
          "Januari is koud en donker, maar met een klein voornemen en veel sport wordt het een goede maand.")
NWORDS = len(MODELO.split())
f.bridge("Tâche d’écriture (pas de solution unique) ; modèle ci-dessous.")
f.ex("B1", "Écris", "(tâche ouverte, modèle ci-dessous)", f"Texte modèle section H ({NWORDS} mots)",
     "«Mijn januari» Schrijf 80–100 woorden: wat is jouw voornemen voor januari, kijk jij naar het schaatsen of het voetbal, en wie is volgens jou de Mol?", instr="Écris", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

if f.ci == 3 and f.y + 16 + 200 + 78 <= 1252:
    _px = COLX[f.ci]
    _py = f.y + 16
    image(p, "pen.jpg", _px, _py, CW, 200)
    _cy = caption(p, _px, _py + 200, CW, "Een vulpen op een schrift. Schrijf je opstel eerst met de hand — dan in het net.",
                  "Foto: Aaron Burden / Unsplash — CC0")
    print("P8 photo placed at", _px, _py, "ends", _cy)
else:
    print("!! P8 photo NOT placed: flow ended col", f.ci, "y", round(f.y, 1))

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ANTWOORDEN　Réponses : par pages, cherche le numéro", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Chaque réponse expliquée en français　✓ = texte modèle", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Écris":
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
