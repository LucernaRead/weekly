# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　언어 포인트", "Lucerna", "语言聚焦　三个级别，三个主题　세 수준, 세 주제")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　겨울 단어", 24)
a.para("이번 주의 단어: 寒潮(háncháo, 한파), 降温(jiàngwēn, (기온이) 떨어지다), 偏高(piāngāo, 평년보다 높다), 偏低(piāndī, 평년보다 낮다), 略(lüè, 약간, 조금).", 21.5)
a.glossline("양사는 여전히 중요하다: 一股冷空气(한기의 덩어리), 一场雪(눈), 一件厚外套(두꺼운 외투).")
a.ex("A2", "完成句子", "股", "一股冷空气 — 한기의 덩어리.",
     "一___冷空气来了，气温降下来了。", instr="채우라", size=20, gap=10)
a.ex("A2", "单选", "B", "寒潮는 한파라는 뜻이다.",
     "「寒潮」是什么意思？ A. 天气很热 · B. 很冷的空气来了，气温一下子降下来 · C. 下雨", size=20, gap=10)
a.ex("A2", "完成句子", "偏低", "평년보다 1~3℃ 낮다.",
     "华北北部、东北气温___1到3℃。", instr="채우라", size=20, gap=10)
a.ex("A2", "单选", "C", "눈은 场 을 쓰고, 股 나 座 가 아니다.",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("하나 더 연습해 보라: 「家里有暖气吗？」(집에 난방이 켜져 있나?) 겨울이 오면 먼저 물어보고, 그다음 외투를 입으라.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　시간과 날짜", 24)
b.para("중국어에서는 시간을 큰 단위에서 작은 단위로 말한다: 연, 월, 일, 요일, 시간대, 시각. 이번 호의 예: 「12月1日星期二」(12월 1일 화요일), 「12月5日星期六」(12월 5일 토요일), 「12月6日星期日」(12월 6일 일요일), 「12月7日星期一」(12월 7일 월요일). 큰 단위가 먼저, 순서를 섞지 않는다.", 21.5)
b.glossline("이렇게 영어 «Saturday, Dec 5»는 12月5日星期六 가 된다.")
b.ex("B1", "单选", "A", "12월 1일은 화요일 — 星期二.",
     "「12月1日」是星期几？ A. 星期二 · B. 星期一 · C. 星期六", size=20, gap=10)
b.ex("B1", "完成句子", "六", "《西游记之真假美猴王》는 12월 5일 토요일에 개봉한다.",
     "《西游记之真假美猴王》在12月5日星期___上映。", instr="채우라", size=20, gap=10)
b.ex("B1", "单选", "A", "큰 단위에서 작은 단위로: 12월 6일 일요일.",
     "哪个顺序对？ A. 12月6日星期日 · B. 星期日12月6日 · C. 星期日 CBA 12月6日", size=20, gap=10)
b.ex("B1", "完成句子", "7", "대설은 12월 7일.",
     "大雪在12月___日星期一。", instr="채우라", size=20, gap=10)
b.para("단어 두 개 더: 凌晨 (língchén)은 자정 이후 새벽 전의 깊은 밤, 傍晚 (bàngwǎn)은 어두워지기 직전의 짧은 시간.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　예보와 사실", 24)
c.para("기사에서 주장(说法)을 다룰 때는 세 종류의 문장을 구분하자: 주장(说法), 데이터(数据), 예보(预报). 6쪽이 그 예: 「降温4到6℃」는 기상청의 예보로, 예상된 것이지 아직 세어진 것이 아니다 — 반면 2.1亿吨의 석탄 비축량은 보고된 데이터로, 이미 세어진 것이지 추측이 아니다.", 21.5)
c.glossline("모든 숫자마다 물어보라: 누구의 숫자이고, 언제 측정한 건가?")
c.ex("B2", "单选", "C", "기상청의 예보.",
     "「12月3日到6日偏低1到3℃」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — 예보는 예측일 뿐, 아직 사실이 아니다.",
     "「26到28日要降温」是___，还没发生。", instr="채우라", size=20, gap=10)
c.ex("B2", "单选", "B", "데이터와 출처가 먼저, 제목은 마지막이다.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — 측정한 숫자, 주장이 아니다.",
     "读新闻的时候，先看___，再看说法。", instr="채우라", size=20, gap=10)
c.para("직접 해 보자: 1쪽 달력 상자에서 「12月1日」는 날짜 — 데이터다. 광고의 말은 주장이다. 구분할 수 있겠어?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去打疫苗」", "→ 「他开心地去打疫苗。」", "地 (de)는 동작이 어떻게 이루어지는지 나타낸다."),
    ("「雪下的很大」", "→ 「雪下得很大。」", "得 (de)는 동사 + 정도를 연결한다: 下得大."),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "순서: 수 + 양사 + 명사."),
    ("「寒潮来了，天气更热了」", "→ 「寒潮来了，天气更冷了。」", "한파는 추위를 가져오지 따뜻함을 가져오지 않는다. 문법만이 아니라 뜻을 보자."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　오류 클리닉", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「一边看预报，一边加衣服。」一边…一边… 구문은 두 가지를 동시에 한다."
wcn = "구문: 一边 … 一边 … — X를 하면서, Y도 한다."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　문장 틀", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月1日，我打印了四六级准考证。12月5日，我想去看《西游记之真假美猴王》。12月6日晚上，我要看辽宁对广东的比赛。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.5曾预告本期（VOL.6）刊登真实来信和最佳作文；截至11月23日截稿，仍未收到，继续征集，顺延至VOL.7。延期不是取消。편집부 주: VOL.5에서는 VOL.6에 진짜 편지를 싣겠다고 예고했지만, 11월 23일까지 도착하지 않았다. 연기일 뿐 취소가 아니다 — VOL.7로 이월."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　독자 마당", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- P7 image (brush) below the letters box ----
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 130)
cy7 = caption(p, bx, iy7 + 130, CW, "毛笔（资料图）。写中文，先从一笔一画开始。",
              "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　이번 주 문장 (이번 호 기사에서 그대로)", 27, "sans", True, OLIVE)
quotes = [
    ("「冬天到底冷不冷」", "이번 겨울은 추운가, 춥지 않은가?", "p. 1"),
    ("「冷一阵、暖一阵」", "추웠다, 따뜻했다 한다.", "p. 1"),
    ("「小到中雪为主」", "대부분 약한~보통의 눈.", "p. 1"),
    ("「先打疫苗，再出门」", "먼저 백신, 그다음 외출.", "p. 2"),
    ("「大圣回来了」", "손오공이 돌아왔다.", "p. 3"),
    ("「辽宁打广东」", "랴오닝은 광둥과 경기한다.", "p. 4"),
    ("「总体偏暖」", "전체적으로 평년보다 따뜻하다.", "p. 6"),
    ("「先看预报，再加衣服」", "먼저 예보를 보고, 그다음 외투를 입자.", "p. 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　다음 주 (VOL.7)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.7：大雪过了，四六级考完了，冬天怎么过？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
