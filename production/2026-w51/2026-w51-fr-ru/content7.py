# -*- coding: utf-8 -*-
"""W51 FR core VOL.8 — P7. Golden sentences are verbatim from P1–P6."""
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
cA.para("« Le Téléthon a recueilli 83 819 032 euros de promesses de dons. » Avec être ou avoir + participe passé : recueillir → a recueilli. Le passé composé raconte ce qui est fini. (page 1)", 22.5)
cA.head("LE FUTUR SIMPLE", 24)
cA.para("« Les vacances scolaires commenceront samedi 19 décembre. » Le futur simple raconte ce qui n'a pas encore eu lieu : commencer → commenceront. (page 2)", 22.5)
cA.box("LA PHRASE EXEMPLE", [
    ("« Mardi 15 décembre, la prime de Noël est versée aux allocataires du RSA. » — à retenir. (page 2)", "serif", False, INK, 21.5, 1.42),
])
cA.end_report()

cB = Flow(p, [(COLX[1], CW)], 200, 1150, tag="P7-B1")
cB.head(E["head_niv_b1"], 27)
cB.head("LE SUPERLATIF", 24)
cB.para("le / la / les plus + adjectif : « Mandy Goudal est la candidate la plus âgée du concours. »", 22.5)
cB.head("LE FUTUR DE PRÉVISION", 24)
cB.para("« La finale de handball se jouera dimanche 20 décembre. » Pour annoncer un match, le futur simple suffit.", 22.5)
cB.box("LA PHRASE EXEMPLE", [
    ("« Du samedi 5 au mardi 8 décembre, Lyon s'est illuminée : 27 œuvres, vingt sites, des artistes de 14 nationalités. » (page 3).", "serif", False, INK, 21.5, 1.42),
])
cB.end_report()

# ---- Vaugelas image under the B1 column (measured slot, W50 pattern) ----
dy0 = cB.y + 16
print("P7 B1 flow ends y=", cB.y, "vaugelas slot y0=", dy0)
if dy0 + 110 + 80 <= 1150:
    image(p, "vaugelas.jpg", COLX[1] + 87, dy0, 260, 110)
    caption(p, COLX[1] + 87, dy0 + 120, 260, "Claude Favre de Vaugelas (1585-1650) : le père du « bon usage ».",
            "Portrait de 1635, domaine public")
else:
    print("  !! P7 VAUGELAS NOSPACE: y0=", dy0)

cC = Flow(p, [(COLX[2], CW), (COLX[3], CW)], 200, 1150, tag="P7-B2")
cC.head(E["head_niv_b2"], 27)
cC.head("IL EST PRÉVU QUE + SUBJONCTIF", 23)
cC.para("« Il est prévu que le Sénat vote l'ensemble du budget le mercredi 9 décembre. » Après « il est prévu que », le verbe passe au subjonctif : voter → vote, changer → change, se réunir → se réunisse. (page 6)", 22.5)
cC.head("SI + CONDITIONNEL", 24)
cC.para("« Si le 49.3 était utilisé, l'opposition déposerait une motion de censure. » Si + imparfait, puis conditionnel : l'hypothèse, en une phrase. Pour le réel, on reste au présent : si la première partie est rejetée, tout le texte tombe.", 22.5)
cC.box("LA PHRASE EXEMPLE", [
    ("« Si le 49.3 était utilisé, l'opposition déposerait une motion de censure. » — la phrase courte des journaux, à retenir telle quelle.", "serif", False, INK, 21.5, 1.42),
])
cC.end_report()

cD = Flow(p, [(COLX[3], CW)], 200, 1150, tag="P7-outils")
cD.head(E["head_outils"], 23)  # fr-ru: 27pt -> 23pt, 450.6 > 422.5 (W50 precedent)
cD.para(E["outils_intro"], 22.5)
cD.para("A2 — « Mardi 15 décembre, la prime de Noël est versée aux allocataires du RSA. »", 22.5, "serif", True, OLIVE)
cD.para("B1 — « Du samedi 5 au mardi 8 décembre, Lyon s'est illuminée : 27 œuvres, vingt sites, des artistes de 14 nationalités. »", 22.5, "serif", True, OLIVE)
cD.para("B2 — « Il est prévu que le Sénat vote l'ensemble du budget le mercredi 9 décembre. »", 22.5, "serif", True, OLIVE)
cD.para("Gardez aussi le réflexe du journal : chaque phrase de la semaine vient d'un article de ce numéro. Relisez l'article, la phrase devient facile.", 22.5)
cD.end_report()

py = 1160
p.hline(MX, RIGHT, py - 14, OLIVE, 2)
p.text(MX, py + 26, E["head_phrases"], 27, "sans", True, OLIVE)
p.text(RIGHT, py + 26, E["phrases_sub"], 20, "sans", False, GREY, anchor="end")
pf = Flow(p, [(COLX[i], CW) for i in range(4)], py + 52, 1830, tag="P7-phrases")
phrases = [
    ("« Jeudi 17 décembre à minuit, le délai de 70 jours expire. » (page 1)",
     E["gp1"], "A2", "Jeudi 17 décembre à minuit, le délai de 70 jours ___ (expirer).", "expire", E["n_gp1"]),
    ("« Le Téléthon a recueilli 83 819 032 euros de promesses de dons. » (page 1)",
     E["gp2"], "A2", "Le Téléthon ___ (recueillir) 83 819 032 euros de promesses de dons.", "a recueilli", E["n_gp2"]),
    ("« Mardi 15 décembre, la prime de Noël est versée aux allocataires du RSA. » (page 2)",
     E["gp3"], "B1", "Mardi 15 décembre, la prime de Noël ___ (être versée) aux allocataires du RSA.", "est versée", E["n_gp3"]),
    ("« Du samedi 5 au mardi 8 décembre, Lyon s'est illuminée : 27 œuvres, vingt sites, des artistes de 14 nationalités. » (page 3)",
     E["gp4"], "B1", "Du samedi 5 au mardi 8 décembre, Lyon ___ (s'illuminer).", "s'est illuminée", E["n_gp4"]),
    ("« Mandy Goudal, Miss Poitou-Charentes, a 38 ans et deux enfants : c'est la candidate la plus âgée du concours. » (page 3)",
     E["gp5"], "B1", "Mandy Goudal est ___ (âgée) du concours.", "la plus âgée", E["n_gp5"]),
    ("« Il est prévu que le Sénat vote l'ensemble du budget le mercredi 9 décembre. » (page 6)",
     E["gp6"], "B2", "Il est prévu que le Sénat ___ (voter) le budget le 9 décembre.", "vote", E["n_gp6"]),
    ("« Si le 49.3 était utilisé, l'opposition déposerait une motion de censure. » (page 6)",
     E["gp7"], "B2", "Si le 49.3 ___ (être utilisé), l'opposition déposerait une motion de censure.", "était utilisé", E["n_gp7"]),
    ("« Lundi 7 décembre, Emmanuel Macron a inauguré six vitraux contemporains à Notre-Dame de Paris. » (page 3)",
     E["gp8"], "A2", "Lundi 7 décembre, Emmanuel Macron ___ (inaugurer) six vitraux contemporains à Notre-Dame de Paris.", "a inauguré", E["n_gp8"]),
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
cf.ex("A2", "改错", "Le Téléthon a recueilli 83 M€.", E["n_cl1"],
      "✗ « Le Téléthon a recueillir 83 M€. »", instr=E["instr_correct"], size=22.5)
cf.ex("B1", "改错", "Les vacances commencent samedi.", E["n_cl2"],
      "✗ « Les vacances commence samedi. »", instr=E["instr_correct"], size=22.5)
cf.ex("B2", "改错", "Si le 49.3 était utilisé, l'opposition déposerait une motion.", E["n_cl3"],
      "✗ « Si le 49.3 était utilisé, l'opposition déposera une motion. »", instr=E["instr_correct"], size=22.5)
cf.ex("B1", "改错", "Miss France a lieu le 12 décembre.", E["n_cl4"],
      "✗ « Miss France a lieu le 13 décembre. »", instr=E["instr_correct"], size=22.5)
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
p.para(rx + 24, ty7 + 84, "Noël et le réveillon. Le bilan de l'année 2026. La reprise de la Ligue 1. Et vos lettres, enfin !", 21, "serif", False, "#cac8ba", rw - 48, 1.45)
p.foot(7)
p.save(f"{OUT}/p7-langue.svg")
print("P7 saved, exercises so far:", len(REG))
