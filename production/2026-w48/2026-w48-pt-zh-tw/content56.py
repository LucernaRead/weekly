# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JOVENS (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JOVENS　青年", "A Lucerna", "NÍVEL B1　O gabarito chegou: quarta, 18 de novembro")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("O gabarito chegou: quarta, 18 de novembro", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B1")
f.para("A espera acabou: o gabarito oficial do Enem saiu na quarta, 18 de novembro. O MEC e o Inep anunciaram a data no domingo, 15, no balanço do segundo dia de prova. São as respostas dos dois domingos — as 180 questões objetivas, com todos os tipos de caderno.")
f.para("Onde conferir? No portal do Inep, na área de Provas e Gabaritos. Atenção à cor do seu caderno e à língua estrangeira do primeiro dia: cada caderno tem o seu gabarito. O gabarito oficial vale como correção — os extraoficiais, da noite do dia 15, servem só para estimar.")
f.para("E a nota? O gabarito não é a nota: a nota individual sai em 18 de janeiro de 2027, na Página do Participante, com a conta gov.br. O Enem usa a TRI, que pesa a coerência das respostas e a dificuldade das questões. E quem teve problema previsto no edital pode pedir a reaplicação de 16 a 20 de novembro.")
f.para("O segundo dia teve 36% de abstenção — o maior índice desde 2020, segundo o balanço do MEC. E a semana dos jovens tem mais: na sexta, 27, a Black Friday; no domingo, 29, o primeiro domingo do Advento. Depois do gabarito, respire: a nota vem em janeiro.")
f.box("O PLANO DO GABARITO", [
    ("1. Confira a cor do seu caderno antes de abrir o gabarito（先核對試卷冊顏色再對答案）", "serif", False, INK, 21, 1.36),
    ("2. Baixe o gabarito no portal do Inep（在 Inep 官網下載官方答案）", "serif", False, INK, 21, 1.36),
    ("3. Conte os acertos por área, não só o total（按科目數答對數，不只看總數）", "serif", False, INK, 21, 1.36),
    ("4. Não confunda acertos com nota: a TRI decide（答對數不等於分數：TRI 說了算）", "serif", False, INK, 21, 1.36),
    ("5. Anote as dúvidas e espere a nota de janeiro（記下疑問，等一月的分數）", "serif", False, INK, 21, 1.36),
])
f.gloss("o caderno 試卷冊 · conferir 核對 · a abstenção 缺考率 · a reaplicação 補考申請 · estimar 估計 · pesar 權衡。")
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("你已經對過答案了，還是寧願等分數？寫兩句寄來。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　說說你自己", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "你已經對過答案了，還是寧願等分數？寫兩句寄來。", 20, "sans", False, GREY, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "estudo.jpg", ix, iy3, CW, 280)
caption(p, ix, iy3 + 280, CW,
        "Estudantes em uma biblioteca: depois do gabarito, a espera agora é pela nota, em janeiro.",
        "Foto: Gary Todd / Wikimedia Commons — CC0")
print("P5 col3 ends", iy3 + 280 + 110)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　第 5 版練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第 8 版　題目可跨級混排，按題號找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("讀第 5 版文章，選出正確答案。")
e.ex("B1", "單選", "B", "官方答案 11 月 18 日週三公佈",
     "O gabarito oficial sai... A. no dia 30 · B. na quarta, 18 de novembro · C. em janeiro de 2027", size=20, gap=8)
e.ex("B1", "單選", "B", "官方答案在 Inep 官網的試題與答案區查詢",
     "Onde conferir o gabarito? A. no cursinho · B. no portal do Inep, em Provas e Gabaritos · C. na escola", size=20, gap=8)
e.ex("B1", "單選", "A", "每種顏色的試卷冊有自己的答案",
     "Cada caderno... A. tem o seu gabarito · B. tem o mesmo gabarito · C. não tem gabarito", size=20, gap=8)
e.ex("B1", "單選", "B", "答對數不等於分數，TRI 決定成績",
     "O número de acertos... A. é a nota final · B. não é a nota: a TRI decide · C. não importa", size=20, gap=8)
e.ex("B1", "單選", "B", "個人成績 2027 年 1 月 18 日公佈",
     "A nota individual sai... A. na noite do dia 15 · B. em 18 de janeiro de 2027 · C. no dia 20", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("用方框裡的詞填空。")
e.para("gabarito · caderno · conferir · abstenção · reaplicação · pesar", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "完成句子", "gabarito", "gabarito = 標準答案",
     "Depois da prova, começa a espera pelo ___.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "caderno", "caderno = 試卷冊",
     "Confira a cor do seu ___ antes de abrir o gabarito.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "conferir", "conferir = 核對",
     "No portal do Inep, dá para ___ as respostas.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "abstenção", "abstenção = 缺考率",
     "O segundo dia teve 36% de ___.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "reaplicação", "reaplicação = 補考申請",
     "Quem teve problema pode pedir a ___ até o dia 20.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "pesa", "pesar 現在式 ela 形式：pesa",
     "A TRI ___ a coerência das respostas.", instr="填空", size=20, gap=8)
e.head("C　O FUTURO DO PRESENTE", 25)
e.bridge("用未來式（futuro do presente）補全。")
e.ex("B1", "完成句子", "sairá", "sair 未來式：sairá",
     "A nota individual ___ (sair) em 18 de janeiro de 2027.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "conferirão", "conferir 未來式 eles 形式：conferirão",
     "Os candidatos ___ (conferir) as respostas no portal do Inep.", instr="填空", size=20, gap=8)
e.ex("B2", "完成句子", "decidirá", "decidir 未來式：decidirá",
     "A TRI ___ (decidir) a nota de cada candidato.", instr="填空", size=20, gap=8)
e.ex("B2", "完成句子", "chegará", "chegar 未來式：chegará",
     "A Black Friday ___ (chegar) na sexta, dia 27.", instr="填空", size=20, gap=8)
e.head("D　VERDADEIRO OU FALSO?", 25)
e.ex("B1", "判斷對錯", "Verdadeiro", "對：非官方答案只用來估計表現",
     "Os gabaritos extraoficiais servem para estimar o desempenho. Verdadeiro ou falso?", instr="判斷", size=20, gap=8)
e.ex("B1", "判斷對錯", "Falso", "錯：官方答案由 Inep 公佈，不是補習班",
     "O gabarito oficial é publicado pelos cursinhos. Verdadeiro ou falso?", instr="判斷", size=20, gap=8)
e.ex("B2", "判斷對錯", "Verdadeiro", "對：TRI 按答題連貫性與題目難度計分",
     "A TRI pesa a coerência das respostas e a dificuldade das questões. Verdadeiro ou falso?", instr="判斷", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jovens.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APROFUNDAMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APROFUNDAMENTO　深讀", "A Lucerna", "NÍVEL B2　O gabarito explicado　官方答案詳解")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("O gabarito explicado: por que dia 18, e não dia 30", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B2")
f.para("O Enem 2026 tem dois domingos: 8 e 15 de novembro. No dia 8: redação, Linguagens e Ciências Humanas, das 13h30 às 19h. No dia 15: Natureza e Matemática, das 13h30 às 18h30, com 36% de abstenção. Esta edição explica a data que a semana esperava: o gabarito oficial.")
f.para("O edital (nº 64/2026) fixa um prazo, não uma data: os gabaritos saem «até o 10º dia útil após o 2º dia de aplicação». Contar dias úteis não é contar dias: sábados e domingos não contam — e o feriado do dia 20 também não conta. Pelas contas do edital, o prazo era 30 de novembro.")
f.para("Mas o Inep antecipou: o gabarito sai na quarta, 18 — o 3º dia útil depois do dia 15. Do dia 16 ao dia 30 são 10 dias úteis; do dia 16 ao dia 18, só 3. O Inep publicou 7 dias úteis antes do prazo. O caminho é o portal do Inep, na página de Provas e Gabaritos.")
f.para("E depois do gabarito, a nota: a TRI — a Teoria de Resposta ao Item — calcula a nota pela coerência das respostas. Dois candidatos com o mesmo número de acertos podem ter notas diferentes: a TRI olha quais questões cada um acertou. Lembre: o gabarito diz as respostas, não a nota — e o chute não vira nota: a nota só sai em janeiro.")
f.gloss("o prazo 期限 · o dia útil 工作日 · antecipar 提前 · a abstenção 缺考率 · a coerência 連貫性 · o chute 碰運氣的猜測。")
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
p.text(MX, gy + 10, "O GABARITO EM NÚMEROS　官方答案的數字 (Edital nº 64/2026 do Inep)", 26, "sans", True, OLIVE)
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
p.text(bx2 + 22, gy + 68, "O QUE O GABARITO DIZ　答案說了什麼", 21, "sans", True, INK)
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
p.text(MX, ey + 28, "EXERCÍCIOS　第 6 版練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第 8 版　題目可跨級混排，按題號找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LER OS GRÁFICOS", 25)
e.bridge("看上面兩張圖，選出正確答案。")
e.ex("B2", "單選", "A", "16–30 日之間有 10 個工作日",
     "De 16 a 30 de novembro são... A. 10 dias úteis · B. 15 dias · C. 3 dias úteis", size=17, gap=0)
e.ex("B2", "單選", "B", "官方答案在第 3 個工作日公佈",
     "O gabarito saiu no... A. 10º dia útil · B. 3º dia útil · C. 1º dia útil", size=17, gap=0)
e.ex("B2", "單選", "B", "提前了 7 個工作日",
     "O Inep antecipou o gabarito em... A. 3 dias úteis · B. 7 dias úteis · C. 10 dias úteis", size=17, gap=0)
e.ex("B2", "單選", "B", "官方答案包含 180 道選擇題的答案",
     "O gabarito tem as respostas de... A. 90 questões · B. 180 questões · C. 45 questões", size=17, gap=0)
e.ex("B2", "單選", "B", "官方答案不含最終分數，分數由 TRI 決定",
     "O gabarito diz... A. a nota final · B. as respostas corretas · C. a nota da redação", size=17, gap=0)
e.ex("B2", "單選", "B", "個人成績 2027 年 1 月 18 日公佈",
     "A nota individual sai... A. em novembro · B. em 18 de janeiro de 2027 · C. no dia 15", size=17, gap=0)
e.head("B　COMPREENSÃO", 25)
e.ex("B2", "單選", "B", "高考分 8 日和 15 日兩個週日",
     "O Enem tem... A. um só domingo · B. dois domingos: 8 e 15 · C. três domingos", size=17, gap=0)
e.ex("B2", "單選", "B", "第 2 天缺考率 36%",
     "No dia 15, a abstenção foi de... A. 10% · B. 36% · C. 5%", size=17, gap=0)
e.ex("B2", "單選", "B", "週末和假日不計入工作日",
     "Na contagem dos dias úteis... A. tudo conta · B. sábados, domingos e o feriado não contam · C. só o feriado conta", size=17, gap=0)
e.ex("B2", "單選", "B", "補考申請 11 月 16–20 日",
     "O pedido de reaplicação vai... A. até o dia 30 · B. de 16 a 20 de novembro · C. até janeiro", size=17, gap=0)
e.head("C　OS TEMPOS DO TEXTO", 25)
e.bridge("根據句子意思，補全正確的動詞形式。")
e.ex("B2", "完成句子", "serão", "未來式：serão",
     "Os gabaritos ___ (ser) publicados na quarta, 18.", instr="填空", size=17, gap=0)
e.ex("B2", "完成句子", "contam", "現在式：contam",
     "Os fins de semana não ___ (contar) na conta.", instr="填空", size=17, gap=0)
e.ex("B2", "完成句子", "fixa", "現在式：fixa",
     "O edital ___ (fixar) um prazo, não uma data.", instr="填空", size=17, gap=0)
e.ex("B2", "完成句子", "antecipou", "過去式：antecipou",
     "O Inep ___ (antecipar) o gabarito em 7 dias úteis.", instr="填空", size=17, gap=0)
e.head("D　AS PALAVRAS DA PROVA", 25)
e.bridge("用方框裡的詞填空：prazo · dia útil · coerência · chute")
e.ex("B2", "完成句子", "prazo", "prazo = 期限",
     "O edital fixa um ___, não uma data.", instr="填空", size=17, gap=0)
e.ex("B2", "完成句子", "dia útil", "dia útil = 工作日",
     "O gabarito sai até o 10º ___ depois do dia 15.", instr="填空", size=17, gap=0)
e.ex("B2", "完成句子", "coerência", "coerência = 連貫性",
     "A TRI olha a ___ das respostas.", instr="填空", size=17, gap=0)
e.ex("B2", "完成句子", "chute", "chute = 碰運氣的猜測",
     "Um ___ certo vale menos do que um acerto consistente.", instr="填空", size=17, gap=0)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-aprofundamento.svg")
print("P6 saved, exercises so far:", len(REG))
