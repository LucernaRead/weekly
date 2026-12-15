# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-fr/svg"
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("말 공부　Langue", "Lucerna", "언어 포커스　세 가지 레벨, 세 가지 주제　Trois niveaux, trois thèmes")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　요일과 날짜 — '-에'", 24)
a.para("크리스마스는 금요일이에요. 동지는 12월 22일 화요일이에요. 날짜와 요일 뒤에는 '-에'를 써요. '12월 25일에 가요대전이 열려요.'", 21.5)
a.para("오늘은 무슨 요일이에요? 내일은 며칠이에요? 날짜를 말할 때는 '-에'를 잊지 마세요.", 21.5)
a.glossline("요일 jour de la semaine · 날짜 date · 잊다 oublier.")
a.ex("A2", "Compléter la phrase", "에", "Après la date : « -에 »",
     "동지는 12월 22일___ 있어요.", instr="Compléter", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "A", "Noël tombe un vendredi",
     "맞는 말은 어느 것이에요? A. 크리스마스는 금요일이에요 · B. 크리스마스는 금요일에이에요 · C. 크리스마스는 금요일해요", size=20.5, gap=10)
a.ex("A2", "Compléter la phrase", "에", "25 déc. : Gayo Daejeon",
     "12월 25일___ 가요대전이 열려요.", instr="Compléter", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "A", "Dongji : mardi 22 déc.",
     "동지는 무슨 요일이에요? A. 화요일 · B. 금요일 · C. 일요일", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　'-부터 -까지' — 기간", 24)
b.para("가요대전은 12월 24일부터 25일까지 열려요. 광화문 마켓은 오후 5시 30분부터 밤 10시까지예요. '-부터'는 시작, '-까지'는 끝을 말해요.", 21.5)
b.para("연휴는 금요일부터 일요일까지예요. 기간을 말할 때는 두 말을 함께 써요.", 21.5)
b.glossline("-부터 à partir de … · -까지 jusqu'à … · 기간 période.")
b.ex("B1", "Compléter la phrase", "부터", "Dès le 24 déc.",
     "가요대전은 12월 24일___ 25일까지 열려요.", instr="Compléter", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "A", "Jours de congé du vendredi au dimanche",
     "맞는 말은 어느 것이에요? A. 연휴는 금요일부터 일요일까지예요 · B. 연휴는 금요일까지 일요일부터예요 · C. 연휴는 금요일에 일요일에예요", size=20.5, gap=10)
b.ex("B1", "Compléter la phrase", "까지", "Marché jusqu'à 22 h",
     "광화문 마켓은 밤 10시___ 열려요.", instr="Compléter", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "B", "Fête des lanternes jusqu'au 31 janv.",
     "빛초롱축제는 언제까지 열려요? A. 12월 25일 · B. 내년 1월 31일 · C. 12월 27일", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　'처음으로'와 '-이래'", 24)
c.para("가요대전이 처음으로 이틀 동안 열려요. 독감 입원은 2020년 이래 가장 많아요. '처음으로'는 첫 번째라는 뜻이에요. '-이래'는 그때부터 지금까지를 말해요.", 21.5)
c.para("지수가 연말 진행을 맡는 것은 처음이에요. 처음인 일과 오래간만인 일을 나눠 말하세요.", 21.5)
c.glossline("처음으로 pour la 1re fois · -이래 depuis · 오래간만 ça fait longtemps.")
c.ex("B2", "Compléter la phrase", "처음으로", "Deux jours pour la première fois",
     "가요대전이 ___ 이틀 동안 열려요.", instr="Compléter", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "A", "Record depuis 2020",
     "맞는 말은 어느 것이에요? A. 2020년 이래 가장 많아요 · B. 2020년 이래 가장 적어요 · C. 2020년 이래 처음이에요", size=20.5, gap=10)
c.ex("B2", "Compléter la phrase", "이래", "Record depuis 2020",
     "독감 입원은 2020년 ___ 가장 많아요.", instr="Compléter", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "A", "Jisoo présente un gala de fin d'année pour la 1re fois",
     "지수에게 처음인 일은 무엇이에요? A. 연말 가요 축제 진행 · B. 가수 활동 · C. 크리스마스 무대", size=20.5, gap=10)
c.end_report()

bx = COLX[3]
errs = [
    ("「금요일는 바빠요」", "→ 받침이 있으면 '은'을 써요: '금요일은 바빠요'.", "Avec batchim, on dit « 은 »."),
    ("「사흘연휴예요」", "→ 띄어 써요: '사흘 연휴예요'.", "« 사흘 연휴 » avec une espace."),
    ("「이틀동안 열려요」", "→ 띄어 써요: '이틀 동안 열려요'.", "Espace avant « 동안 »."),
    ("「독감를 조심해요」", "→ 받침이 있으면 '을'을 써요: '독감을 조심해요'.", "Avec batchim, on dit « 을 »."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44 - 80 if errs.index(r) == 1 else CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "실수 병원　Clinique des erreurs", 23, "sans", True, OLIVE)
yy3 += 54
for i, (wrong, right, cn) in enumerate(errs):
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44 - 80 if i == 1 else CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「~는 게 좋아요」 — '마스크를 쓰는 게 좋아요. 일찍 예약하는 게 좋아요.' 권할 때 쓰는 틀이에요."
wcn = "« ~는 게 좋아요 » = « il vaut mieux … » (conseil)."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "이번 주의 틀　La structure", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「안녕하세요. 저는 민준이에요. 동지에는 팥죽을 먹고, 크리스마스에는 가요대전을 보고 싶어요.」 — 독자 편지의 예"
lcn = "Lettre d'exemple de la rédaction, pas une vraie lettre."
lko = "알려요: 이 편지는 편집부가 쓴 예예요. 독자 편지와 8면 쓰기 우수작은 아직 오지 않았어요. VOL.10으로 이어져요."
lcn2 = "Précision : aucune vraie lettre ni meilleur texte (p. 8) avant le bouclage ; l'exemple reste, suite au VOL.10."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 12 + len(wrap(lko, "serif", False, 20.5, 340)) * 29 + 12 + len(wrap(lcn2, "sans", False, 20, CW - 44)) * 29 + 66
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "독자의 편지　Courrier des lecteurs", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lko, 20.5, "serif", False, INK, 340, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn2, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

iy7 = 1180
image(p, "rink1893.jpg", MX, iy7, span_x(0, 3)[1], 380)
cy7 = caption(p, MX, iy7 + 380, span_x(0, 3)[1],
        "1893년 캐나다 몬트리올 빅토리아 링크의 하키 경기. 얼음 위에서 하는 운동은 오래됐어요.",
        "Photo : William Notman & Son — Public domain (Wikimedia Commons) · photo d'archives")
print("P7 photo ends", cy7)

fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "이번 주의 문장　Phrases de la semaine (mot pour mot, tirées de ce numéro)", 27, "sans", True, OLIVE)
quotes = [
    ("「올해 크리스마스는 금요일이에요」", "Cette année, Noël tombe un vendredi.", "1면"),
    ("「가요대전은 올해 처음으로 이틀 동안 열려요」", "Le Gayo Daejeon dure deux jours pour la première fois.", "3면"),
    ("「올해는 팥죽을 먹는 해예요」", "Cette année est une année à soupe de haricots rouges.", "2면"),
    ("「크리스마스 연휴에는 집에서 몰아보는 사람이 많아요」", "Pendant les fêtes de Noël, beaucoup regardent des séries à la maison, d'une traite.", "5면"),
    ("「겨울방학 시작 날은 학교마다 달라요」", "Les vacances d'hiver commencent à des dates différentes selon les écoles.", "5면"),
    ("「광주FC가 K리그1에 남았어요」", "Gwangju FC reste en K League 1.", "4면"),
    ("「독감 입원환자는 1,738명이에요」", "1 738 personnes hospitalisées pour la grippe.", "6면"),
    ("「연휴는 금요일부터 일요일까지예요」", "Les jours de congé vont du vendredi au dimanche.", "7면"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 124
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 124 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "다음 주　Prochain numéro (VOL.10)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "다음 주에는 연말 시상식 마지막 밤들과 새해 첫날 이야기를 전해요. 1월 1일 금요일도 사흘 연휴예요. 여러분의 편지와 8면 쓰기 우수작도 기다려요!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-mal.svg")
print("P7 saved, exercises so far:", len(REG))
