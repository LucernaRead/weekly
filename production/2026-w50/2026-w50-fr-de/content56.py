# -*- coding: utf-8 -*-
"""W50 FR core VOL.7 — P5 + P6. Press time 30 Nov 2026."""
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
f.title("Samedi 5 décembre : Star Academy, comédie musicale et écrans", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Samedi 5 décembre, à 21 h 10, c'est le prime de la Star Academy : la quatorzième saison, sur TF1, depuis le 10 octobre. Dix élèves, de 18 à 26 ans, un château, des cours de chant et de danse, et un public qui vote. Le parrain de la saison, c'est Vianney ; le directeur, Mosimann ; le présentateur, Nikos Aliagas. L'hymne de la saison, c'est « Dans un autre monde », de Céline Dion.")
f.para("Samedi 28 novembre, c'était le prime des face-à-face : Ydriss, 19 ans, a été éliminé — les élèves ont voté, quatre voix contre deux, en faveur de Brieuc. Mélina a été sauvée par le public, Leeloo par les professeurs. Cameron, lui, est immunisé : il a battu Félix sur « Couleur menthe à l'eau », d'Eddy Mitchell. C'est lui qui ouvrira le prime du samedi 5 décembre, placé sous le signe de la comédie musicale, avec Soprano et Angèle en invités. Il reste dix élèves. Le prime suivant passe exceptionnellement au vendredi 11 décembre.")
f.para("Et les écrans ? Jeudi 26 novembre, le Sénat a voté une taxe de 3 % sur les plateformes qui donnent accès à l'actualité — moteurs de recherche, réseaux sociaux, plateformes vidéo, messageries — et sur les intelligences artificielles qui exploitent la presse. L'amendement vient du sénateur Cédric Vial, contre l'avis du gouvernement. Rien n'est acquis : vote solennel sur l'ensemble du budget le 9 décembre, puis commission mixte paritaire à la mi-décembre. La question : qui paie pour l'info, à l'ère de l'IA ?")
f.para("Samedi 12 décembre, c'est aussi Miss France : 31 candidates, de 18 à 38 ans, venues de toutes les régions. La plus âgée, Mandy Goudal (Poitou-Charentes), a 38 ans et deux enfants. Regarder une émission, c'est déjà lire : chaque prime a une histoire, chaque histoire des mots nouveaux. Et le soir, on peut aussi donner au Téléthon : le samedi 5 décembre, la télévision, c'est aussi la solidarité.")
f.gloss(E["g5"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read5"])
f.ex("B1", "单选", "B", E["n_photo1"],
     "Le prime de la Star Academy, c'est le... A. vendredi　B. samedi　C. dimanche")
f.ex("B1", "单选", "B", E["n_photo2"],
     "Ydriss a été éliminé... A. par le public　B. par les élèves　C. par les professeurs")
f.ex("B1", "单选", "B", E["n_photo3"],
     "La taxe sur les plateformes, c'est... A. 1 %　B. 3 %　C. 5 %")
f.ex("B1", "单选", "A", E["n_photo4"],
     "Les invités du 5 décembre, ce sont... A. Soprano et Angèle　B. Vianney et Mosimann　C. Céline Dion")
f.ex("B1", "单选", "C", E["n_photo5"],
     "Le prime du 11 décembre, c'est... A. samedi　B. dimanche　C. vendredi")
f.bridge(E["bridge_fill5"])
f.ex("B1", "完成句子", "samedi", E["n_fill5a"],
     "Le prime de la Star Academy, c'est le ___.")
f.ex("B1", "完成句子", "comédie musicale", E["n_fill5b"],
     "Le prime du 5 décembre, c'est la ___.")
f.ex("B1", "完成句子", "Soprano", E["n_fill5c"],
     "___ et Angèle sont invités samedi.")
f.ex("B1", "完成句子", "10", E["n_fill5d"],
     "Il reste ___ élèves au château.")
f.ex("B1", "完成句子", "comparer", E["n_fill5e"],
     "Avant d'acheter, il faut ___ les prix.")
f.ex("A2", "完成句子", "aller", E["n_fill5f"],
     "Pour voir la soirée, on peut ___ au Futuroscope.")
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
image(p, "cheret-athenee.jpg", ix + 81, 200, 260, 304)
cy5 = caption(p, ix + 81, 504, 260, "Chéret, affiche de l'Athénée-Comique (XIXe siècle) : la comédie musicale avant la télévision.",
              "Jules Chéret (1836-1932), domaine public")
sy5 = cy5 + 26
p.rect(ix, sy5, CW, 315, fill=BOX)
p.text(ix + 22, sy5 + 40, E["head_sortir"], 23, "sans", True, OLIVE)
p.para(ix + 22, sy5 + 78, "Samedi 5 : Star Academy (comédie musicale, 21 h 10). Mercredi 9 : cinéma (Jeunet, Honoré). Samedi 12 : Miss France, PSG – Paris FC. Dimanche 13 : Lyon – Marseille.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, sy5 + 232, E["sortir_note"], 21.5, "serif", False, INK, CW - 44, 1.42)
qy5 = sy5 + 315 + 26
p.rect(ix, qy5, CW, 400, fill="#f0eee5")
p.text(ix + 22, qy5 + 40, E["head_mots_photo"], 22, "sans", True, OLIVE)
mots5 = E["mots_photo"]
yy5 = qy5 + 82
for m in mots5:
    p.text(ix + 22, yy5, m, 21.5, "serif", False, INK)
    yy5 += 37
dy5 = qy5 + 400 + 26
p.rect(ix, dy5, CW, 480, fill=BOX)
p.text(ix + 22, dy5 + 40, E["head_cine"], 20, "sans", True, OLIVE)
p.para(ix + 22, dy5 + 78, "Mercredi 9 décembre : « Changer l'eau des fleurs » (Jean-Pierre Jeunet, Leïla Bekhti, 2 h 12), « Mariage au goût d'orange » (Christophe Honoré, Adèle Exarchopoulos, Vincent Lacoste, Paul Kircher), « Wildwood » (Laika, Travis Knight), « Le Chat chapeauté » (voix française : Ahmed Sylla) et « Everybody Digs Bill Evans ».", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, dy5 + 400, E["cine_note"], 20, "sans", False, GREY, CW - 44, 1.4)
ty5 = dy5 + 480 + 26
p.rect(ix, ty5, CW, 2560 - ty5, fill=BOX)
p.text(ix + 22, ty5 + 40, E["head_debat"], 23, "sans", True, OLIVE)
p.para(ix + 22, ty5 + 78, "Un film au cinéma ou à la maison ? Discutez en classe : deux phrases pour, deux phrases contre. Et vous, faut-il faire payer les plateformes pour l'info ?", 21.5, "serif", False, INK, CW - 44, 1.42)
p.foot(5)
p.save(f"{OUT}/p5-jeunesse.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 =================
CURPAGE[0] = 6
p = BSPage4()
p.band(E["band_p6"], "Le Lucerna", E["band_p6_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1300, tag="P6-deep")
f.title("Après l'échec de la CMP : deux budgets, une date butoir", 32)
f.byline("Par la rédaction　Niveau de lecture : B2")
f.para("Jeudi 26 novembre, la commission mixte paritaire a échoué : sept députés et sept sénateurs n'ont pas trouvé de texte commun sur le budget de la Sécu pour 2027. Le point de blocage : la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.", 23)
f.para("La suite ? Le texte repart en nouvelle lecture : commission des Affaires sociales la semaine du 30 novembre, puis examen en séance à l'Assemblée à partir du lundi 7 décembre. L'Assemblée aura le dernier mot ; le délai de cinquante jours a expiré le 26 novembre à minuit.", 23)
f.para("Et le budget de l'État ? Le Sénat vote l'ensemble du budget le mercredi 9 décembre, après 16 h 30 ; les recettes ont été adoptées le 29 novembre, par 194 voix contre 119. La date limite, c'est le jeudi 17 décembre à minuit (article 47) : au-delà, le gouvernement peut passer par ordonnance ; le 49.3 n'est pas exclu.", 23)
f.para("Et les sondages ? Deux instituts disent la même chose pour la présidentielle de 2027 : Marine Le Pen en tête au premier tour, entre 31 et 36 %, et Jean-Luc Mélenchon deuxième, entre 17 et 19,5 %. Mais un sondage n'est qu'une photo, avec une marge d'erreur de 1,5 à 3,1 points.", 23)
f.para("Il est prévu que le Sénat vote l'ensemble du budget le mercredi 9 décembre. Si la commission mixte paritaire de décembre échouait, l'Assemblée reprendrait le texte.", 23)
f.gloss(E["g6"])
f.end_report()

chx, chw = COLX[0], 2 * CW + GUT
chy = 1330
chart_rows = [
    ("23 oct.", "Rejet 115–1 des recettes de la Sécu", OLIVE),
    ("4 nov.", "Rejet 458–0 des recettes du budget", OLIVE),
    ("18 nov.", "Vote solennel : la Sécu, 201–124", OLIVE),
    ("26 nov.", "La CMP échoue, pas de texte commun", OLIVE),
    ("29 nov.", "Recettes du budget adoptées, 194–119", OLIVE),
    ("7 déc.", "Nouvelle lecture à l'Assemblée", OLIVE),
    ("9 déc.", "Vote solennel : le budget de l'État", OLIVE),
    ("17 déc.", "Date limite (art. 47)", OLIVE),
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
e6.head(E["head_lire"], 25)
e6.bridge(E["bridge_chart"])
e6.ex("B2", "图表读数", "B", E["n_chart1"],
      "Le 23 octobre : les recettes... A. adoptées　B. rejetées　C. reportées", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart2"],
      "Le 4 novembre, le vote... A. 115–1　B. 458–0　C. 404–1", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart3"],
      "Le vote sur la Sécu... A. 9 nov.　B. 18 nov.　C. 20 nov.", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart4"],
      "Le vote solennel sur le budget... A. 7 déc.　B. 9 déc.　C. 17 déc.", size=20.5, gap=5)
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
g2.ex("B2", "完成句子", "a échoué", E["n_micro6a"],
      "Le 26 novembre, la CMP ___.", size=21.5)
g2.ex("B2", "完成句子", "ont adopté", E["n_micro6b"],
      "Le 29 novembre, les sénateurs ___ les recettes du budget.", size=21.5)
g2.ex("B2", "完成句子", "va", E["n_micro6c"],
      "Lundi 7 décembre, le texte ___ en nouvelle lecture.", size=21.5)
g2.ex("B1", "完成句子", "peut", E["n_micro6d"],
      "Le calendrier ___ encore bouger.", size=21.5)
g2.ex("B1", "完成句子", "18 avril 2027", E["n_micro6e"],
      "Le premier tour de la présidentielle a lieu le ___.", size=21.5)
g2.box(E["head_3dates"], [
    ("23 oct. — rejet 115–1 des recettes de la Sécu.", "serif", False, INK, 21.5, 1.42),
    ("26 nov. — la CMP échoue.", "serif", False, INK, 21.5, 1.42),
    ("9 déc. — vote solennel : le budget de l'État.", "serif", False, INK, 21.5, 1.42),
], tsize=21)
g2.head(E["head_debat"], 25)
g2.para("Faut-il annoncer un programme avant les résultats ? Discutez : deux phrases pour, deux phrases contre — en distinguant « prévu » et « décidé ».", 23.5)
g2.head("APRÈS LE VOTE", 25)
g2.para("Après l'échec de la CMP, le texte repart à l'Assemblée : c'est la navette parlementaire, les allers-retours entre les deux chambres. Si le désaccord persiste, l'Assemblée aura le dernier mot. Et le budget de l'État ? Le Sénat le vote le mercredi 9 décembre, après 16 h 30 ; la date limite, c'est le jeudi 17 décembre à minuit.", 23.5)
g2.end_report()
p.foot(6)
p.save(f"{OUT}/p6-politique.svg")
print("P6 saved, exercises so far:", len(REG))
