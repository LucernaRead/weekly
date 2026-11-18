# -*- coding: utf-8 -*-
# W48 ES core (VOL.5) — P7 language focus. Fresh text; golden sentences verbatim from P1–P6.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LENGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LENGUA　Язык", "La Lucerna", "Фокус на языке　Tres niveles, tres herramientas　Три уровня, три инструмента")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　EL FUTURO", 24)
a.para("Para hablar del futuro, dos formas: «ir a + infinitivo» y el futuro simple. «Voy a votar el domingo» es un plan que ya tengo; «Votaré el domingo» es el futuro, sin más. Para el calendario, el futuro simple: «España votará el domingo 29».", 21.5)
a.para("Y ojo con la fecha: «el domingo 29 de noviembre», con el mes en minúscula y el 1 como «el uno».", 21.5)
a.bridge("Будущее время: voy a votar (план) / votaré (будущее); месяцы пишутся с маленькой буквы.")
a.ex("A2", "Дополните предложение", "Voy", "ir a + votar (мой план)",
     "___ a votar el domingo.", instr="Вставьте", size=20.5, gap=10)
a.ex("A2", "Дополните предложение", "votará", "Будущее время: votar → votará",
     "España ___ el domingo 29.", instr="Вставьте", size=20.5, gap=10)
a.ex("A2", "Дополните предложение", "encenderé", "Будущее время: encender → encenderé",
     "El domingo, yo ___ la primera vela.", instr="Вставьте", size=20.5, gap=10)
a.ex("A2", "Выбор ответа", "B", "1-е лицо будущего времени votar — votaré",
     "¿Cómo se dice el futuro de «votar» para «yo»? A. Voto · B. Votaré · C. Votaba", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　EL CONDICIONAL", 24)
b.para("El condicional dice lo que harías: «votaría», «compraría», «miraría». «¿Qué harías el domingo 29?» — «Yo votaría por la mañana y vería el fútbol por la tarde». Y para pedir con cortesía: «¿Me podría decir dónde voto?»", 21.5)
b.para("El condicional se forma con el infinitivo + -ía, -ías, -ía, -íamos, -íais, -ían: votar → votaría, comprar → compraría, ver → vería.", 21.5)
b.bridge("Условное наклонение говорит о том, что ты сделал бы: votaría, compraría; оно подходит и для вежливых просьб.")
b.ex("B1", "Дополните предложение", "votaría", "Условное наклонение: votar → votaría",
     "Yo ___ por la mañana. (votar)", instr="Вставьте", size=20.5, gap=10)
b.ex("B1", "Дополните предложение", "comprarías", "Условное наклонение: comprar → comprarías",
     "Tú ___ con cabeza. (comprar)", instr="Вставьте", size=20.5, gap=10)
b.ex("B1", "Дополните предложение", "veríamos", "Условное наклонение: ver → veríamos",
     "Nosotros ___ el debate entero. (ver)", instr="Вставьте", size=20.5, gap=10)
b.ex("B1", "Выбор ответа", "B", "1-е лицо условного наклонения votar — votaría",
     "¿Qué forma es el condicional de «votar» para «yo»? A. Votaré · B. Votaría · C. Votaba", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　EL SUBJUNTIVO", 24)
c.para("Después de «cuando» con futuro, va el subjuntivo: «Cuando se sepa el resultado, lo leeremos». Y después de «no creo que», también: «No creo que el resultado sea claro esta noche». Pero «creo que» afirma y va con indicativo: creo que es.", 21.5)
c.para("Es la gramática de la página 6: opinar sobre el resultado sin afirmar más de lo que sabemos.", 21.5)
c.bridge("После cuando с будущим временем — сослагательное наклонение; после no creo que — тоже; после creo que — изъявительное.")
c.ex("B2", "Дополните предложение", "sepa", "cuando + сослагательное наклонение: sepa",
     "Cuando se ___ el resultado, lo leeremos. (saber)", instr="Вставьте", size=20.5, gap=10)
c.ex("B2", "Дополните предложение", "sea", "no creo que + сослагательное наклонение: sea",
     "No creo que la noche ___ tranquila. (ser)", instr="Вставьте", size=20.5, gap=10)
c.ex("B2", "Дополните предложение", "es", "creo que + изъявительное: es",
     "Creo que el escrutinio ___ largo. (ser)", instr="Вставьте", size=20.5, gap=10)
c.ex("B2", "Выбор ответа", "B", "cuando + будущее с сослагательным: sepa",
     "«Cuando ___ el resultado...» A. se sabe · B. se sepa · C. saber", size=20.5, gap=10)
c.end_report()

# ---- col 3: manuscript image + errores + palabra + lectores ----
bx = COLX[3]
image(p, "book_hours.jpg", bx, 200, CW, 120)
cy3 = caption(p, bx, 320, CW, "Un libro de horas medieval: letras decoradas que abrían la oración.",
              "Manuscrito medieval — dominio público")
errs = [
    ("«Mañana voy votar.»", "→ «Voy a votar.» Falta la a.", "ir a + инфинитив: не опускать a."),
    ("«Si votaré, iré.»", "→ «Si voto, iré.» Si + presente.", "После si — настоящее время."),
    ("«Habrán muchos votantes.»", "→ «Habrá muchos votantes.» Haber es singular.", "haber — безличный, всегда ед. число."),
    ("«No creo que el resultado es claro.»", "→ «No creo que el resultado sea claro.»", "После no creo que — сослагательное."),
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
p.text(bx + 22, yy3 + 26, "ERRORES TÍPICOS　Ошибки", 23, "sans", True, OLIVE)
yy3 += 44
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 17, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 17, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 16, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 4
wy = ey0 + eh + 16
wt = "« el escrutinio » es el recuento de los votos: el domingo 29, después de las 20:00, se abren las urnas y se cuentan las papeletas."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("escrutinio = подсчёт голосов: 29-го в 20:00 вскрывают урны и считают голоса.", "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PALABRA　Слово недели", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "escrutinio = подсчёт голосов: 29-го в 20:00 вскрывают урны и считают голоса.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 16
lt = "«¡Hola! Soy Diego, estudio español en Shanghái. El domingo 29 voto por primera vez, por correo: ya envié mi sobre. Y el viernes 27, Black Friday con cabeza: solo compro un libro. ¡Gracias por el periódico!» — Diego （ejemplo, escrito por la redacción）"
ld = "Nota de la redacción: sin cartas reales ni mejores textos al cierre, publicamos este ejemplo; la promesa pasa al VOL.6."
ldcn = "Примечание редакции: к сдаче не поступило ни писем, ни лучших текстов; публикуем письмо-образец. Обещание — на VOL.6. Пишите нам!"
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
p.text(MX, fy + 24, "FRASES DE LA SEMANA　Фразы недели (дословно из статей выпуска)", 27, "sans", True, OLIVE)
quotes = [
    ("«La campaña electoral termina el viernes 27 de noviembre, a las 24:00.»", "Кампания заканчивается 27 ноября в 24:00.", "Страница 1"),
    ("«Están llamados a votar 38.728.356 electores: 35.958.711 residen en España y 2.769.645 en el extranjero.»", "38,73 млн избирателей: 35,96 млн в Испании, 2,77 млн за рубежом.", "Страница 1"),
    ("«El miércoles 25 es un día clave para el voto por correo: es el último día para enviar el sobre en Correos.»", "Среда, 25-е, — ключевой день: последний день отправить конверт.", "Страница 2"),
    ("«El domingo 29 de noviembre empieza el Adviento: cuatro domingos de espera antes de la Navidad.»", "Адвент с воскресенья, 29 ноября: четыре воскресенья ожидания.", "Страница 3"),
    ("«La corona de Adviento es un círculo de ramas verdes con cuatro velas: tres moradas y una rosada.»", "Венок Адвента: зелёные ветки, 4 свечи — 3 фиолетовые, 1 розовая.", "Страница 3"),
    ("«La jornada 5 de la Champions se juega el martes 24 y el miércoles 25 de noviembre.»", "5-й тур Лиги чемпионов пройдёт во вторник, 24-го, и в среду, 25 ноября.", "Страница 4"),
    ("«El viernes 27 de noviembre es el Black Friday: las tiendas y las webs bajan los precios por un día.»", "«Чёрная пятница», 27 ноября: магазины и сайты снижают цены.", "Страница 5"),
    ("«El domingo 29, a las 20:00, cierran los colegios electorales.»", "В воскресенье, 29 ноября, в 20:00 закрываются избирательные участки.", "Страница 6"),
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
p.text(MX + 28, py + 40, "LA PRÓXIMA SEMANA　На следующей неделе (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 76, "Los resultados del 29-N, tus cartas y los mejores textos de la página 8. Además: la Navidad se acerca y la Liga sigue. ¡Hasta el lunes!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lengua.svg")
print("P7 saved, exercises so far:", len(REG))
