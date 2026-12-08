# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8: P5 youth, P6 deep read.
# P5: Spotify Wrapped / YouTube Recap + Threads blueberry post
#     + HK anime exhibitions + job fair (工展會） + Lucky-bag lottery.
# P6: deep read — warm winter by the numbers + black-faced spoonbills
#     in Tainan + Dec 14-20 timeline.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-de/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P5 · youth
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Jugend", "Lucerna", "第5版　年度回顧　藍莓實測　動漫三展　Wrapped, Blaubeeren und Anime")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P5-main")
f.title("年度回顧洗版，你聽了誰一年", 32)
f.para("Spotify Wrapped 2026和YouTube 2026年度回顧12月2日到3日陸續上線，瞬間攻佔台灣社群版面，被形容為「每年12月初台灣社群最大的集體儀式」。據熱點榜記載，周杰倫和MrBeast分別稱霸本地榜單。")
f.para("你的年度回顧說了什麼？有人一年只聽一個歌手，有人聽歌時間比睡覺還長。截圖一貼出來，朋友就知道你這一年在聽什麼、在看什麼。")
f.gloss("Spotify Wrapped und der YouTube-Jahresrückblick gingen am 2. und 3. Dez. online und übernahmen Taiwans soziale Medien. Jay Chou und MrBeast führen die lokalen Charts an. Was sagt dein Jahresrückblick?")
f.title("連吃藍莓一個月，結果變超窮", 32)
f.para("台灣網友在Threads發文實測：每天吃一拳頭藍莓，連續一個月，結論是「變得超窮的啦！」原文超過6萬人按讚，登上ETtoday全站熱門第1名。留言區神回：「藍莓護的不是眼睛，是水果攤老闆的業績。」")
f.para("營養師也在留言區推薦7種平價替代：秋刀魚、葡萄、青花菜、橄欖油、薑黃、番茄、綠茶。想吃藍莓又不想變窮，先從平價替代開始。")
f.gloss("Ein taiwanischer Nutzer aß einen Monat lang jeden Tag eine Faust Blaubeeren — Fazit: „Ich bin super arm geworden!“ Der Post hat über 60.000 Likes und ist die Nr. 1 bei ETtoday. Ernährungsberater empfehlen 7 günstige Alternativen: Makrelenhecht (秋刀魚), Trauben, Brokkoli, Olivenöl, Kurkuma, Tomaten und grüner Tee.")
f.title("香港動漫三展，工展會開鑼", 32)
f.para("香港12月展覽潮：《葬送的芙莉蓮特展》香港站11月24日到2027年1月3日在旺角創興廣場，5大主題展區，可以親手拿主角武器打卡；《小魔女DoReMi》25週年紀念展12月4日起在同一個場地；《孤獨搖滾！》動畫展11月13日起在啟德雙子匯。")
f.para("第60屆工展會12月12日（週六）到2027年1月4日在銅鑼灣維多利亞公園舉行，超過900個攤位，門票10元。大館12米高聖誕樹12月1日到2027年1月3日，張國榮紀念展「風華70・設計共鳴」展到2027年1月4日。")
f.gloss("Drei Anime-Ausstellungen in Hongkong: Frieren vom 24. Nov. bis 3. Jan. 2027 in der Chuang Hing Plaza, Mong Kok; die Ojamajo-Doremi-Ausstellung zum 25. Jubiläum ab 4. Dez. am selben Ort; die Bocchi-the-Rock!-Ausstellung ab 13. Nov. in Kai Tak. Die 工展會 läuft vom 12. Dez. bis 4. Jan. 2027 im Victoria Park — über 900 Stände, Eintritt HK$10.")
f.title("福袋開賣，頭獎是台積電股票", 32)
f.para("福袋一袋249元，頭獎是台積電股票：萊爾富2027羊年福袋12月1日開賣，一袋249元、限量10萬袋。登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。")
f.para("序號登錄12月9日到2027年2月17日，2027年2月19日開獎。每年超商福袋都是台灣年末固定話題，今年頭獎直接掛台積電股票，話題性更強。")
f.gloss("Die Hi-Life-Glücksbeutel zum Jahr des Schafes 2027 sind seit 1. Dez. im Verkauf: NT$249 pro Beutel, auf 100.000 Stück begrenzt. Mit der Seriennummer: 1 TSMC-Aktie (2 Gewinner) und NT$10.000 in bar (20 Gewinner); Ziehung am 19. Feb. 2027. Beim Öffnen der Karte: sofort 10 TSMC-Aktien (300 Gewinner).")
f.box("練習例子　Übungsbeispiel", [
("福袋一袋249元，兩袋249加249等於498元。工展會門票10元，5個人去，10乘5等於50元。", "serif", False, INK, 22, 1.4),
("Rechne aus: Was kosten zwei Beutel? Was zahlen 5 Personen Eintritt?", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Alles verstanden?", 25)
f.ex("B1", "單選", "A", "Spotify Wrapped ging am 2. und 3. Dez. online.",
     "Spotify Wrapped哪天上線？", opts=["A. 12月2日到3日", "B. 12月14日", "C. 12月20日"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Der Blaubeer-Post hat über 60.000 Likes.",
     "藍莓實測文有多少人按讚？", opts=["A. 6千人", "B. 超過6萬人", "C. 60萬人"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Frieren-Ausstellung: Chuang Hing Plaza, Mong Kok.",
     "芙莉蓮特展在哪裡？", opts=["A. 啟德雙子匯", "B. 維多利亞公園", "C. 旺角創興廣場"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Eintritt zur 工展會: HK$10.",
     "工展會門票幾元？", opts=["A. 100元", "B. 10元", "C. 免費"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Ein Glücksbeutel kostet NT$249.",
     "萊爾富福袋一袋幾元？", opts=["A. 249元", "B. 231元", "C. 10元"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Hauptpreis: eine TSMC-Aktie.",
     "福袋頭獎是什麼？", opts=["A. 10股台積電", "B. 10萬元", "C. 台積電股票1張"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Lücken füllen", 25)
f.ex("B1", "完成句子", "周杰倫", "Jay Chou führt die lokalen Charts an.",
     "年度回顧本地榜單，___稱霸。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "窮", "Einen Monat Blaubeeren essen — Fazit: super arm geworden.",
     "連吃藍莓一個月，結果變超___。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "芙莉蓮", "Frieren-Ausstellung: Chuang Hing Plaza, Mong Kok.",
     "___特展在旺角創興廣場。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "900", "Die 工展會 hat über 900 Stände.",
     "工展會超過___個攤位。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "249", "Ein Glücksbeutel kostet NT$249.",
     "福袋一袋___元。", instr="Lückentext", size=22.5, gap=8)
f.ex("B1", "完成句子", "2月19日", "Die Glücksbeutel-Ziehung ist am 19. Feb. 2027.",
     "福袋2027年___開獎。", instr="Lückentext", size=22.5, gap=8)
f.head("算一算　Rechne aus", 25)
f.ex("B1", "單選", "B", "249 plus 249 ist 498.",
     "兩袋福袋一共幾元？", opts=["A. 249元", "B. 498元", "C. 231元"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "10 mal 5 ist 50.",
     "5個人去工展會，門票一共幾元？", opts=["A. 10元", "B. 25元", "C. 50元"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["年度回顧", "藍莓文", "芙莉蓮", "福袋"],
            ["12月2日到3日上線，周杰倫稱霸", "每天一拳頭藍莓，連吃一個月", "11月24日到2027年1月3日，旺角", "一袋249元，頭獎台積電股票"],
            ["a", "b", "c", "d"],
            ["Jahresrückblick — 2. und 3. Dez. online, Jay Chou an der Spitze.",
             "Blaubeer-Post: eine Faust täglich, einen Monat.",
             "Frieren — 24. Nov. bis 3. Jan. 2027, Mong Kok.",
             "Glücksbeutel: NT$249, Hauptpreis 1 TSMC-Aktie."],
            instr="Zuordnen")
f.end_report()

rx = COLX[3]
image(p, "harbour.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的維多利亞港（資料照片）。香港今昔，海一樣藍。",
        "Photo: Unknown author — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "年度回顧小檔　Wrapped", 25, "sans", True, OLIVE); yy += 56
for t in [
"上線：12月2日到3日",
"本地榜單：周杰倫、MrBeast稱霸",
"說法：每年12月初最大的集體儀式",
"藍莓文：超過6萬讚，ETtoday熱門第1",
"平價替代：秋刀魚、葡萄、青花菜",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　Und du?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "你的年度回顧第一名是誰？藍莓實測，你敢試一個月嗎？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Wer ist die Nr. 1 in deinem Jahresrückblick? Würdest du den Blaubeer-Test einen Monat lang wagen?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 418, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "動漫展小檔　Anime", 25, "sans", True, OLIVE); yy += 56
for t in [
"芙莉蓮：11月24日到2027年1月3日",
"地點：旺角創興廣場，5大展區",
"小魔女DoReMi：12月4日起，同場地",
"孤獨搖滾：11月13日起，啟德雙子匯",
"工展會：12月12日到2027年1月4日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 436
p.rect(rx, by4, CW, 570, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "福袋小檔　Glücksbeutel", 25, "sans", True, OLIVE); yy += 56
for t in [
"開賣：12月1日，一袋249元",
"限量：10萬袋",
"頭獎：台積電股票1張，2名",
"現金獎：1萬元，20名",
"二獎：台積電10股，300名，開卡立即抽",
"登錄抽開獎：2027年2月19日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "Glücksbeutel: NT$249, 100.000 Stück. Hauptpreis: 1 TSMC-Aktie (2 Gewinner). Ziehung am 19. Feb. 2027.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ============================================================ P6 · deep read
CURPAGE[0] = 6
p = BSPage4()
p.band("深讀　Vertiefung", "Lucerna", "第6版　暖冬深讀　黑面琵鷺　讀時間軸　Warmer Winter, Löffler und die Zeitachse")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 860, tag="P6-main")
f.title("暖冬遲到，數字怎麼說", 32)
f.byline("Redaktionsbericht — Quelle: Taiwan Typhoon Forum, Definition des CWA, Dez. 2026")
f.para("先看時間軸，再排一週的行程：12月14日流星雨、15日《沙丘》、16日《復聯》、18日劉德華和德國市集桃園場、20日臺北馬拉松。一週每天都有大事，先看時間軸，再決定先去哪一件。")
f.para("暖冬遲到，先看三個數字：白天31到32度，12月還穿短袖；冷氣團門檻是台北最低溫14度以下，截至12月7日首波還沒來；近30年平均首波12月8日報到，今年可能更晚。")
f.para("12月14日前後有降溫訊號，但強度未必達到冷氣團標準。暖冬不等於一直不冷，氣溫可能突然下降。看數字，不看感覺。")
f.gloss("Plane die Woche zuerst mit der Zeitachse. Drei Zahlen zum warmen Winter: tagsüber 31–32 °C, Schwelle 14 °C, Schnitt 8. Dez.")
f.title("黑面琵鷺選台南過冬", 32)
f.para("全球約四分之一的黑面琵鷺選擇在台南過冬。台南七股、學甲一帶的濕地，是每年冬季賞黑琵的熱點，配合台南市政府的生態導覽和保育宣導。")
f.para("12月正值黑琵過冬高峰。濕地邊走一走，就能看到牠們站在淺水裡找東西吃。")
f.gloss("Etwa ein Viertel aller Schwarzgesichtlöffler weltweit überwintert in Tainan; die Feuchtgebiete von Qigu und Xuejia sind die besten Orte, sie zu sehen. Der Dezember ist der Höhepunkt der Überwinterung, mit Öko-Führungen und Naturschutzaktionen der Stadt.")
f.end_report()

# ---- chart: Dec 14-20 timeline (7 days, 6 intervals) ----
chy = 900
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "12月14日到20日時間軸　Eine Woche auf einer Zeitachse — alle wichtigen Termine auf einer Linie", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 6.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for i, d in enumerate(["12/14", "12/15", "12/16", "12/17", "12/18", "12/19", "12/20"]):
    x = X0 + i * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, d, 20, "serif", False, INK, anchor="middle")
EVENTS = [(0, "流星雨"), (1, "沙丘"), (2, "復聯5"), (4, "劉德華"), (6, "馬拉松")]
for idx, name in EVENTS:
    x = X0 + idx * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x, AXIS - 22, name, 21, "serif", True, INK, anchor="middle")
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "12/14 流星雨極大 · 12/15 沙丘上映 · 12/16 復聯5上映 · 12/18 劉德華、德國市集桃園場 · 12/20 馬拉松。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "Die großen Termine: Sternschnuppen, 《沙丘》, 《復聯5》, Andy Lau, deutscher Markt in Taoyuan, Marathon.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 96, 2560, tag="P6-ex")
e.head("看圖答題　Zeitachse lesen", 25)
e.ex("B2", "單選", "A", "14. Dez. ist das Maximum — frühester Termin.",
     "時間軸上，最早的是哪一件大事？", opts=["A. 流星雨極大", "B. 馬拉松", "C. 劉德華開唱"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "Vom 14. bis 15. Dez. liegt 1 Tag dazwischen.",
     "12月14日到12月15日，中間隔幾天？", opts=["A. 2天", "B. 1天", "C. 3天"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Der Marathon ist der späteste Termin auf der Zeitachse.",
     "時間軸上，最晚的是哪一件？", opts=["A. 沙丘上映", "B. 復聯5上映", "C. 馬拉松"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Vom 14. bis 20. Dez. liegen 6 Tage dazwischen.",
     "12月14日到12月20日，中間隔幾天？", opts=["A. 6天", "B. 5天", "C. 7天"], size=22.5, gap=8)
e.head("深讀測驗　Vertiefungsquiz", 25)
e.ex("B2", "單選", "B", "Anfang Dezember: in Taipei tagsüber 31–32 °C.",
     "12月初台北白天高溫幾度？", opts=["A. 14度", "B. 31到32度", "C. 17度"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Kaltluftmasse heißt: Tiefsttemperatur in Taipei unter 14 °C.",
     "冷氣團的定義是什麼？", opts=["A. 台北最低溫32度以下", "B. 台北最低溫17度以下", "C. 台北最低溫14度以下"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Erste Kaltluftmasse im Schnitt am 8. Dez.",
     "近30年平均首波冷氣團哪天報到？", opts=["A. 12月8日", "B. 12月14日", "C. 12月31日"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Etwa ein Viertel der Löffler überwintert in Tainan.",
     "全球約幾分之一的黑面琵鷺在台南過冬？", opts=["A. 二分之一", "B. 三分之一", "C. 四分之一"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Qigu und Xuejia: die besten Orte für Löffler.",
     "台南哪裡是賞黑琵的熱點？", opts=["A. 玉山", "B. 墾丁", "C. 七股、學甲"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Erst Zeitachse ansehen, dann entscheiden.",
     "排一週的行程，先做什麼？", opts=["A. 先看時間軸", "B. 先買票", "C. 先查天氣"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("填一填　Lücken füllen", 25)
e.ex("B2", "完成句子", "時間軸", "Plane die Woche: erst die Zeitachse ansehen.",
     "先看___，再排一週的行程。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "31", "Anfang Dezember: in Taipei tagsüber 31–32 °C.",
     "12月初台北白天高溫___到32度。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "14", "Kaltluftmasse heißt: Tiefsttemperatur in Taipei unter 14 °C.",
     "冷氣團的定義是台北最低溫___度以下。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "8", "Im 30-Jahres-Schnitt kommt die erste am 8. Dez.",
     "近30年平均首波12月___日報到。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "四分之一", "Etwa ein Viertel der Löffler überwintert in Tainan.",
     "全球約___的黑面琵鷺在台南過冬。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "七股", "Qigu und Xuejia: die besten Orte für Löffler.",
     "___、學甲一帶的濕地是賞黑琵熱點。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "18", "Andy Lau singt ab 18. Dez.",
     "劉德華12月___日開唱。", instr="Lückentext", size=22.5, gap=8)
e.ex("B2", "完成句子", "20", "Der Marathon startet am 20. Dez.",
     "馬拉松12月___日開跑。", instr="Lückentext", size=22.5, gap=8)
e.end_report()

rx = COLX[3]
by = 208
p.rect(rx, by, CW, 760, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "數字一覽　In Zahlen", 25, "sans", True, OLIVE); yy += 56
for t in [
"流星雨：12月14日22:00極大，每小時150顆",
"沙丘：12月15日上映，復聯5：12月16日",
"馬拉松：12月20日06:30，約2.8萬人",
"暖冬：白天31到32°C，門檻14°C",
"首波：近30年平均12月8日報到",
"黑琵：全球約四分之一在台南過冬",
"福袋：一袋249元，限量10萬袋",
"工展會：超過900攤，門票10元",
"莫內展：57件真跡、53位藝術家",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 760 + 18
p.rect(rx, by2, CW, 504, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "看流星雨三問　Drei Fragen", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "第一，時間幾點？極大期是晚上10點，凌晨2時前後最多。第二，地點在哪裡？河濱公園、合歡山、墾丁、鹿野高台。第三，穿什麼？晚上冷，厚外套不能少。三個問題問完，再出門。", 22, "serif", False, INK, CW - 44, 1.36) + 6
p.para(rx + 22, yy + 21, "Vor dem Sternschnuppen-Schauen drei Fragen: um wie viel Uhr? wo? was anziehen? Abends ist es kalt — eine dicke Jacke muss mit.", 19.5, "sans", False, GREY, CW - 44, 1.35)
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
