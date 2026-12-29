# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("KULTUR", "Die Lucerna", "A2→B1級　市集、童話電影與報佳音兒童")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Letzte Runde auf dem Weihnachtsmarkt", 32)
f.byline("Lucerna 編輯部　閱讀程度： A2 → B1")
f.para("Diese Woche ist die letzte Woche der Weihnachtsmärkte. In Köln endet der Markt am Dom am Mittwoch, dem 23. Dezember. In Nürnberg, Dresden und München ist am Donnerstag, dem 24. Dezember, um 14 Uhr Schluss. Nur in Berlin geht es länger: am Gendarmenmarkt bis zum 31. Dezember.")
f.para("Und was kostet der Glühwein? Eine Tasse kostet 2026 im Durchschnitt etwa 4,60 Euro. In Dresden und Köln sind es oft 5 Euro — plus 5 Euro Pfand für die Tasse. In München kostet eine Tasse oft 5 bis 7 Euro. Fünf Euro sind der neue Normalpreis, sagen viele.")
f.para("Zu Hause läuft der Fernseher: „Drei Haselnüsse für Aschenbrödel“ läuft in dieser Weihnachtszeit fast zwanzigmal. An Heiligabend um 11.35 Uhr im Ersten und um 20.15 Uhr im WDR. Auch am 25., 26. und 27. Dezember läuft der Film wieder — ein echtes Ritual.")
f.para("Kino der Woche: Am Mittwoch, dem 23. Dezember, startet „Jumanji: Open World“. Eine Woche vorher kämpften schon „Avengers: Doomsday“ und „Dune: Part Three“ um die Zuschauer — die Fans nennen das „Dunesday“. Die ersten Schätzungen von InsideKino: „Jumanji: Open World“ erreichte bis Sonntag rund 487.500 Besucher. „Avengers: Doomsday“ blieb vorn und steht bei rund 2,53 Millionen Besuchern, „Dune: Part Three“ bei rund 1,19 Millionen.")
f.para("Und die Sternsinger? Kinder mit Kronen ziehen Anfang Januar von Haus zu Haus und sammeln Geld für Kinder in Not. Am Dienstag, dem 29. Dezember, ist die große Eröffnung in Münster — mit etwa 1.000 Sternsingern. Diese Woche üben die Gruppen und probieren ihre Kostüme.")
f.para("Auf die Tür schreiben die Sternsinger mit Kreide: 20*C+M+B+27. Das heißt auf Latein: Christus segne dieses Haus. Die Zahlen 20 und 27 stehen für das neue Jahr 2027, die Sterne für den Stern von Bethlehem — ein Segen für alle im Haus.")
f.para("Auch „Sissi“ gehört zu Weihnachten: RTL zeigt die drei Filme in diesem Jahr schon ab Mittwoch, dem 23. Dezember, um 20.15 Uhr — an Heiligabend folgt die Fortsetzung. Das ZDF zeigt an Heiligabend um 15 Uhr den neuen Märchenfilm „Der magische Apfel“. Alt oder neu: Hauptsache, die ganze Familie schaut zusammen.")
f.gloss("der Durchschnitt：平均值 · das Pfand：杯子的押金，退杯時可以拿回來 · das Ritual：每年照例做的事 · die Krone：國王戴的金色帽子（王冠） · der Segen：來自上帝的美好祝福。")
f.end_report()

ix2 = COLX[2]
iy3 = 560  # fixed: article cols 0-1 run to 1560
image(p, "dresden-stallhof.jpg", ix2, iy3, CW, 500)
cy3 = caption(p, ix2, iy3 + 500, CW,
        "Weihnachtsmarkt im Stallhof in Dresden: Bis Heiligabend um 14 Uhr ist hier noch geöffnet.",
        "Foto: Leonhard Lenz, 2025 — CC0")
print("P3 image at", iy3, "ends", cy3)

ix = COLX[3]
facts = ["Köln: Markt am Dom bis 23. Dezember.",
         "Glühwein im Schnitt 4,60 Euro — plus Pfand.",
         "Sternsinger-Eröffnung: 29. Dezember in Münster."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LETZTE WOCHE", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 facts ends", sy3 + sh)
words = ["der Weihnachtsmarkt — 十二月的市集",
         "der Glühwein — 加了香料的熱紅酒",
         "das Pfand — 退杯時拿回的押金",
         "das Märchen — 古老而美麗的故事",
         "der Sternsinger — 戴著王冠的兒童",
         "die Kreide — 用來在門上寫字的粉筆"]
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
etvous = "你呢？你還會去聖誕市集嗎？你在那裡喝什麼、吃什麼？用德語寫兩句！"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "你呢？", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 undsie ends", ey3 + eh)
tipp = "Tipp: „Aschenbrödel“ an Heiligabend — 11.35 Uhr im Ersten, 20.15 Uhr im WDR. Wer den Film verpasst, sieht ihn am 25., 26. oder 27. Dezember wieder."
sy3 = ey3 + eh + 26
sh = 45 + 33 + 30.53 * len(wrap(tipp, "serif", False, 21.5, CW - 44))
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER TIPP", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, tipp, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", sy3 + sh)

ey = 1720  # fixed below article columns
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　RICHTIG ODER FALSCH?", 25)
e.bridge("判斷：正確還是錯誤？")
e.ex("A2", "判斷對錯", "Richtig", "23. Dezember",
     "Der Kölner Markt am Dom endet am 23. Dezember.", instr="判斷", size=22, gap=8)
e.ex("A2", "判斷對錯", "Falsch", "4.60歐元",
     "Glühwein kostet im Schnitt 7 Euro.", instr="判斷", size=22, gap=8)
e.ex("A2", "判斷對錯", "Richtig", "將近二十次",
     "„Aschenbrödel“ läuft fast zwanzigmal.", instr="判斷", size=22, gap=8)
e.ex("B1", "判斷對錯", "Falsch", "29. Dezember, Münster",
     "Die Sternsinger-Eröffnung ist am 24. Dezember in Berlin.", instr="判斷", size=22, gap=8)
e.ex("A2", "判斷對錯", "Richtig", "23. Dezember",
     "„Jumanji: Open World“ startet am 23. Dezember.", instr="判斷", size=22, gap=8)
e.head("B　WÖRTER AUS DEM TEXT", 25)
e.bridge("從框中選詞填空。")
e.para("Weihnachtsmarkt · Glühwein · Pfand · Märchen · Sternsinger · Kreide", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "完形填空", "Weihnachtsmarkt", "十二月的市集",
     "Im Dezember geht man auf den ___.", instr="填空", size=22, gap=8)
e.ex("A2", "完形填空", "Glühwein", "熱紅酒",
     "Auf dem Markt trinkt man heißen ___.", instr="填空", size=22, gap=8)
e.ex("A2", "完形填空", "Pfand", "退回押金",
     "Für die Tasse zahlt man ___ — man bekommt es zurück.", instr="填空", size=22, gap=8)
e.ex("A2", "完形填空", "Sternsinger", "戴王冠的兒童",
     "Ein ___ trägt eine Krone und sammelt Geld.", instr="填空", size=22, gap=8)
e.ex("A2", "完形填空", "Kreide", "寫在門上",
     "Die Sternsinger schreiben mit ___ an die Tür.", instr="填空", size=22, gap=8)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("選出正確答案。")
e.ex("A2", "選擇題", "B", "4.60歐元",
     "Eine Tasse Glühwein kostet im Schnitt... A. 3 Euro · B. 4,60 Euro · C. 7 Euro", size=22, gap=8)
e.ex("A2", "選擇題", "A", "Berlin",
     "Wo ist der Markt bis 31. Dezember offen? A. in Berlin · B. in Köln · C. in Dresden", size=22, gap=8)
e.ex("B1", "選擇題", "C", "1.000",
     "Wie viele Sternsinger kommen nach Münster? A. 100 · B. 500 · C. etwa 1.000", size=22, gap=8)
e.ex("A2", "選擇題", "A", "11.35 Uhr",
     "„Aschenbrödel“ läuft an Heiligabend im Ersten um... A. 11.35 Uhr · B. 20.15 Uhr · C. 14 Uhr", size=22, gap=8)
e.head("D　SÄTZE BAUEN", 25)
e.bridge("把詞語排成正確的句子！")
e.ex("A2", "造句", "Am 23. Dezember endet der Markt in Köln.", "動詞在第二位",
     "am 23. Dezember / endet / der Markt in Köln → ___", instr="排序", size=22, gap=8)
e.ex("B1", "造句", "Die Kinder singen vor den Häusern.", "主詞—動詞—受詞",
     "die Kinder / singen / vor den Häusern → ___", instr="排序", size=22, gap=8)
e.ex("A2", "造句", "Am 29. Dezember ist die Eröffnung in Münster.", "動詞在第二位",
     "am 29. Dezember / ist / die Eröffnung in Münster → ___", instr="排序", size=22, gap=8)
e.ex("B1", "造句", "Nach Weihnachten werden die Tage länger.", "werden＋形容詞：狀態改變",
     "nach Weihnachten / werden / die Tage / länger → ___", instr="排序", size=22, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "Die Lucerna", "B1級　冬歇期、手球與四跳台")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Winterpause in der Bundesliga — die Schanze ruft", 32)
f.byline("Lucerna 體育編輯部　閱讀程度： B1")
f.para("Kein Fußball an Weihnachten: Die Bundesliga macht Winterpause. Der 14. Spieltag vom 18. bis 20. Dezember war der letzte des Jahres — Bayern gegen Bremen am Freitag, Leipzig gegen Dortmund am Samstag. Leverkusen führt die Weihnachtstabelle mit 31 Punkten an, vor Freiburg und Dortmund (je 30) und Bayern (29). Weiter geht es erst am Freitag, dem 8. Januar 2027.")
f.para("Nach dem 13. Spieltag war es oben ganz eng: Dortmund 30 Punkte, Leverkusen 28, Freiburg 27, Bayern 26 — nur vier Punkte zwischen Platz eins und vier.")
f.para("Handball-EM der Frauen: Halbfinale am Freitag, dem 18. Dezember, Finale am Sonntag, dem 20. Dezember, in Kattowitz. Deutschland schlug im Halbfinale Ungarn 29:25. Im Finale gewann Frankreich 28:18 gegen Deutschland — Silber für Deutschland.")
f.para("Darts-WM in London: Neun Deutsche waren dabei — so viele wie nie. Die erste Runde lief vom 11. bis 19. Dezember, die zweite Runde bis zum 23. Dezember. Schindler (3:0 gegen Sedláček), Springer (3:1 gegen Arihara) und Hopp (3:0 gegen Nijman) stehen in Runde drei. An Weihnachten ist Pause, am Sonntag, dem 27. Dezember, geht es mit der dritten Runde weiter.")
f.para("Und dann die Schanze: Am Sonntag, dem 27. Dezember, um 19 Uhr ist die Eröffnung der Vierschanzentournee in Oberstdorf. Neu in diesem Jahr: Die Frauen springen erstmals an allen vier Orten mit — Oberstdorf, Garmisch-Partenkirchen, Innsbruck und Bischofshofen.")
f.para("Am Sonntag, dem 20. Dezember, wurden in Baden-Baden die Sportler des Jahres geehrt — zum 80. Mal. Die Sieger: Alexander Zverev (Tennis), Emma Aicher (Ski alpin) und die Hockey-Männer als Mannschaft des Jahres.")
f.gloss("die Winterpause：聯賽在冬天的休賽期 · der Tabellenführer：積分榜第一名的隊伍 · die Schanze：跳台滑雪用的大跳台 · die Eröffnung：隆重的開幕 · erstmals：第一次、首次。")
f.end_report()

bx = COLX[3]
image(p, "kopfball.jpg", bx, 200, CW, 470)
cy3 = caption(p, bx, 670, CW, "Kopfball im Spiel: In der Bundesliga ist jetzt Winterpause — weiter geht es am 8. Januar 2027. (Seite 4)",
              "Foto: DVIDS (Armed Forces Soccer Championship, Destin, Florida, 2010) — public domain")
ey3 = cy3 + 26
etvous = "你呢？聖誕節你看運動比賽嗎——飛鏢、籃球還是跳台滑雪？用德語寫兩句！"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "你呢？", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "DER SPORTKALENDER　(21. bis 27. Dezember)", 26, "sans", True, OLIVE)
rows = [
    ("Mo 21.12.", "abends", "Darts-WM, 2. Runde: Martin Schindler spielt in London"),
    ("Di 22.12.", "ganztags", "Handball-Bundesliga, 18. Spieltag (auch am 23. Dezember)"),
    ("Mi 23.12.", "19.00", "Weihnachtssingen: Union Berlin im Stadion An der Alten Försterei"),
    ("Mi 23.12.", "ganztags", "Darts-WM: Ende der 2. Runde — dann Weihnachtspause"),
    ("Do 24.12.", "—", "Heiligabend: kein Sport, alle Ligen pausieren"),
    ("Fr 25.12.", "—", "1. Weihnachtsfeiertag: Darts-Pause bis 26. Dezember"),
    ("Sa 26.12.", "15.00", "Basketball: Phoenix Hagen gegen Bayern München"),
    ("So 27.12.", "ganztags", "Basketball: Hamburg Towers gegen ALBA Berlin"),
    ("So 27.12.", "ganztags", "Darts-WM, 3. Runde: Neustart nach der Pause"),
    ("So 27.12.", "19.00", "Vierschanzentournee: Eröffnung in Oberstdorf"),
    ("Fr 08.01.", "abends", "Bundesliga, 15. Spieltag: Neustart nach der Winterpause"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 200, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Alle Zeiten in MEZ. Tabelle nach dem 13. Spieltag: Dortmund 30, Leverkusen 28, Freiburg 27, Bayern 26. Ergebnisse des 14. Spieltags: siehe oben."
p.para(MX, yy + 29, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1740
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　LESEVERSTEHEN", 25)
e.bridge("讀第4版的文章，選出正確答案。")
e.ex("B1", "選擇題", "A", "30分",
     "Wie viele Punkte hatte Dortmund nach dem 13. Spieltag? A. 30 · B. 26 · C. 28", size=22, gap=8)
e.ex("B1", "選擇題", "B", "8. Januar 2027",
     "Die Bundesliga startet wieder am... A. 27. Dezember · B. 8. Januar 2027 · C. 1. Januar 2027", size=22, gap=8)
e.ex("B1", "選擇題", "C", "Oberstdorf",
     "Die Vierschanzentournee beginnt in... A. Innsbruck · B. Garmisch · C. Oberstdorf", size=22, gap=8)
e.ex("B1", "選擇題", "A", "九人",
     "Wie viele Deutsche waren bei der Darts-WM? A. neun · B. fünf · C. zwölf", size=22, gap=8)
e.ex("B1", "選擇題", "C", "四站都有女子組",
     "Neu bei der Tournee: A. ein fünfter Ort · B. kein Schnee · C. Frauen an allen vier Orten", size=22, gap=8)
e.head("B　DIE WÖRTER", 25)
e.match_set("B1", "詞語配對",
            ["die Winterpause", "der Tabellenführer", "die Schanze", "die Eröffnung"],
            ["der große Hügel für Skispringer",
             "die Pause der Liga im Winter",
             "der feierliche Anfang",
             "das Team auf Platz 1 der Tabelle"],
            ["b", "d", "a", "c"],
            ["休賽期：b", "第一名：d", "跳台：a", "開幕：c"],
            instr="配對")
e.head("C　KOMPARATIV", 25)
e.bridge("填入比較級（括號裡是原形）。")
e.ex("B1", "完形填空", "mehr", "30 > 26",
     "Dortmund hatte ___ (viel) Punkte als Bayern.", instr="填空", size=22, gap=8)
e.ex("B1", "完形填空", "später", "27.12. > 23.12.",
     "Die Tournee-Eröffnung ist ___ (spät) als das Weihnachtssingen.", instr="填空", size=22, gap=8)
e.ex("B1", "完形填空", "früher", "12月21日在12月27日之前",
     "Schindler spielt ___ (früh) als die Skispringer.", instr="填空", size=22, gap=8)
e.ex("B1", "完形填空", "weniger", "26 < 30",
     "Bayern hatte ___ (wenig) Punkte als Dortmund.", instr="填空", size=22, gap=8)
e.head("D　DER KALENDER", 25)
e.bridge("讀上面的行事曆，選出正確答案。")
e.ex("B1", "選擇題", "A", "27. Dezember, 19 Uhr",
     "Die Eröffnung in Oberstdorf ist am... A. 27.12., 19 Uhr · B. 23.12., 19 Uhr · C. 26.12., 15 Uhr", size=22, gap=8)
e.ex("B1", "選擇題", "B", "Hagen – Bayern",
     "Basketball am 26. Dezember: A. Hamburg – Berlin · B. Hagen – Bayern · C. Berlin – Hagen", size=22, gap=8)
e.ex("B1", "選擇題", "C", "第三輪",
     "Darts am 27. Dezember: A. Finale · B. 1. Runde · C. 3. Runde", size=22, gap=8)
e.ex("B1", "選擇題", "A", "19 Uhr",
     "Union Berlin singt am 23. Dezember um... A. 19 Uhr · B. 20.15 Uhr · C. 15 Uhr", size=22, gap=8)
e.ex("B1", "選擇題", "C", "四分",
     "Zwischen Platz eins und vier lagen... A. zwei Punkte · B. zehn Punkte · C. vier Punkte", size=22, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
