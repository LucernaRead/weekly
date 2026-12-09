# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 청년 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("청년　Youth", "Lucerna", "레벨 B1　콘서트와 새 노래　Concerts and new songs")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("12월의 새 노래와 콘서트 — 정국부터 DAY6까지", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("방탄소년단 정국이 피처링한 코드 쿤스트 정규 6집 'Prankstar'의 더블 타이틀곡 'Love Is Blind'가 12월 3일 목요일 오후 6시에 공개됐어요. 정국이 6시간 가까이 서서 녹음했다는 이야기가 퍼졌어요. 12월 6일 일요일에는 한국 유튜브 인기 급상승 1위에 올랐어요.")
f.head("새 노래가 12월 14일에 나와요", 25)
f.para("새 노래가 12월 14일에 나와요. 세븐틴 정한과 야마다 료스케의 듀엣 싱글 'Afterglow', 김지웅의 첫 EP 'NOISE IN BLUE'가 같은 날 발매돼요. 12월 8일 화요일에는 츄의 크리스마스 싱글 'Christmas Tree'가 나와요.")
f.gloss("피처링 featuring · 듀엣 duet · 발매 release.")
f.head("연말 콘서트 3일 대전", 25)
f.para("12월 18일 금요일부터 20일 일요일까지 3일 동안 서울에서 대형 연말 콘서트가 겹쳐요. DAY6 스페셜 콘서트 'The Present'는 KSPO 돔에서, 자우림 'MIDNIGHT EXPRESS 2026-2027'은 올림픽홀에서, 웨이브투어스는 고려대 화정체육관에서 열려요. 웨이브투어스 18일 추가 회차는 매진 뒤에 편성됐어요. 규현 아시아 투어는 장충체육관에서, 이찬원 'Chance Thanksgiving'은 킨텍스에서 열려요.")
f.gloss("대전 showdown · 매진 sold out · 편성 scheduling.")
f.head("크리스마스에 만나는 가요제", 25)
f.para("SBS 가요대전은 12월 24일 목요일과 25일 금요일에 고양 킨텍스에서 열려요. 30주년이에요. 처음으로 이틀 동안 열려요. 출연은 44팀이에요. 방청 신청은 12월 2일 수요일 밤 11시 59분에 마감됐어요. 다음 주 신문에서 결과를 전해요.")
f.gloss("방청 신청 audience application · 마감 deadline.")
f.head("AI 커닝, 입시 공정성 논쟁", 25)
f.para("11월 29일 일요일 한양대 수시 논술고사에서 초소형 카메라와 휴대전화, 저장장치를 이용해 부정행위를 한 20대 수험생이 현행범으로 체포됐어요. 12월 2일 수요일에 서울동부지법이 구속영장을 발부했어요. 이 수험생은 11월 22일 성균관대, 11월 29일 가천대 약대 논술에서도 생성형 AI를 이용해 부정행위를 했다고 진술했어요. 수법은 화장실에 숨긴 휴대전화에 카메라 촬영본을 옮겨 AI가 푼 답을 외워 돌아오는 방식이었어요. 수험생 커뮤니티에서는 '두 차례 적발되지 않았다'는 점에 분노가 컸어요. 'AI 시대의 입시 공정성'이라는 질문이 남았어요.")
f.gloss("부정행위 cheating · 구속영장 arrest warrant · 진술 statement.")
f.head("2027 신년운세 검색이 늘었어요", 25)
f.para("12월이 되자 '운세' 검색량이 급상승했어요. 2027년 신년운세와 띠별 흐름 콘텐츠 수요가 열렸어요. 유튜브와 쇼츠에서도 운세와 사주 콘텐츠가 늘었어요. 가볍게 보는 연말 재미예요.")
f.gloss("운세 fortune · 사주 birth chart.")
f.box("12월 청년 숫자　Youth figures", [
    ("3 — 'Love Is Blind'가 공개된 날 (12월 3일)", "serif", False, INK, 20.5, 1.4),
    ("14 — 새 노래가 나오는 날 (12월 14일)", "serif", False, INK, 20.5, 1.4),
    ("18~20 — 연말 콘서트 3일 (12월 18~20일)", "serif", False, INK, 20.5, 1.4),
    ("44 — SBS 가요대전 출연 팀", "serif", False, INK, 20.5, 1.4, 338),
])
f.end_report()

# col 3: release calendar + 당신 + SBS preview (no photo on P5)
ix = COLX[3]
facts = ["12월 3일 — 'Love Is Blind' 공개",
         "12월 8일 — 츄 크리스마스 싱글",
         "12월 14일 — 'Afterglow', 'NOISE IN BLUE'",
         "12월 18~20일 — 연말 콘서트 3일"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "12월 새 노래 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 12월에 듣고 싶은 새 노래는 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("And you? Which new song do you most want to hear in December? Write two sentences in Korean and send them in.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　Tell us about yourself", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(ix + 22, yy3 + 20, "And you? Which new song do you most want to hear in December? Write two sentences in Korean and send them in.", 20, "sans", False, GREY, CW - 44, 1.42) + 10
by3 = ey3 + eh + 26
btxt = "SBS 가요대전은 12월 24일과 25일에 열려요. 30주년, 처음으로 이틀 동안 열려요. 결과는 다음 주 신문에서 전해요."
bh = 62 + len(wrap(btxt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("SBS Gayo Daejeon, December 24–25 — results next week.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(ix + 22, yy3 + 26, "다음 주 미리보기", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, btxt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "SBS Gayo Daejeon, December 24–25 — results next week.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", by3 + bh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Page 5 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed — find your number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　이해", 25)
e.glossline("Read the page 5 article and choose the correct answer.")
e.ex("B1", "Multiple choice", "A", "“Love Is Blind” was released December 3.",
     "'Love Is Blind'는 언제 공개됐어요? A. 12월 3일 · B. 12월 6일 · C. 12월 14일", size=20, gap=7)
e.ex("B1", "Multiple choice", "A", "“Afterglow” is released December 14.",
     "'Afterglow'는 언제 발매돼요? A. 12월 14일 · B. 12월 3일 · C. 12월 8일", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "The DAY6 concert is at KSPO Dome.",
     "DAY6 콘서트는 어디에서 열려요? A. 올림픽홀 · B. KSPO 돔 · C. 킨텍스", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "The Hanyang essay-exam cheater was caught November 29.",
     "한양대 논술 부정행위는 언제 적발됐어요? A. 12월 2일 · B. 11월 29일 · C. 11월 22일", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "SBS Gayo Daejeon is December 24–25.",
     "SBS 가요대전은 언제 열려요? A. 12월 18~20일 · B. 12월 24~25일 · C. 12월 14일", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("Fill in the blank with a suitable word.")
e.ex("B1", "Sentence completion", "정국", "Jungkook features on “Love Is Blind”.",
     "'Love Is Blind'에는 ___이 피처링했어요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "6", "Jungkook recorded standing for nearly 6 hours.",
     "정국은 ___시간 가까이 서서 녹음했어요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "14", "New songs are released December 14.",
     "새 노래는 12월 ___일에 나와요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "44", "SBS Gayo Daejeon has 44 acts.",
     "SBS 가요대전 출연은 ___팀이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "2", "SBS Gayo Daejeon audience applications closed December 2.",
     "SBS 가요대전 방청 신청은 12월 ___일에 마감됐어요.", instr="Fill in the blank", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("Answer with the numbers from page 5.")
e.ex("B1", "Sentence completion", "3", "“Love Is Blind” was released December 3.",
     "'Love Is Blind'는 12월 ___일에 공개됐어요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "6", "“Love Is Blind” topped Korea YouTube trending on December 6.",
     "'Love Is Blind'는 12월 ___일에 한국 유튜브 인기 급상승 1위에 올랐어요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "30", "SBS Gayo Daejeon is 30 years old.",
     "SBS 가요대전은 ___주년이에요.", instr="Fill in the blank", size=20, gap=7, bw=354)
e.ex("B1", "Sentence completion", "18", "The year-end concerts start December 18.",
     "연말 콘서트는 12월 ___일에 시작돼요.", instr="Fill in the blank", size=20, gap=7, bw=354)
e.head("D　문장 만들기", 25)
e.glossline("Put the words in the right order to make a sentence.")
e.ex("B1", "Sentence building", "정국이 'Love Is Blind'에 피처링했어요.", "Subject + object + verb order",
     "정국이 / 'Love Is Blind'에 / 피처링했어요 → ___", instr="Sentence building", size=20, gap=7)
e.ex("B1", "Sentence building", "새 노래가 12월 14일에 나와요.", "Subject + time + verb order",
     "새 노래가 / 12월 14일에 / 나와요 → ___", instr="Sentence building", size=20, gap=7)
e.ex("B1", "Sentence building", "DAY6 콘서트는 KSPO 돔에서 열려요.", "Subject + place + verb order",
     "DAY6 콘서트는 / KSPO 돔에서 / 열려요 → ___", instr="Sentence building", size=20, gap=7)
e.ex("B1", "Sentence building", "SBS 가요대전은 12월 24일에 열려요.", "Subject + time + verb order",
     "SBS 가요대전은 / 12월 24일에 / 열려요 → ___", instr="Sentence building", size=20, gap=7)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-cheongnyeon.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 깊이 읽기 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("깊이 읽기　Deep read", "Lucerna", "레벨 B2　배터리가 멈추면 무엇이 멈출까요　If the batteries stop, what stops?")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("배터리가 멈추면, 무엇이 멈출까요?", 37)
f.byline("Lucerna 편집부　읽기 레벨: B2")
f.para("12월 6일 일요일 새벽, LG에너지솔루션이 외부 사이버 공격을 확인했어요. 국내외 전 공장의 생산을 선제 중단했어요. 12월 7일 월요일 오후 기준 15개 생산시설 중 7곳이 안전 점검을 마치고 재가동했어요. 나머지 8곳은 순차 재가동을 준비 중이에요.")
f.para("배터리는 전기차의 심장이에요. LG에너지솔루션의 배터리는 테슬라와 GM 같은 세계 자동차 회사로 가요. 배터리 공급이 멈추면 자동차 공장도 멈출 수 있어요. 공장이 멈춘 것이 길어지면 공급망 전체가 흔들려요. 사이버 공격은 이제 공장의 문을 닫게 하는 일이에요.")
f.para("이번 주가 분수령이에요. 나머지 8곳이 다시 문을 여는지, 피해 규모가 얼마나 되는지 이번 주에 확인돼요.")
f.gloss("선제 중단 pre-emptive halt · 공급망 supply chain · 분수령 watershed · 피해 규모 scale of damage.")
f.head("주가누르기 방지법과 825조 예산안", 25)
f.para("국회가 12월 2일 수요일 본회의에서 '주가누르기 방지법'(상속·증여세법 개정안)을 통과시켰어요. PBR 0.8배 미만 상장기업의 대주주 주가 억제를 막는 내용이에요. 2028년 1월 이후 상속·증여분부터 적용되고 1년 시행 유예가 붙었어요. 같은 본회의에서 2027년도 예산안도 통과됐어요. 정부안보다 4조 1,000억 원 늘어난 825조 원 규모예요. 11월 수출은 1,216억 달러로 월간 최대치를 기록했어요. 11월 소비자물가는 전년 동월 대비 2.7% 올랐어요.")
f.gloss("통과 passing · 유예 deferral · 전년 동월 same month last year.")
f.head("무인기 항소심 징역 23년", 25)
f.para("12월 4일 금요일 서울고법이 평양 무인기 사건 항소심에서 윤석열 전 대통령과 김용현 전 국방부 장관에게 각각 징역 23년을 선고했어요. 1심 징역 30년에서 감형됐어요. 재판부는 계엄 선포 명분을 만들기 위해 북한의 군사적 대응을 유도했다는 범행 목적과 일반이적죄 성립을 인정했어요. 같은 날 조희대 대법원장 탄핵 추진 소식도 나왔어요.")
f.gloss("항소심 appeal trial · 선고 sentencing · 감형 reduced sentence.")
f.box("이번 주의 경제 숫자　Economy figures", [
    ("825조 — 2027년도 예산안 규모", "serif", False, INK, 20, 1.35),
    ("1,216억 달러 — 11월 수출, 월간 최대치", "serif", False, INK, 20, 1.35),
    ("2.7% — 11월 소비자물가 상승률 (전년 동월 대비)", "serif", False, INK, 20, 1.35),
    ("0.8배 — 주가누르기 방지법 적용 기준 (PBR)", "serif", False, INK, 20, 1.35),
])
f.end_report()

# ---- LG status table (cols 0-2) ----
ty = 1210
p.text(MX, ty + 26, "LG 생산시설, 어디까지 돌아왔을까요　How far have the LG plants come back?", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ty + 40, OLIVE, 2)
rows = [
    ("구분", "곳 수", "상태", "날짜"),
    ("전체 시설", "15곳", "국내외", "12월 6일 중단"),
    ("재가동", "7곳", "안전 점검 완료", "12월 7일 오후"),
    ("준비 중", "8곳", "순차 재가동", "이번 주 확인"),
]
tw = [300, 200, 400, 423.5]
yy = ty + 58
for r, (c0, c1, c2, c3) in enumerate(rows):
    x0 = MX
    for j, cell in enumerate((c0, c1, c2, c3)):
        hdr = (r == 0)
        p.rect(x0, yy, tw[j], 52, fill=CLOTH if hdr else (BOX if r % 2 else PAPER), stroke=LINE, sw=1.1)
        p.text(x0 + 18, yy + 35, cell, 21 if not hdr else 20, "sans" if hdr else "serif", hdr,
               ONCLOTH if hdr else INK)
        x0 += tw[j]
    yy += 52
p.para(MX, yy + 30, "표의 자료: LG에너지솔루션 발표 (12월 7일 오후 기준) — 숫자를 먼저 보세요.", 19.5, "serif", False, GREY, 1323.5, 1.4)

# col 3: how-to-read boxes (no image on P6)
ix = COLX[3]
howto = ["① 확인된 사실부터 봐요", "② 예정과 결과를 나눠요", "③ 피해 규모는 나중에 봐요"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in howto) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "사이버 뉴스 읽는 법", 24, "sans", True, OLIVE)
yy3 += 52
for t in howto:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
dy3 = sy3 + sh + 26
dlist = ["LG 공격 확인 — 12월 6일", "재가동 7곳 — 12월 7일", "영화 두 편 — 12월 16일", "스케이트장 — 12월 18일"]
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
p.text(MX, ey + 28, "연습　Page 6 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed — find your number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　표 읽기", 25)
e.glossline("Read the page 6 table and choose the correct answer.")
e.ex("B2", "Multiple choice", "B", "LG has 15 production sites.",
     "LG 생산시설은 모두 몇 곳이에요? A. 7곳 · B. 15곳 · C. 8곳", size=20, gap=7)
e.ex("B2", "Multiple choice", "A", "7 sites had resumed by the afternoon of December 7.",
     "12월 7일 오후까지 몇 곳이 재가동했어요? A. 7곳 · B. 15곳 · C. 8곳", size=20, gap=7)
e.ex("B2", "Multiple choice", "C", "The other 8 sites are preparing to resume in turn.",
     "나머지 8곳은 어떤 상태예요? A. 이미 재가동 · B. 중단 확정 · C. 순차 재가동 준비 중", size=20, gap=7)
e.ex("B2", "Multiple choice", "A", "The cyberattack was confirmed in the early hours of December 6.",
     "LG에너지솔루션은 언제 사이버 공격을 확인했어요? A. 12월 6일 · B. 12월 7일 · C. 12월 2일", size=20, gap=7)
e.ex("B2", "Multiple choice", "C", "The stock-price-suppression law covers listed firms with PBR below 0.8.",
     "주가누르기 방지법은 어떤 기업을 대상으로 해요? A. PBR 1배 이상 · B. 비상장기업 · C. PBR 0.8배 미만 상장기업", size=20, gap=7)
e.head("B　이해", 25)
e.glossline("Read the page 6 article and choose the correct answer.")
e.ex("B2", "Multiple choice", "B", "The battery is the heart of the electric car.",
     "배터리는 무엇의 심장이에요? A. 휴대전화 · B. 전기차 · C. 컴퓨터", size=20, gap=7)
e.ex("B2", "Multiple choice", "A", "The 2027 budget is 825 trillion won.",
     "2027년도 예산안은 얼마예요? A. 825조 원 · B. 1,216억 달러 · C. 4조 1,000억 원", size=20, gap=7)
e.ex("B2", "Multiple choice", "A", "November exports hit a monthly record of $121.6 billion.",
     "11월 수출은 얼마예요? A. 1,216억 달러 · B. 825조 원 · C. 2.7%", size=20, gap=7)
e.ex("B2", "Multiple choice", "B", "The drone case appeal gave 23 years.",
     "평양 무인기 사건 항소심 선고는 징역 몇 년이에요? A. 30년 · B. 23년 · C. 15년", size=20, gap=7)
e.ex("B2", "Multiple choice", "A", "The first trial gave 30 years.",
     "1심 선고는 징역 몇 년이었어요? A. 30년 · B. 23년 · C. 25년", size=20, gap=7)
e.head("C　말 넣기", 25)
e.glossline("Fill in the blank with a suitable word.")
e.ex("B2", "Sentence completion", "15", "LG has 15 production sites.",
     "LG 생산시설은 모두 ___곳이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B2", "Sentence completion", "7", "7 sites had resumed by the afternoon of December 7.",
     "12월 7일 오후까지 ___곳이 재가동했어요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B2", "Sentence completion", "825", "The 2027 budget is 825 trillion won.",
     "2027년도 예산안은 ___조 원이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B2", "Sentence completion", "23", "The drone case appeal gave 23 years.",
     "항소심 선고는 징역 ___년이에요.", instr="Fill in the blank", size=20, gap=7)
e.head("D　맞다 틀리다", 25)
e.glossline("If the sentence is right, choose 맞다; if it is wrong, choose 틀리다.")
e.ex("B2", "True or false", "틀리다", "Not all 15 sites resumed — only 7.",
     "LG 생산시설 15곳이 모두 재가동했어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "True or false", "맞다", "A battery supply halt could stop car plants.",
     "배터리 공급이 멈추면 자동차 공장도 멈출 수 있어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "True or false", "맞다", "The stock-price-suppression law applies from January 2028.",
     "주가누르기 방지법은 2028년 1월 이후부터 적용돼요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "True or false", "틀리다", "Appeal: 23 years; first trial: 30 years.",
     "항소심 선고는 1심보다 무거워요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-gipi.svg")
print("P6 saved, exercises so far:", len(REG))
