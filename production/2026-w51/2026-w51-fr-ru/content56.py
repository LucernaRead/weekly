# -*- coding: utf-8 -*-
"""W51 FR core VOL.8 — P5 + P6. Press time 7 Dec 2026."""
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
f.title("Star Academy : Brieuc part, neuf élèves restent", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Samedi 5 décembre, à 21 h 10, c'était le prime de la Star Academy : la quatorzième saison, sur TF1, depuis le 10 octobre. Dix-sept élèves, de 18 à 26 ans, un château, des cours de chant et de danse, et un public qui vote. Le parrain de la saison, c'est Vianney ; le directeur, Mosimann ; le présentateur, Nikos Aliagas. L'hymne de la saison, c'est « Dans un autre monde », de Céline Dion.")
f.para("Le prime du 5 décembre était placé sous le signe de la comédie musicale, avec Soprano, Angèle, Pomme et Camille Yembe en invités. Trois élèves étaient nommés : Brieuc, Félix et Kylian. Nouvelle règle : le public sauve désormais deux élèves, et non un seul — les camarades ne votent plus. Le public a sauvé Félix (« Dancing on My Own », de Calum Scott) et Kylian (« When I Was Your Man », de Bruno Mars). Brieuc, 18 ans, de Court-Saint-Étienne, en Belgique, a été éliminé : il avait chanté « À corps perdu », de Grégory Lemarchal. Il reste neuf élèves au château.")
f.para("Et la tournée ? Noémie a gagné la battle du Top 3, sur « Le monde est stone », de Starmania — le jury a voté à quatre voix sur cinq pour elle. Isabella a obtenu 17,2 sur 20 pour son tableau chanté-dansé sur « Carmen », de Stromae. Ce sont les deux premières élèves qualifiées pour la tournée 2027. Le prime suivant passe exceptionnellement au vendredi 11 décembre : il doit attribuer les six dernières places pour la tournée, qui commence le 6 mars 2027 à Douai. Le résultat sera dans ce numéro.")
f.para("Et le cinéma ? Mercredi 16 décembre, c'est la plus grosse journée de l'année : « Avengers : Doomsday » et « Dune : troisième partie » sortent le même jour (voir page 3). Pour les plus jeunes, « Astérix : Le Royaume de Nubie », sorti le 2 décembre, est toujours à l'affiche : un élixir de jouvence tombé dans la potion magique transforme le village en enfants, et Astérix part chercher l'antidote en Nubie. « Le Chat chapeauté » et « Wildwood », sortis le 9 décembre, sont aussi au programme des fêtes.")
f.para("Le « grand oral de la jeunesse », prévu le lundi 7 décembre à La Villette, à Paris, a été reporté au vendredi 15 janvier 2027. Cette semaine, un « plan Borloo pour la jeunesse » est attendu. Et samedi 12 décembre, c'est la dernière émission de Groland, sur Canal+ : l'émission satirique s'arrête après des décennies à la télévision. Regarder une émission, c'est déjà lire : chaque prime a une histoire, chaque histoire des mots nouveaux.")
f.gloss(E["g5"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read5"])
f.ex("B1", "单选", "B", E["n_photo1"],
     "Le prime de la Star Academy, c'est le... A. vendredi　B. samedi　C. dimanche")
f.ex("B1", "单选", "A", E["n_photo2"],
     "Brieuc a été éliminé... A. par le public　B. par les élèves　C. par les professeurs")
f.ex("B1", "单选", "B", E["n_photo3"],
     "Après le prime du 5 décembre, il reste... A. 10 élèves　B. 9 élèves　C. 8 élèves")
f.ex("B1", "单选", "A", E["n_photo4"],
     "Les invités du 5 décembre, ce sont... A. Soprano et Angèle　B. Vianney et Mosimann　C. Céline Dion")
f.ex("B1", "单选", "C", E["n_photo5"],
     "Le prime du 11 décembre, c'est... A. samedi　B. dimanche　C. vendredi")
f.bridge(E["bridge_fill5"])
f.ex("B1", "完成句子", "samedi", E["n_fill5a"],
     "Le prime de la Star Academy, c'est le ___.")
f.ex("B1", "完成句子", "Brieuc", E["n_fill5b"],
     "___ a été éliminé le 5 décembre.")
f.ex("B1", "完成句子", "Soprano", E["n_fill5c"],
     "___ et Angèle sont invités samedi.")
f.ex("B1", "完成句子", "9", E["n_fill5d"],
     "Il reste ___ élèves au château.")
f.ex("B1", "完成句子", "Dune", E["n_fill5e"],
     "« Avengers : Doomsday » et « ___ » sortent le 16 décembre.")
f.ex("A2", "完成句子", "2", E["n_fill5f"],
     "« Astérix : Le Royaume de Nubie » est sorti le ___ décembre.")
f.bridge(E["bridge_match5"])
f.match_set("B1", "词汇配对",
            ["un prime", "un plateau", "une séance", "une tournée"],
            ["le direct du samedi soir", "le lieu où l'on tourne l'émission",
             "un film, à une heure précise", "une série de concerts"],
            ["a", "b", "c", "d"],
            [E["m_prime5"], E["m_plateau"], E["m_seance"], E["m_tournee"]],
            instr=E["instr_match"])
f.bridge(E["bridge_dialogue5"])
f.ex("B1", "完成句子", "le prime", E["n_dial1"],
     "— Tu regardes ___ samedi soir ? — Oui, la Star Academy.")
f.ex("B1", "完成句子", "21 h 10", E["n_dial2"],
     "— À quelle heure ? — À ___.")
f.para("Un prime, un film, une tournée : la semaine des écrans continue jusqu'à Noël. Et vous, quel film irez-vous voir mercredi 16 décembre ?", 23.5)
f.box("ACHETER MALIN", [("« Un prix barré, c'est une promesse : on compare avant d'acheter. » — dit-on. Et vous, comparez-vous les prix avant Noël ?", "serif", False, INK, 22, 1.5), (E["acheter_note"], "sans", False, GREY, 21, 1.45)], bsize=22, tsize=22, pad=16, gap=10)
f.end_report()

ix = COLX[3]
image(p, "lumiere-sortie.jpg", ix + 81, 200, 260, 304)
cy5 = caption(p, ix + 81, 504, 260, "La Sortie de l'usine Lumière à Lyon (1895-1896) : le premier film de l'histoire, en trois versions.",
              "Frères Lumière, domaine public")
sy5 = cy5 + 26
p.rect(ix, sy5, CW, 315, fill=BOX)
p.text(ix + 22, sy5 + 40, E["head_sortir"], 23, "sans", True, OLIVE)
p.para(ix + 22, sy5 + 78, "Vendredi 11 : Star Academy (la tournée, 21 h 10). Samedi 12 : Groland (dernière). Mercredi 16 : cinéma (Avengers, Dune). Samedi 19 : vacances de Noël.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, sy5 + 232, E["sortir_note"], 21.5, "serif", False, INK, CW - 44, 1.42)
qy5 = sy5 + 315 + 26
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
p.para(ix + 22, dy5 + 78, "Mercredi 16 décembre : « Avengers : Doomsday » (frères Russo, Robert Downey Jr.), « Dune : troisième partie » (Denis Villeneuve), « Carmen, l'oiseau rebelle » (Sébastien Laudenbach, Camélia Jordana), « Léo, le chant des océans », « La Bola Negra », « Rédemptions » (Luc Picard, Gérard Lanvin) et « Classe Libre ».", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, dy5 + 400, E["cine_note"], 20, "sans", False, GREY, CW - 44, 1.4)
ty5 = dy5 + 480 + 26
p.rect(ix, ty5, CW, 2560 - ty5, fill=BOX)
p.text(ix + 22, ty5 + 40, E["head_debat"], 23, "sans", True, OLIVE)
p.para(ix + 22, ty5 + 78, "Faut-il voter pour sauver un candidat, ou laisser le jury décider ? Discutez en classe : deux phrases pour, deux phrases contre.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.foot(5)
p.save(f"{OUT}/p5-jeunesse.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 =================
CURPAGE[0] = 6
p = BSPage4()
p.band(E["band_p6"], "Le Lucerna", E["band_p6_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1300, tag="P6-deep")
f.title("Budget 2027 : le compte à rebours de Noël", 30)
f.byline("Par la rédaction　Niveau de lecture : B2")
f.para("Jeudi 17 décembre à minuit, le délai de 70 jours expire : le gouvernement Lecornu doit faire adopter le budget 2027 avant Noël, avec un déficit ramené à 5 % du PIB. Le Conseil des ministres du 2 décembre a autorisé le recours éventuel à l'article 49.3. Sans accord, trois solutions : le 49.3, les ordonnances, ou une loi spéciale.", 21.5)
f.para("Et le budget de la Sécu ? Jeudi 26 novembre, la commission mixte paritaire a échoué : sept députés et sept sénateurs n'ont pas trouvé de texte commun. Le texte repart en nouvelle lecture à l'Assemblée. L'Assemblée aura le dernier mot ; le délai de cinquante jours a expiré le 26 novembre à minuit. Point de blocage : la suspension de la réforme des retraites de 2023.", 21.5)
f.para("Et les sondages ? Pour la présidentielle de 2027, Marine Le Pen est en tête au premier tour, entre 31 et 36 %. Mais un nom monte : David Lisnard, maire de Cannes, est devenu le troisième homme des sondages. Moyenne Minute News (7 sondages) : Le Pen 32,5 %, Mélenchon 17,9 %, Lisnard 13,1 % (+5,8 en un mois). L'Ifop (27–30 novembre, 1 694 inscrits) le teste seul candidat de la droite et du centre : 22 % au premier tour, devant Mélenchon (20 %), 47 % contre 53 % pour Le Pen au second tour. Ipsos (26 novembre – 3 décembre, 12 490 personnes) confirme : Lisnard entre 13,5 et 17 %. Mais un sondage n'est qu'une photo, avec une marge d'erreur de 1,5 à 3,1 points.", 21.5)
f.para("Et le climat ? Météo-France estime la moyenne annuelle 2026 à 15 °C : c'est l'année la plus chaude jamais mesurée en France, avec des canicules répétées et plus de 100 000 hectares brûlés cet été. L'Office national des forêts avertit que ce climat deviendra « normal » en 2055.", 21.5)
f.para("Il est prévu que le Sénat vote l'ensemble du budget le mercredi 9 décembre. Si le 49.3 était utilisé, l'opposition déposerait une motion de censure.", 21.5)
f.gloss(E["g6"])
f.end_report()

chx, chw = COLX[0], 2 * CW + GUT
chy = 1330
chart_rows = [
    ("26 nov.", "La CMP échoue, pas de texte commun", OLIVE),
    ("29 nov.", "Recettes du budget adoptées, 194–119", OLIVE),
    ("2 déc.", "Le Conseil des ministres autorise le 49.3", OLIVE),
    ("9 déc.", "Vote solennel : le budget de l'État", OLIVE),
    ("15 déc.", "Prime de Noël versée (RSA)", OLIVE),
    ("17 déc.", "Date limite (art. 47)", OLIVE),
    ("19 déc.", "Vacances scolaires de Noël", OLIVE),
    ("20 déc.", "Finale de handball à Katowice", OLIVE),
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
p.text(chx + 22, byy + 14, "Sources : ordre du jour du Sénat ; presse française.", 18.5, "sans", False, GREY)
p.text(chx + 22, byy + 40, E["chart_note"], 19, "sans", False, GREY)

e6 = Flow(p, [(COLX[0], CW), (COLX[1], CW)], chy + chart_h + 24, 2560, tag="P6-ex")
e6.head(E["head_lire"], 22)  # fr-ru: 25pt -> 22pt, 431.1 > 422.5 (W50 precedent)
e6.bridge(E["bridge_chart"])
e6.ex("B2", "图表读数", "B", E["n_chart1"],
      "Le 26 novembre : la CMP... A. a réussi　B. a échoué　C. n'a pas siégé", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart2"],
      "Le 2 décembre, le Conseil des ministres... A. rejette le budget　B. autorise le 49.3　C. vote la Sécu", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart3"],
      "Le vote solennel sur le budget... A. 7 déc.　B. 9 déc.　C. 17 déc.", size=20.5, gap=5)
e6.ex("B2", "图表读数", "C", E["n_chart4"],
      "La date limite du budget, c'est... A. le 9 déc.　B. le 15 déc.　C. le 17 déc.", size=20.5, gap=5)
e6.ex("B1", "图表读数", "B", E["n_chart5"],
      "La prime de Noël est versée... A. le 9 déc.　B. le 15 déc.　C. le 17 déc.", size=20.5, gap=5)
e6.ex("B1", "图表读数", "C", E["n_chart6"],
      "Le premier tour de la présidentielle... A. 18 nov.　B. 26 nov.　C. 18 avr. 2027", size=20.5, gap=5)
e6.head(E["head_mots6"], 25)
e6.match_set("B2", "词汇配对",
              ["un déficit", "une ordonnance", "une motion de censure", "un sondage"],
              ["l'argent qui manque", "une décision du gouvernement",
               "un vote contre le gouvernement", "une enquête d'opinion"],
              ["a", "b", "c", "d"],
              [E["m_deficit"], E["m_ordonnance"], E["m_censure"], E["m_sondage"]],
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
g2.ex("B2", "完成句子", "a autorisé", E["n_micro6c"],
      "Le 2 décembre, le Conseil des ministres ___ le 49.3.", size=21.5)
g2.ex("B1", "完成句子", "peut", E["n_micro6d"],
      "Le calendrier ___ encore bouger.", size=21.5)
g2.ex("B1", "完成句子", "18 avril 2027", E["n_micro6e"],
      "Le premier tour de la présidentielle a lieu le ___.", size=21.5)
g2.box(E["head_3dates"], [
    ("26 nov. — la CMP échoue.", "serif", False, INK, 21.5, 1.42),
    ("2 déc. — le 49.3 est autorisé.", "serif", False, INK, 21.5, 1.42),
    ("9 déc. — vote solennel : le budget de l'État.", "serif", False, INK, 21.5, 1.42),
], tsize=21)
g2.head(E["head_debat"], 25)
g2.para("Le 49.3, est-ce une bonne solution quand le Parlement ne s'entend pas ? Discutez : deux phrases pour, deux phrases contre.", 23.5)
g2.head("APRÈS LE VOTE", 25)
g2.para("Après le vote du Sénat, le texte part en commission mixte paritaire : c'est la navette parlementaire, les allers-retours entre les deux chambres. Si le désaccord persiste, l'Assemblée aura le dernier mot. Et la date limite, c'est le jeudi 17 décembre à minuit.", 23.5)
g2.end_report()
p.foot(6)
p.save(f"{OUT}/p6-politique.svg")
print("P6 saved, exercises so far:", len(REG))
