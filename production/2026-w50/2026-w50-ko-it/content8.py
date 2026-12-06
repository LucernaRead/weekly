# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 시험과 답 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("시험과 답　Test e risposte", "Lucerna", "제8면　이번 주의 큰 시험 + 모든 답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　이번 주 연표", 21, OLIVE, 5)
f.ex("B1", "Testo con buchi", "A", "Kimjang a Gangneung: 12 dicembre",
     "강릉 김장 적기는 12월 ___일이에요. (A. 12 · B. 13)", size=13.8, gap=0)
f.ex("B1", "Testo con buchi", "B", "Kimjang a Gwangju: 13 dicembre",
     "광주 김장 적기는 12월 ___일이에요. (A. 12 · B. 13)", size=13.8, gap=0)
f.ex("B1", "Testo con buchi", "A", "Ricorso storia coreana: 7 dicembre",
     "한능검 심의 결과는 12월 ___일에 나와요. (A. 7 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Testo con buchi", "B", "I risultati del CSAT escono l’11 dicembre",
     "수능 성적은 12월 ___일에 나와요. (A. 7 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Testo con buchi", "A", "Il festival invernale di Seul apre l’11 dicembre",
     "서울윈터페스티벌은 12월 ___일에 열려요. (A. 11 · B. 9)", size=13.8, gap=0)
f.ex("B1", "Testo con buchi", "B", "Il ritorno dello spareggio è il 12 dicembre",
     "승강 2차전은 12월 ___일에 열려요. (A. 9 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Testo con buchi", "A", "L’apertura di Oak Valley è prevista per l’11 dicembre",
     "오크밸리는 12월 ___일에 개장 예정이에요. (A. 11 · B. 4)", size=13.8, gap=0)
f.ex("B1", "Testo con buchi", "A", "Le NMIXX debuttano in Giappone il 9 dicembre",
     "NMIXX 일본 데뷔는 12월 ___일이에요. (A. 9 · B. 12)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "Scelta multipla", "A", "Kimjang a Gangneung: 12 dicembre",
     "강릉 김장 적기는 언제예요? A. 12월 12일 · B. 12월 13일 · C. 12월 6일", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "I risultati dell’esame di storia coreana escono alle 10:00",
     "한능검 결과는 몇 시에 나와요? A. 오전 9시 · B. 오전 10시 · C. 오후 2시", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "Il festival invernale di Seul dura 52 giorni",
     "서울윈터페스티벌은 며칠 동안 열려요? A. 52일 · B. 14일 · C. 7일", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Unfold X: ultimo giorno il 9 dicembre",
     "언폴드엑스는 언제 끝나요? A. 12월 11일 · B. 12월 9일 · C. 11월 26일", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "Popolarità AAA, gruppo femminile: NMIXX",
     "AAA 인기상 여자 그룹 수상자는 누구예요? A. NMIXX · B. 스트레이 키즈 · C. 쯔위", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "L’album di Mark ha 12 brani",
     "마크의 정규 앨범에는 노래가 몇 곡 있어요? A. 12곡 · B. 7곡 · C. 10곡", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Probabilità del 50% che dicembre sia più caldo della media",
     "12월 기온이 평년보다 높을 확률은 얼마예요? A. 40% · B. 50% · C. 10%", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "A", "Ritorno spareggio: Stadio Coppa del Mondo, Gwangju",
     "승강 2차전은 어디에서 열려요? A. 광주월드컵경기장 · B. 서울월드컵경기장 · C. 제주월드컵경기장", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("민준이는 청년이에요. 금요일에는 성적표를 받아요. 토요일에는 가족과 함께 윈터페스티벌에 가요. 일요일에는 집에서 NMIXX 쇼케이스를 봐요. 월요일에는 학교에서 방학 계획을 세워요. 민준이는 크리스마스를 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "Scelta multipla", "A", "Minjun ritira la pagella venerdì",
     "민준이는 금요일에 무엇을 해요? A. 성적표를 받아요 · B. 김장을 해요 · C. 스키를 타요", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "B", "Minjun va al festival invernale con la famiglia sabato",
     "토요일에 민준이는 무엇을 해요? A. AAA를 봐요 · B. 윈터페스티벌에 가요 · C. 시험을 봐요", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "A", "Minjun guarda lo showcase delle NMIXX a casa domenica",
     "일요일에 민준이는 무엇을 해요? A. NMIXX 쇼케이스를 봐요 · B. 단풍을 봐요 · C. 김치를 담가요", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Minjun fa il piano delle vacanze invernali a scuola lunedì",
     "월요일에 민준이는 무엇을 해요? A. 시험을 봐요 · B. 방학 계획을 세워요 · C. 스키를 타요", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "Formare frasi", "저는 금요일에 성적표를 받아요.", "soggetto, tempo, oggetto, verbo",
     "저는 / 금요일에 / 성적표를 / 받아요 → ___", instr="Formare frasi", size=13.8, gap=0)
f.ex("A2", "Formare frasi", "우리는 토요일에 윈터페스티벌에 가요.", "soggetto, tempo, luogo, verbo",
     "우리는 / 토요일에 / 윈터페스티벌에 / 가요 → ___", instr="Formare frasi", size=13.8, gap=0)
f.ex("B1", "Formare frasi", "민준이는 일요일에 쇼케이스를 봐요.", "soggetto, tempo, oggetto, verbo",
     "민준이는 / 일요일에 / 쇼케이스를 / 봐요 → ___", instr="Formare frasi", size=13.8, gap=0)
f.ex("B1", "Formare frasi", "수험생은 12월 11일에 성적을 받아요.", "Tempo dell’azione: «에»",
     "수험생은 / 12월 11일에 / 성적을 / 받아요 → ___", instr="Formare frasi", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "Tradurre", "L’11 dicembre è venerdì.", "Confronta con pagina 1",
     "12월 11일은 금요일이에요. → ___", instr="Tradurre", size=13.8, gap=0)
f.ex("A2", "Tradurre", "Il momento migliore per il kimjang a Gangneung è il 12 dicembre.", "Confronta con pagina 2",
     "강릉 김장 적기는 12월 12일이에요. → ___", instr="Tradurre", size=13.8, gap=0)
f.ex("B1", "Tradurre", "Il festival invernale di Seul dura 52 giorni.", "Confronta con pagina 3",
     "서울윈터페스티벌은 52일 동안 열려요. → ___", instr="Tradurre", size=13.8, gap=0)
f.ex("B2", "Tradurre", "일요일에는 가족과 쇼케이스를 봐요.", "Vedi domanda 135, D, p. 8",
     "La domenica guardo lo showcase con la famiglia. → ___", instr="Tradurre", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "Abbinare",
            ["성적표", "윈터페스티벌", "승강전", "컴백"],
            ["12월 11일에 나오는 것",
             "새 노래가 나오는 일",
             "12월 11일부터 52일 동안 열리는 축제",
             "광주FC가 나가는 경기"],
            ["a", "c", "d", "b"],
            ["성적표 = la pagella distribuita l’11 dicembre a", "윈터페스티벌 = festival di 52 giorni dall’11 dicembre c", "승강전 = la partita a cui partecipa il Gwangju FC d", "컴백 = l’uscita di una nuova canzone b"],
            instr="Parola e significato")
f.head("G　도서관에서", 21, OLIVE, 5)
f.ex("B1", "Testo con buchi", "A", "Ritira la pagella venerdì",
     "— 금요일에 무엇을 해요? — ___을 받아요. (A. 성적표 · B. 수능)", size=13.8, gap=0)
f.ex("B1", "Testo con buchi", "B", "Kimjang a Gangneung: 12 dicembre",
     "— 강릉 김장 적기는 언제예요? — 12월 ___일이에요. (A. 13 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Testo con buchi", "A", "Il festival invernale di Seul apre l’11 dicembre",
     "— 서울윈터페스티벌은 언제 열려요? — 12월 ___일에 열려요. (A. 11 · B. 9)", size=13.8, gap=0, bw=334)
f.ex("B1", "Testo con buchi", "B", "Il premio di popolarità AAA per la solista è di Tzuyu",
     "— AAA 인기상 여자 솔로 수상자는 누구예요? — ___예요. (A. 김혜윤 · B. 쯔위)", size=13.8, gap=0)
f.ex("B1", "Testo con buchi", "A", "L’apertura di Oak Valley è prevista per l’11 dicembre",
     "— 오크밸리는 언제 개장 예정이에요? — 12월 ___일에 개장 예정이에요. (A. 11 · B. 4)", size=13.8, gap=0, bw=354)
f.head("H　써 보기", 21, OLIVE, 5)
MODELO = ("12월 11일 금요일은 일찍 시작해요. "
          "아침에는 학교에서 성적표를 받아요. 성적표를 보니 기뻐요. "
          "점심에는 친구와 만나 따뜻한 음료를 마셔요. 친구와 이야기하니 마음이 가벼워요. "
          "오후에는 가족과 함께 광화문 마켓에 가요. "
          "불빛이 켜지면 거리가 환해져요. "
          "저녁에는 집에서 따뜻한 차를 마셔요. "
          "밤에는 윈터페스티벌 사진을 봐요. "
          "금요일 하루는 바쁘지만 즐거워요.")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"쓰기 문제예요 (정답은 하나가 아니에요). 아래에 {NCHARS}자의 예가 있어요.")
f.ex("B1", "Scrivere", "(compito libero — testo modello qui sotto)", f"Testo modello nella sezione H di questa pagina ({NCHARS} caratteri)",
     "「12월 11일 금요일, 나의 하루」에 대해 150~200자로 쓰세요. 성적, 축제, 스키 중에서 하나를 고르세요.", instr="Scrivere", size=13.8, gap=0)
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
p.text(MX, 1302, "답　Soluzioni — per pagina; cerca il tuo numero", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Ogni esercizio ha una breve nota in italiano　✓ = esercizio di scrittura con testo modello", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제{pg}면 —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Scrivere":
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
