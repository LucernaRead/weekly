# -*- coding: utf-8 -*-
"""W49 FR core VOL.6 — P5 + P6. Press time 23 Nov 2026."""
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
f.title("Samedi 5 décembre : Star Academy, Astérix, et le Cyber Monday", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Samedi 5 décembre, à 21 h 10, c'est le prime de la Star Academy : la quatorzième saison, sur TF1, depuis le 10 octobre. Dix-sept élèves, de 18 à 26 ans, un château, des cours de chant et de danse, et un public qui vote. Le parrain de la saison, c'est Vianney ; le directeur, Mosimann ; le présentateur, Nikos Aliagas. Le générique, c'est « Dans un autre monde », de Céline Dion.")
f.para("Qui va gagner ? On ne sait pas encore : TF1 n'a pas annoncé la date de la finale. La saison dernière, dix-sept primes, du 18 octobre 2025 au 7 février 2026 : cette année, on attend la finale pour la fin janvier ou le début février 2027 — mais ce n'est pas officiel. En attendant, les élèves chantent, dansent, et apprennent : le 23 novembre, Leeloo était en tête des classements de chant et de danse.")
f.para("Et le Cyber Monday ? Lundi 30 novembre, c'est le jour des offres en ligne — et les jeunes achètent en ligne, beaucoup. La règle d'or : on compare avant d'acheter. Le prix barré doit être le prix le plus bas des trente derniers jours ; en ligne, on a quatorze jours pour changer d'avis. Une vraie bonne affaire, c'est un prix qui baisse vraiment — pas un prix qui monte avant de baisser.")
f.para("Mercredi 2 décembre, le cinéma sort ses films de Noël : le plus attendu pour les familles, c'est « Astérix : Le Royaume de Nubie », un film d'animation de 1 heure 26. À côté, « Violent Night 2 », avec David Harbour en Père Noël qui se bat — un film pour les adultes, pas pour les enfants. Deux Noëls, deux ambiances : le village gaulois, ou la bagarre. Et vous, vous choisissez quel Noël ?")
f.para("Regarder une émission, c'est déjà lire : chaque prime a une histoire, chaque histoire des mots nouveaux. Et le soir, on peut aussi donner au Téléthon : le samedi 5 décembre, la télévision, c'est aussi la solidarité.")
f.gloss(E["g5"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read5"])
f.ex("B1", "单选", "B", E["n_photo1"],
     "Le prime de la Star Academy, c'est le... A. vendredi　B. samedi　C. dimanche")
f.ex("B1", "单选", "A", E["n_photo2"],
     "« Astérix : Le Royaume de Nubie », c'est... A. un film d'animation　B. un match　C. une foire")
f.ex("B1", "单选", "B", E["n_photo3"],
     "« Violent Night 2 », c'est... A. un dessin animé　B. un film pour les adultes　C. un documentaire")
f.ex("B1", "单选", "B", E["n_photo4"],
     "Dans « Behemoth! », le héros est... A. un chanteur　B. un violoncelliste　C. un footballeur")
f.ex("B1", "单选", "B", E["n_photo5"],
     "La date de la finale de la Star Academy... A. est le 7 février　B. n'est pas annoncée　C. est le 5 décembre")
f.bridge(E["bridge_fill5"])
f.ex("B1", "完成句子", "lundi", E["n_fill5a"],
     "Le Cyber Monday a lieu ___ 30 novembre.")
f.ex("B1", "完成句子", "animation", E["n_fill5b"],
     "« Astérix », c'est un film d'___.")
f.ex("B1", "完成句子", "Harbour", E["n_fill5c"],
     "« Violent Night 2 », c'est avec David ___.")
f.ex("B1", "完成句子", "5", E["n_fill5d"],
     "Le prime de la Star Academy, c'est le samedi ___ décembre.")
f.ex("B1", "完成句子", "comparer", E["n_fill5e"],
     "Avant d'acheter, il faut ___ les prix.")
f.ex("A2", "完成句子", "aller", E["n_fill5f"],
     "Pour voir Astérix, on peut ___ au cinéma.")
f.bridge(E["bridge_match5"])
f.match_set("B1", "词汇配对",
            ["un prime", "un plateau", "une séance", "une bonne affaire"],
            ["le direct du samedi soir", "le lieu où l'on tourne l'émission",
             "un film, à une heure précise", "un achat vraiment moins cher"],
            ["a", "b", "c", "d"],
            [E["m_prime"], E["m_plateau"], E["m_seance"], E["m_bonne"]],
            instr=E["instr_match"])
f.bridge(E["bridge_dialogue5"])
f.ex("B1", "完成句子", "le prime", E["n_dial1"],
     "— Tu regardes ___ samedi soir ? — Oui, la Star Academy.")
f.ex("B1", "完成句子", "21 h 10", E["n_dial2"],
     "— À quelle heure ? — À ___.")
f.para("Regarder un film, c'est déjà lire : chaque film a une histoire, chaque histoire des mots nouveaux. Et le soir, on peut aussi donner : le samedi 5 décembre est un jour de sorties.", 23.5)
f.box("ACHETER MALIN", [("« Un prix barré, c'est une promesse : on vérifie avant d'acheter. » — dit-on. Et vous, achetez-vous en ligne ?", "serif", False, INK, 22, 1.5), (E["acheter_note"], "sans", False, GREY, 21, 1.45)], bsize=22, tsize=22, pad=16, gap=10)
f.end_report()

ix = COLX[3]
image(p, "degas-danse.jpg", ix, 200, CW, 270)
cy5 = caption(p, ix, 470, CW, "Degas, La Classe de danse (1874) : répéter, répéter — comme à la Star Academy.",
              "Edgar Degas (1834-1917), La Classe de danse, domaine public")
sy5 = cy5 + 26
p.rect(ix, sy5, CW, 470, fill=BOX)
p.text(ix + 22, sy5 + 40, E["head_sortir"], 23, "sans", True, OLIVE)
p.para(ix + 22, sy5 + 78, "Mercredi 2 : cinéma (Astérix). Vendredi 4 : Téléthon, Toulouse – PSG. Samedi 5 : Lyon s'illumine, Star Academy à 21 h 10. Dimanche 6 : Saint-Nicolas, Marseille – Nice.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, sy5 + 320, E["sortir_note"], 21.5, "serif", False, INK, CW - 44, 1.42)
qy5 = sy5 + 470 + 26
p.rect(ix, qy5, CW, 400, fill="#f0eee5")
p.text(ix + 22, qy5 + 40, E["head_mots_photo"], 23, "sans", True, OLIVE)
mots5 = E["mots_photo"]
yy5 = qy5 + 82
for m in mots5:
    p.text(ix + 22, yy5, m, 21.5, "serif", False, INK)
    yy5 += 37
dy5 = qy5 + 400 + 26
p.rect(ix, dy5, CW, 480, fill=BOX)
p.text(ix + 22, dy5 + 40, E["head_cine"], 20, "sans", True, OLIVE)
p.para(ix + 22, dy5 + 78, "Mercredi 2 décembre : « Astérix : Le Royaume de Nubie » (Alexandre Heboyan, 1 h 26), « Violent Night 2 » (Tommy Wirkola, David Harbour), « Behemoth! » (Tony Gilroy, Pedro Pascal en violoncelliste), « Claude » (Clément Michel, André Dussollier, Valérie Donzelli) et « Un peu avant minuit » (Nicolas Pariser).", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, dy5 + 400, E["cine_note"], 20, "sans", False, GREY, CW - 44, 1.4)
ty5 = dy5 + 480 + 26
p.rect(ix, ty5, CW, 2560 - ty5, fill=BOX)
p.text(ix + 22, ty5 + 40, E["head_debat"], 23, "sans", True, OLIVE)
p.para(ix + 22, ty5 + 78, "Un film au cinéma ou à la maison ? Discutez en classe : deux phrases pour, deux phrases contre. Et vous, donnez-vous au Téléthon ?", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, ty5 + 285, E["debat5_note"], 20, "sans", False, GREY, CW - 44, 1.4)
p.foot(5)
p.save(f"{OUT}/p5-jeunesse.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 =================
CURPAGE[0] = 6
p = BSPage4()
p.band(E["band_p6"], "Le Lucerna", E["band_p6_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1300, tag="P6-deep")
f.title("Après le vote du Sénat : la commission mixte paritaire", 32)
f.byline("Par la rédaction　Niveau de lecture : B2")
f.para("Mercredi 18 novembre, le Sénat a adopté le projet de loi de financement de la Sécurité sociale pour 2027, en première lecture : 201 voix contre 124, et 15 abstentions. Les débats avaient duré du 9 au 17 novembre, avec plus de 1 200 amendements.")
f.para("Qu'est-ce qui a changé ? D'abord, le déficit visé : 14 milliards d'euros, contre 12,7 milliards pour le gouvernement — et 21,8 milliards attendus en 2026. Ensuite, les pensions : le Sénat a supprimé la désindexation partielle, à l'unanimité. Et surtout, il a rétabli la réforme des retraites de 2023 : l'âge légal revient sur le chemin des 64 ans, et la durée de cotisation pour une retraite à taux plein, à 172 trimestres.")
f.para("Dans la nuit du 12 au 13 novembre, les sénateurs avaient aussi supprimé la taxe de 1,1 milliard d'euros sur les mutuelles. Ils ont créé une « taxe lapin » de 5 euros, pour les rendez-vous médicaux manqués sans prévenir.")
f.para("Attention : au moment de mettre sous presse, la suite n'a pas encore eu lieu. Jeudi 26 novembre, une commission mixte paritaire — sept députés et sept sénateurs — se réunit pour chercher un texte commun. Le même jour, à minuit, le délai de cinquante jours expire. Le résultat sera dans le VOL.7. Si la commission échoue, l'Assemblée nationale reprendra le texte — et elle aura le dernier mot.")
f.para("Et les sondages ? Deux instituts disent la même chose pour la présidentielle de 2027 : Marine Le Pen en tête au premier tour, entre 31 et 36 %, et Jean-Luc Mélenchon deuxième, entre 17 et 19,5 %. Mais un sondage n'est qu'une photo, avec une marge d'erreur de 1,5 à 3,1 points.")
f.gloss(E["g6"])
f.end_report()

chx, chw = COLX[0], 2 * CW + GUT
chy = 1330
chart_rows = [
    ("23 oct.", "Rejet 115–1 des recettes de la Sécu", OLIVE),
    ("4 nov.", "Rejet 458–0 des recettes du budget", OLIVE),
    ("12–13 nov.", "Taxe sur les mutuelles supprimée", OLIVE),
    ("13 nov.", "Le Sénat adopte les recettes de la Sécu", OLIVE),
    ("18 nov.", "Vote solennel : la Sécu, 201–124", OLIVE),
    ("20 nov.", "Le Sénat examine le budget de l'État", OLIVE),
    ("26 nov.", "Commission mixte paritaire (prévue)", OLIVE),
    ("9 déc.", "Vote solennel : le budget de l'État", OLIVE),
    ("18 avr. 2027", "Premier tour de la présidentielle", OLIVE),
]
chart_h = 90 + len(chart_rows) * 44 + 50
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
e6.head(E["head_lire"], 23)
e6.bridge(E["bridge_chart"])
e6.ex("B2", "图表读数", "B", E["n_chart1"],
      "Le 23 octobre : les recettes... A. adoptées　B. rejetées　C. reportées", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart2"],
      "Le 4 novembre, le vote... A. 115–1　B. 458–0　C. 404–1", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart3"],
      "Le vote sur la Sécu... A. 9 nov.　B. 18 nov.　C. 20 nov.", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart4"],
      "Le budget de l'État, dès le... A. 9 nov.　B. 20 nov.　C. 26 nov.", size=20.5, gap=5)
e6.ex("B1", "图表读数", "B", E["n_chart5"],
      "La commission mixte paritaire, le... A. 18 nov.　B. 26 nov.　C. 8 déc.", size=20.5, gap=5)
e6.ex("B1", "图表读数", "C", E["n_chart6"],
      "Le premier tour de la présidentielle... A. 18 nov.　B. 26 nov.　C. 18 avr. 2027", size=20.5, gap=5)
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
    ("« Le texte part en commission mixte. » — " + E["box_senat"], "serif", False, INK, 21.5, 1.42),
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
g2.ex("B2", "完成句子", "va", E["n_micro6c"],
      "Jeudi 26 novembre, le texte ___ en commission mixte paritaire.", size=21.5)
g2.ex("B1", "完成句子", "peut", E["n_micro6d"],
      "Le calendrier ___ encore bouger.", size=21.5)
g2.ex("B1", "完成句子", "18 avril 2027", E["n_micro6e"],
      "Le premier tour de la présidentielle a lieu le ___.", size=21.5)
g2.box(E["head_3dates"], [
    ("23 oct. — rejet 115–1 des recettes de la Sécu.", "serif", False, INK, 21.5, 1.42),
    ("18 nov. — vote solennel au Sénat : 201–124.", "serif", False, INK, 21.5, 1.42),
    ("26 nov. — commission mixte paritaire (prévue).", "serif", False, INK, 21.5, 1.42),
], tsize=21)
g2.head(E["head_debat"], 25)
g2.para("Faut-il annoncer un programme avant les résultats ? Discutez : deux phrases pour, deux phrases contre — en distinguant « prévu » et « décidé ».", 23.5)
g2.bridge(E["bridge_debat6"])
g2.head("APRÈS LE VOTE", 25)
g2.para("Après le vote du Sénat, le texte repartira vers l'Assemblée : c'est la navette parlementaire, les allers-retours entre les deux chambres. Si le désaccord persiste, une commission mixte paritaire cherchera un texte commun. La réforme des allègements de charges, elle, est reportée d'un trimestre : elle entrera en vigueur le 1er avril 2027. Et le budget de l'État ? Le Sénat l'examine depuis le 20 novembre ; le vote est prévu autour du 9 décembre.", 23.5)
g2.end_report()
p.foot(6)
p.save(f"{OUT}/p6-politique.svg")
print("P6 saved, exercises so far:", len(REG))
