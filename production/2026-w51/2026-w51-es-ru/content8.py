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
p.band("EJERCICIOS Y RESPUESTAS　Упражнения и ответы", "La Lucerna", "Страница 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Заполнить пропуски", "A", "El Gordo разыгрывается во вторник",
     "El martes, El Gordo ___ en el Teatro Real. (A. se sortea · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Заполнить пропуски", "B", "Рождественские огни сияют",
     "Las luces de Navidad ___ en la calle Larios. (A. duermen · B. brillan)", size=15.5, gap=1)
f.ex("B1", "Заполнить пропуски", "A", "Инвеститура — 15–20 января",
     "La investidura ___ entre el 15 y el 20 de enero. (A. será · B. fue)", size=15.5, gap=1)
f.ex("B1", "Заполнить пропуски", "A", "Кубок играется в одном матче",
     "La Copa ___ a partido único. (A. se juega · B. se canta)", size=15.5, gap=1)
f.ex("B1", "Заполнить пропуски", "A", "Песни «Бенидорм Феста» прозвучат в четверг",
     "Las canciones del Benidorm Fest ___ el jueves 17. (A. suenan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "Заполнить пропуски", "A", "Гранада — культурная столица 2031 года",
     "Granada ___ Capital Europea de la Cultura en 2031. (A. será · B. fue)", size=15.5, gap=1)
f.ex("B1", "Заполнить пропуски", "A", "Рождественская корзина дорожает",
     "La cesta de Navidad ___ un 8,6 %. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Заполнить пропуски", "B", "«Очень странные дела» возвращаются 25 декабря",
     "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Выбрать ответ", "A", "El Gordo разыгрывается во вторник, 22 декабря",
     "El Gordo se sortea el... A. martes 22 · B. lunes 14 · C. domingo 20", size=15.5, gap=1)
f.ex("A2", "Выбрать ответ", "B", "Ярмарка Санта-Лусия закрывается 23 декабря",
     "La Fira de Santa Llúcia cierra el... A. 31 de diciembre · B. 23 de diciembre · C. 7 de enero", size=15.5, gap=1)
f.ex("A2", "Выбрать ответ", "C", "Премия «Форке» — в субботу, 19 декабря",
     "Los Forqué se celebran el... A. martes 15 · B. viernes 18 · C. sábado 19", size=15.5, gap=1)
f.ex("B1", "Выбрать ответ", "A", "Финал «Бенидорм Феста» — 30 января",
     "La final del Benidorm Fest es el... A. 30 de enero · B. 19 de diciembre · C. 17 de diciembre", size=15.5, gap=1)
f.ex("B1", "Выбрать ответ", "C", "Абсолютное большинство — 176 мест",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B1", "Выбрать ответ", "A", "Один билет стоит 20 евро",
     "El décimo cuesta... A. 20 euros · B. 22 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Выбрать ответ", "B", "Инвеститура ожидается 15–20 января",
     "La investidura será... A. en diciembre · B. del 15 al 20 de enero · C. el 23 de diciembre", size=15.5, gap=1)
f.ex("B1", "Выбрать ответ", "A", "Гранада обошла Касерес, Лас-Пальмас и Овьедо",
     "Granada ganó a... A. Cáceres, Las Palmas y Oviedo · B. Madrid y Sevilla · C. Barcelona y Valencia", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Granada: el jueves 3 celebró la capitalidad en la Plaza del Carmen y el martes 15 verá los Goya por YouTube. Diego vive en Madrid: el lunes 14 verá el Espanyol–Celta y el jueves 17 escuchará el Benidorm Fest. Los dos han comprado un décimo de El Gordo.", 16.5, lh=1.3, split=False)
f.ex("A2", "Выбрать ответ", "A", "Лусия празднует столицу в Гранаде",
     "¿Quién celebró la capitalidad en Granada? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Выбрать ответ", "B", "Диего слушает «Бенидорм Фест» в четверг",
     "El jueves 17, Diego... A. ve los Forqué · B. escucha el Benidorm Fest · C. duerme", size=15.5, gap=1)
f.ex("A2", "Выбрать ответ", "A", "Оба купили лотерейный билет",
     "Los dos han comprado... A. un décimo · B. una entrada · C. un belén", size=15.5, gap=1)
f.ex("A2", "Выбрать ответ", "B", "Заголовок: два города и неделя Рождества",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, una semana» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Составить предложения", "El martes se sortea El Gordo.", "Время — в начале",
     "el martes / se sortea / El Gordo → ___", instr="Составить предложения", size=15.5, gap=1)
f.ex("A2", "Составить предложения", "El jueves suenan las canciones.", "Сначала время",
     "el jueves / suenan / las canciones → ___", instr="Составить предложения", size=15.5, gap=1)
f.ex("B1", "Составить предложения", "El sábado es la gala de los Forqué.", "Время + глагол-связка + подлежащее",
     "el sábado / es / la gala de los Forqué → ___", instr="Составить предложения", size=15.5, gap=1)
f.ex("B1", "Составить предложения", "¿A qué hora empieza el sorteo?", "Вопросительное слово — в начале",
     "¿ / a qué hora / empieza / el sorteo / ? → ___", instr="Составить предложения", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Перевести", "Вторник — день розыгрыша El Gordo.", "Сверься с оригиналом",
     "El martes es El Gordo. → ___", instr="Перевести", size=15.5, gap=1)
f.ex("A2", "Перевести", "В четверг прозвучат песни.", "Сверься с оригиналом",
     "El jueves suenan las canciones. → ___", instr="Перевести", size=15.5, gap=1)
f.ex("B1", "Перевести", "La cesta de Navidad sube un 8,6 %.", "cesta = корзина",
     "Рождественская корзина дорожает в среднем на 8,6%. → ___", instr="Перевести", size=15.5, gap=1)
f.ex("B2", "Перевести", "Sin la mayoría absoluta, hay que pactar.", "hay que = нужно",
     "Без абсолютного большинства нужно договариваться. → ___", instr="Перевести", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Подобрать пары",
            ["la investidura", "el escaño", "la mayoría", "la gestora"],
            ["un asiento en el Congreso",
             "más de la mitad de los votos",
             "la votación que elige presidente",
             "dirige un partido sin líder"],
            ["c", "a", "b", "d"],
            ["investidura = голосование по инвеституре c", "escaño = место a", "mayoría = большинство b", "gestora = временная комиссия d"],
            instr="Подбери пары")
f.head("G　EN LA ADMINISTRACIÓN", 22, OLIVE, 5)
f.ex("B1", "Заполнить пропуски", "A", "un décimo = один лотерейный билет",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Заполнить пропуски", "A", "20 евро за билет",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Заполнить пропуски", "A", "Розыгрыш — 22 декабря",
     "— El sorteo es el martes ___. (A. 22 · B. 15)", size=15.5, gap=1)
f.ex("B1", "Заполнить пропуски", "A", "¿dónde está el mercado? Где рынок?",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Заполнить пропуски", "A", "¿a qué hora cierra la administración? Во сколько закрывается лотерея?",
     "— ¿A qué hora ___ la administración? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Задание на сочинение; образец текста (99 слов).")
f.ex("B1", "Сочинение", "Открытый вопрос — образец текста ниже на этой странице", "См. образец в разделе H на этой странице (99 слов)",
     "«Mi semana de Navidad» Escribe 80–100 palabras: tu mercado, tu décimo y tu película.", instr="Сочинение", size=15.5, gap=1)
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
p.text(MX, 1302, "ОТВЕТЫ　Все ответы с пояснениями — по страницам, ищите номер", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Одно пояснение к каждому вопросу　✓ — сочинение", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Сочинение":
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
