# -*- coding: utf-8 -*-
"""W01 FR core VOL.11 — P3 + P4. Press time 28 Dec 2026."""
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
f.title("Galette mercredi, cinéma mercredi, livres jeudi", 32)
f.byline("Par la rédaction　Niveau de lecture : A2 → B1")
f.para("L'Épiphanie, c'est le mercredi 6 janvier. La galette des rois se partage avant même le jour de l'Épiphanie : beaucoup de familles l'ont déjà tirée le dimanche 3 janvier, et les boulangeries en vendent tout le mois. Au Nord, c'est une pâte feuilletée dorée, garnie de frangipane, la crème d'amande ; au Sud, une brioche en couronne, décorée de fruits confits.")
f.para("Le jeu est simple : une petite fève est cachée dans la galette. Le plus jeune de la famille se cache sous la table et dit qui reçoit chaque part. Celui qui trouve la fève porte la couronne en papier doré et devient le roi ou la reine du jour. Au bureau, entre amis, en classe : on tire les rois, on rit, on recommence la semaine suivante.")
f.para("Et les prix ? À Paris, une part commence à 5,50 euros chez Maison Aleph, une galette pour deux coûte 16 euros chez Dalloyau, et la création du Cheval Blanc, pour six personnes, coûte 69 euros, du 1er au 10 janvier seulement. Une part, une galette, un palace : trois budgets, une même couronne.")
f.para("La meilleure galette du Grand Paris a déjà son nom : début décembre, la Maison Alexine, dans le 10e arrondissement de Paris, a gagné la 39e édition du concours, parmi 174 galettes présentées au jury. Gagner un concours, c'est bien ; être partagée en famille, c'est le vrai prix de la galette.")
f.para("Et au cinéma ? Mercredi 6 janvier, les premiers films de l'année arrivent. Robert Eggers propose « Werwulf : La Bête maudite », un loup-garou dans l'Angleterre médiévale, avec Aaron Taylor-Johnson, Lily-Rose Depp et Willem Dafoe. Danny Boyle propose « Tabloïd », la naissance de la presse à scandale à Londres en 1969, avec Guy Pearce et Jack O'Connell. Hirokazu Kore-eda propose « Le Fils idéal », un enfant robot pour des parents en deuil. Côté français, « En haut de la pile », de Louis-Julien Petit, et « Le Joueur », d'Élie Wajeman avec Pio Marmaï. Les entrées du premier week-end seront ajoutées ici [TO-FILL 2027-01-11].")
f.para("Et les livres ? La rentrée littéraire d'hiver compte 566 titres entre janvier et février, dont 365 romans français et environ 55 premiers romans, selon Livres Hebdo. Mercredi 6 janvier : Brigitte Giraud, « Je n'ai besoin de rien », Jeanne Benameur et Justine Augier. Jeudi 7 : Jean-Baptiste Andrea, « Le Grand Impérial », Tanguy Viel et Monica Sabolo. Une galette, un film, un livre : janvier commence en partageant.")
f.gloss(E["g3"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_vraifaux"])
f.ex("A2", "阅读判断", "Vrai", E["n_vf1"],
     "L'Épiphanie, c'est le mercredi 6 janvier.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Faux", E["n_vf2"],
     "Les soldes durent quatre semaines cette année.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Vrai", E["n_vf3"],
     "Les premiers films de l'année sortent le mercredi 6 janvier.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Faux", E["n_vf4"],
     "On mange la galette seulement le 6 janvier.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Vrai", E["n_vf5"],
     "La rentrée littéraire compte 566 titres, selon Livres Hebdo.", instr="Vrai ou faux ?")
f.bridge(E["bridge_fill3"])
f.ex("B1", "完成句子", "6", E["n_fill27"],
     "L'Épiphanie, c'est le mercredi ___ janvier.")
f.ex("A2", "完成句子", "69", E["n_fill19"],
     "Au Cheval Blanc, une galette pour six coûte ___ euros.")
f.ex("A2", "完成句子", "6", E["n_fill12"],
     "Les premiers films de l'année sortent le ___ janvier.")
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
f.ex("A2", "完成句子", "16", E["n_lyon3"],
     "Chez Dalloyau, une galette pour deux coûte ___ euros.")
f.ex("B1", "完成句子", "gâteau", E["n_lyon4"],
     "La galette des rois est un ___ : on la mange en janvier.")
f.ex("B1", "完成句子", "Maison Alexine", E["n_lyon5"],
     "La meilleure galette du Grand Paris vient de la ___.")
f.ex("A2", "完成句子", "mercredi 6 janvier", E["n_lyon6"],
     "« Werwulf : La Bête maudite » sort le ___.")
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
    ("lun. 4 janv.", "La rentrée des classes"),
    ("mer. 6 janv.", "Épiphanie, soldes, cinéma"),
    ("jeu. 7 janv.", "Livres de la rentrée"),
    ("ven. 8 janv.", "Coupe : premiers matches"),
    ("sam. 9 janv.", "Concarneau – PSG à 21 h"),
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
f.title("Coupe de France : les petits reçoivent les grands", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Les 16es de finale de la Coupe de France commencent le vendredi 8 janvier. À 20 h 45, Nîmes, en National 1, reçoit Montpellier, en Ligue 2 : un derby avancé à la demande de la préfecture du Gard. À 21 heures, Endoume, club régional de Marseille, reçoit Lyon. Samedi 9 janvier, Strasbourg reçoit Le Havre à 15 heures, puis Brest reçoit Rennes, Lens reçoit Auxerre et Lille reçoit Troyes à 18 heures. Le soir, à 21 heures, Concarneau, en Ligue 3, reçoit le PSG.")
f.para("Dimanche 10 janvier, Les Ulis, club régional, affrontent Lorient, et Chambly reçoit Monaco à 15 heures. Le soir, à 21 h 10, Thaon, en National 2, reçoit Marseille, en clair sur France Télévisions. Une place du samedi reste en attente, entre Clermont et le Red Star, pour recevoir Le Mans [TO-FILL 2027-01-08]. Les résultats du week-end seront ajoutés ici [TO-FILL 2027-01-10].")
f.para("Et le week-end dernier ? Après la trêve, la reprise : la Ligue 1 a repris les 2 et 3 janvier pour sa 15e journée, avec Lens – PSG le dimanche à 20 h 45, et le Top 14 a joué sa 14e journée le même week-end. Les résultats et le classement seront dans ce numéro [TO-FILL 2027-01-03].")
f.para("Et le rugby européen ? La Champions Cup joue sa troisième journée du vendredi 8 au dimanche 10 janvier. Samedi 9, La Rochelle joue à Exeter à 16 h 15, Pau au Leinster et Montpellier reçoit Northampton à 18 h 30, Toulouse joue chez le Connacht et le Stade Français reçoit Cardiff à 21 heures. Dimanche 10, le Racing 92 reçoit Bristol à 14 heures, Bordeaux Bègles reçoit le Munster à 16 h 15, et Clermont joue à Sale à 18 h 30.")
f.para("Du football le vendredi, du rugby le samedi, Thaon – Marseille le dimanche soir : le week-end de la Coupe se regarde en famille, une galette à la main.")
f.gloss(E["g4"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read4"])
f.ex("B1", "单选", "A", E["n_mcq1"],
     "Les 16es de finale commencent... A. le vendredi 8 janvier　B. le 4 janvier　C. en février")
f.ex("B1", "单选", "B", E["n_mcq2"],
     "Concarneau – PSG, c'est... A. à 15 h　B. à 21 h　C. à 18 h")
f.ex("B1", "单选", "C", E["n_mcq3"],
     "Le vendredi, le premier match, c'est... A. Concarneau – PSG　B. Thaon – Marseille　C. Nîmes – Montpellier")
f.ex("B1", "单选", "B", E["n_mcq4"],
     "Le derby Nîmes – Montpellier se joue... A. dimanche matin　B. vendredi à 20 h 45　C. samedi à 15 h")
f.ex("B1", "单选", "A", E["n_mcq5"],
     "Toulouse, au rugby, joue... A. chez le Connacht, samedi à 21 h　B. dimanche à 15 h　C. le 4 janvier")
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
f.para("Un petit poucet, c'est une petite équipe qui reçoit un grand club : au football, le ballon va vite, du pied au pied ; au rugby, il avance à la main, de passe en passe, moins vite qu'au football. Les familles viennent au stade, les enfants portent des bonnets, et les commentateurs parlent vite. Pour les lecteurs de français, c'est une leçon gratuite : les mêmes phrases reviennent — « il marque ! », « quel essai ! » — et les noms des villes deviennent familiers.", 23.5)
f.para("Samedi 9 janvier, de 15 heures à 21 heures : football et rugby le même jour. Et dimanche 10 : Thaon – Marseille à 21 h 10, en clair à la télévision.", 23.5)
f.bridge(E["bridge_treve"])
f.head(E["head_debat4"], 25)
f.para("Les petits clubs contre les grands, le même week-end : une belle fête du sport, ou trop de matches en trois jours ? Discutez en classe : deux phrases pour, deux phrases contre.", 23.5)
f.box("PHRASES DU COMMENTATEUR", [
    ("« Allez ! » — " + E["box_allez"] + "　« Quelle action ! » — " + E["box_action"], "serif", False, INK, 21.5, 1.42),
    ("« Il marque ! » — " + E["box_marque"] + "　« C'est gagné ! » — " + E["box_gagne"], "serif", False, INK, 21.5, 1.42),
], tsize=21)
f.end_report()

ix = COLX[3]
image(p, "concarneau.jpg", ix, 200, CW, 300)
cy4 = caption(p, ix, 500, CW, "Le port de Concarneau : samedi à 21 heures, le club de Ligue 3 reçoit le PSG.",
              "Paul Géniaux, domaine public, via Wikimedia Commons")
cy4b = cy4 + 26
p.rect(ix, cy4b, CW, 300, fill=BOX)
p.text(ix + 22, cy4b + 40, E["head_chiffres"], 23, "sans", True, OLIVE)
p.para(ix + 22, cy4b + 78, "Vendredi 8 : Nîmes – Montpellier à 20 h 45. Samedi 9 : Concarneau – PSG à 21 h.", 21.5, "serif", False, INK, CW - 44, 1.42)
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
p.para(ix + 22, sy4 + 80, "Du 8 au 10 janvier : la Coupe de France et la Champions Cup. Du 15 au 17 : la Ligue 1 revient.", 21.5, "serif", False, INK, CW - 44, 1.42)
mf = Flow(p, [(ix, CW)], sy4 + 218 + 30, 2560, tag="P4-micro")
mf.head(E["head_micro"], 24)
mf.bridge(E["bridge_micro4"])
mf.ex("B1", "完成句子", "9", E["n_micro4a"],
      "Concarneau reçoit le PSG le samedi ___ janvier.", size=22)
mf.ex("B1", "完成句子", "20 h 45", E["n_micro4b"],
      "Nîmes – Montpellier commence vendredi à ___.", size=22)
mf.ex("B1", "完成句子", "21 h", E["n_micro4c"],
      "Concarneau – PSG commence samedi à ___.", size=22)
mf.ex("A2", "完成句子", "21 h 10", E["n_micro4d"],
      "Thaon – Marseille commence dimanche à ___.", size=22)
mf.ex("B1", "完成句子", "janvier", E["n_micro4e"],
      "La Coupe se joue au début du mois de ___.", size=22)
mf.ex("B1", "完成句子", "rugby", E["n_micro4f"],
      "La Champions Cup, c'est la coupe d'Europe de ___.", size=22)
mf.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
