# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · 문화 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("문화　Cultura", "Lucerna", "레벨 A2→B1　크리스마스와 언폴드엑스　Navidad y Unfold X")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("12월의 서울 — 백화점 크리스마스와 언폴드엑스", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2→B1")
f.para("12월이 되면 서울 곳곳에 불빛이 켜져요. 백화점 앞에는 크리스마스 트리가 서 있어요. 신세계백화점 명동본점 외벽에서는 11월 6일부터 내년 1월 31일까지 매일 저녁 5시부터 밤 12시까지 크리스마스 영상을 보여 줘요. 롯데백화점 본점 앞 불빛 거리는 10월 30일에 이미 켜졌어요. 더현대 서울의 H 빌리지는 11월 10일에 열렸어요. 롯데타운 크리스마스 마켓은 11월 19일부터 내년 1월 3일까지 열려요. 예약이 필요해요.")
f.para("서울시가 여는 서울윈터페스티벌은 아직 열리지 않았어요. 서울윈터페스티벌은 12월 11일 금요일에 열려요. 내년 1월 31일까지 이어져요. 청계천 서울빛초롱축제에서는 저녁 6시부터 밤 11시까지 등불을 볼 수 있어요. 광화문 마켓은 12월 11일부터 내년 1월 10일까지 열려요. 서울광장 스케이트장은 12월 18일부터 탈 수 있어요. 한 시간에 1,000원이에요. 크리스마스인 12월 25일 금요일은 공휴일이에요.", w=424)
f.para("새로운 축제도 열리고 있어요. 세계적인 아트·테크 페스티벌 '언폴드엑스 2026'은 11월 26일부터 12월 9일까지 문화역서울284에서 열려요. 주제는 '리얼리티 체크(Reality Check)'예요. 가을의 끝자락을 예술과 함께 보내는 2주일이에요.")
f.para("영화 소식도 있어요. 극장판 '짱구는 못말려: 기기괴괴! 나의 요괴 바캉스'는 12월 3일 목요일에 개봉해요. 12월 2일 수요일에는 한국 영화 네 편이 같은 날 개봉해요. '러브 와이파이 궁', '머지않아, 이별입니다', '완벽한 초대', '내일의 민재'예요. '아기상어 크리스마스 스페셜: 산타 선발 대회'는 12월 5일 토요일에 개봉해요.")
f.gloss("불빛 = luces · 끝자락 = el final · 개봉 = estreno (de una película) · 예약 = reserva")
f.head("빅뱅, 20주년 신곡 '기립'", 25)
f.para("빅뱅이 11월 20일 금요일 오후 2시에 디지털 싱글 '기립'을 깜짝 발매했어요. 8월에 나온 'BiiiG' 이후 3개월 만의 신곡이에요. 20주년 월드투어도 이어지고 있어요. 20개 도시에서 41회 공연을 해요. 로스앤젤레스 공연이 새로 추가됐어요.")
f.gloss("깜짝 = sorpresa · 추가 = adicional")
f.head("12월 영화, 무엇을 볼까요", 25)
f.para("12월에는 가족 영화가 많아요. 짱구 극장판은 아이와 어른이 함께 볼 수 있어요. 아기상어 크리스마스 스페셜도 아이들이 좋아해요.")
f.para("마블 영화 '어벤져스: 둠스데이'는 12월 16일에 개봉해요. 이번 주에는 아직 볼 수 없어요. 다음 주 신문에서 전해요.")
f.gloss("함께 = juntos · 다음 주 = la semana que viene")
f.head("크리스마스 마켓에서", 25)
f.para("크리스마스 마켓에서는 따뜻한 음료를 마시고 작은 선물을 사요. 마켓에 가기 전에 예약이 필요한지 확인하세요. 주말에는 사람이 많아요.")
f.gloss("음료 = bebida · 선물 = regalo")
f.box("12월 문화 달력　Calendario cultural", [
    ("11월 26일~12월 9일 — 언폴드엑스 2026 (문화역서울284)", "serif", False, INK, 20, 1.35),
    ("12월 2일 — 한국 영화 4편 같은 날 개봉", "serif", False, INK, 20, 1.35),
    ("12월 3일 — 짱구 극장판 개봉", "serif", False, INK, 20, 1.35),
    ("12월 5일 — 아기상어 크리스마스 스페셜 개봉", "serif", False, INK, 20, 1.35),
    ("12월 11일 — 서울윈터페스티벌 개막 (예정)", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: christmas image + facts + 당신
ix = COLX[3]
image(p, "christmas.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "여의도순복음교회 앞의 크리스마스 트리와 불빛. 2016년 12월에 찍은 사진이에요.",
              "사진: Striker9498 — CC0 (Wikimedia Commons) · 자료 사진")
facts = ["신세계 영상: 11월 6일~내년 1월 31일",
         "롯데타운 마켓: 11월 19일~내년 1월 3일",
         "윈터페스티벌: 12월 11일 개막 (예정)",
         "짱구 극장판: 12월 3일 개봉"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "크리스마스 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 크리스마스에 보고 싶은 것은 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44 - 60)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Qué es lo que más quieres ver en Navidad? Escribe dos frases en coreano y envíalas.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44 - 60, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Qué es lo que más quieres ver en Navidad? Escribe dos frases en coreano y envíalas.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Ejercicios p. 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la p. 8　Los niveles pueden mezclarse; busca por número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　이해", 25)
e.glossline("3면의 글을 읽고 맞는 답을 고르세요.")
e.ex("A2", "Opción múltiple", "A", "Unfold X, del 26 de nov. al 9 de dic.",
     "언폴드엑스는 언제예요? A. 11월 26일부터 · B. 11월 20일부터 · C. 12월 11일부터", size=20, gap=7)
e.ex("A2", "Opción múltiple", "B", "Festival de Invierno de Seúl, inauguración el 11 de diciembre",
     "서울윈터페스티벌은 언제 열려요? A. 11월 26일 · B. 12월 11일 · C. 12월 25일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "A", "Película de Shin-chan, estreno el 3 de diciembre",
     "짱구 극장판은 언제 개봉해요? A. 12월 3일 · B. 12월 2일 · C. 12월 5일", size=20, gap=7)
e.ex("A2", "Opción múltiple", "B", "La nueva canción de BIGBANG se llama 《기립》",
     "빅뱅의 새 노래 이름은 뭐예요? A. BiiiG · B. 기립 · C. 둠스데이", size=20, gap=7)
e.ex("B1", "Opción múltiple", "A", "Mercado navideño de Lotte Town: reserva obligatoria",
     "롯데타운 크리스마스 마켓에 가려면 뭐가 필요해요? A. 예약 · B. 수험표 · C. 여권", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("A2", "Completar", "크리스마스", "Navidad, el 25 de diciembre, es festivo",
     "12월 25일 ___는 공휴일이에요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "11", "Festival de Invierno de Seúl, inauguración el 11 de diciembre",
     "서울윈터페스티벌은 12월 ___일에 열려요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "3", "Película de Shin-chan, estreno el 3 de diciembre",
     "짱구 극장판은 12월 ___일에 개봉해요.", instr="Completar", size=20, gap=7)
e.ex("A2", "Completar", "기립", "《기립》 de BIGBANG, lanzado el 20 de noviembre",
     "빅뱅의 새 노래는 '___'이에요.", instr="Completar", size=20, gap=7)
e.ex("A2", "Completar", "25", "Navidad es el 25 de diciembre",
     "크리스마스는 12월 ___일이에요.", instr="Completar", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("3면의 숫자와 날짜로 답하세요.")
e.ex("A2", "Completar", "26", "Unfold X empieza el 26 de nov.",
     "언폴드엑스는 11월 ___일에 시작돼요.", instr="Completar", size=20, gap=7)
e.ex("A2", "Completar", "4", "Cuatro películas coreanas se estrenan el 2 de diciembre",
     "12월 2일에는 한국 영화 ___편이 개봉해요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "20", "Nueva canción de BIGBANG, lanzada el 20 de noviembre",
     "빅뱅의 새 노래는 11월 ___일에 나왔어요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "41", "Gira del 20.º aniversario de BIGBANG: 41 conciertos",
     "빅뱅 20주년 투어는 ___회 공연을 해요.", instr="Completar", size=20, gap=7)
e.head("D　짝 맞추기", 25)
e.match_set("A2", "Relacionar",
            ["언폴드엑스", "신세계백화점", "짱구", "빅뱅"],
            ["12월 3일에 극장판이 개봉해요",
             "11월 26일~12월 9일, 문화역서울284",
             "11월 20일에 신곡 '기립'을 냈어요",
             "명동본점 외벽에서 크리스마스 영상을 보여 줘요"],
            ["b", "d", "a", "c"],
            ["언폴드엑스 = del 26 de noviembre al 9 de diciembre b", "신세계백화점 = vídeo navideño en la fachada de Myeongdong d", "짱구 = película estrenada el 3 de diciembre a", "빅뱅 = nueva canción 《기립》 el 20 de noviembre c"],
            instr="Relacionar palabras y notas", narrow={3: 340})
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-munhwa.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · 스포츠 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("스포츠　Deporte", "Lucerna", "레벨 B1　K리그 최종전　La final de la K League")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("K리그 최종전 — 12월 5일과 6일, 순위가 정해져요", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("K리그1 최종전이 열려요. 파이널B는 12월 5일 토요일, 파이널A는 12월 6일 일요일에 열려요. 두 날 모두 세 경기가 오후 2시에 동시에 시작해요. 12월 5일과 6일에 최종전이 열리고, 순위가 정해져요. FC서울은 이미 일곱 번째 우승을 확정했어요. 최종전에서는 아시아 챔피언스리그 진출권과 다음 시즌 1부 잔류가 정해져요.")
f.para("파이널B는 하위 6개 팀의 싸움이에요. 12월 5일 토요일 오후 2시에 제주와 부천이 제주월드컵경기장에서 만나요. 안양과 광주는 안양종합운동장에서, 김천과 포항은 김천종합운동장에서 만나요. 세 경기가 같은 시간에 열려요.")
f.para("파이널A는 상위 6개 팀의 싸움이에요. 12월 6일 일요일 오후 2시에 대전과 울산이 대전월드컵경기장에서 만나요. 강원과 서울은 강릉하이원아레나에서, 전북과 인천은 전주월드컵경기장에서 만나요. 이긴 팀은 승점 3점을 얻어요.", w=384)
f.para("왜 모든 경기를 같은 시간에 할까요? 다른 경기 결과를 보고 경기하면 안 되기 때문이에요. 그래서 최종전은 모두 동시에 시작해요. 승강 플레이오프 날짜는 아직 발표되지 않았어요. 발표가 나오면 다음 주 신문에서 전해요.")
f.gloss("진출권 = clasificación · 잔류 = permanencia · 동시에 = al mismo tiempo · 확정 = confirmado")
f.head("최종전 전에 — 37라운드", 25)
f.para("37라운드는 11월 28일 토요일과 29일 일요일에 열려요. 28일에는 서울과 대전이 서울월드컵경기장에서 만나요. 29일에는 울산과 전북이 울산문수축구경기장에서 만나요. 37라운드 결과는 최종전을 앞두고 중요해요. 결과는 경기 뒤에 나와요.")
f.gloss("앞두고 = por delante · 결과 = resultado")
f.head("삼성, 12년 만의 우승", 25)
f.para("야구 소식도 있어요. 삼성 라이온즈가 11월 8일 대구에서 kt wiz를 꺾고 한국시리즈에서 우승했어요. 5차전 12대 1 승리로 4승 1패를 만들었어요. 2014년 이후 12년 만의 우승이에요. 통산 아홉 번째 우승이에요. 최우수선수는 구자욱이에요. 타율 0.500, 20타수 10안타를 기록했어요. 기자단 97표 가운데 72표를 받았어요. 박진만 감독은 감독으로 첫 우승을 했어요.")
f.para("같은 날 수원 삼성도 웃었어요. 용인FC를 2대 0으로 이겨 2027 시즌 K리그1 복귀를 확정했어요.")
f.gloss("꺾다 = vencer · 통산 = en total · 복귀 = regreso")
f.end_report()

# ---- fixtures diagram (cols 0-2) ----
ly = 1210
p.text(MX, ly + 26, "38라운드 최종전 대진　Enfrentamientos de la jornada 38 final", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
steps = [
    ("12월 5일", "제주와 부천\n제주월드컵경기장"),
    ("12월 5일", "안양과 광주\n안양종합운동장"),
    ("12월 5일", "김천과 포항\n김천종합운동장"),
    ("12월 6일", "대전과 울산\n대전월드컵경기장"),
    ("12월 6일", "강원과 서울\n강릉하이원아레나"),
    ("12월 6일", "전북과 인천\n전주월드컵경기장"),
]
bw, bh, by0 = 210, 150, ly + 58
for i, (t, d) in enumerate(steps):
    x0 = MX + i * (bw + 12)
    p.rect(x0, by0, bw, bh, fill=PAPER if i != 3 else BOX, stroke=OLIVE if i == 3 else LINE, sw=1.6 if i == 3 else 1.2)
    p.text(x0 + bw / 2, by0 + 40, t, 24, "sans", True, OLIVE, anchor="middle")
    for j, ln in enumerate(d.split("\n")):
        p.text(x0 + bw / 2, by0 + 76 + j * 28, ln, 20, "serif", False, INK, anchor="middle")
p.para(MX, by0 + bh + 34, "위 그림은 38라운드 최종전 대진이에요. 결과는 경기 뒤에 나와요.", 20.5, "serif", False, GREY, 1323.5, 1.4)

# col 3: soccer image + calendar facts
ix = COLX[3]
image(p, "soccer.jpg", ix, 200, CW, 240)
cy3 = caption(p, ix, 440, CW, "20세기 초 미국의 축구팀.",
              "사진: Bain News Service — Public domain (Wikimedia Commons)")
facts = ["최종전 파이널B: 12월 5일",
         "최종전 파이널A: 12월 6일",
         "FC서울: 일곱 번째 우승",
         "승강 PO 날짜: 아직 미발표"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "K리그 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

# ---- P4 exercises ----
ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Ejercicios p. 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la p. 8　Los niveles pueden mezclarse; busca por número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　이해", 25)
e.glossline("4면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B1", "Opción múltiple", "A", "Es el 7.º título anticipado de Seúl",
     "FC서울의 우승은 몇 번째예요? A. 일곱 번째 · B. 다섯 번째 · C. 아홉 번째", size=20, gap=7)
e.ex("B1", "Opción múltiple", "C", "Final B, 5 de diciembre",
     "파이널B 최종전은 언제예요? A. 12월 6일 · B. 11월 28일 · C. 12월 5일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "Final A, 6 de diciembre, Daejeon–Ulsan en el Estadio Mundialista de Daejeon",
     "파이널A 최종전은 언제, 어디에서 열려요? A. 12월 5일 제주 · B. 12월 6일 대전월드컵경기장 · C. 12월 5일 강릉", size=20, gap=7)
e.ex("B1", "Opción múltiple", "A", "Primer título de Samsung en 12 años",
     "삼성의 한국시리즈 우승은 몇 년 만이에요? A. 12년 만 · B. 5년 만 · C. 7년 만", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "MVP: Koo Ja-wook",
     "한국시리즈 최우수선수는 누구예요? A. 박진만 · B. 구자욱 · C. 김천", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "Completar", "5", "Final B, 5 de diciembre",
     "파이널B 최종전은 12월 ___일이에요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "6", "Final A, 6 de diciembre",
     "파이널A 최종전은 12월 ___일이에요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "대전", "Daejeon–Ulsan, 6 de diciembre",
     "12월 6일에는 ___과 울산이 만나요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "12", "Samsung volvió a ganar después de 12 años",
     "삼성은 2014년 이후 ___년 만에 우승했어요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "9", "9.º título de Samsung",
     "삼성의 우승은 통산 ___번째예요.", instr="Completar", size=20, gap=7)
e.head("C　문장 바꾸기", 25)
e.glossline("문장을 과거형으로 바꾸세요. 바꾼 문장은 모두 이 신문에 나온 일이에요.")
e.ex("B1", "Transformar", "서울이 조기 우승을 확정했어요.", "확정하다: pasado 확정했어요",
     "서울이 조기 우승을 확정해요. → ___", instr="Reformular", size=20, gap=7)
e.ex("B1", "Transformar", "삼성이 kt wiz를 꺾었어요.", "Pasado de 꺾다: 꺾었어요",
     "삼성이 kt wiz를 꺾어요. → ___", instr="Reformular", size=20, gap=7)
e.ex("B1", "Transformar", "삼성이 4승 1패로 우승했어요.", "우승하다: pasado 우승했어요",
     "삼성이 4승 1패로 우승해요. → ___", instr="Reformular", size=20, gap=7)
e.ex("B1", "Transformar", "수원 삼성이 K리그1 복귀를 확정했어요.", "확정하다: pasado 확정했어요",
     "수원 삼성이 K리그1 복귀를 확정해요. → ___", instr="Reformular", size=20, gap=7)
e.match_set("B1", "Relacionar",
            ["파이널A", "파이널B", "한국시리즈", "승강 플레이오프"],
            ["삼성이 kt를 4승 1패로 이겼어요",
             "하위 6개 팀이 잔류를 두고 싸워요",
             "상위 6개 팀이 ACL 진출권을 두고 싸워요",
             "날짜가 아직 발표되지 않았어요"],
            ["c", "b", "a", "d"],
            ["파이널A = los 6 de arriba pelean por una plaza en la ACL c", "파이널B = los seis últimos luchan por la permanencia b", "한국시리즈 = Samsung 4-1 a", "승강 플레이오프 = fechas aún sin anunciar d"],
            instr="Relacionar palabras y notas", head="D　짝 맞추기")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-seupocheu.svg")
print("P4 saved, exercises so far:", len(REG))
