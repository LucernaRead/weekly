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
f.ex("B1", "gatentekst", "A", "Beste kimjangdag van Seoul: 30 nov.",
     "서울 김장 적기는 11월 ___일이에요. (A. 30 · B. 27)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "CSAT-antwoorden vastgesteld op 1 december",
     "수능 정답은 12월 ___일에 확정돼요. (A. 11 · B. 1)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Unfold X begint op 26 nov.",
     "언폴드엑스는 11월 ___일에 시작돼요. (A. 26 · B. 20)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "Crayon Shin-chan-film in de bioscoop vanaf 3 december",
     "짱구 극장판은 12월 ___일에 개봉해요. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "K League-finale B, 5 december",
     "K리그 파이널B 최종전은 12월 ___일이에요. (A. 5 · B. 6)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "K League-finale A, 6 december",
     "K리그 파이널A 최종전은 12월 ___일이에요. (A. 5 · B. 6)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Kimjang voor vier: 199.456 won",
     "김장비용은 4인 가족 기준 ___원이에요. (A. 199,456 · B. 219,071)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "AAA dag 1: 5 december",
     "AAA 첫날은 12월 ___일이에요. (A. 4 · B. 5)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "meerkeuze", "A", "Kimjang voor vier: 199.456 won",
     "김장비용은 4인 가족 기준 얼마예요? A. 199,456원 · B. 219,071원 · C. 54,980원", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "Eén Chinese kool: 3.969 won",
     "배추 한 포기는 얼마예요? A. 2,038원 · B. 3,969원 · C. 19,025원", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "Garnalenpasta is duurder geworden",
     "새우젓 값은 어떻게 됐어요? A. 올랐어요 · B. 내렸어요 · C. 그대로예요", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "Shinsegae-kerstvideo tot 31 januari 2027",
     "신세계백화점 크리스마스 영상은 언제까지예요? A. 12월 25일 · B. 내년 1월 31일 · C. 12월 11일", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "De AAA vinden plaats in Kaohsiung",
     "AAA는 어디에서 열려요? A. 대만 가오슝 · B. 서울 · C. 오사카", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "Album van EXO-KASE: 7 nummers",
     "EXO-KASE의 앨범에는 노래가 몇 곡 있어요? A. 7곡 · B. 5곡 · C. 10곡", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "De eerste titel van Samsung in 12 jaar",
     "삼성의 한국시리즈 우승은 몇 년 만이에요? A. 12년 만 · B. 5년 만 · C. 7년 만", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "B", "CSAT-antwoorden vastgesteld op 1 december om 17.00 uur",
     "수능 정답은 몇 시에 확정돼요? A. 오전 10시 · B. 오후 5시 · C. 밤 12시", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("민준이는 청년이에요. 토요일에는 K리그 최종전을 봐요. 일요일에는 AAA 무대를 봐요. 월요일에는 가족과 김장을 도와요. 서울 김장 적기는 11월 30일이에요. 민준이는 크리스마스를 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "meerkeuze", "B", "Minjun kijkt zaterdag naar de K League-finale",
     "민준이는 토요일에 무엇을 해요? A. 김장을 도와요 · B. K리그 최종전을 봐요 · C. 수능을 봐요", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "Minjun kijkt zondag naar de AAA",
     "일요일에 민준이는 무엇을 해요? A. AAA 무대를 봐요 · B. 단풍을 봐요 · C. 김치를 담가요", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "B", "Minjun helpt zijn familie maandag kimchi te maken",
     "월요일에 민준이는 무엇을 해요? A. 시험을 봐요 · B. 가족과 김장을 도와요 · C. 스키를 타요", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "C", "Beste kimjangdag van Seoul: 30 nov.",
     "서울 김장 적기는 언제예요? A. 11월 27일 · B. 12월 2일 · C. 11월 30일", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "zinnen bouwen", "저는 토요일에 최종전을 봐요.", "Woordvolgorde: onderwerp + tijd + object + werkwoord",
     "저는 / 토요일에 / 최종전을 / 봐요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("A2", "zinnen bouwen", "우리는 김치를 나눠 먹어요.", "Onderwerp + lijdend voorwerp + werkwoord",
     "우리는 / 김치를 / 나눠 먹어요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "zinnen bouwen", "민준이는 AAA를 봐요.", "Onderwerp + lijdend voorwerp + werkwoord",
     "민준이는 / AAA를 / 봐요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "zinnen bouwen", "수험생은 12월 11일에 성적을 받아요.", "Voor het tijdstip van een handeling: 「에」",
     "수험생은 / 12월 11일에 / 성적을 / 받아요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "vertaling", "5 december is de finale van de K League.", "Zie pagina 4",
     "12월 5일은 K리그 최종전이에요. → ___", instr="Vertalen", size=13.8, gap=0)
f.ex("A2", "vertaling", "Seoul stelde de titel vroeg veilig.", "Zie pagina 4",
     "서울이 조기 우승했어요. → ___", instr="Vertalen", size=13.8, gap=0)
f.ex("B1", "vertaling", "11 december is de openingsdag van het Seoul Winter Festival.", "Zie pagina 3",
     "12월 11일은 서울윈터페스티벌 개막일이에요. → ___", instr="Vertalen", size=13.8, gap=0)
f.ex("B2", "vertaling", "일요일에는 가족과 김치를 나눠 먹어요.", "Zie vraag 134, deel D, pagina 8",
     "Op zondag deel ik kimchi met mijn familie. → ___", instr="Vertalen", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "combineren",
            ["최종전", "김장철", "정답", "크리스마스"],
            ["김장을 담그는 계절",
             "리그의 마지막 경기",
             "12월 25일의 축제",
             "12월 1일에 확정되는 것"],
            ["b", "a", "d", "c"],
            ["최종전 = de laatste wedstrijd van de competitie b", "김장철 = kimjangtijd a", "정답 = de antwoorden vastgesteld op 1 december d", "크리스마스 = het feest op 25 december c"],
            instr="Woord en betekenis")
f.head("G　도서관에서", 21, OLIVE, 5)
f.ex("B1", "gatentekst", "A", "Zaterdag naar de K League-finale kijken",
     "— 토요일에 무엇을 해요? — ___을 봐요. (A. 최종전 · B. 수능)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "Beste kimjangdag van Seoul: 30 nov.",
     "— 서울 김장 적기는 언제예요? — 11월 ___일이에요. (A. 27 · B. 30)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "CSAT-antwoorden vastgesteld op 1 december",
     "— 수능 정답은 언제 확정돼요? — 12월 ___일에 확정돼요. (A. 1 · B. 11)", size=13.8, gap=0, bw=334)
f.ex("B1", "gatentekst", "B", "Kimjang voor vier: 199.456 won",
     "— 김장비용은 얼마예요? — ___원이에요. (A. 219,071 · B. 199,456)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "De AAA vinden plaats in Kaohsiung",
     "— AAA는 어디에서 열려요? — 대만 ___에서 열려요. (A. 가오슝 · B. 서울)", size=13.8, gap=0, bw=354)
f.head("H　써 보기", 21, OLIVE, 5)
MODELO = ("12월 첫 주 토요일은 일찍 시작해요. "
          "아침에는 김장김치와 밥을 먹어요. 김장김치가 맛있어요. "
          "점심에는 친구와 만나 따뜻한 음료를 마셔요. "
          "오후에는 백화점 앞 크리스마스 트리를 보러 가요. "
          "불빛이 켜지면 거리가 환해져요. "
          "저녁에는 가족과 함께 파이널B 경기를 봐요. "
          "경기 뒤에는 가족과 따뜻한 차를 마셔요. "
          "밤에는 집에서 AAA 무대를 봐요. "
          "토요일 하루는 바쁘지만 즐거워요.")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"쓰기 문제예요 (정답은 하나가 아니에요). 아래에 {NCHARS}자의 예가 있어요.")
f.ex("B1", "schrijven", "(open opdracht — modeltekst hieronder)", f"Modeltekst in deel H op deze pagina ({NCHARS} tekens)",
     "「12월 첫 주의 하루」에 대해 150~200자로 쓰세요. 최종전, 크리스마스, 김장 중에서 하나를 고르세요.", instr="Schrijven", size=13.8, gap=0)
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
