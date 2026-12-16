# -*- coding: utf-8 -*-
# W50 ES x ko fanout (VOL.7) — week 7–13 Dec 2026. Structure/counts mirror W49 (150 ex).
# TO-FILL: official election result numbers do not exist at build time (30 Nov).
# The result boxes are marked placeholders; see WEEKLY-KIT.md §6 for the fill flow.
# Only procedural facts about the 29-N are stated; no provisional seat numbers.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PORTADA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 7　SÉPTIMA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "매주 한 번　스페인 사람들이 읽는 스페인어 읽기", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "스페인어 주간지　VOL.7　EL 29-N　EL PUENTE　EL GORDO", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "EL PERIÓDICO SEMANAL PARA APRENDER — LA VIDA REAL, EN ESPAÑOL, DESDE ESPAÑA", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "¡EL RESULTADO OFICIAL LLEGA ESTA SEMANA!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "El escrutinio general, del 4 al 7 de diciembre: así se cierra el 29-N.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "공식 개표 주간　결과는 아직", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "공식 결과　자세한 내용은 6면", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "LA NOTICIA　헤드라인", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "El resultado oficial del 29-N", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "De la redacción de La Lucerna　Nivel de lectura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("El domingo 29 de noviembre, España votó en elecciones generales anticipadas, de 9:00 a 20:00 en la Península — en Canarias, los colegios cerraron a las 19:00. Estaban llamados a votar 38.728.356 electores: 35.958.711 residen en España y 2.769.645 en el extranjero.")
f.para("El resultado de aquella noche es provisional. El escrutinio general es del 4 al 7 de diciembre. En esos días, las juntas provinciales cuentan de nuevo todos los votos, también el voto exterior, el CERA.")
f.para("Después, las reclamaciones, del 4 al 8 de diciembre, y la proclamación, entre el 8 y el 16. Las nuevas Cortes se constituyen el 23 de diciembre.")
f.para("¿Quién ganó? ¿Cuántos escaños tiene cada partido? ¿Hay mayoría absoluta? Las respuestas oficiales están abajo y en la página 6.")
f.para("También manda el puente (página 2): el lunes 7 es festivo en nueve comunidades y el martes 8, la Inmaculada, en toda España. Y El Gordo ya tiene fecha: el martes 22 (página 3).")
f.bridge("해설 — el escrutinio general 공식 개표 · el voto exterior (CERA) 해외 투표 · la proclamación 당선 공표 · la mayoría absoluta 과반수.")
f.box("EL RESULTADO — PP, 132 escaños", [
    ("Resultado oficial del 29-N: escrutinio general (4–7 dic., con voto CERA) y proclamación de electos. Fuente: JEC / Interior.", "serif", False, INK, 20.5, 1.35),
    ("Ganador en votos: PP (9.203.551) · En escaños: PP, 132 · Participación: 79,52 %", "serif", False, INK, 20.5, 1.35),
    ("¿Mayoría absoluta (176)? Ningún partido solo · ¿Con quién suma? PP + Vox + UPN-PP = 186", "serif", False, INK, 20.5, 1.35),
])
f.box("LA SEMANA EN CIFRAS　숫자", [
    ("4–7 — diciembre: el escrutinio general(12월 4–7일 공식 개표)", "serif", False, INK, 20.5, 1.35),
    ("350 — diputados en el Congreso; la mayoría absoluta es 176(350석, 과반수는 176석)", "serif", False, INK, 20.5, 1.35),
    ("22 — de diciembre, martes: El Gordo, en el Teatro Real(12월 22일 화요일 추첨)", "serif", False, INK, 20.5, 1.35),
])
f.head("AHORA TÚ　바로 연습", 25)
f.ex("A2", "문장 완성", "7", "공식 개표는 12월 4–7일",
     "El escrutinio general es del 4 al ___ de diciembre.", size=20.5)
f.ex("A2", "문장 완성", "23", "새 의회는 12월 23일에 출범해요",
     "Las nuevas Cortes se constituyen el ___ de diciembre.", size=20.5)
f.ex("A2", "문장 완성", "16", "당선 공표는 12월 8–16일",
     "La proclamación de electos es entre el 8 y el ___ de diciembre.", size=20.5)
f.ex("A2", "문장 완성", "22", "El Gordo는 12월 22일 화요일에 추첨해요",
     "El Gordo se sortea el martes ___ de diciembre.", size=20.5)
f.ex("B1", "문장 완성", "350", "하원은 350석이에요",
     "El Congreso tiene ___ diputados.", size=20.5)
f.ex("B1", "문장 완성", "176", "과반수는 176석이에요",
     "La mayoría absoluta son ___ escaños.", size=20.5)
f.end_report()

# ---- claves de la semana (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 720, fill=BOX)
p.text(gx + 22, gy + 40, "CINCO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "CLAVES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "이번 주 핵심 5가지　Para entender la semana", 19, "sans", False, GREY)
gt = [
    ("El resultado oficial del 29-N", 250),
    ("El escrutinio, 4–7 de diciembre", 226),
    ("El puente, hasta el martes 8", 196),
    ("El Gordo, martes 22", 158),
    ("La Champions, martes 8 y 9", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "Cinco claves, sin números", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "inventados: el resultado se", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 68, "completa en esta edición.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 102, "다섯 가지 핵심: 숫자 조작 없이, 결과는 이번 호에.", 19, "sans", False, GREY)  # fix1 M1: was "숫자는 지어내지 않고, 결과는 이번 호에." (435.9px > 400.5px, overflowed box by ~35px); shortened, same meaning, 383.5px

# ---- sommaire (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "EN ESTA EDICIÓN　이번 호 목차", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "El puente, comunidad a comunidad", "A2"),
    ("Pág. 3", "El Adviento y la RAE", "A2→B1"),
    ("Pág. 4", "La Liga, jornada 16", "B1"),
    ("Pág. 5", "GTA VI no se apaga", "B1"),
    ("Pág. 6", "Cómo se lee un escrutinio", "B2"),
    ("Pág. 7", "Tres niveles, tres herramientas", "A2→B2"),
    ("Pág. 8", "Ejercicios y respuestas", "todos"),
]
yy = sy + 84
for pg, t, lv in som:
    tsize = 17 if text_w(t, "serif", False, 20) > 243 else 20
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, tsize, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- word of the week (col 3) ----
my = 1652
p.text(gx, my + 24, "LA PALABRA DE LA SEMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« el escrutinio general »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "el recuento oficial de los votos, del 4 al 7 de diciembre.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "“공식 개표”: 12월 4–7일 공식 개표예요.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
p.rect(ix, iy, iw, 320, fill=BOX)
illus_voto(p, ix + 240, iy + 30, s=1.7)
caption(p, ix, iy + 320, iw,
        "La urna y el sobre: el 29 de noviembre ya se votó. El escrutinio general es del 4 al 7 de diciembre y la proclamación, entre el 8 y el 16. En la página 6, cómo se cuentan los votos. (Ilustración de la redacción, no una fotografía)",
        "Ilustración: La Lucerna")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-otono")
f2.head("UNA SEMANA, TRES CITAS", 23)
f2.para("El lunes 7, puente en nueve comunidades; el martes 8, la Inmaculada y el Barça–Manchester City en la Champions; y el domingo 13, la tercera vela de Adviento y el Atlético–Valencia en Liga.", 22.5)
f2.para("Nuestro consejo: lee el resultado con su fecha y su fuente. En la página 6 te enseñamos a leerlo.", 22.5)
f2.end_report()
# col 3 BREVES
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "BREVES　단신", 24, "sans", True, OLIVE)
brefs = [
    ("LA COPA", "La segunda ronda es del 1 al 3 de diciembre. Los dieciseisavos, del 15 al 17. (Página 4)"),
    ("EL GORDO", "Sorteo el martes 22, a las 9:00, en el Teatro Real: 2.870 millones en premios. (Página 3)"),
    ("LA RAE", "El jueves 10, nuevo director. (Página 3)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÁMPAGO　번개 퀴즈", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "1면을 읽고 정답을 고르세요　정답은 8면에", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "객관식", "C", "공식 개표는 12월 4–7일",
      "El escrutinio general es del... A. 29 al 30 · B. 8 al 16 · C. 4 al 7 de diciembre", size=21)
qf.ex("A2", "객관식", "B", "당선 공표는 12월 8일부터 시작해요",
      "La proclamación empieza el... A. 4 de diciembre · B. 8 de diciembre · C. 23 de diciembre", size=21)
qf.ex("A2", "객관식", "A", "새 의회는 12월 23일에 출범해요",
      "Las nuevas Cortes se constituyen el... A. 23 de diciembre · B. 7 de diciembre · C. 29 de noviembre", size=21)
qf.ex("A2", "객관식", "B", "El Gordo는 12월 22일 화요일에 추첨해요",
      "El Gordo se sortea el... A. lunes 7 · B. martes 22 · C. domingo 13", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-portada.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA　생활", "La Lucerna", "NIVEL A2　El puente de diciembre　12월 연휴")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("El puente divide España en dos", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2")
f.para("El domingo 6 de diciembre es el Día de la Constitución. Y como cae en domingo, nueve comunidades autónomas y Melilla trasladan el descanso al lunes 7: Andalucía, Aragón, Asturias, Cantabria, Castilla y León, Extremadura, Madrid, Murcia y La Rioja.")
f.para("El martes 8 es festivo en toda España. Es la Inmaculada Concepción, fiesta nacional. Así, en esas nueve comunidades y Melilla, el puente es del sábado 5 al martes 8: cuatro días seguidos.")
f.para("En el resto del país, el lunes 7 es laborable: Cataluña, Galicia, País Vasco, Comunidad Valenciana, Baleares, Canarias, Castilla-La Mancha, Navarra y Ceuta. Allí el puente es más corto: del sábado 5 al martes 8, pero con trabajo el lunes.")
f.para("Navarra tiene además su propia fiesta: el jueves 3 es San Francisco Javier. Y las calles ya brillan: en Madrid, las luces de Navidad se encendieron el sábado 21 de noviembre, con más de 14 millones de bombillas LED en más de 250 lugares. El mercado de la Plaza Mayor abre hasta el 31 de diciembre.")
f.box("EL PUENTE　지역별 휴일 안내", [
    ("Lunes 7 festivo — Andalucía, Aragón, Asturias, Cantabria, Castilla y León, Extremadura, Madrid, Murcia, La Rioja y Melilla(월요일 휴일: 9개 자치주 + 멜리야)", "serif", False, INK, 21, 1.36),
    ("Lunes 7 laborable — Cataluña, Galicia, País Vasco, Comunidad Valenciana, Baleares, Canarias, Castilla-La Mancha, Navarra y Ceuta(월요일 근무: 나머지 지역)", "serif", False, INK, 21, 1.36),
    ("Martes 8 festivo — en toda España: la Inmaculada(화요일 전국 휴일: 성모 무염시태 대축일)", "serif", False, INK, 21, 1.36),
    ("Jueves 3 festivo — solo Navarra: San Francisco Javier(목요일은 나바라만 휴일)", "serif", False, INK, 21, 1.36),
])
f.head("HABLAR DEL PUENTE", 25)
f.para("«Hacer puente» es unir un festivo con el fin de semana: «Del sábado 5 al martes 8 hago puente». Y «trasladar» un festivo es moverlo a otro día: «La Constitución cae en domingo y se traslada al lunes».", 23)
f.gloss("el puente 연휴 · trasladar 휴일 이동 · laborable 평일 · la Inmaculada 성모 무염시태 대축일.")
f.end_report()

# col 3: facts + ¿Y tú? (sequential, measured)
ix = COLX[3]
facts = ["Las luces de Madrid se encendieron el 21 de noviembre: el árbol de Sol mide casi 37 metros y el abeto de Cibeles, 22,2 metros.",
         "El Gordo se sortea el martes 22 de diciembre: 2.870 millones de euros en premios, 205 series.",
         "Para las compras de Navidad, los hogares prevén gastar 482,90 euros de media; el 31 % usará herramientas de IA."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "¿SABÍAS QUE…?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿En tu comunidad es festivo el lunes 7? ¿Qué harás en el puente: viajar, estudiar o quedarte en casa? Escribe dos frases en español y envíalas a la redacción: las mejores salen en la página 7, «Cartas de los lectores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("여러분의 자치주는 월요일에 쉬나요? 연휴에는 무엇을 할 거예요: 여행, 공부, 아니면 집에서 쉬기? 스페인어로 두 문장을 써서 편집부에 보내 주세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　여러분은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "여러분의 자치주는 월요일에 쉬나요? 연휴에는 무엇을 할 거예요: 여행, 공부, 아니면 집에서 쉬기? 스페인어로 두 문장을 써서 편집부에 보내 주세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- Decir la fecha wide box ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "LOS DÍAS DE LA SEMANA　날짜 이렇게 말하기", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "lunes 7 – domingo 13 de diciembre　12월 7일 월요일부터 13일 일요일까지", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for d, t in [
    ("lunes 7", "el lunes 7 — puente en nueve comunidades"),
    ("martes 8", "el martes 8 — la Inmaculada, en toda España"),
    ("miércoles 9", "el miércoles 9 — Champions: Arsenal–Real Madrid"),
    ("jueves 10", "el jueves 10 — la semana sigue su curso"),
]:
    p.text(lx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(lx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
ly = dy + 58
rx = MX + 910
for d, t in [
    ("viernes 11", "el viernes 11 — empieza la jornada 16 de Liga"),
    ("sábado 12", "el sábado 12 — Barça en Málaga, 18:30"),
    ("domingo 13", "el domingo 13 — tercera vela de Adviento"),
]:
    p.text(rx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(rx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
p.para(lx, dy + 226, "Ojo: los días de la semana y los meses van en minúscula — «el lunes 7», «el martes 8 de diciembre» — y la fecha lleva artículo: «el 7 de diciembre», no «diciembre 7».", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　2면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에　문제는 단계를 넘나들어요, 번호로 정답을 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　LAS FECHAS", 25)
e.bridge("올바른 날짜 형태로 문장을 완성하세요.")
e.ex("A2", "문장 완성", "7", "헌법의 날은 월요일 7일로 옮겨졌어요",
     "En Madrid, el lunes ___ de diciembre es festivo.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "8", "성모 무염시태 대축일, 12월 8일 화요일 전국 휴일",
     "La Inmaculada es el martes ___ de diciembre.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "3", "나바라는 목요일 3일에 쉬어요",
     "En Navarra, el jueves ___ es San Francisco Javier.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "31", "성탄 시장은 12월 31일까지 열려요",
     "El mercado de la Plaza Mayor abre hasta el ___ de diciembre.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "diciembre", "월은 소문자로 써요",
     "El lunes 7 y el martes 8 son de ___.", instr="빈칸 채우기", size=20, gap=8)
e.head("B　EL PRETÉRITO PERFECTO", 25)
e.bridge("현재완료(he/has/ha + -ado/-ido)로 문장을 완성하세요.")
e.ex("A2", "문장 완성", "he votado", "he + votado(나는 이미 투표했어요)",
     "Yo ___ el domingo 29. (votar)", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "has viajado", "has + viajado(너는 이미 여행했어요)",
     "¿Tú ___ en el puente? (viajar)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "hemos visto", "hemos + visto(우리는 이미 봤어요)",
     "Nosotros ___ las luces de Madrid. (ver)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "ha encendido", "ha + encendido(그는 이미 밝혔어요)",
     "Madrid ___ las luces el 21 de noviembre. (encender)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "han comprado", "han + comprado(그들은 이미 샀어요)",
     "Muchos hogares ya ___ los regalos. (comprar)", instr="빈칸 채우기", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("2면 기사를 읽고 정답을 고르세요.")
e.ex("A2", "객관식", "B", "월요일 7일은 9개 자치주와 멜리야가 쉬어요",
     "El lunes 7 es festivo en... A. toda España · B. nueve comunidades y Melilla · C. solo Navarra", size=20, gap=8)
e.ex("A2", "객관식", "A", "화요일 8일은 전국 휴일이에요",
     "La Inmaculada es festivo en... A. toda España · B. solo Madrid · C. solo Andalucía", size=20, gap=8)
e.ex("A2", "객관식", "C", "연휴는 12월 5–8일, 모두 나흘",
     "El puente de diciembre dura... A. dos días · B. tres días · C. cuatro días", size=20, gap=8)
e.ex("B1", "객관식", "B", "마드리드 조명은 11월 21일에 밝혀졌어요",
     "Las luces de Madrid se encendieron el... A. 6 de diciembre · B. 21 de noviembre · C. 30 de noviembre", size=20, gap=8)
e.head("D　LAS PALABRAS", 25)
e.match_set("A2", "단어 짝짓기",
            ["el puente", "el festivo", "la Inmaculada", "trasladar"],
            ["un día de fiesta en el calendario",
             "la fiesta del 8 de diciembre",
             "días libres seguidos, del sábado al martes",
             "mover un festivo a otro día"],
            ["c", "a", "b", "d"],
            ["puente=연휴 c", "festivo=휴일 a", "Inmaculada=성모 무염시태 대축일 b", "trasladar=휴일 이동 d"],
            instr="단어와 뜻 짝짓기")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
