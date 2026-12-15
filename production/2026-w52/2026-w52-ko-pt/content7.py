# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("말 공부　Língua", "Lucerna", "언어 포커스　세 가지 레벨, 세 가지 주제　Três níveis, três temas")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　요일과 날짜 — '-에'", 24)
a.para("크리스마스는 금요일이에요. 동지는 12월 22일 화요일이에요. 날짜와 요일 뒤에는 '-에'를 써요. '12월 25일에 가요대전이 열려요.'", 21.5)
a.para("오늘은 무슨 요일이에요? 내일은 며칠이에요? 날짜를 말할 때는 '-에'를 잊지 마세요.", 21.5)
a.glossline("요일 dia da semana · 날짜 data · 잊다 esquecer.")
a.ex("A2", "Completar", "에", "Depois da data usa-se «-에».",
     "동지는 12월 22일___ 있어요.", instr="Preencher", size=20.5, gap=10)
a.ex("A2", "Escolha múltipla", "A", "O Natal é numa sexta-feira.",
     "맞는 말은 어느 것이에요? A. 크리스마스는 금요일이에요 · B. 크리스마스는 금요일에이에요 · C. 크리스마스는 금요일해요", size=20.5, gap=10)
a.ex("A2", "Completar", "에", "Gayo Daejeon a 25 de dezembro.",
     "12월 25일___ 가요대전이 열려요.", instr="Preencher", size=20.5, gap=10)
a.ex("A2", "Escolha múltipla", "A", "Dongji: terça-feira, 22 de dezembro.",
     "동지는 무슨 요일이에요? A. 화요일 · B. 금요일 · C. 일요일", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　'-부터 -까지' — 기간", 24)
b.para("가요대전은 12월 24일부터 25일까지 열려요. 광화문 마켓은 오후 5시 30분부터 밤 10시까지예요. '-부터'는 시작, '-까지'는 끝을 말해요.", 21.5)
b.para("연휴는 금요일부터 일요일까지예요. 기간을 말할 때는 두 말을 함께 써요.", 21.5)
b.glossline("-부터 desde… · -까지 até… · 기간 período.")
b.ex("B1", "Completar", "부터", "Gayo Daejeon desde 24 de dezembro.",
     "가요대전은 12월 24일___ 25일까지 열려요.", instr="Preencher", size=20.5, gap=10)
b.ex("B1", "Escolha múltipla", "A", "Fim de semana prolongado de sexta a domingo.",
     "맞는 말은 어느 것이에요? A. 연휴는 금요일부터 일요일까지예요 · B. 연휴는 금요일까지 일요일부터예요 · C. 연휴는 금요일에 일요일에예요", size=20.5, gap=10)
b.ex("B1", "Completar", "까지", "Mercado aberto até às 22h00.",
     "광화문 마켓은 밤 10시___ 열려요.", instr="Preencher", size=20.5, gap=10)
b.ex("B1", "Escolha múltipla", "B", "Festival das Lanternas até 31 de janeiro.",
     "빛초롱축제는 언제까지 열려요? A. 12월 25일 · B. 내년 1월 31일 · C. 12월 27일", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　'처음으로'와 '-이래'", 24)
c.para("가요대전이 처음으로 이틀 동안 열려요. 독감 입원은 2020년 이래 가장 많아요. '처음으로'는 첫 번째라는 뜻이에요. '-이래'는 그때부터 지금까지를 말해요.", 21.5)
c.para("지수가 연말 진행을 맡는 것은 처음이에요. 처음인 일과 오래간만인 일을 나눠 말하세요.", 21.5)
c.glossline("처음으로 pela primeira vez · -이래 desde… · 오래간만 depois de muito tempo.")
c.ex("B2", "Completar", "처음으로", "Gayo Daejeon: duas noites pela primeira vez.",
     "가요대전이 ___ 이틀 동안 열려요.", instr="Preencher", size=20.5, gap=10)
c.ex("B2", "Escolha múltipla", "A", "Internados por gripe: máximo desde o pico de jan. de 2020.",
     "맞는 말은 어느 것이에요? A. 2020년 이래 가장 많아요 · B. 2020년 이래 가장 적어요 · C. 2020년 이래 처음이에요", size=20.5, gap=10)
c.ex("B2", "Completar", "이래", "Máximo desde o pico de jan. de 2020.",
     "독감 입원은 2020년 ___ 가장 많아요.", instr="Preencher", size=20.5, gap=10)
c.ex("B2", "Escolha múltipla", "A", "Jisoo apresenta pela primeira vez uma gala musical de fim de ano.",
     "지수에게 처음인 일은 무엇이에요? A. 연말 가요 축제 진행 · B. 가수 활동 · C. 크리스마스 무대", size=20.5, gap=10)
c.end_report()

bx = COLX[3]
errs = [
    ("「금요일는 바빠요」", "→ 받침이 있으면 '은'을 써요: '금요일은 바빠요'.", "Com 받침 usa-se «은»."),
    ("「사흘연휴예요」", "→ 띄어 써요: '사흘 연휴예요'.", "«사흘» e «연휴» escrevem-se separados por um espaço."),
    ("「이틀동안 열려요」", "→ 띄어 써요: '이틀 동안 열려요'.", "«동안» escreve-se separado por um espaço."),
    ("「독감를 조심해요」", "→ 받침이 있으면 '을'을 써요: '독감을 조심해요'.", "Com 받침 usa-se «을»."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44 - 80 if errs.index(r) == 1 else CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "실수 병원　Clínica de erros", 23, "sans", True, OLIVE)
yy3 += 54
for i, (wrong, right, cn) in enumerate(errs):
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44 - 80 if i == 1 else CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「~는 게 좋아요」 — '마스크를 쓰는 게 좋아요. 일찍 예약하는 게 좋아요.' 권할 때 쓰는 틀이에요."
wcn = "«~는 게 좋아요»: «o melhor é…», para recomendar."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "이번 주의 틀　Estrutura da semana", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「안녕하세요. 저는 민준이에요. 동지에는 팥죽을 먹고, 크리스마스에는 가요대전을 보고 싶어요.」 — 독자 편지의 예"
lcn = "Carta de exemplo da redação, não é real."
lko = "알려요: 이 편지는 편집부가 쓴 예예요. 독자 편지와 8면 쓰기 우수작은 아직 오지 않았어요. VOL.10으로 이어져요."
lcn2 = "Aviso: até ao fecho não chegaram cartas reais nem os melhores textos da página 8; publica-se o exemplo e passa para o VOL.10."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 12 + len(wrap(lko, "serif", False, 20.5, 340)) * 29 + 12 + len(wrap(lcn2, "sans", False, 20, CW - 44)) * 29 + 66
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "독자의 편지　Cartas dos leitores", 23, "sans", True, OLIVE)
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
p.text(MX, fy + 24, "이번 주의 문장　Frases da semana (citadas tal e qual)", 27, "sans", True, OLIVE)
quotes = [
    ("「올해 크리스마스는 금요일이에요」", "Este ano o Natal calha numa sexta-feira.", "1면"),
    ("「가요대전은 올해 처음으로 이틀 동안 열려요」", "O Gayo Daejeon realiza-se em duas noites pela primeira vez.", "3면"),
    ("「올해는 팥죽을 먹는 해예요」", "Este ano é ano de comer papa de feijão vermelho.", "2면"),
    ("「크리스마스 연휴에는 집에서 몰아보는 사람이 많아요」", "No fim de semana prolongado de Natal muita gente faz maratona de séries em casa.", "5면"),
    ("「겨울방학 시작 날은 학교마다 달라요」", "As férias de inverno começam em datas diferentes conforme a escola.", "5면"),
    ("「광주FC가 K리그1에 남았어요」", "O Gwangju FC ficou na K League 1.", "4면"),
    ("「독감 입원환자는 1,738명이에요」", "Internados por gripe: 1.738.", "6면"),
    ("「연휴는 금요일부터 일요일까지예요」", "O fim de semana prolongado vai de sexta a domingo.", "7면"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 124
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 124 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "다음 주　Na próxima semana (VOL.10)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "다음 주에는 연말 시상식 마지막 밤들과 새해 첫날 이야기를 전해요. 1월 1일 금요일도 사흘 연휴예요. 여러분의 편지와 8면 쓰기 우수작도 기다려요!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-mal.svg")
print("P7 saved, exercises so far:", len(REG))
