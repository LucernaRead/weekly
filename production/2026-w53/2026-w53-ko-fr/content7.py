# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-fr/svg"
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("말 공부　Langue", "Lucerna", "언어 포커스　세 가지 레벨, 세 가지 주제　Trois niveaux, trois thèmes")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　요일과 날짜 — '-에'", 24)
a.para("제야는 목요일이에요. 신정은 1월 1일 금요일이에요. 날짜와 요일 뒤에는 '-에'를 써요. '12월 31일에 종이 울려요.'", 21.5)
a.para("오늘은 무슨 요일이에요? 내일은 며칠이에요? 날짜를 말할 때는 '-에'를 잊지 마세요.", 21.5)
a.glossline("요일 jour de la semaine · 날짜 date · 잊다 oublier.")
a.ex("A2", "Compléter la phrase", "에", "Après une date, on met -에",
     "신정은 1월 1일___ 있어요.", instr="Texte à trous", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "A", "La Saint-Sylvestre est un jeudi",
     "맞는 말은 어느 것이에요? A. 제야는 목요일이에요 · B. 제야는 목요일에이에요 · C. 제야는 목요일해요", size=20.5, gap=10)
a.ex("A2", "Compléter la phrase", "에", "La cloche sonne le 31 décembre",
     "12월 31일___ 종이 울려요.", instr="Texte à trous", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "A", "Le Jour de l'an est le vendredi 1er janvier",
     "신정은 무슨 요일이에요? A. 금요일 · B. 목요일 · C. 일요일", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　'-부터 -까지' — 기간", 24)
b.para("보신각 행사는 밤 11시 15분부터 새벽 0시 25분까지예요. 인파 관리는 12월 24일부터 1월 3일까지예요. '-부터'는 시작, '-까지'는 끝을 말해요.", 21.5)
b.para("연휴는 금요일부터 일요일까지예요. 기간을 말할 때는 두 말을 함께 써요.", 21.5)
b.glossline("-부터 de, à partir de · -까지 à, jusqu'à · 기간 période.")
b.ex("B1", "Compléter la phrase", "부터", "Événement de Bosingak dès 23 h 15",
     "보신각 행사는 밤 11시 15분___ 새벽 0시 25분까지예요.", instr="Texte à trous", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "A", "Congé du vendredi au dimanche",
     "맞는 말은 어느 것이에요? A. 연휴는 금요일부터 일요일까지예요 · B. 연휴는 금요일까지 일요일부터예요 · C. 연휴는 금요일에 일요일에예요", size=20.5, gap=10)
b.ex("B1", "Compléter la phrase", "까지", "Gestion des foules jusqu'au 3 janvier",
     "인파 관리는 1월 3일___ 이어져요.", instr="Texte à trous", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "B", "Gestion des foules du 24 décembre au 3 janvier",
     "인파 관리는 언제부터 언제까지예요? A. 12월 28일부터 1월 3일까지 · B. 12월 24일부터 1월 3일까지 · C. 12월 31일부터 1월 1일까지", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　'-번'과 '-회', 세는 말", 24)
c.para("종이 서른세 번 울려요. 같은 말을 '33회 타종'이라고도 해요. '-번'은 일상에서, '-회'는 공식 안내에서 자주 써요. 해가 뜨다, 종이 울리다도 함께 외우세요.", 21.5)
c.para("숫자로 쓰면 33번, 말로 쓰면 서른세 번이에요. 횟수를 셀 때는 두 가지가 모두 맞아요.", 21.5)
c.glossline("-번 fois (compteur) · -회 fois (formel) · 횟수 nombre de fois · 울리다 sonner, retentir.")
c.ex("B2", "Compléter la phrase", "번", "La cloche sonne trente-trois fois",
     "종이 서른세 ___ 울려요.", instr="Texte à trous", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "A", "33 coups de cloche",
     "맞는 말은 어느 것이에요? A. 33회 타종이에요 · B. 33개 타종이에요 · C. 33명 타종이에요", size=20.5, gap=10)
c.ex("B2", "Compléter la phrase", "회", "Les avis officiels emploient -회",
     "공식 안내에서는 33___ 타종이라고 해요.", instr="Texte à trous", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "A", "Le soleil se lève ; la cloche sonne",
     "맞는 짝은 어느 것이에요? A. 해가 뜨다, 종이 울리다 · B. 해를 뜨다, 종을 울리다 · C. 해가 울리다, 종이 뜨다", size=20.5, gap=10)
c.end_report()

bx = COLX[3]
errs = [
    ("「목요일는 바빠요」", "→ 받침이 있으면 '은'을 써요: '목요일은 바빠요'.", "Après une consonne finale, on met 은."),
    ("「서른세번 울려요」", "→ 띄어 써요: '서른세 번 울려요'.", "Laissez un espace entre le nombre en lettres et 번."),
    ("「해를 떠요」", "→ 주어에는 '가'를 써요: '해가 떠요'.", "Le sujet prend 가."),
    ("「1월 1일날 만나요」", "→ '날'을 겹쳐 쓰지 않아요: '1월 1일에 만나요'.", "Ne répétez pas 날 après la date."),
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
wt = "「-기 전에」 — '해가 뜨기 전에 도착하세요. 자정이 되기 전에 종소리를 들어요.' 먼저 할 일을 말해요."
wcn = "Structure : -기 전에, avant de faire — l'action d'abord."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "이번 주의 틀　Structure", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「안녕하세요. 저는 서연이에요. 제야에는 종소리를 듣고, 새해 아침에는 첫 해를 보고 싶어요.」 — 독자 편지의 예"
lcn = "Lettre d'exemple de la rédaction, pas une vraie lettre de lecteur."
lko = "알려요: 이 편지는 편집부가 쓴 예예요. 독자 편지와 8면 쓰기 우수작은 아직 오지 않았어요. VOL.11으로 이어져요."
lcn2 = "À noter : aucune vraie lettre ni rédaction p. 8 à la clôture ; exemple maintenu, reporté au VOL.11."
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
        "사진: William Notman & Son — Public domain (Wikimedia Commons) · 자료 사진")
print("P7 photo ends", cy7)

fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "이번 주의 문장　Phrases de la semaine (mot pour mot)", 27, "sans", True, OLIVE)
quotes = [
    ("「12월 31일 목요일 밤, 보신각 종이 울려요」", "Le jeudi soir 31 décembre, la cloche de Bosingak sonne.", "1면"),
    ("「간절곶 첫 해는 7시 31분이에요」", "Le premier soleil à Ganjeolgot est à 7 h 31.", "2면"),
    ("「떡국의 본자리는 설날이에요」", "La vraie place du tteokguk, c'est le Nouvel An lunaire.", "2면"),
    ("「대상 결과는 그 밤 생방송에서 나와요」", "Le résultat du grand prix n'est révélé qu'en direct ce soir-là.", "3면"),
    ("「농구장에서 새해를 맞아요」", "Accueillir la nouvelle année au stade de basket.", "4면"),
    ("「기록 방식은 사람마다 달라요」", "Les façons de noter diffèrent d'une personne à l'autre.", "5면"),
    ("「예상은 실제와 다를 수 있어요」", "L'estimation et la réalité peuvent différer.", "6면"),
    ("「연휴는 금요일부터 일요일까지예요」", "Le long congé va du vendredi au dimanche.", "7면"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 124
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 124 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "다음 주　La semaine prochaine (VOL.11)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "다음 주에는 연휴 뒤 첫 출근과 골든디스크어워즈 이야기를 전해요. 1월 9일과 10일, 하노이에서 열려요. 여러분의 편지와 8면 쓰기 우수작도 기다려요!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-mal.svg")
print("P7 saved, exercises so far:", len(REG))
