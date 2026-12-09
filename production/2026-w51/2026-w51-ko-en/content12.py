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
p.text(MX, 92, "VOL. 8　제8호", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "매주 한국어로　Every week　한국 사람이 읽는 한국어를 읽어요", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026년 12월 14일(월) ~ 12월 20일(일)", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "한국어판　VOL.8　LG 사이버 공격　독감　두번째 시그널", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "한국어를 배우는 사람을 위한 주간 신문 — 진짜 한국을, 한국어로", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "LG에너지솔루션, 사이버 공격에 공장 멈춤", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "15곳 중 7곳이 다시 문을 열었어요. 나머지 8곳도 준비 중이에요.", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "12월 6일", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "일요일　새벽에 공격 확인", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 580
p.text(MX, hy + 26, "톱 뉴스　Top story", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "LG 공장이 멈췄어요", 56, "serif", True, INK, 1323.5, 1.06)
p.text(MX, hy + 24, "사이버 공격 뒤의 일주일 — 15곳 중 7곳이 다시 문을 열었어요", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 26, "Lucerna 편집부　읽기 레벨: A2", 17, "sans", False, GREY)
hy += 40
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.lead_para("12월 6일 일요일 새벽에 LG에너지솔루션이 외부 사이버 공격을 확인했어요. 국내외 모든 공장의 생산을 선제 중단했어요. 15곳 중 7곳이 다시 문을 열었어요. 12월 7일 월요일 오후에 안전 점검을 마친 7곳이 먼저 돌아왔어요. 나머지 8곳도 순서대로 다시 열 준비를 하고 있어요. 생산 중단 소식은 12월 7일 구글과 포털 실시간 트렌드 최상위권에 올랐어요.", 24)
f.para("왜 공장을 멈췄을까요. LG에너지솔루션은 배터리를 만드는 회사예요. 만든 배터리는 테슬라와 GM 같은 세계 자동차 회사로 가요. 공격이 어디까지 들어왔는지 확인하기 전에 먼저 멈추는 것이 안전해요. 그래서 전 세계 공장이 함께 멈췄어요. 테슬라와 GM 같은 고객사에 배터리를 제때 보내지 못하면 자동차 생산에도 차질이 생길 수 있어요.", 24)
f.para("이번 주가 중요해요. 나머지 8곳이 다시 문을 여는지, 피해가 얼마나 되는지 이번 주에 확인돼요. 이번 주(12월 14~20일)는 전면 재가동 여부와 피해 규모, 공급망 여파가 확인되는 주간이에요. LG CNS가 관리하는 클라우드 시스템에서도 침입 의심이 확인됐어요. 자세한 이야기는 6면에 있어요.", 24)
f.para("독감 소식도 있어요. 독감 의사환자 분율은 외래환자 1,000명당 48.2명이에요. 유행 기준의 약 3.7배예요. 7~12세 학령기 의사환자 분율은 110.4명으로 가장 높아요. 입원환자의 65% 이상이 65세 이상이에요. 자세한 이야기는 2면에 있어요.", 24)
f.para("이번 주 볼거리도 많아요. '두번째 시그널' 4·5회가 12월 14일과 15일에 방송돼요. 영화 두 편이 12월 16일에 개봉해요. 오스카 예비후보 발표도 12월 15일에 있어요. '가능한 사랑'이 포함되는지가 관심사예요. 서울광장 스케이트장은 12월 18일에 문을 열어요. 자세한 이야기는 3면에 있어요.", 24)
f.gloss("공격 attack · 생산 production · 재가동 restart · 피해 loss, harm.")
f.box("숫자로 보는 이번 주　Figures", [
    ("15 — 전 세계 생산시설은 모두 15곳이에요", "serif", False, INK, 20, 1.35),
    ("7 — 12월 7일 오후까지 다시 문을 연 곳", "serif", False, INK, 20, 1.35),
    ("48.2 — 독감 의사환자 분율 (1,000명당)", "serif", False, INK, 20, 1.35),
    ("3.7 — 유행 기준의 약 3.7배", "serif", False, INK, 20, 1.35),
    ("16 — 영화 두 편이 개봉하는 12월 16일", "serif", False, INK, 20, 1.35),
])
f.head("지금 바로 연습　Now you try", 25)
f.ex("A2", "Sentence completion", "6", "LG confirmed the cyberattack on December 6.",
     "LG에너지솔루션은 12월 ___일에 사이버 공격을 확인했어요.", size=19, gap=5)
f.ex("A2", "Sentence completion", "15", "There are 15 production sites worldwide.",
     "전 세계 생산시설은 모두 ___곳이에요.", size=19, gap=5)
f.ex("A2", "Sentence completion", "7", "7 sites had resumed by the afternoon of December 7.",
     "12월 7일 오후까지 ___곳이 다시 문을 열었어요.", size=19, gap=5)
f.ex("A2", "Sentence completion", "16", "Two films open on December 16.",
     "영화 두 편은 12월 ___일에 개봉해요.", size=19, gap=5)
f.ex("A2", "Sentence completion", "14", "Episode 4 of “The Second Signal” airs December 14.",
     "'두번째 시그널' 4회는 12월 ___일에 방송돼요.", size=19, gap=5)
f.ex("A2", "Sentence completion", "18", "The Seoul Plaza rink opens December 18.",
     "서울광장 스케이트장은 12월 ___일에 문을 열어요.", size=19, gap=5)
f.end_report()

# ---- calendar box (col 3) ----
gx, gw = COLX[3], CW
gy = 580
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "이번 주 달력", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "12월 14일 ~ 12월 20일의 약속", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "날짜가 정해진 일만 모았어요", 19, "sans", False, GREY)
topics = [
    "12월 14일(월) — '두번째 시그널' 4회 밤 10시",
    "12월 15일(화) — '두번째 시그널' 5회, 오스카 예비후보 발표 (현지시간)",
    "12월 16일(수) — 영화 두 편 동시 개봉",
    "12월 18일(금) — 스케이트장 개장, 연말정산 미리보기 마감",
    "12월 19일(토)~20일(일) — 운현궁 동지 행사·겨울잠자기대회",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
yy_n = p.para(gx + 22, byy + 12, "K리그 대상 시상식 결과는 4면에서 전해요.", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, yy_n + 26, "자료: LG에너지솔루션 · 질병관리청 · tvN", 18.5, "sans", False, GREY)
p.text(gx + 22, yy_n + 54, "서울시 · 한국프로축구연맹", 19, "sans", False, GREY)
print("P1 calendar sources end", yy_n + 54)

# ---- contents (col 3) ----
sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "이번 호의 내용　In this issue", 24, "sans", True, OLIVE)
som = [
    ("2면", "독감과 연말정산", "A2"),
    ("3면", "빛 축제와 영화 두 편", "A2→B1"),
    ("4면", "축구, 10년 만의 우승", "B1"),
    ("5면", "콘서트와 새 노래", "B1"),
    ("6면", "배터리가 멈추면", "B2"),
    ("7면", "조건과 순서의 말", "A2→B2"),
    ("8면", "시험과 답", "All"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

# ---- word of the week (col 3) ----
my = 1636
p.text(gx, my + 24, "이번 주의 말　Word of the week", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "「재가동」 — 생산을 멈췄다가 다시 시작하는 일이에요. 예: '7곳이 재가동했어요.'", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "재가동 = restart.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "battery.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "리튬이온 배터리 셀. LG에너지솔루션은 전기차 배터리를 만드는 회사예요.",
        "사진: Sevenethics — CC0 (Wikimedia Commons) · 자료 사진")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-weekend")
f2.head("이번 주에 확인할 일", 25)
f2.para("나머지 8곳이 다시 문을 여는지 확인해야 해요. 피해 규모도 이번 주에 나와요. 배터리가 멈추면 자동차 공장도 멈출 수 있어요.", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "짧은 소식　News in brief", 24, "sans", True, OLIVE)
brefs = [
    ("독감", "의사환자 분율 48.2명 (2면)"),
    ("축구", "FC서울 10년 만의 우승 (4면)"),
    ("크리스마스", "스케이트장 12월 18일 개장 (3면)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "퀴즈　Lightning quiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Read the front page and choose　Answers on page 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Multiple choice", "A", "LG confirmed the cyberattack on December 6.",
      "LG에너지솔루션은 언제 사이버 공격을 확인했어요? A. 12월 6일 · B. 12월 7일 · C. 12월 1일", size=21)
qf.ex("A2", "Multiple choice", "B", "7 sites had resumed by the afternoon of December 7.",
      "12월 7일 오후까지 몇 곳이 다시 문을 열었어요? A. 15곳 · B. 7곳 · C. 8곳", size=21)
qf.ex("A2", "Multiple choice", "B", "The flu ILI rate is 48.2 per 1,000 outpatients.",
      "독감 의사환자 분율은 1,000명당 몇 명이에요? A. 12.9명 · B. 48.2명 · C. 100.5명", size=21)
qf.ex("A2", "Multiple choice", "C", "Two films open on December 16.",
      "영화 두 편은 언제 개봉해요? A. 12월 14일 · B. 12월 15일 · C. 12월 16일", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pyoji.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · 생활 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("생활　Life", "Lucerna", "레벨 A2　독감과 연말정산　Flu and the year-end tax preview")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("독감이 빠르게 퍼지고 있어요", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2")
f.head("의사환자 분율 48.2명", 25)
f.para("독감이 빠르게 퍼지고 있어요. 질병관리청 표본감시 기준 48주(11월 23~29일) 독감 의사환자 분율은 외래환자 1,000명당 48.2명이에요. 6주 연속 증가했어요. 유행 기준 12.9명의 약 3.7배예요. 학교와 직장, 가정 모두의 일상과 직결돼 있어요.")
f.gloss("퍼지다 spread · 의사환자 ILI patient · 기준 standard.")
f.head("입원 환자도 늘었어요", 25)
f.para("병원급 의료기관 독감 입원환자는 1,356명이에요. 5주 연속 증가했어요. 지난 절기 정점 708명의 2배에 가까워요. 7~12세 학령기 의사환자 분율은 110.4명으로 가장 높아요. 입원환자의 65% 이상이 65세 이상이에요. 유행 바이러스는 A(H1N1)pdm09예요.")
f.gloss("입원 hospitalisation · 정점 peak · 이상 or more.")
f.head("예방접종은 아직 할 수 있어요", 25)
f.para("독감 백신 무료 접종은 2027년 4월 30일까지 이어져요. 생후 6개월부터 14세까지, 임신부, 65세 이상이 대상이에요. 65세 이상 접종률은 75% 안팎으로 지난해 같은 시점보다 낮아요. 손을 자주 씻고, 마스크를 쓰고, 방을 환기하세요.")
f.gloss("백신 vaccine · 접종 vaccination · 환기 ventilation.")
f.head("연말정산 미리보기, 12월 18일에 끝나요", 25)
f.para("연말정산 미리보기 서비스는 12월 18일에 끝나요. 국세청 홈택스에서 쓸 수 있어요. 이용 기간은 10월 28일부터 12월 18일까지예요. 올해 예상 총급여와 카드 사용액을 입력하면 예상 환급액과 추가 납부액을 미리 계산할 수 있어요. 실제 정산은 2027년 1월 간소화 서비스 뒤에 해요. 12월 31일까지의 소득과 지출이 공제 대상이에요. 연금저축과 IRP 납입, 고향사랑기부금도 12월 31일 전에 챙기세요. '13월의 월급'이라는 말이 있어요. 환급을 받으면 월급을 한 번 더 받는 기분이에요.", w=424)
f.gloss("미리보기 preview · 환급 refund · 공제 deduction.")
f.box("독감 숫자　Flu in figures", [
    ("48.2 — 독감 의사환자 분율 (1,000명당)", "serif", False, INK, 20, 1.35),
    ("1,356 — 병원급 독감 입원환자", "serif", False, INK, 20, 1.35),
    ("110.4 — 7~12세 학령기 의사환자 분율", "serif", False, INK, 20, 1.35),
    ("65% 이상 — 입원환자 중 65세 이상", "serif", False, INK, 20, 1.35),
])
f.box("연말 달력　Year-end calendar", [
    ("12월 18일 — 연말정산 미리보기 마감", "serif", False, INK, 20, 1.35),
    ("12월 31일 — 과세기간 끝", "serif", False, INK, 20, 1.35),
    ("2027년 1월 — 간소화 서비스 시작", "serif", False, INK, 20, 1.35),
    ("2027년 4월 30일 — 독감 무료 접종 끝", "serif", False, INK, 20, 1.35),
])
f.box("독감 예방 수칙　Flu prevention", [
    ("손을 자주 씻어요", "serif", False, INK, 20, 1.35),
    ("마스크를 써요", "serif", False, INK, 20, 1.35),
    ("방을 자주 환기해요", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: flu image + facts + 당신 (sequential, measured)
ix = COLX[3]
image(p, "flu.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "전자현미경으로 본 인플루엔자 A 바이러스. 1976년에 찍은 사진이에요.",
              "사진: CDC/F. A. Murphy — Public domain (Wikimedia Commons) · 자료 사진")
facts = ["독감 의사환자 분율: 48.2명 (1,000명당)",
         "입원환자: 1,356명",
         "7~12세: 110.4명",
         "미리보기 마감: 12월 18일"]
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
etvous = "당신은? 독감 예방을 위해 무엇을 해요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("And you? What do you do to prevent the flu? Write two sentences in Korean and send them in.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　Tell us about yourself", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "And you? What do you do to prevent the flu? Write two sentences in Korean and send them in.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- calendar strip ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "12월의 날짜　December dates", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "연말정산과 겨울 절기", 20, "sans", False, GREY, anchor="end")
words = [
    ("12월 18일", "연말정산 미리보기 마감이에요", "December 18: tax preview ends"),
    ("12월 19일", "운현궁 동지 행사가 있어요", "December 19: Dongji at Unhyeongung"),
    ("12월 20일", "겨울잠자기대회가 열려요", "December 20: winter sleep competition"),
    ("12월 22일", "동지예요, 밤이 가장 길어요", "December 22: Dongji (winter solstice)"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 228, "문장으로 외워요: 「연말정산 미리보기 서비스는 12월 18일에 끝나요.」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Page 2 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed — find your number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　이해", 25)
e.glossline("Read the page 2 article and choose the correct answer.")
e.ex("A2", "Multiple choice", "A", "The flu ILI rate is 48.2 per 1,000 outpatients.",
     "독감 의사환자 분율은 1,000명당 몇 명이에요? A. 48.2명 · B. 12.9명 · C. 100.5명", size=19, gap=6)
e.ex("A2", "Multiple choice", "B", "1,356 flu hospitalisations.",
     "독감 입원환자는 몇 명이에요? A. 708명 · B. 1,356명 · C. 1,000명", size=19, gap=6)
e.ex("A2", "Multiple choice", "B", "The 7–12 school-age ILI rate is the highest.",
     "의사환자 분율이 가장 높은 나이는 몇 살이에요? A. 65세 이상 · B. 7~12세 · C. 생후 6개월", size=19, gap=6)
e.ex("A2", "Multiple choice", "B", "The year-end tax preview ends December 18.",
     "연말정산 미리보기는 언제 끝나요? A. 12월 31일 · B. 12월 18일 · C. 내년 1월", size=19, gap=6)
e.ex("A2", "Multiple choice", "A", "Free flu vaccination runs until April 30, 2027.",
     "독감 백신 무료 접종은 언제까지예요? A. 2027년 4월 30일 · B. 12월 18일 · C. 12월 31일", size=19, gap=6)
e.head("B　말 넣기", 25)
e.glossline("Fill in the blank with a suitable word.")
e.ex("A2", "Sentence completion", "48.2", "The flu ILI rate is 48.2 per 1,000 outpatients.",
     "독감 의사환자 분율은 1,000명당 ___명이에요.", instr="Fill in the blank", size=19, gap=6)
e.ex("A2", "Sentence completion", "1,356", "1,356 flu hospitalisations.",
     "독감 입원환자는 ___명이에요.", instr="Fill in the blank", size=19, gap=6)
e.ex("A2", "Sentence completion", "110.4", "The 7–12 age-group ILI rate is 110.4.",
     "7~12세 의사환자 분율은 ___명이에요.", instr="Fill in the blank", size=19, gap=6)
e.ex("A2", "Sentence completion", "18", "The year-end tax preview ends December 18.",
     "연말정산 미리보기는 12월 ___일에 끝나요.", instr="Fill in the blank", size=19, gap=6)
e.ex("B1", "Sentence completion", "75", "The 65+ vaccination rate is about 75%.",
     "65세 이상 접종률은 ___% 안팎이에요.", instr="Fill in the blank", size=19, gap=6)
e.head("C　숫자와 날짜", 25)
e.glossline("Answer with the numbers and dates from pages 1 and 2.")
e.ex("A2", "Sentence completion", "12.9", "The epidemic threshold is 12.9 per 1,000 people.",
     "유행 기준은 1,000명당 ___명이에요.", instr="Fill in the blank", size=19, gap=6)
e.ex("A2", "Sentence completion", "708", "Last season's peak was 708 hospitalisations.",
     "지난 절기 정점 입원환자는 ___명이었어요.", instr="Fill in the blank", size=19, gap=6)
e.ex("A2", "Sentence completion", "6", "The flu ILI rate has risen for 6 weeks running.",
     "독감 의사환자 분율은 ___주 연속 증가했어요.", instr="Fill in the blank", size=19, gap=6)
e.ex("B1", "Sentence completion", "31", "The tax period ends December 31.",
     "과세기간은 12월 ___일에 끝나요.", instr="Fill in the blank", size=19, gap=6, bw=354)
e.match_set("A2", "Vocabulary matching",
            ["의사환자 분율", "입원환자", "미리보기", "공제"],
            ["12월 18일에 끝나는 서비스예요",
             "1,000명당 48.2명이에요",
             "12월 31일까지의 소득·지출이 대상이에요",
             "1,356명이에요"],
            ["b", "d", "a", "c"],
            ["의사환자 분율 = 48.2 per 1,000 people b", "입원환자 = 1,356 people d", "미리보기 = the service ending December 18 a", "공제 = income and spending through December 31 count c"],
            instr="Match the word to its description", head="D　짝 맞추기")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-saenghwal.svg")
print("P2 saved, exercises so far:", len(REG))
