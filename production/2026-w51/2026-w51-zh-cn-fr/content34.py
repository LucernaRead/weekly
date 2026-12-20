# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · 文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Culture", "Lucerna", "Level A2→B1　中餐申遗　星光大赏　Cuisine chinoise et Star Awards")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("中餐申遗成功了：报的不是一道菜", 32)
f.byline("Rédaction Lucerna　Niveau de lecture A2 → B1")
f.para("12月1日星期二，好消息从福建厦门传来：我国申报的“中餐——中国人关于食物烹饪及享用的知识和实践”，通过了联合国教科文组织的评审，列入人类非物质文化遗产代表作名录。")
f.para("至此，中国共有46个项目列入联合国教科文组织非遗名录、名册，总数居世界第一。其中，代表作名录41个，急需保护名录3个，优秀保护实践名册2个。")
f.para("中餐申遗，报的不是一道菜，也不是一个菜系。“中餐”是中国人关于食材选择、加工、组配、烹调及享用的整套知识和实践：从一日三餐，到人生仪礼、传统节庆、日常社交，吃的背后，是中国人的生活。")
f.para("这一次申报，涵盖了82个子项：各地菜系、发酵调味品、面食糕点、肉制品、名菜、地方小吃、少数民族饮食技艺，还有节庆、渔猎、宴饮等饮食民俗。申报之前，中餐已经报过两次，都没有成功：第一次只报烹饪技艺，第二次只报菜系和名菜，都缺了民俗和享用礼仪这一块。")
f.para("申遗成功之后，中国人的三餐四季，正在被世界看见。今天，你我都是非遗传承人——你家的餐桌上，就有中餐。")
f.gloss("shēnyí 申遗 — demander l'inscription au patrimoine de l'UNESCO · fēiyí 非遗 — le patrimoine culturel immatériel · yílǐ 仪礼 — les rites et cérémonies · zǔpèi 组配 — combiner les ingrédients.")
f.head("12月20日，星光大赏在海口", 25)
f.para("12月20日星期日，腾讯视频星光大赏在海口举行了。名单有140多位艺人：张若昀、刘诗诗、吴磊、田曦薇、张凌赫、刘宇宁、周深，还有时代少年团的成员。刘诗诗是第一次出席星光大赏。")
f.para("今年的星光大赏，第一次升级成横跨三地的“星光周”：12月5日到20日，杭州、北京、海口三地接力。红毯、获奖、剧组同台，成了12月20日晚上的实时热点，结果见下面的结果框。")
f.para("跨年晚会也在预热：12月2日，微博热搜出现“曝央视跨年晚会阵容”。阵容是真是假，要等官方公布——爆料名单，别轻信。")
f.end_report()

# col 3: hotpot + facts + 星光大赏结果 + 你呢
ix = COLX[3]
image(p, "hotpot.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "火锅（资料图）。中餐申遗，报的不是一道菜，而是一整套知识和实践。",
    "Photo: Raysonho — CC0 (Wikimedia Commons)")
facts = ["12月1日 — 中餐列入代表作名录",
    "46个 — 中国非遗项目总数，世界第一",
    "82个子项 — 申报涵盖",
    "12月20日 — 星光大赏（海口）"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "文化小日历　Dates culturelles", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["星光大赏12月20日晚在海口举行：140多位艺人走红毯，第一次按剧组登场，《逐玉》《骄阳似我》剧组同台。周深获年度歌手和Jump勋章，马嘉祺获年度大势歌手。19日的金鹅荣誉上，《兰香如故》获年度剧集，共八项荣誉；《逐玉》获五项荣誉。",
    "Star Awards, le 20 décembre à Haikou : plus de 140 artistes ont défilé sur le tapis rouge, pour la première fois par équipes de séries, dont 《逐玉》 et 《骄阳似我》. Zhou Shen a été élu Chanteur de l'année et a reçu une médaille Jump ; Ma Jiaqi a été élu Chanteur tendance de l'année. Aux honneurs Golden Goose du 19 décembre, 《兰香如故》 a été la Série de l'année, avec huit honneurs ; 《逐玉》 en a reçu cinq."]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "星光大赏结果　Résultats des Star Awards", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + th + 26
etvous = "你呢？你家餐桌上，什么菜最有“中餐”的味道？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Sur la table de ta famille, quel plat a le plus le goût de la « cuisine chinoise » pour toi ? Écris deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et toi ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Sur la table de ta famille, quel plat a le plus le goût de la « cuisine chinoise » pour toi ? Écris deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lis la page 3 et choisis la meilleure réponse.")
e.ex("A2", "单选", "A", "Le 1er déc., à Xiamen.",
    "中餐在哪一天列入代表作名录？ A. 12月1日 · B. 12月7日 · C. 12月20日", size=20, gap=6)
e.ex("A2", "单选", "C", "46 projets, le plus grand nombre au monde.",
    "中国非遗项目总数是多少？ A. 41个 · B. 82个 · C. 46个", size=20, gap=6)
e.ex("B1", "单选", "B", "Tout un système de savoirs et de pratiques, pas un seul plat.",
    "中餐申遗报的是什么？ A. 一道菜 · B. 一整套知识和实践 · C. 一个菜系", size=20, gap=6)
e.ex("A2", "单选", "B", "Le 20 déc., à Haikou.",
    "星光大赏在哪一天举行？ A. 12月5日 · B. 12月20日 · C. 12月31日", size=20, gap=6)
e.ex("B1", "单选", "B", "Attends l'annonce officielle ; ne crois pas les fuites.",
    "跨年晚会阵容的消息，要信谁？ A. 爆料名单 · B. 官方公布 · C. 热搜评论", size=20, gap=6)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Remplis chaque blanc avec le bon mot.")
e.ex("A2", "完成句子", "46", "46 projets au total, le plus grand nombre au monde.",
    "中国共有___个项目列入非遗名录、名册。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "41", "41 sur la Liste représentative.",
    "其中代表作名录有___个。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "82", "La candidature couvre 82 sous-éléments.",
    "这一次申报，涵盖了___个子项。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "艺人", "Plus de 140 artistes dans la première liste.",
    "首批名单有140多位___。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "海口", "La Semaine des étoiles couvre Hangzhou, Beijing et Haikou.",
    "星光周横跨杭州、北京、___三地。", instr="Compléter", size=20, gap=6)
e.head("C　数字与日期　Nombres", 25)
e.glossline("Réponds avec les dates et les chiffres de la page 3.")
e.ex("A2", "完成句子", "21", "La 21e session du comité.",
    "中餐申遗在第___届常会上通过评审。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "两", "Deux tentatives précédentes ont échoué.",
    "中餐之前报过___次，都没有成功。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "5", "La Semaine des étoiles va du 5 au 20 déc.",
    "星光周从12月___日到20日。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "2", "Recherche chaude du 2 déc.",
    "“曝央视跨年晚会阵容”在12月___日上了热搜。", instr="Compléter", size=20, gap=6)
e.head("D　词语配对　Appariement", 25)
e.match_set("A2", "词汇配对",
    ["申遗", "非遗", "仪礼", "组配"],
    ["人一辈子的大事，吃饭也有规矩",
        "向联合国申请列入遗产名录",
        "一代一代传下来、看不见摸不着的文化",
        "把不同的食材配在一起"],
    ["b", "c", "a", "d"],
    ["申遗 = demander l'inscription au patrimoine, b", "非遗 = le patrimoine culturel immatériel, c", "仪礼 = les rites et cérémonies, a", "组配 = combiner les ingrédients, d"],
    instr="Associe les mots")
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-wenhua.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · 体育 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("体育　Sport", "Lucerna", "Level B1　雪橇世界杯　CBA一周七赛日　Luge et CBA")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("雪橇世界杯来了，CBA一周七赛日", 32)
f.byline("Rédaction Lucerna　Niveau de lecture B1")
f.para("2026到2027赛季雪橇世界杯，12月14日星期一到20日星期日，在延庆国家雪车雪橇中心“雪游龙”举行。这是这个赛季世界杯的第三站。")
f.para("“雪游龙”是北京冬奥会的场馆。雪橇的速度很快：运动员躺在小雪橇上，头朝后，脚朝前，从冰做的赛道上滑下来。看雪橇，先看出发，再看过弯——弯道最容易出速度，也最容易出错。")
f.para("这一周，北京的冰雪赛事很密：短池游泳世锦赛12月1日到6日刚打完，大跳台世界杯、短道速滑世界巡回赛也刚落幕。冰雪运动，正处在一年里最热的时候。")
f.para("CBA也在打：2026到2027赛季常规赛第二阶段，12月14日到20日每天都有比赛。14日，广州对北控，吉林对广厦，广东主场对四川，北京对福建，辽宁对天津，江苏对浙江稠州；16日，辽宁对北京；18日，天津对北京，江苏对辽宁；19日，广东主场对北控；20日，北京对辽宁。")
f.para("12月5日，第一次“京城德比”刚打完，余温还在。这一周，北京队一周打四场：14日对福建，16日去辽宁，18日去天津，20日回主场对辽宁。京粤辽三支强队，一周内多次交手。")
f.para("电竞总决赛也在这个周末打完了：12月11日到13日，和平精英全球总决赛（PMGC）和PUBG全球锦标赛（PGC）总决赛，在土耳其伊斯坦布尔同场举行。PMGC总奖池300万美元，成都AG打进了总决赛；PGC总奖池150万美元，17Gaming、Four Angry Men、Divine打进了总决赛。冠军12月13日产生，结果见下面的结果框。")
f.gloss("xuěqiāo 雪橇 — une luge · sàidào 赛道 — la piste · dé bǐ 德比 — un derby, un match entre deux équipes d'une même ville · zǒng juésài 总决赛 — la grande finale.")
f.end_report()

# ---- schedule (cols 0-2) ----
ly = 1210
p.text(MX, ly + 26, "CBA 赛程　Calendrier de la CBA (heure de Beijing)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
sched = [
    "12月14日星期一：广州–北控，吉林–广厦，广东–四川，北京–福建，辽宁–天津，江苏–浙江稠州",
    "12月15日星期二：第二阶段继续，每天都有比赛",
    "12月16日星期三：辽宁–北京",
    "12月17日星期四：第二阶段继续，每天都有比赛",
    "12月18日星期五：天津–北京，江苏–辽宁",
    "12月19日星期六：广东–北控",
    "12月20日星期日：北京–辽宁；WCBA：北京首钢女篮主场对浙江",
]
syy = ly + 72
for s_ in sched:
    syy = p.para(MX, syy + 22, s_, 22, "serif", False, INK, 1323, 1.4) + 6
p.para(MX, syy + 14, "Calendrier : programme de la CBA. Finales d'esport (11–13 déc.) terminées dimanche : champion PMGC, Dplus KIA ; champion PGC, Twisted Minds.", 20.5, "serif", False, GREY, 1323, 1.4)

# col 3: luge image + facts + 电竞结果 + match words + 你呢
ix = COLX[3]
image(p, "luge.jpg", ix, 200, CW, 160)
cy3 = caption(p, ix, 385, CW, "雪橇运动员（资料图，2010年温哥华冬奥会）。躺在小雪橇上，头朝后，脚朝前。",
    "Photo: Wikimedia Commons — CC BY 2.0")
facts = ["12月14–20日 — 雪橇世界杯（延庆）",
    "第三站 — 这个赛季世界杯",
    "一周七赛日 — CBA第二阶段",
    "12月13日 — 电竞总决赛冠军产生"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "体育小日历　Dates sportives", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["电竞总决赛12月13日结束：PMGC冠军是Dplus KIA（172分），中国战队All Gamers名列第七（127分）；PGC冠军是Twisted Minds（136分），中国战队Four Angry Men名列第二（121分），JD Gaming名列第八（83分）。",
    "Résultats du 13 décembre : champion PMGC, Dplus KIA (172 points), All Gamers septième (127) ; champion PGC, Twisted Minds (136), Four Angry Men deuxième (121), JD Gaming huitième (83)."]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "电竞结果　Résultats esport", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
my3 = ay3 + th + 26
mwords = [("焦点战", "jiāodiǎnzhàn — le match phare, le grand match de la journée."),
    ("德比", "débǐ — un derby, un match entre deux équipes d'une même ville."),
    ("总决赛", "zǒngjuésài — la grande finale.")]
mh = 62 + sum(len(wrap(m[0] + " " + m[1], "serif", False, 21.5, CW - 44)) * 30.5 + 14 for m in mwords) + 30
p.rect(ix, my3, CW, mh, fill=BOX)
yy3 = my3 + 16
p.text(ix + 22, yy3 + 26, "看比赛的中文　Mots des matchs", 24, "sans", True, OLIVE)
yy3 += 52
for w_, d_ in mwords:
    yy3 = p.para(ix + 22, yy3 + 21, w_ + " " + d_, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = my3 + mh + 26
etvous = "你呢？你看CBA吗？你滑过雪橇吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Tu regardes la CBA ? Tu as déjà fait de la luge ? Écris deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et toi ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Tu regardes la CBA ? Tu as déjà fait de la luge ? Écris deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- P4 exercises ----
ey = 1780
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lis la page 4 et choisis la meilleure réponse.")
e.ex("B1", "单选", "A", "Le Centre de glisse de Yanqing, « Dragon des neiges ».",
    "雪橇世界杯在哪里举行？ A. 延庆“雪游龙” · B. 崇礼 · C. 亚布力", size=20, gap=6)
e.ex("B1", "单选", "C", "La troisième étape de la saison.",
    "雪橇世界杯是这个赛季的第几站？ A. 第一站 · B. 第二站 · C. 第三站", size=20, gap=6)
e.ex("B1", "单选", "A", "Le Guangdong reçoit le Sichuan le 14 déc.",
    "12月14日，广东主场对谁？ A. 四川 · B. 北京 · C. 辽宁", size=20, gap=6)
e.ex("B1", "单选", "C", "Beijing reçoit le Liaoning le 20 déc.",
    "12月20日，北京对谁？ A. 福建 · B. 天津 · C. 辽宁", size=20, gap=6)
e.ex("B1", "单选", "B", "Cagnotte du PMGC : 3 millions de dollars.",
    "PMGC总奖池是多少？ A. 150万美元 · B. 300万美元 · C. 500万美元", size=20, gap=6)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Remplis chaque blanc avec le bon mot.")
e.ex("B1", "完成句子", "14", "Du 14 au 20 déc. à Yanqing.",
    "雪橇世界杯12月___日到20日举行。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "北京", "Liaoning contre Beijing le 16 déc.",
    "12月16日，辽宁对___。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "江苏", "Jiangsu contre Liaoning le 18 déc.",
    "12月18日，___对辽宁。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "北控", "Le Guangdong reçoit Beijing BG le 19 déc.",
    "12月19日，广东主场对___。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "150", "Cagnotte du PGC : 1,5 million de dollars.",
    "PGC总奖池___万美元。", instr="Compléter", size=20, gap=6)
e.head("C　读赛程　Lire le calendrier", 25)
e.glossline("Lis le programme de la page 4.")
e.ex("B1", "完成句子", "14", "Des matches chaque jour, du 14 au 20 déc.",
    "CBA这一周每天都有比赛，从12月___日到20日。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "6", "Six matches le 14 déc.",
    "12月14日有___场比赛。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "4", "Beijing joue quatre matches cette semaine (14, 16, 18, 20 déc.).",
    "北京队这一周打___场比赛。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "20", "Le 20 déc., les femmes de Beijing Shougang reçoivent le Zhejiang.",
    "WCBA北京首钢女篮12月___日主场对浙江。", instr="Compléter", size=20, gap=6)
e.head("D　词语配对　Appariement", 25)
e.match_set("B1", "词汇配对",
    ["雪橇", "赛道", "德比", "总决赛"],
    ["同一座城市的两支球队打比赛",
        "运动员躺着滑的小雪橇",
        "一年里最后、最大的决赛",
        "冰做的路，运动员从上面滑下来"],
    ["b", "d", "a", "c"],
    ["雪橇 = une luge, b", "赛道 = la piste, d", "德比 = un derby, a", "总决赛 = la grande finale, c"],
    instr="Associe les mots")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-tiyu.svg")
print("P4 saved, exercises so far:", len(REG))
