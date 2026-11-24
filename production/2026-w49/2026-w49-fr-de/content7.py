# -*- coding: utf-8 -*-
"""W49 FR core VOL.6 — P7. Golden sentences are verbatim from P1–P6."""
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
cA.head("LE FUTUR PROCHE", 24)
cA.para("aller + infinitif : « Vendredi, les magasins vont ouvrir. » « Samedi, nous allons skier. » Pour parler d'un futur tout proche, c'est la forme la plus simple.", 22.5)
cA.head("LE PASSÉ COMPOSÉ", 24)
cA.para("« Alcaraz a gagné la finale à Turin. » Avec être ou avoir + participe passé : gagner → a gagné. Le passé composé raconte ce qui est fini. (page 4)", 22.5)
cA.box("LA PHRASE EXEMPLE", [
    ("« Mené 3-6 dans le jeu décisif, l'Espagnol a renversé le tie-break, 9-7. » — la phrase du dimanche, à retenir. (page 4)", "serif", False, INK, 21.5, 1.42),
])
cA.end_report()

cB = Flow(p, [(COLX[1], CW)], 200, 1150, tag="P7-B1")
cB.head(E["head_niv_b1"], 27)
cB.head("LE PASSÉ COMPOSÉ, ENCORE", 24)
cB.para("« Le Sénat a adopté le texte par 201 voix contre 124. » Le passé composé ferme l'action : adopter → a adopté. (page 6)", 22.5)
cB.head("LE COMPARATIF", 24)
cB.para("plus / moins / aussi + adjectif (+ que) : « Un débat au Sénat est plus long qu'un concert. » Bon devient meilleur, jamais « plus bon ».", 22.5)
cB.box("LA PHRASE EXEMPLE", [
    ("« La règle d'or : on compare avant d'acheter. » (page 5).", "serif", False, INK, 21.5, 1.42),
])
cB.end_report()

# ---- Doré image under the B1 column (measured slot, IT pattern) ----
dy0 = cB.y + 16
print("P7 B1 flow ends y=", cB.y, "dore slot y0=", dy0)
if dy0 + 170 + 80 <= 1150:
    image(p, "dore-hare-frogs.jpg", COLX[1] + 87, dy0, 260, 170)
    caption(p, COLX[1] + 87, dy0 + 170, 260, "Doré illustre La Fontaine.",
            "Gustave Doré (1832-1883), domaine public")
else:
    print("  !! P7 DORE NOSPACE: y0=", dy0)

cC = Flow(p, [(COLX[2], CW), (COLX[3], CW)], 200, 1150, tag="P7-B2")
cC.head(E["head_niv_b2"], 27)
cC.head("IL EST PRÉVU QUE + SUBJONCTIF", 23)
cC.para("« Il est prévu que la commission mixte se réunisse jeudi 26 novembre. » Après « il est prévu que », le verbe passe au subjonctif : se réunir → se réunisse, voter → vote, changer → change. (page 6)", 22.5)
cC.head("SI + CONDITIONNEL", 24)
cC.para("« Si la commission échouait, l'Assemblée reprendrait le texte. » Si + imparfait, puis conditionnel : l'hypothèse, en une phrase. Pour le réel, on reste au présent : si la première partie est rejetée, tout le texte tombe.", 22.5)
cC.box("LA PHRASE EXEMPLE", [
    ("« Si la commission échoue, l'Assemblée nationale reprendra le texte — et elle aura le dernier mot. » — la phrase courte des journaux, à retenir telle quelle.", "serif", False, INK, 21.5, 1.42),
])
cC.end_report()

cD = Flow(p, [(COLX[3], CW)], 200, 1150, tag="P7-outils")
cD.head(E["head_outils"], 25)
cD.para(E["outils_intro"], 22.5)
cD.para("A2 — « Vendredi 4 décembre, le Téléthon commence : la 40e édition, pour la recherche sur les maladies rares. »", 22.5, "serif", True, OLIVE)
cD.para("B1 — « La règle d'or : on compare avant d'acheter. »", 22.5, "serif", True, OLIVE)
cD.para("B2 — « Si la commission échoue, l'Assemblée nationale reprendra le texte — et elle aura le dernier mot. »", 22.5, "serif", True, OLIVE)
cD.para("Gardez aussi le réflexe du journal : chaque phrase de la semaine vient d'un article de ce numéro. Relisez l'article, la phrase devient facile.", 22.5)
cD.bridge(E["bridge_outils"])
cD.end_report()

py = 1160
p.hline(MX, RIGHT, py - 14, OLIVE, 2)
p.text(MX, py + 26, E["head_phrases"], 27, "sans", True, OLIVE)
p.text(RIGHT, py + 26, E["phrases_sub"], 20, "sans", False, GREY, anchor="end")
pf = Flow(p, [(COLX[i], CW) for i in range(4)], py + 52, 1830, tag="P7-phrases")
phrases = [
    ("« Vendredi 4 décembre, le Téléthon commence : la 40e édition, pour la recherche sur les maladies rares. » (page 1)",
     E["gp1"], "A2", "Le Téléthon ___ (commencer) vendredi 4 décembre.", "commence", E["n_gp1"]),
    ("« Samedi 5 décembre, à 19 heures, Lyon s'illumine : la Fête des Lumières ouvre, avec 27 œuvres dans toute la ville. » (page 3)",
     E["gp2"], "B1", "Lyon ___ (s'illuminer) samedi 5 décembre.", "s'illumine", E["n_gp2"]),
    ("« Une semaine en quatre temps : donner, s'illuminer, jouer, fêter. » (page 1)",
     E["gp3"], "A2", "Une semaine en quatre temps : donner, s'illuminer, jouer et ___.", "fêter", E["n_gp3"]),
    ("« Acheter, s'habiller chaud, skier, fêter : la semaine se termine en beauté, comme une phrase en quatre temps. » (page 2)",
     E["gp4"], "A2", "La semaine se termine en ___ (beau).", "beauté", E["n_gp4"]),
    ("« Une vraie bonne affaire, c'est un prix qui baisse vraiment — pas un prix qui monte avant de baisser. » (page 5)",
     E["gp5"], "B1", "Un prix qui ___ (baisser) vraiment, c'est une bonne affaire.", "baisse", E["n_gp5"]),
    ("« Mardi 1er décembre, c'est le premier jour de l'hiver météorologique. » (page 2)",
     E["gp6"], "A2", "Le 1er décembre, c'est le ___ (premier) jour de l'hiver.", "premier", E["n_gp6"]),
    ("« Les débats avaient duré du 9 au 17 novembre, avec plus de 1 200 amendements. » (page 6)",
     E["gp7"], "B2", "Les débats ___ (durer) du 9 au 17 novembre.", "ont duré", E["n_gp7"]),
    ("« Depuis, chaque 8 décembre, on met des lumignons aux fenêtres. » (page 3)",
     E["gp8"], "A2", "Chaque 8 décembre, on ___ (mettre) des lumignons aux fenêtres.", "met", E["n_gp8"]),
]
for sent, point, lv, q, key, note in phrases:
    pf.para(sent, 21, "serif", True, INK, 1.32, 3)
    pf.bridge(point, 19.5, 4)
    pf.ex(lv, "跟练", key, note, q, size=22)
pf.end_report()

by7 = 1870
p.hline(MX, RIGHT, by7 - 14, OLIVE, 2)
cf = Flow(p, [(COLX[0], CW), (COLX[1], CW)], by7 + 8, 2268, tag="P7-clinic")
cf.head(E["head_clinic"], 21)
cf.bridge(E["bridge_clinic"])
cf.ex("A2", "改错", "Alcaraz a gagné la finale.", E["n_cl1"],
      "✗ « Alcaraz a gagner la finale. »", instr=E["instr_correct"], size=22.5)
cf.ex("B1", "改错", "Le Sénat vote mercredi.", E["n_cl2"],
      "✗ « Le Sénat votent mercredi. »", instr=E["instr_correct"], size=22.5)
cf.ex("B2", "改错", "Il est prévu que la commission se réunisse jeudi.", E["n_cl3"],
      "✗ « Il est prévu que la commission va se réunir jeudi. »", instr=E["instr_correct"], size=22.5)
cf.ex("B1", "改错", "La Fête des Lumières commence samedi 5 décembre.", E["n_cl4"],
      "✗ « La Fête des Lumières commence vendredi 4 décembre. »", instr=E["instr_correct"], size=22.5)
cf.end_report()

rx, rw = span_x(2, 2)
p.rect(rx, by7 + 8, rw, 380, fill=BOX)
p.text(rx + 24, by7 + 48, E["head_courrier"], 24, "sans", True, OLIVE)
p.para(rx + 24, by7 + 86, "« Mon samedi 5 décembre : le matin, j'ai regardé le Téléthon à la télévision et j'ai donné au 36 37 ; l'après-midi, j'ai marché jusqu'à la place Bellecour et j'ai vu les lumières. » — Exemple de la rédaction (ce texte n'est pas une lettre de lecteur).", 21, "serif", False, INK, rw - 48, 1.42)
p.para(rx + 24, by7 + 196, E["courrier_comment"], 20, "sans", False, GREY, rw - 48, 1.4)
p.para(rx + 24, by7 + 272, "Note de la rédaction : aucun texte du VOL.6 n'était arrivé au moment de mettre sous presse. Le VOL.7 reprendra la promesse.", 20, "serif", False, INK, rw - 48, 1.4)
p.para(rx + 24, by7 + 336, E["courrier_disclosure"], 19.5, "sans", False, GREY, rw - 48, 1.4)
ty7 = by7 + 8 + 380 + 12
p.rect(rx, ty7, rw, 2560 - ty7, fill=CLOTH)
p.text(rx + 24, ty7 + 46, E["head_teaser"], 24, "sans", True, ONCLOTH)
p.para(rx + 24, ty7 + 84, "Jeudi 26 novembre : la commission mixte paritaire. Vendredi 27 novembre : la 12e journée de Ligue 1. Samedi 5 décembre : le Téléthon et les lumières de Lyon. Les résultats de la 12e journée et vos lettres, enfin ! Le total du Téléthon sera dans le VOL.8.", 21, "serif", False, "#cac8ba", rw - 48, 1.45)
p.para(rx + 24, ty7 + 196, E["teaser_note"], 20, "sans", False, GOOSE, rw - 48, 1.4)
p.foot(7)
p.save(f"{OUT}/p7-langue.svg")
print("P7 saved, exercises so far:", len(REG))
