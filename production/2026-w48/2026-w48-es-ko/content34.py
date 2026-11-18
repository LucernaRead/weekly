# -*- coding: utf-8 -*-
# W48 ES core (VOL.5) — P3 Advent & Christmas / P4 Champions J5 + LaLiga J14. Fresh text, structure mirrors W47.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　문화", "La Lucerna", "A2 → B1　Adviento y Navidad　대림절과 크리스마스")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Se enciende el Adviento: cuatro velas hacia la Navidad", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("El domingo 29 de noviembre empieza el Adviento: cuatro domingos de espera antes de la Navidad.")
f.para("La corona de Adviento es un círculo de ramas verdes con cuatro velas: tres moradas y una rosada. Cada domingo se enciende una vela más. La primera, morada, es la vela de la esperanza; la rosada, la tercera, se enciende el domingo 13 de diciembre, el domingo de Gaudete, «alégrense».")
f.para("Y las calles ya brillan: en Madrid, las luces de Navidad se encendieron el sábado 21 de noviembre en la plaza de Cibeles, y se apagan el 6 de enero, el día de Reyes. Los mercados de Navidad abren sus puestos de dulces y regalos.")
f.para("Y en casa, otra fecha: el árbol se pone, en muchas casas, el 8 de diciembre, el día de la Inmaculada. Pero otros lo ponen ya, con el Adviento: el 29 de noviembre es la otra gran fecha para decorar la casa.")
f.gloss("la corona는 대림절 화환이에요 · la vela는 초예요 · la esperanza는 희망이에요 · el mercado navideño는 크리스마스 마켓이에요 · el árbol de Navidad는 크리스마스 트리예요.")
f.head("LO QUE QUEDA DE NOVIEMBRE", 24)
f.para("El otoño termina y llega la Navidad: las tardes cortas, las luces en la calle y, en la agenda, una fecha que ya mira toda España: el domingo 29 de noviembre, las elecciones generales (página 6).")
f.end_report()

# col 3: Advent calendar image + facts + ¿Y tú? (sequential)
ix = COLX[3]
image(p, "adviento_kepler.jpg", ix, 200, CW, 314)
cy3 = caption(p, ix, 514, CW, "«Im Lande des Christkinds» (En la tierra del Niño Jesús): un calendario de Adviento de 1903, con ventanitas que se abrían día a día hasta la Navidad.",
              "Imagen: Richard Ernst Kepler, 1903 — dominio público (Wikimedia Commons)")
facts = ["El Adviento empieza el domingo 29 de noviembre: se enciende la primera vela morada.",
         "La corona tiene cuatro velas: tres moradas y una rosada, la de Gaudete.",
         "En Madrid, las luces se encendieron el 21 de noviembre y se apagan el 6 de enero."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "EL ADVIENTO, EN TRES DATOS", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿En tu país hay una fiesta de luces en diciembre? ¿Cuándo pones el árbol de Navidad? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("여러분 나라에는 12월에 빛 축제가 있나요? 크리스마스 트리는 언제 장식하나요? 두 문장을 써서 보내세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "여러분 나라에는 12월에 빛 축제가 있나요? 크리스마스 트리는 언제 장식하나요? 두 문장을 써서 보내세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　3면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "답은 8면에　문제는 급이 섞여 있어요, 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　¿VERDADERO O FALSO?", 25)
e.bridge("3면 글을 읽고 맞는지 틀린지 판단하세요.")
e.ex("A2", "읽기 판단", "Verdadero", "대림절은 11월 29일 일요일에 시작돼요",
     "El Adviento empieza el domingo 29 de noviembre. ¿Verdadero o falso?", instr="참 / 거짓", size=20, gap=8)
e.ex("A2", "읽기 판단", "Falso", "화환에는 초가 네 개, 다섯 개가 아니에요",
     "La corona de Adviento tiene cinco velas. ¿Verdadero o falso?", instr="참 / 거짓", size=20, gap=8)
e.ex("A2", "읽기 판단", "Verdadero", "첫 번째 초는 보라색 희망의 초예요",
     "La primera vela es morada, la vela de la esperanza. ¿Verdadero o falso?", instr="참 / 거짓", size=20, gap=8)
e.ex("B1", "읽기 판단", "Falso", "마드리드 조명은 1월 6일에 꺼지고, 12월 25일이 아니에요",
     "Las luces de Madrid se apagan el 25 de diciembre. ¿Verdadero o falso?", instr="참 / 거짓", size=20, gap=8)
e.ex("A2", "읽기 판단", "Verdadero", "많은 가정에서 12월 8일에 트리를 장식해요",
     "En muchas casas, el árbol se pone el 8 de diciembre. ¿Verdadero o falso?", instr="참 / 거짓", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("네모 안의 단어로 빈칸을 채우세요.")
e.para("corona · vela · esperanza · mercado · árbol", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "문장 완성", "corona", "corona=대림절 화환",
     "La ___ de Adviento tiene cuatro velas.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "vela", "vela=초",
     "Cada domingo se enciende una ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "esperanza", "esperanza=희망",
     "La primera vela es la de la ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "mercado", "mercado=시장",
     "En el ___ de Navidad venden dulces.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "árbol", "árbol=나무",
     "El ___ se pone el 8 de diciembre.", instr="빈칸 채우기", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("정답을 고르세요.")
e.ex("A2", "객관식", "B", "분홍색 초는 세 번째 일요일에 켜요",
     "¿Cuándo se enciende la vela rosada? A. el primer domingo · B. el tercer domingo · C. el segundo domingo", size=20, gap=8)
e.ex("A2", "객관식", "B", "마드리드 조명은 시벨레스 광장에서 켜졌어요",
     "¿Dónde se encendieron las luces de Madrid? A. en el Retiro · B. en la plaza de Cibeles · C. en Sevilla", size=20, gap=8)
e.ex("B1", "객관식", "C", "대림절에는 네 번의 일요일이 있어요",
     "El Adviento tiene... A. dos domingos · B. tres domingos · C. cuatro domingos", size=20, gap=8)
e.ex("B1", "객관식", "B", "대림절은 11월 29일에 시작돼요",
     "¿Qué se enciende el domingo 29? A. la segunda vela · B. la primera vela · C. el árbol", size=20, gap=8)
e.head("D　CONSTRUIR FRASES", 25)
e.bridge("단어를 모아 올바른 문장을 만드세요.")
e.ex("A2", "문장 만들기", "El Adviento empieza el domingo 29 de noviembre.", "주어 + 동사 + 시간",
     "el Adviento / empieza / el domingo 29 de noviembre → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 만들기", "En Madrid brillan las luces de Navidad.", "장소가 앞에, 동사는 두 번째예요",
     "en Madrid / brillan / las luces de Navidad → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 만들기", "La corona tiene cuatro velas.", "주어 + 동사 + 목적어",
     "la corona / tiene / cuatro velas → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "Todos preguntan cuándo se enciende la vela.", "간접 의문문에는 물음표를 쓰지 않아요.",
     "«¿Cuándo se enciende la vela?» (todos preguntan) → ___", instr="바꿔 쓰기", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　스포츠", "La Lucerna", "NIVEL B1　La Champions decide y la Liga no para　챔피언스리그가 판가름 나고, 라리가는 계속돼요")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La Champions decide y la Liga no para", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("La jornada 5 de la Champions se juega el martes 24 y el miércoles 25 de noviembre. Cinco equipos españoles buscan su sitio: los ocho primeros pasan directos a octavos; del 9 al 24, a la repesca.")
f.para("El Real Madrid llega con 12 puntos y recibe al PSV el martes a las 21:00 en el Bernabéu. El Barça, con 9, viaja a Bakú: el miércoles, a las 18:45, juega contra el Sabah, un debutante. Y el Atlético, con 4, recibe al Viking el miércoles a las 21:00 en el Metropolitano.")
f.para("También juegan el Betis y el Villarreal: el Betis visita al Slovan de Bratislava el martes a las 21:00, y el Villarreal visita al Slavia de Praga el miércoles a las 18:45. En la jornada 4, el Barça ganó 3–0 al Aston Villa, el Madrid 3–2 al AEK y el Atlético perdió 0–2 con el Bayern.")
f.para("Y la Liga no para: la jornada 14 se juega del viernes 27 al lunes 30. El sábado, el Madrid recibe al Alavés a las 21:00; el domingo, el Barça visita al Deportivo a las 16:15 — el mismo día de las elecciones. Y en Cheste, el Gran Premio de motociclismo de la Comunitat Valenciana se corre el domingo a las 14:00.")
f.gloss("la repesca는 플레이오프예요 · el debutante는 신인이에요 · la jornada는 라운드예요 · el Gran Premio는 그랑프리예요.")
f.end_report()

# col 3: champions box + ¿Y tú? (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "LA CHAMPIONS, JORNADA 5", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Martes 24: Real Madrid–PSV, 21:00; Slovan–Betis, 21:00. Miércoles 25: Sabah–Barça, 18:45; Atlético–Viking, 21:00; Slavia–Villarreal, 18:45. Cinco equipos españoles, dos noches europeas.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "¿Y tú? El martes a las 21:00, ¿qué miras: el Madrid–PSV o el Betis en Bratislava? ¿Quién gana la Champions: el Madrid o el Barça? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("화요일 21시에는 어느 경기를 볼까요? 레알 마드리드 대 PSV, 아니면 베티스 원정 경기? 챔피언스리그 우승은 누구? 레알 마드리드, 아니면 바르사? 스페인어로 두 문장을 써서 보내세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "화요일 21시에는 어느 경기를 볼까요? 레알 마드리드 대 PSV, 아니면 베티스 원정 경기? 챔피언스리그 우승은 누구? 레알 마드리드, 아니면 바르사? 스페인어로 두 문장을 써서 보내세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1140
p.text(MX, ty, "LA JORNADA 14　LOS SEIS PARTIDOS DE LA SEMANA　14라운드: 주목할 6경기", 26, "sans", True, OLIVE)
rows = [
    ("VIE 27 · 21:00", "Levante – Racing (abre la jornada 14, en el Ciutat de València)"),
    ("SÁB 28 · 18:30", "Elche – Atlético (el Atlético visita el Martínez Valero)"),
    ("SÁB 28 · 21:00", "Real Madrid – Alavés (en el Bernabéu)"),
    ("DOM 29 · 16:15", "Deportivo – Barcelona (el Barça visita Riazor, día de elecciones)"),
    ("DOM 29 · 21:00", "Real Sociedad – Sevilla (cierra el domingo)"),
    ("LUN 30 · 21:00", "Espanyol – Getafe (cierra la jornada 14)"),
]
yy = ty + 16
for i, (d, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Horarios en hora peninsular. La jornada 14 se juega del viernes 27 al lunes 30: estos son sus seis partidos clave; el resto de la jornada, en la web de LaLiga."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　4면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "답은 8면에　문제는 급이 섞여 있어요, 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("4면 글을 읽고 정답을 고르세요.")
e.ex("B1", "객관식", "A", "레알 마드리드는 승점 12점으로 PSV를 맞아요",
     "El Real Madrid llega a la jornada 5 con... A. 12 puntos · B. 9 puntos · C. 4 puntos", size=20, gap=8)
e.ex("B1", "객관식", "B", "챔피언스리그 5라운드, 11월 24~25일",
     "La jornada 5 de la Champions es... A. el 20–21 · B. el 24–25 · C. el 29–30", size=20, gap=8)
e.ex("B1", "객관식", "C", "바르사는 사바흐 원정, 수요일 18:45",
     "El Barça juega contra el Sabah el miércoles a las... A. 21:00 · B. 14:00 · C. 18:45", size=20, gap=8)
e.ex("B1", "객관식", "B", "바르사는 데포르티보 원정, 일요일 16:15",
     "El Deportivo–Barça se juega el domingo a las... A. 14:00 · B. 16:15 · C. 21:00", size=20, gap=8)
e.ex("B1", "객관식", "A", "모터사이클 그랑프리는 체스테에서, 일요일 14:00",
     "El Gran Premio de motociclismo es en... A. Cheste · B. Madrid · C. Sevilla", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "단어 짝짓기",
            ["la jornada", "la repesca", "el debutante", "el Gran Premio"],
            ["un equipo que juega por primera vez",
             "una fecha del campeonato, con diez partidos",
             "la carrera grande de motos del domingo",
             "la ronda para los puestos 9 al 24"],
            ["b", "d", "a", "c"],
            ["jornada=라운드 b", "repesca=플레이오프 d", "debutante=신인 a", "Gran Premio=그랑프리 c"],
            instr="단어와 뜻 짝짓기")
e.head("C　COMPARATIVOS", 25)
e.bridge("빈칸을 채우세요. 괄호 안 단어의 비교급이나 -ísimo 형태를 쓰세요.")
e.ex("B1", "문장 완성", "más importante", "más + importante(친선 경기보다 더 중요해요)",
     "El Madrid–PSV es ___ que un amistoso. (importante)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "muchísimos", "muchísimos aficionados = 아주 많은 팬들",
     "El Bernabéu espera a ___ aficionados. (muchos)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "peor", "malo의 비교급은 peor예요",
     "Perder en Bakú sería la ___ (malo) noticia de la semana.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "mejor", "bueno의 비교급은 mejor예요",
     "Ganar la jornada sería la ___ (bueno) noticia del otoño.", instr="빈칸 채우기", size=20, gap=8)
e.head("D　EL PRETÉRITO INDEFINIDO", 25)
e.bridge("과거형(pretérito indefinido)으로 바꾸세요.")
e.ex("B1", "문장 바꾸기", "El Barça ganó 3–0 al Aston Villa.", "ganar → ganó",
     "El Barça gana 3–0 al Aston Villa. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "El Madrid ganó 3–2 al AEK.", "ganar → ganó",
     "El Madrid gana 3–2 al AEK. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "El Atlético perdió 0–2 con el Bayern.", "perder → perdió",
     "El Atlético pierde 0–2 con el Bayern. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "La Liga volvió el viernes 20.", "volver → volvió",
     "La Liga vuelve el viernes 20. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.ex("B1", "문장 바꾸기", "La jornada 13 cerró el lunes 23.", "cerrar → cerró",
     "La jornada 13 cierra el lunes 23. → ___", instr="바꿔 쓰기", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
