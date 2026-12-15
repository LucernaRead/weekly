# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("시험과 답　Test and answers", "Lucerna", "제8면　이번 주의 큰 시험 + 모든 답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　이번 주 연표", 21, OLIVE, 5)
f.ex("B1", "Cloze choice", "A", "Dongji is December 22.",
     "동지는 12월 ___일이에요. (A. 22 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "First night: December 24.",
     "가요대전 첫날은 12월 ___일이에요. (A. 24 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "B", "Christmas Day: December 25.",
     "성탄절은 12월 ___일이에요. (A. 24 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "The KBS Entertainment Awards are December 26.",
     "KBS 연예대상은 12월 ___일이에요. (A. 26 · B. 27)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "Last day of the break: December 27.",
     "사흘 연휴 마지막 날은 12월 ___일이에요. (A. 27 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "Second leg: December 12.",
     "광주 승강 2차전은 12월 ___일이었어요. (A. 12 · B. 9)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "The rink opened December 18.",
     "스케이트장은 12월 ___일에 개장했어요. (A. 18 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "Week 49 figures came out December 11.",
     "독감 49주 수치는 12월 ___일에 발표됐어요. (A. 11 · B. 5)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "Christmas is on a Friday this year.",
     "올해 크리스마스는 무슨 요일이에요? A. 금요일 · B. 목요일 · C. 일요일", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "44 acts in all.",
     "가요대전 출연은 몇 팀이에요? A. 30팀 · B. 44팀 · C. 6팀", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "Gwangju stayed up 3–2 on aggregate.",
     "광주 두 경기 합계는 몇 대 몇이에요? A. 3대 2 · B. 2대 1 · C. 1대 1", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "Week 49 flu inpatients: 1,738.",
     "49주 독감 입원환자는 몇 명이에요? A. 1,738명 · B. 708명 · C. 54.1명", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "Red-bean porridge is eaten this Dongji.",
     "올해 동지에는 무엇을 먹어요? A. 팥죽 · B. 떡국 · C. 케이크", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "Winter break starts on different dates.",
     "겨울방학 시작 날은 어때요? A. 전국 공통 · B. 학교마다 달라요 · C. 12월 25일", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "ILI rate: 54.1 per 1,000 outpatients.",
     "독감 의사환자 분율은 1,000명당 몇 명이에요? A. 54.1명 · B. 48.2명 · C. 125.9명", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "An Yu-jin hosts for the fifth year.",
     "안유진은 몇 해째 가요대전 진행을 맡아요? A. 첫해 · B. 다섯 해째 · C. 열 해째", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("하은이는 청년이에요. 화요일에는 동지 팥죽을 먹어요. 목요일 밤에는 가요대전을 봐요. 금요일에는 가족과 크리스마스 케이크를 먹어요. 일요일에는 집에서 드라마를 몰아봐요. 하은이는 겨울밤의 불빛을 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "A", "Haeun eats Dongji porridge on Tuesday.",
     "하은이는 화요일에 무엇을 해요? A. 팥죽을 먹어요 · B. 스키를 타요 · C. 시험을 봐요", size=13.8, gap=0)
f.ex("A2", "Multiple choice", "B", "She watches the Gayo Daejeon Thursday night.",
     "목요일 밤에 하은이는 무엇을 해요? A. 김장을 해요 · B. 가요대전을 봐요 · C. 학교에 가요", size=13.8, gap=0)
f.ex("A2", "Multiple choice", "A", "Christmas cake with family on Friday.",
     "금요일에 하은이는 무엇을 해요? A. 케이크를 먹어요 · B. 팥죽을 먹어요 · C. 드라마를 봐요", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "Binge-watching at home on Sunday.",
     "일요일에 하은이는 무엇을 해요? A. 가요대전을 봐요 · B. 드라마를 몰아봐요 · C. 스케이트장을 타요", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "Sentence building", "저는 금요일에 케이크를 먹어요.", "Order: subject + time + object + verb.",
     "저는 / 금요일에 / 케이크를 / 먹어요 → ___", instr="Sentence building", size=13.8, gap=0)
f.ex("A2", "Sentence building", "우리는 화요일에 팥죽을 먹어요.", "Order: subject + time + object + verb.",
     "우리는 / 화요일에 / 팥죽을 / 먹어요 → ___", instr="Sentence building", size=13.8, gap=0)
f.ex("B1", "Sentence building", "하은이는 목요일 밤에 가요대전을 봐요.", "Order: subject + time + object + verb.",
     "하은이는 / 목요일 밤에 / 가요대전을 / 봐요 → ___", instr="Sentence building", size=13.8, gap=0)
f.ex("B1", "Sentence building", "연휴는 금요일부터 일요일까지예요.", "Use -부터 -까지 for a period.",
     "연휴는 / 금요일부터 / 일요일까지예요 → ___", instr="Sentence building", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "Translation", "Christmas is on a Friday this year.", "See page 1",
     "올해 크리스마스는 금요일이에요. → ___", instr="Translation", size=13.8, gap=0)
f.ex("A2", "Translation", "This is a year for eating red-bean porridge.", "See page 2",
     "올해는 팥죽을 먹는 해예요. → ___", instr="Translation", size=13.8, gap=0)
f.ex("B1", "Translation", "The Gayo Daejeon runs for two days for the first time.", "See page 3",
     "가요대전이 처음으로 이틀 동안 열려요. → ___", instr="Translation", size=13.8, gap=0)
f.ex("B2", "Translation", "금요일부터 일요일까지 사흘 연휴예요.", "See the page 1 headline",
     "From Friday to Sunday is a three-day break. → ___", instr="Translation", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "Vocabulary matching",
            ["연휴", "동지", "가요대전", "팥죽"],
            ["새알심이 들어 있어요",
             "쉬는 날이 이어지는 기간이에요",
             "밤이 가장 긴 날이에요",
             "처음으로 이틀 동안 열려요"],
            ["b", "c", "d", "a"],
            ["연휴 = a run of days off b", "동지 = the longest night c", "가요대전 = two nights for the first time d", "팥죽 = with rice balls in it a"],
            instr="Match the pairs")
f.head("G　학교에서", 21, OLIVE, 5)
f.ex("B1", "Cloze choice", "A", "Cake on Friday.",
     "— 금요일에 무엇을 해요? — ___를 먹어요. (A. 케이크 · B. 팥죽)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "Dongji is December 22.",
     "— 동지는 언제예요? — 12월 ___일이에요. (A. 22 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "44 Gayo Daejeon acts.",
     "— 가요대전에는 몇 팀이 나와요? — ___팀이에요. (A. 44 · B. 30)", size=13.8, gap=0, bw=334)
f.ex("B1", "Cloze choice", "A", "Christmas Day is Friday.",
     "— 크리스마스는 무슨 요일이에요? — ___이에요. (A. 금요일 · B. 화요일)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "A three-day break.",
     "— 연휴는 며칠이에요? — ___일이에요. (A. 3 · B. 2)", size=13.8, gap=0, bw=354)
f.head("H　써 보기", 21, OLIVE, 5)
MODELO = ("12월 25일 금요일은 천천히 시작해요. "
          "아침에는 가족과 함께 따뜻한 음료를 마셔요. "
          "점심에는 케이크를 먹고 이야기를 나눠요. "
          "오후에는 광화문 마켓에 가서 불빛을 봐요. "
          "저녁에는 집에서 가요대전을 봐요. "
          "밤에는 마스크를 쓰고 동네를 천천히 산책해요. 불빛이 예뻐서 사진을 찍어요. "
          "크리스마스 하루는 따뜻하고 즐거워요. 내년 크리스마스에도 가족과 함께하고 싶어요.")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"A writing task (there is no single right answer). A {NCHARS}-character example is below.")
f.ex("B1", "Writing", "(open task; model below)", f"Model in section H on this page ({NCHARS} characters)",
     "「나의 크리스마스 계획」에 대해 150~200자로 쓰세요. 팥죽, 가요대전, 마켓 중에서 하나를 고르세요.", instr="Writing", size=13.8, gap=0)
f.para("예: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

pix, piy = COLX[3], f.y + 16
image(p, "ski.jpg", pix, piy, CW, 220)
cy8 = caption(p, pix, piy + 220, CW,
        "용평리조트의 스키 슬로프. 스키 시즌이 시작됐어요. 2013년 3월에 찍은 사진이에요.",
        "사진: Kalatpadai — CC0 (Wikimedia Commons) · 자료 사진")
print("P8 photo ends", cy8, "flow ended col", f.ci, "y", f.y)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "답　Answers — grouped by page; find your number", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "One short note per answer　✓ marks the model writing", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제{pg}면 —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Writing":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        # W52 CJK layering: answer notes are Chinese explanation -> sans (SC face)
        af.para(txt, 13.3, "sans", False, INK, 1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-siheom.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model chars:", NCHARS)
