# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-ja/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　ことば", "Lucerna", "语言聚焦　三个级别，三个主题　3つのレベル、3つのテーマ")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　本周的量词　量詞", 24)
a.para(mark_reader("今週は量詞が必要です：") + LAYER_CORE + "一场球赛" + mark_reader("（試合1つ）、") + LAYER_CORE + "一届冰雪节" + mark_reader("（氷雪節1回）、") + LAYER_CORE + "一份年货" + mark_reader("（年越し用品1セット）、") + LAYER_CORE + "一碗腊八粥" + mark_reader("（臘八粥1杯）。"), 21.5)
a.glossline("言ってみましょう：" + LAYER_CORE + "我看了一场球赛，买了一份年货。")
a.ex("A2", "单选", "B", mark_reader("試合には") + LAYER_CORE + "场" + mark_reader("を使います。"), "哪个说法对？ A. 一座球赛 · B. 一场球赛 · C. 一碗球赛", size=20, gap=10)
a.ex("A2", "完成句子", "届", mark_reader("まつりの回数には") + LAYER_CORE + "届" + mark_reader("を使います。"), "今年是第43___冰雪节。", instr="空欄を埋めましょう", size=20, gap=10)
a.ex("A2", "单选", "C", mark_reader("お粥1杯には") + LAYER_CORE + "碗" + mark_reader("を使います。"), "哪个说法对？ A. 一场腊八粥 · B. 一届腊八粥 · C. 一碗腊八粥", size=20, gap=10)
a.ex("A2", "完成句子", "年货", "年越し用品。", "过年以前，我买了一份___。", instr="空欄を埋めましょう", size=20, gap=10)
a.para(mark_reader("もう一つ：") + LAYER_CORE + "一张车票，一班火车。回家还是留下来，先买票。", 21.5)
a.para(mark_reader("練習：") + LAYER_CORE + "一场球赛、一届冰雪节、一份年货、一碗腊八粥。" + mark_reader("声に出して読み、文を作りましょう：") + LAYER_CORE + "我买了一份年货。", 21.5)
a.para(mark_reader("今週のことば：") + LAYER_CORE + "年货" + mark_reader(" niánhuò、") + LAYER_CORE + "小寒" + mark_reader(" xiǎohán、") + LAYER_CORE + "腊月" + mark_reader(" làyuè。どれが一番必要ですか？1文書きましょう：") + LAYER_CORE + "我需要……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　先…再…　まず…それから…", 24)
b.para(mark_reader("「") + LAYER_CORE + "先…再…" + mark_reader("」は、まず一つをして、次にもう一つをすることです：") + LAYER_CORE + "先列单，再下单。 先看规则，再看数字。" + mark_reader("順序が大切です。"), 21.5)
b.glossline("ほかにも：" + LAYER_CORE + "过年以前，先买年货" + LAYER_READER + " — 年越し前に年越し用品を買いましょう。")
b.ex("B1", "单选", "A", "まずリスト、それから注文。", "“先列单，再下单”是什么意思？ A. 先列单，后下单 · B. 先下单，后列单 · C. 不列单也不下单", size=20, gap=10)
b.ex("B1", "完成句子", "再", "まずルール、それから数字。", "先看规则，___看数字。", instr="空欄を埋めましょう", size=20, gap=10)
b.ex("B1", "单选", "B", "年越し前に買う品物。", "“年货”是什么意思？ A. 年轻人的货 · B. 过年以前买的东西 · C. 一年的工作", size=20, gap=10)
b.ex("B1", "完成句子", "年货", "年越し用品。", "过年以前买的东西，叫___。", instr="空欄を埋めましょう", size=20, gap=10)
b.para(mark_reader("やってみましょう：") + LAYER_CORE + "先买票，再出发。先保暖，再出门。", 21.5)
b.para(mark_reader("もっと練習：") + LAYER_CORE + "先返岗，再买年货。先看排片，再买票。" + mark_reader("今週のことについて、") + LAYER_CORE + "先…再…" + mark_reader("で2文作りましょう。"), 21.5)
b.para(mark_reader("寒さについて言いましょう：") + LAYER_CORE + "天气越冷，越要穿暖。年货越早买，越不慌。" + mark_reader("あなたの番です。今週について一文作りましょう。"), 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　满减与口径　ルールを読む", 24)
c.para(mark_reader("セールを表す2語：") + LAYER_CORE + "满减" + mark_reader("（合計額割引）と") + LAYER_CORE + "返利" + mark_reader("（キャッシュバック）。一つはレジで引かれ、一つは後で戻ります。") + LAYER_CORE + "规则是价格的一张快照" + mark_reader("（価格のスナップショット）。"), 21.5)
c.glossline("どのセールでも聞きましょう：条件は何ですか？上限は何ですか？")
c.ex("B2", "单选", "C", "合計が基準に達したときだけ割引。", "“满减”强调什么？ A. 每件都便宜 · B. 先涨价 · C. 凑满才减", size=20, gap=10)
c.ex("B2", "完成句子", "30", "200元ごとに30元引き。", "每满200元减___元。", instr="空欄を埋めましょう", size=20, gap=10)
c.ex("B2", "单选", "A", "後で戻るお金で、今の引きではありません。", "“返利”是什么？ A. 买完以后返的钱 · B. 下单时少付的钱 · C. 一首歌", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "価格のスナップショット。", "第7版说：规则是价格的一张___。", instr="空欄を埋めましょう", size=20, gap=10)
c.para(mark_reader("自分でやってみましょう：") + LAYER_CORE + "你买年货先看什么？用中文写一句。", 21.5)
c.para(mark_reader("もう1語：") + LAYER_CORE + "实付" + mark_reader(" (shífù) — 実際の支払額。") + LAYER_CORE + "满200减30，实付170元。" + mark_reader("明細を読むときに使いましょう。"), 21.5)
c.para(mark_reader("考えましょう：どれが一番大切ですか——") + LAYER_CORE + "满减、返利" + mark_reader("、それとも") + LAYER_CORE + "实付" + mark_reader("？理由と一緒に中国語で答えましょう：") + LAYER_CORE + "因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「小寒是最冷的一天。」", "→ 「小寒冷，还没到最冷。」", "小寒は寒いが、最も寒くはありません。"),
    ("「满减就是每件都便宜。」", "→ 「满减是凑满才减。」", "合計額割引は、合計が基準に達する必要があります。"),
    ("「返利就是下单时少付。」", "→ 「返利是买完以后返的钱。」", "キャッシュバックは後で戻ります。"),
    ("「年货节都在同一天开售。」", "→ 「平台不同，日期不同。」", "天猫は1月7日、京東は1月14日。"),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, seg_title("易错诊所　間違いクリニック"), 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, mark_reader(en), 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「先列单，再下单。」先…再…：先做一件，再做下一件。"
wcn = "型：" + LAYER_CORE + "先 … 再 …" + LAYER_READER + " — まず…、それから…。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("本周句式　文の型"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。1月4日返岗，1月5日小寒，我穿了厚外套。周末我想去看冰雪，再买一份年货。我的2027年愿望是“稳”。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月28日，仍未收到，顺延至VOL.12。延期不是取消（TO-FILL-7，到期2027-01-11）。" + LAYER_READER + "編集部注：12月28日までに本物の手紙は届いていません。VOL.12へ延期し、中止ではありません。"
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
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写新年愿望，先从一笔一画开始。", "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, seg_title("本周金句　今週のフレーズ（記事からそのまま）"), 27, "sans", True, OLIVE)
quotes = [
    ("「小寒遇上冰雪节」", "小寒と氷雪節が出会います。", "1ページ"),
    ("「过年以前，先买年货」", "年越し前に年越し用品を買いましょう。", "2ページ"),
    ("「明天，会更好」", "明日はもっと良くなります。", "3ページ"),
    ("「返岗第一天晚上，球赛先到」", "仕事復帰の夜、まず試合が来ます。", "4ページ"),
    ("「先爱自己，再爱世界」", "まず自分を愛し、それから世界を。", "5ページ"),
    ("「先看规则，再看数字」", "まずルール、それから数字。", "6ページ"),
    ("「满减不是直降」", "合計額割引は単純な値引きではありません。", "6ページ"),
    ("「北方看冰雪，南方买年货」", "北は氷雪、南は年越し用品。", "1ページ"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, mark_reader(en + " （" + pg + "）"), 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("下期预告　次号（VOL.12）"), 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.12：1月14日京东年货节开售，1月15日腊八喝粥，春运的票一天一天近，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
