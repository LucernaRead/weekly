# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　言葉のポイント", "Lucerna", "语言聚焦　三个级别，三个主题　3レベル、3つのテーマ")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　冬の言葉", 24)
a.para("今週の言葉：寒潮（háncháo、寒波）、降温（jiàngwēn、（気温が）下がる）、偏高（piāngāo、平年より高い）、偏低（piāndī、平年より低い）、略（lüè、やや、少し）。", 21.5)
a.glossline("量詞はやはり大事：一股冷空气（寒気の塊）、一场雪（雪）、一件厚外套（厚手のコート）。")
a.ex("A2", "完成句子", "股", "一股冷空气 — 寒気の塊。",
     "一___冷空气来了，气温降下来了。", instr="入れよう", size=20, gap=10)
a.ex("A2", "单选", "B", "寒潮は寒波のこと。",
     "「寒潮」是什么意思？ A. 天气很热 · B. 很冷的空气来了，气温一下子降下来 · C. 下雨", size=20, gap=10)
a.ex("A2", "完成句子", "偏低", "平年より1〜3℃低い。",
     "华北北部、东北气温___1到3℃。", instr="入れよう", size=20, gap=10)
a.ex("A2", "单选", "C", "雪は 场 を使い、 股 や 座 ではない。",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("もうひとつ練習しよう：「家里有暖气吗？」(家に暖房はついている？)冬が来たら、まず聞いて、それからコートを着よう。", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　時刻と日付", 24)
b.para("中国語では時間は大きい単位から小さい単位へ：年、月、日、曜日、時間帯、時刻。この号の例：「12月1日星期二」（12月1日火曜日）、「12月5日星期六」（12月5日土曜日）、「12月6日星期日」（12月6日日曜日）、「12月7日星期一」（12月7日月曜日）。大きい単位が先で、順序は乱さない。", 21.5)
b.glossline("こうして英語の «Saturday, Dec 5» は 12月5日星期六 になる。")
b.ex("B1", "单选", "A", "12月1日は火曜日 — 星期二。",
     "「12月1日」是星期几？ A. 星期二 · B. 星期一 · C. 星期六", size=20, gap=10)
b.ex("B1", "完成句子", "六", "《西游记之真假美猴王》は12月5日土曜日に公開。",
     "《西游记之真假美猴王》在12月5日星期___上映。", instr="入れよう", size=20, gap=10)
b.ex("B1", "单选", "A", "大きい単位から小さい単位へ：12月6日、日曜日。",
     "哪个顺序对？ A. 12月6日星期日 · B. 星期日12月6日 · C. 星期日 CBA 12月6日", size=20, gap=10)
b.ex("B1", "完成句子", "7", "大雪は12月7日。",
     "大雪在12月___日星期一。", instr="入れよう", size=20, gap=10)
b.para("あと2語： 凌晨 (língchén) は真夜中過ぎ、夜明け前の未明。傍晚 (bàngwǎn) は暗くなる直前の短い時間。", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　予報と事実", 24)
c.para("記事に主張（说法）が含まれるときは、3種類の文を分けよう：主張（说法）、データ（数据）、予報（预报）。6ページがその例：「降温4到6℃」は気象台の予報で、予想されたものであって、まだ数えられていない — 一方、2.1亿吨の石炭備蓄は報告されたデータで、すでに数えられたもので、推測ではない。", 21.5)
c.glossline("どの数字にも聞こう：誰の数字で、いつ測ったのか？")
c.ex("B2", "单选", "C", "気象台の予報。",
     "「12月3日到6日偏低1到3℃」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — 予報は予測で、まだ事実ではない。",
     "「26到28日要降温」是___，还没发生。", instr="入れよう", size=20, gap=10)
c.ex("B2", "单选", "B", "まずデータと出典、見出しは最後。",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — 測った数字で、主張ではない。",
     "读新闻的时候，先看___，再看说法。", instr="入れよう", size=20, gap=10)
c.para("自分でやってみよう：1ページのカレンダー欄で「12月1日」は日付 — データだ。広告の言葉は主張だ。見分けられるかな？", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去打疫苗」", "→ 「他开心地去打疫苗。」", "地 (de) は動作のしかたを示す。"),
    ("「雪下的很大」", "→ 「雪下得很大。」", "得 (de) は動詞＋程度をつなぐ：下得大。"),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "順序：数＋量詞＋名詞。"),
    ("「寒潮来了，天气更热了」", "→ 「寒潮来了，天气更冷了。」", "寒波は寒さをもたらすのであって、暖かさではない。文法だけでなく意味を見よう。"),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　まちがいクリニック", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「一边看预报，一边加衣服。」一边…一边… の構文は、2つのことを同時にする。"
wcn = "構文：一边 … 一边 … — Xをしながら、Yもする。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　文型", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月1日，我打印了四六级准考证。12月5日，我想去看《西游记之真假美猴王》。12月6日晚上，我要看辽宁对广东的比赛。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.5曾预告本期（VOL.6）刊登真实来信和最佳作文；截至11月23日截稿，仍未收到，继续征集，顺延至VOL.7。延期不是取消。編集部注：VOL.5ではVOL.6に本物の手紙を掲載すると予告したが、11月23日までに届かなかった。延期であって中止ではない — VOL.7へ持ち越し。"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　読者の広場", 23, "sans", True, OLIVE)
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
p.text(MX, fy + 24, "本周金句　今週の名文（本号の記事からそのまま）", 27, "sans", True, OLIVE)
quotes = [
    ("「冬天到底冷不冷」", "この冬は寒いのか、寒くないのか？", "p. 1"),
    ("「冷一阵、暖一阵」", "寒かったり、暖かかったり。", "p. 1"),
    ("「小到中雪为主」", "ほとんど弱い〜中程度の雪。", "p. 1"),
    ("「先打疫苗，再出门」", "まず予防接種、それから外出。", "p. 2"),
    ("「大圣回来了」", "孫悟空が戻ってきた。", "p. 3"),
    ("「辽宁打广东」", "遼寧は広東と対戦する。", "p. 4"),
    ("「总体偏暖」", "全体として平年より暖かい。", "p. 6"),
    ("「先看预报，再加衣服」", "まず予報を見てから、上着を着よう。", "p. 2"),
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
p.text(MX + 28, py + 44, "下期预告　来週（VOL.7）", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.7：大雪过了，四六级考完了，冬天怎么过？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
