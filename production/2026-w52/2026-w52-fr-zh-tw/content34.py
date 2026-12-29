# -*- coding: utf-8 -*-
"""W52 FR core VOL.9 — P3 + P4. Press time 14 Dec 2026."""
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
f.title("Strasbourg ferme ses chalets, la bûche se fait légère", 32)
f.byline("Par la rédaction　Niveau de lecture : A2 → B1")
f.para("À Strasbourg, le marché de Noël ferme le jeudi 24 décembre à 18 heures. Depuis le vendredi 27 novembre, huit marchés occupent la Grande Île, autour de la cathédrale. Le plus connu, le Christkindelsmärik, est place Broglie : des chalets en bois, du vin chaud, des bredeles — les petits gâteaux d'Alsace — et des décorations pour le sapin.")
f.para("La dernière semaine est la plus belle : on achète les derniers cadeaux, on boit un chocolat chaud, on regarde le grand sapin. Mais le jeudi 24, les chalets ferment tôt, à 18 heures, pour le réveillon. Le vendredi 25, jour de Noël, il n'y a plus de marché : la fête continue à la maison. Le grand sapin et la patinoire restent visibles après Noël, jusqu'au début de janvier.")
f.para("Et dans les autres villes ? Colmar, Metz et beaucoup de marchés ferment entre le 24 et le 31 décembre : chaque ville a son calendrier. Avant de partir, on vérifie la date de fermeture et les horaires. Un marché de Noël, ce n'est pas seulement acheter : c'est marcher, regarder les lumières, et écouter les gens parler français, alsacien, allemand, anglais.")
f.para("Et le dessert ? La bûche de Noël 2026 se fait légère et fruitée : yuzu, citron vert, mangue, cerise acide, fruit de la passion. Les grands pâtissiers dessinent des bûches comme des sculptures, en édition limitée, à réserver avant le 24 décembre. À côté, la bûche glacée du supermarché reste le dessert simple des familles. Deux bûches, deux budgets, une même table.")
f.para("Et au cinéma ? Mercredi 23 décembre, deux films pour les familles sortent : « Jumanji : Bienvenue dans notre monde » et « Angry Birds : La grande envolée ». La semaine précédente, le mercredi 16, deux très grands films sont arrivés le même jour : « Avengers : Doomsday » et « Dune : troisième partie ». Et « Astérix : Le Royaume de Nubie », sorti le 2 décembre, est toujours à l'affiche pour les vacances. Au premier week-end, « Avengers : Doomsday » a réuni 2 026 669 spectateurs en cinq jours, « Dune : troisième partie » 926 638, et « Astérix » 459 529 lors du sien, début décembre.")
f.para("Strasbourg, Colmar, Paris : trois villes, trois fêtes, une seule semaine. Les chalets ferment, les lumières restent — et Noël commence.")
f.gloss(E["g3"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_vraifaux"])
f.ex("A2", "阅读判断", "Vrai", E["n_vf1"],
     "À Strasbourg, le marché ferme le 24 décembre à 18 heures.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Faux", E["n_vf2"],
     "Noël tombe le samedi 26 décembre, cette année.", instr="Vrai ou faux ?")
f.ex("A2", "阅读判断", "Vrai", E["n_vf3"],
     "Les films des familles sortent le mercredi 23 décembre.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Faux", E["n_vf4"],
     "Le marché de Strasbourg est ouvert le 25 décembre.", instr="Vrai ou faux ?")
f.ex("B1", "阅读判断", "Vrai", E["n_vf5"],
     "Les Français prévoient sept cadeaux en moyenne.", instr="Vrai ou faux ?")
f.bridge(E["bridge_fill3"])
f.ex("B1", "完成句子", "24", E["n_fill27"],
     "À Strasbourg, le marché ferme le ___ décembre.")
f.ex("A2", "完成句子", "18", E["n_fill19"],
     "Le jeudi 24, les chalets ferment à ___ heures.")
f.ex("A2", "完成句子", "23", E["n_fill12"],
     "Les films des familles sortent le ___ décembre.")
f.ex("B1", "完成句子", "7", E["n_fill16"],
     "Les Français prévoient ___ cadeaux en moyenne.")
f.bridge(E["bridge_neg"])
f.ex("B1", "句型转换", "Le marché n'ouvre jamais le 25 décembre.", E["n_neg1"],
     "(jamais) Le marché ouvre le 25 décembre. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "Le cinéma ne sort jamais de films le lundi.", E["n_neg2"],
     "(jamais) Le cinéma sort des films le lundi. → ___", instr=E["instr_rewrite"])
f.ex("B1", "句型转换", "La bûche n'est pas un plat salé.", E["n_neg3"],
     "(pas) La bûche est un plat salé. → ___", instr=E["instr_rewrite"])
f.head(E["head_dieppe_ex"], 23)  # edition-local: TC gloss width
f.bridge(E["bridge_dieppe"])
f.ex("A2", "完成句子", "Strasbourg", E["n_lyon1"],
     "Le Christkindelsmärik a lieu à ___.")
f.ex("B1", "完成句子", "24", E["n_lyon2"],
     "Les chalets ferment le ___ décembre, à 18 heures.")
f.ex("A2", "完成句子", "8", E["n_lyon3"],
     "À Strasbourg, il y a ___ marchés sur la Grande Île.")
f.ex("B1", "完成句子", "gâteau", E["n_lyon4"],
     "La bûche de Noël est un ___ : on la mange au dessert.")
f.ex("B1", "完成句子", "132", E["n_lyon5"],
     "Le repas de fête coûte en moyenne ___ euros.")
f.ex("A2", "完成句子", "19 ans", E["n_lyon6"],
     "Shana Mendes, Miss France 2027, a ___.")
f.end_report()

ix = COLX[3]
image(p, "strasbourg-orfevres.jpg", ix + 61, 200, 300, 227)
cy3 = caption(p, ix + 61, 427, 300, "La rue des Orfèvres, dans la vieille ville de Strasbourg, près de la cathédrale.",
              "Valentin R., CC0, via Wikimedia Commons")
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
p.para(ix + 22, zy3 + 78, "8 marchés sur la Grande Île. Le 24 décembre, fermeture à 18 heures ; le 25, plus de chalets.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, zy3 + 190, E["zoom_note"], 20, "sans", False, GREY, CW - 44, 1.4)
dy3 = zy3 + 300 + 26
p.rect(ix, dy3, CW, 380, fill=BOX)
p.text(ix + 22, dy3 + 40, E["head_dates3"], 23, "sans", True, OLIVE)
dates3 = [
    ("lun. 21 déc.", "Le solstice, à 21 h 50"),
    ("mer. 23 déc.", "Cinéma : films des familles"),
    ("jeu. 24 déc.", "Strasbourg ferme à 18 h"),
    ("ven. 25 déc.", "Noël, jour férié"),
    ("dim. 27 déc.", "Rugby : sept matches"),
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
p.para(ix, py3 + 74, "Une bûche fruitée et légère, ou la bûche classique au chocolat ? Écrivez votre avis en deux phrases pour le courrier des lecteurs (page 7).", 20.5, "serif", False, INK, CW, 1.4)
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 =================
CURPAGE[0] = 4
p = BSPage4()
p.band(E["band_p4"], "Le Lucerna", E["band_p4_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("Rugby : le dimanche des sept matches ; le foot fait une pause", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Dimanche 27 décembre, sept matches de rugby se jouent le même jour. C'est le Boxing Day du Top 14, la 13e journée du championnat : Pau – Clermont à 14 heures, quatre matches à 16 heures — Castres – Bordeaux-Bègles, Montpellier – Bayonne, Perpignan – Lyon, Vannes – La Rochelle — puis le derby parisien Racing 92 – Stade Français à 18 h 05, et Toulouse – Toulon à 21 h 05, au Stadium de Toulouse.")
f.para("Et le football ? La Ligue 1 fait sa trêve hivernale : la 14e journée, du vendredi 11 au dimanche 13 décembre, était la dernière de l'année civile. Il n'y a pas de Ligue 1 pendant la semaine de Noël ; la reprise est prévue le week-end du samedi 2 et dimanche 3 janvier 2027. Le samedi 2 janvier, le Top 14 joue aussi : le premier week-end de l'année sera très sportif.")
f.para("Et la Coupe de France ? Les 32es de finale se sont joués du vendredi 18 au dimanche 20 décembre : le PSG a gagné 6-0 à Brest contre La Saint-Pierre de Milizac, et l'OM 5-0 à Toulouse contre Castanet. Le tirage des 16es, dimanche soir, envoie le PSG à Concarneau et l'OM à Thaon, le week-end du 9 et 10 janvier. Le PSG a aussi gagné la finale intercontinentale le 16 décembre, 2-0 contre Mamelodi Sundowns. En handball, les Bleues sont championnes d'Europe : 28-18 contre l'Allemagne, le 20 décembre à Katowice.")
f.para("Et le ski ? Les stations ouvrent pour les vacances : le 21 décembre, on relevait jusqu'à 190 cm en haut des pistes à Tignes et à l'Alpe d'Huez, et la neige tombait aussi sur les Pyrénées. Les massifs plus bas, comme le Jura et les Vosges, restaient peu enneigés. Pendant la semaine de Noël, c'est la haute saison : les forfaits et les logements coûtent plus cher, et les pistes sont pleines dès le matin. Le vendredi 25 décembre, on peut skier : les remontées ouvrent comme les autres jours, dans la plupart des stations.")
f.para("Sept matches de rugby, pas de Ligue 1, des pistes pleines : le sport de Noël, en France, se regarde en famille, après le réveillon. Voici les résultats du dimanche 27 décembre : Pau – Clermont 30-26, Castres – Bordeaux-Bègles 17-45, Montpellier – Bayonne 27-13, Perpignan – Lyon 17-15, Vannes – La Rochelle 32-30, Racing 92 – Stade Français 37-39 et Toulouse – Toulon 31-6.")
f.gloss(E["g4"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read4"])
f.ex("B1", "单选", "A", E["n_mcq1"],
     "Le dimanche 27 décembre, il y a... A. sept matches de rugby　B. un match　C. pas de rugby")
f.ex("B1", "单选", "B", E["n_mcq2"],
     "Toulouse – Toulon, c'est... A. à 14 h　B. à 21 h 05　C. à 16 h")
f.ex("B1", "单选", "C", E["n_mcq3"],
     "Le premier match du dimanche, c'est... A. Toulouse – Toulon　B. le derby parisien　C. Pau – Clermont")
f.ex("B1", "单选", "B", E["n_mcq4"],
     "Le derby Racing 92 – Stade Français... A. à 14 h　B. à 18 h 05　C. à 21 h 05")
f.ex("B1", "单选", "A", E["n_mcq5"],
     "La Ligue 1 reprend... A. le week-end du 2-3 janvier　B. le 25 décembre　C. le 27 décembre")
f.bridge(E["bridge_match4"])
f.match_set("B1", "词汇配对",
            ["un essai", "une piste", "un derby", "la trêve"],
            ["cinq points au rugby", "le chemin du ski",
             "un match entre deux rivaux proches", "la pause des fêtes"],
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
f.para("Le Boxing Day, c'est le rugby du surlendemain de Noël : au rugby, le ballon avance à la main, de passe en passe, moins vite qu'au football, où on le frappe du pied. Les familles viennent au stade, les enfants portent des bonnets, et les commentateurs parlent vite. Pour les lecteurs de français, c'est une leçon gratuite : les mêmes phrases reviennent — « il marque ! », « quel essai ! » — et les noms des villes deviennent familiers.", 23.5)
f.para("Dimanche 27, de 14 heures à 21 h 05 : sept matches, un seul jour. Et le week-end du 2-3 janvier : la Ligue 1 reprend, le Top 14 continue.", 23.5)
f.bridge(E["bridge_treve"])
f.head(E["head_debat4"], 25)
f.para("Sept matches le même dimanche : une belle fête du rugby, ou trop de sport en un jour ? Discutez en classe : deux phrases pour, deux phrases contre.", 23.5)
f.box("PHRASES DU COMMENTATEUR", [
    ("« Allez ! » — " + E["box_allez"] + "　« Quelle action ! » — " + E["box_action"], "serif", False, INK, 21.5, 1.42),
    ("« Il marque ! » — " + E["box_marque"] + "　« C'est gagné ! » — " + E["box_gagne"], "serif", False, INK, 21.5, 1.42),
], tsize=21)
f.end_report()

ix = COLX[3]
image(p, "les-menuires.jpg", ix, 200, CW, 300)
cy4 = caption(p, ix, 500, CW, "Les Menuires, en Savoie : les pistes des vacances de Noël, photographiées un 25 décembre.",
              "Markfox2, domaine public, via Wikimedia Commons")
cy4b = cy4 + 26
p.rect(ix, cy4b, CW, 300, fill=BOX)
p.text(ix + 22, cy4b + 40, E["head_chiffres"], 23, "sans", True, OLIVE)
p.para(ix + 22, cy4b + 78, "7 matches le dimanche 27 décembre. 14 h : Pau – Clermont. 18 h 05 : le derby parisien. 21 h 05 : Toulouse – Toulon.", 21.5, "serif", False, INK, CW - 44, 1.42)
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
p.para(ix + 22, sy4 + 80, "Dimanche 27 décembre : le Boxing Day du Top 14. Week-end du 2-3 janvier : la Ligue 1 reprend.", 21.5, "serif", False, INK, CW - 44, 1.42)
mf = Flow(p, [(ix, CW)], sy4 + 218 + 30, 2560, tag="P4-micro")
mf.head(E["head_micro"], 24)
mf.bridge(E["bridge_micro4"])
mf.ex("B1", "完成句子", "27", E["n_micro4a"],
      "Le Boxing Day du Top 14, c'est le dimanche ___ décembre.", size=23)
mf.ex("B1", "完成句子", "7", E["n_micro4b"],
      "Dimanche, il y a ___ matches de rugby.", size=23)
mf.ex("B1", "完成句子", "21 h 05", E["n_micro4c"],
      "Toulouse – Toulon commence à ___.", size=23)
mf.ex("A2", "完成句子", "14 h", E["n_micro4d"],
      "Pau – Clermont commence à ___.", size=23)
mf.ex("B1", "完成句子", "janvier", E["n_micro4e"],
      "La Ligue 1 reprend au début du mois de ___.", size=23)
mf.ex("B1", "完成句子", "ski", E["n_micro4f"],
      "Pendant les vacances, on fait du ___ dans les Alpes.", size=23)
mf.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
