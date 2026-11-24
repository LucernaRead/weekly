# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/core-zh-cn/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Language focus", "Lucerna", "语言聚焦　三个级别，三个主题　Three levels, three topics")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　Winter words", 24)
a.para("Words for this week: 寒潮 (háncháo, a cold snap), 降温 (jiàngwēn, of temperature, to fall), 偏高 (piāngāo, above normal), 偏低 (piāndī, below normal), 略 (lüè, slightly, a little).", 21.5)
a.glossline("Measure words still matter: 一股冷空气 (a cold air mass), 一场雪 (a snowfall), 一件厚外套 (a thick coat).")
a.ex("A2", "完成句子", "股", "一股冷空气 — one cold air mass.",
     "一___冷空气来了，气温降下来了。", instr="Fill in", size=20, gap=10)
a.ex("A2", "单选", "B", "寒潮 means a cold snap.",
     "「寒潮」是什么意思？ A. 天气很热 · B. 很冷的空气来了，气温一下子降下来 · C. 下雨", size=20, gap=10)
a.ex("A2", "完成句子", "偏低", "Below normal by 1–3℃.",
     "华北北部、东北气温___1到3℃。", instr="Fill in", size=20, gap=10)
a.ex("A2", "单选", "C", "A snowfall takes 场, not 股 or 座.",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("One more to practise: 「家里有暖气吗？」 (Is the heating on at home?) When winter comes, ask first, then add a coat.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Time & dates", 24)
b.para("Chinese gives times big → small: year, month, day, weekday, part of day, hour. Examples from this issue: 「12月1日星期二」 (Tue Dec 1), 「12月5日星期六」 (Sat Dec 5), 「12月6日星期日」 (Sun Dec 6), 「12月7日星期一」 (Mon Dec 7). The biggest unit first, nothing out of order.", 21.5)
b.glossline("So English «Saturday, Dec 5» becomes 12月5日星期六.")
b.ex("B1", "单选", "A", "Dec 1 is a Tuesday — 星期二.",
     "「12月1日」是星期几？ A. 星期二 · B. 星期一 · C. 星期六", size=20, gap=10)
b.ex("B1", "完成句子", "六", "《西游记之真假美猴王》 opens on Saturday, Dec 5.",
     "《西游记之真假美猴王》在12月5日星期___上映。", instr="Fill in", size=20, gap=10)
b.ex("B1", "单选", "A", "Big → small order: Dec 6, Sunday.",
     "哪个顺序对？ A. 12月6日星期日 · B. 星期日12月6日 · C. 星期日 CBA 12月6日", size=20, gap=10)
b.ex("B1", "完成句子", "7", "Major Snow falls on Dec 7.",
     "大雪在12月___日星期一。", instr="Fill in", size=20, gap=10)
b.para("Two more words: 凌晨 (língchén) is the small hours after midnight, before dawn; 傍晚 (bàngwǎn) is the short stretch just before dark.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　Forecasts & facts", 24)
c.para("When a story involves a claim (说法), separate three kinds of sentence: claims (说法), data (数据) and forecasts (预报). Page 6 is the example: 「降温4到6℃」 is a forecast from the weather office: expected, not yet counted — while the 2.1亿吨 coal stock is reported data, already counted, not a guess.", 21.5)
c.glossline("Ask of every number: whose number is it, and when was it measured?")
c.ex("B2", "单选", "C", "A forecast from the weather office.",
     "「12月3日到6日偏低1到3℃」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — a forecast is predicted, not yet fact.",
     "「26到28日要降温」是___，还没发生。", instr="Fill in", size=20, gap=10)
c.ex("B2", "单选", "B", "Data and the source first; the headline last.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — measured numbers, not claims.",
     "读新闻的时候，先看___，再看说法。", instr="Fill in", size=20, gap=10)
c.para("Try it yourself: in the page-1 calendar box, 「12月1日」 is a date — data. The words in an advertisement are claims. Can you tell them apart?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去打疫苗」", "→ 「他开心地去打疫苗。」", "地 (de) marks how an action is done."),
    ("「雪下的很大」", "→ 「雪下得很大。」", "得 (de) links verb + degree: 下得大."),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "Order: number + measure word + noun."),
    ("「寒潮来了，天气更热了」", "→ 「寒潮来了，天气更冷了。」", "A cold snap brings cold, not heat: check the meaning, not just the grammar."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　Error clinic", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「一边看预报，一边加衣服。」The frame 一边…一边… does two things at the same time."
wcn = "Frame: 一边 … 一边 … — while doing X, also do Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Sentence frame", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月1日，我打印了四六级准考证。12月5日，我想去看《西游记之真假美猴王》。12月6日晚上，我要看辽宁对广东的比赛。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.5曾预告本期（VOL.6）刊登真实来信和最佳作文；截至11月23日截稿，仍未收到，继续征集，顺延至VOL.7。延期不是取消。Editor's note: VOL.5 promised real letters in VOL.6; none arrived by Nov 23. Deferred, not cancelled — carried to VOL.7."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Readers' corner", 23, "sans", True, OLIVE)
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
p.text(MX, fy + 24, "本周金句　Phrases of the week (verbatim, from this issue's own articles)", 27, "sans", True, OLIVE)
quotes = [
    ("「冬天到底冷不冷」", "Is winter cold, or not?", "p. 1"),
    ("「冷一阵、暖一阵」", "Cold for a while, warm for a while.", "p. 1"),
    ("「小到中雪为主」", "Mostly light to moderate snow.", "p. 1"),
    ("「先打疫苗，再出门」", "Get the vaccine first, then go out.", "p. 2"),
    ("「大圣回来了」", "The Monkey King is back.", "p. 3"),
    ("「辽宁打广东」", "Liaoning play Guangdong.", "p. 4"),
    ("「总体偏暖」", "Warmer than normal overall.", "p. 6"),
    ("「先看预报，再加衣服」", "Check the forecast first, then add a coat.", "p. 2"),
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
p.text(MX + 28, py + 44, "下期预告　Next week (VOL.7)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.7：大雪过了，四六级考完了，冬天怎么过？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
