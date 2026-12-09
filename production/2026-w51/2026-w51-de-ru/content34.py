# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("KULTUR", "Die Lucerna", "A2 → B1　Vierter Advent, Glühwein & die längste Nacht")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Vierter Advent, Glühwein und die längste Nacht", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2 → B1")
f.para("Der vierte Advent ist der hellste Sonntag des Jahres: Am Sonntag, dem 20. Dezember, brennen alle vier Kerzen auf dem Adventskranz. Der Advent 2026 ist mit 26 Tagen vergleichsweise kurz — nur vier Tage später, am Donnerstag, dem 24. Dezember, ist schon Heiligabend.")
f.para("Und was kostet der Glühwein? Eine Tasse (0,2 Liter) kostet 2026 im bundesweiten Durchschnitt etwa 4,60 Euro. In München werden an einzelnen Ständen bis zu 7,50 Euro fällig — plus Pfand. In Berlin kostet eine Tasse an touristischen Brennpunkten ebenfalls bis zu 7,50 Euro. Die Linke fordert einen Preisdeckel von maximal drei Euro für Glühwein, Punsch und Bratwurst.")
f.para("Die großen Weihnachtsmärkte laufen noch bis zum 23. oder 24. Dezember: Nürnberg und Dresden haben bis Heiligabend, dem 24. Dezember, 14 Uhr geöffnet, Köln bis zum 23. Dezember. Wer noch Geschenke sucht, hat also nur noch wenige Tage Zeit.")
f.para("Einen Tag nach dem vierten Advent, am Montag, dem 21. Dezember, um 21:50 Uhr, ist die Wintersonnenwende: der kürzeste Tag und die längste Nacht des Jahres. Danach werden die Tage wieder länger — das Licht kehrt zurück.")
f.para("Kino der Woche: Am Mittwoch, dem 16. Dezember, kommt „Avengers: Doomsday“ in die deutschen Kinos — mit Robert Downey Jr. als Doctor Doom. Am Donnerstag, dem 17. Dezember, folgt „Dune: Part Three“, das Finale der Dune-Trilogie. Vorpremieren von „Dune“ laufen teils schon am Dienstag, dem 15. Dezember.")
f.para("Und der Weihnachtsbaum? Die Nordmanntanne kostet 25 bis 33 Euro je Meter — ein Baum von zwei Metern also 50 bis 66 Euro. Wer den Baum erst in dieser Woche kauft, zahlt den vollen Preis — aber der Baum ist dann auch am frischesten.")
f.gloss("der Preisdeckel: максимальная цена, установленная государством · der Brennpunkt: место, где много туристов · das Pfand: деньги, которые возвращают за кружку · die Wintersonnenwende: самый короткий день в году · frisch: совсем новый, не старый.")
f.end_report()

# col 2: market image (below the article flow; dynamic y so it never overlaps the flow)
ix2 = COLX[2]
iy3 = f.y + 20
image(p, "weihnachtsmarkt1930.jpg", ix2, iy3, CW, 200)
cy3 = caption(p, ix2, iy3 + 200, CW,
        "Weihnachtsmarkt um 1930: Stände, Lichter, Menschen — der Markt war schon vor fast 100 Jahren ein Fest.",
        "Bild: Wilhelm Ritter, um 1930 — public domain")
print("P3 image at", iy3, "ends", cy3)

# col 3: facts + vocab + Und Sie + Tipp (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
facts = ["Vier Kerzen brennen am 20. Dezember auf dem Adventskranz.",
         "Glühwein kostet im Schnitt 4,60 Euro — in München bis zu 7,50 Euro.",
         "Wintersonnenwende: Montag, 21. Dezember, 21:50 Uhr."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "VIERTER ADVENT", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 facts ends", sy3 + sh)
words = ["der Adventskranz — венок с четырьмя свечами",
         "der Glühwein — тёплое вино с пряностями",
         "der Preisdeckel — максимальная цена",
         "die Wintersonnenwende — самый короткий день",
         "das Pfand — деньги обратно за кружку",
         "der Brennpunkt — место, где много туристов"]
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
etvous = "А вы? Вы пьёте глинтвейн на рождественской ярмарке? Сколько он стоит там, где вы живёте? Напишите два предложения по-немецки!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 undsie ends", ey3 + eh)
tipp = "Tipp: Wer „Dune: Part Three“ sehen will — Vorpremieren laufen teils schon am Dienstag, dem 15. Dezember. Der Kinostart ist am Donnerstag, dem 17. Dezember."
sy3 = ey3 + eh + 26
sh = 45 + 33 + 30.53 * len(wrap(tipp, "serif", False, 21.5, CW - 44))
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER TIPP", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, tipp, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = cy3 + 26  # below the market image+caption
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на странице 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　RICHTIG ODER FALSCH?", 25)
e.bridge("Решите: верно или неверно?")
e.ex("A2", "Верно или неверно", "Richtig", "20. Dezember",
     "Der vierte Advent ist am 20. Dezember.", instr="Решите", size=22, gap=8)
e.ex("A2", "Верно или неверно", "Falsch", "4,60 Euro",
     "Glühwein kostet im Schnitt 7,50 Euro.", instr="Решите", size=22, gap=8)
e.ex("A2", "Верно или неверно", "Richtig", "21 декабря, 21:50",
     "Die Wintersonnenwende ist am 21. Dezember um 21:50 Uhr.", instr="Решите", size=22, gap=8)
e.ex("B1", "Верно или неверно", "Falsch", "три евро",
     "Die Linke fordert einen Preisdeckel von fünf Euro.", instr="Решите", size=22, gap=8)
e.ex("A2", "Верно или неверно", "Richtig", "17. Dezember",
     "„Dune: Part Three“ startet am 17. Dezember.", instr="Решите", size=22, gap=8)
e.head("B　WÖRTER AUS DEM TEXT", 25)
e.bridge("Дополните из рамки.")
e.para("Adventskranz · Glühwein · Preisdeckel · Wintersonnenwende · Pfand", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Заполнение пропусков", "Adventskranz", "четыре свечи",
     "Am 20. Dezember brennen vier Kerzen auf dem ___.", instr="Дополните", size=22, gap=8)
e.ex("A2", "Заполнение пропусков", "Glühwein", "тёплое вино",
     "Auf dem Weihnachtsmarkt trinkt man ___.", instr="Дополните", size=22, gap=8)
e.ex("A2", "Заполнение пропусков", "Preisdeckel", "самая высокая цена",
     "Die Linke fordert einen ___ von drei Euro.", instr="Дополните", size=22, gap=8)
e.ex("A2", "Заполнение пропусков", "Wintersonnenwende", "самый короткий день",
     "Die ___ ist der kürzeste Tag des Jahres.", instr="Дополните", size=22, gap=8)
e.ex("A2", "Заполнение пропусков", "Pfand", "деньги обратно",
     "Für die Tasse zahlt man ___ — man bekommt es zurück.", instr="Дополните", size=22, gap=8)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Выберите правильный ответ.")
e.ex("A2", "Выбор ответа", "B", "4,60 Euro",
     "Eine Tasse Glühwein kostet im Schnitt... A. 3 Euro · B. 4,60 Euro · C. 7,50 Euro", size=22, gap=8)
e.ex("A2", "Выбор ответа", "A", "Нюрнберг и Дрезден",
     "Welche Märkte haben bis Heiligabend 14 Uhr geöffnet? A. Nürnberg und Dresden · B. Köln und München · C. Berlin und Hamburg", size=22, gap=8)
e.ex("B1", "Выбор ответа", "C", "26 дней",
     "Wie lang ist der Advent 2026? A. 24 Tage · B. 28 Tage · C. 26 Tage", size=22, gap=8)
e.ex("A2", "Выбор ответа", "A", "16. Dezember",
     "„Avengers: Doomsday“ startet am... A. 16.12. · B. 17.12. · C. 15.12.", size=22, gap=8)
e.head("D　SÄTZE BAUEN", 25)
e.bridge("Упорядочите слова!")
e.ex("A2", "Построение предложений", "Am 20. Dezember ist der vierte Advent.", "глагол на втором месте",
     "am 20. Dezember / ist / der vierte Advent → ___", instr="Упорядочите", size=22, gap=8)
e.ex("B1", "Построение предложений", "Die Kerzen leuchten in der dunklen Jahreszeit.", "подлежащее-сказуемое-дополнение",
     "die Kerzen / leuchten / in der dunklen Jahreszeit → ___", instr="Упорядочите", size=22, gap=8)
e.ex("A2", "Построение предложений", "Am 21. Dezember ist die Wintersonnenwende.", "глагол на втором месте",
     "am 21. Dezember / ist / die Wintersonnenwende → ___", instr="Упорядочите", size=22, gap=8)
e.ex("B1", "Построение предложений", "Nach der Wintersonnenwende werden die Tage länger.", "werden + прилагательное: изменение состояния",
     "nach der Wintersonnenwende / werden / die Tage / länger → ___", instr="Упорядочите", size=22, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "Die Lucerna", "LEVEL B1　Bundesliga, Handball-EM & Biathlon")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Dortmund bleibt vorn — und die Handballerinnen träumen vom Finale", 32)
f.byline("Von der Lucerna-Sportredaktion　Leseniveau: B1")
f.para("Der 12. Spieltag ist gespielt — mit 27 Toren in neun Spielen. Dortmund gewann das Derby auf Schalke mit 1:0 und bleibt Tabellenführer mit 27 Punkten. Bayern gewann gegen Paderborn mit 1:0 und hat 26 Punkte. Leverkusen gewann gegen Gladbach mit 3:1 (25 Punkte), Freiburg spielte gegen Hoffenheim 1:1 (24 Punkte). Elversberg gewann gegen Stuttgart mit 5:2, Leipzig verlor gegen Mainz mit 1:3.")
f.para("DFB-Pokal: Das Achtelfinale brachte zwei große Überraschungen. Frankfurt gewann gegen Dortmund mit 5:2 — Younes Ebnoutalib schoss drei Tore. Leipzig gewann in Leverkusen mit 5:4 nach Verlängerung. Bayern gewann gegen Hertha mit 6:1, Stuttgart gegen Dresden mit 2:1, Kiel gegen Köln mit 5:2, Darmstadt in Gladbach mit 2:1. Auch Freiburg und Augsburg sind weiter. Das Viertelfinale wird erst im Februar 2027 gespielt.")
f.para("Handball-EM der Frauen: Deutschland gewann beide Vorrundenspiele in Bratislava — 29:23 gegen Schweden und 33:13 gegen Serbien. Der Gruppensieg ist schon sicher, die Hauptrunde in Kattowitz erreicht. Am Dienstag, dem 8. Dezember, spielt Deutschland noch gegen die Slowakei (18 Uhr). Die Hauptrunde beginnt am Freitag, dem 11. Dezember. Halbfinale: 18. Dezember, Finale: 20. Dezember.")
f.para("Champions League: Am Dienstag, dem 8. Dezember, spielen Bayern gegen Slavia Prag und Man. United gegen Leipzig (21 Uhr). Am Mittwoch, dem 9. Dezember, Dortmund gegen Inter und Stuttgart gegen Lille. Stand nach dem 5. Spieltag: Dortmund 10, Bayern 8, Stuttgart 7, Leipzig 6.")
f.para("Biathlon: In Hochfilzen wurde Philipp Nawrath Zweiter im Sprint, Janina Hettich-Walz Dritte in der Verfolgung — das erste Damen-Podium der Saison. Die Staffeln gewannen Frankreich (Frauen) und Norwegen (Männer). Nächste Station: Le Grand-Bornand, 10. bis 13. Dezember.")
f.gloss("der Tabellenführer: команда на 1-м месте · die Verlängerung: 30 дополнительных минут после 90 минут · das Podium: места 1, 2 и 3 · der Massenstart: все стартуют вместе · der Zwischenstand: текущий счёт.")
f.end_report()

# col 3: kopfball image + Und Sie
bx = COLX[3]
image(p, "kopfball.jpg", bx, 200, CW, 470)
cy3 = caption(p, bx, 670, CW, "Kopfball im Spiel: So sieht ein Duell in der Luft aus — um jeden Ball wird gekämpft. Am Samstag heißt das Topspiel Leipzig gegen Dortmund. (Seite 4)",
              "Foto: DVIDS (Armed Forces Soccer Championship, Destin, Florida, 2010) — public domain")
ey3 = cy3 + 26
etvous = "А вы? Dortmund или Bayern — кто станет осенним чемпионом? А кто выиграет чемпионат Европы по гандболу? Напишите два предложения по-немецки!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- results + fixture table (full width) ----
ty = 1140
p.text(MX, ty, "DIE ERGEBNISSE　(12. Spieltag & DFB-Pokal)", 26, "sans", True, OLIVE)
rows = [
    ("Fr 04.12.", "20.30", "Bundesliga: Bayern – Paderborn 1:0"),
    ("Sa 05.12.", "15.30", "Bundesliga: Leipzig – Mainz 1:3 · Leverkusen – Gladbach 3:1 · Freiburg – Hoffenheim 1:1"),
    ("Sa 05.12.", "15.30", "Bundesliga: Augsburg – Köln 2:0 · Union – Hamburg 1:2"),
    ("Sa 05.12.", "18.30", "Bundesliga: Frankfurt – Bremen 2:1"),
    ("So 06.12.", "15.30", "Bundesliga: Schalke – Dortmund 0:1"),
    ("So 06.12.", "17.30", "Bundesliga: Elversberg – Stuttgart 5:2"),
    ("Di 01.12.", "18.00", "DFB-Pokal: Stuttgart – Dresden 2:1 · Kiel – Köln 5:2"),
    ("Di 01.12.", "20.45", "DFB-Pokal: Bayern – Hertha 6:1 · Gladbach – Darmstadt 1:2"),
    ("Mi 02.12.", "18.00", "DFB-Pokal: Leverkusen – Leipzig 4:5 n. V. · Kaiserslautern – Freiburg 1:2"),
    ("Mi 02.12.", "20.45", "DFB-Pokal: Frankfurt – Dortmund 5:2 · Bochum – Augsburg 1:2"),
    ("So 13.12.", "17.30", "Bundesliga, 13. Spieltag: Hoffenheim – Bayern (Vorschau)"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 200, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Alle Zeiten in MEZ. Tabellenstand nach dem 12. Spieltag: Dortmund 27, Bayern 26, Leverkusen 25, Freiburg 24, Leipzig 22."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1740
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на странице 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　LESEVERSTEHEN", 25)
e.bridge("Прочитайте статью на странице 4 и выберите правильный ответ.")
e.ex("B1", "Выбор ответа", "A", "27 очков",
     "Wie viele Punkte hat Dortmund nach dem 12. Spieltag? A. 27 · B. 24 · C. 26", size=22, gap=8)
e.ex("B1", "Выбор ответа", "B", "5:2",
     "Elversberg gewann gegen Stuttgart... A. 1:0 · B. 5:2 · C. 3:1", size=22, gap=8)
e.ex("B1", "Выбор ответа", "C", "Frankfurt 5:2",
     "Wer gewann im DFB-Pokal gegen Dortmund? A. Bayern · B. Leipzig · C. Frankfurt", size=22, gap=8)
e.ex("B1", "Выбор ответа", "A", "29:23 и 33:13",
     "Deutschland gewann bei der Handball-EM... A. 29:23 und 33:13 · B. 33:13 und 29:23 · C. 23:29 und 13:33", size=22, gap=8)
e.ex("B1", "Выбор ответа", "C", "второй в спринте",
     "Philipp Nawrath wurde in Hochfilzen... A. Erster · B. Dritter · C. Zweiter", size=22, gap=8)
e.head("B　DIE WÖRTER", 25)
e.match_set("B1", "Подберите слова",
            ["der Tabellenführer", "die Verlängerung", "das Podium", "der Massenstart"],
            ["ein Rennen, bei dem alle zusammen starten",
             "das Team auf Platz 1 der Tabelle",
             "die Plätze 1, 2 und 3",
             "30 Minuten extra nach 90 Minuten"],
            ["b", "d", "c", "a"],
            ["1-е место: b", "дополнительное время: d", "места 1–3: c", "все стартуют: a"],
            instr="Сопоставьте")
e.head("C　KOMPARATIV", 25)
e.bridge("Дополните, используя сравнительную степень (основная форма — в скобках).")
e.ex("B1", "Заполнение пропусков", "mehr", "27 > 26",
     "Dortmund hat ___ (viel) Punkte als Bayern.", instr="Дополните", size=22, gap=8)
e.ex("B1", "Заполнение пропусков", "später", "18.30 > 15.30",
     "Leipzig gegen Dortmund beginnt ___ (spät) als Dortmund gegen Augsburg.", instr="Дополните", size=22, gap=8)
e.ex("B1", "Заполнение пропусков", "früher", "Гамбург–Шальке раньше топ-матча",
     "Hamburg gegen Schalke beginnt ___ (früh) als Hoffenheim gegen Bayern.", instr="Дополните", size=22, gap=8)
e.ex("B1", "Заполнение пропусков", "mehr", "5:2 > 1:0",
     "In Elversberg fielen ___ (viel) Tore als in München.", instr="Дополните", size=22, gap=8)
e.head("D　DIE ERGEBNISSE", 25)
e.bridge("Прочитайте таблицу выше и выберите правильный ответ.")
e.ex("B1", "Выбор ответа", "A", "Bayern – Paderborn 1:0",
     "Bayern gewann gegen Paderborn... A. 1:0 · B. 2:0 · C. 1:1", size=22, gap=8)
e.ex("B1", "Выбор ответа", "B", "Leipzig – Mainz 1:3",
     "Leipzig verlor gegen Mainz... A. 1:0 · B. 1:3 · C. 3:1", size=22, gap=8)
e.ex("B1", "Выбор ответа", "C", "Леверкузен – Лейпциг 4:5 (доп. время)",
     "Leverkusen verlor gegen Leipzig... A. 4:3 · B. 5:2 · C. 4:5 n. V.", size=22, gap=8)
e.ex("B1", "Выбор ответа", "A", "Kiel – Köln 5:2",
     "Kiel gewann gegen Köln... A. 5:2 · B. 2:1 · C. 6:1", size=22, gap=8)
e.ex("B1", "Выбор ответа", "C", "33:13",
     "Deutschland gewann gegen Serbien... A. 29:23 · B. 22:22 · C. 33:13", size=22, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
