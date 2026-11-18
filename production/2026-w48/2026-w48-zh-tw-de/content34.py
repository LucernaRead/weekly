# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5: P3 culture, P4 sport.
# P3: Golden Horse winning films in cinemas + deTour design festival (Nov 20-29)
#     + Charlie and the Chocolate Factory musical.
# P4: Dragons championship parade report (Nov 22) + U-Sport November points.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-de/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P3 · culture
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Kultur", "Lucerna", "第3版　得獎片　設計節　音樂劇　鋼雕閉幕　Gewinnerfilme, Design, ein Musical und der letzte Tag der Stahlkunst")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P3-main")
f.title("金馬得獎片進戲院", 32)
f.para("2026台北金馬影展從11月6日放到11月22日，一共17天。今年有587部影片報名，入圍名單在10月1日公佈，《狂忘警探》入圍11項，是入圍最多的影片。頒獎典禮在11月22日晚上舉行。")
f.para("典禮結束之後，得獎片陸續進戲院。香港黑色喜劇《善男信女》入圍9項，11月20日已經在全台上映，講一個做錯的外送餐點，怎麼演變成一場笑中帶淚的都市報復戰。得獎片進戲院，不要錯過。")
f.gloss("Das Taipei Golden Horse Film Festival 2026 lief vom 6.–22. Nov. (17 Tage): 587 Einreichungen, Nominierungen verkündet am 1. Okt., ein Film führt mit 11 Nominierungen. Nach der Zeremonie am 22. Nov. ziehen die Gewinnerfilme in die Kinos. Die Hongkonger schwarze Komödie We Are Born Good (9 Nominierungen) startete inselweit am 20. Nov.")
f.title("設計節：不完美，也可以很美", 32)
f.para("香港設計節deTour 2026從11月20日放到11月29日，一共10天，地點在中環PMQ元創方，免費入場。今年的主題是「不完美，更美好」，一共展出14件作品，分成三個展區：概念實驗室、真實場域和未來軌道。")
f.para("今年最受矚目的是搞笑發明家Matty Benedetto的Department of Everyday Problems：把冷氣機滴水、工業海綿這些生活小煩惱，變成有趣的生活設計。設計節每天上午11點到晚上8點開放，11月20日只開到下午3點。")
f.gloss("Hongkongs Designfestival deTour 2026 läuft vom 20.–29. Nov. (10 Tage) im PMQ in Central, freier Eintritt, unter dem Motto „BETTER, NOT PERFECT“. Vierzehn Arbeiten füllen drei Zonen. Der Publikumsliebling ist Matty Benedettos Department of Everyday Problems, das tropfende Klimaanlagen und Industrieschwämme in verspieltes Design verwandelt. Täglich geöffnet 11:00–20:00 Uhr (am 20. Nov. bis 15:00 Uhr).")
f.title("音樂劇：巧克力工廠來香港", 32)
f.para("音樂劇《查理與巧克力工廠》在香港上演，從11月4日演到12月6日。週二到週四晚上7點一場，週五晚上7點30分一場，週六下午2點30分和晚上7點30分各一場，週日上午11點30分和下午4點30分各一場，週一休息。喜歡音樂劇的人，本週末就可以去看。")
f.gloss("Das Musical Charlie und die Schokoladenfabrik spielt in Hongkong vom 4. Nov. bis 6. Dez. — Dienstag bis Sonntag, keine Montagsvorstellungen. Am Wochenende gibt es zwei Vorstellungen pro Tag; dieses Wochenende ist eine gute Zeit hinzugehen.")
# Keep the steel title with its paragraph + gloss: if less than 420px remains
# in this column, move the whole block to the next column (a title at the
# very bottom of a column orphans its body — Build 6 defect).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.title("鋼雕藝術節閉幕", 32)
f.para("高雄國際鋼雕藝術節在11月22日閉幕。藝術節從10月23日放到11月22日，主題是 SUPER STAGE，地點在駁二蓬萊區B3倉庫、哈瑪星鐵道園區和鹽埕街區。85歲的藝術家林洪玉秀用金屬網做的《萬年吉祥花》，是這次最受注目的作品；現場還有一座用鋼鐵做的保險箱，叫 SUPER SAFE，裝著高雄的勞動記憶。")
f.gloss("Das Kaohsiung International Steel Sculpture Festival schloss am 22. Nov., nach dem Lauf vom 23. Okt. bis 22. Nov. unter dem Motto SUPER STAGE, in Pier-2, Hamasen und Yancheng. Lin Hongyuxiu, 85, zeigte ihr Metallnetz 《萬年吉祥花》; der SUPER SAFE-Stahltresor bewahrt Kaohsiungs Arbeitserinnerungen.")
f.head("讀懂了嗎？　Alles verstanden?", 25)
f.ex("A2", "單選", "A", "Das Filmfestival läuft vom 6. bis 22. Nov.",
     "金馬影展放到哪天？", opts=["A. 11月22日", "B. 11月15日", "C. 11月29日"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "587 Filme wurden dieses Jahr eingereicht.",
     "今年金馬獎有幾部影片報名？", opts=["A. 87部", "B. 587部", "C. 57部"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Das Designfestival läuft vom 20.–29. Nov.",
     "deTour設計節放到哪天？", opts=["A. 11月22日", "B. 11月20日", "C. 11月29日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Das Designfestival ist im PMQ in Central.",
     "deTour設計節在哪裡舉行？", opts=["A. 中環PMQ元創方", "B. 天母棒球場", "C. 駁二"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Das Musical läuft vom 4. Nov. bis 6. Dez.",
     "《查理與巧克力工廠》演到哪天？", opts=["A. 11月22日", "B. 12月6日", "C. 11月29日"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Es gibt keine Montagsvorstellungen.",
     "音樂劇哪天休息？", opts=["A. 週六", "B. 週日", "C. 週一"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column (header + first fill-in), start the section in the next column
# instead of orphaning the header at the column bottom (D6, third-round
# proof: header at col 2 bottom y=2463.8, items 35-40 at col 3 top).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Lücken füllen", 25)
f.ex("A2", "完成句子", "入圍", "Die Nominierungsliste wurde am 1. Okt. bekannt gegeben.",
     "金馬獎___名單在10月1日公佈。", instr="Lückentext", size=22.5, gap=8)
f.ex("A2", "完成句子", "星光大道", "Der rote Teppich beginnt um 17:00 Uhr.",
     "頒獎典禮前，先走___。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "設計節", "deTour ist Hongkongs Designfestival.",
     "11月20日到29日，中環有___。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "免費", "Der Eintritt zu deTour ist frei.",
     "deTour設計節入場是___的。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "音樂劇", "Ein Musical wird auf der Bühne gesungen und getanzt.",
     "《查理與巧克力工廠》是一齣___。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "柯煒林", "Will Or moderiert die diesjährige Zeremonie.",
     "今年金馬獎主持人是___。", instr="Lückentext", size=22.5, gap=8)
# Keep the 算一算 header with its exercises: if <420px remain in this
# column (header + ex 41 + ex 42), start the section in the next column
# instead of orphaning the header at the column bottom (W48 Build 5).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("算一算　Rechne aus", 25)
f.ex("B1", "單選", "C", "6. bis 22. Nov. einschließlich sind 17 Tage.",
     "金馬影展11月6日到11月22日，一共幾天？", opts=["A. 15天", "B. 16天", "C. 17天"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "20.–29. Nov. inklusive sind 10 Tage.",
     "deTour設計節11月20日到11月29日，一共幾天？", opts=["A. 9天", "B. 10天", "C. 11天"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["入圍", "頒獎", "設計", "音樂劇"],
            ["被選進最後的得獎名單", "把獎頒給得獎的人", "把想法變成好用的東西", "在舞台上唱歌跳舞的戲"],
            ["a", "b", "c", "d"],
            ["入圍 — nominiert sein.",
             "頒獎 — Preise verleihen.",
             "設計 — eine Idee in etwas Nützliches verwandeln.",
             "音樂劇 — ein Musical, auf der Bühne gesungen und getanzt."],
            instr="Zuordnen")
f.end_report()

rx = COLX[3]
image(p, "stage.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的劇場舞台（資料照片）。從舞台到銀幕，故事一直在演。",
        "Foto: Webster & Stevens — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "金馬小表　Golden-Horse-Profil", 25, "sans", True, OLIVE); yy += 56
for t in [
    "影展：11月6日到11月22日，一共17天",
    "報名：587部影片，入圍10月1日公佈",
    "頒獎：11月22日（日），台北流行音樂中心",
    "星光大道：下午5點；典禮：晚上6點30分",
    "主題：再見江湖；主持人：柯煒林",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　Und du?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "你最想看哪一部得獎片？你去過中環PMQ看展嗎？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Welchen Gewinnerfilm möchtest du am liebsten sehen? Hast du schon eine Ausstellung im PMQ besucht?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 450, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "設計節小檔　deTour-Steckbrief", 25, "sans", True, OLIVE); yy += 56
for t in [
    "日期：11月20日到11月29日，一共10天",
    "地點：中環PMQ元創方，免費入場",
    "主題：BETTER, NOT PERFECT",
    "作品：14件，三個展區",
    "時間：每天11點到20點，11月20日到15點",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 468
p.rect(rx, by4, CW, 430, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "音樂劇小檔　Musical-Steckbrief", 25, "sans", True, OLIVE); yy += 56
for t in [
    "劇名：《查理與巧克力工廠》",
    "檔期：11月4日到12月6日",
    "週二到週四：晚上7點一場",
    "週五：晚上7點30分；週六：兩場",
    "週日：上午11點30分、下午4點30分；週一休息",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ============================================================ P4 · sport
CURPAGE[0] = 4
p = BSPage4()
p.band("體育　Sport", "Lucerna", "第4版　封王遊行　運動集點　Die Meisterparade und die Sportpunkte")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 1020, tag="P4-main")
f.title("11月22日，封王遊行天母出發！", 32)
f.byline("Redaktionsbericht　Quelle: TSNA-Sportnachrichten und Stadtregierung Taipeh, 30.–31. Okt.")
f.para("味全龍拿下隊史第6座總冠軍，封王遊行在11月22日（週日）下午2點出發，從天母棒球場到台北大巨蛋松菸大道。球團在11月21日、22日兩天，在天母棒球場辦球迷感謝祭：21日有草地音樂會，球迷可以在草坪上搭帳篷過夜；22日有球員互動、拍照和簽名，還有投打棒球教室。")
f.para("台北市政府也一起慶祝：11月整個月，市民到267間運動場館運動，U幣集點翻倍送。平常運動一次拿5個U幣，11月拿10個，滿100個U幣可以換成悠遊卡儲值金。穿上紅色衣服，一起上街為龍隊喝采，也順便養成運動習慣。")
f.gloss("Die Meisterparade der Wei Chuan Dragons startete am Sonntag, 22. Nov., um 14:00 Uhr, vom Tianmu Baseball Stadium zum Taipei Dome. Ein zweitägiges Dankesfest für Fans lief vom 21.–22. Nov. in Tianmu: Rasenkonzert und Übernachtungscamping am 21., Spieleraktivitäten am 22. Taipeh verdoppelt im ganzen November die U-Sport-Punkte: 10 Punkte pro Besuch statt 5, an 267 Orten.")
f.title("棒球詞卡　Baseballwörter", 32)
f.para("遊行：大家走上街頭慶祝，叫遊行。感謝祭：球隊謝謝球迷的活動，叫感謝祭。集點：每次運動累積點數，叫集點。封王：拿下總冠軍，叫封王——上週本報已經教過這個詞了。")
f.gloss("Vier Wörter: 遊行 (Parade), 感謝祭 (Dankesfest für Fans), 集點 (Punkte sammeln), 封王 (Meistertitel sichern).")
f.end_report()

# ---- chart: U-Sport points in November (10 points per visit, 100 to convert) ----
chy = 1070
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "U幣集點怎麼算　U-Sport-Punkte — Balken im Verhältnis zu den Punkten", 27, "sans", True, OLIVE)
BX = MX + 215
SCALE = 9.0
rows = [("運動1次", 10), ("運動5次", 50), ("運動10次", 100)]
ry = chy + 54
for label, val in rows:
    p.text(MX + 20, ry + 22, label, 22, "serif", False, INK)
    p.text(BX - 14, ry + 22, str(val), 22, "serif", True, INK, anchor="end")
    if val > 0:
        p.rect(BX, ry, val * SCALE, 28, fill=OLIVE)
    ry += 40
chart_end = ry + 10
p.text(MX, chart_end + 24, "11月運動一次拿10個U幣，5次50個，10次100個，滿100個可以換成悠遊卡儲值金。平常一次只有5個U幣。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "Hinweis: Besuche im November bringen je 10 Punkte (sonst 5). 10 Besuche × 10 = 100 Punkte, die Umtauschschwelle.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 64, 2560, tag="P4-ex")
e.head("讀懂了嗎？　Alles verstanden?", 25)
e.ex("B1", "單選", "B", "Die Parade ist am Sonntag, 22. Nov., um 14:00 Uhr.",
     "封王遊行在哪天下午2點出發？", opts=["A. 11月15日", "B. 11月22日", "C. 11月29日"], size=22, gap=6)
e.ex("B1", "單選", "C", "Die Parade startet am Tianmu Baseball Stadium.",
     "封王遊行從哪裡出發？", opts=["A. 台北大巨蛋", "B. 南港展覽館", "C. 天母棒球場"], size=22, gap=6)
e.ex("B1", "單選", "A", "Das Festival läuft am 21.–22. Nov. in Tianmu.",
     "球迷感謝祭在哪兩天舉行？", opts=["A. 11月21、22日", "B. 11月14、15日", "C. 11月6、7日"], size=22, gap=6)
e.ex("B1", "單選", "B", "Besuche im November bringen je 10 Punkte.",
     "11月運動一次拿幾個U幣？", opts=["A. 5個", "B. 10個", "C. 100個"], size=22, gap=6)
e.ex("B1", "單選", "A", "100 Punkte werden in EasyCard-Guthaben umgewandelt.",
     "滿幾個U幣可以換成悠遊卡儲值金？", opts=["A. 100個", "B. 50個", "C. 10個"], size=22, gap=6)
e.ex("B1", "單選", "C", "267 Orte nehmen teil.",
     "U幣集點有幾間運動場館參加？", opts=["A. 67間", "B. 167間", "C. 267間"], size=22, gap=6)
e.head("填一填　Lücken füllen", 25)
e.ex("B1", "完成句子", "大巨蛋", "Die Parade endet am Taipei Dome.",
     "封王遊行終點是台北___松菸大道。", instr="Lückentext", size=22, gap=6)
e.ex("B1", "完成句子", "遊行", "Eine Parade: Alle gehen zum Feiern auf die Straße.",
     "大家走上街頭慶祝，叫___。", instr="Lückentext", size=22, gap=6)
e.ex("B1", "完成句子", "感謝祭", "Das Dankesfest dankt den Fans.",
     "球隊謝謝球迷的活動，叫___。", instr="Lückentext", size=22, gap=6)
e.ex("B1", "完成句子", "集點", "Punkte sammeln bei jedem Sport.",
     "每次運動累積點數，叫___。", instr="Lückentext", size=22, gap=6)
e.ex("B1", "完成句子", "帳篷", "Fans campen über Nacht auf der Wiese.",
     "球迷可以在草坪上搭___過夜。", instr="Lückentext", size=22, gap=6)
e.ex("B1", "完成句子", "紅色", "Trage Rot für die Dragons.",
     "看遊行要穿___衣服，為龍隊喝采。", instr="Lückentext", size=22, gap=6)
e.head("看圖答題　Diagramm lesen", 25)
e.ex("B1", "單選", "B", "5 Besuche × 10 Punkte = 50 Punkte.",
     "運動5次，一共幾個U幣？", opts=["A. 10個", "B. 50個", "C. 100個"], size=22, gap=6)
e.ex("B1", "單選", "C", "7 Besuche × 10 = 70 Punkte; noch 30 bis 100.",
     "運動7次，一共70個U幣，還差幾個滿100個？", opts=["A. 10個", "B. 20個", "C. 30個"], size=22, gap=6)
e.match_set("B1", "配對",
            ["遊行", "感謝祭", "集點", "封王"],
            ["走上街頭慶祝", "球隊謝謝球迷的活動", "每次運動累積點數", "拿下總冠軍"],
            ["a", "b", "c", "d"],
            ["遊行 — eine Parade durch die Straßen.",
             "感謝祭 — ein Dankesfest für Fans.",
             "集點 — Punkte sammeln.",
             "封王 — die Meisterschaft sichern."],
            instr="Zuordnen")
e.end_report()

rx = COLX[3]
image(p, "baseball.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "棒球舊照（資料照片）。11月22日，龍隊封王遊行從天母出發。",
        "Foto: Bain News Service — gemeinfrei (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "遊行小檔　Parade-Steckbrief", 25, "sans", True, OLIVE); yy += 56
for t in [
    "遊行：11月22日（日）下午2點出發",
    "起點：天母棒球場；終點：台北大巨蛋松菸大道",
    "感謝祭：11月21、22日，天母棒球場",
    "21日：草地音樂會、草坪搭帳篷過夜",
    "22日：球員互動、拍照、簽名、棒球教室",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 244, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　Und du?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "你看了封王遊行嗎？你一週運動幾次？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Hast du die Meisterparade gesehen? Wie oft pro Woche treibst du Sport?", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
