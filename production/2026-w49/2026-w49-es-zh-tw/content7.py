# -*- coding: utf-8 -*-
# W49 ES es-zh-tw edition (VOL.6, Traditional Chinese reader; Spanish frozen from core-es) — P7 language focus. Fresh text; golden sentences verbatim from P1–P6.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LENGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LENGUA　語言", "La Lucerna", "語言聚焦　Tres niveles, tres herramientas　三個級別，三件工具")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　EL PRETÉRITO PERFECTO", 24)
a.para("Para hablar de esta semana, el pretérito perfecto: «he + participio». «He votado el domingo» — ya pasó, pero es esta semana. «He visto las luces de Madrid» y «he comprado un libro en el Cyber Monday».", 21.5)
a.para("El participio: votar → votado, ver → visto, comprar → comprado, encender → encendido. Y ojo: «he» nunca va con infinitivo: «he votar» está mal.", 21.5)
a.bridge("現在完成式：he＋過去分詞（he votado）；he後面不接原形動詞。")
a.ex("A2", "完成句子", "He votado", "he＋votado（我已經投票）",
     "___ el domingo 29. (votar)", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "has visto", "has＋visto（你已經看到）",
     "¿Tú ___ las luces de Madrid? (ver)", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "hemos comprado", "hemos＋comprado（我們已經買了）",
     "Nosotros ___ un libro por internet. (comprar)", instr="填空", size=20.5, gap=10)
a.ex("A2", "單選", "B", "ver的過去分詞不規則，是visto",
     "¿Cuál es el participio de «ver»? A. Verado · B. Visto · C. Vido", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　DOS PASADOS", 24)
b.para("Para contar la semana, dos pasados: el imperfecto dice cómo era — «votaba por la mañana» — y el indefinido dice qué pasó — «voté el domingo 29». «Mientras votaba, sonaba el móvil» es el fondo; «voté y me fui» es la acción.", 21.5)
b.para("El indefinido: votar → voté, ver → vi, comprar → compré. El imperfecto: votar → votaba, ver → veía, comprar → compraba.", 21.5)
b.bridge("未完成過去式交代背景（votaba），簡單過去式敘述發生的事（voté）。")
b.ex("B1", "完成句子", "voté", "簡單過去式 votar → voté",
     "Yo ___ el domingo 29 por la mañana. (votar)", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "votaba", "未完成過去式 votar → votaba",
     "Mientras yo ___, sonaba el móvil. (votar)", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "compré", "簡單過去式 comprar → compré",
     "El lunes 30, yo ___ un libro. (comprar)", instr="填空", size=20.5, gap=10)
b.ex("B1", "單選", "B", "votaba是未完成過去式，交代背景",
     "«Mientras votaba...» — «votaba» es... A. indefinido · B. imperfecto · C. futuro", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　EL SUBJUNTIVO", 24)
c.para("Después de «cuando» con futuro, va el subjuntivo: «Cuando se sepa el resultado, lo leeremos». Y después de «es posible que» y «ojalá que», también: «Es posible que el resultado sea ajustado» y «Ojalá que haya mayoría».", 21.5)
c.para("Es la gramática de la página 6: opinar sobre el resultado sin afirmar más de lo que sabemos. Pero «creo que» afirma y va con indicativo: creo que es.", 21.5)
c.bridge("cuando談未來用虛擬式；es posible que／ojalá que後面用虛擬式；creo que後面用陳述式。")
c.ex("B2", "完成句子", "sepa", "cuando＋虛擬式sepa",
     "Cuando se ___ el resultado, lo leeremos. (saber)", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "sea", "es posible que＋虛擬式sea",
     "Es posible que la noche ___ larga. (ser)", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "haya", "ojalá que＋虛擬式haya",
     "Ojalá que ___ mayoría absoluta. (haber)", instr="填空", size=20.5, gap=10)
c.ex("B2", "單選", "B", "cuando談未來用虛擬式sepa",
     "«Cuando ___ el resultado...» A. se sabe · B. se sepa · C. saber", size=20.5, gap=10)
c.end_report()

# ---- col 3: manuscript image + errores + palabra + lectores ----
bx = COLX[3]
image(p, "book_hours.jpg", bx, 200, CW, 120)
cy3 = caption(p, bx, 320, CW, "Un libro de horas medieval: letras decoradas que abrían la oración.",
              "Manuscrito medieval — dominio público")
errs = [
    ("«He votar el domingo.»", "→ «He votado el domingo.»", "he後面接過去分詞。"),
    ("«La puente es larga.»", "→ «El puente es largo.»", "puente是陽性名詞。"),
    ("«En diciembre 6 es festivo.»", "→ «El 6 de diciembre es festivo.»", "日期寫法：el 6 de diciembre。"),
    ("«Cuando se sabrá el resultado.»", "→ «Cuando se sepa el resultado.»", "cuando談未來用虛擬式。"),
]
ey0 = cy3 + 24
_sim = 216 + 44
for _w, _r, _n in errs:
    _sim += 17 + len(wrap(_w, "serif", True, 21.5, CW - 44)) * 21.5 * 1.36 \
          + 17 + len(wrap(_r, "serif", False, 20.5, CW - 44)) * 20.5 * 1.36 \
          + 16 + len(wrap(_n, "sans", False, 19.5, CW - 44)) * 19.5 * 1.36 + 4
eh = _sim - 200 + 12
p.rect(bx, ey0, CW, eh, fill=BOX)
yy3 = ey0 + 16
p.text(bx + 22, yy3 + 26, "ERRORES TÍPICOS　常見錯誤", 23, "sans", True, OLIVE)
yy3 += 44
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 17, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 17, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 16, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 4
wy = ey0 + eh + 16
wt = "« el escrutinio general » es el recuento oficial de los votos: del 4 al 7 de diciembre, provincia a provincia."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("escrutinio general＝正式計票：12月4日至7日逐省進行官方計票。", "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PALABRA　本週生字", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "escrutinio general＝正式計票：12月4日至7日逐省進行官方計票。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 16
lt = "«¡Hola! Soy Marta, estudio español en Pekín. He comprado un libro en el Cyber Monday. El domingo 6 veré el Athletic–Real Madrid. ¡Gracias por el periódico!» — Marta （ejemplo, escrito por la redacción）"
ld = "Nota de la redacción: sin cartas reales ni textos de la página 8 al cierre, publicamos este ejemplo; ambas promesas pasan al VOL.7."
ldcn = "編輯部說明：截稿前沒有收到讀者真實來信，也沒有第8版作文投稿，本期先刊登這封示範信；兩項承諾都延到VOL.7，歡迎來信！"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20, CW - 44)) * 29 + 10 + len(wrap(ldcn, "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DE LOS LECTORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, ldcn, 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases de la semana (verbatim from this issue) ----
fy = ly + lh + 20
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DE LA SEMANA　本週金句（逐字摘自本期文章）", 27, "sans", True, OLIVE)
quotes = [
    ("«Estaban llamados a votar 38.728.356 electores: 35.958.711 residen en España y 2.769.645 en el extranjero.»", "約3873萬選民受邀投票：約3596萬住在西班牙，約277萬住在國外。", "Página 1"),
    ("«Las nuevas Cortes se constituyen el 23 de diciembre.»", "新國會12月23日成立。", "Página 1"),
    ("«El lunes 30 de noviembre es el Cyber Monday: el lunes de las ofertas en internet, para cerrar la semana del Black Friday.»", "11月30日星期一是網路星期一：網路促銷日，為黑色星期五那一週收尾。", "Página 2"),
    ("«El domingo 6 es el Día de la Constitución: en 1978, los españoles votaron la Constitución que todavía nos rige.»", "12月6日星期日是憲法日：1978年，西班牙人投票通過了沿用至今的憲法。", "Página 2"),
    ("«Es la segunda vez: la primera fue el 10 de mayo de 2021.»", "這是第二次：第一次是2021年5月10日。", "Página 3"),
    ("«La jornada 15 de Liga se juega del viernes 4 al lunes 7 de diciembre.»", "西甲第15輪從12月4日星期五打到7日星期一。", "Página 4"),
    ("«Diciembre es mes de exámenes y los estudiantes ya están en modo estudio.»", "12月是考試季，學生們都進入備考模式了。", "Página 5"),
    ("«Una encuesta no es un resultado.»", "民調不是結果。", "Página 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 60 + (i % 4) * 108
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- próxima semana ----
py = fy + 60 + 3 * 108 + 95 + 20
p.rect(MX, py, RIGHT - MX, 96, fill=CLOTH)
p.text(MX + 28, py + 40, "LA PRÓXIMA SEMANA　下期預告 (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 76, "El resultado oficial del 29-N, la Navidad en las calles, tus cartas y los mejores textos de la página 8. Además: la Champions sigue y el Gordo se acerca. ¡Hasta el lunes!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lengua.svg")
print("P7 saved, exercises so far:", len(REG))
