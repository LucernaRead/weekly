# -*- coding: utf-8 -*-
"""W01 FR core VOL.11 — P5 + P6. Press time 28 Dec 2026."""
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
f.title("Jeux de janvier : Armatus jeudi, le 15 ensuite", 32)
f.byline("Par la rédaction　Niveau de lecture : B1")
f.para("Après la rentrée, les jeux vidéo ouvrent l'année. Le jeudi 7 janvier, « Armatus » sort sur consoles et ordinateur. Le même jour, un Direct d'environ quinze minutes est annoncé pour « Metroid Ravenous », qui sortira le jeudi 28 janvier sur Switch 2. Et le mercredi 6 janvier, « League of Legends » commence sa dix-septième saison, selon le calendrier annoncé.")
f.para("Le vendredi 15 janvier, deux jeux très attendus sortent le même jour : « Stranger Than Heaven », le nouveau jeu du studio de Yakuza, et « Ananta », un monde ouvert gratuit. Le jeudi 28 janvier, « Metroid Ravenous », « Until Dawn 2 » et « Tropico 7 » arrivent ensemble. Ce sont des dates annoncées par les éditeurs : un jeu peut toujours changer de jour.")
f.para("Et le football des jeunes supporters ? Le mercato d'hiver a ouvert le vendredi 1er janvier. Il ferme le lundi 1er février à 19 h 59, selon le calendrier annoncé. Pendant un mois, les clubs peuvent acheter et vendre des joueurs : les rumeurs vont vite, mais seuls les transferts officiels comptent. Ici, pas de rumeurs : seulement les dates.")
f.para("Et la Coupe de France ? Du vendredi 8 au dimanche 10 janvier, les petits poucets reçoivent les grands : Endoume reçoit Lyon, Concarneau reçoit le PSG, Thaon reçoit Marseille. Une place reste en attente, entre Clermont et le Red Star [TO-FILL 2027-01-08]. Et aux soldes, mercredi, on compare les prix des jeux avant d'acheter.")
f.para("Et les jeux en ligne ? « Marvel Rivals » lancerait sa douzième saison le vendredi 8 janvier, selon le calendrier annoncé. Jouer, regarder un match, tenir une résolution : janvier commence avec des choix. Et vous, quelle est votre première résolution de 2027 ?")
f.gloss(E["g5"])
f.head(E["head_avous"], 25)
f.bridge(E["bridge_read5"])
f.ex("B1", "单选", "B", E["n_photo1"],
     "« Armatus » sort... A. le 4 janvier　B. le jeudi 7 janvier　C. le 28 janvier")
f.ex("B1", "单选", "A", E["n_photo2"],
     "Le jeu gratuit en monde ouvert, c'est... A. Ananta　B. Tropico 7　C. Metroid Ravenous")
f.ex("B1", "单选", "C", E["n_photo3"],
     "Le jeudi 28 janvier, « Metroid Ravenous » sort sur... A. téléphone　B. ordinateur seulement　C. Switch 2")
f.ex("B1", "单选", "A", E["n_photo4"],
     "En Coupe de France, Concarneau reçoit... A. le PSG　B. Lyon　C. Marseille")
f.ex("B1", "单选", "C", E["n_photo5"],
     "Le mercato d'hiver a ouvert... A. le 28 décembre　B. le 15 janvier　C. le vendredi 1er janvier")
f.bridge(E["bridge_fill5"])
f.ex("B1", "完成句子", "vendredi", E["n_fill5a"],
     "Le mercato d'hiver a ouvert le ___ 1er janvier.")
f.ex("B1", "完成句子", "7", E["n_fill5b"],
     "« Armatus » sort le jeudi ___ janvier.")
f.ex("B1", "完成句子", "15", E["n_fill5c"],
     "Deux jeux très attendus sortent le ___ janvier.")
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
f.para("Un jeu le 7, deux le 15, trois le 28, un mercato et une Coupe : janvier sera plein. Et vous, quel jeu attendez-vous le plus ?", 23.5)
f.box("ACHETER MALIN", [("« Un prix barré, c'est une promesse : on compare avant d'acheter. » — dit-on. Et vous, comparez-vous les prix avant les soldes ?", "serif", False, INK, 22, 1.5), (E["acheter_note"], "sans", False, GREY, 21, 1.45)], bsize=22, tsize=22, pad=16, gap=10)
f.end_report()

ix = COLX[3]
p.rect(ix, 200, CW, 304, fill="#f0eee5")
p.text(ix + 22, 240, "JANVIER EN CHIFFRES", 23, "sans", True, OLIVE)
p.para(ix + 22, 278, "1 jeu le jeudi 7 janvier. 2 jeux le vendredi 15 janvier. 3 jeux le jeudi 28 janvier. 1 mercato du 1er janvier au 1er février.", 21.5, "serif", False, INK, CW - 44, 1.42)
sy5 = 530
p.rect(ix, sy5, CW, 315, fill=BOX)
p.text(ix + 22, sy5 + 40, E["head_sortir"], 23, "sans", True, OLIVE)
p.para(ix + 22, sy5 + 78, "Lundi 4 janvier : la rentrée. Mercredi 6 : les soldes. Jeudi 7 : Armatus. Du 8 au 10 : la Coupe. Vendredi 15 : les jeux.", 21.5, "serif", False, INK, CW - 44, 1.42)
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
p.para(ix + 22, dy5 + 78, "Jeudi 7 janvier : « Armatus ». Vendredi 15 janvier : « Stranger Than Heaven » et « Ananta », gratuit. Jeudi 28 janvier : « Metroid Ravenous », « Until Dawn 2 » et « Tropico 7 ».", 21.5, "serif", False, INK, CW - 44, 1.42)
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
f.title("Budget en attente, soldes prolongés : lire les dates", 30)
f.byline("Par la rédaction　Niveau de lecture : B2")
f.para("En janvier, certaines règles sont déjà en vigueur, d'autres attendent encore une décision. Savoir distinguer les deux, c'est lire les nouvelles comme un adulte : d'un côté les textes publiés, de l'autre les textes annoncés.", 21.5)
f.para("Ce qui est publié : la lettre verte de 20 grammes coûte 1,67 euro depuis le 1er janvier, contre 1,52, et le passe Navigo mensuel 93,40 euros en Île-de-France. Le prix repère du gaz a augmenté de 3,9 %. Le Smic, lui, ne bouge pas : 12,51 euros de l'heure en brut, soit 1 897,35 euros par mois, après la hausse de 1,6 % du 1er décembre.", 21.5)
f.para("Ce qui attend : le budget 2027 a été définitivement adopté le vendredi 18 décembre, mais le Conseil constitutionnel a été saisi le lundi 21 décembre. Sa décision est attendue au plus tard le jeudi 21 janvier, et la promulgation est suspendue jusque-là. Adopté ne veut pas dire applicable : [TO-FILL 2027-01-21].")
f.para("Dans le texte adopté : retraites de base +1,8 %, barème de l'impôt +2,2 %, allocations familiales gelées. Si le Conseil validait tout le texte, les nouvelles règles s'appliqueraient après la promulgation. Sans décision, on écrit au conditionnel.", 21.5)
f.para("Et les soldes ? Un arrêté du 22 décembre, publié au Journal officiel le 23, a porté leur durée de quatre à cinq semaines : du mercredi 6 janvier au mardi 9 février. C'est un texte publié, donc une règle en vigueur. Il est prévu que les soldes dureront cinq semaines. Et la présidentielle ? Le premier tour aura lieu le dimanche 11 avril 2027, le second le dimanche 25 avril, selon le communiqué de l'Élysée du 23 décembre.", 21.5)
f.para("Et les sondages de décembre ? Harris, auprès de 2 059 inscrits, donnait 31-32 %, 18-19 % et 17-18 % ; l'Ifop, auprès de 1 605 inscrits, 31,5 %, 19 % et 17 %. On lit les deux échantillons avant les pourcentages.", 21.5)
f.gloss(E["g6"])
f.end_report()

chx, chw = COLX[0], 2 * CW + GUT
chy = 1330
chart_rows = [
    ("2 janv.", "Soldes en Lorraine et en Guadeloupe", OLIVE),
    ("4 janv.", "Rentrée des classes, toutes zones", OLIVE),
    ("6 janv.", "Soldes à 8 h ; Épiphanie ; cinéma", OLIVE),
    ("7 janv.", "Livres de la rentrée ; Armatus", OLIVE),
    ("8 janv.", "Coupe de France : premiers matches", OLIVE),
    ("9 janv.", "Concarneau – PSG à 21 h", OLIVE),
    ("10 janv.", "Thaon – Marseille à 21 h 10", OLIVE),
    ("21 janv.", "Le Conseil décide au plus tard", OLIVE),
    ("11 avr. 2027", "Premier tour de la présidentielle", OLIVE),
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
      "Le 2 janvier : A. l'Épiphanie　B. les soldes en Lorraine　C. la rentrée", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart2"],
      "Le 4 janvier : A. les soldes　B. la rentrée　C. l'Épiphanie", size=20.5, gap=5)
e6.ex("B2", "图表读数", "B", E["n_chart3"],
      "Épiphanie et soldes : A. 4 janv.　B. 6 janv.　C. 7 janv.", size=20.5, gap=5)
e6.ex("B2", "图表读数", "C", E["n_chart4"],
      "Le Conseil décide au plus tard... A. le 6 janv.　B. le 10 janv.　C. le 21 janv.", size=20.5, gap=5)
e6.ex("B1", "图表读数", "B", E["n_chart5"],
      "Les soldes commencent : A. le 4 janv.　B. le 6 janv.　C. le 1er janv.", size=20.5, gap=5)
e6.ex("B1", "图表读数", "C", E["n_chart6"],
      "Premier tour : A. 18 nov.　B. 26 nov.　C. 11 avr. 2027", size=20.5, gap=5)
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
    ("« Les soldes dureront cinq semaines. » — " + E["box_senat"], "serif", False, INK, 21.5, 1.42),
    ("« Ce calendrier peut encore bouger. » — " + E["box_bouger"], "serif", False, INK, 21.5, 1.42),
    ("« Les résultats ne sont pas connus. » — " + E["box_connus"], "serif", False, INK, 21.5, 1.42),
])
g.head("IL EST PRÉVU QUE + INDICATIF", 23)
g.para("Après « il est prévu que », le verbe reste à l'indicatif : le programme est annoncé. « Il est prévu que les soldes dureront cinq semaines » ; « il est prévu que la rentrée a lieu le 4 janvier » — a lieu, pas ait lieu. Le subjonctif vient après « il faut que » : il faut que le Conseil décide.", 23.5)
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
g2.ex("B2", "完成句子", "a été saisi", E["n_micro6a"],
      "Le Conseil constitutionnel ___ le 21 décembre.", size=21.5)
g2.ex("B2", "完成句子", "cinq semaines", E["n_micro6b"],
      "Cette année, les soldes durent ___.", size=21.5)
g2.ex("B2", "完成句子", "93,40 euros", E["n_micro6c"],
      "Le passe Navigo mensuel coûte ___.", size=21.5)
g2.ex("B1", "完成句子", "peut", E["n_micro6d"],
      "Le calendrier ___ encore bouger.", size=21.5)
g2.ex("B1", "完成句子", "11 avril 2027", E["n_micro6e"],
      "Le premier tour de la présidentielle a lieu le ___.", size=21.5)
g2.box(E["head_3dates"], [
    ("4 janv. — la rentrée des classes.", "serif", False, INK, 21.5, 1.42),
    ("6 janv. — l'Épiphanie et les soldes.", "serif", False, INK, 21.5, 1.42),
    ("21 janv. — le Conseil décide au plus tard.", "serif", False, INK, 21.5, 1.42),
], tsize=21)
g2.head(E["head_debat"], 25)
g2.para("Prolonger les soldes d'une semaine : une aide pour les magasins, ou une semaine de trop ? Discutez : deux phrases pour, deux phrases contre.", 23.5)
g2.head("APRÈS LA RENTRÉE", 25)
g2.para("Après la rentrée du lundi 4 janvier viennent les soldes du mercredi 6 janvier à 8 heures, le jour de l'Épiphanie : la galette et les prix qui baissent, le même matin. Et le Conseil constitutionnel décide au plus tard le jeudi 21 janvier.", 23.5)
g2.end_report()
p.foot(6)
p.save(f"{OUT}/p6-politique.svg")
print("P6 saved, exercises so far:", len(REG))
