# -*- coding: utf-8 -*-
# W50 ES x cn fanout (VOL.7) — P8: 38 exercises + registry-generated answers. Dash style, as W49.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · EJERCICIOS Y RESPUESTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　练习与答案", "La Lucerna", "第8版　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "完形单选", "A", "圣诞灯光闪耀",
     "El lunes, las luces de Navidad ___ en Madrid. (A. brillan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "正式计票 12 月 4–7 日",
     "El escrutinio general ___ del 4 al 7 de diciembre. (A. termina · B. es)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "国王杯第 2 轮 12 月 1 日开始",
     "La segunda ronda de la Copa ___ el 1 de diciembre. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "圣母节在周二",
     "La Inmaculada es el ___. (A. domingo · B. martes)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "欧冠 12 月 8 日回归",
     "La Champions ___ el martes 8. (A. vuelve · B. duerme)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "宪法日 12 月 6 日周日",
     "El Día de la Constitución es el ___. (A. lunes · B. domingo)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "将临期第三支蜡烛 12 月 13 日点燃",
     "La tercera vela se ___. (A. enciende · B. apaga)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "11 月 19 日 GTA VI 发售",
     "GTA VI ___ el 19 de noviembre. (A. salió · B. durmió)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "单选", "A", "新议会 12 月 23 日成立",
     "Las nuevas Cortes se constituyen el... A. 23 de diciembre · B. 6 de diciembre · C. 29 de noviembre", size=15.5, gap=1)
f.ex("A2", "单选", "B", "圣母节 12 月 8 日周二",
     "La Inmaculada es el... A. viernes 4 · B. martes 8 · C. lunes 7", size=15.5, gap=1)
f.ex("A2", "单选", "A", "国王杯第 2 轮 12 月 1–3 日",
     "La segunda ronda de la Copa es del... A. 1 al 3 de diciembre · B. 4 al 7 de diciembre · C. 8 al 9 de diciembre", size=15.5, gap=1)
f.ex("B1", "单选", "C", "巴萨客战马拉加周六 18:30",
     "El Barça visita al Málaga el sábado a las... A. 14:00 · B. 21:00 · C. 18:30", size=15.5, gap=1)
f.ex("B1", "单选", "B", "El Gordo 12 月 22 日周二开奖",
     "El Gordo se sortea el... A. domingo 13 · B. martes 22 · C. viernes 4", size=15.5, gap=1)
f.ex("B1", "单选", "C", "绝对多数是 176 席",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B2", "单选", "B", "18 点时已有 68.2% 的选民投票",
     "A las 18:00 ya había votado el... A. 53,2% · B. 68,2% · C. 38,2%", size=15.5, gap=1)
f.ex("B1", "单选", "C", "新版词典有 99.990 个词条",
     "El nuevo diccionario tiene... A. 2.870 artículos · B. 209.000 artículos · C. 99.990 artículos", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Sevilla: el domingo 29 votó por la mañana y el martes 8 verá el Barça–Manchester City por la tele. Diego vive en Madrid: el lunes 7 hará puente, el viernes 11 verá el Elche–Sevilla y el domingo 13 encenderá la tercera vela. Los dos leen el resultado con su fecha.", 16.5, lh=1.3, split=False)
f.ex("A2", "单选", "A", "Lucía 周日上午投票",
     "¿Quién votó el domingo por la mañana? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "单选", "B", "Diego 周一连休",
     "El lunes 7, Diego... A. vota · B. hace puente · C. duerme", size=15.5, gap=1)
f.ex("A2", "单选", "A", "两人都按日期读结果",
     "Los dos leen el resultado... A. con su fecha · B. sin fecha · C. en inglés", size=15.5, gap=1)
f.ex("A2", "单选", "B", "标题概括两个城市、一周连休",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un puente» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "El domingo votamos en España.", "时间在前，动词第二",
     "el domingo / votamos / en España → ___", instr="造句", size=15.5, gap=1)
f.ex("A2", "造句", "El lunes hacemos puente en Madrid.", "时间在前",
     "el lunes / hacemos puente / en Madrid → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "El viernes empieza la jornada 16.", "主语 + 动词 + 宾语",
     "el viernes / empieza / la jornada 16 → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "¿A qué hora empieza el escrutinio?", "疑问词在句首",
     "¿ / a qué hora / empieza / el escrutinio / ? → ___", instr="造句", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "翻译", "周二是圣母节。", "对照原文",
     "El martes es la Inmaculada. → ___", instr="翻译", size=15.5, gap=1)
f.ex("A2", "翻译", "周一我们在马德里连休。", "对照原文",
     "El lunes hacemos puente en Madrid. → ___", instr="翻译", size=15.5, gap=1)
f.ex("B1", "翻译", "El escrutinio general es del 4 al 7 de diciembre.", "escrutinio general = 正式计票",
     "正式计票在 12 月 4–7 日进行。→ ___", instr="翻译", size=15.5, gap=1)
f.ex("B2", "翻译", "Cada escaño tiene que contar.", "tener que = 必须",
     "每个席位都必须算数。→ ___", instr="翻译", size=15.5, gap=1)
f.head("F　LAS PALABRAS DEL 29N", 22, OLIVE, 5)
f.match_set("B2", "词汇配对",
            ["el escrutinio", "el escaño", "la mayoría", "el pacto"],
            ["un acuerdo entre partidos",
             "el recuento de los votos",
             "un asiento en el Congreso",
             "más de la mitad de los votos"],
            ["b", "c", "d", "a"],
            ["escrutinio=计票 b", "escaño=席位 c", "mayoría=多数 d", "pacto=协议 a"],
            instr="把词和释义配对")
f.head("G　DIÁLOGO EN EL MERCADO", 22, OLIVE, 5)
f.ex("B1", "完形单选", "A", "un décimo = 一张彩票",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "20 欧元一张",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "sorteo 12 月 22 日",
     "— El sorteo es el martes ___. (A. 22 · B. 13)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "¿dónde está el mercado? 市场在哪",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "¿a qué hora cierra el mercado? 几点关门",
     "— ¿A qué hora ___ el mercado? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("写作题（无唯一答案）；范文（99 词）见下。")
f.ex("B1", "写作", "（开放题，范文如下）", "范文见本版 H 区（99 词）",
     "«Mi puente de diciembre» Escribe 80–100 palabras: tu lunes 7, tu martes 8 y tu domingo 13.", instr="写作", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y el lunes 7 hago puente: en mi comunidad es festivo. "
          "El martes 8 es la Inmaculada, fiesta en toda España, y por la noche veo el Barça–Manchester City. "
          "El viernes 11 empieza la jornada 16: el domingo 13, Real Madrid–Osasuna, a las 21:00. "
          "Y el escrutinio general, del 4 al 7 de diciembre: leeré el resultado con su fecha, provincia a provincia. "
          "El domingo 13 también enciendo la tercera vela de Adviento. "
          "El martes 22, El Gordo: he comprado un décimo por veinte euros y lo guardo en el bolsillo para la suerte. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 130
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú. El texto modelo tiene 99 palabras.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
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
