# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-de/svg"
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 청년 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("청년　Jugend", "Lucerna", "레벨 B1　정시 원서와 새 기술 발표　Uni-Bewerbung und neue Technik")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("정시 원서는 월요일부터, 새 기술은 화요일부터", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("대학 정시 원서접수가 1월 4일 월요일부터 7일 목요일까지 열려요. 대학마다 이 가운데 3일 이상을 골라 받아요. 가군, 나군, 다군에서 각각 한 곳씩, 모두 세 곳까지 낼 수 있어요. 수시에 합격한 사람은 정시에 낼 수 없어요. 합격자 발표는 2월 5일까지예요. 마감 시각은 대학마다 달라요. 입학처 공지를 확인하세요.")
f.head("삼성전자 발표, 화요일 낮 12시", 25)
f.para("삼성전자 '더 퍼스트 룩 2027' 발표가 한국 시간 1월 5일 화요일 낮 12시에 열려요. 장소는 미국 라스베이거스 윈 호텔이에요. 텔레비전과 가전, 모바일의 새 제품과 기술을 소개해요. 생중계로 볼 수 있어요. 발표 내용은 그날 전해요 [TO-FILL 2027-01-05].")
f.gloss("발표 Präsentation · 가전 Haushaltsgeräte · 소개하다 vorstellen · 생중계 Livestream.")
f.head("LG전자 발표, 수요일 새벽 1시", 25)
f.para("LG전자 'LG 월드 프리미어'는 한국 시간 1월 6일 수요일 새벽 1시에 열려요. 주제는 피지컬 AI예요. 휴머노이드 로봇 클로이드가 두 발로 걷는 모습을 처음 선보인다고 예고했어요. 새벽이라 다시보기가 현실적이에요. 발표 내용은 그날 전해요 [TO-FILL 2027-01-06].")
f.gloss("주제 Thema · 로봇 Roboter · 예고 Ankündigung · 다시보기 Aufzeichnung.")
f.head("CES 2027, 현지 1월 6일부터 9일까지", 25)
f.para("CES 2027은 미국 라스베이거스에서 현지 시간 1월 6일부터 9일까지 열려요. 한국 시간으로는 1월 7일 새벽부터 볼 수 있어요. 한국 기업도 많이 참가해요. 새 텔레비전과 AI 가전이 화제예요. 전시 제품은 현장에서 확인해요.")
f.gloss("전시 Ausstellung · 참가 teilnehmen · 화제 Gesprächsthema · 현장 vor Ort.")
f.head("새해 계획, 둘째 주예요", 25)
f.para("새해 계획은 둘째 주가 고비예요. 하루에 한국어로 두 문장 쓰기처럼 작은 계획을 지키세요. 다이어리에 매일 짧게 기록하세요. 정시 원서를 낸 학생도, 발표를 본 청년도 기록이 돼요. 계획은 작게, 기록은 매일이에요.")
f.gloss("계획 Plan · 고비 kritische Phase · 기록 Notizen · 매일 täglich.")
f.para("청년의 한 주는 원서와 발표로 시작해요. 월요일 원서접수에서 주말 골든디스크까지요.")
f.box("청년 숫자　Zahlen", [
    ("3 — 정시 원서, 가·나·다군 세 곳까지", "serif", False, INK, 20.5, 1.4),
    ("12:00 — 1월 5일 삼성전자 발표 (한국 시간)", "serif", False, INK, 20.5, 1.4),
    ("01:00 — 1월 6일 LG전자 발표 (한국 시간)", "serif", False, INK, 20.5, 1.4),
    ("22 — 골든디스크 출연 팀 (1월 9일·10일)", "serif", False, INK, 20.5, 1.4, 338),
])
f.head("골든디스크, 투표는 끝났어요", 25)
f.para("골든디스크 인기상 투표는 1월 3일 밤에 마감됐어요. 시상식은 1월 9일과 10일 저녁 8시에 하노이에서 열려요. 수상 결과는 그 밤 발표돼요. 이번 주에는 일정까지만 전해요. 결과는 다음 신문에서 전해요.")
f.gloss("투표 Abstimmung · 마감 Schluss · 발표 Bekanntgabe.")
f.head("기록이 쌓이는 법", 25)
f.para("기록은 짧아야 오래 가요. 하루 세 줄이면 충분해요. 오늘 낸 원서, 오늘 본 발표, 내일 하고 싶은 일을 쓰세요. 방식보다 계속이 중요해요. 1월 첫 장이 12월 마지막 장까지 이어지게 하세요.")
f.end_report()

ix = COLX[3]
facts = ["1월 4일 — 정시 원서접수 시작",
         "1월 5일 낮 12시 — 삼성전자 발표",
         "1월 6일 새벽 1시 — LG전자 발표",
         "1월 7일 — 정시 원서접수 마지막 날"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "청년 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 새해 계획 둘째 주, 무엇을 지키고 있어요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Und du? Zweite Woche der Neujahrspläne — was hast du durchgehalten? Schick uns zwei Sätze auf Koreanisch.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(ix + 22, yy3 + 20, "Und du? Zweite Woche der Neujahrspläne — was hast du durchgehalten? Schick uns zwei Sätze auf Koreanisch.", 20, "sans", False, GREY, CW - 44, 1.42) + 10
by3 = ey3 + eh + 26
btxt = "다음 주에는 연말정산 간소화 서비스가 열려요. 1월 15일 금요일이에요."
bh = 62 + len(wrap(btxt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Nächste Woche startet der vereinfachte Steuerjahresausgleich-Dienst, am Freitag, 15. Januar.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(ix + 22, yy3 + 26, "다음 주 미리보기", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, btxt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Nächste Woche startet der vereinfachte Steuerjahresausgleich-Dienst, am Freitag, 15. Januar.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", by3 + bh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Übungen zu Seite 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Stufen gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　이해", 25)
e.glossline("5면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B1", "Multiple Choice", "A", "Uni-Bewerbung 4.–7. Jan.",
     "정시 원서접수는 언제예요? A. 1월 4일부터 7일까지 · B. 1월 9일부터 10일까지 · C. 2월 5일부터", size=20, gap=7)
e.ex("B1", "Multiple Choice", "A", "Samsung-Präsentation 5. Jan., 12 Uhr",
     "삼성전자 발표는 한국 시간 언제예요? A. 1월 5일 낮 12시 · B. 1월 6일 새벽 1시 · C. 1월 7일 아침", size=20, gap=7)
e.ex("B1", "Multiple Choice", "B", "LG-Präsentation 6. Jan., 1 Uhr",
     "LG전자 발표는 한국 시간 언제예요? A. 1월 5일 낮 12시 · B. 1월 6일 새벽 1시 · C. 1월 9일 저녁 8시", size=20, gap=7)
e.ex("B1", "Multiple Choice", "B", "Bewerbung an höchstens drei Unis",
     "정시 원서는 몇 곳까지 낼 수 있어요? A. 한 곳 · B. 세 곳 · C. 열 곳", size=20, gap=7)
e.ex("B1", "Multiple Choice", "B", "Roboter CLOiD geht erstmals auf zwei Beinen",
     "클로이드는 무엇이에요? A. 텔레비전 · B. 휴머노이드 로봇 · C. 자동차", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "Sätze vervollständigen", "4", "Bewerbung beginnt 4. Jan.",
     "정시 원서접수는 1월 ___일 월요일에 시작해요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "7", "Bewerbung endet 7. Jan.",
     "정시 원서접수는 1월 ___일 목요일까지예요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "12", "Samsung um 12 Uhr",
     "삼성전자 발표는 낮 ___시에 열려요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "1", "LG um 1 Uhr nachts",
     "LG전자 발표는 새벽 ___시에 열려요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "계획", "Neujahrspläne, zweite Woche",
     "새해 ___은 둘째 주가 고비예요.", instr="Lücken füllen", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("5면의 숫자로 답하세요.")
e.ex("B1", "Sätze vervollständigen", "5", "Ergebnisbekanntgabe bis 5. Feb.",
     "합격자 발표는 2월 ___일까지예요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "3", "drei Universitäten",
     "원서는 가·나·다군 ___곳까지 낼 수 있어요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "9", "CES vor Ort bis 9. Jan.",
     "CES는 현지 시간 1월 ___일까지 열려요.", instr="Lücken füllen", size=20, gap=7, bw=354)
e.ex("B1", "Sätze vervollständigen", "15", "Vereinfachter Steuerjahresausgleich ab 15. Jan.",
     "간소화 서비스는 1월 ___일에 열려요.", instr="Lücken füllen", size=20, gap=7, bw=354)
e.head("D　문장 만들기", 25)
e.glossline("말을 바른 순서로 놓아 문장을 만드세요.")
e.ex("B1", "Sätze bilden", "계획은 작게, 기록은 매일이에요.", "Wortstellung: Subjekt + Adverb",
     "계획은 작게 / 기록은 / 매일이에요 → ___", instr="Sätze bilden", size=20, gap=7)
e.ex("B1", "Sätze bilden", "기록 방식은 사람마다 달라요.", "Wortstellung: Subjekt + je nach Person + Verb",
     "기록 방식은 / 사람마다 / 달라요 → ___", instr="Sätze bilden", size=20, gap=7)
e.ex("B1", "Sätze bilden", "발표는 라스베이거스에서 열려요.", "Wortstellung: Subjekt + Ort + Verb",
     "발표는 / 라스베이거스에서 / 열려요 → ___", instr="Sätze bilden", size=20, gap=7)
e.ex("B1", "Sätze bilden", "원서접수는 월요일부터 목요일까지예요.", "Zeitraum: -부터 -까지",
     "원서접수는 / 월요일부터 / 목요일까지예요 → ___", instr="Sätze bilden", size=20, gap=7)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-cheongnyeon.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 깊이 읽기 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("깊이 읽기　Vertiefung", "Lucerna", "레벨 B2　1월의 돈 일정과 숫자　Geldtermine und Zahlen im Januar")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("1월의 돈 일정 — 미리 내면 얼마를 아껴요?", 37)
f.byline("Lucerna 편집부　읽기 레벨: B2")
f.para("자동차세 연납은 1년 치 자동차세를 1월에 한 번에 미리 내는 제도예요. 2027년 신청 기간은 1월 16일 토요일부터 2월 1일 월요일까지예요. 1월 31일이 일요일이라 마감일이 하루 늦어져요. 공제율은 연 5%예요. 다만 2월부터 12월까지 334일분에만 적용돼요. 그래서 실제 할인은 연세액의 약 4.58%예요.")
f.para("예를 들어 1,999cc 중형차의 연세액은 지방교육세를 더해 519,740원이에요. 1월에 미리 내면 495,950원이에요. 약 23,790원을 아껴요. 서울 차량은 이택스, 그 밖의 지역은 위택스에서 신청해요. 자동이체는 되지 않으니 기한 안에 직접 내야 해요. 지자체 공지로 다시 확인하세요.")
f.gloss("연납 Vorauszahlung · 공제 Abzug · 연세액 Jahressteuer · 기한 Frist.")
f.head("연말정산, 1월 15일에 열려요", 25)
f.para("연말정산 간소화 서비스는 1월 15일 금요일에 열릴 예정이에요. 지난해 지출과 기부, 연금저축 자료를 한곳에서 봐요. 일괄제공 동의는 1월 19일까지로 안내됐어요. 환급은 2월 급여에 반영돼요. 국세청 발표 기준이에요. 자료가 빠졌으면 직접 챙기세요.")
f.gloss("연말정산 Steuerjahresausgleich · 기부 Spende · 환급 Rückzahlung · 급여 Gehalt.")
f.head("설 기차표, 발표를 기다려요", 25)
f.para("설 연휴 기차표는 2월 5일부터 9일까지 달리는 기차가 대상이에요. 코레일은 1월 중에 따로 판다고 안내했어요. 정확한 예매 날짜와 시각은 아직 발표 전이에요 [TO-FILL 2027-01-10]. 지난 설에는 1월 중순에 예매했어요. 올해 날짜는 코레일 공지로 확인하세요. 예상 날짜를 사실처럼 쓰지 않아요.")
f.gloss("대상 betroffen · 예매 Vorverkauf · 예상 Erwartung · 사실 Tatsache.")
f.head("얼음축제의 값", 25)
f.para("화천 얼음낚시는 일반 25,000원이에요. 그중 15,000원은 상품권으로 돌려받아요. 홍천 인삼송어 낚시는 20,000원이에요. 청양 칠갑산 얼음분수축제 입장은 12,000원으로 안내됐어요. 값은 바뀔 수 있어요. 가기 전에 공식 안내로 확인하세요. 예상과 실제는 다를 수 있어요.")
f.gloss("상품권 Gutschein · 입장 Eintritt · 실제 tatsächlich.")
f.box("1월의 숫자　Zahlen im Januar", [
    ("4.58% — 자동차세 연납 실제 할인", "serif", False, INK, 20, 1.35),
    ("23,790 — 중형차 연납 절감액 (원, 예시)", "serif", False, INK, 20, 1.35),
    ("1월 15일 — 연말정산 간소화 서비스 개통", "serif", False, INK, 20, 1.35),
    ("25,000 — 화천 얼음낚시 값 (원)", "serif", False, INK, 20, 1.35),
])
f.end_report()

# ---- chart (cols 0-2): car-tax prepay discount by month ----
ty = 1210
p.text(MX, ty + 26, "자동차세 연납 할인율　Rabatt bei Vorauszahlung (시기별 계산 기준)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ty + 40, OLIVE, 2)
data = [("1월 연납", 4.58), ("3월 연납", 3.77), ("6월 연납", 2.50), ("9월 연납", 1.25)]
chart_x, chart_y, chart_w, chart_h = MX, ty + 70, 1323.5, 190
maxv = 5
bw2 = 170
gap2 = (chart_w - len(data) * bw2) / (len(data) + 1)
for i, (lab, v) in enumerate(data):
    x0 = chart_x + gap2 + i * (bw2 + gap2)
    h = chart_h * v / maxv
    p.rect(x0, chart_y + chart_h - h, bw2, h, fill=CLOTH if i == 0 else OLIVE)
    p.text(x0 + bw2 / 2, chart_y + chart_h - h - 12, f"{v:g}%", 21, "sans", True, OLIVE, anchor="middle")
    p.text(x0 + bw2 / 2, chart_y + chart_h + 30, lab, 20, "sans", False, INK, anchor="middle")
p.hline(chart_x, chart_x + chart_w, chart_y + chart_h, LINE, 1.2)
p.para(MX, chart_y + chart_h + 62, "자료: 지방세법 시행령 공제율 연 5%에 남은 기간을 적용한 계산값 — 연세액 대비 할인율이에요.", 19.5, "serif", False, GREY, 1323.5, 1.4)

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
dlist = ["연말정산 간소화 개통 — 1월 15일", "자동차세 연납 시작 — 1월 16일", "자동차세 연납 마감 — 2월 1일", "설날 — 2월 7일"]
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
p.text(MX, ey + 28, "연습　Übungen zu Seite 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Stufen gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　차트 읽기", 25)
e.glossline("6면의 차트를 보고 맞는 답을 고르세요.")
e.ex("B2", "Multiple Choice", "B", "Vorauszahlung Jan.: ca. 4,58 % Rabatt",
     "1월 연납 할인율은 약 몇 %예요? A. 5% · B. 4.58% · C. 3.77%", size=20, gap=7)
e.ex("B2", "Multiple Choice", "A", "Vorauszahlung März: 3,77 %",
     "3월 연납 할인율은 몇 %예요? A. 3.77% · B. 2.50% · C. 1.25%", size=20, gap=7)
e.ex("B2", "Multiple Choice", "C", "Vorauszahlung Sept.: 1,25 %",
     "9월 연납 할인율은 몇 %예요? A. 4.58% · B. 2.50% · C. 1.25%", size=20, gap=7)
e.ex("B2", "Multiple Choice", "A", "Jan. liegt 0,81 Punkte über März",
     "1월 연납은 3월 연납보다 몇 %포인트 높아요? A. 0.81 · B. 1.25 · C. 4.58", size=20, gap=7)
e.ex("B2", "Multiple Choice", "C", "Höchster Rabatt: Vorauszahlung im Jan.",
     "할인율이 가장 높은 것은 무엇이에요? A. 9월 연납 · B. 6월 연납 · C. 1월 연납", size=20, gap=7)
e.head("B　이해", 25)
e.glossline("6면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B2", "Multiple Choice", "B", "Vorauszahlung 16. Jan.–1. Feb.",
     "자동차세 연납 기간은 언제예요? A. 1월 4일부터 7일까지 · B. 1월 16일부터 2월 1일까지 · C. 2월 6일부터 9일까지", size=20, gap=7)
e.ex("B2", "Multiple Choice", "A", "Mittelklasse spart ca. 23.790 Won",
     "중형차 연납 절감액은 약 얼마예요? A. 23,790원 · B. 25,000원 · C. 519,740원", size=20, gap=7)
e.ex("B2", "Multiple Choice", "A", "Vereinfachter Steuerjahresausgleich ab 15. Jan.",
     "간소화 서비스는 언제 열려요? A. 1월 15일 · B. 1월 16일 · C. 2월 1일", size=20, gap=7)
e.ex("B2", "Multiple Choice", "B", "Seollal-Zugticket: Termin offen",
     "설 기차표 예매 날짜는 어때요? A. 확정됐어요 · B. 아직 발표 전이에요 · C. 끝났어요", size=20, gap=7)
e.ex("B2", "Multiple Choice", "A", "Eisfischen Hwacheon 25.000 Won",
     "화천 얼음낚시는 얼마예요? A. 25,000원 · B. 20,000원 · C. 12,000원", size=20, gap=7)
e.head("C　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B2", "Sätze vervollständigen", "4.58", "Tatsächlicher Rabatt ca. 4,58 %",
     "연납 실제 할인은 약 ___%예요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B2", "Sätze vervollständigen", "23,790", "spart ca. 23.790 Won",
     "중형차는 약 ___원을 아껴요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B2", "Sätze vervollständigen", "15", "Vereinfachter Steuerjahresausgleich 15. Jan.",
     "간소화 서비스는 1월 ___일에 열려요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B2", "Sätze vervollständigen", "16", "Vorauszahlung ab 16. Jan.",
     "자동차세 연납은 1월 ___일부터예요.", instr="Lücken füllen", size=20, gap=7)
e.head("D　맞다 틀리다", 25)
e.glossline("문장이 맞으면 맞다, 틀리면 틀리다를 고르세요.")
e.ex("B2", "Richtig oder falsch", "틀리다", "Satz 5 % pro Jahr, tatsächlich ca. 4,58 %",
     "1월 연납 할인은 연세액의 5%예요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Richtig oder falsch", "맞다", "Kein Lastschrifteinzug bei Vorauszahlung",
     "연납은 자동이체가 되지 않아요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Richtig oder falsch", "맞다", "Erwartung und Wirklichkeit können abweichen",
     "예상과 실제는 다를 수 있어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Richtig oder falsch", "틀리다", "Seollal-Zugticket: Termin noch offen",
     "설 기차표 예매 날짜는 확정됐어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-gipi.svg")
print("P6 saved, exercises so far:", len(REG))
