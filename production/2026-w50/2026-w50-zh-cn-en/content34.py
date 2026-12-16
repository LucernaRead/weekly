# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-en/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · 文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Culture", "Lucerna", "Level A2→B1　真假美猴王　诺贝尔奖　Monkey King & the Nobel Prizes")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("大圣上映了：真假美猴王来了", 32)
f.byline("Lucerna editors　Reading level A2 → B1")
f.para("12月5日星期六，动画电影《西游记之真假美猴王》全国上映。故事是《西游记》里最有名的「真假美猴王」，第一次以动画电影的形式登上大银幕。")
f.para("电影由刘炜、周磊、高俊杰联合执导，赵贵胜、魏春格编剧，横店影视制作有限公司出品。制作团队做过《龙之谷：破晓奇兵》和《精灵王座》，时隔十年再度携手。")
f.para("故事讲的是：五百年前，孙悟空大闹天宫，花果山遭遇巨变，好兄弟六耳下落不明。五百年后，六耳学了一身本领回来，邀悟空再闹天宫。可是悟空一心护送唐僧西行取经，两个人走上了不同的路。昔日的好兄弟，成了正面对手。")
f.para("大圣回来了。电影里还有大家熟悉的人：苦口婆心的唐僧、总能制造笑料的猪八戒、兢兢业业的沙悟净，还有哪吒。既有神通较量，也有诙谐场面，小朋友和大人都能看。")
f.para("12月5日，电影上映了。看完电影，你分得清哪个是真的美猴王吗？")
f.gloss("zhēnjiǎ 真假 — true and false · měihóuwáng 美猴王 — the Monkey King · qǔjīng 取经 — to fetch the scriptures, the journey to the West · liù'ěr 六耳 — Six Ears, the six-eared macaque.")
f.head("12月10日，诺贝尔奖发奖了", 25)
f.para("12月10日星期四，诺贝尔奖在瑞典斯德哥尔摩颁奖。这一天是诺贝尔逝世的日子，每年这一天发奖。斯德哥尔摩发五个奖：医学奖、物理学奖、化学奖、文学奖、经济学奖。")
f.para("今年的文学奖，给了加拿大作家安妮·卡森。她是诗人，也是翻译古希腊、古罗马作品的学者。授奖词说：她的作品大胆、有创造力，与古典传统嬉戏对话，给当代文学创造了新形式。")
f.para("医学奖给了三位科学家：卡尔·戴塞罗特、彼得·黑格曼、格奥尔格·纳格尔。他们发现了光门控离子通道，发明了光遗传学：用光打开、关掉脑子里一个神经细胞。物理学奖给了弗朗西斯·哈尔曾：他在南极的冰里建了一座望远镜，抓到了从宇宙深处来的中微子。化学奖给了亨利·卡根和硖合宪三：他们发现了不对称合成里的非线性效应和自催化。经济学奖给了罗伯特·霍尔和迈克尔·伍德福德。每个奖，奖金1200万瑞典克朗。")
f.para("12月9日星期三，诺贝尔周还有一场对话，题目是「与 AI 共处的生活」，四位往届得主参加，免费向公众开放，还直播。")
f.end_report()

# col 3: xiyou + facts + 上映之后 + 你呢
ix = COLX[3]
image(p, "xiyou.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "明代《西游记》插图（1592年，公有领域）。大圣的故事，四百多年前就有人画了。",
    "Woodcut: Shidetang edition, 1592 — Public domain (Wikimedia Commons)")
facts = ["12月5日 — 真假美猴王上映",
    "三位导演 — 刘炜、周磊、高俊杰",
    "六耳 — 五百年前的兄弟",
    "12月10日 — 诺贝尔奖颁奖"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "文化小日历　Culture dates", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["《西游记之真假美猴王》12月5日上映，首周末票房约150万美元，排在中国票房第三；打分的人还不够，观众评分尚未开分。",
    "Released Dec 5: opening weekend about US$1.5 million, No. 3 at China's box office; audience score not yet opened."]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "上映之后　After the release", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + th + 26
etvous = "你呢？你看过《西游记》吗？最喜欢哪个人物？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("And you? Have you read Journey to the West? Who is your favourite character? Write two sentences in Chinese.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　And you?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "And you? Have you read Journey to the West? Who is your favourite character? Write two sentences in Chinese.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　读一读选一选　Read & choose", 25)
e.glossline("Read page 3 and choose the best answer.")
e.ex("A2", "单选", "A", "《西游记之真假美猴王》 opens on Dec 5.",
    "《西游记之真假美猴王》哪天上映？ A. 12月5日 · B. 12月1日 · C. 12月7日", size=20, gap=6)
e.ex("A2", "单选", "C", "Six Ears was Sun Wukong's brother five hundred years ago.",
    "六耳是谁？ A. 孙悟空的师父 · B. 猪八戒的朋友 · C. 孙悟空五百年前的兄弟", size=20, gap=6)
e.ex("A2", "单选", "B", "Three directors made the film together.",
    "电影的导演有几位？ A. 一位 · B. 三位 · C. 五位", size=20, gap=6)
e.ex("B1", "单选", "C", "The literature prize went to Anne Carson of Canada.",
    "今年诺贝尔文学奖给了谁？ A. 一位法国作家 · B. 一位日本作家 · C. 加拿大作家安妮·卡森", size=20, gap=6)
e.ex("B1", "单选", "A", "The Nobel Prizes are awarded on Dec 10.",
    "诺贝尔奖在哪天颁奖？ A. 12月10日 · B. 12月5日 · C. 12月31日", size=20, gap=6)
e.head("B　词语填空　Word blanks", 25)
e.glossline("Fill each blank with the right word.")
e.ex("A2", "完成句子", "六耳", "Six Ears returns after five hundred years.",
    "五百年后，___学了一身本领回来。", instr="Fill in", size=20, gap=6)
e.ex("A2", "完成句子", "取经", "qǔjīng — the journey to fetch the scriptures.",
    "悟空一心护送唐僧西行___。", instr="Fill in", size=20, gap=6)
e.ex("A2", "完成句子", "三", "Three directors: Liu Wei, Zhou Lei, Gao Junjie.",
    "电影由___位导演联合执导。", instr="Fill in", size=20, gap=6)
e.ex("B1", "完成句子", "瑞典", "Each Nobel Prize pays 12 million Swedish kronor.",
    "每个诺贝尔奖的奖金是1200万___克朗。", instr="Fill in", size=20, gap=6)
e.ex("B1", "完成句子", "斯德哥尔摩", "The Nobel Prizes are awarded in Stockholm on Dec 10.",
    "诺贝尔奖12月10日在___颁奖。", instr="Fill in", size=20, gap=6)
e.head("C　数字与日期　Numbers", 25)
e.glossline("Answer with dates and numbers from page 3.")
e.ex("A2", "完成句子", "5", "《西游记之真假美猴王》 opens on Dec 5.",
    "《西游记之真假美猴王》12月___日上映。", instr="Fill in", size=20, gap=6)
e.ex("A2", "完成句子", "500", "Five hundred years ago they were brothers.",
    "六耳和悟空，___年前是好兄弟。", instr="Fill in", size=20, gap=6)
e.ex("B1", "完成句子", "10", "Ten years after 《龙之谷》 and 《精灵王座》.",
    "制作团队时隔___年再度携手。", instr="Fill in", size=20, gap=6)
e.ex("B1", "完成句子", "9", "The Nobel Week Dialogue is on Dec 9.",
    "诺贝尔周对话在12月___日举行。", instr="Fill in", size=20, gap=6)
e.head("D　词语配对　Matching", 25)
e.match_set("A2", "词汇配对",
    ["真假", "美猴王", "取经", "六耳"],
    ["去西天拿经书的路",
        "孙悟空五百年前的兄弟",
        "真的还是假的，分不清",
        "孙悟空的另一个名字"],
    ["c", "d", "a", "b"],
    ["真假 = true or false, c", "美猴王 = the Monkey King, d", "取经 = the journey to fetch the scriptures, a", "六耳 = Six Ears, b"],
    instr="Match the words")
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-wenhua.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · 体育 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("体育　Sport", "Lucerna", "Level B1　CBA三天连战　滑雪季　CBA & ski season")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("CBA一周三赛：辽宁连打两个客场", 32)
f.byline("Lucerna editors　Reading level B1")
f.para("2026到2027赛季CBA常规赛，10月16日开打，到2027年4月7日结束。新赛季有一个大变化：时隔20多年，恢复升降级制度。")
f.para("12月6日星期日，第10轮，辽宁主场打广东，晚上7点35分，是这一轮的焦点战。两队上一次交手是今年3月15日，辽宁89比73赢了广东。结果辽宁81比74赢了，半场还以37比44落后。")
f.para("打完广东，辽宁连打两个客场：12月10日星期四，天津对辽宁；12月12日星期六，浙江对辽宁，都是晚上7点35分。客场不好打：没有自己的球迷，坐飞机、住酒店，都要花力气。")
f.para("广东这一周也不轻松：12月9日星期三，广东客场打四川；12月11日星期五，广东回主场，晚上8点迎战新疆。")
f.para("这一周的赛程表和12月4日到6日的比赛结果，往下看。")
f.para("滑雪季也正热：崇礼九大雪场10月31日一起开板，219条雪道，总长178公里。亚布力这一雪季升级了「三山联网、一卡畅滑」：大锅盔、二锅盔、三锅盔的雪道连起来，56条雪道，初级、中级、高级都有，野雪道和夜滑也开了。")
f.para("哈尔滨这一季安排了160多项冰雪赛事和活动，全国花样滑冰锦标赛也要来，还有「百万青少年上冰雪」。第一次滑雪的人，先上初级道，慢慢来。")
f.gloss("kèchǎng 客场 — an away game · zhǔchǎng 主场 — a home game · sàichéng 赛程 — the fixtures · xuědào 雪道 — a ski run.")
f.end_report()

# ---- schedule (cols 0-2) ----
ly = 1210
p.text(MX, ly + 26, "CBA 赛程　CBA fixtures (Beijing time)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
sched = [
    "第10轮 — 12月7日星期一：福建–广州",
    "第11轮 — 12月8日星期二：山东–广厦",
    "第11轮 — 12月9日星期三：北控–福建，广州–新疆，青岛–南京，上海–山西，深圳–江苏，浙江–宁波；广东客场打四川",
    "第11轮 — 12月10日星期四 19:35：天津–辽宁",
    "第12轮 — 12月11日星期五 20:00：广东–新疆",
    "第12轮 — 12月12日星期六 19:35：浙江–辽宁",
    "12月4日赛果：新疆99–87上海，广东82–78深圳，吉林114–106辽宁，宁波106–110同曦（加时），江苏87–73四川，广厦99–78山东",
    "12月5日赛果：北控89–92北京（加时），福建102–107山西，浙江85–81天津",
    "12月6日赛果：辽宁81–74广东，山东101–99吉林，江苏95–80宁波，广厦95–93同曦",
]
syy = ly + 72
for s_ in sched:
    syy = p.para(MX, syy + 22, s_, 22, "serif", False, INK, 1323, 1.4) + 6
p.para(MX, syy + 14, "Fixtures and results: CBA schedule, Dec 4–6 results above.", 20.5, "serif", False, GREY, 1323, 1.4)

# col 3: ski image + facts + match words + 你呢
ix = COLX[3]
image(p, "ski.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "雪山和雪道（资料图）。雪季来了，先看雪场开板时间，再出门。",
    "Photo: Eric Miller — CC0 (Wikimedia Commons)")
facts = ["12月6日 — 辽宁81–74广东",
    "12月10日、12日 — 辽宁连打两个客场",
    "219条雪道 — 崇礼，总长178公里",
    "56条雪道 — 亚布力三山联网"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "体育小日历　Sports dates", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
mwords = [("焦点战", "jiāodiǎnzhàn — the focal match, the big game of the round."),
    ("升降级", "shēngjiàng — promotion and relegation."),
    ("客场", "kèchǎng — an away game.")]
mh = 62 + sum(len(wrap(m[0] + " " + m[1], "serif", False, 21.5, CW - 44)) * 30.5 + 14 for m in mwords) + 30
p.rect(ix, ay3, CW, mh, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "看比赛的中文　Match words", 24, "sans", True, OLIVE)
yy3 += 52
for w_, d_ in mwords:
    yy3 = p.para(ix + 22, yy3 + 21, w_ + " " + d_, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + mh + 26
etvous = "你呢？你看CBA吗？你滑过雪吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("And you? Do you watch the CBA? Have you ever skied? Write two sentences in Chinese.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　And you?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "And you? Do you watch the CBA? Have you ever skied? Write two sentences in Chinese.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- P4 exercises ----
ey = 1830  # schedule now 9 rows (Dec 4-6 results filled 2026-12-14) + reader line; was 1740
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　读一读选一选　Read & choose", 25)
e.glossline("Read page 4 and choose the best answer.")
e.ex("B1", "单选", "C", "After Guangdong, Liaoning play two away games in a row.",
    "辽宁打完广东，接着去哪里？ A. 回主场 · B. 去北京 · C. 连打两个客场", size=20, gap=6)
e.ex("B1", "单选", "A", "Tianjin host Liaoning on Dec 10.",
    "12月10日，辽宁对谁？ A. 天津 · B. 浙江 · C. 广东", size=20, gap=6)
e.ex("B1", "单选", "B", "Guangdong host Xinjiang on Dec 11.",
    "12月11日，广东主场对谁？ A. 四川 · B. 新疆 · C. 辽宁", size=20, gap=6)
e.ex("B1", "单选", "A", "Promotion and relegation return after 20+ years.",
    "CBA新赛季有什么大变化？ A. 恢复升降级 · B. 取消常规赛 · C. 只打主场比赛", size=20, gap=6)
e.ex("B1", "单选", "C", "Chongli has 219 runs, 178 km in total.",
    "崇礼有多少条雪道？ A. 178条 · B. 100条 · C. 219条", size=20, gap=6)
e.head("B　词语填空　Word blanks", 25)
e.glossline("Fill each blank with the right word.")
e.ex("B1", "完成句子", "广东", "Liaoning host Guangdong on Dec 6.",
    "12月6日，辽宁对___，晚上7点35分。", instr="Fill in", size=20, gap=6)
e.ex("B1", "完成句子", "天津", "Tianjin host Liaoning on Dec 10.",
    "辽宁12月10日客场打___。", instr="Fill in", size=20, gap=6)
e.ex("B1", "完成句子", "7", "The regular season ends on April 7, 2027.",
    "CBA常规赛10月16日开打，到2027年4月___日结束。", instr="Fill in", size=20, gap=6)
e.ex("B1", "完成句子", "178", "178 km of runs in Chongli.",
    "崇礼雪道总长___公里。", instr="Fill in", size=20, gap=6)
e.ex("B1", "完成句子", "56", "Yabuli links three mountains, 56 runs.",
    "亚布力三山联网，有___条雪道。", instr="Fill in", size=20, gap=6)
e.head("C　读赛程　Schedule work", 25)
e.glossline("Read the schedule on page 4.")
e.ex("B1", "完成句子", "8", "Round 11 starts on Dec 8.",
    "第11轮第一天，在12月___日星期二。", instr="Fill in", size=20, gap=6)
e.ex("B1", "完成句子", "10", "Tianjin vs Liaoning is on Dec 10.",
    "天津对辽宁，在12月___日星期四。", instr="Fill in", size=20, gap=6)
e.ex("B1", "完成句子", "11", "Guangdong vs Xinjiang is on Dec 11.",
    "广东对新疆，在12月___日星期五。", instr="Fill in", size=20, gap=6)
e.ex("B1", "完成句子", "7点35分", "The Dec 12 games start at 19:35.",
    "12月12日的比赛，晚上___开始。", instr="Fill in", size=20, gap=6)
e.head("D　词语配对　Matching", 25)
e.match_set("B1", "词汇配对",
    ["常规赛", "升降级", "客场", "开板"],
    ["滑雪场冬天开始营业",
        "一个赛季里每周都打的比赛",
        "成绩好的升级，成绩差的降级",
        "到别人的主场去打比赛"],
    ["b", "c", "d", "a"],
    ["常规赛 = the regular season, b", "升降级 = promotion and relegation, c", "客场 = an away game, d", "开板 = a ski resort opens, a"],
    instr="Match the words")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-tiyu.svg")
print("P4 saved, exercises so far:", len(REG))
