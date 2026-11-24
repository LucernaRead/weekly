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
p.text(MX, 92, "VOL. 6　제6호", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "매주 한국어로　Un número cada semana　한국 사람이 읽는 한국어를 읽어요", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026년 11월 30일(월) ~ 12월 6일(일)", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "한국어판　VOL.6　K리그 최종전　김장철　수능 정답", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "한국어를 배우는 사람을 위한 주간 신문 — 진짜 한국을, 한국어로", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "12월 첫 주예요 — K리그 최종전과 김장철이 와요", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "최종전은 12월 5일과 6일이에요. 서울 김장 적기는 11월 30일이에요.", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "최종전", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "12월 첫 주　K리그 최종전과 김장철", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 580
p.text(MX, hy + 26, "톱 뉴스　En portada", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "K리그 최종전 — 12월 5일과 6일, 순위가 정해져요", 56, "serif", True, INK, 1323.5, 1.06)
p.text(MX, hy + 24, "토요일 12월 5일은 파이널B, 일요일 12월 6일은 파이널A 최종전이에요", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 26, "Lucerna 편집부　읽기 레벨: A2", 17, "sans", False, GREY)
hy += 40
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.lead_para("11월 30일 월요일부터 12월 6일 일요일까지, 이번 주는 12월 첫 주예요. 월요일 11월 30일은 서울 김장 적기예요. 화요일 12월 1일 오후 5시에는 수능 정답이 확정돼요. 토요일과 일요일에는 K리그 최종전이 열려요. 바쁜 한 주예요.", 24)
f.para("축구 소식부터 봐요. K리그1 최종전은 12월 5일과 6일에 열려요. 토요일 12월 5일에는 파이널B 세 경기가 오후 2시에 동시에 열려요. 일요일 12월 6일에는 파이널A 세 경기가 오후 2시에 동시에 열려요. 그날 K리그1 순위가 정해져요. FC서울은 이미 일곱 번째 우승을 확정했어요.", 24)
f.para("김장 이야기도 계속돼요. 서울 김장 적기는 11월 30일이에요. 민간 기상회사 웨더아이의 2026년 예상일이에요. 인천과 대전은 12월 2일, 대구는 12월 6일이 적기예요. 농축산물 할인은 12월 2일에 끝나요. 재료는 그 전에 사 두는 것이 좋아요. 자세한 이야기는 2면에 있어요.", 24)
f.para("수능 소식도 있어요. 수능 정답은 12월 1일 화요일 오후 5시에 확정돼요. 성적은 12월 11일 금요일에 나와요. 한능검 결과도 같은 날 오전 10시에 나와요. 아직 결과가 나오지 않았어요. 자세한 이야기는 6면에 있어요.", 24)
f.para("문화 소식도 있어요. 언폴드엑스가 11월 26일부터 문화역서울284에서 열리고 있어요. 백화점 앞에는 크리스마스 불빛이 켜졌어요. 서울윈터페스티벌은 12월 11일에 열려요. 자세한 이야기는 3면에 있어요.", 24)
f.para("청년 소식도 있어요. AAA가 12월 5일과 6일에 대만 가오슝에서 열려요. EXO-KASE의 앨범은 12월 1일에 나와요. Mark의 정규 앨범은 12월 4일에 나와요. 자세한 이야기는 5면에 있어요.", 24)
f.gloss("적기 = el mejor momento · 확정 = confirmado · 동시에 = al mismo tiempo · 최종전 = final")
f.box("숫자로 보는 이번 주　En cifras", [
    ("5 — 12월 5일 토요일, K리그 파이널B 최종전이에요", "serif", False, INK, 20, 1.35),
    ("6 — 12월 6일 일요일, K리그 파이널A 최종전이에요", "serif", False, INK, 20, 1.35),
    ("1 — 수능 정답은 12월 1일 오후 5시에 확정돼요", "serif", False, INK, 20, 1.35),
    ("199,456 — 4인 가족 김장비용, 199,456원 (11월 9일 기준)", "serif", False, INK, 20, 1.35),
    ("7 — FC서울, 일곱 번째 우승을 확정했어요", "serif", False, INK, 20, 1.35),
])
f.head("지금 바로 연습　Practica ya", 25)
f.ex("A2", "Completar", "5", "Final B de la K League, 5 de diciembre",
     "K리그 파이널B 최종전은 12월 ___일이에요.", size=19, gap=5)
f.ex("A2", "Completar", "6", "Final A de la K League, 6 de diciembre",
     "K리그 파이널A 최종전은 12월 ___일이에요.", size=19, gap=5)
f.ex("A2", "Completar", "30", "Mejor día del kimjang en Seúl: 30 de nov.",
     "서울 김장 적기는 11월 ___일이에요.", size=19, gap=5)
f.ex("A2", "Completar", "1", "Respuestas del CSAT fijadas el 1 de diciembre a las 17:00",
     "수능 정답은 12월 ___일 오후 5시에 확정돼요.", size=19, gap=5)
f.ex("A2", "Completar", "7", "7.º título del FC Seúl",
     "FC서울은 ___번째 우승을 확정했어요.", size=19, gap=5)
f.ex("A2", "Completar", "199,456", "Kimjang para cuatro: 199 456 wones",
     "4인 가족 김장비용은 ___원이에요.", size=19, gap=5)
f.end_report()

# ---- calendar box (col 3) ----
gx, gw = COLX[3], CW
gy = 580
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "이번 주 달력", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "11월 30일 ~ 12월 6일의 약속", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "날짜가 정해진 일만 모았어요", 19, "sans", False, GREY)
topics = [
    "11월 30일(월) — 서울 김장 적기",
    "12월 1일(화) — 수능 정답 확정 17:00",
    "12월 2일(수) — 김장 할인 종료",
    "12월 3일(목)~4일(금) — 짱구 극장판, Mark 앨범",
    "12월 5일(토)~6일(일) — K리그 최종전, AAA",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
yy_n = p.para(gx + 22, byy + 12, "12월 11일 금요일에는 수능 성적과 한능검 결과가 나와요. 서울윈터페스티벌도 그날 열려요.", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, yy_n + 26, "자료: 한국프로축구연맹 · 한국교육과정평가원", 18.5, "sans", False, GREY)
p.text(gx + 22, yy_n + 54, "K리그 최종전 일정 (10월 26일 발표)", 19, "sans", False, GREY)
print("P1 calendar sources end", yy_n + 54)

# ---- contents (col 3) ----
sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "이번 호의 내용　En este número", 24, "sans", True, OLIVE)
som = [
    ("2면", "김장철 실전과 겨울 날씨", "A2"),
    ("3면", "크리스마스와 언폴드엑스", "A2→B1"),
    ("4면", "K리그 최종전", "B1"),
    ("5면", "AAA와 12월 컴백", "B1"),
    ("6면", "김장 적기가 늦어지는 이유", "B2"),
    ("7면", "크리스마스와 최종전의 말", "A2→B2"),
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
y2 = p.para(gx, my + 76, "「최종전」 — 리그의 마지막 경기예요. 예: '12월 6일에는 최종전이 있어요.'", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "최종전 ＝ la final, el último partido.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "ski.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "용평리조트의 스키 슬로프. 스키 시즌이 시작됐어요. 2013년 3월에 찍은 사진이에요.",
        "사진: Kalatpadai — CC0 (Wikimedia Commons) · 자료 사진")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-weekend")
f2.head("바쁜 한 주", 25)
f2.para("월요일에는 서울 김장 적기예요. 화요일에는 수능 정답이 확정돼요. 토요일과 일요일에는 K리그 최종전과 AAA가 열려요.", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "짧은 소식　En breve", 24, "sans", True, OLIVE)
brefs = [
    ("김장", "서울 김장 적기는 11월 30일이에요. (2면)"),
    ("축구", "K리그 최종전은 12월 5~6일이에요. (4면)"),
    ("크리스마스", "백화점 불빛은 이미 켜졌어요. (3면)"),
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
qf.ex("A2", "Opción múltiple", "A", "Final B de la K League, 5 de diciembre",
      "K리그 파이널B 최종전은 언제예요? A. 12월 5일 · B. 12월 6일 · C. 11월 30일", size=21)
qf.ex("A2", "Opción múltiple", "B", "Mejor día del kimjang en Seúl: 30 de nov.",
      "서울 김장 적기는 언제예요? A. 12월 2일 · B. 11월 30일 · C. 12월 6일", size=21)
qf.ex("A2", "Opción múltiple", "C", "Respuestas del CSAT fijadas el 1 de diciembre a las 17:00",
      "수능 정답은 언제 확정돼요? A. 12월 11일 · B. 11월 30일 · C. 12월 1일", size=21)
qf.ex("A2", "Opción múltiple", "B", "7.º título del FC Seúl",
      "FC서울의 우승은 몇 번째예요? A. 다섯 번째 · B. 일곱 번째 · C. 아홉 번째", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pyoji.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · 생활 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("생활　Vida cotidiana", "Lucerna", "레벨 A2　김장철 실전과 겨울 날씨　El kimjang en la práctica y el clima de invierno")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("김장철 실전 — 날짜와 가격, 할인을 확인해요", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2")
f.para("김장철이 한창이에요. 김장하기 좋은 때는 하루 평균기온이 4도 이하로 내려가고 아침 최저기온이 0도 아래로 머무는 때예요. 민간 기상회사 웨더아이의 2026년 예상일로, 수원은 11월 27일, 서울은 11월 30일이 적기예요. 인천과 대전은 12월 2일, 전주는 12월 4일, 대구는 12월 6일이에요. 예상일은 날씨에 따라 달라질 수 있어요. 11월 30일 당일 기온은 기상청 발표를 확인하세요.")
f.para("가격을 봐요. 김장비용은 11월 9일 기준 4인 가족 20포기 199,456원이에요. 지난해보다 9.0% 내렸어요. 배추 한 포기는 3,969원으로 지난해보다 23.5% 내렸어요. 무는 한 개 2,038원으로 9.2% 내렸어요. 그런데 새우젓 1kg은 19,025원으로 25.8% 올랐어요. 배추는 싸졌고, 새우젓은 비싸졌어요.", w=424)
f.para("할인 일정도 확인하세요. 농축산물 할인은 10월 29일부터 12월 2일까지 최대 40%예요. 수산대전 김장 특별전은 10월 28일부터 11월 29일까지 최대 50%였어요. 이미 끝났어요. 정부는 올해 김장 할인에 역대 최대인 640억 원을 투입해요. 김장재료 수급안정대책은 11월 9일부터 12월 6일까지예요.")
f.gloss("한창 = en pleno auge · 평균 = media · 내려가다 = bajar · 머무는 = que se queda")
f.head("올겨울은 따뜻하고 눈·비가 많아요", 25)
f.para("기상청이 11월 23일에 3개월 전망을 발표했어요. 올해 5월에 시작된 강한 엘니뇨가 12월에 정점에 달해요. 그래서 12월과 2월은 평년보다 따뜻할 확률이 50%예요. 1월은 따뜻할 확률과 비슷할 확률이 각각 40%예요. 12월에는 비와 눈이 평년보다 많거나 비슷할 확률이 각각 40%예요.")
f.para("하지만 방심하면 안 돼요. 북극 해빙이 줄고 유라시아 적설이 늘면 갑자기 한파와 폭설이 올 수 있어요. 수도권과 강원도에서는 겨울 기상가뭄이 올 수도 있어요. 전망은 확률이니까, 매일의 날씨는 그날 확인하세요.")
f.gloss("전망 = pronóstico · 정점 = máximo · 확률 = probabilidad · 방심하다 = bajar la guardia")
f.head("스키 시즌이 열렸어요", 25)
f.para("스키 시즌이 시작됐어요. 휘닉스파크와 모나용평은 11월 22일 일요일에 개장했어요. 하이원은 11월 24일 화요일에 조기 개장했어요. 개장 20주년이에요. 11월 24일부터 27일까지 나흘 동안 리프트 일일권이 2,000원이에요. 엘리시안강촌은 12월 4일을 목표로 해요. 곤지암은 12월 둘째 주, 오크밸리는 12월 11일을 목표로 해요.")
f.para("하이원에서는 수험생 혜택도 있어요. 12월 31일까지 워터월드와 리프트 4시간권을 각각 10,000원에 살 수 있어요. 개장일은 목표일이에요. 날씨와 제설에 따라 달라질 수 있으니, 가기 전에 누리집을 확인하세요.")
f.gloss("개장 = apertura · 목표 = objetivo · 제설 = retirada de nieve")
f.box("김장 할인 달력　Descuentos kimjang", [
    ("10월 29일~12월 2일 — 농축산물 할인, 최대 40%", "serif", False, INK, 20, 1.35),
    ("10월 28일~11월 29일 — 수산대전, 최대 50% (종료)", "serif", False, INK, 20, 1.35),
    ("11월 9일~12월 6일 — 김장재료 수급안정대책", "serif", False, INK, 20, 1.35),
    ("11월 30일 — 서울 김장 적기 (웨더아이 2026년 예상일)", "serif", False, INK, 20, 1.35),
])
f.box("김장 장보기 목록　Lista de la compra", [
    ("배추 — 한 포기 3,969원 (11월 9일 기준)", "serif", False, INK, 20, 1.35),
    ("무 — 한 개 2,038원, 고춧가루와 천일염", "serif", False, INK, 20, 1.35),
    ("새우젓 — 1kg 19,025원, 값이 올랐어요", "serif", False, INK, 20, 1.35),
    ("양념 채소 — 마늘, 생강, 대파", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: kimchi image + facts + 당신 (sequential, measured)
ix = COLX[3]
image(p, "kimchi-making.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "김치를 담그는 손. 김장철에 찍은 사진이에요.",
              "사진: Anattadairy — CC0 (Wikimedia Commons) · 자료 사진")
facts = ["서울 김장 적기: 11월 30일 (예상일)",
         "인천·대전 김장 적기: 12월 2일",
         "대구 김장 적기: 12월 6일 (예상일)",
         "농축산물 할인: 12월 2일까지"]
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
etvous = "당신은? 김장철에 가족과 나누고 싶은 김치는 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Qué kimchi compartirías con tu familia en la temporada del kimjang? Escribe dos frases en coreano y envíalas.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Qué kimchi compartirías con tu familia en la temporada del kimjang? Escribe dos frases en coreano y envíalas.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- kimjang calendar strip ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "김장철 달력　Calendario del kimjang", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "지역별 김장 적기 (웨더아이 2026년 예상일)", 20, "sans", False, GREY, anchor="end")
words = [
    ("수원", "11월 27일, 김장하기 좋은 날이에요", "27 de nov., Suwon"),
    ("서울", "11월 30일, 김장하기 좋은 날이에요", "30 de nov., Seúl"),
    ("대전", "12월 2일, 김장하기 좋은 날이에요", "2 de dic., Daejeon"),
    ("대구", "12월 6일, 김장하기 좋은 날이에요", "6 de diciembre, Daegu"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 228, "문장으로 외워요: 「서울 김장 적기는 11월 30일이에요.」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Ejercicios p. 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la p. 8　Los niveles pueden mezclarse; busca por número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　이해", 25)
e.glossline("2면의 글을 읽고 맞는 답을 고르세요.")
e.ex("A2", "Opción múltiple", "A", "Mejor día del kimjang en Seúl: 30 de nov.",
     "서울 김장 적기는 언제예요? A. 11월 30일 · B. 11월 27일 · C. 12월 2일", size=19, gap=6)
e.ex("A2", "Opción múltiple", "B", "Ofertas agrícolas hasta el 2 de diciembre",
     "농축산물 할인은 언제까지예요? A. 11월 29일까지 · B. 12월 2일까지 · C. 12월 6일까지", size=19, gap=6)
e.ex("A2", "Opción múltiple", "A", "Una col china: 3.969 wones",
     "배추 한 포기는 얼마예요? A. 3,969원 · B. 2,038원 · C. 19,025원", size=19, gap=6)
e.ex("A2", "Opción múltiple", "B", "La pasta de gambas subió de precio",
     "새우젓 값은 어떻게 됐어요? A. 내렸어요 · B. 올랐어요 · C. 그대로예요", size=19, gap=6)
e.ex("A2", "Opción múltiple", "C", "Estación High1 abierta el 24 de noviembre",
     "하이원은 언제 개장했어요? A. 11월 22일 · B. 12월 4일 · C. 11월 24일", size=19, gap=6, bw=334)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("A2", "Completar", "한창", "La temporada del kimchi está en pleno apogeo",
     "이번 주는 김장이 ___이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "30", "Mejor día del kimjang en Seúl: 30 de nov.",
     "서울 김장 적기는 11월 ___일이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "3,969", "Una col china: 3.969 wones",
     "배추 한 포기는 ___원이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "2,038", "Un rábano: 2.038 wones",
     "무 한 개는 ___원이에요.", instr="Completar", size=19, gap=6)
e.ex("B1", "Completar", "12", "El Niño alcanza su máximo en diciembre",
     "엘니뇨는 ___월에 정점에 달해요.", instr="Completar", size=19, gap=6)
e.head("C　숫자와 날짜", 25)
e.glossline("1면과 2면의 숫자와 날짜로 답하세요.")
e.ex("A2", "Completar", "199,456", "Kimjang para cuatro: 199 456 wones",
     "김장비용은 4인 가족 기준 ___원이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "9.0", "Coste del kimjang un 9,0 % menos que el año pasado",
     "김장비용은 지난해보다 ___% 내렸어요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "50", "Diciembre más cálido de lo normal: 50 %",
     "12월 기온이 평년보다 높을 확률은 ___%예요.", instr="Completar", size=19, gap=6)
e.ex("B1", "Completar", "640", "Los descuentos del kimjang cuestan 64 000 millones de wones este año",
     "정부는 올해 김장 할인에 ___억 원을 투입해요.", instr="Completar", size=19, gap=6, bw=354)
e.match_set("A2", "Relacionar",
            ["김장철", "적기", "새우젓", "엘니뇨"],
            ["무엇을 하기에 가장 좋은 때",
             "김장을 담그는 계절",
             "12월에 정점에 달하는 기후 현상",
             "값이 오른 김장 양념 재료"],
            ["b", "a", "d", "c"],
            ["김장철 = la temporada del kimjang b", "적기 = el mejor momento para hacer algo a", "새우젓 = el condimento del kimjang que subió d", "엘니뇨 = el fenómeno climático que culmina en diciembre c"],
            instr="Relacionar palabras y notas", head="D　짝 맞추기")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-saenghwal.svg")
print("P2 saved, exercises so far:", len(REG))
