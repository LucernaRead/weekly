# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-ja/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P5 青年 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　若者", "Lucerna", "レベルB1　流行语　游戏　新手机　流行語・ゲーム・新スマホ")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("十大流行语：手搓也是一种认真", 32)
f.byline(mark_reader("Lucerna編集部　読解レベルB1"))
f.para("12月1日，《咬文嚼字》发布2026年十大流行语：词元、手搓、××友好型、新大众××、夯爆了、不烧心、中国购物开箱、大结果、一人公司、中式DNA觉醒。")
f.para("“手搓”是不用AI一键生成、亲手一点一点打磨。AI越方便，亲手做越显认真——手搓也是一种认真。“一人公司”是一个人借助AI做事；“大结果”是把小快乐、小收获也叫大结果，反着说，很可爱。")
f.para("游戏也在更新：12月3日，《王者荣耀世界》S2“剑心不灭”上线，新区域姑射山开放，角色李白登场。年末版本更新，是玩家们的节日。")
f.para("新手机也来了：vivo S70系列12月14日19时发布，主打闪光人像，售价3399元起，12月18日正式开售。")
f.para("考研初试12月19日到20日刚结束。这一周是考后第一周：先睡觉，再估分，慢慢等成绩。考场外的第一反应，见下面的结果框。")
f.para("十大流行语里，还有“夯爆了”和“不烧心”：前者是火得不得了，后者是吃了不难受、心里不慌。流行语学一学就好，正式写作里少用。")
f.para("年末的年轻人，一边用AI，一边手搓；一边说大结果，一边过小日子。这就是2026年的青年生活。")
f.gloss("shǒucuō " + LAYER_CORE + "手搓" + LAYER_READER + " — AIでなく手で作る" + " · yìrén gōngsī " + LAYER_CORE + "一人公司" + LAYER_READER + " — 一人会社" + " · dà jiéguǒ " + LAYER_CORE + "大结果" + LAYER_READER + " — 小さな成果を大きく呼ぶ" + " · gūfēn " + LAYER_CORE + "估分" + LAYER_READER + " — 自分の点数を見積もる" + "。")
f.para("十大流行语，年年都有，年年不同。学流行语，要学意思，也要学场合：和朋友聊天可以用，考试作文里要小心。")
f.para("这一周的青年生活很满：看流行语，打游戏，换新手机，考完研的人等成绩。忙完这一年，先好好休息。")
f.para("流行语是镜子：词元照见AI，手搓照见认真，大结果照见小日子。学中文，也学中国人这一年怎么生活。")
f.box("这一周的高频词　今週の頻出語", [
    ("手搓 — 亲手打磨，不靠一键生成。", "serif", False, INK, 20, 1.35),
    ("大结果 — 小收获，也值得庆祝。", "serif", False, INK, 20, 1.35),
])
f.box("年末清单　年末リスト", [
    ("写下今年的一个大结果。", "serif", False, INK, 20, 1.35),
    ("手搓一件小事：做饭、写信、做手工。", "serif", False, INK, 20, 1.35),
    ("给朋友送一个平安果。", "serif", False, INK, 20, 1.35),
    ("订好元旦的票和房。", "serif", False, INK, 20, 1.35),
])
f.end_report()
ix = COLX[3]
image(p, "phone.jpg", ix, 200, CW, 220)
cy3 = caption(p, ix, 420, CW, "手机（资料图）。12月新机，主打人像和影像。", "写真：NeONBRAND — CC0（Wikimedia Commons）")
facts = ["12月1日 — 十大流行语发布", "12月3日 — 《王者荣耀世界》S2上线", "12月18日 — vivo S70系列开售，3399元起", "12月19—20日 — 考研初试（已结束）"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, seg_title("青年小日历　若者カレンダー"), 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["考研考后：347万考生12月20日考完。“考研政治选择题难”“408太难了”上了热搜。官方不公布答案，成绩2027年1月底前发布；先休息、估分，再准备复试或求职。", "試験後：347万人の受験者が12月20日に終えた。「政治の問題が難しい」「408が難しすぎる」が話題になった。公式の答えはなく、成績は2027年1月末までに発表される。"]
th = 56 + sum(len(wrap(t, "serif", False, 19.5, CW - 44)) * 26.5 + 10 for t in tfbox) + 22
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, seg_title("考研结果　試験の結果"), 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 19, t, 19.5, "serif", False, INK, CW - 44, 1.36) + 6
ey3 = ay3 + th + 26
etvous = "你呢？你今年的大结果是什么？你手搓过什么？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(mark_reader("あなたは？今年のあなたの大結果は何ですか。手で作ったものは何ですか。中国語で二文書きましょう。"), "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("说说你自己　あなたは？"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("あなたは？今年のあなたの大結果は何ですか。手で作ったものは何ですか。中国語で二文書きましょう。"), 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)
ey = 1740
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("练习　練習問題"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, seg_title("答案见第8版　解答は8ページ"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　读一读选一选　読んで選ぼう", 25)
e.glossline("5ページを読んで、正しい答えを選びましょう。")
e.ex("B1", "单选", "C", "12月1日、咬文嚼字による発表です。", "十大流行语哪天发布的？ A. 12月3日 · B. 12月14日 · C. 12月1日", size=20, gap=6)
e.ex("B1", "单选", "B", "AIワンクリックでなく手で作ることです。", "“手搓”是什么意思？ A. 用手洗衣服 · B. 亲手打磨，不靠AI一键生成 · C. 做手工面条", size=20, gap=6)
e.ex("B1", "单选", "A", "S2は12月3日、李白が登場します。", "《王者荣耀世界》S2哪天上线？ A. 12月3日 · B. 12月14日 · C. 12月22日", size=20, gap=6)
e.ex("B1", "单选", "B", "12月14日19時、フラッシュポートレートです。", "vivo S70系列什么时候发布？ A. 12月1日 · B. 12月14日19时 · C. 12月31日", size=20, gap=6)
e.ex("B1", "单选", "A", "休み、点数を見積もり、結果を待ちます。", "考研考后第一周先做什么？ A. 休息、估分、等成绩 · B. 马上复试 · C. 再考一次", size=20, gap=6)
e.head("B　词语填空　語彙の穴埋め", 25)
e.glossline("空欄に合うことばを入れましょう。")
e.ex("B1", "完成句子", "手搓", "手で作ります。", "不用AI一键生成、亲手打磨，叫___。", instr="穴埋め", size=20, gap=6)
e.ex("B1", "完成句子", "一人公司", "一人会社です。", "一个人借助AI做事，叫___。", instr="穴埋め", size=20, gap=6)
e.ex("B1", "完成句子", "大结果", "小さな成果を大きく呼びます。", "把小收获也叫___，反着说。", instr="穴埋め", size=20, gap=6)
e.ex("B1", "完成句子", "李白", "李白がゲームに登場します。", "《王者荣耀世界》S2角色___登场。", instr="穴埋め", size=20, gap=6)
e.ex("B1", "完成句子", "闪光人像", "フラッシュポートレートです。", "vivo S70系列主打___。", instr="穴埋め", size=20, gap=6)
e.head("C　时间与数字　時刻と数字", 25)
e.glossline("5ページの日付と数字で答えましょう。")
e.ex("B1", "完成句子", "1", "12月1日です。", "十大流行语12月___日发布。", instr="穴埋め", size=20, gap=6)
e.ex("B1", "完成句子", "3", "12月3日です。", "《王者荣耀世界》S2在12月___日上线。", instr="穴埋め", size=20, gap=6)
e.ex("B1", "完成句子", "14", "12月14日です。", "vivo S70系列12月___日19时发布。", instr="穴埋め", size=20, gap=6)
e.ex("B1", "完成句子", "20", "12月19～20日です。", "考研初试12月19日到___日举行。", instr="穴埋め", size=20, gap=6)
e.head("D　词语配对　組み合わせ", 25)
e.match_set("B1", "词汇配对", ["手搓", "一人公司", "大结果", "估分"],
    ["考完以后猜自己的分数", "亲手打磨，不靠一键生成", "小收获也值得庆祝", "一个人借助AI做事"],
    ["b", "d", "c", "a"],
    ["手作り、b", "一人会社、d", "小さな成果を大きく呼ぶ、c", "点数を見積もる、a"],
    instr="組み合わせ")
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-qingnian.svg")
print("P5 saved, exercises so far:", len(REG))
# ================= P6 深读 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深读　深読み", "Lucerna", "レベルB2　冰雪经济：算一算　数字を読む")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("冰雪经济：先算账，再出发", 32)
f.byline(mark_reader("Lucerna編集部　読解レベルB2"))
f.para("《2026中国冰雪产业发展研究报告》说：2025年，中国冰雪产业规模10053亿元。注意口径：这是报告的数字，不是官方统计；年份是2025年，不是今年。先看数字，再看说法。")
f.para("再看一张票：12月24日起，冰雪大世界标准成人票328元，哈冰秀联票358元，联票比标准票贵30元。三个人去，标准票984元，联票1074元，相差90元。")
f.para("再看面积：园区125万平方米，《冰雪奇缘》主题区约2万平方米。125除以2等于62.5——整个园区约是主题区的62.5倍。松花湖滑雪面积扩至240万平方米，比冰雪大世界还大115万平方米。")
f.para("下面的预算是练习数据，不是真实价格：三个人去哈尔滨，门票按12月24日起的328元算，住宿、吃饭、交通、保暖用品是练习数字。读图表，先看单位，再看合计。")
f.para("算账还要算时间：园区125万平方米，走完要很久。白天看冰雕，傍晚看亮灯，晚上早点回酒店。行程排得满，不如排得好。")
f.para("冰雪经济不只是一张票：车票、酒店、吃饭、保暖用品，都是钱。南方游客来一趟，花的钱留在北方城市——这就是冰雪经济。")
f.gloss("guīmó " + LAYER_CORE + "规模" + LAYER_READER + " — 規模" + " · kǒujìng " + LAYER_CORE + "口径" + LAYER_READER + " — 統計の基準" + " · liánpiào " + LAYER_CORE + "联票" + LAYER_READER + " — セット券" + " · yùsuàn " + LAYER_CORE + "预算" + LAYER_READER + " — 予算" + "。")
f.para("还要看单位：10053亿元、125万平方米、328元，单位不同，不能直接比大小。读中文数字，先读单位，再读数字。")
f.para("预算还要留一点余地：天气变了，行程变了，钱也要跟着变。算账不是算死，是算清楚。")
f.head("这一周，先看什么", 25)
f.para("先看来源，再看数字：报告数字和官方统计，不是一回事；练习数据和真实价格，也不是一回事。")
f.end_report()
ly = 1210
p.text(MX, ly + 26, seg_title("练习预算：三个人去哈尔滨（元，练习数据）　練習予算（元）"), 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
rows = [("门票3人", 984, "984元"), ("住宿2晚", 1200, "1200元"), ("吃饭", 600, "600元"), ("市内交通", 200, "200元"), ("保暖用品", 300, "300元")]
SCALE = 0.7
BARX0 = MX + 180
by0 = ly + 60
for i, (name, val, lab) in enumerate(rows):
    yy = by0 + i * 46
    p.text(MX, yy + 28, name, 23, "sans", True, INK)
    bw_ = val * SCALE
    p.rect(BARX0, yy + 4, bw_, 28, fill=OLIVE if i == 0 else CLOTH)
    p.text(BARX0 + bw_ + 14, yy + 28, lab, 23, "serif", True, INK)
p.para(MX, by0 + 5 * 46 + 12, "练习数据：门票每人三百二十八元，按三人算，其余为练习数字，不是真实价格。合计三千二百八十四元。", 20.5, "serif", False, GREY, 1323, 1.4)
p.para(MX, by0 + 5 * 46 + 44, mark_reader("練習データのみ。チケットは12月24日から328元×3人、合計3,284元です。"), 20.5, "serif", False, GREY, 1323, 1.4)
ix = COLX[3]
facts = ["10053亿元 — 2025年冰雪产业规模（报告口径）", "30元 — 联票比标准票贵", "62.5倍 — 园区约是主题区的倍数", "3284元 — 练习预算合计"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, seg_title("深读要点　深読みの要点"), 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
qs = ["1. 这是报告数字，还是官方统计？", "2. 这是哪一年的数字？", "3. 这是真实价格，还是练习数据？"]
qh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in qs) + 30
p.rect(ix, ay3, CW, qh, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, seg_title("读新闻三问　ニュースの三問"), 24, "sans", True, OLIVE)
yy3 += 52
for t in qs:
    yy3 = p.para(ix + 22, yy3 + 19, t, 19.5, "serif", False, INK, CW - 44, 1.36) + 6
ey3 = ay3 + qh + 26
etvous = "你呢？你去哈尔滨，预算多少？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(mark_reader("あなたは？ハルビンへ行くなら予算はいくらですか。中国語で二文書きましょう。"), "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("说说你自己　あなたは？"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("あなたは？ハルビンへ行くなら予算はいくらですか。中国語で二文書きましょう。"), 20, "sans", False, GREY, CW - 44, 1.42)
print("P6 col3 ends", ey3 + eh)
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("练习　練習問題"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, seg_title("答案见第8版　解答は8ページ"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　读一读选一选　読んで選ぼう", 25)
e.glossline("6ページを読んで、正しい答えを選びましょう。")
e.ex("B2", "单选", "A", "2025年に10,053億元、報告書の数字です。", "2025年冰雪产业规模多少？ A. 10053亿元 · B. 328亿元 · C. 125亿元", size=20, gap=6)
e.ex("B2", "单选", "B", "358－328＝30元です。", "12月24日起，联票比标准票贵多少？ A. 90元 · B. 30元 · C. 300元", size=20, gap=6)
e.ex("B2", "单选", "C", "328×3＝984元です。", "12月24日起，三个人标准票一共多少？ A. 328元 · B. 1074元 · C. 984元", size=20, gap=6)
e.ex("B2", "单选", "A", "報告書の数字で、公式統計ではありません。", "10053亿元是什么口径？ A. 报告数字 · B. 官方统计 · C. 练习数据", size=20, gap=6)
e.ex("B2", "单选", "B", "練習データで、実際の価格ではありません。", "下面的预算是什么？ A. 真实价格 · B. 练习数据 · C. 官方定价", size=20, gap=6)
e.head("B　词语填空　語彙の穴埋め", 25)
e.glossline("空欄に合うことばを入れましょう。")
e.ex("B2", "完成句子", "10053", "10,053億元です。", "2025年冰雪产业规模___亿元。", instr="穴埋め", size=20, gap=6)
e.ex("B2", "完成句子", "358", "セット券は358元です。", "哈冰秀联票___元一张。", instr="穴埋め", size=20, gap=6)
e.ex("B2", "完成句子", "90", "1074－984＝90です。", "12月24日起，三个人联票比标准票贵___元。", instr="穴埋め", size=20, gap=6)
e.ex("B2", "完成句子", "62.5", "125÷2＝62.5です。", "园区约是主题区的___倍。", instr="穴埋め", size=20, gap=6)
e.ex("B2", "完成句子", "115", "240－125＝115です。", "松花湖滑雪面积比冰雪大世界大___万平方米。", instr="穴埋め", size=20, gap=6)
e.head("C　图表读数　グラフを読む", 25)
e.glossline("6ページのグラフを読みましょう。")
e.ex("B2", "完成句子", "1200", "練習予算で宿泊は1,200元です。", "练习预算里，住宿2晚___元。", instr="穴埋め", size=20, gap=6)
e.ex("B2", "完成句子", "600", "食事は600元です。", "练习预算里，吃饭___元。", instr="穴埋め", size=20, gap=6)
e.ex("B2", "完成句子", "3284", "合計3,284元です。", "练习预算合计___元。", instr="穴埋め", size=20, gap=6)
e.ex("B2", "完成句子", "200", "市内交通200元、最も小さい項目です。", "练习预算里最少的是市内交通，___元。", instr="穴埋め", size=20, gap=6)
e.head("D　词语配对　組み合わせ", 25)
e.match_set("B2", "词汇配对", ["规模", "口径", "联票", "预算"],
    ["出发之前算好的钱", "大小、多少的程度", "两张票合在一起卖", "数字是按什么算的"],
    ["b", "d", "c", "a"],
    ["規模、b", "統計の基準、d", "セット券、c", "予算、a"],
    instr="組み合わせ")
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-shendu.svg")
print("P6 saved, exercises so far:", len(REG))
