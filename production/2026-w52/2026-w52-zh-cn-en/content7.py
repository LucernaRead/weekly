# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-en/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Language focus", "Lucerna", "语言聚焦　三个级别，三个主题　Three levels, three topics")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬至的量词　Measure words", 24)
a.para("Winter words need measure words: 一盘饺子 (a plate of dumplings), 一碗汤圆 (a bowl of tangyuan), 一个平安果 (a peace apple), 一张门票 (a ticket). The measure word tells you the shape.", 21.5)
a.glossline("Say it: 冬至吃一盘饺子，平安夜送一个平安果。")
a.ex("A2", "单选", "B", "A plate of dumplings.", "哪个说法对？ A. 一碗饺子皮 · B. 一盘饺子 · C. 一张饺子", size=20, gap=10)
a.ex("A2", "完成句子", "碗", "A bowl of tangyuan.", "冬至吃一___汤圆。", instr="Fill in", size=20, gap=10)
a.ex("A2", "单选", "C", "A ticket takes 张.", "哪个说法对？ A. 一个门票 · B. 一盘门票 · C. 一张门票", size=20, gap=10)
a.ex("A2", "完成句子", "平安果", "A peace apple on Christmas Eve.", "平安夜送一个___。", instr="Fill in", size=20, gap=10)
a.para("One more: 数九的“九”是九天。81天以后，春天就不远了。", 21.5)
a.para("Practice: 一盘饺子、一碗汤圆、一个平安果、一张门票。 Say each one out loud, then make a sentence: 我买了一张门票。", 21.5)
a.para("Winter food words: 饺子 jiǎozi, 汤圆 tāngyuán, 羊肉汤 yángròu tāng. Which one do you want to try first? Write one sentence: 我想吃……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　越…越…　More and more", 24)
b.para("The pattern 越…越… means the more, the more: 白天一点一点变长，天气越来越暖和。 AI越方便，亲手做越显认真。 Two 越， one change.", 21.5)
b.glossline("Also: ××友好型 (friendly to xx) — 老年友好型，儿童友好型。")
b.ex("B1", "单选", "A", "The more convenient AI is, the more hand-made things stand out.", "“AI越方便，亲手做越显认真”是什么意思？ A. AI越方便，手搓越显认真 · B. AI不方便 · C. 亲手做不认真", size=20, gap=10)
b.ex("B1", "完成句子", "越", "More and more warm.", "过了冬至，天气___来越暖和。", instr="Fill in", size=20, gap=10)
b.ex("B1", "单选", "B", "Friendly to the elderly.", "“老年友好型”是什么意思？ A. 老年人喜欢型 · B. 对老年人友好的 · C. 老年人的朋友", size=20, gap=10)
b.ex("B1", "完成句子", "友好型", "Friendly to children.", "对儿童友好的设计，叫儿童___。", instr="Fill in", size=20, gap=10)
b.para("Try it: 雪越大，冰城越好看。票越难买，越要早买。", 21.5)
b.para("More practice: 天气越冷，冰城越好看。朋友越多，跨年夜越热闹。 Make two sentences with 越…越… about your week.", 21.5)
b.para("Say it about the weather: 天气越冷，我越想喝热汤。朋友越多，饺子包得越快。 Your turn: make one sentence about Dongzhi.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　手搓与大结果　Snapshot", 24)
c.para("Two buzzwords tell the year: 手搓 (made by hand) and 大结果 (a small win called big). People use AI more, and value hand-made work and small wins more. 流行语是这一年的一张快照 (a snapshot of the year)。", 21.5)
c.glossline("Ask of every buzzword: who uses it, and where did it come from?")
c.ex("B2", "单选", "C", "Hand-made, not AI one-click.", "“手搓”强调什么？ A. 速度快 · B. 价格低 · C. 亲手打磨", size=20, gap=10)
c.ex("B2", "完成句子", "大结果", "A small win called big.", "把小收获也叫___。", instr="Fill in", size=20, gap=10)
c.ex("B2", "单选", "A", "One person working with AI.", "“一人公司”是什么？ A. 一个人借助AI做事 · B. 一家大公司 · C. 一个人的办公室", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "A snapshot of the year.", "第7版说：流行语是这一年的一张___。", instr="Fill in", size=20, gap=10)
c.para("Try it yourself: 你今年的大结果是什么？用中文写一句。", 21.5)
c.para("One more word: 夯爆了 (hāngbào le) — to blow up, to go viral. 这部电影夯爆了，到处都在说。 Use it with friends, not in formal writing.", 21.5)
c.para("Think: which buzzword will still be alive next year — 手搓， 大结果， or 一人公司？ Write your answer in Chinese, with a reason: 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「冬至是12月21日。」", "→ 「今年冬至是12月22日星期二。」", "In China this year, Dongzhi is Dec 22."),
    ("「圣诞节放假。」", "→ 「大陆圣诞节不是法定假日。」", "Christmas is not a public holiday on the mainland."),
    ("「冰雪大世界12月24日开园。」", "→ 「12月16日10时开园，24日起票价328元。」", "It opened Dec 16; 328 yuan from Dec 24."),
    ("「练习预算就是真实价格。」", "→ 「练习数据不是真实价格。」", "Practice data are not real prices."),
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
wt = "「AI越方便，亲手做越显认真。」越…越…：一个变，另一个也跟着变。"
wcn = "Frame: 越 … 越 … — the more …, the more …."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Sentence frame", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小梅。12月22日冬至，我和妈妈包饺子。12月24日平安夜，我给朋友送一个平安果。12月27日，我想去滑雪。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月14日，仍未收到，顺延至VOL.10。延期不是取消（TO-FILL-9，到期2026-12-28）。 Editor's note: no real letters by Dec 14. Deferred to VOL.10, not cancelled."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Readers' corner", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 126)
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写中文，先从一笔一画开始。", "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Phrases of the week (verbatim, from this issue's own articles)", 27, "sans", True, OLIVE)
quotes = [
    ("「赶在圣诞周迎客」", "Welcoming visitors in Christmas week.", "p. 1"),
    ("「北饺子，南汤圆」", "Dumplings in the north, tangyuan in the south.", "p. 2"),
    ("「国产片唱主角」", "Chinese films take the lead.", "p. 3"),
    ("「滑雪季正热」", "The ski season is in full swing.", "p. 4"),
    ("「手搓也是一种认真」", "Hand-made is also a kind of care.", "p. 5"),
    ("「先算账，再出发」", "Do the sums first, then set out.", "p. 6"),
    ("「81天以后，春天就不远了」", "After 81 days, spring is near.", "p. 1"),
    ("「先看数字，再看说法」", "Check the numbers first, then the claims.", "p. 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　Next week (VOL.10)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.10：跨年夜12月31日《沙丘3》来了，元旦放假3天，1月5日冰雪节开幕，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
