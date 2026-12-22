# -*- coding: utf-8 -*-
"""W53 FR core VOL.10 — P7. Golden sentences are verbatim from P1-P6."""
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
cA.para("« Cette année, la Saint-Sylvestre tombe un jeudi. » Pour une date fixe, le présent suffit : tomber → tombe. Le calendrier ne change pas. (page 1)", 22.5)
cA.head("LE FUTUR SIMPLE", 24)
cA.para("Les soldes commenceront le mercredi 6 janvier. Le futur simple raconte ce qui n'a pas encore eu lieu : commencer → commenceront. (pages 2 et 6)", 22.5)
cA.box("LA PHRASE EXEMPLE", [
    ("« Les Champs-Élysées ouvrent au public dès 19 heures. » — à retenir. (page 1)", "serif", False, INK, 21.5, 1.42),
])
cA.end_report()

cB = Flow(p, [(COLX[1], CW)], 200, 1150, tag="P7-B1")
cB.head(E["head_niv_b1"], 27)
cB.head("LE PRÉSENT ANNONCÉ", 24)
cB.para("Pour un match annoncé, le présent suffit : « Dimanche 3 janvier, Lens reçoit le PSG à 20 h 45. » Le programme est déjà écrit. (page 4)", 22.5)
cB.head("OUVRIR, AU PRÉSENT", 24)
cB.para("Le mercato d'hiver ouvre le vendredi 1er janvier. Pour une ouverture annoncée, le présent suffit aussi. (page 5)", 22.5)
cB.box("LA PHRASE EXEMPLE", [
    ("« La galette se partage avant même le jour de l'Épiphanie. » (page 3).", "serif", False, INK, 21.5, 1.42),
])
cB.end_report()

cC = Flow(p, [(COLX[2], CW), (COLX[3], CW)], 200, 1150, tag="P7-B2")
cC.head(E["head_niv_b2"], 27)
cC.head("IL EST PRÉVU QUE + INDICATIF", 23)
cC.para("« Il est prévu que les soldes commenceront le mercredi 6 janvier. » Après « il est prévu que », indicatif (commenceront, sont) ; après « il faut que », subjonctif (soient). (page 6)", 22.5)
cC.head("SI + CONDITIONNEL", 24)
cC.para("« Si le budget était promulgué le 31 décembre, les nouvelles règles commenceraient le 1er janvier. » Si + imparfait, puis conditionnel : l'hypothèse, en une phrase. Pour le réel, on reste au présent : si les soldes ouvrent mercredi, on compare les prix. (page 6)", 22.5)
cC.box("LA PHRASE EXEMPLE", [
    ("« Si le budget était promulgué le 31 décembre, les nouvelles règles commenceraient le 1er janvier. » — la phrase des journaux, à retenir telle quelle.", "serif", False, INK, 21.5, 1.42),
])
cC.end_report()

cD = Flow(p, [(COLX[3], CW)], 200, 1150, tag="P7-outils")
cD.head(E["head_outils"], 27)
cD.para(E["outils_intro"], 22.5)
cD.para("A2 — « Cette année, la Saint-Sylvestre tombe un jeudi. »", 22.5, "serif", True, OLIVE)
cD.para("B1 — « Dimanche 3 janvier, Lens reçoit le PSG à 20 h 45. »", 22.5, "serif", True, OLIVE)
cD.para("B2 — « Il est prévu que les soldes commenceront le mercredi 6 janvier. »", 22.5, "serif", True, OLIVE)
cD.para("Gardez aussi le réflexe du journal : chaque phrase de la semaine vient d'un article de ce numéro. Relisez l'article, la phrase devient facile.", 22.5)
cD.end_report()

py = 1160
p.hline(MX, RIGHT, py - 14, OLIVE, 2)
p.text(MX, py + 26, E["head_phrases"], 27, "sans", True, OLIVE)
p.text(RIGHT, py + 26, E["phrases_sub"], 20, "sans", False, GREY, anchor="end")
pf = Flow(p, [(COLX[i], CW) for i in range(4)], py + 52, 1830, tag="P7-phrases")
phrases = [
    ("« Cette année, la Saint-Sylvestre tombe un jeudi. » (page 1)",
     E["gp1"], "A2", "Cette année, la Saint-Sylvestre ___ (tomber) un jeudi.", "tombe", E["n_gp1"]),
    ("« Les Champs-Élysées ouvrent au public dès 19 heures. » (page 1)",
     E["gp2"], "A2", "Les Champs-Élysées ___ (ouvrir) au public dès 19 heures.", "ouvrent", E["n_gp2"]),
    ("« Le samedi 2 janvier, la circulation sera difficile sur les routes des retours. » (page 2)",
     E["gp3"], "B1", "Le samedi 2 janvier, la circulation ___ (être, au futur) difficile.", "sera", E["n_gp3"]),
    ("« La galette se partage avant même le jour de l'Épiphanie. » (page 3)",
     E["gp4"], "B1", "La galette ___ (se partager) avant même le jour de l'Épiphanie.", "se partage", E["n_gp4"]),
    ("« Dimanche 3 janvier, Lens reçoit le PSG à 20 h 45. » (page 4)",
     E["gp5"], "B1", "Dimanche 3 janvier, Lens ___ (recevoir) le PSG à 20 h 45.", "reçoit", E["n_gp5"]),
    ("« Le mercato d'hiver ouvre le vendredi 1er janvier. » (page 5)",
     E["gp6"], "B2", "Le mercato d'hiver ___ (ouvrir) le vendredi 1er janvier.", "ouvre", E["n_gp6"]),
    ("« Il est prévu que les soldes commenceront le mercredi 6 janvier. » (page 6)",
     E["gp7"], "B2", "Il est prévu que les soldes ___ (commencer, au futur) le mercredi 6 janvier.", "commenceront", E["n_gp7"]),
    ("« Si le budget était promulgué le 31 décembre, les nouvelles règles commenceraient le 1er janvier. » (page 6)",
     E["gp8"], "A2", "Si le budget ___ (être) promulgué le 31 décembre, les règles commenceraient.", "était", E["n_gp8"]),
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
cf.ex("A2", "改错", "La Saint-Sylvestre tombe un jeudi.", E["n_cl1"],
      "✗ « La Saint-Sylvestre tombe un vendredi. »", instr=E["instr_correct"], size=22.5)
cf.ex("B1", "改错", "Les vacances commencent samedi.", E["n_cl2"],
      "✗ « Les vacances commence samedi. »", instr=E["instr_correct"], size=22.5)
cf.ex("B2", "改错", "Si le budget était promulgué, les règles commenceraient.", E["n_cl3"],
      "✗ « Si le budget était promulgué, les règles commenceront. »", instr=E["instr_correct"], size=22.5)
cf.ex("B1", "改错", "Le Jour de l'An a lieu le 1er janvier.", E["n_cl4"],
      "✗ « Le Jour de l'An a lieu le 2 janvier. »", instr=E["instr_correct"], size=22.5)
cf.end_report()

rx, rw = span_x(2, 2)
p.rect(rx, by7 + 8, rw, 380, fill=BOX)
p.text(rx + 24, by7 + 48, E["head_courrier"], 24, "sans", True, OLIVE)
p.para(rx + 24, by7 + 86, "« Mon Nouvel An : le soir, j'ai compté à rebours avec ma famille ; à minuit, nous avons regardé le feu d'artifice ; le lendemain, j'ai partagé une galette et trouvé la fève. » — Exemple de la rédaction (ce texte n'est pas une lettre de lecteur).", 21, "serif", False, INK, rw - 48, 1.42)
p.para(rx + 24, by7 + 196, E["courrier_comment"], 20, "sans", False, GREY, rw - 48, 1.4)
p.para(rx + 24, by7 + 300, E["courrier_disclosure"], 19.5, "sans", False, GREY, rw - 48, 1.4)
ty7 = by7 + 8 + 380 + 12
p.rect(rx, ty7, rw, 2560 - ty7, fill=CLOTH)
p.text(rx + 24, ty7 + 46, E["head_teaser"], 24, "sans", True, ONCLOTH)
p.para(rx + 24, ty7 + 84, "La rentrée du 4 janvier. Les soldes et l'Épiphanie du 6 janvier. La Coupe de France des 9 et 10 janvier. Et vos lettres, enfin !", 21, "serif", False, "#cac8ba", rw - 48, 1.45)
p.foot(7)
p.save(f"{OUT}/p7-langue.svg")
print("P7 saved, exercises so far:", len(REG))
