# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-es/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Lengua", "Lucerna", "语言聚焦　三个级别，三个主题　Tres niveles, tres temas")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬至的量词　Clasificadores", 24)
a.para("Las palabras de invierno piden clasificador: 一盘饺子 (un plato de jiaozi), 一碗汤圆 (un cuenco de tangyuan), 一个平安果 (una manzana de la paz), 一张门票 (una entrada). El clasificador indica la forma.", 21.5)
a.glossline("Dilo: 冬至吃一盘饺子，平安夜送一个平安果。")
a.ex("A2", "单选", "B", "Un plato de jiaozi.", "哪个说法对？ A. 一碗饺子皮 · B. 一盘饺子 · C. 一张饺子", size=20, gap=10)
a.ex("A2", "完成句子", "碗", "Un cuenco de tangyuan.", "冬至吃一___汤圆。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "C", "Una entrada lleva 张.", "哪个说法对？ A. 一个门票 · B. 一盘门票 · C. 一张门票", size=20, gap=10)
a.ex("A2", "完成句子", "平安果", "Una manzana de la paz en Nochebuena.", "平安夜送一个___。", instr="Completa", size=20, gap=10)
a.para("Una más: 数九的“九”是九天。81天以后，春天就不远了。", 21.5)
a.para("Práctica: 一盘饺子、一碗汤圆、一个平安果、一张门票。 Di cada uno en voz alta y haz una frase: 我买了一张门票。", 21.5)
a.para("Palabras de comida invernal: 饺子 jiǎozi, 汤圆 tāngyuán, 羊肉汤 yángròu tāng. ¿Cuál quieres probar primero? Escribe una frase: 我想吃……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　越…越…　Cada vez más", 24)
b.para("La estructura 越…越… significa cuanto más…, más…: 白天一点一点变长，天气越来越暖和。 AI越方便，亲手做越显认真。 Dos 越， un cambio.", 21.5)
b.glossline("También: ××友好型 (adaptado a xx) — 老年友好型，儿童友好型。")
b.ex("B1", "单选", "A", "Cuanto más cómoda es la IA, más destaca lo hecho a mano.", "“AI越方便，亲手做越显认真”是什么意思？ A. AI越方便，手搓越显认真 · B. AI不方便 · C. 亲手做不认真", size=20, gap=10)
b.ex("B1", "完成句子", "越", "Cada vez más cálido.", "过了冬至，天气___来越暖和。", instr="Completa", size=20, gap=10)
b.ex("B1", "单选", "B", "Adaptado a las personas mayores.", "“老年友好型”是什么意思？ A. 老年人喜欢型 · B. 对老年人友好的 · C. 老年人的朋友", size=20, gap=10)
b.ex("B1", "完成句子", "友好型", "Adaptado a los niños.", "对儿童友好的设计，叫儿童___。", instr="Completa", size=20, gap=10)
b.para("Pruébalo: 雪越大，冰城越好看。票越难买，越要早买。", 21.5)
b.para("Más práctica: 天气越冷，冰城越好看。朋友越多，跨年夜越热闹。 Haz dos frases con 越…越… sobre tu semana.", 21.5)
b.para("Dilo sobre el tiempo: 天气越冷，我越想喝热汤。朋友越多，饺子包得越快。 Tu turno: haz una frase sobre Dongzhi.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　手搓与大结果　Instantánea", 24)
c.para("Dos expresiones de moda cuentan el año: 手搓 (hecho a mano) y 大结果 (un pequeño logro dicho grande). Se usa más la IA y se valora más lo hecho a mano y los pequeños logros. 流行语是这一年的一张快照 (una instantánea del año)。", 21.5)
c.glossline("Pregunta por cada expresión de moda: ¿quién la usa y de dónde viene?")
c.ex("B2", "单选", "C", "Hecho a mano, no con un clic de IA.", "“手搓”强调什么？ A. 速度快 · B. 价格低 · C. 亲手打磨", size=20, gap=10)
c.ex("B2", "完成句子", "大结果", "Un pequeño logro dicho grande.", "把小收获也叫___。", instr="Completa", size=20, gap=10)
c.ex("B2", "单选", "A", "Una persona que trabaja con IA.", "“一人公司”是什么？ A. 一个人借助AI做事 · B. 一家大公司 · C. 一个人的办公室", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "Una instantánea del año.", "第7版说：流行语是这一年的一张___。", instr="Completa", size=20, gap=10)
c.para("Pruébalo tú: 你今年的大结果是什么？用中文写一句。", 21.5)
c.para("Una palabra más: 夯爆了 (hāngbào le) — explotar, hacerse viral. 这部电影夯爆了，到处都在说。 Úsala entre amigos, no en escritura formal.", 21.5)
c.para("Piensa: ¿qué expresión seguirá viva el año que viene: 手搓， 大结果 o 一人公司？ Escribe tu respuesta en chino, con una razón: 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「冬至是12月21日。」", "→ 「今年冬至是12月22日星期二。」", "En China este año, Dongzhi es el 22 dic."),
    ("「圣诞节放假。」", "→ 「大陆圣诞节不是法定假日。」", "La Navidad no es día festivo oficial en el continente."),
    ("「冰雪大世界12月24日开园。」", "→ 「12月16日10时开园，24日起票价328元。」", "Abrió el 16 dic.; 328 yuanes desde el 24 dic."),
    ("「练习预算就是真实价格。」", "→ 「练习数据不是真实价格。」", "Los datos de práctica no son precios reales."),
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
wt = "「AI越方便，亲手做越显认真。」越…越…：一个变，另一个也跟着变。"
wcn = "Estructura: 越 … 越 … — cuanto más …, más …."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Estructura de la semana", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小梅。12月22日冬至，我和妈妈包饺子。12月24日平安夜，我给朋友送一个平安果。12月27日，我想去滑雪。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月14日，仍未收到，顺延至VOL.10。延期不是取消（TO-FILL-9，到期2026-12-28）。 Nota de la redacción: sin cartas reales hasta el 14 dic., inclusive. Aplazado al VOL.10, no cancelado."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Rincón del lector", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 126)
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写中文，先从一笔一画开始。", "Foto: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Frases de la semana (literales, de los artículos de este número)", 27, "sans", True, OLIVE)
quotes = [
    ("「赶在圣诞周迎客」", "Recibir a los visitantes en la semana de Navidad.", "pág. 1"),
    ("「北饺子，南汤圆」", "Jiaozi en el norte, tangyuan en el sur.", "pág. 2"),
    ("「国产片唱主角」", "El cine chino lleva la iniciativa.", "pág. 3"),
    ("「滑雪季正热」", "La temporada de esquí está en pleno auge.", "pág. 4"),
    ("「手搓也是一种认真」", "Lo hecho a mano también es una forma de cuidado.", "pág. 5"),
    ("「先算账，再出发」", "Haz primero las cuentas y luego sal.", "pág. 6"),
    ("「81天以后，春天就不远了」", "Tras 81 días, la primavera está cerca.", "pág. 1"),
    ("「先看数字，再看说法」", "Revisa primero las cifras y luego las afirmaciones.", "pág. 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　La semana que viene (VOL.10)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.10：跨年夜12月31日《沙丘3》来了，元旦放假3天，1月5日冰雪节开幕，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
