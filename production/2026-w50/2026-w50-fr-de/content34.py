# -*- coding: utf-8 -*-
"""W50 FR core VOL.7 — P3 + P4. Press time 30 Nov 2026."""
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
f.para("Samedi 5 décembre, à 19 heures, Lyon s'illumine : la Fête des Lumières ouvre, avec 27 œuvres dans toute la ville. Des artistes de 14 nationalités ont installé leurs œuvres dans une vingtaine de lieux. C'est gratuit, et c'est pour tout le monde : en 2025, plus de deux millions de visiteurs sont venus.")
f.para("Pourquoi le 8 décembre ? L'histoire commence au XVIIe siècle : les Lyonnais ont promis à la Vierge Marie de la remercier si la peste s'arrêtait. Depuis, chaque 8 décembre, on met des lumignons aux fenêtres. La fête moderne, elle, dure quatre soirs : samedi 5, de 19 heures à 23 heures ; dimanche 6, de 18 heures à 22 heures ; lundi 7 et mardi 8, de 19 heures à 23 heures.")
f.para("Et le mardi 8 décembre, c'est la montée aux flambeaux : une procession aux flambeaux monte de la cathédrale Saint-Jean jusqu'à la basilique de Fourvière. Certaines œuvres restent visibles jusqu'au 3 janvier 2027. La lumière, à Lyon, c'est une tradition — et une leçon de français : une lumière, un lumignon, une bougie, une étoile.")
f.para("Samedi 12 décembre, c'est Miss France 2027 : 31 candidates, à l'Arena Futuroscope, sur TF1 à partir de 21 h 10. Jean-Pierre Foucault présente la soirée pour la 32e année, avec Thierry Baumann. Le thème, cette année : « Les Miss et la mode ». Hinaupoko Devèze, Miss France 2026, couronnera sa successeure. La candidate la plus âgée, Mandy Goudal (Poitou-Charentes), a 38 ans et deux enfants : c'est la candidate la plus âgée de l'histoire du concours. Et le prix de culture générale est déjà connu : Marie Villez (Picardie), 16,5 sur 20.")
f.para("Et au cinéma ? Mercredi 9 décembre, deux films français d'auteurs sortent le même jour : « Changer l'eau des fleurs », de Jean-Pierre Jeunet, avec Leïla Bekhti en gardienne de cimetière (2 h 12, d'après Valérie Perrin) ; et « Mariage au goût d'orange », de Christophe Honoré, avec Adèle Exarchopoulos, Vincent Lacoste et Paul Kircher — une fratrie de sept enfants, un mariage à Nantes en 1978. À côté, « Wildwood », « Le Chat chapeauté » (voix française : Ahmed Sylla) et « Everybody Digs Bill Evans ». Et « Astérix : Le Royaume de Nubie », sorti le 2 décembre, avait déjà attiré plus de 80 000 spectateurs en avant-premières, le dimanche 22 novembre — un chiffre d'avant-première, pas encore un résultat commercial.")
f.para("Une lumière, une couronne, un film : Lyon, c'est la France qui s'illumine avant Noël. Santé — avec un vin chaud, et avec modération !")
f.gloss(E["g3"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_vraifaux"])
f.ex("A2", "阅读判断", "Vrai", E["n_vf1"],
     "La Fête des Lumières a 27 œuvres.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Faux", E["n_vf2"],
     "La fête commence le 4 décembre.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Vrai", E["n_vf3"],
     "Miss France, c'est le 12 décembre.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Faux", E["n_vf4"],
     "La montée aux flambeaux, c'est le 5 décembre.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Vrai", E["n_vf5"],
     "« Changer l'eau des fleurs », c'est un film de Jeunet.", instr="Vrai ou faux ?")
f.bridge(E["bridge_fill3"])
f.ex("B1", "完成句子", "27", E["n_fill27"],
     "La Fête des Lumières a ___ œuvres.")
f.ex("A2", "完成句子", "19", E["n_fill19"],
     "Samedi 5 décembre, la fête ouvre à ___ heures.")
f.ex("A2", "完成句子", "12", E["n_fill12"],
     "Miss France, c'est le ___ décembre.")
f.ex("B1", "完成句子", "9", E["n_fill9"],
     "Les films de Jeunet et d'Honoré sortent le ___ décembre.")
f.bridge(E["bridge_neg"])
f.ex("B1", "句型转换", "La fête ne commence jamais avant le 5 décembre.", E["n_neg1"],
     "(jamais) La fête commence avant le 5 décembre. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "Le cinéma ne sort jamais de films le lundi.", E["n_neg2"],
     "(jamais) Le cinéma sort des films le lundi. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "La Fête des Lumières n'est pas une fête d'été.", E["n_neg3"],
     "(pas) La Fête des Lumières est une fête d'été. → ___", instr=E["instr_rewrite"])
f.head(E["head_dieppe_ex"], 25)
f.bridge(E["bridge_dieppe"])
f.ex("A2", "完成句子", "Lyon", E["n_lyon1"],
     "La Fête des Lumières a lieu à ___.")
f.ex("B1", "完成句子", "8", E["n_lyon2"],
     "La montée aux flambeaux, c'est le ___ décembre.")
f.ex("A2", "完成句子", "2 h 12", E["n_lyon3"],
     "« Changer l'eau des fleurs » dure ___.")
f.ex("B1", "完成句子", "gratuite", E["n_lyon4"],
     "La Fête des Lumières est ___ : on ne paie pas.")
f.ex("B1", "完成句子", "2", E["n_lyon5"],
     "En 2025, plus de ___ millions de visiteurs sont venus.")
f.ex("A2", "完成句子", "38 ans", E["n_lyon6"],
     "La candidate la plus âgée a ___.")
f.end_report()

ix = COLX[3]
image(p, "melies-lune.jpg", ix + 61, 200, 300, 227)
cy3 = caption(p, ix + 61, 427, 300, "Méliès, Le Voyage dans la Lune (1902) : le cinéma français a commencé par un rêve.",
              "Georges Méliès (1861-1938), domaine public")
by3 = cy3 + 22
p.rect(ix, by3, CW, 452, fill=BOX)
p.text(ix + 22, by3 + 40, E["head_mots_fetes"], 19, "sans", True, OLIVE)
mots = E["mots_fetes"]
yy3 = by3 + 82
for m in mots:
    p.text(ix + 22, yy3, m, 21.5, "serif", False, INK)
    yy3 += 37
zy3 = by3 + 452 + 26
p.rect(ix, zy3, CW, 300, fill="#f0eee5")
p.text(ix + 22, zy3 + 40, E["head_zoom"], 22, "sans", True, OLIVE)
illus_flame(p, ix + 22, zy3 + 58, s=0.85)
p.para(ix + 70, zy3 + 78, "27 : le nombre d'œuvres en 2026. 2025 : plus de deux millions de visiteurs, et c'est gratuit.", 21.5, "serif", False, INK, CW - 92, 1.42)
p.para(ix + 22, zy3 + 190, E["zoom_note"], 20, "sans", False, GREY, CW - 44, 1.4)
dy3 = zy3 + 300 + 26
p.rect(ix, dy3, CW, 380, fill=BOX)
p.text(ix + 22, dy3 + 40, E["head_dates3"], 23, "sans", True, OLIVE)
dates3 = [
    ("sam. 5 déc.", "Ouverture à 19 h"),
    ("mar. 8 déc.", "Montée aux flambeaux"),
    ("mer. 9 déc.", "Cinéma : Jeunet, Honoré"),
    ("sam. 12 déc.", "Miss France 2027"),
    ("dim. 3 jan.", "Fin des œuvres"),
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
p.para(ix, py3 + 74, "Une fête de lumières au milieu de la ville : une belle tradition, ou une fête trop touristique ? Écrivez votre avis en deux phrases pour le courrier des lecteurs (page 7).", 20.5, "serif", False, INK, CW, 1.4)
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 =================
CURPAGE[0] = 4
p = BSPage4()
p.band(E["band_p4"], "Le Lucerna", E["band_p4_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("40-34 : les Bleus champions, la Ligue 1 enchaîne", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Dimanche 29 novembre, à Twickenham, le XV de France a gagné le premier Championnat des nations : 40-34 contre l'Afrique du Sud. Menés 33-34 à la 79e minute, réduits à treize contre quinze, les Bleus ont marqué l'essai du titre après la sirène, par Théo Attissogbe. Quatre essais partout : c'est le pied qui a fait la différence, quatre pénalités contre deux. La France passe en tête du classement mondial. Prochain match : France – pays de Galles, le 6 février 2027.")
f.para("En Ligue 1, la 12e journée a été riche : neuf matches, 33 buts. Brest – Paris FC 1-0 ; Angers – Lens 2-5, avec les cinq buts lensois d'Abdallah Sima ; Le Havre – Strasbourg 1-3 ; Le Mans – Lille 2-1, le promu continue de surprendre ; Nice – Troyes 4-1, triplé de Wahi ; PSG – Lorient 2-0 ; Auxerre – Marseille 0-2 ; Toulouse – Rennes 3-2 ; Lyon – Monaco 1-3. Au classement, le PSG a 29 points, le Paris FC 23, Marseille 21 et Brest 21.")
f.para("Et la suite ? La 14e journée se joue du vendredi 11 au dimanche 13 décembre : c'est la dernière de l'année civile, avant la trêve hivernale — reprise le week-end du 2-3 janvier 2027. Vendredi 11, à 20 h 45, Auxerre – Toulouse. Samedi 12, à 17 h 15, le derby parisien : PSG – Paris FC, le premier contre le deuxième. Puis Nice – Lens à 20 h 45, Angers – Strasbourg, Brest – Troyes, Le Havre – Le Mans. Dimanche 13, à 20 h 45, l'Olympico : Lyon – Marseille. Les résultats seront dans le VOL.8.")
f.para("Et le handball ? Le Championnat d'Europe féminin commence le 3 décembre, en Pologne, en Roumanie, en Tchéquie, en Slovaquie et en Turquie. Les Bleues jouent à Katowice : samedi 5 décembre, à 18 heures, contre la Pologne, le pays hôte ; lundi 7 décembre, à 20 h 30, contre les Îles Féroé ; mercredi 9 décembre, à 20 h 30, contre l'Ukraine. Les deux premières du groupe passent au tour principal (11, 13, 15 et 16 décembre). Les trois matches de poule sont sur beIN SPORTS seulement ; France Télévisions diffuse en clair à partir du tour principal, le 11 décembre. Demi-finale le 18, finale le 20 décembre à Katowice. L'objectif : une qualification directe pour les Jeux de Los Angeles 2028. En préparation, les Bleues ont fait match nul 34-34 contre l'Allemagne, le 28 novembre à Neu-Ulm.")
f.para("Et le Téléthon ? La 13e journée de Ligue 1 se joue du 4 au 6 décembre : les résultats seront dans le VOL.8 — et le total du Téléthon aussi.")
f.gloss(E["g4"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read4"])
f.ex("B1", "单选", "A", E["n_mcq1"],
     "La France a gagné... A. 40–34　B. 34–40　C. 33–34")
f.ex("B1", "单选", "B", E["n_mcq2"],
     "Sima a marqué... A. 3 buts　B. 5 buts　C. 2 buts")
f.ex("B1", "单选", "A", E["n_mcq3"],
     "En tête de la Ligue 1... A. PSG　B. Marseille　C. Brest")
f.ex("B1", "单选", "B", E["n_mcq4"],
     "Le derby PSG – Paris FC... A. vendredi　B. samedi　C. dimanche")
f.ex("B1", "单选", "A", E["n_mcq5"],
     "Les Bleues commencent l'Euro contre... A. la Pologne　B. l'Ukraine　C. l'Allemagne")
f.bridge(E["bridge_match4"])
f.match_set("B1", "词汇配对",
            ["un corner", "un derby", "un coup franc", "un gardien"],
            ["un coup de pied depuis le coin du terrain", "un match entre deux rivaux proches",
             "un coup de pied après une faute", "le joueur qui garde le but"],
            ["a", "b", "c", "d"],
            [E["m_corner"], E["m_derby"], E["m_coupfranc"], E["m_gardien"]],
            instr=E["instr_match"])
f.bridge(E["bridge_comp4"])
f.ex("B1", "完成句子", "plus vite", E["n_comp4a"],
     "Au rugby, le ballon va ___ (vite) qu'au football.")
f.ex("B1", "完成句子", "plus grand", E["n_comp4b"],
     "Paris est ___ (grand) qu'un village.")
f.ex("B1", "完成句子", "moins longue", E["n_comp4c"],
     "La trêve est ___ (longue) que la saison. (moins)")
# F-S3 fix (W49 proof): keep the whole LE FOOT box together at the top of col3.
if f.ci < 2:
    f.ci = 2
    f.y = 200
f.head(E["head_foot"], 25)
f.para("La trêve hivernale, c'est le moment où les clubs s'arrêtent pour les fêtes, avant de reprendre en janvier. Pour les lecteurs de français, c'est une leçon gratuite : les mêmes phrases reviennent — « il frappe ! », « c'est le but ! » — et les noms des villes deviennent familiers.", 23.5)
f.para("Samedi 12, à 17 h 15, puis dimanche 13, à 20 h 45 : deux soirs, deux rendez-vous, un derby et un Olympico. Le tirage de la Ligue des nations, lui, c'était vendredi 20 novembre, à Nyon : les Bleus, têtes de série, recevront au match retour, en mars 2027.", 23.5)
f.bridge(E["bridge_treve"])
f.head(E["head_debat4"], 25)
f.para("Le Mans peut-il rester en Ligue 1 après sa victoire contre Lille ? Discutez en classe : deux phrases pour, deux phrases contre.", 23.5)
f.box("LES PHRASES DU COMMENTATEUR", [
    ("« Allez ! » — " + E["box_allez"] + "　« Quelle action ! » — " + E["box_action"], "serif", False, INK, 21.5, 1.42),
    ("« Il marque ! » — " + E["box_marque"] + "　« C'est gagné ! » — " + E["box_gagne"], "serif", False, INK, 21.5, 1.42),
], tsize=21)
f.end_report()

ix = COLX[3]
p.rect(ix, 200, CW, 470, fill=BOX)
p.text(ix + 22, 240, E["head_chiffres"], 20, "sans", True, OLIVE)
p.para(ix + 22, 278, "29 points pour le PSG, premier de Ligue 1. 40-34 : France – Afrique du Sud, à Twickenham. 5 buts : Sima, pour Lens, à Angers. 9 matches, 33 buts, en 12e journée.", 21.5, "serif", False, INK, CW - 44, 1.42)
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
p.text(ix + 22, sy4 + 40, E["head_asuivre"], 22, "sans", True, OLIVE)
p.para(ix + 22, sy4 + 80, "Les résultats de la 13e journée et le total du Téléthon seront dans le VOL.8 ; le vote du Sénat du 9 décembre aussi.", 21.5, "serif", False, INK, CW - 44, 1.42)
mf = Flow(p, [(ix, CW)], sy4 + 218 + 30, 2560, tag="P4-micro")
mf.head(E["head_micro"], 24)
mf.bridge(E["bridge_micro4"])
mf.ex("B1", "完成句子", "29", E["n_micro4a"],
      "La finale du rugby a eu lieu dimanche ___ novembre.", size=23)
mf.ex("B1", "完成句子", "Lens", E["n_micro4b"],
      "Sima joue à ___.", size=23)
mf.ex("B1", "完成句子", "Le Mans", E["n_micro4c"],
      "Lille a perdu contre ___ , le promu.", size=23)
mf.ex("A2", "完成句子", "Paris FC", E["n_micro4d"],
      "Le PSG joue contre le ___ samedi 12 décembre.", size=23)
mf.ex("B1", "完成句子", "14e", E["n_micro4e"],
      "La ___ journée se joue du 11 au 13 décembre.", size=23)
mf.ex("B1", "完成句子", "Katowice", E["n_micro4f"],
      "Les Bleues jouent à ___ , en Pologne.", size=23)
mf.end_report()
db4 = mf.y + 6
p.rect(ix, db4, CW, 2560 - db4, fill="#f0eee5")
p.text(ix + 22, db4 + 40, E["head_debat"], 23, "sans", True, OLIVE)
p.para(ix + 22, db4 + 78, "PSG – Paris FC, samedi 12 : un derby, ou un match comme les autres ? La question reste posée pour samedi soir.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
