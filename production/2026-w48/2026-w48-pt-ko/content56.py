# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JOVENS (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JOVENS　청년", "A Lucerna", "NÍVEL B1　O gabarito chegou: quarta, 18 de novembro")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("O gabarito chegou: quarta, 18 de novembro", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B1")
f.para("A espera acabou: o gabarito oficial do Enem saiu na quarta, 18 de novembro. O MEC e o Inep anunciaram a data no domingo, 15, no balanço do segundo dia de prova. São as respostas dos dois domingos — as 180 questões objetivas, com todos os tipos de caderno.")
f.para("Onde conferir? No portal do Inep, na área de Provas e Gabaritos. Atenção à cor do seu caderno e à língua estrangeira do primeiro dia: cada caderno tem o seu gabarito. O gabarito oficial vale como correção — os extraoficiais, da noite do dia 15, servem só para estimar.")
f.para("E a nota? O gabarito não é a nota: a nota individual sai em 18 de janeiro de 2027, na Página do Participante, com a conta gov.br. O Enem usa a TRI, que pesa a coerência das respostas e a dificuldade das questões. E quem teve problema previsto no edital pode pedir a reaplicação de 16 a 20 de novembro.")
f.para("O segundo dia teve 36% de abstenção — o maior índice desde 2020, segundo o balanço do MEC. E a semana dos jovens tem mais: na sexta, 27, a Black Friday; no domingo, 29, o primeiro domingo do Advento. Depois do gabarito, respire: a nota vem em janeiro.")
f.box("O PLANO DO GABARITO", [
    ("1. Confira a cor do seu caderno antes de abrir o gabarito (정답을 보기 전에 자기 문제집 색을 확인해요)", "serif", False, INK, 21, 1.36),
    ("2. Baixe o gabarito no portal do Inep (공식 정답을 Inep 사이트에서 내려받아요)", "serif", False, INK, 21, 1.36),
    ("3. Conte os acertos por área, não só o total (맞은 개수를 과목별로 세어요. 합계만 보지 말고요)", "serif", False, INK, 21, 1.36),
    ("4. Não confunda acertos com nota: a TRI decide (맞은 개수를 점수와 헷갈리지 말아요. 점수는 TRI가 정해요)", "serif", False, INK, 21, 1.36),
    ("5. Anote as dúvidas e espere a nota de janeiro (궁금한 것을 적어 두고 1월 점수를 기다려요)", "serif", False, INK, 21, 1.36),
])
f.gloss("o caderno 문제집 · conferir 확인하다 · a abstenção 결시율 · a reaplicação 재시험 신청 · estimar 가늠하다 · pesar 저울질하기.")
f.end_report()

# col 3: facts + e você + estudo.jpg (sequential)
ix = COLX[3]
facts = ["O gabarito oficial sai na quarta, 18 de novembro.",
         "São 180 questões objetivas nos dois domingos.",
         "A nota individual sai em 18 de janeiro de 2027."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "OS JOVENS EM NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E você? Já conferiu o gabarito — ou prefere esperar a nota? Escreva duas frases em português."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("이미 정답을 확인했어요, 아니면 점수를 기다리는 게 나아요? 두 문장을 써서 보내 주세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　자기 얘기를 해 봐요", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "이미 정답을 확인했어요, 아니면 점수를 기다리는 게 나아요? 두 문장을 써서 보내 주세요.", 20, "sans", False, GREY, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "estudo.jpg", ix, iy3, CW, 280)
caption(p, ix, iy3 + 280, CW,
        "Estudantes em uma biblioteca: depois do gabarito, a espera agora é pela nota, em janeiro.",
        "Foto: Gary Todd / Wikimedia Commons — CC0")
print("P5 col3 ends", iy3 + 280 + 110)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　5면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면　수준이 섞여 있어요. 번호로 정답을 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("5면 기사를 읽고 바른 답을 고르세요.")
e.ex("B1", "하나 고르기", "B", "공식 정답은 11월 18일 수요일에 발표돼요.",
     "O gabarito oficial sai... A. no dia 30 · B. na quarta, 18 de novembro · C. em janeiro de 2027", size=20, gap=8)
e.ex("B1", "하나 고르기", "B", "공식 정답은 Inep 사이트의 '시험과 정답' 코너에서 확인할 수 있어요.",
     "Onde conferir o gabarito? A. no cursinho · B. no portal do Inep, em Provas e Gabaritos · C. na escola", size=20, gap=8)
e.ex("B1", "하나 고르기", "A", "색이 다른 문제집마다 정답이 따로 있어요.",
     "Cada caderno... A. tem o seu gabarito · B. tem o mesmo gabarito · C. não tem gabarito", size=20, gap=8)
e.ex("B1", "하나 고르기", "B", "맞힌 개수가 점수가 아니에요, TRI 성적을 정해요",
     "O número de acertos... A. é a nota final · B. não é a nota: a TRI decide · C. não importa", size=20, gap=8)
e.ex("B1", "하나 고르기", "B", "개인의 성적은 2027년 1월 18일에 발표돼요.",
     "A nota individual sai... A. na noite do dia 15 · B. em 18 de janeiro de 2027 · C. no dia 20", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("네모 안의 단어로 채워요.")
e.para("gabarito · caderno · conferir · abstenção · reaplicação · pesar", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "문장을 완성하기", "gabarito", "gabarito = 모범 정답",
     "Depois da prova, começa a espera pelo ___.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "caderno", "caderno = 문제집",
     "Confira a cor do seu ___ antes de abrir o gabarito.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "conferir", "conferir = 확인하다",
     "No portal do Inep, dá para ___ as respostas.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "abstenção", "abstenção = 결시율",
     "O segundo dia teve 36% de ___.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "reaplicação", "reaplicação = 재시험 신청",
     "Quem teve problema pode pedir a ___ até o dia 20.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "pesa", "pesar, 현재형, ela 형태: pesa",
     "A TRI ___ a coerência das respostas.", instr="채우기", size=20, gap=8)
e.head("C　O FUTURO DO PRESENTE", 25)
e.bridge("미래형（futuro do presente）으로 채워요.")
e.ex("B1", "문장을 완성하기", "sairá", "sair 미래형: sairá",
     "A nota individual ___ (sair) em 18 de janeiro de 2027.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "conferirão", "conferir, 미래형, eles 형태: conferirão",
     "Os candidatos ___ (conferir) as respostas no portal do Inep.", instr="채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하기", "decidirá", "decidir 미래형: decidirá",
     "A TRI ___ (decidir) a nota de cada candidato.", instr="채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하기", "chegará", "chegar 미래형: chegará",
     "A Black Friday ___ (chegar) na sexta, dia 27.", instr="채우기", size=20, gap=8)
e.head("D　VERDADEIRO OU FALSO?", 25)
e.ex("B1", "정오 판단", "Verdadeiro", "맞아요: 비공식 정답은 실력을 가늠하는 데만 써요",
     "Os gabaritos extraoficiais servem para estimar o desempenho. Verdadeiro ou falso?", instr="맞는지 틀린지", size=20, gap=8)
e.ex("B1", "정오 판단", "Falso", "틀렸어요: 공식 정답은 이네프가 발표해요. 학원이 아니에요",
     "O gabarito oficial é publicado pelos cursinhos. Verdadeiro ou falso?", instr="맞는지 틀린지", size=20, gap=8)
e.ex("B2", "정오 판단", "Verdadeiro", "맞아요: TRI 답의 일관성과 문제 난이도로 채점해요",
     "A TRI pesa a coerência das respostas e a dificuldade das questões. Verdadeiro ou falso?", instr="맞는지 틀린지", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jovens.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APROFUNDAMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APROFUNDAMENTO　깊이 읽기", "A Lucerna", "NÍVEL B2　O gabarito explicado　공식 정답 해설")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("O gabarito explicado: por que dia 18, e não dia 30", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B2")
f.para("O Enem 2026 tem dois domingos: 8 e 15 de novembro. No dia 8: redação, Linguagens e Ciências Humanas, das 13h30 às 19h. No dia 15: Natureza e Matemática, das 13h30 às 18h30, com 36% de abstenção. Esta edição explica a data que a semana esperava: o gabarito oficial.")
f.para("O edital (nº 64/2026) fixa um prazo, não uma data: os gabaritos saem «até o 10º dia útil após o 2º dia de aplicação». Contar dias úteis não é contar dias: sábados e domingos não contam — e o feriado do dia 20 também não conta. Pelas contas do edital, o prazo era 30 de novembro.")
f.para("Mas o Inep antecipou: o gabarito sai na quarta, 18 — o 3º dia útil depois do dia 15. Do dia 16 ao dia 30 são 10 dias úteis; do dia 16 ao dia 18, só 3. O Inep publicou 7 dias úteis antes do prazo. O caminho é o portal do Inep, na página de Provas e Gabaritos.")
f.para("E depois do gabarito, a nota: a TRI — a Teoria de Resposta ao Item — calcula a nota pela coerência das respostas. Dois candidatos com o mesmo número de acertos podem ter notas diferentes: a TRI olha quais questões cada um acertou. Lembre: o gabarito diz as respostas, não a nota — e o chute não vira nota: a nota só sai em janeiro.")
f.gloss("o prazo 마감 · o dia útil 평일 · antecipar 앞당기다 · a abstenção 결시율 · a coerência 일관성 · o chute 운에 맡긴 답.")
f.end_report()

# col 3: timeline + ler os números (sequential, measured)
bx = COLX[3]
p.rect(bx, 200, CW, 654, fill=BOX)  # W47 fix1 height kept (640->654).
p.text(bx + 22, 240, "O CAMINHO ATÉ O GABARITO", 22, "sans", True, OLIVE)
steps = [
    ("8 NOV.", "Primeiro dia do Enem: redação, Linguagens e Humanas."),
    ("15 NOV.", "Segundo dia: Natureza e Matemática."),
    ("16 NOV.", "Começa a contagem dos dias úteis."),
    ("18 NOV.", "O gabarito oficial sai no portal do Inep."),
    ("20 NOV.", "Feriado nacional — não conta na conta."),
    ("18 JAN. 2027", "A nota individual sai na Página do Participante."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    sy3 = p.para(bx + 164, sy3 + 21, t, 21, "serif", False, INK, CW - 186, 1.4) + 16
by3 = 866
bb = ("Diante de um número, faça três perguntas: quem publica? Quando? "
      "É busca, prova ou pesquisa? Sem essas respostas, um número diz pouco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LER OS NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

# ---- charts: a contagem dos dias úteis + o que o gabarito diz ----
gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "O GABARITO EM NÚMEROS　공식 정답의 숫자 (Edital nº 64/2026 do Inep)", 26, "sans", True, OLIVE)
bw_ = 2 * CW + GUT
# left box: a contagem (do dia 16 ao dia 30 = 10 úteis; até o dia 18 = 3)
bx1 = MX
p.rect(bx1, gy + 28, bw_, 322, fill=BOX)
p.text(bx1 + 22, gy + 68, "A CONTAGEM　do dia 16 ao dia 30", 21, "sans", True, INK)
contagem = [("até o gabarito", 3), ("até o prazo", 10)]
yy = gy + 100
for lab, v in contagem:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 30, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 30, yy + 24, f"{v} dias úteis", 20.5, "serif", False, INK)
    yy += 44
p.para(bx1 + 22, gy + 248, "Do dia 16 ao dia 30: 10 dias úteis. O gabarito saiu no 3º dia útil — 7 dias úteis antes do prazo.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx1 + 22, gy + 322 - 12, "Fonte: Edital nº 64/2026 — «até o 10º dia útil após o 2º dia»; MEC/Inep, 15 de novembro.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
# right box: o que o gabarito diz
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, 322, fill=BOX)
p.text(bx2 + 22, gy + 68, "O QUE O GABARITO DIZ　정답이 말하는 것", 21, "sans", True, INK)
doms = [
    "Diz — as respostas das 180 questões objetivas.",
    "Diz — por cor de caderno e por dia de prova.",
    "Não diz — a nota final: a TRI decide.",
    "Não diz — a nota da redação: sai em janeiro.",
]
yy = gy + 100
for t in doms:
    p.text(bx2 + 22, yy + 24, t, 20, "serif", False, INK)
    yy += 40
p.para(bx2 + 22, gy + 322 - 34, "Fonte: Inep — a nota individual sai em 18 de janeiro de 2027.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

# ---- P6 exercises ----
ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　6면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면　수준이 섞여 있어요. 번호로 정답을 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LER OS GRÁFICOS", 25)
e.bridge("위 두 그림을 보고 바른 답을 고르세요.")
e.ex("B2", "하나 고르기", "A", "11월 16일부터 30일까지 평일은 10일이에요.",
     "De 16 a 30 de novembro são... A. 10 dias úteis · B. 15 dias · C. 3 dias úteis", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "공식 정답은 평일로 세어 3일째에 발표됐어요.",
     "O gabarito saiu no... A. 10º dia útil · B. 3º dia útil · C. 1º dia útil", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "7평일 일찍 나왔어요.",
     "O Inep antecipou o gabarito em... A. 3 dias úteis · B. 7 dias úteis · C. 10 dias úteis", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "공식 정답에는 객관식 180문제의 답이 들어 있어요.",
     "O gabarito tem as respostas de... A. 90 questões · B. 180 questões · C. 45 questões", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "공식 정답에는 최종 점수가 없어요. 점수는 TRI가 정해요.",
     "O gabarito diz... A. a nota final · B. as respostas corretas · C. a nota da redação", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "개인의 성적은 2027년 1월 18일에 발표돼요.",
     "A nota individual sai... A. em novembro · B. em 18 de janeiro de 2027 · C. no dia 15", size=17, gap=0)
e.head("B　COMPREENSÃO", 25)
e.ex("B2", "하나 고르기", "B", "에넴은 8일과 15일, 두 일요일에 있어요",
     "O Enem tem... A. um só domingo · B. dois domingos: 8 e 15 · C. três domingos", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "2일째 결시율은 36%예요.",
     "No dia 15, a abstenção foi de... A. 10% · B. 36% · C. 5%", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "주말과 공휴일은 평일에 안 세요",
     "Na contagem dos dias úteis... A. tudo conta · B. sábados, domingos e o feriado não contam · C. só o feriado conta", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "재시험 신청은 11월 16일부터 20일까지예요.",
     "O pedido de reaplicação vai... A. até o dia 30 · B. de 16 a 20 de novembro · C. até janeiro", size=17, gap=0)
e.head("C　OS TEMPOS DO TEXTO", 25)
e.bridge("문장 뜻에 맞는 바른 동사 형태로 채워요.")
e.ex("B2", "문장을 완성하기", "serão", "미래형: serão",
     "Os gabaritos ___ (ser) publicados na quarta, 18.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "contam", "현재형: contam",
     "Os fins de semana não ___ (contar) na conta.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "fixa", "현재형: fixa",
     "O edital ___ (fixar) um prazo, não uma data.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "antecipou", "과거형: antecipou",
     "O Inep ___ (antecipar) o gabarito em 7 dias úteis.", instr="채우기", size=17, gap=0)
e.head("D　AS PALAVRAS DA PROVA", 25)
e.bridge("네모 안의 단어로 채워요: prazo · dia útil · coerência · chute")
e.ex("B2", "문장을 완성하기", "prazo", "prazo = 마감",
     "O edital fixa um ___, não uma data.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "dia útil", "dia útil = 평일",
     "O gabarito sai até o 10º ___ depois do dia 15.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "coerência", "coerência = 일관성",
     "A TRI olha a ___ das respostas.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "chute", "chute = 운에 맡긴 답",
     "Um ___ certo vale menos do que um acerto consistente.", instr="채우기", size=17, gap=0)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-aprofundamento.svg")
print("P6 saved, exercises so far:", len(REG))
