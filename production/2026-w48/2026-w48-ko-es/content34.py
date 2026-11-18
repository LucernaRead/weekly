# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · 문화 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("문화　Cultura", "Lucerna", "레벨 A2→B1　수능 뒤의 공연과 단풍　Espectáculos y hojas de otoño después del CSAT")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("수능이 끝난 수험생, 공연장에서 가을을 보내요", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2→B1")
f.para("수능이 끝난 수험생에게 공연을 보는 시간이 왔어요. 서울 곳곳에서 열리는 공연예술축제 '2026 서울어텀페스타'는 9월 18일부터 11월 29일까지 73일간 열려요. 주제는 '서울의 가을, 도시가 예술이 되다'예요. 수능 이후에는 수험생을 위한 공연 할인도 있어요. 클래식과 연극, 뮤지컬을 부담 없이 볼 수 있어요.")
f.para("수능이 끝나는 11월 19일과 20일 저녁에는 롯데콘서트홀에서 서울시립교향악단의 '로미오와 줄리엣' 공연이 열려요. 웹툰 원작 뮤지컬 '연의 편지'는 11월 29일까지 대학로에서 공연해요. 체홉의 '갈매기'를 다시 만든 낭독극은 11월 29일 마포아트센터에서 선보여요. 공연을 보며 쌓인 긴장을 푸는 것이 좋아요.", w=424)
f.para("서울청년문화패스와 함께 하는 응원 행사도 있어요. 수험생이거나 수능을 치른 가족, 친구를 응원하고 싶은 사람은 사연을 써서 보내요. 신청자 중에서 추첨을 통해 공연 관람권을 줘요. 행사는 수능 다음 날인 11월 20일부터 서울청년문화패스 공식 사회관계망서비스에서 진행돼요.")
f.para("새로운 축제도 시작돼요. 세계적인 아트·테크 페스티벌 '언폴드엑스 2026'은 11월 26일부터 12월 9일까지 문화역서울284에서 열려요. 가을의 끝자락을 예술과 함께 보내는 일주일이에요.")
f.gloss("긴장 = tensión · 풀다 = relajarse · 추첨 = sorteo · 끝자락 = el final")
f.head("단풍, 예보에서 관측으로", 25)
f.para("단풍 소식도 마무리에요. 절정은 단풍이 가장 아름다운 때예요. 산림청 예보로 내장산 절정은 11월 4일이었어요. 정읍시 전망은 11월 7~8일경이었어요. 그런데 기상청 관측으로 내장산 절정은 11월 6일이었어요. 첫 단풍은 11월 3일이었어요. 두륜산 절정은 11월 9일에 관측됐어요. 11월 13일까지 기상청이 보는 21개 산은 모두 절정이 관측됐어요.")
f.para("예보와 관측은 달라요. 산림청은 잎의 50%를 기준으로 해요. 기상청 관측은 산 전체의 약 80%를 기준으로 해요. 그래서 날짜가 달라져요. 예보 날짜와 실제 관측 날짜는 달라요. 11월 14일 기준으로 내장산은 절정을 지나 끝물에 들어갔어요. 늦가을 산책에는 따뜻한 옷을 챙기세요.")
f.gloss("관측 = observación · 마무리에요 = cierre · 끝물 = última parte")
f.head("가을의 과일, 사과", 25)
f.para("사과는 가을의 과일이에요. 화가 세잔은 사과를 많이 그렸어요. 사과 한 개를 오래 들여다보면 색이 참 많아요. 빨간색, 노란색, 초록색이 한데 섞여 있어요.")
f.gloss("들여다보다 = mirar de cerca · 섞이다 = mezclarse")
f.head("늦가을 산책의 옷차림", 25)
f.para("가을 산책에서는 옷을 겹쳐 입어요. 아침은 춥고 낮에는 따뜻해져요. 겹쳐 입으면 더울 때 벗을 수 있어요.")
f.para("신발은 편한 것으로 신어요. 산길은 돌이 많아요. 미끄러지지 않는 신발이 좋아요. 물도 챙겨요.")
f.gloss("겹쳐 입다 = vestirse por capas · 미끄러지다 = resbalar · 돌 = piedra")
f.box("공연 달력　Calendario espectáculos", [
    ("11월 19~20일 — 서울시향 '로미오와 줄리엣' (롯데콘서트홀)", "serif", False, INK, 20, 1.35),
    ("11월 20일~ — 서울청년문화패스 응원 행사 (SNS)", "serif", False, INK, 20, 1.35),
    ("11월 26일~12월 9일 — 언폴드엑스 2026 (문화역서울284)", "serif", False, INK, 20, 1.35),
    ("11월 29일 — '연의 편지' 마지막 날, '갈매기' 낭독극", "serif", False, INK, 20, 1.35),
    ("11월 29일 — 서울어텀페스타 마지막 날", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: bukhansan-ui image + facts + apples + 당신
ix = COLX[3]
image(p, "bukhansan-ui.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "북한산우이역 승강장. 단풍철에는 대중교통이 편해요.",
              "사진: Udonhan1992 — CC0 (Wikimedia Commons) · 자료 사진")
facts = ["내장산 절정: 기상청 관측 11월 6일",
         "두륜산 절정: 기상청 관측 11월 9일",
         "어텀페스타: 9월 18일~11월 29일",
         "언폴드엑스: 11월 26일~12월 9일"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "단풍 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
image(p, "apples.jpg", ix, ay3, CW, 200)
cy4 = caption(p, ix, ay3 + 200, CW - 80, "사과는 가을의 과일이에요. 화가 세잔이 그린 사과예요.",
              "그림: Paul Cézanne — Public domain (Wikimedia Commons)")
ey3 = cy4 + 18
etvous = "당신은? 수능이 끝난 뒤에 보고 싶은 공연은 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44 - 60)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Qué espectáculo te gustaría ver después del CSAT? Escribe dos frases en coreano y envíalas.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44 - 60, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Qué espectáculo te gustaría ver después del CSAT? Escribe dos frases en coreano y envíalas.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Ejercicios p. 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la p. 8　Los niveles pueden mezclarse; busca por número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　이해", 25)
e.glossline("3면의 글을 읽고 맞는 답을 고르세요.")
e.ex("A2", "Opción múltiple", "A", "El Seoul Autumn Festa termina el 29 de nov.",
     "서울어텀페스타는 언제까지예요? A. 11월 29일까지 · B. 11월 22일까지 · C. 12월 9일까지", size=20, gap=7)
e.ex("A2", "Opción múltiple", "B", "Unfold X, del 26 de nov. al 9 de dic.",
     "언폴드엑스는 언제예요? A. 11월 20일부터 · B. 11월 26일부터 · C. 11월 29일부터", size=20, gap=7)
e.ex("B1", "Opción múltiple", "A", "Romeo y Julieta, 19–20 de nov.",
     "'로미오와 줄리엣' 공연은 언제예요? A. 11월 19~20일 · B. 11월 26일 · C. 11월 29일", size=20, gap=7)
e.ex("A2", "Opción múltiple", "B", "Pico observado en el Naejangsan: 6 de nov.",
     "내장산 기상청 관측 절정은 언제였어요? A. 11월 4일 · B. 11월 6일 · C. 11월 11일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "A", "El Servicio Forestal cuenta el 50 % de las hojas",
     "산림청의 절정 기준은 뭐예요? A. 잎의 50% · B. 산 전체의 80% · C. 첫눈이 오는 날", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("A2", "Completar", "절정", "Las hojas más bonitas se llaman 절정",
     "단풍이 가장 아름다운 때를 ___이라고 해요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "관측", "Pico realmente observado en el Naejangsan: 6 de nov.",
     "내장산 실제 ___ 절정은 11월 6일이었어요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "예보", "Las fechas previstas difieren de las observadas",
     "___ 날짜와 실제 관측 날짜는 달라요.", instr="Completar", size=20, gap=7)
e.ex("A2", "Completar", "공연", "Ve un espectáculo para relajarse después del CSAT",
     "수능이 끝난 수험생은 ___을 보며 긴장을 풀어요.", instr="Completar", size=20, gap=7)
e.ex("A2", "Completar", "추첨", "Escribe una historia para ganar entradas en el sorteo",
     "사연을 보내면 ___을 통해 공연 관람권을 줘요.", instr="Completar", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("3면의 숫자와 날짜로 답하세요.")
e.ex("A2", "Completar", "73", "El Seoul Autumn Festa duró 73 días",
     "서울어텀페스타는 ___일간 열려요.", instr="Completar", size=20, gap=7)
e.ex("A2", "Completar", "9", "Pico observado en el Duryunsan: 9 de nov.",
     "두륜산 기상청 관측 절정은 11월 ___일이었어요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "21", "Las 21 montañas que sigue la agencia meteorológica ya han llegado a su pico",
     "기상청이 보는 산은 모두 ___개예요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "26", "Unfold X empieza el 26 de nov.",
     "언폴드엑스는 11월 ___일에 시작돼요.", instr="Completar", size=20, gap=7)
e.head("D　짝 맞추기", 25)
e.match_set("A2", "Relacionar",
            ["내장산", "두륜산", "설악산", "서울어텀페스타"],
            ["기상청 관측 11월 9일",
             "기상청 관측 11월 6일",
             "9월 18일~11월 29일, 73일간",
             "실제 관측 10월 16일"],
            ["b", "a", "d", "c"],
            ["내장산 = pico observado 6 de nov. b", "두륜산 = pico observado 9 de nov. a", "설악산 = observado de verdad el 16 de oct. d", "서울어텀페스타 = 18 de sept. al 29 de nov. c"],
            instr="Relacionar la montaña con su nota", narrow={3: 340})
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-munhwa.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · 스포츠 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("스포츠　Deporte", "Lucerna", "레벨 B1　K리그 파이널라운드　La fase final de la K League")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("K리그 37라운드 — 서울은 대전과, 울산은 전북과 만나요", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("K리그1 파이널라운드 37라운드가 열려요. 파이널라운드는 상위 6개 팀의 파이널A와 하위 6개 팀의 파이널B로 나뉘어요. 파이널라운드는 10월 31일에 시작했어요. 파이널A에서는 서울을 제외한 다섯 팀이 아시아 챔피언스리그 진출권을 두고 싸워요. 파이널B에서는 여섯 팀이 다음 시즌 1부 잔류를 두고 싸워요.")
f.para("37라운드는 11월 28일 토요일과 29일 일요일에 열려요. 28일 토요일 오후 2시에는 서울과 대전이 서울월드컵경기장에서 만나요. 서울이 파이널라운드에서 서울월드컵경기장에서 치르는 마지막 홈경기예요. 같은 날 오후 2시에는 안양과 제주가 만나고, 오후 4시 30분에는 포항과 광주, 부천과 김천이 만나요.")
f.para("29일 일요일 오후 2시에는 울산과 전북이 울산문수축구경기장에서 만나요. 오후 4시 30분에는 인천과 강원이 인천축구전용경기장에서 만나요. 2위 울산과 5위 전북, 6위 인천과 4위 강원의 맞대결이에요. 이긴 팀은 승점 3점을 얻고 경쟁 상대와의 승점 차도 벌릴 수 있어요.", w=384)
f.para("FC서울은 정규시즌 33라운드에서 조기 우승을 확정했어요. 일곱 번째 우승이에요. 최종전인 38라운드는 파이널B가 12월 5일 토요일, 파이널A가 12월 6일 일요일 오후 2시에 일제히 열려요. 그날 K리그1 순위가 확정돼요.")
f.gloss("진출권 = clasificación · 잔류 = permanencia · 일제히 = todos a la vez · 확정되다 = ser confirmado")
f.head("지난주 한국시리즈, 다시 보기", 25)
f.para("지난주에는 야구 소식이 있었어요. 삼성 라이온즈가 kt wiz를 4승 1패로 이겨 한국시리즈에서 우승했어요. 2014년 이후 12년 만의 우승이에요. 통산 아홉 번째 우승이에요. 자세한 이야기는 지난주 신문 4면에 있어요.")
f.gloss("통산 = en total · 다시 보기 = repaso")
f.head("축구장의 응원", 25)
f.para("축구장에서는 응원이 또 하나의 재미예요. 팬들은 노래를 부르고 손을 흔들어요. 응원하는 팀의 노래를 함께 부르면 경기장이 하나가 돼요.")
f.gloss("흔들다 = agitar · 하나가 되다 = ser uno solo")
f.end_report()

# ---- fixtures diagram (cols 0-2) ----
ly = 1210
p.text(MX, ly + 26, "37라운드 대진　Partidos de la jornada 37", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
steps = [
    ("11월 28일", "서울과 대전\n서울월드컵경기장"),
    ("11월 28일", "안양과 제주\n포항과 광주\n부천과 김천"),
    ("11월 29일", "울산과 전북\n울산문수경기장"),
    ("11월 29일", "인천과 강원\n인천전용경기장"),
]
bw, bh, by0 = 312, 150, ly + 58
for i, (t, d) in enumerate(steps):
    x0 = MX + i * (bw + 25)
    p.rect(x0, by0, bw, bh, fill=PAPER if i != 2 else BOX, stroke=OLIVE if i == 2 else LINE, sw=1.6 if i == 2 else 1.2)
    p.text(x0 + bw / 2, by0 + 40, t, 24, "sans", True, OLIVE, anchor="middle")
    for j, ln in enumerate(d.split("\n")):
        p.text(x0 + bw / 2, by0 + 76 + j * 28, ln, 20, "serif", False, INK, anchor="middle")
    if i < 3:
        ax = x0 + bw + 3
        p.add(f'<path d="M{ax} {by0 + bh/2 - 9} L{ax + 20} {by0 + bh/2} L{ax} {by0 + bh/2 + 9}" fill="none" stroke="{OLIVE}" stroke-width="2.6"/>')
p.para(MX, by0 + bh + 34, "위 그림은 37라운드 대진이에요. 최종전은 12월 5일과 6일이에요.", 20.5, "serif", False, GREY, 1323.5, 1.4)

# col 3: soccer image + calendar facts
ix = COLX[3]
image(p, "soccer.jpg", ix, 200, CW, 240)
cy3 = caption(p, ix, 440, CW, "20세기 초 미국의 축구팀. 축구의 가을은 길어요.",
              "사진: Bain News Service — Public domain (Wikimedia Commons)")
facts = ["37라운드: 11월 28~29일",
         "서울-대전: 11월 28일 14시",
         "울산-전북: 11월 29일 14시",
         "최종전: 12월 5~6일"]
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
e.ex("B1", "Opción múltiple", "C", "Jornada 37, 28–29 de nov.",
     "37라운드는 언제예요? A. 11월 21~22일 · B. 12월 5~6일 · C. 11월 28~29일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "Seúl–Daejeon, 28 de nov., 14 h, Seoul World Cup Stadium",
     "서울과 대전은 언제, 어디에서 만나요? A. 11월 29일 울산 · B. 11월 28일 서울월드컵경기장 · C. 12월 6일 인천", size=20, gap=7)
e.ex("B1", "Opción múltiple", "A", "Final B el 5 de dic., final A el 6 de dic.",
     "최종전은 언제예요? A. 파이널B 12월 5일, 파이널A 12월 6일 · B. 모두 12월 5일 · C. 모두 12월 6일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "Primer título de Samsung en 12 años",
     "삼성의 한국시리즈 우승은 몇 년 만이에요? A. 5년 만 · B. 12년 만 · C. 7년 만", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "Completar", "37", "La jornada 37 de la K League empieza esta semana",
     "이번 주에 열리는 K리그1은 ___라운드예요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "대전", "Seúl–Daejeon el 28 de nov.",
     "11월 28일에는 서울과 ___이 만나요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "전북", "Ulsan–Jeonbuk el 29 de nov.",
     "11월 29일에는 울산과 ___이 만나요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "12", "Samsung volvió a ganar después de 12 años",
     "삼성은 2014년 이후 ___년 만에 우승했어요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "6", "La fase final tiene dos grupos de 6 equipos",
     "파이널A와 파이널B는 각각 ___개 팀이에요.", instr="Completar", size=20, gap=7)
e.head("C　문장 바꾸기", 25)
e.glossline("문장을 과거형으로 바꾸세요. 바꾼 문장은 모두 이 신문에 나온 일이에요.")
e.ex("B1", "Transformar", "서울이 조기 우승을 확정했어요.", "확정하다: pasado 확정했어요",
     "서울이 조기 우승을 확정해요. → ___", instr="Reformular", size=20, gap=7)
e.ex("B1", "Transformar", "삼성이 kt wiz를 이겼어요.", "이기다: pasado 이겼어요",
     "삼성이 kt wiz를 이겨요. → ___", instr="Reformular", size=20, gap=7)
e.ex("B1", "Transformar", "파이널라운드가 10월 31일에 시작했어요.", "시작하다: pasado 시작했어요",
     "파이널라운드가 10월 31일에 시작해요. → ___", instr="Reformular", size=20, gap=7)
e.ex("B1", "Transformar", "삼성이 4승 1패로 우승했어요.", "우승하다: pasado 우승했어요",
     "삼성이 4승 1패로 우승해요. → ___", instr="Reformular", size=20, gap=7)
e.match_set("B1", "Relacionar",
            ["파이널A", "파이널B", "한국시리즈", "K리그1"],
            ["삼성이 kt를 4승 1패로 이겼어요",
             "서울이 조기 우승했어요",
             "상위 6개 팀이 ACL 진출권을 두고 싸워요",
             "하위 6개 팀이 1부 잔류를 두고 싸워요"],
            ["c", "d", "a", "b"],
            ["파이널A = los 6 de arriba pelean por una plaza en la ACL c", "파이널B = los 6 de abajo pelean por la permanencia d", "한국시리즈 = Samsung 4-1 a", "K리그1 = Seúl, victoria anticipada b"],
            instr="Relacionar palabras y notas", head="D　짝 맞추기")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-seupocheu.svg")
print("P4 saved, exercises so far:", len(REG))
