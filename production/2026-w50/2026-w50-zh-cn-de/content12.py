# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-de/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · 头版 (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 7　第7号", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "每周读中文　ECHTES CHINESISCH LESEN, JEDE WOCHE", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月7日—12月13日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "简体中文版　VOL.7　大雪到了　采冰节　四六级", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "给学中文的人的周报 — DAS ECHTE CHINA LESEN, AUF CHINESISCH", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
# pairing badge: which text, which explanation language, which reader
# (left-aligned so it clears the moth centred on the masthead rule)
p.text(MX, 434, "CHINESISCHER TEXT　ERKLÄRUNGEN AUF DEUTSCH", 14, "sans", True, OLIVE)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "大雪到了", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "12月7日星期一，大雪；第7届采冰节在松花江启幕。", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "节气×冰雪×考试", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Sonnenperiode, Eis und Schnee, Prüfungen　siehe Seiten 2, 3 und 5", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "头条　Schlagzeile", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "大雪到了，采冰开始了", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Lucerna-Redaktion　Leseniveau A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("大雪是二十四节气里第21个，冬天的第3个。12月7日星期一，大雪到了。这一天，第7届哈尔滨采冰节在松花江边启幕：非遗展演、「头冰出水」，再现千年采冰习俗。雪，从江里来。")
f.para("采冰节是哈尔滨冰雪季的开场。今年，冰雪季安排了100多项冰雪主题活动、30多项重点活动，还有十大精品线路。12月中旬，第28届哈尔滨冰雪大世界开园，园区125万平方米，是历届最大的一次。")
f.para("今年的冰雪大世界第一次和华特迪士尼（中国）合作，《冰雪奇缘》的冰雪雕塑第一次来到中国。第42届哈尔滨国际冰雪节请瑞士做主宾国，瑞士西庸城堡、缅甸仰光大金塔、沈阳故宫大政殿、杭州西湖印象、南昌滕王阁，都要变成冰做的建筑。")
f.para("冰雪大世界还要再等一等。12月7日，先看采冰：采冰人把江里的冰切成一块一块，运到岸上，再雕成冰灯、冰滑梯。松花江的冰，又清又硬，是做冰雕最好的材料。")
f.para("这一周，天气先暖和，再降温。11月30日到12月9日，全国大部气温偏高2到5℃，南方偏高超过8℃；12月5日之后，一股较强冷空气来了，中东部降温4到8℃，有的地方降温10到12℃，还伴着大风。")
f.para("这一周还有三件大事：12月9日星期三，考研准考证预计开放下载；12月10日星期四，诺贝尔奖在斯德哥尔摩颁奖；12月12日星期六，四六级笔试、双十二、《偷偷藏不住》上映，三件事撞在同一天。")
f.para("这是《Lucerna》简体中文版第7号。每周，我们用简单的中文，带你读真正的中国新闻。欢迎你！")
f.gloss("dàxuě 大雪 — Großer Schnee, die 21. Sonnenperiode · cǎibīng 采冰 — Eis aus dem Fluss holen · bīngdiāo 冰雕 — eine Eisskulptur.")
f.box("数字看本周　Diese Woche in Zahlen", [
    ("7. Dezember, Montag — 大雪；第7届采冰节启幕", "serif", False, INK, 20, 1.35),
    ("125万平方米 — 冰雪大世界，历届最大", "serif", False, INK, 20, 1.35),
    ("9. Dezember, Mittwoch — 考研准考证预计开放", "serif", False, INK, 20, 1.35),
    ("10. Dezember, Donnerstag — 诺贝尔奖颁奖", "serif", False, INK, 20, 1.35),
    ("12. Dezember, Samstag — 四六级 + 双十二 + 电影", "serif", False, INK, 20, 1.35),
])
f.head("即学即练　Gleich üben", 25)
f.ex("A2", "完成句子", "大雪", "dàxuě — Großer Schnee, die 21. Sonnenperiode.",
     "___是二十四节气里的第21个。", instr="Lücke ausfüllen", size=20.5, gap=6)
f.ex("A2", "完成句子", "7", "Das 7. Eiserntefest beginnt am 7. Dezember.",
     "第___届采冰节在12月7日启幕。", instr="Lücke ausfüllen", size=20.5, gap=6)
f.ex("A2", "完成句子", "万", "Die Eis- und Schneewelt: 1,25 Millionen m².",
     "冰雪大世界有125___平方米。", instr="Lücke ausfüllen", size=20.5, gap=6)
f.ex("A2", "完成句子", "9", "Master-Zulassungskarten ab ca. 9. Dezember.",
     "考研准考证预计12月___日开放下载。", instr="Lücke ausfüllen", size=20.5, gap=6)
f.ex("A2", "完成句子", "10", "Nobelpreise: Verleihung am 10. Dezember in Stockholm.",
     "诺贝尔奖12月___日在斯德哥尔摩颁奖。", instr="Lücke ausfüllen", size=20.5, gap=6)
f.ex("A2", "完成句子", "12", "Die schriftliche CET ist am Samstag, dem 12. Dezember.",
     "四六级笔试在12月___日星期六。", instr="Lücke ausfüllen", size=20.5, gap=6)
f.end_report()

# ---- this-week calendar box (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 770, fill=BOX)
p.text(gx + 22, gy + 40, "本周日历　Diese Woche", 25, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "12月7日—12月13日　7.–13. Dez.", 22, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Was diese Woche passiert", 19, "sans", False, GREY)
topics = [
    "周一 12月7日 — 大雪；第7届采冰节启幕",
    "周二 12月8日 — CBA：山东对广厦",
    "周三 12月9日 — 考研准考证预计开放下载",
    "周四 12月10日 — 诺贝尔奖颁奖（斯德哥尔摩）",
    "周五 12月11日 — CBA：广东对新疆",
    "周六 12月12日 — 四六级笔试；双十二；《偷偷藏不住》上映",
    "周日 12月13日 — 这一周的最后一天",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
p.para(gx + 22, byy + 12, "Redaktionsschluss: 30. November. CBA-Ergebnisse (4.–6. Dez.) und Filmreaktionen (5. Dez.): TO-FILL, vor dem 7. Dez. ergänzt. Alle Zeiten Pekinger Zeit.", 18.5, "sans", False, GREY, gw - 44, 1.35)

# ---- contents (col 3) ----
sy = 1370
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "本期目录　Inhalt", 24, "sans", True, OLIVE)
som = [
    ("2版", "流感换了主角，冬天怎么过", "A2→B1"),
    ("3版", "大圣上映了，诺贝尔发奖了", "A2→B1"),
    ("4版", "CBA连打客场，滑雪季", "B1"),
    ("5版", "12月12日，考完试的那一天", "B1"),
    ("6版", "冬天怎么读预报", "B2"),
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
p.text(gx, my + 24, "本周词　Wort der Woche", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.para(gx, my + 76, "「采冰」 cǎibīng — Eis ernten. 采冰人把江里的冰切下来，做成冰雕。", 21.5, "serif", False, INK, gw, 1.4)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "ice.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "哈尔滨冰雪节的雪教堂（资料图）。冰做的房子，晚上亮起灯来，更好看。",
        "Photo: Rincewind42 — CC BY 2.0 (Wikimedia Commons)")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-week")
f2.head("大雪之后，冬至就来了", 25)
f2.para("大雪在12月7日，冬至在12月22日星期二。大雪期间是12月7日到21日，冬至一到，就开始数九寒天了。大雪这天先记住：节气一个一个来，冬天一步一步深。", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "快讯　Kurzmeldungen", 24, "sans", True, OLIVE)
brefs = [
    ("天气", "这一周先暖和，再降温。12月5日后降温4到8℃。（第6版）"),
    ("电影", "12月5日，《西游记之真假美猴王》上映，首周末票房待补填。（第3版）"),
    ("CBA", "12月6日，辽宁对广东，赛果待补填。（第4版）"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "闪电问答　Blitzquiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lies Seite 1 und wähle　答案见第8版", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "单选", "C", "Großer Schnee ist die 21. Sonnenperiode.",
      "大雪是二十四节气里的第几个？ A. 第3个 · B. 第12个 · C. 第21个", size=21)
qf.ex("A2", "单选", "B", "Das Eiserntefest beginnt am Songhua-Fluss.",
      "第7届采冰节在哪里启幕？ A. 长江边 · B. 松花江边 · C. 黄河边", size=21)
qf.ex("A2", "单选", "A", "Die Eis- und Schneewelt: 1,25 Millionen m².",
      "冰雪大世界今年有多大？ A. 125万平方米 · B. 12万平方米 · C. 1万平方米", size=21)
qf.ex("A2", "单选", "C", "Master-Zulassungskarten ab ca. 9. Dezember.",
      "考研准考证预计哪天开放下载？ A. 12月1日 · B. 12月20日 · C. 12月9日", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-touiban.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · 生活 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Leben", "Lucerna", "Level A2→B1　流感换了主角　冬天怎么过　Grippe & Winter")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("流感换了主角，冬天怎么过？", 32)
f.byline("Lucerna-Redaktion　Leseniveau A2 → B1")
f.para("每年11月到第二年3月，是流感高发季。今年，三种流感毒株同时活跃：甲型H1N1、甲型H3N2，还有乙型维多利亚系。")
f.para("中国疾控中心11月26日发布了最新一周的监测：第47周（11月16日到22日），全国检出流感阳性样本里，甲型H1N1占65.0%，甲型H3N2占9.7%，乙型维多利亚系占25.3%。全国流感活动整体处于中流行水平，南北方省份的阳性率都在上升。")
f.para("换了主角，是什么意思？10月的时候，H3N2占上风；到了11月，H1N1一路走高，成了主流优势毒株。5到14岁的孩子，检测阳性率比其他年龄组都高。")
f.para("得过一次，还会再得吗？会。三种毒株之间，交叉保护很弱：得了H1N1，不等于不得H3N2；得了甲流，也不等于不得乙流。同一个流行季，一个人可能先后感染不同的毒株。")
f.para("怎么办？中疾控说：及时主动接种疫苗，做好多病同防。疫苗打完，一般2到4周才产生保护用的抗体，整个流行季都可以接种。咳嗽、打喷嚏的时候，用纸巾、毛巾或者手肘遮住口鼻；勤洗手，人多的地方戴口罩。")
f.gloss("dúzhū 毒株 — ein Virusstamm · yángxìnglǜ 阳性率 — die Positivrate · jiāochā bǎohù 交叉保护 — Kreuzschutz · shuàn 涮 — dünne Scheiben in kochendem Wasser garen.")
f.head("大雪之后，吃什么、穿什么", 25)
f.para("大雪一到，北方人讲究吃热的：北京涮羊肉，羊肉片往开水里一涮，蘸着调料吃。南方没有暖气，靠空调、电热毯、热水袋，还有热食：汤圆、热汤。先看预报，再加衣服，南北方都一样。")
f.para("供暖已经进入第四周：11月15日，北方全面开始供暖。12月5日之后，冷空气来了，中东部降温4到8℃，有的地方降温10到12℃，还伴着大风。天越冷，越要吃热的、穿暖的。")
f.box("Übungsbeispiel　练习例子", [
    ("流感季：先打疫苗，再出门。", "serif", False, INK, 20, 1.35),
    ("得过一次流感，还会再得另一种。", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: flu image + facts + 你呢 (sequential, measured)
ix = COLX[3]
image(p, "flu.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "护士给孩子接种鼻喷流感疫苗（资料图）。打疫苗，是防流感最简单的办法。",
              "Photo: CDC / Douglas Jordan — Public domain (Wikimedia Commons)")
facts = ["65.0% — 阳性样本里H1N1的占比",
         "5–14岁 — 阳性率最高的年龄组",
         "2–4周 — 疫苗产生抗体的时间",
         "11月15日 — 北方全面供暖"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "你知道吗　Wusstest du?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？你打过流感疫苗吗？大雪之后，你吃什么、穿什么？写两句中文寄来。来信持续征集，收到就登。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Und du? Hast du dich gegen Grippe impfen lassen? Was isst und trägst du nach dem Großen Schnee? Schreib zwei Sätze auf Chinesisch — Leserbriefe willkommen, wir drucken echte ab.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Und du? Hast du dich gegen Grippe impfen lassen? Was isst und trägst du nach dem Großen Schnee? Schreib zwei Sätze auf Chinesisch — Leserbriefe willkommen, wir drucken echte ab.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- word strip ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "冬天词语卡　Winterwörter", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Vier Wörter für die kalte Jahreszeit", 20, "sans", False, GREY, anchor="end")
words = [
    ("流感", "liúgǎn · die Grippe, Influenza", "die Grippesaison ist da"),
    ("毒株", "dúzhū · ein Virusstamm", "drei Stämme auf einmal"),
    ("接种", "jiēzhòng · sich impfen lassen", "wer soll zuerst?"),
    ("涮", "shuàn · in kochendem Wasser garen", "Hotpot nach dem Großen Schnee"),
]
for i, (t, lab, en) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, en, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 222, "Merk dir den Satz: 「天冷了，出门要加衣服。」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Übungen", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　读一读选一选　Lesen & wählen", 25)
e.glossline("Lies Seite 2 und wähle die beste Antwort.")
e.ex("A2", "单选", "B", "Drei Grippestämme sind dieses Jahr gleichzeitig aktiv.",
     "今年流感有什么不一样？ A. 只有一种毒株 · B. 三种毒株同时活跃 · C. 没有毒株", size=20, gap=6)
e.ex("A2", "单选", "A", "H1N1 macht 65,0 % der grippepositiven Proben aus.",
     "最新一周，H1N1占阳性样本的多少？ A. 65.0% · B. 9.7% · C. 25.3%", size=20, gap=6)
e.ex("A2", "单选", "C", "Die 5- bis 14-Jährigen haben die höchste Positivrate.",
     "哪个年龄组阳性率最高？ A. 60岁以上 · B. 0到4岁 · C. 5到14岁", size=20, gap=6)
e.ex("B1", "单选", "B", "Der Kreuzschutz zwischen den Stämmen ist schwach.",
     "得了H1N1，还会得H3N2吗？ A. 不会，交叉保护很强 · B. 会，交叉保护很弱 · C. 不会，毒株只有一种", size=20, gap=6)
e.ex("A2", "单选", "A", "Es dauert 2–4 Wochen, bis sich Antikörper bilden.",
     "疫苗打完，多久产生抗体？ A. 2到4周 · B. 2到4天 · C. 2到4个月", size=20, gap=6)
e.head("B　词语填空　Wortlücken", 25)
e.glossline("Fülle jede Lücke mit dem richtigen Wort.")
e.ex("A2", "完成句子", "毒株", "dúzhū — ein Virusstamm; drei Stämme auf einmal.",
     "今年三种流感___同时活跃。", instr="Ergänzen", size=20, gap=6)
e.ex("A2", "完成句子", "65.0", "H1N1 macht 65,0 % der grippepositiven Proben aus.",
     "全国检出流感阳性样本里，甲型H1N1占___%。", instr="Ergänzen", size=20, gap=6)
e.ex("A2", "完成句子", "14", "Die 5- bis 14-Jährigen haben die höchste Positivrate.",
     "5到___岁的孩子，阳性率最高。", instr="Ergänzen", size=20, gap=6)
e.ex("A2", "完成句子", "15", "Am 15. Nov. begann die Heizung im ganzen Norden.",
     "北方供暖在11月___日全面开始。", instr="Ergänzen", size=20, gap=6)
e.ex("B1", "完成句子", "涮", "shuàn — dünne Scheiben in kochendem Wasser garen.",
     "北京大雪时节讲究吃___羊肉。", instr="Ergänzen", size=20, gap=6)
# Keep the C header with its exercises: if <420px remain in this column
# (header + gloss + first exercise), start the section in the next column
# instead of orphaning the header at the column bottom (W48 D6 fix).
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("C　数字与日期　Zahlen", 25)
e.glossline("Antworte mit Daten und Zahlen von Seite 2.")
e.ex("A2", "完成句子", "9.7", "H3N2 macht 9,7 % der grippepositiven Proben aus.",
     "甲型H3N2占阳性样本的___%。", instr="Ergänzen", size=20, gap=6)
e.ex("A2", "完成句子", "25.3", "B (Victoria) macht 25,3 % der grippepositiven Proben aus.",
     "乙型维多利亚系占阳性样本的___%。", instr="Ergänzen", size=20, gap=6)
e.ex("B1", "完成句子", "22", "Die Woche 47 läuft vom 16. bis 22. November.",
     "第47周是11月16日到___日。", instr="Ergänzen", size=20, gap=6)
e.ex("A2", "完成句子", "4", "Nach dem 5. Dezember fällt die Temperatur um 4–8 ℃.",
     "12月5日之后，中东部降温___到8℃。", instr="Ergänzen", size=20, gap=6)
# Keep the D header with its matching set: if <420px remain in this column,
# start the section in the next column (W48 D7 fix).
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("D　词语配对　Zuordnen", 25)
e.match_set("A2", "词汇配对",
            ["流感", "毒株", "接种", "涮"],
            ["去打疫苗这个动作",
             "冬天容易得的病，会发烧、咳嗽",
             "把肉片放进开水里烫一下",
             "一种病毒的不同样子"],
            ["b", "d", "a", "c"],
            ["流感 = die Grippe, b", "毒株 = ein Virusstamm, d", "接种 = sich impfen lassen, a", "涮 = in kochendem Wasser garen, c"],
            instr="Ordne die Wörter zu")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-shenghuo.svg")
print("P2 saved, exercises so far:", len(REG))
