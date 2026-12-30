# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　평가와 정답", "La Lucerna", "이번 주의 큰 시험 + 모든 정답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "객관식", "A", "주현절은 1월 6일 수요일이에요",
     "L'Epifania è mercoledì ___ gennaio. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "Festa Nazionale della Befana는 우르바니아에서 열려요",
     "La Festa Nazionale della Befana è a ___. (A. Urbania · B. Milano)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "Lotteria 1등 상금은 500만이에요",
     "Il primo premio della Lotteria è di ___ milioni. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "세일은 1월 5일에 시작해요",
     "I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "개학은 1월 7일 목요일이에요",
     "Si torna a scuola giovedì ___ gennaio. (A. 7 · B. 6)", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "산레모 2027 캄피오니는 25명이에요",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "Lotteria 복권은 5유로예요",
     "Un biglietto della Lotteria costa ___ euro. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "«Cambiare l'acqua ai fiori»는 1월 5일에 개봉해요",
     "«Cambiare l'acqua ai fiori» esce il ___ gennaio. (A. 5 · B. 13)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "객관식", "B", "주현절은 1월 6일 수요일이에요",
     "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "산레모 2027은 2월 16일부터 20일까지 열려요",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 gennaio · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "종전 가격은 지난 30일 중 가장 낮은 가격이에요",
     "Il prezzo «prima» ai saldi è... A. il più basso degli ultimi 30 giorni · B. il più alto · C. inventato", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "Juventus–Torino는 1월 6일 12.30이에요",
     "Il derby Juventus–Torino è... A. il 5 gennaio · B. il 6 gennaio · C. il 10 gennaio", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "발 디 파사의 활강은 1월 9일 토요일이에요",
     "La discesa libera femminile in Val di Fassa è... A. domenica 10 gennaio · B. sabato 9 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("B2", "객관식", "B", "«Il governo propone»는 아직 법률이 아니에요",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "De Martino는 처음으로 산레모를 진행해요",
     "Stefano De Martino conduce Sanremo... A. da dieci anni · B. per la prima volta · C. mai", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "Inter–Juventus는 1월 10일 일요일이에요",
     "Inter–Juventus si gioca... A. domenica 10 gennaio · B. sabato 9 gennaio · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Urbania: martedì 5 gennaio va in piazza per la Festa della Befana e guarda la vecchina che scende dalla torre. Marco vive a Milano: mercoledì 6 gennaio guarda il Corteo dei Re Magi con i genitori. Giovedì 7 gennaio Giulia torna a scuola, Marco comincia a studiare per un esame all'università. Domenica 10 gennaio i due guardano Inter–Juventus in televisione.", 16.5, lh=1.3, split=False)
f.ex("A2", "객관식", "B", "Giulia는 탑에서 내려오는 베파나를 봐요",
     "Chi guarda la Befana che scende dalla torre? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "Marco는 밀라노에서 동방박사 행렬을 봐요",
     "Marco, mercoledì 6 gennaio, guarda... A. il Corteo dei Re Magi · B. la regata a Venezia · C. un film", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "베파나는 1월 6일이에요",
     "La Befana è mercoledì... A. 6 gennaio · B. 5 gennaio · C. 7 gennaio", size=15.5, gap=1)
f.ex("A2", "객관식", "A", "가장 좋은 제목은 «Una settimana di Epifania»예요",
     "Il titolo migliore è... A. «Una settimana di Epifania» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "Mercoledì è il 6 gennaio.", "요일이 먼저 와요",
     "mercoledì / è / il 6 gennaio → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "Il corteo è mercoledì.", "주어 + 동사 + 요일",
     "il corteo / è / mercoledì → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "A che ora è l'estrazione?", "질문은 «a che ora»로 시작해요",
     "a che ora / è / l'estrazione / ? → ___", instr="문장 만들기", size=15.5, gap=1)
f.ex("B1", "문장 만들기", "I saldi cominciano martedì.", "주어 + 동사 + 요일",
     "i saldi / cominciano / martedì → ___", instr="문장 만들기", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "오류 찾기", "Mercoledì", "2027년 1월 6일은 목요일이 아니라 수요일이에요",
     "«L'Epifania è giovedì 6 gennaio.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("A2", "오류 찾기", "5 gennaio", "세일은 6일이 아니라 1월 5일에 시작해요",
     "«I saldi cominciano il 6 gennaio.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("B1", "오류 찾기", "7 gennaio", "개학은 6일이 아니라 1월 7일이에요",
     "«Si torna a scuola il 6 gennaio.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.ex("B2", "오류 찾기", "25", "산레모 캄피오니는 24명이 아니라 25명이에요",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="고치세요", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "단어 짝짓기",
            ["la calza", "il cartellino", "il derby", "l'imponibile"],
            ["같은 도시 두 팀의 경기",
             "베파나의 과자가 든 양말",
             "세금을 계산하는 기초",
             "가격이 적힌 작은 표"],
            ["b", "d", "a", "c"],
            ["calza = 베파나의 과자 (b)", "cartellino = 가격이 적힌 표 (d)",
             "derby = 같은 도시 (a)", "imponibile = 세금의 기초 (c)"],
            instr="단어와 뜻을 연결하세요")
f.head("G　DIALOGO AI SALDI", 22, OLIVE, 5)
f.ex("B1", "객관식", "A", "taglia = 옷의 치수",
     "— Scusi, avete la ___ M di questo cappotto? (A. taglia · B. calza)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "sconto = 가격 인하",
     "— Che ___ c'è su questo capo? (A. sconto · B. derby)", size=15.5, gap=1)
f.ex("B1", "객관식", "B", "quanto costa? = 얼마예요?",
     "— Quanto ___ questo cappotto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "pagare con carta = 카드로 내요",
     "— Pago con ___. (A. carta · B. carbone)", size=15.5, gap=1)
f.ex("B1", "객관식", "A", "세일은 1월 5일에 시작해요",
     "— I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. "
          "La mattina trovo la calza con i dolci vicino alla finestra: cioccolato, caramelle e un pezzo di carbone di zucchero. "
          "Poi vado in centro con la mia famiglia per guardare il corteo dei Re Magi: ci sono costumi belli e tanta gente. "
          "Il pomeriggio andiamo al cinema a vedere un film nuovo. "
          "La sera guardiamo la Lotteria Italia in televisione, ma il nostro biglietto non vince. "
          "Giovedì si torna a scuola: le feste sono finite, ma gennaio è appena cominciato.")
NWORDS = len(MODELO.split())
f.bridge(f"쓰기 과제예요 (정답이 하나만 있는 것은 아니에요). 모범 글({NWORDS}단어)이 아래에 있어요.")
f.ex("B1", "쓰기", "(자유 주제, 모범 글은 아래에)", f"H 상자 속 모범 글({NWORDS}단어)",
     "«La mia Epifania» Scrivi 80–100 parole: la calza, la piazza, la sera.", instr="쓰세요", size=15.5, gap=1)
f.para("모범 글: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "편지 쓰기와 읽기: 쓰기는 이번 주 마지막 연습이에요.",
            "사진: Johannes Vermeer — Wikimedia Commons, 퍼블릭 도메인")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　정답 — 면마다, 번호로 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "모든 정답에 짧은 해설 · ✓ = 쓰기 과제", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— {pg}면 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
