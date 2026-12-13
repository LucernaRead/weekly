# -*- coding: utf-8 -*-
# W49 zh-tw core, VOL.6: P5 youth, P6 deep read.
# P5: Clockenflap Dec 4-6 + Dec 5 concert night + Ashin Dec 6.
# P6: Dec 5 deep read — one day, eight big events, timeline chart.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-tw-nl/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P5 · youth
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Jongeren", "Lucerna", "第5版　音樂節　開唱夜　阿信　Clockenflap, concertnacht en Ashin")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P5-main")
f.title("Clockenflap 2026，12月4日開幕", 32)
f.para("香港音樂節Clockenflap 2026在12月4日（週五）到6日（週日）舉行。頭牌有Hayley Williams、Queens of the Stone Age、keshi和Slowdive。星期五有Kim Gordon和Sofi Tukker，星期六有陳綺貞，星期日有五條人、HYUKOH、Turnstile、The Jesus and Mary Chain、DOMi & JD BECK和Digable Planets。")
f.para("Kim Gordon是Sonic Youth的聯合創始人，這次是第一次在Clockenflap演出。喜歡音樂的人，這個週末可以在香港聽三天。")
f.gloss("Het Clockenflap-festival in Hongkong is van 4 tot 6 dec., met Hayley Williams, Queens of the Stone Age, keshi en Slowdive als headliners. Vrijdag komen Kim Gordon (medeoprichter van Sonic Youth, haar debuut op Clockenflap) en Sofi Tukker; zaterdag Cheer Chen; zondag DOMi & JD BECK, Turnstile, The Jesus and Mary Chain, Wutiaoren, HYUKOH en Digable Planets.")
f.title("12月5日，台港同夜開唱", 32)
f.para("12月5日（週六）晚上，台北和香港同一晚有四場大秀：劉若英《飛行日》台北場，晚上6點30分在台北小巨蛋；韓國獨立搖滾JANNABI亞巡最終站，晚上6點在台北流行音樂中心；Stray Kids在香港啟德主場館；RubberBand《沐光公園》音樂會，晚上7點30分在西九文化區安盛竹翠公園。")
f.para("四場演出的現場情況，請見右邊的現場框。想去的人，要先查票價和交通：JANNABI票價1,980元到4,980元，Stray Kids座位799港元到2,299港元，RubberBand票價580、780、980港元。")
f.gloss("Op zaterdag 5 dec. zingen Taipei en Hongkong in dezelfde nacht: het 《飛行日》-concert van Rene Liu in de Taipei Arena (18:30), de finale van de Azië-tour van JANNABI in het Taipei Music Center (18:00), Stray Kids in het Kai Tak Stadium in Hongkong en het 《沐光公園》-concert van RubberBand in West Kowloon (19:30). Liveverslagen staan in het kader rechts.")
f.title("阿信12月6日小巨蛋，廣播電台中山堂開唱", 32)
f.para("阿信個人演唱會12月6日（週日）晚上7點在台北小巨蛋，門票11月25日中午12點06分開賣，票價800元到4,500元。同一個週日下午3點到5點，台北廣播電台在中山堂辦歲末演唱會「邁向116－幸福滿滿演唱會」，卡司有許景淳、林俊逸、方宥心、傅薇和凃佩岑。")
f.gloss("Het soloconcert van Ashin is op zondag 6 dec. om 19:00 in de Taipei Arena (kaarten vanaf 25 nov., NT$800–4.500). Diezelfde zondagmiddag houdt de Taipei Broadcasting Station haar eindejaarsconcert in de Zhongshan Hall (15:00–17:00) met Hsu Ching-chun, Lin Chun-yi, Fang Yu-hsin, Fu Wei en Tu Pei-tsen.")
f.box("練習例子　Oefenvoorbeeld", [
    ("RubberBand的票有三種價錢：580港元、780港元、980港元。買兩張980港元的票，980加980等於1,960港元。JANNABI最高票價4,980元，最低1,980元，4,980減1,980等於3,000元。", "serif", False, INK, 22, 1.4),
    ("Rekenoefening: 2 × HK$980 = HK$1.960. NT$4.980 − NT$1.980 = NT$3.000.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Begrepen?", 25)
f.ex("B1", "單選", "A", "Clockenflap is van 4 tot 6 dec.",
     "Clockenflap在哪幾天？", opts=["A. 12月4到6日", "B. 12月5到6日", "C. 12月2到4日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Rene Liu zingt in de Taipei Arena.",
     "12月5日劉若英在哪裡開唱？", opts=["A. 台北小巨蛋", "B. 台北流行音樂中心", "C. 啟德主場館"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "JANNABI begint om 18:00.",
     "JANNABI台北場幾點開始？", opts=["A. 18:00", "B. 18:30", "C. 19:30"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Stray Kids spelen in het Kai Tak Stadium.",
     "Stray Kids香港場在哪裡？", opts=["A. 西九文化區", "B. 中環海濱", "C. 啟德主場館"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Kaarten voor Ashin beginnen bij NT$800.",
     "阿信個人演唱會票價最低多少？", opts=["A. NT$800", "B. NT$1,980", "C. NT$4,500"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Het eindejaarsconcert is in de Zhongshan Hall.",
     "台北廣播電台歲末演唱會在哪裡？", opts=["A. 小巨蛋", "B. 中山堂", "C. 市民廣場"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Invullen", 25)
f.ex("B1", "完成句子", "陳綺貞", "Cheer Chen treedt zaterdag op.",
     "Clockenflap星期六，___要上台唱歌。", instr="Invullen", size=22.5, gap=8)
f.ex("B1", "完成句子", "飛行日", "Het 《飛行日》-concert van Rene Liu in Taipei.",
     "劉若英《___》台北場在小巨蛋。", instr="Invullen", size=22.5, gap=8)
f.ex("B1", "完成句子", "亞巡", "De finale van de Azië-tour van JANNABI.",
     "JANNABI這次是___最終站。", instr="Invullen", size=22.5, gap=8)
f.ex("B1", "完成句子", "沐光公園", "Het 《沐光公園》-concert van RubberBand.",
     "RubberBand《___》音樂會在西九。", instr="Invullen", size=22.5, gap=8)
f.ex("B1", "完成句子", "246", "Ashin heeft meer dan 246 liedjes geschreven in zijn carrière.",
     "阿信出道至今創作逾___首歌曲。", instr="Invullen", size=22.5, gap=8)
f.ex("B1", "完成句子", "幸福滿滿", "Het concert heet 邁向116－幸福滿滿.",
     "台北廣播電台演唱會叫「邁向116－___演唱會」。", instr="Invullen", size=22.5, gap=8)
f.head("算一算　Reken uit", 25)
f.ex("B1", "單選", "C", "980 + 980 = 1,960.",
     "RubberBand兩張980元的票，一共多少？", opts=["A. HK$980", "B. HK$2,940", "C. HK$1,960"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "4,980 − 1,980 = 3,000.",
     "JANNABI最高票價4,980元，最低1,980元，相差多少？", opts=["A. NT$2,000", "B. NT$4,000", "C. NT$3,000"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["劉若英", "JANNABI", "Stray Kids", "RubberBand"],
            ["小巨蛋18:30，台北場開唱", "北流18:00，亞巡最終站", "啟德主場館，香港開唱", "西九19:30，《沐光公園》"],
            ["a", "b", "c", "d"],
            ["劉若英 — Rene Liu, Taipei Arena 18:30.",
             "JANNABI — Taipei Music Center 18:00.",
             "Stray Kids — Kai Tak Stadium, Hongkong.",
             "RubberBand — West Kowloon 19:30."],
            instr="Combineren")
f.end_report()

rx = COLX[3]
image(p, "harbour.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的維多利亞港（資料照片）。香港今昔，海一樣藍。",
        "Photo: Unknown author — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "Clockenflap小檔　Festivalprofiel", 25, "sans", True, OLIVE); yy += 56
for t in [
    "日期：12月4日到6日，香港",
    "頭牌：Hayley Williams、Queens of the Stone Age",
    "星期五：Kim Gordon、Sofi Tukker",
    "星期六：陳綺貞",
    "星期日：五條人、HYUKOH、Turnstile、The Jesus and Mary Chain、DOMi & JD BECK、Digable Planets",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　En jij?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "12月5日四場演唱會，你最想去哪一場？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Naar welk van de vier concerten op 5 dec. zou je het liefst gaan?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 418, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "12月5日開唱夜一覽　Concerten", 25, "sans", True, OLIVE); yy += 56
for t in [
    "劉若英：小巨蛋18:30，台北場",
    "JANNABI：北流18:00，亞巡最終站",
    "Stray Kids：啟德主場館",
    "RubberBand：西九19:30，《沐光公園》",
    "票價：JANNABI 1,980到4,980元",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 436
p.rect(rx, by4, CW, 300, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "現場情況　Verslagen", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "劉若英小巨蛋1.2萬人滿座，唱到泛淚；JANNABI北流唱〈淚橋〉，兩度安可；Stray Kids啟德首演，花車繞場；RubberBand西九29首，兩度安可。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Rene Liu: volle Arena, tranen; JANNABI: 〈淚橋〉, twee toegiften; Stray Kids: Kai Tak-debuut; RubberBand: 29 nummers, twee toegiften.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ============================================================ P6 · deep read
CURPAGE[0] = 6
p = BSPage4()
p.band("深讀　Diepgaand lezen", "Lucerna", "第6版　12月5日深讀　讀時間軸　5 dec. in detail, lees de tijdlijn")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 860, tag="P6-main")
f.title("12月5日星期六，一天八件大事", 32)
f.byline("Redactie　Bron: evenementenaankondigingen verzameld op 23 nov.")
f.para("12月5日（週六）是本週最密的一天，一天有八件大事：臺灣閱讀節在中正紀念堂開幕；劉若英在小巨蛋唱《飛行日》台北場；JANNABI在北流唱亞巡最終站；Stray Kids在香港啟德開唱；RubberBand在西九唱《沐光公園》；迪士尼聖誕音樂會在城堡前登場；德國聖誕市集新北場開幕；公館聖誕季開幕。")
f.para("怎麼辦？先選一件，其他的留到下次。去現場之前，先查時間、地點和票價；去不了的，看轉播、聽歌、留到下次。同一天看不完八件大事，先選最想看的一件。")
f.gloss("Zaterdag 5 dec. is de drukste dag van de week: acht grote evenementen op één dag — het Taiwan Leesfestival, Rene Liu in de Arena, de finale van JANNABI, Stray Kids in Hongkong, RubberBand in West Kowloon, het kerstconcert van Disneyland, de Duitse kerstmarkt in New Taipei en het kerstseizoen van Gongguan. Eén persoon kan ze niet allemaal zien. Kies er één en bewaar de rest voor een volgende keer.")
f.end_report()

# ---- chart: Nov 30-Dec 6 timeline (7 days, 6 intervals) ----
chy = 900
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "11月30日到12月6日時間軸　Een week op een tijdlijn — alle belangrijke data op één lijn", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 6.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for i, d in enumerate(["11/30", "12/1", "12/2", "12/3", "12/4", "12/5", "12/6"]):
    x = X0 + i * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, d, 20, "serif", False, INK, anchor="middle")
EVENTS = [(2, "TPBL開打"), (3, "台北耶誕"), (4, "市集開幕"), (5, "開唱夜"), (6, "阿信開唱")]
for t, name in EVENTS:
    # day index: Nov 30 = 0, Dec 1 = 1, Dec 2 = 2, Dec 3 = 3, Dec 4 = 4, Dec 5 = 5, Dec 6 = 6
    idx = {2: 2, 3: 3, 4: 4, 5: 5, 6: 6}[t]
    x = X0 + idx * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x, AXIS - 22, name, 21, "serif", True, INK, anchor="middle")
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "12/2 TPBL開打 · 12/3 台北耶誕開幕 · 12/4 德國市集、Clockenflap開幕 · 12/5 開唱夜 · 12/6 阿信開唱。同一週，五件大事，先選一件。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "Tijdlijn: TPBL 2 dec., Taipei Christmas 3 dec., markt en Clockenflap 4 dec., concertnacht 5 dec., Ashin 6 dec.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 96, 2560, tag="P6-ex")
e.head("看圖答題　Lees de tijdlijn", 25)
e.ex("B2", "單選", "C", "De TPBL begint op 2 dec., de eerste markering.",
     "時間軸上，最早開始的是哪一件大事？", opts=["A. 開唱夜", "B. 阿信開唱", "C. TPBL開打"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "Van 2 tot 5 dec. is 3 dagen.",
     "12月2日到12月5日，中間隔幾天？", opts=["A. 2天", "B. 3天", "C. 4天"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Ashin zingt op 6 dec., de laatste markering.",
     "時間軸上，最晚的是哪一件？", opts=["A. 台北耶誕開幕", "B. TPBL開打", "C. 阿信開唱"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "Van 4 tot 6 dec. is 2 dagen.",
     "12月4日到12月6日，中間隔幾天？", opts=["A. 1天", "B. 2天", "C. 3天"], size=22.5, gap=8)
e.head("深讀測驗　Diepgaande leesquiz", 25)
e.ex("B2", "單選", "C", "Acht grote evenementen vallen op zaterdag 5 dec.",
     "12月5日星期六，一天有幾件大事？", opts=["A. 5件", "B. 4件", "C. 8件"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Eén persoon kan niet alle acht evenementen op één dag zien.",
     "一天八件大事，一個人看得完嗎？", opts=["A. 看得完，都在同一個地方", "B. 看得完，都在早上", "C. 看不完，要選一件"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Kies één evenement en bewaar de rest voor een volgende keer.",
     "看演唱會和看閱讀節，最好的辦法是什麼？", opts=["A. 兩件都不要看", "B. 只看天氣預報", "C. 先選一件最想看的"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "Het Leesfestival loopt van 5 tot 6 dec.",
     "臺灣閱讀節在哪兩天？", opts=["A. 12月4、5日", "B. 12月5、6日", "C. 12月2、3日"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Ashin zingt om 19:00 op 6 dec.",
     "阿信演唱會12月6日幾點開始？", opts=["A. 18:30", "B. 18:00", "C. 19:00"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "De markt in New Taipei loopt van 4 tot 6 dec.",
     "德國聖誕市集新北場在哪幾天？", opts=["A. 12月11到13日", "B. 12月18到20日", "C. 12月4到6日"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("填一填　Invullen", 25)
e.ex("B2", "完成句子", "時間軸", "Lees de tijdlijn om de week te plannen.",
     "先看___，再決定去哪一件。", instr="Invullen", size=22.5, gap=8)
e.ex("B2", "完成句子", "8", "Acht grote evenementen vallen op 5 dec.",
     "12月5日一天有___件大事。", instr="Invullen", size=22.5, gap=8)
e.ex("B2", "完成句子", "取捨", "Je kunt niet alles zien: kies.",
     "八件大事同一天，要學會___。", instr="Invullen", size=22.5, gap=8)
e.ex("B2", "完成句子", "閱讀節", "Het Leesfestival opent op 5 dec.",
     "12月5日上午，去中正紀念堂看臺灣___。", instr="Invullen", size=22.5, gap=8)
e.ex("B2", "完成句子", "開唱", "Taipei en Hongkong zingen in dezelfde nacht.",
     "12月5日晚上，台北和香港都有演唱會，叫同夜___。", instr="Invullen", size=22.5, gap=8)
e.ex("B2", "完成句子", "4", "Vier grote shows op de avond van 5 dec.",
     "12月5日晚上，台港一共有___場大秀。", instr="Invullen", size=22.5, gap=8)
e.ex("B2", "完成句子", "4", "Vier TPBL-wedstrijden deze week.",
     "TPBL本週一共有___場比賽。", instr="Invullen", size=22.5, gap=8)
e.ex("B2", "完成句子", "7", "Ashin zingt om 19:00.",
     "阿信演唱會12月6日晚上___點開始。", instr="Invullen", size=22.5, gap=8)
e.end_report()

rx = COLX[3]
by = 208
p.rect(rx, by, CW, 760, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "數字一覽　In cijfers", 25, "sans", True, OLIVE); yy += 56
for t in [
    "八件大事：都在12月5日星期六",
    "金馬獎：24項競賽獎加2項特別獎",
    "收視：全台超過500萬人次",
    "耶誕城：11月13日到12月27日，一共45天",
    "閱讀節：12月5日、6日，第15年",
    "阿信：出道至今創作逾246首歌曲",
    "德國市集：第7年在台，三地巡迴",
    "冬日巡禮：中環聖誕樹22米，歷年最高",
    "主燈秀：每半小時一次，每次5分鐘",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 760 + 18
p.rect(rx, by2, CW, 504, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "看活動三問　Drie vragen", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "第一，時間幾點？第二，地點在哪裡？第三，只能選幾件？三個問題問完，再出門。同一天看不完八件大事，先選一件最想看的，其他的看轉播、留到下次。", 22, "serif", False, INK, CW - 44, 1.36) + 6
p.para(rx + 22, yy + 21, "Drie vragen voor je de deur uitgaat: hoe laat? Waar? Hoeveel kun je er echt zien? Kies degene die je het liefst wilt; bekijk de rest op het scherm.", 19.5, "sans", False, GREY, CW - 44, 1.35)
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
