# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-fr/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 青年 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Jeunesse", "Lucerna", "Level B1　黑五来了　Black Friday & acheter à l'étranger")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("黑五来了，买什么好？", 32)
f.byline("Rédaction Lucerna　Niveau de lecture B1")
f.para("11月27日星期五，是黑五。黑五是美国的购物节，感恩节后的第一天。可是现在，中国也有黑五：买进口货的人，都等着这一天。")
f.para("中国的黑五，主要买进口货：天猫国际、京东国际这些跨境平台，卖外国的东西；海淘，就是自己去外国网站买；代购，就是请别人帮你买。黑五买进口货，平时买不到的东西，这几天便宜一点。")
f.para("敦煌网的黑五大促，11月23日到30日是正式期，11月23日到27日是主峰。可是，好价不一定在黑五当天：有的东西，双11就卖完了；有的东西，要等到黑五周才放出来。")
f.para("买之前，先看三件事：价格是不是真的便宜了？退货难不难？跨境买东西，单次不能超过5000元，一年不能超过26000元。东西到了，先打开看一看，再确认收货。")
f.para("黑五和双11不一样：双11主要买国内的东西，黑五主要买进口的东西。两个日子离得近，别在错的时间下单，也别为了便宜买不需要的东西。")
f.gloss("hēiwǔ 黑五 — Black Friday · hǎitáo 海淘 — acheter sur des sites étrangers · dàigòu 代购 — un intermédiaire d'achat, acheter par un intermédiaire · kuàjìng 跨境 — transfrontalier.")
f.head("黑五，怎么买", 25)
f.para("先列清单，再比价格：想买的东西，先写下来；再看一看，双11多少钱，黑五多少钱。便宜了，再买；没便宜，就不买。买之前先看退货规则，别等东西到了才后悔。")
f.box("这一周的高频词　Mots de la semaine", [
    ("海淘 — 自己去外国网站买东西。", "serif", False, INK, 20, 1.35),
    ("代购 — 请别人帮你买，要先看清楚。", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: locker + black friday dates + 你呢
ix = COLX[3]
image(p, "locker.jpg", ix, 200, CW, 220)
cy3 = caption(p, ix, 420, CW, "快递柜（资料图）。黑五买的东西到了，先看取件码，再去快递柜拿。",
              "Photo : Map hobby — CC0 (Wikimedia Commons)")
facts = ["11月27日 — 黑五，星期五",
         "11月30日 — 网一，星期一",
         "11月23日—30日 — 黑五正式期",
         "5000元 — 跨境单次上限",
         "26000元 — 跨境一年上限"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "黑五小日历　Dates du Black Friday", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？黑五你会买什么？双11你买了什么？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Qu'est-ce que tu vas acheter pour le Black Friday ? Qu'est-ce que tu as acheté pour le Double 11 ? Écris deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et toi ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Qu'est-ce que tu vas acheter pour le Black Friday ? Qu'est-ce que tu as acheté pour le Double 11 ? Écris deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lis la page 5 et choisis la meilleure réponse.")
e.ex("B1", "单选", "A", "Black Friday, c'est le 27 nov., un vendredi.",
     "黑五在哪天？ A. 11月27日 · B. 11月30日 · C. 11月23日", size=20, gap=6)
e.ex("B1", "单选", "A", "En Chine, le Black Friday, c'est surtout des importations.",
     "中国的黑五，主要买什么？ A. 进口货 · B. 国内的东西 · C. 二手书", size=20, gap=6)
e.ex("B1", "单选", "A", "海淘 veut dire acheter soi-même sur des sites étrangers.",
     "「海淘」是什么意思？ A. 自己去外国网站买 · B. 请别人帮你买 · C. 在楼下买", size=20, gap=6)
e.ex("B1", "单选", "A", "Limite transfrontalière : 5 000 yuans par commande.",
     "跨境买东西，单次不能超过多少？ A. 5000元 · B. 26000元 · C. 500元", size=20, gap=6)
e.ex("B1", "单选", "A", "Le Double 11, c'est surtout pour les produits du pays ; le Black Friday, pour les importations.",
     "黑五和双11有什么不一样？ A. 黑五主要买进口货 · B. 黑五主要买国内的东西 · C. 没有不一样", size=20, gap=6)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Remplis chaque blanc avec le bon mot.")
e.ex("B1", "完成句子", "黑五", "hēiwǔ — Black Friday, 27 nov.",
     "11月27日星期五，是___。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "海淘", "hǎitáo — acheter soi-même sur des sites étrangers.",
     "___，就是自己去外国网站买。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "代购", "dàigòu — demander à quelqu'un d'acheter pour toi.",
     "___，就是请别人帮你买。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "进口", "jìnkǒu — produits importés ; Black Friday = importations.",
     "黑五主要买___货。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "七", "Le Black Friday est le 27 nov.",
     "黑五在11月二十___日。", instr="Compléter", size=20, gap=6)
e.head("C　时间与数字　Heures, nombres", 25)
e.glossline("Réponds avec les dates et les chiffres de la page 5.")
e.ex("B1", "完成句子", "27", "Le Black Friday est le 27 nov.",
     "黑五在11月___日星期五。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "30", "Le Cyber Monday est le 30 nov.",
     "网一在11月___日星期一。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "5000", "Limite transfrontalière : 5 000 yuans par commande.",
     "跨境单次不能超过___元。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "26000", "La limite transfrontalière est de 26 000 yuans par an.",
     "跨境一年不能超过___元。", instr="Compléter", size=20, gap=6)
e.head("D　词语配对　Appariement", 25)
e.match_set("B1", "词汇配对",
            ["黑五", "海淘", "代购", "跨境"],
            ["请别人帮你买东西",
             "外国和中国之间的买卖",
             "感恩节后的购物节，11月27日",
             "自己去外国网站买东西"],
            ["c", "d", "a", "b"],
            ["黑五 = Black Friday, c", "海淘 = acheter sur des sites étrangers, d", "代购 = un intermédiaire d'achat, a", "跨境 = transfrontalier, b"],
            instr="Associe les mots")
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-qingnian.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 深读 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深读　Lecture approfondie", "Lucerna", "Level B2　暖气从哪里来　D'où vient le chauffage ?")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("暖气从哪里来？", 32)
f.byline("Rédaction Lucerna　Niveau de lecture B2")
f.para("11月15日，北方全面开始供暖。暖气从哪里来？有三个办法：烧煤、烧气、用核电的余热。三个办法一起用，家里才暖和。")
f.para("先看煤：内蒙古的煤矿开足马力生产，新疆的煤每天80列火车往外运。全国统调电厂的电煤库存有2.1亿吨左右，发电、取暖的煤，总体上有保障。")
f.para("再看气：今年供暖季，全国已经落实了天然气资源超2000亿立方米，储气能力和管网调峰能力比去年都高了。山东海阳的核电站，把余热送到烟台、威海，40万居民冬天取暖就靠它。")
f.para("可是，暖气来了，不等于每天都暖和。11月15日到18日，两股冷空气一个接一个来，中东部大部地区降温6到10℃，有的地方超过12℃。气象部门说：今年冬天，全国气温总体偏高，可是寒潮来得比往年多一点，冷一阵、暖一阵，变化很大。")
f.para("怎么办？家里要暖和，也要省一点：暖气太热，就调小一点；人不在家，就调低一点。开窗通风的时候，先开一会儿，再关上，别让暖气白白跑掉。")
f.para("结论：暖气不是从天上掉下来的，是煤、气、核电余热一起送来的。知道这一点，冬天用暖气，就知道省在哪里了。买东西也一样：先看数据，再看广告。")
f.gloss("yùrè 余热 — chaleur perdue, chaleur résiduelle · tiáofēng 调峰 — écrêtement des pointes, équilibrer l'offre · chǔqì 储气 — stockage de gaz.")
f.para("读图的时候，先问：这根柱子是什么？是已经量完的数据，还是还没发生的预报？先看数字，再看说法，寒潮来了也不慌。")
f.gloss("yùbào 预报 — une prévision, annoncée d'avance, pas encore un fait.")
f.end_report()

# ---- cold-air chart (cols 0-2) ----
ly = 1210
p.text(MX, ly + 26, "寒潮预报：降温多少度　Quel froid fera-t-il ? (prévision, °C)", 26, "sans", True, OLIVE)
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
p.para(MX, by0 + 3 * 50 + 12, "Barres à partir de 0. Ce sont des baisses prévues (预报), pas des températures mesurées : 6 à 10℃ sur la plus grande partie du centre et de l'est de la Chine, plus de 12℃ par endroits, 15–18 nov. Une prévision, c'est une supposition sur l'avenir, pas un fait. Juste pour s'entraîner à lire.", 20.5, "serif", False, GREY, 1323, 1.4)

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
p.text(ix + 22, yy3 + 26, "深读要点　Points clés", 24, "sans", True, OLIVE)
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
p.text(ix + 22, yy3 + 26, "读新闻三问　Trois questions", 24, "sans", True, OLIVE)
yy3 += 52
for t in qs:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + qh + 26
etvous = "你呢？你家里的暖气热吗？你会怎么省暖气？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Ton chauffage est chaud ? Comment tu économises le chauffage ? Écris deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et toi ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Ton chauffage est chaud ? Comment tu économises le chauffage ? Écris deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P6 col3 ends", ey3 + eh)

# ---- P6 exercises ----
ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lis la page 6 et choisis la meilleure réponse.")
e.ex("B2", "单选", "A", "Chauffage : charbon, gaz et chaleur perdue du nucléaire.",
     "暖气从哪里来？ A. 煤、气、核电余热 · B. 只有煤 · C. 从天上掉下来", size=20, gap=6)
e.ex("B2", "单选", "A", "Centrales : environ 210 millions de tonnes de charbon.",
     "电煤库存有多少？ A. 2.1亿吨左右 · B. 2000亿立方米 · C. 40万吨", size=20, gap=6)
e.ex("B2", "单选", "A", "Plus de 200 milliards de mètres cubes de gaz sont assurés pour cet hiver.",
     "天然气资源有多少？ A. 超2000亿立方米 · B. 2.1亿吨 · C. 80亿立方米", size=20, gap=6)
e.ex("B2", "单选", "A", "La centrale nucléaire de Haiyang chauffe 400 000 habitants.",
     "海阳核电供热给多少居民？ A. 40万居民 · B. 49万户 · C. 80万人", size=20, gap=6)
e.ex("B2", "单选", "B", "La baisse de 6 à 10℃ est une prévision, pas un fait mesuré.",
     "「降温6到10℃」是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=20, gap=6)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Remplis chaque blanc avec le bon mot.")
e.ex("B2", "完成句子", "余热", "yùrè — chaleur perdue du nucléaire, maisons chauffées.",
     "海阳核电站把___送到烟台、威海。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "调峰", "tiáofēng — équilibrer l'offre ; le stockage de gaz et l'écrêtement des pointes du réseau ont augmenté.",
     "储气能力和管网___能力比去年都高了。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "预报", "yùbào — une prévision, pas encore un fait.",
     "「降温6到10℃」是气象部门的___。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "数据", "shùjù — des chiffres mesurés, pas des mots de publicité.",
     "2.1亿吨和2000亿立方米，都是___，不是广告词。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "80", "Le charbon du Xinjiang part par 80 trains par jour.",
     "新疆的煤每天___列火车往外运。", instr="Compléter", size=20, gap=6)
e.head("C　图表读数　Lire le graphique", 25)
e.glossline("Lis le graphique de la page 6.")
e.ex("B2", "完成句子", "6", "En général, la baisse prévue est de 6 à 10℃.",
     "一般降温___℃。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "10", "Centre et est de la Chine : baisse de 6 à 10℃.",
     "大部降温___℃。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "12", "Par endroits, la baisse dépasse 12℃.",
     "局地降温___℃以上。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "预报", "Trois barres : prévision, pas températures mesurées.",
     "图里三根柱子，都是___，不是已经量完的事实。", instr="Compléter", size=20, gap=6)
e.head("D　词语配对　Appariement", 25)
e.match_set("B2", "词汇配对",
            ["说法", "数据", "预报", "余热"],
            ["还没发生的事，先猜一猜",
             "用完以后剩下的热，还能取暖",
             "别人说的话，不一定是真的",
             "量出来的数字"],
            ["c", "d", "a", "b"],
            ["说法 = une affirmation, c", "数据 = des chiffres mesurés, d", "预报 = une prévision, a", "余热 = chaleur perdue, b"],
            instr="Associe les mots")
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-shendu.svg")
print("P6 saved, exercises so far:", len(REG))
