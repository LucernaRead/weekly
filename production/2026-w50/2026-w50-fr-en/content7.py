# -*- coding: utf-8 -*-
"""W50 FR core VOL.7 — P7. Golden sentences are verbatim from P1–P6."""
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
cA.head("LE PASSÉ COMPOSÉ", 24)
cA.para("« La France a gagné le premier Championnat des nations. » Avec être ou avoir + participe passé : gagner → a gagné. Le passé composé raconte ce qui est fini. (page 4)", 22.5)
cA.head("LE FUTUR SIMPLE", 24)
cA.para("« Les résultats seront dans le VOL.8. » Le futur simple raconte ce qui n'a pas encore eu lieu : être → seront. (page 4)", 22.5)
cA.box("LA PHRASE EXEMPLE", [
    ("« Mardi 1er décembre, le Smic a augmenté : 1,6 % de plus, et le salaire minimum net passe 1 500 euros. » — la phrase des chiffres, à retenir. (page 2)", "serif", False, INK, 21.5, 1.42),
])
cA.end_report()

cB = Flow(p, [(COLX[1], CW)], 200, 1150, tag="P7-B1")
cB.head(E["head_niv_b1"], 27)
cB.head("LE COMPARATIF", 24)
cB.para("plus / moins / aussi + adjectif (+ que) : « Mandy Goudal est plus âgée que les autres candidates. » Bon devient meilleur, jamais « plus bon ».", 22.5)
cB.head("LE FUTUR DE PRÉVISION", 24)
cB.para("« Le derby PSG – Paris FC se jouera samedi 12 décembre. » Pour annoncer un match, le futur simple suffit : se jouer → se jouera.", 22.5)
cB.box("LA PHRASE EXEMPLE", [
    ("« Une semaine en quatre temps : gagner, voter, s'illuminer, choisir. » (page 1).", "serif", False, INK, 21.5, 1.42),
])
cB.end_report()

# ---- Littré image under the B1 column (measured slot, IT pattern) ----
dy0 = cB.y + 16
print("P7 B1 flow ends y=", cB.y, "littre slot y0=", dy0)
if dy0 + 140 + 100 <= 1150:
    image(p, "littre-gravure.jpg", COLX[1] + 87, dy0, 260, 140)
    caption(p, COLX[1] + 87, dy0 + 140, 260, "Émile Littré, l'auteur du dictionnaire.",
            "Duvivier & Trichon, domaine public")
else:
    print("  !! P7 LITTRE NOSPACE: y0=", dy0)

cC = Flow(p, [(COLX[2], CW), (COLX[3], CW)], 200, 1150, tag="P7-B2")
cC.head(E["head_niv_b2"], 27)
cC.head("IL EST PRÉVU QUE + SUBJONCTIF", 23)
cC.para("« Il est prévu que le Sénat vote l'ensemble du budget le mercredi 9 décembre. » Après « il est prévu que », le verbe passe au subjonctif : voter → vote, changer → change, se réunir → se réunisse. (page 6)", 22.5)
cC.head("SI + CONDITIONNEL", 24)
cC.para("« Si la commission mixte paritaire de décembre échouait, l'Assemblée reprendrait le texte. » Si + imparfait, puis conditionnel : l'hypothèse, en une phrase. Pour le réel, on reste au présent : si la première partie est rejetée, tout le texte tombe.", 22.5)
cC.box("LA PHRASE EXEMPLE", [
    ("« Si la commission mixte paritaire de décembre échouait, l'Assemblée reprendrait le texte. » — la phrase courte des journaux, à retenir telle quelle.", "serif", False, INK, 21.5, 1.42),
])
cC.end_report()

cD = Flow(p, [(COLX[3], CW)], 200, 1150, tag="P7-outils")
cD.head(E["head_outils"], 27)
cD.para(E["outils_intro"], 22.5)
cD.para("A2 — « Mardi 1er décembre, le Smic a augmenté : 1,6 % de plus, et le salaire minimum net passe 1 500 euros. »", 22.5, "serif", True, OLIVE)
cD.para("B1 — « Une semaine en quatre temps : gagner, voter, s'illuminer, choisir. »", 22.5, "serif", True, OLIVE)
cD.para("B2 — « Il est prévu que le Sénat vote l'ensemble du budget le mercredi 9 décembre. »", 22.5, "serif", True, OLIVE)
cD.para("Gardez aussi le réflexe du journal : chaque phrase de la semaine vient d'un article de ce numéro. Relisez l'article, la phrase devient facile.", 22.5)
cD.end_report()

py = 1160
p.hline(MX, RIGHT, py - 14, OLIVE, 2)
p.text(MX, py + 26, E["head_phrases"], 27, "sans", True, OLIVE)
p.text(RIGHT, py + 26, E["phrases_sub"], 20, "sans", False, GREY, anchor="end")
pf = Flow(p, [(COLX[i], CW) for i in range(4)], py + 52, 1830, tag="P7-phrases")
phrases = [
    ("« Dimanche 29 novembre, à Twickenham, le XV de France a gagné le premier Championnat des nations : 40-34 contre l'Afrique du Sud. » (page 1)",
     E["gp1"], "A2", "La France ___ (gagner) le premier Championnat des nations.", "a gagné", E["n_gp1"]),
    ("« Samedi 5 décembre, à 19 heures, Lyon s'illumine : la Fête des Lumières ouvre, avec 27 œuvres dans toute la ville. » (page 3)",
     E["gp2"], "B1", "Lyon ___ (s'illuminer) samedi 5 décembre.", "s'illumine", E["n_gp2"]),
    ("« Une semaine en quatre temps : gagner, voter, s'illuminer, choisir. » (page 1)",
     E["gp3"], "A2", "Une semaine en quatre temps : gagner, voter, s'illuminer et ___.", "choisir", E["n_gp3"]),
    ("« Les résultats seront dans le VOL.8. » (page 4)",
     E["gp4"], "A2", "Les résultats de la 14e journée ___ (être) dans le VOL.8.", "seront", E["n_gp4"]),
    ("« La plus âgée, Mandy Goudal (Poitou-Charentes), a 38 ans et deux enfants. » (page 5)",
     E["gp5"], "B1", "Mandy Goudal est ___ (âgée) que les autres candidates.", "plus âgée", E["n_gp5"]),
    ("« Il est prévu que le Sénat vote l'ensemble du budget le mercredi 9 décembre. » (page 6)",
     E["gp6"], "B2", "Il est prévu que le Sénat ___ (voter) le budget le 9 décembre.", "vote", E["n_gp6"]),
    ("« Si la commission mixte paritaire de décembre échouait, l'Assemblée reprendrait le texte. » (page 6)",
     E["gp7"], "B2", "Si la commission mixte paritaire de décembre ___ (échouer), l'Assemblée reprendrait le texte.", "échouait", E["n_gp7"]),
    ("« Depuis, chaque 8 décembre, on met des lumignons aux fenêtres. » (page 3)",
     E["gp8"], "A2", "Chaque 8 décembre, on ___ (mettre) des lumignons aux fenêtres.", "met", E["n_gp8"]),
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
cf.ex("A2", "改错", "La France a gagné le titre.", E["n_cl1"],
      "✗ « La France a gagner le titre. »", instr=E["instr_correct"], size=22.5)
cf.ex("B1", "改错", "Le Sénat vote mercredi.", E["n_cl2"],
      "✗ « Le Sénat votent mercredi. »", instr=E["instr_correct"], size=22.5)
cf.ex("B2", "改错", "Il est prévu que le Sénat vote le budget.", E["n_cl3"],
      "✗ « Il est prévu que le Sénat va voter le budget. »", instr=E["instr_correct"], size=22.5)
cf.ex("B1", "改错", "La Fête des Lumières commence samedi 5 décembre.", E["n_cl4"],
      "✗ « La Fête des Lumières commence vendredi 4 décembre. »", instr=E["instr_correct"], size=22.5)
cf.end_report()

rx, rw = span_x(2, 2)
p.rect(rx, by7 + 8, rw, 380, fill=BOX)
p.text(rx + 24, by7 + 48, E["head_courrier"], 24, "sans", True, OLIVE)
p.para(rx + 24, by7 + 86, "« Mon samedi 12 décembre : le matin, j'ai regardé les lumières de Lyon à la télévision ; l'après-midi, j'ai suivi le derby PSG – Paris FC ; le soir, j'ai regardé Miss France. » — Exemple de la rédaction (ce texte n'est pas une lettre de lecteur).", 21, "serif", False, INK, rw - 48, 1.42)
p.para(rx + 24, by7 + 196, E["courrier_comment"], 20, "sans", False, GREY, rw - 48, 1.4)
p.para(rx + 24, by7 + 300, E["courrier_disclosure"], 19.5, "sans", False, GREY, rw - 48, 1.4)
ty7 = by7 + 8 + 380 + 12
p.rect(rx, ty7, rw, 2560 - ty7, fill=CLOTH)
p.text(rx + 24, ty7 + 46, E["head_teaser"], 24, "sans", True, ONCLOTH)
p.para(rx + 24, ty7 + 84, "Le total du Téléthon. Les résultats de la 13e journée (4–6 décembre) et de la 14e journée (11–13 décembre). Miss France 2027 : qui a gagné ? Le vote du Sénat du 9 décembre et la suite du budget. Le bilan de la Fête des Lumières. Et vos lettres, enfin !", 21, "serif", False, "#cac8ba", rw - 48, 1.45)
p.para(rx + 24, ty7 + 196, E["teaser_note"], 20, "sans", False, GOOSE, rw - 48, 1.4)
p.foot(7)
p.save(f"{OUT}/p7-langue.svg")
print("P7 saved, exercises so far:", len(REG))
