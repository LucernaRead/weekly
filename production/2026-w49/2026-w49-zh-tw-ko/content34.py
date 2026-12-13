# -*- coding: utf-8 -*-
# W49 zh-tw core, VOL.6: P3 culture, P4 sport.
# P3: Golden Horse winning films in cinemas + Taiwan Reading Festival (15th)
#     + Hong Kong Disneyland Christmas concerts + WinterFest.
# P4: TPBL four games this week (results filled 2026-12-13) + football + basketball words.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-tw-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P3 · culture
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　문화", "Lucerna", "第3版　得獎片　閱讀節　迪士尼　수상작, 독서 페스티벌, 디즈니")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P3-main")
f.title("金馬得獎片進戲院", 32)
f.para("典禮結束之後，得獎片陸續進戲院。《善男信女》現正熱映中，台灣11月20日已經上映，香港10月29日就上映了。《雙囍》可以在Netflix收看，《女孩》2026年5月已經在LINE TV上架。得獎片進戲院，不要錯過。")
f.para("《滄海琴聲》得了最佳動畫片和最佳改編劇本兩個獎，已經在新加坡、西班牙放映，台灣正式上映的檔期還在安排中。想看的人，可以先留意戲院的最新公告。")
f.gloss("시상식 후 수상작들이 극장에 온다. 《善男信女》은 대만에서 상영 중(11월 20일부터. 홍콩에서는 10월 29일부터), 《雙囍》은 Netflix에서, 《女孩》은 2026년 5월부터 LINE TV에서. 최우수 애니메이션상과 최우수 각색상을 받은 《滄海琴聲》은 싱가포르와 스페인에서 상영됐다. 대만 개봉일은 아직 정해지지 않았다.")
f.title("臺灣閱讀節，第15年", 32)
f.para("臺灣閱讀節邁入第15年，12月5日（週六）、6日（週日）在中正紀念堂，每天上午10點到下午5點。今年的主題是「閱見新視界」，有書香大市集、歡樂故事村、世界交享閱、好書交換、創客活動，親子、青年都可以去。")
f.para("台北市立圖書館的「城市書森」行動書車也在同一場地，是年度壓軸場，上午10點到下午6點，有覆面漂書、閱讀遊戲和書森占卜。喜歡書的人，這個週末不要錯過。")
f.gloss("대만 독서 페스티벌은 올해 15주년이다. 12월 5·6일, 장개석 기념관, 매일 10:00~17:00. 주제는 「閱見新視界」(See New Horizons in Reading). 북 마켓, 이야기 마을, 책 교환, 만들기 활동이 있다. 타이베이 시립 도서관 이동 도서관이 연말 피날레로 참여한다.")
f.title("迪士尼聖誕音樂會，12月5日登場", 32)
f.para("香港迪士尼聖誕音樂 Live!只演四場，12月5日（週六）、6日（週日）晚上7點15分在城堡前舞台，是最後兩場。鋼琴家涂毓麟和超過100位香港兒童合唱團的成員一起演出，米奇、聖誕高飛、紅熊貓美美和伊莎貝拉第一次登台。座位區要另外買通行證，299港元起，要先預訂。")
f.gloss("홍콩 디즈니랜드의 크리스마스 라이브 음악 콘서트는 단 4회만 열린다. 마지막 두 번은 12월 5·6일 19:15, 성 앞에서. 피아니스트 Oscar Tao가 홍콩 어린이 합창단 100명 이상과 함께 연주한다. 미키, 산타 구피, 레서판다 메이, 이사벨라가 처음으로 무대에 함께 오른다. 좌석에는 HK$299부터의 별도 패스가 필요하다. 미리 예약하세요.")
# Keep the WinterFest title with its paragraph + gloss: if less than 420px
# remains in this column, move the whole block to the next column.
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.title("香港冬日巡禮，三區小鎮", 32)
f.para("香港繽紛冬日巡禮從11月18日放到明年1月5日，是歷來最大的一次。中環皇后像廣場有22米高的戶外聖誕樹，是歷年最高的，還有12米蒸汽火車和聖誕市集，逢星期四到星期日開市。中環的光影表演每天晚上7點到11點，每30分鐘一場。尖沙咀和銅鑼灣兩區同步，全城有超過十萬份冬日優惠。")
f.gloss("홍콩 윈터페스트는 11월 18일~1월 5일, 역대 최대 규모로, 크리스마스 타운 3곳. 센트럴의 스태추 광장에는 역대 최대인 22미터 야외 크리스마스트리와 12미터 증기기관차, 마켓(목~일)이 있다. 라이트 쇼는 19:00~23:00, 30분마다. 침사추이와 코즈웨이베이도 참여한다. 시내 전역에 겨울 특가 10만 건 이상.")
f.head("讀懂了嗎？　이해했나요?", 25)
f.ex("A2", "單選", "A", "《善男信女》이 최우수 작품상과 최우수 오리지널 각본상을 받았다.",
     "《善男信女》得了哪兩個獎？", opts=["A. 最佳劇情片、最佳原著劇本", "B. 最佳導演、最佳剪輯", "C. 最佳動畫片、最佳改編劇本"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "《善男信女》은 11월 20일 대만에 개봉했다.",
     "《善男信女》台灣哪天上映？", opts=["A. 11月20日", "B. 10月29日", "C. 12月5日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "《雙囍》은 Netflix에서 볼 수 있다.",
     "《雙囍》現在哪裡可以看？", opts=["A. Netflix", "B. LINE TV", "C. 戲院"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "독서 페스티벌은 장개석 기념관에서 열린다.",
     "臺灣閱讀節在哪裡？", opts=["A. 市民廣場", "B. 中正紀念堂", "C. 中環PMQ"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "디즈니 콘서트는 19:15에 시작한다.",
     "迪士尼聖誕音樂會12月5日幾點開始？", opts=["A. 19:15", "B. 18:30", "C. 19:00"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "센트럴의 나무는 22미터이다.",
     "香港冬日巡禮中環聖誕樹有多高？", opts=["A. 22米", "B. 12米", "C. 30米"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column (D6, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　빈칸 채우기", 25)
f.ex("A2", "完成句子", "滄海琴聲", "최우수 애니메이션은 《滄海琴聲》이다.",
     "最佳動畫片是《___》。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("A2", "完成句子", "Netflix", "《雙囍》은 Netflix에서 볼 수 있다.",
     "《雙囍》現在可以在___收看。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "LINE TV", "《女孩》은 2026년 5월부터 LINE TV에서 볼 수 있다.",
     "《女孩》2026年5月在___上架。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "15", "독서 페스티벌은 15주년이다.",
     "臺灣閱讀節邁入第___年。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "涂毓麟", "피아니스트 Oscar Tao가 어린이 합창단과 함께 연주한다.",
     "鋼琴家___和兒童合唱團一起演出。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "蒸汽火車", "센트럴에는 12미터짜리 증기기관차가 있다.",
     "中環聖誕小鎮有一列12米___。", instr="빈칸 채우기", size=22.5, gap=8)
# Keep the 算一算 header with its exercises (W48 Build 5).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("算一算　계산해 보기", 25)
f.ex("B1", "單選", "A", "경쟁 부문 상 24개 + 특별상 2개 = 26개.",
     "金馬獎24項競賽獎加2項特別獎，一共幾項？", opts=["A. 26項", "B. 24項", "C. 22項"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "3 + 3 = 6개 상.",
     "《雙囍》和《功夫》各得3獎，兩部一共幾獎？", opts=["A. 3獎", "B. 5獎", "C. 6獎"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["善男信女", "雙囍", "女孩", "滄海琴聲"],
            ["最佳劇情片，11月20日台灣上映", "最佳導演，Netflix可以看", "最佳新導演，LINE TV可以看", "最佳動畫片，台灣檔期待定"],
            ["a", "b", "c", "d"],
            ["善男信女 — 최우수 작품상, 대만 개봉은 11월 20일.",
             "雙囍 — 최우수 감독상, Netflix에서.",
             "女孩 — 최우수 신인 감독상, LINE TV에서.",
             "滄海琴聲 — 최우수 애니메이션상, 대만 개봉일은 미정."],
            instr="짝짓기")
f.end_report()

rx = COLX[3]
image(p, "stage.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的劇場舞台（資料照片）。從舞台到銀幕，故事一直在演。",
        "Photo: Webster & Stevens — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "金馬得獎片小表　수상작 명단", 25, "sans", True, OLIVE); yy += 56
for t in [
    "《善男信女》：台灣11月20日上映，熱映中",
    "《雙囍》：Netflix可以看",
    "《女孩》：LINE TV可以看",
    "《滄海琴聲》：台灣檔期待定",
    "最佳動畫片：《滄海琴聲》，不是《滄海情深》",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　여러분은요?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "你最想看哪一部得獎片？你去過臺灣閱讀節嗎？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "어느 수상작을 가장 보고 싶나요? 대만 독서 페스티벌에 가 본 적이 있나요?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 450, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "閱讀節小檔　독서 페스티벌 소개", 25, "sans", True, OLIVE); yy += 56
for t in [
    "日期：12月5日、6日，每天10:00到17:00",
    "地點：中正紀念堂，第15年",
    "主題：閱見新視界",
    "活動：書香大市集、好書交換、創客活動",
    "書車：城市書森，10:00到18:00",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 468
p.rect(rx, by4, CW, 430, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "迪士尼小檔　디즈니 소개", 25, "sans", True, OLIVE); yy += 56
for t in [
    "音樂會：12月5日、6日，晚上7點15分",
    "地點：城堡前舞台，只演四場",
    "演出：涂毓麟、兒童合唱團、米奇",
    "座位區：通行證299港元起，要先預訂",
    "聖誕：11月17日到明年1月3日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ============================================================ P4 · sport
CURPAGE[0] = 4
p = BSPage4()
p.band("體育　스포츠", "Lucerna", "第4版　TPBL四場　足球主場　TPBL 4경기와 축구 홈 경기")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 1020, tag="P4-main")
f.title("TPBL本週四場，國王主場雙戰", 32)
f.byline("편집부　출처: TPBL 일정표, 2026–27 시즌.")
f.para("2026–27年TPBL例行賽正在打，7隊參賽，每隊打36場。本週有四場比賽：12月2日（週三）晚上7點，新北國王對台北台新戰神，在新莊體育館；12月4日（週五）晚上7點，新北國王對新北中信特攻，也在新莊體育館。")
f.para("12月5日（週六）下午5點，新竹御嵿攻城獅對台北台新戰神，在新竹縣體育館；12月6日（週日）下午5點，攻城獅對新北中信特攻，也在新竹縣體育館。四場比賽的賽果，請見右邊的賽果框。")
f.gloss("TPBL 2026–27 정규 시즌이 진행 중이다. 7개 팀, 각 36경기. 이번 주 4경기: 신베이 킹스는 타이베이 타이신 마스를 12월 2일 수요일 19:00에, 신베이 CTBC DEA를 12월 4일 금요일에 맞는다. 두 경기 모두 신좡 체육관. 신주 라이오니어스는 마스를 12월 5일 토요일에, DEA를 12월 6일 일요일에 맞는다. 두 경기 모두 17:00, 신주현 체육관.")
f.title("足球：12月6日輔大主場", 32)
f.para("2026/27年台灣企業甲級足球聯賽12月6日（週日）下午4點有主場賽事：新北航源對大同石虎，地點在輔仁大學足球場。喜歡足球的人，週日下午可以去輔大看球。")
f.gloss("대만 축구 프리미어리그 2026/27은 12월 6일 일요일 16:00에 홈 경기를 치른다. 신베이 항위안 대 다퉁, 푸런 대학 스타디움.")
f.title("籃球詞卡　농구 단어", 32)
f.para("主場：在自己的場地打球，叫主場；客場：去別人的場地打球，叫客場。例行賽：每一隊都要打36場的常規賽，叫例行賽。賽果：比賽的結果，叫賽果——本週四場的賽果，見右邊框。")
f.gloss("4개 단어: 主場(홈 경기), 客場(원정 경기), 例行賽(정규 시즌), 賽果(경기 결과).")
f.end_report()

# ---- chart: Dec 2-6 TPBL timeline (5 days, 4 intervals) ----
chy = 1070
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "12月2日到6日賽程　이번 주 TPBL 일정 — 5일 동안 4경기", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 4.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for d in range(2, 7):
    x = X0 + (d - 2) * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, f"12/{d}", 20, "serif", False, INK, anchor="middle")
EVENTS = [(2, "國王－戰神"), (4, "國王－特攻"), (5, "攻城獅－戰神"), (6, "攻城獅－特攻")]
for t, name in EVENTS:
    x = X0 + (t - 2) * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x, AXIS - 22, name, 21, "serif", True, INK, anchor="middle")
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "12/2 國王－戰神 · 12/4 國王－特攻 · 12/5 攻城獅－戰神 · 12/6 攻城獅－特攻。12月2日、4日在新莊，12月5日、6日在新竹。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "12월 2일 킹스–마스, 12월 4일 킹스–DEA는 신좡에서. 12월 5일 라이오니어스–마스, 12월 6일 라이오니어스–DEA는 신주에서.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 64, 2560, tag="P4-ex")
e.head("讀懂了嗎？　이해했나요?", 25)
e.ex("B1", "單選", "A", "12월 2일: 킹스 대 마스.",
     "TPBL 12月2日誰對誰？", opts=["A. 國王對戰神", "B. 國王對特攻", "C. 攻城獅對戰神"], size=22, gap=6)
e.ex("B1", "單選", "A", "12월 4일은 신좡 체육관이다.",
     "12月4日比賽在哪裡？", opts=["A. 新莊體育館", "B. 新竹縣體育館", "C. 輔仁大學"], size=22, gap=6)
e.ex("B1", "單選", "A", "12월 5일: 라이오니어스 대 마스.",
     "12月5日攻城獅對誰？", opts=["A. 戰神", "B. 特攻", "C. 國王"], size=22, gap=6)
e.ex("B1", "單選", "C", "축구 경기는 16:00에 시작한다.",
     "12月6日足球賽幾點開始？", opts=["A. 17:00", "B. 19:00", "C. 16:00"], size=22, gap=6)
e.ex("B1", "單選", "A", "각 팀은 36경기를 치른다.",
     "TPBL一季各隊打幾場？", opts=["A. 36場", "B. 30場", "C. 40場"], size=22, gap=6)
e.ex("B1", "單選", "A", "TPBL에는 7개 팀이 있다.",
     "TPBL一共有幾隊？", opts=["A. 7隊", "B. 6隊", "C. 8隊"], size=22, gap=6)
e.head("填一填　빈칸 채우기", 25)
e.ex("B1", "完成句子", "戰神", "12월 2일: 킹스 대 마스.",
     "12月2日，國王在主場打___。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "特攻", "12월 4일: 킹스 대 DEA.",
     "12月4日，國王在主場打___。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "新竹", "라이오니어스는 신주에서 홈 경기를 치른다.",
     "12月5日、6日，攻城獅在___縣體育館打主場。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "航源", "항위안 대 다퉁, 12월 6일.",
     "12月6日足球賽，新北___對大同石虎。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "主場", "자기 홈구장에서 경기하는 것이 主場이다.",
     "在自己的場地打球，叫___。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "例行賽", "정규 시즌은 例行賽이다.",
     "TPBL常規賽，也叫___。", instr="빈칸 채우기", size=22, gap=6)
# Keep the 看圖答題 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("看圖答題　그림을 읽고 답하기", 25)
e.ex("B1", "單選", "A", "타임라인의 첫 경기는 12월 2일이다.",
     "時間軸上，本週第一場TPBL比賽是哪天？", opts=["A. 12月2日", "B. 12月4日", "C. 12月5日"], size=22, gap=6)
e.ex("B1", "單選", "B", "12월 2일부터 6일까지는 4일이다.",
     "12月2日到12月6日，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 5天"], size=22, gap=6)
e.match_set("B1", "配對",
            ["國王", "戰神", "特攻", "攻城獅"],
            ["12月2日、4日主場兩戰", "12月2日作客新莊，12月5日作客新竹", "12月4日作客新莊，12月6日作客新竹", "12月5日、6日新竹主場兩戰"],
            ["a", "b", "c", "d"],
            ["國王 — 킹스, 홈 경기 2경기.",
             "戰神 — 마스, 원정 2경기.",
             "特攻 — DEA, 원정 2경기.",
             "攻城獅 — 라이오니어스, 홈 경기 2경기."],
            instr="짝짓기")
e.end_report()

rx = COLX[3]
image(p, "basketball.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "一百多年前，騎馬打籃球（資料照片）。一百年後，TPBL本週四場比賽。",
        "Photo: Bain News Service — Public domain (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "TPBL本週賽程　이번 주 경기", 25, "sans", True, OLIVE); yy += 56
for t in [
    "12月2日（三）19:00 國王－戰神，新莊",
    "12月4日（五）19:00 國王－特攻，新莊",
    "12月5日（六）17:00 攻城獅－戰神，新竹",
    "12月6日（日）17:00 攻城獅－特攻，新竹",
    "賽季：2026年10月17日到2027年5月16日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 300, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "本週賽果　이번 주 결과", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "12月2日國王104比99勝戰神；4日國王98比79勝特攻；5日攻城獅延長96比92勝戰神；6日攻城獅87比78勝特攻。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "12월 2일 킹스 104대99 마스, 4일 킹스 98대79 DEA, 5일 라이오니어스 연장 96대92 마스, 6일 라이오니어스 87대78 DEA.", 20, "sans", False, GREY, CW - 44, 1.3)
p.rect(rx, by + 558 + 318, CW, 250, fill=BOX)
yy = by + 558 + 318 + 18
p.text(rx + 22, yy + 26, "你呢？　여러분은요?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "本週四場比賽，你最想看哪一場？你支持哪一隊？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "이번 주 4경기 중 어느 경기를 가장 보고 싶나요? 어느 팀을 응원하나요?", 20, "sans", False, GREY, CW - 44, 1.3)
p.para(rx, by + 558 + 318 + 250 + 18 + 20, "HBL提醒：預賽11月26日打完，本週無賽事，下一階段12月14日到27日在新竹。", 20, "serif", False, GREY, CW, 1.3)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
