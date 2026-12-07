# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P3 culture, P4 sport.
# P3: Hong Kong WinterFest + Shilin chrysanthemum show (closes Dec 13)
#     + Dec 11 films + Avatar collector's edition (Dec 8, not Dec 19).
# P4: TPBL Dec 12-13 games + last-week six results (Dec 2/4/5 filled 2026-12-06;
#     Dec 6 games + squash champions filled 2026-12-07 build 12, evening follow-up)
#     + Hong Kong squash + yacht show + basketball words.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-en/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P3 · culture
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Culture", "Lucerna", "第3版　冬日巡禮　菊展閉幕　電影上映　WinterFest, chrysanthemums and films")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P3-main")
f.title("香港冬日巡禮，三區小鎮", 32)
f.para("香港冬日巡禮有三區小鎮：中環、尖沙咀、銅鑼灣。11月18日到明年1月5日，是歷來最大的一次。中環皇后像廣場有22米高的戶外聖誕樹，是歷年最高的，還有12米蒸汽火車和聖誕市集，逢星期四到星期日開市。")
f.para("中環的燈光秀每天晚上6點到11點，每30分鐘一場。尖沙咀海濱每晚有投影，銅鑼灣11月25日起加入，全城有超過十萬份冬日優惠。香港這個冬天，三區都很好逛。")
f.gloss("Hong Kong WinterFest covers three districts — Central, Tsim Sha Tsui and Causeway Bay — from Nov 18 to Jan 5, the biggest yet. Central has a 22-metre Christmas tree and a 12-metre steam train, a light show every 30 minutes, and over 100,000 winter offers across the city.")
f.title("士林官邸菊展，最後一週", 32)
f.para("士林官邸菊展12月13日閉幕。2026士林官邸菊展11月27日到12月13日（週日）在士林官邸公園舉行，主題是「菊映方圓」，15大主題展區，展出約13萬盆菊花。去年菊展累計約45萬人次入園。")
f.para("展期間有攝影比賽、套色明信片，每週末還有花藝體驗課。交通：捷運淡水信義線士林站2號出口，步行約10分鐘。最後一週，想看菊花的人要把握時間。")
f.gloss("The Shilin Residence chrysanthemum show runs Nov 27 to Dec 13, themed “菊映方圓”, with 15 theme zones and about 130,000 pots of chrysanthemums. Last year about 450,000 people visited. Take the MRT to Shilin Station, exit 2, about a 10-minute walk.")
f.title("12月11日電影上映，阿凡達出典藏版", 32)
f.para("台灣12月11日（週五）上映三部電影：《紐約古書店尋寶記》《暴雪》《M.I.S.S.I.O.N. 歌劇般的潛入搜查官》，最後一部是日本音樂喜劇，道枝駿佑主演。週末看電影，可以先選一部。")
f.para("《阿凡達：火與燼》典藏版12月8日（週二）發行數位版和4K UHD，裡面有12段刪減片段。注意：12月19日不是新上映，那是去年首映一週年。金馬得獎片還在熱議：Dcard電影板上，金馬63得獎名單是熱門話題，《雙囍》得了3項，與《功夫》並列本屆最多。")
f.gloss("Three films open in Taiwan on Dec 11, and the Avatar collector's edition comes out Dec 8 with 12 deleted scenes. Dec 19 is the first anniversary of last year's premiere, not a new opening. The Golden Horse 63 winners' list is hot on Dcard's film board, and 《雙囍》 took 3 awards, tied with 《功夫》 for the most this year.")
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column (D6, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("讀懂了嗎？　Did you get it?", 25)
f.ex("A2", "單選", "A", "《雙囍》 took 3 awards, tied with 《功夫》 for the most this year.",
     "《雙囍》得了幾項？", opts=["A. 3項", "B. 4項", "C. 2項"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "The Central Christmas tree is 22 metres tall.",
     "香港冬日巡禮中環聖誕樹有多高？", opts=["A. 22米", "B. 12米", "C. 30米"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Chrysanthemums: Shilin Residence Park.",
     "菊展在哪裡？", opts=["A. 中正紀念堂", "B. 圓山花博公園", "C. 士林官邸公園"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "The Avatar collector's edition comes out Dec 8.",
     "阿凡達典藏版哪天發行？", opts=["A. 12月19日", "B. 12月8日", "C. 12月11日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Three films open on Dec 11.",
     "12月11日上映幾部電影？", opts=["A. 3部", "B. 2部", "C. 4部"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "WinterFest has three Christmas districts.",
     "冬日巡禮有幾個聖誕小鎮？", opts=["A. 2個", "B. 4個", "C. 3個"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Fill in", 25)
f.ex("A2", "完成句子", "22", "The Central Christmas tree is 22 metres tall.",
     "中環聖誕樹有___米高。", instr="Fill in", size=22.5, gap=8)
f.ex("A2", "完成句子", "方圓", "Theme: 「菊映方圓」.",
     "菊展的主題是「菊映___」。", instr="Fill in", size=22.5, gap=8)
f.ex("B1", "完成句子", "8", "The Avatar collector's edition comes out Dec 8.",
     "《阿凡達：火與燼》典藏版12月___日發行。", instr="Fill in", size=22.5, gap=8)
f.ex("B1", "完成句子", "3", "《雙囍》 took 3 awards, tied with 《功夫》 for the most this year.",
     "《雙囍》得了___項，與《功夫》並列本屆最多。", instr="Fill in", size=22.5, gap=8)
f.ex("B1", "完成句子", "13", "About 130,000 pots of chrysanthemums.",
     "菊展展出約___萬盆菊花。", instr="Fill in", size=22.5, gap=8)
f.ex("B1", "完成句子", "蒸汽火車", "Central has a 12-metre steam train.",
     "中環聖誕小鎮有一列12米___。", instr="Fill in", size=22.5, gap=8)
# Keep the 算一算 header with its exercises (W48 Build 5).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("算一算　Work it out", 25)
f.ex("B1", "單選", "B", "Nov 27–30 (4) + 13 days in Dec = 17.",
     "菊展11月27日到12月13日，一共幾天？", opts=["A. 16天", "B. 17天", "C. 18天"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "22 minus 12 equals 10.",
     "中環聖誕樹22米，蒸汽火車12米，聖誕樹比火車高幾米？", opts=["A. 10米", "B. 12米", "C. 8米"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["冬日巡禮", "菊展", "阿凡達", "雙囍"],
            ["中環22米聖誕樹，三區小鎮", "士林官邸，12月13日閉幕", "典藏版12月8日發行，有12段刪減片段", "金馬63得了3項，與《功夫》並列最多"],
            ["a", "b", "c", "d"],
            ["WinterFest — Central's 22-metre tree, three districts.",
             "Chrysanthemums, Shilin: ends Dec 13.",
             "Avatar collector's edition, Dec 8: 12 deleted scenes.",
             "《雙囍》: 3 awards, Golden Horse 63 — tied for the most."],
            instr="Match")
f.end_report()

rx = COLX[3]
image(p, "stage.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的劇場舞台（資料照片）。從舞台到銀幕，故事一直在演。",
        "Photo: Webster & Stevens — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "冬日巡禮小表　WinterFest file", 25, "sans", True, OLIVE); yy += 56
for t in [
    "中環：22米聖誕樹，12米蒸汽火車",
    "燈光秀：18:00到23:00，每30分鐘一場",
    "市集：星期四到星期日",
    "尖沙咀：海濱投影",
    "銅鑼灣：11月25日起加入",
    "優惠：全城超過十萬份",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　Over to you", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "你最想去哪一個聖誕小鎮？菊展最後一週，你會去看嗎？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Which Christmas town do you most want to visit? The chrysanthemum show is in its last week — will you go?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 450, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "菊展小檔　Chrysanthemum file", 25, "sans", True, OLIVE); yy += 56
for t in [
    "日期：11月27日到12月13日",
    "主題：菊映方圓",
    "展區：15大主題展區，約13萬盆",
    "人次：去年約45萬人次",
    "交通：士林站2號出口步行約10分鐘",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 468
p.rect(rx, by4, CW, 430, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "電影小檔　Film file", 25, "sans", True, OLIVE); yy += 56
for t in [
    "上映：12月11日三部電影",
    "典藏版：阿凡達12月8日，12段刪減片段",
    "注意：12月19日是去年首映一週年",
    "金馬：《雙囍》3項，與《功夫》並列最多",
    "熱議：Dcard電影板金馬名單熱帖",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ============================================================ P4 · sport
CURPAGE[0] = 4
p = BSPage4()
p.band("體育　Sport", "Lucerna", "第4版　TPBL本週四場　香港壁球　Four TPBL games and Hong Kong squash")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 1020, tag="P4-main")
f.title("TPBL本週四場，週末每天兩場", 32)
f.byline("Staff report — Source: TPBL schedule, 2026–27 season")
f.para("TPBL本週四場比賽：12月12日（週六）兩場，下午2點半新北中信特攻對桃園台啤永豐雲豹，下午5點福爾摩沙夢想家對新北國王；12月13日（週日）兩場，下午2點半特攻對高雄全家海神，下午5點夢想家對台北台新戰神。週末每天兩場，球迷可以看個夠。")
f.para("開季排名到11月28日：海神4勝2敗第1，國王3勝2敗第2。上週六場比賽的賽果（12月2日、4日、5日、6日），請見右邊的賽果框。12月12日到13日四場比賽的對戰組合，請見右邊的賽程小表。")
f.gloss("The TPBL has four games this week: two on Dec 12 (DEA vs. Leopards, Dreamers vs. Kings) and two on Dec 13 (DEA vs. Aquas, Dreamers vs. Braves). Season standings: the Aquas are 4–2 in first place, the Kings 3–2 in second.")
f.title("香港壁球公開賽收尾，遊艇展在西貢", 32)
f.para("香港壁球公開賽11月30日到12月6日舉行，本週收尾。香港國際遊艇展12月3日到6日在西貢舉行。壁球是香港主場賽事，遊艇展在西貢一帶。壁球決賽的情況，請見右邊的賽果框。")
f.gloss("The Hong Kong Squash Open runs Nov 30 to Dec 6 and closes this week; the Hong Kong International Boat Show runs Dec 3–6 in Sai Kung.")
f.title("籃球詞卡　Basketball words", 32)
f.para("主場：在自己的場地打球，叫主場；客場：去別人的場地打球，叫客場。例行賽：每一隊都要打36場的常規賽，叫例行賽。勝敗：贏了叫勝，輸了叫敗——海神4勝2敗，就是贏4場、輸2場。")
f.gloss("Four words: 主場 (playing at home), 客場 (playing away), 例行賽 (the regular season), 勝敗 (winning and losing).")
f.end_report()

# ---- chart: Dec 11-13 TPBL timeline (3 days, 2 intervals) ----
chy = 1070
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "12月11日到13日賽程　This week's TPBL games — four games, two per day", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 2.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for d in range(11, 14):
    x = X0 + (d - 11) * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, f"12/{d}", 20, "serif", False, INK, anchor="middle")
EVENTS = [(12, "12日兩場"), (13, "13日兩場")]
for t, name in EVENTS:
    x = X0 + (t - 11) * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x, AXIS - 22, name, 21, "serif", True, INK, anchor="middle")
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "12/12 特攻－雲豹、夢想家－國王 · 12/13 特攻－海神、夢想家－戰神。週末每天兩場。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "Two games on Dec 12 (DEA vs. Leopards, Dreamers vs. Kings); two on Dec 13 (DEA vs. Aquas, Dreamers vs. Braves).", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 64, 2560, tag="P4-ex")
e.head("讀懂了嗎？　Did you get it?", 25)
e.ex("B1", "單選", "C", "On Dec 12 at 2:30 p.m., DEA play the Leopards.",
     "TPBL 12月12日下午2點半誰對誰？", opts=["A. 夢想家對國王", "B. 特攻對海神", "C. 特攻對雲豹"], size=22, gap=6)
e.ex("B1", "單選", "A", "There are two TPBL games on Dec 12.",
     "12月12日有幾場TPBL比賽？", opts=["A. 2場", "B. 1場", "C. 3場"], size=22, gap=6)
e.ex("B1", "單選", "C", "The Aquas are 4–2, in 1st place.",
     "開季排名第1是誰？", opts=["A. 國王", "B. 戰神", "C. 海神"], size=22, gap=6)
e.ex("B1", "單選", "B", "The Aquas opened the season 4–2.",
     "海神開季戰績是？", opts=["A. 3勝2敗", "B. 4勝2敗", "C. 2勝4敗"], size=22, gap=6)
e.ex("B1", "單選", "C", "The Squash Open runs Nov 30 to Dec 6.",
     "香港壁球公開賽哪天收尾？", opts=["A. 12月3日", "B. 12月5日", "C. 12月6日"], size=22, gap=6)
e.ex("B1", "單選", "A", "The yacht show is held in Sai Kung.",
     "香港國際遊艇展在哪裡？", opts=["A. 西貢", "B. 中環", "C. 銅鑼灣"], size=22, gap=6)
e.head("填一填　Fill in", 25)
e.ex("B1", "完成句子", "特攻", "On Dec 12, DEA play the Leopards.",
     "12月12日，___對雲豹。", instr="Fill in", size=22, gap=6)
e.ex("B1", "完成句子", "國王", "On Dec 12, the Dreamers play the Kings.",
     "12月12日，夢想家對___。", instr="Fill in", size=22, gap=6)
e.ex("B1", "完成句子", "戰神", "On Dec 13, the Dreamers play the Braves.",
     "12月13日，夢想家對___。", instr="Fill in", size=22, gap=6)
e.ex("B1", "完成句子", "1", "The Aquas are 4–2, in 1st place.",
     "海神4勝2敗，排第___。", instr="Fill in", size=22, gap=6)
e.ex("B1", "完成句子", "6", "The Squash Open runs Nov 30 to Dec 6.",
     "香港壁球公開賽11月30日到12月___日舉行。", instr="Fill in", size=22, gap=6)
e.ex("B1", "完成句子", "西貢", "The yacht show is held in Sai Kung.",
     "遊艇展在___舉行。", instr="Fill in", size=22, gap=6)
# Keep the 看圖答題 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("看圖答題　Read the chart", 25)
e.ex("B1", "單選", "C", "On the timeline, Dec 12 has two games.",
     "時間軸上，12月12日有幾場比賽？", opts=["A. 1場", "B. 3場", "C. 2場"], size=22, gap=6)
e.ex("B1", "單選", "B", "From Dec 11 to Dec 13 is 2 days in between.",
     "12月11日到12月13日，中間隔幾天？", opts=["A. 1天", "B. 2天", "C. 3天"], size=22, gap=6)
e.match_set("B1", "配對",
            ["特攻", "夢想家", "海神", "國王"],
            ["12月12日對雲豹，12月13日對海神", "12月12日對國王，12月13日對戰神", "開季4勝2敗，排第1", "開季3勝2敗，排第2"],
            ["a", "b", "c", "d"],
            ["DEA twice: Leopards Dec 12, Aquas Dec 13.",
             "Dreamers twice: Kings Dec 12, Braves Dec 13.",
             "Aquas — the Aquas, 4–2, in 1st place.",
             "Kings — the Kings, 3–2, in 2nd place."],
            instr="Match")
e.end_report()

rx = COLX[3]
image(p, "basketball.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "一百多年前，騎馬打籃球（資料照片）。一百年後，TPBL本週又有四場比賽。",
        "Photo: Bain News Service — Public domain (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "TPBL本週賽程　Games", 25, "sans", True, OLIVE); yy += 56
for t in [
    "12月12日（六）14:30 特攻－雲豹",
    "12月12日（六）17:00 夢想家－國王",
    "12月13日（日）14:30 特攻－海神",
    "12月13日（日）17:00 夢想家－戰神",
    "開季排名：海神4勝2敗第1，國王3勝2敗第2",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 932, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "本週賽果　Results", 25, "sans", True, OLIVE); yy += 56
for t in [
    "12月2日：國王104比99戰神",
    "12月4日：國王98比79特攻",
    "12月5日：海神143比102雲豹",
    "半場84分、全場143分，破聯盟紀錄",
    "12月5日：攻城獅加時96比92勝戰神",
    "攻城獅隊史例行賽第100勝",
    "12月6日：海神109比107夢想家",
    "蘇文儒0.2秒準絕殺，海神4連勝",
    "12月6日：攻城獅87比78特攻",
    "陳力生20分，攻城獅主場二連勝",
    "女單冠軍：艾舒比妮3比2勝艾哈瑪美",
    "男單冠軍：阿薩爾3比0勝柯爾",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "Aquas won 109-107 on a 0.2-second buzzer-beater; Lioneers 87-78. Squash: Asal and ElSherbini.", 20, "sans", False, GREY, CW - 44, 1.3)
p.rect(rx, by + 558 + 950, CW, 250, fill=BOX)
yy = by + 558 + 950 + 18
p.text(rx + 22, yy + 26, "你呢？　Over to you", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "本週四場比賽，你最想看哪一場？你支持哪一隊？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Four games this week — which one do you most want to watch? Which team do you support?", 20, "sans", False, GREY, CW - 44, 1.3)
p.para(rx, by + 558 + 950 + 250 + 18 + 20, "HBL提醒：男子組複賽12月14日到20日在新竹，女子組預賽第二階段12月19日到27日也在新竹，本週還沒開打，下週見。", 20, "serif", False, GREY, CW, 1.3)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
