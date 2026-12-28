# -*- coding: utf-8 -*-
"""W52 FR core VOL.9 — P5 + P6. Press time 14 Dec 2026."""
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
f.title("Miss France 2027 : Shana Mendes, 19 ans, couronnée", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Shana Mendes, Miss Nord-Pas-de-Calais, a été élue Miss France 2027. C'était dans la nuit du samedi 12 au dimanche 13 décembre, à l'Arena Futuroscope, près de Poitiers, en direct sur TF1. Elle a 19 ans, elle étudie les langues, et elle a été choisie parmi 31 candidates. Elle succède à Hinaupoko Devèze, Miss France 2026.")
f.para("La première dauphine est May Haoues, Miss Côte d'Azur ; la deuxième, Margot Ferré-Bernard, Miss Bretagne. Jean-Pierre Foucault présentait la soirée pour la 32e année, sur le thème « Les Miss et la mode ». Le jury et le public votent ensemble : la gagnante est celle des deux votes. Sophie Thalmann, Miss France 1998, est la marraine de la nouvelle Miss.")
f.para("Et le cinéma des fêtes ? Mercredi 23 décembre, « Jumanji : Bienvenue dans notre monde » et « Angry Birds : La grande envolée » sortent pour les familles. Le mercredi 16, deux très grands films sont arrivés le même jour : « Avengers : Doomsday » et « Dune : troisième partie ». Et « Astérix : Le Royaume de Nubie », sorti le 2 décembre, reste à l'affiche pendant les vacances.")
f.para("2026, le bilan en quatre images : en décembre, Lyon s'est illuminée pour sa Fête des Lumières ; Notre-Dame de Paris a reçu six vitraux contemporains ; le Téléthon a recueilli 83 819 032 euros de promesses de dons ; et Météo-France estime 2026 l'année la plus chaude jamais mesurée en France, avec une moyenne annuelle de 15 degrés. Une année de lumières, de dons — et de chaleur.")
f.para("Regarder une émission, c'est déjà lire : chaque soirée a une histoire, chaque histoire des mots nouveaux. Et vous, quel film irez-vous voir mercredi 23 décembre ?")
f.gloss(E["g5"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read5"])
f.ex("B1", "单选", "B", E["n_photo1"],
     "Miss France 2027 a été élue... A. vendredi 11　B. samedi 12　C. dimanche 20")
f.ex("B1", "单选", "A", E["n_photo2"],
     "La gagnante, c'est... A. Shana Mendes　B. May Haoues　C. Margot Ferré-Bernard")
f.ex("B1", "单选", "C", E["n_photo3"],
     "Au départ, il y avait... A. 12 candidates　B. 19 candidates　C. 31 candidates")
f.ex("B1", "单选", "A", E["n_photo4"],
     "La première dauphine, c'est... A. May Haoues　B. Shana Mendes　C. Sophie Thalmann")
f.ex("B1", "单选", "C", E["n_photo5"],
     "Les films des familles sortent... A. lundi 21　B. jeudi 24　C. mercredi 23")
f.bridge(E["bridge_fill5"])
f.ex("B1", "完成句子", "samedi", E["n_fill5a"],
     "Miss France a été élue le ___ 12 décembre.")
f.ex("B1", "完成句子", "Shana Mendes", E["n_fill5b"],
     "___ a été élue Miss France 2027.")
f.ex("B1", "完成句子", "19", E["n_fill5c"],
     "La nouvelle Miss France a ___ ans.")
f.ex("B1", "完成句子", "31", E["n_fill5d"],
     "Elle a été choisie parmi ___ candidates.")
f.ex("B1", "完成句子", "23", E["n_fill5e"],
     "« Jumanji » et « Angry Birds » sortent le ___ décembre.")
f.ex("A2", "完成句子", "Astérix", E["n_fill5f"],
     "« ___ : Le Royaume de Nubie » reste à l'affiche.")
f.bridge(E["bridge_match5"])
f.match_set("B1", "词汇配对",
            ["une candidate", "une dauphine", "une séance", "la couronne"],
            ["une femme qui participe au concours", "la deuxième du concours",
             "un film, à une heure précise", "le prix de la gagnante"],
            ["a", "b", "c", "d"],
            [E["m_prime5"], E["m_plateau"], E["m_seance"], E["m_tournee"]],
            instr=E["instr_match"])
f.bridge(E["bridge_dialogue5"])
f.ex("B1", "完成句子", "Miss France", E["n_dial1"],
     "— Tu as regardé ___ samedi soir ? — Oui, sur TF1.")
f.ex("B1", "完成句子", "samedi 12 décembre", E["n_dial2"],
     "— C'était quand ? — Le ___.")
f.para("Une couronne, deux films, une année en images : la semaine des écrans continue jusqu'à Noël. Et vous, quel film irez-vous voir mercredi 23 décembre ?", 23.5)
f.box("ACHETER MALIN", [("« Un prix barré, c'est une promesse : on compare avant d'acheter. » — dit-on. Et vous, comparez-vous les prix avant Noël ?", "serif", False, INK, 22, 1.5), (E["acheter_note"], "sans", False, GREY, 21, 1.45)], bsize=22, tsize=22, pad=16, gap=10)
f.end_report()

ix = COLX[3]
p.rect(ix, 200, CW, 304, fill="#f0eee5")
p.text(ix + 22, 240, "2026 EN CHIFFRES", 23, "sans", True, OLIVE)
p.para(ix + 22, 278, "83 819 032 euros de promesses pour le Téléthon. 27 œuvres à Lyon pour la Fête des Lumières. 6 vitraux contemporains à Notre-Dame. 15 degrés de moyenne annuelle, selon Météo-France.", 21.5, "serif", False, INK, CW - 44, 1.42)
sy5 = 530
p.rect(ix, sy5, CW, 315, fill=BOX)
p.text(ix + 22, sy5 + 40, E["head_sortir"], 23, "sans", True, OLIVE)
p.para(ix + 22, sy5 + 78, "Lundi 21 : le solstice. Mercredi 23 : cinéma. Jeudi 24 : réveillon. Vendredi 25 : Noël. Dimanche 27 : rugby, sept matches.", 21.5, "serif", False, INK, CW - 44, 1.42)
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
p.para(ix + 22, dy5 + 78, "Mercredi 23 décembre : « Jumanji : Bienvenue dans notre monde » et « Angry Birds : La grande envolée », pour les familles. À l'affiche aussi : « Avengers : Doomsday », « Dune : troisième partie » et « Astérix : Le Royaume de Nubie ».", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, dy5 + 400, E["cine_note"], 20, "sans", False, GREY, CW - 44, 1.4)
ty5 = dy5 + 480 + 26
p.rect(ix, ty5, CW, 2560 - ty5, fill=BOX)
p.text(ix + 22, ty5 + 40, E["head_debat"], 23, "sans", True, OLIVE)
p.para(ix + 22, ty5 + 78, "Faut-il garder les concours de Miss, ou les arrêter ? Discutez en classe : deux phrases pour, deux phrases contre.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.foot(5)
p.save(f"{OUT}/p5-jeunesse.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 =================
CURPAGE[0] = 6
p = BSPage4()
p.band(E["band_p6"], "Le Lucerna", E["band_p6_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1300, tag="P6-deep")
f.title("Présidentielle 2027 : les sondages de décembre", 30)
f.byline("Par la rédaction　Niveau de lecture : B2")
f.para("Le premier tour de l'élection présidentielle est prévu le dimanche 18 avril 2027, le second le dimanche 2 mai. À quatre mois du vote, les sondages de décembre racontent une histoire simple : Marine Le Pen est en tête au premier tour, et la bataille pour la deuxième place est ouverte.", 21.5)
f.para("L'Ifop, pour LCI et Sud Radio, a interrogé 1 884 personnes inscrites sur les listes électorales, du 7 au 9 décembre. Dans l'hypothèse la plus large, Marine Le Pen obtient 31 %, Jean-Luc Mélenchon 18 %, David Lisnard 17 %, Raphaël Glucksmann 10 % et Édouard Philippe 7 %. Un sondage n'est qu'une photo, avec une marge d'erreur de 0,6 à 2,6 points selon les scores.", 21.5)
f.para("D'autres instituts, début décembre, donnent des ordres de grandeur voisins : Le Pen autour de 30 à 34 %, Mélenchon autour de 17 à 18 %, Lisnard autour de 14 à 17 %. Les hypothèses changent — qui est candidat, qui ne l'est pas — et les chiffres bougent avec elles. C'est pour cela qu'on lit toujours trois choses : l'institut, les dates, et la taille de l'échantillon.", 21.5)
f.para("Et le budget de Noël ? La moyenne est de 581 euros, la médiane de 400 : la moitié des Français prévoit moins de 400 euros. Si les cadeaux étaient moins nombreux, ils pourraient coûter plus cher chacun — c'est exactement ce que dit le baromètre Cofidis et CSA Research : sept cadeaux en moyenne, contre neuf l'an dernier, pour 340 euros. Le budget de l'État pour 2027 a été considéré comme adopté le vendredi 18 décembre, après le rejet des motions de censure à l'Assemblée nationale.", 21.5)
f.para("Il est prévu que les soldes commenceront le mercredi 6 janvier. Un sondage, avec son échantillon et sa marge d'erreur, est moins simple qu'un calendrier. Si un sondage était une prévision, on connaîtrait déjà le résultat — mais ce n'est qu'une photo, prise en décembre.", 21.5)
f.gloss(E["g6"])
f.end_report()

chx, chw = COLX[0], 2 * CW + GUT
chy = 1330
chart_rows = [
    ("21 déc.", "Le solstice d'hiver, à 21 h 50", OLIVE),
    ("23 déc.", "Cinéma : les films des familles", OLIVE),
    ("24 déc.", "Le réveillon ; Strasbourg ferme à 18 h", OLIVE),
    ("25 déc.", "Noël, jour férié", OLIVE),
    ("26 déc.", "Férié en Alsace-Moselle seulement", OLIVE),
    ("27 déc.", "Rugby : sept matches, 14 h à 21 h 05", OLIVE),
    ("31 déc.", "Le réveillon du Nouvel An", OLIVE),
    ("1er janv.", "Jour de l'An, jour férié", OLIVE),
    ("18 avr. 2027", "Premier tour de la présidentielle", OLIVE),
]
chart_h = 90 + len(chart_rows) * 36 + 120
p.rect(chx, chy, chw, chart_h, fill=BOX)
p.text(chx + 22, chy + 40, E["head_chart"], 24, "sans", True, OLIVE)
p.text(chx + 22, chy + 74, E["chart_sub"], 19, "sans", False, GREY)
byy = chy + 90
for d, t, col in chart_rows:
    p.text(chx + 22, byy + 22, d, 21, "sans", True, OLIVE)
    p.text(chx + 200, byy + 22, t, 21.5, "serif", False, INK)
    byy += 36
p.text(chx + 22, byy + 14, "Sources : calendrier officiel ; presse française.", 18.5, "sans", False, GREY)
p.para(chx + 22, byy + 40, E["chart_note"], 19, "sans", False, GREY, chw - 44, 1.35)

e6 = Flow(p, [(COLX[0], CW), (COLX[1], CW)], chy + chart_h + 24, 2560, tag="P6-ex")
e6.head(E["head_lire"], 25)
e6.bridge(E["bridge_chart"])
e6.ex("B2", "图表读数", "B", E["n_chart1"],
      "Le 21 décembre : c'est... A. Noël　B. le solstice　C. le réveillon", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart2"],
      "Le 24 décembre, à Strasbourg... A. le marché ouvre　B. les chalets ferment à 18 h　C. c'est Noël", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart3"],
      "Noël, jour férié... A. 24 déc.　B. 25 déc.　C. 26 déc.", size=20.5, gap=5)
e6.ex("B2", "图表读数", "C", E["n_chart4"],
      "Le rugby du Boxing Day, c'est... A. le 25 déc.　B. le 26 déc.　C. le 27 déc.", size=20.5, gap=5)
e6.ex("B1", "图表读数", "B", E["n_chart5"],
      "Les soldes commencent... A. le 26 déc.　B. le 6 janv.　C. le 1er janv.", size=20.5, gap=5)
e6.ex("B1", "图表读数", "C", E["n_chart6"],
      "Le premier tour de la présidentielle... A. 18 nov.　B. 26 nov.　C. 18 avr. 2027", size=20.5, gap=5)
e6.head(E["head_mots6"], 25)
e6.match_set("B2", "词汇配对",
              ["un sondage", "un échantillon", "une médiane", "une moyenne"],
              ["une enquête d'opinion", "les personnes interrogées",
               "la valeur du milieu", "le total divisé par le nombre"],
              ["a", "b", "c", "d"],
              [E["m_deficit"], E["m_ordonnance"], E["m_censure"], E["m_sondage"]],
              gap=8, instr=E["instr_match"])
e6.end_report()

g = Flow(p, [(COLX[2], CW), (COLX[3], CW)], 200, 1300, tag="P6-opinion")
g.head(E["head_opinion"], 25)
g.para("À mon avis, ...　Selon les chiffres, ...　D'après le calendrier, ... Trois portes pour commencer une phrase d'opinion — et une règle : on distingue le programme prévu et le résultat connu.", 23.5)
g.box("LES PHRASES DES JOURNAUX", [
    ("« Le marché ferme tôt le 24 décembre. » — " + E["box_senat"], "serif", False, INK, 21.5, 1.42),
    ("« Ce calendrier peut encore bouger. » — " + E["box_bouger"], "serif", False, INK, 21.5, 1.42),
    ("« Les résultats ne sont pas connus. » — " + E["box_connus"], "serif", False, INK, 21.5, 1.42),
])
g.head("IL EST PRÉVU QUE + INDICATIF", 23)
g.para("Après « il est prévu que », le verbe reste à l'indicatif : le programme est annoncé. « Il est prévu que les soldes commenceront le 6 janvier » ; « il est prévu que les chalets sont fermés le 25 » — sont, pas soient. Le subjonctif vient après « il faut que » : il faut que les chalets soient fermés.", 23.5)
g.bridge(E["bridge_prevu"])
g.end_report()

g2 = Flow(p, [(COLX[2], CW), (COLX[3], CW)], 1330, 2560, tag="P6-micro")
g2.head(E["head_comp6"], 24)
g2.bridge(E["bridge_comp6"])
g2.ex("B1", "完成句子", "plus long", E["n_comp6a"],
      "Un débat à la télévision est ___ (long) qu'un concert. (plus)", size=21.5)
g2.ex("B2", "完成句子", "moins simple", E["n_comp6b"],
      "Un sondage est ___ (simple) qu'un calendrier. (moins)", size=21.5)
g2.ex("B2", "完成句子", "aussi importante", E["n_comp6c"],
      "La médiane est ___ (important) que la moyenne. (aussi)", size=21.5)
g2.head(E["head_micro6"], 25)
g2.bridge(E["bridge_micro6"])
g2.ex("B2", "完成句子", "a interrogé", E["n_micro6a"],
      "L'Ifop ___ 1 884 personnes inscrites.", size=21.5)
g2.ex("B2", "完成句子", "est en tête", E["n_micro6b"],
      "Au premier tour, Marine Le Pen ___.", size=21.5)
g2.ex("B2", "完成句子", "prévoient", E["n_micro6c"],
      "Les Français ___ sept cadeaux en moyenne.", size=21.5)
g2.ex("B1", "完成句子", "peut", E["n_micro6d"],
      "Le calendrier ___ encore bouger.", size=21.5)
g2.ex("B1", "完成句子", "18 avril 2027", E["n_micro6e"],
      "Le premier tour de la présidentielle a lieu le ___.", size=21.5)
g2.box(E["head_3dates"], [
    ("21 déc. — le solstice d'hiver.", "serif", False, INK, 21.5, 1.42),
    ("25 déc. — Noël, jour férié.", "serif", False, INK, 21.5, 1.42),
    ("27 déc. — rugby : sept matches.", "serif", False, INK, 21.5, 1.42),
], tsize=21)
g2.head(E["head_debat"], 25)
g2.para("Un sondage, est-ce une prévision ou une photo ? Discutez : deux phrases pour, deux phrases contre.", 23.5)
g2.head("APRÈS NOËL", 25)
g2.para("Après Noël viennent le réveillon du Nouvel An, le jeudi 31 décembre, puis le Jour de l'An, le vendredi 1er janvier, jour férié. La rentrée des classes est le lundi 4 janvier, et les soldes commencent le mercredi 6 janvier à 8 heures.", 23.5)
g2.end_report()
p.foot(6)
p.save(f"{OUT}/p6-politique.svg")
print("P6 saved, exercises so far:", len(REG))
