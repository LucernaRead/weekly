# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("KULTUR　Culture", "Die Lucerna", "A2 → B1　Wer war der Nikolaus? & Chanukka　Qui était saint Nicolas ? Et Hanoukka")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Wer war der Nikolaus? Vom Bischof zum Schoko-Nikolaus", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2 → B1")
f.para("Der 6. Dezember gilt als Todestag des heiligen Nikolaus von Myra. Aus dem Bischof der Überlieferung wurde der Geschenkebringer: Die Kinder putzen am Abend ihre Stiefel und stellen sie vor die Tür. Der Nikolaus kommt in der Nacht vom 5. auf den 6. Dezember. Am Morgen finden die Kinder Schokolade, Nüsse und Mandarinen in ihren Stiefeln.")
f.para("Der Nikolaus ist kein gesetzlicher Feiertag in Deutschland — und doch kennt ihn jedes Kind. In vielen Familien kommt der Nikolaus am 6. Dezember selbst vorbei: mit rotem Mantel, weißem Bart und einem Sack voller Geschenke. Wer brav war, bekommt etwas Süßes; wer nicht brav war, bekommt — der Überlieferung nach — eine Rute.")
f.para("In derselben Woche beginnt ein zweites Lichterfest: Chanukka. Das jüdische Lichterfest beginnt am Sonnenuntergang von Freitag, dem 4. Dezember, und dauert acht Nächte bis Samstag, dem 12. Dezember. Jeden Abend wird eine Kerze mehr am neunarmigen Leuchter, der Chanukkia, angezündet — die erste Kerze am Freitag, drei Kerzen am Sonntag, dem 6. Dezember, dem Nikolaustag.")
f.para("Chanukka erinnert an die Wiedereinweihung des Tempels in Jerusalem vor über 2.000 Jahren. Das Fest heißt auch Lichterfest: Licht in der dunklen Jahreszeit, Familie, zu Hause — wie der Advent, und doch ein eigenes Fest mit eigener Geschichte. Die beiden Feste stehen in dieser Woche nebeneinander, ohne sich zu vermischen.")
f.para("Und in der Schule? In Kitas und Schulen finden Nikolausfeiern üblicherweise am letzten Werktag vor dem Fest statt — in diesem Jahr ist das Freitag, der 4. Dezember. Die Kinder singen Lieder, sagen Gedichte auf — und warten darauf, dass der Nikolaus in die Klasse kommt.")
f.para("Wer war der Nikolaus wirklich? Die Überlieferung erzählt von einem Bischof, der heimlich Geschenke brachte — Gold für drei arme Schwestern, Brot für die Hungrigen. Ob die Geschichten stimmen, weiß niemand genau. Sicher ist nur: Aus dem Bischof wurde der Geschenkebringer — und aus dem 6. Dezember ein Tag für Kinder.")
f.para("Ein Tipp der Redaktion: Wer einen Schoko-Nikolaus kaufen will, sollte das bis Samstag, dem 5. Dezember, tun — am Sonntag sind die Geschäfte geschlossen. Und wer den Nikolaus einmal ganz anders sehen will: Das Gemälde auf Seite 1 zeigt ihn als Retter in der Not, gemalt von Ilja Repin im Jahr 1888.")
f.para("Und der Advent? Am Sonntag, dem 6. Dezember, ist der zweite Advent. Die zweite Kerze brennt auf dem Adventskranz. Die Märkte sind dann schon überall geöffnet. Die Lichter leuchten, die zweite Kerze brennt. Wer den zweiten Advent feiern will, muss nicht mehr warten.")
f.gloss("der Bischof = évêque · der Geschenkebringer = porteur de cadeaux · die Mandarine = mandarine · der Leuchter = chandelier · die Wiedereinweihung = nouvelle consécration · die Rute = baguette (de punition).")
f.end_report()

# col 2: Chanukka lamp image (below the article flow; dynamic y so it never overlaps the flow)
ix2 = COLX[2]
iy3 = f.y + 20
image(p, "chanukkia.jpg", ix2, iy3, CW, 323)
cy3 = caption(p, ix2, iy3 + 323, CW,
        "Chanukka-Leuchter aus Silber, Turin um 1830: Neun Arme — jeden Abend eine Kerze mehr. Chanukka beginnt am Freitag, dem 4. Dezember.",
        "Leuchter: Pietro Borrani, Turin, um 1830 — CC0 (Metropolitan Museum of Art)")
print("P3 image at", iy3, "ends", cy3)

# col 3: facts + vocab + Und Sie + Tipp (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
facts = ["Der 6. Dezember gilt als Todestag des heiligen Nikolaus von Myra.",
         "Chanukka beginnt am 4. Dezember — acht Nächte, neun Kerzen.",
         "Nikolausfeiern in Kita und Schule: Freitag, 4. Dezember."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "NIKOLAUS & CHANUKKA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 facts ends", sy3 + sh)
words = ["der Nikolaus — saint Nicolas", "der Bischof — évêque", "die Chanukkia — hanoukkia",
         "der Leuchter — chandelier", "die Mandarine — mandarine", "das Lichterfest — Hanoukka"]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(words) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in words)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "FESTWÖRTER　Mots de fête", 22, "sans", True, OLIVE)
yy3 += 52
for t in words:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 vocab ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "Und Sie? Stellen Sie am 5. Dezember Stiefel vor die Tür? Was ist am Morgen darin? Schreiben Sie zwei Sätze auf Deutsch!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 29 * (len(wrap("Mettras-tu tes bottes devant la porte le soir du 5 décembre ? Qu’y aura-t-il dedans au matin ? Écris deux phrases en allemand et envoie-les.", "sans", False, 20, CW - 44)) - 1)
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?　Et vous ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Mettras-tu tes bottes devant la porte le soir du 5 décembre ? Qu’y aura-t-il dedans au matin ? Écris deux phrases en allemand et envoie-les.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 undsie ends", ey3 + eh)
tipp = "Tipp: Schoko-Nikolaus bis Samstag, 5. Dezember, kaufen — am Sonntag sind die Geschäfte geschlossen."
sy3 = ey3 + eh + 26
sh = 45 + 33 + 30.53 * len(wrap(tipp, "serif", False, 21.5, CW - 44))
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER TIPP　Conseil", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, tipp, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　Exercices page 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux se mélangent — cherchez par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　RICHTIG ODER FALSCH?", 25)
e.bridge("Lisez l'article de la page 3. Vrai ou faux ?")
e.ex("A2", "vrai ou faux", "Richtig", "Saint-Nicolas : 6 décembre",
     "Der Nikolaustag ist am 6. Dezember. Richtig oder falsch?", instr="Vrai ou faux ?", size=22, gap=8)
e.ex("A2", "vrai ou faux", "Falsch", "La Saint-Nicolas n’est pas un jour férié",
     "Der Nikolaustag ist ein gesetzlicher Feiertag in Deutschland. Richtig oder falsch?", instr="Vrai ou faux ?", size=22, gap=8)
e.ex("A2", "vrai ou faux", "Richtig", "Hanoukka commence le 4 décembre",
     "Chanukka beginnt am 4. Dezember. Richtig oder falsch?", instr="Vrai ou faux ?", size=22, gap=8)
e.ex("B1", "vrai ou faux", "Falsch", "la hanoukkia a neuf bras",
     "Die Chanukkia hat vier Arme. Richtig oder falsch?", instr="Vrai ou faux ?", size=22, gap=8)
e.ex("A2", "vrai ou faux", "Richtig", "Saint-Nicolas à l’école : 4 décembre",
     "Die Nikolausfeiern in Kita und Schule sind am 4. Dezember. Richtig oder falsch?", instr="Vrai ou faux ?", size=22, gap=8)
e.head("B　WÖRTER AUS DEM TEXT", 25)
e.bridge("Complétez avec les mots de l'encadré.")
e.para("Nikolaus · Bischof · Chanukkia · Leuchter · Mandarine", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "à compléter", "Nikolaus", "saint Nicolas",
     "Am 6. Dezember kommt der ___.", instr="Complétez", size=22, gap=8)
e.ex("A2", "à compléter", "Bischof", "évêque",
     "Nikolaus war ein ___ von Myra.", instr="Complétez", size=22, gap=8)
e.ex("A2", "à compléter", "Mandarine", "mandarine",
     "Am Morgen finden die Kinder Schokolade, Nüsse und eine ___ im Stiefel.", instr="Complétez", size=22, gap=8)
e.ex("A2", "à compléter", "Chanukkia", "hanoukkia",
     "Die ___ hat neun Arme.", instr="Complétez", size=22, gap=8)
e.ex("A2", "à compléter", "Leuchter", "chandelier",
     "Jeden Abend wird eine Kerze mehr am ___ angezündet.", instr="Complétez", size=22, gap=8)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Choisissez la bonne réponse.")
e.ex("A2", "choix multiple", "A", "chocolat et plus dans leurs bottes",
     "Was finden die Kinder am Morgen im Stiefel? A. Schokolade, Nüsse und Mandarinen · B. einen Adventskalender · C. einen Brief", size=22, gap=8)
e.ex("A2", "choix multiple", "B", "Hanoukka dure huit nuits",
     "Wie lange dauert Chanukka? A. vier Nächte · B. acht Nächte · C. zwölf Nächte", size=22, gap=8)
e.ex("B1", "choix multiple", "C", "Le 6 décembre, on allume trois bougies",
     "Wie viele Kerzen brennen an Chanukka am 6. Dezember? A. eine · B. zwei · C. drei", size=22, gap=8)
e.ex("A2", "choix multiple", "A", "Repine a peint saint Nicolas en 1888",
     "Wer malte das Nikolaus-Gemälde auf Seite 1? A. Ilja Repin · B. Wilhelm Ritter · C. Richard Ernst Kepler", size=22, gap=8)
e.head("D　SÄTZE BAUEN", 25)
e.bridge("Remettez les mots dans l'ordre.")
e.ex("A2", "phrases à construire", "Am 6. Dezember kommt der Nikolaus.", "temps, verbe 2e",
     "am 6. Dezember / kommt / der Nikolaus → ___", instr="Faites des phrases", size=22, gap=8)
e.ex("B1", "phrases à construire", "Die Kinder stellen ihre Stiefel vor die Tür.", "structure sujet-verbe-objet",
     "die Kinder / stellen / ihre Stiefel / vor die Tür → ___", instr="Faites des phrases", size=22, gap=8)
e.ex("A2", "phrases à construire", "Am 4. Dezember beginnt Chanukka.", "temps, verbe 2e",
     "am 4. Dezember / beginnt / Chanukka → ___", instr="Faites des phrases", size=22, gap=8)
e.ex("B1", "phrases à construire", "Jeden Abend wird eine Kerze mehr angezündet.", "passif : wird + Part. II",
     "jeden Abend / wird / eine Kerze mehr / angezündet → ___", instr="Faites des phrases", size=22, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　Sport", "Die Lucerna", "LEVEL B1　Revierderby, Pokal & Handball　Derby de la Ruhr, coupe et handball")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Revierderby am Nikolaustag — Schalke gegen Dortmund", 32)
f.byline("Von der Lucerna-Sportredaktion　Leseniveau: B1")
f.para("Am Sonntag, dem 6. Dezember, heißt das Topspiel Schalke gegen Dortmund (15.30 Uhr) — das Revierderby am Nikolaustag. Dortmund führt die Tabelle mit 24 Punkten an, vor Bayern mit 22 Punkten. Die Bayern spielen am Freitagabend gegen Paderborn.")
f.para("Am Montag, dem 16. November, gewann Deutschland in Berlin gegen die Niederlande mit 5:0 — das letzte Gruppenspiel. Scherhant (41.), Wirtz (60./71.), Schlotterbeck (65.) und Gruda (77.) trafen. Endstand: Deutschland 11, Niederlande 11, Griechenland 11, Serbien 0 Punkte. Deutschland ist im Dreiervergleich Gruppensieger. Die Auslosung am 20. November ergab Belgien als Gegner im Viertelfinale im März.")
f.para("Am Freitag, dem 13. November, siegte Deutschland in Belgrad gegen Serbien mit 3:1. Schon nach drei Minuten führte Deutschland — durch ein Eigentor von Srdjan Babic. Florian Wirtz (14. Minute) machte das 2:0, Debütant Brajan Gruda (50.) das 3:0. Babic traf in der 56. Minute auch für Serbien.")
f.para("Auch im Pokal wird gespielt: Das Achtelfinale des DFB-Pokals läuft am Dienstag, dem 1. Dezember, und am Mittwoch, dem 2. Dezember. Am Dienstag spielen Bayern gegen Hertha und Gladbach gegen Darmstadt; am Mittwoch Frankfurt gegen Dortmund und Leverkusen gegen Leipzig.")
f.para("Und der Handball? Am Donnerstag, dem 3. Dezember, beginnt die Handball-EM der Frauen — die erste EM in fünf Ländern. Deutschland spielt als Vizeweltmeister in Gruppe F in Bratislava: am Freitag, dem 4. Dezember, gegen Schweden (18 Uhr), am Sonntag, dem 6. Dezember, gegen Serbien (18 Uhr). Kapitänin ist Antje Döll.")
f.para("Auch der Biathlon gehört zur Woche: Die zweite Station des Weltcups ist Hochfilzen (1. bis 6. Dezember). Selina Grotian fehlt nach Schienbeinproblemen. Die Champions League (6. Spieltag) ist erst am 8. und 9. Dezember — nach dieser Woche.")
f.gloss("das Revierderby = derby du Ruhr · das Achtelfinale = 8es de finale · die Vizeweltmeisterin = vice-championne · die Kapitänin = capitaine.")
f.end_report()

# col 3: kopfball image + Und Sie
bx = COLX[3]
image(p, "kopfball.jpg", bx, 200, CW, 470)
cy3 = caption(p, bx, 670, CW, "Kopfball im Spiel: So sieht ein Duell in der Luft aus — um jeden Ball wird gekämpft. Am Sonntag heißt das Topspiel Schalke gegen Dortmund. (Seite 4)",
              "Foto: DVIDS (Armed Forces Soccer Championship, Destin, Florida, 2010) — public domain")
ey3 = cy3 + 26
etvous = "Und Sie? Schalke oder Dortmund? Wer gewinnt das Revierderby? Schreiben Sie zwei Sätze auf Deutsch!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 29 * (len(wrap("Es-tu pour Schalke ou pour Dortmund ? Qui gagnera le derby de la Ruhr ? Écris deux phrases en allemand et envoie-les.", "sans", False, 20, CW - 44)) - 1)
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "UND SIE?　Et vous ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Es-tu pour Schalke ou pour Dortmund ? Qui gagnera le derby de la Ruhr ? Écris deux phrases en allemand et envoie-les.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- results + fixture table (full width) ----
ty = 1140
p.text(MX, ty, "DER SPIELPLAN　Calendrier (Ergebnisse: siehe VOL.7)", 26, "sans", True, OLIVE)
rows = [
    ("Di 01.12.", "18.00", "DFB-Pokal: Stuttgart – Dresden · Kiel – Köln"),
    ("Di 01.12.", "20.45", "DFB-Pokal: Bayern – Hertha (RTL) · Gladbach – Darmstadt"),
    ("Mi 02.12.", "18.00", "DFB-Pokal: Leverkusen – Leipzig (ZDF) · Kaiserslautern – Freiburg"),
    ("Mi 02.12.", "20.45", "DFB-Pokal: Frankfurt – Dortmund (ARD) · Bochum – Augsburg"),
    ("Fr 04.12.", "18.00", "Handball-EM: Deutschland – Schweden (Bratislava)"),
    ("Fr 04.12.", "20.30", "Bundesliga: Bayern – Paderborn"),
    ("Sa 05.12.", "15.30", "Bundesliga: Union – HSV · Augsburg – Köln · Freiburg – Hoffenheim · Leverkusen – Gladbach · Leipzig – Mainz"),
    ("Sa 05.12.", "18.30", "Bundesliga: Frankfurt – Bremen"),
    ("So 06.12.", "15.30", "Bundesliga: Schalke – Dortmund (Revierderby)"),
    ("So 06.12.", "17.30", "Bundesliga: Elversberg – Stuttgart"),
    ("So 06.12.", "18.00", "Handball-EM: Deutschland – Serbien (Bratislava)"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Alle Zeiten in MEZ. Tabellenstand nach dem 10. Spieltag. Die Ergebnisse des 12. Spieltags, des DFB-Pokals und der Handball-EM stehen bei Redaktionsschluss noch aus — sie erscheinen in VOL.7. Vorschau Champions League (8./9. Dezember, 21 Uhr): Bayern – Slavia, Man. United – Leipzig, Dortmund – Inter, Stuttgart – Lille."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1740
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　Exercices page 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux se mélangent — cherchez par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　LESEVERSTEHEN", 25)
e.bridge("Lisez la page 4 et choisissez la bonne réponse.")
e.ex("B1", "choix multiple", "B", "Derby de la Ruhr, dimanche 15 h 30",
     "Wann ist das Revierderby? A. Freitag, 4. Dezember · B. Sonntag, 6. Dezember, 15.30 Uhr · C. Samstag, 5. Dezember", size=22, gap=8)
e.ex("B1", "choix multiple", "C", "Wirtz marque le 2e but à la 14e minute",
     "Wer schoss das 2:0 für Deutschland? A. Gruda · B. Babic · C. Wirtz", size=22, gap=8)
e.ex("B1", "choix multiple", "B", "Pays-Bas : 11 points",
     "Wie viele Punkte haben die Niederlande in der Endtabelle? A. 8 · B. 11 · C. 5", size=22, gap=8)
e.ex("B1", "choix multiple", "A", "Bayern–Paderborn, vendredi 20 h 30",
     "Wann spielt Bayern gegen Paderborn? A. Freitag, 4. Dezember, 20.30 Uhr · B. Samstag, 5. Dezember · C. Sonntag, 6. Dezember", size=22, gap=8)
e.ex("B1", "choix multiple", "C", "handball : Allemagne–Suède, vendredi 18 h 00",
     "Wann spielt Deutschland bei der Handball-EM gegen Schweden? A. am Donnerstag · B. am Sonntag · C. am Freitag, 18 Uhr", size=22, gap=8)
e.head("B　DIE WÖRTER", 25)
e.match_set("B1", "associations",
            ["das Revierderby", "das Achtelfinale", "die Vizeweltmeisterin", "die Kapitänin"],
            ["die Runde der letzten 16 Mannschaften im Pokal",
             "das Derby zwischen Schalke und Dortmund",
             "die Anführerin der Mannschaft auf dem Feld",
             "die Mannschaft, die bei der letzten WM Zweite wurde"],
            ["b", "a", "d", "c"],
            ["Revierderby=derby de la Ruhr b", "Achtelfinale=huitièmes de finale a", "Vizeweltmeisterin=vice-championne du monde d", "Kapitänin=capitaine (femmes) c"],
            instr="Associez les mots")
e.head("C　KOMPARATIV", 25)
e.bridge("Complétez avec le comparatif (le mot entre parenthèses est au positif).")
e.ex("B1", "à compléter", "früher", "früh → früher (Wirtz à la 14e minute, Gruda à la 50e)",
     "Wirtz schoss sein Tor ___ (früh) als Gruda.", instr="Complétez", size=22, gap=8)
e.ex("B1", "à compléter", "mehr", "viel → mehr (Dortmund 24 pts, Bayern 22)",
     "Dortmund hat ___ (viel) Punkte als Bayern.", instr="Complétez", size=22, gap=8)
e.ex("B1", "à compléter", "später", "spät → später (17 h 30, c’est plus tard que 15 h 30)",
     "Elversberg gegen Stuttgart beginnt ___ (spät) als Schalke gegen Dortmund.", instr="Complétez", size=22, gap=8)
e.ex("B1", "à compléter", "kälter", "kalt → kälter (à Hochfilzen, il fait plus froid qu’à Munich)",
     "In Hochfilzen ist es im Dezember ___ (kalt) als in München.", instr="Complétez", size=22, gap=8)
e.head("D　DIE UHRZEITEN", 25)
e.bridge("Regardez le calendrier ci-dessus et choisissez la bonne réponse.")
e.ex("B1", "choix multiple", "A", "Bayern–Hertha Berlin, mardi 20 h 45",
     "Bayern–Hertha ist am Dienstag um... A. 20.45 Uhr · B. 18.00 Uhr · C. 15.30 Uhr", size=22, gap=8)
e.ex("B1", "choix multiple", "B", "Francfort–Dortmund, mercredi 20 h 45",
     "Frankfurt–Dortmund ist am Mittwoch um... A. 15.30 Uhr · B. 20.45 Uhr · C. 18.00 Uhr", size=22, gap=8)
e.ex("B1", "choix multiple", "C", "handball : Allemagne–Suède, vendredi 18 h 00",
     "Deutschland–Schweden (Handball) ist am Freitag um... A. 20.30 Uhr · B. 15.30 Uhr · C. 18.00 Uhr", size=22, gap=8)
e.ex("B1", "choix multiple", "A", "Schalke–Dortmund, dimanche 15 h 30",
     "Schalke–Dortmund ist am Sonntag um... A. 15.30 Uhr · B. 17.30 Uhr · C. 20.30 Uhr", size=22, gap=8)
e.ex("B1", "choix multiple", "C", "Elversberg–Stuttgart, dimanche 17 h 30",
     "Elversberg–Stuttgart ist am Sonntag um... A. 15.30 Uhr · B. 20.30 Uhr · C. 17.30 Uhr", size=22, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
