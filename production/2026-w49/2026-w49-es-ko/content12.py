# -*- coding: utf-8 -*-
# W49 ES core (VOL.6) — fresh text, week 30 Nov – 6 Dec 2026. Structure/counts mirror W48.
# Fill round (2026-12-23): 29-N result filled from official counts — seats from
# the escrutinio general (4-7 Dec, with CERA vote; JEC Acuerdo 567/2026),
# votes/participation from Interior provisional count 99.99% (30 Nov 03:12).
# See WEEKLY-KIT.md §6.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PORTADA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 6　SEXTA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "매주 한 번　스페인 사람들이 읽는 스페인어", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DEL 30 DE NOVIEMBRE AL 6 DE DICIEMBRE DE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "스페인어 주간지　VOL.6　EL 29-N　LA CONSTITUCIÓN　LA LIGA", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "본문은 스페인어　해설은 한국어 — 한국어 독자를 위한 판", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "¡ESPAÑA YA VOTÓ!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "El 29-N: qué se votó, cómo se cuenta y quién ganó.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "총선 투표 주　29일 일요일에 이미 투표", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "선거 결과　PP 132석　1면과 6면 참조", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "LA NOTICIA　머리기사", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "España votó el 29-N", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "De la redacción de La Lucerna　Nivel de lectura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("El domingo 29 de noviembre, España votó en elecciones generales anticipadas, de 9:00 a 20:00 en la Península — en Canarias, los colegios cerraron a las 19:00. Era la decimoséptima elección general de la democracia.")
f.para("Estaban llamados a votar 38.728.356 electores: 35.958.711 residen en España y 2.769.645 en el extranjero. Se elegían 350 diputados y los senadores. Las nuevas Cortes se constituyen el 23 de diciembre.")
f.para("¿Por qué se votó antes de tiempo? El Congreso rechazó dos decretos sobre vivienda y llegaron las protestas y una huelga general. Sánchez convocó las elecciones el 5 de octubre.")
f.para("Y ahora, la pregunta: ¿quién ganó? El PP, con 132 escaños. El resultado de la noche del 29 fue provisional; el escrutinio general — el recuento oficial, con el voto exterior — fue del 4 al 7 de diciembre (página 6).")
f.para("Esta semana también manda la Constitución: el domingo 6 es su día y en nueve comunidades y Melilla el lunes 7 también es festivo. Es el puente de diciembre (página 2).")
f.bridge("해설｜las elecciones generales anticipadas 조기 총선 · el escrutinio general 공식 개표 · la mayoría absoluta 절대다수 · el puente 연휴.")
f.box("EL RESULTADO — PP, 132 escaños", [
    ("Resultado oficial: escaños del escrutinio general (4–7 dic., con voto CERA); votos y participación, provisional de Interior (99,99 %). Fuente: JEC / Interior.", "serif", False, INK, 20.5, 1.35),
    ("Ganador en votos: PP (9.203.551) · En escaños: PP, 132 · Participación: 79,52 %", "serif", False, INK, 20.5, 1.35),
    ("¿Mayoría absoluta (176)? Ningún partido solo · ¿Con quién suma? PP + Vox = 184 (con UPN-PP, 186)", "serif", False, INK, 20.5, 1.35),
])
f.box("LA SEMANA EN CIFRAS　숫자로 보기", [
    ("29 — domingo, elecciones de 9:00 a 20:00 (29일 일요일 투표)", "serif", False, INK, 20.5, 1.35),
    ("38.728.356 — electores llamados a votar en el 29-N (유권자 약 3,873만 명)", "serif", False, INK, 20.5, 1.35),
    ("350 — diputados; mayoría absoluta: 176 (350석, 절대다수 176석)", "serif", False, INK, 20.5, 1.35),
])
f.head("AHORA TÚ　바로 연습", 25)
f.ex("A2", "빈칸 채우기", "29", "총선은 11월 29일 일요일",
     "España votó en elecciones generales el domingo ___ de noviembre.", size=20.5)
f.ex("A2", "빈칸 채우기", "20:00", "투표소는 20시에 닫음(반도 시간)",
     "Los colegios electorales cerraron a las ___.", size=20.5)
f.ex("A2", "빈칸 채우기", "7", "공식 개표는 12월 4–7일",
     "El escrutinio general es del 4 al ___ de diciembre.", size=20.5)
f.ex("A2", "빈칸 채우기", "23", "새 의회는 12월 23일 개원",
     "Las nuevas Cortes se constituyen el ___ de diciembre.", size=20.5)
f.ex("B1", "빈칸 채우기", "350", "하원은 350석",
     "El Congreso tiene ___ diputados.", size=20.5)
f.ex("B1", "빈칸 채우기", "176", "절대다수는 176석",
     "La mayoría absoluta son ___ escaños.", size=20.5)
f.end_report()

# ---- claves de la semana (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 720, fill=BOX)
p.text(gx + 22, gy + 40, "CINCO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "CLAVES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "다섯 핵심　Para entender la semana", 19, "sans", False, GREY)
gt = [
    ("El voto del domingo 29", 250),
    ("El escrutinio, 4–7 de diciembre", 226),
    ("La Constitución, domingo 6", 196),
    ("El puente de diciembre", 158),
    ("La Liga, jornada 15", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "Cinco claves, con números", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "oficiales: el resultado está", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 68, "en esta edición.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 102, "다섯 핵심, 공식 숫자: 결과는 이번 호에.", 19, "sans", False, GREY)

# ---- sommaire (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "EN ESTA EDICIÓN　이번 호 차례", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "La semana, día a día", "A2"),
    ("Pág. 3", "El Teatro Real, el mejor", "A2→B1"),
    ("Pág. 4", "La Liga, jornada 15", "B1"),
    ("Pág. 5", "TikTok: #gta6 y un hombro", "B1"),
    ("Pág. 6", "Leer el resultado", "B2"),
    ("Pág. 7", "Tres niveles, tres herramientas", "A2→B2"),
    ("Pág. 8", "Ejercicios y respuestas", "todos"),
]
yy = sy + 84
for pg, t, lv in som:
    # F-08 fix (2026-11-23): P7 title is the full band subtitle (282 px at
    # 20 pt), wider than the ~243 px before the level badge — render wide
    # rows smaller so they cannot touch the badge; other rows stay 20 pt.
    # F-02 fix (2026-12-23, proof-es-ko): 17 pt (240 px) still left zero
    # gap before the A2→B2 badge (ink touching); 15.5 pt (~219 px, as
    # verified in es-nl/es-ja) leaves ~25 px clear.
    tsize = 15.5 if text_w(t, "serif", False, 20) > 243 else 20
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, tsize, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- word of the week (col 3) ----
my = 1652
p.text(gx, my + 24, "LA PALABRA DE LA SEMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« el puente »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "los días de fiesta seguidos: del sábado 5 al martes 8 de diciembre.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "«연휴»: 12월 5–8일 이어지는 휴일.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
p.rect(ix, iy, iw, 320, fill=BOX)
illus_voto(p, ix + 240, iy + 30, s=1.7)
caption(p, ix, iy + 320, iw,
        "La urna y el sobre: España ya votó el 29 de noviembre. El resultado provisional llegó esa misma noche y el escrutinio general fue del 4 al 7 de diciembre. En la página 6, cómo se cuentan los votos. (Ilustración de la redacción, no una fotografía)",
        "Ilustración: La Lucerna")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-otono")
f2.head("UNA SEMANA, TRES CITAS", 23)
f2.para("El lunes, el Cyber Monday en las tiendas; el domingo, la Constitución y el Athletic–Real Madrid en San Mamés; y entre medias, el escrutinio general, del 4 al 7 de diciembre.", 22.5)
f2.para("Nuestro consejo para esta semana: lee el resultado con su fecha. Un número sin fecha no dice casi nada. En la página 6 te enseñamos a leerlo.", 22.5)
f2.end_report()
# col 3 BREVES
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "BREVES　단신", 24, "sans", True, OLIVE)
brefs = [
    ("LA COPA", "Sorteo el lunes 23: la segunda ronda es del 1 al 3 de diciembre. (Página 4)"),
    ("EL TEATRO REAL", "Otra vez el mejor teatro de ópera del mundo, en Viena. (Página 3)"),
    ("EL CYBER MONDAY", "El lunes 30, ofertas en internet para cerrar el Black Friday. (Página 2)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÁMPAGO　번개 퀴즈", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "1면을 읽고 정답 고르기　정답은 8면", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "객관식", "C", "총선은 11월 29일",
      "Las elecciones generales fueron el... A. 23 de noviembre · B. 27 de noviembre · C. 29 de noviembre", size=21)
qf.ex("A2", "객관식", "B", "공식 개표는 12월 4–7일",
      "El escrutinio general es del... A. 29 al 30 · B. 4 al 7 de diciembre · C. 23 de diciembre", size=21)
qf.ex("A2", "객관식", "A", "헌법의 날은 12월 6일 일요일",
      "El Día de la Constitución es el... A. domingo 6 · B. lunes 7 · C. martes 8", size=21)
qf.ex("A2", "객관식", "B", "새 의회는 12월 23일 개원",
      "Las nuevas Cortes se constituyen el... A. 7 de diciembre · B. 23 de diciembre · C. 29 de noviembre", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-portada.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA　생활", "La Lucerna", "NIVEL A2　La semana, día a día　이번 주를 하루하루")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("La semana, día a día: del lunes 30 al domingo 6", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2")
f.para("El lunes 30 de noviembre es el Cyber Monday: el lunes de las ofertas en internet, para cerrar la semana del Black Friday. Y el martes 1 de diciembre empieza la segunda ronda de la Copa del Rey.")
f.para("El miércoles 2, la Liga juega dos partidos aplazados: Real Sociedad–Real Madrid y Barcelona–Atlético. Y el viernes 4 empieza la jornada 15 de Liga — y también el escrutinio general, el recuento oficial de las elecciones (página 6).")
f.para("El domingo 6 es el Día de la Constitución: en 1978, los españoles votaron la Constitución que todavía nos rige. En nueve comunidades autónomas y Melilla, el lunes 7 también es festivo: del sábado 5 al martes 8, cuatro días de puente.")
f.para("Y las calles ya brillan: en Madrid, las luces de Navidad se encendieron el sábado 21 de noviembre, con 500 drones sobre Cibeles, y se apagan el 6 de enero, el día de Reyes. Los mercados de Navidad ya están abiertos.")
f.box("EL CALENDARIO　이번 주 달력", [
    ("Lunes 30 — Cyber Monday: ofertas en internet; empieza la semana (월요일: 사이버 먼데이)", "serif", False, INK, 21, 1.36),
    ("Martes 1 — empieza la segunda ronda de la Copa del Rey (화요일: 코파 델 레이 2라운드 시작)", "serif", False, INK, 21, 1.36),
    ("Miércoles 2 — dos partidos de Liga: Real Sociedad–Real Madrid y Barcelona–Atlético (수요일: 리그 연기 경기 두 경기)", "serif", False, INK, 21, 1.36),
    ("Jueves 3 — sigue la Copa del Rey, segunda ronda (목요일: 코파 델 레이 계속)", "serif", False, INK, 21, 1.36),
    ("Viernes 4 — jornada 15 de Liga; empieza el escrutinio general (금요일: 15라운드 + 공식 개표 시작)", "serif", False, INK, 21, 1.36),
    ("Sábado 5 — jornada 15: Barça–Celta a las 21:00 (토요일: 15라운드, 바르사 야간 경기)", "serif", False, INK, 21, 1.36),
    ("Domingo 6 — Día de la Constitución; Athletic–Real Madrid, 16:15 (일요일: 헌법의 날; 아틀레틱 대 레알 마드리드)", "serif", False, INK, 21, 1.36),
])
f.head("HABLAR DEL PUENTE", 25)
f.para("«Hacer puente» es unir un festivo con el fin de semana: «Del sábado 5 al martes 8 hago puente». El lunes 7 es festivo en nueve comunidades y Melilla; en el resto, hay que pedir el día. Y el martes 8, la Inmaculada, es festivo en toda España.", 23)
f.gloss("el puente 연휴 · el festivo 공휴일 · pedir el día 하루 휴가 내기 · la Inmaculada 원죄 없이 잉태되신 성모 대축일.")
f.end_report()

# col 3: facts + ¿Y tú? (sequential, measured)
ix = COLX[3]
facts = ["Las luces de Madrid se encendieron el 21 de noviembre: más de 14 millones de bombillas LED.",
         "El Gordo se sortea el martes 22 de diciembre: 2.870 millones de euros en premios.",
         "El Cyber Monday es el lunes 30: compara precios antes de pagar."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "¿SABÍAS QUE…?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿En tu país hay un puente en diciembre? ¿Qué harías con cuatro días libres: viajar o quedarte en casa? Escribe dos frases en español y envíalas a la redacción: las mejores salen en la página 7, «Cartas de los lectores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("여러분 나라에도 12월에 연휴가 있나요? 나흘 휴일에 무엇을 하나요: 여행인가요, 집에 있나요? 스페인어로 두 문장을 써서 편집부에 보내세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　여러분은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "여러분 나라에도 12월에 연휴가 있나요? 나흘 휴일에 무엇을 하나요: 여행인가요, 집에 있나요? 스페인어로 두 문장을 써서 편집부에 보내세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- Decir la hora wide box ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "LOS DÍAS DE LA SEMANA　날짜 말하기", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "lunes 30 – domingo 6 de diciembre　11월 30일 월요일부터 12월 6일 일요일까지", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for d, t in [
    ("lunes 30", "el lunes 30 — Cyber Monday"),
    ("martes 1", "el martes 1 — empieza la Copa del Rey"),
    ("miércoles 2", "el miércoles 2 — dos partidos de Liga"),
    ("jueves 3", "el jueves 3 — sigue la Copa"),
]:
    p.text(lx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(lx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
ly = dy + 58
rx = MX + 910
for d, t in [
    ("viernes 4", "el viernes 4 — jornada 15 y escrutinio general"),
    ("sábado 5", "el sábado 5 — Barça–Celta, 21:00"),
    ("domingo 6", "el domingo 6 — Constitución y Athletic–Real Madrid"),
]:
    p.text(rx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(rx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
p.para(lx, dy + 226, "Ojo: para el futuro, «voy a votar» es un plan y «votaré» es el futuro simple — y el partido se juega «a las 21:00», con la preposición a.", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　2면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면　등급이 섞여 있으니 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　LAS FECHAS", 25)
e.bridge("알맞은 날짜 표현으로 문장을 완성하세요.")
e.ex("A2", "빈칸 채우기", "30", "사이버 먼데이는 11월 30일 월요일",
     "El Cyber Monday es el lunes ___ de noviembre.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "빈칸 채우기", "1", "코파 델 레이 2라운드는 12월 1일 시작",
     "La segunda ronda de la Copa empieza el ___ de diciembre.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "빈칸 채우기", "6", "헌법의 날은 12월 6일 일요일",
     "El Día de la Constitución es el ___ de diciembre.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "빈칸 채우기", "4", "공식 개표는 12월 4일 시작",
     "El escrutinio general empieza el ___ de diciembre.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "빈칸 채우기", "diciembre", "달 이름은 소문자로",
     "El lunes 30 de noviembre y el domingo 6 de ___: una semana, dos meses.", instr="빈칸 채우기", size=20, gap=8)
e.head("B　EL FUTURO", 25)
e.bridge("ir a + 동사원형이나 미래시제로 문장을 완성하세요.")
e.ex("A2", "빈칸 채우기", "voy a hacer", "ir a + hacer (나의 계획)",
     "Del sábado 5 al martes 8, yo ___ puente.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "빈칸 채우기", "jugará", "미래시제 jugar → jugará",
     "El Athletic ___ contra el Real Madrid el domingo 6. (jugar)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "빈칸 채우기", "empezará", "미래시제 empezar → empezará",
     "La jornada 15 ___ el viernes 4. (empezar)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "빈칸 채우기", "encenderemos", "미래시제 encender → encenderemos",
     "El domingo 6, nosotros ___ la segunda vela. (encender)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "빈칸 채우기", "comprarás", "미래시제 comprar → comprarás",
     "El lunes 30, tú ___ por internet. (comprar)", instr="빈칸 채우기", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("2면 기사를 읽고 정답을 고르세요.")
e.ex("A2", "객관식", "B", "사이버 먼데이는 11월 30일 월요일",
     "El Cyber Monday es... A. el viernes 27 · B. el lunes 30 · C. el domingo 6", size=20, gap=8)
e.ex("A2", "객관식", "A", "성모 대축일 12월 8일은 전국 공휴일",
     "La Inmaculada es festivo en... A. toda España · B. solo Madrid · C. solo Andalucía", size=20, gap=8)
e.ex("A2", "객관식", "C", "연휴는 12월 5–8일, 나흘",
     "El puente de diciembre dura... A. dos días · B. tres días · C. cuatro días", size=20, gap=8)
e.ex("B1", "객관식", "B", "마드리드 조명은 11월 21일 점등",
     "Las luces de Madrid se encendieron el... A. 6 de diciembre · B. 21 de noviembre · C. 30 de noviembre", size=20, gap=8)
e.head("D　LAS PALABRAS", 25)
e.match_set("A2", "단어 짝짓기",
            ["el puente", "el festivo", "la Inmaculada", "el sorteo"],
            ["un día de fiesta en el calendario",
             "la fiesta del 8 de diciembre",
             "días libres seguidos, del sábado al martes",
             "el acto que decide los emparejamientos"],
            ["c", "a", "b", "d"],
            ["puente=연휴 c", "festivo=공휴일 a", "Inmaculada=성모 대축일 b", "sorteo=추첨 d"],
            instr="단어와 뜻 짝짓기")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
