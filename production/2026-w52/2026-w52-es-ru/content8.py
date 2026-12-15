# -*- coding: utf-8 -*-
# W52 ES core (VOL.9) — P8: 38 exercises + registry-generated answers.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　Упражнения и ответы", "La Lucerna", "Страница 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Пропуски: выбор", "A", "Рождественская лотерея — во вторник",
     "El martes, El Gordo ___ en el Teatro Real. (A. se sortea · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Пропуски: выбор", "B", "Делиться даёт нам жизнь",
     "Compartir nos ___ la vida. (A. quita · B. da)", size=15.5, gap=1)
f.ex("B1", "Пропуски: выбор", "A", "Новые Кортесы — в среду",
     "Las Cortes ___ el miércoles 23. (A. se constituyen · B. se duermen)", size=15.5, gap=1)
f.ex("B1", "Пропуски: выбор", "A", "Лига отдыхает на Рождество",
     "La Liga ___ en Navidad. (A. descansa · B. canta)", size=15.5, gap=1)
f.ex("B1", "Пропуски: выбор", "A", "Рождественский стол дорожает на 8,6 %",
     "La mesa de Navidad ___ un 8,6 %. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Пропуски: выбор", "A", "56 % рассматривают дарить подержанный подарок",
     "Mucha gente ___ regalos de segunda mano. (A. prepara · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Пропуски: выбор", "A", "Ужин в Сочельник дома",
     "El jueves ___ en casa con la familia. (A. cenamos · B. cantamos los números)", size=15.5, gap=1)
f.ex("B1", "Пропуски: выбор", "B", "«Stranger Things» возвращается 25 декабря",
     "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Выбор ответа", "A", "El Gordo — во вторник 22 декабря",
     "El Gordo se sortea el... A. martes 22 · B. lunes 21 · C. viernes 25", size=15.5, gap=1)
f.ex("A2", "Выбор ответа", "B", "Кортесы учреждаются в ср. 23-го в 10:00",
     "Las Cortes se constituyen el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("A2", "Выбор ответа", "C", "Сочельник — в четверг 24-го",
     "Nochebuena es el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("B1", "Выбор ответа", "A", "Забег в Саламанке в воскресенье 27-го",
     "La San Silvestre Salmantina es el... A. domingo 27 · B. jueves 31 · C. lunes 21", size=15.5, gap=1)
f.ex("B1", "Выбор ответа", "C", "Абсолютное большинство — 176 голосов",
     "La mayoría absoluta son... A. 350 votos · B. 174 votos · C. 176 votos", size=15.5, gap=1)
f.ex("B1", "Выбор ответа", "A", "Один décimo стоит 20 евро",
     "El décimo cuesta... A. 20 euros · B. 22 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Выбор ответа", "B", "El Gordo после налога: 328 000 евро на руки",
     "El Gordo deja en mano... A. 400.000 euros · B. 328.000 euros · C. 72.000 euros", size=15.5, gap=1)
f.ex("B1", "Выбор ответа", "A", "56 % рассматривают дарить подержанный подарок",
     "Se plantea regalar de segunda mano el... A. 56 % · B. 24,6 % · C. 7,7 %", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Bilbao: el lunes 21 irá a la feria de Santo Tomás y el jueves 24 cenará en casa. Diego vive en Madrid: el martes 22 escuchará El Gordo y el viernes 25 verá «Stranger Things». Los dos comparten un décimo con su familia.", 16.5, lh=1.3, split=False)
f.ex("A2", "Выбор ответа", "A", "Lucía идёт на Santo Tomás в понедельник",
     "¿Quién va a Santo Tomás el lunes? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Выбор ответа", "B", "Diego слушает розыгрыш во вторник",
     "El martes 22, Diego... A. cena en casa · B. escucha El Gordo · C. duerme", size=15.5, gap=1)
f.ex("A2", "Выбор ответа", "A", "Оба покупают décimo вместе с семьёй",
     "Los dos comparten... A. un décimo · B. una entrada · C. un roscón", size=15.5, gap=1)
f.ex("A2", "Выбор ответа", "B", "Два города, одно Рождество",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, una Navidad» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Составление", "El martes se sortea El Gordo.", "Время впереди, глагол вторым",
     "el martes / se sortea / El Gordo → ___", instr="Составьте предложение", size=15.5, gap=1)
f.ex("A2", "Составление", "Compartir nos da la vida.", "Подлежащее+глагол+дополнение",
     "compartir / nos da / la vida → ___", instr="Составьте предложение", size=15.5, gap=1)
f.ex("B1", "Составление", "El miércoles se constituyen las Cortes.", "Время впереди, глагол вторым",
     "el miércoles / se constituyen / las Cortes → ___", instr="Составьте предложение", size=15.5, gap=1)
f.ex("B1", "Составление", "¿A qué hora empieza el sorteo?", "Вопрос в начале",
     "¿ / a qué hora / empieza / el sorteo / ? → ___", instr="Составьте предложение", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Перевод", "Делиться даёт нам жизнь.", "Как в статье",
     "Compartir nos da la vida. → ___", instr="Переведите", size=15.5, gap=1)
f.ex("A2", "Перевод", "В среду учреждаются новые Кортесы.", "Как в статье",
     "El miércoles se constituyen las Cortes. → ___", instr="Переведите", size=15.5, gap=1)
f.ex("B1", "Перевод", "La mesa de Navidad sube un 8,6 %.", "mesa de Navidad = рождественский стол",
     "Рождественский стол подорожал на 8,6 %. → ___", instr="Переведите", size=15.5, gap=1)
f.ex("B2", "Перевод", "Sin la mayoría absoluta, hay que pactar.", "hay que = нужно",
     "Без абсолютного большинства — договариваться. → ___", instr="Переведите", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Сопоставление",
            ["compartir", "la corazonada", "la proclamación", "el parón"],
            ["la pausa de la Liga en Navidad",
             "repartir algo con otros",
             "un presentimiento, con el corazón dentro",
             "la declaración oficial de los electos"],
            ["b", "c", "d", "a"],
            ["compartir = делиться, b", "corazonada = предчувствие, c", "proclamación = провозглашение, d", "parón = перерыв, a"])
f.head("G　EN LA ADMINISTRACIÓN", 22, OLIVE, 5)
f.ex("B1", "Пропуски: выбор", "A", "un décimo = 1/10 билета",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Пропуски: выбор", "A", "20 евро за décimo",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Пропуски: выбор", "A", "Розыгрыш 22 декабря",
     "— El sorteo es el martes ___. (A. 22 · B. 23)", size=15.5, gap=1)
f.ex("B1", "Пропуски: выбор", "A", "¿dónde está el mercado? = где ярмарка?",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Пропуски: выбор", "A", "¿a qué hora cierra la administración? — закрытие администрации",
     "— ¿A qué hora ___ la administración? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Письменное задание (единственного ответа нет); образец ниже.")
f.ex("B1", "Письменное задание", "(открытое задание; образец ниже)", "Образец в H (89 слов)",
     "«Mi Navidad en casa» o una carta a los Reyes. Escribe 80–100 palabras.", instr="Напишите", size=15.5, gap=1)
MODELO = ("Queridos Reyes: este año he estudiado mucho español y he compartido un décimo "
          "con mi hermana. El martes escucharé El Gordo con la familia y el jueves cenaré "
          "en casa, en Nochebuena. El viernes veré una película y el domingo correré una "
          "carrera pequeña con mis amigos. Me gustaría un libro de segunda mano, una "
          "bufanda roja y tiempo para leer en enero. También pido salud para mi familia "
          "y una mesa grande para compartir con toda mi familia en enero. ¡Gracias, queridos Reyes, y feliz Navidad para todos!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

iy8 = f.y + 24
ih8 = 100
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú tu carta a los Reyes.",
        "Dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　Ответы по страницам — найдите номер", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "К каждому заданию — пояснение по-русски　✓ — письменное", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Письменное задание":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-ejercicios.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("MODELO words:", len(MODELO.split()))
