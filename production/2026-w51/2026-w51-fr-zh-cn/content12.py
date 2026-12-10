# -*- coding: utf-8 -*-
"""W51 FR core VOL.8 — P1 + P2. Issue week Mon 14 Dec – Sun 20 Dec 2026.
French core text is frozen here; every reader-language string comes
from expl.py (E). Press time: 7 Dec 2026 — events of 9-20 Dec are
stated as planned ("prévu") with TO-FILL slots for the fill round
(Senate vote 9 Dec, Miss France winner 12 Dec, budget decision 17 Dec,
handball final 20 Dec). Facts now known and filled: Téléthon total
83 819 032 €, Ligue 1 J13 results 4-6 Dec."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, E["vol_line"], 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, E["strapline_mid"], 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMAINE DU 14 DÉCEMBRE AU 20 DÉCEMBRE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Le Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, E["subtitle"], 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "LE JOURNAL DES APPRENANTS DE FRANÇAIS — LIRE LA VRAIE VIE, EN FRANÇAIS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "LE BUDGET OU LE VIDE", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Jeudi 17 décembre à minuit : la date butoir.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, E["band_r1"], 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, E["band_r2"], 18, "sans", False, GOOSE, anchor="end")

p.text(975, 612, E["badge"], 16, "sans", False, GREY, anchor="middle")

hy = 610
p.text(MX, hy + 26, E["kicker"], 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Budget 2027 : le 49.3 ou le vide", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Par la rédaction du Lucerna　Niveau de lecture : A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1812, tag="P1-headline")
f.para("Jeudi 17 décembre à minuit, le délai de 70 jours expire. Le gouvernement Lecornu doit faire adopter le budget 2027 avant Noël. Le Conseil des ministres du 2 décembre a autorisé le recours éventuel à l'article 49.3. Sans accord, trois solutions : le 49.3, les ordonnances, ou une loi spéciale. L'objectif affiché : un déficit ramené à 5 % du PIB en 2027. En cas de 49.3 ou d'ordonnances, La France insoumise a annoncé une motion de censure.")
f.para("La suite ? Le Sénat vote l'ensemble du texte le mercredi 9 décembre ; une commission mixte paritaire se réunira à la mi-décembre. Le plan agricole de 725 millions d'euros et l'abattement fiscal des pensions sont dans le texte. La suite, page 6.")
f.para("Le Téléthon a recueilli 83 819 032 euros de promesses de dons. Le compteur s'est arrêté dans la nuit du samedi 5 au dimanche 6 décembre, à 1 h 47, après trente heures de direct. C'est la 40e édition, parrainée par le chanteur Patrick Fiori — un peu mieux que l'an dernier (83 504 259 euros). Les dons restent ouverts jusqu'au vendredi 11 décembre, au 36 37.")
f.para("En football, 21 buts en neuf matches, en 13e journée. À Toulouse, le PSG s'est imposé 2-0 ; à Rennes, le derby breton a offert sept buts (4-3 contre Brest) ; à Marseille, l'OM a battu Nice 1-0. Au classement, le PSG a 32 points, Marseille et le Paris FC 24.")
f.para("Une semaine en quatre temps : le cinéma mercredi 16, le PSG à Doha mercredi 16, les demi-finales de handball vendredi 18, et la finale dimanche 20 à Katowice. Et samedi 19 décembre, les vacances de Noël commencent. Suite en pages 3 et 4.")
f.gloss(E["g1"])
f.box(E["dates_box_title"], [
    ("mer. 9 déc. — le Sénat vote le budget", "serif", False, INK, 21.5, 1.4),
    ("jeu. 17 déc. — date butoir, à minuit", "serif", False, INK, 21.5, 1.4),
    ("sam. 19 déc. — les vacances de Noël", "serif", False, INK, 21.5, 1.4),
], pad=14)
f.head(E["head_avous"], 25)
f.ex("A2", "完成句子", "83 819 032", E["n_telethon"],
     "Le Téléthon a recueilli ___ euros de promesses.", size=21.5)
f.ex("A2", "完成句子", "5", E["n_deficit5"],
     "L'objectif du budget : un déficit de ___ % du PIB.", size=21.5)
f.ex("A2", "完成句子", "17", E["n_delai17"],
     "La date butoir du budget, c'est le ___ décembre.", size=21.5)
f.ex("B1", "完成句子", "32", E["n_psg32"],
     "En tête de la Ligue 1, le PSG a ___ points.", size=21.5)
f.ex("B1", "完成句子", "21", E["n_buts21"],
     "La 13e journée de Ligue 1 : ___ buts en neuf matches.", size=21.5)
f.ex("B1", "完成句子", "0-2", E["n_toulouse20"],
     "Toulouse – PSG : ___.", size=21.5)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "CETTE SEMAINE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "JOUR PAR JOUR", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, E["agenda_sub"], 19, "sans", False, GREY)
agenda = [
    ("lun. 14", "La semaine commence"),
    ("mar. 15", "Prime de Noël (RSA)"),
    ("mer. 16", "Cinéma + PSG à Doha"),
    ("jeu. 17", "Budget : date butoir"),
    ("ven. 18", "Handball : demi-finales"),
    ("sam. 19", "Vacances + PSG à Milizac"),
    ("dim. 20", "Finale de handball"),
]
byy = gy + 150
for d, t in agenda:
    p.text(gx + 22, byy + 22, d, 21, "sans", True, OLIVE)
    p.text(gx + 118, byy + 22, t, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "La commission mixte paritaire", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "se réunit à la mi-décembre.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, E["agenda_note"], 19, "sans", False, GREY)

sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, E["sommaire_title"], 24, "sans", True, OLIVE)
som = [
    ("p.2", "Noël : prime, cadeaux, grippe", "A2"),
    ("p.3", "Lumières et vitraux", "A2→B1"),
    ("p.4", "Ligue 1 et handball", "B1"),
    ("p.5", "Star Academy et cinéma", "B1"),
    ("p.6", "Le budget, jour par jour", "B2"),
    ("p.7", "Les mots de Noël", "A2→B2"),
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
p.text(gx, my + 76, "« le 49.3 »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "article de la Constitution : le gouvernement peut faire adopter un texte sans vote.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 16, E["mot_gloss"], 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "palais-bourbon.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Le Palais Bourbon, siège de l'Assemblée nationale : c'est là que se joue le budget 2027.",
        "Eugène Atget (1857-1927), domaine public")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-budget")
f2.head(E["head_budget3"], 23)
f2.para("Mercredi 9 décembre, le Sénat vote l'ensemble du budget.", 21)
f2.para("La date limite, c'est le jeudi 17 décembre à minuit.", 21)
f2.para("Sans accord, le gouvernement peut utiliser le 49.3 ou les ordonnances. (page 6)", 21)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 460, fill=BOX)
p.text(bx + 22, 1914, E["head_enbref"], 24, "sans", True, OLIVE)
brefs = [
    ("TÉLÉTHON", "83 819 032 euros de promesses, pour la 40e édition. (page 2)"),
    ("LIGUE 1", "21 buts en 13e journée. Le PSG a 32 points. (page 4)"),
    ("MISS FRANCE", "L'élection, samedi 12 décembre. La gagnante, page 3."),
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
      "La date butoir du budget, c'est... A. le 9 décembre　B. le 17 décembre　C. le 25 décembre", size=21)
qf.ex("A2", "单选", "A", E["n_q2"],
      "Le Téléthon 2026, c'est... A. 83,8 millions d'euros　B. 83,5 millions　C. 100,5 millions", size=21)
qf.ex("A2", "单选", "B", E["n_q3"],
      "La 13e journée, c'est... A. 18 buts　B. 21 buts　C. 33 buts", size=21)
qf.ex("A2", "单选", "C", E["n_q4"],
      "En tête de la Ligue 1... A. Marseille　B. Paris FC　C. le PSG", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-une.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 =================
CURPAGE[0] = 2
p = BSPage4()
p.band(E["band_p2"], "Le Lucerna", E["band_p2_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Noël : la prime, les cadeaux, la grippe", 32)
f.byline("Par la rédaction　Niveau de lecture : A2")
f.para("Mardi 15 décembre, la prime de Noël est versée aux allocataires du RSA. Le montant va de 152,45 à 442,11 euros selon les situations. C'est une aide pour préparer les fêtes, versée chaque année en décembre. Et le 25 décembre tombe un vendredi, cette année.")
f.para("Et le budget des fêtes ? Une enquête Cofidis, citée début décembre, indique que 62 % des Français craignent que l'économie affecte leurs célébrations, avec une dépense moyenne prévue de 581 euros. Acheter, offrir, recevoir : Noël coûte cher, et on compare les prix avant d'acheter.")
f.para("Les vacances scolaires commencent samedi 19 décembre, pour toutes les zones, jusqu'au lundi 4 janvier. Les premiers départs, c'est vendredi 18 décembre. Attention aux aéroports : un préavis de grève court du 17 au 20 décembre — un préavis n'est pas une grève, mais il faut vérifier son vol avant de partir.")
f.para("Et la grippe ? Selon le bulletin de Santé publique France du 2 décembre, l'Île-de-France et les Hauts-de-France sont passées en phase épidémique ; huit autres régions sont en pré-épidémie. Le virus A(H1N1)pdm09 domine ; les passages aux urgences pour grippe chez les enfants ont augmenté d'environ un tiers en une semaine. L'agence recommande « vivement » aux personnes à risque de se faire vacciner sans attendre — la campagne dure jusqu'au 31 janvier 2027.")
f.para("Et les marchés de Noël ? À Strasbourg, les plus célèbres, ils sont ouverts depuis le 27 novembre, tous les jours, de 11 h 30 à 21 heures, jusqu'au 24 décembre. On y achète des décorations, du vin chaud, des bredeles — les petits gâteaux d'Alsace. Partout en France, les marchés ouvrent leurs chalets : une promenade, un chocolat chaud, et Noël commence.")
f.para("Une prime qui arrive, un vol à vérifier, une fête à préparer : la semaine de Noël commence avec des chiffres et des mots nouveaux. Et vous, que ferez-vous le 25 décembre ?")
f.gloss(E["g2"])
f.head("LA SEMAINE EN CHIFFRES", 25)
f.para("Quatre rendez-vous, une seule semaine : la prime mardi, le cinéma mercredi, le budget jeudi, les vacances samedi. Le mercredi 16 décembre, deux fêtes en un seul jour : deux blockbusters au cinéma et le PSG en finale à Doha — une virgule avant Noël.", 23.5)
f.para("Depuis 1987, le Téléthon mobilise la France. Cette année, c'était la 40e édition : deux jours de dons, les 4 et 5 décembre, et un numéro à retenir, le 36 37. Le total : 83 819 032 euros de promesses.", 23.5)
f.bridge(E["bridge_valise"])
f.end_report()

ix = COLX[3]
image(p, "bouisset-noel.jpg", ix, 200, CW, 300)
cy3 = caption(p, ix, 500, CW, "Bouisset, Enfants avec des jouets : Noël, les cadeaux — et les étoiles.",
              "Firmin Bouisset (1859-1925), domaine public")
sav = ["La prime de Noël va de 152,45 à 442,11 euros, selon les situations.",
       "581 euros : la dépense moyenne prévue pour les fêtes, selon Cofidis.",
       "La grippe est en épidémie en Île-de-France et dans les Hauts-de-France."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 50
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LE SAVIEZ-VOUS ?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Et vous ? Racontez votre Noël en deux phrases : un cadeau, un repas, ou un film ? Les meilleurs textes paraîtront dans le VOL.9 (page 7)."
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
    ("lundi 14 décembre", E["date_14"]),
    ("mardi 15 décembre", E["date_15"]),
    ("mercredi 16 décembre", E["date_16"]),
    ("jeudi 17 décembre", E["date_17"]),
    ("vendredi 18 décembre", E["date_18"]),
    ("samedi 19 décembre", E["date_19"]),
    ("dimanche 20 décembre", E["date_20"]),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 330, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 34
p.para(lx, ly + 24, "Exemples : Le mardi 15 décembre, la prime de Noël est versée.　Jeudi 17 décembre, c'est la date butoir du budget.　Samedi 19 décembre, les vacances commencent.", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

ey = dy + 356
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, E["head_p2ex"], 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, E["p2ex_sub"], 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　QUELLE DATE ?", 25)
e.bridge(E["bridge_dates"])
e.ex("A2", "完成句子", "mardi", E["n_mardi15"],
     "La prime de Noël est versée ___ 15 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "jeudi", E["n_jeudi17"],
     "La date butoir du budget, c'est ___ 17 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "vendredi", E["n_vendredi18"],
     "Les premiers départs des vacances, c'est ___ 18 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "samedi", E["n_samedi19"],
     "Les vacances scolaires commencent ___ 19 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.head("B　LE FUTUR PROCHE", 25)
e.bridge(E["bridge_smic"])
e.ex("A2", "句型转换", "La prime de Noël va être versée.", E["n_futur1"],
     "Mardi, la prime de Noël (être versée). → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Nous allons fêter Noël.", E["n_futur2"],
     "À Noël, nous (fêter). → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Tu vas prendre le train.", E["n_futur3"],
     "Pour Noël, tu (prendre) le train. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("B1", "句型转换", "Vous allez partir en vacances.", E["n_futur4"],
     "Samedi, vous (partir) en vacances. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.head("C　COMPRÉHENSION", 25)
e.bridge(E["bridge_read2"])
e.ex("A2", "单选", "C", E["n_comp1"],
     "La prime de Noël, c'est... A. 152,45 €　B. 442,11 €　C. de 152,45 à 442,11 €", size=21, gap=7)
e.ex("A2", "单选", "B", E["n_comp2"],
     "Pour Noël, une grève aux aéroports... A. est annoncée　B. n'est pas annoncée　C. a eu lieu", size=21, gap=7)
e.ex("A2", "单选", "C", E["n_comp3"],
     "La grippe, en décembre... A. recule　B. reste stable　C. gagne du terrain", size=21, gap=7)
e.head("D　LES MOTS", 25)
e.match_set("A2", "词汇配对",
            ["une prime", "une épidémie", "un préavis", "les étrennes"],
            ["une aide versée à Noël", "une maladie qui se répand",
             "un avertissement avant une grève", "les cadeaux du Nouvel An"],
            ["a", "b", "c", "d"],
            [E["m_prime"], E["m_epidemie"], E["m_preavis"], E["m_etrennes"]],
            instr=E["instr_match"])
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vie.svg")
print("P2 saved, exercises so far:", len(REG))
