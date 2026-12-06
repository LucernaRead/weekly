# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　언어", "Lucerna", "語言聚焦　三個級別　三個主題　세 단계, 세 가지 주제")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕市集的話　크리스마스 단어", 25)
a.para("크리스마스가 왔다. 먼저 단어 4개를 배우자. 성탄(聖誕), 마켓(市集), 조명(燈飾), 핫 와인(熱紅酒).", 22)
a.expl("크리스마스 단어 4개: 성탄(聖誕), 마켓(市集), 조명(燈飾), 핫 와인(熱紅酒).")
a.para("성탄(聖誕)은 크리스마스의 일이다. 마켓(市集)은 시장이다. 조명(燈飾)은 크리스마스 조명이다. 핫 와인(熱紅酒)은 데운 적포도주로 추운 날 마시면 몸이 따뜻해진다. 독일 크리스마스 마켓 타이베이 회장은 12월 11일에 개막하며 84개 점포, 일요일은 밤 8시까지다.", 22)
a.ex("A2", "完成句子", "燈飾", "크리스마스랜드의 크리스마스 조명은 매우 아름답다.",
     "耶誕城的___很漂亮，晚上去最美。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "A", "독일 크리스마스 마켓 타이베이 회장은 위안산 화보공원에 있다.",
     "德國聖誕市集台北場在哪裡？", opts=["A. 圓山花博公園", "B. 市民廣場", "C. 中環"], size=22, gap=10)
a.ex("A2", "完成句子", "熱紅酒", "추워지면 핫 와인을 마시면 몸이 따뜻해진다.",
     "德國市集有熱___。", instr="빈칸 채우기", size=22, gap=10)
a.ex("A2", "單選", "C", "독일 크리스마스 마켓 타이베이 회장은 일요일 밤 8시까지다.",
     "德國市集台北場星期日到幾點？", opts=["A. 晚上9點", "B. 下午5點", "C. 晚上8點"], size=22, gap=10)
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
b.head("B1　演唱會的話　콘서트 단어", 25)
b.para("콘서트에도 자신만의 단어가 있다. 피날레, 오프닝, 매진, 최종 공연.", 22)
b.expl("콘서트 단어 4개: 피날레, 오프닝, 매진, 최종 공연.")
b.para("피날레는 마지막에 무대에 오르는 가수, 오프닝은 처음에 무대에 오르는 가수, 매진은 티켓이 모두 팔린 것, 최종 공연은 투어의 마지막 공연이다. Stray Kids 타이베이 공연 티켓은 매진됐다. 유약영은 12월 5일에 《飛行日》 최종 공연을 노래한다.", 22)
b.ex("B1", "完成句子", "壓軸", "노광중은 12월 12일의 피날레다.",
     "盧廣仲是12月12日的___。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "B", "Stray Kids 타이베이 공연 티켓은 모두 매진됐다.",
     "Stray Kids台北場門票怎麼樣？", opts=["A. 還有很多票", "B. 全部賣完了", "C. 12月12日才開賣"], size=22, gap=10)
b.ex("B1", "完成句子", "最終回", "유약영 《飛行日》 투어의 최종 공연은 샤오쥐단에서 열린다.",
     "劉若英《飛行日》巡演的___在台北小巨蛋。", instr="빈칸 채우기", size=22, gap=10)
b.ex("B1", "單選", "A", "JANNABI 타이베이 공연은 18:00에 시작한다.",
     "12月5日JANNABI台北場幾點開始？", opts=["A. 18:00", "B. 19:30", "C. 18:30"], size=22, gap=10)
b.para("먼저 피날레를 배우고, 다음에 오프닝, 그리고 매진과 최종 공연을 배우자.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與選擇　시간과 선택", 25)
c.para("일주일 일정을 짜려면 시간 단어가 필요하다. 시간축, 취사선택, 같은 밤, 예산.", 22)
c.expl("시간을 계획하는 단어 4개: 시간축, 취사선택, 같은 밤, 예산.")
c.para("시간축은 하나의 선으로 매일의 중요한 일이 나열돼 있다. 취사선택은 선택하는 것. 모든 행사를 다 볼 수 없으니 먼저 하나를 고른다. 같은 밤은 같은 밤을 뜻한다. 12월 12일, 타이베이와 신베이에서 같은 밤에 노래한다. 예산은 쓸 돈이다.", 22)
c.ex("B2", "單選", "C", "타임라인에서 가장 이른 것은 대설과 소액주 신제도다.",
     "時間軸上，12月12日之前最早的是哪一件？", opts=["A. 演唱會", "B. 菊展閉幕", "C. 大雪、零股新制"], size=22.5, gap=10)
c.ex("B2", "完成句子", "時間軸", "먼저 타임라인을 보고, 어디에 갈지 정하자.",
     "先看___，再決定去哪一件。", instr="빈칸 채우기", size=22, gap=10)
c.ex("B2", "單選", "B", "12월 12일 밤에는 큰 공연이 두 개 있다.",
     "12月12日同一晚有幾場大秀？", opts=["A. 1場", "B. 2場", "C. 4場"], size=22.5, gap=10)
c.ex("B2", "完成句子", "取捨", "모든 행사를 다 볼 수 없다. 취사선택을 배우자.",
     "同一天看不完所有活動，要學會___。", instr="빈칸 채우기", size=22, gap=10)
c.para("시간 단어는 많이 필요 없다. 4개만 외우면 일주일이 분명해진다.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「阿凡達12月19日上映」", "→「《阿凡達：火與燼》典藏版12月8日發行；12月19日是去年首映一週年，不是新上映」", "12월 19일은 지난해 초연 1주년, 컬렉터스판은 12월 8일에 발매된다."),
    ("「德國市集台北場星期日到晚上9點」", "→「台北場星期日到晚上8點，星期五、六才到晚上9點」", "일요일은 20:00까지지 21:00이 아니다."),
    ("「TPBL 12月11日是星期六」", "→「12月11日是星期五，12日是星期六，13日是星期日」", "12월 11일은 금요일, 12일은 토요일, 13일은 일요일이다."),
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
wt = "「耶誕城不但有演唱會，而且有聖誕市集。」 구문 「不但……而且……」은 하나만이 아니라 또 다른 것도 있다는 뜻이다. 직접 문장을 만들어 보자. ___不但___，而且___."
wcn = "구문: 不但……而且……. 직접 문장을 만들어 보자."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　이번 주 문장 틀", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月12日晚上，我想和爸爸去新北市民廣場看耶誕城演唱會，看盧廣仲壓軸。12月13日，我想去士林官邸看菊展，菊展那天閉幕。——台北小讀者（編輯範例）」"
lcn = "편집부 예시로, 실제 편지가 아니다. 약속은 VOL.8로 이어진다."
lt2 = "延期披露：VOL.6曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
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
    ("「盧廣仲和玖壹壹壓軸登場」", "노광중과 구일일이 각각 피날레를 장식한다.", "1쪽"),
    ("「大雪在12月7日報到」", "대설은 12월 7일에 찾아온다.", "2쪽"),
    ("「德國聖誕市集台北場開幕」", "독일 크리스마스 마켓 타이베이 회장은 12월 11일에 개막한다.", "1쪽"),
    ("「香港冬日巡禮有三區小鎮」", "홍콩 윈터페스트에는 중환, 침사추이, 통뤄완 3개 구역이 있다.", "3쪽"),
    ("「菊展12月13日閉幕」", "국화전은 12월 13일에 끝난다.", "3쪽"),
    ("「TPBL本週四場比賽」", "TPBL은 이번 주에 4경기가 있다.", "4쪽"),
    ("「Stray Kids台北只有一場」", "Stray Kids는 타이베이에서 한 번만 공연한다.", "5쪽"),
    ("「先選一件，其他的留到下次」", "먼저 가장 보고 싶은 것을 고르자.", "6쪽"),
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
p.text(MX + 28, py + 44, "다음 주 예고　Next week (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：德國聖誕市集桃園場開幕、HBL複賽新竹開打、台中耶誕嘉年華，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
