# -*- coding: utf-8 -*-
# W51 ES core (VOL.8) — P3 cine/Goya/Forqué/Granada + P4 LaLiga J16/J17 + Copa + Champions.
# Forqué winners filled 2026-12-20. Goya/J16/Champions filled 2026-12-15.
# W50 promises honoured: year-end cinema (P3), Champions continues (P4), J16 (P4).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　문화", "La Lucerna", "A2 → B1　El cine cierra el año　연말 영화")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("El cine cierra el año: Goya, Forqué y dos estrenos", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("El martes 15 de diciembre, a las 11:00, la Academia de Cine anunció las nominaciones a la 41.ª edición de los Goya. La lectura corre a cargo de Irene Escolar y Ricardo Gómez y se retransmite por el canal de YouTube de la Academia. Compiten 232 largometrajes españoles.")
f.para("Las favoritas que repite la prensa especializada: «La bola negra», de Javier Calvo y Javier Ambrossi, con 10 nominaciones a los Feroz y candidata española al Óscar; «El ser querido», de Rodrigo Sorogoyen, con Javier Bardem y Victoria Luengo; «Amarga Navidad», de Pedro Almodóvar; «Yo no moriré de amor» y «Tres adioses». La gala será el sábado 6 de febrero de 2027 en el Navarra Arena de Pamplona.")
f.para("Antes, el sábado 19, la 32.ª edición de los Premios José María Forqué abrió la temporada en el Palacio Municipal IFEMA de Madrid, presentada por Gorka Otxoa y Rocío Muñoz. Por mejor largometraje de ficción compitieron «El ser querido», «La bola negra», «Tres adioses» y «Yo no moriré de amor»; por mejor serie, «Celeste T2», «El castillo», «Ravalear» y «Se tiene que morir mucha gente». «La bola negra» ganó el premio principal y César Benítez recibió la Medalla de Oro.")
f.para("Y en las salas, dos estrenos grandes: «Vengadores: Doomsday», el jueves 17 de diciembre, y «Dune: Parte tres», el viernes 18. Desde el 4 de diciembre siguen en cartelera los reestrenos de «Dune» y «Dune: Parte dos». El 25 de diciembre llega «Puedes verlo todo».")
f.gloss("la nominación, 후보 지명 · la gala, 시상식 · el largometraje, 장편 영화 · la cartelera, 상영 영화 안내 · el estreno, 개봉.")
f.head("GRANADA, CAPITAL EN 2031", 24)
f.para("Granada será Capital Europea de la Cultura en 2031. El anuncio llegó el jueves 3 de diciembre, en el Museo Arqueológico Nacional de Madrid: la presidenta del Comité de Expertos, Tanja Mlaker, comunicó la elección. Granada ganó a Cáceres, Las Palmas de Gran Canaria y Oviedo, las otras tres finalistas de un proceso que empezó con nueve ciudades.")
f.para("La ciudad de la Alhambra, del Albaicín y del Sacromonte —y de Lorca— compartirá el título con Victoria, en la isla maltesa de Gozo. Su lema: «Una llave para Europa».")
f.end_report()

# col 3: cine illustration + facts + ¿Y tú? (sequential)
ix = COLX[3]
illus_cine(p, ix + 65, 210, s=1.7)
cy3 = caption(p, ix, 500, CW - 8, "La cámara: el cine español cierra el año con los Goya y los Forqué.",
              "Ilustración de la redacción, no una fotografía")
facts = ["232 largometrajes españoles compiten por los Goya 2027.",
         "«La bola negra» llega a los Forqué con cinco nominaciones.",
         "La gala de los Goya será el sábado 6 de febrero de 2027, en Pamplona.",
         "Nominaciones a los Goya (15 dic.): «La bola negra», 20 — iguala el récord histórico —; «El ser querido», 14; «Amarga Navidad», 9.",
         "Ganadores de los Forqué (19 dic.): «La bola negra», mejor largometraje; «El castillo», mejor serie; Luengo y Bardem, interpretación."]
sy3 = cy3 + 24
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "EL CINE, EN TRES DATOS", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Qué película vas a ver esta semana: «Vengadores: Doomsday» o «Dune: Parte tres»? ¿Cuál es tu favorita para los Goya? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("이번 주에 어떤 영화를 보러 가요? «어벤져스: 둠스데이»인가요, «듄: 파트 3»인가요? 고야상 유력 후보는 어떤 영화라고 생각해요? 두 문장 써서 보내세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　직접 말해 보기", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "이번 주에 어떤 영화를 보러 가요? «어벤져스: 둠스데이»인가요, «듄: 파트 3»인가요? 고야상 유력 후보는 어떤 영화라고 생각해요? 두 문장 써서 보내세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　3면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면　수준이 섞여 있어요. 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("3면 글을 읽고 정답을 고르세요.")
e.ex("A2", "객관식", "B", "고야상 후보는 12월 15일 화요일 11시에 발표",
     "Las nominaciones a los Goya se anuncian el... A. lunes 14 · B. martes 15 · C. sábado 19", size=20, gap=8)
e.ex("A2", "객관식", "C", "스페인 장편 232편이 고야상을 놓고 경쟁",
     "Compiten por los Goya... A. 205 largometrajes · B. 18 largometrajes · C. 232 largometrajes", size=20, gap=8)
e.ex("B1", "객관식", "A", "포르케 시상식은 12월 19일 토요일 IFEMA에서",
     "Los Forqué se celebran el... A. sábado 19 · B. martes 15 · C. viernes 18", size=20, gap=8)
e.ex("B1", "객관식", "B", "«어벤져스: 둠스데이»는 12월 17일 목요일 개봉",
     "«Vengadores: Doomsday» llega el... A. viernes 18 · B. jueves 17 · C. sábado 19", size=20, gap=8)
e.ex("B1", "객관식", "C", "고야 시상식은 2027년 2월 6일 팜플로나에서",
     "La gala de los Goya será el... A. 19 de diciembre · B. 30 de enero · C. 6 de febrero de 2027", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("A2", "단어 짝짓기",
            ["la nominación", "la gala", "el largometraje", "la cartelera"],
            ["una película larga, de ficción",
             "la lista de películas en los cines",
             "la ceremonia de entrega de premios",
             "la propuesta de un nombre para un premio"],
            ["d", "c", "a", "b"],
            ["nominación = 후보 지명 d", "gala = 시상식 c", "largometraje = 장편 영화 a", "cartelera = 상영 영화 안내 b"],
            instr="단어와 뜻 짝짓기")
e.head("C　COMPLETA", 25)
e.bridge("알맞은 숫자나 날짜로 문장을 완성하세요.")
e.ex("A2", "문장 완성", "15", "고야상 후보 발표는 12월 15일",
     "Las nominaciones a los Goya se anuncian el martes ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "232", "장편 232편이 경쟁",
     "Compiten ___ largometrajes españoles.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "19", "포르케 시상식은 12월 19일",
     "Los Forqué se celebran el sábado ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "6", "고야 시상식은 2월 6일",
     "La gala de los Goya será el sábado ___ de febrero de 2027.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "2031", "그라나다는 2031년 유럽 문화 수도",
     "Granada será Capital Europea de la Cultura en ___.", instr="빈칸 채우기", size=20, gap=8)
e.head("D　CONSTRUIR FRASES", 25)
e.bridge("단어를 바르게 배열해 문장을 만드세요.")
e.ex("A2", "문장 만들기", "Las nominaciones se anuncian el martes 15.", "주어 + 동사 + 시간",
     "las nominaciones / se anuncian / el martes 15 → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 만들기", "«Dune: Parte tres» llega el viernes 18.", "주어 + 동사 + 시간",
     "«Dune: Parte tres» / llega / el viernes 18 → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 만들기", "Granada será Capital Europea de la Cultura en 2031.", "주어 + 동사 + 보어 + 시간",
     "Granada / será / Capital Europea de la Cultura / en 2031 → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "Todos preguntan cuándo es la gala de los Goya.", "간접 의문문에는 «?»를 쓰지 않아요.",
     "«¿Cuándo es la gala de los Goya?» (todos preguntan) → ___", instr="바꿔 쓰기", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　스포츠", "La Lucerna", "NIVEL B1　La jornada 16, la Copa y la Champions　16라운드, 코파 델 레이, 챔피언스리그")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La Liga cierra el año y la Copa visita los campos modestos", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("La jornada 16 se jugó del viernes 11 al lunes 14 de diciembre y se cerró el lunes 14, a las 21:00, con el Espanyol–Celta (1-1). Seis empates en diez partidos; las goleadas, el Málaga 0-6 Barcelona y el Real Madrid 5-0 Osasuna. Todos los resultados, en el cuadro de la derecha.")
f.para("La jornada 17, la última antes del parón de Navidad, se juega el fin de semana del 19 y el 20 de diciembre. El sábado 19, a las 21:00, el Barcelona recibe a la Real Sociedad en el Camp Nou. El domingo 20, a las 16:15, el Celta recibe al Atlético; y a las 21:00, el Deportivo recibe al Real Madrid en Riazor. También el sábado: Valencia–Espanyol, Sevilla–Racing y Osasuna–Villarreal. El domingo: Rayo–Málaga, Alavés–Elche y Getafe–Levante. El Athletic–Betis, el lunes 21, queda fuera de la semana.")
f.para("Y entre medias, la Copa del Rey: los dieciseisavos se juegan a partido único, en el campo del equipo modesto, del martes 15 al jueves 17. Entran los cuatro equipos de la Supercopa: el Barcelona visita al Real Zaragoza el martes 15, a las 21:00; la Real Sociedad visita al Reus el miércoles 16, a las 19:00; el Atlético visita al Arosa el miércoles 16, a las 21:00; y el Real Madrid visita al Real Ávila el jueves 17, a las 21:00. También: Zamora–Betis y Cartagena–Sevilla (martes 15), Sant Andreu–Valencia (miércoles 16) y Granada–Athletic (jueves 17).")
f.para("Antes, la Champions: la jornada 6 se jugó el martes 8 y el miércoles 9, con cinco equipos españoles en dos noches. El martes, el Villarreal recibió al Sabah a las 18:45 y el Barcelona al Manchester City a las 21:00, en el Camp Nou. El miércoles, el Betis recibió al Como a las 18:45, y a las 21:00, el Arsenal–Real Madrid y el PSV–Atlético. Los resultados, en el cuadro de la derecha. El Real Madrid ganó 2-4 en Londres y sigue con pleno de victorias: 18 puntos. El Barcelona, que ganó 2-1 al City, suma 15 puntos. La jornada 7 no llega hasta el 19 y el 20 de enero de 2027.")
f.gloss("el parón, 리그 휴식기 · a partido único, 단판 승부 · el modesto, 하위 리그 팀 · el pleno de victorias, 전승 · la fase liga, 리그 단계.")
f.end_report()

# col 3: J16 box + Champions box + ¿Y tú? (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 290, fill=BOX)
p.text(bx + 22, 240, "LA JORNADA 16: RESULTADOS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Elche 0-0 Sevilla · Levante 3-3 Alavés · Villarreal 2-0 Rayo · Málaga 0-6 Barça · Betis 1-1 Racing · Atlético 2-2 Valencia · Deportivo 1-1 Athletic · R. Sociedad 2-0 Getafe · R. Madrid 5-0 Osasuna · Espanyol 1-1 Celta.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.rect(bx, 516, CW, 260, fill=BOX)
p.text(bx + 22, 556, "LA CHAMPIONS: JORNADA 6", 23, "sans", True, OLIVE)
p.para(bx + 22, 598, "Villarreal 4-2 Sabah · Barça 2-1 Manchester City · Betis 0-0 Como · Arsenal 2-4 Real Madrid · PSV 1-1 Atlético. El Madrid, pleno de victorias: 18 puntos.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 802
etvous = "¿Y tú? ¿Ves la Copa en el campo del modesto o en la tele? ¿Quién gana la jornada 17? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("코파 델 레이는 하위 리그 팀 홈구장에서 봐요, 아니면 집에서 TV로 봐요? 17라운드는 누가 이길까요? 스페인어로 두 문장 써서 보내세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　직접 말해 보기", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "코파 델 레이는 하위 리그 팀 홈구장에서 봐요, 아니면 집에서 TV로 봐요? 17라운드는 누가 이길까요? 스페인어로 두 문장 써서 보내세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1140
p.text(MX, ty, "LA COPA　DIECISEISAVOS　코파 델 레이 16강(일정)", 26, "sans", True, OLIVE)
rows = [
    ("MAR 15 · 21:00", "Real Zaragoza – Barcelona (el Barça visita Zaragoza)"),
    ("MAR 15", "Zamora – Betis"),
    ("MAR 15", "Cartagena – Sevilla"),
    ("MIÉ 16 · 19:00", "Reus – Real Sociedad (la Real visita Reus)"),
    ("MIÉ 16 · 21:00", "Arosa – Atlético (el Atlético visita Arosa)"),
    ("MIÉ 16", "Sant Andreu – Valencia"),
    ("JUE 17 · 21:00", "Real Ávila – Real Madrid (el Madrid visita Ávila)"),
    ("JUE 17", "Granada – Athletic"),
]
yy = ty + 16
for i, (d, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Horarios en hora peninsular; los partidos sin hora se juegan el día indicado. Los cuatro equipos de la Supercopa entran en esta ronda: Real Madrid, Barcelona, Atlético y Real Sociedad. Jornada 16: seis empates; Málaga 0-6 Barça y Real Madrid 5-0 Osasuna. Champions, jornada 6: Arsenal 2-4 Real Madrid y Barça 2-1 City."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1720
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　4면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면　수준이 섞여 있어요. 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("4면 글을 읽고 정답을 고르세요.")
e.ex("B1", "객관식", "B", "16라운드는 12월 11–14일",
     "La jornada 16 se juega del... A. 8 al 9 de diciembre · B. 11 al 14 de diciembre · C. 15 al 17 de diciembre", size=20, gap=8)
e.ex("B1", "객관식", "A", "바르사–레알 소시에다드 토요일 21:00",
     "El Barcelona–Real Sociedad es el sábado a las... A. 21:00 · B. 18:30 · C. 16:15", size=20, gap=8)
e.ex("B1", "객관식", "C", "데포르티보–레알 마드리드 일요일 21:00, 리아소르에서",
     "El Deportivo–Real Madrid es el domingo a las... A. 14:00 · B. 16:15 · C. 21:00", size=20, gap=8)
e.ex("B1", "객관식", "B", "코파 델 레이 16강은 12월 15–17일",
     "Los dieciseisavos de Copa son del... A. 11 al 14 · B. 15 al 17 · C. 19 al 20 de diciembre", size=20, gap=8)
e.ex("B1", "객관식", "A", "챔피언스리그 6라운드는 12월 8–9일",
     "La jornada 6 de la Champions es el... A. 8 y 9 · B. 15 y 16 · C. 19 y 20", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "단어 짝짓기",
            ["la jornada", "la fase liga", "la eliminatoria", "el pleno"],
            ["una ronda a partido único: gana o se va a casa",
             "una fecha del campeonato, con diez partidos",
             "ganar todos los partidos jugados",
             "la primera parte de la Champions, con una tabla única"],
            ["b", "d", "a", "c"],
            ["jornada = 라운드 b", "fase liga = 리그 단계 d", "eliminatoria = 토너먼트 경기 a", "pleno = 전승 c"],
            instr="단어와 뜻 짝짓기")
e.head("C　COMPARATIVOS", 25)
e.bridge("괄호 안 단어의 비교급이나 -ísimo 형태로 빈칸을 채우세요.")
e.ex("B1", "문장 완성", "más importante", "más + importante(친선 경기보다 더 중요하다)",
     "El Barça–City es ___ que un amistoso. (importante)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "muchísimos", "muchísimos aficionados(팬이 아주 많아요)",
     "El Camp Nou espera a ___ aficionados. (muchos)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "peor", "«malo»의 비교급은 «peor»",
     "Perder en el Camp Nou sería la ___ (malo) noticia de la semana.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "mejor", "«bueno»의 비교급은 «mejor»",
     "Ganar la jornada sería la ___ (bueno) noticia del otoño.", instr="빈칸 채우기", size=20, gap=8)
e.head("D　EL PRETÉRITO PERFECTO", 25)
e.bridge("문장을 현재완료(pretérito perfecto: he/has/ha + -ado/-ido)로 바꾸세요.")
e.ex("B1", "문장 바꾸기", "El Barcelona ha sumado 15 puntos en la Champions.", "sumar → ha sumado",
     "El Barcelona suma 15 puntos en la Champions. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "El Madrid ha ganado cinco partidos.", "ganar → ha ganado",
     "El Madrid gana cinco partidos. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "La jornada 16 ha empezado el 11 de diciembre.", "empezar → ha empezado",
     "La jornada 16 empieza el 11 de diciembre. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "El sorteo ha enfrentado al Zaragoza con el Barcelona.", "enfrentar → ha enfrentado",
     "El sorteo enfrenta al Zaragoza con el Barcelona. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "El Real Madrid ha terminado primero la jornada 5.", "terminar → ha terminado",
     "El Real Madrid termina primero la jornada 5. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
