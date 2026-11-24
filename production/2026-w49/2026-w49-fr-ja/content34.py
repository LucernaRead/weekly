# -*- coding: utf-8 -*-
"""W49 FR core VOL.6 — P3 + P4. Press time 23 Nov 2026."""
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
f.title("Lyon s'illumine : la Fête des Lumières", 32)
f.byline("Par la rédaction　Niveau de lecture : A2 → B1")
f.para("Samedi 5 décembre, à 19 heures, Lyon s'illumine : la Fête des Lumières ouvre, avec 27 œuvres dans toute la ville. Sur la colline de Fourvière, une projection en 3D raconte la basilique ; place Bellecour, une installation envoie le public dans le système solaire. C'est gratuit, et c'est pour tout le monde : en 2025, plus de deux millions de visiteurs sont venus.")
f.para("Pourquoi le 8 décembre ? L'histoire commence au XVIIe siècle : les Lyonnais ont promis à la Vierge Marie de la remercier si la peste s'arrêtait. Depuis, chaque 8 décembre, on met des lumignons aux fenêtres. La fête moderne, elle, dure quatre soirs : samedi 5, de 19 heures à 23 heures ; dimanche 6, de 18 heures à 22 heures ; lundi 7 et mardi 8, de 19 heures à 23 heures.")
f.para("Et le mardi 8 décembre, c'est la montée aux flambeaux : une procession aux flambeaux monte de la cathédrale Saint-Jean jusqu'à la basilique de Fourvière. Certaines œuvres restent visibles jusqu'au 3 janvier 2027. La lumière, à Lyon, c'est une tradition — et une leçon de français : une lumière, un lumignon, une bougie, une étoile.")
f.para("Le même week-end, c'est la Saint-Nicolas : dimanche 6 décembre, en Lorraine et en Alsace, le saint passe dans les villes. À Nancy, c'est tout le week-end ; à Thionville, à Amnéville et à Lunéville, les défilés passent dimanche. Saint Nicolas, évêque de Myre au IVe siècle, distribue des chocolats, des pains d'épices et des mandarines. À côté de lui, le Père Fouettard, avec son fouet, fait peur aux enfants — un peu seulement.")
f.para("Et au cinéma ? Mercredi 2 décembre, c'est le jour des sorties : le plus attendu, c'est « Astérix : Le Royaume de Nubie », un film d'animation de 1 heure 26. Les villageois boivent par erreur une potion de jeunesse, redeviennent enfants, et partent en Nubie chercher le remède. À côté, « Violent Night 2 », avec David Harbour en Père Noël qui se bat, et « Behemoth! », avec Pedro Pascal en violoncelliste. Trois films, trois ambiances : choisissez votre séance du mercredi soir.")
f.para("Une lumière, un défilé, un film : Lyon, c'est la France qui s'illumine avant Noël. Santé — avec un vin chaud, et avec modération !")
f.gloss(E["g3"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_vraifaux"])
f.ex("A2", "阅读判断", "Vrai", E["n_vf1"],
     "La Fête des Lumières a 27 œuvres.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Faux", E["n_vf2"],
     "La fête commence le 4 décembre.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Vrai", E["n_vf3"],
     "La Saint-Nicolas, c'est le 6 décembre.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Faux", E["n_vf4"],
     "La projection de Fourvière a lieu le 8 décembre.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Vrai", E["n_vf5"],
     "« Astérix », c'est un film d'animation.", instr="Vrai ou faux ?")
f.bridge(E["bridge_fill3"])
f.ex("B1", "完成句子", "27", E["n_fill27"],
     "La Fête des Lumières a ___ œuvres.")
f.ex("A2", "完成句子", "19", E["n_fill19"],
     "Samedi 5 décembre, la fête ouvre à ___ heures.")
f.ex("A2", "完成句子", "6", E["n_fill6"],
     "La Saint-Nicolas, c'est le ___ décembre.")
f.ex("B1", "完成句子", "2", E["n_fill2"],
     "« Astérix » sort le ___ décembre.")
f.bridge(E["bridge_neg"])
f.ex("B1", "句型转换", "La fête ne commence jamais avant le 5 décembre.", E["n_neg1"],
     "(jamais) La fête commence avant le 5 décembre. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "La fête ne finit jamais avant le 8 décembre.", E["n_neg2"],
     "(jamais) La fête finit avant le 8 décembre. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "La Fête des Lumières n'est pas une fête d'été.", E["n_neg3"],
     "(pas) La Fête des Lumières est une fête d'été. → ___", instr=E["instr_rewrite"])
f.head(E["head_dieppe_ex"], 25)
f.bridge(E["bridge_dieppe"])
f.ex("A2", "完成句子", "Lyon", E["n_lyon1"],
     "La Fête des Lumières a lieu à ___.")
f.ex("B1", "完成句子", "8", E["n_lyon2"],
     "La montée aux flambeaux, c'est le ___ décembre.")
f.ex("A2", "完成句子", "26", E["n_lyon3"],
     "« Astérix » dure 1 heure ___ minutes.")
f.ex("B1", "完成句子", "gratuite", E["n_lyon4"],
     "La Fête des Lumières est ___ : on ne paie pas.")
f.ex("B1", "完成句子", "2", E["n_lyon5"],
     "En 2025, plus de ___ millions de visiteurs sont venus.")
f.ex("A2", "完成句子", "Père Fouettard", E["n_lyon6"],
     "À côté de Saint Nicolas, il y a le ___.")
f.end_report()

ix = COLX[3]
image(p, "lyon-fourviere-1932.jpg", ix + 61, 200, 300, 468)
cy3 = caption(p, ix + 61, 668, 300, "Lyon, autrefois : la basilique de Fourvière au-dessus de la ville, avant les lumières.",
              "Carte postale, Lyon 1932, auteur inconnu, domaine public")
by3 = cy3 + 22
p.rect(ix, by3, CW, 452, fill=BOX)
p.text(ix + 22, by3 + 40, E["head_mots_fetes"], 23, "sans", True, OLIVE)
mots = E["mots_fetes"]
yy3 = by3 + 82
for m in mots:
    p.text(ix + 22, yy3, m, 21.5, "serif", False, INK)
    yy3 += 37
zy3 = by3 + 452 + 26
p.rect(ix, zy3, CW, 476, fill="#f0eee5")
p.text(ix + 22, zy3 + 40, E["head_zoom"], 22, "sans", True, OLIVE)
illus_flame(p, ix + 22, zy3 + 58, s=0.85)
p.para(ix + 70, zy3 + 78, "27 : le nombre d'œuvres en 2026. 2025 : plus de deux millions de visiteurs, et c'est gratuit.", 21.5, "serif", False, INK, CW - 92, 1.42)
p.para(ix + 22, zy3 + 300, E["zoom_note"], 20, "sans", False, GREY, CW - 44, 1.4)
dy3 = zy3 + 476 + 26
p.rect(ix, dy3, CW, 330, fill=BOX)
p.text(ix + 22, dy3 + 40, E["head_dates3"], 23, "sans", True, OLIVE)
dates3 = [
    ("sam. 5 déc.", "Ouverture à 19 h"),
    ("dim. 6 déc.", "Saint-Nicolas"),
    ("mar. 8 déc.", "Montée aux flambeaux"),
    ("dim. 3 jan.", "Fin des œuvres"),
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
p.para(ix, py3 + 74, "Une fête de lumières au milieu de la ville : une belle tradition, ou une fête trop touristique ? Écrivez votre avis en deux phrases pour le courrier des lecteurs (page 7).", 20.5, "serif", False, INK, CW, 1.4)
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 =================
CURPAGE[0] = 4
p = BSPage4()
p.band(E["band_p4"], "Le Lucerna", E["band_p4_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("Alcaraz roi de Turin, la Ligue 1 enchaîne", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Dimanche 22 novembre, à Turin, Carlos Alcaraz a gagné la finale des Nitto ATP Finals : 6-2, 7-6 contre Alexander Zverev, le n° 1 mondial. Mené 3-6 dans le jeu décisif, l'Espagnol a renversé le tie-break, 9-7, en deux heures et une minute. Cinq victoires en cinq matches : Alcaraz n'avait jamais gagné à Turin — l'an dernier, il avait perdu la finale contre Jannik Sinner. C'est son sixième titre de l'année, le trentième de sa carrière.")
f.para("En demi-finales, samedi 21, Alcaraz avait battu l'Américain Ben Shelton 3-6, 6-3, 7-6 ; Zverev avait battu le Russe Daniil Medvedev 7-6, 6-4. En double, les Français Théo Arribage et Albano Olivetti ont gagné pour leur première participation : 3-6, 7-6, 10-6 contre Marcelo Arévalo et Mate Pavic. Une première, et un titre.")
f.para("Et les Bleus ? Vendredi 20 novembre, à Nyon, le tirage au sort des quarts de finale de la Ligue des nations a donné la France contre l'Espagne : le match aller en Espagne, le retour en France, entre le 25 et le 30 mars 2027. Le vainqueur jouera contre le vainqueur de Pays-Bas – Portugal. Les autres quarts : Norvège – Angleterre et Belgique – Allemagne.")
f.para("En Ligue 1, la 11e journée a réservé une surprise : dimanche 22, Marseille, qui menait 2-0, a perdu 2-3 à domicile contre Le Mans, le promu — Jean Vercruysse a marqué à la 90e+5. Neuf matches, 26 buts. Paris-SG a gagné 3-2 à Nice ; Lille a perdu 0-1 contre Lyon ; Paris FC a gagné 4-0 contre Angers. Au classement, Paris-SG a 26 points, Paris FC 23, Lille 21, Lyon 20, et Marseille 18, cinquième.")
f.para("Et la suite ? La 12e journée se joue du 27 au 29 novembre, avec Paris-SG – Lorient samedi et Lyon – Monaco dimanche. La 13e journée, du 4 au 6 décembre : Toulouse – Paris-SG vendredi, puis Marseille – Nice, le derby de la Côte d'Azur, dimanche à 20 h 45. Les résultats de la 12e journée seront dans le VOL.7 — et le total du Téléthon, dans le VOL.8.")
f.para("Et le handball ? Jeudi 3 décembre, l'Euro féminin commence, en Pologne, en Roumanie, en Tchéquie, en Slovaquie et en Turquie. Les Bleues jouent à Katowice : samedi 5 décembre, à 18 heures, contre la Pologne, le pays hôte. L'objectif : une place directe pour les Jeux de Los Angeles 2028. En 2024, elles ont fini quatrièmes de l'Euro ; en 2025, troisièmes du Mondial.")
f.gloss(E["g4"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read4"])
f.ex("B1", "单选", "A", E["n_mcq1"],
     "Alcaraz a gagné la finale... A. 6–2, 7–6　B. 6–4, 6–4　C. 3–6, 6–3")
f.ex("B1", "单选", "A", E["n_mcq2"],
     "En double, les vainqueurs, ce sont... A. Arribage et Olivetti　B. Arévalo et Pavic　C. Alcaraz et Zverev")
f.ex("B1", "单选", "C", E["n_mcq3"],
     "Marseille a perdu... A. 0–1　B. 2–2　C. 2–3")
f.ex("B1", "单选", "A", E["n_mcq4"],
     "En tête de la Ligue 1... A. Paris-SG　B. Lille　C. Marseille")
f.ex("B1", "单选", "A", E["n_mcq5"],
     "Les Bleues commencent l'Euro contre... A. la Pologne　B. l'Ukraine　C. l'Allemagne")
f.bridge(E["bridge_match4"])
f.match_set("B1", "词汇配对",
            ["un jeu décisif", "un derby", "un double", "une gardienne"],
            ["le tie-break, à 6-6", "un match entre deux rivaux proches",
             "deux joueurs ensemble, en double", "la joueuse qui garde le but"],
            ["a", "b", "c", "d"],
            [E["m_decisif"], E["m_derby"], E["m_double"], E["m_gardienne"]],
            instr=E["instr_match"])
f.bridge(E["bridge_comp4"])
f.ex("B1", "完成句子", "plus vite", E["n_comp4a"],
     "En salle, la balle va ___ (vite) qu'en plein air.")
f.ex("B1", "完成句子", "plus grand", E["n_comp4b"],
     "Turin est ___ (grand) qu'un petit tournoi.")
f.ex("B1", "完成句子", "moins longue", E["n_comp4c"],
     "La trêve est ___ (longue) que la saison. (moins)")
# F-S3 fix (W49 proof): keep the whole LE FOOT box together at the top of col3.
# (literal 200 = P4-main Flow top; the text-export stub Flow has no .top attr)
if f.ci < 2:
    f.ci = 2
    f.y = 200
f.head(E["head_foot"], 25)
f.para("La trêve internationale, c'est le moment où les clubs s'arrêtent et où les sélections jouent. Pour les lecteurs de français, c'est une leçon gratuite : les mêmes phrases reviennent — « il frappe ! », « c'est le but ! » — et les noms des villes deviennent familiers.", 23.5)
f.para("Vendredi 20, à Nyon, puis dimanche 22, à Turin : deux soirs, deux rendez-vous, et un vainqueur espagnol. Le tirage, vendredi 20 novembre, à Nyon : les Bleus, têtes de série, recevront au match retour, en mars 2027.", 23.5)
f.bridge(E["bridge_treve"])
f.head(E["head_debat4"], 25)
f.para("Le Mans peut-il rester en Ligue 1 après sa victoire à Marseille ? Discutez en classe : deux phrases pour, deux phrases contre.", 23.5)
f.box("LES PHRASES DU COMMENTATEUR", [
    ("« Allez ! » — " + E["box_allez"] + "　« Quelle action ! » — " + E["box_action"], "serif", False, INK, 21.5, 1.42),
    ("« Il marque ! » — " + E["box_marque"] + "　« C'est gagné ! » — " + E["box_gagne"], "serif", False, INK, 21.5, 1.42),
], tsize=21)
f.end_report()

ix = COLX[3]
p.rect(ix, 200, CW, 470, fill=BOX)
p.text(ix + 22, 240, E["head_chiffres"], 23, "sans", True, OLIVE)
p.para(ix + 22, 278, "26 points pour Paris-SG, premier de Ligue 1. 6-2, 7-6 : Alcaraz – Zverev, à Turin. 2-3 : Marseille – Le Mans, la surprise. 9 matches, 26 buts, en 11e journée.", 21.5, "serif", False, INK, CW - 44, 1.42)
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
p.para(ix + 22, sy4 + 80, "Les résultats de la 12e journée et de la commission mixte paritaire seront dans le VOL.7 ; le total du Téléthon, dans le VOL.8.", 21.5, "serif", False, INK, CW - 44, 1.42)
mf = Flow(p, [(ix, CW)], sy4 + 218 + 30, 2560, tag="P4-micro")
mf.head(E["head_micro"], 24)
mf.bridge(E["bridge_micro4"])
mf.ex("B1", "完成句子", "finale", E["n_micro4a"],
      "La ___ de Turin a eu lieu dimanche 22.", size=23)
mf.ex("B1", "完成句子", "Espagne", E["n_micro4b"],
      "En quarts de finale, la France jouera contre l'___.", size=23)
mf.ex("B1", "完成句子", "Le Mans", E["n_micro4c"],
      "Marseille a perdu contre ___ , le promu.", size=23)
mf.ex("A2", "完成句子", "Nice", E["n_micro4d"],
      "Paris-SG a gagné 3-2 à ___.", size=23)
mf.ex("B1", "完成句子", "13e", E["n_micro4e"],
      "La ___ journée se joue du 4 au 6 décembre.", size=23)
mf.ex("B1", "完成句子", "Katowice", E["n_micro4f"],
      "Les Bleues jouent à ___ , en Pologne.", size=23)
mf.end_report()
db4 = mf.y + 6
p.rect(ix, db4, CW, 2560 - db4, fill="#f0eee5")
p.text(ix + 22, db4 + 40, E["head_debat"], 23, "sans", True, OLIVE)
p.para(ix + 22, db4 + 78, "Marseille – Nice, dimanche 6 : un derby, ou un match comme les autres ? La question reste posée pour dimanche soir.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, db4 + 196, E["debat_note"], 20, "sans", False, GREY, CW - 44, 1.4)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
