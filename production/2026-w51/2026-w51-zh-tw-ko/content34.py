# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8: P3 culture, P4 sport.
# P3: Dune 3 vs Avengers 5 + Monet to Matisse + HK concert season
#     (Andy Lau Dec 18) + Taichung Christmas Carnival (W50 promise)
#     + German Christmas Market Taoyuan Dec 18-20 (W50 promise, article
#       added by the fix agent 2026-12-07; P1 sidebar points here).
# P4: Taipei Marathon Dec 20 + basketball week (Fubon Braves + TPBL)
#     + HBL playoffs Hsinchu (W50 promise) + WTT HK finals preview.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P3 · culture
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　문화", "Lucerna", "第3版　雙片對決　莫內真跡　演唱會季　두 영화, 모네, 콘서트 시즌")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P3-main")
f.title("雙片對決，連兩天上映", 32)
f.para("《沙丘》星期二先上，《復聯》星期三接著來：兩部好萊塢大片在台灣連續兩天接力上映，《沙丘：第三部》12月15日（週二）搶先登場，《復仇者聯盟：末日崛起》12月16日（週三）上映，比美國早兩天。北美兩片同日12月18日對決，台灣先看得到。")
f.para("影廳規格也在對決：台灣IMAX廳檔期給了《沙丘》，《復聯5》主打迪士尼影廳認證「INFINITY VISION」，是《復仇者聯盟》系列第一次不在IMAX放映。導演丹尼・維勒納夫受訪說，對同檔對決感到失望，PTT電影板上已經有相關討論。")
f.para("兩部片都是系列大作：《沙丘》是第三部，《復聯5》是《復仇者聯盟》系列重啟後的第一部。年底最大電影事件，兩天連看兩部，還是先選一部？")
f.gloss("《듄: 파트 3》은 12월 15일, 《어벤져스: 둠스데이》는 12월 16일 대만에 개봉해 미국보다 이틀 빠르다. 대만 IMAX관은 《듄》에, 《어벤져스 5》는 「INFINITY VISION」을 내세운다.")
f.title("莫內真跡來台北，57件一次看", 32)
f.para("莫內《睡蓮》來台北了：富邦美術館12月12日（週六）開展《現代藝術百年：莫內到馬諦斯——托雷多美術館珍藏展II》，展期到2027年4月13日，展出美國托雷多美術館57件真跡、53位藝術家。")
f.para("除了莫內《睡蓮》，還有梵谷《麥田與收割者》、畢卡索《戴黑帽的女子》，從印象派一路看到抽象藝術。預售票400元，展期全票500元，可以用文化幣。")
f.gloss("푸본미술관 《모네에서 마티스까지》는 12월 12일 개막, 2027년 4월 13일까지. 진품 57점·작가 53명, 모네 《수련》 등. 예매권 NT$400, 정가 NT$500.")
f.title("劉德華紅館20場，星期五開唱", 32)
f.para("劉德華星期五在紅館開唱：《About Life》香港站12月18日（週五）起在紅磡香港體育館連開20場，12月18到21日、23到26日、28到31日，明年1月2到5日、7到10日，是香港樂壇年底大事。")
f.para("同週還有MIRROR《12 AS 1》LIVE 2026，12月11日到26日在亞洲國際博覽館一共14場；張杰12月20日（週日）在啟德主場館開唱；陳奕迅12月12日起在香港演藝學院歌劇院展開26場小型演出。香港演唱會市場，年底最密集的一週。")
f.gloss("류더화는 12월 18일부터 홍관에서 20회 연속 공연한다. MIRROR는 12월 11~26일 아시아월드엑스포에서 14회, 장제는 12월 20일 카이탁, 천이쉰은 12월 12일부터 연예학원에서 26회 공연한다.")
f.title("台中耶誕嘉年華，星期一開跑", 32)
f.para("台中耶誕嘉年華12月14日（週一）到2027年1月3日登場，主題是「夢幻童話」，主角是白兔先生。三大展區：舊台中火車站、綠川、柳川，每天晚上5點半到10點點燈。")
f.para("舊台中火車站前廣場有一座17公尺的主燈「童話奇想曲」，週五到週日晚上有藝文表演。柳川有巨型發光玫瑰和水舞秀，平日每半小時一場。")
f.gloss("타이중 크리스마스 카니발은 12월 14일부터 2027년 1월 3일까지, 주제 「몽환동화」. 옛 타이중역, 뤼촨, 류촨 세 구역에서 매일 17:30~22:00 점등. 메인 등 「동화기상곡」은 17미터다.")
f.title("德國耶誕市集，桃園壓軸登場", 32)
f.para("德國耶誕市集壓軸場12月18日（週五）到20日（週日）在桃園藝文廣場（中正路1188號）登場，一連三天。桃園場一共73個攤位，其中15家是桃園在地店家，現場有德式烤香腸、熱紅酒、耶誕史多倫，還有抽獎，頭獎是台北到法蘭克福來回機票。週五、週六早上11點到晚上8點，週日到晚上7點，免費入場。")
# Keep the 讀懂了嗎 header with its exercises: if <420px remain in this
# column, start the section in the next column (D6, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("讀懂了嗎？　이해했나요?", 25)
f.ex("A2", "單選", "A", "《듄: 파트 3》은 12월 15일 대만에 개봉한다.",
     "《沙丘：第三部》台灣哪天上映？", opts=["A. 12月15日", "B. 12月16日", "C. 12月18日"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "《어벤져스: 둠스데이》는 12월 16일에 개봉한다.",
     "《復仇者聯盟：末日崛起》台灣哪天上映？", opts=["A. 12月15日", "B. 12月16日", "C. 12月18日"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "대만 IMAX관은 《듄》에 배정됐다.",
     "台灣IMAX廳檔期給了哪一部？", opts=["A. 《復聯5》", "B. 兩部都有", "C. 《沙丘》"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "모네전은 진품 57점을 전시한다.",
     "莫內到馬諦斯大展展出幾件真跡？", opts=["A. 57件", "B. 53件", "C. 12件"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "류더화는 홍관에서 20회 연속 공연한다.",
     "劉德華香港站連開幾場？", opts=["A. 14場", "B. 20場", "C. 26場"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "타이중 크리스마스 카니발은 12월 14일에 시작한다.",
     "台中耶誕嘉年華哪天開跑？", opts=["A. 12月12日", "B. 12月18日", "C. 12月14日"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　빈칸 채우기", 25)
f.ex("A2", "完成句子", "15", "《듄: 파트 3》은 12월 15일에 개봉한다.",
     "《沙丘：第三部》12月___日在台灣上映。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("A2", "完成句子", "16", "《어벤져스: 둠스데이》는 12월 16일에 개봉한다.",
     "《復仇者聯盟：末日崛起》12月___日上映。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "睡蓮", "모네 《수련》은 푸본미술관에서 전시된다.",
     "莫內《___》來台北了。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "20", "류더화는 홍관에서 20회 연속 공연한다.",
     "劉德華在紅館連開___場。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "17", "타이중 메인 등 「동화기상곡」은 높이 17미터다.",
     "台中主燈「童話奇想曲」___公尺高。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("B1", "完成句子", "500", "모네전 정가는 NT$500이다.",
     "莫內展全票___元。", instr="빈칸 채우기", size=22.5, gap=8)
# Keep the 算一算 header with its exercises (W48 Build 5).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("算一算　계산해 보기", 25)
f.ex("B1", "單選", "B", "12월 15일부터 12월 16일까지, 사이가 1일이다.",
     "《沙丘》12月15日上映，《復聯5》12月16日上映，中間隔幾天？", opts=["A. 2天", "B. 1天", "C. 3天"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "500 빼기 400은 100이다.",
     "莫內展預售票400元，全票500元，相差幾元？", opts=["A. 100元", "B. 50元", "C. 200元"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["沙丘", "復聯5", "莫內展", "劉德華"],
            ["12月15日台灣上映，IMAX廳檔期", "12月16日上映，INFINITY VISION", "富邦美術館，57件真跡、53位藝術家", "12月18日起紅館連開20場"],
            ["a", "b", "c", "d"],
            ["듄 — 12월 15일 대만 개봉, IMAX관 배정.",
             "어벤져스 5 — 12월 16일 개봉, INFINITY VISION.",
             "모네전 — 푸본미술관, 진품 57점·작가 53명.",
             "류더화 — 12월 18일부터 홍관 20회 연속 공연."],
            instr="짝짓기")
f.end_report()

rx = COLX[3]
image(p, "monet.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。",
        "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, seg_title("雙片小檔　영화 파일"), 25, "sans", True, OLIVE); yy += 56
for t in [
"沙丘：12月15日（二）台灣上映",
"復聯5：12月16日（三）上映",
"北美：兩片12月18日同日對決",
"IMAX：檔期給《沙丘》",
"復聯5：INFINITY VISION，系列第一次",
"導演：維勒納夫說對決讓人失望",
]:
    yy = p.para(rx + 22, yy + 24, seg_prose(t), 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, seg_title("你呢？　여러분은요?"), 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, seg_prose("《沙丘》和《復聯5》，你先看哪一部？莫內《睡蓮》真跡，你想去看嗎？"), 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, seg_title("《듄》부터 볼까, 《어벤져스 5》부터 볼까? 모네 진품을 보러 가고 싶나?"), 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 450, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, seg_title("莫內展小檔　모네전 파일"), 25, "sans", True, OLIVE); yy += 56
for t in [
"日期：12月12日到2027年4月13日",
"地點：富邦美術館",
"展品：57件真跡、53位藝術家",
"代表：莫內《睡蓮》、梵谷《麥田與收割者》",
"票價：預售400元，全票500元，可用文化幣",
]:
    yy = p.para(rx + 22, yy + 24, seg_prose(t), 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 468
p.rect(rx, by4, CW, 430, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, seg_title("演唱會小檔　콘서트 파일"), 25, "sans", True, OLIVE); yy += 56
for t in [
"劉德華：12月18日起紅館20場",
"MIRROR：12月11到26日亞博14場",
"張杰：12月20日啟德主場館",
"陳奕迅：12月12日起演藝學院26場",
"台中嘉年華：12月14日到明年1月3日",
]:
    yy = p.para(rx + 22, yy + 24, seg_prose(t), 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ============================================================ P4 · sport
CURPAGE[0] = 4
p = BSPage4()
p.band("體育　스포츠", "Lucerna", "第4版　臺北馬拉松　職籃週　타이베이 마라톤과 농구 주간")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 1020, tag="P4-main")
f.title("臺北馬拉松星期日開跑", 32)
f.byline("편집부　출처: 타이베이 마라톤 대회 공고, 2026년.")
f.para("臺北馬拉松星期日早上六點半起跑：12月20日（週日）6:30自市政府前廣場起跑，全馬終點臺北田徑場。")
f.para("全馬限額9,000人、半馬19,000人，合計約2.8萬名跑者，金標籤賽事。12月19日（週六）另有「耶誕歡樂早餐跑」，約1.2萬人。")
f.para("參賽物資領取12月17日（週四）到19日（週六）在花博爭艷館。馬拉松當天封路，不跑步的人也要提早出門。")
f.gloss("2026 타이베이 마라톤은 12월 20일(일) 오전 6:30에 출발한다. 풀코스 9,000명, 하프 19,000명, 합계 약 2만 8천 명이다. 12월 19일에는 크리스마스 조찬 런도 있다.")
f.title("職籃週：勇士主場三連戰", 32)
f.para("富邦勇士本週主場三連戰：12月16日（週三）19:00對洋基工程（和平籃球館），12月19日（週六）17:00對領航猿，12月20日（週日）對獵鷹。富邦開季4勝0敗，排第一。")
f.para("TPBL本週三場：12月17日（週四）特攻對戰神（新莊），12月19日（週六）國王對海神，12月20日（週日）國王對攻城獅。")
f.gloss("푸본 브레이브스 홈 3연전: 16일 양키 엔지니어링, 19일 파일럿츠, 20일 팔콘스. 개막 4승 0패로 1위다. TPBL: 17일 디어헌터스 대 마스, 19일 킹스 대 아쿠아스, 20일 킹스 대 라이오니어스.")
f.title("HBL複賽，WTT收官", 32)
f.para("HBL男子組複賽12月14日到20日在新竹開打，女子組預賽第二階段12月19日到27日也在新竹。")
f.para("WTT香港總決賽12月9日到13日在啟德體藝館，是賽季收官戰。決賽日是12月13日。")
f.gloss("HBL 남자부 본선은 12월 14일부터 20일까지 신주에서, 여자부 예선 2차전은 12월 19일부터 27일까지 신주에서 열린다. WTT 홍콩 총결승은 12월 9일부터 13일까지 카이탁 체육관에서 열린다.")
f.title("馬拉松詞卡", 32)
f.para("起跑：比賽開始跑。封路：馬拉松當天把路封起來。限額：最多只能有多少人參加。金標籤：世界田徑總會給高規格賽事的標籤。")
f.end_report()

# ---- chart: Dec 16-20 basketball + marathon timeline (5 days, 4 intervals) ----
chy = 1070
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, seg_title("12月16日到20日賽程　농구 주간과 마라톤 — 5일, 6경기"), 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 4.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for d in range(16, 21):
    x = X0 + (d - 16) * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, seg_prose(f"12/{d}"), 20, "serif", False, INK, anchor="middle")
EVENTS = [(16, "16日勇士"), (17, "17日TPBL"), (19, "19日三場"), (20, "20日馬拉松")]
for t, name in EVENTS:
    x = X0 + (t - 16) * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x, AXIS - 22, seg_prose(name), 21, "serif", True, INK, anchor="middle")
chart_end = AXIS + 62
p.text(MX, chart_end + 24, seg_prose("12/16 勇士－洋基工程 · 12/17 特攻－戰神 · 12/19 勇士－領航猿、國王－海神 · 12/20 馬拉松、勇士－獵鷹、國王－攻城獅。"), 21, "serif", False, GREY)
p.text(MX, chart_end + 56, seg_title("12월 16일 브레이브스 홈 경기; 12월 17일 TPBL; 12월 19일 농구 2경기; 12월 20일 마라톤과 농구 2경기."), 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 64, 2560, tag="P4-ex")
e.head("讀懂了嗎？　이해했나요?", 25)
e.ex("B1", "單選", "C", "타이베이 마라톤은 12월 20일 오전 6:30에 출발한다.",
     "臺北馬拉松哪天起跑？", opts=["A. 12月19日", "B. 12月17日", "C. 12月20日"], size=22, gap=6)
e.ex("B1", "單選", "A", "타이베이 마라톤은 오전 6:30에 출발한다.",
     "臺北馬拉松幾點起跑？", opts=["A. 上午6:30", "B. 上午9:00", "C. 下午5:00"], size=22, gap=6)
e.ex("B1", "單選", "B", "풀코스 9,000명, 하프 19,000명, 합계 약 2만 8천 명이다.",
     "臺北馬拉松大約有幾名跑者？", opts=["A. 1.2萬人", "B. 2.8萬人", "C. 9,000人"], size=22, gap=6)
e.ex("B1", "單選", "C", "푸본 브레이브스는 개막 4승 0패로 1위다.",
     "富邦勇士開季戰績是？", opts=["A. 0勝4敗", "B. 4勝4敗", "C. 4勝0敗"], size=22, gap=6)
e.ex("B1", "單選", "B", "HBL 남자부 본선은 12월 14일부터 20일까지 신주에서 열린다.",
     "HBL男子組複賽在哪裡？", opts=["A. 台北", "B. 新竹", "C. 高雄"], size=22, gap=6)
e.ex("B1", "單選", "A", "WTT 홍콩 총결승은 12월 9일부터 13일까지 카이탁 체육관에서 열린다.",
     "WTT香港總決賽在哪裡？", opts=["A. 啟德體藝館", "B. 紅館", "C. 亞博"], size=22, gap=6)
e.head("填一填　빈칸 채우기", 25)
e.ex("B1", "完成句子", "20", "타이베이 마라톤은 12월 20일에 열린다.",
     "臺北馬拉松12月___日開跑。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "6:30", "타이베이 마라톤은 오전 6:30에 출발한다.",
     "臺北馬拉松上午___起跑。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "9,000", "풀코스 참가 제한은 9,000명이다.",
     "全馬限額___人。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "領航猿", "12월 19일 브레이브스는 파일럿츠와 맞붙는다.",
     "12月19日勇士對___。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "新竹", "HBL 남자부 본선은 신주에서 열린다.",
     "HBL男子組複賽在___開打。", instr="빈칸 채우기", size=22, gap=6)
e.ex("B1", "完成句子", "13", "WTT 결승일은 12월 13일이다.",
     "WTT決賽日12月___日。", instr="빈칸 채우기", size=22, gap=6)
# Keep the 看圖答題 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("看圖答題　차트를 읽고 답하기", 25)
e.ex("B1", "單選", "C", "타임라인에서 12월 19일에는 세 가지 행사가 있다: 농구 2경기와 조찬 런.",
     "時間軸上，12月19日有幾場活動？", opts=["A. 1場", "B. 2場", "C. 3場"], size=22, gap=6)
e.ex("B1", "單選", "B", "12월 16일부터 12월 20일까지, 사이가 4일이다.",
     "12月16日到12月20日，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 5天"], size=22, gap=6)
e.match_set("B1", "配對",
            ["馬拉松", "勇士", "國王", "HBL"],
            ["12月20日06:30，約2.8萬人", "主場三連戰，開季4勝0敗", "12月19日對海神，20日對攻城獅", "男子組複賽12月14日到20日在新竹"],
            ["a", "b", "c", "d"],
            ["마라톤 — 12월 20일 06:30, 약 2만 8천 명.",
             "브레이브스 — 홈 3연전, 개막 4승 0패.",
             "킹스 — 12월 19일 아쿠아스전, 20일 라이오니어스전.",
             "HBL — 남자부 본선 12월 14일부터 20일까지 신주."],
            instr="짝짓기")
e.end_report()

rx = COLX[3]
image(p, "basketball.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "一百多年前，騎馬打籃球（資料照片）。一百年後，職籃週又有六場比賽。",
        "Photo: Bain News Service — Public domain (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, seg_title("馬拉松小檔　마라톤 파일"), 25, "sans", True, OLIVE); yy += 56
for t in [
"起跑：12月20日（日）06:30",
"起點：臺北市政府前廣場",
"終點：全馬臺北田徑場、半馬南京東路",
"人數：全馬9,000、半馬19,000人",
"規格：世界田徑總會金標籤",
]:
    yy = p.para(rx + 22, yy + 24, seg_prose(t), 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 932, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, seg_title("本週賽程　이번 주 경기"), 25, "sans", True, OLIVE); yy += 56
for t in [
"12月16日 19:00 勇士－洋基工程",
"12月17日 特攻－戰神（新莊）",
"12月19日 17:00 勇士－領航猿",
"12月19日 國王－海神",
"12月20日 勇士－獵鷹",
"12月20日 國王－攻城獅",
"12月19日 耶誕歡樂早餐跑",
"領物：12月17到19日花博爭艷館",
"HBL：男複賽12月14到20日新竹",
"HBL：女預賽12月19到27日新竹",
"WTT總決賽：12月9到13日啟德",
"賽果：WTT決賽結果請見下期",
]:
    yy = p.para(rx + 22, yy + 24, seg_prose(t), 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, seg_title("브레이브스 홈 3경기(12월 16/19/20일). TPBL: 12월 17/19/20일. 마라톤은 일요일 12월 20일 06:30."), 20, "sans", False, GREY, CW - 44, 1.3)
p.rect(rx, by + 558 + 950, CW, 250, fill=BOX)
yy = by + 558 + 950 + 18
p.text(rx + 22, yy + 26, seg_title("你呢？　여러분은요?"), 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, seg_prose("馬拉松當天，你會去加油還是去跑步？職籃週六場比賽，你最想看哪一場？"), 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, seg_title("마라톤 당일, 응원하러 갈까, 직접 뛸까? 어느 농구 경기를 가장 보고 싶나?"), 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
