# -*- coding: utf-8 -*-
"""W48 FR core VOL.5 — P1 + P2. Issue week Mon 23 – Sun 29 Nov 2026.
French core text is frozen here; every reader-language string comes
from expl.py (E). Press time: 16 Nov 2026 — results not yet produced
(Senate vote 18 Nov, Turin semis/final 21/22 Nov, Ligue 1 J11 20-22 Nov,
Nations League draw 20 Nov) are stated as planned ("prévu")."""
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
p.text(RIGHT, 92, "SEMAINE DU 23 AU 29 NOVEMBRE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Le Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, E["subtitle"], 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "LE JOURNAL DES APPRENANTS DE FRANÇAIS — LIRE LA VRAIE VIE, EN FRANÇAIS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "LES BLEUS EN QUARTS, TURIN ATTEND SON ROI", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Dimanche, la finale de Turin. Vendredi, le Black Friday.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, E["band_r1"], 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, E["band_r2"], 18, "sans", False, GOOSE, anchor="end")

p.text(975, 612, E["badge"], 16, "sans", False, GREY, anchor="middle")

hy = 610
p.text(MX, hy + 26, E["kicker"], 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Les Bleus en quarts : Turin attend son roi", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Par la rédaction du Lucerna　Niveau de lecture : A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1812, tag="P1-headline")
f.para("Dimanche 15 novembre, à Bordeaux, la France a battu la Turquie 2-1 : un but contre son camp de Topçu à la 49e minute, puis le premier but en Bleu de Kroupi, à la 80e. Trois jours plus tôt, l'Italie avait gagné 3-1 à Milan. Mais les Bleus terminent premiers de leur groupe, avec 13 points, et ils sont qualifiés pour les quarts de finale.")
f.para("Vendredi 20 novembre, à Nyon, le tirage au sort dira qui les Bleus affronteront en mars 2027. Premiers du groupe, les Français seront têtes de série. En attendant, la Ligue 1 reprend : la 11e journée se joue du 20 au 22 novembre, avec Nice – Paris-SG samedi et Marseille – Le Mans dimanche.")
f.para("À Turin, les Nitto ATP Finals ont commencé dimanche 15 novembre. Alexander Zverev, le n° 1 mondial, a gagné 6-4, 6-4 contre Rafael Jodar ; Ben Shelton a battu le Français Arthur Fils 6-2, 3-6, 6-3. Carlos Alcaraz entre en lice lundi 16 contre Frances Tiafoe. Les demi-finales, samedi 21 ; la finale, dimanche 22.")
f.para("Et vendredi 27 novembre, c'est le Black Friday : la Black Week commence lundi 23 novembre, jusqu'au Cyber Monday, lundi 30. Le même jour, Strasbourg ouvre son marché de Noël — le plus ancien de France, depuis 1570. Dimanche 29, c'est le premier dimanche de l'Avent.")
f.para("Une semaine en quatre temps : le foot, le tennis, les promos, Noël. Suite en pages 4 et 5.")
f.gloss(E["g1"])
f.box(E["dates_box_title"], [
    ("ven. 20 nov. — tirage des quarts", "serif", False, INK, 21.5, 1.4),
    ("dim. 22 nov. — finale de Turin", "serif", False, INK, 21.5, 1.4),
    ("ven. 27 nov. — Black Friday", "serif", False, INK, 21.5, 1.4),
])
f.head(E["head_avous"], 25)
f.ex("A2", "完成句子", "battu", E["n_senat9"],
     "Dimanche 15 novembre, la France a ___ la Turquie 2-1.", size=21.5)
f.ex("A2", "完成句子", "vendredi", E["n_vendredi20"],
     "C'est ___ que le tirage a lieu, le 20 novembre.", size=21.5)
f.ex("A2", "完成句子", "22", E["n_dieppe"],
     "La finale de Turin a lieu dimanche ___ novembre.", size=21.5)
f.ex("B1", "完成句子", "première", E["n_115"],
     "C'est la ___ place du groupe pour la France.", size=21.5)
f.ex("B1", "完成句子", "mercredi", E["n_flamme"],
     "Le Sénat vote ___ 18 novembre.", size=21.5)
f.ex("B1", "完成句子", "27", E["n_26nov"],
     "Le marché de Noël de Strasbourg ouvre vendredi ___ novembre.", size=21.5)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "CETTE SEMAINE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "JOUR PAR JOUR", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, E["agenda_sub"], 19, "sans", False, GREY)
agenda = [
    ("lun. 23", "Black Week : les promos"),
    ("mar. 24", "Black Week : suite"),
    ("mer. 25", "Cinéma : 21 sorties"),
    ("jeu. 26", "Thanksgiving aux États-Unis"),
    ("ven. 27", "Strasbourg ouvre, Black Friday"),
    ("sam. 28", "Marchés de Noël"),
    ("dim. 29", "Avent : 1er dimanche"),
]
byy = gy + 150
for d, t in agenda:
    p.text(gx + 22, byy + 22, d, 21, "sans", True, OLIVE)
    p.text(gx + 118, byy + 22, t, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "Le tirage des quarts de finale", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "aura lieu vendredi 20 novembre.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, E["agenda_note"], 19, "sans", False, GREY)

sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, E["sommaire_title"], 24, "sans", True, OLIVE)
som = [
    ("p.2", "La semaine en quatre temps", "A2"),
    ("p.3", "Capitale de Noël", "A2→B1"),
    ("p.4", "Les Bleus et Turin", "B1"),
    ("p.5", "Black Friday et cinéma", "B1"),
    ("p.6", "Le Sénat vote", "B2"),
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
p.text(gx, my + 76, "« brader »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "vendre à bas prix : au Black Friday, on brade les manteaux, les baskets, les écrans.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, E["mot_gloss"], 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "atget-paris.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Paris, un matin de novembre : la ville vote, joue au foot, et prépare Noël.",
        "Eugène Atget (1857-1927), photographie, domaine public")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-budget")
f2.head(E["head_budget3"], 25)
f2.para("Mercredi 18 novembre, le Sénat vote sur le budget de la Sécu : les débats en séance ont duré du 9 au 17 novembre. La première partie, celle des recettes, a été adoptée le 13 novembre.", 21)
f2.para("Après le vote, le texte repartira vers l'Assemblée : c'est la navette parlementaire. Le délai de cinquante jours se termine jeudi 26 novembre.", 21)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 460, fill=BOX)
p.text(bx + 22, 1914, E["head_enbref"], 24, "sans", True, OLIVE)
brefs = [
    ("BLEUS", "France – Turquie 2-1 : premiers du groupe A1. Tirage le 20, à Nyon. (page 4)"),
    ("TURIN", "Zverev et Shelton ont gagné. Demies le 21, finale le 22. (page 4)"),
    ("BLACK FRIDAY", "Black Week dès lundi 23. Gare aux faux prix barrés ! (page 5)"),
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
qf.ex("A2", "单选", "A", E["n_q1"],
      "La France a battu la Turquie... A. 2–1　B. 3–1　C. 1–0", size=21)
qf.ex("A2", "单选", "B", E["n_q2"],
      "Le tirage des quarts, c'est... A. lundi 16　B. vendredi 20　C. dimanche 22", size=21)
qf.ex("A2", "单选", "B", E["n_q3"],
      "Le Black Friday, c'est... A. jeudi 26　B. vendredi 27　C. samedi 28", size=21)
qf.ex("A2", "单选", "B", E["n_q4"],
      "La finale de Turin, c'est... A. samedi 21　B. dimanche 22　C. lundi 23", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-une.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 =================
CURPAGE[0] = 2
p = BSPage4()
p.band(E["band_p2"], "Le Lucerna", E["band_p2_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Lundi 23 novembre : une semaine en quatre temps", 32)
f.byline("Par la rédaction　Niveau de lecture : A2")
f.para("Lundi 23 novembre, la Black Week commence : en magasin et sur Internet, les promotions s'ouvrent partout en France. Une semaine de prix barrés, de listes de cadeaux, de comparaisons — et de patience : le vrai jour, c'est vendredi.")
f.para("Mercredi 25 novembre, le cinéma sort vingt et un nouveaux films : c'est le mercredi des sorties en France. Le plus attendu pour les familles, c'est « Billie, à la croisée des mondes », le nouveau Disney, un film d'animation de 1 heure 49. Un mercredi pour rire, rêver, et choisir sa séance du soir.")
f.para("Jeudi 26 novembre, aux États-Unis, c'est Thanksgiving, le quatrième jeudi de novembre : en famille, on partage un grand repas, et on dit merci pour l'année. C'est de là que vient le Black Friday : le lendemain, les magasins ouvrent tôt, et les chasseurs de bonnes affaires font la queue devant les portes.")
f.para("Vendredi 27 novembre, Strasbourg ouvre son marché de Noël, à 14 heures : le plus ancien de France, depuis 1570. Dans les chalets de la place Broglie, on vend des bredeles, des décorations, du vin chaud. Le même jour, c'est le Black Friday : le jour des grandes remises, en magasin et en ligne. Mais attention aux faux prix barrés : en France, le prix barré doit être le prix le plus bas des trente derniers jours. On compare, on vérifie, puis on achète — ou pas.")
f.para("Samedi 28 novembre, c'est le week-end des marchés de Noël : partout en France, les chalets s'ouvrent, les lumières s'allument, on boit un vin chaud. À Strasbourg, le marché est ouvert de 11 h 30 à 21 heures, tous les jours, jusqu'au 24 décembre.")
f.para("Et dimanche 29 novembre, la semaine se termine en beauté : c'est le premier dimanche de l'Avent, quatre semaines avant Noël. Le même jour, la Semaine européenne de la réduction des déchets se termine : jusqu'au 29 novembre, on a réparé, échangé, acheté d'occasion. Une semaine en quatre temps : acheter, sortir, illuminer, préparer.")
f.para("Que lire quand la semaine est en quatre temps ? Le journal, d'abord : une qualification, une finale, une promotion, un marché — quatre histoires, trois mots nouveaux par jour. Regarder, comparer, fêter : la semaine se lit comme une phrase en quatre temps.")
f.gloss(E["g2"])
f.head("LA SEMAINE EN CHIFFRES", 25)
f.para("Quatre rendez-vous, une seule semaine : la Black Week lundi, le cinéma mercredi, Thanksgiving jeudi, le marché et le Black Friday vendredi. Le vendredi 27 novembre, deux fêtes en un seul jour : le marché ouvre à 14 heures, et les prix baissent — une virgule avant Noël.", 23.5)
f.para("Depuis 1570, Strasbourg est la capitale de Noël. Cette année, le marché ouvre le 27 novembre et ferme le 24 décembre — vingt-huit jours de lumières, de bredeles et de vin chaud.", 23.5)
f.bridge(E["bridge_valise"])
f.end_report()

ix = COLX[3]
image(p, "bruegel-hiver.jpg", ix, 200, CW, 300)
cy3 = caption(p, ix, 500, CW, "L'hiver de Bruegel : les chasseurs rentrent, la neige couvre les toits — novembre, en Flandre, en 1565.",
              "Pieter Bruegel l'Ancien (1526-1569), Les Chasseurs dans la neige, domaine public")
sav = ["Le Black Friday tombe le lendemain de Thanksgiving, le quatrième jeudi de novembre.",
       "Le marché de Strasbourg existe depuis 1570 : le plus ancien de France.",
       "Le Cyber Monday, c'est le lundi 30 novembre, en ligne."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 50
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LE SAVIEZ-VOUS ?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Et vous ? Racontez votre dimanche 29 novembre en deux phrases : un marché, un film, ou une promenade ? Les meilleurs textes paraîtront dans le VOL.6 (page 7)."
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
    ("lundi 23 novembre", E["date_23"]),
    ("mardi 24 novembre", E["date_24"]),
    ("mercredi 25 novembre", E["date_25"]),
    ("jeudi 26 novembre", E["date_26"]),
    ("vendredi 27 novembre", E["date_27"]),
    ("samedi 28 novembre", E["date_28"]),
    ("dimanche 29 novembre", E["date_29"]),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 330, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 34
p.para(lx, ly + 24, "Exemples : Le mercredi 25 novembre, le cinéma sort 21 films.　Vendredi 27 novembre, Strasbourg ouvre son marché.　Dimanche 29 novembre, c'est l'Avent.", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

ey = dy + 356
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, E["head_p2ex"], 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, E["p2ex_sub"], 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　QUELLE DATE ?", 25)
e.bridge(E["bridge_dates"])
e.ex("A2", "完成句子", "vendredi", E["n_jeudi12"],
     "Le marché ouvre ___ 27 novembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "lundi", E["n_lundi9"],
     "La semaine commence ___ 23 novembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "vendredi", E["n_mercredi11"],
     "Le Black Friday a lieu ___ 27 novembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "dimanche", E["n_dimanche15"],
     "L'Avent commence ___ 29 novembre.", instr=E["instr_fill"], size=22, gap=7)
e.head("B　LE FUTUR PROCHE", 25)
e.bridge(E["bridge_futur"])
e.ex("A2", "句型转换", "Les magasins vont brader.", E["n_futur1"],
     "Vendredi, les magasins (brader). → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Nous allons visiter Strasbourg.", E["n_futur2"],
     "Jeudi, nous (visiter) Strasbourg. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Tu vas acheter un cadeau vendredi.", E["n_futur3"],
     "Tu (acheter) un cadeau vendredi. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("B1", "句型转换", "Vous allez préparer Noël.", E["n_futur4"],
     "Dimanche, vous (préparer) Noël. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.head("C　COMPRÉHENSION", 25)
e.bridge(E["bridge_read2"])
e.ex("A2", "单选", "B", E["n_comp1"],
     "Les films sortent le... A. 23　B. 25　C. 27 nov.", size=21, gap=7)
e.ex("A2", "单选", "C", E["n_comp2"],
     "La Semaine des déchets finit le... A. 21　B. 27　C. 29 nov.", size=21, gap=7)
e.ex("A2", "单选", "A", E["n_comp3"],
     "L'Avent commence... A. dim. 29　B. sam. 28　C. lun. 30", size=21, gap=7)
e.head("D　LES MOTS", 25)
e.match_set("A2", "词汇配对",
            ["une remise", "un marché de Noël", "un chalet", "l'Avent"],
            ["une réduction de prix", "les chalets de Noël",
             "une maison en bois", "quatre semaines avant Noël"],
            ["a", "b", "c", "d"],
            [E["m_remise"], E["m_marche"], E["m_chalet"], E["m_avent"]],
            instr=E["instr_match"])
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vie.svg")
print("P2 saved, exercises so far:", len(REG))
