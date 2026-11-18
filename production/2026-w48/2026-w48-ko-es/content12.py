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
p.text(MX, 92, "VOL. 5　제5호", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "매주 한국어로　Un número cada semana　한국 사람이 읽는 한국어를 읽어요", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026년 11월 23일(월) ~ 29일(일)", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "한국어판　VOL.5　수능　한능검　김장철", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "한국어를 배우는 사람을 위한 주간 신문 — 진짜 한국을, 한국어로", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "수능 뒤의 일주일이에요 — 한능검과 김장철이 와요", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "한능검은 11월 28일 토요일이에요. 서울 김장 적기는 11월 30일이에요.", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "한능검", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Después del CSAT: examen de historia y temporada del kimjang", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 580
p.text(MX, hy + 26, "톱 뉴스　En portada", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "수능 뒤의 일주일 — 한능검, 김장철", 56, "serif", True, INK, 1323.5, 1.06)
p.text(MX, hy + 24, "토요일 11월 28일은 한능검, 일요일 11월 29일은 서울어텀페스타 마지막 날이에요", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 26, "Lucerna 편집부　읽기 레벨: A2", 17, "sans", False, GREY)
hy += 40
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.lead_para("11월 23일 월요일부터 29일 일요일까지, 이번 주는 수능 뒤의 일주일이에요. 목요일 11월 19일에 수능을 본 수험생들은 이제 푹 쉬어요. 토요일 11월 28일에는 한능검 시험이 있어요. 일요일 11월 29일에는 서울어텀페스타가 마지막 날을 맞아요.", 24)
f.para("한능검 날짜를 세어 봐요. 월요일 11월 23일에는 5일이 남아요. 그래서 23일을 'D-5'라고 해요. 토요일 11월 28일은 'D-데이'예요. 한능검은 한국사능력검정시험의 줄임말이에요. 이번 시험은 심화만 봐요. 자세한 이야기는 2면에 있어요.", 24)
f.para("김장 이야기도 계속돼요. 김장철이 왔어요. 민간 기상회사 웨더아이의 2026년 예상일로, 수원은 11월 27일, 서울은 11월 30일이 김장 적기예요. 수산대전 할인은 11월 29일에 끝나요. 재료는 그 전에 사 두는 것이 좋아요. 자세한 이야기는 2면에 있어요.", 24)
f.para("축구 소식도 있어요. K리그1 파이널라운드 37라운드가 열려요. 토요일 11월 28일에는 서울과 대전이 서울월드컵경기장에서 만나요. 일요일 11월 29일에는 울산과 전북, 인천과 강원이 만나요. 최종전은 12월 5일과 6일이에요. 자세한 이야기는 4면에 있어요.", 24)
f.para("단풍 소식도 있어요. 기상청 관측으로 내장산 절정은 11월 6일이었어요. 두륜산 절정은 11월 9일이었어요. 11월 14일 기준으로 내장산은 절정을 지나 끝물에 들어갔어요. 단풍이 졌다고 해서 가을이 끝난 것은 아니에요. 자세한 이야기는 3면에 있어요.", 24)
f.para("공연 소식도 있어요. 서울어텀페스타는 9월 18일부터 73일간 열렸어요. 11월 29일 일요일이 마지막 날이에요. 수능이 끝난 수험생을 위한 공연 할인도 있어요. 자세한 이야기는 3면에 있어요.", 24)
f.gloss("푹 = bien · 적기 = mejor momento · 끝물 = última parte · 할인 = descuento")
f.box("숫자로 보는 이번 주　En cifras", [
    ("5 — 11월 23일에는 한능검까지 5일이 남아요 (D-5)", "serif", False, INK, 20, 1.35),
    ("28 — 한능검은 11월 28일 토요일이에요", "serif", False, INK, 20, 1.35),
    ("199,456 — 4인 가족 김장비용, 199,456원 (11월 9일 기준)", "serif", False, INK, 20, 1.35),
    ("37 — K리그1 파이널라운드 37라운드가 열려요", "serif", False, INK, 20, 1.35),
    ("73 — 서울어텀페스타는 73일간 열렸어요", "serif", False, INK, 20, 1.35),
])
f.head("지금 바로 연습　Practica ya", 25)
f.ex("A2", "Completar", "5", "El 23 de nov. es el día D-5",
     "11월 23일에는 한능검까지 ___일이 남았어요.", size=19, gap=5)
f.ex("A2", "Completar", "28", "El examen de historia es el sábado 28 nov.",
     "한능검은 11월 ___일에 있어요.", size=19, gap=5)
f.ex("A2", "Completar", "김장철", "Llegó la temporada del kimjang",
     "이번 주는 ___이 한창인 주간이에요.", size=19, gap=5)
f.ex("A2", "Completar", "29", "El mercado de pescado termina el 29 de nov.",
     "수산대전 할인은 11월 ___일에 끝나요.", size=19, gap=5)
f.ex("A2", "Completar", "37", "La jornada 37 de la K League empieza esta semana",
     "이번 주에 열리는 K리그1은 ___라운드예요.", size=19, gap=5)
f.ex("A2", "Completar", "6", "Pico observado en el Naejangsan: 6 de nov.",
     "내장산 기상청 관측 절정은 11월 ___일이었어요.", size=19, gap=5)
f.end_report()

# ---- calendar box (col 3) ----
gx, gw = COLX[3], CW
gy = 580
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "이번 주 달력", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "11월 23일 ~ 29일의 약속", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "날짜가 정해진 일만 모았어요", 19, "sans", False, GREY)
topics = [
    "11월 23일(월) — 한능검 D-5, 기상청 3개월 전망",
    "11월 26일(목) — 언폴드엑스 시작 (서울)",
    "11월 27일(금) — 블랙프라이데이",
    "11월 28일(토) — 한능검, K리그 37라운드",
    "11월 29일(일) — 서울어텀페스타 마지막 날",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
yy_n = p.para(gx + 22, byy + 12, "11월 1일부터 12월 15일까지 가을철 산불조심기간이에요. 산에 갈 때는 불을 조심하세요.", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, gy + 636, "자료: 기상청 날씨누리 · 한국프로축구연맹", 18.5, "sans", False, GREY)
p.text(gx + 22, gy + 664, "K리그 37라운드 일정 (10월 26일 발표)", 19, "sans", False, GREY)

# ---- contents (col 3) ----
sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "이번 호의 내용　En este número", 24, "sans", True, OLIVE)
som = [
    ("2면", "김장철과 할인, 한능검", "A2"),
    ("3면", "수능 뒤의 공연과 단풍", "A2→B1"),
    ("4면", "K리그 파이널라운드", "B1"),
    ("5면", "수능이 끝난 뒤의 일주일", "B1"),
    ("6면", "공정한 시험을 지키는 법", "B2"),
    ("7면", "김장철과 한능검의 말", "A2→B2"),
    ("8면", "시험과 답", "Todo"),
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
y2 = p.para(gx, my + 76, "「한능검」 — 한국사능력검정시험의 줄임말이에요. 예: '11월 28일에는 한능검이 있어요.'", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "한능검 = el examen de historia", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "autumn.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "가을 산골짜기의 단풍. (홋카이도 핫코다산 자료 사진) 단풍 이야기는 3면에 있어요.",
        "사진: lumoplank — CC0 (Wikimedia Commons) · 자료 사진")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-weekend")
f2.head("바쁜 한 주", 25)
f2.para("월요일에는 한능검까지 5일이 남아요. 목요일에는 언폴드엑스가 시작돼요. 토요일에는 한능검이 있어요. 일요일에는 서울어텀페스타가 마지막 날을 맞아요.", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "짧은 소식　En breve", 24, "sans", True, OLIVE)
brefs = [
    ("김장", "서울 김장 적기는 11월 30일이에요. (2면)"),
    ("단풍", "내장산 관측 절정은 11월 6일이었어요. (3면)"),
    ("축구", "K리그 37라운드는 11월 28~29일이에요. (4면)"),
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
qf.ex("A2", "Opción múltiple", "A", "El 23 de nov. es el día D-5",
      "11월 23일은 한능검까지 며칠이 남았어요? A. 5일 · B. 3일 · C. 7일", size=21)
qf.ex("A2", "Opción múltiple", "A", "Mejor día del kimjang en Seúl: 30 de nov.",
      "서울 김장 적기는 언제예요? A. 11월 30일 · B. 11월 27일 · C. 12월 2일", size=21)
qf.ex("A2", "Opción múltiple", "A", "Pico observado en el Naejangsan: 6 de nov.",
      "내장산 기상청 관측 절정은 언제였어요? A. 11월 6일 · B. 11월 4일 · C. 11월 11일", size=21)
qf.ex("A2", "Opción múltiple", "A", "Jornada 37 de la K League, 28–29 de nov.",
      "K리그1 37라운드는 언제예요? A. 11월 28~29일 · B. 11월 21~22일 · C. 12월 5~6일", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pyoji.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · 생활 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("생활　Vida cotidiana", "Lucerna", "레벨 A2　김장철과 할인, 한능검　Temporada del kimjang, descuentos y examen de historia")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("김장철이 왔어요 — 서울은 11월 30일이 적기예요", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2")
f.para("김장철이 왔어요. 김장하기 좋은 때는 하루 평균기온이 4도 이하로 내려가고 아침 최저기온이 0도 아래로 머무는 때예요. 민간 기상회사 웨더아이의 2026년 예상일로, 수원은 11월 27일, 서울은 11월 30일이 적기예요. 대전은 12월 2일, 부산은 1월 2일이에요. 올해는 평년보다 따뜻할 것으로 보여요.")
f.para("김장비용은 11월 9일 기준 4인 가족 20포기 199,456원이에요. 지난해 11월 상순보다 9.0% 내렸어요. 배추 20포기는 54,980원으로 지난해보다 26.5% 내렸어요. 고춧가루는 1.8%, 무는 5.6% 내렸어요. 그런데 깐마늘과 새우젓 값은 올랐어요. 그래서 할인 지원이 이어져요.", w=424)
f.para("할인 일정도 확인하세요. 농축산물 할인은 10월 29일부터 12월 2일까지 최대 40%예요. 수산대전 김장 특별전은 10월 28일부터 11월 29일까지 최대 50%예요. 천일염과 새우젓, 멸치액젓, 굴이 대상이에요. 정부는 올해 김장 할인에 역대 최대인 640억 원을 투입해요.")
f.gloss("적기 = ideal · 평균 = media · 머무르다 = quedarse · 투입하다 = invertir")
f.head("한능검 — 11월 28일 토요일", 25)
f.para("11월 28일 토요일 오전 10시에는 한능검 시험이 있어요. 제81회 시험이에요. 심화만 봐요. 50문항에 100점 만점, 시간은 80분이에요. 80점 이상이면 1급, 70점대면 2급, 60점대면 3급이에요. 응시료는 심화 27,000원이에요. 결과는 12월 11일 금요일 오전 10시에 나와요.")
f.para("수험표는 11월 24일 화요일 오전 10시부터 받을 수 있어요. 시험장 변경은 11월 20일 금요일 오후 5시까지예요. 사진 등록은 11월 11일 오전 10시부터 시험 당일 오전 10시까지예요. 정기 접수는 끝났어요.", w=384)
f.gloss("문항 = pregunta · 만점 = nota máxima · 급수 = nivel · 정기 접수 = inscripción")
f.box("김장 할인 달력　Descuentos kimjang", [
    ("10월 29일~12월 2일 — 농축산물 할인, 최대 40%", "serif", False, INK, 20, 1.35),
    ("10월 28일~11월 29일 — 수산대전, 최대 50%", "serif", False, INK, 20, 1.35),
    ("11월 9일~12월 6일 — 김장재료 수급안정대책", "serif", False, INK, 20, 1.35),
    ("11월 30일 — 서울 김장 적기 (웨더아이 2026년 예상일)", "serif", False, INK, 20, 1.35),
])
f.head("김치의 날 뒤이야기", 25)
f.para("11월 22일 일요일은 김치의 날이었어요. 김치의 날은 2020년 2월에 법으로 정한 기념일이에요. 김장문화는 유네스코 인류무형문화유산이에요. 김치의 날이 지나면 김장철이 본격적으로 시작돼요.")
f.para("김장을 담글 때는 이웃과 나누세요. 김장김치 한 통이 겨울 밥상을 따뜻하게 해요. 나누는 마음이 김장의 뜻이에요.")
f.gloss("본격적 = de verdad · 계절 = estación · 뜻 = sentido")
f.head("겨울 밥상", 25)
f.para("갓 담근 김치는 아삭해요. 시간이 지나면 맛이 깊어져요. 김장김치와 밥만 있어도 한 끼가 돼요.")
f.para("김치찌개를 끓일 때는 불을 약하게 해요. 찌개가 끓으면 김이 올라와요.")
f.gloss("아삭하다 = crujiente · 약하다 = débil · 김 = vapor")
f.box("김장 장보기 목록　Lista de la compra", [
    ("배추 — 20포기 54,980원 (11월 9일 기준)", "serif", False, INK, 20, 1.35),
    ("무와 양념 채소 — 마늘, 생강, 대파", "serif", False, INK, 20, 1.35),
    ("새우젓 — 값이 올랐어요, 수산대전 확인 필수", "serif", False, INK, 20, 1.35),
    ("천일염과 고춧가루", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: kimchi image + facts + 당신 (sequential, measured)
ix = COLX[3]
image(p, "kimchi-making.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "김치를 담그는 손. 김장철에 찍은 사진이에요.",
              "사진: Anattadairy — CC0 (Wikimedia Commons) · 자료 사진")
facts = ["서울 김장 적기: 11월 30일 (예상일)",
         "수원 김장 적기: 11월 27일 (예상일)",
         "한능검 시험: 11월 28일 토요일",
         "수산대전: 11월 29일까지"]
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
    ("부산", "1월 2일, 김장하기 좋은 날이에요", "2 de ene., Busan"),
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
e.ex("A2", "Opción múltiple", "A", "El mercado de pescado dura hasta el 29 de nov.",
     "수산대전은 언제까지예요? A. 11월 29일까지 · B. 12월 2일까지 · C. 12월 6일까지", size=19, gap=6)
e.ex("A2", "Opción múltiple", "A", "Este examen de historia solo existe en nivel avanzado",
     "이번 한능검은 무엇을 봐요? A. 심화만 · B. 기본만 · C. 심화와 기본", size=19, gap=6)
e.ex("A2", "Opción múltiple", "A", "Resultados del examen de historia el 11 de dic.",
     "한능검 결과는 언제 나와요? A. 12월 11일 · B. 11월 28일 · C. 11월 24일", size=19, gap=6)
e.ex("A2", "Opción múltiple", "A", "El Día del Kimchi se fijó por ley en feb. de 2020",
     "김치의 날은 언제 법으로 정해졌어요? A. 2020년 2월 · B. 2013년 · C. 2022년", size=19, gap=6, bw=334)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("A2", "Completar", "한창", "La temporada del kimchi está en pleno apogeo",
     "이번 주는 김장이 ___이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "30", "Mejor día del kimjang en Seúl: 30 de nov.",
     "서울 김장 적기는 11월 ___일이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "54,980", "20 repollos: 54 980 wones",
     "배추 20포기는 ___원이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "토", "El examen de historia es un sábado",
     "한능검 시험은 11월 28일 ___요일이에요.", instr="Completar", size=19, gap=6)
e.ex("B1", "Completar", "배추", "Los precios bajaron porque el repollo es más barato",
     "김장비용이 내린 이유는 ___ 때문이에요.", instr="Completar", size=19, gap=6)
e.head("C　숫자와 날짜", 25)
e.glossline("1면과 2면의 숫자와 날짜로 답하세요.")
e.ex("A2", "Completar", "199,456", "Kimjang para cuatro: 199 456 wones",
     "김장비용은 4인 가족 기준 ___원이에요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "1.8", "El chile en polvo bajó un 1,8 %",
     "고춧가루는 ___% 내렸어요.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "26.5", "20 repollos, un 26,5 % menos que el año pasado",
     "배추 20포기는 지난해보다 ___% 내렸어요.", instr="Completar", size=19, gap=6)
e.ex("B1", "Completar", "640", "Los descuentos del kimjang cuestan 64 000 millones de wones este año",
     "정부는 올해 김장 할인에 ___억 원을 투입해요.", instr="Completar", size=19, gap=6, bw=354)
e.match_set("A2", "Relacionar",
            ["김장철", "한능검", "수산대전", "김장비용"],
            ["11월 28일의 한국사 시험",
             "10월 28일부터 11월 29일까지",
             "4인 가족 기준 199,456원",
             "김장을 담그는 계절"],
            ["d", "a", "b", "c"],
            ["김장철 = temporada del kimjang d", "한능검 = el examen de historia del 28 de nov. a", "수산대전 = 28 de oct. al 29 de nov. b", "김장비용 = kimjang para cuatro, 199 456 wones c"],
            instr="Relacionar palabras y notas", head="D　짝 맞추기")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-saenghwal.svg")
print("P2 saved, exercises so far:", len(REG))
