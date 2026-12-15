# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　연습과 정답", "La Lucerna", "8면　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", '객관식', "A", '추첨은 12월 6일 일요일이에요.',
     "Il sorteggio è domenica ___ dicembre. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", '객관식', "B", '이탈리아는 1번 시드예요.',
     "L'Italia è ___ di serie. (A. seconda · B. testa)", size=15.5, gap=1)
f.ex("B1", '객관식', "A", '라치오는 13라운드 뒤 35점이에요.',
     "La Lazio ha ___ punti dopo 13 giornate. (A. 35 · B. 33)", size=15.5, gap=1)
f.ex("B1", '객관식', "A", '코모–유벤투스는 3–0으로 끝나요.',
     "Como–Juventus finisce ___. (A. 3–0 · B. 1–5)", size=15.5, gap=1)
f.ex("B1", '객관식', "A", '두오모 성탄 시장은 12월 1일에 열어요.',
     "Il mercatino del Duomo apre il ___ dicembre. (A. 1º · B. 8)", size=15.5, gap=1)
f.ex("B1", '객관식', "B", '사라 산레모 결승은 12월 11일이에요.',
     "La finale di Sanremo Giovani è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", '객관식', "A", '예산안 수정안은 약 6,558건이에요.',
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", '객관식', "B", '성모 무염시태는 12월 8일이에요.',
     "L'Immacolata è l'___ dicembre. (A. 7 · B. 8)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", '객관식', "B", '유로 2028 추첨은 벨파스트에서 해요.',
     "Il sorteggio di Euro 2028 è... A. a Roma · B. a Belfast · C. a Milano", size=15.5, gap=1)
f.ex("A2", '객관식', "A", '유로 2028 예선은 2027년 3월에 시작해요.',
     "Le qualificazioni a Euro 2028 cominciano... A. a marzo 2027 · B. a dicembre 2026 · C. a giugno 2028", size=15.5, gap=1)
f.ex("A2", '객관식', "A", '북시티는 제15회예요.',
     "BookCity è alla sua... A. 15ª edizione · B. 44ª edizione · C. 12ª edizione", size=15.5, gap=1)
f.ex("B1", '객관식', "B", '볼차노 시장에는 가판이 112개 있어요.',
     "Il mercatino di Bolzano ha... A. 97 casette · B. 112 casette · C. 443 casette", size=15.5, gap=1)
f.ex("B1", '객관식', "B", '최종 승인은 12월 30–31일 안에 나올 예정이에요.',
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 30–31 dicembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", '객관식', "B", '«정부가 제안한다»는 아직 법률이 아니에요.',
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", '객관식', "B", '우승자 두 명은 위원회가 뽑아요.',
     "I vincitori di Sanremo Giovani sono scelti... A. dal televoto · B. dalla commissione musicale · C. dal pubblico", size=15.5, gap=1)
f.ex("B1", '객관식', "B", '성 암브로시오 축일은 밀라노에서만 공휴일이에요.',
     "Sant'Ambrogio è festa... A. in tutta Italia · B. solo a Milano · C. solo a Roma", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Luca vive a Milano: lunedì 7 dicembre non va a scuola, è Sant'Ambrogio, e va a vedere la Prima Diffusa con suo padre. Anna vive a Roma: martedì 8 dicembre, festa dell'Immacolata, va al mercatino di piazza Navona con sua madre. Venerdì 11 dicembre, alle 21.30, Luca e Anna guardano «Sarà Sanremo» in televisione. Domenica 13 dicembre Luca guarda il derby Lazio–Roma, Anna prepara la cuccìa per Santa Lucia.", 16.5, lh=1.3, split=False)
f.ex("A2", '객관식', "B", '루카는 프리마 디푸사를 보러 가요.',
     "Chi va a vedere la Prima Diffusa? A. Anna · B. Luca · C. i due", size=15.5, gap=1)
f.ex("A2", '객관식', "A", '안나는 12월 8일 화요일에 나보나 광장 시장에 가요.',
     "Anna, martedì 8 dicembre, va... A. al mercatino di piazza Navona · B. a scuola · C. a Bolzano", size=15.5, gap=1)
f.ex("A2", '객관식', "A", '«사라 산레모»는 12월 11일 금요일이에요.',
     "«Sarà Sanremo» è venerdì... A. 11 dicembre · B. 7 dicembre · C. 13 dicembre", size=15.5, gap=1)
f.ex("A2", '객관식', "A", '가장 좋은 제목은 «두 도시, 한 주»예요.',
     "Il titolo migliore è... A. «Due città, una settimana» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", '문장 만들기', "Venerdì è l'11 dicembre.", '요일이 먼저 와요.',
     "venerdì / è / l'11 dicembre → ___", instr='문장 만들기', size=15.5, gap=1)
f.ex("B1", '문장 만들기', "Il sorteggio è a Belfast.", '주어 + 동사 + 장소',
     "il sorteggio / è / a Belfast → ___", instr='문장 만들기', size=15.5, gap=1)
f.ex("B1", '문장 만들기', "A che ora è la Prima?", '질문은 «a che ora»로 시작해요.',
     "a che ora / è / la Prima / ? → ___", instr='문장 만들기', size=15.5, gap=1)
f.ex("B1", '문장 만들기', "Il mercatino apre a Bolzano.", '주어 + 동사 + 장소',
     "il mercatino / apre / a Bolzano → ___", instr='문장 만들기', size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", '오류 찾기', "Il sorteggio", '«sorteggio» è maschile → il sorteggio',
     "«La sorteggio è domenica.» L'errore è: ___", instr='고치세요', size=15.5, gap=1)
f.ex("A2", '오류 찾기', "le ferie", '«ferie» è femminile plurale → le ferie',
     "«Non serve la ferie.» L'errore è: ___", instr='고치세요', size=15.5, gap=1)
f.ex("B1", '오류 찾기', "Domenica", '2026년 12월 13일은 일요일, 토요일이 아니에요.',
     "«Sabato 13 dicembre è Santa Lucia.» L'errore è: ___", instr='고치세요', size=15.5, gap=1)
f.ex("B2", '오류 찾기', "avessi", 'Dopo «se» va il congiuntivo imperfetto → avessi',
     "«Se avrei tempo, leggerei.» L'errore è: ___", instr='고치세요', size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", '단어 짝짓기',
            ["il sorteggio", "la capolista", "il presepe", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il momento in cui si decide chi gioca contro chi",
             "il simbolo di Natale, a Napoli un'arte",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ['sorteggio = 누가 누구와 맞붙는지 (b)', 'capolista = 순위 1위 (d)', 'presepe = 크리스마스의 상징 (c)', 'Avvento = 성탄 전 네 번의 주일 (a)'],
            instr='단어와 뜻을 연결하세요')
f.head("G　DIALOGO AL MERCATINO", 22, OLIVE, 5)
f.ex("B1", '객관식', "A", 'regalo = 크리스마스 선물',
     "— Cerco un ___ di Natale. (A. regalo · B. biglietto)", size=15.5, gap=1)
f.ex("B1", '객관식', "A", 'arte = 프레세페는 예술',
     "— Il presepe è un'___. (A. arte · B. film)", size=15.5, gap=1)
f.ex("B1", '객관식', "B", 'quanto costa? = 가격',
     "— Quanto ___ questa candela? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", '객관식', "A", 'pagare con carta = 카드로 결제하기',
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", '객관식', "A", '볼차노 가판은 112개예요.',
     "— A Bolzano le casette sono ___. (A. 112 · B. 443)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Venerdì 11 dicembre resto a casa e guardo «Sarà Sanremo» in televisione con mia sorella. "
          "Alle 21.30, dal Teatro del Casinò, sei giovani cantano per un posto tra i Big di Sanremo 2027. "
          "Io tifo per Florinda: la sua canzone «Senza 'e te» mi piace molto. "
          "Mia sorella, invece, preferisce Petit. "
          "Non c'è il televoto: decide solo la commissione musicale. "
          "Alle 23 il direttore artistico svela i 23 Big: io aspetto Emma Marrone, la più pronosticata al TotoFestival, con il 30,7% delle schedine. "
          "Una sera di musica, pronostici e risate.")
NWORDS = len(MODELO.split())
f.bridge(f"작문 주제(정답이 하나만 있는 게 아니에요). 모범 답안({NWORDS} 단어)은 아래에 있어요.")
f.ex("B1", '쓰기', "(tema aperto, testo modello sotto)", f"H 구역의 모범 답안({NWORDS} 단어)",
     "«La sera di Sanremo» Scrivi 80–100 parole: una sera davanti alla televisione, i finalisti, il tuo pronostico.", instr='쓰기', size=15.5, gap=1)
f.para("모범 답안: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
# ---- Vermeer image under the exercises flow (measured slot, col 3) ----
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Una donna scrive una lettera: la scrittura è l'ultimo esercizio della settimana.",
            "Foto: Johannes Vermeer — Wikimedia Commons, dominio pubblico")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

# ================= RISPOSTE =================
p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　정답 — 면별로 정리: 번호로 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "모든 정답에 짧은 설명이 있어요 · ✓ = 작문 주제", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제 {pg} 면 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Scrittura":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13, lh=1.14, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-valutazione.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
