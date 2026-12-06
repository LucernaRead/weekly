# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　언어 포인트", "Lucerna", "语言聚焦　三个级别，三个主题　세 수준, 세 주제")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　겨울 단어", 24)
a.para("이번 주 단어: 大雪 (dàxuě, 대설), 降温 (jiàngwēn, 기온이 떨어지다), 雨夹雪 (yǔjiāxuě, 진눈깨비, 비 섞인 눈), 偏低 (piāndī, 평년보다 낮다).", 21.5)
a.glossline("양사는 여전히 중요하다: 一场雪 (눈 내림), 一股冷空气 (찬 공기 덩어리), 一件厚外套 (두꺼운 외투).")
a.ex("A2", "完成句子", "股", "一股冷空气 — 한기의 덩어리.",
     "一___冷空气来了，气温降下来了。", instr="채우라", size=20, gap=10)
a.ex("A2", "单选", "A", "두꺼운 외투 — 一件厚外套, 이번 주 양사 중 하나.",
     "冬天出门，要穿什么？ A. 一件厚外套 · B. 一场雪 · C. 一股冷空气", size=20, gap=10)
a.ex("A2", "完成句子", "雨夹雪", "yǔjiāxuě — 진눈깨비. 북쪽에서는 비가 눈이나 진눈깨비로 바뀐다.",
     "北方雨转雪或者___。", instr="채우라", size=20, gap=10)
a.ex("A2", "单选", "C", "눈은 场 을 쓰고, 股 나 座 가 아니다.",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("하나 더 연습해 보라: 「家里有暖气吗？」(집에 난방이 켜져 있나?) 겨울이 오면 먼저 물어보고, 그다음 외투를 입으라.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　시간과 날짜", 24)
b.para("중국어는 시간을 큰 단위 → 작은 단위 순으로 말한다: 년, 월, 일, 요일, 오전·오후, 시간. 이번 호의 예: 「12月7日星期一」(월요일 12월 7일), 「12月9日星期三」(수요일 12월 9일), 「12月10日星期四」(목요일 12월 10일), 「12月12日星期六」(토요일 12월 12일). 가장 큰 단위가 먼저, 순서는 바뀌지 않는다.", 21.5)
b.glossline("영어 «Saturday, Dec 12»는 12月12日星期六가 된다.")
b.ex("B1", "单选", "A", "12월 12일은 토요일 — 星期六.",
     "「12月12日」是星期几？ A. 星期六 · B. 星期五 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "3", "CET-6은 15:00~17:25.",
     "四级上午9点到11点20分，六级下午___点到5点25分。", instr="채우라", size=20, gap=10)
b.ex("B1", "单选", "A", "큰 단위 → 작은 단위 순서: 12월 12일, 토요일.",
     "哪个顺序对？ A. 12月12日星期六 · B. 星期六12月12日 · C. 星期六四六级12月12日", size=20, gap=10)
b.ex("B1", "完成句子", "10", "노벨상은 12월 10일에 수여된다.",
     "诺贝尔奖在12月___日星期四颁奖。", instr="채우라", size=20, gap=10)
b.para("두 단어가 더 있다: 上午 (shàngwǔ)는 오전, 정오 전이다. 下午 (xiàwǔ)는 오후다. 晚上 (wǎnshang)은 저녁이다. 12월 12일: 上午考试，下午考试，晚上看电影。", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　예보와 사실", 24)
c.para("이야기에 주장(说法)이 들어갈 때는 세 종류의 문장을 구분하자: 주장(说法), 데이터(数据), 예보(预报). 6쪽이 그 예다: 「12月5日之后要降温」은 기상대의 예보다 — 예상되는 것이지 아직 집계된 것이 아니다. 반면 독감 비율 65.0%는 보고된 데이터로, 이미 집계된 것이지 추측이 아니다.", 21.5)
c.glossline("모든 숫자마다 물어보라: 누구의 숫자이고, 언제 측정한 건가?")
c.ex("B2", "单选", "C", "기상청의 예보.",
     "「12月5日之后要降温」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — 예보. 예상되지만 아직 확실하지 않다.",
     "「12月9日左右开放下载」是___，还没发生。", instr="채우라", size=20, gap=10)
c.ex("B2", "单选", "B", "데이터와 출처가 먼저, 제목은 마지막이다.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数字", "shùzì — 숫자; 먼저 숫자를 확인하고, 그 다음 주장을 보라.",
     "读新闻的时候，先看___，再看说法。", instr="채우라", size=20, gap=10)
c.para("직접 해보자: 1쪽 달력 칸의 「12月7日」는 날짜 — 데이터다. 광고의 말은 주장이다. 구분할 수 있겠는가?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「我报名了考研，录取了。」", "→ 「我报名了考研，还没录取。」", "报名 (신청하다)은 录取 (합격하다)이 아니다."),
    ("「雪场开板了，就是全开了。」", "→ 「开板了，不等于全开了。」", "开板 (시즌 개장)은 全开 (전면 개장)이 아니다."),
    ("「《偷偷藏不住》定档了，就是上映了。」", "→ 「定档了，不等于上映了。」", "定档 (개봉일 확정)은 上映 (개봉)이 아니다."),
    ("「他高兴的去考试」", "→ 「他高兴地去考试。」", "地 (de)는 동작이 어떻게 이루어지는지 나타낸다."),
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
wt = "「先打准考证，再去考试。」先…再… 틀은 먼저 하나, 그다음 다른 하나."
wcn = "틀: 先 … 再 … — 먼저 X, 그다음 Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　문장 틀", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月7日是大雪，我想吃涮羊肉。12月12日，我要考四级。考完试，我想去看《偷偷藏不住》。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.6曾预告本期（VOL.7）刊登真实来信和最佳作文；截至11月30日截稿，仍未收到，继续征集，顺延至VOL.8。延期不是取消。편집부 주: VOL.6에서는 VOL.7에 진짜 편지를 싣겠다고 약속했지만, 11월 30일까지 도착하지 않았다. 연기된 것이지 취소된 것이 아니다 — VOL.8로 이월된다."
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
    ("「大雪到了，采冰开始了」", "대설이 왔다, 얼음 캐기가 시작된다.", "p. 1"),
    ("「先暖后冷」", "먼저 따뜻하고, 그다음 춥다.", "p. 6"),
    ("「得过一次，还会再得」", "한 번 걸렸다고 또 안 걸리는 게 아니다.", "p. 2"),
    ("「大圣回来了」", "손오공이 돌아왔다.", "p. 3"),
    ("「一周三赛」", "한 주에 세 경기.", "p. 4"),
    ("「一天三件事」", "하루에 세 가지 일.", "p. 5"),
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
p.text(MX + 28, py + 44, "下期预告　다음 주 (VOL.8)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
