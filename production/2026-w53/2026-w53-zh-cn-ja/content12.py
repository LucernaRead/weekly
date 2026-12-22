# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-ja/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P1 头版 (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 10　第10号", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, seg_title("每周读中文　毎週、本物の中国語を読もう"), 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月28日—2027年1月3日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "简体中文版　VOL.10　跨年夜　元旦假　晚会", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "给学中文的人的周报 — " + mark_reader("本物の中国を、中国語で読もう"), 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 434, seg_title("简体中文正文　日本語解説　簡体字中国語の本文、日本語の注釈"), 14, "sans", True, OLIVE)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "跨年夜在路上", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "12月31日星期四，全国很多人都在路上。", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "南北两头热×元旦三天假", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, mark_reader("北は氷、南は暖かさ　2・6ページへ"), 18, "sans", False, GOOSE, anchor="end")
hy = 590
p.text(MX, hy + 26, seg_title("头条　トップ記事"), 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "跨年夜全国在路上，南北两头热", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, mark_reader("Lucerna編集部　読解レベルA2"), 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("12月31日星期四是跨年夜，全国很多人都在路上。12月17日，这一天的火车票开售，北京到石家庄、温州到杭州、深圳到厦门等线路，部分车次上午就售罄了。")
f.para("飞机也热：同程数据显示，12月31日出发的机票预订热度比上月增长超过225%，“95后”和“00后”占四成多。飞往广州的热度涨337%，飞往哈尔滨涨325%，南北两头热。")
f.para("美团口径不同：12月31日机票预订量比去年同期约多10%；18时以后出发的人里，75%计划在零点以前到达。看数字，先看平台，再看口径。")
f.para("跨年夜以后是元旦假期：2027年1月1日星期五到3日星期日放假3天，无调休。请12月28日到31日四天年假，就能连休9天。")
f.para("12月31日晚上，跨年晚会一场接一场：B站“最美的夜”19:30播出。电影院里，《活久久》和《沙丘3》也在这一天上映。")
f.para("去北方的人看冰雪，去南方的人过暖冬；还有人去一座城，听一场跨年演唱会。在火车上、飞机上跨过零点，也是跨年。")
f.para("假期一共多少人出行，要等官方发布（TO-FILL-1，到期2027-01-04）。预订热度不是实际客流，不能提前写成结果。")
f.para("这是《Lucerna》简体中文版第10号。每周，我们用简单的中文，带你读真正的中国新闻。新年快乐，欢迎你！")
f.gloss("kuàniányè " + LAYER_CORE + "跨年夜" + LAYER_READER + " — 大みそか" + " · shòuqìng " + LAYER_CORE + "售罄" + LAYER_READER + " — 売り切れ" + " · pīnjià " + LAYER_CORE + "拼假" + LAYER_READER + " — 年次休暇を祝日にくっつける" + " · língdiǎn " + LAYER_CORE + "零点" + LAYER_READER + " — 真夜中0時。")
f.box("数字看本周　今週の数字", [
    (mark_reader("12月31日（木）") + LAYER_CORE + " — 跨年夜，火车票12月17日开售", "serif", False, INK, 20, 1.35),
    ("超过225% — 同程口径机票预订热度月环比增长", "serif", False, INK, 20, 1.35),
    ("337% / 325% — 飞广州 / 飞哈尔滨热度增长", "serif", False, INK, 20, 1.35),
    (mark_reader("1月1～3日") + LAYER_CORE + " — 元旦放假3天，无调休", "serif", False, INK, 20, 1.35),
    ("9天 — 请12月28—31日四天年假，连休9天", "serif", False, INK, 20, 1.35),
])
f.box("跨年夜片单　12月31日の番組と映画", [
    ("《活久久》 — 12月31日上映，国产片", "serif", False, INK, 20, 1.35),
    ("《沙丘3》 — 12月31日上映，跨年夜", "serif", False, INK, 20, 1.35),
    ("B站“最美的夜” — 12月31日19:30播出", "serif", False, INK, 20, 1.35),
])
f.head("即学即练　今すぐ練習", 25)
f.ex("A2", "完成句子", "31", "大みそかは12月31日木曜日です。", "跨年夜在12月___日星期四。", instr="穴埋め", size=20.5, gap=6)
f.ex("A2", "完成句子", "17", "列車の切符は12月17日に発売されました。", "12月31日的火车票12月___日开售。", instr="穴埋め", size=20.5, gap=6)
f.ex("A2", "完成句子", "225", "同程の数字で、航空券予約の熱さは前月比225％超の伸びです。", "同程口径，机票预订热度增长超过___%。", instr="穴埋め", size=20.5, gap=6)
f.ex("A2", "完成句子", "337", "広州行きは337％の伸びです。", "飞往广州的机票预订热度涨___%。", instr="穴埋め", size=20.5, gap=6)
f.ex("A2", "完成句子", "3", "1月1～3日の3日間です。", "元旦放假___天。", instr="穴埋め", size=20.5, gap=6)
f.ex("A2", "完成句子", "9", "4日休んで9連休です。", "请四天年假，能连休___天。", instr="穴埋め", size=20.5, gap=6)
f.end_report()
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 770, fill=BOX)
p.text(gx + 22, gy + 40, seg_title("本周日历　今週のカレンダー"), 25, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, seg_title("12月28日—1月3日　12月28～1月3日"), 22, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, mark_reader("今週の予定"), 19, "sans", False, GREY)
topics = [
    "周一 12月28日 — 本周开始，拼假的人出发",
    "周二 12月29日 — 跨年夜倒数两天，先锁房再抢票",
    "周三 12月30日 — 晚会、演唱会最后准备",
    "周四 12月31日 — 跨年夜：晚会，零点倒数",
    "周五 1月1日 — 元旦假期第一天，全国新年登高",
    "周六 1月2日 — 元旦假期第二天，CBA多场比赛",
    "周日 1月3日 — 假期最后一天，很多人返程",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
p.para(gx + 22, byy + 12, mark_reader("締切：12月21日。"), 18.5, "sans", False, GREY, gw - 44, 1.35)
sy = 1370
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, seg_title("本期目录　今号の目次"), 24, "sans", True, OLIVE)
som = [
    ("2版", "请四休九，上海新年第一游", "A2→B1"),
    ("3版", "跨年晚会，贺岁档收官", "A2→B1"),
    ("4版", "新年登高，CBA跨年赛程", "B1"),
    ("5版", "年度字词，听歌报告", "B1"),
    ("6版", "跨年出行：读图表", "B2"),
    ("7版", "词语精讲", "A2→B2"),
    ("8版", "测验与答案", "全部"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 18, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40
my = 1710
p.text(gx, my + 24, seg_title("本周词　今週のことば"), 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.para(gx, my + 76, "「拼假」 pīnjià — " + mark_reader("年次休暇を祝日にくっつけること。") + LAYER_CORE + "请四天，休九天。", 21.5, "serif", False, INK, gw, 1.4)
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "fireworks.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw, "烟花（资料图）。跨年夜的零点，很多人一起倒数：十、九、八……", "写真：Warren Tobias — CC0（Wikimedia Commons）")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-week")
f2.head("元旦三天假，无调休", 25)
f2.para("2027年1月1日星期五到3日星期日放假3天，无调休。1月4日星期一返岗。假期不长，拼假的人把假期拼长了。", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, seg_title("快讯　短信"), 24, "sans", True, OLIVE)
brefs = [
    ("年度字词", "12月21日揭晓：年度字“智”，年度词“词元”。（第5版）"),
    ("贺岁档", "截至12月17日，档期票房超10亿元。（第3版）"),
    ("登高", "1月1日全国新年登高，主会场在北京昌平、浙江江山。（第4版）"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, seg_title("闪电问答　電光クイズ"), 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, seg_title("答案见第8版　1ページを読んで選ぼう"), 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "单选", "C", "12月31日木曜日です。", "跨年夜是哪一天？ A. 12月28日 · B. 1月1日 · C. 12月31日星期四", size=21)
qf.ex("A2", "单选", "A", "広州337％、ハルビン325％（同程）です。", "哪座城市机票热度涨得更多？ A. 广州 · B. 哈尔滨 · C. 一样多", size=21)
qf.ex("A2", "单选", "B", "1月1～3日の3日間で、振替出勤はありません。", "元旦假期几天？ A. 1天 · B. 3天 · C. 7天", size=21)
qf.ex("A2", "单选", "C", "12月31日公開は『活久久』と『沙丘3』です。", "12月31日上映的是哪两部？ A. 两部动画 · B. 两部演唱会电影 · C. 《活久久》和《沙丘3》", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-touiban.svg")
print("P1 saved, exercises so far:", len(REG))
# ================= P2 生活 (A2→B1) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　暮らし", "Lucerna", "レベルA2→B1　拼假　元旦　休暇と元日と上海")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("请四天假，休九天", 32)
f.byline(mark_reader("Lucerna編集部　読解レベルA2 → B1"))
f.para("2027年元旦，1月1日星期五到3日星期日放假3天，无调休。假期只有3天，可是很多人有9天：请12月28日星期一到31日星期四四天年假，前接12月26日、27日周末，后接元旦3天，一共9天。")
f.para("这叫拼假：把年假和假期拼在一起。拼假的人，12月26日就出发；不拼假的人，12月31日下班以后再赶路。跨年夜的火车票12月17日开售，部分车次上午就售罄，候补的人不少。")
f.para("开车的人要注意：元旦假期高速公路不实行免费通行。7座及以下小客车免费，只在春节、清明、劳动、国庆四个假期。出发之前，先算好过路费和时间。")
f.para("1月4日星期一返岗。假期最后一天1月3日星期日，很多人返程，车站和机场会很忙。回程票，也要早买。")
f.para("拼假不是人人都能拼：年假要先请，工作要先安排。能拼的人去远方，不能拼的人，在自己的城市跨年，也很好。")
f.para("这一周的生活词：抢票、候补、拼假、倒数、零点、返程。六个词，就是很多人的跨年夜。")
f.para("候补也要有耐心：票卖完了，先候补，等有人退票。候补不到，就换一班车、换一天走。跨年夜在路上的人多，行程留一点余地，心里就不慌。")
f.para("不拼假的人也有自己的跨年：12月31日下班以后，在自己的城市看晚会、听演唱会、吃一顿好的。零点倒数，在哪里都一样热闹。")
f.gloss("pīnjià " + LAYER_CORE + "拼假" + LAYER_READER + " — つまり年次休暇を祝日にくっつける" + " · hòubǔ " + LAYER_CORE + "候补" + LAYER_READER + " — キャンセル待ち" + " · fǎnchéng " + LAYER_CORE + "返程" + LAYER_READER + " — 帰りの行程" + " · fǎngǎng " + LAYER_CORE + "返岗" + LAYER_READER + " — 仕事に戻る。")
f.head("上海：新年第一游", 25)
f.para("上海准备了“新年第一游”：市文旅局说，截至12月1日，已准备文旅产品917项，其中活动430项、营业性演出487项。430加487，正好917。")
f.para("徐汇西岸有非遗民俗灯会，滨江有冰场演艺和巡游快闪；宝山有跨年仪式，普陀上海西站有“抵沪即游”。到上海的人，下车就能开始玩。")
f.para("1月1日元旦，上海有东方明珠登高、佘山登高，还有上海国际赛车场迎新跑。新年的第一天，先登高，先跑一跑。")
f.para("学习中文的人，这一周可以学三个句子：我请四天假，连休九天。跨年夜我们一起倒数。1月4日返岗。三个句子，都是这一周的生活。")
f.para("假期不长也不短：3天是假期，9天是拼出来的假期。怎么过，先想清楚，再买票。")
f.para("上海的跨年夜还有灯会和巡游：徐汇西岸非遗民俗灯会先亮起来，滨江冰场有演艺。活动多，先选一两个，别贪多；人多的地方，提前到，慢慢走。")
f.para("元旦第一天登高的人也多：东方明珠登高、佘山登高、迎新跑，都是“新年第一”的活动。第一天动一动，一年都有劲。")
f.para("假期安排也要留白：9天里，天天排满，人会累；3天里，天天在家，人会闷。先定一两件大事，其他时间慢慢过，假期才像假期。")
f.para("跨年夜的城市有灯会、晚会、演唱会，也有安静的家。热闹和安静，都是跨年；选自己喜欢的，就是最好的。")
f.para("上海西站“抵沪即游”也方便：下火车不用先去酒店放行李，车站边上就能开始玩。跨年夜到上海的人，时间一点都不浪费。")
f.para("宝山跨年仪式、徐汇西岸灯会、滨江冰场演艺，一座城市三个地方，选离自己近的去。人多的活动，提前看交通，地铁比开车省心。")
f.box("练习例子　練習例", [
    ("我请四天年假，连休九天。", "serif", False, INK, 20, 1.35),
    ("跨年夜零点，我们一起倒数。", "serif", False, INK, 20, 1.35),
])
f.end_report()
ix = COLX[3]
image(p, "shanghai.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "上海陆家嘴夜景（资料图）。上海准备了917项文旅产品迎新年。", "写真：Larry Qian — CC0（Wikimedia Commons）")
facts = ["1月1—3日 — 元旦放假3天，无调休", "9天 — 请12月28—31日四天年假连休", "917项 — 上海文旅产品（430+487）", "1月4日星期一 — 返岗"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, seg_title("你知道吗　知っていましたか"), 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？你拼假吗？跨年夜你在哪里？写两句中文寄来。来信持续征集，收到就登。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("あなたは？年次休暇を祝日にくっつけますか。大みそかの真夜中、どこにいますか。中国語で二文書きましょう。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("说说你自己　あなたは？"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("あなたは？年次休暇を祝日にくっつけますか。大みそかの真夜中、どこにいますか。中国語で二文書きましょう。"), 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, seg_title("跨年词语卡　年越しのことばカード"), 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, mark_reader("年越しの週のことば4つ"), 20, "sans", False, GREY, anchor="end")
words = [
    ("拼假", "pīnjià · " + mark_reader("年次休暇を祝日にくっつける"), "4日休んで9連休"),
    ("候补", "hòubǔ · " + mark_reader("切符のキャンセル待ち"), "切符はまだ、待とう"),
    ("倒数", "dàoshǔ · " + mark_reader("カウントダウンする"), "十、九、八…"),
    ("返程", "fǎnchéng · " + mark_reader("帰りの行程"), "1月3日に帰宅"),
]
for i, (t, lab, en) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, mark_reader(en), 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 222, mark_reader("この文を覚えましょう：") + LAYER_CORE + "「请四天假，休九天。」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("练习　練習問題"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, seg_title("答案见第8版　解答は8ページ"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　读一读选一选　読んで選ぼう", 25)
e.glossline("2ページを読んで、正しい答えを選びましょう。")
e.ex("A2", "单选", "B", "1月1～3日の3日間で、振替出勤はありません。", "元旦假期是哪几天？ A. 12月31日—1月2日 · B. 1月1日—3日 · C. 1月4日—6日", size=20, gap=10)
e.ex("A2", "单选", "A", "12月28～31日の4日間、年次休暇です。", "拼假要请哪四天？ A. 12月28—31日 · B. 1月1—4日 · C. 12月24—27日", size=20, gap=10)
e.ex("A2", "单选", "C", "2+4+3＝9日間です。", "拼假一共连休几天？ A. 3天 · B. 7天 · C. 9天", size=20, gap=10)
e.ex("B1", "单选", "B", "元日には高速道路の無料通行はありません。", "元旦假期高速公路免费吗？ A. 免费 · B. 不实行免费通行 · C. 只免一天", size=20, gap=10)
e.ex("A2", "单选", "A", "催し430件+公演487件＝917件です。", "上海准备了多少项文旅产品？ A. 917项 · B. 430项 · C. 487项", size=20, gap=10)
e.head("B　词语填空　ことばの穴埋め", 25)
e.glossline("空欄に合うことばを入れましょう。")
e.ex("A2", "完成句子", "拼假", "年次休暇を祝日にくっつけることです。", "把年假和假期拼在一起，叫___。", instr="穴埋め", size=20, gap=10)
e.ex("A2", "完成句子", "候补", "切符のキャンセル待ちです。", "票卖完了，先___，等有人退票。", instr="穴埋め", size=20, gap=10)
e.ex("A2", "完成句子", "倒数", "真夜中へカウントダウンします。", "零点以前，大家一起___：十、九、八……", instr="穴埋め", size=20, gap=10)
e.ex("A2", "完成句子", "返程", "帰りの行程です。", "1月3日，很多人___回家。", instr="穴埋め", size=20, gap=10)
e.ex("B1", "完成句子", "返岗", "1月4日に仕事へ戻ります。", "1月4日星期一___上班。", instr="穴埋め", size=20, gap=10)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1; e.y = e.top
e.head("C　数字与日期　数字と日付", 25)
e.glossline("2ページの日付と数字で答えましょう。")
e.ex("A2", "完成句子", "917", "上海で917件です。", "上海文旅产品共___项。", instr="穴埋め", size=20, gap=10)
e.ex("A2", "完成句子", "487", "公演は487件です。", "其中营业性演出___项。", instr="穴埋め", size=20, gap=10)
e.ex("A2", "完成句子", "4", "1月4日に仕事へ戻ります。", "1月___日星期一返岗。", instr="穴埋め", size=20, gap=10)
e.ex("B1", "完成句子", "四", "高速道路の無料通行は、年に4つの祝日だけです。", "高速免费只在春节、清明、劳动、国庆___个假期。", instr="穴埋め", size=20, gap=10)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1; e.y = e.top
e.head("D　词语配对　組み合わせ", 25)
e.match_set("A2", "词汇配对", ["拼假", "候补", "倒数", "返程"],
    ["回家的那一程", "把年假和假期拼在一起", "十、九、八地数", "没票先排队等"],
    ["b", "d", "c", "a"],
    ["年次休暇をくっつける、b", "キャンセル待ち、d", "カウントダウン、c", "帰りの行程、a"],
    instr="組み合わせ")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-shenghuo.svg")
print("P2 saved, exercises so far:", len(REG))
