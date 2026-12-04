# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("KULTUR", "Die Lucerna", "A2 → B1　Drei Lichterfeste & der Christkindlesmarkt")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Drei Lichterfeste — Advent, Chanukka, Lucia", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2 → B1")
f.para("Drei Feste, ein Thema: Licht in der dunklen Jahreszeit. Der Advent wartet auf Weihnachten: Jede Woche brennt eine Kerze mehr auf dem Adventskranz — am Sonntag, dem 13. Dezember, sind es drei. Advent heißt Ankunft: Die Christen warten auf die Ankunft Jesu.")
f.para("Chanukka ist das jüdische Lichterfest: Es erinnert an die Wiedereinweihung des Tempels in Jerusalem vor über 2.000 Jahren. Acht Nächte lang wird jeden Abend eine Kerze mehr an der Chanukkia angezündet — dazu kommt der Schamasch, die neunte Kerze, mit der man die anderen anzündet. Insgesamt brennen 36 Kerzen plus Schamasch. Chanukka endet am Samstag, dem 12. Dezember.")
f.para("Lucia ist das Fest der Lichtträgerin: Am 13. Dezember ziehen in Schweden weiß gekleidete Chöre mit Kerzen durch die Dunkelheit. Lucia trägt einen Kranz mit Kerzen auf dem Kopf. Dazu gibt es Lussekatter — Safrangebäck —, Pepparkakor und Glögg. Auch in Deutschland feiern schwedische Gemeinden in Hamburg, Berlin und Frankfurt Luciakonzerte.")
f.para("Was verbindet die drei Feste? Alle feiern Licht, wenn die Tage am kürzesten sind. Alle bringen Familien zusammen — zu Hause, am Tisch, mit Kerzen. Was sie unterscheidet: Advent und Lucia sind christliche Feste, Chanukka ist jüdisch. Jedes Fest hat seine eigene Geschichte, seine eigenen Lieder, sein eigenes Essen.")
f.para("Und der Christkindlesmarkt? Der Nürnberger Christkindlesmarkt ist der berühmteste Weihnachtsmarkt Deutschlands. Jedes Jahr eröffnet das Christkind den Markt mit einem Prolog — einem Gedicht vom Balkon der Frauenkirche. Der Hauptmarkt ist seit dem Mittelalter ein Treffpunkt der Stadt.")
f.para("Kino der Woche: Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut“ — der größte deutsche Kinostart der Woche. Ein Animationsfilm für die ganze Familie, mitten in der Adventszeit.")
f.gloss("die Ankunft: la llegada · die Wiedereinweihung: la fiesta en que el Templo fue consagrado de nuevo · der Schamasch: la novena vela de la janukiá · die Lichtträgerin: una mujer que trae la luz · der Prolog: la apertura con un poema.")
f.end_report()

# col 2: Chanukka lamp image (below the article flow; dynamic y so it never overlaps the flow)
ix2 = COLX[2]
iy3 = f.y + 20
image(p, "chanukkia.jpg", ix2, iy3, CW, 200)  # 280 -> 200: the exercises must fit below the caption
cy3 = caption(p, ix2, iy3 + 200, CW,
        "Chanukka-Leuchter aus Silber, Turin um 1830: Neun Arme — jeden Abend eine Kerze mehr.",  # 2 lines; the end date is in the article
        "Leuchter: Pietro Borrani, Turin, um 1830 — CC0 (Metropolitan Museum of Art)")
print("P3 image at", iy3, "ends", cy3)

# col 3: facts + vocab + Und Sie + Tipp (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
facts = ["Drei Kerzen brennen am 13. Dezember auf dem Adventskranz.",
         "12. Dezember — acht Nächte, 36 Kerzen plus Schamasch.",
         "Luciafest ist jedes Jahr am 13. Dezember."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DREI LICHTERFESTE", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 facts ends", sy3 + sh)
words = ["der Adventskranz — la corona con cuatro velas",
         "die Chanukkia — el candelabro de nueve brazos",
         "der Schamasch — la novena vela",
         "die Lichtträgerin — Lucía con la corona de velas",
         "der Prolog — la apertura con un poema",
         "das Lichterfest — una fiesta con muchas velas"]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(words) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in words)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "FESTWÖRTER", 22, "sans", True, OLIVE)
yy3 += 52
for t in words:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 vocab ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "¿Y usted? ¿Qué fiesta de las luces celebra? ¿Adviento, Janucá o Lucía? ¡Escriba dos frases en alemán!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 undsie ends", ey3 + eh)
tipp = "Tipp: Wer Lucia erleben will — schwedische Gemeinden in Hamburg, Berlin und Frankfurt veranstalten Luciakonzerte am 13. Dezember."
sy3 = ey3 + eh + 26
sh = 45 + 33 + 30.53 * len(wrap(tipp, "serif", False, 21.5, CW - 44))
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER TIPP", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, tipp, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = cy3 + 26  # below the chanukkia image+caption (was hardcoded 1620)
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　RICHTIG ODER FALSCH?", 25)
e.bridge("Decide: ¿verdadero o falso?")
e.ex("A2", "Verdadero o falso", "Richtig", "13. Dezember",
     "Der dritte Advent ist am 13. Dezember.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadero o falso", "Falsch", "fiesta judía",
     "Chanukka ist ein christliches Fest.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadero o falso", "Richtig", "12. Dezember",
     "Chanukka endet am 12. Dezember.", instr="Decide", size=22, gap=8)
e.ex("B1", "Verdadero o falso", "Falsch", "nueve brazos",
     "Die Chanukkia hat vier Arme.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadero o falso", "Richtig", "13 de diciembre, cada año",
     "Das Luciafest ist jedes Jahr am 13. Dezember.", instr="Decide", size=22, gap=8)
e.head("B　WÖRTER AUS DEM TEXT", 25)
e.bridge("Completa con las palabras del recuadro.")
e.para("Adventskranz · Chanukkia · Schamasch · Lichtträgerin · Prolog", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Texto con huecos", "Adventskranz", "cuatro velas",
     "Am 13. Dezember brennen drei Kerzen auf dem ___.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Chanukkia", "nueve brazos",
     "Die ___ hat neun Arme.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Schamasch", "novena vela",
     "Der ___ ist die neunte Kerze.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Lichtträgerin", "portadora de luz",
     "Lucia ist die ___.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Prolog", "Prólogo",
     "Das Christkind eröffnet den Markt mit einem ___.", instr="Completa", size=22, gap=8)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "B", "36 + Schamasch",
     "Wie viele Kerzen brennen an Chanukka? A. 8 · B. 36 + Schamasch · C. 9", size=22, gap=8)
e.ex("A2", "Opción múltiple", "A", "Advento significa llegada",
     "Was heißt „Advent“? A. Ankunft · B. Licht · C. Kerze", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "corona de velas",
     "Was trägt Lucia auf dem Kopf? A. Hut · B. Mütze · C. Kerzenkranz", size=22, gap=8)
e.ex("A2", "Opción múltiple", "A", "10. Dezember",
     "„Der Kater mit Hut“ startet am... A. 10.12. · B. 13.12. · C. 20.12.", size=22, gap=8)
e.head("D　SÄTZE BAUEN", 25)
e.bridge("¡Ordena las palabras!")
e.ex("A2", "Construcción de oraciones", "Am 13. Dezember ist der dritte Advent.", "Verbo en 2.ª posición",
     "am 13. Dezember / ist / der dritte Advent → ___", instr="Ordena", size=22, gap=8)
e.ex("B1", "Construcción de oraciones", "Die Kerzen leuchten in der dunklen Jahreszeit.", "Sujeto–verbo–objeto",
     "die Kerzen / leuchten / in der dunklen Jahreszeit → ___", instr="Ordena", size=22, gap=8)
e.ex("A2", "Construcción de oraciones", "Am 12. Dezember endet Chanukka.", "Verbo en 2.ª posición",
     "am 12. Dezember / endet / Chanukka → ___", instr="Ordena", size=22, gap=8)
e.ex("B1", "Construcción de oraciones", "Jeden Abend wird eine Kerze mehr angezündet.", "Pasiva",
     "jeden Abend / wird / eine Kerze mehr / angezündet → ___", instr="Ordena", size=22, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "Die Lucerna", "LEVEL B1　Bundesliga, Handball-EM & Wintersport")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Hoffenheim gegen Bayern — und die Handball-EM geht weiter", 32)
f.byline("Von der Lucerna-Sportredaktion　Leseniveau: B1")
f.para("Der 13. Spieltag beginnt am Freitag: Hamburg gegen Schalke (20.30 Uhr). Am Samstag: Paderborn gegen Elversberg, Köln gegen Leipzig, Stuttgart gegen Union Berlin, Dortmund gegen Augsburg (15.30 Uhr), abends Gladbach gegen Frankfurt (18.30 Uhr). Am Sonntag spielen Mainz gegen Freiburg (15.30 Uhr), Hoffenheim gegen Bayern (17.30 Uhr) und Bremen gegen Leverkusen (19.30 Uhr).")
f.para("Tabelle nach dem 11. Spieltag: Dortmund 24, Bayern 23, Freiburg 23, Leipzig 22, Leverkusen 22. Die Ergebnisse des 12. Spieltags (4. bis 6. Dezember) stehen noch aus — sie erscheinen in VOL.8.")
f.para("Champions League: Am Dienstag, dem 8. Dezember, spielen Bayern gegen Slavia Prag und Man. United gegen Leipzig (21 Uhr). Am Mittwoch, dem 9. Dezember, Dortmund gegen Inter und Stuttgart gegen Lille. Stand nach dem 5. Spieltag: Dortmund 10, Bayern 8, Stuttgart 7, Leipzig 6.")
f.para("Handball-EM der Frauen: Die Vorrunde endet am Dienstag, dem 8. Dezember, gegen die Slowakei (18 Uhr) in Bratislava. Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden und am Sonntag, dem 6. Dezember, gegen Serbien (18 Uhr) — die Ergebnisse stehen noch aus. Die besten zwei Teams jeder Gruppe erreichen die Hauptrunde in Kattowitz. Halbfinale: 18. Dezember, Finale: 20. Dezember. Kapitänin ist Antje Döll.")
f.para("DFB-Pokal: Das Achtelfinale wird am 1. und 2. Dezember gespielt — alle acht Ergebnisse erscheinen in VOL.8. Viertelfinale erst im Februar 2027.")
f.para("Wintersport-Doppel: Biathlon in Le Grand-Bornand (10. bis 13. Dezember) — am Sonntag, dem 13. Dezember, die ersten Massenstarts. Hochfilzen-Ergebnisse (4. bis 6. Dezember) stehen noch aus. Und Darts: Die WM startet am Freitag, dem 11. Dezember, in London — mit Titelverteidiger Luke Littler, erstmals mit mindestens neun Deutschen.")
f.gloss("die Vorrunde: la primera ronda · die Hauptrunde: la segunda ronda · der Massenstart: todos salen juntos · der Titelverteidiger: el último ganador.")
f.end_report()

# col 3: kopfball image + Und Sie
bx = COLX[3]
image(p, "kopfball.jpg", bx, 200, CW, 470)
cy3 = caption(p, bx, 670, CW, "Kopfball im Spiel: So sieht ein Duell in der Luft aus — um jeden Ball wird gekämpft. Am Sonntag heißt das Topspiel Hoffenheim gegen Bayern. (Seite 4)",
              "Foto: DVIDS (Armed Forces Soccer Championship, Destin, Florida, 2010) — public domain")
ey3 = cy3 + 26
etvous = "¿Y usted? ¿Hoffenheim o Bayern? ¿Quién gana el partido destacado del domingo? ¡Escriba dos frases en alemán!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- results + fixture table (full width) ----
ty = 1140
p.text(MX, ty, "DER SPIELPLAN　(Ergebnisse: siehe VOL.8)", 26, "sans", True, OLIVE)
rows = [
    ("Fr 11.12.", "20.30", "Bundesliga: HSV – Schalke 04"),
    ("Sa 12.12.", "15.30", "Bundesliga: Paderborn – Elversberg · Köln – Leipzig · Stuttgart – Union · Dortmund – Augsburg"),
    ("Sa 12.12.", "18.30", "Bundesliga: Gladbach – Frankfurt"),
    ("So 13.12.", "15.30", "Bundesliga: Mainz – Freiburg"),
    ("So 13.12.", "17.30", "Bundesliga: Hoffenheim – Bayern"),
    ("So 13.12.", "19.30", "Bundesliga: Bremen – Leverkusen"),
    ("Di/Mi 08./09.12.", "21.00", "Champions League: Bayern – Slavia · Man. United – Leipzig · Dortmund – Inter · Stuttgart – Lille"),
    ("So 06.12.", "18.00", "Handball-EM: Deutschland – Serbien (Bratislava)"),
    ("Di 08.12.", "18.00", "Handball-EM: Deutschland – Slowakei (Bratislava)"),
    ("So 13.12.", "12.15", "Biathlon: Massenstart Frauen, Le Grand-Bornand"),
    ("Fr 11.12.", "20.00", "Darts-WM: Eröffnung im Alexandra Palace (London)"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 200, yy + 29, t, 20, "sans", False, GREY)  # was MX+185: date ink touched the time

    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Alle Zeiten in MEZ. Tabellenstand nach dem 11. Spieltag. Ergebnisse des 12. Spieltags, des DFB-Pokals und der Handball-EM (Schweden, Serbien) stehen noch aus — sie erscheinen in VOL.8."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1740
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　LESEVERSTEHEN", 25)
e.bridge("Lee el artículo de la página 4 y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "B", "So 13.12., 17.30 Uhr",
     "Wann ist das Topspiel Hoffenheim gegen Bayern? A. Freitag, 11. Dezember · B. Sonntag, 13. Dezember, 17.30 Uhr · C. Samstag, 12. Dezember", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "24 puntos",
     "Wer führt die Tabelle an? A. Bayern · B. Freiburg · C. Dortmund", size=22, gap=8)
e.ex("B1", "Opción múltiple", "B", "10 puntos",
     "Wie viele Punkte hat Dortmund in der Champions League? A. 8 · B. 10 · C. 6", size=22, gap=8)
e.ex("B1", "Opción múltiple", "A", "contra Eslovaquia",
     "Gegen wen endet die Vorrunde der Handball-EM? A. gegen die Slowakei · B. gegen Schweden · C. gegen Serbien", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "nueve alemanes",
     "Wie viele Deutsche sind erstmals bei der Darts-WM dabei? A. acht · B. fünf · C. mindestens neun", size=22, gap=8)
e.head("B　DIE WÖRTER", 25)
e.match_set("B1", "Emparejamiento",
            ["die Vorrunde", "die Hauptrunde", "der Massenstart", "der Titelverteidiger"],
            ["ein Rennen, bei dem alle zusammen starten",
             "die erste Runde eines Turniers",
             "der Sieger vom letzten Mal",
             "die zweite Runde, mit den besten Teams"],
            ["b", "d", "a", "c"],
            ["primera ronda: b", "segunda ronda: d", "todos empiezan: a", "último ganador: c"],
            instr="Relaciona")
e.head("C　KOMPARATIV", 25)
e.bridge("Completa con el comparativo (la forma base está entre paréntesis).")
e.ex("B1", "Texto con huecos", "mehr", "24 > 23",
     "Dortmund hat ___ (viel) Punkte als Bayern.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto con huecos", "später", "17.30 > 15.30",
     "Hoffenheim gegen Bayern beginnt ___ (spät) als Mainz gegen Freiburg.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto con huecos", "früher", "los dardos antes del partido destacado",
     "Die Darts-WM startet ___ (früh) als das Topspiel Hoffenheim gegen Bayern.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto con huecos", "mehr", "10 > 8",
     "In der Champions League hat Dortmund ___ (viel) Punkte als Bayern.", instr="Completa", size=22, gap=8)
e.head("D　DIE UHRZEITEN", 25)
e.bridge("Lee el calendario de arriba y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "A", "Fr 20.30 Uhr",
     "HSV–Schalke ist am Freitag um... A. 20.30 Uhr · B. 18.00 Uhr · C. 15.30 Uhr", size=22, gap=8)
e.ex("B1", "Opción múltiple", "B", "Sa 18.30 Uhr",
     "Gladbach–Frankfurt ist am Samstag um... A. 15.30 Uhr · B. 18.30 Uhr · C. 20.30 Uhr", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "Di 18.00 Uhr",
     "Deutschland–Slowakei (Handball) ist am Dienstag um... A. 20.30 Uhr · B. 15.30 Uhr · C. 18.00 Uhr", size=22, gap=8)
e.ex("B1", "Opción múltiple", "A", "So 15.30 Uhr",
     "Mainz–Freiburg ist am Sonntag um... A. 15.30 Uhr · B. 17.30 Uhr · C. 19.30 Uhr", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "So 19.30 Uhr",
     "Bremen–Leverkusen ist am Sonntag um... A. 15.30 Uhr · B. 17.30 Uhr · C. 19.30 Uhr", size=22, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
