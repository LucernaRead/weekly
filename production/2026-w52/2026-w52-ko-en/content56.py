# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 청년 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("청년　Youth", "Lucerna", "레벨 B1　몰아보기와 시즌송　Binge-watching and season songs")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("몰아보기와 시즌송 — 청년의 크리스마스", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("크리스마스 연휴에는 집에서 몰아보는 사람이 많아요. 12월 25일 금요일에 넷플릭스 '천천히 강렬하게' 파트 3가 오후 5시에 공개됐어요. 16회부터 22회까지, 이야기의 마지막이에요. 영화 '크로스 2'도 같은 날 공개됐어요. 12월 24일 목요일에는 '에밀리, 파리에 가다' 시즌 6가 공개됐어요. 마지막 시즌이에요.")
f.head("주말 드라마도 이어져요", 25)
f.para("tvN '기프트'는 토요일과 일요일 밤 9시 10분에 방송돼요. 12월 26일에 7회, 27일에 8회가 나와요. 연휴의 마지막 밤까지 이야기가 이어져요. 가족과 함께 보는 집도, 혼자 보는 사람도 많아요.")
f.gloss("몰아보기 binge-watching · 공개 release · 시즌 season.")
f.head("시즌송이 다시 들리는 계절", 25)
f.para("12월에는 크리스마스 노래가 다시 들려요. 츄의 'Christmas Tree'는 12월 8일에 나왔어요. 에이핑크와 휘인, 후이의 'Christmas Recipe'와 악뮤의 'The Guest'는 12월 1일에 나왔어요. 온앤오프의 '화이트'는 12월 2일에 나왔어요. 이번 주의 열기는 새 노래보다 가요대전 무대에 있어요.")
f.gloss("시즌송 season song · 열기 buzz, heat · 무대 stage.")
f.head("겨울방학은 학교마다 달라요", 25)
f.para("겨울방학 시작 날은 학교마다 달라요. 전국 공통 날짜가 없어요. 크리스마스 무렵에 시작하는 학교도 있고, 1월에 시작하는 학교도 있어요. 대학도 마찬가지예요. 어떤 대학은 12월 21일부터 겨울방학이에요. 그래서 연휴 계획도 사람마다 달라요.")
f.gloss("겨울방학 winter break · 공통 shared, common · 계획 plan.")
f.head("진행자 여섯 명도 가수예요", 25)
f.para("가요대전 진행자 여섯 명은 모두 음악 방송 진행을 맡았던 가수예요. 24일은 연준, 안유진, 성찬이에요. 안유진은 다섯 해째 가요대전 진행을 맡아요. 25일은 지수, 운학, 신유예요. 지수가 연말 가요 축제 진행을 맡는 것은 처음이에요.")
f.gloss("진행자 host · 맡다 to take on (a role).")
f.head("몰아보기에도 계획이 필요해요", 25)
f.para("몰아보기는 즐겁지만 계획이 필요해요. '천천히 강렬하게' 파트 3는 16회부터 22회까지 일곱 회예요. 하루에 다 보면 밤이 짧아져요. 가족과 함께 볼 이야기와 혼자 볼 이야기를 나누세요. 시즌송을 들으며 케이크를 먹는 시간도 연휴의 재미예요. 겨울방학이 시작된 학생은 새해 계획을 세우기도 해요. 쉬는 날이 길수록 하루의 리듬을 지키는 게 좋아요.")
f.gloss("계획 plan · 리듬 rhythm · 지키다 to keep.")
f.para("새해가 가까워지면 운세와 계획 이야기도 늘어요. 하지만 이번 주의 중심은 분명해요. 크리스마스 두 밤의 무대와, 집에서 보는 이야기예요.")
f.box("12월 청년 숫자　Youth figures", [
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("And you? What story do you want to binge over the break? Write two sentences in Korean and send them in.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　And you?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(ix + 22, yy3 + 20, "And you? What story do you want to binge over the break? Write two sentences in Korean and send them in.", 20, "sans", False, GREY, CW - 44, 1.42) + 10
by3 = ey3 + eh + 26
btxt = "다음 주에는 연말 시상식 마지막 밤들이 이어져요. 12월 29일부터 31일까지예요."
bh = 62 + len(wrap(btxt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Next week brings the last nights of the awards season, December 29 to 31.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(ix + 22, yy3 + 26, "다음 주 미리보기", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, btxt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Next week brings the last nights of the awards season, December 29 to 31.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", by3 + bh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Page 5 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed; find answers by number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　이해", 25)
e.glossline("Read the page 5 article and choose the correct answer.")
e.ex("B1", "Multiple choice", "A", "Part 3 arrives December 25.",
     "'천천히 강렬하게' 파트 3는 언제 공개돼요? A. 12월 25일 · B. 12월 24일 · C. 12월 26일", size=20, gap=7)
e.ex("B1", "Multiple choice", "A", "Season 6 is the final season.",
     "'에밀리, 파리에 가다' 시즌 6는 어떤 시즌이에요? A. 마지막 시즌 · B. 첫 시즌 · C. 특별 시즌", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "The tvN drama airs Saturday and Sunday.",
     "'기프트'는 언제 방송돼요? A. 월·화 · B. 토·일 · C. 금·토", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "Winter break starts on different dates.",
     "겨울방학 시작 날은 어때요? A. 전국 공통이에요 · B. 학교마다 달라요 · C. 12월 25일이에요", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "An Yu-jin hosts for the fifth year.",
     "안유진은 몇 해째 가요대전 진행을 맡아요? A. 첫해 · B. 다섯 해째 · C. 열 해째", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("Fill in the blank with a suitable word.")
e.ex("B1", "Sentence completion", "25", "Part 3 arrives December 25.",
     "'천천히 강렬하게' 파트 3는 12월 ___일에 공개돼요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "6", "Season 6.",
     "'에밀리, 파리에 가다'는 시즌 ___예요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "8", "Released December 8.",
     "츄의 'Christmas Tree'는 12월 ___일에 나왔어요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "44", "44 acts perform.",
     "SBS 가요대전 출연은 ___팀이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "지수", "Jisoo hosts a year-end music show for the first time.",
     "연말 가요 축제 진행이 처음인 사람은 ___예요.", instr="Fill in the blank", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("Answer with the numbers from page 5.")
e.ex("B1", "Sentence completion", "24", "Season 6 arrives December 24.",
     "'에밀리, 파리에 가다' 시즌 6는 12월 ___일에 공개돼요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "6", "Episode 7 is December 26.",
     "'기프트' 7회는 12월 2___일에 나와요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "1", "Released December 1.",
     "'Christmas Recipe'는 12월 ___일에 나왔어요.", instr="Fill in the blank", size=20, gap=7, bw=354)
e.ex("B1", "Sentence completion", "21", "Some universities break from December 21.",
     "어떤 대학은 12월 ___일부터 겨울방학이에요.", instr="Fill in the blank", size=20, gap=7, bw=354)
e.head("D　문장 만들기", 25)
e.glossline("Put the words in the right order to make a sentence.")
e.ex("B1", "Sentence building", "연휴에는 집에서 몰아보는 사람이 많아요.", "Order: time + place + subject.",
     "연휴에는 / 집에서 / 몰아보는 사람이 / 많아요 → ___", instr="Sentence building", size=20, gap=7)
e.ex("B1", "Sentence building", "겨울방학은 학교마다 달라요.", "Order: subject + range + verb.",
     "겨울방학은 / 학교마다 / 달라요 → ___", instr="Sentence building", size=20, gap=7)
e.ex("B1", "Sentence building", "진행자 여섯 명은 모두 가수예요.", "Order: subject + adverb + noun.",
     "진행자 여섯 명은 / 모두 / 가수예요 → ___", instr="Sentence building", size=20, gap=7)
e.ex("B1", "Sentence building", "SBS 가요대전은 12월 24일에 열려요.", "Order: subject + time + verb.",
     "SBS 가요대전은 / 12월 24일에 / 열려요 → ___", instr="Sentence building", size=20, gap=7)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-cheongnyeon.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 깊이 읽기 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("깊이 읽기　Deep read", "Lucerna", "레벨 B2　독감, 7년 만의 최다　Flu, the most in seven years")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("독감 입원, 7년 만에 가장 많아요", 37)
f.byline("Lucerna 편집부　읽기 레벨: B2")
f.para("질병관리청이 12월 11일에 발표한 49주(11월 29일~12월 5일) 수치예요. 병원급 표본감시 의료기관 223곳의 독감 입원환자는 1,738명이에요. 2020년 1월 2주 1,956명 이후 가장 많아요. 지난 절기 정점 708명의 두 배를 넘어요. 42주 441명에서 49주 1,738명으로 늘었어요.")
f.para("나이로 보면 65세 이상이 1,188명으로 전체의 68.4%예요. 의사환자 분율은 외래환자 1,000명당 54.1명으로 7주 연속 늘었어요. 7~12세는 125.9명, 13~18세는 100.3명으로 학령기에서 높아요. 독감 양성 사망 신고는 86건으로 전주 47건의 약 두 배예요. 사망 전 30일 안에 확진된 사례를 센 숫자예요.")
f.gloss("표본감시 sentinel surveillance · 정점 peak · 확진 confirmed case · 신고 report.")
f.head("백신과 고위험군", 25)
f.para("유행 바이러스는 대부분 A(H1N1)pdm09예요. 백신주와 비슷해요. 국가예방접종 대상은 65세 이상, 임신부, 생후 6개월부터 14세까지예요. 12월 10일 오후 5시 기준 65세 이상 접종률은 77.3%, 어린이는 65.6%예요. 질병관리청은 고위험군이 서둘러 접종하고, 열이 나면 빨리 진료받으라고 당부했어요. 50주(12월 6일~12일) 의사환자 분율은 1,000명당 48.6명으로, 7주 연속 늘던 숫자가 처음 줄었어요. 입원환자도 1,580명으로 줄었어요.")
f.gloss("고위험군 high-risk group · 접종률 vaccination rate · 당부 urging, advice.")
f.head("숫자가 말하지 않는 것", 25)
f.para("숫자는 크지만, 모든 것을 말하지는 않아요. 입원환자 수는 표본감시 223곳의 숫자예요. 전국 모든 병원의 숫자가 아니에요. 사망 신고도 사망 전 30일 안에 확진된 사례를 세요. 독감이 직접 원인인 경우만 세는 숫자가 아니에요. 그래서 숫자를 읽을 때는 기준과 정의를 함께 봐야 해요. 그래도 방향은 분명해요. 입원과 의사환자 모두 빠르게 늘고 있어요.")
f.gloss("정의 definition · 기준 standard, basis · 방향 direction.")
f.para("연휴에는 사람이 많이 모여요. 마켓과 공연장, 기차 안에서 마스크를 쓰는 게 좋아요. 아프면 집에서 쉬세요.")
f.box("독감 숫자　Flu in figures", [
    ("1,738 — 49주 입원환자 (223곳)", "serif", False, INK, 20, 1.35),
    ("54.1 — 의사환자 분율 (1,000명당)", "serif", False, INK, 20, 1.35),
    ("68.4% — 입원환자 중 65세 이상", "serif", False, INK, 20, 1.35),
    ("86 — 양성 사망 신고 (전주 47건)", "serif", False, INK, 20, 1.35),
])
f.end_report()

# ---- chart (cols 0-2): official KDCA weekly hospitalizations ----
ty = 1210
p.text(MX, ty + 26, "독감 입원환자 추이　Flu hospitalisations (질병관리청 공식 수치)", 26, "sans", True, OLIVE)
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
p.text(MX, ey + 28, "연습　Page 6 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed; find answers by number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　차트 읽기", 25)
e.glossline("Read the page 6 chart and choose the correct answer.")
e.ex("B2", "Multiple choice", "B", "Week 49 inpatients: 1,738.",
     "49주 입원환자는 몇 명이에요? A. 1,361명 · B. 1,738명 · C. 930명", size=20, gap=7)
e.ex("B2", "Multiple choice", "A", "Week 42 inpatients: 441.",
     "42주 입원환자는 몇 명이에요? A. 441명 · B. 460명 · C. 708명", size=20, gap=7)
e.ex("B2", "Multiple choice", "C", "Week 48 inpatients: 1,361.",
     "48주 입원환자는 몇 명이에요? A. 930명 · B. 1,738명 · C. 1,361명", size=20, gap=7)
e.ex("B2", "Multiple choice", "A", "Inpatients rose from week 42 to 49.",
     "42주부터 49주까지 입원환자는 어떻게 됐어요? A. 늘었어요 · B. 줄었어요 · C. 같아요", size=20, gap=7)
e.ex("B2", "Multiple choice", "C", "Week 49 is 1,297 above week 42.",
     "49주는 42주보다 몇 명 많아요? A. 897명 · B. 1,738명 · C. 1,297명", size=20, gap=7)
e.head("B　이해", 25)
e.glossline("Read the page 6 article and choose the correct answer.")
e.ex("B2", "Multiple choice", "B", "Over-65s are 68.4% of inpatients.",
     "입원환자 중 65세 이상은 몇 %예요? A. 54.1% · B. 68.4% · C. 77.3%", size=20, gap=7)
e.ex("B2", "Multiple choice", "A", "ILI rate: 54.1 per 1,000 outpatients.",
     "의사환자 분율은 1,000명당 몇 명이에요? A. 54.1명 · B. 125.9명 · C. 100.3명", size=20, gap=7)
e.ex("B2", "Multiple choice", "A", "Ages 7–12 are highest, at 125.9.",
     "의사환자 분율이 가장 높은 나이는 몇 살이에요? A. 7~12세 · B. 13~18세 · C. 65세 이상", size=20, gap=7)
e.ex("B2", "Multiple choice", "B", "86 positive-death reports.",
     "양성 사망 신고는 몇 건이에요? A. 47건 · B. 86건 · C. 223건", size=20, gap=7)
e.ex("B2", "Multiple choice", "A", "Over-65 vaccination rate: 77.3%.",
     "65세 이상 접종률은 몇 %예요? A. 77.3% · B. 65.6% · C. 68.4%", size=20, gap=7)
e.head("C　말 넣기", 25)
e.glossline("Fill in the blank with a suitable word.")
e.ex("B2", "Sentence completion", "1,738", "Week 49 inpatients: 1,738.",
     "49주 입원환자는 ___명이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B2", "Sentence completion", "223", "223 sentinel hospitals.",
     "표본감시 의료기관은 ___곳이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B2", "Sentence completion", "54.1", "ILI rate: 54.1 per 1,000 outpatients.",
     "의사환자 분율은 1,000명당 ___명이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B2", "Sentence completion", "7", "The ILI rate rose for 7 straight weeks.",
     "의사환자 분율은 ___주 연속 늘었어요.", instr="Fill in the blank", size=20, gap=7)
e.head("D　맞다 틀리다", 25)
e.glossline("If the sentence is right, choose 맞다; if it is wrong, choose 틀리다.")
e.ex("B2", "True or false", "틀리다", "1,738 is below the 1,956 of January 2020, week 2.",
     "49주 입원환자는 2020년 1월 2주보다 많아요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "True or false", "맞다", "Above twice last season’s peak of 708.",
     "49주 입원환자는 지난 절기 정점의 두 배를 넘어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "True or false", "맞다", "Cases confirmed within 30 days before death.",
     "사망 신고는 사망 전 30일 안에 확진된 사례를 세요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "True or false", "틀리다", "Children 65.6%, below over-65s at 77.3%.",
     "어린이 접종률은 65세 이상보다 높아요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-gipi.svg")
print("P6 saved, exercises so far:", len(REG))
