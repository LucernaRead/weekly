# -*- coding: utf-8 -*-
"""W49 FR core VOL.6 — P1 + P2. Issue week Mon 30 Nov – Sun 6 Dec 2026.
French core text is frozen here; every reader-language string comes
from expl.py (E). Press time: 23 Nov 2026 — results not yet produced
(CMP 26 Nov, Ligue 1 J12 27-29 Nov, Ligue 1 J13 4-6 Dec, Téléthon
total 5-6 Dec) are stated as planned ("prévu") with TO-FILL slots."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, E["vol_line"], 17, "sans", True, OLIVE, spacing=1.7)
# F-S4 (round-2 proof): strapline centred at 975 ended at x=1400.4, overlapping
# the date line (starts x=1353.3) by 47.3px (worst in the family). Shift the
# block left 70px (centre 905) so it ends at x~1330, ~23px clear of the date;
# font/spacing unchanged, string unchanged (same method as fr-en centre 975->940).
p.text(905, 92, E["strapline_mid"], 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMAINE DU 30 NOVEMBRE AU 6 DÉCEMBRE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Le Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, E["subtitle"], 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "LE JOURNAL DES APPRENANTS DE FRANÇAIS — LIRE LA VRAIE VIE, EN FRANÇAIS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "LE TÉLÉTHON FÊTE SES 40 ANS", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Vendredi 4 décembre, la collecte commence. Le total, dimanche soir.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, E["band_r1"], 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, E["band_r2"], 18, "sans", False, GOOSE, anchor="end")

p.text(975, 612, E["badge"], 16, "sans", False, GREY, anchor="middle")

hy = 610
p.text(MX, hy + 26, E["kicker"], 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Le Téléthon fête ses 40 ans : toute la France donne", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Par la rédaction du Lucerna　Niveau de lecture : A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1812, tag="P1-headline")
f.para("Vendredi 4 décembre, le Téléthon commence : la 40e édition, pour la recherche sur les maladies rares. Le parrain, c'est le chanteur Patrick Fiori ; l'ambassadeur, c'est Gabin, un jeune malade. Pour donner, on appelle le 36 37. Le slogan de l'AFM-Téléthon : « Depuis 40 ans, nous renversons la maladie. »")
f.para("Dimanche 22 novembre, à Turin, Carlos Alcaraz a gagné la finale des Nitto ATP Finals : 6-2, 7-6 contre Alexander Zverev, le n° 1 mondial. Mené 3-6 dans le jeu décisif, l'Espagnol a renversé le tie-break, 9-7. En double, les Français Théo Arribage et Albano Olivetti ont gagné, eux aussi, pour leur première participation.")
f.para("En football, la France connaît son adversaire : en quarts de finale de la Ligue des nations, les Bleus joueront contre l'Espagne, championne du monde 2026, en mars 2027. En Ligue 1, la 11e journée a réservé une surprise : Marseille, qui menait 2-0, a perdu 2-3 à domicile contre Le Mans, le promu.")
f.para("Au Sénat, le budget de la Sécurité sociale pour 2027 a été adopté en première lecture, mercredi 18 novembre, par 201 voix contre 124. Le texte a beaucoup changé : le déficit visé est de 14 milliards d'euros. La suite se joue jeudi 26 novembre, en commission mixte paritaire. Le résultat sera dans le VOL.7.")
f.para("Et samedi 5 décembre, Lyon s'illumine : la Fête des Lumières ouvre avec 27 œuvres, gratuites, dans toute la ville. Une semaine en quatre temps : donner, s'illuminer, jouer, fêter. Suite en pages 3 et 4.")
f.gloss(E["g1"])
f.box(E["dates_box_title"], [
    ("ven. 4 déc. — le Téléthon commence", "serif", False, INK, 21.5, 1.4),
    ("sam. 5 déc. — Lyon s'illumine", "serif", False, INK, 21.5, 1.4),
    ("dim. 6 déc. — Saint-Nicolas", "serif", False, INK, 21.5, 1.4),
])
f.head(E["head_avous"], 25)
f.ex("A2", "完成句子", "40", E["n_telethon40"],
     "C'est la ___e édition du Téléthon.", size=21.5)
f.ex("A2", "完成句子", "Fiori", E["n_fiori"],
     "Le parrain du Téléthon, c'est Patrick ___.", size=21.5)
f.ex("A2", "完成句子", "22", E["n_finale22"],
     "La finale de Turin a eu lieu dimanche ___ novembre.", size=21.5)
f.ex("B1", "完成句子", "Espagne", E["n_espagne"],
     "En quarts de finale, la France jouera contre l'___.", size=21.5)
f.ex("B1", "完成句子", "201", E["n_senat201"],
     "Le Sénat a adopté le texte par ___ voix contre 124.", size=21.5)
f.ex("B1", "完成句子", "5", E["n_lumieres5"],
     "La Fête des Lumières commence le ___ décembre.", size=21.5)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "CETTE SEMAINE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "JOUR PAR JOUR", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, E["agenda_sub"], 19, "sans", False, GREY)
agenda = [
    ("lun. 30", "Cyber Monday : promos en ligne"),
    ("mar. 1er", "Journée mondiale du sida"),
    ("mer. 2", "Cinéma : Astérix sort"),
    ("jeu. 3", "Handball : l'Euro commence"),
    ("ven. 4", "Téléthon, Toulouse – PSG"),
    ("sam. 5", "Lyon s'illumine, Star Academy"),
    ("dim. 6", "Saint-Nicolas, Marseille – Nice"),
]
byy = gy + 150
for d, t in agenda:
    p.text(gx + 22, byy + 22, d, 21, "sans", True, OLIVE)
    p.text(gx + 118, byy + 22, t, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "La commission mixte paritaire", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "se réunit jeudi 26 novembre.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, E["agenda_note"], 19, "sans", False, GREY)

sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, E["sommaire_title"], 24, "sans", True, OLIVE)
som = [
    ("p.2", "Cyber Monday et l'hiver", "A2"),
    ("p.3", "Lyon s'illumine", "A2→B1"),
    ("p.4", "Alcaraz roi de Turin", "B1"),
    ("p.5", "Star Academy et cinéma", "B1"),
    ("p.6", "Après le vote du Sénat", "B2"),
    ("p.7", "Les phrases de la semaine", "A2→B2"),
    ("p.8", "Exercices et réponses", "tous"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "LE MOT DE LA SEMAINE", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« la solidarité »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "nom féminin : l'entraide, le don — au Téléthon, c'est toute la France qui donne.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, E["mot_gloss"], 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "millet-glaneuses.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Millet, Les Glaneuses (1857) : glaner, partager — l'esprit du Téléthon.",
        "Jean-François Millet (1814-1875), Les Glaneuses, domaine public")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-budget")
f2.head(E["head_budget3"], 25)
f2.para("Mercredi 18 novembre, le Sénat a adopté le budget de la Sécu en première lecture : 201 voix contre 124, et 15 abstentions. Le texte a beaucoup changé depuis le vote de l'Assemblée.", 21)
f2.para("La suite ? Jeudi 26 novembre, une commission mixte paritaire — sept députés, sept sénateurs — cherche un texte commun. Le résultat sera dans le VOL.7. (page 6)", 21)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 460, fill=BOX)
p.text(bx + 22, 1914, E["head_enbref"], 24, "sans", True, OLIVE)
brefs = [
    ("ALCARAZ", "Turin : Alcaraz bat Zverev 6-2, 7-6. Premier titre à Turin. (page 4)"),
    ("SÉNAT", "Sécu 2027 : 201 voix contre 124. La suite, jeudi 26. (page 6)"),
    ("LIGUE 1", "Marseille perd 2-3 contre Le Mans, le promu. Surprise ! (page 4)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 48, b, 19.5, "serif", False, INK, CW - 44, 1.36) + 6

qy = 2348
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, E["head_quiz"], 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, E["quiz_sub"], 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "单选", "B", E["n_q1"],
      "Le Téléthon, c'est... A. un tournoi　B. une collecte pour la recherche　C. un marché", size=21)
qf.ex("A2", "单选", "A", E["n_q2"],
      "Alcaraz a battu... A. Zverev　B. Sinner　C. Medvedev", size=21)
qf.ex("A2", "单选", "A", E["n_q3"],
      "Le Sénat a voté... A. 201–124　B. 115–1　C. 458–0", size=21)
qf.ex("A2", "单选", "B", E["n_q4"],
      "La 13e journée, c'est... A. 27–29 nov.　B. 4–6 déc.　C. 20–22 nov.", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-une.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 =================
CURPAGE[0] = 2
p = BSPage4()
p.band(E["band_p2"], "Le Lucerna", E["band_p2_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Lundi 30 novembre : le Cyber Monday, l'hiver, la neige", 32)
f.byline("Par la rédaction　Niveau de lecture : A2")
f.para("Lundi 30 novembre, c'est le Cyber Monday : le dernier jour de la Black Week, en ligne. Après le Black Friday, vendredi 27 novembre, les promotions continuent sur Internet, souvent jusqu'au 7 décembre. On compare les prix, on vérifie, puis on achète — ou pas.")
f.para("Attention aux faux prix barrés : en France, le prix barré doit être le prix le plus bas des trente derniers jours. C'est la règle européenne, en vigueur depuis le 28 mai 2022. En ligne, on a quatorze jours pour changer d'avis, et deux ans de garantie. Le Black Friday n'est ni un jour férié, ni une période de soldes : c'est une opération commerciale, pas une fête officielle.")
f.para("Mardi 1er décembre, c'est le premier jour de l'hiver météorologique. Mais quel hiver ? Les prévisions ne sont pas d'accord : Météo-France annonce un début de décembre plus doux que la normale, quand d'autres modèles voient arriver le froid, avec de la neige en montagne. Une chose est sûre : la pluie verglaçante est déjà là, et les routes glissent.")
f.para("Et la neige, justement : les stations ouvrent, une par une. Val Thorens et Tignes sont déjà ouvertes, depuis le 21 novembre ; Val d'Isère et Les 2 Alpes, depuis le 28. Vendredi 4 décembre, c'est Courchevel ; samedi 5, Alpe d'Huez, Méribel, Serre Chevalier et d'autres. Toutes les dates sont provisoires : tout dépend de la neige.")
f.para("Le même week-end, c'est la Saint-Nicolas : samedi 5 et dimanche 6 décembre, en Lorraine et en Alsace, les défilés passent dans les villes — Nancy, Thionville, Amnéville, Lunéville. Saint Nicolas distribue des chocolats, des pains d'épices, des mandarines ; à côté de lui, le Père Fouettard, avec son fouet. Et les marchés de Noël, eux, entrent dans leur première semaine complète : à Strasbourg, ils sont ouverts tous les jours, de 11 h 30 à 21 heures.")
f.para("Mardi 1er décembre, c'est aussi la Journée mondiale de lutte contre le sida : cette année, les associations rappellent que le VIH n'a pas disparu, et que la prévention continue. Trente ans après les trithérapies, la PrEP injectable, à longue durée, est arrivée en France — et elle est remboursée.")
f.para("Acheter, s'habiller chaud, skier, fêter : la semaine se termine en beauté, comme une phrase en quatre temps. Que lire quand l'hiver commence ? Le journal, d'abord : une collecte, une lumière, un match, une fête — quatre histoires, trois mots nouveaux par jour.")
f.gloss(E["g2"])
f.head("LA SEMAINE EN CHIFFRES", 25)
f.para("Quatre rendez-vous, une seule semaine : le Cyber Monday lundi, l'hiver mardi, le Téléthon vendredi, les lumières samedi. Le samedi 5 décembre, deux fêtes en un seul jour : le Téléthon continue, et Lyon s'illumine — une virgule avant Noël.", 23.5)
f.para("Depuis 1987, le Téléthon mobilise la France. Cette année, c'est la 40e édition : deux jours de dons, les 4 et 5 décembre, et un numéro à retenir, le 36 37.", 23.5)
f.bridge(E["bridge_valise"])
f.end_report()

ix = COLX[3]
image(p, "monet-pie.jpg", ix, 200, CW, 300)
cy3 = caption(p, ix, 500, CW, "Monet, La Pie (1868-1869) : la neige, le silence — l'hiver commence le 1er décembre.",
              "Claude Monet (1840-1926), La Pie, domaine public")
sav = ["Le Cyber Monday est né en ligne : le lundi après le Black Friday.",
       "Le 1er décembre, c'est l'hiver météorologique — pas encore l'hiver astronomique.",
       "Courchevel ouvre le 4 décembre, Alpe d'Huez le 5 : tout dépend de la neige."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 50
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LE SAVIEZ-VOUS ?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Et vous ? Racontez votre samedi 5 décembre en deux phrases : des lumières, un don, ou une promenade dans la neige ? Les meilleurs textes paraîtront dans le VOL.7 (page 7)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(E["etvous_note"], "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, E["head_etvous"], 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, E["etvous_note"], 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1570
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, E["head_date"], 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, E["date_sub"], 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 66
for line in [
    ("lundi 30 novembre", E["date_30"]),
    ("mardi 1er décembre", E["date_1"]),
    ("mercredi 2 décembre", E["date_2"]),
    ("jeudi 3 décembre", E["date_3"]),
    ("vendredi 4 décembre", E["date_4"]),
    ("samedi 5 décembre", E["date_5"]),
    ("dimanche 6 décembre", E["date_6"]),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 330, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 34
p.para(lx, ly + 24, "Exemples : Le lundi 30 novembre, c'est le Cyber Monday.　Vendredi 4 décembre, le Téléthon commence.　Dimanche 6 décembre, c'est la Saint-Nicolas.", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

ey = dy + 356
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, E["head_p2ex"], 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, E["p2ex_sub"], 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　QUELLE DATE ?", 25)
e.bridge(E["bridge_dates"])
e.ex("A2", "完成句子", "lundi", E["n_lundi30"],
     "Le Cyber Monday a lieu ___ 30 novembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "mardi", E["n_mardi1"],
     "L'hiver météorologique commence ___ 1er décembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "vendredi", E["n_vendredi4"],
     "Le Téléthon commence ___ 4 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "dimanche", E["n_dimanche6"],
     "La Saint-Nicolas, c'est ___ 6 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.head("B　LE FUTUR PROCHE", 25)
e.bridge(E["bridge_futur"])
e.ex("A2", "句型转换", "Les magasins vont ouvrir.", E["n_futur1"],
     "Vendredi, les magasins (ouvrir). → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Nous allons skier samedi.", E["n_futur2"],
     "Samedi, nous (skier). → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Tu vas donner au Téléthon.", E["n_futur3"],
     "Tu (donner) au Téléthon. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("B1", "句型转换", "Vous allez visiter Lyon.", E["n_futur4"],
     "Samedi, vous (visiter) Lyon. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.head("C　COMPRÉHENSION", 25)
e.bridge(E["bridge_read2"])
e.ex("A2", "单选", "B", E["n_comp1"],
     "Les films sortent le... A. 1er　B. 2　C. 5 déc.", size=21, gap=7)
e.ex("A2", "单选", "C", E["n_comp2"],
     "La Fête des Lumières finit le... A. 5　B. 6　C. 8 déc.", size=21, gap=7)
e.ex("A2", "单选", "A", E["n_comp3"],
     "L'hiver météorologique commence... A. 1er déc.　B. 21 déc.　C. 25 déc.", size=21, gap=7)
e.head("D　LES MOTS", 25)
e.match_set("A2", "词汇配对",
            ["un don", "un lumignon", "se rétracter", "la pluie verglaçante"],
            ["l'argent donné pour aider", "une petite bougie",
             "changer d'avis après un achat", "la pluie qui gèle sur les routes"],
            ["a", "b", "c", "d"],
            [E["m_don"], E["m_lumignon"], E["m_retracter"], E["m_verglacante"]],
            instr=E["instr_match"])
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vie.svg")
print("P2 saved, exercises so far:", len(REG))
