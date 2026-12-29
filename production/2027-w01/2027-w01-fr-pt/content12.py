# -*- coding: utf-8 -*-
"""W01 FR core VOL.11 — P1 + P2. Issue week Mon 4 Jan - Sun 10 Jan 2027.
Press time 28 Dec 2026."""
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
p.text(RIGHT, 92, "SEMAINE DU 4 AU 10 JANVIER 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Le Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, E["subtitle"], 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "LE JOURNAL DES APPRENANTS DE FRANÇAIS — LIRE LA VRAIE VIE, EN FRANÇAIS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "RENTRÉE, SOLDES ET GALETTE", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Lundi, on reprend les cours ; mercredi, les prix baissent.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, E["band_r1"], 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, E["band_r2"], 18, "sans", False, GOOSE, anchor="end")

p.text(975, 612, E["badge"], 16, "sans", False, GREY, anchor="middle")

hy = 610
p.text(MX, hy + 26, E["kicker"], 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Rentrée lundi, soldes mercredi", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Par la rédaction du Lucerna　Niveau de lecture : A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1812, tag="P1-headline")
f.para("Lundi 4 janvier, les cours reprennent partout en France. Mercredi 6 janvier, les soldes d'hiver ouvrent à 8 heures. Après les vacances de Noël, commencées le samedi 19 décembre, les zones A, B et C retrouvent le chemin de l'école le même matin, et la Corse aussi. Le vendredi 1er janvier était férié ; le week-end est fini, on reprend.")
f.para("Les soldes dureront cinq semaines, jusqu'au mardi 9 février inclus : un arrêté du 22 décembre les a prolongés d'une semaine, à titre exceptionnel. En Lorraine — Meurthe-et-Moselle, Meuse, Moselle et Vosges — et en Guadeloupe, les magasins ont commencé dès le samedi 2 janvier, jusqu'au vendredi 5 février. En ligne, partout, c'est le mercredi 6 janvier à 8 heures.")
f.para("Attention, les dates ont bougé : notre VOL.10 annonçait quatre semaines et un départ lorrain le lundi 4. L'arrêté du 22 décembre a ajouté une semaine, et les pages officielles mises à jour le 23 décembre donnent le samedi 2 janvier en Lorraine. Nous corrigeons : cinq semaines, et la Lorraine dès le 2.")
f.para("Le mercredi 6 janvier, c'est aussi l'Épiphanie : la galette des rois et les prix qui baissent, le même matin. Et le mercredi, au cinéma, les premiers films de l'année arrivent (page 3).")
f.para("Une semaine en quatre temps : la rentrée lundi 4, les soldes et la galette mercredi 6, les livres jeudi 7, et la Coupe de France du vendredi 8 au dimanche 10. Suite en pages 2, 3 et 4.")
f.gloss(E["g1"])
f.box(E["dates_box_title"], [
    ("lun. 4 janv. — la rentrée des classes", "serif", False, INK, 21.5, 1.4),
    ("mer. 6 janv. — soldes et Épiphanie", "serif", False, INK, 21.5, 1.4),
    ("sam. 9 janv. — Concarneau – PSG, 21 h", "serif", False, INK, 21.5, 1.4),
], pad=14)
f.head(E["head_avous"], 25)
f.ex("A2", "完成句子", "lundi 4 janvier", E["n_telethon"],
     "Les cours reprennent le ___.", size=21.5)
f.ex("A2", "完成句子", "8 heures", E["n_deficit5"],
     "Les soldes ouvrent mercredi à ___.", size=21.5)
f.ex("A2", "完成句子", "cinq", E["n_delai17"],
     "Cette année, les soldes durent ___ semaines.", size=21.5)
f.ex("B1", "完成句子", "9 février", E["n_psg32"],
     "Les soldes se terminent le mardi ___.", size=21.5)
f.ex("B1", "完成句子", "samedi 2 janvier", E["n_buts21"],
     "En Lorraine, les soldes commencent dès le ___.", size=21.5)
f.ex("B1", "完成句子", "mercredi 6 janvier", E["n_toulouse20"],
     "L'Épiphanie, c'est le ___.", size=21.5)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "CETTE SEMAINE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "JOUR PAR JOUR", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, E["agenda_sub"], 19, "sans", False, GREY)
agenda = [
    ("lun. 4", "La rentrée des classes"),
    ("mar. 5", "On compare les prix"),
    ("mer. 6", "Soldes, galette, cinéma"),
    ("jeu. 7", "Livres et jeux vidéo"),
    ("ven. 8", "Coupe : premiers matches"),
    ("sam. 9", "Concarneau – PSG à 21 h"),
    ("dim. 10", "Thaon – Marseille à 21 h 10"),
]
byy = gy + 150
for d, t in agenda:
    p.text(gx + 22, byy + 22, d, 21, "sans", True, OLIVE)
    p.text(gx + 118, byy + 22, t, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "Le mercredi 6 janvier, ce sont", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "les soldes et l'Épiphanie.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, E["agenda_note"], 19, "sans", False, GREY)

sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, E["sommaire_title"], 24, "sans", True, OLIVE)
som = [
    ("p.2", "Soldes, rentrée, prix", "A2"),
    ("p.3", "Galette, cinéma, livres", "A2→B1"),
    ("p.4", "Coupe et Champions Cup", "B1"),
    ("p.5", "Jeux et mercato", "B1"),
    ("p.6", "Budget et calendrier", "B2"),
    ("p.7", "Les mots de la rentrée", "A2→B2"),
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
p.text(gx, my + 76, "« la rentrée »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "le retour à l'école ou au travail après les vacances.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, E["mot_gloss"], 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "galeries.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Sous la coupole des Galeries Lafayette, à Paris : mercredi 6 janvier à 8 heures, les soldes d'hiver ouvrent pour cinq semaines.",
        "Joe deSousa, CC0, via Wikimedia Commons")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-budget")
f2.head(E["head_budget3"], 23)
f2.para("Lundi 4 janvier, les cours reprennent partout en France.", 21)
f2.para("Mercredi 6 janvier, les soldes ouvrent à 8 heures.", 21)
f2.para("Cinq semaines cette année, jusqu'au mardi 9 février. (page 2)", 21)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 460, fill=BOX)
p.text(bx + 22, 1914, E["head_enbref"], 24, "sans", True, OLIVE)
brefs = [
    ("GALETTE", "Mercredi 6, c'est l'Épiphanie : qui trouvera la fève ? (page 3)"),
    ("SPORT", "Du 8 au 10 : la Coupe de France et le rugby européen. (page 4)"),
    ("JEUX", "Jeudi 7, Armatus ouvre l'année des jeux. (page 5)"),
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
      "La rentrée des classes, c'est... A. dimanche 3　B. lundi 4　C. mercredi 6", size=21)
qf.ex("A2", "单选", "A", E["n_q2"],
      "Les soldes ouvrent... A. mercredi à 8 heures　B. lundi à midi　C. le 1er janvier", size=21)
qf.ex("A2", "单选", "B", E["n_q3"],
      "Cette année, les soldes durent... A. deux semaines　B. cinq semaines　C. dix semaines", size=21)
qf.ex("A2", "单选", "C", E["n_q4"],
      "Concarneau – PSG, c'est... A. lundi 4　B. mercredi 6　C. samedi 9", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-une.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 =================
CURPAGE[0] = 2
p = BSPage4()
p.band(E["band_p2"], "Le Lucerna", E["band_p2_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Soldes cinq semaines, rentrée le lundi", 32)
f.byline("Par la rédaction　Niveau de lecture : A2")
f.para("Mercredi 6 janvier à 8 heures, les soldes d'hiver ouvrent dans la plupart des départements, en magasin comme en ligne. Cette année, ils dureront cinq semaines, jusqu'au mardi 9 février inclus, et non quatre : un arrêté du 22 décembre les a prolongés, à titre exceptionnel. En Lorraine et en Guadeloupe, les magasins ont commencé dès le samedi 2 janvier, jusqu'au vendredi 5 février.")
f.para("Attention au prix barré : un prix soldé se compare au prix le plus bas des trente derniers jours. Une cliente de Nancy peut acheter en solde dans une boutique de sa ville dès le 2 janvier, mais elle doit attendre le 6 janvier à 8 heures sur le site de la même enseigne. Et le site reste en soldes jusqu'au 9 février, quatre jours après la fin dans les magasins lorrains. On compare avant d'acheter.")
f.para("Et la rentrée ? Lundi 4 janvier, les cours reprennent pour les zones A, B et C, après des vacances commencées le samedi 19 décembre. Ensuite, les zones se séparent : la zone C part en vacances d'hiver le samedi 6 février, la zone A le samedi 13, la zone B le samedi 20. Cinq semaines de cours pour la zone C, six pour la A, sept pour la B : on compte déjà.")
f.para("Et les prix du 1er janvier ? La lettre verte de 20 grammes coûte maintenant 1,67 euro, contre 1,52. En Île-de-France, le passe Navigo mensuel passe de 90,80 à 93,40 euros, et le ticket de métro, de train ou de RER à 2,60 euros. Le Smic, lui, ne bouge pas : 12,51 euros de l'heure en brut, après la hausse du 1er décembre.")
f.para("Et le mois sans alcool ? Il a commencé le vendredi 1er janvier. En décembre, 46 % des Français envisageaient le défi ; environ 12 % des buveurs le faisaient vraiment en 2024. La première semaine est la plus longue. Le bilan réel de janvier sera ajouté ici [TO-FILL 2027-02-01].")
f.para("Une rentrée le lundi, des soldes le mercredi, une galette le même jour : la première semaine de janvier commence avec des dates et des prix. Et vous, que cherchez-vous aux soldes ?")
f.para("Et Paris en janvier ? Les illuminations restent allumées les premiers jours, les vitrines des Galeries Lafayette ferment le mardi 5 janvier, et la patinoire du Grand Palais reste ouverte jusqu'au mercredi 6 janvier. Après la rentrée, il reste un soir pour patiner.")
f.gloss(E["g2"])
f.head("LA SEMAINE EN CHIFFRES", 25)
f.para("Quatre rendez-vous, une seule semaine : la rentrée lundi 4, les soldes et la galette mercredi 6, les livres jeudi 7, la Coupe vendredi 8. Puis le week-end sportif, samedi 9 et dimanche 10, en famille.", 23.5)
f.para("Cinq semaines de soldes au lieu de quatre, et la Lorraine quatre jours avant les autres : les dates officielles ont bougé le 23 décembre — page 6 explique comment lire un arrêté.", 23.5)
f.bridge(E["bridge_valise"])
f.end_report()

ix = COLX[3]
image(p, "serre-chevalier.jpg", ix, 200, CW, 300)
cy3 = caption(p, ix, 500, CW, "Serre Chevalier, dans les Alpes : les vacances sont finies, mais les zones comptent déjà les semaines avant février.",
              "Domaine public, via Wikimedia Commons")
sav = ["La rentrée du 4 janvier concerne les zones A, B et C le même jour.",
       "Les soldes : mercredi 6 janvier, à 8 heures ; le 2 en Lorraine.",
       "Cinq semaines cette année, jusqu'au mardi 9 février inclus."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 50
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LE SAVIEZ-VOUS ?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Et vous ? Racontez votre rentrée de janvier en deux phrases : un cartable, un prix barré, ou une galette ? Les meilleurs textes paraîtront dans le VOL.12 (page 7)."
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
    ("lundi 4 janvier", E["date_14"]),
    ("mardi 5 janvier", E["date_15"]),
    ("mercredi 6 janvier", E["date_16"]),
    ("jeudi 7 janvier", E["date_17"]),
    ("vendredi 8 janvier", E["date_18"]),
    ("samedi 9 janvier", E["date_19"]),
    ("dimanche 10 janvier", E["date_20"]),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 330, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 34
p.para(lx, ly + 24, "Exemples : Le lundi 4 janvier, les cours reprennent.　Mercredi 6 janvier, les soldes ouvrent à 8 heures.　Samedi 9 janvier, Concarneau reçoit le PSG.", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

ey = dy + 356
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, E["head_p2ex"], 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, E["p2ex_sub"], 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　QUELLE DATE ?", 25)
e.bridge(E["bridge_dates"])
e.ex("A2", "完成句子", "lundi", E["n_mardi15"],
     "La rentrée, c'est ___ 4 janvier.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "mercredi", E["n_jeudi17"],
     "Les soldes ouvrent ___ 6 janvier, à 8 heures.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "jeudi", E["n_vendredi18"],
     "Les livres de la rentrée arrivent ___ 7 janvier.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "samedi", E["n_samedi19"],
     "Concarneau – PSG, c'est ___ 9 janvier, à 21 heures.", instr=E["instr_fill"], size=22, gap=7)
e.head("B　LE FUTUR PROCHE", 25)
e.bridge(E["bridge_smic"])
e.ex("A2", "句型转换", "Le magasin va ouvrir.", E["n_futur1"],
     "Mercredi, le magasin (ouvrir). → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Nous allons reprendre les cours.", E["n_futur2"],
     "Lundi, nous (reprendre) les cours. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Tu vas comparer les prix.", E["n_futur3"],
     "Mardi, tu (comparer) les prix. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("B1", "句型转换", "Vous allez chercher une galette.", E["n_futur4"],
     "Mercredi, vous (chercher) une galette. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.head("C　COMPRÉHENSION", 25)
e.bridge(E["bridge_read2"])
e.ex("A2", "单选", "C", E["n_comp1"],
     "Les soldes se terminent... A. le 2 février　B. le 5 février　C. le mardi 9 février", size=21, gap=7)
e.ex("A2", "单选", "B", E["n_comp2"],
     "Les soldes commencent... A. le 2 janvier partout　B. le 6 janvier　C. le 4 janvier", size=21, gap=7)
e.ex("A2", "单选", "C", E["n_comp3"],
     "La rentrée des classes, c'est... A. le 2 janvier　B. le 6 janvier　C. le lundi 4 janvier", size=21, gap=7)
e.head("D　LES MOTS", 25)
e.match_set("A2", "词汇配对",
            ["la rentrée", "les soldes", "un prix barré", "une zone"],
            ["le retour à l'école après les vacances", "les prix baissent en magasin",
             "l'ancien prix, rayé sur l'étiquette", "un groupe d'académies, A, B ou C"],
            ["a", "b", "c", "d"],
            [E["m_prime"], E["m_epidemie"], E["m_preavis"], E["m_etrennes"]],
            instr=E["instr_match"])
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vie.svg")
print("P2 saved, exercises so far:", len(REG))
