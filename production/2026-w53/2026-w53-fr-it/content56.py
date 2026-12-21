# -*- coding: utf-8 -*-
"""W53 FR core VOL.10 — P5 + P6. Press time 21 Dec 2026."""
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
f.title("Janvier des jeux : deux sorties le 15, trois le 28", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Pendant les vacances, on prépare sa liste de souhaits. Le vendredi 15 janvier, deux jeux vidéo très attendus sortent le même jour : « Stranger Than Heaven », le nouveau jeu du studio de Yakuza, qui traverse cinquante ans et cinq villes, et « Ananta », un monde ouvert gratuit. Deux mondes, deux styles, un seul vendredi : il faudra choisir, ou jouer aux deux.")
f.para("Le jeudi 28 janvier, trois autres sorties arrivent le même jour : « Metroid Ravenous » sur Switch 2, « Until Dawn 2 » et « Tropico 7 ». Ce sont des dates annoncées par les éditeurs : un jeu peut toujours changer de jour. En décembre, la presse spécialisée fait ses listes, et les joueurs comparent, préparent et discutent.")
f.para("Et le football des jeunes supporters ? Le mercato d'hiver ouvre le vendredi 1er janvier. Il ferme le lundi 1er février à 19 h 59, selon le calendrier annoncé. Pendant un mois, les clubs peuvent acheter et vendre des joueurs : les rumeurs vont vite, mais seuls les transferts officiels comptent. Ici, pas de rumeurs : seulement les dates.")
f.para("Et la Coupe de France ? Le tirage au sort des 16es de finale a eu lieu le dimanche 20 décembre. Les 9 et 10 janvier, les petits poucets reçoivent les grands : Concarneau, en Ligue 3, reçoit le PSG ; Thaon reçoit Marseille ; Endoume et Les Ulis, clubs régionaux, reçoivent Lyon et Lorient. Une place reste en attente, entre Clermont et le Red Star [TO-FILL 2027-01-08].")
f.para("Jouer, regarder un match, tenir une résolution : janvier commence avec des choix. Et vous, quelle est votre première résolution de 2027 ?")
f.gloss(E["g5"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read5"])
f.ex("B1", "单选", "B", E["n_photo1"],
     "« Stranger Than Heaven » et « Ananta » sortent... A. le 1er janvier　B. le vendredi 15 janvier　C. le 28 janvier")
f.ex("B1", "单选", "A", E["n_photo2"],
     "Le jeu gratuit en monde ouvert, c'est... A. Ananta　B. Tropico 7　C. Metroid Ravenous")
f.ex("B1", "单选", "C", E["n_photo3"],
     "Le jeudi 28 janvier, il y a... A. une sortie　B. deux sorties　C. trois sorties")
f.ex("B1", "单选", "A", E["n_photo4"],
     "En Coupe de France, Concarneau reçoit... A. le PSG　B. Lyon　C. Marseille")
f.ex("B1", "单选", "C", E["n_photo5"],
     "Le mercato d'hiver ouvre... A. le 28 décembre　B. le 15 janvier　C. le vendredi 1er janvier")
f.bridge(E["bridge_fill5"])
f.ex("B1", "完成句子", "vendredi", E["n_fill5a"],
     "Le mercato d'hiver ouvre le ___ 1er janvier.")
f.ex("B1", "完成句子", "15", E["n_fill5b"],
     "Deux jeux très attendus sortent le ___ janvier.")
f.ex("B1", "完成句子", "28", E["n_fill5c"],
     "Trois autres jeux sortent le ___ janvier.")
f.ex("B1", "完成句子", "Concarneau", E["n_fill5d"],
     "En Coupe, ___ reçoit le PSG.")
f.ex("B1", "完成句子", "Endoume", E["n_fill5e"],
     "___ , club régional, reçoit Lyon.")
f.ex("A2", "完成句子", "janvier", E["n_fill5f"],
     "Les 16es de finale de la Coupe se jouent en ___.")
f.bridge(E["bridge_match5"])
f.match_set("B1", "词汇配对",
            ["une sortie", "un monde ouvert", "le mercato", "un petit poucet"],
            ["un nouveau jeu qui arrive", "un jeu immense à explorer",
             "le marché des joueurs", "une petite équipe courageuse"],
            ["a", "b", "c", "d"],
            [E["m_prime5"], E["m_plateau"], E["m_seance"], E["m_tournee"]],
            instr=E["instr_match"])
f.bridge(E["bridge_dialogue5"])
f.ex("B1", "完成句子", "les jeux de janvier", E["n_dial1"],
     "— Tu attends ___ ? — Oui, surtout Ananta.")
f.ex("B1", "完成句子", "vendredi 15 janvier", E["n_dial2"],
     "— Ça sort quand ? — Le ___.")
f.para("Deux jeux le 15, trois le 28, un mercato et une Coupe : janvier sera plein. Et vous, quel jeu attendez-vous le plus ?", 23.5)
f.box("ACHETER MALIN", [("« Un prix barré, c'est une promesse : on compare avant d'acheter. » — dit-on. Et vous, comparez-vous les prix avant les soldes ?", "serif", False, INK, 22, 1.5), (E["acheter_note"], "sans", False, GREY, 21, 1.45)], bsize=22, tsize=22, pad=16, gap=10)
f.end_report()

ix = COLX[3]
p.rect(ix, 200, CW, 304, fill="#f0eee5")
p.text(ix + 22, 240, "JANVIER EN CHIFFRES", 23, "sans", True, OLIVE)
p.para(ix + 22, 278, "2 jeux le vendredi 15 janvier. 3 jeux le jeudi 28 janvier. 1 mercato du 1er janvier au 1er février. 2 clubs régionaux en 16es de finale de la Coupe.", 21.5, "serif", False, INK, CW - 44, 1.42)
sy5 = 530
p.rect(ix, sy5, CW, 315, fill=BOX)
p.text(ix + 22, sy5 + 40, E["head_sortir"], 23, "sans", True, OLIVE)
p.para(ix + 22, sy5 + 78, "Vendredi 1er janvier : le mercato ouvre. Samedi 2 : la reprise. Samedi 9 et dimanche 10 : la Coupe. Vendredi 15 : les jeux.", 21.5, "serif", False, INK, CW - 44, 1.42)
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
p.para(ix + 22, dy5 + 78, "Vendredi 15 janvier : « Stranger Than Heaven » et « Ananta », gratuit. Jeudi 28 janvier : « Metroid Ravenous », « Until Dawn 2 » et « Tropico 7 », le même jour.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, dy5 + 400, E["cine_note"], 20, "sans", False, GREY, CW - 44, 1.4)
ty5 = dy5 + 480 + 26
p.rect(ix, ty5, CW, 2560 - ty5, fill=BOX)
p.text(ix + 22, ty5 + 40, E["head_debat"], 23, "sans", True, OLIVE)
p.para(ix + 22, ty5 + 78, "Un mois sans alcool, moins d'écrans, plus de sport : les résolutions de janvier servent-elles à quelque chose ? Discutez : deux phrases pour, deux contre.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.foot(5)
p.save(f"{OUT}/p5-jeunesse.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 =================
CURPAGE[0] = 6
p = BSPage4()
p.band(E["band_p6"], "Le Lucerna", E["band_p6_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1300, tag="P6-deep")
f.title("1er janvier : ce qui change, ce qui attend encore", 30)
f.byline("Par la rédaction　Niveau de lecture : B2")
f.para("Le vendredi 1er janvier, certaines règles entrent en vigueur, d'autres attendent encore une signature. Savoir distinguer les deux, c'est lire les nouvelles comme un adulte : d'un côté les décisions publiées, de l'autre les décisions annoncées.", 21.5)
f.para("Ce qui est publié : la lettre verte de 20 grammes passe de 1,52 à 1,67 euro, et les timbres augmentent en moyenne de 6,73 %. Le Smic, lui, ne bouge pas en janvier : il reste à 12,51 euros de l'heure en brut, soit 1 897,35 euros par mois, après une hausse de 1,6 % le 1er décembre. L'ancienne carte d'invalidité cesse d'être valable après le 31 décembre.", 21.5)
f.para("Ce qui attend : le budget 2027 a été définitivement adopté le vendredi 18 décembre au soir, après quatre motions de censure rejetées — 119, 149, 120 et 142 voix, loin des 288 nécessaires. Objectif : un déficit de 5 % en 2027, contre environ 5,4 % en 2026. Le texte doit encore être promulgué avant le 31 décembre [TO-FILL 2026-12-31].")
f.para("Dans le budget : retraites de base +1,8 %, barème de l'impôt +2,2 %, allocations familiales gelées. Si le budget était promulgué le 31 décembre, les nouvelles règles commenceraient le 1er janvier. Sans signature, on écrit au conditionnel.", 21.5)
f.para("Et la présidentielle ? Le premier tour est prévu le dimanche 18 avril 2027, le second le 2 mai, mais la décision finale sur les dates est encore attendue [TO-FILL 2027-01-03]. Le sondage Toluna Harris Interactive, publié le 20 décembre pour M6, RTL et L'Express, donne Marine Le Pen à 31-32 %, Jean-Luc Mélenchon à 18-19 % et David Lisnard à 17-18 % : un point au maximum sépare le deuxième du troisième [TO-FILL 2026-12-27]. L'Ifop, du 14 au 16 décembre, auprès de 1 605 inscrits, donnait 31,5 %, 19 % et 17 %. Il est prévu que les soldes commenceront le mercredi 6 janvier.", 21.5)
f.gloss(E["g6"])
f.end_report()

chx, chw = COLX[0], 2 * CW + GUT
chy = 1330
chart_rows = [
    ("28 déc.", "La galette arrive en boulangerie", OLIVE),
    ("30 déc.", "Cinéma : les derniers films de l'année", OLIVE),
    ("31 déc.", "Saint-Sylvestre ; Paris compte à rebours", OLIVE),
    ("1er janv.", "Jour de l'An ; timbre à 1,67 euro", OLIVE),
    ("2 janv.", "Retours orange ; le sport reprend", OLIVE),
    ("3 janv.", "Lens – PSG à 20 h 45", OLIVE),
    ("4 janv.", "Rentrée ; soldes en Lorraine", OLIVE),
    ("6 janv.", "Épiphanie ; soldes dans tout le pays", OLIVE),
    ("18 avr. 2027", "Premier tour prévu de la présidentielle", OLIVE),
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
p.text(chx + 22, byy + 14, "Sources : calendrier officiel ; presse française.", 18.5, "sans", False, GREY)
p.text(chx + 22, byy + 40, E["chart_note"], 19, "sans", False, GREY)

e6 = Flow(p, [(COLX[0], CW), (COLX[1], CW)], chy + chart_h + 24, 2560, tag="P6-ex")
e6.head(E["head_lire"], 25)
e6.bridge(E["bridge_chart"])
e6.ex("B2", "图表读数", "B", E["n_chart1"],
      "Le 28 décembre : c'est... A. l'Épiphanie　B. la galette en boulangerie　C. la rentrée", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart2"],
      "Le 31 décembre, à Paris... A. les soldes ouvrent　B. on compte à rebours　C. c'est la rentrée", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart3"],
      "Le Jour de l'An, jour férié... A. 31 déc.　B. 1er janv.　C. 2 janv.", size=20.5, gap=5)
e6.ex("B2", "图表读数", "C", E["n_chart4"],
      "Les retours orange, c'est... A. le 28 déc.　B. le 1er janv.　C. le 2 janv.", size=20.5, gap=5)
e6.ex("B1", "图表读数", "B", E["n_chart5"],
      "Les soldes commencent... A. le 26 déc.　B. le 6 janv.　C. le 1er janv.", size=20.5, gap=5)
e6.ex("B1", "图表读数", "C", E["n_chart6"],
      "Le premier tour de la présidentielle... A. 18 nov.　B. 26 nov.　C. 18 avr. 2027", size=20.5, gap=5)
e6.head(E["head_mots6"], 25)
e6.match_set("B2", "词汇配对",
              ["un timbre", "le Smic", "une retraite", "un sondage"],
              ["le prix pour envoyer une lettre", "le salaire minimum",
               "l'argent après le travail", "une enquête d'opinion"],
              ["a", "b", "c", "d"],
              [E["m_deficit"], E["m_ordonnance"], E["m_censure"], E["m_sondage"]],
              gap=8, instr=E["instr_match"])
e6.end_report()

g = Flow(p, [(COLX[2], CW), (COLX[3], CW)], 200, 1300, tag="P6-opinion")
g.head(E["head_opinion"], 25)
g.para("À mon avis, ...　Selon les chiffres, ...　D'après le calendrier, ... Trois portes pour commencer une phrase d'opinion — et une règle : on distingue le programme prévu et le résultat connu.", 23.5)
g.box("LES PHRASES DES JOURNAUX", [
    ("« Le timbre vert coûte 1,67 euro. » — " + E["box_senat"], "serif", False, INK, 21.5, 1.42),
    ("« Ce calendrier peut encore bouger. » — " + E["box_bouger"], "serif", False, INK, 21.5, 1.42),
    ("« Les résultats ne sont pas connus. » — " + E["box_connus"], "serif", False, INK, 21.5, 1.42),
])
g.head("IL EST PRÉVU QUE + INDICATIF", 23)
g.para("Après « il est prévu que », le verbe reste à l'indicatif : le programme est annoncé. « Il est prévu que les soldes commenceront le 6 janvier » ; « il est prévu que le 1er janvier est férié » — est, pas soit. Le subjonctif vient après « il faut que » : il faut que le budget soit promulgué.", 23.5)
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
      "L'Ifop ___ 1 605 personnes inscrites.", size=21.5)
g2.ex("B2", "完成句子", "est en tête", E["n_micro6b"],
      "Au premier tour, Marine Le Pen ___.", size=21.5)
g2.ex("B2", "完成句子", "envisagent", E["n_micro6c"],
      "46 % des Français ___ un mois sans alcool.", size=21.5)
g2.ex("B1", "完成句子", "peut", E["n_micro6d"],
      "Le calendrier ___ encore bouger.", size=21.5)
g2.ex("B1", "完成句子", "18 avril 2027", E["n_micro6e"],
      "Le premier tour de la présidentielle a lieu le ___.", size=21.5)
g2.box(E["head_3dates"], [
    ("31 déc. — la Saint-Sylvestre.", "serif", False, INK, 21.5, 1.42),
    ("1er janv. — le Jour de l'An, férié.", "serif", False, INK, 21.5, 1.42),
    ("6 janv. — l'Épiphanie et les soldes.", "serif", False, INK, 21.5, 1.42),
], tsize=21)
g2.head(E["head_debat"], 25)
g2.para("Un sondage, est-ce une prévision ou une photo ? Discutez : deux phrases pour, deux phrases contre.", 23.5)
g2.head("APRÈS LE NOUVEL AN", 25)
g2.para("Après le Nouvel An viennent les retours du samedi 2 janvier, puis la rentrée des classes le lundi 4 janvier. Les soldes commencent le mercredi 6 janvier à 8 heures, le jour de l'Épiphanie : la galette et les prix qui baissent, le même matin.", 23.5)
g2.end_report()
p.foot(6)
p.save(f"{OUT}/p6-politique.svg")
print("P6 saved, exercises so far:", len(REG))
