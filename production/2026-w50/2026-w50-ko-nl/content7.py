# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 말 공부 (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("말 공부　Taal", "Lucerna", "언어 포커스　세 가지 레벨, 세 가지 주제　Drie niveaus, drie thema’s")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　'부터'와 '까지'", 24)
a.para("서울윈터페스티벌은 12월 11일부터 내년 1월 31일까지 열려요. 서울라이트 광화문은 12월 11일부터 내년 1월 10일까지 열려요. 광화문 마켓도 같은 기간에 열려요. '부터'는 시작, '까지'는 끝을 말해요.", 21.5)
a.para("언폴드엑스는 11월 26일부터 12월 9일까지 열리고 있어요. 기간을 말할 때는 '부터'와 '까지'를 함께 써요.", 21.5)
a.glossline("부터 = van · 까지 = tot · 기간 = periode.")
a.ex("A2", "invullen", "부터", "«Van… tot…» zeg je met «부터»",
     "서울윈터페스티벌은 12월 11일 ___ 내년 1월 31일까지 열려요.", instr="Invullen", size=20.5, gap=10)
a.ex("A2", "meerkeuze", "A", "Het festival begint op 11 december",
     "맞는 말은 어느 것이에요? A. 12월 11일부터 열려요 · B. 12월 11일까지 열려요 · C. 12월 9일에 열려요", size=20.5, gap=10)
a.ex("A2", "invullen", "9", "Unfold X tot 9 december",
     "언폴드엑스는 11월 26일부터 12월 ___일까지 열리고 있어요.", instr="Invullen", size=20.5, gap=10)
a.ex("A2", "meerkeuze", "A", "Seoul Light Gwanghwamun tot 10 januari volgend jaar",
     "서울라이트 광화문은 언제까지예요? A. 내년 1월 10일까지 · B. 내년 1월 31일까지 · C. 12월 9일까지", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　'예정'과 '결과' 나누기", 24)
b.para("예정과 결과를 나눠야 해요. 예정은 아직 일어나지 않은 일, 결과는 끝난 뒤에 나온 일이에요. 오크밸리 개장은 12월 11일 예정이에요. 아직 열리지 않았어요. K리그 최종전 결과는 경기가 끝난 뒤에 나와요.", 21.5)
b.para("그리고 '발표'와 '결과'도 나눠야 해요. 발표는 미리 정한 날짜에 알리는 일, 결과는 경기가 끝난 뒤에 나온 점수예요. 수능 성적은 12월 11일에 발표돼요. 아직 나오지 않은 결과를 예상으로 채우면 안 돼요. (6면)", 21.5)
b.glossline("예정 = gepland · 결과 = resultaat · 채우다 = invullen.")
b.ex("B1", "invullen", "예정", "Gepland ≠ resultaat (pagina 6)",
     "아직 일어나지 않은 일은 ___이라고 해요.", instr="Invullen", size=20.5, gap=10)
b.ex("B1", "meerkeuze", "A", "De resultaten komen op 11 december",
     "수능 성적은 언제 나와요? A. 12월 11일 · B. 12월 1일 · C. 11월 30일", size=20.5, gap=10)
b.ex("B1", "invullen", "결과", "Het resultaat komt pas na de wedstrijd",
     "K리그 ___는 경기가 끝난 뒤에 나와요.", instr="Invullen", size=20.5, gap=10)
b.ex("B1", "meerkeuze", "B", "Aankondiging en resultaat moet je uit elkaar houden",
     "발표와 결과를 읽을 때 먼저 할 일은 뭐예요? A. 날짜만 보기 · B. 발표인지 결과인지 나누기 · C. 사진 보기", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　'목표'와 '예정' 나누기", 24)
c.para("목표와 예정도 나눠야 해요. 목표는 바라는 날짜, 예정은 정해진 날짜에 가까워요. 곤지암 개장은 12월 둘째 주가 목표예요. 아직 날짜가 정해지지 않았어요. 오크밸리 개장은 12월 11일 예정이에요. 날짜가 정해져 있어요.", 21.5)
c.para("날씨와 제설에 따라 개장일이 달라질 수 있어요. 그래서 '목표'라고 써요. 확정된 날짜면 '예정'이라고 써요. 두 말을 나누면 뉴스를 바르게 읽을 수 있어요.", 21.5)
c.glossline("목표 = streefdoel · 바라다 = hopen, wensen · 달라지다 = veranderen.")
c.ex("B2", "invullen", "목표", "Opening Gonjiam: 2e week december, streefdoel",
     "곤지암 개장은 12월 둘째 주가 ___예요.", instr="Invullen", size=20.5, gap=10)
c.ex("B2", "meerkeuze", "A", "De opening van Oak Valley staat gepland op 11 december",
     "오크밸리 개장은 뭐예요? A. 12월 11일 예정 · B. 12월 둘째 주 목표 · C. 12월 4일 목표", size=20.5, gap=10)
c.ex("B2", "invullen", "목표", "Als de datum niet vaststaat, schrijf je «목표»",
     "아직 날짜가 정해지지 않았으면 ___라고 써요.", instr="Invullen", size=20.5, gap=10)
c.ex("B2", "meerkeuze", "B", "«Gepland» ligt dicht bij een vastgestelde datum",
     "맞는 말은 어느 것이에요? A. 목표는 정해진 날짜예요 · B. 예정은 정해진 날짜에 가까워요 · C. 목표와 예정은 같은 말이에요", size=20.5, gap=10)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「12월11일에 만나요」", "→ 띄어 써요: '12월 11일에 만나요'.", "«12월 11일» schrijf je met een spatie."),
    ("「개장를 해요」", "→ 받침이 있으면 '을'을 써요: '개장을 해요'.", "Met een eindmedeklinker gebruik je «을»."),
    ("「겨울는 추워요」", "→ 받침이 있으면 '은'을 써요: '겨울은 추워요'.", "Met een eindmedeklinker gebruik je «은»."),
    ("「성적표을 받아요」", "→ 받침이 있으면 '을'을 써요: '성적표를 받아요'.", "Met een eindmedeklinker gebruik je «을»."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44 - 80 if errs.index(r) == 1 else CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "실수 병원　Foutenkliniek", 23, "sans", True, OLIVE)
yy3 += 54
for i, (wrong, right, cn) in enumerate(errs):
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44 - 80 if i == 1 else CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「~할 수 있다」 — '갑자기 추워질 수 있어요.' 날씨가 달라질 때 쓰는 틀이에요. 물어볼 때는 '~할 수 있어요?'라고 해요."
wcn = "Structuur: «kunnen ~». Vraag: «~할 수 있어요?»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "이번 주의 틀　Weekstructuur", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「안녕하세요. 저는 민준이에요. 금요일에는 성적표를 받아요. 저녁에는 가족과 함께 윈터페스티벌에 가요. 불빛을 보고 싶어요.」 — 독자 편지의 예"
lcn = "Voorbeeldbrief van de redactie, geen echte brief."
lko = "알려요: 이 편지는 편집부가 쓴 예예요. 독자 편지와 8면 쓰기 우수작은 아직 오지 않았어요. VOL.8로 이어져요."
lcn2 = "Opmerking: vóór de deadline kwamen geen echte brieven en geen uitmuntende opstellen van pagina 8 binnen; we plaatsen het voorbeeld en schuiven door naar VOL.8."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 12 + len(wrap(lko, "serif", False, 20.5, 340)) * 29 + 12 + len(wrap(lcn2, "sans", False, 20, CW - 44)) * 29 + 66
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "독자의 편지　Brieven van lezers", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lko, 20.5, "serif", False, INK, 340, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn2, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- kimchi-making photo (P7 gets a PD image) ----
iy7 = 1180
image(p, "kimchi-making2.jpg", MX, iy7, span_x(0, 3)[1], 380)
cy7 = caption(p, MX, iy7 + 380, span_x(0, 3)[1],
        "김치를 담그는 손. 김장철에 찍은 사진이에요. 김장 이야기는 2면에 있어요.",
        "사진: Anattadairy — CC0 (Wikimedia Commons) · 자료 사진")
print("P7 photo ends", cy7)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "이번 주의 문장　De zinnen van de week (letterlijk uit de artikelen)", 27, "sans", True, OLIVE)
quotes = [
    ("「네 가지 소식이 한 번에 와요」", "Vier berichten komen tegelijk.", "1면"),
    ("「한능검 결과도 같은 날 나와요」", "Ook de resultaten van het Koreaans geschiedenisexamen komen diezelfde dag.", "1면"),
    ("「전망일은 확정일이 아니에요」", "Een voorspelde dag is geen vaste dag.", "2면"),
    ("「서울의 밤에 불빛이 켜져요」", "De nachten van Seoel lichten op.", "3면"),
    ("「FC서울은 이미 일곱 번째 우승을 확정했어요」", "FC Seoel heeft de zevende titel al binnen.", "4면"),
    ("「인기상 수상자는 11월 5일에 정해졌어요」", "De winnaars van de populariteitsprijs werden op 5 november bepaald.", "5면"),
    ("「확률은 한 달 평균의 범주예요」", "Een kans is een maandgemiddelde.", "6면"),
    ("「예정과 결과를 나눠야 해요」", "Gepland en resultaat moet je uit elkaar houden.", "7면"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 124
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 124 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "다음 주　Volgende week (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "다음 주에는 서울광장 스케이트장 개장 소식을 전해요. 12월 18일에 열려요. 12월 16일에 개봉하는 영화 두 편과 12월 24일과 25일의 SBS 가요대전 소식도 실어요. 성탄절 이야기도 있어요. 여러분의 편지와 8면 쓰기 우수작도 기다려요. 기대해 주세요!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-mal.svg")
print("P7 saved, exercises so far:", len(REG))
