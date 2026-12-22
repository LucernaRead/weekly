# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　연습과 정답", "La Lucerna", "8면　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "객관식", "A", "광장의 새해 전날은 12월 31일 목요일이에요.",
     "Il Capodanno in piazza è giovedì ___ dicembre. (A. 31 · B. 30)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "라이는 팔레르모에서 방송해요.",
     "La Rai trasmette da ___. (A. Palermo · B. Alghero)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "밀라노 자리는 20.000개예요.",
     "A Milano i posti in piazza sono ___. (A. 20.000 · B. 2.000)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "보르미오 활강은 12월 28일이에요.",
     "La discesa libera di Bormio è il ___ dicembre. (A. 28 · B. 29)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "새해 첫날은 1월 1일 금요일이에요.",
     "Capodanno è venerdì ___ gennaio. (A. 1 · B. 6)", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "산레모 2027 캄피오니는 25명이에요.",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "정통 체노네는 57,78유로예요.",
     "Il cenone classico costa ___ euro. (A. 57,78 · B. 33,27)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "새 영화 세 편은 1월 1일에 개봉해요.",
     "Tre film nuovi escono il ___ gennaio. (A. 1 · B. 31)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "객관식", "B", "에피파니아는 1월 6일 수요일이에요.",
     "L'Epifania è... A. venerdì 1 gennaio · B. mercoledì 6 gennaio · C. sabato 2 gennaio", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "산레모 2027은 2월 16일부터 20일까지 열려요.",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "연휴 전체에 떠나는 사람의 91%는 이탈리아에 남아요.",
     "Di chi parte per tutte le feste, resta in Italia... A. il 91% · B. il 33,5% · C. il 27,3%", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "코파 이탈리아 8강전은 12월 29일과 30일이에요.",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "예산안은 12월 31일까지 승인되어야 해요.",
     "La manovra deve essere approvata entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=15.5, gap=1)
f.ex("B2", "객관식", "B", "«Il governo propone»는 아직 법이 아니에요.",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "페니체 1월 1일 콘서트는 11시 15분이에요.",
     "Il concerto della Fenice del 1 gennaio è... A. alle 16 · B. alle 11.15 · C. alle 20", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "세리에 A는 1월 2일 토요일에 다시 시작해요.",
     "La Serie A riprende... A. sabato 2 gennaio · B. giovedì 31 dicembre · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Palermo: giovedì 31 dicembre va in piazza Ruggero Settimo per lo spettacolo Rai con sua sorella. Marco vive a Milano: giovedì sera resta a casa per il cenone con i genitori, lenticchie e cotechino. Venerdì 1 gennaio Giulia guarda il concerto della Fenice in televisione, Marco va al cinema a vedere «Angry Birds 3». Sabato 2 gennaio Giulia guarda Cagliari–Genoa, Marco prepara la calza per la Befana.", 16.5, lh=1.3, split=False)
f.ex("A2", "객관식", "B", "줄리아는 팔레르모 광장에 가요.",
     "Chi va in piazza la notte di Capodanno? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "마르코는 목요일 저녁에 체노네를 위해 집에 남아요.",
     "Marco, giovedì sera, resta... A. a casa per il cenone · B. in piazza a Palermo · C. al cinema", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "베파나는 1월 6일이에요.",
     "La Befana è mercoledì... A. 6 gennaio · B. 1 gennaio · C. 2 gennaio", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "가장 좋은 제목은 «Una settimana di Capodanno»예요.",
     "Il titolo migliore è... A. «Una settimana di Capodanno» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "Giovedì è il 31 dicembre.", "요일이 먼저 와요",
     "giovedì / è / il 31 dicembre → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "Il concerto è giovedì.", "주어 + 동사 + 요일",
     "il concerto / è / giovedì → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "A che ora è il brindisi?", "질문은 «a che ora»로 시작해요",
     "a che ora / è / il brindisi / ? → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "La Serie A riprende sabato.", "주어 + 동사 + 요일",
     "la Serie A / riprende / sabato → ___", instr="문장 만들기", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "오류 찾기", "Giovedì", "2026년 12월 31일은 목요일이에요, 금요일이 아니에요.",
     "«Capodanno è venerdì 31 dicembre.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("A2", "오류 찾기", "La manovra", "«manovra»는 여성형이에요: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("B1", "오류 찾기", "2 gennaio", "세리에 A는 1월 2일에 다시 시작해요, 12월 31일이 아니에요.",
     "«La Serie A riprende il 31 dicembre.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("B2", "오류 찾기", "25", "산레모 캄피오니는 25명이에요, 24명이 아니에요.",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "단어 짝짓기",
            ["il brindisi", "il cenone", "il ponte", "l'esercizio provvisorio"],
            ["휴가 이틀, 집에서 엿새",
             "자정에 잔을 들어요",
             "국가는 한 달에 12분의 1을 써요",
             "12월 31일의 큰 저녁 식사"],
            ["b", "d", "a", "c"],
            ["brindisi = 자정의 잔 (b)", "cenone = 12월 31일 저녁 식사 (d)",
             "ponte = 두 휴일 사이의 휴가 (a)", "esercizio provvisorio = 12분의 1 (c)"],
            instr="단어와 뜻을 연결하세요")
f.head("G　DIALOGO IN PIAZZA", 22, OLIVE, 5)
f.ex("B1", "객관식", "A", "prenotazione = 예약한 자리",
     "— Per Milano serve la ___ gratuita. (A. prenotazione · B. lenticchia)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "a mezzanotte = 건배 시간",
     "— Il brindisi è ___. (A. a mezzanotte · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "quanto costa? = 가격을 묻는 말",
     "— Quanto ___ il cenone classico? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "pagare con carta = 카드로 내요",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "광장 축제는 12월 31일이에요.",
     "— La festa in piazza è il ___ dicembre. (A. 31 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Giovedì 31 dicembre festeggio il Capodanno in piazza con i miei amici. "
          "La sera comincia con il cenone a casa di mia sorella: lenticchie, cotechino e un dolce. "
          "Alle undici andiamo in piazza per il concerto: c'è tanta gente e la musica è bellissima. "
          "A mezzanotte facciamo il conto alla rovescia e brindiamo con lo spumante: «Buon anno!» "
          "Il mio proposito per il 2027 è semplice: leggere un libro in italiano ogni mese. "
          "Il primo gennaio dormo fino a tardi e guardo il concerto della Fenice in televisione.")
NWORDS = len(MODELO.split())
f.bridge(f"쓰기 과제예요 (정답이 하나만 있는 것은 아니에요). 모범 글({NWORDS}단어)이 아래에 있어요.")
f.ex("B1", "쓰기", "(열린 과제, 모범 글은 아래에 있어요)", f"H 상자의 모범 글({NWORDS}단어)",
     "«La mia notte di Capodanno» Scrivi 80–100 parole: la cena, la piazza, il tuo proposito.", instr="쓰세요", size=15.5, gap=1)
f.para("모범 글: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "편지 쓰기와 읽기: 쓰기는 이번 주 마지막 연습이에요.",
            "사진: 요하네스 페르메이르 — 위키미디어 공용, 퍼블릭 도메인")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　정답 — 면별로 정리: 번호로 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "모든 정답에 짧은 설명이 있어요 · ✓ = 쓰기 과제", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제 {pg} 면 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
