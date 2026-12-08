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
f.ex("B1", "객관식", "A", "이탈리아의 듄스데이는 12월 16일 수요일이에요.",
     "Il Dunesday in Italia è mercoledì ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "«Dune – Parte Tre»는 빌뇌브 감독의 영화예요.",
     "«Dune – Parte Tre» è di ___. (A. Villeneuve · B. Özpetek)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "라치오는 14라운드 뒤 36점이에요.",
     "La Lazio ha ___ punti dopo 14 giornate. (A. 36 · B. 33)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "볼로냐–로마는 1–0으로 끝나요.",
     "Bologna–Roma finisce ___. (A. 1–0 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "IMU 잔금은 12월 16일에 내야 해요.",
     "Il saldo IMU scade il ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "«Sarà Sanremo»는 12월 11일이에요.",
     "«Sarà Sanremo» è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "예산안 수정안은 약 6,558개예요.",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "외즈페테크 감독의 영화는 12월 17일에 개봉해요.",
     "Il film di Özpetek esce il ___ dicembre. (A. 17 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "객관식", "B", "미국의 듄스데이는 12월 18일 금요일이에요.",
     "Il Dunesday negli Stati Uniti è... A. mercoledì 16 dicembre · B. venerdì 18 dicembre · C. domenica 20 dicembre", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "산레모 2027은 2월 16일부터 20일까지 열려요.",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "모레티 감독의 영화는 관객 수 1위예요.",
     "Il film di Moretti è primo per... A. numero di spettatori · B. incassi · C. durata", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "두오모 시장은 1월 6일에 문을 닫아요.",
     "Il Mercatino in Duomo chiude... A. il 20 dicembre · B. il 6 gennaio · C. il 25 dicembre", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "예산안은 12월 30–31일까지 승인받아야 해요.",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 30–31 dicembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "객관식", "B", "«Il governo propone»는 아직 법률이 아니에요.",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "알렉스 폰타나는 제이크 라 푸리아 팀이었어요.",
     "Alex Fontana era nella squadra di... A. Emma Marrone · B. Jake La Furia · C. Stefano De Martino", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "크리스마스 휴전은 1월 7일까지 이어져요.",
     "La tregua di Natale dura fino a... A. giovedì 7 gennaio · B. domenica 20 dicembre · C. venerdì 25 dicembre", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: mercoledì 16 dicembre va al cinema a vedere «Dune – Parte Tre» con suo fratello. Marco vive a Milano: giovedì 17 dicembre va a vedere il film di Özpetek con sua madre. Venerdì 18 dicembre Giulia compra i regali al mercatino, Marco prepara il panettone. Sabato 19 dicembre Giulia guarda la finale di «Ballando», Marco guarda Roma–Juventus.", 16.5, lh=1.3, split=False)
f.ex("A2", "객관식", "B", "줄리아는 듄을 보러 가요.",
     "Chi va a vedere Dune? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "12월 17일 목요일 마르코는 외즈페테크 영화를 보러 영화관에 가요.",
     "Marco, giovedì 17 dicembre, va... A. al cinema a vedere Özpetek · B. al mercatino · C. a scuola", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "«Ballando» 결승은 12월 19일 토요일이에요.",
     "La finale di «Ballando» è sabato... A. 19 dicembre · B. 17 dicembre · C. 16 dicembre", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "가장 좋은 제목은 «Una settimana al cinema»예요.",
     "Il titolo migliore è... A. «Una settimana al cinema» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "Mercoledì è il 16 dicembre.", "요일이 먼저 와요.",
     "mercoledì / è / il 16 dicembre → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "Il Dunesday è mercoledì.", "주어 + 동사 + 요일",
     "il Dunesday / è / mercoledì → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "A che ora è la finale?", "질문은 «a che ora»로 시작해요.",
     "a che ora / è / la finale / ? → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "Il mercatino apre a Milano.", "주어 + 동사 + 장소",
     "il mercatino / apre / a Milano → ___", instr="문장 만들기", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "오류 찾기", "Mercoledì", "2026년 12월 16일은 수요일이지 화요일이 아니에요.",
     "«Il Dunesday è martedì 16 dicembre.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("A2", "오류 찾기", "La manovra", "«manovra»는 여성형이에요: la manovra.",
     "«Il manovra è legge.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("B1", "오류 찾기", "18 dicembre", "파업은 12월 18일 금요일이지 19일이 아니에요.",
     "«Lo sciopero è venerdì 19 dicembre.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("B2", "오류 찾기", "36 punti", "라치오는 36점이지 33점이 아니에요.",
     "«La Lazio ha 33 punti.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "단어 짝짓기",
            ["il Dunesday", "la capolista", "la tredicesima", "l'Avvento"],
            ["성탄 전 네 번의 주일",
             "듄과 어벤져스가 함께 개봉하는 날",
             "12월에 받는 한 달치 월급",
             "순위 1위, 선두 팀"],
            ["b", "d", "c", "a"],
            ["Dunesday = 듄과 어벤져스가 나오는 날 (b)", "capolista = 순위 1위 (d)", "tredicesima = 한 달치 월급 (c)", "Avvento = 성탄 전 네 번의 주일 (a)"],
            instr="단어와 뜻을 연결하세요")
f.head("G　DIALOGO AL CINEMA", 22, OLIVE, 5)
f.ex("B1", "객관식", "A", "biglietti = 영화관 좌석",
     "— Cerco due ___ per «Dune – Parte Tre». (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "due ore e mezza = 영화 상영 시간",
     "— Il film dura ___. (A. due ore e mezza · B. tre euro)", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "quanto costa? = 얼마예요?",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "pagare con carta = 카드로 내기",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "«Dune»은 이탈리아에서 12월 16일에 개봉해요.",
     "— «Dune» esce il ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 16 dicembre vado al cinema con mio fratello a vedere «Dune – Parte Tre». "
          "Alle 20.45 il film comincia: il deserto di Arrakis, la sabbia, le dune. "
          "Mio fratello, invece, vuole vedere «Avengers: Doomsday»: dice che i supereroi sono più divertenti. "
          "Io dico che Dune è più bello: la storia, le immagini, la musica. "
          "Alla fine vediamo Dune, e giovedì torniamo per il film di Özpetek. "
          "Il biglietto costa poco, e il popcorn è buono. "
          "Una sera al cinema, due film, un solo giorno: il Dunesday.")
NWORDS = len(MODELO.split())
f.bridge(f"작문 주제(정답이 하나만 있는 게 아니에요). 모범 답안({NWORDS} 단어)은 아래에 있어요.")
f.ex("B1", "쓰기", "(열린 과제, 모범 답안은 아래에 있어요)", f"H 구역의 모범 답안({NWORDS} 단어)",
     "«Una sera al cinema» Scrivi 80–100 parole: una sera al cinema, i film, il tuo pronostico.", instr="쓰기", size=15.5, gap=1)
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
