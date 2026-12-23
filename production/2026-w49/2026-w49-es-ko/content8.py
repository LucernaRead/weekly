# -*- coding: utf-8 -*-
# W49 ES core (VOL.6) — P8: 38 exercises + registry-generated answers. Dash style, as W48.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · EJERCICIOS Y RESPUESTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　연습과 정답", "La Lucerna", "8면　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "빈칸 객관식", "A", "las luces brillan = 조명이 빛남",
     "El lunes, las luces de Navidad ___ en Madrid. (A. brillan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "빈칸 객관식", "B", "공식 개표는 12월 4–7일",
     "El escrutinio general ___ del 4 al 7 de diciembre. (A. termina · B. es)", size=15.5, gap=1)
f.ex("B1", "빈칸 객관식", "A", "코파 델 레이 2라운드는 12월 1일 시작",
     "La Copa del Rey ___ el 1 de diciembre. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "빈칸 객관식", "B", "사이버 먼데이는 월요일",
     "El Cyber Monday es el ___. (A. domingo · B. lunes)", size=15.5, gap=1)
f.ex("B1", "빈칸 객관식", "A", "챔피언스리그는 12월 8일 재개",
     "La Champions ___ el martes 8. (A. vuelve · B. duerme)", size=15.5, gap=1)
f.ex("B1", "빈칸 객관식", "B", "헌법의 날은 12월 6일 일요일",
     "El Día de la Constitución es el ___. (A. lunes · B. domingo)", size=15.5, gap=1)
f.ex("B1", "빈칸 객관식", "A", "대림 두 번째 촛불은 12월 6일 점화",
     "La segunda vela se ___. (A. enciende · B. apaga)", size=15.5, gap=1)
f.ex("B1", "빈칸 객관식", "A", "일요일 29일 스페인이 투표",
     "El domingo 29, España ___. (A. votó · B. durmió)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "객관식", "A", "새 의회는 12월 23일 개원",
     "Las nuevas Cortes se constituyen el... A. 23 de diciembre · B. 6 de diciembre · C. 29 de noviembre", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "헌법의 날은 12월 6일 일요일",
     "El Día de la Constitución es el... A. viernes 4 · B. domingo 6 · C. lunes 30", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "코파 델 레이 2라운드는 12월 1–3일",
     "La segunda ronda de la Copa es del... A. 1 al 3 de diciembre · B. 4 al 7 de diciembre · C. 8 al 9 de diciembre", size=15.5, gap=1)
f.ex("B1", "객관식", "C", "아틀레틱–레알 마드리드는 일요일 16:15",
     "El Athletic–Real Madrid es el domingo a las... A. 14:00 · B. 18:30 · C. 16:15", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "사이버 먼데이는 11월 30일 월요일",
     "El Cyber Monday es el... A. domingo 6 · B. lunes 30 · C. viernes 4", size=15.5, gap=1)
f.ex("B1", "객관식", "C", "절대다수는 176석",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B2", "객관식", "B", "11월 24–28일 여론조사 발표 금지",
     "No se publican encuestas del... A. 13 al 15 · B. 24 al 28 · C. 29 al 30", size=15.5, gap=1)
f.ex("B1", "객관식", "C", "오페라극장이 두 번째로 최고 오페라극장상 수상",
     "El Teatro Real ha ganado el premio... A. una vez · B. tres veces · C. dos veces", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Sevilla: el domingo 29 votó por la mañana y por la tarde encendió la primera vela de Adviento. Diego vive en Madrid: el lunes 30 compró un libro en el Cyber Monday y el martes 1 siguió la segunda ronda de la Copa del Rey. Los dos leen el resultado con su fecha.", 16.5, lh=1.3, split=False)
f.ex("A2", "객관식", "A", "Lucía는 일요일 오전에 투표",
     "¿Quién votó el domingo por la mañana? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "Diego는 월요일에 책 한 권 구입",
     "El lunes 30, Diego... A. votó · B. compró un libro · C. durmió", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "두 사람 모두 날짜와 함께 결과를 읽음",
     "Los dos leen el resultado... A. con su fecha · B. sin fecha · C. en inglés", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "제목은 두 도시와 투표 일요일을 요약",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un domingo» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "El domingo votamos en España.", "시간이 앞에, 동사는 두 번째",
     "el domingo / votamos / en España → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("A2", "문장 만들기", "El lunes compramos por internet.", "시간이 앞에",
     "el lunes / compramos / por internet → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "El viernes empieza la jornada 15.", "시간 표현 + 동사 + 주어",
     "el viernes / empieza / la jornada 15 → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "¿A qué hora empieza el escrutinio?", "의문사는 문장 맨 앞",
     "¿ / a qué hora / empieza / el escrutinio / ? → ___", instr="문장 만들기", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "번역", "일요일은 투표하는 날이에요.", "원문과 대조",
     "El domingo es el día de votar. → ___", instr="번역", size=15.5, gap=1)
f.ex("A2", "번역", "월요일에 우리는 인터넷으로 책 한 권을 사요.", "원문과 대조",
     "El lunes compramos un libro por internet. → ___", instr="번역", size=15.5, gap=1)
f.ex("B1", "번역", "El escrutinio general es del 4 al 7 de diciembre.", "escrutinio general = 공식 개표",
     "공식 개표는 12월 4–7일에 해요.→ ___", instr="번역", size=15.5, gap=1)
f.ex("B2", "번역", "Cada escaño tiene que contar.", "tener que = 해야 한다",
     "모든 의석이 제 몫을 해야 해요.→ ___", instr="번역", size=15.5, gap=1)
f.head("F　LAS PALABRAS DEL 29N", 22, OLIVE, 5)
f.match_set("B2", "단어 짝짓기",
            ["el escrutinio", "el escaño", "la mayoría", "el pacto"],
            ["un acuerdo entre partidos",
             "el recuento de los votos",
             "un asiento en el Congreso",
             "más de la mitad de los votos"],
            ["b", "c", "d", "a"],
            ["escrutinio=개표 b", "escaño=의석 c", "mayoría=다수 d", "pacto=합의 a"],
            instr="단어와 뜻 짝짓기")
f.head("G　DIÁLOGO EN EL COLEGIO", 22, OLIVE, 5)
f.ex("B1", "빈칸 객관식", "A", "vengo a votar = 투표하러 왔어요",
     "— Buenos días, vengo a ___. (A. votar · B. cantar)", size=15.5, gap=1)
f.ex("B1", "빈칸 객관식", "A", "documento de identidad = 신분증",
     "— ¿Tiene su documento de ___? (A. identidad · B. puente)", size=15.5, gap=1)
f.ex("B1", "빈칸 객관식", "A", "¿dónde está la urna? 투표함은 어디에",
     "— ¿Dónde está la ___? (A. urna · B. guitarra)", size=15.5, gap=1)
f.ex("B1", "빈칸 객관식", "A", "la papeleta va en el sobre = 투표용지는 봉투에",
     "— La papeleta va en el ___. (A. sobre · B. derbi)", size=15.5, gap=1)
f.ex("B1", "빈칸 객관식", "A", "¿a qué hora cierra el colegio? 몇 시에 닫나요",
     "— ¿A qué hora ___ el colegio? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("쓰기 문제(정답 하나 아님); 모범 답안(99단어)은 아래에.")
f.ex("B1", "쓰기", "(열린 문제, 모범 답안은 아래)", "모범 답안은 이 면 H 구역(99단어)",
     "«¿Qué harías tú en la semana del puente?» Escribe 80–100 palabras: tu lunes 30, tu viernes 4 y tu domingo 6.", instr="쓰기", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y el domingo 29 voté por primera vez: en persona, en mi colegio, a las diez. "
          "El lunes 30 compré un libro por internet, en el Cyber Monday, comparando precios. "
          "El viernes 4 empieza la jornada 15: el domingo 6, Athletic–Real Madrid en San Mamés, a las 16:15. "
          "Y el escrutinio general, del 4 al 7 de diciembre: leeré el resultado con su fecha, provincia a provincia. "
          "El domingo 6 también es el Día de la Constitución: cuatro días de puente, del sábado 5 al martes 8. "
          "Por la noche, encenderé la segunda vela. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 100  # ko bridge wraps 2 lines; keep caption above answers rule
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú. El texto modelo tiene 99 palabras.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　정답 — 면별로 정리했으니 번호를 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "문제마다 한국어 짧은 해설　✓는 모범 답안 문제", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "쓰기":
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
