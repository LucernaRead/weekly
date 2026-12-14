# -*- coding: utf-8 -*-
"""W52 FR core VOL.9 — P7. Golden sentences are verbatim from P1-P6."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band(E["band_p7"], "Le Lucerna", E["band_p7_sub"])

cA = Flow(p, [(COLX[0], CW)], 200, 1150, tag="P7-A2")
cA.head(E["head_niv_a2"], 27)
cA.head("LE PRÉSENT DU CALENDRIER", 24)
cA.para("« Cette année, Noël tombe un vendredi. » Pour une date fixe, le présent suffit : tomber → tombe. Le calendrier ne change pas. (page 1)", 22.5)
cA.head("LE FUTUR SIMPLE", 24)
cA.para("Les soldes commenceront le mercredi 6 janvier. Le futur simple raconte ce qui n'a pas encore eu lieu : commencer → commenceront. (page 2)", 22.5)
cA.box("LA PHRASE EXEMPLE", [
    ("« Lundi 21 décembre, le solstice d'hiver commence à 21 h 50. » — à retenir. (page 2)", "serif", False, INK, 21.5, 1.42),
])
cA.end_report()

cB = Flow(p, [(COLX[1], CW)], 200, 1150, tag="P7-B1")
cB.head(E["head_niv_b1"], 27)
cB.head("LA VOIX PASSIVE", 24)
cB.para("être + participe passé : « Shana Mendes a été élue Miss France 2027. » On ne dit pas qui vote, on dit le résultat.", 22.5)
cB.head("LE FUTUR DE PRÉVISION", 24)
cB.para("Le rugby se jouera dimanche 27 décembre. Pour annoncer un match, le futur simple suffit.", 22.5)
cB.box("LA PHRASE EXEMPLE", [
    ("« Dimanche 27 décembre, sept matches de rugby se jouent le même jour. » (page 4).", "serif", False, INK, 21.5, 1.42),
])
cB.end_report()

cC = Flow(p, [(COLX[2], CW), (COLX[3], CW)], 200, 1150, tag="P7-B2")
cC.head(E["head_niv_b2"], 27)
cC.head("IL EST PRÉVU QUE + INDICATIF", 23)
cC.para("« Il est prévu que les soldes commenceront le mercredi 6 janvier. » Après « il est prévu que », indicatif (commenceront, sont) ; après « il faut que », subjonctif (soient). (page 6)", 22.5)
cC.head("SI + CONDITIONNEL", 24)
cC.para("« Si les cadeaux étaient moins nombreux, ils pourraient coûter plus cher chacun. » Si + imparfait, puis conditionnel : l'hypothèse, en une phrase. Pour le réel, on reste au présent : si le marché ferme tôt, on rentre à la maison.", 22.5)
cC.box("LA PHRASE EXEMPLE", [
    ("« Si les cadeaux étaient moins nombreux, ils pourraient coûter plus cher chacun. » — la phrase courte des journaux, à retenir telle quelle.", "serif", False, INK, 21.5, 1.42),
])
cC.end_report()

cD = Flow(p, [(COLX[3], CW)], 200, 1150, tag="P7-outils")
cD.head(E["head_outils"], 27)
cD.para(E["outils_intro"], 22.5)
cD.para("A2 — « Cette année, Noël tombe un vendredi. »", 22.5, "serif", True, OLIVE)
cD.para("B1 — « Shana Mendes, Miss Nord-Pas-de-Calais, a été élue Miss France 2027. »", 22.5, "serif", True, OLIVE)
cD.para("B2 — « Il est prévu que les soldes commenceront le mercredi 6 janvier. »", 22.5, "serif", True, OLIVE)
cD.para("Gardez aussi le réflexe du journal : chaque phrase de la semaine vient d'un article de ce numéro. Relisez l'article, la phrase devient facile.", 22.5)
cD.end_report()

py = 1160
p.hline(MX, RIGHT, py - 14, OLIVE, 2)
p.text(MX, py + 26, E["head_phrases"], 27, "sans", True, OLIVE)
p.text(RIGHT, py + 26, E["phrases_sub"], 20, "sans", False, GREY, anchor="end")
pf = Flow(p, [(COLX[i], CW) for i in range(4)], py + 52, 1830, tag="P7-phrases")
phrases = [
    ("« Cette année, Noël tombe un vendredi. » (page 1)",
     E["gp1"], "A2", "Cette année, Noël ___ (tomber) un vendredi.", "tombe", E["n_gp1"]),
    ("« Les Français prévoient sept cadeaux en moyenne, contre neuf l'an dernier. » (page 1)",
     E["gp2"], "A2", "Les Français ___ (prévoir) sept cadeaux en moyenne.", "prévoient", E["n_gp2"]),
    ("« Lundi 21 décembre, le solstice d'hiver commence à 21 h 50. » (page 2)",
     E["gp3"], "B1", "Lundi 21 décembre, le solstice d'hiver ___ (commencer) à 21 h 50.", "commence", E["n_gp3"]),
    ("« À Strasbourg, le marché de Noël ferme le jeudi 24 décembre à 18 heures. » (page 3)",
     E["gp4"], "B1", "À Strasbourg, le marché de Noël ___ (fermer) le jeudi 24 décembre à 18 heures.", "ferme", E["n_gp4"]),
    ("« Shana Mendes, Miss Nord-Pas-de-Calais, a été élue Miss France 2027. » (page 5)",
     E["gp5"], "B1", "Shana Mendes ___ (être élue) Miss France 2027.", "a été élue", E["n_gp5"]),
    ("« Dimanche 27 décembre, sept matches de rugby se jouent le même jour. » (page 4)",
     E["gp6"], "B2", "Dimanche 27 décembre, sept matches de rugby ___ (se jouer) le même jour.", "se jouent", E["n_gp6"]),
    ("« Il est prévu que les soldes commenceront le mercredi 6 janvier. » (page 6)",
     E["gp7"], "B2", "Il est prévu que les soldes ___ (commencer, au futur) le mercredi 6 janvier.", "commenceront", E["n_gp7"]),
    ("« Si les cadeaux étaient moins nombreux, ils pourraient coûter plus cher chacun. » (page 6)",
     E["gp8"], "A2", "Si les cadeaux ___ (être) moins nombreux, ils pourraient coûter plus cher chacun.", "étaient", E["n_gp8"]),
]
for sent, point, lv, q, key, note in phrases:
    pf.para(sent, 20.5, "serif", True, INK, 1.32, 2)
    pf.bridge(point, 19, 3)
    pf.ex(lv, "跟练", key, note, q, size=21, gap=7)
pf.end_report()

by7 = 1882
p.hline(MX, RIGHT, by7 - 14, OLIVE, 2)
cf = Flow(p, [(COLX[0], CW), (COLX[1], CW)], by7 + 8, 2268, tag="P7-clinic")
cf.head(E["head_clinic"], 23)
cf.bridge(E["bridge_clinic"])
cf.ex("A2", "改错", "Shana Mendes a été élue Miss France.", E["n_cl1"],
      "✗ « Shana Mendes a été élu Miss France. »", instr=E["instr_correct"], size=22.5)
cf.ex("B1", "改错", "Les vacances commencent samedi.", E["n_cl2"],
      "✗ « Les vacances commence samedi. »", instr=E["instr_correct"], size=22.5)
cf.ex("B2", "改错", "Si les cadeaux étaient moins nombreux, ils pourraient coûter plus cher chacun.", E["n_cl3"],
      "✗ « Si les cadeaux étaient moins nombreux, ils pourront coûter plus cher chacun. »", instr=E["instr_correct"], size=22.5)
cf.ex("B1", "改错", "Noël a lieu le 25 décembre.", E["n_cl4"],
      "✗ « Noël a lieu le 26 décembre. »", instr=E["instr_correct"], size=22.5)
cf.end_report()

rx, rw = span_x(2, 2)
p.rect(rx, by7 + 8, rw, 380, fill=BOX)
p.text(rx + 24, by7 + 48, E["head_courrier"], 24, "sans", True, OLIVE)
p.para(rx + 24, by7 + 86, "« Mon Noël : le matin, j'ai ouvert mes cadeaux ; l'après-midi, j'ai marché jusqu'au marché de Noël ; le soir, j'ai regardé un film en famille. » — Exemple de la rédaction (ce texte n'est pas une lettre de lecteur).", 21, "serif", False, INK, rw - 48, 1.42)
p.para(rx + 24, by7 + 196, E["courrier_comment"], 20, "sans", False, GREY, rw - 48, 1.4)
p.para(rx + 24, by7 + 300, E["courrier_disclosure"], 19.5, "sans", False, GREY, rw - 48, 1.4)
ty7 = by7 + 8 + 380 + 12
p.rect(rx, ty7, rw, 2560 - ty7, fill=CLOTH)
p.text(rx + 24, ty7 + 46, E["head_teaser"], 24, "sans", True, ONCLOTH)
p.para(rx + 24, ty7 + 84, "Le Nouvel An et la rentrée. La reprise de la Ligue 1. Les soldes du 6 janvier. Et vos lettres, enfin !", 21, "serif", False, "#cac8ba", rw - 48, 1.45)
p.foot(7)
p.save(f"{OUT}/p7-langue.svg")
print("P7 saved, exercises so far:", len(REG))
