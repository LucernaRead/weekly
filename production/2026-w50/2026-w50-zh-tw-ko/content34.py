# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P3 culture, P4 sport.
# P3: Hong Kong WinterFest + Shilin chrysanthemum show (closes Dec 13)
#     + Dec 11 films + Avatar collector's edition (Dec 8, not Dec 19).
# P4: TPBL Dec 12-13 games + last-week six results TO-FILL + Hong Kong squash
#     + yacht show + basketball words.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P3 · culture
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　문화", "Lucerna", "第3版　冬日巡禮　菊展閉幕　電影上映　윈터페스트, 국화전, 영화")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P3-main")
f.title("香港冬日巡禮，三區小鎮", 32)
f.para("香港冬日巡禮有三區小鎮：中環、尖沙咀、銅鑼灣。11月18日到明年1月5日，是歷來最大的一次。中環皇后像廣場有22米高的戶外聖誕樹，是歷年最高的，還有12米蒸汽火車和聖誕市集，逢星期四到星期日開市。")
f.para("中環的燈光秀每天晚上6點到11點，每30分鐘一場。尖沙咀海濱每晚有投影，銅鑼灣11月25日起加入，全城有超過十萬份冬日優惠。香港這個冬天，三區都很好逛。")
f.gloss("홍콩 윈터페스트는 중환, 침사추이, 통뤄완 3개 구역에서 11월 18일부터 내년 1월 5일까지 열리며 역대 최대 규모다. 중환에는 22m 크리스마스 트리와 12m 증기기관차가 있고, 라이트쇼는 30분마다 열린다. 도시 전체에 10만 개가 넘는 겨울 혜택이 있다.")
f.title("士林官邸菊展，最後一週", 32)
f.para("士林官邸菊展12月13日閉幕。2026士林官邸菊展11月27日到12月13日（週日）在士林官邸公園舉行，主題是「菊映方圓」，15大主題展區，展出約13萬盆菊花。去年菊展累計約45萬人次入園。")
f.para("展期間有攝影比賽、套色明信片，每週末還有花藝體驗課。交通：捷運淡水信義線士林站2號出口，步行約10分鐘。最後一週，想看菊花的人要把握時間。")
f.gloss("스린 관디 국화전은 11월 27일부터 12월 13일까지, 주제는 「菊映方圓」, 15개의 테마 구역, 약 13만 송이의 국화. 지난해에는 약 45만 명이 방문했다. MRT 스린역 2번 출구에서 도보 약 10분.")
f.title("12月11日電影上映，阿凡達出典藏版", 32)
f.para("台灣12月11日（週五）上映三部電影：《紐約古書店尋寶記》《暴雪》《M.I.S.S.I.O.N. 歌劇般的潛入搜查官》，最後一部是日本音樂喜劇，道枝駿佑主演。週末看電影，可以先選一部。")
f.para("《阿凡達：火與燼》典藏版12月8日（週二）發行數位版和4K UHD，裡面有12段刪減片段。注意：12月19日不是新上映，那是去年首映一週年。金馬得獎片還在熱議：Dcard電影板上，金馬63得獎名單是熱門話題，《雙囍》得了3項，與《功夫》並列本屆最多。")
f.gloss("12월 11일 대만에서 영화 세 편이 개봉한다. 아바타 컬렉터스판은 12월 8일에 발매되며 삭제 장면 12편이 수록돼 있다. 12월 19일은 지난해 초연 1주년이지 새 개봉이 아니다. 금마장 63회 수상 명단은 Dcard 영화 게시판에서 화제다. 《雙囍》는 3관왕으로 《功夫》와 공동 최다 수상작이다.")
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column (D6, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("讀懂了嗎？　이해했나요?", 25)
f.ex("A2", "單選", "A", "《雙囍》는 3관왕으로 《功夫》와 공동 최다 수상작이다.",
     "《雙囍》得了幾項？", opts=["A. 3項", "B. 4項", "C. 2項"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "중환 크리스마스 트리는 22m 높이다.",
     "香港冬日巡禮中環聖誕樹有多高？", opts=["A. 22米", "B. 12米", "C. 30米"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "국화전은 스린 관디 공원에서 열린다.",
     "菊展在哪裡？", opts=["A. 中正紀念堂", "B. 圓山花博公園", "C. 士林官邸公園"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "아바타 컬렉터스판은 12월 8일에 발매된다.",
     "阿凡達典藏版哪天發行？", opts=["A. 12月19日", "B. 12月8日", "C. 12月11日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "12월 11일에 영화 세 편이 개봉한다.",
     "12月11日上映幾部電影？", opts=["A. 3部", "B. 2部", "C. 4部"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "윈터페스트에는 3개의 크리스마스타운이 있다.",
     "冬日巡禮有幾個聖誕小鎮？", opts=["A. 2個", "B. 4個", "C. 3個"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　빈칸 채우기", 25)
f.ex("A2", "完成句子", "22", "중환 크리스마스 트리는 22m 높이다.",
     "中環聖誕樹有___米高。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("A2", "完成句子", "方圓", "국화전의 주제는 「菊映方圓」이다.",
     "菊展的主題是「菊映___」。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "8", "아바타 컬렉터스판은 12월 8일에 발매된다.",
     "《阿凡達：火與燼》典藏版12月___日發行。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "3", "《雙囍》는 3관왕으로 《功夫》와 공동 최다 수상작이다.",
     "《雙囍》得了___項，與《功夫》並列本屆最多。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "13", "국화전에는 약 13만 송이의 국화가 전시돼 있다.",
     "菊展展出約___萬盆菊花。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "蒸汽火車", "중환에는 12m 증기기관차가 있다.",
     "中環聖誕小鎮有一列12米___。", instr="빈칸 채우기", size=22.5, gap=8)
# Keep the 算一算 header with its exercises (W48 Build 5).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("算一算　계산해 보기", 25)
f.ex("B1", "單選", "B", "11월 27일부터 30일은 4일, 12월의 13일을 더하면 모두 17일.",
     "菊展11月27日到12月13日，一共幾天？", opts=["A. 16天", "B. 17天", "C. 18天"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "22 빼기 12는 10이다.",
     "中環聖誕樹22米，蒸汽火車12米，聖誕樹比火車高幾米？", opts=["A. 10米", "B. 12米", "C. 8米"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["冬日巡禮", "菊展", "阿凡達", "雙囍"],
            ["中環22米聖誕樹，三區小鎮", "士林官邸，12月13日閉幕", "典藏版12月8日發行，有12段刪減片段", "金馬63得了3項，與《功夫》並列最多"],
            ["a", "b", "c", "d"],
            ["冬日巡禮 — 중환 22m 크리스마스 트리, 3개 구역.",
             "국화전 — 스린 관디, 12월 13일에 폐막.",
             "아바타 — 컬렉터스판은 12월 8일에 발매되며 삭제 장면 12편이 수록돼 있다.",
             "雙囍 — 금마장 63회에서 3관왕, 《功夫》와 공동 최다."],
            instr="짝짓기")
f.end_report()

rx = COLX[3]
image(p, "stage.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的劇場舞台（資料照片）。從舞台到銀幕，故事一直在演。",
        "Photo: Webster & Stevens — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "冬日巡禮小表　윈터페스트 파일", 25, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "你呢？　여러분은요?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "你最想去哪一個聖誕小鎮？菊展最後一週，你會去看嗎？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "어느 크리스마스타운에 가장 가고 싶나? 국화전은 마지막 주인데 보러 갈까?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 450, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "菊展小檔　국화전 파일", 25, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "電影小檔　영화 파일", 25, "sans", True, OLIVE); yy += 56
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
p.band("體育　스포츠", "Lucerna", "第4版　TPBL本週四場　香港壁球　이번 주 TPBL 4경기, 홍콩 스쿼시")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 1020, tag="P4-main")
f.title("TPBL本週四場，週末每天兩場", 32)
f.byline("편집부　출처: TPBL 일정, 2026–27 시즌.")
f.para("TPBL本週四場比賽：12月12日（週六）兩場，下午2點半新北中信特攻對桃園台啤永豐雲豹，下午5點福爾摩沙夢想家對新北國王；12月13日（週日）兩場，下午2點半特攻對高雄全家海神，下午5點夢想家對台北台新戰神。週末每天兩場，球迷可以看個夠。")
f.para("開季排名到11月28日：海神4勝2敗第1，國王3勝2敗第2。上週六場比賽的賽果（12月2日、4日、5日、6日），請見右邊的待補框。12月12日到13日四場比賽的對戰組合，請見右邊的賽程小表。")
f.gloss("이번 주 TPBL은 4경기다. 12월 12일 2경기(특공 대 레오파즈, 드리머즈 대 킹스), 12월 13일 2경기(특공 대 아쿠아스, 드리머즈 대 마스). 시즌 초 순위: 아쿠아스 4승 2패 1위, 킹스 3승 2패 2위.")
f.title("香港壁球公開賽收尾，遊艇展在西貢", 32)
f.para("香港壁球公開賽11月30日到12月6日舉行，本週收尾。香港國際遊艇展12月3日到6日在西貢舉行。壁球是香港主場賽事，遊艇展在西貢一帶。兩場活動的賽果和現場情況，請見右邊的待補框。")
f.gloss("홍콩 스쿼시 오픈은 11월 30일부터 12월 6일까지, 이번 주에 끝난다. 홍콩 국제 보트쇼는 12월 3일부터 6일까지 사이쿵에서 열린다.")
f.title("籃球詞卡　Basketball words", 32)
f.para("主場：在自己的場地打球，叫主場；客場：去別人的場地打球，叫客場。例行賽：每一隊都要打36場的常規賽，叫例行賽。勝敗：贏了叫勝，輸了叫敗——海神4勝2敗，就是贏4場、輸2場。")
f.gloss("단어 4개: 홈 경기(집에서 경기), 원정 경기(남의 집에 가서 경기), 정규 시즌(상시 시즌), 승패(이기고 지는 것).")
f.end_report()

# ---- chart: Dec 11-13 TPBL timeline (3 days, 2 intervals) ----
chy = 1070
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "12월 11일부터 13일 일정　이번 주 TPBL 경기 — 4경기, 하루 2경기", 27, "sans", True, OLIVE)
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
p.text(MX, chart_end + 56, "12월 12일 2경기(특공 대 레오파즈, 드리머즈 대 킹스), 12월 13일 2경기(특공 대 아쿠아스, 드리머즈 대 마스).", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 64, 2560, tag="P4-ex")
e.head("讀懂了嗎？　이해했나요?", 25)
e.ex("B1", "單選", "C", "12월 12일 오후 2시 30분에는 특공 대 레오파즈 경기가 있다.",
     "TPBL 12月12日下午2點半誰對誰？", opts=["A. 夢想家對國王", "B. 特攻對海神", "C. 特攻對雲豹"], size=22, gap=6)
e.ex("B1", "單選", "A", "12월 12일에는 TPBL 경기가 두 개 있다.",
     "12月12日有幾場TPBL比賽？", opts=["A. 2場", "B. 1場", "C. 3場"], size=22, gap=6)
e.ex("B1", "單選", "C", "아쿠아스는 4승 2패로 1위다.",
     "開季排名第1是誰？", opts=["A. 國王", "B. 戰神", "C. 海神"], size=22, gap=6)
e.ex("B1", "單選", "B", "아쿠아스는 시즌 초 4승 2패다.",
     "海神開季戰績是？", opts=["A. 3勝2敗", "B. 4勝2敗", "C. 2勝4敗"], size=22, gap=6)
e.ex("B1", "單選", "C", "스쿼시 오픈은 11월 30일부터 12월 6일까지 열린다.",
     "香港壁球公開賽哪天收尾？", opts=["A. 12月3日", "B. 12月5日", "C. 12月6日"], size=22, gap=6)
e.ex("B1", "單選", "A", "보트쇼는 사이쿵에서 열린다.",
     "香港國際遊艇展在哪裡？", opts=["A. 西貢", "B. 中環", "C. 銅鑼灣"], size=22, gap=6)
e.head("填一填　빈칸 채우기", 25)
e.ex("B1", "完成句子", "特攻", "12월 12일, 특공 대 레오파즈.",
     "12月12日，___對雲豹。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "國王", "12월 12일, 드리머즈 대 킹스.",
     "12月12日，夢想家對___。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "戰神", "12월 13일, 드리머즈 대 마스.",
     "12月13日，夢想家對___。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "1", "아쿠아스는 4승 2패로 1위다.",
     "海神4勝2敗，排第___。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "6", "스쿼시 오픈은 11월 30일부터 12월 6일까지 열린다.",
     "香港壁球公開賽11月30日到12月___日舉行。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "西貢", "보트쇼는 사이쿵에서 열린다.",
     "遊艇展在___舉行。", instr="빈칸 채우기", size=22, gap=6)
# Keep the 看圖答題 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("看圖答題　그림을 읽고 답하기", 25)
e.ex("B1", "單選", "C", "타임라인에서는 12월 12일에 경기가 2개 있다.",
     "時間軸上，12月12日有幾場比賽？", opts=["A. 1場", "B. 3場", "C. 2場"], size=22, gap=6)
e.ex("B1", "單選", "B", "12월 11일부터 12월 13일까지는 2일 간격이다.",
     "12月11日到12月13日，中間隔幾天？", opts=["A. 1天", "B. 2天", "C. 3天"], size=22, gap=6)
e.match_set("B1", "配對",
            ["特攻", "夢想家", "海神", "國王"],
            ["12月12日對雲豹，12月13日對海神", "12月12日對國王，12月13日對戰神", "開季4勝2敗，排第1", "開季3勝2敗，排第2"],
            ["a", "b", "c", "d"],
            ["특공은 이번 주 2경기다. 12월 12일은 레오파즈전, 12월 13일은 아쿠아스전.",
             "드리머즈는 이번 주 2경기다. 12월 12일은 킹스전, 12월 13일은 마스전.",
             "아쿠아스 — 아쿠아스, 4승 2패로 1위.",
             "킹스 — 킹스, 3승 2패로 2위."],
            instr="짝짓기")
e.end_report()

rx = COLX[3]
image(p, "basketball.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "一百多年前，騎馬打籃球（資料照片）。一百年後，TPBL本週又有四場比賽。",
        "Photo: Bain News Service — Public domain (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "TPBL本週賽程　이번 주 경기", 25, "sans", True, OLIVE); yy += 56
for t in [
    "12月12日（六）14:30 特攻－雲豹",
    "12月12日（六）17:00 夢想家－國王",
    "12月13日（日）14:30 特攻－海神",
    "12月13日（日）17:00 夢想家－戰神",
    "開季排名：海神4勝2敗第1，國王3勝2敗第2",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 300, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "本週賽果（待補）　이번 주 결과", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "12月2日、12月4日、12月5日、12月6日六場比賽的賽果，還有香港壁球公開賽的賽果，截稿後補。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "TO-FILL: results of the six games (Dec 2, Dec 4, Dec 5, Dec 6) and the Hong Kong Squash Open — fill in after the games.", 20, "sans", False, GREY, CW - 44, 1.3)
p.rect(rx, by + 558 + 318, CW, 250, fill=BOX)
yy = by + 558 + 318 + 18
p.text(rx + 22, yy + 26, "你呢？　여러분은요?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "本週四場比賽，你最想看哪一場？你支持哪一隊？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "이번 주 4경기 중 어느 경기를 가장 보고 싶나? 어느 팀을 응원하나?", 20, "sans", False, GREY, CW - 44, 1.3)
p.para(rx, by + 558 + 318 + 250 + 18 + 20, "HBL提醒：男子組複賽12月14日到20日在新竹，女子組預賽第二階段12月19日到27日也在新竹，本週還沒開打，下週見。", 20, "serif", False, GREY, CW, 1.3)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
