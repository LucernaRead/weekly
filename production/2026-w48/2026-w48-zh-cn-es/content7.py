# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-es/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Foco de lengua", "Lucerna", "语言聚焦　三个级别，三个主题　Tres niveles, tres temas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冠军与供暖　Campeón", 24)
a.para("Palabras de esta semana: 冠军 (guànjūn, el campeón), 亚军 (yàjūn, el segundo), 供暖 (gōngnuǎn, la calefacción central), 暖气 (nuǎnqì, la calefacción, un radiador), 寒潮 (háncháo, una ola de frío), 保暖 (bǎonuǎn, mantenerse abrigado).", 21.5)
a.glossline("Los clasificadores siguen importando: 一座奖杯 (un trofeo), 一股冷空气 (una masa de aire frío), 一件厚外套 (un abrigo grueso).")
a.ex("A2", "完成句子", "座", "奖杯 lleva el clasificador 座 zuò.",
     "BLG捧起了___奖杯。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "A", "冠军 significa el campeón, el ganador.",
     "「冠军」是什么意思？ A. 比赛里第一名 · B. 比赛里第二名 · C. 练习赛", size=20, gap=10)
a.ex("A2", "完成句子", "冠军", "guànjūn — el campeón; BLG lo ganó el 15 nov.",
     "11月15日，BLG拿了___。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "A", "Un abrigo grueso lleva 件, no 座 ni 股.",
     "哪个说法对？ A. 一件厚外套 · B. 一座厚外套 · C. 一股厚外套", size=20, gap=10)
a.para("Una más para practicar: 「家里有暖气吗？」 (¿Hay calefacción en casa?) Cuando llegue el invierno, pregunta primero y luego ponte un abrigo.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Hora y fechas", 24)
b.para("El chino da los tiempos de mayor a menor: año, mes, día, día de la semana, parte del día, hora. Ejemplos de este número: 「11月27日星期五」 (vie. 27 nov.), 「11月28日星期六」 (sáb. 28 nov.), 「11月29日星期日」 (dom. 29 nov.). La unidad mayor primero, nada fuera de orden.", 21.5)
b.glossline("Así, el inglés «Friday, Nov 27» se convierte en 11月27日星期五.")
b.ex("B1", "单选", "A", "El 27 nov. es viernes — 星期五.",
     "「11月27日」是星期几？ A. 星期五 · B. 星期六 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "五", "El Black Friday es el viernes 27 nov.",
     "黑五在11月27日星期___。", instr="Completa", size=20, gap=10)
b.ex("B1", "单选", "A", "Orden de mayor a menor: 27 nov., viernes.",
     "哪个顺序对？ A. 11月27日星期五 · B. 星期五11月27日 · C. 星期五黑五11月27日", size=20, gap=10)
b.ex("B1", "完成句子", "29", "La semana de la ópera se cierra el 29 nov.",
     "粤剧周闭幕在11月___日。", instr="Completa", size=20, gap=10)
b.para("Dos palabras más: 凌晨 (língchén) son las horas pequeñas tras la medianoche, antes del amanecer; 傍晚 (bàngwǎn) es el rato corto justo antes de que oscurezca.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　读新闻　Leer las noticias", 24)
c.para("Cuando una noticia contiene una afirmación (说法), separa tres tipos de frases: afirmaciones (说法), datos (数据) y pronósticos (预报). La página 6 es el ejemplo: 「降温6到10℃」 es un pronóstico de la oficina meteorológica: esperado, aún no contado — mientras que la reserva de carbón de 2.1亿吨 es un dato publicado, ya contado, no una suposición.", 21.5)
c.glossline("Pregunta ante cada número: ¿de quién es y cuándo se midió?")
c.ex("B2", "单选", "B", "「降温6到10℃」: pronóstico de la oficina meteorológica.",
     "「降温6到10℃」在第6版里是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — números medidos, no afirmaciones.",
     "读新闻的时候，先看___，再看说法。", instr="Completa", size=20, gap=10)
c.ex("B2", "单选", "B", "Primero los datos y la fuente; el titular, al final.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — un pronóstico, aún no un hecho.",
     "「两股冷空气要来了」是___，还没发生。", instr="Completa", size=20, gap=10)
c.para("Pruébalo tú mismo: en el recuadro del calendario de la página 1, 「11月27日」 es una fecha, un dato. Las palabras de un anuncio son afirmaciones. ¿Sabes distinguirlas?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去开暖气」", "→ 「他开心地去开暖气。」", "地 (de) marca cómo se hace una acción."),
    ("「暖气来的很快」", "→ 「暖气来得很快。」", "得 (de) une verbo + grado: 来得快."),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "Orden: número + clasificador + sustantivo."),
    ("「黑五在星期五11月27日」", "→ 「黑五在11月27日，星期五。」", "Las horas van de mayor a menor: el día de la semana al final."),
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
wt = "「先看预报，再加衣服。」La estructura 先…再… da el orden de las acciones."
wcn = "Estructura: 先 … 再 … — primero X, luego Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Estructura de frase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。11月15日凌晨3点，我早起看了S16总决赛，BLG 3比1赢了GEN，真好看！11月27日黑五，我想买一件厚外套。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.4曾预告本期刊登真实来信和最佳作文；截至11月16日截稿，仍未收到，继续征集。延期不是取消。Nota de la redacción: VOL.4 prometió cartas reales en VOL.5; no llegó ninguna antes del 16 nov. Aplazado, no cancelado."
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
              "Foto: Mx. Granger — CC0 (Wikimedia Commons)")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Frases de la semana (textuales, de los artículos de este número)", 27, "sans", True, OLIVE)
quotes = [
    ("「BLG是冠军」", "El campeón es BLG.", "página 4"),
    ("「供暖来了」", "La calefacción está en marcha.", "página 2"),
    ("「粤剧唱了二十四天」", "La ópera cantó durante veinticuatro días.", "página 3"),
    ("「让一追三」", "Perdió una y luego ganó tres.", "página 1"),
    ("「黑五买进口货」", "El Black Friday es para las importaciones.", "página 5"),
    ("「先看数据，再看广告」", "Primero los datos, luego los anuncios.", "página 6"),
    ("「先打开看一看，再确认收货」", "Abre y revisa primero, luego confirma.", "página 5"),
    ("「冬天怎么过」", "Cómo pasar el invierno.", "página 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 120
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 120 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　La semana que viene (VOL.6)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.6：冬天更冷了，雪下得大不大？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
