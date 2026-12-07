# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 청년 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("청년　Youth", "Lucerna", "레벨 B1　AAA와 12월 컴백　AAA and December comebacks")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("AAA 2026 — 인기상과 본상이 정해졌어요", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("아시아 아티스트 어워즈, AAA가 12월 5일 토요일과 6일 일요일에 대만 가오슝 국가체육장에서 열렸어요. 이틀 동안 약 10만 석이 이미 매진됐어요. 사회는 12월 5일에 쯔위와 성한빈이, 12월 6일에 장원영과 지창욱이 봤어요. 장원영은 여섯 번째로 사회를 봤어요. 인기상 수상자는 11월 5일에 정해졌어요.", w=414)
f.box("인기상 — 11월 5일에 정해졌어요", [
    ("남자 그룹 — 스트레이 키즈", "serif", False, INK, 20.5, 1.4),
    ("여자 그룹 — NMIXX", "serif", False, INK, 20.5, 1.4),
    ("남자 솔로 — 임영웅", "serif", False, INK, 20.5, 1.4),
    ("여자 솔로 — 쯔위", "serif", False, INK, 20.5, 1.4),
    ("남자 배우 — 변우석", "serif", False, INK, 20.5, 1.4),
    ("여자 배우 — 김혜윤", "serif", False, INK, 20.5, 1.4),
])
f.box("본상 — 12월 5~6일 (1·2일 차)", [
    ("대상: 앨범 ATEEZ · 무대 RIIZE · 뮤직 아이콘 ITZY · 배우 김선호 · 여배우 고윤정. 2일 차 대상: 가수 TXT · 노래·뮤직 프론티어 CORTIS · 퍼포먼스 NMIXX · 배우 박지훈 · 여배우 김유정 · 남배우 변우석.", "serif", False, INK, 20.5, 1.4),
])
f.gloss("수상하다 = to win an award · 사회를 보다 = to host · 매진 = sold out")
f.head("12월 첫 주, 새 노래가 쏟아져요", 25)
f.para("12월에도 컴백이 이어져요. EXO의 새 유닛 EXO-KASE의 첫 미니앨범 'Waking Up The City'는 12월 1일 화요일 오후 6시에 발매됐어요. 노래가 7곡 들어 있어요. 같은 날 에이핑크와 휘인, HUI의 'Christmas Recipe'와 AKMU의 크리스마스 싱글 'The Guest'도 나왔어요. 12월 2일에는 IVE의 'Renegade'와 ONF의 스페셜 앨범 'White'가 나왔어요. 12월 3일에는 코드 쿤스트의 6집 'Prankstar'가, 12월 4일에는 마크의 정규 2집 'WINDMILL'이 나왔어요. 마크 앨범에는 노래가 12곡 들어 있어요.")
f.gloss("컴백하다 = to come back · 발매하다 = to release · 유닛 = unit")
f.head("NMIXX, 일본에서 데뷔해요", 25)
f.para("NMIXX가 12월 9일 수요일에 일본에서 데뷔해요. 베스트 앨범 'N=MIXX'가 나와요. 일본어 버전 6곡과 오리지널 6곡, 모두 12곡이에요. 11월 7일과 8일에는 도쿄 요요기에서 쇼케이스가 먼저 열렸어요. 12월 12일 토요일과 13일 일요일에는 나고야에서 쇼케이스가 열려요.")
f.gloss("데뷔하다 = to debut")
f.head("크리스마스에 만나는 가요제", 25)
f.para("SBS 가요대전은 12월 24일 목요일과 25일 금요일에 고양 킨텍스에서 열려요. 30주년이에요. 처음으로 이틀 동안 열려요. 출연은 44팀이에요. 방청 신청은 12월 2일 수요일 밤 11시 59분에 마감됐어요. 12월 24일 사회는 안유진, 연준, 성찬이 봐요. 12월 25일 사회는 지수, 운학, 신유가 봐요.")
f.gloss("방청 신청 = audience application · 마감 = deadline")
f.box("12월 청년 숫자　Youth numbers", [
    ("5~6 — AAA가 열리는 날짜 (12월 5~6일, 가오슝)", "serif", False, INK, 20.5, 1.4),
    ("1 — EXO-KASE 앨범이 나오는 날 (12월 1일)", "serif", False, INK, 20.5, 1.4),
    ("4 — Mark 정규 앨범이 나오는 날 (12월 4일)", "serif", False, INK, 20.5, 1.4),
    ("44 — SBS 가요대전 출연 팀", "serif", False, INK, 20.5, 1.4, 338),
])
f.end_report()

# col 3: comeback calendar + 당신 + winter break (no photo on P5)
ix = COLX[3]
facts = ["12월 1일 — EXO-KASE, 크리스마스 프로젝트",
         "12월 2일 — IVE, ONF",
         "12월 3일 — 코드 쿤스트",
         "12월 4일 — 마크, 김종현"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "12월 첫 주 노래 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 12월에 듣고 싶은 새 노래는 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("And you? Which new song do you most want to hear in December? Write two sentences in Korean and send them in.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　And you?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(ix + 22, yy3 + 20, "And you? Which new song do you most want to hear in December? Write two sentences in Korean and send them in.", 20, "sans", False, GREY, CW - 44, 1.42) + 10
by3 = ey3 + eh + 26
btxt = "겨울방학은 학교마다 달라요. 초등과 고등은 12월 28일 주가 가장 많고, 중학교는 내년 1월 4일 주가 가장 많아요. 756개교 집계예요."
bh = 62 + len(wrap(btxt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Winter break varies by school: 756 schools surveyed.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(ix + 22, yy3 + 26, "겨울방학 계획", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, btxt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Winter break varies by school: 756 schools surveyed.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", by3 + bh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Page 5 practice", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Items may mix levels; find them by number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　이해", 25)
e.glossline("5면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B1", "multiple choice", "A", "AAA is in Kaohsiung",
     "AAA는 어디에서 열렸어요? A. 대만 가오슝 · B. 서울 · C. 오사카", size=20, gap=7)
e.ex("B1", "multiple choice", "A", "Popularity award, male group: Stray Kids",
     "인기상 남자 그룹 수상자는 누구예요? A. 스트레이 키즈 · B. NMIXX · C. 임영웅", size=20, gap=7)
e.ex("B1", "multiple choice", "A", "EXO-KASE album out Dec 1",
     "EXO-KASE의 앨범은 언제 나왔어요? A. 12월 1일 · B. 12월 4일 · C. 12월 9일", size=20, gap=7)
e.ex("B1", "multiple choice", "B", "Mark's full album is 《WINDMILL》",
     "마크의 정규 앨범 이름은 뭐예요? A. Waking Up The City · B. WINDMILL · C. Renegade", size=20, gap=7)
e.ex("B1", "multiple choice", "B", "NMIXX debuts in Japan Dec 9",
     "NMIXX는 언제 일본에서 데뷔해요? A. 12월 2일 · B. 12월 9일 · C. 12월 12일", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "fill-in", "가오슝", "AAA is in Kaohsiung",
     "AAA는 대만 ___에서 열렸어요.", instr="Fill in", size=20, gap=7)
e.ex("B1", "fill-in", "6", "Jang Won-young hosts AAA a 6th time",
     "장원영은 ___번째로 AAA 사회를 봤어요.", instr="Fill in", size=20, gap=7)
e.ex("B1", "fill-in", "7", "EXO-KASE album has 7 tracks",
     "EXO-KASE의 앨범에는 노래가 ___곡 들어 있어요.", instr="Fill in", size=20, gap=7)
e.ex("B1", "fill-in", "3", "Code Kunst 6th album out Dec 3",
     "코드 쿤스트의 6집은 12월 ___일에 나왔어요.", instr="Fill in", size=20, gap=7)
e.ex("B1", "fill-in", "2", "SBS Gayo Daejeon audience sign-up ends Dec 2",
     "SBS 가요대전 방청 신청은 12월 ___일에 마감됐어요.", instr="Fill in", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("5면의 숫자로 답하세요.")
e.ex("B1", "fill-in", "10", "AAA: about 100,000 seats over two days sold out",
     "AAA는 이틀 동안 약 ___만 석이 매진됐어요.", instr="Fill in", size=20, gap=7)
e.ex("B1", "fill-in", "12", "Mark's full album has 12 tracks",
     "마크의 정규 앨범에는 노래가 ___곡 들어 있어요.", instr="Fill in", size=20, gap=7)
e.ex("B1", "fill-in", "44", "SBS Gayo Daejeon: 44 acts",
     "SBS 가요대전 출연은 ___팀이에요.", instr="Fill in", size=20, gap=7, bw=354)
e.ex("B1", "fill-in", "12", "NMIXX Nagoya showcase starts Dec 12",
     "NMIXX 나고야 쇼케이스는 12월 ___일에 시작돼요.", instr="Fill in", size=20, gap=7, bw=354)
e.head("D　문장 만들기", 25)
e.glossline("말을 바른 순서로 놓아 문장을 만드세요.")
e.ex("B1", "sentence building", "AAA는 가오슝에서 열렸어요.", "Word order: subject + place + verb",
     "AAA는 / 가오슝에서 / 열렸어요 → ___", instr="Build a sentence", size=20, gap=7)
e.ex("B1", "sentence building", "우리는 AAA를 봐요.", "Subject + object + verb",
     "우리는 / AAA를 / 봐요 → ___", instr="Build a sentence", size=20, gap=7)
e.ex("B1", "sentence building", "EXO-KASE의 앨범은 12월 1일에 나왔어요.", "The album comes out Dec 1",
     "EXO-KASE의 앨범은 / 12월 1일에 / 나왔어요 → ___", instr="Build a sentence", size=20, gap=7)
e.ex("B1", "sentence building", "NMIXX는 일본에서 데뷔해요.", "NMIXX debuts in Japan",
     "NMIXX는 / 일본에서 / 데뷔해요 → ___", instr="Build a sentence", size=20, gap=7)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-cheongnyeon.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 깊이 읽기 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("깊이 읽기　Deep read", "Lucerna", "레벨 B2　포근한 겨울이 갑자기 추워지는 이유　Why a mild winter suddenly turns cold")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("포근한 겨울, 왜 갑자기 추워져요?", 37)
f.byline("Lucerna 편집부　읽기 레벨: B2")
f.para("기상청이 11월 23일에 3개월 전망을 발표했어요. 올해 5월에 시작된 엘니뇨가 12월에 정점에 달해요. 엘니뇨가 강하면 겨울이 따뜻해져요. 12월 기온이 평년보다 높을 확률은 50%, 비슷할 확률은 40%, 낮을 확률은 10%예요. 1월은 높을 확률과 비슷할 확률이 각각 40%예요.", w=404)
f.para("확률은 한 달 평균의 범주예요. 매일의 예보가 아니에요. '12월 내내 따뜻해요'라고 쓰면 안 돼요. 12월에는 비와 눈이 평년보다 많거나 비슷할 확률이 각각 40%예요.")
f.para("하지만 방심하면 안 돼요. 북극 해빙이 줄고 유라시아 눈이 늘면 찬 공기가 내려오는 날이 있을 수 있어요. 갑자기 한파와 폭설이 올 수 있어요.")
f.para("대설 안전안내문자는 11월 23일부터 전국 227개 시·군·구로 확대됐어요. 시간당 5cm 이상 눈이 오면 교통 위험을 알려 줘요.")
f.gloss("전망 = outlook · 정점 = peak · 확률 = probability · 방심하다 = to drop your guard")  # fix1 (round1 m1): 'chance' → 'probability' to match P2; gloss returns to 3 lines (158pt) — layout to be re-verified at render after fix4 sync
f.head("수능 뒤의 시간표", 25)
f.para("시험이 끝났다고 끝난 것이 아니에요. 한능검 이의신청 심의 결과는 12월 7일 월요일 오후 4시에 나와요. 수능 성적과 한능검 결과는 12월 11일 금요일에 나와요. 한능검 결과는 오전 10시에 발표돼요. 수시 최초 합격자 발표는 12월 18일까지 나와요. 정시 원서접수는 내년 1월 4일부터 7일까지예요. 원서접수 마감은 내년 1월 7일이에요. 2027년부터 9급 공무원 한국사 과목은 한능검 3급 이상으로 대체돼요.", w=400)  # fix4 sync: w 374→400 — fix1 m1 ('probability' 3-line Note, +30pt) pushed P6-feature 28px past bottom 1180, clamping the trailing Note box onto the temperatures heading rule (y=1250); one fewer line here saves 38px, last line stays a full phrase '이상으로 대체돼요.' (not a lone ending). Text unchanged.
f.gloss("심의 = review · 마감 = deadline · 대체 = to replace", gap=0)  # W50-KO fix: EN gloss is 2 lines (128pt, W49 wording kept verbatim); gap 12 would spill 5pt past the col foot (1180) and push the dates box late. gap 0 fits (1173<1180); the dates box moves to col 2 exactly as in core, so layout is unchanged. Text untouched. Same fix as zh-tw this week.
f.box("수능 뒤의 날짜　Dates after the CSAT", [
    ("12월 7일 16:00 — 한능검 심의 결과 (예정)", "serif", False, INK, 20, 1.35),
    ("12월 11일 10:00 — 한능검 결과 발표", "serif", False, INK, 20, 1.35),
    ("12월 11일 — 수능 성적 발표", "serif", False, INK, 20, 1.35),
    ("12월 18일까지 — 수시 최초 합격자 발표", "serif", False, INK, 20, 1.35),
    ("내년 1월 4~7일 — 정시 원서접수", "serif", False, INK, 20, 1.35),
])
f.head("김장 적기가 늦어지는 이유", 25)
f.para("김장 적기가 늦어지는 이유도 기온이에요. 적기의 기준은 하루 평균기온 4도 이하, 아침 최저기온 0도 이하예요. 12월 1일은 평년보다 포근했어요. 서울 낮 기온은 5도에서 13도, 부산은 13도에서 20도였어요. 충청과 전북에서는 미세먼지가 나빴어요. 전망과 실제는 달라요. 매일의 날씨는 그날 확인해야 해요.")
f.gloss("기준 = standard · 포근하다 = warm, mild")
f.end_report()

# ---- probability table (cols 0-2) ----
ty = 1210
p.text(MX, ty + 26, "12월과 1월, 기온은 어떻게 될까요　December and January temperatures", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ty + 40, OLIVE, 2)
rows = [
    ("구분", "높을 확률", "비슷할 확률", "낮을 확률"),
    ("12월", "50%", "40%", "10%"),
    ("1월", "40%", "40%", "20%"),
]
tw = [300, 341, 341, 341.5]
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
p.para(MX, yy + 30, "표의 자료: 기상청 3개월 전망 (11월 23일) — 확률을 먼저 보세요.", 19.5, "serif", False, GREY, 1323.5, 1.4)

# col 3: how-to-read boxes (no image on P6)
ix = COLX[3]
howto = ["① 확률을 봐요", "② 평균인지 매일인지 봐요", "③ 실제 기온을 봐요"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in howto) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "날씨 뉴스 읽는 법", 24, "sans", True, OLIVE)
yy3 += 52
for t in howto:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
dy3 = sy3 + sh + 26
dlist = ["한능검 심의 — 12월 7일", "성적 — 12월 11일", "개막식 — 12월 12일", "승강 2차전 — 12월 12일"]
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
p.text(MX, ey + 28, "연습　Page 6 practice", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Items may mix levels; find them by number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　표 읽기", 25)
e.glossline("6면의 표를 보고 맞는 답을 고르세요.")
e.ex("B2", "multiple choice", "B", "December warmer than usual: 50%",
     "12월 기온이 평년보다 높을 확률은 얼마예요? A. 10% · B. 50% · C. 40%", size=20, gap=7)
e.ex("B2", "multiple choice", "A", "December like usual: 40%",
     "12월 기온이 평년과 비슷할 확률은 얼마예요? A. 40% · B. 50% · C. 10%", size=20, gap=7)
e.ex("B2", "multiple choice", "C", "January colder than usual: 20%",
     "1월 기온이 낮을 확률은 얼마예요? A. 10% · B. 40% · C. 20%", size=20, gap=7)
e.ex("B2", "multiple choice", "A", "El Niño peaks in December",
     "엘니뇨는 언제 정점에 달해요? A. 12월 · B. 5월 · C. 1월", size=20, gap=7)
e.ex("B2", "multiple choice", "C", "El Niño started in May",
     "엘니뇨는 언제 시작됐어요? A. 12월 · B. 11월 · C. 5월", size=20, gap=7)
e.head("B　이해", 25)
e.glossline("6면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B2", "multiple choice", "B", "Scores out Dec 11",
     "수능 성적은 언제 나와요? A. 12월 7일 · B. 12월 11일 · C. 12월 1일", size=20, gap=7)
e.ex("B2", "multiple choice", "A", "HanNeungGeom review results Dec 7, 4 p.m.",
     "한능검 심의 결과는 언제 나와요? A. 12월 7일 오후 4시 · B. 12월 11일 오전 10시 · C. 12월 1일", size=20, gap=7)
e.ex("B2", "multiple choice", "A", "First early-admissions results by Dec 18",
     "수시 최초 합격자 발표는 언제 나와요? A. 12월 18일 까지 · B. 12월 1일 · C. 내년 1월 4일", size=20, gap=7)
e.ex("B2", "multiple choice", "B", "Regular admissions Jan 4–7, 2027",
     "정시 원서접수는 언제예요? A. 12월 11일 · B. 내년 1월 4~7일 · C. 12월 18일", size=20, gap=7)
e.ex("B2", "multiple choice", "A", "From 2027, Grade 9 civil-service Korean history needs HanNeungGeom Level 3+",
     "2027년부터 9급 공무원 한국사 과목은 무엇으로 대체돼요? A. 한능검 3급 이상 · B. 수능 성적 · C. 면접", size=20, gap=7)
e.head("C　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B2", "fill-in", "50", "December warmer than usual: 50%",
     "12월 기온이 평년보다 높을 확률은 ___%예요.", instr="Fill in", size=20, gap=7)
e.ex("B2", "fill-in", "12", "El Niño peaks in December",
     "엘니뇨는 ___월에 정점에 달해요.", instr="Fill in", size=20, gap=7)
e.ex("B2", "fill-in", "기준", "Temperature sets the best time",
     "김장 적기의 ___은 기온이에요.", instr="Fill in", size=20, gap=7)
e.ex("B2", "fill-in", "한파", "Cold snap and heavy snow still possible",
     "갑자기 ___와 폭설이 올 수 있어요.", instr="Fill in", size=20, gap=7)
e.head("D　맞다 틀리다", 25)
e.glossline("문장이 맞으면 맞다, 틀리면 틀리다를 고르세요.")
e.ex("B2", "true/false", "틀리다", "December is not warm every day; probability is not a daily forecast",
     "12월 내내 따뜻해요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "true/false", "맞다", "A forecast is a probability",
     "전망은 확률이에요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "true/false", "맞다", "Heavy-snow safety texts expanded from Nov 23",
     "대설 안전안내문자는 11월 23일부터 확대됐어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "true/false", "틀리다", "Scores out Dec 11, not Dec 7",
     "수능 성적은 12월 7일에 나와요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-gipi.svg")
print("P6 saved, exercises so far:", len(REG))
