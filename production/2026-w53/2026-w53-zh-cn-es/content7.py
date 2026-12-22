# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-es/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Lengua", "Lucerna", "语言聚焦　三个级别，三个主题　Tres niveles, tres temas")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　跨年的量词　Clasificadores", 24)
a.para("Las palabras de Año Nuevo quieren clasificadores: 一张车票 (un billete de tren), 一班火车 (un tren), 一场晚会 (una gala), 一座山 (una montaña). El clasificador dice la forma.", 21.5)
a.glossline("Dilo: 我买了一张车票，跨年夜看一场晚会。")
a.ex("A2", "单选", "B", "Para el billete de tren se usa 张.", "哪个说法对？ A. 一座车票 · B. 一张车票 · C. 一场车票", size=20, gap=10)
a.ex("A2", "完成句子", "场", "Para la gala se usa 场.", "跨年夜看一___晚会。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "C", "Para la montaña se usa 座.", "哪个说法对？ A. 一张山 · B. 一班山 · C. 一座山", size=20, gap=10)
a.ex("A2", "完成句子", "车票", "Un billete de tren.", "12月17日，我抢到一张___。", instr="Completa", size=20, gap=10)
a.para("Más: 一班火车，一架飞机。去北方还是去南方，先买票。", 21.5)
a.para("Practica: 一张车票、一班火车、一场晚会、一座山。 Dilo en voz alta y haz una frase: 元旦我爬一座山。", 21.5)
a.para("Palabras de viaje: 车票 chēpiào, 候补 hòubǔ, 返程 fǎnchéng. ¿Cuál necesitas primero? Escribe una frase: 我需要……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　先…再…　Primero… después…", 24)
b.para("La estructura 先…再… significa primero una cosa y después otra: 先锁房，再抢票。 先看口径，再看数字。 El orden importa: primero, después.", 21.5)
b.glossline("También: 请四天假，休九天 — cuatro días de vacaciones, nueve días libres.")
b.ex("B1", "单选", "A", "Primero la habitación, después el billete.", "“先锁房，再抢票”是什么意思？ A. 先订房，后抢票 · B. 先抢票，后订房 · C. 不订房也不抢票", size=20, gap=10)
b.ex("B1", "完成句子", "再", "Primero la base de cálculo, después los números.", "先看口径，___看数字。", instr="Completa", size=20, gap=10)
b.ex("B1", "单选", "B", "Unir las vacaciones anuales a un festivo.", "“拼假”是什么意思？ A. 请假去拼图 · B. 把年假和假期拼在一起 · C. 不请假", size=20, gap=10)
b.ex("B1", "完成句子", "拼假", "Unir las vacaciones anuales a un festivo.", "请四天年假连休九天，叫___。", instr="Completa", size=20, gap=10)
b.para("Prueba: 先买票，再出发。先登高，再看球。", 21.5)
b.para("Otra práctica: 先倒数，再说新年快乐。先返程，再返岗。 Haz dos frases con 先…再… sobre tu semana.", 21.5)
b.para("Dilo del viaje: 票越难买，越要早买。房越难订，越要先锁房。 Te toca: haz una frase sobre la Nochevieja.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　词元与爱你老己　Instantánea", 24)
c.para("Dos palabras cuentan el año: 词元 (token, cómo la IA lee el texto) y 爱你老己 (quiérete). Una mira las máquinas, la otra te mira a ti. 年度词是这一年的一张快照 (una instantánea del año)。", 21.5)
c.glossline("De cada palabra del año pregunta: ¿quién la eligió y cómo?")
c.ex("B2", "单选", "C", "Token, la unidad que lee la IA.", "“词元”强调什么？ A. 歌词 · B. 词典 · C. AI读文本的单位", size=20, gap=10)
c.ex("B2", "完成句子", "智", "Zhi, carácter del año.", "国内年度字是“___”。", instr="Completa", size=20, gap=10)
c.ex("B2", "单选", "A", "Quiérete.", "“爱你老己”是什么？ A. 年末对自己说的话 · B. 一首歌 · C. 一部电影", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "Una instantánea del año.", "第7版说：年度词是这一年的一张___。", instr="Completa", size=20, gap=10)
c.para("Prueba tú: 你的2026年度字是什么？用中文写一句。", 21.5)
c.para("Otra palabra: 超级周末 (chāojí zhōumò) — un superfín de semana. 这个周末太满了，真是超级周末。 Úsala con amigos, no en la escritura formal.", 21.5)
c.para("Piensa: ¿qué palabra vivirá aún el año que viene: 词元， 爱你老己 o 超级周末？ Escribe la respuesta en chino, con un motivo: 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「元旦放假7天。」", "→ 「元旦放假3天，无调休。」", "Año Nuevo: tres días, 1-3 ene."),
    ("「预订热度就是客流。」", "→ 「预订热度不是实际客流。」", "El calor de las reservas no es flujo de pasajeros."),
    ("「超过225%比10%大，所以同程更热。」", "→ 「口径不同，不能直接比。」", "Bases distintas no se comparan directamente."),
    ("「跨年晚会嘉宾看网传名单。」", "→ 「嘉宾名单要等官宣。」", "Espera el anuncio oficial."),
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
wt = "「先锁房，再抢票。」先…再…：先做一件，再做下一件。"
wcn = "Estructura: 先 … 再 … — primero …, después …."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Estructura de la frase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月31日跨年夜，我和朋友看晚会，一起倒数。1月1日元旦，我去登高。我的2026年度字是“行”。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月21日，仍未收到，顺延至VOL.11。延期不是取消（TO-FILL-7，到期2027-01-04）。 Nota de la redacción: ninguna carta verdadera hasta el 21 dic. Se aplaza al VOL.11, no se cancela."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Rincón de los lectores", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 126)
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写年度字，先从一笔一画开始。", "Foto: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Frases de la semana (textuales, de este número)", 27, "sans", True, OLIVE)
quotes = [
    ("「南北两头热」", "Calor en los dos extremos, norte y sur.", "pág. 1"),
    ("「请四天假，休九天」", "Cuatro días de vacaciones, nueve libres.", "pág. 2"),
    ("「先锁房，再抢票」", "Primero la habitación, después el billete.", "pág. 3"),
    ("「新年第一天，先爬一座山」", "El día de Año Nuevo, primero sube una montaña.", "pág. 4"),
    ("「年末忙了一年，先爱自己」", "Tras un año lleno, primero quiérete.", "pág. 5"),
    ("「先看口径，再看数字」", "Primero la base de cálculo, después los números.", "pág. 6"),
    ("「预订热度不是实际客流」", "El calor de las reservas no es flujo de pasajeros.", "pág. 6"),
    ("「假期不长，拼假的人把假期拼长了」", "El festivo es breve; las vacaciones lo alargan.", "pág. 1"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　La semana que viene (VOL.11)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.11：1月4日返岗，1月5日小寒、哈尔滨国际冰雪节开幕，春节档慢慢热起来，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
