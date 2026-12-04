# -*- coding: utf-8 -*-
"""W50 FR core VOL.7 — P1 + P2. Issue week Mon 7 Dec – Sun 13 Dec 2026.
French core text is frozen here; every reader-language string comes
from expl.py (E). Press time: 30 Nov 2026 — events of 4-13 Dec are
stated as planned ("prévu") with TO-FILL slots for VOL.8 (Téléthon
total, J13 results, Miss France result, Senate vote 9 Dec). Facts now
known and filled: CMP failure 26 Nov, Ligue 1 J12 results 27-29 Nov."""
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
p.text(RIGHT, 92, "SEMAINE DU 7 DÉCEMBRE AU 13 DÉCEMBRE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Le Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, E["subtitle"], 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "LE JOURNAL DES APPRENANTS DE FRANÇAIS — LIRE LA VRAIE VIE, EN FRANÇAIS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "LES BLEUS CHAMPIONS", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Dimanche 29 novembre, à Twickenham : 40-34 contre l'Afrique du Sud.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, E["band_r1"], 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, E["band_r2"], 18, "sans", False, GOOSE, anchor="end")

p.text(975, 612, E["badge"], 16, "sans", False, GREY, anchor="middle")

hy = 610
p.text(MX, hy + 26, E["kicker"], 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "À treize contre quinze, les Bleus arrachent le titre", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Par la rédaction du Lucerna　Niveau de lecture : A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1812, tag="P1-headline")
f.para("Dimanche 29 novembre, à Twickenham, le XV de France a gagné le premier Championnat des nations : 40-34 contre l'Afrique du Sud. Menés 33-34 à la 79e minute, réduits à treize contre quinze, les Bleus ont marqué l'essai du titre après la sirène, par Théo Attissogbe. Quatre essais partout : le pied a fait la différence, quatre pénalités contre deux.")
f.para("C'est le premier titre mondial de l'histoire du rugby français. Le sélectionneur, Fabien Galthié, l'a dit : ce titre, c'est toute une équipe qui l'a arraché. La France passe en tête du classement mondial. Prochain match : France – pays de Galles, le 6 février 2027.")
f.para("En football, 33 buts en neuf matches, en 12e journée. À Angers, Abdallah Sima a marqué les cinq buts de Lens (5-2) ; à Nice, Wahi a marqué trois buts (4-1 contre Troyes). Au classement, le PSG a 29 points, le Paris FC 23, Marseille 21 et Brest 21.")
f.para("Au Sénat, le budget de la Sécu pour 2027 n'a pas trouvé de texte commun : jeudi 26 novembre, la commission mixte paritaire — sept députés, sept sénateurs — n'a pas pu s'entendre. Le texte repart à l'Assemblée lundi 7 décembre. La suite, page 6.")
f.para("Et samedi 12 décembre, la France choisira sa Miss : 31 candidates, au Futuroscope, sur TF1 à 21 h 10. Une semaine en quatre temps : gagner, voter, s'illuminer, choisir. Suite en pages 3 et 4.")
f.gloss(E["g1"])
f.box(E["dates_box_title"], [
    ("dim. 29 nov. — les Bleus, 40-34", "serif", False, INK, 21.5, 1.4),
    ("lun. 7 déc. — la Sécu à l'Assemblée", "serif", False, INK, 21.5, 1.4),
    ("sam. 12 déc. — Miss France et derby", "serif", False, INK, 21.5, 1.4),
], pad=14)
f.head(E["head_avous"], 25)
f.ex("A2", "完成句子", "40", E["n_rugby40"],
     "La France a gagné ___-34 contre l'Afrique du Sud.", size=21.5)
f.ex("A2", "完成句子", "Attissogbe", E["n_attissogbe"],
     "L'essai du titre, c'est Théo ___.", size=21.5)
f.ex("A2", "完成句子", "treize", E["n_treize"],
     "Les Bleus ont fini à ___ contre quinze.", size=21.5)
f.ex("B1", "完成句子", "26", E["n_cmp26"],
     "La commission mixte paritaire a échoué le ___ novembre.", size=21.5)
f.ex("B1", "完成句子", "201", E["n_senat201"],
     "Le Sénat avait adopté le texte par ___ voix contre 124.", size=21.5)
f.ex("B1", "完成句子", "33", E["n_ligue33"],
     "La 12e journée de Ligue 1 : ___ buts en neuf matches.", size=21.5)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "CETTE SEMAINE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "JOUR PAR JOUR", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, E["agenda_sub"], 19, "sans", False, GREY)
agenda = [
    ("lun. 7", "Sécu : nouvelle lecture"),
    ("mar. 8", "Lumières : les lumignons"),
    ("mer. 9", "Sénat : vote du budget"),
    ("jeu. 10", "Noël : les marchés"),
    ("ven. 11", "Star Academy, Auxerre-Toulouse"),
    ("sam. 12", "Miss France, PSG – Paris FC"),
    ("dim. 13", "Lyon – Marseille"),
]
byy = gy + 150
for d, t in agenda:
    p.text(gx + 22, byy + 22, d, 21, "sans", True, OLIVE)
    p.text(gx + 118, byy + 22, t, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "La commission mixte paritaire", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "a échoué jeudi 26 novembre.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, E["agenda_note"], 19, "sans", False, GREY)

sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, E["sommaire_title"], 24, "sans", True, OLIVE)
som = [
    ("p.2", "Smic, trains et Noël", "A2"),
    ("p.3", "Lyon s'illumine", "A2→B1"),
    ("p.4", "40-34 : les Bleus champions", "B1"),
    ("p.5", "Star Academy et écrans", "B1"),
    ("p.6", "Après l'échec de la CMP", "B2"),
    ("p.7", "Les mots nouveaux", "A2→B2"),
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
p.text(gx, my + 76, "« arracher »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "verbe : gagner de justesse, au dernier moment.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, E["mot_gloss"], 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "rugby-xv-1920.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Le XV de France en 1920 : 106 ans de rugby avant le premier titre du Championnat des nations.",
        "Le Miroir des Sports, 1920, domaine public")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-budget")
f2.head(E["head_budget3"], 23)
f2.para("Mercredi 18 novembre, le Sénat a adopté le budget de la Sécu en première lecture : 201 voix contre 124, et 15 abstentions. Le texte a beaucoup changé depuis le vote de l'Assemblée.", 21)
f2.para("La suite ? Jeudi 26 novembre, la commission mixte paritaire n'a pas trouvé de texte commun. Le texte repart à l'Assemblée, lundi 7 décembre. (page 6)", 21)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 460, fill=BOX)
p.text(bx + 22, 1914, E["head_enbref"], 24, "sans", True, OLIVE)
brefs = [
    ("RUGBY", "Twickenham : la France bat l'Afrique du Sud 40-34. Premier titre. (page 4)"),
    ("BUDGET", "Sécu 2027 : la CMP échoue. Retour à l'Assemblée, lundi 7. (page 6)"),
    ("LIGUE 1", "33 buts en 12e journée. Sima marque cinq fois pour Lens. (page 4)"),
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
      "La France a battu... A. l'Angleterre　B. l'Afrique du Sud　C. le pays de Galles", size=21)
qf.ex("A2", "单选", "B", E["n_q2"],
      "La CMP, le 26 novembre... A. a réussi　B. a échoué　C. n'a pas siégé", size=21)
qf.ex("A2", "单选", "C", E["n_q3"],
      "Sima a marqué... A. 2 buts　B. 3 buts　C. 5 buts", size=21)
qf.ex("A2", "单选", "B", E["n_q4"],
      "La 13e journée, c'est... A. 27–29 nov.　B. 4–6 déc.　C. 11–13 déc.", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-une.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 =================
CURPAGE[0] = 2
p = BSPage4()
p.band(E["band_p2"], "Le Lucerna", E["band_p2_sub"])

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Décembre : le Smic, les trains, Noël", 32)
f.byline("Par la rédaction　Niveau de lecture : A2")
f.para("Mardi 1er décembre, le Smic a augmenté : 1,6 % de plus, et le salaire minimum net passe 1 500 euros. Précisément : 1 501,94 euros net par mois, contre 1 477,93 euros avant — soit 24,01 euros de plus par mois. Le Smic horaire brut passe de 12,31 à 12,51 euros. C'est la troisième hausse de l'année, +5,3 % sur 2026. L'annonce avait été faite le 9 novembre, après la conférence sociale. Les syndicats demandaient 100 à 200 euros de plus : ils ne sont pas satisfaits.")
f.para("Et les trains de Noël ? Au 25 novembre, aucune grève nationale n'est annoncée pour Noël. Attention : un préavis n'est pas une grève. Le préavis de la CGT court du 8 octobre au 15 décembre : il autorise une grève, il ne la fixe pas. Mardi 1er décembre, une journée d'action a lieu dans la fonction publique — mais la SNCF n'a pas appelé à la grève ce jour-là. Pour une grève le vendredi 18 décembre, premiers départs des vacances, un préavis devrait arriver au plus tard samedi 12 décembre. Les billets sont en vente depuis le 30 septembre. Les vacances scolaires, elles, vont du samedi 19 décembre au lundi 4 janvier.")
f.para("Noël n'est pas joyeux pour tout le monde : chaque décembre, les recherches « seul à Noël » explosent. Une étude de novembre 2026, sur quatre ans de recherches Google en France, le montre : le mot « natalophobie » — la peur de Noël — bondit de 3 200 % en décembre 2025 (3 600 recherches, contre 110 par mois le reste de l'année). Les 67 formulations autour de la solitude à Noël passent d'environ 350 à environ 12 300 recherches (+3 400 %). La montée commence dès novembre (+340 %). En parallèle, les marchés de Noël sont ouverts : à Strasbourg, depuis le 27 novembre, jusqu'au 24 décembre. Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.")
f.para("Acheter, voyager, fêter : décembre commence avec des chiffres et des mots nouveaux. Un salaire qui monte, un train à vérifier, une fête à préparer — et une question à se poser : Noël, pour qui ?")
f.para("Vendredi 4 décembre, le Téléthon commence : deux jours de dons, les 4 et 5 décembre, pour la recherche sur les maladies rares. Le parrain, c'est le chanteur Patrick Fiori ; l'ambassadeur, c'est Gabin. Pour donner, on appelle le 36 37. Le total sera dans le VOL.8.")
f.para("Et les marchés de Noël ? À Strasbourg, les plus célèbres, ils sont ouverts depuis le 27 novembre, tous les jours, de 11 h 30 à 21 heures, jusqu'au 24 décembre. On y achète des décorations, du vin chaud, des bredeles — les petits gâteaux d'Alsace. Partout en France, les marchés ouvrent leurs chalets : une promenade, un chocolat chaud, et Noël commence.")
f.gloss(E["g2"])
f.head("LA SEMAINE EN CHIFFRES", 25)
f.para("Quatre rendez-vous, une seule semaine : la Sécu lundi, les lumignons mardi, le cinéma mercredi, Miss France samedi. Le samedi 12 décembre, deux fêtes en un seul jour : Miss France et le derby PSG – Paris FC — une virgule avant Noël.", 23.5)
f.para("Depuis 1987, le Téléthon mobilise la France. Cette année, c'est la 40e édition : deux jours de dons, les 4 et 5 décembre, et un numéro à retenir, le 36 37. Le total sera dans le VOL.8.", 23.5)
f.bridge(E["bridge_valise"])
f.end_report()

ix = COLX[3]
image(p, "bruegel-hiver.jpg", ix, 200, CW, 300)
cy3 = caption(p, ix, 500, CW, "Bruegel, Chasseurs dans la neige (1565) : l'hiver, la neige — et Noël qui approche.",
              "Pieter Bruegel l'Ancien (1525-1569), domaine public")
sav = ["Le Smic augmente trois fois en 2026 : +5,3 % sur l'année.",
       "Un préavis de grève n'est pas une grève : il autorise, il ne décide pas.",
       "Strasbourg : le marché de Noël est ouvert jusqu'au 24 décembre."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 50
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LE SAVIEZ-VOUS ?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Et vous ? Racontez votre samedi 12 décembre en deux phrases : des lumières, un match, ou une émission de télévision ? Les meilleurs textes paraîtront dans le VOL.8 (page 7)."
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
    ("lundi 7 décembre", E["date_7"]),
    ("mardi 8 décembre", E["date_8"]),
    ("mercredi 9 décembre", E["date_9"]),
    ("jeudi 10 décembre", E["date_10"]),
    ("vendredi 11 décembre", E["date_11"]),
    ("samedi 12 décembre", E["date_12"]),
    ("dimanche 13 décembre", E["date_13"]),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 330, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 34
p.para(lx, ly + 24, "Exemples : Le lundi 7 décembre, la Sécu revient à l'Assemblée.　Mardi 8 décembre, on met des lumignons aux fenêtres.　Samedi 12 décembre, c'est Miss France.", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

ey = dy + 356
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, E["head_p2ex"], 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, E["p2ex_sub"], 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　QUELLE DATE ?", 25)
e.bridge(E["bridge_dates"])
e.ex("A2", "完成句子", "lundi", E["n_lundi7"],
     "La Sécu revient à l'Assemblée ___ 7 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "mardi", E["n_mardi8"],
     "Les lumignons, c'est ___ 8 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "mercredi", E["n_mercredi9"],
     "Le Sénat vote sur le budget ___ 9 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.ex("A2", "完成句子", "dimanche", E["n_dimanche13"],
     "Lyon – Marseille, c'est ___ 13 décembre.", instr=E["instr_fill"], size=22, gap=7)
e.head("B　LE FUTUR PROCHE", 25)
e.bridge(E["bridge_smic"])
e.ex("A2", "句型转换", "Le Smic va augmenter.", E["n_futur1"],
     "En décembre, le Smic (augmenter). → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Nous allons fêter Noël.", E["n_futur2"],
     "À Noël, nous (fêter). → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("A2", "句型转换", "Tu vas prendre le train.", E["n_futur3"],
     "Pour Noël, tu (prendre) le train. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.ex("B1", "句型转换", "Vous allez visiter Lyon.", E["n_futur4"],
     "Samedi, vous (visiter) Lyon. → ___", instr=E["instr_rewrite"], size=21, gap=7)
e.head("C　COMPRÉHENSION", 25)
e.bridge(E["bridge_read2"])
e.ex("A2", "单选", "B", E["n_comp1"],
     "Le Smic net, c'est... A. 1 477,93 €　B. 1 501,94 €　C. 1 600 €", size=21, gap=7)
e.ex("A2", "单选", "A", E["n_comp2"],
     "Pour Noël, une grève SNCF... A. n'est pas annoncée　B. est annoncée　C. a eu lieu", size=21, gap=7)
e.ex("A2", "单选", "C", E["n_comp3"],
     "Les recherches « natalophobie »... A. baissent　B. restent stables　C. explosent en décembre", size=21, gap=7)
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
