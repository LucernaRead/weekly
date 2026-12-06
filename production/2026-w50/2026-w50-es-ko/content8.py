# -*- coding: utf-8 -*-
# W50 ES x ko fanout (VOL.7) — P8: 38 exercises + registry-generated answers. Dash style, as W49.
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
f.ex("B1", "빈칸 채우기", "A", "성탄 조명이 빛나요",
     "El lunes, las luces de Navidad ___ en Madrid. (A. brillan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "B", "공식 개표는 12월 4–7일",
     "El escrutinio general ___ del 4 al 7 de diciembre. (A. termina · B. es)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "국왕컵 2라운드는 12월 1일에 시작해요",
     "La segunda ronda de la Copa ___ el 1 de diciembre. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "B", "성모 무염시태 대축일은 화요일",
     "La Inmaculada es el ___. (A. domingo · B. martes)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "챔피언스리그는 12월 8일에 돌아와요",
     "La Champions ___ el martes 8. (A. vuelve · B. duerme)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "B", "헌법의 날은 12월 6일 일요일",
     "El Día de la Constitución es el ___. (A. lunes · B. domingo)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "대림 시기 세 번째 초는 12월 13일에 밝혀요",
     "La tercera vela se ___. (A. enciende · B. apaga)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "GTA VI, 11월 19일 출시",
     "GTA VI ___ el 19 de noviembre. (A. salió · B. durmió)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "객관식", "A", "새 의회는 12월 23일에 출범해요",
     "Las nuevas Cortes se constituyen el... A. 23 de diciembre · B. 6 de diciembre · C. 29 de noviembre", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "성모 무염시태 대축일은 12월 8일 화요일",
     "La Inmaculada es el... A. viernes 4 · B. martes 8 · C. lunes 7", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "국왕컵 2라운드는 12월 1–3일이에요",
     "La segunda ronda de la Copa es del... A. 1 al 3 de diciembre · B. 4 al 7 de diciembre · C. 8 al 9 de diciembre", size=15.5, gap=1)
f.ex("B1", "객관식", "C", "바르사는 토요일 18:30에 말라가 원정 경기를 해요",
     "El Barça visita al Málaga el sábado a las... A. 14:00 · B. 21:00 · C. 18:30", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "El Gordo는 12월 22일 화요일에 추첨해요",
     "El Gordo se sortea el... A. domingo 13 · B. martes 22 · C. viernes 4", size=15.5, gap=1)
f.ex("B1", "객관식", "C", "과반수는 176석이에요",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B2", "객관식", "B", "18시에는 이미 유권자의 68.2%가 투표했어요",
     "A las 18:00 ya había votado el... A. 53,2% · B. 68,2% · C. 38,2%", size=15.5, gap=1)
f.ex("B1", "객관식", "C", "새 사전에는 99,990개의 표제어가 있어요",
     "El nuevo diccionario tiene... A. 2.870 artículos · B. 209.000 artículos · C. 99.990 artículos", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Sevilla: el domingo 29 votó por la mañana y el martes 8 verá el Barça–Manchester City por la tele. Diego vive en Madrid: el lunes 7 hará puente, el viernes 11 verá el Elche–Sevilla y el domingo 13 encenderá la tercera vela. Los dos leen el resultado con su fecha.", 16.5, lh=1.3, split=False)
f.ex("A2", "객관식", "A", "Lucía는 일요일 오전에 투표했어요",
     "¿Quién votó el domingo por la mañana? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "Diego는 월요일에 연휴를 보내요",
     "El lunes 7, Diego... A. vota · B. hace puente · C. duerme", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "두 사람 모두 날짜와 함께 결과를 읽어요",
     "Los dos leen el resultado... A. con su fecha · B. sin fecha · C. en inglés", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "제목은 두 도시와 일주일 연휴를 담아요",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un puente» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "El domingo votamos en España.", "시간이 먼저, 동사가 두 번째",
     "el domingo / votamos / en España → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("A2", "문장 만들기", "El lunes hacemos puente en Madrid.", "시간이 먼저",
     "el lunes / hacemos puente / en Madrid → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "El viernes empieza la jornada 16.", "주어 + 동사 + 목적어",
     "el viernes / empieza / la jornada 16 → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "¿A qué hora empieza el escrutinio?", "의문사가 문장 맨 앞에",
     "¿ / a qué hora / empieza / el escrutinio / ? → ___", instr="문장 만들기", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "번역", "화요일은 성모 무염시태 대축일이다.", "원문과 대조해 보세요",
     "El martes es la Inmaculada. → ___", instr="번역", size=15.5, gap=1)
f.ex("A2", "번역", "월요일에는 마드리드에서 연휴를 보낸다.", "원문과 대조해 보세요",
     "El lunes hacemos puente en Madrid. → ___", instr="번역", size=15.5, gap=1)
f.ex("B1", "번역", "El escrutinio general es del 4 al 7 de diciembre.", "escrutinio general = 공식 개표",
     "공식 개표는 12월 4–7일에 진행돼요. → ___", instr="번역", size=15.5, gap=1)
f.ex("B2", "번역", "Cada escaño tiene que contar.", "tener que = ~해야 한다",
     "모든 의석은 다 세어야 해요. → ___", instr="번역", size=15.5, gap=1)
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
f.head("G　DIÁLOGO EN EL MERCADO", 22, OLIVE, 5)
f.ex("B1", "빈칸 채우기", "A", "un décimo = 복권 한 장",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "한 장에 20유로",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "추첨은 12월 22일",
     "— El sorteo es el martes ___. (A. 22 · B. 13)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "¿dónde está el mercado? 시장은 어디에 있어요?",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "¿a qué hora cierra el mercado? 시장은 몇 시에 닫아요?",
     "— ¿A qué hora ___ el mercado? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("쓰기 문제예요(정답이 하나가 아니에요). 모범 답안(99단어)은 아래에 있어요.")
f.ex("B1", "쓰기", "(열린 문제, 모범 답안은 아래에 있어요)", "모범 답안은 이 면 H 부분에 있어요(99단어)",
     "«Mi puente de diciembre» Escribe 80–100 palabras: tu lunes 7, tu martes 8 y tu domingo 13.", instr="쓰기", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y el lunes 7 hago puente: en mi comunidad es festivo. "
          "El martes 8 es la Inmaculada, fiesta en toda España, y por la noche veo el Barça–Manchester City. "
          "El viernes 11 empieza la jornada 16: el domingo 13, Real Madrid–Osasuna, a las 21:00. "
          "Y el escrutinio general, del 4 al 7 de diciembre: leeré el resultado con su fecha, provincia a provincia. "
          "El domingo 13 también enciendo la tercera vela de Adviento. "
          "El martes 22, El Gordo: he comprado un décimo por veinte euros y lo guardo en el bolsillo para la suerte. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 130
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú. El texto modelo tiene 99 palabras.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　모든 정답과 간단한 설명(1–8면)", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "매 문제마다 한 줄 설명이 있어요　✓ 표시는 모범 답안 문제예요", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제 {pg} 면 —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
