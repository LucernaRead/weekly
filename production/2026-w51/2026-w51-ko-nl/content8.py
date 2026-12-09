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
f.ex("B1", "gatentekst", "A", "De cyberaanval op LG werd bevestigd op 6 december.",
     "LG 사이버 공격은 12월 ___일에 확인됐어요. (A. 6 · B. 7)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Aflevering 4 van “The Second Signal”: 14 december.",
     "'두번째 시그널' 4회는 12월 ___일에 방송돼요. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "De Oscar-shortlist wordt plaatselijke tijd op 15 december bekendgemaakt.",
     "오스카 예비후보 발표는 현지시간 12월 ___일이에요. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Twee films gaan op 16 december in première.",
     "영화 두 편은 12월 ___일에 개봉해요. (A. 16 · B. 18)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "De ijsbaan opent op 18 december.",
     "스케이트장은 12월 ___일에 문을 열어요. (A. 18 · B. 11)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "De eindejaarsvooruitblik eindigt op 18 december.",
     "연말정산 미리보기는 12월 ___일에 끝나요. (A. 18 · B. 31)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Het Dongji-evenement in Unhyeongung is op 19 december.",
     "운현궁 동지 행사는 12월 ___일에 열려요. (A. 19 · B. 22)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "De winterslaapwedstrijd is op 20 december.",
     "겨울잠자기대회는 12월 ___일에 열려요. (A. 20 · B. 19)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "meerkeuze", "A", "Het ILI-cijfer is 48,2 per 1.000 mensen.",
     "독감 의사환자 분율은 1,000명당 몇 명이에요? A. 48.2명 · B. 12.9명 · C. 100.5명", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "LG heeft 15 productielocaties.",
     "LG 생산시설은 모두 몇 곳이에요? A. 7곳 · B. 15곳 · C. 8곳", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "Seoel heeft 74 punten.",
     "FC서울의 승점은 몇 점이에요? A. 74점 · B. 59점 · C. 57점", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "De MVP is Lee Dong-gyeong.",
     "MVP는 누구예요? A. 이동경 · B. 손정범 · C. 야고", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "“Love Is Blind” verscheen op 3 december.",
     "'Love Is Blind'는 언제 공개됐어요? A. 12월 3일 · B. 12월 6일 · C. 12월 14일", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "SBS Gayo Daejeon heeft 44 acts.",
     "SBS 가요대전 출연은 몇 팀이에요? A. 30팀 · B. 44팀 · C. 14팀", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "De begroting voor 2027 is 825 biljoen won.",
     "2027년도 예산안은 얼마예요? A. 825조 원 · B. 1,216억 달러 · C. 4조 1,000억 원", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "In de dronezaak gaf het hoger beroep 23 jaar.",
     "항소심 선고는 징역 몇 년이에요? A. 30년 · B. 23년 · C. 25년", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("하은이는 청년이에요. 금요일에는 스케이트장에 가요. 토요일에는 운현궁 동지 행사에 가요. 일요일에는 집에서 '두번째 시그널'을 봐요. 월요일에는 학교에서 방학 계획을 세워요. 하은이는 크리스마스를 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "meerkeuze", "A", "Ha-eun gaat vrijdag naar de ijsbaan.",
     "하은이는 금요일에 무엇을 해요? A. 스케이트장에 가요 · B. 김장을 해요 · C. 스키를 타요", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "B", "Zaterdag naar het Dongji-evenement in Unhyeongung.",
     "토요일에 하은이는 무엇을 해요? A. AAA를 봐요 · B. 운현궁 동지 행사에 가요 · C. 시험을 봐요", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "Ze kijkt zondag naar “The Second Signal”.",
     "일요일에 하은이는 무엇을 해요? A. '두번째 시그널'을 봐요 · B. 단풍을 봐요 · C. 김치를 담가요", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "Ze plant maandag op school de wintervakantie.",
     "월요일에 하은이는 무엇을 해요? A. 시험을 봐요 · B. 방학 계획을 세워요 · C. 스키를 타요", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "Zinnen bouwen", "저는 금요일에 스케이트장에 가요.", "Woordvolgorde: onderwerp, tijd, plaats, werkwoord",
     "저는 / 금요일에 / 스케이트장에 / 가요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("A2", "Zinnen bouwen", "우리는 토요일에 동지 행사에 가요.", "Onderwerp + tijd + plaats + werkwoord",
     "우리는 / 토요일에 / 동지 행사에 / 가요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "Zinnen bouwen", "하은이는 일요일에 드라마를 봐요.", "Onderwerp + tijd + lijdend voorwerp + werkwoord",
     "하은이는 / 일요일에 / 드라마를 / 봐요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "Zinnen bouwen", "학생은 12월 18일에 스케이트장을 타요.", "Gebruik 「에」 voor de tijd van een handeling",
     "학생은 / 12월 18일에 / 스케이트장을 / 타요 → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "Vertalen", "6 december is een zondag.", "Zie pagina 1.",
     "12월 6일은 일요일이에요. → ___", instr="Vertalen", size=13.8, gap=0)
f.ex("A2", "Vertalen", "Het ILI-cijfer bij griep is 48,2.", "Zie pagina 2.",
     "독감 의사환자 분율은 48.2명이에요. → ___", instr="Vertalen", size=13.8, gap=0)
f.ex("B1", "Vertalen", "De twee films gaan dezelfde dag in première.", "Zie pagina 3.",
     "영화 두 편이 같은 날 개봉해요. → ___", instr="Vertalen", size=13.8, gap=0)
f.ex("B2", "Vertalen", "토요일에는 가족과 동지 행사에 가요.", "Zie P8, deel C, vraag 130.",
     "Op zaterdag ga ik met mijn familie naar het Dongji-evenement. → ___", instr="Vertalen", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "combineren",
            ["재가동", "독감", "스케이트장", "컴백"],
            ["12월 18일에 문을 열어요",
             "생산이 다시 시작되는 일이에요",
             "새 노래가 나오는 일이에요",
             "의사환자 분율이 48.2명이에요"],
            ["b", "d", "a", "c"],
            ["재가동 = herstart van de productie b", "독감 = ILI-cijfer 48,2 d", "스케이트장 = opent 18 december a", "컴백 = een nieuwe nummeruitgave c"],
            instr="Woord en betekenis")
f.head("G　학교에서", 21, OLIVE, 5)
f.ex("B1", "gatentekst", "A", "Op vrijdag naar de ijsbaan gaan.",
     "— 금요일에 무엇을 해요? — ___에 가요. (A. 스케이트장 · B. 수능)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Het ILI-cijfer is 48,2 per 1.000 mensen.",
     "— 독감 의사환자 분율은 몇 명이에요? — 1,000명당 ___명이에요. (A. 48.2 · B. 12.9)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Twee films gaan op 16 december in première.",
     "— 영화 두 편은 언제 개봉해요? — 12월 ___일에 개봉해요. (A. 16 · B. 18)", size=13.8, gap=0, bw=334)
f.ex("B1", "gatentekst", "A", "“Love Is Blind” verscheen op 3 december.",
     "— 'Love Is Blind'는 언제 공개됐어요? — 12월 ___일에 공개됐어요. (A. 3 · B. 14)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "De ijsbaan opent op 18 december.",
     "— 스케이트장은 언제 문을 열어요? — 12월 ___일에 문을 열어요. (A. 18 · B. 11)", size=13.8, gap=0, bw=354)
f.head("H　써 보기", 21, OLIVE, 5)
MODELO = ("12월 18일 금요일은 일찍 시작해요. "
          "아침에는 학교에서 수업을 들어요. 수업이 끝나면 친구와 만나 따뜻한 음료를 마셔요. "
          "친구와 이야기하니 마음이 가벼워요. "
          "오후에는 가족과 함께 서울광장 스케이트장에 가요. 얼음 위에서 천천히 타요. "
          "저녁에는 집에서 따뜻한 차를 마시며 쉬어요. "
          "밤에는 '두번째 시그널'을 봐요. "
          "금요일 하루는 바쁘지만 즐거워요.")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"쓰기 문제예요 (정답은 하나가 아니에요). 아래에 {NCHARS}자의 예가 있어요.")
f.ex("B1", "Schrijven", "(开放题，范文如下)", f"Modeltekst in deel H op deze pagina ({NCHARS} tekens)",
     "「12월 18일 금요일, 나의 하루」에 대해 150~200자로 쓰세요. 독감, 축제, 스케이트 중에서 하나를 고르세요.", instr="Schrijven", size=13.8, gap=0)
f.para("예: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

# ---- P8 photo (P8 gets a PD image) ----
pix, piy = COLX[3], f.y + 16
image(p, "ski.jpg", pix, piy, CW, 220)
cy8 = caption(p, pix, piy + 220, CW,
        "용평리조트의 스키 슬로프. 스키 시즌이 시작됐어요. 2013년 3월에 찍은 사진이에요.",
        "사진: Kalatpadai — CC0 (Wikimedia Commons) · 자료 사진")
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
        if e_["type"] == "Schrijven":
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
