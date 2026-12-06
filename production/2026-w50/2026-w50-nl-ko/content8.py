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
f.ex("B1", "빈칸 채우기", "B", "톱 10은 12월 7일에 발표돼요",
     "De top 10 hoor je op maandag ___ december. (A. 5 · B. 7)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "B", "투표는 16:00에 마감돼요",
     "Stemmen kan tot ___ uur. (A. 12:00 · B. 16:00)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "하우다 촛불 축제는 12월 11일이에요",
     "Gouda bij Kaarslicht is op vrijdag ___ december. (A. 11 · B. 13)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "크리스마스 트리는 노르웨이에서 왔어요",
     "De boom in Gouda komt uit ___. (A. Noorwegen · B. Zweden)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "B", "PSV는 32점으로 에레디비시 선두예요",
     "PSV staat bovenaan met ___ punten. (A. 30 · B. 32)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "B", "상원 표결은 12월 15일이에요",
     "De Eerste Kamer stemt op dinsdag ___ december. (A. 8 · B. 15)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "B", "3voor12 대상 수상자는 Elmer예요",
     "De 3voor12 Award ging naar ___. (A. De Staat · B. Elmer)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "B", "로빈슨 제7회는 12월 13일이에요",
     "Expeditie Robinson, aflevering 7, is op zondag ___ december. (A. 6 · B. 13)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "하나 고르기", "B", "신터클라스의 배는 약 17:45에 마이던에서 출발해요",
     "De boot met Sinterklaas vertrekt uit Muiden om... A. 17:15 uur · B. 17:45 uur · C. 18:30 uur", size=13.8, gap=0)
f.ex("A2", "하나 고르기", "C", "쿠보르던 배웅은 약 18:30이에요",
     "In Coevorden is het uitzwaaimoment om... A. 17:15 uur · B. 17:45 uur · C. 18:30 uur", size=13.8, gap=0)
f.ex("A2", "하나 고르기", "A", "도르드레흐트 12월 마켓은 12월 10–13일이에요",
     "De Decembermarkt in Dordrecht is van... A. 10 tot 13 december · B. 11 tot 13 december · C. 17 tot 20 december", size=13.8, gap=0)
f.ex("B1", "하나 고르기", "B", "Babydoll은 Top 40 1위예요",
     "Babydoll staat in de Top 40 op... A. nummer 21 · B. nummer 1 · C. nummer 26", size=13.8, gap=0)
f.ex("B1", "하나 고르기", "B", "네덜란드 더비는 1–1 무승부예요",
     "Feyenoord – Ajax eindigde in... A. 0–1 · B. 1–1 · C. 5–1", size=13.8, gap=0)
f.ex("A2", "하나 고르기", "A", "톱 10은 12월 7일에 발표돼요",
     "De top 10 van de Top 2000 hoor je op... A. maandag 7 december · B. zaterdag 12 december · C. maandag 14 december", size=13.8, gap=0)
f.ex("B2", "하나 고르기", "B", "상원은 통과시키거나 부결할 수만 있고, 수정할 수 없어요",
     "De Eerste Kamer kan een wetsvoorstel... A. wijzigen · B. alleen aannemen of verwerpen · C. negeren", size=13.8, gap=0)
f.ex("B1", "하나 고르기", "C", "로빈슨 결승은 2027년 2월 28일이에요",
     "De finale van Expeditie Robinson is op... A. 13 december · B. 25 december · C. 28 februari 2027", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Sanne woont in Utrecht. Op maandag 7 december luistert zij om 17:00 uur naar de top 10 van de Top 2000: haar nummer één is Bohemian Rhapsody. Vrijdag 11 december gaat zij naar Gouda bij Kaarslicht: om 19:50 uur gaan de lichtjes in de boom aan. Zaterdag 12 december gaat zij naar de kerstmarkt in Haarlem. Zondag 13 december is de derde zondag van de advent. Op zondagavond kijkt zij ook naar Expeditie Robinson.", 15, lh=1.3, split=False)
f.ex("A2", "하나 고르기", "B", "Sanne은 위트레흐트에 살아요",
     "Waar woont Sanne? A. in Gouda · B. in Utrecht · C. in Haarlem", size=13.8, gap=0)
f.ex("A2", "하나 고르기", "B", "그녀는 12월 7일에 톱 10을 들어요",
     "Wat doet Sanne op maandag 7 december? A. Zij kijkt naar Robinson · B. Zij luistert naar de top 10 · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "하나 고르기", "B", "트리 불빛은 19:50에 켜져요",
     "Wanneer gaan de lichtjes in de boom aan? A. om 17:00 uur · B. om 19:50 uur · C. om 22:00 uur", size=13.8, gap=0)
f.ex("B1", "하나 고르기", "B", "그녀는 일요일 밤에 로빈슨을 봐요",
     "Wanneer kijkt Sanne naar Expeditie Robinson? A. op zaterdagavond · B. op zondagavond · C. op maandagavond", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "문장 만들기", "De top 10 is op 7 december.", "주어 + 동사 + 시간",
     "de top 10 / is / op 7 december → ___", instr="문장 만들기", size=13.8, gap=0)
f.ex("B1", "문장 만들기", "Wij gaan zaterdag naar de kerstmarkt.", "주어 + 동사 + 시간 + 장소",
     "wij / gaan / zaterdag / naar de kerstmarkt → ___", instr="문장 만들기", size=13.8, gap=0)
f.ex("B1", "문장 만들기", "Ik kijk vrijdag naar Gouda bij Kaarslicht.", "주어 + 동사 + 시간 + 목적어",
     "ik / kijk / vrijdag / naar gouda bij kaarslicht → ___", instr="문장 만들기", size=13.8, gap=0)
f.ex("B1", "문장 만들기", "Sanne luistert maandag naar de top 10.", "주어 + 동사 + 시간 + 목적어",
     "sanne / luistert / maandag / naar de top 10 → ___", instr="문장 만들기", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "번역", "톱 10은 12월 7일 월요일 17:00에 방송돼요.", "1면 기사를 참고하세요",
     "De top 10 hoor je op maandag 7 december om 17:00 uur. → ___", instr="번역", size=13.8, gap=0)
f.ex("B1", "번역", "PSV는 홈에서 고 어헤드 이글스를 4–0으로 이기고 32점으로 선두예요.", "4면 원문이에요",
     "PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten. → ___", instr="번역", size=13.8, gap=0)
f.ex("B1", "번역", "De ceremonie van Gouda bij Kaarslicht is voor de Waag.", "ceremonie의 위치에 주의하세요",
     "하우다 촛불 축제의 의식은 Waag 앞에서 열려요. → ___", instr="번역", size=13.8, gap=0)
f.ex("B2", "번역", "De Eerste Kamer kan het Belastingplan alleen aannemen of verwerpen, niet wijzigen.", "aannemen/verwerpen/wijzigen 세 동사",
     "상원은 세금 계획을 통과시키거나 부결할 수만 있고, 수정할 수 없어요. → ___", instr="번역", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "어휘 연결하기",
            ["de top 10", "het kaarslicht", "de stembus", "de stemming"],
            ["het licht van kaarsen in het donker",
             "de bus die stemmen ophaalt in het land",
             "de tien beste liedjes aller tijden",
             "het moment waarop de Kamer ja of nee zegt"],
            ["c", "a", "b", "d"],
            ["top 10=톱 10 c", "kaarslicht=촛불 a", "stembus=투표 버스 b", "stemming=표결 d"],
            instr="단어와 뜻 연결하기")
f.head("G　DIALOOG OP DE KERSTMARKT", 21, OLIVE, 5)
f.ex("B1", "빈칸 채우기", "A", "kraam = 노점",
     "— Mama, wat is dat? (A. een kraam · B. een boek)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "lichtjes = 작은 불빛",
     "— Een kraam met ___ en cadeaus. (A. lichtjes · B. boeken)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "kaars = 초",
     "— Mag ik een ___ kopen? (A. kaars · B. schoen)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "하우다 촛불 축제는 하우다에서 열려요",
     "— Ja. En daarna gaan we naar Gouda bij ___. (A. Kaarslicht · B. Robinson)", size=13.8, gap=0)
f.ex("B1", "빈칸 채우기", "A", "17:00 = 톱 10 방송 시간",
     "— Maandag luisteren we om ___ uur naar de top 10. (A. 17:00 · B. 20:45)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 7 december luister ik om 17:00 uur naar de top 10 van de Top 2000: mijn nummer één is Bohemian Rhapsody. "
          "Op woensdag kijk ik naar PSV – Atlético Madrid. "
          "Op vrijdag ga ik naar Gouda bij Kaarslicht: rond 19:50 uur gaan de lichtjes in de boom aan. "
          "Zaterdag ga ik naar de kerstmarkt in Haarlem. "
          "Zondag is de derde zondag van de advent. "
          "'s Avonds kijk ik naar Expeditie Robinson, aflevering 7. "
          "Ik heb gestemd op de Top 2000 — en ik heb een kaartje voor het Top 2000 Café gekocht. "
          "Wat een week vol muziek en licht!")
NWORDS = len(MODELO.split())
f.bridge("쓰기 문제예요(정답이 하나가 아니에요). 모범 글은 아래에 있어요.")
f.ex("B1", "작문", "(열린 문제, 모범 글은 아래에 있어요)", f"모범 글은 이 면 H 부분에 있어요({NWORDS}단어)",
     "«Mijn week met de Top 2000 en Gouda bij Kaarslicht» Schrijf 80–100 woorden: wat doe jij deze week, stem jij op de Top 2000, en ga jij naar een kerstmarkt?", instr="작문", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
# Placed in the final exercise column, below the flow, only if it fits
# above the answers rule at y=1264 (image + caption must end by 1252).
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
p.text(MX, 1302, "ANTWOORDEN　정답과 간단한 설명 — 면별로 정리했어요. 문제 번호로 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "매 문제마다 한 줄 설명이 있어요　✓ 표시는 모범 답안 문제예요", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제 {pg} 면 —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "작문":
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
