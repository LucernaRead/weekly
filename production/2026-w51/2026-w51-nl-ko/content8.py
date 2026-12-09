# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　연습과 정답", "De Lucerna", "8면　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "빈칸 채우기", "B", "부마는 12월 17일 마감일을 지키지 못한다",
     "Buma haalt de deadline van ___ december niet. (A. 15 · B. 17)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "그의 조언은 1월 15일쯤에야 온다",
     "Zijn advies komt pas rond ___ januari. (A. 15 · B. 17)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "크리스마스 휴가는 12월 19일 토요일에 시작한다",
     "De kerstvakantie begint op zaterdag ___ december. (A. 19 · B. 20)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "NS 새 시간표는 12월 13일 일요일에 적용된다",
     "De nieuwe dienstregeling van NS gaat in op zondag ___ december. (A. 13 · B. 14)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "B", "PSV는 15라운드 후 35점으로 선두",
     "PSV staat bovenaan met ___ punten. (A. 32 · B. 35)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "B", "상원은 12월 15일 화요일에 표결한다",
     "De Eerste Kamer stemt op dinsdag ___ december. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "Serious Request는 12월 18일 금요일에 시작한다",
     "Serious Request begint op vrijdag ___ december. (A. 18 · B. 20)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "다트 세계선수권은 1월 3일에 끝난다",
     "Het WK darts eindigt op ___ januari. (A. 3 · B. 11)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "객관식", "B", "전체 목록은 12월 14일 월요일에 발표된다",
     "De hele Top 2000-lijst hoor je op... A. maandag 7 december · B. maandag 14 december · C. donderdag 24 december", size=13.8, gap=0)
f.ex("A2", "객관식", "B", "빛 축제에는 빛 예술 작품이 19점 있다",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=13.8, gap=0)
f.ex("A2", "객관식", "B", "예룬 크라머르는 20년 넘게 신터클라스 프로그램 기자로 일했다",
     "Jeroen Kramer stopte na... A. 10 jaar · B. ruim 20 jaar · C. 30 jaar", size=13.8, gap=0)
f.ex("B1", "객관식", "B", "페예노르트는 원정에서 빌럼 II에게 1-0으로 졌다",
     "Feyenoord verloor bij Willem II met... A. 0–1 · B. 1–0 · C. 1–1", size=13.8, gap=0)
f.ex("B1", "객관식", "B", "다트 세계선수권 결승은 1월 3일",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=13.8, gap=0)
f.ex("B1", "객관식", "B", "릴 클라이너는 네덜란드에서 가장 많이 재생된 아티스트",
     "De meest gestreamde artiest van Nederland is... A. Frenna · B. Lil Kleine · C. Ronnie Flex", size=13.8, gap=0)
f.ex("B2", "객관식", "B", "팻바이크 최저 연령은 14세",
     "De minimumleeftijd voor de fatbike is... A. 12 jaar · B. 14 jaar · C. 16 jaar", size=13.8, gap=0)
f.ex("B2", "객관식", "B", "Intersolve는 12월 2일에 중단됐다",
     "Intersolve ging offline op... A. 1 december · B. 2 december · C. 7 december", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Amsterdam. Op maandag 7 december luistert zij om 17:00 uur naar de top 10 van de Top 2000: haar nummer één is Bohemian Rhapsody. Op zaterdag 19 december gaat zij naar de kerstmarkt in Maastricht. Op zondag 20 december is het de vierde zondag van de advent. 's Avonds kijkt zij naar Expeditie Robinson, aflevering 8.", 15, lh=1.3, split=False)
f.ex("A2", "객관식", "B", "리사는 암스테르담에 산다",
     "Waar woont Lisa? A. in Maastricht · B. in Amsterdam · C. in Deventer", size=13.8, gap=0)
f.ex("A2", "객관식", "B", "그녀는 12월 7일에 톱 10을 듣는다",
     "Wat doet Lisa op maandag 7 december? A. Zij kijkt naar Robinson · B. Zij luistert naar de top 10 · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "객관식", "C", "그녀는 12월 19일에 크리스마스 마켓에 간다",
     "Wanneer gaat Lisa naar de kerstmarkt? A. op 7 december · B. op 13 december · C. op 19 december", size=13.8, gap=0)
f.ex("B1", "객관식", "B", "그녀는 일요일 저녁에 무인도 프로그램을 본다",
     "Wanneer kijkt Lisa naar Expeditie Robinson? A. op zaterdagavond · B. op zondagavond · C. op maandagavond", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "문장 만들기", "Buma haalt de deadline niet.", "주어 + 동사 + 목적어",
     "buma / haalt / de deadline niet → ___", instr="문장 만들기", size=13.8, gap=0)
f.ex("B1", "문장 만들기", "Wij gaan zaterdag naar de kerstmarkt.", "주어 + 동사 + 시간 + 장소",
     "wij / gaan / zaterdag / naar de kerstmarkt → ___", instr="문장 만들기", size=13.8, gap=0)
f.ex("B1", "문장 만들기", "Ik kijk zondag naar Robinson.", "주어 + 동사 + 시간 + 목적어",
     "ik / kijk / zondag / naar robinson → ___", instr="문장 만들기", size=13.8, gap=0)
f.ex("B1", "문장 만들기", "Lisa luistert maandag naar de top 10.", "주어 + 동사 + 시간 + 목적어",
     "lisa / luistert / maandag / naar de top 10 → ___", instr="문장 만들기", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "번역", "부마는 12월 17일 마감일을 지키지 못한다.", "1면 기사와 대조해 보세요",
     "Buma haalt de deadline van 17 december niet. → ___", instr="번역", size=13.8, gap=0)
f.ex("B1", "번역", "PSV는 35점으로 선두에 있다.", "4면 원문",
     "PSV staat bovenaan met 35 punten. → ___", instr="번역", size=13.8, gap=0)
f.ex("B1", "번역", "De kerstvakantie begint op zaterdag 19 december.", "zaterdag의 위치에 주의하세요",
     "크리스마스 휴가는 12월 19일 토요일에 시작한다. → ___", instr="번역", size=13.8, gap=0)
f.ex("B2", "번역", "De Eerste Kamer kan het Belastingplan alleen aannemen of verwerpen, niet wijzigen.", "aannemen/verwerpen/wijzigen 세 동사",
     "상원은 세금 계획을 통과시키거나 부결할 뿐, 수정할 수 없습니다. → ___", instr="번역", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "단어 짝짓기",
            ["de fatbike", "het lijnnummer", "de stembus", "het pepernoten-pensioen"],
            ["het nummer van de treinlijn",
             "een grapje over het afscheid van Jeroen Kramer",
             "een dikke, zware elektrische fiets",
             "de bus die stemmen ophaalt in het land"],
            ["c", "a", "d", "b"],
            ["fatbike=팻바이크 c", "lijnnummer=노선 번호 a", "stembus=투표 버스 d", "pepernoten-pensioen=페퍼노튼 연금(농담) b"],
            instr="단어와 뜻 짝짓기")
f.head("G　DIALOOG IN HET GLAZEN HUIS", 21, OLIVE, 5)
f.ex("B1", "빈칸 채우기", "B", "글라스 하우스는 올해 아른험에 있다",
     "— Waar staat het Glazen Huis dit jaar? (A. in Amsterdam · B. in Arnhem)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "세 명의 진행자는 바렌트, 바인란트, 넬리",
     "— Wie zijn de dj's? (A. Barend, Wijnand en Nellie · B. Jeroen en Merel)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "B", "Serious Request는 12월 18일에 시작한다",
     "— Wanneer begint Serious Request? (A. op 14 december · B. op 18 december)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "B", "기부금은 네덜란드 화상 재단에 간다",
     "— Voor wie is het geld? (A. voor de Top 2000 · B. voor de Brandwonden Stichting)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "B", "매일 24시간 방송",
     "— Hoe lang maken de dj's radio per dag? (A. 12 uur per dag · B. 24 uur per dag)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 14 december hoor ik de hele Top 2000-lijst: mijn nummer één is Bohemian Rhapsody. "
          "Op dinsdag stemt de Eerste Kamer over het Belastingplan — ik kijk naar het nieuws. "
          "Op vrijdag begint Serious Request: ik vraag mijn favoriete liedje aan. "
          "Zaterdag ga ik naar de kerstmarkt in Maastricht. "
          "Ik neem de trein, lijnnummer IC6. "
          "Zondag is de vierde zondag van de advent. "
          "'s Avonds kijk ik naar Expeditie Robinson, aflevering 8. "
          "Ik heb gestemd op de Top 2000 — en ik heb een kaartje voor het Top 2000 Café gekocht. "
          "Wat een week vol muziek en licht!")
NWORDS = len(MODELO.split())
f.bridge("쓰기 문제(정답이 하나가 아닙니다); 모범 답안은 아래에 있습니다.")
f.ex("B1", "쓰기", "(자유 과제, 모범 답안은 아래에 있습니다)", f"모범 답안은 이 페이지 H란에 있습니다({NWORDS}단어)",
     "«Mijn week met de Top 2000 en de kerstmarkt» Schrijf 80–100 woorden: wat doe jij deze week, stem jij op de Top 2000, en ga jij naar een kerstmarkt?", instr="쓰기", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
if f.ci == 3 and f.y + 16 + 200 + 78 <= 1252:
    _px = COLX[f.ci]
    _py = f.y + 16
    image(p, "pen.jpg", _px, _py, CW, 200)
    _cy = caption(p, _px, _py + 200, CW, "Een vulpen op een schrift. Schrijf je opstel eerst met de hand — dan in het net.",
                  "Foto: Aaron Burden / Unsplash — CC0")
    print("P8 photo placed at", _px, _py, "ends", _cy)
else:
    print("!! P8 photo NOT placed: flow ended col", f.ci, "y", round(f.y, 1))

# ================= ANTWOORDEN =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ANTWOORDEN　정답 — 면 순서대로 실려 있습니다. 문제 번호로 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "각 문제에 한국어 해설 한 줄　✓는 모범 답안 문제", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "쓰기":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
