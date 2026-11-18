# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 시험과 답 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("시험과 답　Toets en antwoorden", "Lucerna", "제8면　이번 주의 큰 시험 + 모든 답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　이번 주 연표", 21, OLIVE, 5)
f.ex("B1", "gatentekst", "A", "Het examen geschiedenis is zaterdag 28 nov.",
     "한능검은 11월 ___일이에요. (A. 28 · B. 24)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Het Seoul Autumn Festa eindigt op 29 nov.",
     "서울어텀페스타는 11월 ___일까지예요. (A. 29 · B. 22)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Beste kimjangdag van Seoul: 30 nov.",
     "서울 김장 적기는 11월 ___일이에요. (A. 30 · B. 27)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Unfold X begint op 26 nov.",
     "언폴드엑스는 11월 ___일에 시작돼요. (A. 26 · B. 20)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Speelronde 37 van de K League, 28–29 nov.",
     "K리그 37라운드는 11월 ___~29일이에요. (A. 28 · B. 21)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Kimjang voor vier: 199.456 won",
     "김장비용은 4인 가족 기준 ___원이에요. (A. 199,456 · B. 219,071)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "20 koolkoppen: 54.980 won",
     "배추 20포기는 ___원이에요. (A. 54,980 · B. 74,800)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Kandidaten dit jaar: 551.864",
     "올해 수험생은 ___명이에요. (A. 551,864 · B. 1,312)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "meerkeuze", "A", "Kandidaten dit jaar: 551.864",
     "올해 수험생은 몇 명이에요? A. 551,864명 · B. 1,312명 · C. 3,271명", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "Het examen geschiedenis: 50 vragen in 80 minuten",
     "한능검은 몇 분 동안 몇 문항을 풀어요? A. 70분 40문항 · B. 80분 50문항 · C. 90분 60문항", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "Waargenomen piek op de Naejangsan: 6 nov.",
     "내장산 기상청 관측 절정은 언제였어요? A. 11월 6일 · B. 11월 4일 · C. 11월 11일", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "Waargenomen piek op de Duryunsan: 9 nov.",
     "두륜산 기상청 관측 절정은 언제였어요? A. 11월 4일 · B. 11월 9일 · C. 11월 6일", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "Seoul–Daejeon, 28 nov., 14 uur",
     "서울과 대전은 언제 만나요? A. 11월 29일 · B. 11월 28일 · C. 12월 6일", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "Een smartbril opzetten is al fraude",
     "스마트안경을 착용만 하면 어떻게 돼요? A. 시험에 활용한 것으로 간주돼요 · B. 괜찮아요 · C. 경고만 받아요", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "De vismarkt duurt tot 29 nov.",
     "수산대전은 언제까지예요? A. 11월 29일까지 · B. 12월 2일까지 · C. 12월 6일까지", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "B", "De periode van brandpreventie eindigt op 15 dec.",
     "산불조심기간은 언제까지예요? A. 11월 9일까지 · B. 12월 15일까지 · C. 11월 19일까지", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("민준이는 수험생이에요. 수능이 끝난 뒤에는 공연을 봐요. 토요일에는 한능검 시험을 봐요. 일요일에는 가족과 김치를 나눠 먹어요. 서울 김장 적기는 11월 30일이에요. 민준이는 한국사를 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "meerkeuze", "B", "Minjun doet zaterdag het examen geschiedenis",
     "민준이는 토요일에 무엇을 해요? A. 단풍을 봐요 · B. 한능검 시험을 봐요 · C. 수능을 봐요", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "Gaat na het CSAT naar een voorstelling",
     "수능이 끝난 뒤에 민준이는 무엇을 해요? A. 공연을 봐요 · B. 야구를 봐요 · C. 김치를 담가요", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "B", "Hij deelt zondag kimchi met zijn familie",
     "일요일에 민준이는 무엇을 해요? A. 시험을 봐요 · B. 가족과 김치를 나눠 먹어요 · C. 단풍을 봐요", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "C", "Beste kimjangdag van Seoul: 30 nov.",
     "서울 김장 적기는 언제예요? A. 11월 27일 · B. 12월 2일 · C. 11월 30일", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "zinnen bouwen", "저는 토요일에 한능검을 봐요.", "Woordvolgorde: onderwerp + tijd + object + werkwoord",
     "저는 / 토요일에 / 한능검을 / 봐요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("A2", "zinnen bouwen", "우리는 김치를 나눠 먹어요.", "Onderwerp + lijdend voorwerp + werkwoord",
     "우리는 / 김치를 / 나눠 먹어요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "zinnen bouwen", "민준이는 한국사를 좋아해요.", "좋아하다 = leuk vinden",
     "민준이는 / 한국사를 / 좋아해요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "zinnen bouwen", "수험생은 도서관에서 공부해요.", "Gebruik 「에서」 voor de plaats van een handeling",
     "수험생은 / 도서관에서 / 공부해요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "vertaling", "Op 28 nov. is het examen geschiedenis.", "Zie pagina 2",
     "11월 28일은 한능검이에요. → ___", instr="Vertalen", size=13.8, gap=0)
f.ex("A2", "vertaling", "Seoul stelde de titel vroeg veilig.", "Zie pagina 4",
     "서울이 조기 우승했어요. → ___", instr="Vertalen", size=13.8, gap=0)
f.ex("B1", "vertaling", "11월 30일은 서울 김장 적기예요.", "Zie pagina 2",
     "30 nov. is de beste kimjangdag van Seoul. → ___", instr="Vertalen", size=13.8, gap=0)
f.ex("B2", "vertaling", "일요일에는 가족과 김치를 나눠 먹어요.", "Zie deel C op pagina 8",
     "Op zondag deel ik kimchi met mijn familie. → ___", instr="Vertalen", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "combineren",
            ["한능검", "김장철", "적기", "공정성"],
            ["김장을 담그는 계절",
             "한국사능력검정시험의 줄임말",
             "시험이 공정하다는 것",
             "무엇을 하기에 가장 좋은 때"],
            ["b", "a", "d", "c"],
            ["한능검 = afkorting van het examen geschiedenis b", "김장철 = kimjangtijd a", "적기 = het beste moment om iets te doen d", "공정성 = eerlijkheid bij examens c"],
            instr="Woord en betekenis")
f.head("G　도서관에서", 21, OLIVE, 5)
f.ex("B1", "gatentekst", "A", "Doet zaterdag het examen geschiedenis",
     "— 토요일에 무엇을 해요? — ___을 봐요. (A. 한능검 · B. 수능)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Beste kimjangdag van Seoul: 30 nov.",
     "— 서울 김장 적기는 언제예요? — 11월 ___일이에요. (A. 30 · B. 27)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Uitslagen van het examen geschiedenis op 11 dec.",
     "— 한능검 결과는 언제 나와요? — 12월 ___일에 나와요. (A. 11 · B. 28)", size=13.8, gap=0, bw=334)
f.ex("B1", "gatentekst", "A", "Kimjang voor vier: 199.456 won",
     "— 김장비용은 얼마예요? — ___원이에요. (A. 199,456 · B. 219,071)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Waargenomen piek op de Naejangsan: 6 nov.",
     "— 내장산 관측 절정은 언제였어요? — 11월 ___일이었어요. (A. 6 · B. 4)", size=13.8, gap=0, bw=354)
f.head("H　써 보기", 21, OLIVE, 5)
MODELO = ("수능이 끝난 뒤의 하루는 늦게 시작해요. "
          "아침에는 푹 자고 천천히 일어나요. "
          "점심에는 친구와 만나 맛있는 것을 먹어요. "
          "오후에는 공연을 보러 가요. "
          "공연장에서 가을 노래를 들으면 마음이 가벼워져요. "
          "저녁에는 가족과 함께 김치를 나눠 먹어요. "
          "김장철이라 집에는 갓 담근 김치가 있어요. "
          "토요일에는 한능검 시험을 준비해요. "
          "한국사 기출문제를 풀어 보면 시간이 빨리 가요. "
          "수능이 끝난 뒤의 하루는 쉬는 날이에요.")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"쓰기 문제예요 (정답은 하나가 아니에요). 아래에 {NCHARS}자의 예가 있어요.")
f.ex("B1", "schrijven", "(open opdracht — modeltekst hieronder)", f"Modeltekst in deel H op deze pagina ({NCHARS} tekens)",
     "「수능이 끝난 뒤의 하루」에 대해 150~200자로 쓰세요. 공연, 친구, 김장 중에서 하나를 고르세요.", instr="Schrijven", size=13.8, gap=0)
f.para("예: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

# ---- P8 photo (P8 gets a PD image) ----
pix, piy = COLX[3], f.y + 16
image(p, "kimchi-making.jpg", pix, piy, CW, 220)
cy8 = caption(p, pix, piy + 220, CW,
        "김치를 담그는 손. 김장철에 찍은 사진이에요.",
        "사진: Anattadairy — CC0 (Wikimedia Commons) · 자료 사진")
print("P8 photo ends", cy8, "flow ended col", f.ci, "y", f.y)

# ================= 답 =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "답　Antwoorden — per pagina gerangschikt; zoek je nummer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Elke opgave heeft een korte Nederlandse toelichting　✓ markeert de modeltekst", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제{pg}면 —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "schrijven":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.3, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-siheom.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model chars:", NCHARS)
