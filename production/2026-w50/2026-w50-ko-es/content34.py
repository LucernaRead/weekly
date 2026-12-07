# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · 문화 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("문화　Cultura", "Lucerna", "레벨 A2→B1　빛 축제와 마지막 전시　Festival de luces y última exposición")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("서울의 겨울이 켜져요 — 빛 축제 걷기 코스", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2→B1")
f.para("서울윈터페스티벌은 12월 11일 금요일부터 내년 1월 31일까지 52일 동안 열려요. 주제는 '판타지아 서울'이에요. 서울의 밤에 불빛이 켜져요. 광화문광장, 청계천, 서울광장, DDP, 보신각, 뚝섬한강공원에서 열려요.")
f.para("광화문에서 시작해요. 서울라이트 광화문은 12월 11일부터 내년 1월 10일까지 열려요. 주제는 '윤슬, 시간의 수면'이에요. 광화문 마켓도 같은 기간에 열려요. 청계천으로 걸어가면 서울빛초롱축제가 있어요. 12월 11일부터 내년 1월 31일까지, 청계광장에서 삼일교까지 약 1.2km예요. 저녁 6시부터 밤 11시까지 등불을 볼 수 있어요. DDP에서는 서울라이트 DDP가 12월 11일부터 내년 1월 31일까지 열려요.", w=424)
f.para("끝나는 축제도 있어요. 세계적인 아트·테크 페스티벌 '언폴드엑스 2026'은 12월 9일 수요일이 마지막 날이에요. 11월 26일부터 12월 9일까지 14일 동안 문화역서울284에서 열리고 있어요. 주제는 '리얼리티 체크(Reality Check)'예요. 8개국 28팀이 29점을 보여 줘요. 무료예요. 예약이 필요 없어요. 오전 11시부터 오후 7시까지 볼 수 있어요.")
f.para("영화 소식도 있어요. 영화 '청어'는 12월 9일 수요일에 개봉해요. 11월 30일에는 롯데시네마 월드타워에서 제작보고회가 열렸어요. 12월 2일에는 '내일의 민재'와 '러브 와이파이 궁'이, 12월 3일에는 짱구 극장판이 개봉했어요. 12월 5일에는 '아기상어 크리스마스 스페셜'이 개봉했어요.")
f.gloss("불빛 = luces · 등불 = farolillo · 마지막 = último · 개봉 = estrenarse (una película)")
f.head("서울콘과 제야의 종", 25)
f.para("서울콘은 12월 29일부터 내년 1월 1일까지 열려요. 제야의 종 타종행사는 12월 31일부터 내년 1월 1일까지예요. 서울광장 스케이트장은 12월 18일부터 내년 2월 9일까지 탈 수 있어요.")
f.gloss("타종 = toque de campanas")
f.head("12월 영화, 무엇을 볼까요", 25)
f.para("12월에는 가족 영화가 많아요. 짱구 극장판은 아이와 어른이 함께 볼 수 있어요. 아기상어 크리스마스 스페셜도 아이들이 좋아해요.")
f.para("12월 16일 수요일에는 '듄: 파트 3'과 '어벤져스: 둠스데이'가 같은 날 개봉해요. 이번 주에는 아직 볼 수 없어요. 다음 주 신문에서 전해요.")
f.gloss("함께 = juntos · 다음 주 = la semana que viene")
f.head("크리스마스 마켓에서", 25)
f.para("크리스마스 마켓에서는 따뜻한 음료를 마시고 작은 선물을 사요. 크리스마스는 12월 25일이에요. 마켓에 가기 전에 예약이 필요한지 확인하세요. 주말에는 사람이 많아요.")
f.gloss("음료 = bebida · 선물 = regalo")
f.box("12월 문화 달력　Calendario cultural", [
    ("12월 9일 — 언폴드엑스 마지막 날", "serif", False, INK, 20, 1.35),
    ("12월 9일 — 영화 '청어' 개봉", "serif", False, INK, 20, 1.35),
    ("12월 11일 — 서울윈터페스티벌 개막", "serif", False, INK, 20, 1.35),
    ("12월 12일 — 통합 개막식 18:00", "serif", False, INK, 20, 1.35),
    ("12월 16일 — 영화 두 편 개봉 (예정)", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: christmas image + facts + 당신
ix = COLX[3]
image(p, "christmas.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "여의도순복음교회 앞의 크리스마스 트리와 불빛. 2016년 12월에 찍은 사진이에요.",
              "사진: Striker9498 — CC0 (Wikimedia Commons) · 자료 사진")
facts = ["서울라이트 광화문: 12월 11일~내년 1월 10일",
         "서울빛초롱축제: 12월 11일~내년 1월 31일",
         "언폴드엑스: 12월 9일 마지막 날",
         "청어: 12월 9일 개봉"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "크리스마스 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 빛 축제에서 보고 싶은 것은 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44 - 60)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Qué es lo que más quieres ver en el festival de luces? Escribe dos frases en coreano y envíalas.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44 - 60, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Qué es lo que más quieres ver en el festival de luces? Escribe dos frases en coreano y envíalas.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Ejercicios p. 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la p. 8　Los niveles pueden mezclarse; busca por número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　이해", 25)
e.glossline("3면의 글을 읽고 맞는 답을 고르세요.")
e.ex("A2", "Opción múltiple", "A", "El Festival de Invierno de Seúl abre el 11 de diciembre",
     "서울윈터페스티벌은 언제 열려요? A. 12월 11일 · B. 11월 26일 · C. 12월 25일", size=20, gap=7)
e.ex("A2", "Opción múltiple", "B", "El Festival de Farolillos de Seúl es en Cheonggyecheon",
     "서울빛초롱축제는 어디에서 열려요? A. 광화문광장 · B. 청계천 · C. 서울광장", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "Unfold X termina el 9 de diciembre",
     "언폴드엑스는 언제 끝나요? A. 12월 11일 · B. 12월 9일 · C. 11월 26일", size=20, gap=7)
e.ex("A2", "Opción múltiple", "A", "La película 《청어》 se estrena el 9 de diciembre",
     "영화 '청어'는 언제 개봉해요? A. 12월 9일 · B. 12월 3일 · C. 12월 2일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "La pista de hielo de la plaza de Seúl abre el 18 de diciembre",
     "서울광장 스케이트장은 언제부터 탈 수 있어요? A. 12월 11일 · B. 12월 18일 · C. 12월 31일", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("A2", "Completar", "11", "El Festival de Invierno de Seúl abre el 11 de diciembre",
     "서울윈터페스티벌은 12월 ___일에 열려요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "6", "Festival de farolillos desde las 18:00",
     "서울빛초롱축제는 저녁 ___시부터 볼 수 있어요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "11", "Unfold X empieza el 26 de noviembre",
     "언폴드엑스는 ___월 26일에 시작돼요.", instr="Completar", size=20, gap=7)
e.ex("A2", "Completar", "9", "La película 《청어》 se estrena el 9 de diciembre",
     "영화 '청어'는 12월 ___일에 개봉해요.", instr="Completar", size=20, gap=7)
e.ex("A2", "Completar", "25", "Navidad es el 25 de diciembre",
     "크리스마스는 12월 ___일이에요.", instr="Completar", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("3면의 숫자와 날짜로 답하세요.")
e.ex("A2", "Completar", "52", "Festival de Invierno de Seúl: 52 días",
     "서울윈터페스티벌은 ___일 동안 열려요.", instr="Completar", size=20, gap=7)
e.ex("A2", "Completar", "1.2", "Recorrido de farolillos: unos 1,2 km",
     "서울빛초롱축제는 약 ___km예요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "14", "Unfold X dura 14 días",
     "언폴드엑스는 ___일 동안 열려요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "29", "SeoulCon empieza el 29 de diciembre",
     "서울콘은 12월 ___일부터 열려요.", instr="Completar", size=20, gap=7)
e.head("D　짝 맞추기", 25)
e.match_set("A2", "Relacionar",
            ["서울라이트 광화문", "서울빛초롱축제", "언폴드엑스", "청어"],
            ["12월 9일에 개봉해요",
             "12월 11일~내년 1월 10일, 광화문",
             "12월 9일이 마지막 날이에요",
             "12월 11일~내년 1월 31일, 청계천"],
            ["b", "d", "c", "a"],
            ["서울라이트 광화문 = 11 dic. – 10 ene. próximo b", "서울빛초롱축제 = del 11 de diciembre al 31 de enero próximo, Cheonggyecheon d", "언폴드엑스 = último día el 9 de diciembre c", "청어 = se estrena el 9 de diciembre a"],
            instr="Relacionar palabras y notas", narrow={3: 340})
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-munhwa.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · 스포츠 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("스포츠　Deporte", "Lucerna", "레벨 B1　축구, 마지막까지　El fútbol, hasta el final")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("축구, 마지막까지 — 최종전 결과와 승강전", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("K리그1 최종전이 12월 5일 토요일과 6일 일요일에 열렸어요. 파이널B는 토요일, 파이널A는 일요일에 열렸어요. 두 날 모두 세 경기가 오후 2시에 동시에 시작했어요. FC서울은 이미 일곱 번째 우승을 확정했어요. 최종전에서는 최종 순위가 정해졌어요.")
f.box("최종전 결과", [
    ("12월 5일 파이널B — 안양 1-0 광주, 제주 3-0 부천, 김천 4-1 포항", "serif", False, INK, 20, 1.35),
    ("파이널B 최종 순위 — 제주 7위(54점), 안양 8위(53점), 포항 9위(45점), 김천 10위(44점), 부천 11위(33점), 광주 12위(29점)", "serif", False, INK, 20, 1.35),
    ("12월 6일 파이널A — 대전 3-1 울산, 강원 1-1 FC서울, 전북 2-1 인천", "serif", False, INK, 20, 1.35),
    ("파이널A 최종 순위 — FC서울 1위(74점), 대전 2위(59점), 울산 3위(57점), 강원 4위(55점·50득점), 전북 5위(55점·49득점), 인천 6위(52점)", "serif", False, INK, 20, 1.35),
    ("ACL — 서울·대전 본선 진출권 확정; 울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요", "serif", False, INK, 20, 1.35),
    ("광주 잔류 — 승강 플레이오프 뒤에 정해져요", "serif", False, INK, 20, 1.35),
])
f.gloss("진출권 = plaza de clasificación · 잔류 = permanencia · 동시 = al mismo tiempo · 확정 = confirmar")
f.head("승강 플레이오프 — 아직 끝나지 않았어요", 25)
f.para("승강 플레이오프는 아직 끝나지 않았어요. 1차전은 12월 9일 수요일 오후 7시에 서울 이랜드의 홈구장에서 열려요. 2차전은 12월 12일 토요일 오후 2시 광주월드컵경기장에서 열려요. 광주FC가 서울 이랜드와 만나요. 서울 이랜드는 12월 5일 K리그2 플레이오프 결승에서 대구FC에 2대 0으로 졌어요. 대구FC는 1년 만에 K리그1으로 돌아가요.")
f.head("대관식 — 11월 28일, 서울의 밤", 25)
f.para("11월 28일 토요일, FC서울이 대전하나시티즌을 4대 1로 이겼어요. 서울월드컵경기장에서 열린 홈 경기였어요. 관중 27,477명이 봤어요. 손정범이 2골을 넣었어요. FC서울은 2016년 이후 10년 만의 우승이에요. 통산 일곱 번째 우승이에요. 33라운드에 이미 우승을 확정했어요.")
f.gloss("대관식 = coronación · 관중 = público · 통산 = en total")
f.head("왜 모든 경기를 같은 시간에 할까요", 25)
f.para("다른 경기 결과를 보고 경기하면 안 되기 때문이에요. 그래서 최종전은 모두 동시에 시작해요.")
f.gloss("결과 = resultado")
f.end_report()

# ---- fixtures diagram (cols 0-2) ----
ly = 1210
p.text(MX, ly + 26, "12월의 축구 일정　El fútbol de diciembre", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
steps = [
    ("12월 5일", "파이널B 최종전\n오후 2시 동시 시작"),
    ("12월 6일", "파이널A 최종전\n오후 2시 동시 시작"),
    ("12월 9일", "승강 1차전\n오후 7시, K2 팀 홈"),
    ("12월 12일", "승강 2차전\n광주월드컵경기장"),
]
bw, bh, by0 = 315, 150, ly + 58
for i, (t, d) in enumerate(steps):
    x0 = MX + i * (bw + 15)
    p.rect(x0, by0, bw, bh, fill=PAPER if i != 3 else BOX, stroke=OLIVE if i == 3 else LINE, sw=1.6 if i == 3 else 1.2)
    p.text(x0 + bw / 2, by0 + 40, t, 24, "sans", True, OLIVE, anchor="middle")
    for j, ln in enumerate(d.split("\n")):
        p.text(x0 + bw / 2, by0 + 76 + j * 28, ln, 20, "serif", False, INK, anchor="middle")
p.para(MX, by0 + bh + 34, "위 그림은 12월의 축구 일정이에요. 결과는 경기 뒤에 나와요.", 20.5, "serif", False, GREY, 1323.5, 1.4)

# col 3: soccer image + calendar facts
ix = COLX[3]
image(p, "soccer.jpg", ix, 200, CW, 240)
cy3 = caption(p, ix, 440, CW, "20세기 초 미국의 축구팀.",
              "사진: Bain News Service — Public domain (Wikimedia Commons) · 자료 사진")
facts = ["최종전 파이널B: 12월 5일",
         "최종전 파이널A: 12월 6일",
         "FC서울: 일곱 번째 우승",
         "승강 2차전: 12월 12일"]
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
e.ex("B1", "Opción múltiple", "A", "Final B el 5 de diciembre",
     "파이널B 최종전은 언제 열렸어요? A. 12월 5일 · B. 12월 6일 · C. 11월 28일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "Final A el 6 de diciembre",
     "파이널A 최종전은 언제 열렸어요? A. 12월 5일 · B. 12월 6일 · C. 12월 9일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "A", "Seúl gana a Daejeon 4-1",
     "FC서울은 대전을 몇 대 몇으로 이겼어요? A. 4대 1 · B. 2대 0 · C. 1대 0", size=20, gap=7)
e.ex("B1", "Opción múltiple", "A", "Coronación ante 27.477 espectadores",
     "대관식 관중은 몇 명이었어요? A. 27,477명 · B. 10만 명 · C. 7,477명", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "Promoción, vuelta en el Estadio Mundialista de Gwangju",
     "승강 2차전은 어디에서 열려요? A. 제주월드컵경기장 · B. 광주월드컵경기장 · C. 서울월드컵경기장", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "Completar", "5", "Final B el 5 de diciembre",
     "파이널B 최종전은 12월 ___일에 열렸어요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "6", "Final A el 6 de diciembre",
     "파이널A 최종전은 12월 ___일에 열렸어요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "9", "Promoción, ida el 9 de diciembre",
     "승강 1차전은 12월 ___일에 열려요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "12", "Promoción, vuelta el 12 de diciembre",
     "승강 2차전은 12월 ___일에 열려요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "2", "Son Jung-beom marca 2 goles",
     "손정범은 ___골을 넣었어요.", instr="Completar", size=20, gap=7)
e.head("C　문장 바꾸기", 25)
e.glossline("문장을 과거형으로 바꾸세요. 바꾼 문장은 모두 이 신문에 나온 일이에요.")
e.ex("B1", "Transformar", "서울이 대전을 이겼어요.", "이기다 en pasado: 이겼어요",
     "서울이 대전을 이겨요. → ___", instr="Reformular", size=20, gap=7)
e.ex("B1", "Transformar", "손정범이 2골을 넣었어요.", "넣다 en pasado: 넣었어요",
     "손정범이 2골을 넣어요. → ___", instr="Reformular", size=20, gap=7)
e.ex("B1", "Transformar", "서울이 우승을 확정했어요.", "확정하다 en pasado: 확정했어요",
     "서울이 우승을 확정해요. → ___", instr="Reformular", size=20, gap=7)
e.ex("B1", "Transformar", "최종전이 동시에 시작했어요.", "시작하다 en pasado: 시작했어요",
     "최종전이 동시에 시작해요. → ___", instr="Reformular", size=20, gap=7)
e.match_set("B1", "Relacionar",
            ["파이널B", "파이널A", "승강 1차전", "승강 2차전"],
            ["12월 12일, 광주월드컵경기장",
             "12월 5일, 하위 6개 팀의 싸움",
             "12월 9일, K리그2 팀의 홈구장",
             "12월 6일, 상위 6개 팀의 싸움"],
            ["b", "d", "c", "a"],
            ["파이널B = 5 de diciembre, los seis últimos b", "파이널A = 6 de diciembre, los seis primeros d", "승강 1차전 = 9 de diciembre, en casa del equipo de K2 c", "승강 2차전 = 12 dic., Estadio Mundialista de Gwangju a"],
            instr="Relacionar palabras y notas", head="D　짝 맞추기")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-seupocheu.svg")
print("P4 saved, exercises so far:", len(REG))
