# -*- coding: utf-8 -*-
# W53 ES core (VOL.10) — P5 bromas/propositos/rebajas + P6 el 1 de enero cambian los numeros.
# TO-FILL: IPC adelantado de diciembre (30 Dec 9:00, INE).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JUVENTUD (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUVENTUD　청년", "La Lucerna", "NIVEL B1　Bromas y propósitos　장난과 새해 다짐")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Bromas en el chat y propósitos para 2027", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B1")
f.para("El lunes 28, la inocentada vive en el teléfono: un titular falso en el grupo de la familia, una foto imposible, un audio de broma. La regla de la redacción es sencilla: una broma buena se descubre en un minuto y no toca la salud, los accidentes ni el dinero. Si un titular te asusta, espera, busca la fuente y pregunta: ¿es 28 de diciembre? Después, a reír: «¡Inocente, inocente!».")
f.para("El jueves, la otra pantalla: las campanadas. El vestido de Cristina Pedroche en Antena 3 es cada año tema de conversación, y este año hay además dos plazas en la tele, Madrid y Santiago. Lo que se comente esa noche se contará después, con datos reales, no antes: en esta página no inventamos etiquetas ni cifras de redes.")
f.para("Y el viernes empieza la cuesta de enero: después de los regalos llegan las rebajas. En España no hay fecha oficial única desde 2012; cada tienda decide. La costumbre es abrir el jueves 7 de enero en tienda y la tarde del miércoles 6 en la aplicación y la web, pero las cadenas aún no han anunciado sus horas para 2027: lo de otros años es costumbre, no anuncio. La etiqueta debe mostrar el precio anterior, el más bajo de los últimos 30 días.")
f.para("Entre broma y rebaja, los propósitos. Nada de listas imposibles: tres propósitos pequeños y con fecha. «Correré dos días por semana», «leeré diez páginas antes de dormir», «ahorraré diez euros cada viernes». Un hábito tarda semanas en quedarse; por eso el propósito bueno es el que cabe en un martes cualquiera.")
f.box("LA SEMANA JOVEN　청년 달력", [
    ("28 dic — inocentadas en el chat(단체 채팅 장난의 날)", "serif", False, INK, 21, 1.36),
    ("31 dic — campanadas en dos plazas(두 광장에서 새해맞이)", "serif", False, INK, 21, 1.36),
    ("6 ene — rebajas en la app, por la tarde*(온라인 먼저, 예년 관례)", "serif", False, INK, 21, 1.36),
    ("7 ene — rebajas en tienda*(매장 문 열기, 예년 관례)", "serif", False, INK, 21, 1.36),
])
f.para("*Fechas de costumbre: cada cadena anunciará las suyas. Cambiar un regalo también tiene su arte: guarda el tique, pregunta el plazo y no esperes al último día de rebajas.", 21)
f.box("TRES PROPÓSITOS　다짐 세 가지", [
    ("1. Pequeño — diez páginas, dos días, diez euros(작고 구체적으로)", "serif", False, INK, 21, 1.36),
    ("2. Con fecha — «cada viernes», «antes de dormir»(시간과 함께)", "serif", False, INK, 21, 1.36),
    ("3. Visible — en la nevera o en el teléfono(눈에 보이게)", "serif", False, INK, 21, 1.36),
])
f.para("El gimnasio también nota enero: poco y cada semana gana a mucho y un solo día. Dormir bien y moverse dos o tres días son los propósitos que siguen vivos en febrero.")
f.para("Y el lunes 28, antes de compartir un titular, lee la noticia entera: muchas inocentadas se descubren en la última línea.")
f.head("ESCRIBIR UN PROPÓSITO", 25)
f.para("La fórmula es futuro + fecha: «En 2027 leeré en español cada domingo». Si el plan es de esta semana, «voy a + infinitivo»: «Voy a preparar las uvas el jueves». Y para pedir sin exigir, «me gustaría»: «Me gustaría correr la San Silvestre».", 23)
f.gloss("la inocentada 장난 · el propósito 다짐 · las rebajas 세일 기간 · la cuesta de enero 1월의 오르막(연휴 뒤 빠듯한 날들) · el tique 영수증.")
f.end_report()

ix = COLX[3]
illus_micro(p, ix + 65, 210, s=1.7)
cy3 = caption(p, ix, 500, CW - 8, "El micrófono de Nochevieja: dos plazas, una medianoche.",
              "Ilustración de la redacción, no una fotografía")
shb = ["Una broma buena se descubre en un minuto: si asusta, no es broma.",
       "En rebajas, el precio anterior es el más bajo de los últimos 30 días.",
       "Consejo: escribe tus tres propósitos en español y ponles fecha."]
sy3 = cy3 + 24
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in shb)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "¿BROMA O NOTICIA?", 24, "sans", True, OLIVE)
yy3 += 52
for t in shb:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Cuál es tu propósito para 2027? ¿Esperas a las rebajas o compras antes? Escribe dos frases en español y envíalas a la redacción."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("2027년 다짐은 뭐예요? 세일을 기다려요, 미리 사요? 스페인어로 두 문장을 써 보세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　여러분은 어때요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "2027년 다짐은 뭐예요? 세일을 기다려요, 미리 사요? 스페인어로 두 문장을 써 보세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　5면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면　수준이 섞여 있으니 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("5면 기사를 읽고 정답을 고르세요.")
e.ex("B1", "객관식", "B", "좋은 장난은 1분 안에 밝혀요",
     "Una broma buena se descubre en... A. un día · B. un minuto · C. una semana", size=20, gap=8)
e.ex("B1", "객관식", "C", "rebajas는 통일된 공식 날짜가 없고 가게마다 정해요",
     "Las rebajas en España... A. empiezan el 1 de enero · B. son el 28 · C. no tienen fecha oficial única", size=20, gap=8)
e.ex("B1", "객관식", "A", "원래 가격은 직전 30일 최저가예요",
     "El precio anterior es el más bajo de los últimos... A. 30 días · B. 7 días · C. 12 meses", size=20, gap=8)
e.ex("B1", "객관식", "B", "온라인은 관례상 1월 6일 저녁 먼저 시작해요",
     "En la app, las rebajas suelen abrir el... A. 28 de diciembre · B. 6 de enero por la tarde · C. 31 de diciembre", size=20, gap=8)
e.ex("B1", "객관식", "C", "다짐은 작게, 날짜와 함께",
     "Un buen propósito es... A. enorme y sin fecha · B. secreto · C. pequeño y con fecha", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("상자 속 단어로 채우세요.")
e.para("inocentada · propósito · rebajas · tique · cuesta", 18, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "문장 완성", "inocentada", "inocentada = 장난",
     "El titular falso era una ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "propósito", "propósito = 다짐",
     "Mi ___ para 2027 es leer cada domingo.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "rebajas", "rebajas = 세일 기간",
     "En enero llegan las ___ a las tiendas.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "tique", "tique = 영수증",
     "Guarda el ___ para cambiar el regalo.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "cuesta", "cuesta de enero = 1월의 오르막",
     "Después de Reyes llega la ___ de enero.", instr="빈칸 채우기", size=20, gap=8)
e.head("C　EL GERUNDIO", 25)
e.bridge("동명사(-ando / -iendo)로 문장을 완성하세요.")
e.ex("B1", "문장 완성", "esperando", "esperar → esperando",
     "Estoy ___ las rebajas de enero. (esperar)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "viendo", "ver → viendo",
     "El 31 estaremos ___ las campanadas. (ver)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "escribiendo", "escribir → escribiendo",
     "Ella está ___ sus tres propósitos. (escribir)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "riendo", "reír → riendo",
     "Todos están ___ con la inocentada. (reír)", instr="빈칸 채우기", size=20, gap=8)
e.head("D　¿VERDADERO O FALSO?", 25)
e.ex("B1", "옳고 그름 판단", "Verdadero", "좋은 장난은 건강·사고·돈을 건드리지 않아요",
     "Una broma buena no toca la salud ni el dinero. ¿Verdadero o falso?", instr="판단", size=20, gap=8)
e.ex("B1", "옳고 그름 판단", "Falso", "각 체인의 2027년 시간은 아직 발표되지 않았고, 관례는 공지가 아니에요",
     "Las cadenas ya han anunciado su hora de rebajas 2027. ¿Verdadero o falso?", instr="판단", size=20, gap=8)
e.ex("B1", "옳고 그름 판단", "Verdadero", "올해 텔레비전 새해맞이는 마드리드와 Santiago 두 광장에서 해요",
     "Este año hay campanadas en Madrid y en Santiago. ¿Verdadero o falso?", instr="판단", size=20, gap=8)
e.ex("B1", "옳고 그름 판단", "Falso", "다짐은 작고 구체적으로, 불가능한 긴 목록은 아니에요",
     "El mejor propósito es una lista imposible. ¿Verdadero o falso?", instr="판단", size=20, gap=8)
e.end_report()
if e.ci < 3:
    sx = COLX[3]
    p.rect(sx, ey + 56, CW, 760, fill="#f0eee5")
    p.text(sx + 22, ey + 104, "PARA SEGUIR", 24, "sans", True, OLIVE)
    p.para(sx + 22, ey + 140, "Escribe tus tres propósitos de 2027 en español, con futuro y fecha: «Leeré…», «Correré…», «Ahorraré…». Después, el lunes 28, busca una inocentada en un periódico y explica por qué es broma.", 21.5, "serif", False, INK, CW - 44, 1.42)
    p.para(sx + 22, ey + 470, "더 살펴보기: 미래 시제로 날짜 있는 다짐 세 가지를 쓰고, 28일에 장난 기사 하나를 찾아 이유를 설명해 보세요.", 20, "sans", False, GREY, CW - 44, 1.42)
p.foot(5)
p.save(f"{OUT}/p5-juventud.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · A FONDO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("A FONDO　깊이 읽기", "La Lucerna", "NIVEL B2　El 1 de enero cambian los números　새해 첫날 바뀌는 숫자")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P6-main")
f.title("El 1 de enero cambian los números", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B2　Salarios, pensiones y transporte")
f.para("El viernes 1 de enero no solo cambia el calendario: cambian varias cifras de la vida diaria. El salario mínimo interprofesional pasa a 1.286 euros al mes en 14 pagas, 18.004 euros al año. Son 65 euros más al mes que los 1.221 de 2026, una subida del 5,3 %. El real decreto ya se publicó en el BOE en noviembre y entra en vigor el 1 de enero.")
f.para("Las pensiones contributivas suben un 3,5 % en 2027. La cifra viene de la inflación media de doce meses, de diciembre de 2025 a noviembre de 2026. El decreto-ley se publicó el 16 de diciembre y está en vigor, pero aún espera la convalidación del Congreso: esta página lo dice así, sin darlo por cerrado. Las pensiones mínimas y el ingreso mínimo vital suben más, según los resúmenes publicados; el detalle fino se consulta en el BOE.")
f.para("La edad ordinaria de jubilación llega a su meta: 67 años en 2027, o 65 con 38 años y 6 meses cotizados. En 2026 eran 66 años y 10 meses, o 38 años y 3 meses. Y el mecanismo de equidad intergeneracional, el MEI, pasa del 0,9 % al 1 % de la base de cotización: 0,17 puntos los pone el trabajador y 0,83, la empresa.")
f.para("El transporte también tiene su tabla. Los descuentos se prorrogan todo 2027, también a la espera de convalidación: abono mensual de Cercanías y Rodalies a 20 euros, 10 para jóvenes nacidos entre 2001 y 2012 y gratis para niños nacidos desde 2013. En Barcelona, las tarifas suben de media un 4,2 % y la T-casual de una zona queda en 13,60 euros, con T-usual y T-jove a mitad de precio.")
f.gloss("el salario mínimo 최저임금 · la pensión 연금 · cotizar 사회보험료를 내요 · la jubilación 은퇴 · convalidar 비준해 효력이 생겨요.")
f.head("EL IPC, CON CALMA", 25)
f.para("El miércoles 30 a las 9:00, el INE publica el indicador adelantado del IPC de diciembre. Adelantado no es definitivo: el dato final llega el jueves 14 de enero. En noviembre, el dato final fue un 4,0 % anual y un -0,6 % mensual, con la inflación subyacente en el 2,6 %; el adelantado había dicho 4,1 %. Una décima de diferencia es normal, y por eso las pensiones miran la media de doce meses y no un solo mes. El dato de diciembre se rellena tras su publicación: [TO-FILL — IPC ADELANTADO, miércoles 30, 9:00, INE].")
f.para("Conviene leer cada cifra con su fecha y su estado. El salario mínimo llega con real decreto publicado y fecha de entrada en vigor: es la cifra más cerrada de la tabla. Pensiones y transporte llegan con decretos-ley en vigor pero pendientes de convalidación en el Congreso: si el Congreso no los convalida, el Gobierno tendría que buscar otra vía. Esta página no adelanta el voto; solo marca el estado de cada norma al cierre.")
f.para("Leer el 1 de enero es leer qué cambia, para quién y desde cuándo: cifra nacional, tarifa de Barcelona o regla con excepciones no son lo mismo.")
f.box("EL 1 DE ENERO　바뀌는 숫자 표", [
    ("1.286 — euros/mes, salario mínimo (14 pagas)(최저임금)", "serif", False, INK, 20.5, 1.35),
    ("+3,5 % — pensiones contributivas(연금 인상)", "serif", False, INK, 20.5, 1.35),
    ("67 — años, edad ordinaria de jubilación(일반 은퇴 연령)", "serif", False, INK, 20.5, 1.35),
    ("20 / 10 / 0 — euros, abono Cercanías general/joven/niño(교통 정기권)", "serif", False, INK, 20.5, 1.35),
])
f.end_report()

bx = COLX[3]
steps = [
    "19 NOV. — El BOE publica el salario mínimo de 2027: 1.286 euros.",
    "15 DIC. — El INE confirma noviembre: IPC anual del 4,0 %.",
    "16 DIC. — Decreto-ley de pensiones: +3,5 %, a convalidar.",
    "30 DIC. 9:00 — IPC adelantado de diciembre: [TO-FILL].",
    "31 DIC. — Puerta Santa, carrera y doce uvas.",
    "1 ENE. — Entran en vigor salario, pensiones y transporte.",
    "14 ENE. — IPC definitivo de diciembre.",
]
tl_h = 68 + sum(len(wrap(t, "serif", False, 19, CW - 44)) * 19 * 1.35 + 29 for t in steps) + 20
p.rect(bx, 200, CW, tl_h, fill=BOX)
yy3 = 200 + 16
p.text(bx + 22, yy3 + 26, "DEL BOE AL 1 DE ENERO", 24, "sans", True, OLIVE)
yy3 += 52
for t in steps:
    yy3 = p.para(bx + 22, yy3 + 19, t, 19, "serif", False, INK, CW - 44, 1.35) + 10
tl_end = 200 + tl_h
by3 = tl_end + 26
bb = ("¿Y la uva? Tres precios, tres mundos, a 20 de diciembre: un agricultor decía vender en Madrid a 1,50 euros el kilo, con un coste de unos 0,50; la blanca más barata en línea rondaba los 2,95 y la Aledo, los 3,99. La cajita «reloj» de 45 gramos costaba 1,29 euros: 28,67 euros el kilo. No es la misma uva ni el mismo servicio: se paga no contar, no pelar y no pensar. Leer precios es leer qué incluye cada uno.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "¿Y LA UVA?　포도 가격 차이", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh, "timeline box height", tl_h)

gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "LEER LOS GRÁFICOS　1.286 euros y 28,67 euros el kilo", 26, "sans", True, OLIVE)
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "EL SALARIO MÍNIMO　euros al mes", 21, "sans", True, INK)
yy = gy + 96
for lab, v in [("2026", 1221), ("2027", 1286)]:
    p.text(bx1 + 22, yy + 24, lab, 21, "serif", True, INK)
    p.rect(bx1 + 310, yy + 6, v * 0.32, 22, fill=OLIVE)
    p.text(bx1 + 328 + v * 0.32, yy + 24, f"{v:,}".replace(",", "."), 20.5, "serif", False, INK)
    yy += 31
p.para(bx1 + 22, gy + bhh - 30, "Cálculo: 1.286 menos 1.221 son 65 euros; 65 entre 1.221 es un 5,3 %. En 14 pagas: 1.286 por 14 son 18.004 euros al año.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
rx = COLX[2]
p.rect(rx, gy + 28, 2 * CW + GUT, bhh, fill="#f0eee5")
p.text(rx + 22, gy + 68, "LA UVA, POR KILO (20 DIC.)", 21, "sans", True, INK)
yy = gy + 96
for lab, v, txt in [("En origen*", 1.50, "1,50 €"), ("Blanca en línea", 2.95, "2,95 €"), ("Aledo", 3.99, "3,99 €"), ("Cajita «reloj»", 28.67, "28,67 €")]:
    p.text(rx + 22, yy + 24, lab, 21, "serif", True, INK)
    p.rect(rx + 430, yy + 6, v * 11, 22, fill=OLIVE)
    p.text(rx + 448 + v * 11, yy + 24, txt, 20.5, "serif", False, INK)
    yy += 31
p.para(rx + 22, gy + bhh - 30, "Cálculo: 1,29 euros entre 0,045 kilos son 28,67 euros el kilo, unas diez veces la blanca. *Precio dicho por un agricultor, no media oficial.", 17.5, "sans", False, GREY, 2 * CW + GUT - 44, 1.3)

ey = 1940
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　6면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면　수준이 섞여 있으니 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEER LOS GRÁFICOS", 24)
e.bridge("위 두 그래프를 보고 정답을 고르세요.")
e.ex("B2", "객관식", "B", "2027년 최저임금은 월 1,286유로",
     "El salario mínimo de 2027 es de... A. 1.221 euros · B. 1.286 euros · C. 18.004 euros al mes", size=17, gap=1)
e.ex("B2", "객관식", "A", "월 65유로 인상, 즉 5.3%",
     "La subida mensual es de... A. 65 euros, un 5,3 % · B. 3,5 % · C. 14 euros", size=17, gap=1)
e.ex("B2", "객관식", "C", "연봉 18,004(1,286×14)",
     "En 14 pagas, el año suma... A. 1.286 euros · B. 15.000 euros · C. 18.004 euros", size=17, gap=1)
e.ex("B2", "객관식", "B", "시계 상자는 킬로그램당 28.67유로로 환산돼요",
     "La cajita «reloj» sale a... A. 1,29 euros el kilo · B. 28,67 euros el kilo · C. 3,99 euros el kilo", size=17, gap=1)
e.ex("B2", "객관식", "C", "Aledo는 킬로그램당 3.99유로(12월 20일 가격)",
     "La Aledo rondaba los... A. 1,50 euros · B. 2,95 euros · C. 3,99 euros el kilo", size=17, gap=1)
e.ex("B2", "객관식", "B", "산지 가격은 농민 개인의 말이지 공식 평균가가 아니에요",
     "El precio de 1,50 euros es... A. la media oficial · B. lo dicho por un agricultor · C. el precio de la cajita", size=17, gap=1)
e.head("B　COMPRENSIÓN", 24)
e.ex("B2", "객관식", "B", "연금 +3.5%",
     "Las pensiones contributivas suben un... A. 5,3 % · B. 3,5 % · C. 4,0 %", size=17, gap=1)
e.ex("B2", "객관식", "A", "일반 은퇴 연령 67세",
     "La edad ordinaria de jubilación en 2027 es de... A. 67 años · B. 65 años · C. 66 años y 10 meses", size=17, gap=1)
e.ex("B2", "객관식", "C", "연금 법령은 의회 비준을 기다려요",
     "El decreto-ley de pensiones aún espera... A. el BOE · B. el IPC · C. la convalidación del Congreso", size=17, gap=1)
e.ex("B2", "객관식", "B", "청년 교통 정기권 10유로",
     "El abono joven de Cercanías cuesta... A. 20 euros · B. 10 euros · C. 13,60 euros", size=17, gap=1)
e.head("C　EL IPC EN CIFRAS", 24)
e.ex("B2", "객관식", "B", "11월 IPC 확정치는 전년 대비 4.0%",
     "El IPC final de noviembre fue un... A. 2,6 % anual · B. 4,0 % anual · C. 4,1 % anual", size=17, gap=1)
e.ex("B2", "객관식", "A", "근원 인플레이션 2.6%",
     "La inflación subyacente de noviembre fue del... A. 2,6 % · B. 4,0 % · C. -0,6 %", size=17, gap=1)
e.ex("B2", "객관식", "C", "12월 속보치는 12월 30일 9:00 발표",
     "El IPC adelantado de diciembre sale el... A. 14 de enero · B. 1 de enero · C. 30 de diciembre a las 9:00", size=17, gap=1)
e.ex("B2", "객관식", "B", "속보치와 확정치의 0.1%포인트 차이는 정상이에요",
     "Adelantado y definitivo pueden diferir en... A. diez puntos · B. una décima · C. nada nunca", size=17, gap=1)
e.head("D　PALABRAS CLAVE", 24)
e.bridge("상자 속 단어로 채우세요: salario · pensión · jubilación · convalidación")
e.ex("B2", "문장 완성", "salario", "salario mínimo = 최저임금",
     "El ___ mínimo pasa a 1.286 euros.", instr="빈칸 채우기", size=17, gap=1)
e.ex("B2", "문장 완성", "pensión", "pensión = 연금",
     "La ___ sube un 3,5 % en 2027.", instr="빈칸 채우기", size=17, gap=1)
e.ex("B2", "문장 완성", "jubilación", "jubilación = 은퇴",
     "La edad de ___ llega a 67 años.", instr="빈칸 채우기", size=17, gap=1)
e.ex("B2", "문장 완성", "convalidación", "convalidación = 비준",
     "El decreto espera la ___ del Congreso.", instr="빈칸 채우기", size=17, gap=1)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-afondo.svg")
print("P6 saved, exercises so far:", len(REG))
