# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 청년 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("청년　Juventud", "Lucerna", "레벨 B1　AAA와 12월 컴백　Los AAA y los regresos de diciembre")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("12월 5일과 6일 — AAA가 열려요, 가오슝에서", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("아시아 아티스트 어워즈, AAA가 12월 5일 토요일과 6일 일요일에 열려요. 장소는 대만 가오슝 국가체육장이에요. 이틀 동안 열려요. AAA는 대만 가오슝에서 열려요. 사회는 장원영이 맡아요. 여섯 번째로 사회를 봐요. 함께 사회를 보는 사람은 지창욱, 성한빈, 쯔위예요.")
f.para("무대에는 CORTIS, ATEEZ, RIIZE, NMIXX, ZEROBASEONE, TOMORROW X TOGETHER, YENA, ALPHA DRIVE ONE, LNGSHOT, TUIDE가 올라요. 배우 변우석, 김선호, 고윤정도 나와요. 이틀 동안 약 10만 석이 이미 매진됐어요.", w=414)
f.para("AAA는 연말 시상식의 마지막이에요. MMA는 11월 14일과 15일에 서울 고척스카이돔에서 열렸어요. 처음으로 이틀 동안 열렸어요. MAMA는 11월 20일과 21일에 오사카 교세라돔에서 열렸어요. 엔하이픈이 대상을 받았어요. 그다음 시상식은 내년 1월 9일과 10일에 하노이에서 열리는 골든디스크어워즈예요.")
f.gloss("맡다 = presentar · 매진 = agotado · 대상 = gran premio")
f.box("12월 청년 숫자　Jóvenes en cifras", [
    ("5~6 — AAA가 열리는 날짜 (12월 5~6일, 가오슝)", "serif", False, INK, 20.5, 1.4),
    ("1 — EXO-KASE 앨범이 나오는 날 (12월 1일)", "serif", False, INK, 20.5, 1.4),
    ("4 — Mark 정규 앨범이 나오는 날 (12월 4일)", "serif", False, INK, 20.5, 1.4),
    ("150 — SBS 가요대전 방청권, 150장 추첨", "serif", False, INK, 20.5, 1.4, 338),
])
f.head("12월 컴백", 25)
f.para("12월에도 컴백이 이어져요. EXO의 카이와 세훈이 만든 새 유닛 EXO-KASE의 첫 미니앨범 'Waking Up The City'는 12월 1일 화요일에 나와요. 노래가 7곡 들어 있어요. 동명의 타이틀곡과 두 사람의 솔로곡이 있어요.")
f.para("Mark의 정규 앨범 'WINDMILL'은 12월 4일 금요일에 나와요. 김종현의 싱글 '행복지수'도 12월 4일에 나와요. 김종현은 3월에 전역한 뒤 처음 내는 노래예요. 팬 콘서트는 12월 13일에 열려요.")
f.gloss("유닛 = unidad · 전역 = baja (del servicio) · 이어지다 = continuar")
f.head("수험생 혜택, 아직 남아 있어요", 25)
f.para("수능이 끝난 수험생을 위한 혜택이 아직 남아 있어요. SKT는 SBS 가요대전 방청권을 150장 추첨으로 줘요. SBS 가요대전은 12월 24일과 25일에 고양 킨텍스에서 열리는 30주년 공연이에요. 신청 마감은 12월 18일, 발표는 12월 19일이에요.")
f.para("통신사마다 혜택이 달라요. KT의 'Y수능 페스타'는 12월 31일까지예요. LGU+의 '버킷리스트 챌린지'는 11월 19일부터 12월 31일까지예요. 참가자 전원에게 다이소 2만 원권을 주고, 1명에게는 하나투어 500만 원 여행권을 추첨으로 줘요. 이 혜택들은 통신사의 마케팅 행사예요. 선착순인지 추첨인지 확인하세요.")
f.gloss("혜택 = ventaja · 전원 = todos · 선착순 = por orden de llegada")
f.head("최종전과 AAA, 같은 주말", 25)
f.para("12월 5일과 6일, 같은 주말에 K리그 최종전과 AAA가 열려요. 축구장에서 응원하고, 집에서 AAA를 보는 주말이에요. 어떤 경기를 볼지, 어떤 무대를 볼지 미리 정해 두세요.")
f.gloss("미리 = con antelación · 정해 두다 = decidir de antemano")
f.end_report()

# col 3: study image + 당신
ix = COLX[3]
image(p, "study.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "도서관에서 공부하는 학생들.",
              "사진: Gary Todd — CC0 (Wikimedia Commons) · 자료 사진")
ey3 = cy3 + 24
etvous = "당신은? AAA에서 보고 싶은 무대는 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Qué actuación de los AAA quieres ver más? Escribe dos frases en coreano y envíalas.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Qué actuación de los AAA quieres ver más? Escribe dos frases en coreano y envíalas.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Ejercicios p. 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la p. 8　Los niveles pueden mezclarse; busca por número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　이해", 25)
e.glossline("5면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B1", "Opción múltiple", "A", "Los AAA se celebran en Kaohsiung",
     "AAA는 어디에서 열려요? A. 대만 가오슝 · B. 서울 · C. 오사카", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "AAA el 5 y 6 de diciembre",
     "AAA는 언제예요? A. 11월 14~15일 · B. 12월 5~6일 · C. 12월 24~25일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "A", "Álbum de EXO-KASE, a la venta el 1 de diciembre",
     "EXO-KASE의 앨범은 언제 나와요? A. 12월 1일 · B. 12월 4일 · C. 12월 13일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "Álbum de Mark, a la venta el 4 de diciembre",
     "Mark의 정규 앨범은 언제 나와요? A. 12월 1일 · B. 12월 4일 · C. 12월 5일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "A", "SBS Gayo Daejeon: 150 entradas por sorteo",
     "SBS 가요대전 방청권은 몇 장이에요? A. 150장 · B. 5,000장 · C. 10만 장", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "Completar", "가오슝", "Los AAA se celebran en Kaohsiung",
     "AAA는 대만 ___에서 열려요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "장원영", "Jang Won-young presenta los AAA por 6.ª vez",
     "AAA 사회는 ___이 맡아요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "7", "Álbum de EXO-KASE: 7 canciones",
     "EXO-KASE의 앨범에는 노래가 ___곡 들어 있어요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "18", "SBS Gayo Daejeon: inscripción hasta el 18 de diciembre",
     "SBS 가요대전 신청 마감은 12월 ___일이에요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "31", "Oferta de KT hasta el 31 de diciembre",
     "KT의 'Y수능 페스타'는 12월 ___일까지예요.", instr="Completar", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("5면의 숫자로 답하세요.")
e.ex("B1", "Completar", "6", "Jang Won-young presenta los AAA por 6.ª vez",
     "장원영은 ___번째로 AAA 사회를 봐요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "19", "Reto LGU+ desde el 19 de noviembre",
     "LGU+의 '버킷리스트 챌린지'는 11월 ___일부터 시작돼요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "10", "AAA: unas 100.000 entradas agotadas",
     "AAA는 이틀 동안 약 ___만 석이 매진됐어요.", instr="Completar", size=20, gap=7, bw=354)
e.ex("B1", "Completar", "13", "Concierto de fans de Kim Jong-hyeon, 13 de diciembre",
     "김종현의 팬 콘서트는 12월 ___일에 열려요.", instr="Completar", size=20, gap=7, bw=354)
e.head("D　문장 만들기", 25)
e.glossline("말을 바른 순서로 놓아 문장을 만드세요.")
e.ex("B1", "Formar frases", "AAA는 가오슝에서 열려요.", "Orden: sujeto + lugar + verbo",
     "AAA는 / 가오슝에서 / 열려요 → ___", instr="Formar frases", size=20, gap=7)
e.ex("B1", "Formar frases", "우리는 AAA를 봐요.", "Sujeto + objeto + verbo",
     "우리는 / AAA를 / 봐요 → ___", instr="Formar frases", size=20, gap=7)
e.ex("B1", "Formar frases", "EXO-KASE의 앨범은 12월 1일에 나와요.", "El álbum salió el 1 de diciembre",
     "EXO-KASE의 앨범은 / 12월 1일에 / 나와요 → ___", instr="Formar frases", size=20, gap=7)
e.ex("B1", "Formar frases", "수험생은 혜택을 확인해요.", "Los examinados revisan las ventajas",
     "수험생은 / 혜택을 / 확인해요 → ___", instr="Formar frases", size=20, gap=7)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-cheongnyeon.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 깊이 읽기 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("깊이 읽기　Lectura a fondo", "Lucerna", "레벨 B2　김장 적기가 늦어지는 이유　Por qué el mejor día del kimjang se retrasa")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("김장 적기는 왜 늦어져요? — 따뜻해지는 겨울", 37)
f.byline("Lucerna 편집부　읽기 레벨: B2")
f.para("서울 김장 적기는 해마다 늦어지고 있어요. 1920년대부터 1950년대까지의 평균은 11월 25일이었어요. 1981년부터 2010년까지의 평균은 11월 29일이었어요. 2026년 예상일은 11월 30일이에요. 백 년 사이에 적기가 닷새 늦어졌어요. 김장 적기가 늦어진다는 것은 겨울이 늦게 온다는 뜻이에요.", w=404)
f.para("이유는 날씨예요. 기상청이 11월 23일에 발표한 3개월 전망에 따르면, 올해 5월에 시작된 강한 엘니뇨가 12월에 정점에 달해요. 엘니뇨가 강하면 겨울이 따뜻해져요. 12월과 2월은 평년보다 따뜻할 확률이 50%예요. 1월은 따뜻할 확률과 비슷할 확률이 각각 40%, 낮을 확률이 20%예요.")
f.para("적기의 기준도 알아야 해요. 하루 평균기온이 4도 이하로 내려가고, 아침 최저기온이 0도 아래로 머무는 때가 적기예요. 날씨가 따뜻하면 김치가 빨리 익어요. 김치를 오래 두고 먹으려면 적기를 지키는 것이 좋아요.")
f.para("하지만 따뜻한 겨울이 곧 쉬운 겨울은 아니에요. 북극 해빙이 줄고 유라시아 적설이 늘면 갑자기 한파와 폭설이 올 수 있어요. 수도권과 강원도에서는 겨울 기상가뭄이 올 수도 있어요. 전망은 확률이에요. 매일의 날씨는 그날 확인해야 해요.")
f.gloss("해마다 = cada año · 정점 = máximo · 기준 = criterio · 익다 = madurar")
f.head("수능 뒤의 시간표", 25)
f.para("시험이 끝났다고 끝난 것이 아니에요. 수능 정답은 12월 1일 화요일 오후 5시에 확정돼요. 한능검 문항 이의신청은 11월 30일 오전 10시에 시작돼 12월 1일 오후 5시에 마감해요. 심의 결과는 12월 7일 월요일 오후 4시에 나와요.", w=374)
f.para("수능 성적과 한능검 결과는 12월 11일 금요일에 나와요. 한능검 결과는 오전 10시에 발표돼요. 수시 최초 합격자 발표는 12월 18일 이전에 나와요. 정시 원서접수는 내년 1월 4일부터 7일까지예요. 2027년부터 9급 공무원 한국사 과목은 한능검 3급 이상으로 대체돼요.")
f.gloss("심의 = revisión · 마감 = fecha límite · 대체 = sustituir")
f.box("수능 뒤의 날짜　Fechas tras el CSAT", [
    ("12월 1일 17:00 — 수능 정답 확정", "serif", False, INK, 20, 1.35),
    ("12월 7일 16:00 — 한능검 심의 결과", "serif", False, INK, 20, 1.35),
    ("12월 11일 — 수능 성적·한능검 결과", "serif", False, INK, 20, 1.35),
    ("12월 18일 이전 — 수시 최초 합격자 발표", "serif", False, INK, 20, 1.35),
    ("내년 1월 4~7일 — 정시 원서접수", "serif", False, INK, 20, 1.35),
])
f.end_report()

# ---- comparison table (cols 0-2) ----
ty = 1210
p.text(MX, ty + 26, "서울 김장 적기, 어떻게 달라졌어요　Cómo se retrasó el mejor día del kimjang en Seúl", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ty + 40, OLIVE, 2)
rows = [
    ("시기", "서울 김장 적기", "무슨 뜻이에요"),
    ("1920~50년대", "11월 25일", "백 년 전의 평균이에요"),
    ("1981~2010년", "11월 29일", "30년 평균이에요"),
    ("2026년 예상", "11월 30일", "웨더아이 예상일이에요"),
]
tw = [300, 512, 511.5]
yy = ty + 58
for r, (c0, c1, c2) in enumerate(rows):
    x0 = MX
    for j, cell in enumerate((c0, c1, c2)):
        hdr = (r == 0)
        p.rect(x0, yy, tw[j], 52, fill=CLOTH if hdr else (BOX if r % 2 else PAPER), stroke=LINE, sw=1.1)
        p.text(x0 + 18, yy + 35, cell, 21 if not hdr else 20, "sans" if hdr else "serif", hdr,
               ONCLOTH if hdr else INK)
        x0 += tw[j]
    yy += 52
p.para(MX, yy + 30, "표의 자료: 웨더아이 2026년 예상일, 기상청 3개월 전망 (11월 23일) — 날짜를 먼저 보세요.", 19.5, "serif", False, GREY, 1323.5, 1.4)

# col 3: how-to-read boxes (no image on P6)
ix = COLX[3]
howto = ["① 날짜를 봐요", "② 기준을 봐요", "③ 결과를 봐요"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in howto) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "날씨 뉴스 읽는 법", 24, "sans", True, OLIVE)
yy3 += 52
for t in howto:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
dy3 = sy3 + sh + 26
dlist = ["김장 적기 — 11월 30일", "정답 확정 — 12월 1일", "최종전 — 12월 5~6일", "성적 — 12월 11일"]
sh2 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in dlist) + 32
p.rect(ix, dy3, CW, sh2, fill="#f0eee5")
yy3 = dy3 + 16
p.text(ix + 22, yy3 + 26, "이번 주의 날짜", 24, "sans", True, OLIVE)
yy3 += 52
for t in dlist:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", dy3 + sh2)

# ---- P6 exercises ----
ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Ejercicios p. 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la p. 8　Los niveles pueden mezclarse; busca por número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　표 읽기", 25)
e.glossline("6면의 표를 보고 맞는 답을 고르세요.")
e.ex("B2", "Opción múltiple", "B", "Mejor día del kimjang, años 1920–50: 25 de noviembre",
     "1920~50년대 서울 김장 적기는 언제였어요? A. 11월 29일 · B. 11월 25일 · C. 11월 30일", size=20, gap=7)
e.ex("B2", "Opción múltiple", "A", "Media 1981–2010: 29 de noviembre",
     "1981~2010년 서울 김장 적기 평균은 언제였어요? A. 11월 29일 · B. 11월 25일 · C. 12월 2일", size=20, gap=7)
e.ex("B2", "Opción múltiple", "C", "Previsión 2026: 30 de noviembre",
     "2026년 서울 김장 적기 예상일은 언제예요? A. 11월 25일 · B. 11월 29일 · C. 11월 30일", size=20, gap=7)
e.ex("B2", "Opción múltiple", "A", "El Niño alcanza su máximo en diciembre",
     "엘니뇨는 언제 정점에 달해요? A. 12월 · B. 5월 · C. 1월", size=20, gap=7)
e.ex("B2", "Opción múltiple", "B", "Mejor día 5 días más tarde en un siglo",
     "백 년 사이에 김장 적기는 얼마나 늦어졌어요? A. 1일 · B. 5일 · C. 10일", size=20, gap=7)
e.head("B　이해", 25)
e.glossline("6면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B2", "Opción múltiple", "A", "Respuestas del CSAT fijadas el 1 de diciembre a las 17:00",
     "수능 정답은 언제 확정돼요? A. 12월 1일 오후 5시 · B. 12월 11일 · C. 11월 30일", size=20, gap=7)
e.ex("B2", "Opción múltiple", "B", "Resultados del CSAT y del HanNeungGeom, 11 de diciembre",
     "수능 성적과 한능검 결과는 언제 나와요? A. 12월 1일 · B. 12월 11일 · C. 12월 7일", size=20, gap=7)
e.ex("B2", "Opción múltiple", "A", "Primeros admitidos antes del 18 de diciembre",
     "수시 최초 합격자 발표는 언제 나와요? A. 12월 18일 이전 · B. 12월 1일 · C. 내년 1월 4일", size=20, gap=7)
e.ex("B2", "Opción múltiple", "B", "Solicitudes regulares, 4–7 de enero de 2027",
     "정시 원서접수는 언제예요? A. 12월 11일 · B. 내년 1월 4~7일 · C. 12월 18일", size=20, gap=7)
e.ex("B2", "Opción múltiple", "A", "Desde 2027, el HanNeungGeom (nivel 3+) sustituye la asignatura de historia del examen de funcionario",
     "2027년부터 9급 공무원 한국사 과목은 무엇으로 대체돼요? A. 한능검 3급 이상 · B. 수능 성적 · C. 면접", size=20, gap=7)
e.head("C　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B2", "Completar", "적기", "El mejor día del kimjang se retrasa cada año",
     "김장 ___은 해마다 늦어지고 있어요.", instr="Completar", size=20, gap=7)
e.ex("B2", "Completar", "엘니뇨", "Un El Niño fuerte anuncia un invierno cálido",
     "___가 강하면 겨울이 따뜻해져요.", instr="Completar", size=20, gap=7)
e.ex("B2", "Completar", "한파", "Olas de frío y nevadas aún posibles",
     "갑자기 ___와 폭설이 올 수 있어요.", instr="Completar", size=20, gap=7)
e.ex("B2", "Completar", "기준", "La temperatura fija el mejor día",
     "김장 적기의 ___은 기온이에요.", instr="Completar", size=20, gap=7)
e.head("D　맞다 틀리다", 25)
e.glossline("문장이 맞으면 맞다, 틀리면 틀리다를 고르세요.")
e.ex("B2", "Verdadero o falso", "틀리다", "Un invierno cálido no es un invierno fácil — las olas de frío y la nieve siguen siendo posibles.",
     "따뜻한 겨울은 곧 쉬운 겨울이에요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Verdadero o falso", "맞다", "Mejor día 5 días más tarde en un siglo",
     "백 년 사이에 김장 적기는 닷새 늦어졌어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Verdadero o falso", "틀리다", "Los pronósticos son probabilidades; revisa cada día",
     "전망은 확률이니까 매일의 날씨를 확인할 필요가 없어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Verdadero o falso", "맞다", "Los resultados salen el 11 dic.",
     "수능 성적은 12월 11일에 나와요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-gipi.svg")
print("P6 saved, exercises so far:", len(REG))
