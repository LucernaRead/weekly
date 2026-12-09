# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 말 공부 (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("말 공부　Língua", "Lucerna", "언어 포커스　Três níveis, três temas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　'-(으)면' — 조건", 24)
a.para("독감에 걸리면 집에서 쉬어요. 마스크를 쓰면 독감을 예방할 수 있어요. '-(으)면'은 조건을 말해요. '만약 ~하면'이라는 뜻이에요.", 21.5)
a.para("비가 오면 스케이트장을 못 타요. 눈이 오면 길이 미끄러워요. 조건을 말할 때는 '-(으)면'을 써요.", 21.5)
a.glossline("-(으)면 se · 조건 condição · 예방 prevenção.")
a.ex("A2", "Completar a frase", "면", "«Se» usa -(으)면.",
     "독감에 걸리___ 집에서 쉬어요.", instr="Preencher", size=20.5, gap=10)
a.ex("A2", "Escolha múltipla", "A", "Se chover, não se pode patinar.",
     "맞는 말은 어느 것이에요? A. 비가 오면 스케이트장을 못 타요 · B. 비가 오면 스케이트장을 타요 · C. 비가 오면 스케이트장이 열려요", size=20.5, gap=10)
a.ex("A2", "Completar a frase", "면", "Usar máscara pode prevenir a gripe.",
     "마스크를 쓰___ 독감을 예방할 수 있어요.", instr="Preencher", size=20.5, gap=10)
a.ex("A2", "Escolha múltipla", "A", "Se apanhar gripe, descanse em casa.",
     "독감에 걸리면 어떻게 해요? A. 집에서 쉬어요 · B. 콘서트에 가요 · C. 스케이트장을 타요", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　'-기 전에'와 '-은 후에'", 24)
b.para("미리보기 서비스를 쓰기 전에 올해 카드 사용액을 확인하세요. '-기 전에'는 어떤 일을 하기 전을 말해요. '-은 후에'는 어떤 일이 끝난 뒤를 말해요.", 21.5)
b.para("영화가 개봉하기 전에 예매를 하세요. 영화가 개봉한 후에 후기를 읽으세요.", 21.5)
b.glossline("-기 전에 antes de … · -은 후에 depois de … · 순서 ordem.")
b.ex("B1", "Completar a frase", "기 전에", "Confirme os gastos do cartão deste ano antes de o serviço de pré-visualização terminar.",
     "미리보기 서비스가 끝나___ 올해 카드 사용액을 확인하세요.", instr="Preencher", size=20.5, gap=10)
b.ex("B1", "Escolha múltipla", "A", "Vá depois de a pista de gelo abrir.",
     "스케이트장에 가고 싶으면 언제 가요? A. 스케이트장이 문을 연 후에 가요 · B. 스케이트장이 문을 열기 전에 가요 · C. 12월 11일에 가요", size=20.5, gap=10)
b.ex("B1", "Completar a frase", "기 전에", "Reserve bilhetes antes da estreia dos filmes.",
     "영화가 개봉하___ 예매를 하세요.", instr="Preencher", size=20.5, gap=10)
b.ex("B1", "Escolha múltipla", "B", "Convém reservar bilhetes antes da estreia dos filmes.",
     "맞는 말은 어느 것이에요? A. 영화가 개봉한 후에 예매를 하세요 · B. 영화가 개봉하기 전에 예매를 하세요 · C. 영화가 개봉한 후에 영화를 보세요", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　'-는 바람에' — 원인", 24)
c.para("공격이 들어오는 바람에 생산이 멈췄어요. '-는 바람에'는 원인을 말해요. 독감이 퍼지는 바람에 많은 사람이 마스크를 써요.", 21.5)
c.para("'-는 바람에'는 '…때문에'와 비슷해요. 하지만 '-는 바람에'는 예상하지 못한 일을 말할 때 써요.", 21.5)
c.glossline("-는 바람에 por causa de … (inesperado) · 원인 causa · 예상 expectativa.")
c.ex("B2", "Completar a frase", "바람에", "A produção parou por causa do ataque.",
     "공격이 들어오는 ___ 생산이 멈췄어요.", instr="Preencher", size=20.5, gap=10)
c.ex("B2", "Escolha múltipla", "A", "Usa-se para algo inesperado.",
     "'-는 바람에'는 언제 써요? A. 예상하지 못한 일을 말할 때 · B. 정해진 날짜를 말할 때 · C. 미래의 계획을 말할 때", size=20.5, gap=10)
c.ex("B2", "Completar a frase", "바람에", "Muita gente usa máscara porque a gripe se espalha.",
     "독감이 퍼지는 ___ 많은 사람이 마스크를 써요.", instr="Preencher", size=20.5, gap=10)
c.ex("B2", "Escolha múltipla", "A", "As pessoas usam máscara porque a gripe se espalha.",
     "맞는 말은 어느 것이에요? A. 독감이 퍼지는 바람에 마스크를 써요 · B. 독감이 퍼지는 바람에 마스크를 벗어요 · C. 독감이 퍼지는 바람에 스케이트장을 타요", size=20.5, gap=10)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「15곳중에 7곳」", "→ 띄어 써요: '15곳 중에 7곳'.", "Deixe um espaço antes de 「中」."),
    ("「독감를 조심해요」", "→ 받침이 있으면 '을'을 써요: '독감을 조심해요'.", "Com consoante final, usa-se 「을」."),
    ("「스케이트장이 열었어요」", "→ 열리다를 써요: '스케이트장이 열렸어요'.", "Uma pista de gelo «é aberta» — usa-se 「열리다」."),
    ("「금요일는 바빠요」", "→ 받침이 있으면 '은'을 써요: '금요일은 바빠요'.", "Com consoante final, usa-se 「은」."),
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
wt = "「~아야/어야 해요」 — '마스크를 써야 해요. 손을 씻어야 해요.' 꼭 해야 하는 일을 말할 때 쓰는 틀이에요. 물어볼 때는 '~아야 해요?'라고 해요."
wcn = "A estrutura: «ter de ~». Para perguntar: «~아야 해요?»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "이번 주의 틀　A estrutura da semana", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「안녕하세요. 저는 하은이에요. 이번 주에는 스케이트장에 가고 싶어요. 독감 때문에 마스크를 쓰고 가요. 불빛을 보고 싶어요.」 — 독자 편지의 예"
lcn = "Carta de exemplo da redação — não é uma carta real."
lko = "알려요: 이 편지는 편집부가 쓴 예예요. 독자 편지와 8면 쓰기 우수작은 아직 오지 않았어요. VOL.9로 이어져요."
lcn2 = "Nota: até ao fecho não chegaram cartas reais nem os melhores textos da página 8, por isso publicamos o exemplo outra vez; passa para o VOL.9."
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

# ---- rink photo (P7 gets a PD image) ----
iy7 = 1180
image(p, "rink1893.jpg", MX, iy7, span_x(0, 3)[1], 380)
cy7 = caption(p, MX, iy7 + 380, span_x(0, 3)[1],
        "1893년 캐나다 몬트리올 빅토리아 링크의 하키 경기. 얼음 위에서 하는 운동은 오래됐어요.",
        "사진: William Notman & Son — Public domain (Wikimedia Commons) · 자료 사진")
print("P7 photo ends", cy7)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "이번 주의 문장　Frases da semana (citadas à letra deste número)", 27, "sans", True, OLIVE)
quotes = [
    ("「15곳 중 7곳이 다시 문을 열었어요」", "7 dos 15 locais já recomeçaram a produção.", "1면"),
    ("「독감이 빠르게 퍼지고 있어요」", "A gripe espalha-se depressa.", "2면"),
    ("「미리보기 서비스는 12월 18일에 끝나요」", "O serviço de pré-visualização termina a 18 de dezembro.", "2면"),
    ("「서울광장 스케이트장은 12월 18일 금요일에 개장해요」", "A pista de gelo da Praça de Seul abre na sexta-feira, 18 de dezembro.", "3면"),
    ("「영화 두 편이 같은 날 개봉해요」", "Os dois filmes estreiam no mesmo dia.", "3면"),
    ("「FC서울은 10년 만의 우승이에요」", "O FC Seul conquistou o primeiro título em 10 anos.", "4면"),
    ("「새 노래가 12월 14일에 나와요」", "As músicas novas saem a 14 de dezembro.", "5면"),
    ("「배터리는 전기차의 심장이에요」", "A bateria é o coração do carro elétrico.", "6면"),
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
p.text(MX + 28, py + 44, "다음 주　Na próxima semana (VOL.9)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "다음 주에는 SBS 가요대전 결과를 전해요. 크리스마스와 12월 22일 동지 이야기도 실어요. 여러분의 편지와 8면 쓰기 우수작도 기다려요!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-mal.svg")
print("P7 saved, exercises so far:", len(REG))
