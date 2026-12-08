# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-en/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Language focus", "Lucerna", "Three levels, three topics")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　流行语里的新词　New words", 24)
a.para("Words for this week: 词元 (cíyuán, Token), 手搓 (shǒucuō, to make by hand, not by AI), 夯爆了 (hāngbào le, to blow up, to go viral). Ten buzzwords came out on Dec 1, and 词元登顶 — Token is number one.", 21.5)
a.glossline("Measure words still matter: 一个词元 (a token), 一句流行语 (a buzzword), 一部手机 (a phone).")
a.ex("A2", "Multiple choice", "B", "Token, the basic unit AI counts.",
     "「词元」是什么意思？ A. 一个词典 · B. Token，AI算字的基本单位 · C. 一个词语", size=20, gap=10)
a.ex("A2", "Sentence completion", "手搓", "shǒucuō — to make by hand, not by AI.",
     "不用AI模板，自己动手做，叫___。", instr="Fill in", size=20, gap=10)
a.ex("A2", "Multiple choice", "C", "A buzzword takes 句, not 股 or 座.",
     "哪个说法对？ A. 一股词元 · B. 一座流行语 · C. 一句流行语", size=20, gap=10)
a.ex("A2", "Sentence completion", "夯爆了", "hāngbào le — to blow up, to go viral.",
     "这部电影一上映就___了，到处都在说。", instr="Fill in", size=20, gap=10)
a.para("One more to practise: 「手搓」 is this year's new word — make it by hand, not with an AI template. The better AI gets, the more hand-made work is worth.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　流行语的句式　Patterns", 24)
b.para("Chinese buzzwords love a pattern: ××友好型 (friendly to ××) and 新大众×× (the new mass ××). The ×× is a slot — you can put many words in it. The pattern, not the word, is the new thing.", 21.5)
b.glossline("So 「中国购物开箱」 (China Haul) is a pattern too: overseas creators sharing videos of shopping in China.")
b.ex("B1", "Multiple choice", "A", "The ×× is a slot — many words fit.",
     "「××友好型」里的××是什么意思？ A. 可以换成很多词 · B. 一个固定的词 · C. 一个人名", size=20, gap=10)
b.ex("B1", "Sentence completion", "友好型", "Friendly to the elderly.",
     "对老年人友好的设计，叫老年___。", instr="Fill in", size=20, gap=10)
b.ex("B1", "Multiple choice", "B", "Overseas creators sharing China shopping hauls.",
     "「中国购物开箱」是什么？ A. 在中国买东西 · B. 海外博主分享在华购物开箱视频 · C. 一个购物网站", size=20, gap=10)
b.ex("B1", "Sentence completion", "一人公司", "One-person company, run with AI agents.",
     "一个人借助AI智能体闭环创业，叫___。", instr="Fill in", size=20, gap=10)
b.para("Two more words: 不烧心 (bù shāoxīn) and 大结果 (dà jiéguǒ). 不烧心 means food that sits easy and does not give you heartburn; 大结果 means calling small joys and small wins 'big results' — saying it backwards. Half of the buzzwords are about AI.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　十个词，一张快照　Snapshot", 24)
c.para("The ten buzzwords of 2026 are a snapshot of the year: five of the ten are about AI — 词元、手搓、××友好型、新大众××、一人公司。AI changed how people work, and the words changed with it.", 21.5)
c.glossline("Ask of every buzzword: who uses it, and where did it come from?")
c.ex("B2", "Multiple choice", "C", "Five of the ten are about AI.",
     "十个流行语里，有几个和AI直接相关？ A. 两个 · B. 三个 · C. 五个", size=20, gap=10)
c.ex("B2", "Sentence completion", "快照", "A snapshot of the year.",
     "十个词就是2026年中国社会的一张___。", instr="Fill in", size=20, gap=10)
c.ex("B2", "Multiple choice", "A", "Its absence sparked debate; lists are not unanimous.",
     "「画地为牢」落选了，说明什么？ A. 有人争论，榜单不是人人都同意 · B. 这个词没人用 · C. 这个词是错的", size=20, gap=10)
c.ex("B2", "Sentence completion", "中式DNA觉醒", "The tenth buzzword: the awakening of Chinese DNA.",
     "十大流行语的第十个是___。", instr="Fill in", size=20, gap=10)
c.para("Try it yourself: in this issue, which words will still be alive next year? 词元, or 手搓？", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「开园了，就是开幕式开了。」", "→ 「开园了，不等于开幕式开了。」", "A park opening is not a ceremony."),
    ("「预售破了1亿，就是票房1亿。」", "→ 「预售破了1亿，不等于票房1亿。」", "Advance sales are not the box office."),
    ("「报名人数347万，就是录取347万。」", "→ 「报名人数不是录取人数。」", "Applicants are not admissions."),
    ("「曲线拐头了，就是考研又热了。」", "→ 「拐头了，不等于又热了。」", "A turn is not a boom."),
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
wt = "「这不是一道菜，而是一整套知识和实践。」不是…而是…：先说不是什么，再说是什么。"
wcn = "Frame: 不是 … 而是 … — not X, but Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Sentence frame", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月16日，我想去看《复仇者联盟5》。12月19日，我哥哥要考考研，我给他加油。12月20日，我想去哈尔滨看冰雪大世界。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.6曾预告VOL.7刊登真实来信和最佳作文；截至12月7日，仍未收到，顺延至VOL.9。延期不是取消。Editor's note: no real letters by Dec 7. Deferred to VOL.9, not cancelled."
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
    ("「预售破亿」", "Presales broke ¥100 million.", "p. 1"),
    ("「去之前，先看公告」", "Before you go, check the notice.", "p. 2"),
    ("「三餐四季」", "Three meals a day, four seasons a year.", "p. 3"),
    ("「先看出发，再看过弯」", "Watch the start, then the turns.", "p. 4"),
    ("「先考这一轮」", "The written round comes first.", "p. 5"),
    ("「曲线第一次拐了头」", "The curve turned for the first time.", "p. 6"),
    ("「词元登顶」", "Token takes the top spot.", "p. 7"),
    ("「先看数字，再看说法」", "Check the numbers first, then the claims.", "p. 6"),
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
p.text(MX + 28, py + 44, "下期预告　Next week (VOL.9)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.9：冬至到了，跨年夜《沙丘3》来了，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
