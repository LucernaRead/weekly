# -*- coding: utf-8 -*-
# W01 zh-tw core, VOL.11: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("語言　언어 집중", "Lucerna", "語言聚焦　三個級別　三個主題　세 단계, 세 주제")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　搶票的話　표 구매 단어", 25)
a.para("春節近了，先學四個詞：搶票、開賣、返鄉、連假。", 22)
a.expl("표 구매 단어 네 개예요. 창표(搶票, 표 사기), 카이마이(開賣, 판매 시작), 판샹(返鄉, 고향 가기), 롄자(連假, 연휴)예요.")
a.para("搶票是開賣一到就下手，開賣是開始賣票，返鄉是回老家過年，連假是連著放好幾天假。1月4日零時開賣，大家搶票返鄉過春節連假。", 22)
a.ex("A2", "完成句子", "搶票", "자정에 표를 사요.",
"1月4日零時，大家一起___。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "A", "롄자(連假)는 며칠 쉬는 거예요.",
"「連假」是什麼意思？", opts=["A. 連著放好幾天假", "B. 連續上班", "C. 連續下雨"], size=22, gap=10)
a.ex("A2", "完成句子", "返鄉", "고향 가기, 판샹(返鄉)이에요.",
"春節回老家過年，叫___。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "C", "동부 판매는 월요일에 열려요.",
"東部幹線開賣日是星期幾？", opts=["A. 星期二", "B. 星期五", "C. 星期一"], size=22, gap=10)
a.end_report()
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。寒假在家，讀一本好書。",
              "사진: Eli Francis — CC0 (Commons/Unsplash)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　考試收官的話　시험 단어", 25)
b.para("這一週的話兩邊忙：應考資訊、試場、收官、實名制。", 22)
b.expl("단어 네 개예요. 응시 정보, 시험실, 마지막 날, 실명제예요.")
b.para("應考資訊是考試的號碼和地點，試場是考試的教室，收官是活動最後一天，實名制是票面印姓名。查應考資訊先核對試場，冬日小鎮1月5日收官。", 22)
b.ex("B1", "完成句子", "收官", "마지막 날, 서우관(收官)이에요.",
"冬日小鎮1月5日___。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "B", "실명제 표는 양도할 수 없어요.",
"實名票有什麼規定？", opts=["A. 可以轉讓", "B. 不能轉讓", "C. 不用證件"], size=22, gap=10)
b.ex("B1", "完成句子", "學測", "학측은 1월에 있어요.",
"高三生1月22日考___。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "A", "조회는 1월 5일에 열려요.",
"1月5日早上9點開放查什麼？", opts=["A. 應考資訊與試場", "B. 考試成績", "C. 車票價格"], size=22, gap=10)
b.para("先查應考資訊，再看試場，然後安心倒數。", 22)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　台港用語　두 지역 단어", 25)
c.para("同一個春節，兩地說法不同：公眾假期、揮春、春聯、尾牙。", 22)
c.expl("비교 단어 네 개예요. 공휴일, 후이춘(揮春), 춘롄(春聯), 웨이아(尾牙)예요.")
c.para("香港說公眾假期，台灣說國定假日；香港門口貼揮春，台灣貼春聯；台灣公司年終吃尾牙，香港吃團年飯。分清兩地說法，新聞讀得更準。", 22)
c.ex("B2", "單選", "C", "홍콩에서는 공중가기(公眾假期)라고 해요.",
"香港怎麼說國定假日？", opts=["A. 連假", "B. 寒假", "C. 公眾假期"], size=22.5, gap=10)
c.ex("B2", "完成句子", "揮春", "홍콩: 후이춘(揮春)이에요.",
"香港門口貼的紅紙叫___。", instr="빈칸 채우기", size=22, gap=10)
c.ex("B2", "單選", "B", "웨이아는 직원과 토지신에게 감사해요.",
"「尾牙」是什麼意思？", opts=["A. 春節第一餐", "B. 年終答謝宴席", "C. 土地公生日"], size=22.5, gap=10)
c.ex("B2", "完成句子", "春聯", "타이완: 춘롄(春聯)이에요.",
"台灣門口貼的紅紙叫___。", instr="빈칸 채우기", size=22, gap=10)
c.para("分清兩地用語，繁體中文就讀得更準。", 22)
c.end_report()

bx = COLX[3]
errs = [
    ("「1月5日去看試場」", "→「1月5日查應考資訊，1月21日下午才看試場」", "조회는 1월 5일, 방문은 1월 21일이에요."),
    ("「春節連假從初一開始」", "→「連假2月4日小年夜開始，初一是2月6日」", "연휴는 2월 6일이 아니라 2월 4일에 시작해요."),
    ("「東部西部同日開賣」", "→「東部1月4日先開賣，西部1月5日」", "동부는 1월 4일, 서부는 1월 5일이에요."),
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
wt = "「先訂東部，再訂西部。」句式「先……再……」表示做事的順序：第一件做完，才做第二件。自己造一句：先___，再___。"
wcn = "문형: 먼저(先) ... 그다음(再) ... — 먼저 한 가지를 하고, 그다음 다음 것을 해요."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(mark_reader(wcn), "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("本週句式　이번 주 문형"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：1月4日零時，我想先搶回花蓮的車票，再訂回程；1月5日早上，陪弟弟查學測試場。春節七天，一天返鄉，一天圍爐，其他天在家休息。——花蓮小讀者（編輯範例）」"
lcn = "편집자 예시예요, 실제 편지가 아니에요. 약속은 VOL.12로 넘어가요."
lt2 = "延期披露：上期預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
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
p.text(MX, fy + 24, seg_title("本週金句　이번 주 문장 — 이번 호 기사에서 그대로 가져왔어요"), 27, "sans", True, OLIVE)
quotes = [
    ("「午夜搶票，春節先到行事曆」", "자정 표 구매, 달력에 먼저 온 춘절이에요.", "p. 1"),
    ("「東部先搶一天，西部同日開賣」", "동부 먼저, 서부와 고속철은 같은 날이에요.", "p. 2"),
    ("「小寒到，保暖先看三件事」", "소한: 보온 세 가지를 먼저 보세요.", "p. 2"),
    ("「冬日小鎮最後一夜，燈海到1月5日」", "윈터페스트 마지막 밤, 1월 5일이에요.", "p. 3"),
    ("「維園開打，香港網球公開賽決賽週日」", "빅토리아 파크 테니스 결승은 일요일이에요.", "p. 4"),
    ("「大巨蛋兩夜，實名票先取好」", "돔 이틀 밤, 실명제 표를 먼저 찾으세요.", "p. 5"),
    ("「別人搶票，高三在倒數」", "고3은 카운트다운하고, 다른 사람들은 표를 사요.", "p. 5"),
    ("「假期七天，疏運十天，東部十一天」", "7, 10, 11: 세 숫자예요.", "p. 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, mark_reader(en + " (" + pg + ")"), 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("下期預告　다음 호 예고 (VOL.12)"), 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：1月17日香港馬拉松，世貿年貨大展，學測最後倒數，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
