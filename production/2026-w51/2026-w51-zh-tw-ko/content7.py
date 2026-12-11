# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　언어", "Lucerna", "語言聚焦　三個級別　三個主題　세 단계, 세 가지 주제")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　流星雨的話　유성우 단어", 25)
a.para("流星雨來了，先學四個詞：流星雨、極大期、輻射點、火流星。", 22)
a.expl("유성우 단어 4개: 유성우(流星雨), 극대기(極大期), 복사점(輻射點), 화류성(火流星).")
a.para("流星雨就是很多流星一起出現，極大期就是流星最多的時候，輻射點就是流星看起來從哪裡飛出來，火流星就是特別明亮的流星。雙子座流星雨12月14日晚上10點到極大期。", 22)
a.ex("A2", "完成句子", "極大期", "쌍둥이자리 유성우는 12월 14일 밤 10시에 극대기에 이른다.",
     "雙子座流星雨12月14日晚上10點到___。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "A", "쌍둥이자리 유성우의 모체는 소행성 3200 파에톤이다.",
     "雙子座流星雨的母體是什麼？", opts=["A. 小行星3200法厄同", "B. 哈雷彗星", "C. 月亮"], size=22, gap=10)
a.ex("A2", "完成句子", "火流星", "쌍둥이자리 유성우에서는 밝은 화류성이 자주 나타난다.",
     "雙子座流星雨常常出現明亮的___。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "C", "유성우는 맨눈으로 볼 수 있어 망원경이 필요 없다.",
     "看流星雨需要望遠鏡嗎？", opts=["A. 需要", "B. 需要兩支", "C. 不用，肉眼就能看"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。冬天冷了，在家讀一本好書。",
              "Photo: Unknown author — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　漲價與福袋的話　가격 단어", 25)
b.para("年底到了，漲價和福袋的話都要學：漲價、福袋、兌換、刪帳號。", 22)
b.expl("연말 단어 4개: 인상(漲價), 복주머니(福袋), 교환(兌換), 계정 삭제(刪帳號).")
b.para("漲價就是東西變貴了，福袋就是裝著驚喜的袋子，兌換就是拿點數換東西，刪帳號就是把帳號刪掉。北區50嵐12月30日起漲價，健康幣滿1,000幣可以兌換，LINE只綁臉書的帳號12月31日前要綁電話。", 22)
b.ex("B1", "完成句子", "漲價", "북부 50란은 12월 30일부터 가격이 오른다.",
     "北區50嵐12月30日起___。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "B", "라이프마트 럭키백 한 봉지는 NT$249다.",
     "萊爾富福袋一袋幾元？", opts=["A. 231元", "B. 249元", "C. 10元"], size=22, gap=10)
b.ex("B1", "完成句子", "兌換", "건강 코인 1,000개가 되면 교환할 수 있다.",
     "健康幣滿1,000幣可以___。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "A", "페이스북만 연결한 LINE 계정은 12월 31일까지 전화번호를 연결해야 한다.",
     "LINE只綁臉書的帳號，幾號前要綁電話？", opts=["A. 12月31日", "B. 12月14日", "C. 12月20日"], size=22, gap=10)
b.para("先學漲價，再學福袋，然後是兌換和刪帳號。", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　馬拉松的話　마라톤 단어", 25)
c.para("馬拉松來了，要學跑步的詞：封路、起跑、限額、金標籤。", 22)
c.expl("마라톤 단어 4개: 도로 통제(封路), 출발(起跑), 참가 제한(限額), 골드 라벨(金標籤).")
c.para("封路就是把路封起來，起跑就是比賽開始跑，限額就是最多只能有多少人參加，金標籤就是世界田徑總會給高規格賽事的標籤。臺北馬拉松12月20日早上6點半起跑，全馬限額9,000人。", 22)
c.ex("B2", "單選", "C", "타이베이 마라톤은 12월 20일 아침 6시 반에 출발한다.",
     "臺北馬拉松幾點起跑？", opts=["A. 上午9點", "B. 下午5點", "C. 上午6點半"], size=22.5, gap=10)
c.ex("B2", "完成句子", "封路", "마라톤 당일에는 도로를 통제해 도시 전체 교통에 영향을 미친다.",
     "馬拉松當天___管制，影響全市交通。", instr="빈칸 채우기", size=22, gap=10)
c.ex("B2", "單選", "B", "풀코스 참가 제한은 9,000명이다.",
     "臺北馬拉松全馬限額幾人？", opts=["A. 19,000人", "B. 9,000人", "C. 2.8萬人"], size=22.5, gap=10)
c.ex("B2", "完成句子", "金標籤", "타이베이 마라톤은 골드 라벨 대회다.",
     "臺北馬拉松是___賽事。", instr="빈칸 채우기", size=22, gap=10)
c.para("跑步的詞不用學很多，學四個，馬拉松就清楚了。", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「流星雨12月14日白天看」", "→「極大期是12月14日晚上10點，白天看不到流星雨」", "극대기는 밤 10시지 낮이 아니다."),
    ("「50嵐漲價是全台一起漲」", "→「這次公告的是北區門市，南北售價本來就不一樣」", "이번에는 북부 매장의 가격 인상 공고다."),
    ("「臺北馬拉松12月19日開跑」", "→「12月19日是耶誕歡樂早餐跑，馬拉松是12月20日星期日早上6點半」", "12월 19일은 조찬 런이고, 20일이 마라톤이다."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, seg_title("易錯診所　오류 클리닉"), 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, seg_prose("✗ " + wrong), 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, seg_prose(right), 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, seg_title(en), 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「越晚，流星越多。」 구문 「越……越……」은 한쪽이 많아지면 다른 쪽도 함께 많아진다는 뜻이다. 직접 문장을 만들어 보자: ___越___，___越___。"
wcn = "구문: 越……越……. 직접 문장을 만들어 보자."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("本週句式　이번 주 문장 틀"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, seg_prose(wt), 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, seg_title(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月14日晚上，我想和爸爸去圓山河濱公園看雙子座流星雨，聽說每小時有150顆。12月20日早上，我想去市政府前廣場看臺北馬拉松起跑，幫跑者加油。——台北小讀者（編輯範例）」"
lcn = "편집부 예시로, 실제 편지가 아니다. 약속은 VOL.9로 이어진다."
lt2 = "延期披露：VOL.7曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, seg_title("讀者園地　독자 광장"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, seg_prose(lt), 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, seg_prose(lt2), 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, seg_title(lcn), 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, seg_title("本週金句　이번 주 문장 — 이번 호 기사에서 그대로 가져온 문장"), 27, "sans", True, OLIVE)
quotes = [
    ("「雙子座流星雨今晚到極大」", "쌍둥이자리 유성우는 오늘 밤 극대기다.", "1쪽"),
    ("「《沙丘》星期二先上，《復聯》星期三接著來」", "두 영화가 이틀 연속 개봉한다.", "3쪽"),
    ("「臺北馬拉松星期日早上六點半起跑」", "마라톤은 일요일 아침에 출발한다.", "4쪽"),
    ("「暖冬還沒走，首波冷氣團還沒來」", "겨울은 아직 진짜로 오지 않았다.", "2쪽"),
    ("「劉德華星期五在紅館開唱」", "류더화는 금요일에 공연한다.", "3쪽"),
    ("「莫內《睡蓮》來台北了」", "모네 진품이 타이베이에서 전시된다.", "3쪽"),
    ("「福袋一袋249元，頭獎是台積電股票」", "럭키백 1등은 주식이다.", "5쪽"),
    ("「先看時間軸，再排一週的行程」", "먼저 타임라인을 보고 일정을 짜자.", "6쪽"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, seg_prose(q), 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, seg_title(en + " (" + pg + ")"), 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("下期預告　다음 주 예고 (VOL.9)"), 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, seg_prose("下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！"), 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
