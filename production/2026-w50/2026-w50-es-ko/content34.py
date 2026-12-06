# -*- coding: utf-8 -*-
# W50 ES x ko fanout (VOL.7) — P3 Adviento/RAE/cartelera + El Gordo / P4 LaLiga J16 + Champions J6 + Copa R2.
# TO-FILL: J16 and Copa R2 results do not exist at build time (30 Nov). Fixtures
# only; results boxes are marked placeholders (see WEEKLY-KIT.md §6).
# Unverified items NOT stated: Copa draw date; Doomsday exact day; FundéuRAE date.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　문화", "La Lucerna", "A2 → B1　El Adviento, la RAE y El Gordo　대림 시기, 왕립학술원과 성탄 복권")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("La tercera vela y el belén: el Adviento, semana a semana", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("El Adviento empezó el domingo 29 de noviembre. La segunda vela se encendió el domingo 6 de diciembre. La tercera vela se enciende el domingo 13 de diciembre.")
f.para("Cada domingo, una vela más en la corona. Y el 8 de diciembre, día de la Inmaculada, es la fecha tradicional para poner el belén en casa. El Belén del Palacio Real abre del 4 de diciembre al 10 de enero, y el Belén de la Comunidad de Madrid, en la Real Casa de Correos de Sol, del 26 de noviembre al 6 de enero: más de 500 figuras en casi 130 metros cuadrados.")
f.para("Y esta semana vota la casa de las palabras: el martes 1 de diciembre, Santiago Muñoz Machado anunció que no se presenta a la reelección como director de la Real Academia Española. El jueves 3, la Academia votó en secreto para elegir a su sucesor, pero ningún candidato logró la mayoría absoluta. La decisión queda para el jueves 10, en una segunda votación entre Inés Fernández-Ordóñez y Juan Luis Cebrián.")
f.para("El nuevo Diccionario de la lengua española, la 24.ª edición, se presentó el 30 de octubre: 99.990 artículos y cerca de 209.000 acepciones. Entre las palabras nuevas están «turistificación», «basuraleza» e «influencer». Y el domingo 13, el escritor Álex Grijelmo toma posesión de su sillón en la Academia.")
f.para("Y en el cine, el puente trae estrenos españoles: el viernes 4 se reestrenan «Dune» y «Dune: Parte Dos» y llegan «Ray Gunn», «Noche de paz 2» y el wéstern «Trinidad», de Laura Alvea y José F. Ortuño. El viernes 11 llegan «En nombre de otro», de Oriol Paulo, y la animación española «Jasmine & Jambo».")
f.gloss("la vela 초 · la corona (대림) 화환 · el belén 구유 · el sillón 학술원 의석 · el estreno 개봉.")
f.head("EL GORDO, EN EL TEATRO REAL", 24)
f.para("El Sorteo Extraordinario de Navidad se celebra el martes 22 de diciembre, a las 9:00, en el Teatro Real. Reparte 2.870 millones de euros, en 205 series. El décimo sigue a 20 euros y El Gordo, 400.000 euros por décimo: 328.000 netos, tras la retención. Este año se estrenan todas las bolas: las 100.000 de los números y las 1.807 de los premios.")
f.end_report()

# col 3: Teatro Real 1853 photo + facts + ¿Y tú? (sequential)
ix = COLX[3]
image(p, "teatro_real1853.jpg", ix, 200, CW, 281)
# fix1 m1: wrap width CW-8 (was CW). PIL wrap measures Newsreader ~6px short
# of the CairoSVG render, so line 1 ("...por Charles") overflowed the column
# by 4.9px; CW-8 re-breaks "Charles" onto line 2. Caption TEXT unchanged
# (core Spanish, frozen); line count 3+2 unchanged so cy3 is unchanged.
# Core-es P3 carries the identical overflow — core files NOT touched here;
# reported to coordinator for the core fix list.
cy3 = caption(p, ix, 481, CW - 8, "El Teatro Real en 1853, fotografiado por Charles Clifford. Hoy, el sorteo de El Gordo se celebra allí cada 22 de diciembre.",
              "Fotografía: Charles Clifford, 1853 — dominio público (Wikimedia Commons)")
facts = ["El Gordo se sortea el martes 22, a las 9:00, en el Teatro Real.",
         "El décimo cuesta 20 euros; El Gordo, 400.000 euros por décimo.",
         "Este año se estrenan todas las bolas: 100.000 números y 1.807 premios."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "EL GORDO, EN TRES DATOS", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Pones el belén en casa? ¿Compras un décimo de El Gordo? ¿Qué palabra nueva del diccionario usarías tú? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("집에서 구유를 차리나요? 성탄 복권을 사나요? 사전의 새 단어 중 어떤 단어를 쓰겠어요? 두 문장을 써서 보내 주세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　여러분은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "집에서 구유를 차리나요? 성탄 복권을 사나요? 사전의 새 단어 중 어떤 단어를 쓰겠어요? 두 문장을 써서 보내 주세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　3면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에　문제는 단계를 넘나들어요, 번호로 정답을 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　¿VERDADERO O FALSO?", 25)
e.bridge("3면 기사를 읽고 옳고 그름을 판단하세요.")
e.ex("A2", "옳고 그름 판단", "Verdadero", "대림 시기 세 번째 초는 12월 13일 일요일에 밝혀요",
     "La tercera vela se enciende el domingo 13. ¿Verdadero o falso?", instr="판단", size=20, gap=8)
e.ex("A2", "옳고 그름 판단", "Falso", "El Gordo는 12월 22일에 추첨해요, 12월 13일이 아니에요",
     "El Gordo se sortea el domingo 13. ¿Verdadero o falso?", instr="판단", size=20, gap=8)
e.ex("A2", "옳고 그름 판단", "Verdadero", "왕립학술원은 12월 3일 목요일에 원장을 뽑아요",
     "La RAE vota a su director el jueves 3. ¿Verdadero o falso?", instr="판단", size=20, gap=8)
e.ex("B1", "옳고 그름 판단", "Falso", "새 사전은 10월 30일에 나왔어요, 12월 3일이 아니에요",
     "El nuevo diccionario se presentó el 3 de diciembre. ¿Verdadero o falso?", instr="판단", size=20, gap=8)
e.ex("A2", "옳고 그름 판단", "Verdadero", "12월 8일은 전통적으로 구유를 차리는 날이에요",
     "El 8 de diciembre, muchas familias ponen el belén. ¿Verdadero o falso?", instr="판단", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("네모 안의 단어로 빈칸을 채우세요.")
e.para("vela · belén · décimo · sillón · estreno", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "문장 완성", "vela", "vela = 초",
     "La tercera ___ se enciende el domingo 13.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "belén", "belén = 구유",
     "El ___ del Palacio Real abre el 4 de diciembre.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "décimo", "décimo = 복권(10분의 1장)",
     "El ___ de El Gordo cuesta 20 euros.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "sillón", "sillón = 학술원 의석",
     "Grijelmo toma posesión de su ___ el domingo 13.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "estreno", "estreno = 개봉",
     "El viernes 11 llega el ___ «En nombre de otro».", instr="빈칸 채우기", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("정답을 고르세요.")
e.ex("A2", "객관식", "B", "El Gordo는 Teatro Real에서 추첨해요",
     "¿Dónde se sortea El Gordo? A. en Sol · B. en el Teatro Real · C. en Cibeles", size=20, gap=8)
e.ex("A2", "객관식", "B", "새 사전에는 99,990개의 표제어가 있어요",
     "El nuevo diccionario tiene... A. 209.000 artículos · B. 99.990 artículos · C. 2.870 artículos", size=20, gap=8)
e.ex("B1", "객관식", "B", "12월 10일 결선 투표에서 새 원장이 결정된다",
     "El jueves 10, la dirección se decide entre... A. Muñoz Machado y Cebrián · B. Fernández-Ordóñez y Cebrián · C. Grijelmo y Fernández-Ordóñez", size=20, gap=8)
e.ex("B1", "객관식", "B", "《Trinidad》는 12월 4일 금요일에 개봉해요",
     "«Trinidad» llega el... A. viernes 11 · B. viernes 4 · C. martes 22", size=20, gap=8)
e.head("D　CONSTRUIR FRASES", 25)
e.bridge("단어를 모아 올바른 문장을 만드세요.")
e.ex("A2", "문장 만들기", "La tercera vela se enciende el domingo 13.", "주어 + 동사 + 시간",
     "la tercera vela / se enciende / el domingo 13 → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 만들기", "El Gordo se sortea el martes 22.", "주어 + 동사 + 시간",
     "El Gordo / se sortea / el martes 22 → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 만들기", "La RAE vota a su director el jueves 3.", "주어 + 동사 + 목적어 + 시간",
     "la RAE / vota / a su director / el jueves 3 → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "Todos preguntan cuándo se enciende la vela.", "간접의문문에는 물음표를 쓰지 않아요",
     "«¿Cuándo se enciende la vela?» (todos preguntan) → ___", instr="바꿔 쓰기", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　스포츠", "La Lucerna", "NIVEL B1　La jornada 16 y la Champions　제16라운드와 챔피언스리그")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La jornada 16: el Barça visita Málaga y el Madrid recibe a Osasuna", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("La jornada 16 se juega del viernes 11 al lunes 14 de diciembre. El sábado 12, el Barça visita al Málaga a las 18:30. Y el domingo 13, a las 21:00, el Real Madrid recibe a Osasuna en el Bernabéu.")
f.para("El domingo también juegan el Atlético–Valencia, a las 14:00, y el Deportivo–Athletic, a las 16:15, en Riazor. La jornada se cierra el lunes 14 con el Espanyol–Celta, fuera de esta semana.")
f.para("Antes, la Champions: la jornada 6 se juega el martes 8 y el miércoles 9, con cinco equipos españoles en dos noches. El martes, el Villarreal recibe al Sabah a las 18:45 y el Barcelona al Manchester City a las 21:00, en el Camp Nou. El miércoles, el Betis recibe al Como a las 18:45, y a las 21:00, el Arsenal–Real Madrid y el PSV–Atlético.")
f.para("Tras la jornada 5, el Real Madrid es el único equipo con pleno de victorias: 15 puntos, primero. El Barcelona va cuarto, con 12 puntos. Después de esta jornada solo quedarán dos fechas de la fase liga.")
f.para("Y la Copa del Rey: la segunda ronda se juega el 1, el 2 y el 3 de diciembre, 28 eliminatorias a partido único, en el campo del equipo modesto. Los dieciseisavos son del 15 al 17 de diciembre, ya con los cuatro equipos de la Supercopa: Real Madrid, Barcelona, Atlético y Real Sociedad.")
f.gloss("la jornada 라운드 · la fase liga 리그 단계 · el pleno de victorias 전승 · la eliminatoria 토너먼트 · el modesto 하위 리그 팀.")
f.end_report()

# col 3: J16 box + ¿Y tú? (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "LA JORNADA 16, EN CIFRAS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Diez partidos, cuatro días: del viernes 11 al lunes 14 de diciembre. El sábado, Barça en Málaga, 18:30; el domingo, Real Madrid–Osasuna, 21:00. Los resultados se completan en esta edición: [TO-FILL — JORNADA 16].", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "¿Y tú? El martes a las 21:00, ¿ves el Barça–City en el Camp Nou o en la tele de tu casa? ¿Quién gana la jornada 16? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("화요일 21시, 캄 노우에서 바르사 대 맨시티 경기를 볼 거예요, 아니면 집에서 TV로 볼 거예요? 제16라운드는 누가 이길까요? 스페인어로 두 문장을 써서 보내 주세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　여러분은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "화요일 21시, 캄 노우에서 바르사 대 맨시티 경기를 볼 거예요, 아니면 집에서 TV로 볼 거예요? 제16라운드는 누가 이길까요? 스페인어로 두 문장을 써서 보내 주세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1140
p.text(MX, ty, "LA JORNADA 16　LOS DIEZ PARTIDOS　제16라운드 열 경기(일정, 결과는 아직)", 26, "sans", True, OLIVE)
rows = [
    ("VIE 11 · 21:00", "Elche – Sevilla (abre la jornada 16)"),
    ("SÁB 12 · 14:00", "Levante – Alavés (abre el sábado)"),
    ("SÁB 12 · 16:15", "Villarreal – Rayo (en La Cerámica)"),
    ("SÁB 12 · 18:30", "Málaga – Barcelona (el Barça visita Málaga)"),
    ("SÁB 12 · 21:00", "Betis – Racing (en el Villamarín)"),
    ("DOM 13 · 14:00", "Atlético – Valencia (abre el domingo)"),
    ("DOM 13 · 16:15", "Deportivo – Athletic (en Riazor)"),
    ("DOM 13 · 18:30", "Real Sociedad – Getafe (en Anoeta)"),
    ("DOM 13 · 21:00", "Real Madrid – Osasuna (en el Bernabéu)"),
    ("LUN 14 · 21:00", "Espanyol – Celta (cierra la jornada, fuera de esta semana)"),
]
yy = ty + 16
for i, (d, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Horarios en hora peninsular. Resultados de la jornada 16: [TO-FILL — se completan del 11 al 14 de diciembre, con la fuente oficial de LaLiga]. Segunda ronda de la Copa del Rey (1–3 de diciembre): [TO-FILL — resultados, con la fuente oficial de la RFEF]."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1720
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　4면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에　문제는 단계를 넘나들어요, 번호로 정답을 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("4면 기사를 읽고 정답을 고르세요.")
e.ex("B1", "객관식", "A", "제16라운드는 12월 11–14일",
     "La jornada 16 se juega del... A. 11 al 14 de diciembre · B. 1 al 3 de diciembre · C. 8 al 9 de diciembre", size=20, gap=8)
e.ex("B1", "객관식", "B", "바르사는 토요일 18:30에 말라가 원정 경기를 해요",
     "El Barça visita al Málaga el sábado a las... A. 14:00 · B. 18:30 · C. 21:00", size=20, gap=8)
e.ex("B1", "객관식", "C", "레알 마드리드–오사수나는 일요일 21:00",
     "El Real Madrid–Osasuna es el domingo a las... A. 14:00 · B. 18:30 · C. 21:00", size=20, gap=8)
e.ex("B1", "객관식", "B", "챔피언스리그 제6라운드는 12월 8–9일",
     "La jornada 6 de la Champions es el... A. 11 y 12 · B. 8 y 9 · C. 16 y 17", size=20, gap=8)
e.ex("B1", "객관식", "A", "국왕컵 2라운드는 12월 1–3일이에요",
     "La segunda ronda de la Copa es del... A. 1 al 3 de diciembre · B. 4 al 7 de diciembre · C. 11 al 14 de diciembre", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "단어 짝짓기",
            ["la jornada", "la fase liga", "la eliminatoria", "el pleno"],
            ["una ronda a partido único: gana o se va a casa",
             "una fecha del campeonato, con diez partidos",
             "ganar todos los partidos jugados",
             "la primera parte de la Champions, con una tabla única"],
            ["b", "d", "a", "c"],
            ["jornada=라운드 b", "fase liga=리그 단계 d", "eliminatoria=토너먼트 a", "pleno=전승 c"],
            instr="단어와 뜻 짝짓기")
e.head("C　COMPARATIVOS", 25)
e.bridge("괄호 안 단어의 비교급이나 -ísimo 형태로 빈칸을 채우세요.")
e.ex("B1", "문장 완성", "más importante", "más + importante(친선 경기보다 더 중요해요)",
     "El Barça–City es ___ que un amistoso. (importante)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "muchísimos", "muchísimos aficionados 팬이 아주 많아요",
     "El Camp Nou espera a ___ aficionados. (muchos)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "peor", "malo의 비교급은 peor예요",
     "Perder en el Camp Nou sería la ___ (malo) noticia de la semana.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "mejor", "bueno의 비교급은 mejor예요",
     "Ganar la jornada sería la ___ (bueno) noticia del otoño.", instr="빈칸 채우기", size=20, gap=8)
e.head("D　EL PRETÉRITO PERFECTO", 25)
e.bridge("문장을 현재완료(pretérito perfecto: he/has/ha + -ado/-ido)로 바꾸세요.")
e.ex("B1", "문장 바꾸기", "El Barcelona ha sumado 12 puntos en la Champions.", "sumar → ha sumado",
     "El Barcelona suma 12 puntos en la Champions. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "El Madrid ha ganado cinco partidos.", "ganar → ha ganado",
     "El Madrid gana cinco partidos. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "La segunda ronda de la Copa ha empezado el 1 de diciembre.", "empezar → ha empezado",
     "La segunda ronda de la Copa empieza el 1 de diciembre. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "El sorteo ha enfrentado al Sestao con el Villarreal.", "enfrentar → ha enfrentado",
     "El sorteo enfrenta al Sestao con el Villarreal. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "El Real Madrid ha terminado primero la jornada 5.", "terminar → ha terminado",
     "El Real Madrid termina primero la jornada 5. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
