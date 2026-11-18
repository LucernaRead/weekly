# -*- coding: utf-8 -*-
# W48 ES core (VOL.5) — P8: 38 exercises + registry-generated answers. Dash style, as W47.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · EJERCICIOS Y RESPUESTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　연습과 답", "La Lucerna", "8면　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "빈칸 채우기", "A", "las luces brillan=불빛이 반짝여요",
     "El lunes, las luces de Navidad ___ en Madrid. (A. brillan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "B", "termina la campaña=선거 운동이 끝나요",
     "La campaña ___ el viernes 27. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "RTVE 토론 22시",
     "El debate de RTVE es a las ___. (A. 22:00 · B. 9:00)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "B", "el voto por correo se envía hasta el miércoles 25",
     "El voto por correo se envía hasta el ___. (A. lunes 23 · B. miércoles 25)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "la Champions empieza=챔피언스리그가 시작돼요",
     "La Champions ___ el martes 24. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "B", "블랙프라이데이는 금요일이에요",
     "El Black Friday es el ___. (A. domingo · B. viernes)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "el Adviento es tiempo de espera=대림절은 기다리는 시간이에요",
     "El Adviento es el tiempo de ___. (A. la espera · B. el verano)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "스페인이 29일 일요일에 투표해요",
     "El domingo 29, España ___. (A. vota · B. duerme)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "객관식", "A", "선거 운동은 11월 27일 금요일에 끝나요",
     "La campaña electoral termina el... A. viernes 27 · B. lunes 23 · C. domingo 29", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "대림절은 11월 29일 일요일에 시작돼요",
     "El Adviento empieza el... A. viernes 27 · B. domingo 29 · C. lunes 23", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "우편 투표는 25일까지 보내야 해요",
     "El voto por correo se envía hasta... A. miércoles 25 · B. viernes 27 · C. sábado 28", size=15.5, gap=1)
f.ex("B1", "객관식", "C", "레알 마드리드 대 PSV, 화요일 21:00",
     "El Real Madrid–PSV es el martes a las... A. 14:00 · B. 18:45 · C. 21:00", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "블랙프라이데이, 11월 27일 금요일",
     "El Black Friday es el... A. domingo 29 · B. viernes 27 · C. lunes 23", size=15.5, gap=1)
f.ex("B1", "객관식", "C", "과반수는 176석이에요",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B2", "객관식", "B", "11월 24~28일에는 여론조사를 발표하지 않아요",
     "No se publican encuestas del... A. 23 al 25 · B. 24 al 28 · C. 13 al 15", size=15.5, gap=1)
f.ex("B1", "객관식", "C", "챔피언스리그 5라운드, 11월 24~25일",
     "La jornada 5 de la Champions es el... A. 20–21 · B. 29–30 · C. 24–25", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Sevilla: el domingo 29 vota por la mañana y por la tarde enciende la primera vela de Adviento. Diego vive en Madrid: el viernes 27 compra un libro en el Black Friday y el martes 24 ve el Real Madrid–PSV en el Bernabéu. Los dos leen los programas antes de votar el 29.", 16.5, lh=1.3, split=False)
f.ex("A2", "객관식", "A", "루시아는 일요일 오전에 투표해요",
     "¿Quién vota el domingo por la mañana? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "디에고는 금요일에 책 한 권을 사요",
     "El viernes 27, Diego... A. vota · B. compra un libro · C. duerme", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "두 사람 모두 강령을 읽고 투표해요",
     "Antes de votar, los dos... A. leen los programas · B. ven «Infamia» · C. viajan a Praga", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "제목은 두 도시와 하나의 일요일을 담고 있어요",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un domingo» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "El domingo votamos en España.", "시간이 앞에, 동사는 두 번째예요",
     "el domingo / votamos / en España → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("A2", "문장 만들기", "El martes vemos la Champions.", "시간이 앞에 있어요",
     "el martes / vemos / la Champions → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "El viernes compramos con cabeza.", "주어 + 동사 + 방식",
     "el viernes / compramos / con cabeza → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "¿A qué hora empieza el escrutinio?", "의문사는 문장 맨 앞에 있어요",
     "¿ / a qué hora / empieza / el escrutinio / ? → ___", instr="문장 만들기", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "번역", "일요일은 투표일이에요.", "원문과 대조해 보세요.",
     "El domingo es el día de votar. → ___", instr="번역", size=15.5, gap=1)
f.ex("A2", "번역", "금요일에 우리는 책 한 권을 사요.", "원문과 대조해 보세요.",
     "El viernes compramos un libro. → ___", instr="번역", size=15.5, gap=1)
f.ex("B1", "번역", "El voto por correo se envía hasta el miércoles 25.", "enviar hasta el miércoles 25",
     "우편 투표는 수요일 25일까지 보내야 해요. → ___", instr="번역", size=15.5, gap=1)
f.ex("B2", "번역", "Cada escaño tiene que contar.", "tener que = ~해야 해요",
     "모든 의석은 세어져야 해요. → ___", instr="번역", size=15.5, gap=1)
f.head("F　LAS PALABRAS DEL 29N", 22, OLIVE, 5)
f.match_set("B2", "단어 짝짓기",
            ["el escrutinio", "el escaño", "la mayoría", "el pacto"],
            ["un acuerdo entre partidos",
             "el recuento de los votos",
             "un asiento en el Congreso",
             "más de la mitad de los votos"],
            ["b", "c", "d", "a"],
            ["escrutinio=개표 b", "escaño=의석 c", "mayoría=과반수 d", "pacto=합의 a"],
            instr="단어와 뜻 짝짓기")
f.head("G　DIÁLOGO EN EL COLEGIO", 22, OLIVE, 5)
f.ex("B1", "빈칸 채우기", "A", "vengo a votar = 투표하러 왔어요",
     "— Buenos días, vengo a ___. (A. votar · B. cantar)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "documento de identidad = 신분증",
     "— ¿Tiene su documento de ___? (A. identidad · B. puente)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "¿dónde está la urna? 투표함은 어디에 있어요?",
     "— ¿Dónde está la ___? (A. urna · B. guitarra)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "la papeleta va en el sobre = 투표 용지는 봉투에 넣어요",
     "— La papeleta va en el ___. (A. sobre · B. derbi)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "¿a qué hora cierra el colegio? 투표소는 몇 시에 닫아요?",
     "— ¿A qué hora ___ el colegio? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("작문 문제예요. 모범 글(99단어)은 아래에 있어요.")
f.ex("B1", "쓰기", "(열린 문제 — 모범 답안은 아래에 있어요)", "모범 글은 이 페이지 H란에 있어요(99단어)",
     "«¿Qué harías tú en la última semana de campaña?» Escribe 80–100 palabras: tu lunes 23, tu viernes 27 y tu voto del 29.", instr="쓰기", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y el domingo 29 voto por primera vez: envío el voto por correo hasta el miércoles 25. "
          "El lunes 23 veo el debate de los ocho portavoces en RTVE, a las 22:00. "
          "El martes 24, Champions: el Real Madrid recibe al PSV en el Bernabéu. "
          "El viernes 27 es el Black Friday: compro un libro, con cabeza, y comparo precios. "
          "El sábado 28, silencio: jornada de reflexión. "
          "El domingo 29, además de votar, enciendo la primera vela de Adviento, la morada de la esperanza. "
          "Yo leo los programas con calma y preparo mi voto. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 240
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: esta página es para escribir. El texto modelo de arriba tiene 99 palabras: tu texto, entre 80 y 100.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　정답 — 면별로 나누어 실었어요, 번호로 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "문제마다 한국어 해설 한 줄　✓ 표시는 모범 답안 문제예요", 19.5, "sans", False, GREY, anchor="end")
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
