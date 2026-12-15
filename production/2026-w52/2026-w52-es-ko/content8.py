# -*- coding: utf-8 -*-
# W52 ES core (VOL.9) — P8: 38 exercises + registry-generated answers.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　연습과 정답", "La Lucerna", "8면　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "빈칸 채우기", "A", "크리스마스 복권 화요일 추첨",
     "El martes, El Gordo ___ en el Teatro Real. (A. se sortea · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "B", "나눔이 우리를 살게 해요",
     "Compartir nos ___ la vida. (A. quita · B. da)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "새 국회 수요일 구성",
     "Las Cortes ___ el miércoles 23. (A. se constituyen · B. se duermen)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "리그 크리스마스 휴식",
     "La Liga ___ en Navidad. (A. descansa · B. canta)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "크리스마스 음식 가격 상승",
     "La mesa de Navidad ___ un 8,6 %. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "중고 선물 인기",
     "Mucha gente ___ regalos de segunda mano. (A. prepara · B. duerme)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "크리스마스이브 집에서 저녁",
     "El jueves ___ en casa con la familia. (A. cenamos · B. cantamos los números)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "B", "«기묘한 이야기» 12월 25일 복귀",
     "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "객관식", "A", "El Gordo는 12월 22일 화요일 추첨",
     "El Gordo se sortea el... A. martes 22 · B. lunes 21 · C. viernes 25", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "새 국회 수요일 23일 10:00 구성",
     "Las Cortes se constituyen el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("A2", "객관식", "C", "크리스마스이브 목요일 24일",
     "Nochebuena es el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "살라망카 연말 달리기 일요일 27일",
     "La San Silvestre Salmantina es el... A. domingo 27 · B. jueves 31 · C. lunes 21", size=15.5, gap=1)
f.ex("B1", "객관식", "C", "절대다수는 176표",
     "La mayoría absoluta son... A. 350 votos · B. 174 votos · C. 176 votos", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "복권 10분의 1 몫 한 장 20유로",
     "El décimo cuesta... A. 20 euros · B. 22 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "객관식", "B", "1등 세후 수령액 10분의 1 몫 한 장당 328,000유로",
     "El Gordo deja en mano... A. 400.000 euros · B. 328.000 euros · C. 72.000 euros", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "56%가 중고 선물 고려",
     "Se plantea regalar de segunda mano el... A. 56 % · B. 24,6 % · C. 7,7 %", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Bilbao: el lunes 21 irá a la feria de Santo Tomás y el jueves 24 cenará en casa. Diego vive en Madrid: el martes 22 escuchará El Gordo y el viernes 25 verá «Stranger Things». Los dos comparten un décimo con su familia.", 16.5, lh=1.3, split=False)
f.ex("A2", "객관식", "A", "Lucía는 월요일 산토 토마스 축제에 가요",
     "¿Quién va a Santo Tomás el lunes? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "Diego는 화요일 추첨을 들어요",
     "El martes 22, Diego... A. cena en casa · B. escucha El Gordo · C. duerme", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "둘 다 가족과 복권을 함께 사요",
     "Los dos comparten... A. un décimo · B. una entrada · C. un roscón", size=15.5, gap=1)
f.ex("A2", "객관식", "B", "제목은 두 도시와 크리스마스 한 주를 요약",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, una Navidad» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "El martes se sortea El Gordo.", "시간이 앞에, 동사는 두 번째",
     "el martes / se sortea / El Gordo → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("A2", "문장 만들기", "Compartir nos da la vida.", "주어 + 동사 + 목적어",
     "compartir / nos da / la vida → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "El miércoles se constituyen las Cortes.", "시간이 앞에",
     "el miércoles / se constituyen / las Cortes → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "¿A qué hora empieza el sorteo?", "의문사가 문장 앞에",
     "¿ / a qué hora / empieza / el sorteo / ? → ___", instr="문장 만들기", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "번역", "나눔이 우리를 살게 해요.", "원문과 대조",
     "Compartir nos da la vida. → ___", instr="번역", size=15.5, gap=1)
f.ex("A2", "번역", "수요일 새 국회가 구성돼요.", "원문과 대조",
     "El miércoles se constituyen las Cortes. → ___", instr="번역", size=15.5, gap=1)
f.ex("B1", "번역", "La mesa de Navidad sube un 8,6 %.", "mesa de Navidad = 크리스마스 식탁",
     "크리스마스 식탁 평균 8.6% 상승. → ___", instr="번역", size=15.5, gap=1)
f.ex("B2", "번역", "Sin la mayoría absoluta, hay que pactar.", "hay que = ~해야 해요",
     "절대다수가 없으면 협상해야 해요. → ___", instr="번역", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "단어 짝짓기",
            ["compartir", "la corazonada", "la proclamación", "el parón"],
            ["la pausa de la Liga en Navidad",
             "repartir algo con otros",
             "un presentimiento, con el corazón dentro",
             "la declaración oficial de los electos"],
            ["b", "c", "d", "a"],
            ["compartir=나누다 b", "corazonada=예감 c", "proclamación=공식 선포 d", "parón=휴식기 a"])
f.head("G　EN LA ADMINISTRACIÓN", 22, OLIVE, 5)
f.ex("B1", "빈칸 채우기", "A", "un décimo = 복권 10분의 1 몫 한 장",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "10분의 1 몫 한 장 20유로",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "추첨 12월 22일",
     "— El sorteo es el martes ___. (A. 22 · B. 23)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "¿dónde está el mercado? 시장은 어디예요",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "빈칸 채우기", "A", "¿a qué hora cierra la administración? 몇 시에 닫아요",
     "— ¿A qué hora ___ la administración? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("쓰기 문제(정답 하나 아님); 모범 답안은 아래에.")
f.ex("B1", "쓰기", "(열린 문제, 모범 답안 아래)", "모범 답안은 이 면 H 부분에 있어요(89단어)",
     "«Mi Navidad en casa» o una carta a los Reyes. Escribe 80–100 palabras.", instr="쓰기", size=15.5, gap=1)
MODELO = ("Queridos Reyes: este año he estudiado mucho español y he compartido un décimo "
          "con mi hermana. El martes escucharé El Gordo con la familia y el jueves cenaré "
          "en casa, en Nochebuena. El viernes veré una película y el domingo correré una "
          "carrera pequeña con mis amigos. Me gustaría un libro de segunda mano, una "
          "bufanda roja y tiempo para leer en enero. También pido salud para mi familia "
          "y una mesa grande para compartir con toda mi familia en enero. ¡Gracias, queridos Reyes, y feliz Navidad para todos!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

iy8 = f.y + 24
ih8 = 100
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú tu carta a los Reyes.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　정답 — 면별로 정리했으니 번호를 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "문제마다 한 줄 해설　✓ 표시는 모범 답안 문제", 19.5, "sans", False, GREY, anchor="end")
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
