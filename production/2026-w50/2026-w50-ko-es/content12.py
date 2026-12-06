# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · 표지 (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 7　제7호", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "매주 한국어로　Un número cada semana　한국 사람이 읽는 한국어를 읽어요", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026년 12월 7일(월) ~ 12월 13일(일)", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "한국어판　VOL.7　수능 성적　윈터페스티벌　스키", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "한국어를 배우는 사람을 위한 주간 신문 — 진짜 한국을, 한국어로", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "12월 11일 금요일 — 네 가지 소식이 한 번에", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "수능 성적표가 나와요. 서울의 겨울 불빛도 켜져요.", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "12월 11일", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "금요일　수능 성적과 윈터페스티벌", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 580
p.text(MX, hy + 26, "톱 뉴스　En portada", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "12월 11일 금요일, 네 가지 소식이 한 번에", 56, "serif", True, INK, 1323.5, 1.06)
p.text(MX, hy + 24, "수능 성적표가 나와요. 한능검 결과도 같은 날 나와요. 서울윈터페스티벌이 열려요", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 26, "Lucerna 편집부　읽기 레벨: A2", 17, "sans", False, GREY)
hy += 40
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.lead_para("12월 11일 금요일은 바쁜 날이에요. 아침에는 수험생이 성적표를 받아요. 오전 10시에는 한능검 결과도 나와요. 저녁에는 서울윈터페스티벌이 열려요. 원주 오크밸리 스키장도 이날 문을 열 예정이에요. 네 가지 소식이 한 번에 와요.", 24)
f.para("성적표 받는 법부터 봐요. 재학생은 학교에서 당일에 성적표를 받아요. 졸업생과 검정고시 합격자는 온라인으로 오전 9시부터 발급받아요. 재학생은 온라인으로 오후 2시부터, 성적증명서는 오후 6시부터 발급받아요. 온라인 발급은 2027년 1월 7일 오후 6시까지예요. 정시 원서접수는 2027년 1월 4일부터 7일까지예요.", 24)
f.para("한능검 결과도 같은 날 나와요. 11월 28일 토요일에 본 제81회 한능검 결과는 12월 11일 금요일 오전 10시에 발표돼요. 심화 1급은 80점 이상, 2급은 70점 이상, 3급은 60점 이상이에요. 이의신청 심의 결과는 12월 7일 월요일 오후 4시에 나와요. 2027년부터 9급 공무원 한국사 과목은 한능검 3급 이상으로 바뀌어요.", 24)
f.para("서울의 겨울도 켜져요. 서울윈터페스티벌은 12월 11일 금요일부터 내년 1월 31일까지 52일 동안 열려요. 주제는 '판타지아 서울'이에요. 광화문광장, 청계천, 서울광장, DDP, 보신각, 뚝섬한강공원에서 열려요. 통합 개막식은 12월 12일 토요일 오후 6시 광화문광장에서 열려요.", 24)
f.para("스키 소식도 있어요. 오크밸리는 12월 11일 개장 예정이에요. 곤지암은 12월 둘째 주를 목표로 해요. 크리스마스 마켓 예약도 있어요. 롯데타운 마켓 3차 예약은 12월 7일 월요일 오후 2시에 열려요. 자세한 이야기는 2면에 있어요.", 24)
f.gloss("성적표 = boletín de notas · 발급 = expedir, emitir · 개막 = apertura · 예정 = previsto")
f.box("숫자로 보는 금요일　Viernes en cifras", [
    ("11 — 12월 11일 금요일, 네 가지 소식이 와요", "serif", False, INK, 20, 1.35),
    ("10 — 한능검 결과는 오전 10시에 나와요", "serif", False, INK, 20, 1.35),
    ("52 — 서울윈터페스티벌은 52일 동안 열려요", "serif", False, INK, 20, 1.35),
    ("09:00 — 졸업생·검정고시 온라인 발급 시작", "serif", False, INK, 20, 1.35),
    ("14:00 — 재학생 온라인 발급 시작", "serif", False, INK, 20, 1.35),
])
f.head("지금 바로 연습　Practica ya", 25)
f.ex("A2", "Completar", "11", "Boletines del CSAT el 11 de diciembre",
     "수능 성적표는 12월 ___일에 나와요.", size=19, gap=5)
f.ex("A2", "Completar", "10", "Resultados del HanNeungGeom a las 10:00",
     "한능검 결과는 오전 ___시에 나와요.", size=19, gap=5)
f.ex("A2", "Completar", "52", "Festival de Invierno de Seúl: 52 días",
     "서울윈터페스티벌은 ___일 동안 열려요.", size=19, gap=5)
f.ex("A2", "Completar", "9", "Entrega en línea para graduados desde las 9:00",
     "졸업생 온라인 발급은 오전 ___시부터예요.", size=19, gap=5)
f.ex("A2", "Completar", "2", "Entrega en línea para alumnos desde las 14:00",
     "재학생 온라인 발급은 오후 ___시부터예요.", size=19, gap=5)
f.ex("A2", "Completar", "4", "Admisiones ordinarias desde el 4 de enero de 2027",
     "정시 원서접수는 내년 1월 ___일부터예요.", size=19, gap=5)
f.end_report()

# ---- calendar box (col 3) ----
gx, gw = COLX[3], CW
gy = 580
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "이번 주 달력", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "12월 7일 ~ 12월 13일의 약속", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "날짜가 정해진 일만 모았어요", 19, "sans", False, GREY)
topics = [
    "12월 7일(월) — 한능검 심의 결과 16:00 (예정)",
    "12월 9일(수) — 언폴드엑스 마지막 날, 영화 '청어' 개봉",
    "12월 11일(금) — 수능 성적·한능검 결과·윈터페스티벌 개막",
    "12월 12일(토) — 개막식 18:00, NMIXX 나고야 쇼케이스, 승강 PO 2차전",
    "12월 13일(일) — 광주 김장 적기",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
yy_n = p.para(gx + 22, byy + 12, "지난 주말의 K리그 최종전과 AAA 결과는 4면과 5면에서 전해요.", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, yy_n + 26, "자료: 한국교육과정평가원 · 국사편찬위원회", 18.5, "sans", False, GREY)
p.text(gx + 22, yy_n + 54, "서울시 · 한국프로축구연맹", 19, "sans", False, GREY)
print("P1 calendar sources end", yy_n + 54)

# ---- contents (col 3) ----
sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "이번 호의 내용　En este número", 24, "sans", True, OLIVE)
som = [
    ("2면", "김장 적기와 스키장 개장", "A2"),
    ("3면", "빛 축제와 마지막 전시", "A2→B1"),
    ("4면", "축구, 마지막까지", "B1"),
    ("5면", "AAA와 12월 컴백", "B1"),
    ("6면", "왜 갑자기 추워져요", "B2"),
    ("7면", "날짜와 결과의 말", "A2→B2"),
    ("8면", "시험과 답", "Todos los niveles"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

# ---- word of the week (col 3) ----
my = 1636
p.text(gx, my + 24, "이번 주의 말　Palabra de la semana", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "「성적표」 — 시험 결과를 적어 주는 종이예요. 예: '12월 11일에 성적표를 받아요.'", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "성적표 ＝ boletín de notas.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "study.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "도서관에서 공부하는 학생들. 수능이 끝난 뒤에도 공부는 이어져요.",
        "사진: Gary Todd — CC0 (Wikimedia Commons) · 자료 사진")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-weekend")
f2.head("바쁜 금요일", 25)
f2.para("금요일에는 수험생이 성적표를 받아요. 저녁에는 서울의 불빛이 켜져요. 스키장도 문을 열어요. 금요일 하루가 바빠요.", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "짧은 소식　En breve", 24, "sans", True, OLIVE)
brefs = [
    ("김장", "강릉 김장 적기는 12월 12일이에요. (2면)"),
    ("축구", "승강 플레이오프 2차전은 12월 12일이에요. (4면)"),
    ("크리스마스", "롯데타운 마켓 예약은 12월 7일이에요. (2면)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "퀴즈　Quiz relámpago", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lee la página 1 y elige la respuesta correcta　Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Opción múltiple", "A", "Boletines del CSAT el 11 de diciembre",
      "수능 성적표는 언제 나와요? A. 12월 11일 · B. 12월 7일 · C. 12월 1일", size=21)
qf.ex("A2", "Opción múltiple", "B", "Resultados del HanNeungGeom a las 10:00",
      "한능검 결과는 몇 시에 나와요? A. 오전 9시 · B. 오전 10시 · C. 오후 2시", size=21)
qf.ex("A2", "Opción múltiple", "A", "Festival de Invierno de Seúl: 52 días",
      "서울윈터페스티벌은 며칠 동안 열려요? A. 52일 · B. 14일 · C. 7일", size=21)
qf.ex("A2", "Opción múltiple", "C", "Oak Valley abre el 11 de diciembre (previsto)",
      "오크밸리는 언제 개장 예정이에요? A. 12월 4일 · B. 12월 12일 · C. 12월 11일", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pyoji.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · 생활 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("생활　Vida cotidiana", "Lucerna", "레벨 A2　김장 적기와 스키장 개장　Mejores días del kimjang y apertura de estaciones de esquí")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("이번 주말, 강릉과 광주가 김장을 해요", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2")
f.head("김장 적기, 이번 주말", 25)
f.para("강릉은 12월 12일 토요일, 광주는 12월 13일 일요일이 김장 적기예요. 민간 기상회사 웨더아이의 2026년 전망이에요. 기준은 하루 평균기온이 4도 이하로 내려가고 아침 최저기온이 0도 아래로 머무는 때예요. 서울 적기는 11월 30일이었어요. 이미 지났어요. 대구는 12월 6일, 부산은 내년 1월 2일이에요. 전망일은 확정일이 아니에요. 날씨에 따라 달라질 수 있어요.")
f.gloss("적기 = mejor momento · 전망 = previsión · 기준 = criterio")
f.head("왜 올해는 늦어져요", 25)
f.para("12월 1일은 평년보다 포근했어요. 서울 낮 기온은 13도, 부산은 20도였어요. 올해 5월에 시작된 엘니뇨가 12월에 정점에 달해요. 그래서 12월은 따뜻할 확률이 50%예요. 그래도 갑자기 추워지는 날이 있을 수 있어요. 자세한 이야기는 6면에 있어요.")
f.gloss("포근하다 = suave, cálido · 정점 = punto máximo · 확률 = probabilidad")
f.head("스키장이 문을 열어요", 25)
f.para("오크밸리는 12월 11일 금요일 개장 예정이에요. 2027년 2월 20일에 문을 닫을 예정이에요. 곤지암은 12월 둘째 주를 목표로 해요. 이미 문 연 곳도 있어요. 모나용평과 휘닉스파크는 11월 22일에, 하이원은 11월 24일에, 무주덕유산은 11월 27일에, 알펜시아와 엘리시안강촌은 11월 28일에, 웰리힐리는 12월 4일에 문을 열었어요. 개장일은 목표일이에요. 가기 전에 누리집을 확인하세요.")
f.gloss("개장 = apertura · 목표 = objetivo")
f.head("크리스마스 마켓, 예약이 필요해요", 25)
f.para("롯데타운 크리스마스 마켓은 11월 19일부터 내년 1월 3일까지 열려요. 무료지만 예약이 필요해요. 3차 예약은 12월 7일 월요일 오후 2시에 열려요. 신세계백화점 미디어파사드는 매일 저녁 5시부터 밤 12시까지 볼 수 있어요. 광화문 마켓은 12월 11일부터 내년 1월 10일까지 열려요.", w=424)
f.gloss("무료 = gratis · 예약 = reserva")
f.box("스키장 개장 달력　Apertura de esquí", [
    ("12월 11일 — 오크밸리 개장 예정", "serif", False, INK, 20, 1.35),
    ("12월 둘째 주 — 곤지암 개장 목표", "serif", False, INK, 20, 1.35),
    ("11월 28일 — 엘리시안강촌 개장", "serif", False, INK, 20, 1.35),
    ("이미 개장 — 모나용평·휘닉스 11월 22일", "serif", False, INK, 20, 1.35),
])
f.box("김장 적기 달력　Días del kimjang", [
    ("12월 12일 — 강릉 김장 적기 (전망일)", "serif", False, INK, 20, 1.35),
    ("12월 13일 — 광주 김장 적기 (전망일)", "serif", False, INK, 20, 1.35),
    ("12월 6일 — 대구 김장 적기", "serif", False, INK, 20, 1.35),
    ("내년 1월 2일 — 부산 김장 적기", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: kimchi image + facts + 당신 (sequential, measured)
ix = COLX[3]
image(p, "kimchi-making.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "김치를 담그는 손. 김장철에 찍은 사진이에요.",
              "사진: Anattadairy — CC0 (Wikimedia Commons) · 자료 사진")
facts = ["서울 김장 적기: 11월 30일 (지난)",
         "강릉 김장 적기: 12월 12일 (전망일)",
         "광주 김장 적기: 12월 13일 (전망일)",
         "오크밸리 개장: 12월 11일 (예정)"]
sy3 = cy3 + 24
fw = [CW - 44 - 50 if i == 0 else CW - 44 for i in range(len(facts))]
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, w)) * 30.5 + 33 for t, w in zip(facts, fw)) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "알고 있나요", 24, "sans", True, OLIVE)
yy3 += 52
for t, w in zip(facts, fw):
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, w, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 이번 주말에 김장을 해요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Haces kimchi este fin de semana? Escribe dos frases en coreano y envíalas.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Haces kimchi este fin de semana? Escribe dos frases en coreano y envíalas.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- kimjang calendar strip ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "김장철 달력　Calendario de la temporada del kimjang", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "지역별 김장 적기 (웨더아이 2026년 전망일)", 20, "sans", False, GREY, anchor="end")
words = [
    ("강릉", "12월 12일, 김장하기 좋은 날이에요", "12 dic., Gangneung"),
    ("광주", "12월 13일, 김장하기 좋은 날이에요", "13 dic., Gwangju"),
    ("대구", "12월 6일, 김장하기 좋은 날이에요", "6 dic., Daegu"),
    ("부산", "내년 1월 2일, 김장하기 좋은 날이에요", "2 ene. próximo, Busan"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 228, "문장으로 외워요: 「강릉 김장 적기는 12월 12일이에요.」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Ejercicios p. 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la p. 8　Los niveles pueden mezclarse; busca por número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　이해", 25)
e.glossline("2면의 글을 읽고 맞는 답을 고르세요.")
e.ex("A2", "Opción múltiple", "A", "Mejor día del kimjang en Gangneung: 12 de diciembre",
     "강릉 김장 적기는 언제예요? A. 12월 12일 · B. 12월 13일 · C. 12월 6일", size=19, gap=6)
e.ex("A2", "Opción múltiple", "B", "Mejor día del kimjang en Gwangju: 13 de diciembre",
     "광주 김장 적기는 언제예요? A. 12월 12일 · B. 12월 13일 · C. 내년 1월 2일", size=19, gap=6)
e.ex("A2", "Opción múltiple", "B", "Oak Valley abre el 11 de diciembre (previsto)",
     "오크밸리는 언제 개장 예정이에요? A. 12월 4일 · B. 12월 11일 · C. 12월 5일", size=19, gap=6)
e.ex("A2", "Opción múltiple", "A", "Mercado navideño de Lotte Town, 3.ª reserva el 7 dic., 14:00",
     "롯데타운 마켓 3차 예약은 언제예요? A. 12월 7일 오후 2시 · B. 12월 18일 · C. 11월 19일", size=19, gap=6)
e.ex("A2", "Opción múltiple", "C", "Mona Yongpyong abierto desde el 22 de noviembre",
     "이미 문을 연 스키장은 어디예요? A. 오크밸리 · B. 곤지암 · C. 모나용평", size=19, gap=6, bw=334)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("A2", "Completar", "12", "Mejor día del kimjang en Gangneung: 12 de diciembre",
     "강릉 김장 적기는 12월 ___일이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "13", "Mejor día del kimjang en Gwangju: 13 de diciembre",
     "광주 김장 적기는 12월 ___일이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "11", "Oak Valley abre el 11 de diciembre (previsto)",
     "오크밸리는 12월 ___일에 개장 예정이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "7", "Mercado navideño de Lotte Town, 3.ª reserva el 7 dic.",
     "롯데타운 마켓 3차 예약은 12월 ___일이에요.", instr="Completar", size=19, gap=6)
e.ex("B1", "Completar", "50", "Diciembre más cálido de lo normal: 50 %",
     "12월은 따뜻할 확률이 ___%예요.", instr="Completar", size=19, gap=6)
e.head("C　숫자와 날짜", 25)
e.glossline("1면과 2면의 숫자와 날짜로 답하세요.")
e.ex("A2", "Completar", "30", "Mejor día del kimjang en Seúl, 30 de noviembre, ya pasó",
     "서울 김장 적기는 11월 ___일이었어요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "6", "Mejor día del kimjang en Daegu: 6 de diciembre",
     "대구 김장 적기는 12월 ___일이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "2", "Mejor día del kimjang en Busan: 2 de enero próximo",
     "부산 김장 적기는 내년 1월 ___일이에요.", instr="Completar", size=19, gap=6)
e.ex("B1", "Completar", "5", "Fachada multimedia Shinsegae, 17:00 cada noche",
     "신세계 미디어파사드는 매일 저녁 ___시부터 볼 수 있어요.", instr="Completar", size=19, gap=6, bw=354)
e.match_set("A2", "Relacionar",
            ["강릉", "광주", "오크밸리", "롯데타운 마켓"],
            ["12월 13일이 김장 적기예요",
             "12월 12일이 김장 적기예요",
             "12월 11일 개장 예정이에요",
             "3차 예약은 12월 7일이에요"],
            ["b", "a", "c", "d"],
            ["강릉 = el 12 de diciembre es el mejor día del kimjang b", "광주 = el 13 de diciembre es el mejor día del kimjang a", "오크밸리 = apertura prevista el 11 de diciembre c", "롯데타운 마켓 = 3.ª reserva el 7 de diciembre d"],
            instr="Relacionar palabras y notas", head="D　짝 맞추기")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-saenghwal.svg")
print("P2 saved, exercises so far:", len(REG))
