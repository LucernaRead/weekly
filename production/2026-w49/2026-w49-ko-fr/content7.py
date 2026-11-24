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
a.head("A2　크리스마스의 말", 24)
a.para("12월이 되면 서울 곳곳에 불빛이 켜져요. 백화점 앞에는 크리스마스 트리가 서 있어요. 트리에는 별과 작은 전구가 달려 있어요. 마켓에서는 따뜻한 음료를 마시고 작은 선물을 사요. 산타는 아이들에게 선물을 줘요. 크리스마스는 12월 25일이에요. 그날은 공휴일이에요.", 21.5)
a.para("크리스마스에는 가족과 함께 시간을 보내요. 집에서는 트리를 꾸미고 케이크를 먹어요. 밖에서는 불빛을 보러 가요. 추운 날씨에도 거리는 사람들로 북적여요.", 21.5)
a.glossline("불빛 = lumières · 트리 = sapin de Noël · 꾸미다 = décorer · 북적이다 = grouiller")
a.ex("A2", "Compléter", "크리스마스", "Noël, c'est le 25 décembre",
     "12월 25일은 ___예요.", instr="Compléter", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "A", "Des étoiles et des petites lumières sur le sapin",
     "크리스마스 트리에는 뭐가 달려 있어요? A. 별과 전구 · B. 야구공 · C. 김치", size=20.5, gap=10)
a.ex("A2", "Compléter", "크리스마스 마켓", "Boire des boissons chaudes au marché de Noël",
     "___에서는 따뜻한 음료를 마셔요.", instr="Compléter", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "A", "Noël, c'est le 25 décembre",
     "크리스마스는 언제예요? A. 12월 25일 · B. 12월 11일 · C. 12월 1일", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　최종전 날짜 세는 말", 24)
b.para("한국에서는 중요한 날까지 남은 날짜를 'D-5'처럼 써요. 오늘이 11월 30일, 파이널B 최종전이 12월 5일이니까 오늘이 D-5예요. 파이널A 최종전인 12월 6일은 D-6이에요. 토요일 12월 5일은 D-데이예요. D-데이는 '오늘이 바로 그날'이라는 뜻이에요.", 21.5)
b.para("최종전 날짜를 세어 봐요. 11월 30일에서 12월 5일까지는 5일이에요. 그래서 11월 30일을 'D-5'라고 해요. 날짜를 세는 말은 시험과 경기, 공연 날짜를 말할 때 자주 써요.", 21.5)
b.glossline("세다 = compter · 자주 = souvent · 뜻 = sens")
b.ex("B1", "Compléter", "D-5", "Le 30 novembre, c'est J-5",
     "파이널B까지 5일이 남았어요. 오늘이 ___예요.", instr="Compléter", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "B", "J-5 = 30 novembre",
     "D-5는 오늘이 며칠이에요? A. 12월 5일 · B. 11월 30일 · C. 12월 6일", size=20.5, gap=10)
b.ex("B1", "Compléter", "데이", "Le 5 décembre, c'est le jour J",
     "12월 5일은 D-___예요.", instr="Compléter", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "A", "J-5 veut dire : 5 jours restants",
     "맞는 말은 어느 것이에요? A. D-5는 5일이 남았다는 뜻이에요 · B. D-5는 5일이 지났어요 · C. D-5는 오늘이 시험 날이에요", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　'예정'과 '결과' 읽는 법", 24)
c.para("예정과 결과를 나눠야 해요. 예정은 아직 정해지지 않은 일, 결과는 끝난 뒤에 나온 일이에요. 수능 정답은 12월 1일에 확정될 예정이에요. 성적은 12월 11일에 나와요. 아직 나오지 않은 결과를 예상으로 채우면 안 돼요.", 21.5)
c.para("그리고 '발표'와 '결과'도 나눠야 해요. 발표는 미리 알린 일정, 결과는 경기가 끝난 뒤에 나온 점수예요. K리그 최종전은 12월 5일과 6일에 열릴 예정이에요. 결과는 경기가 끝난 뒤에 나와요. (4면)", 21.5)
c.glossline("예정 = prévu · 채우다 = remplir")
c.ex("B2", "Compléter", "예정", "Prévu ≠ arrivé (page 6)",
     "아직 정해지지 않은 일은 ___이라고 해요.", instr="Compléter", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "A", "Les résultats sortent le 11 déc.",
     "수능 성적은 언제 나와요? A. 12월 11일 · B. 12월 1일 · C. 11월 30일", size=20.5, gap=10)
c.ex("B2", "Compléter", "결과", "Les résultats ne viennent qu'après les matches",
     "K리그 ___는 경기가 끝난 뒤에 나와요.", instr="Compléter", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "B", "Distinguer annonces et résultats",
     "발표와 결과를 읽을 때 먼저 할 일은 뭐예요? A. 날짜만 보기 · B. 발표인지 결과인지 나누기 · C. 사진 보기", size=20.5, gap=10)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「12월5일에 만나요」", "→ 띄어 써요: '12월 5일에 만나요'.", "Laissez un espace : 「12월 5일」."),
    ("「최종전는 토요일이에요」", "→ 받침이 있으면 '은'을 써요: '최종전은 토요일이에요'.", "Avec une consonne finale, on met 「은」."),
    ("「김장를 담가요」", "→ 받침이 있으면 '을'을 써요: '김장을 담가요'.", "Avec une consonne finale, on met 「을」."),
    ("「서울는 추워요」", "→ 받침이 있으면 '은'을 써요: '서울은 추워요'.", "Avec une consonne finale, on met 「은」."),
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
wt = "「〜기 전에」 — '최종전이 시작되기 전에 표를 사요.' 보기 전에 준비할 때 쓰는 틀이에요. 물어볼 때는 '〜기 전에 뭐 해요?'라고 해요."
wcn = "Structure : « avant ~ ». Demandez : « 〜기 전에 뭐 해요 ? »"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "이번 주의 틀　La structure", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「안녕하세요. 저는 청년이에요. 토요일에는 K리그 최종전을 봐요. 일요일에는 AAA 무대를 봐요.」 — 독자 편지의 예"
lcn = "Lettre d'exemple, pas une vraie lettre."
lko = "알려요: 이 편지는 편집부가 쓴 예예요. 독자 편지와 8면 쓰기 우수작은 아직 오지 않았어요. VOL.7로 이어져요."
lcn2 = "Aucune vraie lettre ni meilleur devoir de la page 8 au bouclage ; l'exemple reste, la promesse vaut pour le VOL.7."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 12 + len(wrap(lko, "serif", False, 20.5, 340)) * 29 + 12 + len(wrap(lcn2, "sans", False, 20, CW - 44)) * 29 + 66
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "독자의 편지　Le coin des lecteurs", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lko, 20.5, "serif", False, INK, 340, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn2, 20, "sans", False, GREY, CW - 44, 1.42)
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
    ("「서울 김장 적기는 11월 30일이에요」", "Le meilleur jour du kimjang à Séoul, c'est le 30 novembre.", "1면"),
    ("「최종전은 12월 5일과 6일에 열려요」", "La finale a lieu les 5 et 6 décembre.", "1면"),
    ("「배추는 싸졌고, 새우젓은 비싸졌어요」", "Le chou chinois a baissé, la pâte de crevettes a augmenté.", "2면"),
    ("「서울윈터페스티벌은 12월 11일 금요일에 열려요」", "Le Festival d'hiver de Séoul ouvre vendredi 11 décembre.", "3면"),
    ("「FC서울은 이미 일곱 번째 우승을 확정했어요」", "Le FC Séoul a déjà assuré son septième titre.", "4면"),
    ("「AAA는 대만 가오슝에서 열려요」", "Les AAA ont lieu à Kaohsiung, à Taïwan.", "5면"),
    ("「김장 적기는 해마다 늦어지고 있어요」", "Le meilleur jour du kimjang recule chaque année.", "6면"),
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
p.text(MX + 28, py + 44, "다음 주　La semaine prochaine (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "다음 주에는 수능 성적과 한능검 결과를 전해요. 12월 11일에 나와요. 서울윈터페스티벌 개막 소식과 스키장 소식도 실어요. 여러분의 편지와 8면 쓰기 우수작도 기다려요. 기대해 주세요!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-mal.svg")
print("P7 saved, exercises so far:", len(REG))
