# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 말 공부 (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("말 공부　Étude de la langue", "Lucerna", "언어 포커스　세 가지 레벨, 세 가지 주제　Trois niveaux, trois thèmes")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　김장철의 말", 24)
a.para("11월 30일은 서울 김장 적기예요. 김장철은 김장을 담그는 계절이에요. 김장은 가을에 온 가족이 함께 해요. 배추에 양념을 버무리면 시간이 지나면서 맛이 깊어져요. 갓 담근 김치는 아삭하고, 익은 김치는 신맛이 나요. 절임배추를 쓰면 시간을 아낄 수 있어요. 김치, 김장, 발효 — 세 말이 이번 주의 김장을 말해요.", 21.5)
a.para("김장을 담글 때는 이웃과 나누세요. 나누는 마음이 김장의 뜻이에요. 김장김치 한 통이 겨울 밥상을 따뜻하게 해요.", 21.5)
a.glossline("적기 = meilleur moment · 발효 = fermentation · 익다 = fermenter · 아삭하다 = croquant")
a.ex("A2", "Compléter", "김장철", "La saison où l’on fait le kimchi = 김장철",
     "김장을 담그는 계절을 ___이라고 해요.", instr="Compléter", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "A", "Meilleur jour du kimjang à Séoul : 30 nov.",
     "서울 김장 적기는 언제예요? A. 11월 30일 · B. 11월 27일 · C. 12월 2일", size=20.5, gap=10)
a.ex("A2", "Compléter", "절임배추", "Chou salé à l'avance",
     "미리 소금에 절인 배추를 ___라고 해요.", instr="Compléter", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "A", "L'assaisonnement contient des crevettes salées",
     "양념에 들어가는 것은 뭐예요? A. 새우젓 · B. 사과 · C. 야구공", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　한능검 날짜 세는 말", 24)
b.para("한국에서는 중요한 날까지 남은 날짜를 'D-5'처럼 써요. 오늘이 11월 23일, 한능검이 11월 28일이니까 오늘이 D-5예요. 토요일 11월 28일은 D-데이예요. D-데이는 '오늘이 바로 그날'이라는 뜻이에요.", 21.5)
b.para("한능검은 한국사능력검정시험의 줄임말이에요. 이번 시험은 심화만 봐요. 수험표는 11월 24일부터 받을 수 있어요. 결과는 12월 11일에 나와요.", 21.5)
b.glossline("줄임말 = abréviation · 심화 = avancé")
b.ex("B1", "Compléter", "D-5", "Le 23 nov. est J-5",
     "한능검까지 5일이 남았어요. 오늘이 ___예요.", instr="Compléter", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "B", "J-5 = 23 nov.",
     "D-5는 며칠이에요? A. 11월 28일 · B. 11월 23일 · C. 11월 30일", size=20.5, gap=10)
b.ex("B1", "Compléter", "데이", "Le 28 nov. est le jour J",
     "11월 28일은 D-___예요.", instr="Compléter", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "A", "J-5 veut dire : 5 jours restants",
     "맞는 말은 어느 것이에요? A. D-5는 5일이 남았다는 뜻이에요 · B. D-5는 5일이 지났어요 · C. D-5는 오늘이 시험 날이에요", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　'예정'과 '결과' 읽는 법", 24)
c.para("예정과 결과를 나눠야 해요. 예정은 아직 정해지지 않은 일, 결과는 끝난 뒤에 나온 일이에요. 수능은 11월 19일에 치러질 예정이에요. 성적은 12월 11일에 나와요. 아직 나오지 않은 결과를 예상으로 채우면 안 돼요.", 21.5)
c.para("그리고 '발표'와 '결과'도 나눠야 해요. 발표는 미리 알린 일정, 결과는 경기가 끝난 뒤에 나온 점수예요. K리그 37라운드는 11월 28~29일에 열릴 예정이에요. (4면)", 21.5)
c.glossline("예정 = prévu · 채우다 = remplir")
c.ex("B2", "Compléter", "예정", "Prévu ≠ arrivé (page 6)",
     "아직 정해지지 않은 일은 ___이라고 해요.", instr="Compléter", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "A", "Les résultats sortent le 11 déc.",
     "수능 성적은 언제 나와요? A. 12월 11일 · B. 11월 19일 · C. 11월 28일", size=20.5, gap=10)
c.ex("B2", "Compléter", "결과", "Les résultats ne viennent qu'après les matches",
     "K리그 ___는 경기가 끝난 뒤에 나와요.", instr="Compléter", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "B", "Distinguer annonces et résultats",
     "발표와 결과를 읽을 때 먼저 할 일은 뭐예요? A. 날짜만 보기 · B. 발표인지 결과인지 나누기 · C. 사진 보기", size=20.5, gap=10)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「수능뒤에 쉬어요」", "→ 띄어 써요: '수능 뒤에 쉬어요'.", "Après 「수능 뒤」, il faut un espace."),
    ("「한능검는 어려워요」", "→ 받침이 있으면 '은'을 써요: '한능검은 어려워요'.", "Avec une consonne finale, on met 「은」."),
    ("「김장를 해요」", "→ 받침이 있으면 '을'을 써요: '김장을 해요'.", "Avec une consonne finale, on met 「을」."),
    ("「서울는 커요」", "→ 받침이 있으면 '은'을 써요: '서울은 커요'.", "Avec une consonne finale, on met 「은」."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44 - 80 if errs.index(r) == 2 else CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "실수 병원　Clinique des fautes", 23, "sans", True, OLIVE)
yy3 += 54
for i, (wrong, right, cn) in enumerate(errs):
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44 - 80 if i == 2 else CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「〜면」 — '수능이 끝나면 공연을 봐요.' 나중에 하는 일을 말할 때 쓰는 틀이에요. 물어볼 때는 '〜면 뭐 해요?'라고 해요."
wcn = "Structure : « si / quand ~ ». Question : « 〜면 뭐 해요 ? »"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "이번 주의 틀　La structure", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「안녕하세요. 저는 수험생이에요. 수능이 끝난 뒤에는 공연을 봐요. 토요일에는 한능검 시험을 봐요. 일요일에는 가족과 김치를 나눠 먹어요. 김장철에는 가족과 함께 김장을 담가요.」 — 독자 편지의 예"
lcn = "Note de la rédaction : cette lettre est un exemple rédigé par la rédaction, pas une vraie lettre. Aucune vraie lettre ni aucun meilleur texte de la page 8 n'était arrivé au bouclage ; l'exemple reste et la promesse passe au VOL.6. À vous — deux phrases en coréen !"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "독자의 편지　Courrier des lecteurs", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42) + 10
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- kimchi-making photo (P7 gets a PD image) ----
iy7 = 1180
image(p, "kimchi-making2.jpg", MX, iy7, span_x(0, 3)[1], 380)
cy7 = caption(p, MX, iy7 + 380, span_x(0, 3)[1],
        "김치를 담그는 손. 김장철에 찍은 사진이에요. 김장 이야기는 2면에 있어요.",
        "사진: Anattadairy — CC0 (Wikimedia Commons) · 자료 사진")
print("P7 photo ends", cy7)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "이번 주의 문장　Phrases de la semaine (tirées de ce numéro)", 27, "sans", True, OLIVE)
quotes = [
    ("「11월 23일에는 한능검까지 5일이 남아요」", "Plus que 5 jours avant l’examen d’histoire, le 23 nov.", "1면"),
    ("「서울 김장 적기는 11월 30일이에요」", "Le meilleur jour du kimjang à Séoul est le 30 nov.", "2면"),
    ("「기상청 관측으로 내장산 절정은 11월 6일이었어요」", "Le service météo a observé le pic du Naejangsan le 6 nov.", "1면"),
    ("「서울이 조기 우승했어요」", "Séoul est champion avant la fin.", "4면"),
    ("「수능이 끝나면 수험생의 마음이 가벼워져요」", "Après le CSAT, les candidats se sentent plus légers.", "5면"),
    ("「시험의 공정성이 국민의 신뢰와 직결된다는 것이 이유예요」", "Des examens équitables sont directement liés à la confiance des citoyens — voilà pourquoi.", "6면"),
    ("「김장철은 김장을 담그는 계절이에요」", "La saison du kimjang, c’est la saison où l’on fait le kimchi.", "7면"),
    ("「예정과 결과를 나눠야 해요」", "Distinguer ce qui est prévu de ce qui est arrivé.", "7면"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 124
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 124 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "다음 주　La semaine prochaine (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "다음 주에는 K리그 최종전 소식을 전해요. 12월 5일과 6일, 순위가 확정돼요. 수능 성적과 한능검 결과는 12월 11일에 나와요. 서울 김장 적기 뒤이야기와 여러분의 편지, 8면 쓰기 우수작도 실어요. 기대해 주세요!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-mal.svg")
print("P7 saved, exercises so far:", len(REG))
