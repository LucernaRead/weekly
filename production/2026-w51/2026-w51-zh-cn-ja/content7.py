# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　ことば", "Lucerna", "语言聚焦　三个级别，三个主题　3つのレベル、3つのテーマ")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　流行语里的新词　新しい言葉", 24)
a.para("今週の言葉：词元（cíyuán、トークン）、手搓（shǒucuō、手作り、AIを使わずに作ること）、夯爆了（hāngbào le、爆発的に広まる）。流行語トップ10は12月1日に発表され、词元が1位になりました。", 21.5)
a.glossline("量詞も大切です：一个词元（1トークン）、一句流行语（1つの流行語）、一部手机（1台のスマホ）。")
a.ex("A2", "单选", "B", "トークン、AIが数える基本単位。",
     "「词元」是什么意思？ A. 一个词典 · B. Token，AI算字的基本单位 · C. 一个词语", size=20, gap=10)
a.ex("A2", "完成句子", "手搓", "shǒucuō — 手作り、AIを使わないこと。",
     "不用AI模板，自己动手做，叫___。", instr="空欄に入れる", size=20, gap=10)
a.ex("A2", "单选", "C", "流行語には句を使い、股や座は使わない。",
     "哪个说法对？ A. 一股词元 · B. 一座流行语 · C. 一句流行语", size=20, gap=10)
a.ex("A2", "完成句子", "夯爆了", "hāngbào le — 爆発的に広まること。",
     "这部电影一上映就___了，到处都在说。", instr="空欄に入れる", size=20, gap=10)
a.para("もうひとつ練習しましょう：「手搓」は今年の新しい言葉です。AIのテンプレートを使わず、自分の手で作ること。AIがすごくなるほど、手搓の価値が上がります。", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　流行语的句式　パターン", 24)
b.para("中国の流行語はパターンが大好きです：××友好型（××にやさしい）と新大众××（新しい大衆の××）。××は空欄で、いろいろな言葉が入ります。新しいのは言葉ではなく、パターンです。", 21.5)
b.glossline("だから「中国购物开箱」（チャイナ・ホール）もパターンのひとつです。海外のクリエイターが中国での買い物を動画で紹介すること。")
b.ex("B1", "单选", "A", "××は空欄で、いろいろな言葉が入る。",
     "「××友好型」里的××是什么意思？ A. 可以换成很多词 · B. 一个固定的词 · C. 一个人名", size=20, gap=10)
b.ex("B1", "完成句子", "友好型", "お年寄りにやさしいこと。",
     "对老年人友好的设计，叫老年___。", instr="空欄に入れる", size=20, gap=10)
b.ex("B1", "单选", "B", "海外のクリエイターが中国での買い物を紹介すること。",
     "「中国购物开箱」是什么？ A. 在中国买东西 · B. 海外博主分享在华购物开箱视频 · C. 一个购物网站", size=20, gap=10)
b.ex("B1", "完成句子", "一人公司", "AIエージェントと運営する一人会社。",
     "一个人借助AI智能体闭环创业，叫___。", instr="空欄に入れる", size=20, gap=10)
b.para("あと2つの言葉：不烧心（bù shāoxīn）と大结果（dà jiéguǒ）。不烧心は食べても胃がもたれないこと。大结果は小さな喜びや小さな成果も「大结果」と呼ぶ、逆さまの言い方です。流行語の半分はAIに関係しています。", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　十个词，一张快照　スナップ", 24)
c.para("2026年の流行語トップ10は、まさにその年のスナップショットです。10のうち5つはAIに関係しています——词元、手搓、××友好型、新大众××、一人公司。AIが人々の働き方を変え、言葉も変わりました。", 21.5)
c.glossline("すべての流行語に問いかけましょう。誰が使うのか、どこから来たのか？")
c.ex("B2", "单选", "C", "10のうち5つがAIに関係している。",
     "十个流行语里，有几个和AI直接相关？ A. 两个 · B. 三个 · C. 五个", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "その年のスナップショット。",
     "十个词就是2026年中国社会的一张___。", instr="空欄に入れる", size=20, gap=10)
c.ex("B2", "单选", "A", "落選が議論を呼び、榜单は全員一致ではない。",
     "「画地为牢」落选了，说明什么？ A. 有人争论，榜单不是人人都同意 · B. 这个词没人用 · C. 这个词是错的", size=20, gap=10)
c.ex("B2", "完成句子", "中式DNA觉醒", "10番目の流行語：中国DNAの目覚め。",
     "十大流行语的第十个是___。", instr="空欄に入れる", size=20, gap=10)
c.para("自分で考えてみましょう。この号の言葉のうち、来年も生き残るのはどれでしょう。词元、それとも手搓？", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「开园了，就是开幕式开了。」", "→ 「开园了，不等于开幕式开了。」", "公園の開園と開幕式は別物です。"),
    ("「预售破了1亿，就是票房1亿。」", "→ 「预售破了1亿，不等于票房1亿。」", "前売りと興行収入は別物です。"),
    ("「报名人数347万，就是录取347万。」", "→ 「报名人数不是录取人数。」", "志願者数と入学者数は別物です。"),
    ("「曲线拐头了，就是考研又热了。」", "→ 「拐头了，不等于又热了。」", "曲がったからといって、ブームが戻ったわけではありません。"),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, seg_title("易错诊所　まちがいクリニック"), 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, seg_prose(wrong), 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, seg_prose(right), 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, seg_title(en), 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「这不是一道菜，而是一整套知识和实践。」不是…而是…：先说不是什么，再说是什么。"
wcn = "文型：不是…而是…——Xではなく、Yである。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("本周句式　今週の文型"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, seg_prose(wt), 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, seg_title(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月16日，我想去看《复仇者联盟5》。12月19日，我哥哥要考考研，我给他加油。12月20日，我想去哈尔滨看冰雪大世界。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.6曾预告VOL.7刊登真实来信和最佳作文；截至12月7日，仍未收到，顺延至VOL.9。延期不是取消。編集部注：12月7日までに本物の手紙は届きませんでした。VOL.9に持ち越します。取りやめではありません。"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, seg_title("读者园地　読者の広場"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, seg_prose(lt), 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, seg_title(lcn), 20, "sans", False, GREY, CW - 44, 1.42)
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
p.text(MX, fy + 24, seg_title("本周金句　今週の金の文（この号の記事から、そのまま）"), 27, "sans", True, OLIVE)
quotes = [
    ("「预售破亿」", "前売りが1億元を突破した。", "(1ページ)"),
    ("「去之前，先看公告」", "行く前に、公告を確認しよう。", "(2ページ)"),
    ("「三餐四季」", "1日3食、1年4季。", "(3ページ)"),
    ("「先看出发，再看过弯」", "スタートを見て、次にカーブを見る。", "(4ページ)"),
    ("「先考这一轮」", "筆記試験が先に来る。", "(5ページ)"),
    ("「曲线第一次拐了头」", "曲線が初めて曲がった。", "(6ページ)"),
    ("「词元登顶」", "トークンが1位を取った。", "(7ページ)"),
    ("「先看数字，再看说法」", "まず数字を確認し、それから主張を見る。", "(6ページ)"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, seg_prose(q), 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, seg_title(en + " (" + pg + ")"), 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("下期预告　来週（VOL.9）"), 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, seg_prose("下期是VOL.9：冬至到了，跨年夜《沙丘3》来了，还有你们的来信和第8版最佳作文。下周见！"), 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
