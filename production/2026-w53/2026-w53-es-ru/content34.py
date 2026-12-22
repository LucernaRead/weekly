# -*- coding: utf-8 -*-
# W53 ES core (VOL.10) — P3 Puerta Santa/TV/cine + P4 San Silvestre/Liga.
# TO-FILL: Puerta Santa ceremony (31 Dec 11:30); San Silvestre results (31 Dec);
# LaLiga J18 scores 2-3 Jan.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　Культура", "La Lucerna", "A2 → B1　Una puerta que se abre　Святая дверь открывается")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Una puerta que se abre solo en Año Santo", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("El jueves 31 de diciembre, a las 11:30, Santiago de Compostela abre la Puerta Santa de su catedral. La puerta, en la Praza da Quintana, solo se abre en Año Santo, y 2027 lo es porque el 25 de julio, día del apóstol Santiago, cae en domingo. El resto de los años, la puerta está cerrada y tapiada. Este jueves se abre, queda abierta todo 2027 y se cierra el 31 de diciembre de 2027.")
f.para("La ceremonia es a mediodía, no por la tarde como otras veces. Antes sonará el jobel, un cuerno de carnero que anuncia el año de gracia, tocado por el músico gallego Abraham Cupeiro. Después, el arzobispo Francisco Prieto preside la misa. El miércoles 30, a las 11:40, hay otro acto: la Traslación del Apóstol y la Ofrenda Nacional. El botafumeiro, el gran incensario, sigue en reparación y no se usa estos días.")
f.para("Para el peregrino hay palabras nuevas: la credencial es el pasaporte del Camino, donde se ponen los sellos; la Compostela es el diploma final. La oficina del peregrino ya tiene credencial especial para 2027, pero cierra el 1 de enero: quien llegue ese día recoge su Compostela el sábado 2. El ambiente de la apertura se rellena tras la ceremonia: [TO-FILL — PUERTA SANTA, jueves 31, 11:30, fuente de la catedral].")
f.para("Y por la noche, la tele. Este año las campanadas tienen dos plazas: la Puerta del Sol de Madrid y la Praza do Obradoiro de Santiago. En La 1 presentan Jesús Vázquez, Silvia Abril y Manuel Carrasco, con campanadas también desde Las Palmas de Gran Canaria, una hora después. En Antena 3 repiten Cristina Pedroche y Alberto Chicote, por undécimo año juntos. Telecinco y Cuatro se van a Santiago, al balcón del Pazo de Raxoi. La audiencia se sabrá el 1 y el 2 de enero; hasta entonces, nadie ha ganado nada.")
f.gloss("el Año Santo — Святой год · la Puerta Santa — Святая дверь · el peregrino — паломник · la credencial — паспорт паломника · el sello — печать.")
f.head("EN EL CINE, AÑO NUEVO", 24)
f.para("El viernes 1 de enero, fiesta, se estrena en cines «Perfectos conocidos», de Javier Fesser, y en Movistar Plus llega «La bola negra», de Javier Calvo y Javier Ambrossi, a partir de una obra inacabada de Lorca. También hay cine familiar para la tarde del 1. La taquilla del primer fin de semana se rellena con datos de la distribuidora: [TO-FILL — TAQUILLA, 1-3 de enero].")
f.para("Tres planes y un solo jueves: a las 11:30 se abre una puerta en Santiago, por la tarde se corre en Madrid y a medianoche se comen las uvas. España despide el año abriendo, corriendo y contando hasta doce.")
f.para("La credencial nueva del Año Santo se presentó el 20 de noviembre. El Camino, además, mueve a los pueblos: albergues, bares y tiendas de Galicia esperan un 2027 de muchos peregrinos, y la Xunta ha anunciado una inversión de más de 125 millones de euros para el Xacobeo y el turismo, según la prensa gallega. La cifra es de la administración; el resultado, en personas y en euros, se contará a final de 2027.")
f.para("La cultura de esta semana no es un museo: es una puerta que se abre, una plaza que escucha y un camino que empieza otra vez.")
f.box("EL JUEVES 31　Четверг по часам", [
    ("11:30 — Puerta Santa, Santiago (Святая дверь)", "serif", False, INK, 21, 1.36),
    ("16:50 — primera oleada de la San Silvestre (первая волна забега)", "serif", False, INK, 21, 1.36),
    ("24:00 — campanadas y doce uvas (удары колокола и виноград)", "serif", False, INK, 21, 1.36),
])
f.end_report()

ix = COLX[3]
image(p, "santiago_quintana.jpg", ix, 200, CW, 300)
cy3 = caption(p, ix, 500, CW - 8, "La Puerta Santa, cerrada: el jueves 31 a las 11:30 se abre para todo 2027.",
              "August Dominus, CC0 (Wikimedia Commons)")
shb = ["En TV3, Laura Escanes y Miki Núñez presentan las campanadas por cuarto año.",
       "Telemadrid empieza su especial a las 23:30: «Ding Dong, Feliz 2027».",
       "El año pasado, La 1 reunió a unos 5,97 millones de espectadores: es la cifra a batir, no un resultado de este año."]
sy3 = cy3 + 24
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in shb)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LAS CADENAS", 24, "sans", True, OLIVE)
yy3 += 52
for t in shb:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Verás las campanadas en la tele o estarás en una plaza? ¿Con quién comes las uvas? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Вы встретите Новый год у телевизора или на площади? С кем вы едите виноград? Напишите два предложения.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　Расскажите о себе", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Вы встретите Новый год у телевизора или на площади? С кем вы едите виноград? Напишите два предложения.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Упражнения, с. 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на с. 8　Уровни перемешаны, ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Прочитайте текст на с. 3 и выберите правильный ответ.")
e.ex("A2", "Выбор ответа", "B", "Святая дверь: четверг, 31 декабря, 11:30",
     "La Puerta Santa se abre el jueves a las... A. 9:00 · B. 11:30 · C. 24:00", size=20, gap=8)
e.ex("A2", "Выбор ответа", "C", "25 июля 2027 года — воскресенье, поэтому 2027-й — Святой год",
     "2027 es Año Santo porque el 25 de julio cae en... A. lunes · B. jueves · C. domingo", size=20, gap=8)
e.ex("B1", "Выбор ответа", "A", "credencial — паспорт паломника",
     "La credencial es... A. el pasaporte del peregrino · B. un diploma · C. una puerta", size=20, gap=8)
e.ex("B1", "Выбор ответа", "B", "Pedroche и Chicote ведут вместе одиннадцатый год",
     "Pedroche y Chicote presentan juntos por... A. primer año · B. undécimo año · C. cuarto año", size=20, gap=8)
e.ex("B1", "Выбор ответа", "C", "botafumeiro на ремонте, его не используют",
     "El botafumeiro estos días... A. suena a las 11:30 · B. abre la puerta · C. está en reparación", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Заполните пропуски словами из рамки.")
e.para("puerta · peregrino · credencial · campanadas · plaza", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Дополнить предложение", "puerta", "Puerta Santa = Святая дверь",
     "La ___ Santa se abre el jueves 31.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополнить предложение", "peregrino", "peregrino = паломник",
     "El ___ llega a Santiago con su credencial.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополнить предложение", "credencial", "в credencial ставят печати",
     "En la ___ se ponen los sellos del Camino.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополнить предложение", "campanadas", "campanadas = удары колокола",
     "A medianoche suenan las doce ___.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополнить предложение", "plaza", "площадь Obradoiro",
     "Telecinco presenta desde la ___ do Obradoiro.", instr="Заполните пропуск", size=20, gap=8)
e.head("C　EL FUTURO", 25)
e.bridge("Дополните предложения формой будущего времени.")
e.ex("B1", "Дополнить предложение", "abrirá", "abrir → abrirá (откроет)",
     "Santiago ___ la Puerta Santa el jueves. (abrir)", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополнить предложение", "veremos", "ver → veremos (мы посмотрим)",
     "Nosotros ___ las campanadas en la tele. (ver)", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополнить предложение", "llegará", "llegar → llegará (прибудет)",
     "El peregrino ___ el sábado 2. (llegar)", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополнить предложение", "habrá", "haber → habrá (будет, имеется)",
     "___ dos plazas a medianoche. (haber)", instr="Заполните пропуск", size=20, gap=8)
e.head("D　REESCRIBE", 25)
e.bridge("Перепишите предложения, как указано.")
e.ex("B1", "Преобразование предложения", "La Puerta Santa se abre el jueves.", "подлежащее в начале, время в конце",
     "Se abre la Puerta Santa el jueves. → ___ (empieza por «La Puerta Santa»)", instr="Перепишите", size=20, gap=8)
e.ex("B1", "Преобразование предложения", "¿A qué hora se abre la Puerta Santa?", "вопросительное слово первым",
     "Se abre a las 11:30. Pregunta la hora → ___", instr="Перепишите", size=20, gap=8)
e.ex("B1", "Преобразование предложения", "Las campanadas son a medianoche.", "ser называет время",
     "Las campanadas / son / a medianoche → ___", instr="Перепишите", size=20, gap=8)
e.ex("B1", "Преобразование предложения", "El jueves hay dos plazas a medianoche.", "hay = есть, имеется",
     "El jueves / hay / dos plazas / a medianoche → ___", instr="Перепишите", size=20, gap=8)
e.end_report()
if e.ci < 3:
    sx = COLX[3]
    p.rect(sx, ey + 56, CW, 760, fill="#f0eee5")
    p.text(sx + 22, ey + 104, "PARA SEGUIR", 24, "sans", True, OLIVE)
    p.para(sx + 22, ey + 140, "Tres planes para esta semana: aprende tres palabras del Camino (credencial, sello, peregrino); el jueves, sigue la apertura de la Puerta Santa; y el viernes 1, elige una película española. Escribe tus tres palabras y envíalas a la redacción.", 21.5, "serif", False, INK, CW - 44, 1.42)
    p.para(sx + 22, ey + 470, "Продолжите: выучите три слова Пути паломников, в четверг посмотрите открытие Святой двери, а в пятницу выберите испанский фильм.", 20, "sans", False, GREY, CW - 44, 1.42)
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　Спорт", "La Lucerna", "NIVEL B1　Correr y derbis　Забег и дерби")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Hasta 42.000 personas corren hacia 2027", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("El jueves 31 de diciembre, Madrid corre. La San Silvestre Vallecana popular, en su 49.ª edición, sale de Concha Espina y termina en Vallecas: 10 kilómetros y 40.000 plazas; con la internacional, hasta 42.000 corredores en total. El 18 de diciembre la inscripción ya iba por el 99,55 %, en el último precio, 31 euros; cerró el miércoles 23 a las 23:00. La camiseta oficial es también el dorsal, y el chip va en la zapatilla.")
f.para("No sale todo el mundo a la vez: hay oleadas. A las 16:50, sillas de ruedas y handbikes; a las 17:00, quien acredita menos de 50 minutos; después, oleadas a las 17:15, 17:35, 17:55 y 18:20, de 8.000 personas como máximo. La carrera internacional, la 62.ª edición, tiene 2.000 plazas: la élite femenina sale a las 19:55 y el resto, a las 19:56. Marcas exigentes: menos de 39 minutos los hombres y de 45 las mujeres. Termina en el estadio de Vallecas hacia las 20:40, a tiempo de cenar y comer las uvas. Los resultados se rellenan tras la carrera: [TO-FILL — SAN SILVESTRE, ganadores y tiempos, jueves 31].")
f.para("Y el fin de semana vuelve la Liga. La jornada 18, la primera tras el parón, se juega del sábado 2 al lunes 4 de enero. El sábado, Rayo–Atlético a las 14:00 y, a las 21:00, el derbi de Barcelona: Espanyol–Barcelona en el RCDE Stadium. El domingo, Real Madrid–Getafe a las 16:15 y, a las 21:00, el derbi gallego: Celta–Deportivo en Balaídos. Galicia, que el jueves abre la Puerta Santa, cierra la semana con su derbi. Los resultados del 2 y el 3 se rellenan tras cada partido: [TO-FILL — JORNADA 18, resultados del 2-3 de enero].")
f.para("Correr disfrazado también es tradición: gorros, luces y equipos enteros de amigos. Para muchos, la Vallecana no es una marca, es la foto del año que termina.")
f.box("LA CARRERA　Забег", [
    ("31 dic — San Silvestre Vallecana, 10 km (31 декабря, 10 км)", "serif", False, INK, 21, 1.36),
    ("40.000 — plazas en la popular (40 000 мест в массовом забеге)", "serif", False, INK, 21, 1.36),
    ("19:55/19:56 — salida internacional, 2.000 plazas (международный старт)", "serif", False, INK, 21, 1.36),
])
f.gloss("la oleada — стартовая волна · el dorsal — стартовый номер · acreditar — подтвердить · el derbi — дерби · la jornada — тур чемпионата.")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 290, fill=BOX)
p.text(bx + 22, 240, "RESULTADOS: JUEVES 31", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Ganadores y tiempos de la San Silvestre Vallecana internacional: [TO-FILL — tras la carrera del jueves 31, fuente de la organización].", 21.5, "serif", False, INK, CW - 44, 1.42)
p.rect(bx, 516, CW, 260, fill=BOX)
p.text(bx + 22, 556, "VUELVE LA LIGA", 23, "sans", True, OLIVE)
p.para(bx + 22, 598, "Jornada 18, del 2 al 4 de enero. Sábado 21:00, Espanyol–Barcelona. Domingo 21:00, Celta–Deportivo. Resultados: [TO-FILL].", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 802
etvous = "¿Y tú? ¿Corres una San Silvestre o la ves desde la acera? ¿Qué derbi te interesa más? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Вы бежите новогодний забег или смотрите с тротуара? Какое дерби вам интереснее? Напишите два предложения.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　Расскажите о себе", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Вы бежите новогодний забег или смотрите с тротуара? Какое дерби вам интереснее? Напишите два предложения.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "LA SEMANA DEL DEPORTE　Спорт на этой неделе", 26, "sans", True, OLIVE)
rows = [
    ("JUE 31 · 16:50", "San Silvestre Vallecana: primera oleada"),
    ("JUE 31 · 19:55", "Carrera internacional: élite femenina 19:55, resto 19:56"),
    ("SÁB 2 · 14:00", "Rayo – Atlético (jornada 18)"),
    ("SÁB 2 · 21:00", "Espanyol – Barcelona, derbi en el RCDE Stadium"),
    ("DOM 3 · 16:15", "Real Madrid – Getafe"),
    ("DOM 3 · 21:00", "Celta – Deportivo, derbi gallego en Balaídos"),
    ("LUN 4 · 21:00", "Betis – Alavés (cierre de la jornada)"),
    ("RESULTADOS", "[TO-FILL — San Silvestre y jornada 18, fuente oficial]"),
]
yy = ty + 16
for i, (d, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Horarios en hora peninsular. La inscripción de la Vallecana cerró el 23 de diciembre a las 23:00; el dorsal se recoge del 26 al 30. Resultados: [TO-FILL]."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1720
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Упражнения, с. 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на с. 8　Уровни перемешаны, ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Прочитайте текст на с. 4 и выберите правильный ответ.")
e.ex("B1", "Выбор ответа", "B", "Vallecana: четверг, 31 декабря, 10 км",
     "La San Silvestre Vallecana es el... A. domingo 27 · B. jueves 31 · C. sábado 2", size=20, gap=8)
e.ex("B1", "Выбор ответа", "A", "массовый забег: до 40 000 человек",
     "El máximo de corredores de la popular es de... A. 40.000 · B. 2.000 · C. 8.000", size=20, gap=8)
e.ex("B1", "Выбор ответа", "C", "элитные женщины в 19:55, остальные в 19:56",
     "La élite femenina de la carrera internacional sale a las... A. 16:50 · B. 17:00 · C. 19:55", size=20, gap=8)
e.ex("B1", "Выбор ответа", "B", "барселонское дерби в субботу в 21:00",
     "El Espanyol–Barcelona es el sábado a las... A. 14:00 · B. 21:00 · C. 16:15", size=20, gap=8)
e.ex("B1", "Выбор ответа", "A", "галисийское дерби Celta–Deportivo",
     "El derbi gallego es... A. Celta–Deportivo · B. Rayo–Atlético · C. Betis–Alavés", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "Соотнесение слов",
            ["la oleada", "el dorsal", "el derbi", "la jornada"],
            ["una fecha del campeonato, con sus partidos",
             "el partido entre dos equipos de la misma zona",
             "el número que llevas en la camiseta",
             "cada grupo que sale a la vez en la carrera"],
            ["d", "c", "b", "a"],
            ["oleada = стартовая волна d", "dorsal = стартовый номер c", "derbi = дерби b", "jornada = тур a"],
            instr="Соотнесите пары")
e.head("C　COMPARATIVOS", 25)
e.bridge("Заполните пропуски сравнительной степенью или формой на -ísimo от слова в скобках.")
e.ex("B1", "Дополнить предложение", "más famosa", "más + famosa (самый известный забег)",
     "La Vallecana es la San Silvestre ___ de Madrid. (famosa)", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополнить предложение", "muchísimos", "muchísimos corredores — очень много бегунов",
     "Madrid espera a ___ corredores el 31. (muchos)", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополнить предложение", "peor", "сравнительная степень от malo — peor",
     "Llegar tarde sería la ___ (malo) foto del año.", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополнить предложение", "mejor", "сравнительная степень от bueno — mejor",
     "Terminar en Vallecas sería la ___ (bueno) despedida.", instr="Заполните пропуск", size=20, gap=8)
e.head("D　EL PRETÉRITO PERFECTO", 25)
e.bridge("Перепишите предложения в pretérito perfecto (прошедшее совершённое время).")
e.ex("B1", "Преобразование предложения", "La inscripción se ha cerrado el 23.", "cerrarse → se ha cerrado",
     "La inscripción se cierra el 23. → ___", instr="Перепишите", size=20, gap=8)
e.ex("B1", "Преобразование предложения", "Muchas familias han vuelto a casa por Navidad.", "volver → han vuelto",
     "Muchas familias vuelven a casa por Navidad. → ___", instr="Перепишите", size=20, gap=8)
e.ex("B1", "Преобразование предложения", "Madrid ha preparado los dorsales.", "preparar → ha preparado",
     "Madrid prepara los dorsales. → ___", instr="Перепишите", size=20, gap=8)
e.ex("B1", "Преобразование предложения", "TVE ha elegido a tres presentadores.", "elegir → ha elegido",
     "TVE elige a tres presentadores. → ___", instr="Перепишите", size=20, gap=8)
e.ex("B1", "Преобразование предложения", "La oficina ha presentado la credencial de 2027.", "presentar → ha presentado",
     "La oficina presenta la credencial de 2027. → ___", instr="Перепишите", size=20, gap=8)
e.end_report()
p.rect(COLX[3], e.y + 24, CW, 430, fill="#f0eee5")
p.text(COLX[3] + 22, e.y + 72, "PARA SEGUIR", 24, "sans", True, OLIVE)
p.para(COLX[3] + 22, e.y + 108, "El jueves 31, sigue la Vallecana y escribe el tiempo del ganador. El fin de semana, dos derbis: anota los resultados y compáralos con la tabla de esta página.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
