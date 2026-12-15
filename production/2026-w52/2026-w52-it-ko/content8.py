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
f.ex("B1", "객관식", "A", "수페르코파 결승은 12월 22일 화요일이에요.",
     "La finale di Supercoppa è martedì ___ dicembre. (A. 22 · B. 21)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "결승은 밀라노 산 시로에서 열려요.",
     "La finale si gioca a ___. (A. San Siro · B. Roma)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "라치오는 15라운드 뒤 승점 39점이에요.",
     "La Lazio ha ___ punti dopo 15 giornate. (A. 39 · B. 34)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "라치오–로마는 2–1로 끝났어요.",
     "Lazio–Roma finisce ___. (A. 2–1 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "크리스마스는 12월 25일 금요일이에요.",
     "Natale è venerdì ___ dicembre. (A. 25 · B. 26)", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "산레모 2027의 캄피오니는 25명이에요.",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "예산안 수정안은 약 6,558개예요.",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "새 영화 세 편은 12월 25일에 개봉해요.",
     "Tre film nuovi escono il ___ dicembre. (A. 25 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "객관식", "B", "산토 스테파노는 12월 26일 토요일이에요.",
     "Santo Stefano è... A. venerdì 25 dicembre · B. sabato 26 dicembre · C. domenica 27 dicembre", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "산레모 2027은 2월 16일부터 20일까지예요.",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "파네토네는 42.0%에게 꼭 필요해요.",
     "Il panettone è irrinunciabile per... A. il 42,0% · B. il 38,8% · C. il 53%", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "알타 바디아 회전 경기는 12월 21일 월요일이에요.",
     "Lo slalom in notturna in Alta Badia è... A. martedì 22 dicembre · B. lunedì 21 dicembre · C. mercoledì 23 dicembre", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "예산안은 12월 31일까지 승인되어야 해요.",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 31 dicembre · C. il 7 gennaio", size=15.5, gap=1)
f.ex("B2", "객관식", "B", "«Il governo propone»는 아직 법이 아니에요.",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "가장 많이 검색된 스포츠 선수는 야닉 시너예요.",
     "Lo sportivo più cercato del 2026 è... A. Valentino Rossi · B. Jannik Sinner · C. Alex Vinatzer", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "세리에 A는 1월 2일 토요일에 다시 시작해요.",
     "La Serie A riprende... A. sabato 2 gennaio · B. sabato 26 dicembre · C. giovedì 7 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: martedì 22 dicembre guarda la finale di Supercoppa in televisione con suo fratello, tifoso della Lazio. Marco vive a Milano: martedì sera va a San Siro con sua madre. Venerdì 25 dicembre Giulia va al cinema a vedere «Salute!», Marco prepara il pandoro. Sabato 26 dicembre Giulia guarda la pallavolo, Marco va a trovare i nonni con gli avanzi del pranzo.", 16.5, lh=1.3, split=False)
f.ex("A2", "객관식", "B", "줄리아는 텔레비전으로 결승을 봐요.",
     "Chi guarda la finale in televisione? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "화요일 저녁에 마르코는 산 시로에 가요.",
     "Marco, martedì sera, va... A. a San Siro · B. al cinema · C. a scuola", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "산토 스테파노는 12월 26일 토요일이에요.",
     "Santo Stefano è sabato... A. 26 dicembre · B. 25 dicembre · C. 27 dicembre", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "가장 좋은 제목은 «Una settimana di Natale»이에요.",
     "Il titolo migliore è... A. «Una settimana di Natale» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "Martedì è il 22 dicembre.", "요일이 먼저 와요.",
     "martedì / è / il 22 dicembre → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "La finale è martedì.", "주어 + 동사 + 요일",
     "la finale / è / martedì → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "A che ora è la finale?", "질문은 «a che ora»로 시작해요.",
     "a che ora / è / la finale / ? → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "Il mercatino chiude a Bolzano.", "주어 + 동사 + 장소",
     "il mercatino / chiude / a Bolzano → ___", instr="문장 만들기", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "오류 찾기", "Martedì", "2026년 12월 22일은 월요일이 아니라 화요일이에요.",
     "«La finale è lunedì 22 dicembre.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("A2", "오류 찾기", "La manovra", "«manovra»는 여성형이에요: la manovra.",
     "«Il manovra è legge.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("B1", "오류 찾기", "Venerdì", "크리스마스는 토요일이 아니라 12월 25일 금요일이에요.",
     "«Natale è sabato 25 dicembre.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("B2", "오류 찾기", "39 punti", "라치오는 34점이 아니라 승점 39점이에요.",
     "«La Lazio ha 34 punti.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "단어 짝짓기",
            ["la finale secca", "la capolista", "gli avanzi", "il solstizio"],
            ["일 년 중 가장 짧은 날",
             "단 한 경기가 트로피를 결정해요",
             "크리스마스 점심 뒤에 남은 음식",
             "순위표 맨 위, 선두 팀"],
            ["b", "d", "c", "a"],
            ["finale secca = 단판 경기 (b)", "capolista = 순위표 맨 위 (d)",
             "avanzi = 남은 음식 (c)", "solstizio = 가장 짧은 날 (a)"],
            instr="단어와 뜻을 연결하세요")
f.head("G　DIALOGO ALLO STADIO", 22, OLIVE, 5)
f.ex("B1", "객관식", "A", "biglietti = 경기장 좌석",
     "— Cerco due ___ per Inter–Lazio. (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "alle 21 = 경기 시간",
     "— La partita comincia ___. (A. alle 21 · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "quanto costa? = 얼마예요?",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "pagare con carta = 카드로 내기",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "결승은 12월 22일 산 시로에서 열려요.",
     "— La finale è il ___ dicembre. (A. 22 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Martedì 22 dicembre vado a San Siro con mia madre a vedere la finale di Supercoppa. "
          "Alle 21 la partita comincia: Inter e Lazio, una sola sera, un solo trofeo. "
          "Mia madre tifa Lazio, perché è prima in classifica e non ha mai perso. "
          "Io dico che l'Inter è più forte nelle finali: ha già vinto campionato e Coppa. "
          "Alla fine, chi vince alza la coppa sotto le luci di Milano. "
          "Il biglietto costa poco, e la sera è fredda ma bellissima. "
          "Una finale, due squadre, una sola notte: la Supercoppa è tornata a casa.")
NWORDS = len(MODELO.split())
f.bridge(f"작문 과제예요 (정답이 하나만 있는 게 아니에요). 모범 답안({NWORDS} 단어)은 아래에 있어요.")
f.ex("B1", "쓰기", "(열린 과제, 모범 답안은 아래에)", f"H 상자의 모범 답안({NWORDS} 단어)",
     "«Una sera a San Siro» Scrivi 80–100 parole: la finale, le due squadre, il tuo pronostico.", instr="쓰세요", size=15.5, gap=1)
f.para("모범 답안: " + MODELO, 16, lh=1.3, split=False)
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
p.text(RIGHT, 1382, "모든 정답에 짧은 설명이 있어요 · ✓ = 작문 과제", 19.5, "sans", False, GREY, anchor="end")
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
