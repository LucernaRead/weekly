# -*- coding: utf-8 -*-
# W52 zh-tw core, VOL.9: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("語言　언어 집중", "Lucerna", "語言聚焦　三個級別　三個主題　세 단계, 세 주제")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　連假的話　연휴 어휘", 25)
a.para("連假來了，先學四個詞：連假、湯圓、冬節圓、做冬。", 22)
a.expl("연휴 단어 네 개: 롄자(연휴), 탕위안, 둥제위안, 쭤둥(홍콩 동지 모임).")
a.para("連假就是連著放好幾天假，湯圓是糯米做的圓球，冬節圓是台灣冬至吃的紅白小湯圓，做冬是香港人冬至全家吃團年飯。12月25日到27日，台港都有三天連假。", 22)
a.ex("A2", "完成句子", "連假", "사흘 연휴: 롄자.",
"12月25日到27日是三天___。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "A", "둥제위안은 빨강과 하양.",
"冬節圓是什麼顏色？", opts=["A. 紅白兩色", "B. 黑白兩色", "C. 只有白色"], size=22, gap=10)
a.ex("A2", "完成句子", "做冬", "홍콩 쭤둥 가족 모임.",
"香港冬至全家吃團年飯，叫___。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "C", "동지는 12월 22일 화요일.",
"今年冬至是星期幾？", opts=["A. 星期一", "B. 星期五", "C. 星期二"], size=22, gap=10)
a.end_report()
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。連假在家，讀一本好書。",
              "사진: 일라이 프랜시스 — CC0 (언스플래시, 위키미디어 공용 경유)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　訂票考試的話　예매·시험 어휘", 25)
b.para("年底到了，訂票和考試的話都要學：疏運、拼假、交換禮物、期末考。", 22)
b.expl("연말 단어 네 개: 수윈(연휴 수송), 핀자(징검다리 휴가), 선물 교환, 기말고사.")
b.para("疏運就是連假加開班次送大家回家，拼假就是請幾天假連成長假，交換禮物是抽籤送禮物，期末考是學期最後的考試。訂票要趁早。", 22)
b.ex("B1", "完成句子", "疏運", "연휴 수송: 수윈.",
"連假加開班次，叫連假___。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "B", "나흘 쉬어 열흘 연휴 만들기.",
"請四天假連放十天，叫什麼？", opts=["A. 疏運", "B. 拼假", "C. 做冬"], size=22, gap=10)
b.ex("B1", "完成句子", "期末考", "기말고사: 치모카오.",
"大學生12月21日起考___。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "A", "선물 교환은 제비뽑기부터.",
"交換禮物先做什麼？", opts=["A. 抽籤", "B. 訂票", "C. 佔位"], size=22, gap=10)
b.para("先學疏運，再學拼假，然後是交換禮物和期末考。", 22)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　台港用語　대만·홍콩 표현", 25)
c.para("同一個節日，兩地說法不同：公眾假期、團年飯、自由座、收官。", 22)
c.expl("대조 단어 네 개: 공중가기(공휴일), 퇀녠판(가족 모임 음식), 자유좌(비지정석), 서우관(마지막 날).")
c.para("香港說公眾假期，台灣說國定假日；香港做冬吃團年飯，台灣冬至吃冬節圓；高鐵自由座不用對號入座；活動最後一天叫收官，耶誕城12月27日收官。", 22)
c.ex("B2", "單選", "C", "홍콩에서는 공중가기라고 합니다.",
"香港怎麼說國定假日？", opts=["A. 連假", "B. 寒假", "C. 公眾假期"], size=22.5, gap=10)
c.ex("B2", "完成句子", "收官", "마지막 날: 서우관.",
"耶誕城12月27日___。", instr="빈칸 채우기", size=22, gap=10)
c.ex("B2", "單選", "B", "자유좌는 지정석이 아니라 빈자리에 앉는 좌석입니다.",
"高鐵自由座是什麼意思？", opts=["A. 免費座位", "B. 不用對號入座", "C. 站票"], size=22.5, gap=10)
c.ex("B2", "完成句子", "團年飯", "퇀녠판: 가족 모임 음식.",
"香港做冬，全家吃___。", instr="빈칸 채우기", size=22, gap=10)
c.para("分清兩地用語，繁體中文就讀得更準。", 22)
c.end_report()

bx = COLX[3]
errs = [
    ("「冬至是12月21日」", "→「台灣時間冬至是12月22日清晨4點50分」", "동지: 대만 시간 12월 22일."),
    ("「12月25日台灣放假是因為聖誕節」", "→「台灣這天是行憲紀念日，香港才是聖誕節公眾假期」", "대만: 제헌기념일, 홍콩: 크리스마스."),
    ("「耶誕城跨年夜也開放」", "→「耶誕城12月27日收官，跨年夜不開放」", "크리스마스랜드 12월 27일 종료."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(mark_reader(r[2]), "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, seg_title("易錯診所　자주 틀리는 곳"), 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, mark_reader(en), 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「湯圓還沒吃完，連假就來了。」句式「還沒……就……」表示第一件事沒做完，第二件事已經來了。自己造一句：___還沒___，___就___了。"
wcn = "문형: 하이메이 … 지우 … — 한 가지가 끝나기도 전에 다음 일이 닥치는 표현입니다."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(mark_reader(wcn), "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("本週句式　이번 주 문형"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月22日晚上，我想和媽媽一起搓湯圓，紅的白的各一半。12月25日連假第一天，我想去板橋看耶誕城的燈，27日就收官了，要趕快去。——新北小讀者（編輯範例）」"
lcn = "편집자 예시이며 실제 편지가 아닙니다. VOL.8에서 약속한 실제 독자 편지와 8면 최고 작문은 마감까지 받지 못해 이번 호도 예시를 싣고 계속 모집합니다. 약속과 새 주제인 새해맞이는 VOL.10으로 이어집니다."
lt2 = "延期披露：VOL.8曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(mark_reader(lcn), "sans", False, 20, CW - 44)) - 1) * 28.4
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, seg_title("讀者園地　독자 마당"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(lcn), 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, seg_title("本週金句　이번 주 문장 — 이번 호 기사에서 그대로 가져왔습니다"), 27, "sans", True, OLIVE)
quotes = [
    ("「湯圓還沒吃完，聖誕連假就來了」", "탕위안을 다 먹기도 전에 크리스마스 연휴가 옵니다.", "1면"),
    ("「請四天假，可以連放十天」", "나흘 쉬면 열흘 연휴.", "2면"),
    ("「平安夜有八年來最大滿月」", "크리스마스이브, 8년 만에 가장 큰 보름달.", "2면"),
    ("「冬至吃湯圓，香港做冬吃團年飯」", "여기는 탕위안, 저기는 퇀녠판.", "3면"),
    ("「耶誕城最後一天是12月27日」", "크리스마스랜드 12월 27일 종료.", "1면"),
    ("「臺北馬拉松風雨中跑完，女子破紀錄」", "마라톤 일요일 6시 30분 출발.", "4면"),
    ("「期末考還沒考完，連假就來了」", "기말고사를 다 치르기도 전에 연휴가 옵니다.", "5면"),
    ("「先訂票，再排連假的行程」", "먼저 예매하고 연휴 계획은 그다음에.", "6면"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, mark_reader(en + " (" + pg + ")"), 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("下期預告　다음 호 예고 (VOL.10)"), 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：12月31日跨年夜，台北101煙火「一起點亮未來」、維多利亞港倒數，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
