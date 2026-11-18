# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JOVENS (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JOVENS　若者", "A Lucerna", "NÍVEL B1　O gabarito chegou: quarta, 18 de novembro")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("O gabarito chegou: quarta, 18 de novembro", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B1")
f.para("A espera acabou: o gabarito oficial do Enem saiu na quarta, 18 de novembro. O MEC e o Inep anunciaram a data no domingo, 15, no balanço do segundo dia de prova. São as respostas dos dois domingos — as 180 questões objetivas, com todos os tipos de caderno.")
f.para("Onde conferir? No portal do Inep, na área de Provas e Gabaritos. Atenção à cor do seu caderno e à língua estrangeira do primeiro dia: cada caderno tem o seu gabarito. O gabarito oficial vale como correção — os extraoficiais, da noite do dia 15, servem só para estimar.")
f.para("E a nota? O gabarito não é a nota: a nota individual sai em 18 de janeiro de 2027, na Página do Participante, com a conta gov.br. O Enem usa a TRI, que pesa a coerência das respostas e a dificuldade das questões. E quem teve problema previsto no edital pode pedir a reaplicação de 16 a 20 de novembro.")
f.para("O segundo dia teve 36% de abstenção — o maior índice desde 2020, segundo o balanço do MEC. E a semana dos jovens tem mais: na sexta, 27, a Black Friday; no domingo, 29, o primeiro domingo do Advento. Depois do gabarito, respire: a nota vem em janeiro.")
f.box("O PLANO DO GABARITO", [
    ("1. Confira a cor do seu caderno antes de abrir o gabarito (解答を見る前に、自分の問題冊子の色を確認しよう)", "serif", False, INK, 21, 1.36),
    ("2. Baixe o gabarito no portal do Inep (公式の解答を Inep のサイトからダウンロードしよう)", "serif", False, INK, 21, 1.36),
    ("3. Conte os acertos por área, não só o total (正解数を科目ごとに数えよう。合計だけでなく)", "serif", False, INK, 21, 1.36),
    ("4. Não confunda acertos com nota: a TRI decide (正解数を点数と混同しないように。点数は TRI が決めます)", "serif", False, INK, 21, 1.36),
    ("5. Anote as dúvidas e espere a nota de janeiro (疑問をメモして、1月の点数を待とう)", "serif", False, INK, 21, 1.36),
])
f.gloss("o caderno 問題冊子 · conferir 照合する · a abstenção 欠席率 · a reaplicação 再試験の申請 · estimar 推し量る · pesar はかりにかける。")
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("もう解答を確認しましたか、それとも点数を待つ方がいいですか。2 文書いて送ってください。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　自分のことを話そう", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "もう解答を確認しましたか、それとも点数を待つ方がいいですか。2 文書いて送ってください。", 20, "sans", False, GREY, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "estudo.jpg", ix, iy3, CW, 280)
caption(p, ix, iy3 + 280, CW,
        "Estudantes em uma biblioteca: depois do gabarito, a espera agora é pela nota, em janeiro.",
        "Foto: Gary Todd / Wikimedia Commons — CC0")
print("P5 col3 ends", iy3 + 280 + 110)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　5ページの練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "解答は8ページ　レベルは混ざっています。番号で答えを探そう", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("5ページの記事を読んで正しい答えを選ぼう。")
e.ex("B1", "1つ選ぼう", "B", "公式の解答は11月18日水曜日に発表されます",
     "O gabarito oficial sai... A. no dia 30 · B. na quarta, 18 de novembro · C. em janeiro de 2027", size=20, gap=8)
e.ex("B1", "1つ選ぼう", "B", "公式の解答は Inep のサイトの「試験と解答」コーナーで確認できます",
     "Onde conferir o gabarito? A. no cursinho · B. no portal do Inep, em Provas e Gabaritos · C. na escola", size=20, gap=8)
e.ex("B1", "1つ選ぼう", "A", "色のちがう問題冊子にはそれぞれの解答があります",
     "Cada caderno... A. tem o seu gabarito · B. tem o mesmo gabarito · C. não tem gabarito", size=20, gap=8)
e.ex("B1", "1つ選ぼう", "B", "正解の数は得点ではありません，TRI 成績を決めます",
     "O número de acertos... A. é a nota final · B. não é a nota: a TRI decide · C. não importa", size=20, gap=8)
e.ex("B1", "1つ選ぼう", "B", "個人の成績は2027年1月18日に発表されます",
     "A nota individual sai... A. na noite do dia 15 · B. em 18 de janeiro de 2027 · C. no dia 20", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("枠の中の言葉で埋めよう。")
e.para("gabarito · caderno · conferir · abstenção · reaplicação · pesar", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "文を完成させよう", "gabarito", "gabarito = 模範解答",
     "Depois da prova, começa a espera pelo ___.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "caderno", "caderno = 問題冊子",
     "Confira a cor do seu ___ antes de abrir o gabarito.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "conferir", "conferir = 照合する",
     "No portal do Inep, dá para ___ as respostas.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "abstenção", "abstenção = 欠席率",
     "O segundo dia teve 36% de ___.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "reaplicação", "reaplicação = 再試験の申請",
     "Quem teve problema pode pedir a ___ até o dia 20.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "pesa", "pesar、現在形、elaの形：pesa",
     "A TRI ___ a coerência das respostas.", instr="補おう", size=20, gap=8)
e.head("C　O FUTURO DO PRESENTE", 25)
e.bridge("未来形（futuro do presente）で補おう。")
e.ex("B1", "文を完成させよう", "sairá", "sair 未来形：sairá",
     "A nota individual ___ (sair) em 18 de janeiro de 2027.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "conferirão", "conferir、未来形、elesの形：conferirão",
     "Os candidatos ___ (conferir) as respostas no portal do Inep.", instr="補おう", size=20, gap=8)
e.ex("B2", "文を完成させよう", "decidirá", "decidir 未来形：decidirá",
     "A TRI ___ (decidir) a nota de cada candidato.", instr="補おう", size=20, gap=8)
e.ex("B2", "文を完成させよう", "chegará", "chegar 未来形：chegará",
     "A Black Friday ___ (chegar) na sexta, dia 27.", instr="補おう", size=20, gap=8)
e.head("D　VERDADEIRO OU FALSO?", 25)
e.ex("B1", "正しいか間違いか", "Verdadeiro", "正しい：非公式の解答は自分の出来を推し量るためだけのものです",
     "Os gabaritos extraoficiais servem para estimar o desempenho. Verdadeiro ou falso?", instr="正しいか間違いか", size=20, gap=8)
e.ex("B1", "正しいか間違いか", "Falso", "間違い：公式の解答を発表するのは Inep です。予備校ではありません",
     "O gabarito oficial é publicado pelos cursinhos. Verdadeiro ou falso?", instr="正しいか間違いか", size=20, gap=8)
e.ex("B2", "正しいか間違いか", "Verdadeiro", "正しい：TRI 答えの一貫性と問題の難しさで採点します",
     "A TRI pesa a coerência das respostas e a dificuldade das questões. Verdadeiro ou falso?", instr="正しいか間違いか", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jovens.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APROFUNDAMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APROFUNDAMENTO　深読み", "A Lucerna", "NÍVEL B2　O gabarito explicado　公式の解答の解説")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("O gabarito explicado: por que dia 18, e não dia 30", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B2")
f.para("O Enem 2026 tem dois domingos: 8 e 15 de novembro. No dia 8: redação, Linguagens e Ciências Humanas, das 13h30 às 19h. No dia 15: Natureza e Matemática, das 13h30 às 18h30, com 36% de abstenção. Esta edição explica a data que a semana esperava: o gabarito oficial.")
f.para("O edital (nº 64/2026) fixa um prazo, não uma data: os gabaritos saem «até o 10º dia útil após o 2º dia de aplicação». Contar dias úteis não é contar dias: sábados e domingos não contam — e o feriado do dia 20 também não conta. Pelas contas do edital, o prazo era 30 de novembro.")
f.para("Mas o Inep antecipou: o gabarito sai na quarta, 18 — o 3º dia útil depois do dia 15. Do dia 16 ao dia 30 são 10 dias úteis; do dia 16 ao dia 18, só 3. O Inep publicou 7 dias úteis antes do prazo. O caminho é o portal do Inep, na página de Provas e Gabaritos.")
f.para("E depois do gabarito, a nota: a TRI — a Teoria de Resposta ao Item — calcula a nota pela coerência das respostas. Dois candidatos com o mesmo número de acertos podem ter notas diferentes: a TRI olha quais questões cada um acertou. Lembre: o gabarito diz as respostas, não a nota — e o chute não vira nota: a nota só sai em janeiro.")
f.gloss("o prazo 締め切り · o dia útil 平日 · antecipar 前倒しする · a abstenção 欠席率 · a coerência 一貫性 · o chute あてずっぽうの答え。")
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
p.text(MX, gy + 10, "O GABARITO EM NÚMEROS　公式の解答の数字 (Edital nº 64/2026 do Inep)", 26, "sans", True, OLIVE)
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
p.text(bx2 + 22, gy + 68, "O QUE O GABARITO DIZ　解答が言っていること", 21, "sans", True, INK)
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
p.text(MX, ey + 28, "EXERCÍCIOS　6ページの練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "解答は8ページ　レベルは混ざっています。番号で答えを探そう", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LER OS GRÁFICOS", 25)
e.bridge("上の2つの図を見て正しい答えを選ぼう。")
e.ex("B2", "1つ選ぼう", "A", "11月16日から30日まで、平日は10日あります",
     "De 16 a 30 de novembro são... A. 10 dias úteis · B. 15 dias · C. 3 dias úteis", size=17, gap=0)
e.ex("B2", "1つ選ぼう", "B", "公式の解答は平日で数えて3日目に発表されました",
     "O gabarito saiu no... A. 10º dia útil · B. 3º dia útil · C. 1º dia útil", size=17, gap=0)
e.ex("B2", "1つ選ぼう", "B", "7平日早くなりました",
     "O Inep antecipou o gabarito em... A. 3 dias úteis · B. 7 dias úteis · C. 10 dias úteis", size=17, gap=0)
e.ex("B2", "1つ選ぼう", "B", "公式の解答には180問の選択問題の答えが含まれています",
     "O gabarito tem as respostas de... A. 90 questões · B. 180 questões · C. 45 questões", size=17, gap=0)
e.ex("B2", "1つ選ぼう", "B", "公式の解答に最終的な点数は含まれていません。点数は TRI が決めます",
     "O gabarito diz... A. a nota final · B. as respostas corretas · C. a nota da redação", size=17, gap=0)
e.ex("B2", "1つ選ぼう", "B", "個人の成績は2027年1月18日に発表されます",
     "A nota individual sai... A. em novembro · B. em 18 de janeiro de 2027 · C. no dia 15", size=17, gap=0)
e.head("B　COMPREENSÃO", 25)
e.ex("B2", "1つ選ぼう", "B", "Enemは8日と15日の2つの日曜日に行われます",
     "O Enem tem... A. um só domingo · B. dois domingos: 8 e 15 · C. três domingos", size=17, gap=0)
e.ex("B2", "1つ選ぼう", "B", "2日目の欠席率は36%です",
     "No dia 15, a abstenção foi de... A. 10% · B. 36% · C. 5%", size=17, gap=0)
e.ex("B2", "1つ選ぼう", "B", "週末と祝日は平日に数えません",
     "Na contagem dos dias úteis... A. tudo conta · B. sábados, domingos e o feriado não contam · C. só o feriado conta", size=17, gap=0)
e.ex("B2", "1つ選ぼう", "B", "再試験の申請は11月16日から20日までです",
     "O pedido de reaplicação vai... A. até o dia 30 · B. de 16 a 20 de novembro · C. até janeiro", size=17, gap=0)
e.head("C　OS TEMPOS DO TEXTO", 25)
e.bridge("文の意味に合う正しい動詞の形で補おう。")
e.ex("B2", "文を完成させよう", "serão", "未来形：serão",
     "Os gabaritos ___ (ser) publicados na quarta, 18.", instr="補おう", size=17, gap=0)
e.ex("B2", "文を完成させよう", "contam", "現在形：contam",
     "Os fins de semana não ___ (contar) na conta.", instr="補おう", size=17, gap=0)
e.ex("B2", "文を完成させよう", "fixa", "現在形：fixa",
     "O edital ___ (fixar) um prazo, não uma data.", instr="補おう", size=17, gap=0)
e.ex("B2", "文を完成させよう", "antecipou", "過去形：antecipou",
     "O Inep ___ (antecipar) o gabarito em 7 dias úteis.", instr="補おう", size=17, gap=0)
e.head("D　AS PALAVRAS DA PROVA", 25)
e.bridge("枠の中の言葉で埋めよう：prazo · dia útil · coerência · chute")
e.ex("B2", "文を完成させよう", "prazo", "prazo = 締め切り",
     "O edital fixa um ___, não uma data.", instr="補おう", size=17, gap=0)
e.ex("B2", "文を完成させよう", "dia útil", "dia útil = 平日",
     "O gabarito sai até o 10º ___ depois do dia 15.", instr="補おう", size=17, gap=0)
e.ex("B2", "文を完成させよう", "coerência", "coerência = 一貫性",
     "A TRI olha a ___ das respostas.", instr="補おう", size=17, gap=0)
e.ex("B2", "文を完成させよう", "chute", "chute = あてずっぽうの答え",
     "Um ___ certo vale menos do que um acerto consistente.", instr="補おう", size=17, gap=0)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-aprofundamento.svg")
print("P6 saved, exercises so far:", len(REG))
