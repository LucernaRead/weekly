# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-pt/svg"
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("말 공부　Língua", "Lucerna", "언어 포커스　세 가지 레벨, 세 가지 주제　Três níveis, três temas")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　요일과 날짜 — '-에'", 24)
a.para("얼음축제는 금요일에 열려요. 골든디스크는 1월 9일 토요일에 열려요. 날짜와 요일 뒤에는 '-에'를 써요. '1월 10일에 빛축제가 끝나요.'", 21.5)
a.para("오늘은 무슨 요일이에요? 내일은 며칠이에요? 날짜를 말할 때는 '-에'를 잊지 마세요.", 21.5)
a.glossline("요일 dia da semana · 날짜 data · 잊다 esquecer.")
a.ex("A2", "Completar frases", "에", "Depois da data, -에",
     "골든디스크는 1월 9일___ 열려요.", instr="Preencher", size=20.5, gap=10)
a.ex("A2", "Múltipla escolha", "A", "O festival de gelo inaugura-se na sexta-feira",
     "맞는 말은 어느 것이에요? A. 얼음축제는 금요일에 열려요 · B. 얼음축제는 금요일에이에요 · C. 얼음축제는 금요일해요", size=20.5, gap=10)
a.ex("A2", "Completar frases", "에", "O festival de luzes termina a 10 jan.",
     "1월 10일___ 빛축제가 끝나요.", instr="Preencher", size=20.5, gap=10)
a.ex("A2", "Múltipla escolha", "A", "Hwacheon inaugura-se no sábado",
     "화천 얼음축제는 무슨 요일이에요? A. 토요일 · B. 금요일 · C. 일요일", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　'-부터 -까지' — 기간", 24)
b.para("정시 원서접수는 월요일부터 목요일까지예요. 화천 얼음축제는 1월 9일부터 31일까지예요. '-부터'는 시작, '-까지'는 끝을 말해요.", 21.5)
b.para("축제는 금요일부터 일요일까지예요. 기간을 말할 때는 두 말을 함께 써요.", 21.5)
b.glossline("-부터 desde · -까지 até · 기간 período.")
b.ex("B1", "Completar frases", "부터", "Candidatura de segunda a quinta",
     "정시 원서접수는 월요일___ 목요일까지예요.", instr="Preencher", size=20.5, gap=10)
b.ex("B1", "Múltipla escolha", "A", "Festival de sexta a domingo",
     "맞는 말은 어느 것이에요? A. 축제는 금요일부터 일요일까지예요 · B. 축제는 금요일까지 일요일부터예요 · C. 축제는 금요일에 일요일에예요", size=20.5, gap=10)
b.ex("B1", "Completar frases", "까지", "Hwacheon até 31 jan.",
     "화천 얼음축제는 1월 31일___ 이어져요.", instr="Preencher", size=20.5, gap=10)
b.ex("B1", "Múltipla escolha", "B", "Candidatura 4–7 jan.",
     "정시 원서접수는 언제부터 언제까지예요? A. 1월 9일부터 10일까지 · B. 1월 4일부터 7일까지 · C. 1월 16일부터 2월 1일까지", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　'-회'와 '-팀', 세는 말", 24)
c.para("올해 골든디스크는 제41회예요. 출연은 22팀이에요. '-회'는 행사의 횟수, '-팀'은 무대에 오르는 무리를 세요. 얼음이 얼다, 축제가 열리다도 함께 외우세요.", 21.5)
c.para("숫자로 쓰면 제41회, 말로 읽으면 마흔한 번째예요. 횟수를 셀 때는 '-회'를 써요.", 21.5)
c.glossline("-회 edição · -팀 grupo · 횟수 número de vezes · 얼다 gelar.")
c.ex("B2", "Completar frases", "회", "41.ª edição dos Golden Disc",
     "올해 골든디스크는 제41___예요.", instr="Preencher", size=20.5, gap=10)
c.ex("B2", "Múltipla escolha", "A", "Atuam 22 grupos",
     "맞는 말은 어느 것이에요? A. 22팀이 나와요 · B. 22마리 팀이 나와요 · C. 22명 팀이 나와요", size=20.5, gap=10)
c.ex("B2", "Completar frases", "팀", "11 grupos por dia",
     "하루에 11___씩 무대에 올라요.", instr="Preencher", size=20.5, gap=10)
c.ex("B2", "Múltipla escolha", "A", "O rio gela, o festival inaugura-se",
     "맞는 짝은 어느 것이에요? A. 얼음이 얼다, 축제가 열리다 · B. 얼음을 얼다, 축제를 열리다 · C. 얼음이 열리다, 축제가 얼다", size=20.5, gap=10)
c.end_report()

bx = COLX[3]
errs = [
    ("「금요일는 바빠요」", "→ 받침이 있으면 '은'을 써요: '금요일은 바빠요'.", "은 vem depois de palavras com consoante final."),
    ("「스물두팀 나와요」", "→ 띄어 써요: '스물두 팀 나와요'.", "Entre o numeral e 팀 vai um espaço."),
    ("「얼음을 얼어요」", "→ 주어에는 '이'를 써요: '얼음이 얼어요'.", "이 marca o sujeito."),
    ("「1월 9일날 만나요」", "→ '날'을 겹쳐 쓰지 않아요: '1월 9일에 만나요'.", "Não repitas 날."),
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
wt = "「-기 전에」 — '축제에 가기 전에 공식 안내를 확인하세요. 얼음에 오르기 전에 두께를 봐요.' 먼저 할 일을 말해요."
wcn = "Estrutura: -기 전에 significa «antes de»: a primeira ação."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "이번 주의 틀　Estrutura da semana", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「안녕하세요. 저는 서연이에요. 주말에는 얼음축제에 가서 얼음낚시를 하고 싶어요.」 — 독자 편지의 예"
lcn = "Carta de exemplo da redação, não é uma carta real."
lko = "알려요: 이 편지는 편집부가 쓴 예예요. 독자 편지와 8면 쓰기 우수작은 아직 오지 않았어요. VOL.12로 이어져요."
lcn2 = "Aviso: no fecho não chegaram cartas reais nem o melhor texto da pág. 8; fica o exemplo, adiado para o VOL.12."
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
p.text(MX, fy + 24, "이번 주의 문장　Frases da semana (literais deste número)", 27, "sans", True, OLIVE)
quotes = [
    ("「1월 8일 금요일, 홍천과 평창의 얼음축제가 열려요」", "Na sexta-feira, 8 de janeiro, inauguram-se os festivais de gelo de Hongcheon e Pyeongchang.", "1면"),
    ("「강이 얼어야 열리는 축제예요」", "Um festival que só abre se o rio gelar.", "1면"),
    ("「화천 얼음축제는 1월 9일에 열려요」", "O festival de gelo de Hwacheon inaugura-se a 9 de janeiro.", "2면"),
    ("「수상 결과는 그 밤 무대에서 발표돼요」", "Os vencedores são anunciados nessa noite no palco.", "3면"),
    ("「겨울에는 실내 스포츠가 인기예요」", "No inverno, o desporto indoor é popular.", "4면"),
    ("「계획은 작게, 기록은 매일이에요」", "Planos pequenos, registo diário.", "5면"),
    ("「예상과 실제는 다를 수 있어요」", "A previsão e a realidade podem diferir.", "6면"),
    ("「축제는 금요일부터 일요일까지예요」", "O festival dura de sexta a domingo.", "7면"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 124
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 124 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "다음 주　Na próxima semana (VOL.12)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "다음 주에는 연말정산 간소화 서비스와 자동차세 연납, 골든디스크 수상 결과를 전해요. 여러분의 편지와 8면 쓰기 우수작도 기다려요!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-mal.svg")
print("P7 saved, exercises so far:", len(REG))
