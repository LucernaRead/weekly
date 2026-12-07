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

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-it/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P3 · culture
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Cultura", "Lucerna", "第3版　冬日巡禮　菊展閉幕　電影上映　WinterFest, crisantemi, film")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P3-main")
f.title("香港冬日巡禮，三區小鎮", 32)
f.para("香港冬日巡禮有三區小鎮：中環、尖沙咀、銅鑼灣。11月18日到明年1月5日，是歷來最大的一次。中環皇后像廣場有22米高的戶外聖誕樹，是歷年最高的，還有12米蒸汽火車和聖誕市集，逢星期四到星期日開市。")
f.para("中環的燈光秀每天晚上6點到11點，每30分鐘一場。尖沙咀海濱每晚有投影，銅鑼灣11月25日起加入，全城有超過十萬份冬日優惠。香港這個冬天，三區都很好逛。")
f.gloss("Il WinterFest di Hong Kong è in tre zone — Central, Tsim Sha Tsui e Causeway Bay — dal 18 novembre al 5 gennaio: è il più grande di sempre. A Central ci sono un albero di Natale di 22 metri e un treno a vapore di 12 metri, uno spettacolo di luci ogni 30 minuti e più di centomila offerte invernali in tutta la città.")
f.title("士林官邸菊展，最後一週", 32)
f.para("士林官邸菊展12月13日閉幕。2026士林官邸菊展11月27日到12月13日（週日）在士林官邸公園舉行，主題是「菊映方圓」，15大主題展區，展出約13萬盆菊花。去年菊展累計約45萬人次入園。")
f.para("展期間有攝影比賽、套色明信片，每週末還有花藝體驗課。交通：捷運淡水信義線士林站2號出口，步行約10分鐘。最後一週，想看菊花的人要把握時間。")
f.gloss("La mostra dei crisantemi di Shilin va dal 27 novembre al 13 dicembre, tema 「菊映方圓」: 15 grandi aree tematiche, circa 130.000 crisantemi. L'anno scorso circa 450.000 visitatori. Uscita 2 della stazione MRT Shilin, circa 10 minuti a piedi.")
f.title("12月11日電影上映，阿凡達出典藏版", 32)
f.para("台灣12月11日（週五）上映三部電影：《紐約古書店尋寶記》《暴雪》《M.I.S.S.I.O.N. 歌劇般的潛入搜查官》，最後一部是日本音樂喜劇，道枝駿佑主演。週末看電影，可以先選一部。")
f.para("《阿凡達：火與燼》典藏版12月8日（週二）發行數位版和4K UHD，裡面有12段刪減片段。注意：12月19日不是新上映，那是去年首映一週年。金馬得獎片還在熱議：Dcard電影板上，金馬63得獎名單是熱門話題，《雙囍》得了3項，與《功夫》並列本屆最多。")
f.gloss("L'11 dicembre escono tre film a Taiwan; l'edizione da collezione di Avatar esce l'8 dicembre, con 12 scene tagliate. Il 19 dicembre è il primo anniversario della prima dell'anno scorso, non una nuova uscita. La lista dei vincitori dei Golden Horse 63 è molto discussa sul forum cinema di Dcard; 《雙囍》 ha vinto 3 premi, a pari merito con 《功夫》.")
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column (D6, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("讀懂了嗎？　Hai capito?", 25)
f.ex("A2", "單選", "A", "《雙囍》 ha vinto 3 premi, a pari merito con 《功夫》.",
     "《雙囍》得了幾項？", opts=["A. 3項", "B. 4項", "C. 2項"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "L'albero di Natale di Central è alto 22 metri.",
     "香港冬日巡禮中環聖誕樹有多高？", opts=["A. 22米", "B. 12米", "C. 30米"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "La mostra dei crisantemi è al Parco Shilin.",
     "菊展在哪裡？", opts=["A. 中正紀念堂", "B. 圓山花博公園", "C. 士林官邸公園"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "L'edizione da collezione di 阿凡達 esce l'8 dicembre.",
     "阿凡達典藏版哪天發行？", opts=["A. 12月19日", "B. 12月8日", "C. 12月11日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "L'11 dicembre escono tre film.",
     "12月11日上映幾部電影？", opts=["A. 3部", "B. 2部", "C. 4部"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Il WinterFest ha tre villaggi.",
     "冬日巡禮有幾個聖誕小鎮？", opts=["A. 2個", "B. 4個", "C. 3個"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Completare", 25)
f.ex("A2", "完成句子", "22", "L'albero di Natale di Central è alto 22 metri.",
     "中環聖誕樹有___米高。", instr="Completare", size=22.5, gap=8)
f.ex("A2", "完成句子", "方圓", "Il tema della mostra dei crisantemi è 「菊映方圓」.",
     "菊展的主題是「菊映___」。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "8", "L'edizione da collezione di 阿凡達 esce l'8 dicembre.",
     "《阿凡達：火與燼》典藏版12月___日發行。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "3", "《雙囍》 ha vinto 3 premi, a pari merito con 《功夫》.",
     "《雙囍》得了___項，與《功夫》並列本屆最多。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "13", "La mostra dei crisantemi espone circa 130.000 crisantemi.",
     "菊展展出約___萬盆菊花。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "蒸汽火車", "A Central c'è un treno a vapore di 12 metri.",
     "中環聖誕小鎮有一列12米___。", instr="Completare", size=22.5, gap=8)
# Keep the 算一算 header with its exercises (W48 Build 5).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("算一算　Calcola", 25)
f.ex("B1", "單選", "B", "Dal 27 al 30 novembre: 4 giorni; più i 13 di dicembre: 17 in tutto.",
     "菊展11月27日到12月13日，一共幾天？", opts=["A. 16天", "B. 17天", "C. 18天"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "22 meno 12 fa 10.",
     "中環聖誕樹22米，蒸汽火車12米，聖誕樹比火車高幾米？", opts=["A. 10米", "B. 12米", "C. 8米"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["冬日巡禮", "菊展", "阿凡達", "雙囍"],
            ["中環22米聖誕樹，三區小鎮", "士林官邸，12月13日閉幕", "典藏版12月8日發行，有12段刪減片段", "金馬63得了3項，與《功夫》並列最多"],
            ["a", "b", "c", "d"],
            ["WinterFest — albero di Natale di 22 metri a Central, tre villaggi.",
             "菊展 — a Shilin, chiude il 13 dicembre.",
             "阿凡達 — l'edizione da collezione esce l'8 dicembre, con 12 scene tagliate.",
             "雙囍 — 3 premi ai Golden Horse 63, a pari merito con 《功夫》."],
            instr="Abbinare")
f.end_report()

rx = COLX[3]
image(p, "stage.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的劇場舞台（資料照片）。從舞台到銀幕，故事一直在演。",
        "Photo: Webster & Stevens — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "冬日巡禮小表　WinterFest", 25, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "你呢？　E tu?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "你最想去哪一個聖誕小鎮？菊展最後一週，你會去看嗎？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Quale villaggio vorresti visitare? La mostra chiude il 13 dicembre: ci andrai?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 450, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "菊展小檔　I crisantemi", 25, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "電影小檔　Scheda film", 25, "sans", True, OLIVE); yy += 56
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
p.band("體育　Sport", "Lucerna", "第4版　TPBL本週四場　香港壁球　Quattro partite TPBL, squash di Hong Kong")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 1020, tag="P4-main")
f.title("TPBL本週四場，週末每天兩場", 32)
f.byline("本報訊　資料來源：TPBL賽程，2026–27賽季")
f.para("TPBL本週四場比賽：12月12日（週六）兩場，下午2點半新北中信特攻對桃園台啤永豐雲豹，下午5點福爾摩沙夢想家對新北國王；12月13日（週日）兩場，下午2點半特攻對高雄全家海神，下午5點夢想家對台北台新戰神。週末每天兩場，球迷可以看個夠。")
f.para("開季排名到11月28日：海神4勝2敗第1，國王3勝2敗第2。上週六場比賽的賽果（12月2日、4日、5日、6日），請見右邊的賽果框。12月12日到13日四場比賽的對戰組合，請見右邊的賽程小表。")
f.gloss("Questa settimana la TPBL ha quattro partite: il 12 dicembre due (特攻–雲豹, 夢想家–國王), il 13 dicembre due (特攻–海神, 夢想家–戰神). Classifica di inizio stagione: 海神 4 vittorie e 2 sconfitte, 1º; 國王 3 vittorie e 2 sconfitte, 2º.")
f.title("香港壁球公開賽收尾，遊艇展在西貢", 32)
f.para("香港壁球公開賽11月30日到12月6日舉行，本週收尾。香港國際遊艇展12月3日到6日在西貢舉行。壁球是香港主場賽事，遊艇展在西貢一帶。壁球決賽的情況，請見右邊的賽果框。")
f.gloss("L'Hong Kong Squash Open va dal 30 novembre al 6 dicembre e si chiude questa settimana; la Fiera internazionale degli yacht di Hong Kong è dal 3 al 6 dicembre a Sai Kung.")
f.title("籃球詞卡　Basketball words", 32)
f.para("主場：在自己的場地打球，叫主場；客場：去別人的場地打球，叫客場。例行賽：每一隊都要打36場的常規賽，叫例行賽。勝敗：贏了叫勝，輸了叫敗——海神4勝2敗，就是贏4場、輸2場。")
f.gloss("Quattro parole: 主場 (giocare in casa), 客場 (giocare fuori casa), 例行賽 (stagione regolare), 勝敗 (vincere e perdere).")
f.end_report()

# ---- chart: Dec 11-13 TPBL timeline (3 days, 2 intervals) ----
chy = 1070
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "Calendario 11–13 dicembre　Le partite TPBL della settimana — quattro partite, due al giorno", 27, "sans", True, OLIVE)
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
p.text(MX, chart_end + 56, "12月12日兩場（特攻對雲豹、夢想家對國王）；12月13日兩場（特攻對海神、夢想家對戰神）。", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 64, 2560, tag="P4-ex")
e.head("讀懂了嗎？　Hai capito?", 25)
e.ex("B1", "單選", "C", "Il 12 dicembre alle 14:30 i 特攻 affrontano i 雲豹.",
     "TPBL 12月12日下午2點半誰對誰？", opts=["A. 夢想家對國王", "B. 特攻對海神", "C. 特攻對雲豹"], size=22, gap=6)
e.ex("B1", "單選", "A", "Il 12 dicembre ci sono due partite TPBL.",
     "12月12日有幾場TPBL比賽？", opts=["A. 2場", "B. 1場", "C. 3場"], size=22, gap=6)
e.ex("B1", "單選", "C", "I 海神 hanno 4 vittorie e 2 sconfitte: sono al 1º posto.",
     "開季排名第1是誰？", opts=["A. 國王", "B. 戰神", "C. 海神"], size=22, gap=6)
e.ex("B1", "單選", "B", "I 海神 iniziano la stagione con 4 vittorie e 2 sconfitte.",
     "海神開季戰績是？", opts=["A. 3勝2敗", "B. 4勝2敗", "C. 2勝4敗"], size=22, gap=6)
e.ex("B1", "單選", "C", "L'Open di squash si tiene dal 30 novembre al 6 dicembre.",
     "香港壁球公開賽哪天收尾？", opts=["A. 12月3日", "B. 12月5日", "C. 12月6日"], size=22, gap=6)
e.ex("B1", "單選", "A", "La fiera degli yacht si tiene a Sai Kung.",
     "香港國際遊艇展在哪裡？", opts=["A. 西貢", "B. 中環", "C. 銅鑼灣"], size=22, gap=6)
e.head("填一填　Completare", 25)
e.ex("B1", "完成句子", "特攻", "Il 12 dicembre i 特攻 affrontano i 雲豹.",
     "12月12日，___對雲豹。", instr="Completare", size=22, gap=6)
e.ex("B1", "完成句子", "國王", "Il 12 dicembre i 夢想家 affrontano i 國王.",
     "12月12日，夢想家對___。", instr="Completare", size=22, gap=6)
e.ex("B1", "完成句子", "戰神", "Il 13 dicembre i 夢想家 affrontano i 戰神.",
     "12月13日，夢想家對___。", instr="Completare", size=22, gap=6)
e.ex("B1", "完成句子", "1", "I 海神 hanno 4 vittorie e 2 sconfitte: sono al 1º posto.",
     "海神4勝2敗，排第___。", instr="Completare", size=22, gap=6)
e.ex("B1", "完成句子", "6", "L'Open di squash si tiene dal 30 novembre al 6 dicembre.",
     "香港壁球公開賽11月30日到12月___日舉行。", instr="Completare", size=22, gap=6)
e.ex("B1", "完成句子", "西貢", "La fiera degli yacht si tiene a Sai Kung.",
     "遊艇展在___舉行。", instr="Completare", size=22, gap=6)
# Keep the 看圖答題 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("看圖答題　Leggi il grafico", 25)
e.ex("B1", "單選", "C", "Sulla linea del tempo, il 12 dicembre ci sono due partite.",
     "時間軸上，12月12日有幾場比賽？", opts=["A. 1場", "B. 3場", "C. 2場"], size=22, gap=6)
e.ex("B1", "單選", "B", "Dall'11 al 13 dicembre passano 2 giorni.",
     "12月11日到12月13日，中間隔幾天？", opts=["A. 1天", "B. 2天", "C. 3天"], size=22, gap=6)
e.match_set("B1", "配對",
            ["特攻", "夢想家", "海神", "國王"],
            ["12月12日對雲豹，12月13日對海神", "12月12日對國王，12月13日對戰神", "開季4勝2敗，排第1", "開季3勝2敗，排第2"],
            ["a", "b", "c", "d"],
            ["I 特攻 giocano due partite questa settimana: il 12 dicembre contro i 雲豹, il 13 contro i 海神.",
             "I 夢想家 giocano due partite questa settimana: il 12 dicembre contro i 國王, il 13 contro i 戰神.",
             "海神 — i 海神, 4 vittorie e 2 sconfitte, al 1º posto.",
             "國王 — i 國王, 3 vittorie e 2 sconfitte, al 2º posto."],
            instr="Abbinare")
e.end_report()

rx = COLX[3]
image(p, "basketball.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "一百多年前，騎馬打籃球（資料照片）。一百年後，TPBL本週又有四場比賽。",
        "Photo: Bain News Service — Public domain (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "TPBL本週賽程　Calendario", 25, "sans", True, OLIVE); yy += 56
for t in [
    "12月12日（六）14:30 特攻－雲豹",
    "12月12日（六）17:00 夢想家－國王",
    "12月13日（日）14:30 特攻－海神",
    "12月13日（日）17:00 夢想家－戰神",
    "開季排名：海神4勝2敗第1，國王3勝2敗第2",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 958, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "本週賽果　Risultati", 25, "sans", True, OLIVE); yy += 56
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
yy = p.para(rx + 22, yy + 21, "Gli Aquas hanno vinto 109–107 con un canestro allo scadere a 0,2 secondi dalla fine; i Lioneers 87–78. Squash: Asal ed ElSherbini.", 20, "sans", False, GREY, CW - 44, 1.3)
p.rect(rx, by + 558 + 976, CW, 250, fill=BOX)
yy = by + 558 + 976 + 18
p.text(rx + 22, yy + 26, "你呢？　E tu?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "本週四場比賽，你最想看哪一場？你支持哪一隊？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Quattro partite: quale vorresti vedere? Quale squadra tifi?", 20, "sans", False, GREY, CW - 44, 1.3)
p.para(rx, by + 558 + 976 + 250 + 18 + 20, "HBL提醒：男子組複賽12月14日到20日在新竹，女子組預賽第二階段12月19日到27日也在新竹，本週還沒開打，下週見。", 20, "serif", False, GREY, CW, 1.3)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
