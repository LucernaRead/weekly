# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-es/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 青年 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Juventud", "Lucerna", "Level B1　12月12日三件事　12 dic.: tres cosas en un día")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("12月12日：一天三件事", 32)
f.byline("Redacción Lucerna　Nivel de lectura B1")
f.para("12月12日星期六，是这一年里少有的日子：三件青年生活里的大事，撞在同一天。上午考四级，下午考六级，晚上看电影、买东西。这一天，怎么安排？")
f.para("第一件事：考试。2026年下半年，全国大学英语四、六级笔试在12月12日星期六举行。四级上午9点到11点20分，六级下午3点到5点25分。准考证12月1日上午9点起打印，入口是中国教育考试网，网址是cet-bm.neea.edu.cn。口试已经在11月21日到22日举行了：四级口试在21日，六级口试在22日。")
f.para("考完试，然后呢？成绩在考试结束后60个工作日发布，大约是2027年2月底到3月初，以考试院的公告为准。想报六级，一般要先过四级425分。考完别对答案，先好好睡一觉。")
f.para("第二件事：看电影。12月12日，《偷偷藏不住》全国上映。这部电影改编自竹已的同名小说，由张裕笛执导，朱珞宁、周皓崎主演。小说讲的是桑稚和段嘉许：藏了六年的心动，最后双向奔赴。原著在晋江文学城，收藏188万，评分9.6分。2023年，同名剧集在优酷上线，30小时热度破万。")
f.para("第三件事：双十二。12月12日是双十二购物节。这一天，很多商店、网站都有活动。先考完试，再慢慢看：买东西不着急，考试只有一天。")
f.para("还有一件事，在下个星期：考研。2027年全国硕士研究生招生考试，初试在12月19日到20日举行。教育部11月13日说：今年报名人数是347万人。准考证预计12月9日左右开放下载，窗口到12月20日。347万是报名人数，不是录取人数。冲刺最后一周：准考证、考点、文具，三件事先准备好。")
f.gloss("zhǔnkǎozhèng 准考证 — el resguardo de examen · zhuàngqī 撞期 — (de fechas) chocar, coincidir el mismo día · shuāngxìang bēnfù 双向奔赴 — correr el uno hacia el otro, mutuo · chōngcì 冲刺 — un esprint final, esprintar hasta la meta.")
f.box("这一周的高频词　Vocabulario", [
    ("准考证 — 考试的入场券，先打出来。", "serif", False, INK, 20, 1.35),
    ("撞期 — 两件事撞在同一天。", "serif", False, INK, 20, 1.35),
])
f.box("12月12日，一天怎么过　Un día", [
    ("上午 9:00–11:20 — 考四级。", "serif", False, INK, 20, 1.35),
    ("下午 15:00–17:25 — 考六级。", "serif", False, INK, 20, 1.35),
    ("晚上 — 看电影，或者买东西。", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: study + facts + 你呢
ix = COLX[3]
image(p, "study.jpg", ix, 200, CW, 220)
cy3 = caption(p, ix, 420, CW, "备考的书桌（资料图）。12月12日考四六级，先打准考证，再做真题。",
              "Photo: Gnarlycraig — Public domain (Wikimedia Commons)")
facts = ["12月12日 9:00 — 四级笔试",
         "12月12日 15:00 — 六级笔试",
         "347万人 — 考研报名人数",
         "12月19–20日 — 考研初试"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "考试小日历　Fechas de exámenes", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？12月12日，你要考试吗？考完试，你想先看电影，还是先买东西？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Tienes un examen el 12 de diciembre? Después del examen, ¿primero el cine o primero las compras? Escribe dos frases en chino.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Tienes un examen el 12 de diciembre? Después del examen, ¿primero el cine o primero las compras? Escribe dos frases en chino.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Ejercicios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　读一读选一选　Leer y elegir", 25)
e.glossline("Lee la página 5 y elige la mejor respuesta.")
e.ex("B1", "单选", "B", "El CET-4 es el 12 dic., 9:00–11:20.",
     "12月12日上午，考什么？ A. 六级 · B. 四级 · C. 考研", size=20, gap=6)
e.ex("B1", "单选", "C", "El CET-6 es por la tarde, 15:00–17:25.",
     "六级笔试在什么时候？ A. 上午9点 · B. 晚上7点35分 · C. 下午3点", size=20, gap=6)
e.ex("B1", "单选", "A", "Las credenciales se imprimen desde el 1 dic., 9:00.",
     "准考证哪天开始打印？ A. 12月1日 · B. 12月12日 · C. 11月21日", size=20, gap=6)
e.ex("B1", "单选", "B", "Primera ronda del posgrado: 19–20 dic.",
     "考研初试在哪两天？ A. 12月12日 · B. 12月19–20日 · C. 12月1–2日", size=20, gap=6)
e.ex("B1", "单选", "A", "Adaptada de la novela homónima de Zhu Yi.",
     "《偷偷藏不住》改编自什么？ A. 竹已的同名小说 · B. 一部外国电影 · C. 一个真实故事", size=20, gap=6)
e.head("B　词语填空　Huecos de palabras", 25)
e.glossline("Rellena cada hueco con la palabra correcta.")
e.ex("B1", "完成句子", "准考证", "La credencial se imprime desde el 1 dic., 9:00.",
     "12月1日9点起打印___。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "347", "3,47 millones se inscribieron al posgrado.",
     "今年考研报名人数是___万人。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "19", "La primera ronda es el 19–20 dic.",
     "考研初试在12月___日到20日举行。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "六", "CET-4 por la mañana, CET-6 por la tarde.",
     "四级上午考，___级下午考。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "12", "El CET escrito es el 12 dic.",
     "四六级笔试在___月12日举行。", instr="Completa", size=20, gap=6)
e.head("C　时间与数字　Horas y números", 25)
e.glossline("Responde con fechas y números de la página 5.")
e.ex("B1", "完成句子", "11", "El CET-4 es de 9:00 a 11:20.",
     "四级9点到___点20分结束。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "3", "El CET-6 es de 15:00 a 17:25.",
     "六级下午___点到5点25分。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "22", "El examen oral fue el 21–22 nov.",
     "口试在11月21日到___日举行。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "188", "La novela tiene 1,88 millones de colecciones en Jinjiang.",
     "原著在晋江文学城，收藏___万。", instr="Completa", size=20, gap=6)
e.head("D　词语配对　Emparejar", 25)
e.match_set("B1", "词汇配对",
            ["准考证", "报名", "冲刺", "撞期"],
            ["最后一周，全力以赴",
             "考试的入场券，先打出来",
             "两件事撞在同一天",
             "先登记名字，才能参加考试"],
            ["b", "d", "a", "c"],
            ["准考证 = la credencial, b", "报名 = inscribirse, d", "冲刺 = un esprint final, a", "撞期 = coincidir el mismo día, c"],
            instr="Empareja las palabras")
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-qingnian.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 深读 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深读　Lectura profunda", "Lucerna", "Level B2　怎么读预报　Cómo leer el pronóstico")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("先暖后冷，怎么同时成立？", 32)
f.byline("Redacción Lucerna　Nivel de lectura B2")
f.para("中央气象台11月30日上午10点发布了未来十天预报和11–14天展望。先看前面：11月30日到12月9日，全国大部气温比常年偏高2到5℃，南方偏高超过8℃。11月30日到12月2日，先来一股冷空气：黄淮以北降温4到8℃，新疆大范围降雪，有的地方下暴雪。")
f.para("再看后面：12月4日到8日，中东部有大范围雨雪。北方雨转雪或者雨夹雪，南方是小到中雨，有的地方下大到暴雨。12月5日之后，一股较强冷空气从东边、南边下来：中东部降温4到8℃，有的地方降温10到12℃，还伴着大风。")
f.para("12月9日前后，凌晨最低气温0℃线，南边压到湖北北部到黄淮南部一线。12月10日到13日，华北、黄淮、江汉的气温，由偏高转为偏低1到2℃，其他地方接近常年或者偏高。")
f.para("「总体偏暖」和「寒潮多」怎么同时成立？先分清两件事：平均数和极端事件。平均数是整个冬天的平均气温；极端事件是某几天的寒潮。平均下来偏高，不等于每天都暖；寒潮来了，照样会冷。")
f.para("再看一个词：「略」。中国气象局说，2026年到2027年的冬天，全国气温总体偏高，可是寒潮频次略偏多、冷暖起伏大。「略」就是一点点，不多。网上有人写成「寒潮更多、降温更猛」，那是夸大，不是官方的说法。")
f.para("预报是猜一猜未来，不是已经量完的事实。读预报，先问三个问题：这是谁的数字？是哪一天的？是预报，还是已经量完的事实？先看数字，再看说法，寒潮来了也不慌。")
f.gloss("jùpíng 距平 — la desviación respecto a lo normal · yùbào 预报 — un pronóstico, previsto, todavía no un hecho · piāngāo 偏高 — por encima de lo normal · piāndī 偏低 — por debajo de lo normal.")
f.head("这一周，先看什么", 25)
f.para("先看预报，再穿厚外套：12月5日之后降温，厚外套先准备好。再看身体：流感季，疫苗先打好。冬天不是「更冷了」，也不是「每天都暖」：平均下来偏高，中间夹着几股冷空气，一会儿冷，一会儿暖，变化很大。")
f.end_report()

# ---- temperature departure chart (cols 0-2, diverging from zero) ----
ly = 1210
p.text(MX, ly + 26, "气温距平：比常年高多少、低多少　¿A qué distancia de lo normal? (pronóstico, °C)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
rows = [("全国大部 11月30日–12月9日", 5, "偏高2~5℃"),
        ("南方", 8, "偏高超8℃"),
        ("华北、黄淮、江汉 12月10–13日", -2, "偏低1~2℃")]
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
p.para(MX, by0 + 3 * 50 + 12, "Las barras terminan en el extremo lejano de cada intervalo; las etiquetas dan el intervalo. 柱子画到区间的远端，标签写的是区间。数据来源：中央气象台11月30日10点未来十天预报及11–14天展望。预报不是已经量完的事实，只供练习读图。Un pronóstico es una suposición sobre el futuro, no un hecho. Solo para practicar la lectura.", 20.5, "serif", False, GREY, 1323, 1.4)

# col 3: key points + three questions + 你呢
ix = COLX[3]
facts = ["平均数 — 整个冬天的平均气温",
         "极端事件 — 某几天的寒潮",
         "「略偏多」— 多一点点，不多",
         "预报 — 猜一猜未来，不是事实"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "深读要点　Ideas clave", 24, "sans", True, OLIVE)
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
p.text(ix + 22, yy3 + 26, "读新闻三问　Tres preguntas", 24, "sans", True, OLIVE)
yy3 += 52
for t in qs:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + qh + 26
etvous = "你呢？你觉得今年冬天冷吗？你那里下雪了吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Te parece frío este invierno? ¿Ha nevado donde vives? Escribe dos frases en chino.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Te parece frío este invierno? ¿Ha nevado donde vives? Escribe dos frases en chino.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P6 col3 ends", ey3 + eh)

# ---- P6 exercises ----
ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Ejercicios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　读一读选一选　Leer y elegir", 25)
e.glossline("Lee la página 6 y elige la mejor respuesta.")
e.ex("B2", "单选", "A", "30 nov.–9 dic.: de 2 a 5 ℃ por encima de lo normal.",
     "11月30日到12月9日，全国大部气温怎么样？ A. 偏高2到5℃ · B. 偏低1到2℃ · C. 和常年一样", size=20, gap=6)
e.ex("B2", "单选", "B", "Tras el 5 de dic., baja de 4 a 8 ℃, localmente de 10 a 12 ℃.",
     "12月5日之后，冷空气带来什么？ A. 升温 · B. 降温4到8℃，有的地方10到12℃ · C. 什么都不变", size=20, gap=6)
e.ex("B2", "单选", "C", "El norte de China, la región de Huang-Huai y Jianghan están por debajo de lo normal, del 10 al 13 de diciembre.",
     "12月10日到13日，哪里气温转偏低？ A. 南方 · B. 全国各地 · C. 华北、黄淮、江汉", size=20, gap=6)
e.ex("B2", "单选", "B", "Promedio y fenómeno extremo: dos cosas distintas.",
     "冬天平均偏高，寒潮又来了，怎么同时成立？ A. 预报写错了 · B. 平均数和极端事件是两回事 · C. 冬天没有寒潮", size=20, gap=6)
e.ex("B2", "单选", "A", "略 significa «ligeramente» — un poco más.",
     "「寒潮频次略偏多」里的「略」是什么意思？ A. 一点点，不多 · B. 很多 · C. 没有", size=20, gap=6)
e.head("B　词语填空　Huecos de palabras", 25)
e.glossline("Rellena cada hueco con la palabra correcta.")
e.ex("B2", "完成句子", "5", "Casi siempre, de 2 a 5 ℃ por encima de lo normal.",
     "全国大部前期偏高2到___℃。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "8", "Al norte de la región de Huang-Huai, la caída es de 4 a 8 ℃.",
     "11月30日到12月2日，黄淮以北降温4到___℃。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "8", "Después del 5 de diciembre, la temperatura baja de 4 a 8 ℃.",
     "12月5日之后，中东部降温4到___℃。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "北", "La línea de 0 ℃ se desplaza hacia el sur hasta el norte de Hubei.",
     "0℃线南压到湖北___部。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "距平", "jùpíng — la desviación respecto a lo normal.",
     "气温比常年高多少、低多少，叫气温___。", instr="Completa", size=20, gap=6)
e.head("C　图表读数　Leer el gráfico", 25)
e.glossline("Lee el gráfico de la página 6.")
e.ex("B2", "完成句子", "2", "Casi siempre, de 2 a 5 ℃ por encima de lo normal.",
     "全国大部偏高___到5℃。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "8", "El sur está a más de 8 ℃ por encima de lo normal.",
     "南方偏高超过___℃。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "2", "El norte de China, Huang-Huai y Jianghan están de 1 a 2 ℃ por debajo de lo normal, del 10 al 13 de diciembre.",
     "华北、黄淮、江汉偏低1到___℃。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "预报", "Tres barras: pronóstico, no temperaturas medidas.",
     "图里三根柱子，都是___，不是已经量完的事实。", instr="Completa", size=20, gap=6)
e.head("D　词语配对　Emparejar", 25)
e.match_set("B2", "词汇配对",
            ["说法", "数据", "预报", "距平"],
            ["还没发生的事，先猜一猜",
             "比常年高多少，或者低多少",
             "别人说的话，不一定是真的",
             "量出来的数字"],
            ["c", "d", "a", "b"],
            ["说法 = una afirmación, c", "数据 = números medidos, d", "预报 = un pronóstico, a", "距平 = la desviación respecto a lo normal, b"],
            instr="Empareja las palabras")
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-shendu.svg")
print("P6 saved, exercises so far:", len(REG))
