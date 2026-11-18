# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · FRONT PAGE (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 5　FÜNFTE AUSGABE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WÖCHENTLICH AUF DEUTSCH　CHAQUE SEMAINE　L'ALLEMAND DES ALLEMANDS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WOCHE VOM 23. BIS 29. NOVEMBER 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Die Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "HEBDO ALLEMAND　VOL.5　PREMIER AVENT　MARCHÉS DE NOËL EN PLEINE SAISON", 36, "serif", True, OLIVE, anchor="middle", spacing=0.5)
p.text(975, 372, "TEXTE EN ALLEMAND · EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR LES LECTEURS FRANCOPHONES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# advent band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "DER ERSTE ADVENT KOMMT — MÄRKTE VOLL!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Montag bis Sonntag: Nationalelf-Endspiel, Haushalt, Weihnachtsmärkte — alles in einer Woche", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "PREMIER AVENT · SOIRÉE EURO", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Voir page 4", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "DIE TOPMELDUNG　À la une", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Erster Advent am Sonntag — die Märkte sind voll", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Von der Lucerna-Redaktion　Leseniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Am Sonntag, dem 29. November, ist der erste Advent: Die erste Kerze brennt auf dem Adventskranz, und am Dienstag, dem 1. Dezember, öffnet sich das erste Türchen des Adventskalenders. Die Weihnachtsmärkte sind jetzt überall geöffnet — in Köln, Dresden und Nürnberg.")
f.para("Doch zuerst der Fußball: Am Freitag, dem 13. November, gewann Deutschland in Belgrad gegen Serbien mit 3:1 — Babic (Eigentor), Wirtz und Gruda trafen. Am Montagabend (20.45 Uhr) spielt die Nationalelf in Berlin gegen die Niederlande: Ein Sieg reicht sicher zum Viertelfinale. Die Niederlande führen mit 11 Punkten — Deutschland hat 8.")
f.para("Am Freitag, dem 20. November, kehrt die Bundesliga zurück: Bayern spielt in München gegen Köln (20.30 Uhr). Die Bayern führen die Tabelle an. Am Samstag, dem 28. November, spielt Bayern in Hamburg, am Sonntag, dem 29. November, heißt das Topspiel Dortmund gegen Leverkusen (19.30 Uhr).")
f.para("Auch in Europa wird gespielt: Am Dienstag, dem 24. November, spielen Arsenal gegen Dortmund und Leipzig gegen Lens; am Mittwoch Inter gegen Stuttgart und Lille gegen Bayern — alle um 21 Uhr. Am Donnerstag spielen Leverkusen, Hoffenheim und Freiburg.")
f.para("Und der Haushalt? Der Bundestag stimmt am Freitag, dem 27. November, über den Bundeshaushalt 2027 ab: 560,9 Milliarden Euro. Offen ist noch die Stromsteuer.")
f.bridge("Notes — der Adventskranz = couronne de l'Avent · die Kerze = bougie · das Viertelfinale = quart de finale · der Bundeshaushalt = budget fédéral · die Stromsteuer = taxe sur l'électricité.")
f.box("DIE WOCHE IN ZAHLEN　En chiffres", [
    ("3:1 — So gewann Deutschland in Belgrad gegen Serbien (l'Allemagne gagne 3-1 à Belgrade)", "serif", False, INK, 20.5, 1.35),
    ("8 — Punkte hat Deutschland in der Nations League (l'Allemagne a 8 points en Ligue des nations)", "serif", False, INK, 20.5, 1.35),
    ("592 — Die 592. Ausgabe des Striezelmarkts in Dresden (592e marché de Dresde)", "serif", False, INK, 20.5, 1.35),
], tsize=21)
f.head("JETZT ÜBEN　Exercez-vous", 25)
f.ex("A2", "à compléter", "Advent", "Premier Avent : 29 nov.",
     "Am Sonntag ist der erste ___.", size=22, gap=6)
f.ex("A2", "à compléter", "Serbien", "L'Allemagne bat la Serbie 3-1",
     "Deutschland siegte in Belgrad gegen ___.", size=22, gap=6)
f.ex("A2", "à compléter", "die Niederlande", "Pays-Bas lundi",
     "Am Montag spielt Deutschland gegen ___.", size=22, gap=6)
f.ex("A2", "à compléter", "592.", "Marché de Dresde : 592e édition",
     "Der Striezelmarkt feiert die ___ Ausgabe.", size=22, gap=6)
f.ex("B1", "à compléter", "Bundeshaushalt", "Vote du budget : 27 nov.",
     "Der Bundestag stimmt über den ___ ab.", size=22, gap=6)
f.ex("B1", "à compléter", "Türchen", "Première petite porte : 1er décembre",
     "Am 1. Dezember öffnet sich das erste ___.", size=22, gap=6)
f.end_report()

# ---- questions of the week (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "FRAGEN", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "DER WOCHE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Les grandes questions　Die Fragen der Woche", 18, "sans", False, GREY)  # W48 fr: @19pt 405.3px ran past the box; @18pt fits (W47 fr precedent)
gt = [
    ("„Deutschland im Viertelfinale?“", 250),
    ("„Bayern in Hamburg?“", 226),
    ("„Erster Advent — Kerzen an?“", 196),
    ("„Striezelmarkt schon offen?“", 158),
    ("„Haushalt — Stromsteuer?“", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "Die fünf Fragen, über die Deutschland", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in dieser Woche spricht.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "Les cinq questions de la semaine.", 19, "sans", False, GREY)

# ---- sommaire (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DIESER AUSGABE　Sommaire", 22, "sans", True, OLIVE)  # W48 fr: @24pt 407.5px ran past the box; @22pt fits 400.5 (W47 fr D5 precedent)
som = [
    ("S.2", "Erster Advent & Alltag", "A2"),
    ("S.3", "Märkte in vollem Gang", "A2→B1"),
    ("S.4", "Ergebnisse & Europapokal", "B1"),
    ("S.5", "Adventskalender & Nikolaus", "B1"),
    ("S.6", "Haushalt 2027 & Stromsteuer", "B2"),
    ("S.7", "Sätze der Woche", "A2→B2"),
    ("S.8", "Übungen & Lösungen", "alle"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- word of the week (col 3) ----
my = 1652
p.text(gx, my + 24, "DAS WORT DER WOCHE", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« der Adventskranz »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "Ein Kranz mit vier Kerzen — jeden Sonntag eine Kerze mehr.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Couronne de l'Avent (quatre bougies). Voir p. 2.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "fussball.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Fußball auf dem Rasen: Am Montag spielt die Nationalelf in Berlin gegen die Niederlande — es geht ums Viertelfinale. Am Freitag, dem 20. November, kehrt die Bundesliga zurück: Bayern gegen Köln. (Seite 4)",
        "Foto: Staff Sgt. Stephanie Jacobs, U.S. Air Force — public domain")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-fussball")
f2.head("EINE WOCHE, DREI THEMEN", 22)
f2.para("Sonntag still, Freitag laut: Erst der Haushalt, dann der Advent — eine Woche, drei Themen.", 22.5)
f2.para("Und am Dienstag? Da öffnet in Dresden der Striezelmarkt — mitten in der Haushaltswoche. Der November kann beides: feiern und rechnen.", 22.5)
f2.end_report()
# col 3 KURZ & GUT
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "KURZ & GUT　En bref", 24, "sans", True, OLIVE)
brefs = [
    ("FUSSBALL", "Nations League: Serbien 1:3, Niederlande heute Abend. (Seite 4)"),
    ("BUNDESLIGA", "11. Spieltag: Hamburg – Bayern am Samstag, Dortmund – Leverkusen am Sonntag. (Seite 4)"),
    ("WEIHNACHTEN", "Dresden öffnet am 25. November, Nürnberg am 27. November um 17.30 Uhr. (Seite 3)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLITZQUIZ　Quiz éclair", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lisez la une et choisissez la bonne réponse　Réponses page 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "choix multiple", "B", "L'Allemagne bat la Serbie 3-1",
      "Deutschland gewann in Belgrad gegen Serbien mit... A. 1:3 · B. 3:1 · C. 2:2", size=22, gap=6)
qf.ex("A2", "choix multiple", "C", "Premier Avent : 29 nov.",
      "Der erste Advent ist am... A. 22. November · B. 25. November · C. 29. November", size=22, gap=6)
qf.ex("A2", "choix multiple", "B", "Marché de Dresde : 25 novembre",
      "Der Striezelmarkt in Dresden öffnet am... A. 16. November · B. 25. November · C. 27. November", size=22, gap=6)
qf.ex("A2", "choix multiple", "A", "Vote du budget le 27 novembre",
      "Der Bundestag stimmt über den Haushalt 2027 ab am... A. 27. November · B. 16. November · C. 1. Dezember", size=22, gap=6)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEBEN　La vie", "Die Lucerna", "LEVEL A2　Der erste Advent & der Alltag　Premier Avent et vie quotidienne")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Der erste Advent: Kerzen, Kranz und Lieder", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2")
f.para("Am Sonntag, dem 29. November, ist der erste Advent. Auf dem Adventskranz brennt die erste Kerze. Der Adventskranz hat vier Kerzen — für jeden Adventssonntag eine. Am 6. Dezember brennt die zweite, am 13. Dezember die dritte, am 20. Dezember die vierte.")
f.para("Was ist der Advent? Die vier Wochen vor Weihnachten. Das Wort kommt aus dem Lateinischen: adventus heißt Ankunft. Die Christen warten auf die Ankunft von Jesus — und auf Weihnachten, den 25. Dezember. In der Adventszeit singen die Menschen Lieder und zünden Kerzen an.")
f.para("Und der Nikolaus? Am 6. Dezember ist Nikolaustag. Am Abend vorher stellen die Kinder ihre Stiefel vor die Tür — und am Morgen finden sie Schokolade und kleine Geschenke darin. Der Nikolaus kommt in der Nacht vom 5. auf den 6. Dezember.")
f.para("Am Dienstag, dem 1. Dezember, öffnet sich das erste Türchen des Adventskalenders. Viele Familien haben ihren Kalender schon fertig — selbst gebastelt oder gekauft. Hinter jedem Türchen wartet etwas Schönes.")
f.para("Was macht man an einem Adventssonntag? Viele Menschen gehen in die Kirche oder auf den Weihnachtsmarkt. Andere bleiben zu Hause, trinken Tee und lesen. Der Advent ist eine ruhige Zeit — nach der lauten Woche mit Fußball und Haushalt.")
f.para("So sieht die Woche aus: Dienstag und Mittwoch Europapokal, ab Mittwoch der Striezelmarkt in Dresden, Donnerstag Europapokal, Freitag Haushalt und Christkindlesmarkt — und Sonntag der erste Advent. Laut und leise, nah beieinander.")
f.gloss("der Adventskranz = couronne de l'Avent · die Kerze = bougie · der Nikolaus = saint Nicolas · der Stiefel = botte · adventus (latin) = arrivée.")
f.end_report()

# col 3: four boxes (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
zapf = ["29. November — erster Advent, die erste Kerze brennt.",
        "Vier Kerzen für vier Adventssonntage.",
        "Der Adventskranz steht oft auf dem Tisch."]
sy3 = 200
sh = 45 + 33 * len(zapf) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zapf)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER ERSTE ADVENT", 24, "sans", True, OLIVE)
yy3 += 52
for t in zapf:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box1 ends", sy3 + sh)
sav = ["adventus heißt auf Lateinisch Ankunft.",
       "Der Nikolaus kommt in der Nacht vom 5. auf den 6. Dezember.",
       "Das erste Türchen öffnet sich am 1. Dezember."]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(sav) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in sav)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WUSSTEN SIE DAS?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box2 ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "Und Sie? Feiern Sie den Advent? Was machen Sie am Sonntag? Schreiben Sie zwei Sätze auf Deutsch!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 29 * (len(wrap("Fêtez-vous l'Avent ? Que faites-vous le dimanche ? Écrivez deux phrases en allemand !", "sans", False, 20, CW - 44)) - 1)
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?　Et vous ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Fêtez-vous l'Avent ? Que faites-vous le dimanche ? Écrivez deux phrases en allemand !", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 box3 ends", ey3 + eh)
zew = ["Erster Advent — 29. November: die erste Kerze brennt.",
       "Nikolaustag — 6. Dezember: Stiefel vor die Tür.",
       "Vierter Advent — 20. Dezember: alle vier Kerzen brennen."]
sy3 = ey3 + eh + 26
sh = 45 + 33 * len(zew) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zew)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DIE ADVENTSZEIT　l'Avent", 24, "sans", True, OLIVE)
yy3 += 52
for t in zew:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box4 ends", sy3 + sh)

# ---- Rechnen wide box ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "RECHNEN WIR MAL　Calculons", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Die Daten der Woche　Les dates de la semaine", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for line in [
    ("29. November + 7 Tage", "= 6. Dezember: Nikolaustag"),
    ("25. November + 2 Tage", "= 27. November: Christkindlesmarkt in Nürnberg"),
    ("1. Dezember + 24 Tage", "= 25. Dezember: Weihnachten"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 360, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36
p.para(1090, ly - 108 + 22, "Achtung: Am ersten Advent, dem 29. November, sind die Weihnachtsmärkte geöffnet — der Totensonntag ist vorbei. Wer in dieser Woche nach Nürnberg fährt, sollte den Freitagabend nehmen: Um 17.30 Uhr spricht das Christkind den Prolog.", 20.5, "serif", False, INK, RIGHT - 1090, 1.42)
p.para(1090, ly - 108 + 22 + 4 * 29.1 + 10, "Note : les marchés sont ouverts pour le premier Avent (29 novembre). Pour Nuremberg, venez vendredi soir : l'Enfant Jésus dit le prologue à 17h30.", 20, "sans", False, GREY, RIGHT - 1090, 1.42)

# ---- P2 exercises ---- (ey = dy + 290: Rechnen notes end ~1829, the
# divider must clear them — W48 occlusion fix, was dy + 240)
ey = dy + 290
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　Exercices page 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux se mélangent — cherchez par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　WELCHES DATUM?", 25)
e.bridge("Lisez l'article de la page 2 et complétez avec les dates.")
e.ex("A2", "à compléter", "29. November", "Premier Avent : 29 nov.",
     "Der erste Advent ist am ___.", instr="Complétez", size=22, gap=6)
e.ex("A2", "à compléter", "6. Dezember", "Saint-Nicolas : 6 décembre",
     "Der Nikolaustag ist am ___.", instr="Complétez", size=22, gap=6)
e.ex("A2", "à compléter", "1. Dezember", "Première petite porte : 1er décembre",
     "Das erste Türchen öffnet sich am ___.", instr="Complétez", size=22, gap=6)
e.ex("A2", "à compléter", "20. Dezember", "Quatrième Avent : 20 décembre",
     "Der vierte Advent ist am ___.", instr="Complétez", size=22, gap=6)
e.ex("A2", "à compléter", "Sonntag", "Le 29 novembre est un dimanche",
     "Der 29. November 2026 ist ein ___.", instr="Complétez", size=22, gap=6)
e.head("B　DAS PERFEKT", 25)
e.bridge("Réécrivez au Perfekt (passé composé).")
e.ex("A2", "transformation", "Die erste Kerze hat auf dem Adventskranz gebrannt.", "brennen → gebrannt",
     "Die erste Kerze (brennen) auf dem Adventskranz. → ___", instr="Réécrivez", size=22, gap=6)
e.ex("A2", "transformation", "Die Kinder haben ihre Stiefel vor die Tür gestellt.", "stellen → gestellt",
     "Die Kinder (stellen) ihre Stiefel vor die Tür. → ___", instr="Réécrivez", size=22, gap=6)
e.ex("A2", "transformation", "Der Nikolaus ist in der Nacht gekommen.", "kommen → gekommen",
     "Der Nikolaus (kommen) in der Nacht. → ___", instr="Réécrivez", size=22, gap=6)
e.ex("B1", "transformation", "Viele Familien haben ihren Kalender selbst gebastelt.", "basteln → gebastelt",
     "Viele Familien (basteln) ihren Kalender selbst. → ___", instr="Réécrivez", size=22, gap=6)
e.ex("B1", "transformation", "Die Märkte haben überall geöffnet.", "öffnen → geöffnet",
     "Die Märkte (öffnen) überall. → ___", instr="Réécrivez", size=22, gap=6)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Lisez la page 2 et choisissez la bonne réponse.")
e.ex("A2", "choix multiple", "B", "La couronne a quatre bougies",
     "Wie viele Kerzen hat ein Adventskranz? A. 3 · B. 4 · C. 24", size=22, gap=6)
e.ex("A2", "choix multiple", "A", "adventus = arrivée",
     "Was heißt adventus? A. Ankunft · B. Kerze · C. Lied", size=22, gap=6)
e.ex("A2", "choix multiple", "B", "Saint Nicolas vient dans la nuit du 5 au 6 décembre",
     "Wann kommt der Nikolaus? A. am 25. Dezember · B. in der Nacht vom 5. auf den 6. Dezember · C. am 1. Dezember", size=22, gap=6)
e.ex("A2", "choix multiple", "C", "Première porte : 1er décembre",
     "Wann öffnet sich das erste Türchen? A. am 29. November · B. am 6. Dezember · C. am 1. Dezember", size=22, gap=6)
e.head("D　DIE WÖRTER", 25)
e.match_set("A2", "associations",
            ["der Adventskranz", "die Kerze", "der Nikolaus", "der Stiefel"],
            ["sie brennt auf dem Adventskranz",
             "die Kinder stellen ihn vor die Tür",
             "der Kranz mit vier Kerzen für die Adventssonntage",
             "er bringt den Kindern am 6. Dezember Geschenke"],
            ["c", "a", "d", "b"],
            ["Adventskranz=couronne de l'Avent c", "Kerze=bougie a", "Nikolaus=saint Nicolas d", "Stiefel=botte b"],
            instr="Associez les mots")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leben.svg")
print("P2 saved, exercises so far:", len(REG))
