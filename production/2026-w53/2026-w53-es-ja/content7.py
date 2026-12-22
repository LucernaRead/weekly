# -*- coding: utf-8 -*-
# W53 ES core (VOL.10) — P7 language focus. Golden sentences verbatim from P1-P6.
# Readers' letters: no real letters received; editor example + disclosure, promise to VOL.11.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LENGUA　言葉", "La Lucerna", "言葉の焦点　Tres niveles, tres herramientas　3つのレベル、3つの道具")

a = Flow(p, [(COLX[0], CW)], 200, 1850, tag="P7-a2")
a.head("A2　EL FUTURO SIMPLE", 24)
a.para("Para hablar de esta semana, el futuro simple: «El jueves se abrirá la Puerta Santa» y «el sábado volverá la Liga». Se forma con el infinitivo + terminaciones: -é, -ás, -á, -emos, -éis, -án. «Yo comeré doce uvas», «tú verás las campanadas», «nosotros brindaremos a medianoche».", 21.5)
a.para("Ojo: algunos verbos cambian la raíz: «tendré» (tener), «podré» (poder), «habrá» (haber). «Habrá dos plazas a medianoche».", 21.5)
a.para("También sirve para propósitos con fecha: «En 2027 leeré cada domingo» y «el 5 de enero veré la cabalgata». Si el plan es seguro y cercano, también vale «voy a + infinitivo»: «Voy a preparar las uvas».", 21.5)
a.bridge("未来形：不定詞 + -é/-ás/-á/-emos/-éis/-án。tener→tendré、haber→habrá。")
a.ex("A2", "文を完成させなさい", "abrirá", "abrir → abrirá（開くだろう）",
     "La Puerta Santa se ___ el jueves 31. (abrir)", instr="空所を埋めなさい", size=20.5, gap=10)
a.ex("A2", "文を完成させなさい", "comeré", "comer → comeré（私は食べるだろう）",
     "Yo ___ doce uvas a medianoche. (comer)", instr="空所を埋めなさい", size=20.5, gap=10)
a.ex("A2", "文を完成させなさい", "veremos", "ver → veremos（私たちは見るだろう）",
     "Nosotros ___ la cabalgata el 5 de enero. (ver)", instr="空所を埋めなさい", size=20.5, gap=10)
a.ex("A2", "選択問題", "B", "tenerの未来形は不規則でtendré",
     "¿Cuál es el futuro de «tener»? A. Tenaré · B. Tendré · C. Tengo", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1850, tag="P7-b1")
b.head("B1　CAMPANADA Y BRINDIS", 24)
b.para("«Campanada» es cada golpe de la campana: doce campanadas, doce uvas. «Brindar» es levantar la copa y desear algo bueno: «Brindamos por 2027». Y «tomar el pelo» es gastar una broma, como el lunes 28: «Me han tomado el pelo con un titular falso».", 21.5)
b.para("Para pedir a los Reyes, el condicional de cortesía de la carta: «Queridos Reyes: este año he sido bueno. Me gustaría un libro y una bufanda. ¡Gracias!». «Me gustaría» pide sin exigir: es la fórmula de las cartas y de las tiendas.", 21.5)
b.para("Ojo con «gustar»: «Me gustan las uvas» habla de hoy; «me gustaría correr la Vallecana» pide para el futuro. En la carta a los Reyes manda la segunda.", 21.5)
b.bridge("campanada = 鐘の音1回。brindar por = 〜のために乾杯する。me gustaría + 名詞 = 〜がほしい（丁寧な条件法）。")
b.ex("B1", "文を完成させなさい", "campanadas", "doce campanadas = 鐘の音12回",
     "A medianoche suenan doce ___. (campanada)", instr="空所を埋めなさい", size=20.5, gap=10)
b.ex("B1", "文を完成させなさい", "gustaría", "me gustaría = 〜がほしい",
     "Queridos Reyes: me ___ un libro. (gustar)", instr="空所を埋めなさい", size=20.5, gap=10)
b.ex("B1", "文を完成させなさい", "brindamos", "brindar → brindamos（現在形、私たちは乾杯する）",
     "En presente: nosotros ___ por 2027. (brindar)", instr="空所を埋めなさい", size=20.5, gap=10)
b.ex("B1", "選択問題", "B", "tomar el pelo = いたずらする、からかう",
     "«Me han tomado el pelo» significa... A. Me han peinado · B. Me han gastado una broma · C. Me han dado uvas", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1850, tag="P7-b2")
c.head("B2　CUANDO + SUBJUNTIVO", 24)
c.para("Con «cuando» y futuro, el verbo va en subjuntivo: «Cuando suenen las campanadas, comeré las uvas». No decimos «cuando sonarán». Lo mismo con la Liga: «Cuando vuelva la Liga, veremos dos derbis». El futuro está en la segunda parte; «cuando» pide subjuntivo.", 21.5)
c.para("Y para hablar de probabilidad sin prometer: «Es probable que llueva el jueves» es posible, pero nadie puede decir «es seguro que ganaré la Vallecana». «Quizá» también pide subjuntivo: «Quizá nos toque El Niño».", 21.5)
c.para("La misma lógica vale para «hasta que» y «en cuanto»: «En cuanto se abra la Puerta Santa, entrarán los peregrinos». Son conectores de tiempo que miran al futuro y piden subjuntivo.", 21.5)
c.bridge("cuando + 未来のことは接続法。es probable que / quizá + 接続法は不確かさを表す。")
c.ex("B2", "文を完成させなさい", "suenen", "cuando + 接続法suenen",
     "Cuando ___ las campanadas, comeré las uvas. (sonar)", instr="空所を埋めなさい", size=20.5, gap=10)
c.ex("B2", "文を完成させなさい", "vuelva", "cuando + 接続法vuelva",
     "Cuando ___ la Liga, veremos dos derbis. (volver)", instr="空所を埋めなさい", size=20.5, gap=10)
c.ex("B2", "文を完成させなさい", "toque", "es probable que + 接続法toque",
     "Es probable que nos ___ El Niño. (tocar)", instr="空所を埋めなさい", size=20.5, gap=10)
c.ex("B2", "選択問題", "B", "cuando + 未来のことは接続法",
     "«Cuando ___ la puerta, entraré». A. se abrirá · B. se abra · C. se abre ayer", size=20.5, gap=10)
c.end_report()

bx = COLX[3]
image(p, "book_hours.jpg", bx, 200, CW, 120)
cy3 = caption(p, bx, 320, CW, "Un libro de horas medieval: letras decoradas que abrían la oración.",
              "Manuscrito medieval — dominio público")
errs = [
    ("«Comeré doce uva.»", "→ «Comeré doce uvas.»", "doceの後は複数形。"),
    ("«Nochevieja es en diciembre 31.»", "→ «Nochevieja es el 31 de diciembre.»", "日付はel 31 de diciembre。"),
    ("«Cuando sonarán las campanadas.»", "→ «Cuando suenen las campanadas.»", "cuando + 未来のことは接続法。"),
    ("«Brindo a 2027.»", "→ «Brindo por 2027.»", "brindar por + 物事。"),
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
p.text(bx + 22, yy3 + 26, "ERRORES TÍPICOS　よくある誤り", 23, "sans", True, OLIVE)
yy3 += 44
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 17, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 17, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 16, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 4
wy = ey0 + eh + 16
wt = "« campanada » es cada golpe de la campana del reloj. El jueves habrá doce: una uva por cada campanada."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("campanada = 鐘の音1回：12回でブドウ12粒。", "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PALABRA　今週の単語", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "campanada = 鐘の音1回：12回でブドウ12粒。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 16
lt = "«¡Hola! Soy Marta, estudio español en Pekín. El jueves comeré doce uvas con mi familia y brindaré por 2027. ¡Feliz Año Nuevo!» — Marta （ejemplo, escrito por la redacción）"
ld = "Nota de la redacción: sin cartas reales al cierre, publicamos este ejemplo; la promesa pasa al VOL.11. ¡Escríbenos!"
ldcn = "締め切りまでに本物の手紙は届かなかったため、今号は例文の手紙を掲載し、約束はVOL.11へ繰り越します。"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20, CW - 44)) * 29 + 10 + len(wrap(ldcn, "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DE LOS LECTORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, ldcn, 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

fy = ly + lh + 20
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DE LA SEMANA　今週の文（今号の記事から一字一句引用）", 27, "sans", True, OLIVE)
quotes = [
    ("«El jueves 31 de diciembre, España come doce uvas a medianoche.»", "12月31日（木）、スペインでは真夜中にブドウ12粒を食べます。", "Página 1"),
    ("«Una uva por cada campanada, un deseo por cada mes.»", "鐘1回にブドウ1粒、1か月に願い1つ。", "Página 1"),
    ("«El lunes 28 de diciembre es el Día de los Santos Inocentes.»", "12月28日（月）はいたずらの日です。", "Página 2"),
    ("«Este jueves se abre, queda abierta todo 2027 y se cierra el 31 de diciembre de 2027.»", "聖なる扉は今週木曜日に開き、2027年いっぱい開いています。", "Página 3"),
    ("«Correr disfrazado también es tradición: gorros, luces y equipos enteros de amigos.»", "仮装して走るのも伝統です。", "Página 4"),
    ("«El lunes 28, la inocentada vive en el teléfono: un titular falso en el grupo de la familia, una foto imposible, un audio de broma.»", "月曜日、いたずらは電話の中に住んでいます。", "Página 5"),
    ("«El viernes 1 de enero no solo cambia el calendario: cambian varias cifras de la vida diaria.»", "1月1日はカレンダーだけでなく数字も変わります。", "Página 6"),
    ("«Adelantado no es definitivo: el dato final llega el jueves 14 de enero.»", "速報値は確定値ではありません。確定値は1月14日です。", "Página 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 60 + (i % 4) * 108
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 60 + 3 * 108 + 95 + 20
p.rect(MX, py, RIGHT - MX, 96, fill=CLOTH)
p.text(MX + 28, py + 40, "LA PRÓXIMA SEMANA　来週の予告 (VOL.11)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 76, "El martes 5, la cabalgata de Reyes; el miércoles 6, Reyes y la Lotería del Niño; el jueves 7, las rebajas. Y tus cartas. ¡Hasta el lunes!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lengua.svg")
print("P7 saved, exercises so far:", len(REG))
