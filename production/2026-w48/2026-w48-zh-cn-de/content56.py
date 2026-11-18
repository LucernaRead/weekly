# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-de/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 青年 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Jugend", "Lucerna", "Level B1　黑五来了　Black Friday & Einkaufen im Ausland")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("黑五来了，买什么好？", 32)
f.byline("Lucerna-Redaktion　Leseniveau B1")
f.para("11月27日星期五，是黑五。黑五是美国的购物节，感恩节后的第一天。可是现在，中国也有黑五：买进口货的人，都等着这一天。")
f.para("中国的黑五，主要买进口货：天猫国际、京东国际这些跨境平台，卖外国的东西；海淘，就是自己去外国网站买；代购，就是请别人帮你买。黑五买进口货，平时买不到的东西，这几天便宜一点。")
f.para("敦煌网的黑五大促，11月23日到30日是正式期，11月23日到27日是主峰。可是，好价不一定在黑五当天：有的东西，双11就卖完了；有的东西，要等到黑五周才放出来。")
f.para("买之前，先看三件事：价格是不是真的便宜了？退货难不难？跨境买东西，单次不能超过5000元，一年不能超过26000元。东西到了，先打开看一看，再确认收货。")
f.para("黑五和双11不一样：双11主要买国内的东西，黑五主要买进口的东西。两个日子离得近，别在错的时间下单，也别为了便宜买不需要的东西。")
f.gloss("hēiwǔ 黑五 — Black Friday · hǎitáo 海淘 — auf ausländischen Seiten einkaufen · dàigòu 代购 — ein Einkaufsvermittler, über einen Vermittler einkaufen · kuàjìng 跨境 — grenzüberschreitend.")
f.head("黑五，怎么买", 25)
f.para("先列清单，再比价格：想买的东西，先写下来；再看一看，双11多少钱，黑五多少钱。便宜了，再买；没便宜，就不买。买之前先看退货规则，别等东西到了才后悔。")
f.box("这一周的高频词　Wörter der Woche", [
    ("海淘 — 自己去外国网站买东西。", "serif", False, INK, 20, 1.35),
    ("代购 — 请别人帮你买，要先看清楚。", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: locker + black friday dates + 你呢
ix = COLX[3]
image(p, "locker.jpg", ix, 200, CW, 220)
cy3 = caption(p, ix, 420, CW, "快递柜（资料图）。黑五买的东西到了，先看取件码，再去快递柜拿。",
              "Foto: Map hobby — CC0 (Wikimedia Commons)")
facts = ["11月27日 — 黑五，星期五",
         "11月30日 — 网一，星期一",
         "11月23日—30日 — 黑五正式期",
         "5000元 — 跨境单次上限",
         "26000元 — 跨境一年上限"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "黑五小日历　Black-Friday-Termine", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？黑五你会买什么？双11你买了什么？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Und du? Was kaufst du am Black Friday? Was hast du am Double 11 gekauft? Schreib zwei Sätze auf Chinesisch.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Und du? Was kaufst du am Black Friday? Was hast du am Double 11 gekauft? Schreib zwei Sätze auf Chinesisch.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Übungen", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　读一读选一选　Lesen & wählen", 25)
e.glossline("Lies Seite 5 und wähle die beste Antwort.")
e.ex("B1", "单选", "A", "Black Friday ist am 27. Nov., einem Freitag.",
     "黑五在哪天？ A. 11月27日 · B. 11月30日 · C. 11月23日", size=20, gap=6)
e.ex("B1", "单选", "A", "In China ist Black Friday vor allem für Importwaren da.",
     "中国的黑五，主要买什么？ A. 进口货 · B. 国内的东西 · C. 二手书", size=20, gap=6)
e.ex("B1", "单选", "A", "海淘 heißt: selbst auf ausländischen Seiten einkaufen.",
     "「海淘」是什么意思？ A. 自己去外国网站买 · B. 请别人帮你买 · C. 在楼下买", size=20, gap=6)
e.ex("B1", "单选", "A", "Pro Bestellung höchstens 5.000 Yuan.",
     "跨境买东西，单次不能超过多少？ A. 5000元 · B. 26000元 · C. 500元", size=20, gap=6)
e.ex("B1", "单选", "A", "Double 11 ist vor allem für Waren aus dem Inland; Black Friday für Importe.",
     "黑五和双11有什么不一样？ A. 黑五主要买进口货 · B. 黑五主要买国内的东西 · C. 没有不一样", size=20, gap=6)
e.head("B　词语填空　Wortlücken", 25)
e.glossline("Fülle jede Lücke mit dem richtigen Wort.")
e.ex("B1", "完成句子", "黑五", "hēiwǔ — Black Friday, 27. Nov.",
     "11月27日星期五，是___。", instr="Ergänzen", size=20, gap=6)
e.ex("B1", "完成句子", "海淘", "hǎitáo — selbst auf ausländischen Seiten einkaufen.",
     "___，就是自己去外国网站买。", instr="Ergänzen", size=20, gap=6)
e.ex("B1", "完成句子", "代购", "dàigòu — jemand anderen für dich einkaufen lassen.",
     "___，就是请别人帮你买。", instr="Ergänzen", size=20, gap=6)
e.ex("B1", "完成句子", "进口", "jìnkǒu — Importwaren; Black Friday ist für Importe da.",
     "黑五主要买___货。", instr="Ergänzen", size=20, gap=6)
e.ex("A2", "完成句子", "七", "Black Friday ist am 27. Nov.",
     "黑五在11月二十___日。", instr="Ergänzen", size=20, gap=6)
e.head("C　时间与数字　Zeiten & Zahlen", 25)
e.glossline("Antworte mit Daten und Zahlen von Seite 5.")
e.ex("B1", "完成句子", "27", "Black Friday ist am 27. Nov.",
     "黑五在11月___日星期五。", instr="Ergänzen", size=20, gap=6)
e.ex("B1", "完成句子", "30", "Cyber Monday ist am 30. Nov.",
     "网一在11月___日星期一。", instr="Ergänzen", size=20, gap=6)
e.ex("B1", "完成句子", "5000", "Pro Bestellung höchstens 5.000 Yuan.",
     "跨境单次不能超过___元。", instr="Ergänzen", size=20, gap=6)
e.ex("B1", "完成句子", "26000", "Pro Jahr höchstens 26.000 Yuan.",
     "跨境一年不能超过___元。", instr="Ergänzen", size=20, gap=6)
e.head("D　词语配对　Zuordnen", 25)
e.match_set("B1", "词汇配对",
            ["黑五", "海淘", "代购", "跨境"],
            ["请别人帮你买东西",
             "外国和中国之间的买卖",
             "感恩节后的购物节，11月27日",
             "自己去外国网站买东西"],
            ["c", "d", "a", "b"],
            ["黑五 = Black Friday, c", "海淘 = auf ausländischen Seiten einkaufen, d", "代购 = ein Einkaufsvermittler, a", "跨境 = grenzüberschreitend, b"],
            instr="Ordne die Wörter zu")
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-qingnian.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 深读 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深读　Tiefenlektüre", "Lucerna", "Level B2　暖气从哪里来　Woher kommt die Heizung?")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("暖气从哪里来？", 32)
f.byline("Lucerna-Redaktion　Leseniveau B2")
f.para("11月15日，北方全面开始供暖。暖气从哪里来？有三个办法：烧煤、烧气、用核电的余热。三个办法一起用，家里才暖和。")
f.para("先看煤：内蒙古的煤矿开足马力生产，新疆的煤每天80列火车往外运。全国统调电厂的电煤库存有2.1亿吨左右，发电、取暖的煤，总体上有保障。")
f.para("再看气：今年供暖季，全国已经落实了天然气资源超2000亿立方米，储气能力和管网调峰能力比去年都高了。山东海阳的核电站，把余热送到烟台、威海，40万居民冬天取暖就靠它。")
f.para("可是，暖气来了，不等于每天都暖和。11月15日到18日，两股冷空气一个接一个来，中东部大部地区降温6到10℃，有的地方超过12℃。气象部门说：今年冬天，全国气温总体偏高，可是寒潮来得比往年多一点，冷一阵、暖一阵，变化很大。")
f.para("怎么办？家里要暖和，也要省一点：暖气太热，就调小一点；人不在家，就调低一点。开窗通风的时候，先开一会儿，再关上，别让暖气白白跑掉。")
f.para("结论：暖气不是从天上掉下来的，是煤、气、核电余热一起送来的。知道这一点，冬天用暖气，就知道省在哪里了。买东西也一样：先看数据，再看广告。")
f.gloss("yùrè 余热 — Abwärme, Restwärme · tiáofēng 调峰 — Spitzenausgleich, den Bedarf ausgleichen · chǔqì 储气 — Gasspeicherung.")
f.para("读图的时候，先问：这根柱子是什么？是已经量完的数据，还是还没发生的预报？先看数字，再看说法，寒潮来了也不慌。")
f.gloss("yùbào 预报 — eine Vorhersage, vorhergesagt, noch keine Tatsache.")
f.end_report()

# ---- cold-air chart (cols 0-2) ----
ly = 1210
p.text(MX, ly + 26, "寒潮预报：降温多少度　Wie kalt wird es? (Vorhersage, °C)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
rows = [("一般降温", 6, "6℃"), ("大部降温", 10, "10℃"), ("局地降温", 12, "12℃以上")]
SCALE = 40.0
BARX = MX + 340
by0 = ly + 60
for i, (name, val, lab) in enumerate(rows):
    yy = by0 + i * 50
    p.text(MX, yy + 30, name, 24, "sans", True, INK)
    bw_ = val * SCALE
    p.rect(BARX, yy + 4, bw_, 30, fill=OLIVE if i == 0 else CLOTH)
    p.text(BARX + bw_ + 16, yy + 30, lab, 24, "serif", True, INK)
p.para(MX, by0 + 3 * 50 + 12, "Balken ab 0. Das sind vorhergesagte Abfälle (预报), keine gemessenen Temperaturen: 6–10℃ im größten Teil Mittel- und Ostchinas, über 12℃ an manchen Orten, 15.–18. Nov. Eine Vorhersage ist eine Vermutung über die Zukunft, keine Tatsache. Nur zum Lesen üben.", 20.5, "serif", False, GREY, 1323, 1.4)

# col 3: key points + three questions + 你呢
ix = COLX[3]
facts = ["暖气三路 — 煤、气、核电余热",
         "电煤库存 — 2.1亿吨左右",
         "天然气 — 超2000亿立方米",
         "40万居民 — 海阳核电供热"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "深读要点　Kernpunkte", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
qs = ["1. 这是说法，还是数据？",
      "2. 数据是谁量的？哪一天？",
      "3. 预报和事实，分得清吗？"]
qh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in qs) + 30
p.rect(ix, ay3, CW, qh, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "读新闻三问　Drei Fragen", 24, "sans", True, OLIVE)
yy3 += 52
for t in qs:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + qh + 26
etvous = "你呢？你家里的暖气热吗？你会怎么省暖气？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Und du? Ist deine Heizung warm? Wie sparst du bei der Heizung? Schreib zwei Sätze auf Chinesisch.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Und du? Ist deine Heizung warm? Wie sparst du bei der Heizung? Schreib zwei Sätze auf Chinesisch.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P6 col3 ends", ey3 + eh)

# ---- P6 exercises ----
ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Übungen", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　读一读选一选　Lesen & wählen", 25)
e.glossline("Lies Seite 6 und wähle die beste Antwort.")
e.ex("B2", "单选", "A", "Die Heizung kommt aus Kohle, Gas und nuklearer Abwärme.",
     "暖气从哪里来？ A. 煤、气、核电余热 · B. 只有煤 · C. 从天上掉下来", size=20, gap=6)
e.ex("B2", "单选", "A", "Die Kraftwerke lagern etwa 210 Millionen Tonnen Kohle.",
     "电煤库存有多少？ A. 2.1亿吨左右 · B. 2000亿立方米 · C. 40万吨", size=20, gap=6)
e.ex("B2", "单选", "A", "Über 200 Milliarden Kubikmeter Gas sind für diesen Winter gesichert.",
     "天然气资源有多少？ A. 超2000亿立方米 · B. 2.1亿吨 · C. 80亿立方米", size=20, gap=6)
e.ex("B2", "单选", "A", "Das Kernkraftwerk Haiyang heizt für 400.000 Menschen.",
     "海阳核电供热给多少居民？ A. 40万居民 · B. 49万户 · C. 80万人", size=20, gap=6)
e.ex("B2", "单选", "B", "6–10℃ Abfall: Vorhersage, keine gemessene Tatsache.",
     "「降温6到10℃」是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=20, gap=6)
e.head("B　词语填空　Wortlücken", 25)
e.glossline("Fülle jede Lücke mit dem richtigen Wort.")
e.ex("B2", "完成句子", "余热", "yùrè — Abwärme aus dem Kernkraftwerk heizt die Häuser.",
     "海阳核电站把___送到烟台、威海。", instr="Ergänzen", size=20, gap=6)
e.ex("B2", "完成句子", "调峰", "tiáofēng — den Bedarf ausgleichen; Gasspeicherung und Spitzenausgleich im Netz sind gestiegen.",
     "储气能力和管网___能力比去年都高了。", instr="Ergänzen", size=20, gap=6)
e.ex("B2", "完成句子", "预报", "yùbào — eine Vorhersage, noch keine Tatsache.",
     "「降温6到10℃」是气象部门的___。", instr="Ergänzen", size=20, gap=6)
e.ex("B2", "完成句子", "数据", "shùjù — gemessene Zahlen, keine Werbeworte.",
     "2.1亿吨和2000亿立方米，都是___，不是广告词。", instr="Ergänzen", size=20, gap=6)
e.ex("B2", "完成句子", "80", "Aus Xinjiang fährt die Kohle mit 80 Zügen am Tag hinaus.",
     "新疆的煤每天___列火车往外运。", instr="Ergänzen", size=20, gap=6)
e.head("C　图表读数　Diagramm lesen", 25)
e.glossline("Lies das Diagramm auf Seite 6.")
e.ex("B2", "完成句子", "6", "Im Allgemeinen sagt die Vorhersage 6–10℃ weniger.",
     "一般降温___℃。", instr="Ergänzen", size=20, gap=6)
e.ex("B2", "完成句子", "10", "Der größte Teil Mittel- und Ostchinas kühlt um 6–10℃ ab.",
     "大部降温___℃。", instr="Ergänzen", size=20, gap=6)
e.ex("B2", "完成句子", "12", "An manchen Orten sind es über 12℃ weniger.",
     "局地降温___℃以上。", instr="Ergänzen", size=20, gap=6)
e.ex("B2", "完成句子", "预报", "Drei Balken: Vorhersage, keine Messwerte.",
     "图里三根柱子，都是___，不是已经量完的事实。", instr="Ergänzen", size=20, gap=6)
e.head("D　词语配对　Zuordnen", 25)
e.match_set("B2", "词汇配对",
            ["说法", "数据", "预报", "余热"],
            ["还没发生的事，先猜一猜",
             "用完以后剩下的热，还能取暖",
             "别人说的话，不一定是真的",
             "量出来的数字"],
            ["c", "d", "a", "b"],
            ["说法 = eine Behauptung, c", "数据 = gemessene Zahlen, d", "预报 = eine Vorhersage, a", "余热 = Abwärme, b"],
            instr="Ordne die Wörter zu")
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-shendu.svg")
print("P6 saved, exercises so far:", len(REG))
