# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-fr/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 青年 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Jeunesse", "Lucerna", "Level B1　四六级与考研　CET et concours d'entrée en master")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("12月12日考四六级，准考证先打出来", 32)
f.byline("Rédaction Lucerna　Niveau de lecture B1")
f.para("2026年下半年，全国大学英语四、六级考试笔试在12月12日星期六举行。四级上午9点到11点20分，六级下午3点到5点25分。口试已经考完了，在11月21日到22日。")
f.para("准考证12月1日上午9点起打印，入口是中国教育考试网，网址是cet-bm.neea.edu.cn。打印之前，先看一看：名字、照片、考场，都对不对？别等到考试前一天才发现错了。")
f.para("备考只剩两周：每天背单词，做一套真题，听力先练。考试那天，带齐证件、铅笔、耳机，早点到考场。考完别对答案，先好好睡一觉。")
f.gloss("zhǔnkǎozhèng 准考证 — la carte d'admission à l'examen · bàomíng 报名 — s'inscrire, inscription · chōngcì 冲刺 — le sprint final, sprinter jusqu'à la fin.")
f.head("考研冲刺：347万人报名", 25)
f.para("2027年全国硕士研究生招生考试，初试在12月19日到20日举行。教育部11月13日说：今年报名人数是347万人。预报名在10月9日到12日，正式报名在10月15日到24日，都已经结束了。")
f.para("347万是报名人数，不是录取人数。冲刺这两周：每天定时做题，错题再做一遍，早点睡觉。考试在刊期之后，本期先讲怎么冲刺。")
f.box("这一周的高频词　Mots de la semaine", [
    ("准考证 — 考试的入场券，先打出来。", "serif", False, INK, 20, 1.35),
    ("冲刺 — 最后两周，全力以赴。", "serif", False, INK, 20, 1.35),
])
f.box("这一周的三个日子　Trois dates", [
    ("12月1日 — 世界艾滋病日。", "serif", False, INK, 20, 1.35),
    ("12月3日 — 国际残疾人日。", "serif", False, INK, 20, 1.35),
    ("12月5日 — 国际志愿者日，也是世界土壤日。", "serif", False, INK, 20, 1.35),
    ("纪念日是日历节点，不是头条。", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: study + facts + 你呢
ix = COLX[3]
image(p, "study.jpg", ix, 200, CW, 220)
cy3 = caption(p, ix, 420, CW, "备考的书桌（资料图）。12月12日考四六级，先打准考证，再做真题。",
              "Photo: Gnarlycraig — Public domain (Wikimedia Commons)")
facts = ["12月1日 9:00 — 准考证起打印",
         "12月12日 — 四六级笔试",
         "347万人 — 考研报名人数",
         "12月19–20日 — 考研初试"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "考试小日历　Dates d'examens", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？你考过四六级吗？今年12月，你要考试吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Tu as passé le CET ? Tu as un examen en décembre ? Écris deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et toi ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Tu as passé le CET ? Tu as un examen en décembre ? Écris deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lis la page 5 et choisis la meilleure réponse.")
e.ex("B1", "单选", "A", "Le CET-4 est le 12 déc., 9 h–11 h 20.",
     "四级笔试在什么时候？ A. 12月12日上午9点 · B. 12月1日上午9点 · C. 11月22日下午3点", size=20, gap=6)
e.ex("B1", "单选", "C", "Le CET-6 est l'après-midi, 15 h–17 h 25.",
     "六级笔试在什么时候？ A. 上午9点 · B. 晚上7点35分 · C. 下午3点", size=20, gap=6)
e.ex("B1", "单选", "B", "Les cartes d'admission s'impriment à partir du 1er déc., 9 h.",
     "准考证哪天开始打印？ A. 12月12日 · B. 12月1日 · C. 11月21日", size=20, gap=6)
e.ex("B1", "单选", "C", "Premier tour du concours master : 19–20 déc.",
     "考研初试在哪两天？ A. 12月12日 · B. 12月1–2日 · C. 12月19–20日", size=20, gap=6)
e.ex("A2", "单选", "B", "Le 5 déc. est la Journée internationale des bénévoles.",
     "12月5日是什么日子？ A. 世界艾滋病日 · B. 国际志愿者日 · C. 国际残疾人日", size=20, gap=6)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Remplis chaque blanc avec le bon mot.")
e.ex("B1", "完成句子", "准考证", "La carte d'admission s'imprime à partir du 1er déc., 9 h.",
     "12月1日9点起打印___。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "347", "3,47 millions d'inscrits au concours master.",
     "今年考研报名人数是___万人。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "19", "Le premier tour est le 19–20 déc.",
     "考研初试在12月___日到20日举行。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "六", "CET-4 le matin, CET-6 l'après-midi.",
     "四级上午考，___级下午考。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "12", "Le CET écrit est le 12 déc.",
     "四六级笔试在___月12日举行。", instr="Compléter", size=20, gap=6)
e.head("C　时间与数字　Heures, nombres", 25)
e.glossline("Réponds avec les dates et les chiffres de la page 5.")
e.ex("B1", "完成句子", "11", "Le CET-4 dure de 9 h à 11 h 20.",
     "四级9点到___点20分结束。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "3", "Le CET-6 dure de 15 h à 17 h 25.",
     "六级下午___点到5点25分。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "22", "L'épreuve orale a eu lieu les 21–22 nov.",
     "口试在11月21日到___日举行。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "24", "L'inscription s'est déroulée du 15 au 24 oct.",
     "正式报名在10月15日到___日。", instr="Compléter", size=20, gap=6)
e.head("D　词语配对　Appariement", 25)
e.match_set("B1", "词汇配对",
            ["准考证", "报名", "冲刺", "志愿者"],
            ["不拿钱，帮别人做事的人",
             "考试的入场券，先打出来",
             "最后两周，全力以赴",
             "先登记名字，才能参加考试"],
            ["b", "d", "c", "a"],
            ["准考证 = la carte d'admission, b", "报名 = s'inscrire, d", "冲刺 = le sprint final, c", "志愿者 = un bénévole, a"],
            instr="Associe les mots")
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-qingnian.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 深读 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深读　Lecture approfondie", "Lucerna", "Level B2　冬天到底什么样　平均数与极端事件")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("总体偏暖，寒潮略偏多：怎么同时成立？", 32)
f.byline("Rédaction Lucerna　Niveau de lecture B2")
f.para("中国气象局11月3日发布会说：2026年9月，赤道中东太平洋形成了一次超强厄尔尼诺事件。10月，它已经发展为有监测记录以来最强的厄尔尼诺事件，预计秋末冬初达到峰值。")
f.para("发布会还预计：2026年到2027年的冬天，全国气温总体偏高，可是寒潮频次略偏多、气温冷暖起伏大。除内蒙古东北部、东北地区西部气温偏低外，全国其余大部气温接近常年或者偏高。")
f.para("「总体偏高」和「寒潮多」怎么同时成立？先分清两件事：平均数和极端事件。平均数是整个冬天的平均气温；极端事件是某几天的寒潮。平均下来偏高，不等于每天都暖；寒潮来了，照样会冷。")
f.para("再看一个词：「略」。发布会说的是「寒潮频次略偏多」，「略」就是一点点，不多。网上有人写成「寒潮更多、降温更猛」，那是夸大，不是官方的说法。读新闻，先看是谁说的，再看原话是什么。")
f.para("11月23日的预报也一样：11月23日到12月2日，全国大部偏高1到3℃；12月3日到6日，华北北部、东北偏低1到3℃。预报是猜一猜未来，不是已经量完的事实。平均数、极端事件、预报，分清楚了，冬天就不乱了。")
f.para("结论：冬天不是「更冷了」，也不是「每天都暖」。冬天是：平均下来偏高，中间夹着几股冷空气，一会儿冷，一会儿暖，变化很大。")
f.gloss("è'ěrnínuò 厄尔尼诺 — El Niño · jùpíng 距平 — l'écart par rapport à la normale · lüè 略 — légèrement, un peu.")
f.para("读图的时候，先问：这根柱子是什么？是已经量完的数据，还是还没发生的预报？先看数字，再看说法，寒潮来了也不慌。")
f.gloss("yùbào 预报 — une prévision, annoncée d'avance, pas encore un fait.")
f.head("冬天里的健康账与能源账", 25)
f.para("健康账：流感季从11月到明年3月，甲流里H3N2占67.2%。能源账：今年供暖季，全国落实天然气资源超2000亿立方米——这是落实的资源量，不是消费量。山东海阳核电站的余热，供烟台、威海40万居民取暖。电厂的电煤库存有2.1亿吨左右。")
f.end_report()

# ---- temperature departure chart (cols 0-2, diverging from zero) ----
ly = 1210
p.text(MX, ly + 26, "气温距平：比常年高多少、低多少　À quelle distance de la normale ? (prévision, °C)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
rows = [("全国大部 11月23日–12月2日", 3, "偏高1~3℃"),
        ("新疆、西北中部", 6, "偏高4~6℃"),
        ("华北北部、东北 12月3–6日", -3, "偏低1~3℃")]
SCALE = 40.0
BARX0 = MX + 520
by0 = ly + 60
p.rect(BARX0, by0, 2, 3 * 50, fill=OLIVE)
for i, (name, val, lab) in enumerate(rows):
    yy = by0 + i * 50
    p.text(MX, yy + 30, name, 24, "sans", True, INK)
    bw_ = abs(val) * SCALE
    if val >= 0:
        p.rect(BARX0 + 2, yy + 4, bw_, 30, fill=OLIVE if i == 0 else CLOTH)
        p.text(BARX0 + 2 + bw_ + 16, yy + 30, lab, 24, "serif", True, INK)
    else:
        # Negative bar: the value label goes RIGHT of the zero line (the
        # row name already fills the space left of the bar; an end-anchored
        # label there overlapped the row name — occlusion audit TEXTX).
        p.rect(BARX0 - bw_, yy + 4, bw_, 30, fill=CLOTH)
        p.text(BARX0 + 16, yy + 30, lab, 24, "serif", True, INK)
p.para(MX, by0 + 3 * 50 + 12, "Les barres s'arrêtent à l'extrémité lointaine de chaque intervalle ; l'étiquette indique l'intervalle. 柱子画到区间的远端，标签写的是区间。数据来源：中央气象台11月23日预报、中国气象局11月3日发布会。预报不是已经量完的事实，只供练习读图。Une prévision est une supposition sur l'avenir, pas un fait. Pour s'entraîner à lire, seulement.", 20.5, "serif", False, GREY, 1323, 1.4)

# col 3: key points + three questions + 你呢
ix = COLX[3]
facts = ["平均数 — 整个冬天的平均气温",
         "极端事件 — 某几天的寒潮",
         "「略偏多」— 多一点点，不多",
         "厄尔尼诺 — 发布会称有记录以来最强"]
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
etvous = "你呢？你觉得今年冬天冷吗？你那里下雪了吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Tu trouves cet hiver froid ? Il a neigé chez toi ? Écris deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et toi ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Tu trouves cet hiver froid ? Il a neigé chez toi ? Écris deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P6 col3 ends", ey3 + eh)

# ---- P6 exercises ----
ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lis la page 6 et choisis la meilleure réponse.")
e.ex("B2", "单选", "B", "El Niño formé dans le Pacifique équatorial, sept. 2026.",
     "厄尔尼诺事件什么时候形成？ A. 2025年12月 · B. 2026年9月 · C. 2026年3月", size=20, gap=6)
e.ex("B2", "单选", "B", "L'hiver est globalement plus chaud que la normale.",
     "发布会预计今年冬天怎么样？ A. 全国气温总体偏低 · B. 全国气温总体偏高 · C. 全国气温和常年一样", size=20, gap=6)
e.ex("B2", "单选", "A", "略 veut dire « légèrement » — un peu plus.",
     "「寒潮频次略偏多」里的「略」是什么意思？ A. 一点点，不多 · B. 很多 · C. 没有", size=20, gap=6)
e.ex("B2", "单选", "C", "Une moyenne et un événement extrême, ce n'est pas la même chose.",
     "「总体偏高」和「寒潮多」怎么同时成立？ A. 预报写错了 · B. 冬天没有寒潮 · C. 平均数和极端事件是两回事", size=20, gap=6)
e.ex("B2", "单选", "A", "N de la Chine et NE sous la normale, 3–6 déc.",
     "12月3日到6日，哪里气温偏低？ A. 华北北部、东北 · B. 全国各地 · C. 华南沿海", size=20, gap=6)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Remplis chaque blanc avec le bon mot.")
e.ex("B2", "完成句子", "厄尔尼诺", "El Niño formé dans le Pacifique équatorial, sept. 2026.",
     "2026年9月，赤道中东太平洋形成了超强___事件。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "距平", "jùpíng — l'écart par rapport à la normale.",
     "气温比常年高多少、低多少，叫气温___。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "略", "略 veut dire « légèrement ».",
     "寒潮频次___偏多，只多一点点。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "2000", "Plus de 200 milliards de mètres cubes de gaz sécurisés.",
     "今年供暖季，全国落实天然气资源超___亿立方米。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "2.1", "Centrales : environ 210 millions de tonnes de charbon.",
     "电厂的电煤库存有___亿吨左右。", instr="Compléter", size=20, gap=6)
e.head("C　图表读数　Lire le graphique", 25)
e.glossline("Lis le graphique de la page 6.")
e.ex("B2", "完成句子", "3", "La plupart de la Chine : 1–3℃ au-dessus de la normale.",
     "全国大部偏高1到___℃。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "6", "Xinjiang et NO : 4–6℃ au-dessus de la normale.",
     "新疆、西北中部偏高4到___℃。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "3", "N de la Chine et NE : 1–3℃ sous la normale, 3–6 déc.",
     "华北北部、东北偏低1到___℃。", instr="Compléter", size=20, gap=6)
e.ex("B2", "完成句子", "预报", "Trois barres : prévision, pas températures mesurées.",
     "图里三根柱子，都是___，不是已经量完的事实。", instr="Compléter", size=20, gap=6)
e.head("D　词语配对　Appariement", 25)
e.match_set("B2", "词汇配对",
            ["说法", "数据", "预报", "距平"],
            ["还没发生的事，先猜一猜",
             "比常年高多少，或者低多少",
             "别人说的话，不一定是真的",
             "量出来的数字"],
            ["c", "d", "a", "b"],
            ["说法 = une affirmation, c", "数据 = des chiffres mesurés, d", "预报 = une prévision, a", "距平 = l'écart par rapport à la normale, b"],
            instr="Associe les mots")
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-shendu.svg")
print("P6 saved, exercises so far:", len(REG))
