# -*- coding: utf-8 -*-
# W49 zh-tw core, VOL.6: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-tw-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　언어", "Lucerna", "語言聚焦　三個級別　三個主題　세 단계, 세 가지 주제")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕市集的話　크리스마스 단어", 25)
a.para("크리스마스에는 크리스마스 단어가 있다. 이번 주: 聖誕(크리스마스), 市集(시장), 燈飾(조명), 熱紅酒(핫 와인).", 22)
a.expl("이번 호의 크리스마스 단어 4개: 聖誕, 市集, 燈飾, 熱紅酒.")
a.para("聖誕은 크리스마스이다 — 시즌은 타이베이와 홍콩에서 시작한다. 市集은 시장이다 — 신베이 독일 마켓. 燈飾은 크리스마스 조명이다. 熱紅酒은 핫 와인, 따뜻하고 달콤하다.", 22)
a.ex("A2", "完成句子", "燈飾", "크리스마스 조명은 아주 예쁘다.",
     "耶誕城的___很漂亮，晚上去最美。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "C", "신베이 마켓은 시민 광장에 있다.",
     "德國聖誕市集新北場在哪裡？", opts=["A. 中環", "B. 駁二", "C. 市民廣場"], size=22, gap=10)
a.ex("A2", "完成句子", "熱紅酒", "핫 와인은 몸을 따뜻하게 한다.",
     "德國市集有香腸、豬腳，還有熱___。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "B", "공관 크리스마스 시즌은 12월 5일에 개막한다.",
     "公館聖誕季從哪天開始？", opts=["A. 12月3日", "B. 12月5日", "C. 12月4日"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。12月5日，去閱讀節找一本好書。",
              "Photo: Unknown author — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　電影與音樂　영화와 음악", 25)
b.para("영화와 음악이 이번 주 헤드라인을 나눈다. 단어를 그룹으로 묶으면 외워진다. 영화(得獎, 首封)와 음악(最終回, 開唱).", 22)
b.expl("단어를 그룹으로 묶어 보세요. 영화(得獎/首封), 음악(最終回/開唱).")
b.para("得獎은 상을 받는 것. 首封은 큰 상을 처음 받는 것. 最終回은 투어의 마지막 공연. 開唱은 노래를 시작하는 것.", 22)
b.ex("B1", "完成句子", "首封", "처음 우승하는 것이 首封이다.",
     "劉冠廷第一次拿影帝，叫___影帝。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "C", "《善男信女》이 최우수 작품상과 최우수 오리지널 각본상을 받았다.",
     "《善男信女》得了哪兩個獎？", opts=["A. 最佳導演、最佳剪輯", "B. 最佳動畫片、最佳改編劇本", "C. 最佳劇情片、最佳原著劇本"], size=22, gap=10)
b.ex("B1", "完成句子", "最終回", "투어 피날레는 最終回이다.",
     "劉若英《飛行日》巡演的___在台北小巨蛋。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "C", "JANNABI는 18:00에 시작한다.",
     "JANNABI台北場幾點開始？", opts=["A. 19:30", "B. 19:00", "C. 18:00"], size=22, gap=10)
b.para("암기 요령: 먼저 首封, 다음에 最終回, 다음에 開唱.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與選擇　시간과 선택", 25)
c.para("일주일을 계획하려면 시간 단어가 필요하다. 이번 주: 時間軸(타임라인), 取捨(고르다), 同夜(같은 밤), 壓軸(피날레).", 22)
c.expl("이번 호의 계획 단어 4개: 時間軸, 取捨, 同夜, 壓軸.")
c.para("時間軸은 타임라인이다 — 5개의 중요한 날짜를 한 줄로. 取捨는 고르는 것. 다 볼 수는 없다. 同夜는 같은 밤 — 12월 5일, 4개의 쇼. 壓軸은 쇼의 피날레.", 22)
c.ex("B2", "單選", "C", "TPBL은 12월 2일에 시작한다, 첫 표시.",
     "時間軸上，12月5日之前最早的是哪一件？", opts=["A. 開唱夜", "B. 阿信開唱", "C. TPBL開打"], size=22.5, gap=10)
c.ex("B2", "完成句子", "時間軸", "타임라인을 읽고 일주일을 계획하세요.",
     "先看___，再決定去哪一件。", instr="빈칸 채우기", size=22, gap=10)
c.ex("B2", "單選", "B", "12월 5일 밤에 4개의 큰 쇼가 있다.",
     "12月5日同一晚有幾場大秀？", opts=["A. 2場", "B. 4場", "C. 6場"], size=22.5, gap=10)
c.ex("B2", "完成句子", "取捨", "다 볼 수는 없어요. 골라요.",
     "八件大事同一天，要學會___。", instr="빈칸 채우기", size=22, gap=10)
c.para("계획 단어를 많이 알 필요는 없어요. 네 개만 배우면 일주일이 가까워져요.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「最佳動畫片是《滄海情深》」", "→「最佳動畫片是《滄海琴聲》」", "최우수 애니메이션은 《滄海琴聲》, 최우수 각색상도 받았다."),
    ("「HBL本週在新竹開打」", "→「HBL預賽11月26日打完，本週無賽事，下一階段12月14日才到新竹」", "HBL 예선은 11월 26일에 끝났다. 이번 주 경기는 없다. 다음 단계는 12월 14일."),
    ("「德國聖誕市集台北場12月4日開幕」", "→「新北場12月4日開幕，台北場12月11日才開幕」", "독일 마켓은 12월 4일 신베이에서 열린다. 타이베이 회장은 12월 11일에 열린다."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易錯診所　오류 클리닉", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「天氣越冷，耶誕城越熱鬧。」 — 越…越… 구조는 X할수록 Y하다는 뜻이다. 네 문장을 만들어 보세요: 天氣越冷，就越想喝熱紅酒。"
wcn = "구조: 越…越… — X할수록 Y하다. 네 문장을 만들어 보세요."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　이번 주 문장 틀", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：11月22日晚上，我和媽媽一起看金馬獎轉播，等得獎名單揭曉。12月5日，我想去中正紀念堂看臺灣閱讀節，下午去市民廣場逛德國聖誕市集。——台北小讀者（編輯範例）」"
lcn = "편집부 편지의 예시 — 진짜 편지가 아니다. 알림: VOL.5에서 이번 호부터 진짜 편지를 싣겠다고 약속했지만, 마감 때까지 게재할 만한 편지가 도착하지 않아 예시 그대로 둔다. 약속은 VOL.7로 넘긴다."
lt2 = "延期披露：VOL.5曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "讀者園地　독자 광장", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本週金句　이번 주 문장 — 이번 호 기사에서 그대로 가져온 문장", 27, "sans", True, OLIVE)
quotes = [
    ("「《善男信女》奪得最佳劇情片」", "We Are Born Good이 최우수 작품상을 받았다.", "1쪽"),
    ("「阿信第一次開個人演唱會」", "아신이 첫 솔로 콘서트를 연다.", "1쪽"),
    ("「冬天真的來了」", "겨울이 정말 왔다.", "2쪽"),
    ("「德國聖誕市集連續第七年在台舉辦」", "독일 크리스마스 마켓이 7년 만에 대만에 돌아왔다.", "2쪽"),
    ("「《善男信女》現正熱映中」", "We Are Born Good은 상영 중이다.", "3쪽"),
    ("「臺灣閱讀節邁入第15年」", "대만 독서 페스티벌은 15주년이다.", "3쪽"),
    ("「12月5日，台港同夜開唱」", "12월 5일, 타이베이와 홍콩은 같은 밤에 노래한다.", "5쪽"),
    ("「先選一件，其他的留到下次」", "하나를 골라서 나머지는 다음에.", "6쪽"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期預告　다음 주(VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：12月5日四場演唱會現場情況、德國市集台北場開幕、新北耶誕演唱會，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
