# -*- coding: utf-8 -*-
"""W52 FR core VOL.9 — P1 + P2. Issue week Mon 21 - Sun 27 Dec 2026.
Press time 14 Dec 2026."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, E["vol_line"], 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, E["strapline_mid"], 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMAINE DU 21 DÉCEMBRE AU 27 DÉCEMBRE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Le Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, E["subtitle"], 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "LE JOURNAL DES APPRENANTS DE FRANÇAIS — LIRE LA VRAIE VIE, EN FRANÇAIS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "NOËL, LE PONT ET LES CADEAUX", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Vendredi 25 décembre : trois jours de week-end.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, E["band_r1"], 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, E["band_r2"], 18, "sans", False, GOOSE, anchor="end")

p.text(975, 612, E["badge"], 16, "sans", False, GREY, anchor="middle")

hy = 610
p.text(MX, hy + 26, E["kicker"], 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Noël un vendredi : moins de cadeaux", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Par la rédaction du Lucerna　Niveau de lecture : A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1812, tag="P1-headline")
f.para("Cette année, Noël tombe un vendredi. Le jeudi 24 décembre au soir, c'est le réveillon ; le vendredi 25, jour férié, commence un week-end de trois jours, jusqu'au dimanche 27. Les vacances scolaires, elles, ont commencé le samedi 19 décembre, pour toutes les zones, jusqu'au lundi 4 janvier. Le samedi 26 n'est férié qu'en Alsace-Moselle : dans le Bas-Rhin, le Haut-Rhin et la Moselle.")
f.para("Et les cadeaux ? Les Français prévoient sept cadeaux en moyenne, contre neuf l'an dernier. C'est le résultat du baromètre Cofidis et CSA Research, publié le 4 novembre : 1 009 personnes de 18 ans et plus, interrogées en ligne du 6 au 8 octobre. Le budget moyen monte à 581 euros, 90 euros de plus qu'en 2025 ; le budget médian est de 400 euros.")
f.para("Moins de cadeaux, mais plus chers : 340 euros pour les cadeaux, 132 euros pour les repas, 33 euros pour les transports. Et 62 % des Français craignent que le contexte économique pèse sur leurs fêtes, contre 48 % l'an dernier. On achète moins, on choisit mieux — et on compare les prix avant d'acheter. La suite, page 6.")
f.para("À Strasbourg, le marché de Noël ferme le jeudi 24 décembre à 18 heures. Huit marchés occupent la Grande Île depuis le 27 novembre ; le plus connu, le Christkindelsmärik, est place Broglie. Le 25 décembre, les chalets sont fermés : la fête se vit en famille. Suite en page 3.")
f.para("Une semaine en quatre temps : le solstice lundi 21, le cinéma mercredi 23, le réveillon jeudi 24, et le rugby dimanche 27 — sept matches le même jour. Le football, lui, fait une pause. Suite en pages 2 et 4.")
f.gloss(E["g1"])
f.box(E["dates_box_title"], [
    ("lun. 21 déc. — le solstice, à 21 h 50", "serif", False, INK, 21.5, 1.4),
    ("jeu. 24 déc. — le réveillon, le soir", "serif", False, INK, 21.5, 1.4),
    ("ven. 25 déc. — Noël, jour férié", "serif", False, INK, 21.5, 1.4),
], pad=14)
f.head(E["head_avous"], 25)
f.ex("A2", "完成句子", "581", E["n_telethon"],
     "Le budget moyen de Noël est de ___ euros.", size=21.5)
f.ex("A2", "完成句子", "340", E["n_deficit5"],
     "Pour les cadeaux, on prévoit ___ euros en moyenne.", size=21.5)
f.ex("A2", "完成句子", "25", E["n_delai17"],
     "Noël, cette année, c'est le vendredi ___ décembre.", size=21.5)
f.ex("B1", "完成句子", "7", E["n_psg32"],
     "Les Français prévoient ___ cadeaux en moyenne.", size=21.5)
f.ex("B1", "完成句子", "62", E["n_buts21"],
     "___ % des Français craignent pour leurs fêtes.", size=21.5)
f.ex("B1", "完成句子", "18 h", E["n_toulouse20"],
     "À Strasbourg, le marché ferme le 24 décembre à ___.", size=21.5)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "CETTE SEMAINE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "JOUR PAR JOUR", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, E["agenda_sub"], 19, "sans", False, GREY)
agenda = [
    ("lun. 21", "Le solstice d'hiver"),
    ("mar. 22", "Les derniers colis"),
    ("mer. 23", "Cinéma : films des fêtes"),
    ("jeu. 24", "Réveillon en famille"),
    ("ven. 25", "Noël, jour férié"),
    ("sam. 26", "Férié en Alsace-Moselle"),
    ("dim. 27", "Rugby : sept matches"),
]
byy = gy + 150
for d, t in agenda:
    p.text(gx + 22, byy + 22, d, 21, "sans", True, OLIVE)
    p.text(gx + 118, byy + 22, t, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "Le 1er janvier tombe aussi", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "un vendredi, cette année.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, E["agenda_note"], 19, "sans", False, GREY)

sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, E["sommaire_title"], 24, "sans", True, OLIVE)
som = [
    ("p.2", "Solstice, colis, soldes", "A2"),
    ("p.3", "Marchés, bûche, cinéma", "A2→B1"),
    ("p.4", "Rugby, foot en pause, ski", "B1"),
    ("p.5", "Miss France et cinéma", "B1"),
    ("p.6", "Sondages et chiffres", "B2"),
    ("p.7", "Les mots de Noël", "A2→B2"),
    ("p.8", "Exercices et réponses", "tous"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "LE MOT DE LA SEMAINE", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« un pont »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "un long week-end : le vendredi férié, puis le samedi et le dimanche.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, E["mot_gloss"], 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "colmar-noel.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Le sapin du marché de Noël de Colmar : les chalets, les lumières — et la dernière semaine avant Noël.",
        "Tangopaso, domaine public, via Wikimedia Commons")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-budget")
f2.head(E["head_budget3"], 23)
f2.para("Vendredi 25 décembre, Noël est un jour férié.", 21)
f2.para("Le budget moyen monte à 581 euros, le médian à 400.", 21)
f2.para("Sept cadeaux en moyenne, contre neuf l'an dernier. (page 6)", 21)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 460, fill=BOX)
p.text(bx + 22, 1914, E["head_enbref"], 24, "sans", True, OLIVE)
brefs = [
    ("MISS FRANCE", "Shana Mendes, 19 ans, élue le 12 décembre. (page 5)"),
    ("RUGBY", "Dimanche 27 : sept matches, de 14 h à 21 h 05. (page 4)"),
    ("CINÉMA", "Mercredi 23 : les films des fêtes arrivent. (page 3)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 48, b, 19.5, "serif", False, INK, CW - 44, 1.36) + 6

qy = 2348
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, E["head_quiz"], 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, E["quiz_sub"], 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "单选", "B", E["n_q1"],
      "Noël, cette année, c'est... A. jeudi 24　B. vendredi 25　C. samedi 26", size=21)
qf.ex("A2", "单选", "A", E["n_q2"],
      "Le budget moyen de Noël... A. 581 euros　B. 400 euros　C. 491 euros", size=21)
qf.ex("A2", "单选", "B", E["n_q3"],
      "Les cadeaux, en moyenne... A. 9　B. 7　C. 12", size=21)
qf.ex("A2", "单选", "C", E["n_q4"],
      "Le rugby du Boxing Day, c'est... A. vendredi 25　B. samedi 26　C. dimanche 27", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-une.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 =================
CURPAGE[0] = 2
p = BSPage4()
p.band(E["band_p2"], "Le Lucerna", E["band_p2_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("La nuit la plus longue, puis Noël", 32)
f.byline("Par la rédaction　Niveau de lecture : A2")
f.para("Lundi 21 décembre, le solstice d'hiver commence à 21 h 50, heure de Paris. C'est le jour le plus court de l'année : à Paris, le soleil brille environ huit heures et quart. À Lille, moins de huit heures ; à Marseille, environ neuf heures. Après le 21, les jours rallongent, d'abord le soir, quelques secondes chaque jour.")
f.para("Et les colis ? Pour recevoir un cadeau avant Noël, il fallait envoyer tôt : le lundi 21 décembre était le dernier jour pour les colis ordinaires en bureau de poste, le mardi 22 pour l'express, selon La Poste. Après, c'était trop tard : le cadeau arrive après la fête. Vérifiez les délais avant d'envoyer, et gardez le numéro de suivi.")
f.para("Et la table du réveillon ? Les prix ne bougent pas tous dans le même sens : la dinde monte, le foie gras baisse un peu, la bûche reste le dessert de la fête. On compare, on choisit, on prépare la liste avant le jeudi 24. Le repas de fête coûte en moyenne 132 euros, selon le baromètre Cofidis et CSA Research (page 1).")
f.para("Et après Noël ? Il est prévu que les soldes commencent le mercredi 6 janvier, à 8 heures, pour quatre semaines. En Lorraine — Meurthe-et-Moselle, Meuse, Moselle et Vosges — elles commencent dès le lundi 4 janvier, jour de la rentrée des classes. La semaine de Noël est donc aussi la semaine où l'on attend les prix qui baissent.")
f.para("Et le samedi 26 décembre ? Ce n'est pas un jour férié partout : seulement dans le Bas-Rhin, le Haut-Rhin et la Moselle, où le droit local garde ce jour de fête. Ailleurs, on échange un cadeau, on se repose, on prépare le dimanche de rugby. Et le vendredi 1er janvier, jour férié lui aussi, ouvre un autre week-end de trois jours.")
f.para("Une nuit très longue, des colis à envoyer, une table à préparer : la semaine de Noël commence avec des dates et des mots nouveaux. Et vous, que ferez-vous le 25 décembre ?")
f.gloss(E["g2"])
f.head("LA SEMAINE EN CHIFFRES", 25)
f.para("Quatre rendez-vous, une seule semaine : le solstice lundi, le cinéma mercredi, le réveillon jeudi, Noël vendredi. Puis le rugby dimanche : sept matches, de 14 heures à 21 h 05, pour finir la semaine en famille, devant la télévision.", 23.5)
f.para("581 euros de budget moyen, 400 euros de budget médian : la moitié des Français prévoit moins de 400 euros. La moyenne monte, la médiane raconte une autre histoire — page 6 explique la différence, avec les chiffres.", 23.5)
f.bridge(E["bridge_valise"])
f.end_report()

ix = COLX[3]
image(p, "serre-chevalier.jpg", ix, 200, CW, 300)
cy3 = caption(p, ix, 500, CW, "Serre Chevalier, dans les Alpes : la neige des vacances, pour les skieurs de Noël.",
              "Domaine public, via Wikimedia Commons")
sav = ["Le solstice : lundi 21 décembre, à 21 h 50, heure de Paris.",
       "Les soldes : mercredi 6 janvier, à 8 heures ; le 4 en Lorraine.",
       "Le 26 décembre n'est férié qu'en Alsace-Moselle."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 50
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LE SAVIEZ-VOUS ?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Et vous ? Racontez votre réveillon en deux phrases : un cadeau, un repas, ou un film ? Les meilleurs textes paraîtront dans le VOL.10 (page 7)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(E["etvous_note"], "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, E["head_etvous"], 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, E["etvous_note"], 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1570
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, E["head_date"], 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, E["date_sub"], 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 66
for line in [
    ("lundi 21 décembre", E["date_14"]),
    ("mardi 22 décembre", E["date_15"]),
    ("mercredi 23 décembre", E["date_16"]),
    ("jeudi 24 décembre", E["date_17"]),
    ("vendredi 25 décembre", E["date_18"]),
    ("samedi 26 décembre", E["date_19"]),
    ("dimanche 27 décembre", E["date_20"]),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 330, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 34
p.para(lx, ly + 24, "Exemples : Le lundi 21 décembre, le solstice commence.　Jeudi 24 décembre, c'est le réveillon.　Vendredi 25 décembre, Noël est un jour férié.", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

ey = dy + 356
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, E["head_p2ex"], 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, E["p2ex_sub"], 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　QUELLE DATE ?", 25)
e.bridge(E["bridge_dates"])
e.ex("A2", "完成句子", "lundi", E["n_mardi15"],
     "Le solstice d'hiver commence ___ 21 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "jeudi", E["n_jeudi17"],
     "Le réveillon, c'est ___ 24 décembre au soir.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "vendredi", E["n_vendredi18"],
     "Noël tombe ___ 25 décembre, cette année.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "dimanche", E["n_samedi19"],
     "Le rugby du Boxing Day, c'est ___ 27 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.head("B　LE FUTUR PROCHE", 25)
e.bridge(E["bridge_smic"])
e.ex("A2", "句型转换", "Le marché va fermer.", E["n_futur1"],
     "Jeudi, le marché (fermer). → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Nous allons fêter Noël.", E["n_futur2"],
     "À Noël, nous (fêter). → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Tu vas prendre le train.", E["n_futur3"],
     "Pour Noël, tu (prendre) le train. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("B1", "句型转换", "Vous allez partir en vacances.", E["n_futur4"],
     "Samedi, vous (partir) en vacances. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.head("C　COMPRÉHENSION", 25)
e.bridge(E["bridge_read2"])
e.ex("A2", "单选", "C", E["n_comp1"],
     "Le solstice, c'est... A. le 24 déc.　B. le 25 déc.　C. le 21 déc. à 21 h 50", size=21, gap=7)
e.ex("A2", "单选", "B", E["n_comp2"],
     "Les soldes commencent... A. le 26 déc.　B. le 6 janvier　C. le 25 déc.", size=21, gap=7)
e.ex("A2", "单选", "C", E["n_comp3"],
     "Le 26 décembre est férié... A. partout　B. à Paris　C. en Alsace-Moselle", size=21, gap=7)
e.head("D　LES MOTS", 25)
e.match_set("A2", "词汇配对",
            ["un pont", "le solstice", "les soldes", "les étrennes"],
            ["un long week-end", "le jour le plus court de l'année",
             "les prix baissent en magasin", "les cadeaux du Nouvel An"],
            ["a", "b", "c", "d"],
            [E["m_prime"], E["m_epidemie"], E["m_preavis"], E["m_etrennes"]],
            instr=E["instr_match"])
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vie.svg")
print("P2 saved, exercises so far:", len(REG))
