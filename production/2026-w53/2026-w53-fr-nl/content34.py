# -*- coding: utf-8 -*-
"""W53 FR core VOL.10 — P3 + P4. Press time 21 Dec 2026."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 =================
CURPAGE[0] = 3
p = BSPage4()
p.band(E["band_p3"], "Le Lucerna", E["band_p3_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P3-main")
f.title("La galette arrive avant les rois, le cinéma aussi", 32)
f.byline("Par la rédaction　Niveau de lecture : A2 → B1")
f.para("L'Épiphanie, c'est le mercredi 6 janvier. Mais la galette des rois n'attend pas : dès le lundi 28 décembre, les premières galettes arrivent dans les boulangeries de Paris. La galette se partage avant même le jour de l'Épiphanie. Au Nord, c'est une pâte feuilletée dorée, garnie de frangipane, la crème d'amande ; au Sud, une brioche en couronne, décorée de fruits confits.")
f.para("Le jeu est simple : une petite fève est cachée dans la galette. Le plus jeune de la famille se cache sous la table et dit qui reçoit chaque part. Celui qui trouve la fève porte la couronne en papier doré et devient le roi ou la reine du jour. On tire les rois, on rit, on recommence la semaine suivante.")
f.para("Et les prix ? À Paris, une galette pour six personnes peut coûter 39 euros dans une grande maison, et les palaces montent à 60, 69 ou 80 euros. À Bordeaux, une galette à la frangipane coûte 15 euros pour quatre personnes, 22,50 euros pour six, dès le jeudi 31 décembre — mais la boutique ferme le 1er janvier. Deux galettes, deux budgets, une même couronne.")
f.para("La meilleure galette du Grand Paris a déjà son nom : début décembre, la Maison Alexine, dans le 10e arrondissement de Paris, a gagné la 39e édition du concours, parmi 174 galettes présentées au jury. Gagner un concours, c'est bien ; être mangée en famille, c'est le vrai prix de la galette.")
f.para("Et au cinéma ? Mercredi 30 décembre, les dernières sorties de films de l'année arrivent. La comédie « Avis de tempête », de Ludovic Bernard, réunit Christian Clavier en André Malraux et Elsa Zylberstein, autour de la Joconde perdue en voyage. Le thriller « L'Homme qui s'envola », d'Olivier Ducray, réunit Charlotte Gainsbourg et Yvan Attal. Nanni Moretti propose « Les Cœurs affamés », avec Louis Garrel et Jasmine Trinca, et le film d'animation japonais « Un monde entre nous » raconte vingt-cinq ans d'amitié. Les entrées du premier week-end seront ajoutées ici [TO-FILL 2027-01-04].")
f.para("Paris, Bordeaux, le Nord et le Sud : une galette, une fève, une couronne — et l'année commence en partageant.")
f.gloss(E["g3"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_vraifaux"])
f.ex("A2", "阅读判断", "Vrai", E["n_vf1"],
     "L'Épiphanie, c'est le mercredi 6 janvier.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Faux", E["n_vf2"],
     "Le 31 décembre est un jour férié en France.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Vrai", E["n_vf3"],
     "Les derniers films de l'année sortent le mercredi 30 décembre.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Faux", E["n_vf4"],
     "On mange la galette seulement le 6 janvier.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Vrai", E["n_vf5"],
     "46 % des Français envisagent un mois sans alcool.", instr="Vrai ou faux ?")
f.bridge(E["bridge_fill3"])
f.ex("B1", "完成句子", "6", E["n_fill27"],
     "L'Épiphanie, c'est le mercredi ___ janvier.")
f.ex("A2", "完成句子", "39", E["n_fill19"],
     "À Paris, une galette pour six peut coûter ___ euros.")
f.ex("A2", "完成句子", "30", E["n_fill12"],
     "Les derniers films de l'année sortent le ___ décembre.")
f.ex("B1", "完成句子", "174", E["n_fill16"],
     "La Maison Alexine a gagné parmi ___ galettes présentées au jury.")
f.bridge(E["bridge_neg"])
f.ex("B1", "句型转换", "La galette n'attend jamais le 6 janvier.", E["n_neg1"],
     "(jamais) La galette attend le 6 janvier. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "Le cinéma ne sort jamais de films le lundi.", E["n_neg2"],
     "(jamais) Le cinéma sort des films le lundi. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "La galette n'est pas un plat salé.", E["n_neg3"],
     "(pas) La galette est un plat salé. → ___", instr=E["instr_rewrite"])
f.head(E["head_dieppe_ex"], 25)
f.bridge(E["bridge_dieppe"])
f.ex("A2", "完成句子", "fève", E["n_lyon1"],
     "Dans la galette, on cache une petite ___.")
f.ex("B1", "完成句子", "6", E["n_lyon2"],
     "L'Épiphanie a lieu le ___ janvier.")
f.ex("A2", "完成句子", "15", E["n_lyon3"],
     "À Bordeaux, une galette pour quatre coûte ___ euros.")
f.ex("B1", "完成句子", "gâteau", E["n_lyon4"],
     "La galette des rois est un ___ : on la mange en janvier.")
f.ex("B1", "完成句子", "Maison Alexine", E["n_lyon5"],
     "La meilleure galette du Grand Paris vient de la ___.")
f.ex("A2", "完成句子", "mercredi 30 décembre", E["n_lyon6"],
     "« Avis de tempête » sort le ___.")
f.end_report()

ix = COLX[3]
image(p, "galette.jpg", ix + 61, 200, 300, 227)
cy3 = caption(p, ix + 61, 427, 300, "Une galette des rois à la frangipane, déjà coupée en parts : qui trouvera la fève ?",
              "Syced, CC0, via Wikimedia Commons")
by3 = cy3 + 22
p.rect(ix, by3, CW, 452, fill=BOX)
p.text(ix + 22, by3 + 40, E["head_mots_fetes"], 23, "sans", True, OLIVE)
mots = E["mots_fetes"]
yy3 = by3 + 82
for m in mots:
    p.text(ix + 22, yy3, m, 21.5, "serif", False, INK)
    yy3 += 37
zy3 = by3 + 452 + 26
p.rect(ix, zy3, CW, 300, fill="#f0eee5")
p.text(ix + 22, zy3 + 40, E["head_zoom"], 22, "sans", True, OLIVE)
p.para(ix + 22, zy3 + 78, "Une fève cachée, une couronne en papier : le plus jeune distribue les parts sous la table.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, zy3 + 190, E["zoom_note"], 20, "sans", False, GREY, CW - 44, 1.4)
dy3 = zy3 + 300 + 26
p.rect(ix, dy3, CW, 380, fill=BOX)
p.text(ix + 22, dy3 + 40, E["head_dates3"], 23, "sans", True, OLIVE)
dates3 = [
    ("lun. 28 déc.", "La galette arrive"),
    ("mer. 30 déc.", "Cinéma : derniers films"),
    ("jeu. 31 déc.", "Saint-Sylvestre à Paris"),
    ("ven. 1er janv.", "Jour de l'An, férié"),
    ("mer. 6 janv.", "Épiphanie et soldes"),
]
yy3 = dy3 + 84
for d, t in dates3:
    p.text(ix + 22, yy3, d, 19.5, "sans", True, OLIVE)
    p.text(ix + 168, yy3, t, 18.5, "serif", False, INK)
    yy3 += 42
p.para(ix + 22, yy3 + 20, E["dates3_note"], 19.5, "sans", False, GREY, CW - 44, 1.4)
py3 = dy3 + 380 + 30
p.text(ix, py3 + 24, "POUR OU CONTRE ?", 23, "sans", True, OLIVE)
p.hline(ix, ix + CW, py3 + 38, OLIVE, 2)
p.para(ix, py3 + 74, "Une galette à la frangipane, ou la brioche du Sud ? Écrivez votre avis en deux phrases pour le courrier des lecteurs (page 7).", 20.5, "serif", False, INK, CW, 1.4)
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 =================
CURPAGE[0] = 4
p = BSPage4()
p.band(E["band_p4"], "Le Lucerna", E["band_p4_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("La Ligue 1 et le Top 14 reviennent le même week-end", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Après la trêve hivernale, la Ligue 1 reprend pour sa 15e journée. Samedi 2 janvier, Brest reçoit Marseille à 17 heures, puis quatre matches se jouent à 21 heures, dont le derby de la Côte d'Azur, Monaco – Nice. Dimanche 3 janvier, Le Mans reçoit Lyon à 15 heures ; Lille reçoit Strasbourg et Paris FC reçoit Le Havre à 17 h 15, et le week-end se termine : dimanche 3 janvier, Lens reçoit le PSG à 20 h 45, au stade Bollaert.")
f.para("Avant la trêve, le PSG était en tête du classement avec 35 points, devant Marseille, deuxième. Mais une trêve change tout : les jambes sont reposées, les stades sont pleins, et le premier week-end de janvier se joue sous les projecteurs. Les résultats des 2 et 3 janvier seront dans ce numéro [TO-FILL 2027-01-03].")
f.para("Et le rugby ? Le Top 14 joue aussi le même week-end, pour sa 14e journée, juste après le Boxing Day du dimanche 27 décembre. Samedi 2 janvier, six matches, dont La Rochelle – Pau à 14 h 30 et Bayonne – Toulouse à 21 heures, en nocturne à Jean-Dauger. Dimanche 3 janvier, Toulon – Montpellier ferme le week-end à 21 h 05. Les résultats seront ajoutés ici [TO-FILL 2027-01-03].")
f.para("La semaine dernière, deux trophées pour la France : le mercredi 16 décembre, le PSG a gagné la Coupe intercontinentale, 2 à 0 contre les Mamelodi Sundowns, avec des buts de Ferran Torres et de Quentin Ndjantou. Et le dimanche 20 décembre, les Bleues du handball sont devenues championnes d'Europe, 28 à 18 contre l'Allemagne, leur deuxième titre après 2018.")
f.para("Du football le samedi, du rugby le samedi soir, Lens – PSG le dimanche : le premier week-end de l'année, en France, se regarde en famille, après le compte à rebours.")
f.gloss(E["g4"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read4"])
f.ex("B1", "单选", "A", E["n_mcq1"],
     "La Ligue 1 reprend... A. le samedi 2 janvier　B. le 31 décembre　C. en février")
f.ex("B1", "单选", "B", E["n_mcq2"],
     "Lens – PSG, c'est... A. à 17 h　B. à 20 h 45　C. à 15 h")
f.ex("B1", "单选", "C", E["n_mcq3"],
     "Le premier match du samedi, c'est... A. Lens – PSG　B. Monaco – Nice　C. Brest – Marseille")
f.ex("B1", "单选", "B", E["n_mcq4"],
     "Le derby Monaco – Nice se joue... A. dimanche matin　B. samedi à 21 h　C. vendredi soir")
f.ex("B1", "单选", "A", E["n_mcq5"],
     "Bayonne – Toulouse, au rugby, c'est... A. samedi à 21 h　B. dimanche à 15 h　C. le 1er janvier")
f.bridge(E["bridge_match4"])
f.match_set("B1", "词汇配对",
            ["la reprise", "un derby", "un essai", "la trêve"],
            ["le retour des matches après la pause", "un match entre deux rivaux proches",
             "cinq points au rugby", "la pause des fêtes"],
            ["a", "b", "c", "d"],
            [E["m_pivot"], E["m_ailier"], E["m_derby"], E["m_gardien"]],
            instr=E["instr_match"])
f.bridge(E["bridge_comp4"])
f.ex("B1", "完成句子", "moins vite", E["n_comp4a"],
     "Au rugby, le ballon va ___ (vite) qu'au football. (moins)")
f.ex("B1", "完成句子", "plus grand", E["n_comp4b"],
     "Paris est ___ (grand) qu'un village.")
f.ex("B1", "完成句子", "moins longue", E["n_comp4c"],
     "La trêve est ___ (longue) que la saison. (moins)")
if f.ci < 2:
    f.ci = 2
    f.y = 200
f.head(E["head_foot"], 25)
f.para("La reprise, c'est le retour des matches après la trêve : au football, le ballon va vite, du pied au pied ; au rugby, il avance à la main, de passe en passe, moins vite qu'au football. Les familles viennent au stade, les enfants portent des bonnets, et les commentateurs parlent vite. Pour les lecteurs de français, c'est une leçon gratuite : les mêmes phrases reviennent — « il marque ! », « quel essai ! » — et les noms des villes deviennent familiers.", 23.5)
f.para("Samedi 2 janvier, de 14 h 30 à 21 heures : rugby et football le même jour. Et dimanche 3 : Lens – PSG à 20 h 45, puis Toulon – Montpellier à 21 h 05.", 23.5)
f.bridge(E["bridge_treve"])
f.head(E["head_debat4"], 25)
f.para("Le football et le rugby le même week-end : une belle fête du sport, ou trop de matches en deux jours ? Discutez en classe : deux phrases pour, deux phrases contre.", 23.5)
f.box("PHRASES DU COMMENTATEUR", [
    ("« Allez ! » — " + E["box_allez"] + "　« Quelle action ! » — " + E["box_action"], "serif", False, INK, 21.5, 1.42),
    ("« Il marque ! » — " + E["box_marque"] + "　« C'est gagné ! » — " + E["box_gagne"], "serif", False, INK, 21.5, 1.42),
], tsize=21)
f.end_report()

ix = COLX[3]
image(p, "lens-psg.jpg", ix, 200, CW, 300)
cy4 = caption(p, ix, 500, CW, "Un joueur du PSG à Bollaert, lors d'un Lens – PSG d'archive, en septembre 2020 : dimanche, les deux équipes se retrouvent.",
              "Supporterhéninois, CC0, via Wikimedia Commons")
cy4b = cy4 + 26
p.rect(ix, cy4b, CW, 300, fill=BOX)
p.text(ix + 22, cy4b + 40, E["head_chiffres"], 23, "sans", True, OLIVE)
p.para(ix + 22, cy4b + 78, "Samedi 2 janvier : Brest – Marseille à 17 h, Monaco – Nice à 21 h. Dimanche 3 : Lens – PSG à 20 h 45.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, cy4b + 232, E["chiffres_note"], 21.5, "serif", False, INK, CW - 44, 1.42)
vy = cy4b + 300 + 26
p.rect(ix, vy, CW, 416, fill="#f0eee5")
p.text(ix + 22, vy + 40, E["head_mots_tennis"], 23, "sans", True, OLIVE)
mots4 = E["mots_tennis"]
yy4 = vy + 82
for m in mots4:
    p.text(ix + 22, yy4, m, 21.5, "serif", False, INK)
    yy4 += 37
sy4 = vy + 416 + 26
p.rect(ix, sy4, CW, 218, fill=BOX)
p.text(ix + 22, sy4 + 40, E["head_asuivre"], 23, "sans", True, OLIVE)
p.para(ix + 22, sy4 + 80, "Week-end du 2-3 janvier : la Ligue 1 et le Top 14 reprennent. Les 9 et 10 janvier : la Coupe de France.", 21.5, "serif", False, INK, CW - 44, 1.42)
mf = Flow(p, [(ix, CW)], sy4 + 218 + 30, 2560, tag="P4-micro")
mf.head(E["head_micro"], 24)
mf.bridge(E["bridge_micro4"])
mf.ex("B1", "完成句子", "3", E["n_micro4a"],
      "Lens reçoit le PSG le dimanche ___ janvier.", size=23)
mf.ex("B1", "完成句子", "17 h", E["n_micro4b"],
      "Brest – Marseille commence samedi à ___.", size=23)
mf.ex("B1", "完成句子", "20 h 45", E["n_micro4c"],
      "Lens – PSG commence dimanche à ___.", size=23)
mf.ex("A2", "完成句子", "21 h", E["n_micro4d"],
      "Bayonne – Toulouse commence samedi à ___.", size=23)
mf.ex("B1", "完成句子", "janvier", E["n_micro4e"],
      "La Ligue 1 reprend au début du mois de ___.", size=23)
mf.ex("B1", "完成句子", "rugby", E["n_micro4f"],
      "Le Top 14, c'est le championnat de ___.", size=23)
mf.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
