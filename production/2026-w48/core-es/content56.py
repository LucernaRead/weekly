# -*- coding: utf-8 -*-
# W48 ES core (VOL.5) — P5 Black Friday / P6 how votes are counted. Fresh text, structure mirrors W47.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JUVENTUD (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUVENTUD　青年", "La Lucerna", "NIVEL B1　Black Friday con cabeza　黑色星期五，理性消费")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Black Friday con cabeza: comprar sin perder la cabeza", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B1")
f.para("El viernes 27 de noviembre es el Black Friday: las tiendas y las webs bajan los precios por un día. Y el lunes 30 es el Cyber Monday, el lunes de las ofertas en internet.")
f.para("Comprar con cabeza es fácil si preguntas tres cosas: ¿lo necesito de verdad? ¿Cuánto costaba antes? ¿Puedo devolverlo? Un precio bajo no es una ganga si no lo necesitas.")
f.para("Ojo con las trampas: algunos precios suben antes del viernes para «bajar» después. Compara el precio en dos o tres tiendas antes de pagar, guarda el ticket y lee las condiciones de la devolución.")
f.para("Y no olvides la otra cita de la semana: el miércoles 25 es el último día para enviar el voto por correo, y el domingo 29, España vota, de 9:00 a 20:00. Primero votar; después, comprar.")
f.box("EL PLAN DE LA SEMANA　计划", [
    ("1. El lunes 23: debates en la tele, RTVE 22:00（周一：电视辩论）", "serif", False, INK, 21, 1.36),
    ("2. El martes 24: Champions, Real Madrid–PSV, 21:00（周二晚：欧冠）", "serif", False, INK, 21, 1.36),
    ("3. El miércoles 25: último día para enviar el voto por correo（周三：邮寄选票截止）", "serif", False, INK, 21, 1.36),
    ("4. El viernes 27: Black Friday y fin de la campaña, 24:00（周五：黑色星期五＋竞选结束）", "serif", False, INK, 21, 1.36),
    ("5. El domingo 29: España vota, 9:00–20:00; empieza el Adviento（周日投票；将临期开始）", "serif", False, INK, 21, 1.36),
])
f.gloss("la ganga 便宜货 · la devolución 退货 · el ticket 小票 · la trampa 陷阱 · comparar 比较。")
f.end_report()

# col 3: Christmas market painting + facts + ¿Y tú?
ix = COLX[3]
image(p, "mercado_navidad1930.jpg", ix, 200, CW, 326)
cy3 = caption(p, ix, 526, CW, "Un mercado de Navidad en Núremberg, en 1930: puestos de dulces y regalos, como los de hoy. Comprar con calma es la mejor oferta.",
              "Cuadro: Wilhelm Ritter (1860–1948) — dominio público (Wikimedia Commons)")
facts = ["El Black Friday es el viernes 27: compara precios antes de pagar.",
         "El voto por correo se envía hasta el miércoles 25: en Correos.",
         "El domingo 29, España vota de 9:00 a 20:00."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "COMPRAR CON CABEZA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Qué comprarías en el Black Friday: algo útil o un capricho? ¿Prefieres comprar en la tienda o por internet? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("黑色星期五你会买什么：实用的东西还是一时兴起？你喜欢在店里买还是网上买？写两句寄来。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　说说你自己", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "黑色星期五你会买什么：实用的东西还是一时兴起？你喜欢在店里买还是网上买？写两句寄来。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　第5版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("读第 5 版文章，选出正确答案。")
e.ex("B1", "单选", "A", "黑色星期五 11 月 27 日周五",
     "El Black Friday es el... A. viernes 27 · B. lunes 23 · C. domingo 29", size=20, gap=8)
e.ex("B1", "单选", "C", "网络星期一 11 月 30 日周一",
     "El Cyber Monday es el... A. viernes 27 · B. domingo 29 · C. lunes 30", size=20, gap=8)
e.ex("B1", "单选", "B", "邮寄选票最迟 25 日寄出",
     "El voto por correo se envía hasta... A. el lunes 23 · B. el miércoles 25 · C. el domingo 29", size=20, gap=8)
e.ex("B1", "单选", "C", "投票站 9:00–20:00 开放",
     "El domingo 29, los colegios abren... A. todo el día · B. de noche · C. de 9:00 a 20:00", size=20, gap=8)
e.ex("B1", "单选", "B", "付款前要在两三家店比价",
     "Antes de pagar, hay que comparar el precio en... A. una tienda · B. dos o tres tiendas · C. ningún sitio", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("用方框里的词填空。注意：有的词要变位。")
e.para("ganga · devolución · ticket · trampa · comparar · sobre", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "完成句子", "ganga", "ganga = 便宜货",
     "Una ___ es un precio muy bajo.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "devolución", "devolución = 退货",
     "Si no me gusta, pido la ___.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "ticket", "ticket = 小票",
     "Guarda el ___ de la compra.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "trampa", "trampa = 陷阱",
     "Ojo con la ___ de los precios falsos.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "comparo", "comparar 变位 → comparo",
     "Antes de pagar, ___ (原形 comparar) los precios.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "sobre", "sobre = 信封",
     "El voto por correo viaja en un ___.", instr="填空", size=20, gap=8)
e.head("C　IR A + INFINITIVO", 25)
e.bridge("用 ir a + 原形动词改写句子，表示“将要”。")
e.ex("B1", "句型转换", "Voy a comparar precios antes de pagar.", "voy a + 原形",
     "Comparo precios antes de pagar. → ___", instr="改写", size=20, gap=8)
e.ex("B1", "句型转换", "Vas a votar el domingo 29.", "vas a + 原形",
     "Votas el domingo 29. → ___", instr="改写", size=20, gap=8)
e.ex("B1", "句型转换", "La tienda va a abrir a las 9:00.", "va a + 原形",
     "La tienda abre a las 9:00. → ___", instr="改写", size=20, gap=8)
e.ex("B1", "句型转换", "Van a enviar el voto por correo.", "van a + 原形",
     "Envían el voto por correo. → ___", instr="改写", size=20, gap=8)
e.head("D　¿VERDADERO O FALSO?", 25)
e.ex("B1", "判断对错", "Verdadero", "黑色星期五 11 月 27 日周五",
     "El Black Friday es el viernes 27. ¿Verdadero o falso?", instr="判断", size=20, gap=8)
e.ex("B1", "判断对错", "Falso", "静默日是周六 28 日，不是周日",
     "La jornada de reflexión es el domingo 29. ¿Verdadero o falso?", instr="判断", size=20, gap=8)
e.ex("B1", "判断对错", "Verdadero", "网络星期一 11 月 30 日周一",
     "El Cyber Monday es el lunes 30. ¿Verdadero o falso?", instr="判断", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-juventud.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · A FONDO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("A FONDO　深读", "La Lucerna", "NIVEL B2　Leer el resultado: cómo se cuentan los votos　读懂结果")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P6-main")
f.title("Leer el resultado: cómo se cuentan los votos", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B2　La política nacional española")
f.para("El domingo 29, a las 20:00, cierran los colegios electorales. Entonces empieza el escrutinio: se abren las urnas, se cuentan las papeletas y se publica el resultado, provincia a provincia. En La Lucerna solo publicamos datos oficiales, con su fuente.")
f.para("España no suma los votos en una sola lista nacional: cada provincia reparte sus escaños por separado, con el método D'Hondt. Un partido necesita, en cada provincia, al menos el 3% de los votos para entrar en el reparto.")
f.para("El Congreso tiene 350 diputados. La mayoría absoluta son 176 escaños: quien los tiene, gobierna solo; quien no los tiene, tiene que pactar. Por eso la noche del 29 no solo importa quién gana, sino con quién puede sumar.")
f.para("Y ojo con el calendario: el resultado de la noche del 29 es provisional. El escrutinio general es del 4 al 7 de diciembre, y las nuevas Cortes se constituyen el 23 de diciembre. Leer un resultado es leer también su fecha.")
f.para("Para leer la noche electoral, pregunta tres cosas: ¿cuántos votos? ¿Cuántos escaños? ¿Con quién suma? Sin esas tres respuestas, un titular dice poco.")
f.end_report()

# col 3: timeline + result-reading box (sequential, measured)
bx = COLX[3]
steps = [
    "23 NOV. — Debates en la tele: RTVE, ocho portavoces, 22:00; Atresmedia propone un debate a cuatro (sin el PSOE confirmado).",
    "24 NOV. — Empieza la prohibición de publicar encuestas; Champions, jornada 5.",
    "25 NOV. — Último día para enviar el voto por correo.",
    "26 NOV. — Está previsto un debate a cuatro de la Academia (sin confirmar).",
    "27 NOV. — Termina la campaña, 24:00; Black Friday.",
    "28 NOV. — Jornada de reflexión: silencio, sin propaganda.",
    "29 NOV. — España vota, de 9:00 a 20:00; empieza el Adviento.",
    "29 NOV. — Por la noche, resultados provisionales, provincia a provincia.",
    "4–7 DIC. — Escrutinio general: el resultado oficial.",
    "23 DIC. — Se constituyen las nuevas Cortes.",
]
tl_h = 68 + sum(len(wrap(t, "serif", False, 19, CW - 44)) * 19 * 1.35 + 29 for t in steps) + 20
p.rect(bx, 200, CW, tl_h, fill=BOX)
yy3 = 200 + 16
p.text(bx + 22, yy3 + 26, "DEL 23N AL 23D", 24, "sans", True, OLIVE)
yy3 += 52
for t in steps:
    yy3 = p.para(bx + 22, yy3 + 19, t, 19, "serif", False, INK, CW - 44, 1.35) + 10
tl_end = 200 + tl_h
by3 = tl_end + 26
bb = ("Tres preguntas para la noche del 29: ¿cuántos votos? ¿Cuántos escaños? ¿Con quién suma? "
      "El que gana en votos no siempre gana en escaños: cada provincia reparte por separado.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LEER UN RESULTADO", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh, "timeline box height", tl_h)

# ---- bar charts (Congress seats + result calendar) ----
gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176", 26, "sans", True, OLIVE)
congreso = [("Mayoría absoluta", 176), ("Resto de la Cámara", 174)]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "EL CONGRESO　escaños", 21, "sans", True, INK)
yy = gy + 96
for lab, v in congreso:
    p.text(bx1 + 22, yy + 24, lab, 21, "serif", True, INK)
    p.rect(bx1 + 310, yy + 6, v * 2.4, 22, fill=OLIVE)
    p.text(bx1 + 328 + v * 2.4, yy + 24, f"{v}", 20.5, "serif", False, INK)
    yy += 31
p.para(bx1 + 22, gy + bhh - 30, "El Congreso tiene 350 diputados. La mayoría absoluta son 176 escaños: quien los tiene, gobierna solo. Cada provincia reparte sus escaños por separado, con el método D'Hondt y un mínimo del 3%.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
# right column: the result calendar
rx = COLX[2]
p.rect(rx, gy + 28, 2 * CW + GUT, bhh, fill="#f0eee5")
p.text(rx + 22, gy + 68, "¿CUÁNDO SE SABE EL RESULTADO?", 21, "sans", True, INK)
yy = gy + 96
for lab, v, unit in [("La votación", 1, "día"), ("Escrutinio general", 4, "días"), ("Hasta las nuevas Cortes", 24, "días")]:
    p.text(rx + 22, yy + 24, lab, 21, "serif", True, INK)
    p.rect(rx + 430, yy + 6, v * 6.4, 22, fill=OLIVE)
    p.text(rx + 448 + v * 6.4, yy + 24, f"{v} {unit}", 20.5, "serif", False, INK)
    yy += 31
p.para(rx + 22, gy + bhh - 30, "Del 29 de noviembre al 23 de diciembre hay 24 días. El escrutinio general es del 4 al 7 de diciembre: cuatro días. El resultado de la noche del 29 es provisional.", 17.5, "sans", False, GREY, 2 * CW + GUT - 44, 1.3)

# ---- P6 exercises ----
ey = 1940
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　第6版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEER LOS GRÁFICOS", 25)
e.bridge("看上面两张图，选出正确答案。")
e.ex("B2", "单选", "B", "绝对多数是 176 席",
     "La mayoría absoluta son... A. 350 escaños · B. 176 escaños · C. 174 escaños", size=18.5, gap=2)
e.ex("B2", "单选", "A", "众议院共 350 个席位",
     "El Congreso tiene... A. 350 diputados · B. 176 diputados · C. 24 diputados", size=18.5, gap=2)
e.ex("B2", "单选", "C", "没有绝对多数就必须谈判结盟",
     "Sin la mayoría, un partido tiene que... A. votar otra vez · B. gobernar solo · C. pactar con otros", size=18.5, gap=2)
e.ex("B2", "单选", "B", "正式计票共 4 天（12 月 4–7 日）",
     "El escrutinio general dura... A. 1 día · B. 4 días · C. 24 días", size=18.5, gap=2)
e.ex("B2", "单选", "C", "新议会 12 月 23 日成立",
     "Las nuevas Cortes se constituyen el... A. 29 de noviembre · B. 7 de diciembre · C. 23 de diciembre", size=18.5, gap=2)
e.ex("B2", "单选", "B", "本报只刊登官方公布的数据并注明来源",
     "La Lucerna publica aquí... A. una media mezclada · B. solo datos oficiales, con fuente · C. todos los sondeos", size=18.5, gap=2)
e.head("B　COMPRENSIÓN", 25)
e.ex("B2", "单选", "B", "计票从 29 日 20 点投票站关门后开始",
     "El escrutinio empieza... A. el lunes 23 · B. el domingo 29, a las 20:00 · C. el 23 de diciembre", size=18.5, gap=2)
e.ex("B2", "单选", "A", "各省按 D'Hondt 法分别分配席位",
     "Los escaños se reparten... A. provincia a provincia · B. en una sola lista nacional · C. por sorteo", size=18.5, gap=2)
e.ex("B2", "单选", "C", "进入分配至少需要该省 3% 的选票",
     "Para entrar en el reparto, un partido necesita al menos el... A. 10% · B. 5% · C. 3%", size=18.5, gap=2)
e.ex("B2", "单选", "B", "29 日晚的结果是临时的",
     "El resultado de la noche del 29 es... A. oficial · B. provisional · C. secreto", size=18.5, gap=2)
e.head("C　EL SUBJUNTIVO", 25)
e.ex("B2", "完成句子", "sea", "es posible que + 虚拟式 sea",
     "Es posible que el resultado ___ (ser) ajustado.", instr="填空", size=18.5, gap=2)
e.ex("B2", "完成句子", "cuente", "es importante que + 虚拟式 cuente",
     "Es importante que cada voto ___ (contar).", instr="填空", size=18.5, gap=2)
e.ex("B2", "完成句子", "puedan", "para que + 虚拟式 puedan",
     "Publicamos la fuente para que todos ___ (poder) comprobarla.", instr="填空", size=18.5, gap=2)
e.ex("B2", "完成句子", "tarden", "aunque + 虚拟式（未知将来）tarden",
     "Aunque los resultados ___ (tardar), esperamos.", instr="填空", size=18.5, gap=2)
e.head("D　PALABRAS DEL RESULTADO", 24)
e.bridge("用方框里的词填空：escrutinio · escaño · mayoría · pacto")
e.ex("B2", "完成句子", "escrutinio", "escrutinio = 计票",
     "El ___ empieza a las 20:00.", instr="填空", size=18.5, gap=2)
e.ex("B2", "完成句子", "escaños", "escaño = 席位（复数）",
     "Cada provincia reparte sus ___.", instr="填空", size=18.5, gap=2)
e.ex("B2", "完成句子", "mayoría", "mayoría = 多数",
     "La ___ absoluta son 176 escaños.", instr="填空", size=18.5, gap=2)
e.ex("B2", "完成句子", "pacto", "pacto = 协议/结盟",
     "Sin mayoría, hay que buscar un ___.", instr="填空", size=18.5, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-afondo.svg")
print("P6 saved, exercises so far:", len(REG))
