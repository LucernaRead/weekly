# -*- coding: utf-8 -*-
"""W48 FR core VOL.5 — P5 + P6. Press time 16 Nov 2026."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 =================
CURPAGE[0] = 5
p = BSPage4()
p.band(E["band_p5"], "Le Lucerna", E["band_p5_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P5-main")
f.title("Vendredi 27 novembre : le Black Friday", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Vendredi 27 novembre, c'est le Black Friday : une journée de promotions, venue des États-Unis, en magasin et sur Internet. En 2026, elle tombe le lendemain de Thanksgiving, le quatrième jeudi de novembre. Les promotions commencent dès le lundi 23 novembre : c'est la Black Week, jusqu'au Cyber Monday, lundi 30 novembre, le jour des offres en ligne.")
f.para("En France, le Black Friday n'a aucune existence légale : ce n'est ni un jour férié, ni une période de soldes. Mais les règles existent : le prix barré doit être le prix le plus bas des trente derniers jours, depuis le 28 mai 2022. En ligne, on a quatorze jours pour renvoyer un vêtement, à compter du lendemain de la réception.")
f.para("Comment acheter malin ? On note les prix avant, on compare, on vérifie le prix de référence. Une vraie bonne affaire, c'est un prix qui baisse vraiment — pas un prix qui monte avant de baisser. Et on se demande toujours : est-ce que j'en ai vraiment besoin ?")
f.para("Et si on ne veut pas acheter ? Samedi 21 novembre a commencé la Semaine européenne de la réduction des déchets, jusqu'au 29 novembre. En France, c'est l'ADEME qui coordonne la semaine. Le thème de 2026 : « Passer de l'ultra-conso à la consommation responsable ». Le programme ? Des vide-dressings, des ateliers de réparation, des marchés de seconde main, partout en France. Comme dit l'ADEME : le meilleur déchet est celui qu'on ne produit pas.")
f.para("Mercredi 25 novembre, le cinéma sort vingt et un nouveaux films. Le plus attendu pour les familles, c'est « Billie, à la croisée des mondes », le nouveau Disney, un film d'animation de 1 heure 49. À côté, « Mon beau-père, ma belle-fille et moi », une comédie avec Ben Stiller, Robert De Niro et Ariana Grande, et « Paper Tiger », le thriller de James Gray, avec Adam Driver et Scarlett Johansson. « Un bon petit soldat », de Stéphane Brizé, raconte une responsable des ressources humaines face à un management toxique. Six films, six histoires : choisissez votre séance du mercredi soir.")
f.gloss(E["g5"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read5"])
f.ex("B1", "单选", "B", E["n_photo1"],
     "Le Black Friday, c'est le... A. jeudi 26　B. vendredi 27　C. samedi 28")
f.ex("B1", "单选", "A", E["n_photo2"],
     "« Billie, à la croisée des mondes », c'est... A. un film d'animation　B. un match　C. une foire")
f.ex("B1", "单选", "B", E["n_photo3"],
     "« Paper Tiger », c'est un film de... A. Francis Lawrence　B. James Gray　C. Mipo O")
f.ex("B1", "单选", "A", E["n_photo4"],
     "Dans « Demain je tombe amoureux », le professeur, c'est... A. Fabrice Luchini　B. Johnny Depp　C. Guillermo Guiz")
f.ex("B1", "单选", "B", E["n_photo5"],
     "« Un bon petit soldat », c'est l'histoire... A. d'une partie de Trivial Pursuit　B. du monde du travail　C. d'un concert")
f.bridge(E["bridge_fill5"])
f.ex("B1", "完成句子", "lundi", E["n_palais"],
     "La Black Week commence ___ 23 novembre.")
f.ex("B1", "完成句子", "animation", E["n_legende"],
     "« Billie », c'est un film d'___.")
f.ex("B1", "完成句子", "Driver", E["n_vernissage"],
     "« Paper Tiger », c'est avec Adam ___.")
f.ex("B1", "完成句子", "29", E["n_photographes"],
     "La Semaine de la réduction des déchets se termine le ___ novembre.")
f.ex("B1", "完成句子", "produit", E["n_depp"],
     "Le meilleur déchet est celui qu'on ne ___ pas.")
f.ex("A2", "完成句子", "acheter", E["n_mercredi_cine"],
     "Acheter en seconde main, c'est ___ d'occasion.")
f.bridge(E["bridge_match5"])
f.match_set("B1", "词汇配对",
            ["une remise", "un prix barré", "la seconde main", "un atelier"],
            ["une réduction de prix", "le prix avant la promotion, barré",
             "acheter des objets déjà utilisés", "le lieu où l'on répare ensemble"],
            ["a", "b", "c", "d"],
            [E["m_remise"], E["m_barre"], E["m_seconde"], E["m_atelier"]],
            instr=E["instr_match"])
f.bridge(E["bridge_dialogue5"])
f.ex("B1", "完成句子", "des billets", E["n_dial1"],
     "— Tu as pris ___ pour mercredi ? — Oui, pour toi et moi.")
f.ex("B1", "完成句子", "deux", E["n_dial2"],
     "— Tu as pris combien de billets ? — ___, pour toi et moi.")
f.para("Regarder un film, c'est déjà lire : chaque film a une histoire, chaque histoire des mots nouveaux. Et le soir, on peut aussi réparer un vieux pull : le mercredi 25 novembre est un jour de sorties, comme un samedi.")
f.box("ACHETER MALIN", [("« Un prix barré, c'est une promesse : on vérifie avant d'acheter. » — dit-on. Et vous, achetez-vous d'occasion ?", "serif", False, INK, 22, 1.5), (E["debat5_note"], "sans", False, GREY, 21, 1.45)], bsize=22, tsize=22, pad=16, gap=10)
f.end_report()

ix = COLX[3]
image(p, "melies-lune.jpg", ix, 200, CW, 270)
cy5 = caption(p, ix, 470, CW, "Georges Méliès, 1902 : la fusée dans l'œil de la Lune — le premier grand trucage du cinéma.",
              "Georges Méliès (1861-1938), Le Voyage dans la Lune, domaine public")
sy5 = cy5 + 26
p.rect(ix, sy5, CW, 470, fill=BOX)
p.text(ix + 22, sy5 + 40, E["head_sortir"], 23, "sans", True, OLIVE)
p.para(ix + 22, sy5 + 78, "Mercredi 25 : cinéma (21 sorties). Jeudi 26 : Thanksgiving. Vendredi 27 : Strasbourg ouvre, Black Friday. Dimanche 29 : Avent, fin de la SERD.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, sy5 + 320, E["sortir_note"], 21.5, "serif", False, INK, CW - 44, 1.42)
qy5 = sy5 + 470 + 26
p.rect(ix, qy5, CW, 400, fill="#f0eee5")
p.text(ix + 22, qy5 + 40, E["head_mots_photo"], 21, "sans", True, OLIVE)
mots5 = E["mots_photo"]
yy5 = qy5 + 82
for m in mots5:
    p.text(ix + 22, yy5, m, 21.5, "serif", False, INK)
    yy5 += 37
dy5 = qy5 + 400 + 26
p.rect(ix, dy5, CW, 480, fill=BOX)
p.text(ix + 22, dy5 + 40, E["head_cine"], 20, "sans", True, OLIVE)
p.para(ix + 22, dy5 + 78, "Mercredi 25 novembre : « Billie, à la croisée des mondes » (Disney, 1 h 49), « Mon beau-père, ma belle-fille et moi » (John Hamburg, 1 h 45), « Paper Tiger » (James Gray, 1 h 55), « Demain je tombe amoureux » (Martin Provost, Fabrice Luchini), « Un bon petit soldat » (Stéphane Brizé, 1 h 42) et « Le Noël d'Ernest et Célestine ».", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, dy5 + 400, E["cine_note"], 20, "sans", False, GREY, CW - 44, 1.4)
ty5 = dy5 + 480 + 26
p.rect(ix, ty5, CW, 2560 - ty5, fill=BOX)
p.text(ix + 22, ty5 + 40, E["head_debat"], 23, "sans", True, OLIVE)
p.para(ix + 22, ty5 + 78, "Un film au cinéma ou à la maison ? Discutez en classe : deux phrases pour, deux phrases contre. Et vous, achetez-vous d'occasion ?", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, ty5 + 285, E["debat5_note"], 20, "sans", False, GREY, CW - 44, 1.4)
p.foot(5)
p.save(f"{OUT}/p5-jeunesse.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 =================
CURPAGE[0] = 6
p = BSPage4()
p.band(E["band_p6"], "Le Lucerna", E["band_p6_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1300, tag="P6-deep")
f.title("Le Sénat vote mercredi 18 : et après ?", 32)
f.byline("Par la rédaction　Niveau de lecture : B2")
f.para("Cette semaine, le Sénat examine le projet de loi de financement de la Sécurité sociale pour 2027. La discussion générale s'ouvre lundi 9 novembre ; ensuite, les sénateurs discutent les articles, un par un. Le texte qu'ils examinent est celui du gouvernement, dans sa version initiale. Plus de 1 200 amendements ont été déposés.")
f.para("Pourquoi la version initiale ? Parce que le 23 octobre, l'Assemblée nationale a rejeté la partie « recettes » du texte, par 115 voix contre 1. Le rejet a arrêté l'examen : la partie « dépenses » n'a jamais été débattue par les députés. La commission des affaires sociales du Sénat a préparé son rapport le mercredi 4 novembre.")
f.para("Pendant les débats, les sénateurs ont changé le texte : le 13 novembre, ils ont adopté la première partie, celle des recettes, par 200 voix contre 110. Dans la nuit du 12 au 13 novembre, ils ont supprimé la taxe de 1,1 milliard d'euros sur les mutuelles. Le 13 novembre, ils ont défendu les cures thermales. La commission propose aussi de relever de 1 260 à 1 500 euros le montant jusqu'auquel les pensions sont indexées sur l'inflation.")
f.para("Attention, lecteurs : au moment de mettre sous presse, lundi 16 novembre, le vote solennel n'a pas encore eu lieu. Il est prévu mercredi 18 novembre : les explications de vote commencent à 16 h 30, avant le scrutin public solennel. Le résultat sera dans le VOL.6. Le gouvernement veut ramener le déficit de la Sécu de 21,8 à 12,7 milliards d'euros en 2027 ; la commission du Sénat s'engage à tenir ce niveau de déficit.")
f.gloss(E["g6"])
f.end_report()

chx, chw = COLX[0], 2 * CW + GUT
chy = 1330
chart_rows = [
    ("23 oct.", "Rejet 115–1 des recettes de la Sécu", OLIVE),
    ("4 nov.", "Rejet 458–0 des recettes du budget", OLIVE),
    ("12–13 nov.", "Taxe sur les mutuelles supprimée", OLIVE),
    ("13 nov.", "Le Sénat adopte les recettes de la Sécu", OLIVE),
    ("18 nov.", "Vote solennel : la Sécu", OLIVE),
    ("20 nov.", "Le Sénat examine le budget de l'État", OLIVE),
    ("26 nov.", "Fin du délai de 50 jours (art. 47-1)", OLIVE),
    ("9 déc.", "Vote solennel : le budget de l'État", OLIVE),
]
chart_h = 90 + len(chart_rows) * 44 + 60
p.rect(chx, chy, chw, chart_h, fill=BOX)
p.text(chx + 22, chy + 40, E["head_chart"], 24, "sans", True, OLIVE)
p.text(chx + 22, chy + 74, E["chart_sub"], 19, "sans", False, GREY)
byy = chy + 90
for d, t, col in chart_rows:
    p.text(chx + 22, byy + 22, d, 21, "sans", True, OLIVE)
    p.text(chx + 200, byy + 22, t, 21.5, "serif", False, INK)
    byy += 44
p.text(chx + 22, byy + 14, "Source : ordre du jour du Sénat ; Public Sénat.", 18.5, "sans", False, GREY)
p.text(chx + 22, byy + 40, E["chart_note"], 19, "sans", False, GREY)

e6 = Flow(p, [(COLX[0], CW), (COLX[1], CW)], chy + chart_h + 24, 2560, tag="P6-ex")
e6.head(E["head_lire"], 25)
e6.bridge(E["bridge_chart"])
e6.ex("B2", "图表读数", "B", E["n_chart1"],
      "Le 23 octobre : les recettes... A. adoptées　B. rejetées　C. reportées", size=20.5, gap=8)
e6.ex("B2", "图表读数", "B", E["n_chart2"],
      "Le 4 novembre, le vote... A. 115–1　B. 458–0　C. 404–1", size=20.5, gap=8)
e6.ex("B2", "图表读数", "B", E["n_chart3"],
      "Le vote sur la Sécu... A. 9 nov.　B. 18 nov.　C. 20 nov.", size=20.5, gap=8)
e6.ex("B2", "图表读数", "B", E["n_chart4"],
      "Le budget de l'État, dès le... A. 9 nov.　B. 20 nov.　C. 26 nov.", size=20.5, gap=8)
e6.ex("B1", "图表读数", "C", E["n_chart5"],
      "Le vote sur le budget... A. 18 nov.　B. 26 nov.　C. 9 déc.", size=20.5, gap=8)
e6.ex("B1", "图表读数", "B", E["n_chart6"],
      "Cinquante jours, jusqu'au... A. 9 nov.　B. 26 nov.　C. 18 déc.", size=20.5, gap=8)
e6.head(E["head_mots6"], 25)
e6.match_set("B2", "词汇配对",
              ["un sénateur", "rejeter", "un vote", "une commission"],
              ["un élu du Sénat", "dire non à un texte",
               "décider ensemble", "le groupe qui prépare"],
              ["a", "b", "c", "d"],
              [E["m_senateur"], E["m_rejeter"], E["m_vote"], E["m_commission"]],
              gap=8, instr=E["instr_match"])
e6.end_report()

g = Flow(p, [(COLX[2], CW), (COLX[3], CW)], 200, 1300, tag="P6-opinion")
g.head(E["head_opinion"], 25)
g.para("À mon avis, ...　Selon les chiffres, ...　D'après le calendrier, ... Trois portes pour commencer une phrase d'opinion — et une règle : on distingue le programme prévu et le résultat connu.", 23.5)
g.box("LES PHRASES DES JOURNAUX", [
    ("« Le texte part au Sénat. » — " + E["box_senat"], "serif", False, INK, 21.5, 1.42),
    ("« Ce calendrier peut encore bouger. » — " + E["box_bouger"], "serif", False, INK, 21.5, 1.42),
    ("« Les résultats ne sont pas connus. » — " + E["box_connus"], "serif", False, INK, 21.5, 1.42),
])
g.head("IL EST PRÉVU QUE + SUBJONCTIF", 23)
g.para("Après « il est prévu que », le verbe passe au subjonctif : examiner → examine, voter → vote, changer → change. C'est la forme des journaux quand le programme est prévu mais pas encore réalisé.", 23.5)
g.bridge(E["bridge_prevu"])
g.end_report()

g2 = Flow(p, [(COLX[2], CW), (COLX[3], CW)], 1330, 2560, tag="P6-micro")
g2.head(E["head_comp6"], 24)
g2.bridge(E["bridge_comp6"])
g2.ex("B1", "完成句子", "plus long", E["n_comp6a"],
      "Un débat au Sénat est ___ (long) qu'un concert.", size=21.5)
g2.ex("B2", "完成句子", "moins simple", E["n_comp6b"],
      "Le budget est ___ (simple) qu'un calendrier. (moins)", size=21.5)
g2.ex("B2", "完成句子", "aussi important", E["n_comp6c"],
      "Le budget de la Sécu est ___ (important) que le budget de l'État. (aussi)", size=21.5)
g2.head(E["head_micro6"], 25)
g2.bridge(E["bridge_micro6"])
g2.ex("B2", "完成句子", "a adopté", E["n_micro6a"],
      "Le 13 novembre, le Sénat ___ les recettes.", size=21.5)
g2.ex("B2", "完成句子", "ont supprimé", E["n_micro6b"],
      "Dans la nuit du 12 au 13 novembre, les sénateurs ___ la taxe sur les mutuelles.", size=21.5)
g2.ex("B2", "完成句子", "part", E["n_micro6c"],
      "Le texte ___ au Sénat.", size=21.5)
g2.ex("B1", "完成句子", "peut", E["n_micro6d"],
      "Le calendrier ___ encore bouger.", size=21.5)
g2.ex("B1", "完成句子", "connus", E["n_micro6e"],
      "Les résultats du 18 novembre ne sont pas encore ___.", size=21.5)
g2.box(E["head_3dates"], [
    ("23 oct. — rejet 115–1 des recettes de la Sécu.", "serif", False, INK, 21.5, 1.42),
    ("4 nov. — rejet 458–0 des recettes du budget.", "serif", False, INK, 21.5, 1.42),
    ("18 nov. — vote solennel au Sénat (prévu).", "serif", False, INK, 21.5, 1.42),
], tsize=21)
g2.head(E["head_debat"], 25)
g2.para("Faut-il annoncer un programme avant les résultats ? Discutez en classe : deux phrases pour, deux phrases contre — en distinguant « prévu » et « décidé ».", 23.5)
g2.bridge(E["bridge_debat6"])
g2.head("APRÈS LE VOTE", 25)
g2.para("Après le vote du Sénat, le texte repartira vers l'Assemblée : c'est la navette parlementaire, les allers-retours entre les deux chambres. Si le désaccord persiste, une commission mixte paritaire — sept députés et sept sénateurs — cherchera un texte commun.", 23.5)
g2.end_report()
p.foot(6)
p.save(f"{OUT}/p6-politique.svg")
print("P6 saved, exercises so far:", len(REG))
