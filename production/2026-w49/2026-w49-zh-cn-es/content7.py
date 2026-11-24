# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Foco de lengua", "Lucerna", "语言聚焦　三个级别，三个主题　Tres niveles, tres temas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　Palabras de invierno", 24)
a.para("Palabras de esta semana: 寒潮 (háncháo, una ola de frío), 降温 (jiàngwēn, (de la temperatura) bajar), 偏高 (piāngāo, por encima de lo normal), 偏低 (piāndī, por debajo de lo normal), 略 (lüè, ligeramente, un poco).", 21.5)
a.glossline("Los clasificadores siguen importando: 一股冷空气 (una masa de aire frío), 一场雪 (una nevada), 一件厚外套 (un abrigo grueso).")
a.ex("A2", "完成句子", "股", "一股冷空气 — una masa de aire frío.",
     "一___冷空气来了，气温降下来了。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "B", "寒潮 significa ola de frío.",
     "「寒潮」是什么意思？ A. 天气很热 · B. 很冷的空气来了，气温一下子降下来 · C. 下雨", size=20, gap=10)
a.ex("A2", "完成句子", "偏低", "1–3℃ por debajo de lo normal.",
     "华北北部、东北气温___1到3℃。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "C", "Una nevada lleva 场, no 股 ni 座.",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("Una más para practicar: 「家里有暖气吗？」 (¿Hay calefacción en casa?) Cuando llegue el invierno, pregunta primero y luego ponte un abrigo.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Hora y fechas", 24)
b.para("En chino las horas van de mayor a menor: año, mes, día, día de la semana, parte del día, hora. Ejemplos de este número: 「12月1日星期二」 (mar 1 dic.), 「12月5日星期六」 (sáb 5 dic.), 「12月6日星期日」 (dom 6 dic.), 「12月7日星期一」 (lun 7 dic.). La unidad mayor primero, sin desorden.", 21.5)
b.glossline("Así, el inglés «Saturday, Dec 5» se convierte en 12月5日星期六.")
b.ex("B1", "单选", "A", "El 1 dic. es martes — 星期二.",
     "「12月1日」是星期几？ A. 星期二 · B. 星期一 · C. 星期六", size=20, gap=10)
b.ex("B1", "完成句子", "六", "《西游记之真假美猴王》 se estrena el sábado, 5 dic.",
     "《西游记之真假美猴王》在12月5日星期___上映。", instr="Completa", size=20, gap=10)
b.ex("B1", "单选", "A", "De mayor a menor: 6 dic., domingo.",
     "哪个顺序对？ A. 12月6日星期日 · B. 星期日12月6日 · C. 星期日 CBA 12月6日", size=20, gap=10)
b.ex("B1", "完成句子", "7", "Las Nieves Mayores caen el 7 dic.",
     "大雪在12月___日星期一。", instr="Completa", size=20, gap=10)
b.para("Dos palabras más: 凌晨 (língchén) son las horas pequeñas tras la medianoche, antes del amanecer; 傍晚 (bàngwǎn) es el rato corto justo antes de que oscurezca.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　Previsión y hechos", 24)
c.para("Cuando una noticia incluye una afirmación (说法), separa tres tipos de frases: afirmaciones (说法), datos (数据) y pronósticos (预报). La página 6 es el ejemplo: 「降温4到6℃」 es un pronóstico de la oficina meteorológica: esperado, aún no contado — mientras que las reservas de carbón de 2.1亿吨 son datos ya contados, no una suposición.", 21.5)
c.glossline("Pregunta ante cada número: ¿de quién es y cuándo se midió?")
c.ex("B2", "单选", "C", "Un pronóstico de la oficina meteorológica.",
     "「12月3日到6日偏低1到3℃」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — un pronóstico, aún no un hecho.",
     "「26到28日要降温」是___，还没发生。", instr="Completa", size=20, gap=10)
c.ex("B2", "单选", "B", "Primero los datos y la fuente; el titular, al final.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — números medidos, no afirmaciones.",
     "读新闻的时候，先看___，再看说法。", instr="Completa", size=20, gap=10)
c.para("Pruébalo tú: en el cuadro del calendario de la página 1, 「12月1日」 es una fecha — un dato. Las palabras de un anuncio son afirmaciones. ¿Sabes distinguirlas?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去打疫苗」", "→ 「他开心地去打疫苗。」", "地 (de) marca cómo se hace una acción."),
    ("「雪下的很大」", "→ 「雪下得很大。」", "得 (de) une verbo + grado: 下得大."),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "Orden: número + clasificador + sustantivo."),
    ("「寒潮来了，天气更热了」", "→ 「寒潮来了，天气更冷了。」", "Una ola de frío trae frío, no calor: fíjate en el significado, no solo en la gramática."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　Clínica de errores", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「一边看预报，一边加衣服。」La estructura 一边…一边… hace dos cosas a la vez."
wcn = "Estructura: 一边 … 一边 … — mientras haces X, también haces Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Estructura de frase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月1日，我打印了四六级准考证。12月5日，我想去看《西游记之真假美猴王》。12月6日晚上，我要看辽宁对广东的比赛。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.5曾预告本期（VOL.6）刊登真实来信和最佳作文；截至11月23日截稿，仍未收到，继续征集，顺延至VOL.7。延期不是取消。Nota de la redacción: VOL.5 prometió cartas reales en VOL.6; hasta el 23 nov. no llegó ninguna. Aplazado, no cancelado — trasladado a VOL.7."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Rincón de lectores", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- P7 image (brush) below the letters box ----
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 130)
cy7 = caption(p, bx, iy7 + 130, CW, "毛笔（资料图）。写中文，先从一笔一画开始。",
              "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Frases de la semana (textuales, de los artículos de este número)", 27, "sans", True, OLIVE)
quotes = [
    ("「冬天到底冷不冷」", "¿Hace frío este invierno, o no?", "página 1"),
    ("「冷一阵、暖一阵」", "Un rato frío, un rato templado.", "página 1"),
    ("「小到中雪为主」", "Sobre todo nieve ligera a moderada.", "página 1"),
    ("「先打疫苗，再出门」", "Primero la vacuna, luego a la calle.", "página 2"),
    ("「大圣回来了」", "El Rey Mono ha vuelto.", "página 3"),
    ("「辽宁打广东」", "Liaoning juega contra Guangdong.", "página 4"),
    ("「总体偏暖」", "Más cálido de lo normal en conjunto.", "página 6"),
    ("「先看预报，再加衣服」", "Mira primero el pronóstico, luego ponte el abrigo.", "página 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　La próxima semana (VOL.7)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.7：大雪过了，四六级考完了，冬天怎么过？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
