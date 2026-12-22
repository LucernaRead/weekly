# -*- coding: utf-8 -*-
# W53 ES core (VOL.10) — P8: 38 exercises + registry-generated answers.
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
f.ex("B1", "完形单选", "A", "周一玩笑日",
     "El lunes 28, España ___ bromas. (A. gasta · B. duerme)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "十二颗葡萄",
     "El jueves comemos doce ___. (A. campanas · B. uvas)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "圣门周四开启",
     "La Puerta Santa ___ el jueves. (A. se abre · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "周六联赛回归",
     "La Liga ___ el sábado 2. (A. vuelve · B. canta)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "最低工资上涨",
     "El salario mínimo ___ a 1.286 euros. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "写三个决心",
     "Mucha gente ___ tres propósitos. (A. escribe · B. duerme)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "周四晚与家人吃晚饭",
     "El jueves ___ en casa con la familia. (A. cenamos · B. cantamos números)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "1 月 5 日花车",
     "La cabalgata ___ el 5 de enero. (A. duerme · B. sale)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "单选", "A", "Nochevieja 12 月 31 日周四",
     "Nochevieja es el... A. jueves 31 · B. lunes 28 · C. viernes 1", size=15.5, gap=1)
f.ex("A2", "单选", "B", "圣门 11:30 开启",
     "La Puerta Santa se abre a las... A. 9:00 · B. 11:30 · C. 21:00", size=15.5, gap=1)
f.ex("A2", "单选", "C", "Inocentes 12 月 28 日周一",
     "Los Inocentes son el... A. jueves 31 · B. sábado 2 · C. lunes 28", size=15.5, gap=1)
f.ex("B1", "单选", "A", "Vallecana 10 公里",
     "La San Silvestre Vallecana es de... A. 10 kilómetros · B. 42 kilómetros · C. 7 kilómetros", size=15.5, gap=1)
f.ex("B1", "单选", "C", "最低工资 1,286 欧元",
     "El salario mínimo es de... A. 1.221 euros · B. 20 euros · C. 1.286 euros", size=15.5, gap=1)
f.ex("B1", "单选", "A", "El Niño 每张 20 欧元",
     "El décimo del Niño cuesta... A. 20 euros · B. 31 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "单选", "B", "养老金 +3.5%",
     "Las pensiones suben un... A. 5,3 % · B. 3,5 % · C. 4,0 %", size=15.5, gap=1)
f.ex("B1", "单选", "A", "巴塞罗那德比周六 21:00",
     "El Espanyol–Barcelona es el sábado a las... A. 21:00 · B. 14:00 · C. 16:15", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Santiago: el jueves 31 verá la Puerta Santa y por la noche comerá doce uvas. Diego vive en Madrid: el jueves correrá la San Silvestre y el sábado verá el derbi de Barcelona en la tele. Los dos brindarán por 2027.", 16.5, lh=1.3, split=False)
f.ex("A2", "单选", "A", "Lucía 周四看圣门",
     "¿Quién ve la Puerta Santa el jueves? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "单选", "B", "Diego 周四跑年末跑",
     "El jueves 31, Diego... A. cena en Santiago · B. corre la San Silvestre · C. duerme", size=15.5, gap=1)
f.ex("A2", "单选", "A", "两人都为 2027 干杯",
     "Los dos brindan por... A. 2027 · B. la Liga · C. las rebajas", size=15.5, gap=1)
f.ex("A2", "单选", "B", "标题概括两座城市、一个跨年",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un Año Nuevo» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "El jueves se abre la Puerta Santa.", "时间在前，动词第二",
     "el jueves / se abre / la Puerta Santa → ___", instr="造句", size=15.5, gap=1)
f.ex("A2", "造句", "Doce uvas, doce meses.", "并列短语",
     "doce uvas / doce meses → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "El sábado vuelve la Liga.", "时间在前",
     "el sábado / vuelve / la Liga → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "¿A qué hora suenan las campanadas?", "疑问词在句首",
     "¿ / a qué hora / suenan / las campanadas / ? → ___", instr="造句", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "翻译", "一声钟一颗葡萄。", "对照原文",
     "Una uva por cada campanada. → ___", instr="翻译", size=15.5, gap=1)
f.ex("A2", "翻译", "周四圣门开启。", "对照原文",
     "El jueves se abre la Puerta Santa. → ___", instr="翻译", size=15.5, gap=1)
f.ex("B1", "翻译", "El salario mínimo sube a 1.286 euros.", "salario mínimo = 最低工资",
     "最低工资涨到 1,286 欧元。→ ___", instr="翻译", size=15.5, gap=1)
f.ex("B2", "翻译", "Adelantado no es definitivo.", "adelantado = 预估的",
     "预估不是定版。→ ___", instr="翻译", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "词汇配对",
            ["la campanada", "la inocentada", "el propósito", "la rebaja"],
            ["el descuento de enero en las tiendas",
             "cada golpe de la campana del reloj",
             "una broma del 28 de diciembre",
             "lo que quieres hacer en 2027"],
            ["b", "c", "d", "a"],
            ["campanada=钟声 b", "inocentada=玩笑 c", "propósito=决心 d", "rebaja=折扣 a"])
f.head("G　EN LA TIENDA", 22, OLIVE, 5)
f.ex("B1", "完形单选", "A", "uvas = 葡萄",
     "— Buenos días, quiero doce ___ para el jueves. (A. uvas · B. derbis)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "多少钱",
     "— ¿Cuánto ___ el kilo de Aledo? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "花车 1 月 5 日",
     "— La cabalgata es el martes ___. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "Puerta del Sol 太阳门",
     "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "几点关门",
     "— ¿A qué hora ___ la tienda el 31? (A. cierra · B. corre)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("写作题（无唯一答案）；范文见下。")
f.ex("B1", "写作", "（开放题，范文如下）", "范文见本版 H 区",
     "«Mi Año Nuevo» o tres propósitos para 2027. Escribe 80–100 palabras.", instr="写作", size=15.5, gap=1)
MODELO = ("El jueves 31 cenaré en casa con mi familia y prepararé doce uvas para cada "
          "persona. A medianoche escucharé las campanadas, comeré una uva por cada golpe "
          "y brindaré por 2027. El viernes descansaré y el sábado veré el derbi en la "
          "televisión con mis amigos. Mis tres propósitos son pequeños: leeré en español "
          "cada domingo, correré dos días por semana y ahorraré diez euros cada viernes. "
          "También quiero escribir una carta a los Reyes y ver la cabalgata el 5 de enero.")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

iy8 = f.y + 24
ih8 = 100
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú tus propósitos de 2027.",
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
    af.para(f"— 第 {pg} 版 —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
