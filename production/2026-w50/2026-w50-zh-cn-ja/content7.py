# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-ja/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　言葉のポイント", "Lucerna", "语言聚焦　三个级别，三个主题　3レベル、3つのテーマ")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　冬の言葉", 24)
a.para("今週の言葉：大雪 (dàxuě、大雪）、降温 (jiàngwēn、気温が下がる）、雨夹雪 (yǔjiāxuě、みぞれ、雨まじりの雪）、偏低 (piāndī、平年より低い）。", 21.5)
a.glossline("量詞はやはり大事：一场雪（降雪）、一股冷空气（寒気の塊）、一件厚外套（厚いコート）。")
a.ex("A2", "完成句子", "股", "一股冷空气 — 寒気の塊。",
     "一___冷空气来了，气温降下来了。", instr="入れよう", size=20, gap=10)
a.ex("A2", "单选", "A", "厚いコート — 一件厚外套、今週の量詞の一つ。",
     "冬天出门，要穿什么？ A. 一件厚外套 · B. 一场雪 · C. 一股冷空气", size=20, gap=10)
a.ex("A2", "完成句子", "雨夹雪", "yǔjiāxuě — みぞれ。北では雨が雪やみぞれに変わる。",
     "北方雨转雪或者___。", instr="入れよう", size=20, gap=10)
a.ex("A2", "单选", "C", "雪は 场 を使い、 股 や 座 ではない。",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("もうひとつ練習しよう：「家里有暖气吗？」(家に暖房はついている？)冬が来たら、まず聞いて、それからコートを着よう。", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　時刻と日付", 24)
b.para("中国語では時間は大→小の順：年、月、日、曜日、午前・午後、時。今号の例：「12月7日星期一」（月曜12月7日）、「12月9日星期三」（水曜12月9日）、「12月10日星期四」（木曜12月10日）、「12月12日星期六」（土曜12月12日）。いちばん大きな単位が先で、順番は乱れない。", 21.5)
b.glossline("英語の «Saturday, Dec 12» は 12月12日星期六 になる。")
b.ex("B1", "单选", "A", "12月12日は土曜日 — 星期六。",
     "「12月12日」是星期几？ A. 星期六 · B. 星期五 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "3", "CET-6は15:00〜17:25。",
     "四级上午9点到11点20分，六级下午___点到5点25分。", instr="入れよう", size=20, gap=10)
b.ex("B1", "单选", "A", "大→小の順：12月12日、土曜日。",
     "哪个顺序对？ A. 12月12日星期六 · B. 星期六12月12日 · C. 星期六四六级12月12日", size=20, gap=10)
b.ex("B1", "完成句子", "10", "ノーベル賞は12月10日に授与される。",
     "诺贝尔奖在12月___日星期四颁奖。", instr="入れよう", size=20, gap=10)
b.para("あと二つの言葉：上午 (shàngwǔ) は午前、正午より前。下午 (xiàwǔ) は午後。晚上 (wǎnshang) は夜。12月12日：上午考试，下午考试，晚上看电影。", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　予報と事実", 24)
c.para("話に主張（说法）が入るとき、三種類の文を分けよう：主張（说法）、データ（数据）、予報（预报）。例は第6ページ：「12月5日之后要降温」は気象台の予報 — 予想されるもので、まだ数えられていない。一方、インフルエンザの65.0%という割合は報告されたデータで、すでに数えられたもの、推測ではない。", 21.5)
c.glossline("どの数字にも聞こう：誰の数字で、いつ測ったのか？")
c.ex("B2", "单选", "C", "気象台の予報。",
     "「12月5日之后要降温」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — 予報。予想されるが、まだ確実ではない。",
     "「12月9日左右开放下载」是___，还没发生。", instr="入れよう", size=20, gap=10)
c.ex("B2", "单选", "B", "まずデータと出典、見出しは最後。",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数字", "shùzì — 数字。まず数字を見て、それから主張を見る。",
     "读新闻的时候，先看___，再看说法。", instr="入れよう", size=20, gap=10)
c.para("自分でやってみよう：第1ページのカレンダー欄の「12月7日」は日付 — データだ。広告の言葉は主張だ。区別できるかな？", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「我报名了考研，录取了。」", "→ 「我报名了考研，还没录取。」", "报名（申し込むこと）は 录取（合格すること）ではない。"),
    ("「雪场开板了，就是全开了。」", "→ 「开板了，不等于全开了。」", "开板（シーズン開き）は 全开（全面オープン）ではない。"),
    ("「《偷偷藏不住》定档了，就是上映了。」", "→ 「定档了，不等于上映了。」", "定档（公開日決定）は 上映（公開）ではない。"),
    ("「他高兴的去考试」", "→ 「他高兴地去考试。」", "地 (de) は動作のしかたを示す。"),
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
wt = "「先打准考证，再去考试。」先…再… の型は、まず一つ、次にもう一つ。"
wcn = "型：先 … 再 … — まずX、次にY。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　文型", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月7日是大雪，我想吃涮羊肉。12月12日，我要考四级。考完试，我想去看《偷偷藏不住》。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.6曾预告本期（VOL.7）刊登真实来信和最佳作文；截至11月30日截稿，仍未收到，继续征集，顺延至VOL.8。延期不是取消。編集部注：VOL.6ではVOL.7に本物の手紙を載せると約束しましたが、11月30日までに届きませんでした。延期であり、中止ではありません — VOL.8に繰り越しです。"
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
    ("「大雪到了，采冰开始了」", "大雪が来て、氷採りが始まる。", "p. 1"),
    ("「先暖后冷」", "まず暖かく、それから寒く。", "p. 6"),
    ("「得过一次，还会再得」", "一度かかっても、またかかる。", "p. 2"),
    ("「大圣回来了」", "孫悟空が戻ってきた。", "p. 3"),
    ("「一周三赛」", "一週間に三試合。", "p. 4"),
    ("「一天三件事」", "一日に三つのこと。", "p. 5"),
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
p.text(MX + 28, py + 44, "下期预告　来週 (VOL.8)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
