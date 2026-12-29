# -*- coding: utf-8 -*-
# 2027-w01 ES core (VOL.11) — P8: 38 exercises + registry-generated answers.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　练习与答案", "La Lucerna", "第8版　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "完形单选", "A", "周二花车巡游",
     "El martes 5, España ___ la cabalgata. (A. celebra · B. duerme)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "周三吃国王饼",
     "El miércoles comemos ___. (A. uvas · B. roscón)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "Alcoy 最古老",
     "La cabalgata de Alcoy ___ la más antigua. (A. es · B. duerme)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "Copa 周二至周四",
     "La Copa ___ del martes al jueves. (A. se juega · B. canta)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "El Niño 周三开奖",
     "El Niño ___ el miércoles a las 12:00. (A. se sortea · B. baja)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "写信给三王",
     "Mucha gente ___ la carta a los Reyes. (A. escribe · B. duerme)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "周四去打折季",
     "El jueves ___ a las rebajas con la lista. (A. vamos · B. cantamos números)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "1 月 11 日返校",
     "La vuelta al cole en Madrid ___ el lunes 11. (A. duerme · B. es)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "单选", "A", "cabalgata 1 月 5 日周二",
     "La cabalgata central es el... A. martes 5 · B. lunes 4 · C. jueves 7", size=15.5, gap=1)
f.ex("A2", "单选", "B", "18:00 出发",
     "La cabalgata sale a las... A. 12:00 · B. 18:00 · C. 21:00", size=15.5, gap=1)
f.ex("A2", "单选", "C", "三王节 1 月 6 日周三",
     "El Día de Reyes es el... A. martes 5 · B. jueves 7 · C. miércoles 6", size=15.5, gap=1)
f.ex("B1", "单选", "A", "Alcoy 自 1885 年持续举办",
     "La cabalgata de Alcoy se celebra desde... A. 1885 · B. 1866 sin parar · C. 1924", size=15.5, gap=1)
f.ex("B1", "单选", "C", "El Niño 头奖 20 万欧元",
     "El primer premio del Niño es de... A. 75.000 euros · B. 20 euros · C. 200.000 euros", size=15.5, gap=1)
f.ex("B1", "单选", "A", "El Niño 每张 20 欧元",
     "El décimo del Niño cuesta... A. 20 euros · B. 31 euros · C. 200 euros", size=15.5, gap=1)
f.ex("B2", "单选", "B", "原价为此前 30 天最低价",
     "El precio anterior es el más bajo de... A. 7 días · B. 30 días · C. 3 meses", size=15.5, gap=1)
f.ex("B1", "单选", "A", "Europa–皇马周三 21:00",
     "El Europa–Real Madrid es el miércoles a las... A. 21:00 · B. 16:30 · C. 19:00", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Alcoy: el martes 5 verá la cabalgata más antigua y el miércoles comerá roscón. Diego vive en Madrid: el martes verá las carrozas en la Castellana y el jueves irá a las rebajas con su lista. Los dos escribirán la carta a los Reyes.", 16.5, lh=1.3, split=False)
f.ex("A2", "单选", "A", "Lucía 周二看 Alcoy 巡游",
     "¿Quién ve la cabalgata más antigua? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "单选", "B", "Diego 周四去打折季",
     "El jueves 7, Diego... A. come roscón en Alcoy · B. va a las rebajas · C. duerme", size=15.5, gap=1)
f.ex("A2", "单选", "A", "两人都写信给三王",
     "Los dos escriben... A. la carta a los Reyes · B. la lista de la compra · C. un derbi", size=15.5, gap=1)
f.ex("A2", "单选", "B", "标题概括两座城市、一个三王节",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un Día de Reyes» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "El martes sale la cabalgata.", "时间在前，动词第二",
     "el martes / sale / la cabalgata → ___", instr="造句", size=15.5, gap=1)
f.ex("A2", "造句", "Tres Reyes, tres carrozas.", "并列短语",
     "tres Reyes / tres carrozas → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "El jueves empiezan las rebajas.", "时间在前",
     "el jueves / empiezan / las rebajas → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "¿A qué hora sale la cabalgata?", "疑问词在句首",
     "¿ / a qué hora / sale / la cabalgata / ? → ___", instr="造句", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "翻译", "每位国王从自己的花车上挥手致意。", "对照原文",
     "Cada Rey saluda desde su carroza. → ___", instr="翻译", size=15.5, gap=1)
f.ex("A2", "翻译", "三王周从一封信开始。", "对照原文",
     "La semana de Reyes empieza con una carta. → ___", instr="翻译", size=15.5, gap=1)
f.ex("B1", "翻译", "El primer premio es de 200.000 euros.", "primer premio = 头奖",
     "头奖是 200,000 欧元。→ ___", instr="翻译", size=15.5, gap=1)
f.ex("B2", "翻译", "Leer enero es leer qué cifra es ley.", "cifra = 数字",
     "读一月，就是分辨哪条数字是法律。→ ___", instr="翻译", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "词汇配对",
            ["la carroza", "el roscón", "el décimo", "la rebaja"],
            ["el descuento de enero en las tiendas",
             "el vehículo decorado del desfile",
             "el bollo en forma de anillo de Reyes",
             "la décima parte de un billete de lotería"],
            ["b", "c", "d", "a"],
            ["carroza=花车 b", "roscón=国王饼 c", "décimo=彩票十分之一张 d", "rebaja=折扣 a"])
f.head("G　EN LA TIENDA", 22, OLIVE, 5)
f.ex("B1", "完形单选", "A", "roscón = 国王饼",
     "— Buenos días, quiero un ___ de nata. (A. roscón · B. derbi)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "多少钱",
     "— ¿Cuánto ___ el roscón mediano? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "花车 1 月 5 日",
     "— La cabalgata es el martes ___. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "¿dónde está la plaza? 广场在哪",
     "— ¿Dónde está la ___ de Cibeles? (A. plaza · B. Liga)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "几点开门",
     "— ¿A qué hora ___ la tienda el jueves? (A. abre · B. corre)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("写作题（无唯一答案）；范文见下。")
f.ex("B1", "写作", "（开放题，范文如下）", "范文见本版 H 区",
     "«Mi carta a los Reyes» o una tarde de cabalgata. Escribe 80–100 palabras.", instr="写作", size=15.5, gap=1)
MODELO = ("Queridos Reyes Magos: este año he leído en español cada domingo y he "
          "aprendido muchas palabras nuevas. Me gustaría un libro de cuentos, una "
          "bufanda y tiempo para leer con mi familia. El martes voy a ver la cabalgata "
          "con mis amigos y voy a llevar una bolsa para los caramelos. El miércoles "
          "comeré roscón y buscaré la figurita con cuidado. Si encuentro el haba, "
          "pagaré el roscón del año que viene. ¡Gracias por venir cada enero con carrozas y caramelos para todos!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

iy8 = f.y + 24
ih8 = 100
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú tu carta a los Reyes.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　参考答案 — 按版面分页排列，找到题号即可", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每题附一句中文简析　带 ✓ 的为范文题", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "写作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-ejercicios.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("MODELO words:", len(MODELO.split()))
