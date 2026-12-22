# -*- coding: utf-8 -*-
# W53 zh-tw core, VOL.10: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("語言　언어 집중", "Lucerna", "語言聚焦　三個級別　三個主題　세 단계, 세 주제")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　跨年的話　새해 단어", 25)
a.para("跨年來了，先學四個詞：倒數、跨年、連假、曙光。", 22)
a.expl("새해 단어 네 개예요: 다오수, 콰니엔, 롄자, 수광.")
a.para("倒數就是數著最後幾秒，跨年就是從舊年走到新年，連假是連著放好幾天假，曙光是清晨第一道光。12月31日午夜倒數，1月1日起三天連假。", 22)
a.ex("A2", "完成句子", "倒數", "자정까지 카운트다운.",
"12月31日午夜，大家一起___。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "A", "롄자: 여러 날 연휴.",
"「連假」是什麼意思？", opts=["A. 連著放好幾天假", "B. 連續上班", "C. 連續下雨"], size=22, gap=10)
a.ex("A2", "完成句子", "曙光", "첫 빛: 수광.",
"元旦清晨追的第一道光，叫___。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "C", "카운트다운 밤은 목요일.",
"今年跨年夜是星期幾？", opts=["A. 星期一", "B. 星期五", "C. 星期四"], size=22, gap=10)
a.end_report()
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。連假在家，讀一本好書。",
              "사진: 일라이 프랜시스 — CC0 (언스플래시, 위키미디어 공용 경유)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　散場考試的話　해산과 시험 단어", 25)
b.para("這一週的話兩邊忙：散場、分流、學測、試場。", 22)
b.expl("단어 네 개예요: 해산, 분산, GSAT, 시험장.")
b.para("散場就是活動結束人潮離開，分流就是把人引到不同路線，學測是高中生升大學的考試，試場是考試的教室。散場走分流，考試先查試場。", 22)
b.ex("B1", "完成句子", "散場", "인파가 떠나요: 산창.",
"倒數結束，人潮離開叫___。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "B", "무료 승차가 인파를 나눠요.",
"免費進站是什麼設計？", opts=["A. 拼假", "B. 分流", "C. 收官"], size=22, gap=10)
b.ex("B1", "完成句子", "學測", "GSAT는 1월에.",
"高三生1月22日考___。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "A", "시험장은 1월 5일부터 확인.",
"1月5日開放查什麼？", opts=["A. 應考資訊與試場", "B. 煙火秒數", "C. 車票價格"], size=22, gap=10)
b.para("先學散場，再學分流，然後是學測和試場。", 22)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　台港用語　두 지역의 말", 25)
c.para("同一個新年，兩地說法不同：公眾假期、躉船、即場投票、收官。", 22)
c.expl("네 단어예요: 공휴일, 바지선, 현장 투표, 마지막 날.")
c.para("香港說公眾假期，台灣說國定假日；香港煙花從躉船和浮船施放，台灣在河口看跨河煙火；叱咤我最喜愛即場投票；活動最後一天叫收官，銅鑼灣1月3日收官。", 22)
c.ex("B2", "單選", "C", "홍콩에서는 공휴일이라 해요.",
"香港怎麼說國定假日？", opts=["A. 連假", "B. 寒假", "C. 公眾假期"], size=22.5, gap=10)
c.ex("B2", "完成句子", "收官", "마지막 날: 서우관.",
"銅鑼灣區1月3日___。", instr="빈칸 채우기", size=22, gap=10)
c.ex("B2", "單選", "B", "관객 현장 투표.",
"「即場投票」是什麼意思？", opts=["A. 事後投票", "B. 現場馬上投票", "C. 寄信投票"], size=22.5, gap=10)
c.ex("B2", "完成句子", "躉船", "부선과 함께한 바지선.",
"維港煙花由___聯同多艘浮船施放。", instr="빈칸 채우기", size=22, gap=10)
c.para("分清兩地用語，繁體中文就讀得更準。", 22)
c.end_report()

bx = COLX[3]
errs = [
    ("「101煙火是全台最長」", "→「義大999秒最長，101只有360秒」", "가장 긴 건 이다예요, 타이베이 101이 아니에요."),
    ("「1月1日台灣放假是因為元旦」", "→「台灣這天是開國紀念日，香港是一月一日公眾假期」", "대만: 개국기념일, 홍콩: 공휴일."),
    ("「跨年夜不用上班」", "→「12月31日照常上班，下班才去倒數」", "12월 31일은 근무일."),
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
wt = "「先散場，再看日出。」句式「先……再……」表示做事的順序：第一件做完，才做第二件。自己造一句：先___，再___。"
wcn = "문형: 먼저 ... 그다음 ... — 하나를 먼저 하고, 다음 것을 해요."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(mark_reader(wcn), "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("本週句式　이번 주 문형"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月31日晚上，我想先去看新北1314煙火，不用熬夜；1月1日清晨，再去海邊等曙光。連假三天，一天倒數，一天看日出，一天在家休息。——淡水小讀者（編輯範例）」"
lcn = "편집부 예시예요, 실제 편지가 아니에요. 약속은 VOL.11로 이어져요."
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
    ("「一個午夜，兩座城市，三天連假」", "하나의 자정, 두 도시, 사흘 연휴.", "1면"),
    ("「請四天假，可以連放十天」", "나흘 쉬면 열흘.", "2면"),
    ("「北捷四十二小時不收班，散場這樣走」", "밤새 다니는 MRT, 해산 계획.", "2면"),
    ("「最長的煙火不在台北」", "가장 긴 불꽃은 타이베이에 없어요.", "3면"),
    ("「連假球場不休息，職籃週末開打」", "연휴 주말 내내 농구.", "4면"),
    ("「五月天進戲院跨年」", "메이데이는 영화관에서 카운트다운.", "5면"),
    ("「別人放連假，高三在倒數」", "고3은 연휴가 아니라 카운트다운.", "5면"),
    ("「新年第一天，薪水單先變了」", "새해에는 먼저 새 급여명세서.", "6면"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, mark_reader(en + " (" + pg + ")"), 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("下期預告　다음 호 예고 (VOL.11)"), 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：1月4日、5日春節車票開賣，1月5日學測查試場，冬日小鎮結束，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
