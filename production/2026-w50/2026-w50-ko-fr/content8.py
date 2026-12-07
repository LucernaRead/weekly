# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 시험과 답 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("시험과 답　Test et réponses", "Lucerna", "제8면　이번 주의 큰 시험 + 모든 답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　이번 주 연표", 21, OLIVE, 5)
f.ex("B1", "Texte à trous", "A", "Meilleur jour du kimjang à Gangneung : 12 décembre",
     "강릉 김장 적기는 12월 ___일이에요. (A. 12 · B. 13)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Meilleur jour du kimjang à Gwangju : 13 décembre",
     "광주 김장 적기는 12월 ___일이에요. (A. 12 · B. 13)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Résultat de l'examen des recours du HanNeungGeom le 7 décembre",
     "한능검 심의 결과는 12월 ___일에 나와요. (A. 7 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Résultats du CSAT le 11 décembre",
     "수능 성적은 12월 ___일에 나와요. (A. 7 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Le Festival d'hiver de Séoul ouvre le 11 décembre",
     "서울윈터페스티벌은 12월 ___일에 열려요. (A. 11 · B. 9)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Barrage, match retour le 12 décembre",
     "승강 2차전은 12월 ___일에 열려요. (A. 9 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Oak Valley ouvre le 11 décembre (prévu)",
     "오크밸리는 12월 ___일에 개장 예정이에요. (A. 11 · B. 4)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Débuts de NMIXX au Japon le 9 décembre",
     "NMIXX 일본 데뷔는 12월 ___일이에요. (A. 9 · B. 12)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "Choix multiple", "A", "Meilleur jour du kimjang à Gangneung : 12 décembre",
     "강릉 김장 적기는 언제예요? A. 12월 12일 · B. 12월 13일 · C. 12월 6일", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "Résultats du HanNeungGeom à 10 h",
     "한능검 결과는 몇 시에 나와요? A. 오전 9시 · B. 오전 10시 · C. 오후 2시", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "A", "Festival d'hiver de Séoul : 52 jours",
     "서울윈터페스티벌은 며칠 동안 열려요? A. 52일 · B. 14일 · C. 7일", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "Unfold X se termine le 9 décembre",
     "언폴드엑스는 언제 끝나요? A. 12월 11일 · B. 12월 9일 · C. 11월 26일", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "A", "Prix de popularité, groupe féminin : NMIXX",
     "AAA 인기상 여자 그룹 수상자는 누구예요? A. NMIXX · B. 스트레이 키즈 · C. 쯔위", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "A", "L'album de Mark compte 12 chansons",
     "마크의 정규 앨범에는 노래가 몇 곡 있어요? A. 12곡 · B. 7곡 · C. 10곡", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "Décembre plus chaud que la normale : 50 %",
     "12월 기온이 평년보다 높을 확률은 얼마예요? A. 40% · B. 50% · C. 10%", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "Barrage retour au stade de la Coupe du monde de Gwangju",
     "승강 2차전은 어디에서 열려요? A. 광주월드컵경기장 · B. 서울월드컵경기장 · C. 제주월드컵경기장", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("민준이는 청년이에요. 금요일에는 성적표를 받아요. 토요일에는 가족과 함께 윈터페스티벌에 가요. 일요일에는 집에서 NMIXX 쇼케이스를 봐요. 월요일에는 학교에서 방학 계획을 세워요. 민준이는 크리스마스를 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "A", "Minjun récupère son bulletin vendredi",
     "민준이는 금요일에 무엇을 해요? A. 성적표를 받아요 · B. 김장을 해요 · C. 스키를 타요", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "B", "Minjun va au Festival d'hiver en famille samedi",
     "토요일에 민준이는 무엇을 해요? A. AAA를 봐요 · B. 윈터페스티벌에 가요 · C. 시험을 봐요", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "Minjun regarde le showcase de NMIXX chez lui dimanche",
     "일요일에 민준이는 무엇을 해요? A. NMIXX 쇼케이스를 봐요 · B. 단풍을 봐요 · C. 김치를 담가요", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "Minjun prépare ses vacances d'hiver à l'école lundi",
     "월요일에 민준이는 무엇을 해요? A. 시험을 봐요 · B. 방학 계획을 세워요 · C. 스키를 타요", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "Faire des phrases", "저는 금요일에 성적표를 받아요.", "Ordre des mots : sujet + temps + objet + verbe",
     "저는 / 금요일에 / 성적표를 / 받아요 → ___", instr="Faire des phrases", size=13.8, gap=0)
f.ex("A2", "Faire des phrases", "우리는 토요일에 윈터페스티벌에 가요.", "Sujet + temps + lieu + verbe",
     "우리는 / 토요일에 / 윈터페스티벌에 / 가요 → ___", instr="Faire des phrases", size=13.8, gap=0)
f.ex("B1", "Faire des phrases", "민준이는 일요일에 쇼케이스를 봐요.", "Sujet + temps + objet + verbe",
     "민준이는 / 일요일에 / 쇼케이스를 / 봐요 → ___", instr="Faire des phrases", size=13.8, gap=0)
f.ex("B1", "Faire des phrases", "수험생은 12월 11일에 성적을 받아요.", "Pour le moment d'une action, on met 「에」",
     "수험생은 / 12월 11일에 / 성적을 / 받아요 → ___", instr="Faire des phrases", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "Traduire", "Le 11 décembre est un vendredi.", "Voir page 1",
     "12월 11일은 금요일이에요. → ___", instr="Traduire", size=13.8, gap=0)
f.ex("A2", "Traduire", "Le meilleur jour du kimjang à Gangneung est le 12 décembre.", "Voir page 2",
     "강릉 김장 적기는 12월 12일이에요. → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B1", "Traduire", "Le Festival d'hiver de Séoul dure 52 jours.", "Voir page 3",
     "서울윈터페스티벌은 52일 동안 열려요. → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B2", "Traduire", "일요일에는 가족과 쇼케이스를 봐요.", "Voir la question 135, partie D, page 8",
     "Dimanche, je regarde le showcase en famille. → ___", instr="Traduire", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "Apparier",
            ["성적표", "윈터페스티벌", "승강전", "컴백"],
            ["12월 11일에 나오는 것",
             "새 노래가 나오는 일",
             "12월 11일부터 52일 동안 열리는 축제",
             "광주FC가 나가는 경기"],
            ["a", "c", "d", "b"],
            ["성적표 = bulletin délivré le 11 décembre a", "윈터페스티벌 = festival de 52 jours dès le 11 décembre c", "승강전 = le match que joue Gwangju FC d", "컴백 = une nouvelle chanson sort b"],
            instr="Associer le mot à son sens")
f.head("G　도서관에서", 21, OLIVE, 5)
f.ex("B1", "Texte à trous", "A", "Récupérer son bulletin vendredi",
     "— 금요일에 무엇을 해요? — ___을 받아요. (A. 성적표 · B. 수능)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Meilleur jour du kimjang à Gangneung : 12 décembre",
     "— 강릉 김장 적기는 언제예요? — 12월 ___일이에요. (A. 13 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Le Festival d'hiver de Séoul ouvre le 11 décembre",
     "— 서울윈터페스티벌은 언제 열려요? — 12월 ___일에 열려요. (A. 11 · B. 9)", size=13.8, gap=0, bw=334)
f.ex("B1", "Texte à trous", "B", "Prix de popularité, solo féminine : Tzuyu",
     "— AAA 인기상 여자 솔로 수상자는 누구예요? — ___예요. (A. 김혜윤 · B. 쯔위)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Oak Valley ouvre le 11 décembre (prévu)",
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
f.ex("B1", "Écrire", "(exercice ouvert — texte modèle ci-dessous)", f"Texte modèle dans la partie H de cette page ({NCHARS} caractères)",
     "「12월 11일 금요일, 나의 하루」에 대해 150~200자로 쓰세요. 성적, 축제, 스키 중에서 하나를 고르세요.", instr="Écrire", size=13.8, gap=0)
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
p.text(MX, 1302, "답　Corrigé — par page ; trouvez votre numéro", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Chaque exercice a une petite note en français　✓ = exercice d'écriture avec texte modèle", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제{pg}면 —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Écrire":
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
