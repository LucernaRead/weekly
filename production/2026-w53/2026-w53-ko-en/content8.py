# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-en/svg"
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("시험과 답　Test and answers", "Lucerna", "제8면　이번 주의 큰 시험 + 모든 답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　이번 주 연표", 21, OLIVE, 5)
f.ex("B1", "Cloze choice", "A", "MBC Entertainment Awards, Dec 29",
     "MBC 방송연예대상은 12월 ___일이에요. (A. 29 · B. 30)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "SBS Entertainment Awards, Dec 30",
     "SBS 연예대상은 12월 ___일이에요. (A. 30 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "B", "New Year's Eve, Dec 31",
     "제야는 12월 ___일이에요. (A. 30 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "New Year's Day, Jan 1",
     "신정은 1월 ___일이에요. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "Last day of the break, Jan 3",
     "사흘 연휴 마지막 날은 1월 ___일이에요. (A. 3 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "SBS Gayo Daejeon day one, Dec 24",
     "SBS 가요대전 첫날은 12월 ___일이에요. (A. 24 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "New Year basketball, Dec 31",
     "농구영신은 12월 ___일 밤이에요. (A. 31 · B. 30)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "Simplified settlement service opens Jan 15",
     "간소화 서비스는 1월 ___일에 열려요. (A. 15 · B. 19)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "Dec 31 is a Thursday",
     "12월 31일은 무슨 요일이에요? A. 목요일 · B. 금요일 · C. 일요일", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "37 acts at Gayo Daejejeon",
     "가요대제전 출연은 몇 팀이에요? A. 44팀 · B. 37팀 · C. 6팀", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "Bosingak bell: 33 strikes",
     "보신각 종은 몇 번 울려요? A. 33번 · B. 12번 · C. 28번", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "Minimum wage 10,700 won an hour",
     "최저임금은 시간급 얼마예요? A. 10,700원 · B. 10,320원 · C. 59,000원", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "Tteokguk belongs to Lunar New Year",
     "떡국의 본자리는 언제예요? A. 설날 · B. 신정 · C. 동지", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "Record-keeping differs by person",
     "기록 방식은 어때요? A. 모두 같아요 · B. 사람마다 달라요 · C. 종이만 돼요", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "Week 50: 48.6 suspected patients per 1,000",
     "50주 독감 의사환자는 1,000명당 몇 명이에요? A. 48.6명 · B. 54.1명 · C. 20.1명", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "2027 is the year of the red sheep",
     "2027년은 무슨 해예요? A. 붉은 말의 해 · B. 붉은 양의 해 · C. 푸른 용의 해", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("서연이는 청년이에요. 화요일 밤에는 방송연예대상을 봐요. 목요일 밤에는 종소리를 들어요. 금요일 아침에는 첫 해를 봐요. 일요일에는 새 다이어리에 계획을 써요. 서연이는 새해의 아침을 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "A", "Seoyeon watches the Entertainment Awards Tuesday night",
     "서연이는 화요일 밤에 무엇을 해요? A. 방송연예대상을 봐요 · B. 스키를 타요 · C. 시험을 봐요", size=13.8, gap=0)
f.ex("A2", "Multiple choice", "B", "Thursday night: listening to the bell",
     "목요일 밤에 서연이는 무엇을 해요? A. 김장을 해요 · B. 종소리를 들어요 · C. 학교에 가요", size=13.8, gap=0)
f.ex("A2", "Multiple choice", "A", "Friday morning: watching the first sun",
     "금요일 아침에 서연이는 무엇을 해요? A. 첫 해를 봐요 · B. 떡국을 먹어요 · C. 공연을 봐요", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "Sunday: plans in the new diary",
     "일요일에 서연이는 무엇을 해요? A. 종소리를 들어요 · B. 계획을 써요 · C. 농구를 봐요", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "Sentence building", "저는 목요일 밤에 종소리를 들어요.", "Word order: subject + time + object + verb",
     "저는 / 목요일 밤에 / 종소리를 / 들어요 → ___", instr="Sentence building", size=13.8, gap=0)
f.ex("A2", "Sentence building", "우리는 금요일 아침에 첫 해를 봐요.", "Word order: subject + time + object + verb",
     "우리는 / 금요일 아침에 / 첫 해를 / 봐요 → ___", instr="Sentence building", size=13.8, gap=0)
f.ex("B1", "Sentence building", "서연이는 일요일에 계획을 써요.", "Word order: subject + time + object + verb",
     "서연이는 / 일요일에 / 계획을 / 써요 → ___", instr="Sentence building", size=13.8, gap=0)
f.ex("B1", "Sentence building", "연휴는 금요일부터 일요일까지예요.", "Period: -부터 -까지",
     "연휴는 / 금요일부터 / 일요일까지예요 → ___", instr="Sentence building", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "Translation", "On Thursday night, December 31, the Bosingak bell rings.", "Compare page 1",
     "12월 31일 목요일 밤, 보신각 종이 울려요. → ___", instr="Translation", size=13.8, gap=0)
f.ex("A2", "Translation", "Tteokguk's true home is Lunar New Year.", "Compare page 2",
     "떡국의 본자리는 설날이에요. → ___", instr="Translation", size=13.8, gap=0)
f.ex("B1", "Translation", "Welcoming the new year at the basketball arena.", "Compare page 4",
     "농구장에서 새해를 맞아요. → ___", instr="Translation", size=13.8, gap=0)
f.ex("B2", "Translation", "금요일부터 일요일까지 사흘 연휴예요.", "From the page-1 headline",
     "From Friday to Sunday is a three-day break. → ___", instr="Translation", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "Vocabulary matching",
            ["제야", "해맞이", "가요대제전", "다이어리"],
            ["새해 첫 장을 여는 기록이에요",
             "한 해의 마지막 밤이에요",
             "첫 해를 보는 일이에요",
             "12월 31일, 37팀이 나와요"],
            ["b", "c", "d", "a"],
            ["제야 = last night of the year, b", "해맞이 = watching the first sun, c", "가요대제전 = Dec 31, 37 acts, d", "다이어리 = record on the year's first page, a"],
            instr="Match the pairs")
f.head("G　학교에서", 21, OLIVE, 5)
f.ex("B1", "Cloze choice", "A", "Thursday night, the bell",
     "— 목요일 밤에 무엇을 해요? — ___를 들어요. (A. 종소리 · B. 떡국)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "New Year's Day, Jan 1",
     "— 신정은 언제예요? — 1월 ___일이에요. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "37 acts at Gayo Daejejeon",
     "— 가요대제전에는 몇 팀이 나와요? — ___팀이에요. (A. 37 · B. 44)", size=13.8, gap=0, bw=334)
f.ex("B1", "Cloze choice", "A", "New Year's Eve is Thursday",
     "— 제야는 무슨 요일이에요? — ___이에요. (A. 목요일 · B. 금요일)", size=13.8, gap=0)
f.ex("B1", "Cloze choice", "A", "A three-day break",
     "— 연휴는 며칠이에요? — ___일이에요. (A. 3 · B. 2)", size=13.8, gap=0, bw=354)
f.head("H　써 보기", 21, OLIVE, 5)
MODELO = ("1월 1일 금요일은 천천히 시작해요. "
          "아침에는 가족과 함께 첫 해를 봐요. "
          "점심에는 따뜻한 음식을 먹고 이야기를 나눠요. "
          "오후에는 새 다이어리 첫 장에 계획을 써요. "
          "저녁에는 집에서 공연 방송을 봐요. "
          "밤에는 동네를 천천히 산책해요. 종소리가 아직 귀에 남아 있어요. "
          "새해 첫날은 조용하고 따뜻해요. 올해는 매일 한국어로 두 문장 쓰고 싶어요. 작은 계획부터 천천히 지켜 가고 싶어요.")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"쓰기 문제예요 (정답은 하나가 아니에요). 아래에 {NCHARS}자의 예가 있어요.")
f.ex("B1", "Writing", "(open task; model below)", f"Model in section H ({NCHARS} characters)",
     "「나의 새해 계획」에 대해 150~200자로 쓰세요. 종소리, 첫 해, 다이어리 중에서 하나를 고르세요.", instr="Writing", size=13.8, gap=0)
f.para("예: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

pix, piy = COLX[3], f.y + 16
image(p, "ski.jpg", pix, piy, CW, 220)
cy8 = caption(p, pix, piy + 220, CW,
        "용평리조트의 스키 슬로프. 겨울 스포츠의 계절이에요. 2013년 3월에 찍은 사진이에요.",
        "사진: Kalatpadai — CC0 (Wikimedia Commons) · 자료 사진")
print("P8 photo ends", cy8, "flow ended col", f.ci, "y", f.y)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "답　Answers — by page; find your number", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "One-line note per question　✓ marks the model-writing task", 19.5, "sans", False, GREY, anchor="end")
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
        # CJK layering: answer notes are Chinese explanation -> sans (SC face)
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
