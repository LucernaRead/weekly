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
f.ex("B1", "빈칸 선택", "A", "추첨은 12월 6일 일요일",
     "Il sorteggio è domenica ___ dicembre. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "빈칸 선택", "B", "이탈리아는 1번 시드",
     "L'Italia è ___ di serie. (A. seconda · B. testa)", size=15.5, gap=1)
f.ex("B1", "빈칸 선택", "A", "라치오는 12라운드에서 32점",
     "La Lazio ha ___ punti dopo 12 giornate. (A. 32 · B. 30)", size=15.5, gap=1)
f.ex("B1", "빈칸 선택", "A", "아탈란타–인터 4–4",
     "Atalanta–Inter finisce ___. (A. 4–4 · B. 1–5)", size=15.5, gap=1)
f.ex("B1", "빈칸 선택", "A", "두오모 시장은 12월 1일에 열린다",
     "Il mercatino del Duomo apre il ___ dicembre. (A. 1º · B. 8)", size=15.5, gap=1)
f.ex("B1", "빈칸 선택", "B", "산레모 조바니 결선은 12월 11일",
     "La finale di Sanremo Giovani è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", "빈칸 선택", "A", "수정안 약 6,600건",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.600 · B. 660)", size=15.5, gap=1)
f.ex("B1", "빈칸 선택", "B", "성모 무염시태는 12월 8일",
     "L'Immacolata è l'___ dicembre. (A. 7 · B. 8)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "객관식", "B", "추첨은 벨파스트에서",
     "Il sorteggio di Euro 2028 è... A. a Roma · B. a Belfast · C. a Milano", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "예선은 2027년 3월에 시작된다",
     "Le qualificazioni a Euro 2028 cominciano... A. a marzo 2027 · B. a dicembre 2026 · C. a giugno 2028", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "북시티는 제15회",
     "BookCity è alla sua... A. 15ª edizione · B. 44ª edizione · C. 12ª edizione", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "볼차노 시장에는 나무 오두막이 112채",
     "Il mercatino di Bolzano ha... A. 97 casette · B. 112 casette · C. 443 casette", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "법안은 12월 29일까지 통과되어야 한다",
     "La manovra deve essere approvata entro... A. il 29 dicembre · B. il 17 novembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "객관식", "B", "정부 제안이 곧 법률은 아니다",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "우승자는 음악위원회가 뽑는다",
     "Il vincitore di Sanremo Giovani è scelto... A. dal televoto · B. dalla commissione musicale · C. dal pubblico", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "성 암브로시오 축일은 밀라노에서만 공휴일",
     "Sant'Ambrogio è festa... A. in tutta Italia · B. solo a Milano · C. solo a Roma", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Luca vive a Milano: lunedì 7 dicembre non va a scuola, è Sant'Ambrogio, e va a Oh Bej! Oh Bej! con suo padre. Anna vive a Roma: martedì 8 dicembre, festa dell'Immacolata, va al mercatino di piazza Navona con sua madre. Domenica 6 dicembre, alle 18, Luca e Anna guardano il sorteggio in televisione: l'Italia scopre il girone di Euro 2028. E Luca accende la seconda candela dell'Avvento.", 16.5, lh=1.3, split=False)
f.ex("A2", "객관식", "B", "루카는 Oh Bej! Oh Bej!에 간다",
     "Chi va a Oh Bej! Oh Bej!? A. Anna · B. Luca · C. i due", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "안나는 화요일에 나보나 광장 시장에 간다",
     "Anna, martedì 8 dicembre, va... A. al mercatino di piazza Navona · B. a scuola · C. a Bolzano", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "추첨은 12월 6일 일요일",
     "Il sorteggio è domenica... A. 6 dicembre · B. 7 dicembre · C. 8 dicembre", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "제목은 두 도시와 하나의 연휴를 요약한다",
     "Il titolo migliore è... A. «Due città, un ponte» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "Domenica è il 6 dicembre.", "시간 말이 먼저",
     "domenica / è / il 6 dicembre → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "Il sorteggio è a Belfast.", "주어 + 동사 + 장소",
     "il sorteggio / è / a Belfast → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "A che ora è il sorteggio?", "의문어구는 문장 맨 앞에",
     "a che ora / è / il sorteggio / ? → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "Il mercatino apre a Bolzano.", "주어 + 동사 + 장소",
     "il mercatino / apre / a Bolzano → ___", instr="문장 만들기", size=15.5, gap=1)
f.head("E　TRADUCI", 22, OLIVE, 5)
f.ex("A2", "번역하기", "일요일에 벨파스트에서 추첨한다.", "원문과 비교하세요",
     "Domenica c'è il sorteggio a Belfast. → ___", instr="한국어로 번역하세요", size=15.5, gap=1)
f.ex("B1", "번역하기", "월요일은 밀라노의 성 암브로시오 축일이다.", "원문과 비교하세요",
     "Lunedì è Sant'Ambrogio a Milano. → ___", instr="한국어로 번역하세요", size=15.5, gap=1)
f.ex("B1", "번역하기", "금요일에 14라운드가 시작된다.", "원문과 비교하세요",
     "Venerdì comincia la 14ª giornata. → ___", instr="한국어로 번역하세요", size=15.5, gap=1)
f.ex("B2", "번역하기", "문안은 아직 바뀔 수 있습니다.", "원문과 비교하세요",
     "Il testo può ancora cambiare. → ___", instr="한국어로 번역하세요", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "단어 짝짓기",
            ["il sorteggio", "la capolista", "il presepe", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il momento in cui si decide chi gioca contro chi",
             "il simbolo di Natale, a Napoli un'arte",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ["sorteggio = 추첨 b", "capolista = 선두 d", "presepe = 성탄 마구간 c", "Avvento = 대림절, a"],
            instr="단어와 뜻을 연결하세요")
f.head("G　DIALOGO AL MERCATINO", 22, OLIVE, 5)
f.ex("B1", "빈칸 선택", "A", "regalo = 선물",
     "— Cerco un ___ di Natale. (A. regalo · B. biglietto)", size=15.5, gap=1)
f.ex("B1", "빈칸 선택", "A", "arte = 예술",
     "— Il presepe è un'___. (A. arte · B. film)", size=15.5, gap=1)
f.ex("B1", "빈칸 선택", "B", "quanto costa? = 얼마예요?",
     "— Quanto ___ questa candela? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "빈칸 선택", "A", "pagare con carta = 카드로 내다",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "빈칸 선택", "A", "볼차노에는 오두막 112채가 있다",
     "— A Bolzano le casette sono ___. (A. 112 · B. 443)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Sabato 5 dicembre comincio il ponte dell'Immacolata: quattro giorni di vacanza, dal 5 all'8 dicembre. "
          "Vado al mercatino di Bolzano, in piazza Walther: 112 casette, luci e dolci. "
          "Domenica 6 dicembre guardo Lazio–Atalanta alle 15, poi il sorteggio di Euro 2028 alle 18: l'Italia scopre il girone. "
          "Lunedì 7 dicembre leggo un libro nuovo e preparo i regali. "
          "Martedì 8 dicembre, festa dell'Immacolata, torno a casa con un regalo: un libro per me e uno per mia sorella. "
          "Quattro giorni di Natale, calcio e libri.")
NWORDS = len(MODELO.split())
f.bridge(f"작문 문제(유일한 답 없음); 모범 답안({NWORDS} 단어) 아래 참조.")
f.ex("B1", "쓰기", "(열린 문제 — 모범 답안은 아래에)", f"모범 답안은 본판 H 구역({NWORDS} 단어)",
     "«Il tuo ponte dell'Immacolata» Scrivi 80–100 parole: un mercatino, una partita, il sorteggio.", instr="쓰기", size=15.5, gap=1)
f.para("Testo modello: " + MODELO, 16, lh=1.3, split=False)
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
p.text(RIGHT, 1382, "각 정답에 한국어 한 줄 설명　✓ = 모범 답안 과제", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "쓰기":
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
