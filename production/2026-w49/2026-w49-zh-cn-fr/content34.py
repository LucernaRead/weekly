# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-fr/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · 文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Culture", "Lucerna", "Level A2→B1　真假美猴王　12月电影　Le Roi Singe et le cinéma de décembre")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("大圣回来了：真假美猴王来了", 32)
f.byline("Rédaction Lucerna　Niveau de lecture A2 → B1")
f.para("12月5日星期六，动画电影《西游记之真假美猴王》全国上映。故事是《西游记》里最有名的「真假美猴王」，第一次以动画电影的形式登上大银幕。")
f.para("电影由刘炜、周磊、高俊杰联合执导，赵贵胜、魏春格编剧，横店影视制作有限公司出品。制作团队做过《龙之谷：破晓奇兵》和《精灵王座》，时隔十年再度携手。")
f.para("故事讲的是：五百年前，孙悟空大闹天宫，花果山遭遇巨变，好兄弟六耳下落不明。五百年后，六耳学了一身本领回来，邀悟空再闹天宫。可是悟空一心护送唐僧西行，两个人走上了不同的路。昔日的好兄弟，成了正面对手。")
f.para("电影里还有大家熟悉的人：苦口婆心的唐僧、总能制造笑料的猪八戒、兢兢业业的沙悟净，还有哪吒。既有神通较量，也有诙谐场面，小朋友和大人都能看。")
f.para("12月5日，电影院见。看完电影，你分得清哪个是真的美猴王吗？")
f.gloss("zhēnjiǎ 真假 — vrai et faux · měihóuwáng 美猴王 — le Roi Singe · qǔjīng 取经 — aller chercher les écritures, le voyage en Occident · liù'ěr 六耳 — Six Oreilles, le macaque à six oreilles.")
f.head("12月的电影院，还有什么", 25)
f.para("12月12日星期六，《偷偷藏不住》即将上映。这部电影改编自竹已的同名小说，由张裕笛执导，朱珞宁、周皓崎主演，被称为今冬首部青春爱情电影。")
f.para("档期表上还列着：12月4日《沙丘2》重映、《蔓延》上映；12月16日《复仇者联盟5》；12月31日《沙丘3》。这些片子在刊期内只能写「即将上映」，具体排片以影院为准。")
f.end_report()

# col 3: popcorn + facts + 上映以后 + 你呢
ix = COLX[3]
image(p, "popcorn.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "电影院的爆米花（资料图）。12月5日，大圣来了，先买票，再进场。",
    "Photo: Based5290 — Public domain (Wikimedia Commons)")
facts = ["12月5日 — 真假美猴王上映",
    "三位导演 — 刘炜、周磊、高俊杰",
    "六耳 — 五百年前的兄弟",
    "12月12日 — 偷偷藏不住"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "电影小日历　Dates de cinéma", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["12月5日上映，首日票房574.2万元（猫眼），到12月7日约1028.5万元；暂未开分。米粒影业发告别信：票房不好、回本很难，公司要关门。",
    "Premier jour : 574.2万 yuans (Maoyan) ; environ 1028.5万 au 7 déc. ; pas encore de note. Lettre d'adieu de Mili Pictures : mauvais chiffres, fermeture."]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "上映以后　Après la sortie", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + th + 26
etvous = "你呢？你看过《西游记》吗？最喜欢哪个人物？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Tu as lu « Le Voyage en Occident » ? Ton personnage préféré ? Écris deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et toi ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Tu as lu « Le Voyage en Occident » ? Ton personnage préféré ? Écris deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lis la page 3 et choisis la meilleure réponse.")
e.ex("A2", "单选", "B", "《西游记之真假美猴王》 sort le 5 déc.",
    "《西游记之真假美猴王》哪天上映？ A. 12月1日 · B. 12月5日 · C. 12月7日", size=20, gap=6)
e.ex("A2", "单选", "A", "Six Oreilles : frère de Sun Wukong il y a 500 ans.",
    "六耳是谁？ A. 孙悟空五百年前的兄弟 · B. 孙悟空的师父 · C. 猪八戒的朋友", size=20, gap=6)
e.ex("A2", "单选", "B", "Trois réalisateurs ont fait le film ensemble.",
    "电影的导演有几位？ A. 一位 · B. 三位 · C. 五位", size=20, gap=6)
e.ex("A2", "单选", "C", "Adapté du roman éponyme de Zhu Yi.",
    "《偷偷藏不住》改编自什么？ A. 一部外国电影 · B. 一个真实故事 · C. 竹已的同名小说", size=20, gap=6)
e.ex("B1", "单选", "A", "《偷偷藏不住》 sort le 12 déc.",
    "《偷偷藏不住》哪天上映？ A. 12月12日 · B. 12月5日 · C. 12月31日", size=20, gap=6)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Remplis chaque blanc avec le bon mot.")
e.ex("A2", "完成句子", "六耳", "Six Oreilles revient après cinq cents ans.",
    "五百年后，___学了一身本领回来。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "取经", "qǔjīng — le voyage pour aller chercher les écritures.",
    "悟空一心护送唐僧西行___。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "三", "Trois réalisateurs : Liu Wei, Zhou Lei, Gao Junjie.",
    "电影由___位导演联合执导。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "横店", "Produit par Hengdian Film Production.",
    "电影由___影视制作有限公司出品。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "12", "《偷偷藏不住》 sort le 12 déc.",
    "《偷偷藏不住》12月___日上映。", instr="Compléter", size=20, gap=6)
e.head("C　数字与日期　Nombres", 25)
e.glossline("Réponds avec les dates et les chiffres de la page 3.")
e.ex("A2", "完成句子", "5", "《西游记之真假美猴王》 sort le 5 déc.",
    "《西游记之真假美猴王》12月___日上映。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "500", "Il y a cinq cents ans, ils étaient frères.",
    "六耳和悟空，___年前是好兄弟。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "10", "Dix ans après 《龙之谷》 et 《精灵王座》.",
    "制作团队时隔___年再度携手。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "31", "《沙丘3》 est annoncé pour le 31 déc.",
    "档期表上，《沙丘3》在12月___日。", instr="Compléter", size=20, gap=6)
e.head("D　词语配对　Appariement", 25)
e.match_set("A2", "词汇配对",
    ["真假", "美猴王", "取经", "六耳"],
    ["去西天拿经书的路",
    "孙悟空的另一个名字",
    "孙悟空五百年前的兄弟",
    "真的还是假的，分不清"],
    ["d", "b", "a", "c"],
    ["真假 = vrai ou faux, d", "美猴王 = le Roi Singe, b", "取经 = le voyage pour aller chercher les écritures, a", "六耳 = Six Oreilles, c"],
    instr="Associe les mots")
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-wenhua.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · 体育 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("体育　Sport", "Lucerna", "Level B1　CBA三天连战　滑雪季　CBA et saison de ski")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("CBA三天连战：辽宁打广东", 32)
f.byline("Rédaction Lucerna　Niveau de lecture B1")
f.para("2026到2027赛季CBA常规赛，10月16日开打，到2027年6月6日结束。新赛季有一个大变化：时隔20多年，恢复升降级制度。")
f.para("12月4日星期五，第9轮：江苏对四川，吉林对辽宁，宁波对同曦，广厦对山东，广东对深圳，新疆对上海。广东和深圳的比赛，晚上8点开始；新疆和上海的比赛，也是晚上8点。")
f.para("12月5日星期六，第9轮：北控对北京，这是京城德比；福建对山西，青岛对广州，浙江对天津，都是晚上7点35分。")
f.para("12月6日星期日，第10轮：辽宁对广东，晚上7点35分，辽宁主场，是这一轮的焦点战。同一天还有江苏对宁波，广厦对同曦，山东对吉林。")
f.para("辽宁和广东，都是老牌强队。两队上一次交手是今年3月15日，辽宁89比73赢了广东。这一场，谁赢？比赛打完才知道。")
f.para("滑雪季也来了：崇礼九大雪场10月31日一起开板，219条雪道，总长178公里。开板节那天，万龙雪场白天来了三千多人，晚上来了一千多人。万龙新建了8人高速吊箱缆车，富龙新增了三条滑雪夜道。")
f.para("吉林的雪场也开了：北大湖11月6日到7日试滑，长白山11月14日试滑，松花湖11月20日开板。北京近郊的雪场最晚，11月底到12月初才开。")
f.gloss("chángguī 常规 — régulier, routinier · shēngjiàng 升降级 — montées et descentes · débǐ 德比 — un derby, une rivalité locale · kāibǎn 开板 — (pour une station de ski) ouvrir la saison.")
f.end_report()

# ---- schedule (cols 0-2) ----
ly = 1210
p.text(MX, ly + 26, "CBA 赛程　Calendrier de la CBA (heure de Beijing)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
sched = [
    "第9轮 — 12月4日星期五：江苏–四川，吉林–辽宁，宁波–同曦，广厦–山东，广东–深圳 20:00，新疆–上海 20:00",
    "第9轮 — 12月5日星期六 19:35：北控–北京（京城德比），福建–山西，青岛–广州，浙江–天津",
    "第10轮 — 12月6日星期日 19:35：辽宁–广东（焦点战），江苏–宁波，广厦–同曦，山东–吉林",
    "赛果（12月）：4日 江苏87–73四川、吉林114–106辽宁、宁波106–110同曦（加时）、广厦99–78山东、广东82–78深圳、新疆99–87上海；5日 北控89–92北京（加时）、福建102–107山西、青岛93–72广州、浙江85–81天津；6日 辽宁81–74广东、江苏95–80宁波、广厦95–93同曦、山东101–99吉林。",
    ]
syy = ly + 72
for s_ in sched:
    syy = p.para(MX, syy + 22, s_, 22, "serif", False, INK, 1323, 1.4) + 6
p.para(MX, syy + 14, "Calendrier et résultats : CBA, 4–6 déc. (heure de Beijing).", 20.5, "serif", False, GREY, 1323, 1.4)

# col 3: ski image + facts + match words + 你呢
ix = COLX[3]
image(p, "ski.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "雪山和雪道（资料图）。雪季来了，先看雪场开板时间，再出门。",
    "Photo: Eric Miller — CC0 (Wikimedia Commons)")
facts = ["12月6日 19:35 — 辽宁对广东",
    "10月31日 — 崇礼开板节",
    "219条雪道 — 总长178公里",
    "11月20日 — 松花湖开板"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "体育小日历　Dates sportives", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
mwords = [("德比", "débǐ — un derby, une rivalité locale."),
    ("升降级", "shēngjiàng — montées et descentes."),
    ("开板", "kāibǎn — une station de ski ouvre la saison.")]
mh = 62 + sum(len(wrap(m[0] + " " + m[1], "serif", False, 21.5, CW - 44)) * 30.5 + 14 for m in mwords) + 30
p.rect(ix, ay3, CW, mh, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "看比赛的中文　Mots des matchs", 24, "sans", True, OLIVE)
yy3 += 52
for w_, d_ in mwords:
    yy3 = p.para(ix + 22, yy3 + 21, w_ + " " + d_, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + mh + 26
etvous = "你呢？你看CBA吗？你滑过雪吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Tu regardes la CBA ? Tu as déjà fait du ski ? Écris deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et toi ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Tu regardes la CBA ? Tu as déjà fait du ski ? Écris deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- P4 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lis la page 4 et choisis la meilleure réponse.")
e.ex("B1", "单选", "A", "Les montées et descentes reviennent après plus de 20 ans.",
    "CBA新赛季有什么大变化？ A. 恢复升降级 · B. 取消常规赛 · C. 只打主场比赛", size=20, gap=6)
e.ex("B1", "单选", "C", "Guangdong joue contre Shenzhen le 4 déc.",
    "12月4日，广东对谁？ A. 辽宁 · B. 北京 · C. 深圳", size=20, gap=6)
e.ex("B1", "单选", "C", "Beikong contre Beijing, c'est le derby de la capitale.",
    "12月5日，哪一场是京城德比？ A. 福建对山西 · B. 青岛对广州 · C. 北控对北京", size=20, gap=6)
e.ex("B1", "单选", "A", "Liaoning reçoit Guangdong le 6 déc.",
    "12月6日焦点战，是谁对谁？ A. 辽宁对广东 · B. 江苏对宁波 · C. 山东对吉林", size=20, gap=6)
e.ex("B1", "单选", "B", "Chongli compte 219 pistes, 178 km au total.",
    "崇礼有多少条雪道？ A. 178条 · B. 219条 · C. 100条", size=20, gap=6)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Remplis chaque blanc avec le bon mot.")
e.ex("B1", "完成句子", "广东", "Liaoning reçoit Guangdong le 6 déc.",
    "12月6日，辽宁对___，晚上7点35分。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "德比", "débǐ — un derby, une rivalité locale.",
    "北控对北京，是京城___。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "6", "La saison régulière se termine le 6 juin 2027.",
    "CBA常规赛10月16日开打，到2027年6月___日结束。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "178", "178 km de pistes à Chongli.",
    "崇礼雪道总长___公里。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "20", "Songhua Lake a ouvert le 20 nov.",
    "松花湖11月___日开板。", instr="Compléter", size=20, gap=6)
e.head("C　读赛程　Lire le calendrier", 25)
e.glossline("Lis le programme de la page 4.")
e.ex("B1", "完成句子", "4", "La 9e journée commence le 4 déc.",
    "第9轮第一天，在12月___日星期五。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "5", "Le derby de la capitale, c'est le 5 déc.",
    "京城德比在12月___日星期六。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "6", "Liaoning contre Guangdong, c'est le 6 déc.",
    "辽宁对广东，在12月___日星期日。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "7点35分", "Les matchs du 6 déc. commencent à 19 h 35.",
    "12月6日的比赛，晚上___开始。", instr="Compléter", size=20, gap=6)
e.head("D　词语配对　Appariement", 25)
e.match_set("B1", "词汇配对",
    ["常规赛", "升降级", "德比", "开板"],
    ["滑雪场冬天开始营业",
    "一个城市的两支队比赛",
    "一个赛季里每周都打的比赛",
    "成绩好的升级，成绩差的降级"],
    ["c", "d", "b", "a"],
    ["常规赛 = la saison régulière, c", "升降级 = montées et descentes, d", "德比 = un derby, b", "开板 = une station de ski ouvre, a"],
    instr="Associe les mots")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-tiyu.svg")
print("P4 saved, exercises so far:", len(REG))
