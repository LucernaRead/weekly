# -*- coding: utf-8 -*-
"""W48 FR core VOL.5 — P3 + P4. Press time 16 Nov 2026."""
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
f.title("Strasbourg, capitale de Noël", 32)
f.byline("Par la rédaction　Niveau de lecture : A2 → B1")
f.para("Vendredi 27 novembre, à 14 heures, Strasbourg ouvre son marché de Noël : le plus ancien de France, depuis 1570. Sur la place Broglie, le Christkindelsmärik — le marché de l'Enfant Jésus — ouvre ses chalets : des bredeles, des décorations, du vin chaud. La ville s'appelle « capitale de Noël », et la fête dure jusqu'au 24 décembre.")
f.para("Pourquoi le plus ancien ? L'histoire commence en 1570 : à Strasbourg, on vend déjà des cadeaux de Noël sur la place. Puis le marché grandit, d'année en année, de place en place : la place Broglie, la place de la Cathédrale, la place Kléber et son Grand Sapin. Aujourd'hui, c'est toute la ville qui s'illumine, et des visiteurs viennent de toute l'Europe.")
f.para("On y vend quoi ? Du vin chaud, d'abord, et des bredeles, les petits biscuits de Noël d'Alsace. Puis des décorations, des bougies, des jouets en bois, des produits artisanaux. Les chalets sont ouverts tous les jours, de 11 h 30 à 21 heures. Le 24 décembre, ils ferment à 18 heures : c'est la veille de Noël, on rentre en famille.")
f.para("Et ailleurs ? À Colmar, le marché ouvre dès lundi 23 novembre, jusqu'au 29 décembre. Dans toute l'Alsace, les villes s'illuminent à la fin de novembre. Le marché de Noël, c'est aussi une leçon de français : un chalet, un sapin, une couronne, une étoile — quatre mots pour une seule fête.")
f.para("Dimanche 29 novembre, c'est le premier dimanche de l'Avent : quatre semaines avant Noël, on allume la première bougie de la couronne. Noël, cette année, tombe un vendredi, le 25 décembre — quatre semaines après le Black Friday. Entre les deux, une seule question : acheter, ou offrir ?")
f.para("Un marché, une couronne, une bougie : Strasbourg, c'est la France qui se prépare à Noël. Santé — avec un vin chaud, et avec modération !")
f.gloss(E["g3"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_vraifaux"])
f.ex("A2", "阅读判断", "Vrai", E["n_vf1"],
     "Le marché de Strasbourg existe depuis 1570.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Faux", E["n_vf2"],
     "Le marché ouvre le 25 novembre.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Vrai", E["n_vf3"],
     "Le marché ferme le 24 décembre.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Faux", E["n_vf4"],
     "Le Christkindelsmärik est place de la Cathédrale.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Vrai", E["n_vf5"],
     "Un bredele, c'est un petit biscuit de Noël.", instr="Vrai ou faux ?")
f.bridge(E["bridge_fill3"])
f.ex("B1", "完成句子", "vin chaud", E["n_gerbe"],
     "On boit du ___ au marché de Noël.")
f.ex("A2", "完成句子", "1570", E["n_bleuet"],
     "Le marché de Strasbourg existe depuis ___.")
f.ex("A2", "完成句子", "14", E["n_quais"],
     "Le marché ouvre à ___ heures, vendredi 27 novembre.")
f.ex("B1", "完成句子", "24", E["n_grills"],
     "Le marché ferme le ___ décembre.")
f.bridge(E["bridge_neg"])
f.ex("B1", "句型转换", "Le marché n'ouvre jamais avant le 27 novembre.", E["n_neg1"],
     "(jamais) Le marché ouvre avant le 27 novembre. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "Le marché ne ferme jamais après Noël.", E["n_neg2"],
     "(jamais) Le marché ferme après Noël. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "Le marché n'est pas un marché d'été.", E["n_neg3"],
     "(pas) Le marché est un marché d'été. → ___", instr=E["instr_rewrite"])
f.head(E["head_dieppe_ex"], 25)
f.bridge(E["bridge_dieppe"])
f.ex("A2", "完成句子", "25", E["n_56e"],
     "Noël, c'est le ___ décembre.")
f.ex("B1", "完成句子", "29", E["n_samedi14"],
     "Le premier dimanche de l'Avent, c'est le ___ novembre.")
f.ex("A2", "完成句子", "21", E["n_colbert"],
     "Le marché est ouvert de 11 h 30 à ___ heures.")
f.ex("B1", "单选", "B", E["n_coquille"],
     "Le vin chaud, c'est... A. un biscuit　B. une boisson chaude　C. un jouet")
f.ex("B1", "完成句子", "23", E["n_14h"],
     "À Colmar, le marché ouvre le ___ novembre.")
f.ex("A2", "完成句子", "bredeles", E["n_libre"],
     "Pour accompagner le vin chaud : des ___.")
f.end_report()

ix = COLX[3]
image(p, "strasbourg-munster.jpg", ix + 61, 200, 300, 468)
cy3 = caption(p, ix + 61, 668, 300, "Strasbourg, autrefois : la cathédrale au-dessus de la ville, avant les lumières de Noël.",
              "Carte postale ancienne, domaine public")
by3 = cy3 + 22
p.rect(ix, by3, CW, 452, fill=BOX)
p.text(ix + 22, by3 + 40, E["head_mots_fetes"], 21, "sans", True, OLIVE)
mots = E["mots_fetes"]
yy3 = by3 + 82
for m in mots:
    p.text(ix + 22, yy3, m, 21.5, "serif", False, INK)
    yy3 += 37
zy3 = by3 + 452 + 26
p.rect(ix, zy3, CW, 476, fill="#f0eee5")
p.text(ix + 22, zy3 + 40, E["head_zoom"], 22, "sans", True, OLIVE)
illus_flame(p, ix + 22, zy3 + 58, s=0.85)
p.para(ix + 70, zy3 + 78, "1570 : le premier marché de Noël. 2026 : 456 ans plus tard, la fête continue.", 21.5, "serif", False, INK, CW - 92, 1.42)
p.para(ix + 22, zy3 + 300, E["zoom_note"], 20, "sans", False, GREY, CW - 44, 1.4)
dy3 = zy3 + 476 + 26
p.rect(ix, dy3, CW, 330, fill=BOX)
p.text(ix + 22, dy3 + 40, E["head_dates3"], 23, "sans", True, OLIVE)
dates3 = [
    ("ven. 27 nov.", "Ouverture à 14 h"),
    ("dim. 29 nov.", "1er dimanche de l'Avent"),
    ("mer. 24 déc.", "Fermeture à 18 h"),
    ("ven. 25 déc.", "Noël"),
]
yy3 = dy3 + 84
for d, t in dates3:
    p.text(ix + 22, yy3, d, 19.5, "sans", True, OLIVE)
    p.text(ix + 168, yy3, t, 18.5, "serif", False, INK)
    yy3 += 42
p.para(ix + 22, yy3 + 20, E["dates3_note"], 19.5, "sans", False, GREY, CW - 44, 1.4)
py3 = dy3 + 330 + 30
p.text(ix, py3 + 24, "POUR OU CONTRE ?", 23, "sans", True, OLIVE)
p.hline(ix, ix + CW, py3 + 38, OLIVE, 2)
p.para(ix, py3 + 74, "Un marché de Noël au milieu de la ville : une belle tradition, ou une fête trop commerciale ? Écrivez votre avis en deux phrases pour le courrier des lecteurs (page 7).", 20.5, "serif", False, INK, CW, 1.4)
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 =================
CURPAGE[0] = 4
p = BSPage4()
p.band(E["band_p4"], "Le Lucerna", E["band_p4_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("Les Bleus en quarts, Turin en demies", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Dimanche 15 novembre, à Bordeaux, la France a battu la Turquie 2-1 : un but contre son camp d'Emirhan Topçu à la 49e minute, puis le premier but en Bleu d'Eli Junior Kroupi, à la 80e, sur une passe de Rayan Cherki. Abdülkerim Bardakci a réduit l'écart à la 90e minute. Les Bleus terminent premiers du groupe A1, avec 13 points, et ils sont qualifiés pour les quarts de finale, en mars 2027.")
f.para("Trois jours plus tôt, à Milan, l'Italie avait gagné 3-1 : Michael Olise avait ouvert le score à la 10e minute, puis Pio Esposito avait marqué deux fois, à la 26e et sur penalty à la 75e, et Davide Frattesi à la 63e. C'était la première défaite de l'ère Zinédine Zidane. Dimanche, l'Italie a perdu 4-1 en Belgique : la Belgique termine deuxième, avec 12 points, l'Italie troisième, avec 10 points, et la Turquie dernière.")
f.para("À Turin, les Nitto ATP Finals ont commencé dimanche 15 novembre : huit joueurs, en deux groupes de quatre. Dans le groupe John McEnroe, Alexander Zverev, le n° 1 mondial, a battu Rafael Jodar 6-4, 6-4, avec dix aces ; Ben Shelton a battu le Français Arthur Fils 6-2, 3-6, 6-3. Dans le groupe Ivan Lendl, Carlos Alcaraz, vainqueur à Paris et à Vienne, entre en lice lundi 16 contre Frances Tiafoe. Dix victoires de suite pour l'Espagnol, qui n'a jamais gagné à Turin.")
f.para("Les matches de groupe se jouent jusqu'au 20 novembre ; les demi-finales, samedi 21, et la finale, dimanche 22. Jannik Sinner, le tenant du titre, n'est pas là : blessé au genou, il a mis fin à sa saison le 6 octobre. Quatre débutants jouent à Turin : Flavio Cobolli, Arthur Fils, Frances Tiafoe et Rafael Jodar — dont un Français, Arthur Fils.")
f.para("Et la Ligue 1 ? Pas de Ligue 1 ce week-end-là : c'est la trêve internationale, et la 11e journée se joue du 20 au 22 novembre, neuf matches, tous sur Ligue 1+. Vendredi 20, Troyes – Le Havre à 20 h 45. Samedi 21, Nice – Paris-SG à 17 h 15, puis quatre matches à 20 h 45 : Lens – Toulouse, Lille – Lyon, Monaco – Auxerre, Strasbourg – Brest. Dimanche 22, Paris FC – Angers à 15 heures, Lorient – Rennes à 17 h 15, Marseille – Le Mans à 20 h 45.")
f.gloss(E["g4"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read4"])
f.ex("B1", "单选", "B", E["n_mcq1"],
     "La France a battu la Turquie... A. 3–1　B. 2–1　C. 1–0")
f.ex("B1", "单选", "B", E["n_mcq2"],
     "La France termine... A. deuxième　B. première　C. dernière")
f.ex("B1", "单选", "C", E["n_mcq3"],
     "Les Masters de Turin commencent... A. le 9 nov.　B. le 12 nov.　C. le 15 nov.")
f.ex("B1", "单选", "A", E["n_mcq4"],
     "Le Français débutant à Turin, c'est... A. Fils　B. Cobolli　C. Jodar")
f.ex("B1", "单选", "A", E["n_mcq5"],
     "La 11e journée de Ligue 1 reprend... A. vendredi 20　B. dimanche 15　C. lundi 9")
f.bridge(E["bridge_match4"])
f.match_set("B1", "词汇配对",
            ["un but contre son camp", "un penalty", "un tirage", "la trêve"],
            ["un but dans son propre but", "un coup de pied à 11 mètres",
             "le sort qui fait les groupes", "la pause entre deux séries de matches"],
            ["a", "b", "c", "d"],
            [E["m_csc"], E["m_penalty"], E["m_tirage3"], E["m_treve"]],
            instr=E["instr_match"])
f.bridge(E["bridge_comp4"])
f.ex("B1", "完成句子", "plus vite", E["n_comp4a"],
     "En salle, la balle va ___ (vite) qu'en plein air.")
f.ex("B1", "完成句子", "plus grand", E["n_comp4b"],
     "Turin est ___ (grand) qu'un petit tournoi.")
f.ex("B1", "完成句子", "moins longue", E["n_comp4c"],
     "La trêve est ___ (longue) que la saison. (moins)")
f.head(E["head_foot"], 25)
f.para("La trêve internationale, c'est le moment où les clubs s'arrêtent et où les sélections jouent. Pour les lecteurs de français, c'est une leçon gratuite : les mêmes phrases reviennent — « il frappe ! », « c'est le but ! » — et les noms des villes deviennent familiers.", 23.5)
f.para("Jeudi 12, à Milan, puis dimanche 15, à Bordeaux : deux soirs, deux matches, et une qualification validée. Le tirage, vendredi 20 novembre, à Nyon : les Bleus, têtes de série, recevront au match retour, en mars 2027.", 23.5)
f.bridge(E["bridge_treve"])
f.head(E["head_debat4"], 25)
f.para("Alcaraz peut-il gagner Turin après Paris ? Discutez en classe : deux phrases pour, deux phrases contre.", 23.5)
f.box("LES PHRASES DU COMMENTATEUR", [
    ("« Allez ! » — " + E["box_allez"] + "　« Quelle action ! » — " + E["box_action"], "serif", False, INK, 21.5, 1.42),
    ("« Il marque ! » — " + E["box_marque"] + "　« C'est gagné ! » — " + E["box_gagne"], "serif", False, INK, 21.5, 1.42),
], tsize=21)
f.end_report()

ix = COLX[3]
p.rect(ix, 200, CW, 470, fill=BOX)
p.text(ix + 22, 240, E["head_chiffres"], 23, "sans", True, OLIVE)
p.para(ix + 22, 278, "13 points pour la France, première du groupe A1. 2-1 : France – Turquie, à Bordeaux. 3-1 : Italie – France, à Milan. 8 joueurs à Turin, dont 4 débutants.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, 520, E["chiffres_note"], 21.5, "serif", False, INK, CW - 44, 1.42)
vy = 696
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
p.para(ix + 22, sy4 + 80, "La finale de Turin, dimanche 22 : le nom du vainqueur sera dans le VOL.6, avec les résultats de la 11e journée de Ligue 1 et du tirage des quarts.", 21.5, "serif", False, INK, CW - 44, 1.42)
mf = Flow(p, [(ix, CW)], sy4 + 218 + 30, 2560, tag="P4-micro")
mf.head(E["head_micro"], 24)
mf.bridge(E["bridge_micro4"])
mf.ex("B1", "完成句子", "groupes", E["n_groupes"],
      "À Turin, huit joueurs, en deux ___ de quatre.", size=23)
mf.ex("B1", "完成句子", "tirage", E["n_treve"],
      "Le ___ des groupes a eu lieu jeudi 12.", size=23)
mf.ex("B1", "完成句子", "Bordeaux", E["n_bordeaux"],
      "France – Turquie, dimanche 15, à ___.", size=23)
mf.ex("A2", "完成句子", "Milan", E["n_milan"],
      "Italie – France, jeudi 12, à ___.", size=23)
mf.ex("B1", "完成句子", "forfait", E["n_forfait"],
      "Sinner a déclaré ___ : blessé, il n'a pas joué.", size=23)
mf.ex("B1", "完成句子", "finale", E["n_finale8"],
      "La ___ du simple de Paris a eu lieu dimanche 8.", size=23)
mf.end_report()
db4 = mf.y + 6
p.rect(ix, db4, CW, 2560 - db4, fill="#f0eee5")
p.text(ix + 22, db4 + 40, E["head_debat"], 23, "sans", True, OLIVE)
p.para(ix + 22, db4 + 78, "Turin sans Sinner : un tournoi plus ouvert, ou un tournoi moins beau ? La question reste posée pour dimanche 22.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, db4 + 196, E["debat_note"], 20, "sans", False, GREY, CW - 44, 1.4)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
