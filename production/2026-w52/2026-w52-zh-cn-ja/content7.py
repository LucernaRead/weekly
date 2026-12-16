# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-ja/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　ことば", "Lucerna", "语言聚焦　三个级别，三个主题　3つのレベル、3つのテーマ")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬至的量词　量詞", 24)
a.para(mark_reader("冬のことばには量詞が要ります：") + LAYER_CORE + "一盘饺子" + mark_reader("（餃子一皿）、") + LAYER_CORE + "一碗汤圆" + mark_reader("（湯圓一碗）、") + LAYER_CORE + "一个平安果" + mark_reader("（平安果一つ）、") + LAYER_CORE + "一张门票" + mark_reader("（チケット一枚）。量詞で形が分かります。"), 21.5)
a.glossline(mark_reader("言ってみましょう：") + LAYER_CORE + "冬至吃一盘饺子，平安夜送一个平安果。")
a.ex("A2", "单选", "B", "餃子一皿です。", "哪个说法对？ A. 一碗饺子皮 · B. 一盘饺子 · C. 一张饺子", size=20, gap=10)
a.ex("A2", "完成句子", "碗", "湯圓一碗です。", "冬至吃一___汤圆。", instr="穴埋め", size=20, gap=10)
a.ex("A2", "单选", "C", mark_reader("チケットには") + LAYER_CORE + "张" + LAYER_READER + "を使います。", "哪个说法对？ A. 一个门票 · B. 一盘门票 · C. 一张门票", size=20, gap=10)
a.ex("A2", "完成句子", "平安果", "クリスマス・イブに平安果を贈ります。", "平安夜送一个___。", instr="穴埋め", size=20, gap=10)
a.para(mark_reader("もう一つ：") + LAYER_CORE + "数九" + mark_reader("の") + LAYER_CORE + "“九”" + mark_reader("は9日間。81日後、春はもうすぐです。"), 21.5)
a.para(mark_reader("練習：") + LAYER_CORE + "一盘饺子、一碗汤圆、一个平安果、一张门票。" + mark_reader("声に出して読み、文を作りましょう：") + LAYER_CORE + "我买了一张门票。", 21.5)
a.para(mark_reader("冬の食べ物：") + LAYER_CORE + "饺子" + mark_reader(" jiǎozi、") + LAYER_CORE + "汤圆" + mark_reader(" tāngyuán、") + LAYER_CORE + "羊肉汤" + mark_reader(" yángròu tāng。どれを先に食べたいですか。文を一つ書きましょう：") + LAYER_CORE + "我想吃……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　越…越…　すればするほど", 24)
b.para(mark_reader("「") + LAYER_CORE + "越…越…" + mark_reader("」は「〜すればするほど」の意味です：") + LAYER_CORE + "白天一点一点变长，天气越来越暖和。" + mark_reader(" ") + LAYER_CORE + "AI越方便，亲手做越显认真。" + mark_reader("「") + LAYER_CORE + "越" + mark_reader("」が二つ、変化は一つです。"), 21.5)
b.glossline(mark_reader("さらに：") + LAYER_CORE + "××友好型" + mark_reader("（〜にやさしい）— ") + LAYER_CORE + "老年友好型，儿童友好型。")
b.ex("B1", "单选", "A", "AIが便利なほど、手作りが目立ちます。", "“AI越方便，亲手做越显认真”是什么意思？ A. AI越方便，手搓越显认真 · B. AI不方便 · C. 亲手做不认真", size=20, gap=10)
b.ex("B1", "完成句子", "越", "ますます暖かくなります。", "过了冬至，天气___来越暖和。", instr="穴埋め", size=20, gap=10)
b.ex("B1", "单选", "B", "高齢者にやさしいです。", "“老年友好型”是什么意思？ A. 老年人喜欢型 · B. 对老年人友好的 · C. 老年人的朋友", size=20, gap=10)
b.ex("B1", "完成句子", "友好型", "子どもにやさしいです。", "对儿童友好的设计，叫儿童___。", instr="穴埋め", size=20, gap=10)
b.para(mark_reader("やってみましょう：") + LAYER_CORE + "雪越大，冰城越好看。票越难买，越要早买。", 21.5)
b.para(mark_reader("さらに練習：") + LAYER_CORE + "天气越冷，冰城越好看。朋友越多，跨年夜越热闹。" + mark_reader("あなたの1週間について「") + LAYER_CORE + "越…越…" + mark_reader("」で文を二つ作りましょう。"), 21.5)
b.para(mark_reader("天気で言いましょう：") + LAYER_CORE + "天气越冷，我越想喝热汤。朋友越多，饺子包得越快。" + mark_reader("今度はあなたです。冬至について文を一つ作りましょう。"), 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　手搓与大结果　スナップショット", 24)
c.para(mark_reader("流行語二つが今年を語ります：") + LAYER_CORE + "手搓" + mark_reader("（手作り）と") + LAYER_CORE + "大结果" + mark_reader("（小さな成果を大きく呼ぶ）。AIを使うほど、手作りと小さな成果が大切になります。") + LAYER_CORE + "流行语是这一年的一张快照" + mark_reader("（今年のスナップショット）。"), 21.5)
c.glossline("流行語ごとに聞きましょう：誰が使い、どこから来たのでしょう。")
c.ex("B2", "单选", "C", "手作りで、AIワンクリックではありません。", "“手搓”强调什么？ A. 速度快 · B. 价格低 · C. 亲手打磨", size=20, gap=10)
c.ex("B2", "完成句子", "大结果", "小さな成果を大きく呼びます。", "把小收获也叫___。", instr="穴埋め", size=20, gap=10)
c.ex("B2", "单选", "A", "一人がAIと働きます。", "“一人公司”是什么？ A. 一个人借助AI做事 · B. 一家大公司 · C. 一个人的办公室", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "今年のスナップショットです。", "第7版说：流行语是这一年的一张___。", instr="穴埋め", size=20, gap=10)
c.para(mark_reader("自分でやってみましょう：") + LAYER_CORE + "你今年的大结果是什么？用中文写一句。", 21.5)
c.para(mark_reader("もう一語：") + LAYER_CORE + "夯爆了" + mark_reader("（hāngbào le）— 大ヒットする、話題になる。") + LAYER_CORE + "这部电影夯爆了，到处都在说。" + mark_reader("友達同士で使い、正式な文章では避けましょう。"), 21.5)
c.para(mark_reader("考えましょう：来年も残る流行語はどれでしょう — ") + LAYER_CORE + "手搓" + mark_reader("、") + LAYER_CORE + "大结果" + mark_reader("、それとも") + LAYER_CORE + "一人公司" + mark_reader("？理由と一緒に中国語で書きましょう：") + LAYER_CORE + "因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「冬至是12月21日。」", "→ 「今年冬至是12月22日星期二。」", "今年の中国では冬至は12月22日です。"),
    ("「圣诞节放假。」", "→ 「大陆圣诞节不是法定假日。」", "大陸ではクリスマスは祝日ではありません。"),
    ("「冰雪大世界12月24日开园。」", "→ 「12月16日10时开园，24日起票价328元。」", "12月16日開園、12月24日から328元です。"),
    ("「练习预算就是真实价格。」", "→ 「练习数据不是真实价格。」", "練習データは実際の価格ではありません。"),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(mark_reader(r[2]), "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, seg_title("易错诊所　間違いクリニック"), 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, mark_reader(en), 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「AI越方便，亲手做越显认真。」越…越…：一个变，另一个也跟着变。"
wcn = "句型：" + LAYER_CORE + "越 … 越 …" + LAYER_READER + " — 〜すればするほど…。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(mark_reader(wcn), "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("本周句式　今週の句型"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小梅。12月22日冬至，我和妈妈包饺子。12月24日平安夜，我给朋友送一个平安果。12月27日，我想去滑雪。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月14日，仍未收到，顺延至VOL.10。延期不是取消（TO-FILL-9，到期2026-12-28）。" + LAYER_READER + "編集部注：12月14日までに本物の手紙は届いていません。VOL.10へ延期し、中止ではありません。"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, seg_title("读者园地　読者のコーナー"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 126)
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写中文，先从一笔一画开始。", "写真：Mx. Granger — CC0（Wikimedia Commons）")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, seg_title("本周金句　今週のフレーズ（本号の記事から一字一句そのまま）"), 27, "sans", True, OLIVE)
quotes = [
    ("「赶在圣诞周迎客」", "クリスマスの週に客を迎えます。", "1ページ"),
    ("「北饺子，南汤圆」", "北は餃子、南は湯圓。", "2ページ"),
    ("「国产片唱主角」", "中国映画が主役です。", "3ページ"),
    ("「滑雪季正热」", "スキーシーズン真っ盛りです。", "4ページ"),
    ("「手搓也是一种认真」", "手作りもまた、丁寧さの一つです。", "5ページ"),
    ("「先算账，再出发」", "まず計算して、それから出発しましょう。", "6ページ"),
    ("「81天以后，春天就不远了」", "81日後、春はもうすぐです。", "1ページ"),
    ("「先看数字，再看说法」", "まず数字を見て、それから言い分を見ましょう。", "6ページ"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, mark_reader(en + "（" + pg + "）"), 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("下期预告　来週（VOL.10）"), 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.10：跨年夜12月31日《沙丘3》来了，元旦放假3天，1月5日冰雪节开幕，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
