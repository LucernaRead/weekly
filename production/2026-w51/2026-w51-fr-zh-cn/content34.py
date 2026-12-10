# -*- coding: utf-8 -*-
"""W51 FR core VOL.8 — P3 + P4. Press time 7 Dec 2026."""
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
f.title("Lyon s'illumine, Notre-Dame se colore", 32)
f.byline("Par la rédaction　Niveau de lecture : A2 → B1")
f.para("Du samedi 5 au mardi 8 décembre, Lyon s'est illuminée : 27 œuvres, vingt sites, des artistes de 14 nationalités. Des projections monumentales, des installations interactives, des sculptures de lumière — et c'est gratuit, pour tout le monde : en 2025, plus de deux millions de visiteurs sont venus.")
f.para("Pourquoi le 8 décembre ? L'histoire commence au XVIIe siècle : les Lyonnais ont promis à la Vierge Marie de la remercier si la peste s'arrêtait. Depuis, chaque 8 décembre, on met des lumignons aux fenêtres. La fête moderne dure quatre soirs : samedi 5, de 19 h à 23 h ; dimanche 6, de 18 h à 22 h ; lundi 7 et mardi 8, de 19 h à 23 h. Et le mardi 8, c'est la montée aux flambeaux : une procession monte de la cathédrale Saint-Jean jusqu'à la basilique de Fourvière.")
f.para("Les œuvres à retenir : sur la place des Terreaux, Le Carnaval des Animaux, sur la musique de Camille Saint-Saëns. Sur la place des Jacobins, Level Up transforme la fontaine en terrain de jeu, avec Pac-Man et ses fantômes. Sur la place Bellecour, Twist & Shine : une centaine de prismes que le public fait pivoter à la main. Et rue de la République, le Paseo d'hiver reste visible jusqu'au 3 janvier 2027.")
f.para("Lundi 7 décembre, Emmanuel Macron a inauguré six vitraux contemporains à Notre-Dame de Paris. Ce sont des œuvres de la peintre Claire Tabouret, réalisées par l'atelier Simon-Marq de Reims, sur le thème de la Pentecôte, dans six chapelles du bas-côté sud. Ils remplacent des grisailles de 1864, sorties intactes de l'incendie de 2019 — d'où la polémique : avis défavorable unanime d'une commission nationale, recours d'associations, projet de 4 millions d'euros financé par l'État. Les anciens vitraux seront exposés au château de Pierrefonds et à la Cité de l'architecture. L'entrée de la cathédrale reste gratuite.")
f.para("Samedi 12 décembre, c'est Miss France 2027 : 31 candidates, à l'Arena Futuroscope, sur TF1 à partir de 21 h 10. Jean-Pierre Foucault présente la soirée pour la 32e année. Le thème, cette année : « Les Miss et la mode ». Le jury est présidé par Évelyne Dhéliat, et ses voix pèsent autant que celles du public ; la marraine, c'est Sophie Thalmann, Miss France 1998. Hinaupoko Devèze, Miss France 2026, couronnera sa successeure dans la nuit du samedi 12 au dimanche 13 décembre. Mandy Goudal, Miss Poitou-Charentes, a 38 ans et deux enfants : c'est la candidate la plus âgée du concours. Et le prix de culture générale est déjà connu : Marie Villez (Picardie), 16,5 sur 20. La gagnante sera dans ce numéro.")
f.para("Et au cinéma ? Mercredi 16 décembre, deux blockbusters sortent le même jour : « Avengers : Doomsday », des frères Russo, avec Robert Downey Jr. en Docteur Fatalis ; et « Dune : troisième partie », de Denis Villeneuve. Le même jour aussi : « Carmen, l'oiseau rebelle » (Sébastien Laudenbach, Camélia Jordana), « Léo, le chant des océans », « La Bola Negra », « Rédemptions » (Luc Picard, Gérard Lanvin) et « Classe Libre ». Et « Le Père Noël est une ordure » ressort en version restaurée — voir page 5.")
f.para("Samedi 12 décembre, c'est aussi la dernière émission de Groland, sur Canal+ : l'émission satirique s'arrête après des décennies à la télévision. Et « Astérix : Le Royaume de Nubie », sorti le 2 décembre, est toujours à l'affiche : c'est le gros film familial français de Noël. Côté édition, Flammarion a suspendu la publication du prochain roman de Michel Houellebecq après une plainte, annoncé le 3 décembre.")
f.para("Lyon, Paris, le Futuroscope : trois villes, trois fêtes, une seule semaine. La lumière, d'abord — et Noël, ensuite.")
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
     "« Avengers : Doomsday » sort le 16 décembre.", instr="Vrai ou faux ?")
f.bridge(E["bridge_fill3"])
f.ex("B1", "完成句子", "27", E["n_fill27"],
     "La Fête des Lumières a ___ œuvres.")
f.ex("A2", "完成句子", "19", E["n_fill19"],
     "Samedi 5 décembre, la fête ouvre à ___ heures.")
f.ex("A2", "完成句子", "12", E["n_fill12"],
     "Miss France, c'est le ___ décembre.")
f.ex("B1", "完成句子", "16", E["n_fill16"],
     "« Avengers : Doomsday » sort le ___ décembre.")
f.bridge(E["bridge_neg"])
f.ex("B1", "句型转换", "La fête ne commence jamais avant le 5 décembre.", E["n_neg1"],
     "(jamais) La fête commence avant le 5 décembre. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "Le cinéma ne sort jamais de films le lundi.", E["n_neg2"],
     "(jamais) Le cinéma sort des films le lundi. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "La Fête des Lumières n'est pas une fête d'été.", E["n_neg3"],
     "(pas) La Fête des Lumières est une fête d'été. → ___", instr=E["instr_rewrite"])
f.head(E["head_dieppe_ex"], 22)  # size patch: 25pt = 426.8 > 422.5 col; 22pt = 375.6
f.bridge(E["bridge_dieppe"])
f.ex("A2", "完成句子", "Lyon", E["n_lyon1"],
     "La Fête des Lumières a lieu à ___.")
f.ex("B1", "完成句子", "8", E["n_lyon2"],
     "La montée aux flambeaux, c'est le ___ décembre.")
f.ex("A2", "完成句子", "6", E["n_lyon3"],
     "À Notre-Dame, il y a ___ nouveaux vitraux.")
f.ex("B1", "完成句子", "gratuite", E["n_lyon4"],
     "La Fête des Lumières est ___ : on ne paie pas.")
f.ex("B1", "完成句子", "2", E["n_lyon5"],
     "En 2025, plus de ___ millions de visiteurs sont venus.")
f.ex("A2", "完成句子", "38 ans", E["n_lyon6"],
     "La candidate la plus âgée a ___.")
f.end_report()

ix = COLX[3]
image(p, "fourviere.jpg", ix + 61, 200, 300, 227)
cy3 = caption(p, ix + 61, 427, 300, "La tour métallique de Fourvière, à Lyon : la colline des lumières, au-dessus de la fête.",
              "Carte postale ancienne, domaine public")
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
illus_flame(p, ix + 22, zy3 + 58, s=0.85)
p.para(ix + 70, zy3 + 78, "27 : le nombre d'œuvres en 2026. 2025 : plus de deux millions de visiteurs, et c'est gratuit.", 21.5, "serif", False, INK, CW - 92, 1.42)
p.para(ix + 22, zy3 + 190, E["zoom_note"], 20, "sans", False, GREY, CW - 44, 1.4)
dy3 = zy3 + 300 + 26
p.rect(ix, dy3, CW, 380, fill=BOX)
p.text(ix + 22, dy3 + 40, E["head_dates3"], 23, "sans", True, OLIVE)
dates3 = [
    ("sam. 5 déc.", "Ouverture à 19 h"),
    ("lun. 7 déc.", "Vitraux de Notre-Dame"),
    ("mar. 8 déc.", "Montée aux flambeaux"),
    ("mer. 16 déc.", "Cinéma : Avengers, Dune"),
    ("sam. 12 déc.", "Miss France 2027"),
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
p.para(ix, py3 + 74, "Des vitraux contemporains à Notre-Dame : une belle création, ou une atteinte au patrimoine ? Écrivez votre avis en deux phrases pour le courrier des lecteurs (page 7).", 20.5, "serif", False, INK, CW, 1.4)
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 =================
CURPAGE[0] = 4
p = BSPage4()
p.band(E["band_p4"], "Le Lucerna", E["band_p4_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("Ligue 1 : 21 buts, le PSG s'envole ; les Bleues visent la finale", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("La 13e journée de Ligue 1 a été riche : neuf matches, 21 buts. Toulouse – PSG 0-2 ; Lille – Auxerre 1-1 ; Lens – Le Havre 0-1 ; Monaco – Angers 2-1 ; Paris FC – Le Mans 0-0 ; Strasbourg – Lorient 0-2 ; Troyes – Lyon 1-2 ; Rennes – Brest 4-3 ; Marseille – Nice 1-0. Au classement, le PSG a 32 points, Marseille et le Paris FC 24, Lyon et Monaco 23.")
f.para("Et la suite ? La 14e journée se joue du vendredi 11 au dimanche 13 décembre : c'est la dernière de l'année civile, avant la trêve hivernale — reprise le week-end du 2-3 janvier 2027. Vendredi 11, à 20 h 45, Auxerre – Toulouse. Samedi 12, à 17 h 15, le derby parisien : PSG – Paris FC, le premier contre le troisième. Puis Nice – Lens à 20 h 45, Angers – Strasbourg, Brest – Troyes, Le Havre – Le Mans. Dimanche 13, à 20 h 45, l'Olympico : Lyon – Marseille. Les résultats de cette journée seront dans ce numéro.")
f.para("Et le handball ? Le Championnat d'Europe féminin se joue du 3 au 20 décembre, dans cinq pays. Les Bleues jouent à Katowice : samedi 5 décembre, elles ont battu la Pologne, le pays hôte, 30-17. Les deux premières du groupe passent au tour principal (11, 13, 15 et 16 décembre). Demi-finales le vendredi 18, finale le dimanche 20 décembre à Katowice. Les Bleues, championnes d'Europe 2018, visent une qualification directe pour les Jeux de Los Angeles 2028. La Norvège, triple tenante du titre, est la favorite. Les résultats seront dans ce numéro.")
f.para("Et le PSG ? Vainqueur de la Ligue des champions, le club parisien dispute la finale de la Coupe intercontinentale de la FIFA, mercredi 16 décembre à 17 heures (heure de Paris), au stade Ahmad-ben-Ali d'Al-Rayyan, à Doha. L'adversaire sera le vainqueur de la Challenger Cup (Palmeiras, Toluca ou Mamelodi Sundowns), désigné le 12 décembre. Le PSG, tenant du titre après sa victoire contre Flamengo en 2025, peut devenir la première équipe à remporter deux éditions consécutives de la nouvelle formule. Le résultat sera dans ce numéro.")
f.para("Et la Coupe de France ? Les 32es de finale se jouent du vendredi 18 au dimanche 20 décembre : c'est la magie de la Coupe, les amateurs contre les professionnels. Le PSG se déplace chez La Saint-Pierre de Milizac (N2, Bretagne) le samedi 19 décembre à 21 heures. Autres affiches : l'OM à Castanet (N2) le dimanche 20 à 14 h 45, Monaco contre Riviera FC, Lyon contre Nancy, Lens contre Reipertswiller (R1) le dimanche 20 à 21 heures. Il n'y a pas de Ligue 1 cette semaine-là. Les résultats seront dans ce numéro.")
f.gloss(E["g4"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read4"])
f.ex("B1", "单选", "A", E["n_mcq1"],
     "Toulouse – PSG, c'était... A. 0-2　B. 2-0　C. 1-1")
f.ex("B1", "单选", "B", E["n_mcq2"],
     "Rennes – Brest, c'était... A. 3-4　B. 4-3　C. 1-0")
f.ex("B1", "单选", "C", E["n_mcq3"],
     "En tête de la Ligue 1... A. Marseille　B. Paris FC　C. le PSG")
f.ex("B1", "单选", "B", E["n_mcq4"],
     "Le derby PSG – Paris FC... A. vendredi　B. samedi　C. dimanche")
f.ex("B1", "单选", "A", E["n_mcq5"],
     "Les Bleues commencent l'Euro contre... A. la Pologne　B. l'Ukraine　C. l'Allemagne")
f.bridge(E["bridge_match4"])
f.match_set("B1", "词汇配对",
            ["un pivot", "un ailier", "un derby", "un gardien"],
            ["il joue au centre", "il joue sur le côté",
             "un match entre deux rivaux proches", "le joueur qui garde le but"],
            ["a", "b", "c", "d"],
            [E["m_pivot"], E["m_ailier"], E["m_derby"], E["m_gardien"]],
            instr=E["instr_match"])
f.bridge(E["bridge_comp4"])
f.ex("B1", "完成句子", "moins vite", E["n_comp4a"],
     "Au rugby, le ballon va ___ (vite) qu'au football.")
f.ex("B1", "完成句子", "plus grand", E["n_comp4b"],
     "Paris est ___ (grand) qu'un village.")
f.ex("B1", "完成句子", "moins longue", E["n_comp4c"],
     "La trêve est ___ (longue) que la saison. (moins)")
# Keep the whole LE FOOT box together at the top of col3.
if f.ci < 2:
    f.ci = 2
    f.y = 200
f.head(E["head_foot"], 25)
f.para("La trêve hivernale, c'est le moment où les clubs s'arrêtent pour les fêtes, avant de reprendre en janvier. Pour les lecteurs de français, c'est une leçon gratuite : les mêmes phrases reviennent — « il frappe ! », « c'est le but ! » — et les noms des villes deviennent familiers.", 23.5)
f.para("Samedi 12, à 17 h 15, puis dimanche 13, à 20 h 45 : deux soirs, deux rendez-vous, un derby et un Olympico. Et samedi 19, à 21 heures : le PSG à Milizac, en Coupe de France.", 23.5)
f.bridge(E["bridge_treve"])
f.head(E["head_debat4"], 25)
f.para("Milizac – PSG, samedi 19 : la magie de la Coupe, ou un match sans suspense ? Discutez en classe : deux phrases pour, deux phrases contre.", 23.5)
f.box("LES PHRASES DU COMMENTATEUR", [
    ("« Allez ! » — " + E["box_allez"] + "　« Quelle action ! » — " + E["box_action"], "serif", False, INK, 21.5, 1.42),
    ("« Il marque ! » — " + E["box_marque"] + "　« C'est gagné ! » — " + E["box_gagne"], "serif", False, INK, 21.5, 1.42),
], tsize=21)
f.end_report()

ix = COLX[3]
image(p, "colombes-1924.jpg", ix, 200, CW, 300)
cy4 = caption(p, ix, 500, CW, "La finale olympique de 1924, à Colombes : le football français a cent ans de finales.",
              "Agence Rol, domaine public")
cy4b = cy4 + 26
p.rect(ix, cy4b, CW, 300, fill=BOX)
p.text(ix + 22, cy4b + 40, E["head_chiffres"], 23, "sans", True, OLIVE)
p.para(ix + 22, cy4b + 78, "32 points pour le PSG, premier de Ligue 1. 21 buts en 13e journée. 30-17 : les Bleues contre la Pologne. 4-3 : Rennes – Brest.", 21.5, "serif", False, INK, CW - 44, 1.42)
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
p.para(ix + 22, sy4 + 80, "Mercredi 16 décembre : le PSG joue la finale à Doha. Dimanche 20 décembre : la finale de handball à Katowice.", 21.5, "serif", False, INK, CW - 44, 1.42)
mf = Flow(p, [(ix, CW)], sy4 + 218 + 30, 2560, tag="P4-micro")
mf.head(E["head_micro"], 24)
mf.bridge(E["bridge_micro4"])
mf.ex("B1", "完成句子", "32", E["n_micro4a"],
      "En tête de la Ligue 1, le PSG a ___ points.", size=23)
mf.ex("B1", "完成句子", "0-2", E["n_micro4b"],
      "Toulouse – PSG : ___.", size=23)
mf.ex("B1", "完成句子", "4-3", E["n_micro4c"],
      "Rennes – Brest : ___.", size=23)
mf.ex("A2", "完成句子", "Katowice", E["n_micro4d"],
      "Les Bleues jouent à ___ , en Pologne.", size=23)
mf.ex("B1", "完成句子", "14e", E["n_micro4e"],
      "La ___ journée se joue du 11 au 13 décembre.", size=23)
mf.ex("B1", "完成句子", "Milizac", E["n_micro4f"],
      "Le PSG joue à ___ en Coupe de France.", size=23)
mf.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
