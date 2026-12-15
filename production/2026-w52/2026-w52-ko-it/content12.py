# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-it/svg"
os.makedirs(OUT, exist_ok=True)

# ================= P1 · 표지 (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 9　제9호", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "매주 한국어로　Ogni settimana　한국 사람이 읽는 한국어를 읽어요", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026년 12월 21일(월) ~ 12월 27일(일)", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "한국어판　VOL.9　크리스마스　가요대전　동지", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "한국어를 배우는 사람을 위한 주간 신문 — 진짜 한국을, 한국어로", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "크리스마스이브와 당일, 가요대전 이틀 밤", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "44팀이 일산 킨텍스에 올라요. 금요일부터 사흘 연휴가 시작돼요.", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "12월 24~25일", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "목요일 · 금요일　이틀 밤", 18, "sans", False, GOOSE, anchor="end")

hy = 580
p.text(MX, hy + 26, "톱 뉴스　In primo piano", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "크리스마스가 금요일에 왔다 — 가요대전도 처음으로 이틀 밤을 연다", 56, "serif", True, INK, 1323.5, 1.06)
p.text(MX, hy + 24, "성탄절 금요일부터 일요일까지 사흘 연휴 — 무대는 이브부터 열려요", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 26, "Lucerna 편집부　읽기 레벨: A2", 17, "sans", False, GREY)
hy += 40
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.lead_para("올해 크리스마스는 금요일이에요. 12월 25일 성탄절은 법정 공휴일이에요. 토요일과 일요일까지 사흘 연휴예요. 크리스마스이브인 12월 24일 목요일은 평일이에요. 그래도 그날 밤부터 큰 무대가 열려요. SBS 가요대전이 처음으로 이틀 동안 열려요.", 24)
f.para("가요대전은 올해 30주년이에요. 12월 24일과 25일, 일산 킨텍스에서 열려요. 이틀 합쳐 44팀이 무대에 올라요. 24일 진행은 연준, 안유진, 성찬이에요. 25일 진행은 지수, 운학, 신유예요. 여섯 사람 모두 음악 방송 진행을 맡았던 가수예요.", 24)
f.para("세대가 한 무대에 모여요. 24일에는 보아와 유노윤호, 나연, 아이브가 나와요. 25일에는 샤이니와 티아라, 스트레이 키즈, 베이비몬스터가 나와요. 선배 가수부터 새 팀까지, 크리스마스 두 밤이 한국 가요의 지도예요. 자세한 이야기는 3면과 5면에 있어요.", 24)
f.para("동지도 이번 주에 있어요. 12월 22일 화요일 오전 5시 50분이 동지예요. 밤이 가장 긴 날이에요. 올해는 팥죽을 먹는 해예요. 광화문 마켓과 청계천 빛초롱도 밤마다 열려요. 자세한 이야기는 2면에 있어요.", 24)
f.para("독감 소식은 조심해서 읽어야 해요. 49주 독감 입원환자는 1,738명이에요. 7년 만에 가장 많아요. 의사환자 분율은 외래환자 1,000명당 54.1명이에요. 자세한 숫자는 6면에 있어요.", 24)
f.para("주말 밤도 비어 있지 않아요. 12월 26일 토요일 밤 9시 20분에는 KBS 연예대상이 생방송돼요. 일요일은 사흘 연휴의 마지막 날이에요. 집에서 드라마를 몰아보는 사람도, 마켓과 빛초롱을 보러 나가는 사람도 많아요. 이번 주는 무대와 불빛, 그리고 팥죽의 주예요.", 24)
f.gloss("연휴 giorni di riposo consecutivi · 공휴일 giorno festivo ufficiale · 이브 vigilia · 무대 palco.")
f.box("숫자로 보는 이번 주　In cifre", [
    ("44 — 가요대전 이틀 출연 팀", "serif", False, INK, 20, 1.35),
    ("30 — 가요대전 30주년", "serif", False, INK, 20, 1.35),
    ("3 — 금요일부터 일요일까지 사흘 연휴", "serif", False, INK, 20, 1.35),
    ("1,738 — 49주 독감 입원환자", "serif", False, INK, 20, 1.35),
    ("22 — 동지가 드는 12월 22일", "serif", False, INK, 20, 1.35),
])
f.head("지금 바로 연습　Prova subito", 25)
f.ex("A2", "Completa la frase", "25", "Natale è venerdì 25 dicembre",
     "크리스마스는 12월 ___일 금요일이에요.", size=19, gap=5)
f.ex("A2", "Completa la frase", "44", "44 gruppi in due giorni al Gayo Daejeon",
     "가요대전에는 이틀 합쳐 ___팀이 나와요.", size=19, gap=5)
f.ex("A2", "Completa la frase", "24", "Prima serata del Gayo Daejeon: 24 dicembre",
     "가요대전 첫날은 12월 ___일 목요일이에요.", size=19, gap=5)
f.ex("A2", "Completa la frase", "22", "Solstizio d'inverno: 22 dicembre",
     "동지는 12월 ___일 화요일이에요.", size=19, gap=5)
f.ex("A2", "Completa la frase", "1,738", "Settimana 49: 1.738 ricoverati per influenza",
     "49주 독감 입원환자는 ___명이에요.", size=19, gap=5)
f.ex("A2", "Completa la frase", "30", "Quest'anno il Gayo Daejeon compie 30 anni",
     "가요대전은 올해 ___주년이에요.", size=19, gap=5)
f.end_report()

gx, gw = COLX[3], CW
gy = 580
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "이번 주 달력", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "12월 21일 ~ 12월 27일의 약속", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "날짜가 정해진 일만 모았어요", 19, "sans", False, GREY)
topics = [
    "12월 22일(화) — 동지, 팥죽 먹는 날",
    "12월 24일(목) — 가요대전 첫날, 한강 크리스마스 마켓 시작",
    "12월 25일(금) — 성탄절, 가요대전 둘째 날",
    "12월 26일(토) — KBS 연예대상 밤 9시 20분",
    "12월 27일(일) — 사흘 연휴 마지막 날",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
yy_n = p.para(gx + 22, byy + 12, "독감 숫자는 6면에서 전해요.", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, yy_n + 26, "자료: SBS · 질병관리청 · 서울시", 18.5, "sans", False, GREY)
p.text(gx + 22, yy_n + 54, "KBS · 한국천문연구원", 19, "sans", False, GREY)
print("P1 calendar sources end", yy_n + 54)

sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "이번 호의 내용　In questo numero", 24, "sans", True, OLIVE)
som = [
    ("2면", "동지와 크리스마스 시장", "A2"),
    ("3면", "연말 시상식 지도", "A2→B1"),
    ("4면", "겨울 스포츠와 광주 잔류", "B1"),
    ("5면", "몰아보기와 시즌송", "B1"),
    ("6면", "독감, 7년 만의 최다", "B2"),
    ("7면", "날짜와 기간의 말", "A2→B2"),
    ("8면", "시험과 답", "Tutti"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

my = 1636
p.text(gx, my + 24, "이번 주의 말　Parola della settimana", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "「연휴」 — 쉬는 날이 이어지는 기간이에요. 예: '금요일부터 사흘 연휴예요.'", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "연휴 = giorni di riposo consecutivi.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "christmas.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "여의도순복음교회 앞의 크리스마스 트리와 불빛. 2016년 12월에 찍은 사진이에요.",
        "사진: Striker9498 — CC0 (Wikimedia Commons) · 자료 사진")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-weekend")
f2.head("이번 주에 확인할 일", 25)
f2.para("가요대전 두 밤의 무대가 어떻게 이어지는지 확인해야 해요. 독감 50주 수치도 새로 나와요. 크리스마스 당일 경기 일정은 공식 발표로 확인하세요.", 22.5)
f2.head("이번 주 관심　Temi della settimana", 25)
f2.para("가요대전 이틀 · 사흘 연휴 · 독감 7년 최다 · 동지 팥죽 · 광화문 마켓", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "짧은 소식　In breve", 24, "sans", True, OLIVE)
brefs = [
    ("독감", "입원환자 1,738명, 7년 만의 최다 (6면)"),
    ("동지", "12월 22일, 팥죽 먹는 해 (2면)"),
    ("축구", "광주, 합계 3대 2로 잔류 (4면)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "퀴즈　Quiz lampo", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Leggi la prima pagina e scegli la risposta giusta　Soluzioni a pagina 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Scelta multipla", "B", "Quest'anno Natale cade di venerdì",
      "올해 크리스마스는 무슨 요일이에요? A. 목요일 · B. 금요일 · C. 토요일", size=21)
qf.ex("A2", "Scelta multipla", "C", "44 gruppi in due giorni al Gayo Daejeon",
      "가요대전에는 몇 팀이 나와요? A. 30팀 · B. 25팀 · C. 44팀", size=21)
qf.ex("A2", "Scelta multipla", "A", "Solstizio d'inverno: martedì 22 dicembre",
      "동지는 언제예요? A. 12월 22일 · B. 12월 24일 · C. 12월 25일", size=21)
qf.ex("A2", "Scelta multipla", "B", "Settimana 49: 1.738 ricoverati per influenza",
      "49주 독감 입원환자는 몇 명이에요? A. 708명 · B. 1,738명 · C. 54.1명", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pyoji.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · 생활 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("생활　Vita quotidiana", "Lucerna", "레벨 A2　동지와 크리스마스 시장　Dongji e mercatini di Natale")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("동지 팥죽부터 광화문 마켓까지", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2")
f.head("12월 22일, 동지예요", 25)
f.para("12월 22일 화요일 오전 5시 50분이 동지예요. 밤이 가장 길고 낮이 가장 짧은 날이에요. 올해 동지는 음력 11월 14일에 드는 중동지예요. 그래서 올해는 팥죽을 먹는 해예요. 팥죽 속 찹쌀 경단을 새알심이라 불러요. 붉은 팥이 나쁜 기운을 막는다는 이야기가 있어요.")
f.gloss("동지 solstizio d'inverno · 팥죽 zuppa di fagioli rossi · 새알심 palline di riso glutinoso.")
f.head("광화문 마켓과 빛초롱", 25)
f.para("광화문 마켓은 12월 11일부터 내년 1월 10일까지 열려요. 일요일부터 목요일까지는 오후 5시 30분부터 밤 10시까지, 금요일과 토요일은 밤 10시 30분까지예요. 청계천 서울빛초롱축제는 12월 11일부터 내년 1월 31일까지 매일 저녁 6시부터 밤 11시까지예요. 뚝섬한강공원 로맨틱 한강 크리스마스 마켓은 12월 24일부터 27일까지 오후 1시부터 밤 9시까지 열려요.")
f.gloss("마켓 mercatino · 빛초롱 lanterna · 매일 ogni giorno.")
f.head("스케이트장은 밤늦게까지", 25)
f.para("서울광장 스케이트장은 12월 18일 금요일에 개장했어요. 1회 1시간에 1,000원이에요. 장비 값도 들어 있어요. 금요일과 토요일은 다음 날 새벽 12시 30분까지 열어요. 크리스마스이브인 12월 24일과 31일은 새벽 1시까지 열어요.")
f.gloss("개장 apertura · 장비 attrezzatura · 새벽 prime ore del mattino.")
f.head("케이크와 기차, 예약이 먼저예요", 25)
f.para("크리스마스 케이크는 예약이 먼저예요. 베이커리마다 사전예약 마감 날이 달라요. 받는 날은 크리스마스이브와 당일에 몰려요. 기차도 마찬가지예요. KTX 승차권은 출발 두 달 전 아침 7시부터 살 수 있어요. 12월 25일 열차 표는 10월 25일에 이미 열렸어요. 표가 없으면 예약대기를 신청하세요. 신청은 출발 이틀 전까지예요. 12월 25일 출발분은 12월 23일이 마감이에요. 겨울방학 시작 날은 학교마다 달라요. 어떤 학교는 크리스마스 무렵에, 어떤 학교는 1월에 시작해요.")
f.gloss("예약 prenotazione · 마감 scadenza · 예약대기 lista d'attesa.")
f.head("연휴 계획은 사람마다 달라요", 25)
f.para("사흘 연휴 계획은 사람마다 달라요. 고향에 가는 사람은 기차표를 먼저 확인해요. 집에 있는 사람은 케이크와 영화를 준비해요. 밖에 나가는 사람은 마켓과 스케이트장 시간을 확인해요. 사람이 많은 곳에서는 마스크를 쓰는 게 좋아요. 독감이 빠르게 퍼지는 주이기 때문이에요. 따뜻한 옷과 장갑도 챙기세요. 밤의 서울은 춥지만 불빛이 많아요.")
f.gloss("고향 città natale · 챙기다 preparare · 장갑 guanti.")
f.box("이번 주 날짜　Date della settimana", [
    ("12월 22일 — 동지, 팥죽 먹는 날", "serif", False, INK, 20, 1.35),
    ("12월 24일 — 크리스마스이브, 평일", "serif", False, INK, 20, 1.35),
    ("12월 25일 — 성탄절, 사흘 연휴 시작", "serif", False, INK, 20, 1.35),
    ("12월 27일 — 사흘 연휴 마지막 날", "serif", False, INK, 20, 1.35),
])
f.box("밤의 시간　Orari serali", [
    ("광화문 마켓 — 오후 5시 30분부터 밤 10시까지", "serif", False, INK, 20, 1.35),
    ("빛초롱축제 — 저녁 6시부터 밤 11시까지", "serif", False, INK, 20, 1.35),
    ("스케이트장 12월 24일 — 새벽 1시까지", "serif", False, INK, 20, 1.35),
])
f.box("독감 예방 수칙　Contro l'influenza", [
    ("손을 자주 씻어요", "serif", False, INK, 20, 1.35),
    ("사람 많은 곳에서는 마스크를 써요", "serif", False, INK, 20, 1.35),
    ("방을 자주 환기해요", "serif", False, INK, 20, 1.35),
])
f.end_report()

ix = COLX[3]
image(p, "flu.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "전자현미경으로 본 인플루엔자 A 바이러스. 1976년에 찍은 사진이에요.",
              "사진: CDC/F. A. Murphy — Public domain (Wikimedia Commons) · 자료 사진")
facts = ["동지: 12월 22일 오전 5시 50분",
         "광화문 마켓: 내년 1월 10일까지",
         "빛초롱축제: 내년 1월 31일까지",
         "스케이트장: 1시간 1,000원"]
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
etvous = "당신은? 크리스마스 연휴에 무엇을 해요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu, che cosa fai nei giorni di riposo consecutivi di Natale? Scrivici due frasi in coreano.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu, che cosa fai nei giorni di riposo consecutivi di Natale? Scrivici due frasi in coreano.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "12월의 날짜　Date di dicembre", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "동지와 크리스마스", 20, "sans", False, GREY, anchor="end")
words = [
    ("12월 22일", "동지예요, 팥죽을 먹어요", "22 dicembre, solstizio d'inverno"),
    ("12월 24일", "크리스마스이브예요, 평일이에요", "24 dicembre, vigilia di Natale"),
    ("12월 25일", "성탄절이에요, 연휴가 시작돼요", "25 dicembre, Natale"),
    ("12월 27일", "사흘 연휴 마지막 날이에요", "27 dicembre, ultimo giorno di riposo"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 228, "문장으로 외워요: 「크리스마스는 금요일이에요.」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Esercizi di pagina 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Soluzioni a pagina 8　Livelli misti: cerca il numero della domanda", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　이해", 25)
e.glossline("2면의 글을 읽고 맞는 답을 고르세요.")
e.ex("A2", "Scelta multipla", "A", "Solstizio d'inverno: 22 dicembre",
     "동지는 언제예요? A. 12월 22일 · B. 12월 25일 · C. 1월 1일", size=19, gap=6)
e.ex("A2", "Scelta multipla", "B", "Quest'anno: zuppa di fagioli rossi per il solstizio",
     "올해 동지에는 무엇을 먹어요? A. 떡국 · B. 팥죽 · C. 케이크", size=19, gap=6)
e.ex("A2", "Scelta multipla", "B", "Mercatino di Gwanghwamun fino al 10 gennaio",
     "광화문 마켓은 언제까지 열려요? A. 12월 25일 · B. 내년 1월 10일 · C. 내년 1월 31일", size=19, gap=6)
e.ex("A2", "Scelta multipla", "A", "Pista di pattinaggio: 1.000 won l'ora",
     "스케이트장은 1시간에 얼마예요? A. 1,000원 · B. 10,000원 · C. 100원", size=19, gap=6)
e.ex("A2", "Scelta multipla", "B", "Lista d'attesa per il 25 dic.: entro il 23 dicembre",
     "12월 25일 출발분 예약대기 마감은 언제예요? A. 12월 25일 · B. 12월 23일 · C. 10월 25일", size=19, gap=6)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("A2", "Completa la frase", "22", "Solstizio d'inverno: 22 dicembre",
     "동지는 12월 ___일 화요일이에요.", instr="Completa", size=19, gap=6)
e.ex("A2", "Completa la frase", "팥죽", "Quest'anno: zuppa di fagioli rossi per il solstizio",
     "올해 동지에는 ___을 먹어요.", instr="Completa", size=19, gap=6)
e.ex("A2", "Completa la frase", "10", "Mercatino di Gwanghwamun fino al 10 gennaio",
     "광화문 마켓은 내년 1월 ___일까지 열려요.", instr="Completa", size=19, gap=6)
e.ex("A2", "Completa la frase", "31", "Festival delle lanterne fino al 31 gennaio",
     "빛초롱축제는 내년 1월 ___일까지 열려요.", instr="Completa", size=19, gap=6)
e.ex("B1", "Completa la frase", "1,000", "Pista di pattinaggio: 1.000 won l'ora, attrezzatura inclusa",
     "스케이트장은 1시간에 ___원이에요.", instr="Completa", size=19, gap=6)
e.head("C　숫자와 날짜", 25)
e.glossline("1면과 2면의 숫자와 날짜로 답하세요.")
e.ex("A2", "Completa la frase", "25", "Natale è il 25 dicembre",
     "성탄절은 12월 ___일이에요.", instr="Completa", size=19, gap=6)
e.ex("A2", "Completa la frase", "24", "La vigilia di Natale è il 24 dicembre",
     "크리스마스이브는 12월 ___일이에요.", instr="Completa", size=19, gap=6)
e.ex("A2", "Completa la frase", "3", "Tre giorni di riposo consecutivi da venerdì",
     "금요일부터 ___일 연휴예요.", instr="Completa", size=19, gap=6)
e.ex("B1", "Completa la frase", "2", "KTX: vendita da due mesi prima della partenza",
     "KTX 표는 출발 ___달 전부터 살 수 있어요.", instr="Completa", size=19, gap=6, bw=354)
e.match_set("A2", "Abbina le parole",
            ["동지", "팥죽", "광화문 마켓", "예약대기"],
            ["출발 이틀 전까지 신청해요",
             "밤이 가장 긴 날이에요",
             "새알심이 들어 있어요",
             "내년 1월 10일까지 열려요"],
            ["b", "c", "d", "a"],
            ["동지 = il giorno con la notte più lunga b", "팥죽 = contiene palline di riso glutinoso c", "광화문 마켓 = aperto fino al 10 gennaio d", "예약대기 = entro due giorni prima della partenza a"],
            instr="Abbina le parole", head="D　짝 맞추기")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-saenghwal.svg")
print("P2 saved, exercises so far:", len(REG))
