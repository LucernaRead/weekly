# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-ja/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　ことば", "Lucerna", "语言聚焦　三个级别，三个主题　3つのレベル、3つのテーマ")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　跨年的量词　量詞", 24)
a.para(mark_reader("年末年始のことばには量詞が要ります：") + LAYER_CORE + "一张车票" + mark_reader("（列車の切符）、") + LAYER_CORE + "一班火车" + mark_reader("（列車一本）、") + LAYER_CORE + "一场晚会" + mark_reader("（年越し番組一回）、") + LAYER_CORE + "一座山" + mark_reader("（山一座）。量詞で形が分かります。"), 21.5)
a.glossline(mark_reader("言ってみましょう：") + LAYER_CORE + "我买了一张车票，跨年夜看一场晚会。")
a.ex("A2", "单选", "B", mark_reader("列車の切符には") + LAYER_CORE + "张" + mark_reader("を使います。"), "哪个说法对？ A. 一座车票 · B. 一张车票 · C. 一场车票", size=20, gap=10)
a.ex("A2", "完成句子", "场", mark_reader("年越し番組には") + LAYER_CORE + "场" + mark_reader("を使います。"), "跨年夜看一___晚会。", instr="穴埋め", size=20, gap=10)
a.ex("A2", "单选", "C", mark_reader("山には") + LAYER_CORE + "座" + mark_reader("を使います。"), "哪个说法对？ A. 一张山 · B. 一班山 · C. 一座山", size=20, gap=10)
a.ex("A2", "完成句子", "车票", mark_reader("列車の切符です。"), "12月17日，我抢到一张___。", instr="穴埋め", size=20, gap=10)
a.para(mark_reader("もう一つ：") + LAYER_CORE + "一班火车，一架飞机。去北方还是去南方，先买票。", 21.5)
a.para(mark_reader("練習：") + LAYER_CORE + "一张车票、一班火车、一场晚会、一座山。" + mark_reader("声に出して読み、文を作りましょう：") + LAYER_CORE + "元旦我爬一座山。", 21.5)
a.para(mark_reader("旅のことば：") + LAYER_CORE + "车票" + mark_reader(" chēpiào、") + LAYER_CORE + "候补" + mark_reader(" hòubǔ、") + LAYER_CORE + "返程" + mark_reader(" fǎnchéng。どれがまず必要ですか。一文書きましょう：") + LAYER_CORE + "我需要……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　先…再…　まず…それから", 24)
b.para(mark_reader("「") + LAYER_CORE + "先…再…" + mark_reader("」は、まず一つをして、それから次をする、という意味です：") + LAYER_CORE + "先锁房，再抢票。先看口径，再看数字。" + mark_reader("順番が大切です。まず、それから。"), 21.5)
b.glossline(mark_reader("さらに：") + LAYER_CORE + "请四天假，休九天" + mark_reader(" — 4日休んで9連休。"))
b.ex("B1", "单选", "A", "まず部屋を取り、それから切符を取ります。", "“先锁房，再抢票”是什么意思？ A. 先订房，后抢票 · B. 先抢票，后订房 · C. 不订房也不抢票", size=20, gap=10)
b.ex("B1", "完成句子", "再", "まず統計の基準、それから数字です。", "先看口径，___看数字。", instr="穴埋め", size=20, gap=10)
b.ex("B1", "单选", "B", "年次休暇を祝日にくっつけることです。", "“拼假”是什么意思？ A. 请假去拼图 · B. 把年假和假期拼在一起 · C. 不请假", size=20, gap=10)
b.ex("B1", "完成句子", "拼假", "年次休暇を祝日にくっつけることです。", "请四天年假连休九天，叫___。", instr="穴埋め", size=20, gap=10)
b.para(mark_reader("やってみましょう：") + LAYER_CORE + "先买票，再出发。先登高，再看球。", 21.5)
b.para(mark_reader("さらに練習：") + LAYER_CORE + "先倒数，再说新年快乐。先返程，再返岗。" + mark_reader("あなたの1週間について「") + LAYER_CORE + "先…再…" + mark_reader("」で文を二つ作りましょう。"), 21.5)
b.para(mark_reader("旅について言いましょう：") + LAYER_CORE + "票越难买，越要早买。房越难订，越要先锁房。" + mark_reader("今度はあなたです。大みそかについて一文作りましょう。"), 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　词元与爱你老己　今年の記録", 24)
c.para(mark_reader("流行語二つが今年を語ります：") + LAYER_CORE + "词元" + mark_reader("（トークン、AIが文章を読む単位）と") + LAYER_CORE + "爱你老己" + mark_reader("（自分を愛する）。一つは機械を、一つは自分を見ています。") + LAYER_CORE + "年度词是这一年的一张快照" + mark_reader("（今年のスナップショット）。"), 21.5)
c.glossline("今年のことばについては、いつも聞きましょう。誰が、どうやって選びましたか。")
c.ex("B2", "单选", "C", "トークン、AIが文章を読む単位です。", "“词元”强调什么？ A. 歌词 · B. 词典 · C. AI读文本的单位", size=20, gap=10)
c.ex("B2", "完成句子", "智", mark_reader("「") + LAYER_CORE + "智" + mark_reader("」、今年の漢字です。"), "国内年度字是“___”。", instr="穴埋め", size=20, gap=10)
c.ex("B2", "单选", "A", "自分を愛することです。", "“爱你老己”是什么？ A. 年末对自己说的话 · B. 一首歌 · C. 一部电影", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "今年のスナップショットです。", "第7版说：年度词是这一年的一张___。", instr="穴埋め", size=20, gap=10)
c.para(mark_reader("自分でやってみましょう：") + LAYER_CORE + "你的2026年度字是什么？用中文写一句。", 21.5)
c.para(mark_reader("もう一語：") + LAYER_CORE + "超级周末" + mark_reader("（chāojí zhōumò）— すごい週末。") + LAYER_CORE + "这个周末太满了，真是超级周末。" + mark_reader("友達同士で使い、正式な文章では避けましょう。"), 21.5)
c.para(mark_reader("考えましょう：来年も残る流行語はどれでしょう — ") + LAYER_CORE + "词元" + mark_reader("、") + LAYER_CORE + "爱你老己" + mark_reader("、それとも") + LAYER_CORE + "超级周末" + mark_reader("？理由と一緒に中国語で書きましょう：") + LAYER_CORE + "因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「元旦放假7天。」", "→ 「元旦放假3天，无调休。」", "元日は1月1～3日の3日間です。"),
    ("「预订热度就是客流。」", "→ 「预订热度不是实际客流。」", "予約の熱さは実際の旅客数ではありません。"),
    ("「超过225%比10%大，所以同程更热。」", "→ 「口径不同，不能直接比。」", "統計の基準が違うと、直接比べられません。"),
    ("「跨年晚会嘉宾看网传名单。」", "→ 「嘉宾名单要等官宣。」", "公式発表を待ちましょう。"),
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
wt = "「先锁房，再抢票。」先…再…：先做一件，再做下一件。"
wcn = "句型：" + LAYER_CORE + "先 … 再 …" + LAYER_READER + " — まず…、それから…。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(mark_reader(wcn), "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("本周句式　今週の句型"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月31日跨年夜，我和朋友看晚会，一起倒数。1月1日元旦，我去登高。我的2026年度字是“行”。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月21日，仍未收到，顺延至VOL.11。延期不是取消（TO-FILL-7，到期2027-01-04）。" + LAYER_READER + "編集部注：12月21日までに本物の手紙は届いていません。VOL.11へ延期し、中止ではありません。"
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
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写年度字，先从一笔一画开始。", "写真：Mx. Granger — CC0（Wikimedia Commons）")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, seg_title("本周金句　今週のフレーズ（本号の記事から一字一句そのまま）"), 27, "sans", True, OLIVE)
quotes = [
    ("「南北两头热」", "北も南も熱い。", "1ページ"),
    ("「请四天假，休九天」", "4日休んで9連休。", "2ページ"),
    ("「先锁房，再抢票」", "まず部屋を取り、それから切符を取る。", "3ページ"),
    ("「新年第一天，先爬一座山」", "元日はまず山に登る。", "4ページ"),
    ("「年末忙了一年，先爱自己」", "忙しい一年の終わり、まず自分を愛する。", "5ページ"),
    ("「先看口径，再看数字」", "まず統計の基準、それから数字。", "6ページ"),
    ("「预订热度不是实际客流」", "予約の熱さは実際の旅客数ではありません。", "6ページ"),
    ("「假期不长，拼假的人把假期拼长了」", "休みは短い。休暇をくっつける人は長くする。", "1ページ"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, mark_reader(en + "（" + pg + "）"), 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("下期预告　来週（VOL.11）"), 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.11：1月4日返岗，1月5日小寒、哈尔滨国际冰雪节开幕，春节档慢慢热起来，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
