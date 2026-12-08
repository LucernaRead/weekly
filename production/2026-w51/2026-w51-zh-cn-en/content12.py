# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-en/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · 头版 (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 8　No. 8", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "READ REAL CHINESE, EVERY WEEK", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "December 14–20, 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SIMPLIFIED CHINESE WEEKLY　VOL.8　AVENGERS 5　EXAMS　ICE WORLD", 36, "serif", True, OLIVE, anchor="middle", spacing=4.0)
p.text(975, 372, "THE WEEKLY FOR LEARNERS OF CHINESE — READ THE REAL CHINA, IN CHINESE", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
# pairing badge: which text, which explanation language, which reader
# (left-aligned so it clears the moth centred on the masthead rule)
p.text(MX, 434, "SIMPLIFIED CHINESE TEXT　EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS", 14, "sans", True, OLIVE)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "复联5来了", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Wednesday, Dec 16 — opens in mainland China, two days ahead of the world.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "AVENGERS × EXAMS × ICE", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Avengers, exams & ice　see pages 2, 3 and 5", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "头条　Top story", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "复联5来了，预售破亿", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Lucerna editors　Reading level A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("《复仇者联盟5：毁灭之日》12月16日星期三，在内地上映，比北美早两天。这一天，全国的电影院都要热闹起来了。")
f.para("电影还没上映，票已经卖疯了：12月4日开预售，影迷提前12天抢票，有的场次开票就“秒没”。截至12月5日晚上9点06分，内地预售票房突破1亿元。")
f.para("七年前，《复仇者联盟4》在内地拿下44.06亿元票房，冲上内地票房总榜第3名。七年过去了，喜欢复联的人，还是那么多。")
f.para("复联的故事，从2008年《钢铁侠》开始，拍了快20年。很多影迷，是从小看到大的：小时候看钢铁侠，长大了看复联5。一部电影，也是一代人的青春。")
f.para("复联5是贺岁档最能打的一张牌：贺岁档从11月27日到12月31日，近70部影片定档，总票房已经超过3亿元。12月12日上映的《偷偷藏不住》正在热映；12月31日跨年夜，《沙丘3》压轴。")
f.para("贺岁档里，不只有复联5：《偷偷藏不住》讲两个年轻人的暗恋；《马兰花开的声音》取材冬奥开闭幕式背后的留守儿童；演唱会电影《五月天5525大电影》，也在贺岁档等你。")
f.para("这一周还有三件大事：12月18日星期五，麦芒50手机开售；12月19日星期六到20日星期日，考研初试；12月20日星期日，腾讯视频星光大赏在海口举行。")
f.para("这是《Lucerna》简体中文版第8号。每周，我们用简单的中文，带你读真正的中国新闻。欢迎你！")
f.gloss("yùshòu 预售 — tickets on advance sale · hè suì dàng 贺岁档 — the New Year film season · miǎo méi 秒没 — sold out in seconds.")
f.box("数字看本周　This week in numbers", [
    ("Dec 16, Wednesday — 《复联5》内地首映", "serif", False, INK, 20, 1.35),
    ("1亿元 — 预售票房（截至12月5日21:06）", "serif", False, INK, 20, 1.35),
    ("44.06亿元 — 《复联4》内地票房", "serif", False, INK, 20, 1.35),
    ("Dec 19–20 — 考研初试", "serif", False, INK, 20, 1.35),
    ("Dec 20, Sunday — 星光大赏（海口）", "serif", False, INK, 20, 1.35),
])
f.box("贺岁档片单　Coming soon", [
    ("《偷偷藏不住》 — 12月12日，正在热映", "serif", False, INK, 20, 1.35),
    ("《沙丘3》 — 12月31日，跨年夜", "serif", False, INK, 20, 1.35),
    ("《五月天5525大电影》 — 12月31日，跨年夜", "serif", False, INK, 20, 1.35),
])
f.head("即学即练　Try it now", 25)
f.ex("A2", "Sentence completion", "16", "Avengers 5 opens in mainland China on Dec 16.",
     "《复仇者联盟5》12月___日上映。", instr="Fill in the blank", size=20.5, gap=6)
f.ex("A2", "Sentence completion", "两", "Two days earlier than North America.",
     "《复联5》比北美早___天上映。", instr="Fill in the blank", size=20.5, gap=6)
f.ex("A2", "Sentence completion", "1", "Presales passed ¥100 million by Dec 5, 21:06.",
     "截至12月5日21:06，预售票房突破___亿元。", instr="Fill in the blank", size=20.5, gap=6)
f.ex("A2", "Sentence completion", "44.06", "Avengers 4 made ¥4.406 billion in mainland China.",
     "《复联4》在内地拿下___亿元票房。", instr="Fill in the blank", size=20.5, gap=6)
f.ex("A2", "Sentence completion", "31", "The New Year season runs Nov 27–Dec 31.",
     "贺岁档从11月27日到12月___日。", instr="Fill in the blank", size=20.5, gap=6)
f.ex("A2", "Sentence completion", "20", "The postgraduate exam is Dec 19–20.",
     "考研初试在12月19日到___日举行。", instr="Fill in the blank", size=20.5, gap=6)
f.end_report()

# ---- this-week calendar box (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 770, fill=BOX)
p.text(gx + 22, gy + 40, "本周日历　This week", 25, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "Dec 14–20", 22, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "What happens this week", 19, "sans", False, GREY)
topics = [
    "周一 12月14日 — 雪橇世界杯开赛（延庆）；CBA一周七赛日开始",
    "周二 12月15日 — CBA：第二阶段继续，每天都有比赛",
    "周三 12月16日 — 《复联5》内地首映",
    "周四 12月17日 — CBA：第二阶段继续",
    "周五 12月18日 — 麦芒50开售；CBA：天津对北京",
    "周六 12月19日 — 考研初试第一天",
    "周日 12月20日 — 考研初试第二天；星光大赏（海口）；CBA：北京对辽宁",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
p.para(gx + 22, byy + 12, "Press time: Dec 7. Esports finals end Dec 13; Ice and Snow World opening date TBC — results to be filled before press time. All times Beijing time.", 18.5, "sans", False, GREY, gw - 44, 1.35)

# ---- contents (col 3) ----
sy = 1370
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "本期目录　Contents", 24, "sans", True, OLIVE)
som = [
    ("2版", "冰雪大世界开园在即，AI手机", "A2→B1"),
    ("3版", "中餐申遗成功，星光大赏来了", "A2→B1"),
    ("4版", "雪橇世界杯，CBA一周七赛日", "B1"),
    ("5版", "考研初试，这个周末", "B1"),
    ("6版", "考研人数：三连降后回升", "B2"),
    ("7版", "词语精讲", "A2→B2"),
    ("8版", "测验与答案", "全部"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 18, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- word of the week (col 3) ----
my = 1710
p.text(gx, my + 24, "本周词　Word of the week", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.para(gx, my + 76, "「预售」 yùshòu — tickets on advance sale. Buy before the film opens — that is 预售。", 21.5, "serif", False, INK, gw, 1.4)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "cinema.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "电影院的大厅（资料图）。12月16日，《复联5》来了，先买票，再看电影。",
        "Photo: Joe Mabel — CC BY-SA 3.0 (Wikimedia Commons)")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-week")
f2.head("贺岁档的跨年夜", 25)
f2.para("12月31日星期四是跨年夜，《沙丘3》压轴上映，五月天5525大电影也在同一天。跨年夜看电影，是今年的新过法。先看《复联5》，再等跨年夜。", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "快讯　Briefs", 24, "sans", True, OLIVE)
brefs = [
    ("电影", "12月12日，《偷偷藏不住》正在热映。（第3版）"),
    ("考研", "347万人报名，比去年多4万。（第5、6版）"),
    ("冰雪", "冰雪大世界预计12月中旬开园，确切日期等公告。（第2版）"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "闪电问答　Quick quiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Read page 1 and choose", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Multiple choice", "C", "Avengers 5 opens in mainland China on Dec 16.",
      "《复联5》内地哪天上映？ A. 12月14日 · B. 12月20日 · C. 12月16日", size=21)
qf.ex("A2", "Multiple choice", "A", "Two days earlier than North America.",
      "《复联5》比北美早几天上映？ A. 两天 · B. 七天 · C. 十二天", size=21)
qf.ex("A2", "Multiple choice", "B", "Presales passed ¥100 million by Dec 5, 21:06.",
      "截至12月5日21:06，预售票房突破多少？ A. 1千万元 · B. 1亿元 · C. 44亿元", size=21)
qf.ex("A2", "Multiple choice", "C", "The postgraduate exam is Dec 19–20.",
      "考研初试在哪两天？ A. 12月14–15日 · B. 12月16–17日 · C. 12月19–20日", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-touiban.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · 生活 (A2→B1) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Life", "Lucerna", "Level A2→B1　Ice & AI phones")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("冰雪大世界开园在即，去哈尔滨吗？", 32)
f.byline("Lucerna editors　Reading level A2 → B1")
f.para("第28届哈尔滨冰雪大世界，马上就要开园了。今年的园区125万平方米，是历届最大的一次；用冰用雪40万立方米，冰雪建筑超过1000座，冰滑道大约100条。")
f.para("今年第一次有了冰雪迪士尼专区：《冰雪奇缘》的冰雪雕塑，第一次来到哈尔滨。西区还新增了一条400米长的冰滑梯。")
f.para("门票已经开始卖了：12月4日，官方公布标准票328元一张；12月6日上午9点，预售开始。注意：预售只卖12月24日以后入园的票。开园的具体日期，官方还没公布，只说预计12月中旬——想在12月24日之前去，要等后面的公告。")
f.para("开园和开幕式不是同一天：1月5日是第43届哈尔滨国际冰雪节的开幕式，是全市的节庆开幕，不是园区的开园日。两个日子，别弄混了。")
f.para("冰雪季早就开始了：11月6日，亚布力滑雪场开板；11月19日，中国雪乡开园。12月7日，第7届哈尔滨采冰节在松花江启幕，采冰人把江里的冰切下来，运到岸上，雕成冰灯、冰滑梯。")
f.para("去哈尔滨之前，先看三件事：开园公告、门票日期、天气预报。票要实名买，衣服要穿够。")
f.gloss("kāiyuán 开园 — (of a park) to open · yùshòu 预售 — advance sale · bīngdiāo 冰雕 — an ice sculpture · kāibǎn 开板 — (of a ski resort) to open for the season.")
f.head("AI手机走进了日常生活", 25)
f.para("这一周，手机也有新消息：华为大折叠Mate X8已经开售，12999元起；12月18日星期五，麦芒50开售，8800mAh大电池，还有AI通话防诈。")
f.para("AI手机不是一个新词了：2026年，AI终端已经上市400多款，全年卖了1200多万台。从会场里的词，到手里的手机，AI越走越近了。")
f.box("Practice example　练习例子", [
    ("去哈尔滨之前，先看开园公告。", "serif", False, INK, 20, 1.35),
    ("开园和开幕式，不是同一天。", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: ice image + facts + 你呢 (sequential, measured)
ix = COLX[3]
image(p, "ice2.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "哈尔滨冰雪大世界（资料图，2009年）。冰做的房子，晚上亮起灯来，更好看。",
              "Photo: Rincewind42 — CC BY 2.0 (Wikimedia Commons)")
facts = ["125万平方米 — 冰雪大世界，历届最大",
         "40万立方米 — 用冰用雪",
         "328元 — 标准票（12月4日公布）",
         "12月6日 9:00 — 预售开始"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "你知道吗　Did you know?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？你去过哈尔滨吗？冬天，你最想去哪里玩？写两句中文寄来。来信持续征集，收到就登。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("And you? Have you been to Harbin? In winter, where do you most want to go? Write two sentences in Chinese — letters welcome, we print real ones.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　And you?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "And you? Have you been to Harbin? In winter, where do you most want to go? Write two sentences in Chinese — letters welcome, we print real ones.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- word strip ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "冰雪词语卡　Ice & snow words", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Four words for the ice season", 20, "sans", False, GREY, anchor="end")
words = [
    ("开园", "kāiyuán · a park opens", "the park opens soon"),
    ("预售", "yùshòu · advance sale", "tickets before opening"),
    ("冰雕", "bīngdiāo · an ice sculpture", "made from river ice"),
    ("滑梯", "huátī · a slide", "a 400-metre ice slide"),
]
for i, (t, lab, en) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, en, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 222, "Remember the sentence: 「去之前，先看公告。」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　读一读选一选　Read & choose", 25)
e.glossline("Read page 2 and choose the best answer.")
e.ex("A2", "Multiple choice", "B", "The Ice and Snow World covers 1.25 million m², the biggest yet.",
     "第28届冰雪大世界有多大？ A. 12万平方米 · B. 125万平方米 · C. 1万平方米", size=20, gap=6)
e.ex("A2", "Multiple choice", "A", "A Disney Frozen zone, the first in Harbin.",
     "今年冰雪大世界第一次有了什么？ A. 冰雪迪士尼专区 · B. 雪花摩天轮 · C. 室内冰雪馆", size=20, gap=6)
e.ex("A2", "Multiple choice", "B", "Presales opened Dec 6, 9:00.",
     "预售从哪天开始？ A. 12月4日 · B. 12月6日 · C. 12月24日", size=20, gap=6)
e.ex("B1", "Multiple choice", "B", "Jan 5 is the Ice and Snow Festival opening ceremony, not the park opening.",
     "1月5日是什么日子？ A. 冰雪大世界开园日 · B. 第43届冰雪节开幕式 · C. 采冰节", size=20, gap=6)
e.ex("A2", "Multiple choice", "B", "Maimang 50 goes on sale Dec 18.",
     "麦芒50哪天开售？ A. 12月16日 · B. 12月18日 · C. 12月20日", size=20, gap=6)
e.head("B　词语填空　Word blanks", 25)
e.glossline("Fill each blank with the right word.")
e.ex("A2", "Sentence completion", "125", "The park covers 1.25 million m².",
     "今年的园区有___万平方米，是历届最大的一次。", instr="Fill in", size=20, gap=6)
e.ex("A2", "Sentence completion", "40", "400,000 m³ of ice and snow.",
     "冰雪大世界用冰用雪___万立方米。", instr="Fill in", size=20, gap=6)
e.ex("A2", "Sentence completion", "328", "Standard ticket ¥328.",
     "标准票___元一张。", instr="Fill in", size=20, gap=6)
e.ex("A2", "Sentence completion", "24", "Presales cover entry from Dec 24.",
     "预售只卖12月___日以后入园的票。", instr="Fill in", size=20, gap=6)
e.ex("B1", "Sentence completion", "1200", "Over 12 million AI devices sold in 2026.",
     "2026年，AI终端全年卖了___多万台。", instr="Fill in", size=20, gap=6)
# Keep the C header with its exercises: if <420px remain in this column
# (header + gloss + first exercise), start the section in the next column
# instead of orphaning the header at the column bottom (W48 D6 fix).
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("C　数字与日期　Numbers", 25)
e.glossline("Answer with dates and numbers from page 2.")
e.ex("A2", "Sentence completion", "400", "A new 400-metre ice slide in the west zone.",
     "西区新增的冰滑梯有___米长。", instr="Fill in", size=20, gap=6)
e.ex("A2", "Sentence completion", "11", "Yabuli opened Nov 6.",
     "亚布力滑雪场___月6日开板。", instr="Fill in", size=20, gap=6)
e.ex("A2", "Sentence completion", "19", "China Snow Town opened Nov 19.",
     "中国雪乡11月___日开园。", instr="Fill in", size=20, gap=6)
e.ex("A2", "Sentence completion", "12999", "Mate X8 from ¥12,999.",
     "华为Mate X8售价___元起。", instr="Fill in", size=20, gap=6)
# Keep the D header with its matching set: if <420px remain in this column,
# start the section in the next column (W48 D7 fix).
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("D　词语配对　Matching", 25)
e.match_set("A2", "Vocabulary matching",
            ["开园", "预售", "冰雕", "开板"],
            ["电影还没上映，先把票买好",
             "公园冬天开始营业",
             "用冰做成的雕塑",
             "滑雪场冬天开始营业"],
            ["b", "a", "c", "d"],
            ["开园 = a park opens, b", "预售 = advance sale, a", "冰雕 = an ice sculpture, c", "开板 = a ski resort opens, d"],
            instr="Match the words")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-shenghuo.svg")
print("P2 saved, exercises so far:", len(REG))
