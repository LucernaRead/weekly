# -*- coding: utf-8 -*-
# W53 ES core (VOL.10) — week 28 Dec 2026-3 Jan 2027. P1 Doce uvas / P2 Inocentes y uvas.
# TO-FILL: campanadas audience (1-2 Jan); Puerta del Sol access rules (31 Dec).
# W52 promises: Inocentes (P2), Nochevieja (P1), San Silvestre (P4), Liga (P4),
# cabalgata preview (P2/P7), reader letters (P7 example + disclosure).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PORTADA (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 10　DÉCIMA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "НАСТОЯЩИЙ ИСПАНСКИЙ КАЖДУЮ НЕДЕЛЮ", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DEL 28 DE DICIEMBRE DE 2026 AL 3 DE ENERO DE 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "ИСПАНСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.10　LAS UVAS　LA PUERTA SANTA　LA LIGA", 36, "serif", True, OLIVE, anchor="middle", spacing=1.0)
p.text(975, 372, "EL PERIÓDICO SEMANAL PARA APRENDER — LA VIDA REAL, EN ESPAÑOL, DESDE ESPAÑA", 16, "sans", False, GREY, anchor="middle")
p.text(975, 614, "ТЕКСТ НА ИСПАНСКОМ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "¡EL JUEVES 31, DOCE UVAS!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "A medianoche, en la Puerta del Sol: una uva por campanada.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Двенадцать виноградин в новый год", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "В четверг открывается Святая дверь", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "LA NOTICIA　ГЛАВНАЯ ТЕМА", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Doce uvas, doce meses: así entra España en 2027", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "De la redacción de La Lucerna　Nivel de lectura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("El jueves 31 de diciembre, España come doce uvas a medianoche. Una uva por cada campanada, un deseo por cada mes. El reloj de la Real Casa de Correos, en la Puerta del Sol de Madrid, marca el ritmo: primero cae la bola, después suenan los cuartos y, por fin, las doce campanadas, una cada tres segundos.")
f.para("La noche se llama Nochevieja y el jueves 31 es día laborable, no fiesta. La fiesta es el viernes 1 de enero, Año Nuevo, en toda España. Así, el fin de semana es largo: viernes, sábado y domingo. El miércoles 30, a la misma hora, hay ensayo en la misma plaza: las preuvas, gratis y sin reserva.")
f.para("Este año hay dos plazas a medianoche. En Madrid, la Puerta del Sol; en Santiago de Compostela, la Praza do Obradoiro, porque ese mismo jueves se abre la Puerta Santa del Año Santo 2027. Y en Canarias, una hora después, se comen las uvas otra vez.")
f.para("El orden importa: con los cuartos no se come. Quien empieza antes, termina sin uvas; quien espera, llega tarde a enero. La audiencia de las campanadas se rellena tras la noche del 31: [TO-FILL — AUDIENCIA, cadenas y cuota, datos del 1-2 de enero].")
f.bridge("la campanada — один удар колокола · los cuartos — быстрые удары перед полным часом (виноград не едят) · las preuvas — репетиция 30 декабря · brindar — чокаться, поднимать тост.")
f.box("EL ORDEN　Порядок", [
    ("1. La bola — cae antes de medianoche (сначала падает шар)", "serif", False, INK, 20.5, 1.35),
    ("2. Los cuartos — golpes rápidos, sin uvas (быстрые удары, не едят)", "serif", False, INK, 20.5, 1.35),
    ("3. Doce campanadas — una uva cada tres segundos (по одной на удар)", "serif", False, INK, 20.5, 1.35),
    ("4. Brindis — y a desear feliz 2027 (тост и пожелания)", "serif", False, INK, 20.5, 1.35),
])
f.box("LA SEMANA EN CIFRAS　Цифры", [
    ("12 — uvas y 12 campanadas (двенадцать виноградин и ударов)", "serif", False, INK, 20.5, 1.35),
    ("30 — de diciembre: las preuvas, el ensayo (30 декабря, репетиция)", "serif", False, INK, 20.5, 1.35),
    ("hasta 42.000 — corredores el 31 en la San Silvestre (до 42 000 бегунов)", "serif", False, INK, 20.5, 1.35),
])
f.head("AHORA TÚ　Попробуйте сами", 25)
f.ex("A2", "Дополнить предложение", "31", "Nochevieja: четверг, 31 декабря",
     "Nochevieja es el jueves ___ de diciembre.", size=20.5)
f.ex("A2", "Дополнить предложение", "doce", "двенадцать виноградин",
     "A medianoche comemos ___ uvas.", size=20.5)
f.ex("A2", "Дополнить предложение", "cuartos", "во время los cuartos не едят",
     "Con los ___ no se come ninguna uva.", size=20.5)
f.ex("A2", "Дополнить предложение", "30", "preuvas 30 декабря",
     "Las preuvas son el miércoles ___ de diciembre.", size=20.5)
f.ex("A2", "Дополнить предложение", "1", "Новый год: пятница, 1 января, праздник",
     "Año Nuevo es el viernes ___ de enero.", size=20.5)
f.ex("B1", "Дополнить предложение", "campanada", "campanada = один удар колокола",
     "Una uva por cada ___ del reloj.", size=20.5)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 720, fill=BOX)
p.text(gx + 22, gy + 40, "CINCO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "CLAVES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Пять тем　Para entender la semana", 19, "sans", False, GREY)
gt = [
    ("Los Inocentes, lunes 28", 250),
    ("La Puerta Santa, jueves 31", 226),
    ("Doce uvas, jueves 31", 196),
    ("Año Nuevo, viernes 1", 158),
    ("La Liga vuelve, sábado 2", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "El lunes, una broma;", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "el jueves, una puerta y doce uvas.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 68, "Así se despide 2026.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 102, "Шутки, дверь и виноград.", 19, "sans", False, GREY)

sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "EN ESTA EDICIÓN　Содержание", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "Inocentes y uvas", "A2"),
    ("Pág. 3", "Una puerta que se abre", "A2→B1"),
    ("Pág. 4", "Correr y derbis", "B1"),
    ("Pág. 5", "Bromas y propósitos", "B1"),
    ("Pág. 6", "El 1 de enero, los números", "B2"),
    ("Pág. 7", "Tres niveles", "A2→B2"),
    ("Pág. 8", "Ejercicios y respuestas", "todos"),
]
yy = sy + 84
for pg, t, lv in som:
    tsize = 17 if text_w(t, "serif", False, 20) > 243 else 20
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, tsize, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "LA PALABRA DE LA SEMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« campanada »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "cada golpe de la campana del reloj: doce golpes, doce uvas.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "campanada = один удар колокола.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
p.rect(ix, iy, iw, 320, fill=BOX)
image(p, "puerta_sol1773.jpg", ix + 20, iy + 20, 380, 280)
p.para(ix + 420, iy + 44, "La Puerta del Sol en 1773, pintada por Luis Paret. El jueves 31, su reloj marca las doce campanadas de Nochevieja.", 20.5, "serif", False, INK, iw - 440, 1.42)
p.para(ix + 420, iy + 200, "Luis Paret y Alcázar, 1773 — dominio público (Wikimedia Commons)", 15.5, "sans", False, GREY, iw - 440, 1.3)
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-citas")
f2.head("UNA SEMANA, CINCO CITAS", 23)
f2.para("El lunes 28, los Inocentes; el miércoles 30, las preuvas; el jueves 31, la Puerta Santa, la San Silvestre y las uvas; el viernes 1, Año Nuevo; y el sábado 2 vuelve la Liga.", 22.5)
f2.para("Nuestro consejo: prepara las doce uvas antes, sin piel ni pepitas si puedes, y escucha primero los cuartos.", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "BREVES　Коротко", 24, "sans", True, OLIVE)
brefs = [
    ("LA PUERTA SANTA", "El jueves 31, a las 11:30, Santiago abre la Puerta Santa. (Página 3)"),
    ("LOS INOCENTES", "El lunes 28, ojo con los titulares: es día de bromas. (Página 2)"),
    ("LA LIGA", "El sábado 2, derbi en Barcelona; el domingo 3, en Galicia. (Página 4)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÁMPAGO　Блиц-опрос", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Прочитайте первую страницу и выберите ответ　Ответы на с. 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Выбор ответа", "B", "Nochevieja: четверг, 31 декабря",
      "Nochevieja es el... A. lunes 28 · B. jueves 31 · C. viernes 1", size=21)
qf.ex("A2", "Выбор ответа", "C", "двенадцать виноградин",
      "A medianoche comemos... A. tres uvas · B. diez uvas · C. doce uvas", size=21)
qf.ex("A2", "Выбор ответа", "A", "preuvas: репетиция 30 декабря",
      "Las preuvas son... A. el ensayo del 30 · B. una fruta · C. un postre", size=21)
qf.ex("A2", "Выбор ответа", "B", "Святая дверь: четверг, 31 декабря, в 11:30",
      "La Puerta Santa se abre el jueves a las... A. 9:00 · B. 11:30 · C. 21:00", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-portada.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA　Жизнь", "La Lucerna", "NIVEL A2　Inocentes y uvas　День розыгрышей и виноград")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("El lunes, bromas; el jueves, uvas", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2")
f.para("El lunes 28 de diciembre es el Día de los Santos Inocentes. No es fiesta: es día laborable, pero es el día de las bromas. Un monigote de papel en la espalda, la sal en el azucarero, un titular falso en el grupo de la familia. Al final se grita: «¡Inocente, inocente!». Los periódicos y la tele también publican una o dos noticias inventadas, así que el lunes conviene leer dos veces.")
f.para("En Ibi, en la provincia de Alicante, la fiesta se llama Els Enfarinats: vecinos disfrazados «toman» el pueblo por un día, con harina y huevos, una carrera, un juicio de broma y leyes nuevas para reír. El programa exacto de este año se consulta en el ayuntamiento.")
f.para("Y el jueves llegan las uvas. La variedad de fin de año es la Aledo, del valle del Vinalopó, en Alicante: unos 15 millones de kilos solo para estas fechas, de unos 30 millones registrados en la denominación de origen. En la tienda, a 20 de diciembre, la uva blanca más barata rondaba los 2,95 euros el kilo y la Aledo, los 3,99. Una cajita «en forma de reloj», ya preparada, salía mucho más cara por kilo: se paga la comodidad.")
f.para("Para los niños hay campanadas infantiles al mediodía del 31 en muchos pueblos, con gominolas o fruta cortada. Ojo: una uva entera es un riesgo para niños de 1 a 5 años; hay que cortarla en cuatro, sin piel ni pepitas. Y ya se mira a Reyes: la cabalgata central de Madrid es el martes 5 de enero a las 18:00, y el miércoles 6 es fiesta en toda España. Algunos barrios sacan su cabalgata antes, el 3 y el 4 de enero.")
f.box("LAS UVAS　Виноград в цифрах", [
    ("15 — millones de kilos de Aledo para fin de año (около 15 млн кг)", "serif", False, INK, 21, 1.36),
    ("2,95 — euros/kilo, la blanca más barata en línea (самый дешёвый белый)", "serif", False, INK, 21, 1.36),
    ("3,99 — euros/kilo, la Aledo en una cadena (Aledo в одной сети)", "serif", False, INK, 21, 1.36),
    ("45 — gramos, la cajita «reloj» de 1,29 euros (45 г, упаковка «часы»)", "serif", False, INK, 21, 1.36),
])
f.head("HABLAR DE LA SEMANA", 25)
f.para("«Tomar el pelo» es gastar una broma. «Caer en la broma» es creérsela. Y «preparar las uvas» es contar doce por persona, ni una más: si sobran, alguien ha contado mal.", 23)
f.para("Si no te tocó El Gordo, queda una segunda oportunidad: la Lotería del Niño, el miércoles 6 de enero. El décimo cuesta 20 euros y el primer premio son 200.000 euros por décimo. La hora exacta del sorteo se confirma en el anuncio oficial.", 23)
f.box("EN CASA　Семейный календарь", [
    ("28 dic — los Inocentes: bromas todo el día (день розыгрышей)", "serif", False, INK, 21, 1.36),
    ("30 dic — preuvas a medianoche en Sol (репетиция)", "serif", False, INK, 21, 1.36),
    ("31 dic — uvas a medianoche; 1 ene, fiesta (виноград; 1 января праздник)", "serif", False, INK, 21, 1.36),
    ("5 ene — cabalgata, 18:00 en Madrid; 6 ene, Reyes (шествие и Три короля)", "serif", False, INK, 21, 1.36),
])
f.head("EN LA CARRETERA", 25)
f.para("La DGT espera 23,9 millones de desplazamientos largos en Navidad. La segunda fase va del miércoles 30 al domingo 3: salir el 30 por la tarde cuesta más, y volver el domingo 3, entre las 16:00 y las 23:00, también. En un atasco hay que dejar un carril de emergencia libre para ambulancias y bomberos.", 23)
f.para("Preparar las uvas también es un ritual: doce por persona, lavadas y en un cuenco pequeño. Lo importante es llegar a medianoche con las doce contadas.")
f.gloss("la inocentada — розыгрыш · el monigote — бумажный человечек · la uva — виноград · la pepita — косточка · el atasco — пробка.", gap=0)
f.end_report()

ix = COLX[3]
facts = ["El lunes 28 no es fiesta: se trabaja, pero se bromea. Si un titular suena raro, puede ser una inocentada.",
         "En Canarias se comen las uvas una hora después: dos medianoches en un país.",
         "La cabalgata central de Madrid sale el martes 5 a las 18:00 hacia Cibeles."]
sy3 = 200
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "¿SABÍAS QUE…?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Te han gastado alguna broma un 28 de diciembre? ¿Comes las doce uvas o prefieres otra fruta? Escribe dos frases en español y envíalas a la redacción."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Вас разыгрывали 28 декабря? Вы едите двенадцать виноградин или что-то другое? Напишите два предложения в редакцию.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　Расскажите о себе", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Вас разыгрывали 28 декабря? Вы едите двенадцать виноградин или что-то другое? Напишите два предложения в редакцию.", 20, "sans", False, GREY, CW - 44, 1.42)
ny = ey3 + eh + 26
p.rect(ix, ny, CW, 330, fill=BOX)
p.text(ix + 22, ny + 40, "LA SEGUNDA OPORTUNIDAD", 23, "sans", True, OLIVE)
p.para(ix + 22, ny + 74, "La Lotería del Niño, el miércoles 6 de enero: décimo a 20 euros, primer premio de 200.000 euros por décimo y muchos premios pequeños. Quien no ganó en Navidad espera al Niño.", 21.5, "serif", False, INK, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "LOS DÍAS DE LA SEMANA　Как называть даты", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "lunes 28 de diciembre – domingo 3 de enero　с 28 декабря по 3 января", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for d, t in [
    ("lunes 28", "el lunes 28 — los Inocentes, día de bromas"),
    ("miércoles 30", "el miércoles 30 — preuvas a medianoche"),
    ("jueves 31", "el jueves 31 — Puerta Santa, carrera y uvas"),
    ("viernes 1", "el viernes 1 — Año Nuevo, fiesta en España"),
]:
    p.text(lx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(lx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
ly = dy + 58
rx = MX + 910
for d, t in [
    ("sábado 2", "el sábado 2 — vuelve la Liga, derbi en Barcelona"),
    ("domingo 3", "el domingo 3 — derbi gallego y vuelta a casa"),
    ("martes 5", "el martes 5 — cabalgata de Reyes, a las 18:00"),
]:
    p.text(rx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(rx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
p.para(lx, dy + 226, "Ojo: «el lunes 28» y «el jueves 31 de diciembre»; los días y los meses van en minúscula, y la fecha lleva artículo: «el 5 de enero», no «enero 5».", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Упражнения, с. 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на с. 8　Уровни перемешаны, ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　LAS FECHAS", 25)
e.bridge("Дополните предложения правильной формой даты.")
e.ex("A2", "Дополнить предложение", "28", "Inocentes: понедельник, 28 декабря",
     "Los Inocentes son el lunes ___ de diciembre.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополнить предложение", "31", "Nochevieja: четверг, 31 декабря",
     "Las uvas se comen el jueves ___ de diciembre.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополнить предложение", "1", "Новый год: пятница, 1 января",
     "Año Nuevo es el viernes ___ de enero.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополнить предложение", "5", "шествие 5 января в 18:00",
     "La cabalgata es el martes ___ de enero.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополнить предложение", "6", "El Niño: розыгрыш 6 января",
     "La Lotería del Niño es el miércoles ___ de enero.", instr="Заполните пропуск", size=20, gap=8)
e.head("B　IR + A + INFINITIVO", 25)
e.bridge("Дополните предложения конструкцией ir + a + инфинитив (собираться что-то сделать).")
e.ex("A2", "Дополнить предложение", "voy", "voy a + infinitivo (я собираюсь)",
     "Yo ___ a preparar las uvas el jueves. (ir)", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополнить предложение", "vas", "vas a + infinitivo (ты собираешься)",
     "¿Tú ___ a caer en la broma? (ir)", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополнить предложение", "vamos", "vamos a + infinitivo (мы собираемся)",
     "Nosotros ___ a ver la cabalgata. (ir)", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополнить предложение", "van", "van a + infinitivo (они собираются)",
     "Los niños ___ a comer fruta cortada. (ir)", instr="Заполните пропуск", size=20, gap=8)
e.ex("B1", "Дополнить предложение", "va", "va a + infinitivo (она собирается)",
     "Ella ___ a brindar a medianoche. (ir)", instr="Заполните пропуск", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("Прочитайте текст на с. 2 и выберите правильный ответ.")
e.ex("A2", "Выбор ответа", "A", "Inocentes — не праздник, а рабочий день",
     "El 28 de diciembre es... A. día laborable · B. fiesta nacional · C. domingo", size=20, gap=8)
e.ex("A2", "Выбор ответа", "B", "Aledo: около 15 млн кг",
     "De Aledo hay unos... A. 3 millones de kilos · B. 15 millones de kilos · C. 45 kilos", size=20, gap=8)
e.ex("A2", "Выбор ответа", "B", "детям виноград режут на четыре части",
     "Para un niño de 3 años, la uva va... A. entera · B. cortada en cuatro · C. con pepitas", size=20, gap=8)
e.ex("B1", "Выбор ответа", "B", "главный приз El Niño — 200 000 евро за билет",
     "El primer premio del Niño son... A. 20 euros · B. 200.000 euros · C. 400.000 euros", size=20, gap=8)
e.head("D　LAS PALABRAS", 25)
e.match_set("A2", "Соотнесение слов",
            ["la inocentada", "el monigote", "la uva", "la cabalgata"],
            ["el desfile de los Reyes, el 5 de enero",
             "la fruta de las doce campanadas",
             "una broma del 28 de diciembre",
             "el papelito que se pega en la espalda"],
            ["c", "d", "b", "a"],
            ["inocentada = розыгрыш c", "monigote = бумажный человечек d", "uva = виноград b", "cabalgata = шествие a"],
            instr="Соотнесите пары")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
