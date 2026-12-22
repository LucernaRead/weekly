# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-es/svg"
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 청년 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("청년　Jóvenes", "Lucerna", "레벨 B1　새해 첫 공연과 다이어리　Primer concierto y agenda nueva")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("새해 첫 공연, 그리고 새 다이어리 첫 장", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("새해 첫날부터 큰 공연이 열려요. 스트레이 키즈의 공연이 1월 1일 금요일 저녁 6시에 고척스카이돔에서 열려요. 1월 2일 토요일에는 오후 5시에 열려요. 공연 이름은 'RUN IT SEOUL SPECIAL'로 안내됐어요. 표 값은 132,000원부터 165,000원까지로 안내됐어요. 예매처 안내로 확인하세요.")
f.head("극장에서 보는 월드투어", 25)
f.para("12월 29일 화요일 밤 8시 45분에는 BTS 월드투어 라이브뷰잉이 국내 극장에서 열려요. 자카르타 공연을 큰 화면으로 함께 봐요. 표 값은 59,000원으로 안내됐어요. CGV와 롯데시네마, 메가박스에서 볼 수 있다고 안내됐어요. 남은 자리는 극장 안내로 확인하세요 [TO-FILL 2026-12-29].")
f.gloss("공연 concierto · 극장 cine · 예매 reserva · 자리 asiento.")
f.head("새해 다이어리, 기록의 방식", 25)
f.para("1월 1일은 새 다이어리의 첫 장을 여는 날이에요. 종이 다이어리를 쓰는 사람도 있고, 디지털 플래너를 쓰는 사람도 있어요. 불렛저널로 하루를 기록하는 사람도 많아요. 만다라트 계획표는 가운데에 목표를 쓰고, 둘레에 여덟 가지 일을 쓰는 9 곱하기 9 표예요. 기록 방식은 사람마다 달라요. 중요한 것은 계속 쓰는 일이에요.")
f.gloss("다이어리 agenda · 기록 nota · 목표 objetivo · 계속 seguir.")
f.head("붉은 양의 해, 알파 쉽", 25)
f.para("2027년은 정미년, 붉은 양의 해예요. 띠가 바뀌는 기준을 입춘으로 보는 설명도 있어요. 2027년 입춘은 2월 4일 목요일이에요. 서울대 소비트렌드분석센터의 '트렌드 코리아 2027'은 올해 슬로건을 '알파 쉽'으로 내놨어요. 권태사회와 라이프 ROI 같은 키워드 열 개를 제시했어요. 이것은 저자들의 전망이에요. 통계 사실이 아니에요.")
f.gloss("띠 signo · 입춘 inicio primaveral · 전망 perspectiva · 제시하다 presentar.")
f.head("계획은 작게, 기록은 매일", 25)
f.para("새해 계획은 작게 세우는 게 좋아요. 하루에 한국어로 두 문장 쓰기, 일주일에 한 번 산책하기처럼요. 다이어리 첫 장에 목표를 쓰고, 매일 짧게 기록하세요. 공연을 본 날도, 첫 해를 본 아침도 기록이 돼요. 사흘 연휴가 끝나면 월요일이 와요. 기록은 연휴 뒤에도 이어져요.")
f.gloss("계획 plan · 산책 paseo · 매일 a diario.")
f.para("청년의 새해는 무대와 기록으로 시작해요. 12월 29일 극장의 큰 화면에서, 1월 1일 고척돔의 무대까지요.")
f.box("청년 숫자　Cifras jóvenes", [
    ("37 — 가요대제전 출연 팀 (12월 31일)", "serif", False, INK, 20.5, 1.4),
    ("18:00 — 1월 1일 고척 공연 시작", "serif", False, INK, 20.5, 1.4),
    ("59,000 — 라이브뷰잉 표 값 (원, 안내)", "serif", False, INK, 20.5, 1.4),
    ("9×9 — 만다라트 계획표의 크기", "serif", False, INK, 20.5, 1.4, 338),
])
f.head("골든디스크, 투표는 1월 3일까지", 25)
f.para("제41회 골든디스크어워즈는 1월 9일 토요일과 10일 일요일에 베트남 하노이에서 열려요. 인기상 투표 마감은 1월 3일 일요일 밤 11시 30분으로 보도됐어요. 수상 결과는 시상식에서 발표돼요. 이번 주에는 투표 마감까지만 전해요. 결과는 다음 신문에서 전해요.")
f.gloss("투표 votación · 마감 cierre · 발표 anuncio.")
f.head("기록이 쌓이는 법", 25)
f.para("기록은 짧아야 오래 가요. 하루 세 줄이면 충분해요. 오늘 본 무대, 오늘 들은 노래, 내일 하고 싶은 일을 쓰세요. 다이어리에 스티커를 붙이는 사람도 있고, 사진만 붙이는 사람도 있어요. 방식보다 계속이 중요해요. 1월 1일 첫 장이 12월의 마지막 장까지 이어지게 하세요.")
f.end_report()

ix = COLX[3]
facts = ["12월 29일 — BTS 라이브뷰잉 밤 8시 45분",
         "1월 1일 — 스트레이 키즈 고척 저녁 6시",
         "1월 2일 — 스트레이 키즈 고척 오후 5시",
         "2월 4일 — 입춘, 띠 교체 기준 설명"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "청년 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 새해 다이어리 첫 장에 무엇을 쓰고 싶어요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Qué quieres escribir en la primera página de la agenda nueva? Escríbenos dos frases en coreano.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　Cuéntanos", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Qué quieres escribir en la primera página de la agenda nueva? Escríbenos dos frases en coreano.", 20, "sans", False, GREY, CW - 44, 1.42) + 10
by3 = ey3 + eh + 26
btxt = "다음 주에는 골든디스크어워즈가 열려요. 1월 9일과 10일, 하노이에서예요."
bh = 62 + len(wrap(btxt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("La semana que viene, los Golden Disc Awards en Hanói, el 9 y el 10 de enero.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(ix + 22, yy3 + 26, "다음 주 미리보기", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, btxt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "La semana que viene, los Golden Disc Awards en Hanói, el 9 y el 10 de enero.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", by3 + bh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Ejercicios, página 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Niveles mezclados; busca el número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　이해", 25)
e.glossline("5면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B1", "Opción múltiple", "A", "Stray Kids en Gocheok: 1 de enero, 18:00",
     "스트레이 키즈 공연은 1월 1일 몇 시에 열려요? A. 저녁 6시 · B. 오후 5시 · C. 밤 8시 45분", size=20, gap=7)
e.ex("B1", "Opción múltiple", "A", "Visionado en directo BTS: 29 de diciembre, 20:45",
     "BTS 라이브뷰잉은 언제 열려요? A. 12월 29일 · B. 1월 1일 · C. 1월 2일", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "Tabla Mandalart: 9 por 9",
     "만다라트 계획표는 어떤 크기예요? A. 3 곱하기 3 · B. 9 곱하기 9 · C. 12 곱하기 12", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "2027 es el año de la oveja roja",
     "2027년은 무슨 해예요? A. 붉은 말의 해 · B. 붉은 양의 해 · C. 푸른 용의 해", size=20, gap=7)
e.ex("B1", "Opción múltiple", "B", "«Oveja alfa» es la perspectiva de los autores",
     "'알파 쉽' 키워드는 무엇이에요? A. 통계 사실 · B. 저자들의 전망 · C. 정부 발표", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "Completar", "1", "Stray Kids actúa el 1 de enero",
     "스트레이 키즈 공연은 1월 ___일 금요일에 열려요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "29", "Visionado en directo BTS: 29 de diciembre",
     "BTS 라이브뷰잉은 12월 ___일 화요일이에요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "59,000", "Entrada según lo anunciado: 59.000 wones",
     "라이브뷰잉 표 값은 ___원으로 안내됐어요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "4", "Comienzo de la primavera: 4 de febrero",
     "2027년 입춘은 2월 ___일 목요일이에요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "다이어리", "Primera página de la agenda nueva",
     "새해 ___ 첫 장을 여는 날이에요.", instr="Completar", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("5면의 숫자로 답하세요.")
e.ex("B1", "Completar", "2", "Stray Kids: 2 de enero, 17:00",
     "스트레이 키즈 공연은 1월 ___일 오후 5시에도 열려요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "45", "Visionado en directo: 20:45",
     "라이브뷰잉은 밤 8시 ___분에 열려요.", instr="Completar", size=20, gap=7)
e.ex("B1", "Completar", "10", "Diez palabras clave de tendencias",
     "'트렌드 코리아 2027' 키워드는 ___개예요.", instr="Completar", size=20, gap=7, bw=354)
e.ex("B1", "Completar", "132,000", "Entradas según lo anunciado desde 132.000 wones",
     "고척 공연 표 값은 ___원부터로 안내됐어요.", instr="Completar", size=20, gap=7, bw=354)
e.head("D　문장 만들기", 25)
e.glossline("말을 바른 순서로 놓아 문장을 만드세요.")
e.ex("B1", "Formar frases", "새해 계획은 작게 세우는 게 좋아요.", "Orden: sujeto + adverbio + verbo",
     "새해 계획은 / 작게 / 세우는 게 좋아요 → ___", instr="Formar frases", size=20, gap=7)
e.ex("B1", "Formar frases", "기록 방식은 사람마다 달라요.", "Orden: sujeto + alcance + verbo",
     "기록 방식은 / 사람마다 / 달라요 → ___", instr="Formar frases", size=20, gap=7)
e.ex("B1", "Formar frases", "공연은 고척스카이돔에서 열려요.", "Orden: sujeto + lugar + verbo",
     "공연은 / 고척스카이돔에서 / 열려요 → ___", instr="Formar frases", size=20, gap=7)
e.ex("B1", "Formar frases", "2027년은 붉은 양의 해예요.", "Orden: sujeto + modificador + nombre",
     "2027년은 / 붉은 양의 / 해예요 → ___", instr="Formar frases", size=20, gap=7)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-cheongnyeon.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 깊이 읽기 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("깊이 읽기　Lectura a fondo", "Lucerna", "레벨 B2　1월 1일부터 바뀌는 숫자　Cifras que cambian el 1 de enero")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("1월 1일부터 바뀌는 숫자들", 37)
f.byline("Lucerna 편집부　읽기 레벨: B2")
f.para("새해 첫날, 생활의 숫자가 한꺼번에 바뀌어요. 최저임금은 시간급 10,320원에서 10,700원으로 올라요. 380원, 3.7% 인상됐어요. 월 환산액은 2,236,300원이에요. 고용노동부고시 제2026-60호로 확정됐어요. 국민연금 보험료율은 9.5%에서 10%가 돼요. 직장인 본인 부담은 5%예요. 기준 중위소득은 4인 가구 6,929,885원으로 6.70% 올라요.")
f.para("월세 세액공제 한도는 연 1,000만 원에서 1,400만 원으로 늘어난다고 안내됐어요. 세법 개정은 국회 통과 뒤 공포 절차가 남아 있어요 [TO-FILL 2026-12-31]. 최저임금과 국민연금은 확정됐어요. 세액공제는 최종 공포를 확인하세요.")
f.gloss("최저임금 salario mínimo · 인상 subida · 확정 confirmado · 공포 promulgación.")
f.head("연말정산, 12월 31일이 마감이에요", 25)
f.para("연말정산 공제 대상 지출과 기부, 연금저축 납입은 12월 31일까지예요. 간소화 서비스는 2027년 1월 15일 금요일에 열릴 예정이에요. 일괄제공 동의는 1월 19일까지예요. 환급은 2월 급여에 반영돼요. 국세청 발표 기준이에요.")
f.gloss("연말정산 liquidación de fin de año · 공제 deducción · 기부 donación · 환급 devolución.")
f.head("인파관리, 17곳을 지켜봐요", 25)
f.para("행정안전부는 12월 24일부터 1월 3일까지 11일 동안 연말연시 인파관리 특별대책기간을 운영해요. 전국 17곳이 중점관리 대상이에요. 순간 최대 예상 인파는 강릉 해맞이 21만 명, 명동 11만 5천 명, 홍대 10만 5천 명이에요. 예상은 실제와 다를 수 있어요.")
f.gloss("대책 medidas · 예상 previsión · 실제 realidad.")
f.head("독감 후속 — 줄었지만, 어르신은 늘었어요", 25)
f.para("질병관리청 50주(12월 6일~12일) 수치예요. 의사환자 분율은 외래환자 1,000명당 54.1명에서 48.6명으로 줄었어요. 병원급 입원환자는 1,580명이에요. 그런데 65세 이상 의사환자만 19.3명에서 20.1명으로 늘었어요. 양성 사망 신고는 84건이에요. 51주 수치는 아직 발표 전이에요 [TO-FILL 2026-12-24].")
f.gloss("의사환자 paciente sospechoso · 분율 proporción · 신고 notificación.")
f.box("바뀌는 숫자　Cifras que cambian", [
    ("10,700 — 최저임금 시간급 (원)", "serif", False, INK, 20, 1.35),
    ("10% — 국민연금 보험료율 (본인 5%)", "serif", False, INK, 20, 1.35),
    ("48.6 — 50주 독감 의사환자 (1,000명당)", "serif", False, INK, 20, 1.35),
    ("21만 — 강릉 해맞이 예상 인파 (명)", "serif", False, INK, 20, 1.35),
])
f.end_report()

# ---- chart (cols 0-2): official crowd estimates ----
ty = 1210
p.text(MX, ty + 26, "연말연시 예상 인파　Multitudes previstas, previsión del Ministerio del Interior y de Seguridad", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ty + 40, OLIVE, 2)
data = [("강릉 해맞이", 21), ("명동", 11.5), ("홍대", 10.5), ("보신각", 3)]
chart_x, chart_y, chart_w, chart_h = MX, ty + 70, 1323.5, 190
maxv = 22
bw2 = 170
gap2 = (chart_w - len(data) * bw2) / (len(data) + 1)
for i, (lab, v) in enumerate(data):
    x0 = chart_x + gap2 + i * (bw2 + gap2)
    h = chart_h * v / maxv
    p.rect(x0, chart_y + chart_h - h, bw2, h, fill=CLOTH if i == 0 else OLIVE)
    p.text(x0 + bw2 / 2, chart_y + chart_h - h - 12, f"{v:g}만", 21, "sans", True, OLIVE, anchor="middle")
    p.text(x0 + bw2 / 2, chart_y + chart_h + 30, lab, 20, "sans", False, INK, anchor="middle")
p.hline(chart_x, chart_x + chart_w, chart_y + chart_h, LINE, 1.2)
p.para(MX, chart_y + chart_h + 62, "자료: 행정안전부 2026년 12월 17일 발표 — 순간 최대 예상 인파, 단위 만 명. 연습 데이터가 아니에요.", 19.5, "serif", False, GREY, 1323.5, 1.4)

ix = COLX[3]
howto = ["① 확정된 숫자와 안내된 숫자를 나눠 봐요", "② 시행 날짜를 먼저 봐요", "③ 예상과 실제는 다를 수 있어요"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in howto) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "숫자 읽는 법", 24, "sans", True, OLIVE)
yy3 += 52
for t in howto:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
dy3 = sy3 + sh + 26
dlist = ["연말정산 지출 마감 — 12월 31일", "최저임금 10,700원 — 1월 1일", "간소화 서비스 개통 — 1월 15일", "설날 — 2월 7일"]
sh2 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in dlist) + 32
p.rect(ix, dy3, CW, sh2, fill="#f0eee5")
yy3 = dy3 + 16
p.text(ix + 22, yy3 + 26, "숫자의 날짜", 24, "sans", True, OLIVE)
yy3 += 52
for t in dlist:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", dy3 + sh2)

ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Ejercicios, página 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Niveles mezclados; busca el número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　차트 읽기", 25)
e.glossline("6면의 차트를 보고 맞는 답을 고르세요.")
e.ex("B2", "Opción múltiple", "B", "Gangneung: 210.000 previstos por el Ministerio",
     "강릉 해맞이 예상 인파는 몇 명이에요? A. 11만 5천 명 · B. 21만 명 · C. 3만 명", size=20, gap=7)
e.ex("B2", "Opción múltiple", "A", "Myeongdong: 115.000 previstos por el Ministerio",
     "명동 예상 인파는 몇 명이에요? A. 11만 5천 명 · B. 10만 5천 명 · C. 21만 명", size=20, gap=7)
e.ex("B2", "Opción múltiple", "C", "Bosingak: 30.000 previstos por el Ministerio",
     "보신각 예상 인파는 몇 명이에요? A. 21만 명 · B. 10만 5천 명 · C. 3만 명", size=20, gap=7)
e.ex("B2", "Opción múltiple", "A", "Gangneung supera a Myeongdong en 95.000 previstos",
     "강릉은 명동보다 몇 명 많아요? A. 9만 5천 명 · B. 10만 5천 명 · C. 21만 명", size=20, gap=7)
e.ex("B2", "Opción múltiple", "C", "Tres lugares: 430.000 previstos en total",
     "강릉과 명동, 홍대 예상 합계는 몇 명이에요? A. 33만 명 · B. 40만 명 · C. 43만 명", size=20, gap=7)
e.head("B　이해", 25)
e.glossline("6면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B2", "Opción múltiple", "B", "Salario mínimo: 10.700 wones por hora",
     "최저임금은 시간급 얼마예요? A. 10,320원 · B. 10,700원 · C. 11,000원", size=20, gap=7)
e.ex("B2", "Opción múltiple", "A", "Pensión nacional: cotización del 10 %",
     "국민연금 보험료율은 몇 %예요? A. 10% · B. 9.5% · C. 5%", size=20, gap=7)
e.ex("B2", "Opción múltiple", "A", "Semana 50: 48,6 sospechosos por 1.000 pacientes ambulatorios",
     "50주 의사환자 분율은 1,000명당 몇 명이에요? A. 48.6명 · B. 54.1명 · C. 20.1명", size=20, gap=7)
e.ex("B2", "Opción múltiple", "B", "65+: sube a 20,1 por 1.000 pacientes ambulatorios",
     "65세 이상 의사환자는 몇 명으로 늘었어요? A. 19.3명 · B. 20.1명 · C. 48.6명", size=20, gap=7)
e.ex("B2", "Opción múltiple", "A", "Gastos de la liquidación: hasta el 31 de diciembre",
     "연말정산 지출 마감은 언제예요? A. 12월 31일 · B. 1월 15일 · C. 1월 19일", size=20, gap=7)
e.head("C　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B2", "Completar", "10,700", "Salario mínimo: 10.700 wones por hora",
     "최저임금은 시간급 ___원이에요.", instr="Completar", size=20, gap=7)
e.ex("B2", "Completar", "380", "El salario mínimo sube 380 wones",
     "최저임금은 ___원 올랐어요.", instr="Completar", size=20, gap=7)
e.ex("B2", "Completar", "48.6", "Semana 50: 48,6 sospechosos por 1.000 pacientes ambulatorios",
     "50주 의사환자 분율은 1,000명당 ___명이에요.", instr="Completar", size=20, gap=7)
e.ex("B2", "Completar", "17", "17 lugares con gestión especial",
     "인파 중점관리 대상은 전국 ___곳이에요.", instr="Completar", size=20, gap=7)
e.head("D　맞다 틀리다", 25)
e.glossline("문장이 맞으면 맞다, 틀리면 틀리다를 고르세요.")
e.ex("B2", "Verdadero o falso", "틀리다", "El trabajador paga el 5 %, no el 10 %",
     "직장인 본인 국민연금 부담은 10%예요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Verdadero o falso", "맞다", "Semana 50: 1.580 ingresados",
     "50주 병원급 입원환자는 1,580명이에요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Verdadero o falso", "맞다", "La multitud prevista y la real pueden diferir",
     "예상 인파와 실제 인파는 다를 수 있어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Verdadero o falso", "틀리다", "Bajan en total; suben los mayores de 65",
     "50주 의사환자는 모든 나이에서 늘었어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-gipi.svg")
print("P6 saved, exercises so far:", len(REG))
