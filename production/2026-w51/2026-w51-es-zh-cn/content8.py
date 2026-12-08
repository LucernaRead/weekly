# -*- coding: utf-8 -*-
# W51 ES core (VOL.8) — P8: 38 exercises + registry-generated answers. Dash style, as W50.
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
f.ex("B1", "完形单选", "A", "圣诞彩票周二开奖",
     "El martes, El Gordo ___ en el Teatro Real. (A. se sortea · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "圣诞灯光闪耀",
     "Las luces de Navidad ___ en la calle Larios. (A. duermen · B. brillan)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "就职投票 1 月 15–20 日",
     "La investidura ___ entre el 15 y el 20 de enero. (A. será · B. fue)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "国王杯单场定胜负",
     "La Copa ___ a partido único. (A. se juega · B. se canta)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "贝尼多姆歌曲周四亮相",
     "Las canciones del Benidorm Fest ___ el jueves 17. (A. suenan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "格拉纳达 2031 年任文化之都",
     "Granada ___ Capital Europea de la Cultura en 2031. (A. será · B. fue)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "圣诞食品价格上涨",
     "La cesta de Navidad ___ un 8,6 %. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "《怪奇物语》12 月 25 日回归",
     "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "单选", "A", "El Gordo 12 月 22 日周二开奖",
     "El Gordo se sortea el... A. martes 22 · B. lunes 14 · C. domingo 20", size=15.5, gap=1)
f.ex("A2", "单选", "B", "圣卢西亚集市 12 月 23 日结束",
     "La Fira de Santa Llúcia cierra el... A. 31 de diciembre · B. 23 de diciembre · C. 7 de enero", size=15.5, gap=1)
f.ex("A2", "单选", "C", "Forqué 颁奖礼 12 月 19 日周六",
     "Los Forqué se celebran el... A. martes 15 · B. viernes 18 · C. sábado 19", size=15.5, gap=1)
f.ex("B1", "单选", "A", "贝尼多姆决赛 1 月 30 日",
     "La final del Benidorm Fest es el... A. 30 de enero · B. 19 de diciembre · C. 17 de diciembre", size=15.5, gap=1)
f.ex("B1", "单选", "C", "绝对多数是 176 席",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B1", "单选", "A", "一张彩票 20 欧元",
     "El décimo cuesta... A. 20 euros · B. 22 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "单选", "B", "就职投票预计 1 月 15–20 日",
     "La investidura será... A. en diciembre · B. del 15 al 20 de enero · C. el 23 de diciembre", size=15.5, gap=1)
f.ex("B1", "单选", "A", "格拉纳达击败卡塞雷斯、拉斯帕尔马斯和奥维耶多",
     "Granada ganó a... A. Cáceres, Las Palmas y Oviedo · B. Madrid y Sevilla · C. Barcelona y Valencia", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Granada: el jueves 3 celebró la capitalidad en la Plaza del Carmen y el martes 15 verá los Goya por YouTube. Diego vive en Madrid: el lunes 14 verá el Espanyol–Celta y el jueves 17 escuchará el Benidorm Fest. Los dos han comprado un décimo de El Gordo.", 16.5, lh=1.3, split=False)
f.ex("A2", "单选", "A", "Lucía 在格拉纳达庆祝文化之都",
     "¿Quién celebró la capitalidad en Granada? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "单选", "B", "Diego 周四听贝尼多姆歌曲",
     "El jueves 17, Diego... A. ve los Forqué · B. escucha el Benidorm Fest · C. duerme", size=15.5, gap=1)
f.ex("A2", "单选", "A", "两人都买了圣诞彩票",
     "Los dos han comprado... A. un décimo · B. una entrada · C. un belén", size=15.5, gap=1)
f.ex("A2", "单选", "B", "标题概括两个城市、一周圣诞",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, una semana» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "El martes se sortea El Gordo.", "时间在前，动词第二",
     "el martes / se sortea / El Gordo → ___", instr="造句", size=15.5, gap=1)
f.ex("A2", "造句", "El jueves suenan las canciones.", "时间在前",
     "el jueves / suenan / las canciones → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "El sábado es la gala de los Forqué.", "时间状语 + 系动词 + 主语",
     "el sábado / es / la gala de los Forqué → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "¿A qué hora empieza el sorteo?", "疑问词在句首",
     "¿ / a qué hora / empieza / el sorteo / ? → ___", instr="造句", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "翻译", "周二是圣诞彩票开奖日。", "对照原文",
     "El martes es El Gordo. → ___", instr="翻译", size=15.5, gap=1)
f.ex("A2", "翻译", "周四歌曲亮相。", "对照原文",
     "El jueves suenan las canciones. → ___", instr="翻译", size=15.5, gap=1)
f.ex("B1", "翻译", "La cesta de Navidad sube un 8,6 %.", "cesta de Navidad = 圣诞食品篮子",
     "圣诞食品平均上涨 8.6%。→ ___", instr="翻译", size=15.5, gap=1)
f.ex("B2", "翻译", "Sin la mayoría absoluta, hay que pactar.", "hay que = 必须",
     "没有绝对多数就必须谈判。→ ___", instr="翻译", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "词汇配对",
            ["la investidura", "el escaño", "la mayoría", "la gestora"],
            ["un asiento en el Congreso",
             "más de la mitad de los votos",
             "la votación que elige presidente",
             "dirige un partido sin líder"],
            ["c", "a", "b", "d"],
            ["investidura=就职投票 c", "escaño=席位 a", "mayoría=多数 b", "gestora=看守管委会 d"],
            instr="把词和释义配对")
f.head("G　EN LA ADMINISTRACIÓN", 22, OLIVE, 5)
f.ex("B1", "完形单选", "A", "un décimo = 一张彩票",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "20 欧元一张",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "开奖 12 月 22 日",
     "— El sorteo es el martes ___. (A. 22 · B. 15)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "¿dónde está el mercado? 市场在哪",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "¿a qué hora cierra la administración? 几点关门",
     "— ¿A qué hora ___ la administración? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("写作题（无唯一答案）；范文（99 词）见下。")
f.ex("B1", "写作", "（开放题，范文如下）", "范文见本版 H 区（99 词）",
     "«Mi semana de Navidad» Escribe 80–100 palabras: tu mercado, tu décimo y tu película.", instr="写作", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y esta semana es Navidad en la calle: el lunes 14 veo el Espanyol–Celta "
          "y el martes 15, las nominaciones a los Goya. El miércoles 16, la Copa; el jueves 17, "
          "las canciones del Benidorm Fest. El viernes 18 voy al cine: «Dune: Parte tres». "
          "El sábado 19, los Forqué y el Barça–Real Sociedad. El domingo 20, el Deportivo–Real Madrid. "
          "El martes 22, El Gordo: he comprado un décimo por veinte euros y lo guardo en el bolsillo "
          "para la suerte. La investidura se negocia en diciembre y las Cortes se constituyen el 23. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 100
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
