# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-es/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 青年 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Juventud", "Lucerna", "Level B1　考研初试，这个周末　El fin de semana del examen de posgrado")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("考研初试，这个周末", 32)
f.byline("Redacción Lucerna　Nivel de lectura B1")
f.para("2027年全国硕士研究生招生考试，初试在12月19日星期六到20日星期日举行了。这一周的周末，347万考生走进了考场。")
f.para("时间表是这样：19日上午，思想政治理论、管理类综合能力；19日下午，外国语；20日上午，业务课（一）；20日下午，业务课（二）。")
f.para("广东一省，报名人数就有19.05万人。全国347万人报名，比去年多4万——三连降之后，第一次回升。人数怎么读？第6版接着讲。")
f.para("考前最后一周，三件事要先准备好：准考证、身份证、文具。准考证早就开放下载，考生提前打好带好。考点在哪里，也提前去看一次，不等当天才找路。")
f.para("考完试，然后呢？初试结束不是结束：复试在明年春天，成绩以教育部和报考学校的公告为准。考完先好好睡一觉，再想后面的事。")
f.para("考场外面，还有一件事：每年考研一结束，“出考场第一反应”就上热搜。有人笑，有人哭，有人说“数学太难了”。今年的第一反应，见下面的结果框。")
f.gloss("chūshì 初试 — el examen de primera ronda (escrito) · bàomíng 报名 — inscribirse · zhǔnkǎozhèng 准考证 — el resguardo del examen · fùshì 复试 — el examen de segunda ronda (entrevista).")
f.box("这一周的高频词　Vocabulario", [
    ("初试 — 笔试，先考这一轮。", "serif", False, INK, 20, 1.35),
    ("复试 — 面试，在明年春天。", "serif", False, INK, 20, 1.35),
])
f.box("考试清单　Lista de control", [
    ("准考证 — 要打出来，带好。", "serif", False, INK, 20, 1.35),
    ("身份证 — 不能忘带。", "serif", False, INK, 20, 1.35),
    ("文具 — 要提前准备好。", "serif", False, INK, 20, 1.35),
    ("考点 — 要提前去看一次。", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: study + facts + 考研结果 + 你呢
ix = COLX[3]
image(p, "study.jpg", ix, 200, CW, 220)
cy3 = caption(p, ix, 420, CW, "备考的书桌（资料图）。初试这个周末考完了，先打准考证，再进考场。",
              "Photo: Gnarlycraig — Public domain (Wikimedia Commons)")
facts = ["12月19–20日 — 考研初试",
         "347万人 — 全国报名人数",
         "19.05万人 — 广东报名人数",
         "12月20日 — 初试结束"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "考试小日历　Fechas de exámenes", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["考研初试12月20日结束：347万考生考完两天。19日上午政治考完，“考研政治选择题难”上了热搜。官方不公布答案，成绩要在2027年1月底前发布，复试在明年春天。",
    "El examen terminó el 20 de diciembre: 3,47 millones de candidatos completaron dos días de pruebas. Tras el examen de política de la mañana del 19 de diciembre, «las preguntas de opción múltiple de política son difíciles» fue tendencia. No se publican respuestas oficiales; las notas saldrán antes de finales de enero de 2027 y las entrevistas serán la próxima primavera."]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "考研结果　Resultados del examen", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + th + 26
etvous = "你呢？你考过研吗？考试前一天晚上，你睡得着吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Te has presentado alguna vez al examen de posgrado? ¿Pudiste dormir la noche anterior? Escribe dos frases en chino.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Te has presentado alguna vez al examen de posgrado? ¿Pudiste dormir la noche anterior? Escribe dos frases en chino.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Ejercicios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　读一读选一选　Leer y elegir", 25)
e.glossline("Lee la página 5 y elige la mejor respuesta.")
e.ex("B1", "单选", "C", "El 19–20 de diciembre.",
     "考研初试在哪两天？ A. 12月14–15日 · B. 12月16–17日 · C. 12月19–20日", size=20, gap=6)
e.ex("B1", "单选", "B", "Sábado por la mañana: política / gestión.",
     "19日上午考什么？ A. 外国语 · B. 思想政治理论、管理类综合能力 · C. 业务课（一）", size=20, gap=6)
e.ex("B1", "单选", "A", "3,47 millones se inscribieron.",
     "全国报名人数是多少？ A. 347万人 · B. 474万人 · C. 343万人", size=20, gap=6)
e.ex("B1", "单选", "B", "190.500 en Guangdong.",
     "广东报名人数是多少？ A. 347万人 · B. 19.05万人 · C. 4万人", size=20, gap=6)
e.ex("B1", "单选", "A", "Imprime el resguardo antes del examen.",
     "准考证没打，怎么办？ A. 赶紧打出来 · B. 等考完再打 · C. 不用打", size=20, gap=6)
e.head("B　词语填空　Huecos de palabras", 25)
e.glossline("Rellena cada hueco con la palabra correcta.")
e.ex("B1", "完成句子", "19", "La primera ronda es el 19–20 dic.",
     "考研初试在12月___日到20日举行。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "347", "3,47 millones de personas se inscribieron.",
     "全国报名人数是___万人。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "19.05", "190.500 en Guangdong.",
     "广东报名人数是___万人。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "外国语", "Sábado por la tarde: lengua extranjera.",
     "19日下午考___。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "一", "Asignatura profesional (I) el domingo por la mañana.",
     "20日上午考业务课（___）。", instr="Completa", size=20, gap=6)
e.head("C　时间与数字　Horas y números", 25)
e.glossline("Responde con fechas y números de la página 5.")
e.ex("B1", "完成句子", "管理类", "Capacidad integral de gestión.",
     "19日上午考思想政治理论、___综合能力。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "二", "Asignatura profesional (II) el domingo por la tarde.",
     "20日下午考业务课（___）。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "4", "40.000 más que el año pasado.",
     "全国报名人数比去年多___万。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "文具", "Resguardo, documento de identidad, material de escritura.",
     "考前三件事：准考证、身份证、___。", instr="Completa", size=20, gap=6)
e.head("D　词语配对　Emparejar", 25)
e.match_set("B1", "词汇配对",
            ["初试", "复试", "报名", "准考证"],
            ["考试的入场券，先打出来",
             "笔试，第一轮考试",
             "先登记名字，才能参加考试",
             "面试，在明年春天"],
            ["b", "d", "c", "a"],
            ["初试 = el examen escrito de primera ronda, b", "复试 = el examen de segunda ronda, d", "报名 = inscribirse, c", "准考证 = el resguardo del examen, a"],
            instr="Empareja las palabras")
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-qingnian.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 深读 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深读　Lectura profunda", "Lucerna", "Level B2　考研人数：三连降后回升　Leyendo los números")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("347万：三连降之后，第一次回升", 32)
f.byline("Redacción Lucerna　Nivel de lectura B2")
f.para("教育部11月13日公布：2027年全国硕士研究生招生考试，报名人数347万。这个数字，只比去年多4万，增幅1.2%。可是，它终结了一个持续三年的叙事：从2023年474万的峰值，一路下探到2026年343万，曲线第一次拐了头。")
f.para("先把五年连起来看：2023年474万，2024年438万，2025年388万，2026年343万，2027年347万。三年连降，一共减了131万；到了2027年，回头加了4万。")
f.para("回升4万，是什么意思？先看大数：347万仍然比2023年的峰值少127万。“考研热”没有回到高点，只是停止了下跌。再看口径：报名人数是全国规模，不是你那个专业的竞争人数；报录比——报考人数和录取人数的比——才更接近你个人的难度。")
f.para("数字还会骗人吗？会。考试之前，网上流传的测算集中在315万到335万之间，网传数字更低；实际公布347万，高出测算上限约12万。拿预测数字做备考和择校决策，本身就需要重新审视。")
f.para("读数字，先问三个问题：这是谁的数字？是哪一年的？是报名人数，还是录取人数？先看数字，再看说法，曲线拐头也不慌。")
f.gloss("bàomíng rénshù 报名人数 — el número de solicitantes · bàolùbǐ 报录比 — la proporción solicitantes/admitidos · fēngzhí 峰值 — el máximo · guǎi 拐 — (de una tendencia) girar.")
f.head("这一周，先看什么", 25)
f.para("先看曲线，再看说法：三连降后回升4万，是事实；“考研又热了”，是说法。事实和说法，分得清吗？")
f.end_report()

# ---- applicants chart (cols 0-2, horizontal bars) ----
ly = 1210
p.text(MX, ly + 26, "考研报名人数（万人）　Solicitantes del examen de posgrado (millones)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
rows = [("2023年", 474, "474万"),
        ("2024年", 438, "438万"),
        ("2025年", 388, "388万"),
        ("2026年", 343, "343万"),
        ("2027年", 347, "347万")]
SCALE = 1.85
BARX0 = MX + 180
by0 = ly + 60
for i, (name, val, lab) in enumerate(rows):
    yy = by0 + i * 46
    p.text(MX, yy + 28, name, 23, "sans", True, INK)
    bw_ = val * SCALE
    p.rect(BARX0, yy + 4, bw_, 28, fill=OLIVE if i == 4 else CLOTH)
    p.text(BARX0 + bw_ + 14, yy + 28, lab, 23, "serif", True, INK)
p.para(MX, by0 + 5 * 46 + 12, "柱子按报名人数画，标签写的是人数。数据来源：教育部（2026年11月13日公布）。报名人数不是录取人数，只供练习读图。Datos: Ministerio de Educación, 13 de noviembre de 2026. Solicitantes, no admitidos. Solo para practicar la lectura de gráficos.", 20.5, "serif", False, GREY, 1323, 1.4)

# col 3: key points + three questions + 你呢
ix = COLX[3]
facts = ["峰值 — 2023年474万，近年最高",
         "三连降 — 2024–2026年，三年减131万",
         "回升4万 — 2027年347万，第一次回升",
         "报录比 — 报考人数和录取人数的比"]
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
      "2. 数据是谁公布的？哪一年？",
      "3. 报名人数和录取人数，分得清吗？"]
qh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in qs) + 30
p.rect(ix, ay3, CW, qh, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "读新闻三问　Tres preguntas", 24, "sans", True, OLIVE)
yy3 += 52
for t in qs:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + qh + 26
etvous = "你呢？你觉得考研人数还会涨吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Crees que el número de solicitantes seguirá subiendo? Escribe dos frases en chino.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Crees que el número de solicitantes seguirá subiendo? Escribe dos frases en chino.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P6 col3 ends", ey3 + eh)

# ---- P6 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Ejercicios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　读一读选一选　Leer y elegir", 25)
e.glossline("Lee la página 6 y elige la mejor respuesta.")
e.ex("B2", "单选", "A", "3,47 millones.",
     "2027年考研报名人数是多少？ A. 347万 · B. 343万 · C. 474万", size=20, gap=6)
e.ex("B2", "单选", "B", "40.000 más.",
     "报名人数比去年多了多少？ A. 127万 · B. 4万 · C. 131万", size=20, gap=6)
e.ex("B2", "单选", "C", "2023: 4,74 millones.",
     "哪一年是近年峰值？ A. 2024年 · B. 2026年 · C. 2023年", size=20, gap=6)
e.ex("B2", "单选", "A", "Una afirmación, no un número.",
     "“考研又热了”是什么？ A. 一种说法 · B. 一个数据 · C. 一个预报", size=20, gap=6)
e.ex("B2", "单选", "B", "Solicitantes y admitidos.",
     "报录比是什么的比？ A. 报名人数和考试人数 · B. 报名人数和录取人数 · C. 录取人数和毕业人数", size=20, gap=6)
e.head("B　词语填空　Huecos de palabras", 25)
e.glossline("Rellena cada hueco con la palabra correcta.")
e.ex("B2", "完成句子", "474", "4,74 millones en 2023, el máximo reciente.",
     "2023年报名人数___万，是近年峰值。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "438", "4,38 millones en 2024.",
     "2024年报名人数降至___万。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "388", "3,88 millones en 2025.",
     "2025年报名人数进一步降至___万。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "131", "Tres años de caídas restaron 1,31 millones.",
     "三年里，报名人数一共减了___万。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "127", "474 − 347 = 127.",
     "2027年比2023年峰值少___万。", instr="Completa", size=20, gap=6)
e.head("C　图表读数　Leer el gráfico", 25)
e.glossline("Lee el gráfico de la página 6.")
e.ex("B2", "完成句子", "343", "3,43 millones en 2026, último año de las tres caídas.",
     "2026年报名人数___万，是三连降的最后一年。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "347", "3,47 millones en 2027, 40.000 más que en 2026.",
     "2027年报名人数___万，比2026年多4万。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "335", "Los pronósticos iban de 3,15 a 3,35 millones.",
     "网上测算集中在315万到___万之间。", instr="Completa", size=20, gap=6)
e.ex("B2", "完成句子", "12", "Unas 120.000 por encima del pronóstico más alto.",
     "实际公布347万，高出测算上限约___万。", instr="Completa", size=20, gap=6)
e.head("D　词语配对　Emparejar", 25)
e.match_set("B2", "词汇配对",
            ["报名人数", "报录比", "峰值", "说法"],
            ["别人说的话，不一定是真的",
             "曲线最高的那一点",
             "报考的人数",
             "报考人数和录取人数的比"],
            ["c", "d", "b", "a"],
            ["报名人数 = el número de solicitantes, c", "报录比 = la proporción solicitantes/admitidos, d", "峰值 = el máximo, b", "说法 = una afirmación, a"],
            instr="Empareja las palabras")
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-shendu.svg")
print("P6 saved, exercises so far:", len(REG))
