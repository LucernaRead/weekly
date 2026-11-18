# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-ja/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　言葉のポイント", "Lucerna", "语言聚焦　三个级别，三个主题　3レベル、3つのテーマ")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冠军与供暖　優勝と暖房", 24)
a.para("今週の言葉：冠军 (guànjūn、優勝者)、亚军 (yàjūn、準優勝者)、供暖 (gōngnuǎn、セントラルヒーティング)、暖气 (nuǎnqì、暖房、ラジエーター)、寒潮 (háncháo、寒波)、保暖 (bǎonuǎn、暖かくすること)。", 21.5)
a.glossline("量詞はやっぱり大事：一座奖杯（トロフィー）、一股冷空气（寒気のかたまり）、一件厚外套（厚いコート）。")
a.ex("A2", "完成句子", "座", "奖杯には量詞 座 zuò がつく。",
     "BLG捧起了___奖杯。", instr="入れよう", size=20, gap=10)
a.ex("A2", "单选", "A", "冠军は優勝者、勝者という意味。",
     "「冠军」是什么意思？ A. 比赛里第一名 · B. 比赛里第二名 · C. 练习赛", size=20, gap=10)
a.ex("A2", "完成句子", "冠军", "guànjūn — 優勝者。BLGは11月15日に優勝した。",
     "11月15日，BLG拿了___。", instr="入れよう", size=20, gap=10)
a.ex("A2", "单选", "A", "厚いコートには 件 がつく。座 でも 股 でもない。",
     "哪个说法对？ A. 一件厚外套 · B. 一座厚外套 · C. 一股厚外套", size=20, gap=10)
a.para("もうひとつ練習しよう：「家里有暖气吗？」(家に暖房はついている？)冬が来たら、まず聞いて、それからコートを着よう。", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　時刻と日付", 24)
b.para("中国語では時間を大きいものから小さいものへ言う：年、月、日、曜日、時間帯、時。この号の例：「11月27日星期五」(11月27日金曜日)、「11月28日星期六」(11月28日土曜日)、「11月29日星期日」(11月29日日曜日)。いちばん大きい単位が先で、順番はくずれない。", 21.5)
b.glossline("だから英語の«Friday, Nov 27»は11月27日星期五になる。")
b.ex("B1", "单选", "A", "11月27日は金曜日 — 星期五。",
     "「11月27日」是星期几？ A. 星期五 · B. 星期六 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "五", "ブラックフライデーは11月27日金曜日。",
     "黑五在11月27日星期___。", instr="入れよう", size=20, gap=10)
b.ex("B1", "单选", "A", "大きい順：11月27日、金曜日。",
     "哪个顺序对？ A. 11月27日星期五 · B. 星期五11月27日 · C. 星期五黑五11月27日", size=20, gap=10)
b.ex("B1", "完成句子", "29", "オペラ週間は11月29日に閉幕する。",
     "粤剧周闭幕在11月___日。", instr="入れよう", size=20, gap=10)
b.para("あと2語： 凌晨 (língchén) は真夜中過ぎ、夜明け前の未明。傍晚 (bàngwǎn) は暗くなる直前の短い時間。", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　读新闻　ニュースを読む", 24)
c.para("記事に主張（说法）が入っていたら、3種類の文を分けよう：主張（说法）、データ（数据）、予報（预报）。6ページが例：「降温6到10℃」は気象台の予報で、予想されたもので、まだ数えられていない。一方、2.1亿吨の石炭在庫は報じられたデータで、もう数えられたもの、推測ではない。", 21.5)
c.glossline("どの数字にも聞こう：誰の数字で、いつ測ったのか？")
c.ex("B2", "单选", "B", "「降温6到10℃」は気象台の予報。",
     "「降温6到10℃」在第6版里是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — 測った数字で、主張ではない。",
     "读新闻的时候，先看___，再看说法。", instr="入れよう", size=20, gap=10)
c.ex("B2", "单选", "B", "まずデータと出典、見出しは最後。",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — 予報は予測で、まだ事実ではない。",
     "「两股冷空气要来了」是___，还没发生。", instr="入れよう", size=20, gap=10)
c.para("自分でやってみよう：1ページのカレンダーの枠で、「11月27日」は日付、つまりデータ。広告の言葉は主張。見分けられるかな？", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去开暖气」", "→ 「他开心地去开暖气。」", "地 (de) は動作のしかたを示す。"),
    ("「暖气来的很快」", "→ 「暖气来得很快。」", "得 (de) は動詞＋程度をつなぐ： 来得快。"),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "順序：数＋量詞＋名詞。"),
    ("「黑五在星期五11月27日」", "→ 「黑五在11月27日，星期五。」", "時間は大きい→小さい順：曜日が最後。"),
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
wt = "「先看预报，再加衣服。」先…再…の型は動作の順番を示す。"
wcn = "型： 先 … 再 … — まずX、それからY。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　文型", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。11月15日凌晨3点，我早起看了S16总决赛，BLG 3比1赢了GEN，真好看！11月27日黑五，我想买一件厚外套。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.4曾预告本期刊登真实来信和最佳作文；截至11月16日截稿，仍未收到，继续征集。延期不是取消。編集部より：VOL.4ではVOL.5に本物の手紙を載せると約束しましたが、11月16日までに届きませんでした。延期であって、中止ではありません。"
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
              "写真：Mx. Granger — CC0（Wikimedia Commons）")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　今週の名文（本号の記事からそのまま）", 27, "sans", True, OLIVE)
quotes = [
    ("「BLG是冠军」", "優勝者はBLG。", "p. 4"),
    ("「供暖来了」", "暖房がついた。", "p. 2"),
    ("「粤剧唱了二十四天」", "オペラは二十四日間歌われた。", "p. 3"),
    ("「让一追三」", "1敗のあと3連勝。", "p. 1"),
    ("「黑五买进口货」", "ブラックフライデーは輸入品の買い時。", "p. 5"),
    ("「先看数据，再看广告」", "まずデータ、広告はあと。", "p. 6"),
    ("「先打开看一看，再确认收货」", "まず開けて確かめて、それから受け取り確認。", "p. 5"),
    ("「冬天怎么过」", "冬の過ごし方。", "p. 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 120
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 120 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　来週（VOL.6）", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.6：冬天更冷了，雪下得大不大？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
