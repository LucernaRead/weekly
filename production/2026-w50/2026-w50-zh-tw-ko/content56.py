# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P5 youth, P6 deep read.
# P5: Stray Kids Taipei Dome Dec 12 + Dec 5 concert-night review (filled 2026-12-06)
#     + AAA Kaohsiung review (Day 1 winners filled; Day 2 pending, evening
#     follow-up) + Ashin Dec 6 review (pending, evening follow-up).
# P6: Christmas-economy deep read — Dec 12, the busiest day; timeline Dec 7-13.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P5 · youth
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　청년", "Lucerna", "第5版　Stray Kids　開唱夜　AAA　Stray Kids, 콘서트 밤, AAA")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P5-main")
f.title("Stray Kids大巨蛋，12月12日開唱", 32)
f.para("Stray Kids台北只有一場：世界巡演〈RUN IT TAIPEI〉12月12日（週六）晚上6點在台北大巨蛋開唱，票價2,880元到6,880元，VIP套票7,880元，門票還在賣。台北市政府把12月12日下午2點到晚上10點列為重大活動，散場時捷運國父紀念館站人多，要提早出門。")
f.para("同一個巡演的香港站12月5日在啟德體育園，現場情況請見右邊的現場框。第一次在台北大巨蛋開專場，對歌迷來說，是今年最重要的一晚。")
f.gloss("Stray Kids는 12월 12일 타이베이 다쥐단에서 공연한다. 대만에서는 이 한 번뿐이며 티켓은 아직 판매 중이다. 티켓은 NT$2,880부터 NT$6,880까지, 공연이 끝나면 MRT 궈푸 기념관역이 붐비니 일찍 나와야 한다.")
f.title("12月5日，台港同夜開唱", 32)
f.para("12月5日（週六）晚上，台北和香港同一晚有四場大秀：劉若英《飛行日》巡演最終回，晚上6點30分在台北小巨蛋；韓國獨立搖滾JANNABI亞巡最終站，晚上6點在台北流行音樂中心；Stray Kids在香港啟德體育園；RubberBand《沐光公園》音樂會，晚上7點30分在西九文化區安盛竹翠公園。香港迪士尼聖誕音樂會最後兩場也在12月5日、6日晚上7點15分，鋼琴家涂毓麟和超過100位香港兒童合唱團一起演出。")
f.para("四場演出的現場情況，請見右邊的現場框。想去的人，要先查票價和交通：JANNABI票價1,980元到4,980元，Stray Kids香港站座位799港元到2,299港元，RubberBand票價580、780、980港元。")
f.gloss("12월 5일 밤, 타이베이와 홍콩에서는 같은 밤에 4개의 큰 공연이 열린다. 유약영은 샤오쥐단에서, JANNABI는 베이류에서, Stray Kids는 카이탁에서, RubberBand는 시주에서 공연한다. 디즈니 크리스마스 콘서트 마지막 두 공연도 12월 5일과 6일에 열리며 피아니스트 도육린과 어린이 합창단이 함께한다.")
f.title("AAA高雄兩天，阿信小巨蛋開唱", 32)
f.para("第11屆AAA亞洲明星盛典12月5日（週六）、6日（週日）在高雄國家體育場連續兩天舉行，首度雙日，兩天一共10萬張門票售罄。12月5日由TWICE子瑜和ZEROBASEONE成韓彬主持，台灣代表告五人登台；12月6日由IVE張員瑛和池昌旭主持，子瑜改以歌手身分演出。得獎名單請見右邊的現場框。阿信第一次個人演唱會《ASHIN LIVE 阿信．創作現場｜不見不散》12月6日（週日）晚上7點在台北小巨蛋，阿信出道至今創作超過246首歌曲，票價800元到4,500元。現場情況請見右邊的現場框。")
f.gloss("제11회 AAA 아시아 아티스트 어워즈는 12월 5일과 6일, 가오슝 국가체육장. 이틀 동안 티켓 10만 장이 매진됐다. 쯔위는 첫날 사회를 보고 둘째 날은 가수로 무대에 올랐다. 아신의 첫 솔로 콘서트는 12월 6일, 타이베이 아레나. 티켓은 NT$800부터 NT$4,500까지.")
f.box("練習例子　연습 예시", [
    ("Stray Kids台北場最高票價6,880元，最低2,880元，6,880減2,880等於4,000元。RubberBand兩張980港元的票，980加980等於1,960港元。", "serif", False, INK, 22, 1.4),
    ("算一算：最高票價和最低票價相差多少？兩張980港元的票，一共多少？", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　이해했나요?", 25)
f.ex("B1", "單選", "A", "Stray Kids는 12월 12일 타이베이에서 공연한다.",
     "Stray Kids台北演唱會在哪天？", opts=["A. 12月12日", "B. 12月5日", "C. 12月13日"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Stray Kids는 18:00에 시작한다.",
     "Stray Kids台北場幾點開始？", opts=["A. 18:30", "B. 18:00", "C. 19:30"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "유약영은 타이베이 아레나에서 노래한다.",
     "12月5日劉若英在哪裡開唱？", opts=["A. 北流", "B. 啟德", "C. 台北小巨蛋"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "JANNABI 티켓 최저가는 NT$1,980이다.",
     "JANNABI台北場票價最低多少？", opts=["A. NT$800", "B. NT$1,980", "C. NT$4,980"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "AAA는 가오슝 국가체육장에서 열린다.",
     "AAA今年在哪裡舉行？", opts=["A. 高雄國家體育場", "B. 台北小巨蛋", "C. 啟德體育園"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "아신 티켓 최고가는 NT$4,500이다.",
     "阿信個人演唱會票價最高多少？", opts=["A. NT$800", "B. NT$1,980", "C. NT$4,500"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　빈칸 채우기", 25)
f.ex("B1", "完成句子", "大巨蛋", "Stray Kids는 타이베이 다쥐단에서 공연한다.",
     "Stray Kids台北場在___開唱。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "飛行日", "유약영 《飛行日》 투어 최종 공연.",
     "12月5日，劉若英《___》巡演最終回在小巨蛋。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "亞巡", "JANNABI 아시아 투어 최종 공연.",
     "JANNABI這次是___最終站。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "沐光公園", "RubberBand 《沐光公園》 콘서트.",
     "RubberBand《___》音樂會在西九。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "10", "AAA는 이틀 동안 티켓 10만 장이 매진됐다.",
     "AAA兩天一共___萬張門票售罄。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "246", "아신은 데뷔 이후 246곡 이상을 작곡했다.",
     "阿信出道至今創作逾___首歌曲。", instr="빈칸 채우기", size=22.5, gap=8)
f.head("算一算　계산해 보기", 25)
f.ex("B1", "單選", "B", "6,880 빼기 2,880은 4,000이다.",
     "Stray Kids最高6,880元，最低2,880元，相差多少？", opts=["A. NT$3,000", "B. NT$4,000", "C. NT$2,000"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "980 더하기 980은 1,960이다.",
     "RubberBand兩張980港元的票，一共多少？", opts=["A. HK$980", "B. HK$2,940", "C. HK$1,960"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["劉若英", "JANNABI", "Stray Kids", "RubberBand"],
            ["小巨蛋18:30，巡演最終回", "北流18:00，亞巡最終站", "台北大巨蛋12月12日，台灣唯一一場", "西九19:30，《沐光公園》"],
            ["a", "b", "c", "d"],
            ["유약영은 타이베이 아레나에서 18:30에 《飛行日》 투어 최종 공연을 노래한다.",
             "JANNABI 타이베이 공연은 18:00에 시작하며 아시아 투어 최종 공연이다.",
             "Stray Kids는 타이베이 다쥐단에서 12월 12일에 공연한다. 대만에서는 이 한 번뿐이다.",
             "RubberBand는 시주에서 19:30에 《沐光公園》을 노래한다."],
            instr="짝짓기")
f.end_report()

rx = COLX[3]
image(p, "harbour.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的維多利亞港（資料照片）。香港今昔，海一樣藍。",
        "Photo: Unknown author — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "Stray Kids小檔　Stray Kids 파일", 25, "sans", True, OLIVE); yy += 56
for t in [
    "日期：12月12日（六）18:00",
    "地點：台北大巨蛋，台灣唯一一場",
    "票價：2,880到6,880元，VIP 7,880元",
    "門票：還在賣",
    "交通：捷運國父紀念館站，散場人多",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　여러분은요?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "12月12日兩場大秀，你最想去哪一場？耶誕演唱會還是Stray Kids？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "12월 12일에는 큰 공연이 두 개 있다. 어디에 가고 싶나? 크리스마스 콘서트인가, Stray Kids인가?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 418, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "12月5日開唱夜一覽　콘서트의 밤", 25, "sans", True, OLIVE); yy += 56
for t in [
    "劉若英：小巨蛋18:30，巡演最終回",
    "JANNABI：北流18:00，亞巡最終站",
    "Stray Kids：香港啟德體育園",
    "RubberBand：西九19:30，《沐光公園》",
    "迪士尼：12月5、6日19:15，城堡前舞台",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 436
p.rect(rx, by4, CW, 731, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "現場與得獎　현장 리포트", 25, "sans", True, OLIVE); yy += 56
for t in [
    "劉若英：小巨蛋3小時、27首歌；4年53城112場巡演落幕。",
    "JANNABI唱了《淚橋》。Stray Kids香港30首歌，安可兩次，8人全員。",
    "RubberBand：西九3小時、29首歌，安可兩次，6號唱了《夢之延續》。",
    "AAA第一天大賞：ATEEZ、RIIZE、ITZY；影帝金宣虎、影后高允真。告五人得獎，高允真一人拿三獎。第二天：TXT、CORTIS、NMIXX。",
    "第二天演員大賞：朴志訓、邊佑錫、金裕貞；阿信33首歌，安可兩次。",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "12월 5일: 유약영 27곡, JANNABI, Stray Kids 30곡, RubberBand 29곡. AAA: ATEEZ, RIIZE, ITZY, TXT, CORTIS, NMIXX. 아신 33곡.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ============================================================ P6 · deep read
CURPAGE[0] = 6
p = BSPage4()
p.band("深讀　심층 읽기", "Lucerna", "第6版　12月12日深讀　讀時間軸　12월 12일을 깊이 읽다, 타임라인 읽기")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 860, tag="P6-main")
f.title("12月12日星期六，本週最忙的一天", 32)
f.byline("편집부　출처: 행사 안내, 2026년 11월 30일 정리.")
f.para("12月12日（週六）是本週最忙的一天：耶誕城巨星演唱會晚上6點到10點在新北市民廣場，Stray Kids晚上6點在台北大巨蛋，德國聖誕市集台北場上午11點到晚上9點在圓山花博公園。同一晚兩場大秀、一個市集，先選一件，其他的留到下次。")
f.para("耶誕經濟有多大？新北耶誕城展45天，德國聖誕市集台北場84攤，香港冬日巡禮全城超過十萬份優惠。一個週末能花多少？先看時間軸，再看預算：演唱會免費入場，市集要看想買什麼，Stray Kids門票2,880元起。出門前問三個問題：時間幾點？地點在哪裡？預算多少？問完再出門。")
f.gloss("12월 12일은 이번 주 가장 바쁜 날이다. 크리스마스 콘서트, Stray Kids, 마켓이 같은 날 열린다. 크리스마스랜드는 45일, 독일 마켓 타이베이 회장은 84개 점포, 홍콩 윈터페스트는 10만 개가 넘는 혜택이 있다. 먼저 타임라인을 보고, 예산을 보고, 하나를 고른다. 이것이 바로 취사선택이다.")
f.end_report()

# ---- chart: Dec 7-13 timeline (7 days, 6 intervals) ----
chy = 900
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "12월 7일부터 13일 타임라인　일주일을 타임라인에 — 모든 큰 날짜를 한 줄로", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 6.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for i, d in enumerate(["12/7", "12/8", "12/9", "12/10", "12/11", "12/12", "12/13"]):
    x = X0 + i * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, d, 20, "serif", False, INK, anchor="middle")
EVENTS = [(0, "大雪新制"), (1, "阿凡達"), (4, "市集開幕"), (5, "演唱會"), (6, "菊展閉幕")]
for idx, name in EVENTS:
    x = X0 + idx * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x, AXIS - 22, name, 21, "serif", True, INK, anchor="middle")
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "12/7 大雪、零股新制 · 12/8 阿凡達典藏版 · 12/11 市集開幕 · 12/12 演唱會 · 12/13 菊展閉幕。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "이번 주 주요 소식: 대설, 소액주 신제도, 아바타 컬렉터스판, 마켓 개막, 콘서트, 국화전 폐막.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 96, 2560, tag="P6-ex")
e.head("看圖答題　타임라인을 읽고 답하기", 25)
e.ex("B2", "單選", "A", "12월 7일은 대설이자 소액주 신제도가 시행되는 날이다.",
     "時間軸上，最早的是哪一件大事？", opts=["A. 大雪、零股新制", "B. 演唱會", "C. 市集開幕"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "12월 7일부터 12월 8일까지는 1일 간격이다.",
     "12月7日到12月8日，中間隔幾天？", opts=["A. 2天", "B. 1天", "C. 3天"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "국화전은 타임라인에서 가장 늦은 일이다.",
     "時間軸上，最晚的是哪一件？", opts=["A. 阿凡達典藏版", "B. 市集開幕", "C. 菊展閉幕"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "12월 11일부터 12월 13일까지는 2일 간격이다.",
     "12月11日到12月13日，中間隔幾天？", opts=["A. 2天", "B. 1天", "C. 3天"], size=22.5, gap=8)
e.head("深讀測驗　심층 읽기 퀴즈", 25)
e.ex("B2", "單選", "B", "12월 12일 밤에는 크리스마스 콘서트와 Stray Kids 공연이 있다.",
     "12月12日晚上6點，台北和新北各有一場大秀，哪兩場？", opts=["A. 菊展和市集", "B. 耶誕演唱會和Stray Kids", "C. AAA和阿信"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "독일 크리스마스 마켓 타이베이 회장은 84개 점포다.",
     "德國聖誕市集台北場有幾攤？", opts=["A. 45攤", "B. 19攤", "C. 84攤"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "크리스마스랜드는 45일이다.",
     "新北耶誕城展幾天？", opts=["A. 45天", "B. 17天", "C. 7天"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "콘서트는 18:00부터 22:00까지다.",
     "耶誕演唱會12月12日幾點到幾點？", opts=["A. 17:30到23:00", "B. 18:00到22:00", "C. 19:00到22:00"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "윈터페스트는 도시 전체에서 10만 개가 넘는 혜택이 있다.",
     "香港冬日巡禮全城有多少優惠？", opts=["A. 一萬份", "B. 十萬份", "C. 超過十萬份"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "먼저 시간, 장소, 예산을 묻자.",
     "看活動之前，先問哪三個問題？", opts=["A. 時間、地點、預算", "B. 天氣、票價、交通", "C. 日期、人數、門票"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("填一填　빈칸 채우기", 25)
e.ex("B2", "完成句子", "時間軸", "먼저 타임라인을 보고, 어디에 갈지 정하자.",
     "先看___，再決定去哪一件。", instr="빈칸 채우기", size=22.5, gap=8)
e.ex("B2", "完成句子", "忙", "12월 12일은 이번 주 가장 바쁜 날이다.",
     "12月12日是本週最___的一天。", instr="빈칸 채우기", size=22.5, gap=8)
e.ex("B2", "完成句子", "取捨", "같은 날에는 모든 행사를 다 볼 수 없다. 취사선택을 배우자.",
     "同一天看不完所有活動，要學會___。", instr="빈칸 채우기", size=22.5, gap=8)
e.ex("B2", "完成句子", "6", "콘서트는 18:00에 시작한다.",
     "耶誕城巨星演唱會12月12日晚上___點開始。", instr="빈칸 채우기", size=22.5, gap=8)
e.ex("B2", "完成句子", "花博", "독일 마켓 타이베이 회장은 위안산 화보공원에 있다.",
     "德國市集台北場在圓山___公園。", instr="빈칸 채우기", size=22.5, gap=8)
e.ex("B2", "完成句子", "2,880", "Stray Kids 티켓은 NT$2,880부터.",
     "Stray Kids門票___元起。", instr="빈칸 채우기", size=22.5, gap=8)
e.ex("B2", "完成句子", "13", "국화전은 12월 13일까지다.",
     "菊展12月___日閉幕。", instr="빈칸 채우기", size=22.5, gap=8)
e.ex("B2", "完成句子", "45", "크리스마스랜드는 12월 27일까지, 45일이다.",
     "耶誕城展到12月27日，一共___天。", instr="빈칸 채우기", size=22.5, gap=8)
e.end_report()

rx = COLX[3]
by = 208
p.rect(rx, by, CW, 760, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "數字一覽　숫자로 보기", 25, "sans", True, OLIVE); yy += 56
for t in [
    "耶誕演唱會：12月12、13日，19組歌手",
    "Stray Kids：台北唯一一場，門票還在賣",
    "德國市集：台北場84攤，三場最多",
    "耶誕城：11月13日到12月27日，一共45天",
    "冬日巡禮：全城超過十萬份優惠",
    "大雪：12月7日，二十四節氣第21個",
    "零股：12月7日起，9點開盤",
    "菊展：約13萬盆，12月13日閉幕",
    "阿凡達：典藏版12月8日，12段刪減片段",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 760 + 18
p.rect(rx, by2, CW, 504, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "看活動三問　세 가지 질문", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "第一，時間幾點？第二，地點在哪裡？第三，預算多少？三個問題問完，再出門。同一天看不完所有活動，先選一件最想看的，其他的看轉播、留到下次。", 22, "serif", False, INK, CW - 44, 1.36) + 6
p.para(rx + 22, yy + 21, "나가기 전에 세 가지 질문. 몇 시? 어디? 예산은 얼마? 먼저 가장 보고 싶은 것을 고르자.", 19.5, "sans", False, GREY, CW - 44, 1.35)
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
