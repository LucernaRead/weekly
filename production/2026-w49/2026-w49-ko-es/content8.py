# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 시험과 답 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("시험과 답　Examen y respuestas", "Lucerna", "제8면　이번 주의 큰 시험 + 모든 답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　이번 주 연표", 21, OLIVE, 5)
f.ex("B1", "Texto con huecos", "A", "Mejor día del kimjang en Seúl: 30 de nov.",
     "서울 김장 적기는 11월 ___일이에요. (A. 30 · B. 27)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "Respuestas del CSAT fijadas el 1 de diciembre",
     "수능 정답은 12월 ___일에 확정돼요. (A. 11 · B. 1)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "Unfold X empieza el 26 de nov.",
     "언폴드엑스는 11월 ___일에 시작돼요. (A. 26 · B. 20)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "Película de Shin-chan, estreno el 3 de diciembre",
     "짱구 극장판은 12월 ___일에 개봉해요. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "Final B de la K League, 5 de diciembre",
     "K리그 파이널B 최종전은 12월 ___일이에요. (A. 5 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "Final A de la K League, 6 de diciembre",
     "K리그 파이널A 최종전은 12월 ___일이에요. (A. 5 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "Kimjang para cuatro: 199 456 wones",
     "김장비용은 4인 가족 기준 ___원이에요. (A. 199,456 · B. 219,071)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "AAA, día 1: 5 de diciembre",
     "AAA 첫날은 12월 ___일이에요. (A. 4 · B. 5)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "Opción múltiple", "A", "Kimjang para cuatro: 199 456 wones",
     "김장비용은 4인 가족 기준 얼마예요? A. 199,456원 · B. 219,071원 · C. 54,980원", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "B", "Una col china: 3.969 wones",
     "배추 한 포기는 얼마예요? A. 2,038원 · B. 3,969원 · C. 19,025원", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "La pasta de gambas subió de precio",
     "새우젓 값은 어떻게 됐어요? A. 올랐어요 · B. 내렸어요 · C. 그대로예요", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "B", "Vídeo navideño de Shinsegae hasta el 31 de enero de 2027",
     "신세계백화점 크리스마스 영상은 언제까지예요? A. 12월 25일 · B. 내년 1월 31일 · C. 12월 11일", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "Los AAA se celebran en Kaohsiung",
     "AAA는 어디에서 열려요? A. 대만 가오슝 · B. 서울 · C. 오사카", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "Álbum de EXO-KASE: 7 canciones",
     "EXO-KASE의 앨범에는 노래가 몇 곡 있어요? A. 7곡 · B. 5곡 · C. 10곡", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "Primer título de Samsung en 12 años",
     "삼성의 한국시리즈 우승은 몇 년 만이에요? A. 12년 만 · B. 5년 만 · C. 7년 만", size=13.8, gap=0)
f.ex("A2", "Opción múltiple", "B", "Respuestas del CSAT fijadas el 1 de diciembre a las 17:00",
     "수능 정답은 몇 시에 확정돼요? A. 오전 10시 · B. 오후 5시 · C. 밤 12시", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("민준이는 청년이에요. 토요일에는 K리그 최종전을 봐요. 일요일에는 AAA 무대를 봐요. 월요일에는 가족과 김장을 도와요. 서울 김장 적기는 11월 30일이에요. 민준이는 크리스마스를 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "Opción múltiple", "B", "Minjun ve la final de la K League el sábado",
     "민준이는 토요일에 무엇을 해요? A. 김장을 도와요 · B. K리그 최종전을 봐요 · C. 수능을 봐요", size=13.8, gap=0)
f.ex("A2", "Opción múltiple", "A", "Minjun ve los AAA el domingo",
     "일요일에 민준이는 무엇을 해요? A. AAA 무대를 봐요 · B. 단풍을 봐요 · C. 김치를 담가요", size=13.8, gap=0)
f.ex("A2", "Opción múltiple", "B", "Minjun ayuda a su familia a hacer kimchi el lunes",
     "월요일에 민준이는 무엇을 해요? A. 시험을 봐요 · B. 가족과 김장을 도와요 · C. 스키를 타요", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "C", "Mejor día del kimjang en Seúl: 30 de nov.",
     "서울 김장 적기는 언제예요? A. 11월 27일 · B. 12월 2일 · C. 11월 30일", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "Formar frases", "저는 토요일에 최종전을 봐요.", "Orden de las palabras: sujeto + tiempo + objeto + verbo",
     "저는 / 토요일에 / 최종전을 / 봐요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("A2", "Formar frases", "우리는 김치를 나눠 먹어요.", "Sujeto + objeto + verbo",
     "우리는 / 김치를 / 나눠 먹어요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "민준이는 AAA를 봐요.", "Sujeto + objeto + verbo",
     "민준이는 / AAA를 / 봐요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "수험생은 12월 11일에 성적을 받아요.", "Para la hora de una acción: 「에」",
     "수험생은 / 12월 11일에 / 성적을 / 받아요 → ___", instr="Formar frases", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "Traducir", "El 5 de diciembre es la final de la K League.", "Ver p. 4",
     "12월 5일은 K리그 최종전이에요. → ___", instr="Traducir", size=13.8, gap=0)
f.ex("A2", "Traducir", "Seúl aseguró el título antes de tiempo.", "Ver p. 4",
     "서울이 조기 우승했어요. → ___", instr="Traducir", size=13.8, gap=0)
f.ex("B1", "Traducir", "El 11 de diciembre es la inauguración del Festival de Invierno de Seúl.", "Ver página 3",
     "12월 11일은 서울윈터페스티벌 개막일이에요. → ___", instr="Traducir", size=13.8, gap=0)
f.ex("B2", "Traducir", "일요일에는 가족과 김치를 나눠 먹어요.", "Ver la pregunta 134, parte D, página 8",
     "El domingo comparto el kimchi con mi familia. → ___", instr="Traducir", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "Relacionar",
            ["최종전", "김장철", "정답", "크리스마스"],
            ["김장을 담그는 계절",
             "리그의 마지막 경기",
             "12월 25일의 축제",
             "12월 1일에 확정되는 것"],
            ["b", "a", "d", "c"],
            ["최종전 = el último partido de la liga b", "김장철 = temporada del kimjang a", "정답 = las respuestas fijadas el 1 de diciembre d", "크리스마스 = la fiesta del 25 de diciembre c"],
            instr="Palabra y significado")
f.head("G　도서관에서", 21, OLIVE, 5)
f.ex("B1", "Texto con huecos", "A", "Ver la final de la K League el sábado",
     "— 토요일에 무엇을 해요? — ___을 봐요. (A. 최종전 · B. 수능)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "Mejor día del kimjang en Seúl: 30 de nov.",
     "— 서울 김장 적기는 언제예요? — 11월 ___일이에요. (A. 27 · B. 30)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "Respuestas del CSAT fijadas el 1 de diciembre",
     "— 수능 정답은 언제 확정돼요? — 12월 ___일에 확정돼요. (A. 1 · B. 11)", size=13.8, gap=0, bw=334)
f.ex("B1", "Texto con huecos", "B", "Kimjang para cuatro: 199 456 wones",
     "— 김장비용은 얼마예요? — ___원이에요. (A. 219,071 · B. 199,456)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "Los AAA se celebran en Kaohsiung",
     "— AAA는 어디에서 열려요? — 대만 ___에서 열려요. (A. 가오슝 · B. 서울)", size=13.8, gap=0, bw=354)
f.head("H　써 보기", 21, OLIVE, 5)
MODELO = ("12월 첫 주 토요일은 일찍 시작해요. "
          "아침에는 김장김치와 밥을 먹어요. 김장김치가 맛있어요. "
          "점심에는 친구와 만나 따뜻한 음료를 마셔요. "
          "오후에는 백화점 앞 크리스마스 트리를 보러 가요. "
          "불빛이 켜지면 거리가 환해져요. "
          "저녁에는 가족과 함께 파이널B 경기를 봐요. "
          "경기 뒤에는 가족과 따뜻한 차를 마셔요. "
          "밤에는 집에서 AAA 무대를 봐요. "
          "토요일 하루는 바쁘지만 즐거워요.")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"쓰기 문제예요 (정답은 하나가 아니에요). 아래에 {NCHARS}자의 예가 있어요.")
f.ex("B1", "Escribir", "(tarea abierta — texto modelo abajo)", f"Texto modelo en la sección H de esta página ({NCHARS} caracteres)",
     "「12월 첫 주의 하루」에 대해 150~200자로 쓰세요. 최종전, 크리스마스, 김장 중에서 하나를 고르세요.", instr="Escribir", size=13.8, gap=0)
f.para("예: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

# ---- P8 photo (P8 gets a PD image) ----
pix, piy = COLX[3], f.y + 16
image(p, "kimchi-making.jpg", pix, piy, CW, 220)
cy8 = caption(p, pix, piy + 220, CW,
        "김치를 담그는 손. 김장철에 찍은 사진이에요.",
        "사진: Anattadairy — CC0 (Wikimedia Commons) · 자료 사진")
print("P8 photo ends", cy8, "flow ended col", f.ci, "y", f.y)

# ================= 답 =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "답　Soluciones — por página; busca tu número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Cada ejercicio tiene una nota breve en español　✓ = ejercicio de escritura con texto modelo", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제{pg}면 —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Escribir":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.3, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-siheom.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model chars:", NCHARS)
