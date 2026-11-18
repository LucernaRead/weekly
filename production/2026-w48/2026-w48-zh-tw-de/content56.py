# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5: P5 youth, P6 deep read.
# P5: Hong Kong Christmas (WinterFest, Disneyland, esports finals at Christmasland).
# P6: Nov 23-29 deep read — one week, five big dates, timeline chart.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-de/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P5 · youth
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Jugend", "Lucerna", "第5版　香港聖誕　迪士尼　電競總決賽　Hongkong-Weihnachten und die Esports-Finals")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P5-main")
f.title("香港聖誕，中環先亮燈", 32)
f.para("香港聖誕，從中環開始。香港繽紛冬日巡禮的聖誕小鎮從11月18日開始，一直放到明年1月5日，一共49天，地點在中環皇后像廣場。巨型聖誕樹、燈飾和市集小木屋，全部免費入場，平日下午4點開到晚上11點30分，週末上午11點就開門。")
f.para("想逛街的人不要錯過：九龍灣MegaBox的聖誕音樂館從11月23日開始，一直放到明年1月3日；銅鑼灣白沙道11月27日到29日有氣球預熱活動；city'super的聖誕品味嘉年華在11月29日（週日）登場，地點在國際金融中心商場，中午12點到晚上9點。")
f.gloss("Hongkongs Weihnachten beginnt in Central: Die WinterFest Christmas Town am Statue Square läuft vom 18. Nov. bis 5. Jan. — 49 Tage — freier Eintritt, mit riesigem Baum, Lichtern und Markthütten (werktags 16:00–23:30 Uhr, am Wochenende ab 11:00 Uhr). MegaBox' Weihnachtsmusikhalle öffnet am 23. Nov.; die Whitehead Road in Causeway Bay zeigt ein Ballon-Warm-up vom 27.–29. Nov.; city'super's Weihnachtskarneval landet am 29. Nov. im IFC.")
f.title("迪士尼聖誕繼續，爵士音樂節閉幕", 32)
f.para("香港迪士尼聖誕從11月17日開始，一直放到明年1月3日，一共48天。魔雪奇緣世界有第一個冬日市集，11月19日起，城堡前有新的日間聖誕演出，米奇、米妮和史迪仔一起上台。晚上有聖誕樹亮燈禮，又有飄雪，又有無人機表演。")
f.para("第八屆國泰西九爵士音樂節在11月24日（週二）閉幕，肯尼·基在竹翠公園收尾。音樂節從11月13日開始，第一次橫跨兩個週末，是歷年最大的一次。聖誕音樂會在12月5日、6日還有兩場，喜歡音樂的人不要錯過。")
f.gloss("Hongkong Disneyland Christmas läuft vom 17. Nov. bis 3. Jan. — 48 Tage: der erste Wintermarkt der World of Frozen, eine neue Schloss-Show am Tag ab 19. Nov. und Abende mit Baumbeleuchtung, Schneefall und Drohnen. Das 8. Cathay West Kowloon Jazz Festival schließt am Dienstag, 24. Nov., mit Kenny G im Bamboo Grove Park; die Weihnachtskonzerte kehren am 5.–6. Dez. zurück.")
f.title("耶誕城電競總決賽，11月28日開打", 32)
f.para("喜歡打遊戲的人，新北耶誕城本週有大事：11月27日到29日，耶誕市集結合亞洲電子競技公開賽，有特色店家、聖誕老人見面會和舞台互動；11月28日、29日，《特戰英豪》與《英雄聯盟》總決賽登場。市集每天上午11點到晚上10點。")
f.para("打遊戲也要記得休息：看完比賽，就去市民廣場看主燈秀，燈光每半小時一次，每次5分鐘，亮到晚上11點。11月很熱鬧，出門之前，先列好想看的清單。")
f.gloss("Gamer, aufgepasst: Der Weihnachtsmarkt in Neu-Taipeh (27.–29. Nov., 11:00–22:00 Uhr) gehört zu den Asian Esports Open, und die Finals von Valorant und League of Legends laufen am 28.–29. Nov. Nach den Spielen sieh dir die Hauptlichtshow am Platz an — jede halbe Stunde, jeweils 5 Minuten, bis 23:00 Uhr.")
f.box("練習例子　Übungsbeispiel", [
    ("阿芬想去中環聖誕小鎮，聖誕小鎮從11月18日到明年1月5日。11月18日到30日是13天，12月有31天，1月有5天，加起來一共49天。她選11月29日（週日）那天去，是本期出刊後的第一個週日。", "serif", False, INK, 22, 1.4),
    ("Zahlen üben: 18.–30. Nov. sind 13 Tage, plus 31 im Dezember, plus 5 im Januar = 49 Tage. Sie geht am Sonntag, 29. Nov.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Alles verstanden?", 25)
f.ex("B1", "單選", "B", "Die Christmas Town läuft vom 18. Nov. bis 5. Jan.",
     "中環聖誕小鎮從哪天開始？", opts=["A. 11月17日", "B. 11月18日", "C. 11月23日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Die Christmas Town läuft 49 Tage.",
     "中環聖誕小鎮一共幾天？", opts=["A. 49天", "B. 48天", "C. 45天"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Kenny G schließt das Festival am 24. Nov.",
     "爵士音樂節誰收尾？", opts=["A. 戴安娜·克瑞兒", "B. 科里·黃", "C. 肯尼·基"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Die Esports-Finals spielen am 28.–29. Nov.",
     "耶誕城電競總決賽在哪兩天？", opts=["A. 11月27、28日", "B. 11月28、29日", "C. 11月29、30日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "MegaBox öffnet seine Weihnachtsmusikhalle am 23. Nov.",
     "MegaBox聖誕音樂館從哪天開始？", opts=["A. 11月23日", "B. 11月18日", "C. 11月17日"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Der Karneval ist Sonntag, 29. Nov., im IFC.",
     "city'super聖誕品味嘉年華在哪天？", opts=["A. 11月27日", "B. 11月29日", "C. 12月5日"], size=22.5, gap=8)
f.head("填一填　Lücken füllen", 25)
f.ex("B1", "完成句子", "市集", "World of Frozen veranstaltet seinen ersten Wintermarkt.",
     "魔雪奇緣世界有第一個冬日___。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "亮燈禮", "Die Baumbeleuchtung beschließt den Abend.",
     "晚上有聖誕樹___。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "爵士", "Jazz am Hafen, draußen gratis.",
     "西九音樂節是___音樂節。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "免費", "Die Christmas Town ist frei zugänglich.",
     "中環聖誕小鎮入場是___的。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "總決賽", "Die Esports-Finals spielen am 28.–29. Nov.",
     "11月28、29日，耶誕城有電競___。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "耶誕", "Der Weihnachtsmarkt läuft vom 27.–29. Nov.",
     "新北耶誕城有___市集。", instr="Lückentext", size=22.5, gap=8)
f.head("算一算　Rechne aus", 25)
f.ex("B1", "單選", "B", "17.–30. Nov. sind 14 Tage, plus 31 im Dezember, plus 3 im Januar = 48.",
     "迪士尼聖誕11月17日到明年1月3日，一共幾天？", opts=["A. 38天", "B. 48天", "C. 58天"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "18.–30. Nov. sind 13 Tage, plus 31, plus 5 = 49.",
     "中環聖誕小鎮11月18日到明年1月5日，一共幾天？", opts=["A. 49天", "B. 48天", "C. 45天"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["市集", "亮燈禮", "爵士", "打卡"],
            ["賣東西、逛街的地方", "點亮聖誕樹的儀式", "一種自由的音樂", "拍照標記地點、分享到社群"],
            ["a", "b", "c", "d"],
            ["市集 — ein Markt.",
             "亮燈禮 — die Baumbeleuchtung.",
             "爵士 — Jazzmusik.",
             "打卡 — mit einem Foto in den sozialen Medien einchecken."],
            instr="Zuordnen")
f.end_report()

rx = COLX[3]
image(p, "harbour.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的維多利亞港（資料照片）。香港今昔，海一樣藍。",
        "Foto: Unbekannter Autor — gemeinfrei (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "迪士尼聖誕小檔　Disney-Profil", 25, "sans", True, OLIVE); yy += 56
for t in [
    "日期：11月17日到明年1月3日，一共48天",
    "冬日市集：魔雪奇緣世界，第一個",
    "新演出：11月19日起，城堡前日間演出",
    "亮燈禮：晚上，聖誕樹亮燈、飄雪、無人機",
    "音樂會：11月21、22日和12月5、6日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　Und du?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "你最想看中環聖誕小鎮，還是迪士尼聖誕？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Möchtest du lieber die Christmas Town in Central oder Disneyland Christmas sehen?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 418, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "香港本週節目　Hongkong", 25, "sans", True, OLIVE); yy += 56
for t in [
    "聖誕小鎮：11月18日起，中環",
    "MegaBox聖誕音樂館：11月23日起",
    "爵士閉幕：11月24日，肯尼·基",
    "白沙道氣球：11月27到29日",
    "city'super嘉年華：11月29日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 436
p.rect(rx, by4, CW, 430, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "耶誕城電競時間表　Esports-Plan", 25, "sans", True, OLIVE); yy += 56
for t in [
    "市集：11月27日到29日，每天11:00到22:00",
    "總決賽：11月28日、29日",
    "《特戰英豪》總決賽、《英雄聯盟》總決賽",
    "主燈秀：每日17:30到23:00，每半小時一次",
    "每次5分鐘；看完比賽去看燈",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ============================================================ P6 · deep read
CURPAGE[0] = 6
p = BSPage4()
p.band("深讀　Vertiefung", "Lucerna", "第6版　11月23日到29日深讀　讀時間軸　Eine Woche, fünf wichtige Termine")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 860, tag="P6-main")
f.title("11月23日到29日，一週五件大事", 32)
f.byline("Redaktionsbericht　Quelle: Veranstaltungsankündigungen, zusammengestellt am 16. Nov.")
f.para("11月23日（週一）到11月29日（週日），一週有五件大事：週一，九龍灣MegaBox聖誕音樂館開幕；週二，西九爵士音樂節閉幕，肯尼·基收尾；週五，黑色星期五，新北耶誕市集開市；週六，耶誕城電競總決賽第一天，聖誕老人秘密王國開幕；週日，deTour設計節最後一天，city'super聖誕品味嘉年華登場。")
f.para("怎麼辦？先選一件，再看轉播——五件事只能取捨。市集和設計節在街上，去現場最熱鬧；電競總決賽在家看轉播，結果一樣看得到；去不了的，留到下次。")
f.gloss("Montag, 23. Nov., bis Sonntag, 29. Nov., hält fünf wichtige Termine bereit: MegaBox öffnet am Montag, das Jazzfestival schließt am Dienstag, Black Friday und der Weihnachtsmarkt öffnen am Freitag, die Esports-Finals und Santa's Secret Kingdom öffnen am Samstag, und deTour schließt am Sonntag zusammen mit dem city'super-Karneval. Eine Person kann nicht alle fünf sehen. Such dir eines aus, sieh dir den Rest auf dem Bildschirm an und prüfe vorher die Zeiten.")
f.end_report()

# ---- chart: Nov 23-29 timeline (7 days, 6 intervals) ----
chy = 900
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "11月23日到29日時間軸　Eine Woche auf einer Zeitachse — alle wichtigen Termine auf einer Linie", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 6.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for d in range(23, 30):
    x = X0 + (d - 23) * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, f"11/{d}", 20, "serif", False, INK, anchor="middle")
EVENTS = [(23, "MegaBox開幕"), (24, "爵士閉幕"), (27, "黑色星期五"), (28, "電競總決賽"), (29, "設計節閉幕")]
for t, name in EVENTS:
    x = X0 + (t - 23) * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x, AXIS - 22, name, 21, "serif", True, INK, anchor="middle")
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "11/23 MegaBox開幕 · 11/24 爵士閉幕 · 11/27 黑色星期五 · 11/28 電競總決賽 · 11/29 設計節閉幕。同一週，五件大事，先選一件。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "Zeitachse: MegaBox 23. Nov., Jazz 24. Nov., Black Friday 27. Nov., Finals 28. Nov., deTour 29. Nov.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 96, 2560, tag="P6-ex")
e.head("看圖答題　Zeitachse lesen", 25)
e.ex("B2", "單選", "A", "MegaBox öffnet am 23. Nov., der früheste Termin.",
     "時間軸上，最早開始的是哪一件大事？", opts=["A. MegaBox聖誕音樂館開幕", "B. 爵士音樂節閉幕", "C. 電競總決賽"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "Vom 23. bis 27. Nov. sind es 4 Tage.",
     "MegaBox 11月23日開幕，黑色星期五11月27日，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 5天"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Vom 24. bis 29. Nov. sind es 5 Tage.",
     "爵士音樂節11月24日閉幕，設計節11月29日閉幕，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 5天"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "deTour schließt am 29. Nov., der letzte Termin.",
     "時間軸上，最晚的是哪一件？", opts=["A. 設計節11月29日閉幕", "B. 黑色星期五", "C. MegaBox開幕"], size=22.5, gap=8)
e.head("深讀測驗　Vertiefungsquiz", 25)
e.ex("B2", "單選", "B", "Eine Person kann nicht alle fünf Veranstaltungen in einer Woche sehen.",
     "11月23日到29日五件大事，一個人看得完嗎？", opts=["A. 看得完，都在同一個地方", "B. 看不完，要選一件", "C. 看得完，都在早上"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Sieh dir den Markt live an, die Finals auf dem Bildschirm.",
     "看市集和看電競總決賽，最好的辦法是什麼？", opts=["A. 市集去現場，總決賽看轉播", "B. 兩件都不要看", "C. 只看黑色星期五"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "deTour schließt am 29. Nov.",
     "deTour設計節展到哪天？", opts=["A. 11月22日", "B. 11月24日", "C. 11月29日"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "Der Weihnachtsmarkt läuft vom 27.–29. Nov.",
     "新北耶誕市集在哪幾天？", opts=["A. 11月20到22日", "B. 11月27到29日", "C. 12月4到6日"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Santa's Secret Kingdom öffnet am 28. Nov.",
     "聖誕老人秘密王國從哪天開始？", opts=["A. 11月28日", "B. 11月23日", "C. 12月5日"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Der Karneval ist Sonntag, 29. Nov., im IFC.",
     "city'super聖誕品味嘉年華在哪裡舉行？", opts=["A. 中環皇后像廣場", "B. 九龍灣MegaBox", "C. 國際金融中心商場"], size=22.5, gap=8)
e.head("填一填　Lücken füllen", 25)
e.ex("B2", "完成句子", "時間軸", "Lies die Zeitachse, um die Woche zu planen.",
     "先看___，再決定去哪一件。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "轉播", "Sieh dir die Finals auf dem Bildschirm an.",
     "電競總決賽在家看___就好。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "取捨", "Du kannst nicht alles sehen: wähle aus.",
     "五件大事同一週，要學會___。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "閉幕", "Das Jazzfestival schließt am 24. Nov.",
     "爵士音樂節11月24日___。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "開幕", "Die Christmas Town öffnete am 18. Nov.",
     "中環聖誕小鎮11月18日___。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "市集", "Der Weihnachtsmarkt läuft vom 27.–29. Nov.",
     "11月27日到29日，新北有耶誕___。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "4", "Vom 23. bis 27. Nov. sind es 4 Tage.",
     "MegaBox 11月23日開幕，黑色星期五11月27日，中間隔___天。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "5", "Fünf wichtige Termine fallen in dieselbe Woche.",
     "11月23日到29日一共有___件大事。", instr="Lückentext", size=22.5, gap=8)
e.end_report()

rx = COLX[3]
by = 208
p.rect(rx, by, CW, 760, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "數字一覽　In Zahlen", 25, "sans", True, OLIVE); yy += 56
for t in [
    "五件大事：開幕、閉幕、黑色星期五、總決賽、嘉年華",
    "時間：11/23、11/24、11/27、",
    "11/28、11/29",
    "金馬報名：587部影片",
    "耶誕城：11月13日到12月27日，一共45天",
    "迪士尼聖誕：11月17日到1月3日，一共48天",
    "中環聖誕小鎮：11月18日到1月5日，一共49天",
    "設計節：11月20日到29日，一共10天",
    "主燈秀：每半小時一次，每次5分鐘",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 760 + 18
p.rect(rx, by2, CW, 504, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "看活動三問　Drei Fragen", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "第一，時間幾點？第二，地點在哪裡？第三，只能選幾件？三個問題問完，再出門。同一週看不完五件大事，先選一件最想看的，其他的看轉播、留到下次。", 22, "serif", False, INK, CW - 44, 1.36) + 6
p.para(rx + 22, yy + 21, "Drei Fragen vor dem Losgehen: Um wie viel Uhr? Wo? Wie viele kannst du wirklich sehen? Suche das aus, das du am liebsten willst; sieh dir den Rest auf dem Bildschirm an.", 19.5, "sans", False, GREY, CW - 44, 1.35)
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
