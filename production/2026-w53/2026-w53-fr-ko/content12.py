# -*- coding: utf-8 -*-
"""W53 FR core VOL.10 — P1 + P2. Issue week Mon 28 Dec 2026 - Sun 3 Jan 2027.
Press time 21 Dec 2026."""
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
p.text(RIGHT, 92, "SEMAINE DU 28 DÉCEMBRE 2026 AU 3 JANVIER 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Le Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, E["subtitle"], 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "LE JOURNAL DES APPRENANTS DE FRANÇAIS — LIRE LA VRAIE VIE, EN FRANÇAIS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "NOUVEL AN, PARIS ET LA GALETTE", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Jeudi 31 décembre : on compte à rebours, puis on se repose.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, E["band_r1"], 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, E["band_r2"], 18, "sans", False, GOOSE, anchor="end")

p.text(975, 612, E["badge"], 16, "sans", False, GREY, anchor="middle")

hy = 610
p.text(MX, hy + 26, E["kicker"], 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Saint-Sylvestre : jeudi, puis repos", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Par la rédaction du Lucerna　Niveau de lecture : A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1812, tag="P1-headline")
f.para("Cette année, la Saint-Sylvestre tombe un jeudi. Le lendemain, vendredi 1er janvier, est un jour férié : le week-end dure donc trois jours, jusqu'au dimanche 3 janvier. Le jeudi 31, lui, n'est pas férié : on travaille, puis on fête le soir. La rentrée des classes est le lundi 4 janvier.")
f.para("À Paris, la fête est gratuite, sans réservation. Les Champs-Élysées ouvrent au public dès 19 heures, avec des contrôles à l'entrée. À 23 h 50, un spectacle en cinq actes illumine l'Arc de Triomphe, avec la mezzo-soprano Marina Viotti. À minuit, le compte à rebours, puis environ dix minutes de feu d'artifice, « Paris infini ».")
f.para("À la maison, France 2 propose « La Grande Soirée du 31 de Paris », dès 21 h 10, avec Stéphane Bern et Leïla Kaddour. Avant le réveillon, le président présente ses derniers vœux du Nouvel An, car son mandat se termine au printemps 2027 [TO-FILL 2026-12-31]. Les transports gratuits annoncés en Île-de-France restent à confirmer [TO-FILL 2026-12-30].")
f.para("Et le 1er janvier ? 46 % des Français envisagent un mois sans alcool, selon une étude CSA pour Maison Chavin publiée le 7 décembre. Mais envisager n'est pas faire : page 2 explique la différence.")
f.para("Une semaine en quatre temps : la galette lundi 28, le cinéma mercredi 30, le compte à rebours jeudi 31, et le sport les 2 et 3 janvier. Suite en pages 2, 3 et 4.")
f.gloss(E["g1"])
f.box(E["dates_box_title"], [
    ("jeu. 31 déc. — la Saint-Sylvestre, le soir", "serif", False, INK, 21.5, 1.4),
    ("ven. 1er janv. — le Jour de l'An, férié", "serif", False, INK, 21.5, 1.4),
    ("dim. 3 janv. — Lens – PSG, à 20 h 45", "serif", False, INK, 21.5, 1.4),
], pad=14)
f.head(E["head_avous"], 25)
f.ex("A2", "完成句子", "19 heures", E["n_telethon"],
     "Les Champs-Élysées ouvrent dès ___.", size=21.5)
f.ex("A2", "完成句子", "23 h 50", E["n_deficit5"],
     "Le spectacle commence à ___.", size=21.5)
f.ex("A2", "完成句子", "31", E["n_delai17"],
     "La Saint-Sylvestre, c'est le jeudi ___ décembre.", size=21.5)
f.ex("B1", "完成句子", "21 h 10", E["n_psg32"],
     "Sur France 2, la grande soirée commence à ___.", size=21.5)
f.ex("B1", "完成句子", "46", E["n_buts21"],
     "___ % des Français envisagent un mois sans alcool.", size=21.5)
f.ex("B1", "完成句子", "dix minutes", E["n_toulouse20"],
     "Après minuit, le feu d'artifice dure environ ___.", size=21.5)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "CETTE SEMAINE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "JOUR PAR JOUR", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, E["agenda_sub"], 19, "sans", False, GREY)
agenda = [
    ("lun. 28", "La galette arrive"),
    ("mar. 29", "On prépare le réveillon"),
    ("mer. 30", "Cinéma : derniers films"),
    ("jeu. 31", "Saint-Sylvestre à Paris"),
    ("ven. 1er", "Jour de l'An, férié"),
    ("sam. 2", "Retours et reprise"),
    ("dim. 3", "Lens – PSG à 20 h 45"),
]
byy = gy + 150
for d, t in agenda:
    p.text(gx + 22, byy + 22, d, 21, "sans", True, OLIVE)
    p.text(gx + 118, byy + 22, t, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "Le lundi 4 janvier, c'est", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "la rentrée des classes.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, E["agenda_note"], 19, "sans", False, GREY)

sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, E["sommaire_title"], 24, "sans", True, OLIVE)
som = [
    ("p.2", "Sans alcool, retours, soldes", "A2"),
    ("p.3", "Galette et cinéma", "A2→B1"),
    ("p.4", "Ligue 1 et Top 14", "B1"),
    ("p.5", "Jeux et mercato", "B1"),
    ("p.6", "1er janvier et sondages", "B2"),
    ("p.7", "Les mots du Nouvel An", "A2→B2"),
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
p.text(gx, my + 76, "« le compte à rebours »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "on compte à l'envers, de dix à zéro, avant minuit le 31 décembre.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, E["mot_gloss"], 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "arc-nuit.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "L'Arc de Triomphe la nuit, au bout des Champs-Élysées : le 31 décembre, le spectacle y commence à 23 h 50.",
        "Wilfredo Rodríguez (Wilfredor), CC0, via Wikimedia Commons")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-budget")
f2.head(E["head_budget3"], 23)
f2.para("Jeudi 31 décembre, on fête ; vendredi 1er janvier, on se repose.", 21)
f2.para("À Paris, l'avenue ouvre dès 19 heures, gratuitement.", 21)
f2.para("46 % des Français envisagent un mois sans alcool. (page 2)", 21)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 460, fill=BOX)
p.text(bx + 22, 1914, E["head_enbref"], 24, "sans", True, OLIVE)
brefs = [
    ("GALETTE", "Elle arrive dès le 28 décembre, avant l'Épiphanie. (page 3)"),
    ("SPORT", "Samedi 2 et dimanche 3 : foot et rugby reviennent. (page 4)"),
    ("JEUX", "Le 15 janvier, deux sorties très attendues. (page 5)"),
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
      "La Saint-Sylvestre, c'est... A. mercredi 30　B. jeudi 31　C. vendredi 1er", size=21)
qf.ex("A2", "单选", "A", E["n_q2"],
      "Les Champs-Élysées ouvrent... A. dès 19 heures　B. à minuit　C. le 1er janvier", size=21)
qf.ex("A2", "单选", "B", E["n_q3"],
      "Un mois sans alcool, envisagé par... A. 12 %　B. 46 %　C. 90 %", size=21)
qf.ex("A2", "单选", "C", E["n_q4"],
      "Lens – PSG, c'est... A. jeudi 31　B. samedi 2　C. dimanche 3", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-une.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 =================
CURPAGE[0] = 2
p = BSPage4()
p.band(E["band_p2"], "Le Lucerna", E["band_p2_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Un mois sans alcool, des routes pleines", 32)
f.byline("Par la rédaction　Niveau de lecture : A2")
f.para("Vendredi 1er janvier commence le Dry January, le mois sans alcool. Selon une étude CSA pour Maison Chavin, publiée le 7 décembre, 46 % des Français envisagent de relever ce défi, en tout ou en partie : 25 % l'ont déjà fait et veulent recommencer, 21 % veulent essayer pour la première fois. Au total, 30 % des Français y ont déjà participé au moins une fois. L'échantillon exact reste à vérifier [TO-FILL 2026-12-27].")
f.para("Attention aux mots : envisager n'est pas faire. En décembre, on imagine janvier ; en janvier, la vie réelle commence. Une étude indépendante, en janvier 2024, auprès de 5 000 adultes, trouvait environ 12 % de participants réels parmi les buveurs. Et 41 % des Français disent vouloir réduire l'alcool en 2027. Si l'on reçoit des amis pour le réveillon, 52 % sont prêts à proposer un vin sans alcool, et 55 % à en accepter un verre.")
f.para("Et les routes ? Le samedi 2 janvier, la circulation sera difficile sur les routes des retours. Bison Futé annonce une journée orange dans tout le pays, et rouge en Bourgogne-Est et en Auvergne-Rhône-Alpes, où les départs vers les stations de ski croisent les retours. Le dimanche 3 janvier, le pays repasse au vert, sauf l'Île-de-France, en orange. Les horaires précis seront ajoutés ici [TO-FILL 2026-12-30]. L'enneigement des stations sera aussi complété [TO-FILL 2026-12-28].")
f.para("Et après le week-end ? Il est prévu que les soldes commenceront le mercredi 6 janvier, à 8 heures, pour quatre semaines, jusqu'au mardi 2 février. En Lorraine — Meurthe-et-Moselle, Meuse, Moselle et Vosges — elles commencent dès le lundi 4 janvier, jour de la rentrée des classes. En Guadeloupe, elles commencent même le samedi 2 janvier. Cette semaine, on échange un cadeau, on compare les prix, on attend.")
f.para("Et le lundi 4 janvier ? C'est la rentrée pour toutes les zones, après des vacances commencées le samedi 19 décembre. Le même jour, la Lorraine ouvre ses soldes. Deux jours plus tard, le mercredi 6 janvier, c'est l'Épiphanie et l'ouverture nationale des soldes : la galette et les prix qui baissent, le même matin.")
f.para("Un mois sans alcool, des bouchons sur les routes orange et rouges, des soldes qui approchent : la première semaine de janvier commence avec des résolutions et des dates. Et vous, quelle est votre résolution pour 2027 ?")
f.gloss(E["g2"])
f.head("LA SEMAINE EN CHIFFRES", 25)
f.para("Quatre rendez-vous, une seule semaine : la galette lundi 28, le cinéma mercredi 30, le compte à rebours jeudi 31, le Jour de l'An vendredi 1er. Puis le sport, samedi 2 et dimanche 3, pour finir le week-end en famille.", 23.5)
f.para("46 % envisagent le mois sans alcool, mais environ 12 % des buveurs le faisaient vraiment en 2024 : l'intention et le comportement racontent deux histoires — page 6 explique comment lire ces chiffres.", 23.5)
f.bridge(E["bridge_valise"])
f.end_report()

ix = COLX[3]
image(p, "serre-chevalier.jpg", ix, 200, CW, 300)
cy3 = caption(p, ix, 500, CW, "Serre Chevalier, dans les Alpes : le samedi 2 janvier, les routes de la montagne seront pleines.",
              "Domaine public, via Wikimedia Commons")
sav = ["Le 31 décembre n'est pas un jour férié ; le 1er janvier, oui.",
       "Les soldes : mercredi 6 janvier, à 8 heures ; le 4 en Lorraine.",
       "Samedi 2 janvier : retours orange, rouge dans l'Est."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 50
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LE SAVIEZ-VOUS ?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Et vous ? Racontez votre Nouvel An en deux phrases : un repas, un compte à rebours, ou une résolution ? Les meilleurs textes paraîtront dans le VOL.11 (page 7)."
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
    ("lundi 28 décembre", E["date_14"]),
    ("mardi 29 décembre", E["date_15"]),
    ("mercredi 30 décembre", E["date_16"]),
    ("jeudi 31 décembre", E["date_17"]),
    ("vendredi 1er janvier", E["date_18"]),
    ("samedi 2 janvier", E["date_19"]),
    ("dimanche 3 janvier", E["date_20"]),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 330, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 34
p.para(lx, ly + 24, "Exemples : Le jeudi 31 décembre, on compte à rebours.　Vendredi 1er janvier, c'est un jour férié.　Dimanche 3 janvier, Lens reçoit le PSG.", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

ey = dy + 356
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, E["head_p2ex"], 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, E["p2ex_sub"], 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　QUELLE DATE ?", 25)
e.bridge(E["bridge_dates"])
e.ex("A2", "完成句子", "lundi", E["n_mardi15"],
     "La galette arrive dès ___ 28 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "jeudi", E["n_jeudi17"],
     "La Saint-Sylvestre, c'est ___ 31 décembre au soir.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "vendredi", E["n_vendredi18"],
     "Le Jour de l'An tombe ___ 1er janvier, cette année.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "dimanche", E["n_samedi19"],
     "Lens – PSG, c'est ___ 3 janvier, à 20 h 45.", instr=E["instr_fill"], size=22, gap=7)
e.head("B　LE FUTUR PROCHE", 25)
e.bridge(E["bridge_smic"])
e.ex("A2", "句型转换", "L'avenue va ouvrir.", E["n_futur1"],
     "Jeudi, l'avenue (ouvrir). → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Nous allons fêter le Nouvel An.", E["n_futur2"],
     "Le 31, nous (fêter) le Nouvel An. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Tu vas prendre la route.", E["n_futur3"],
     "Samedi, tu (prendre) la route. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("B1", "句型转换", "Vous allez rentrer de vacances.", E["n_futur4"],
     "Samedi, vous (rentrer) de vacances. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.head("C　COMPRÉHENSION", 25)
e.bridge(E["bridge_read2"])
e.ex("A2", "单选", "C", E["n_comp1"],
     "Les retours difficiles, c'est... A. le 28 déc.　B. le 31 déc.　C. le samedi 2 janvier", size=21, gap=7)
e.ex("A2", "单选", "B", E["n_comp2"],
     "Les soldes commencent... A. le 2 janvier partout　B. le 6 janvier　C. le 1er janvier", size=21, gap=7)
e.ex("A2", "单选", "C", E["n_comp3"],
     "La rentrée des classes, c'est... A. le 2 janvier　B. le 6 janvier　C. le lundi 4 janvier", size=21, gap=7)
e.head("D　LES MOTS", 25)
e.match_set("A2", "词汇配对",
            ["un jour férié", "les retours", "les soldes", "le compte à rebours"],
            ["un jour sans travail", "le voyage de retour des vacances",
             "les prix baissent en magasin", "10, 9, 8... avant minuit"],
            ["a", "b", "c", "d"],
            [E["m_prime"], E["m_epidemie"], E["m_preavis"], E["m_etrennes"]],
            instr=E["instr_match"])
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vie.svg")
print("P2 saved, exercises so far:", len(REG))
