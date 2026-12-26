# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-it/svg"
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 청년 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("청년　Giovani", "Lucerna", "레벨 B1　몰아보기와 시즌송　Serie e canzoni di Natale")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("몰아보기와 시즌송 — 청년의 크리스마스", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("크리스마스 연휴에는 집에서 몰아보는 사람이 많아요. 12월 25일 금요일에 넷플릭스 '천천히 강렬하게' 파트 3가 오후 5시에 공개됐어요. 16회부터 22회까지, 이야기의 마지막이에요. 영화 '크로스 2'도 같은 날 공개됐어요. 12월 24일 목요일에는 '에밀리, 파리에 가다' 시즌 6가 공개됐어요. 마지막 시즌이에요.")
f.head("주말 드라마도 이어져요", 25)
f.para("tvN '기프트'는 토요일과 일요일 밤 9시 10분에 방송돼요. 12월 26일에 7회, 27일에 8회가 나와요. 연휴의 마지막 밤까지 이야기가 이어져요. 가족과 함께 보는 집도, 혼자 보는 사람도 많아요.")
f.gloss("몰아보기 guardare tutto d'un fiato · 공개 uscita, pubblicazione · 시즌 stagione.")
f.head("시즌송이 다시 들리는 계절", 25)
f.para("12월에는 크리스마스 노래가 다시 들려요. 츄의 'Christmas Tree'는 12월 8일에 나왔어요. 에이핑크와 휘인, 후이의 'Christmas Recipe'와 악뮤의 'The Guest'는 12월 1일에 나왔어요. 온앤오프의 '화이트'는 12월 2일에 나왔어요. 이번 주의 열기는 새 노래보다 가요대전 무대에 있어요.")
f.gloss("시즌송 canzone di stagione · 열기 entusiasmo · 무대 palco.")
f.head("겨울방학은 학교마다 달라요", 25)
f.para("겨울방학 시작 날은 학교마다 달라요. 전국 공통 날짜가 없어요. 크리스마스 무렵에 시작하는 학교도 있고, 1월에 시작하는 학교도 있어요. 대학도 마찬가지예요. 어떤 대학은 12월 21일부터 겨울방학이에요. 그래서 연휴 계획도 사람마다 달라요.")
f.gloss("겨울방학 vacanze invernali · 공통 comune a tutti · 계획 programma.")
f.head("진행자 여섯 명도 가수예요", 25)
f.para("가요대전 진행자 여섯 명은 모두 음악 방송 진행을 맡았던 가수예요. 24일은 연준, 안유진, 성찬이에요. 안유진은 다섯 해째 가요대전 진행을 맡아요. 25일은 지수, 운학, 신유예요. 지수가 연말 가요 축제 진행을 맡는 것은 처음이에요.")
f.gloss("진행자 presentatore · 맡다 occuparsi di, condurre.")
f.head("몰아보기에도 계획이 필요해요", 25)
f.para("몰아보기는 즐겁지만 계획이 필요해요. '천천히 강렬하게' 파트 3는 16회부터 22회까지 일곱 회예요. 하루에 다 보면 밤이 짧아져요. 가족과 함께 볼 이야기와 혼자 볼 이야기를 나누세요. 시즌송을 들으며 케이크를 먹는 시간도 연휴의 재미예요. 겨울방학이 시작된 학생은 새해 계획을 세우기도 해요. 쉬는 날이 길수록 하루의 리듬을 지키는 게 좋아요.")
f.gloss("계획 programma · 리듬 ritmo · 지키다 mantenere.")
f.para("새해가 가까워지면 운세와 계획 이야기도 늘어요. 하지만 이번 주의 중심은 분명해요. 크리스마스 두 밤의 무대와, 집에서 보는 이야기예요.")
f.box("12월 청년 숫자　Giovani in cifre", [
    ("25 — '천천히 강렬하게' 파트 3 공개일 (12월 25일)", "serif", False, INK, 20.5, 1.4),
    ("24 — '에밀리, 파리에 가다' 시즌 6 공개일", "serif", False, INK, 20.5, 1.4),
    ("44 — SBS 가요대전 출연 팀", "serif", False, INK, 20.5, 1.4),
    ("6 — 가요대전 진행자 여섯 명", "serif", False, INK, 20.5, 1.4, 338),
])
f.end_report()

ix = COLX[3]
facts = ["12월 24일 — '에밀리, 파리에 가다' 시즌 6",
         "12월 25일 — '천천히 강렬하게' 파트 3",
         "12월 26~27일 — tvN '기프트' 7·8회",
         "12월 24~25일 — 가요대전 이틀"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "12월 공개 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 연휴에 몰아보고 싶은 이야기는 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu, quale storia vorresti guardare tutta d'un fiato nei giorni di riposo consecutivi? Scrivici due frasi in coreano.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(ix + 22, yy3 + 20, "E tu, quale storia vorresti guardare tutta d'un fiato nei giorni di riposo consecutivi? Scrivici due frasi in coreano.", 20, "sans", False, GREY, CW - 44, 1.42) + 10
by3 = ey3 + eh + 26
btxt = "다음 주에는 연말 시상식 마지막 밤들이 이어져요. 12월 29일부터 31일까지예요."
bh = 62 + len(wrap(btxt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("La prossima settimana ci sono le ultime serate dei premi di fine anno, dal 29 al 31 dicembre.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(ix + 22, yy3 + 26, "다음 주 미리보기", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, btxt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "La prossima settimana ci sono le ultime serate dei premi di fine anno, dal 29 al 31 dicembre.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", by3 + bh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Esercizi di pagina 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Soluzioni a pagina 8　Livelli misti: cerca il numero della domanda", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　이해", 25)
e.glossline("5면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B1", "Scelta multipla", "A", "«천천히 강렬하게» parte 3 online il 25 dicembre",
     "'천천히 강렬하게' 파트 3는 언제 공개돼요? A. 12월 25일 · B. 12월 24일 · C. 12월 26일", size=20, gap=7)
e.ex("B1", "Scelta multipla", "A", "«에밀리, 파리에 가다» stagione 6, l'ultima",
     "'에밀리, 파리에 가다' 시즌 6는 어떤 시즌이에요? A. 마지막 시즌 · B. 첫 시즌 · C. 특별 시즌", size=20, gap=7)
e.ex("B1", "Scelta multipla", "B", "«기프트» di tvN va in onda sabato e domenica",
     "'기프트'는 언제 방송돼요? A. 월·화 · B. 토·일 · C. 금·토", size=20, gap=7)
e.ex("B1", "Scelta multipla", "B", "Vacanze invernali: date diverse in ogni scuola",
     "겨울방학 시작 날은 어때요? A. 전국 공통이에요 · B. 학교마다 달라요 · C. 12월 25일이에요", size=20, gap=7)
e.ex("B1", "Scelta multipla", "B", "안유진 conduce il Gayo Daejeon per il 5° anno",
     "안유진은 몇 해째 가요대전 진행을 맡아요? A. 첫해 · B. 다섯 해째 · C. 열 해째", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "Completa la frase", "25", "«천천히 강렬하게» parte 3 online il 25 dicembre",
     "'천천히 강렬하게' 파트 3는 12월 ___일에 공개돼요.", instr="Completa", size=20, gap=7)
e.ex("B1", "Completa la frase", "6", "«에밀리, 파리에 가다», stagione 6",
     "'에밀리, 파리에 가다'는 시즌 ___예요.", instr="Completa", size=20, gap=7)
e.ex("B1", "Completa la frase", "8", "«Christmas Tree» uscita l'8 dicembre",
     "츄의 'Christmas Tree'는 12월 ___일에 나왔어요.", instr="Completa", size=20, gap=7)
e.ex("B1", "Completa la frase", "44", "44 gruppi al Gayo Daejeon SBS",
     "SBS 가요대전 출연은 ___팀이에요.", instr="Completa", size=20, gap=7)
e.ex("B1", "Completa la frase", "지수", "Per 지수 è la prima conduzione di un festival musicale di fine anno",
     "연말 가요 축제 진행이 처음인 사람은 ___예요.", instr="Completa", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("5면의 숫자로 답하세요.")
e.ex("B1", "Completa la frase", "24", "«에밀리, 파리에 가다» stagione 6 online il 24 dicembre",
     "'에밀리, 파리에 가다' 시즌 6는 12월 ___일에 공개돼요.", instr="Completa", size=20, gap=7)
e.ex("B1", "Completa la frase", "6", "«기프트» episodio 7 il 26 dicembre",
     "'기프트' 7회는 12월 2___일에 나와요.", instr="Completa", size=20, gap=7)
e.ex("B1", "Completa la frase", "1", "«Christmas Recipe» uscita il 1° dicembre",
     "'Christmas Recipe'는 12월 ___일에 나왔어요.", instr="Completa", size=20, gap=7, bw=354)
e.ex("B1", "Completa la frase", "21", "Alcune università: vacanze dal 21 dicembre",
     "어떤 대학은 12월 ___일부터 겨울방학이에요.", instr="Completa", size=20, gap=7, bw=354)
e.head("D　문장 만들기", 25)
e.glossline("말을 바른 순서로 놓아 문장을 만드세요.")
e.ex("B1", "Costruisci la frase", "연휴에는 집에서 몰아보는 사람이 많아요.", "Tempo + luogo + soggetto",
     "연휴에는 / 집에서 / 몰아보는 사람이 / 많아요 → ___", instr="Costruisci", size=20, gap=7)
e.ex("B1", "Costruisci la frase", "겨울방학은 학교마다 달라요.", "Soggetto + ambito + verbo",
     "겨울방학은 / 학교마다 / 달라요 → ___", instr="Costruisci", size=20, gap=7)
e.ex("B1", "Costruisci la frase", "진행자 여섯 명은 모두 가수예요.", "Soggetto + avverbio + nome",
     "진행자 여섯 명은 / 모두 / 가수예요 → ___", instr="Costruisci", size=20, gap=7)
e.ex("B1", "Costruisci la frase", "SBS 가요대전은 12월 24일에 열려요.", "Soggetto + tempo + verbo",
     "SBS 가요대전은 / 12월 24일에 / 열려요 → ___", instr="Costruisci", size=20, gap=7)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-cheongnyeon.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 깊이 읽기 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("깊이 읽기　Lettura approfondita", "Lucerna", "레벨 B2　독감, 7년 만의 최다　Ricoveri per influenza al massimo dal 2020")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("독감 입원, 7년 만에 가장 많아요", 37)
f.byline("Lucerna 편집부　읽기 레벨: B2")
f.para("질병관리청이 12월 11일에 발표한 49주(11월 29일~12월 5일) 수치예요. 병원급 표본감시 의료기관 223곳의 독감 입원환자는 1,738명이에요. 2020년 1월 2주 1,956명 이후 가장 많아요. 지난 절기 정점 708명의 두 배를 넘어요. 42주 441명에서 49주 1,738명으로 늘었어요.")
f.para("나이로 보면 65세 이상이 1,188명으로 전체의 68.4%예요. 의사환자 분율은 외래환자 1,000명당 54.1명으로 7주 연속 늘었어요. 7~12세는 125.9명, 13~18세는 100.3명으로 학령기에서 높아요. 독감 양성 사망 신고는 86건으로 전주 47건의 약 두 배예요. 사망 전 30일 안에 확진된 사례를 센 숫자예요.")
f.gloss("표본감시 sorveglianza sentinella · 정점 picco · 확진 caso confermato · 신고 segnalazione.")
f.head("백신과 고위험군", 25)
f.para("유행 바이러스는 대부분 A(H1N1)pdm09예요. 백신주와 비슷해요. 국가예방접종 대상은 65세 이상, 임신부, 생후 6개월부터 14세까지예요. 12월 10일 오후 5시 기준 65세 이상 접종률은 77.3%, 어린이는 65.6%예요. 질병관리청은 고위험군이 서둘러 접종하고, 열이 나면 빨리 진료받으라고 당부했어요. 50주(12월 6일~12일) 의사환자 분율은 1,000명당 48.6명으로, 7주 연속 늘던 숫자가 처음 줄었어요. 입원환자도 1,580명으로 줄었어요.")
f.gloss("고위험군 gruppo ad alto rischio · 접종률 copertura vaccinale · 당부 raccomandazione.")
f.head("숫자가 말하지 않는 것", 25)
f.para("숫자는 크지만, 모든 것을 말하지는 않아요. 입원환자 수는 표본감시 223곳의 숫자예요. 전국 모든 병원의 숫자가 아니에요. 사망 신고도 사망 전 30일 안에 확진된 사례를 세요. 독감이 직접 원인인 경우만 세는 숫자가 아니에요. 그래서 숫자를 읽을 때는 기준과 정의를 함께 봐야 해요. 그래도 방향은 분명해요. 입원과 의사환자 모두 빠르게 늘고 있어요.")
f.gloss("정의 definizione · 기준 criterio · 방향 direzione, tendenza.")
f.para("연휴에는 사람이 많이 모여요. 마켓과 공연장, 기차 안에서 마스크를 쓰는 게 좋아요. 아프면 집에서 쉬세요.")
f.box("독감 숫자　Influenza in cifre", [
    ("1,738 — 49주 입원환자 (223곳)", "serif", False, INK, 20, 1.35),
    ("54.1 — 의사환자 분율 (1,000명당)", "serif", False, INK, 20, 1.35),
    ("68.4% — 입원환자 중 65세 이상", "serif", False, INK, 20, 1.35),
    ("86 — 양성 사망 신고 (전주 47건)", "serif", False, INK, 20, 1.35),
])
f.end_report()

# ---- chart (cols 0-2): official KDCA weekly hospitalizations ----
ty = 1210
p.text(MX, ty + 26, "독감 입원환자 추이　Ricoveri per influenza (질병관리청 공식 수치)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ty + 40, OLIVE, 2)
data = [("42주", 441), ("44주", 460), ("46주", 930), ("48주", 1361), ("49주", 1738)]
chart_x, chart_y, chart_w, chart_h = MX, ty + 70, 1323.5, 190
maxv = 1800
bw2 = 150
gap2 = (chart_w - len(data) * bw2) / (len(data) + 1)
for i, (lab, v) in enumerate(data):
    x0 = chart_x + gap2 + i * (bw2 + gap2)
    h = chart_h * v / maxv
    p.rect(x0, chart_y + chart_h - h, bw2, h, fill=CLOTH if i == len(data) - 1 else OLIVE)
    p.text(x0 + bw2 / 2, chart_y + chart_h - h - 12, f"{v:,}", 21, "sans", True, OLIVE, anchor="middle")
    p.text(x0 + bw2 / 2, chart_y + chart_h + 30, lab, 20, "sans", False, INK, anchor="middle")
p.hline(chart_x, chart_x + chart_w, chart_y + chart_h, LINE, 1.2)
p.para(MX, chart_y + chart_h + 62, "자료: 질병관리청 2026년 12월 11일 발표 — 병원급 표본감시 223곳, 단위 명. 연습 데이터가 아니에요.", 19.5, "serif", False, GREY, 1323.5, 1.4)

ix = COLX[3]
howto = ["① 기준 주차를 먼저 봐요", "② 나이별 숫자를 나눠 봐요", "③ 사망 신고의 정의를 확인해요"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in howto) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "독감 숫자 읽는 법", 24, "sans", True, OLIVE)
yy3 += 52
for t in howto:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
dy3 = sy3 + sh + 26
dlist = ["49주 수치 발표 — 12월 11일", "동지 — 12월 22일", "가요대전 — 12월 24~25일", "성탄절 — 12월 25일"]
sh2 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in dlist) + 32
p.rect(ix, dy3, CW, sh2, fill="#f0eee5")
yy3 = dy3 + 16
p.text(ix + 22, yy3 + 26, "이번 주의 날짜", 24, "sans", True, OLIVE)
yy3 += 52
for t in dlist:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", dy3 + sh2)

ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Esercizi di pagina 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Soluzioni a pagina 8　Livelli misti: cerca il numero della domanda", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　차트 읽기", 25)
e.glossline("6면의 차트를 보고 맞는 답을 고르세요.")
e.ex("B2", "Scelta multipla", "B", "Settimana 49: 1.738 ricoverati",
     "49주 입원환자는 몇 명이에요? A. 1,361명 · B. 1,738명 · C. 930명", size=20, gap=7)
e.ex("B2", "Scelta multipla", "A", "Settimana 42: 441 ricoverati",
     "42주 입원환자는 몇 명이에요? A. 441명 · B. 460명 · C. 708명", size=20, gap=7)
e.ex("B2", "Scelta multipla", "C", "Settimana 48: 1.361 ricoverati",
     "48주 입원환자는 몇 명이에요? A. 930명 · B. 1,738명 · C. 1,361명", size=20, gap=7)
e.ex("B2", "Scelta multipla", "A", "Ricoverati in aumento dalla settimana 42 alla 49",
     "42주부터 49주까지 입원환자는 어떻게 됐어요? A. 늘었어요 · B. 줄었어요 · C. 같아요", size=20, gap=7)
e.ex("B2", "Scelta multipla", "C", "Settimana 49: 1.297 ricoverati in più della 42",
     "49주는 42주보다 몇 명 많아요? A. 897명 · B. 1,738명 · C. 1,297명", size=20, gap=7)
e.head("B　이해", 25)
e.glossline("6면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B2", "Scelta multipla", "B", "Over 65: 68,4% dei ricoverati",
     "입원환자 중 65세 이상은 몇 %예요? A. 54.1% · B. 68.4% · C. 77.3%", size=20, gap=7)
e.ex("B2", "Scelta multipla", "A", "Casi sospetti: 54,1 ogni 1.000 pazienti ambulatoriali",
     "의사환자 분율은 1,000명당 몇 명이에요? A. 54.1명 · B. 125.9명 · C. 100.3명", size=20, gap=7)
e.ex("B2", "Scelta multipla", "A", "Casi sospetti più alti a 7-12 anni: 125,9 ogni 1.000 pazienti ambulatoriali",
     "의사환자 분율이 가장 높은 나이는 몇 살이에요? A. 7~12세 · B. 13~18세 · C. 65세 이상", size=20, gap=7)
e.ex("B2", "Scelta multipla", "B", "86 segnalazioni di decessi positivi",
     "양성 사망 신고는 몇 건이에요? A. 47건 · B. 86건 · C. 223건", size=20, gap=7)
e.ex("B2", "Scelta multipla", "A", "Copertura vaccinale over 65: 77,3%",
     "65세 이상 접종률은 몇 %예요? A. 77.3% · B. 65.6% · C. 68.4%", size=20, gap=7)
e.head("C　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B2", "Completa la frase", "1,738", "Settimana 49: 1.738 ricoverati",
     "49주 입원환자는 ___명이에요.", instr="Completa", size=20, gap=7)
e.ex("B2", "Completa la frase", "223", "223 ospedali sentinella",
     "표본감시 의료기관은 ___곳이에요.", instr="Completa", size=20, gap=7)
e.ex("B2", "Completa la frase", "54.1", "Casi sospetti: 54,1 ogni 1.000 pazienti ambulatoriali",
     "의사환자 분율은 1,000명당 ___명이에요.", instr="Completa", size=20, gap=7)
e.ex("B2", "Completa la frase", "7", "Casi sospetti ogni 1.000 pazienti ambulatoriali in aumento da 7 settimane",
     "의사환자 분율은 ___주 연속 늘었어요.", instr="Completa", size=20, gap=7)
e.head("D　맞다 틀리다", 25)
e.glossline("문장이 맞으면 맞다, 틀리면 틀리다를 고르세요.")
e.ex("B2", "Vero o falso", "틀리다", "1.738 (sett. 49) < 1.956 (gen. 2020, sett. 2)",
     "49주 입원환자는 2020년 1월 2주보다 많아요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Vero o falso", "맞다", "Settimana 49: più del doppio del picco scorso, 708",
     "49주 입원환자는 지난 절기 정점의 두 배를 넘어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Vero o falso", "맞다", "Casi confermati entro 30 giorni prima del decesso",
     "사망 신고는 사망 전 30일 안에 확진된 사례를 세요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Vero o falso", "틀리다", "Copertura bambini 65,6%, sotto il 77,3% degli over 65",
     "어린이 접종률은 65세 이상보다 높아요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-gipi.svg")
print("P6 saved, exercises so far:", len(REG))
