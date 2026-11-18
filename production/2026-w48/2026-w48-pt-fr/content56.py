# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JOVENS (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JOVENS　Jeunesse", "A Lucerna", "NÍVEL B1　O gabarito chegou: quarta, 18 de novembro")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("O gabarito chegou: quarta, 18 de novembro", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B1")
f.para("A espera acabou: o gabarito oficial do Enem saiu na quarta, 18 de novembro. O MEC e o Inep anunciaram a data no domingo, 15, no balanço do segundo dia de prova. São as respostas dos dois domingos — as 180 questões objetivas, com todos os tipos de caderno.")
f.para("Onde conferir? No portal do Inep, na área de Provas e Gabaritos. Atenção à cor do seu caderno e à língua estrangeira do primeiro dia: cada caderno tem o seu gabarito. O gabarito oficial vale como correção — os extraoficiais, da noite do dia 15, servem só para estimar.")
f.para("E a nota? O gabarito não é a nota: a nota individual sai em 18 de janeiro de 2027, na Página do Participante, com a conta gov.br. O Enem usa a TRI, que pesa a coerência das respostas e a dificuldade das questões. E quem teve problema previsto no edital pode pedir a reaplicação de 16 a 20 de novembro.")
f.para("O segundo dia teve 36% de abstenção — o maior índice desde 2020, segundo o balanço do MEC. E a semana dos jovens tem mais: na sexta, 27, a Black Friday; no domingo, 29, o primeiro domingo do Advento. Depois do gabarito, respire: a nota vem em janeiro.")
f.box("O PLANO DO GABARITO", [
    ("1. Confira a cor do seu caderno antes de abrir o gabarito (vérifiez la couleur de votre livret avant de vérifier le corrigé)", "serif", False, INK, 21, 1.36),
    ("2. Baixe o gabarito no portal do Inep (téléchargez le corrigé officiel sur le portail de l'Inep)", "serif", False, INK, 21, 1.36),
    ("3. Conte os acertos por área, não só o total (comptez les bonnes réponses par matière, pas seulement le total)", "serif", False, INK, 21, 1.36),
    ("4. Não confunda acertos com nota: a TRI decide (le nombre de bonnes réponses n'est pas la note : c'est la TRI qui décide)", "serif", False, INK, 21, 1.36),
    ("5. Anote as dúvidas e espere a nota de janeiro (notez vos questions et attendez la note de janvier)", "serif", False, INK, 21, 1.36),
])
f.gloss("o caderno le livret d'examen · conferir vérifier · a abstenção le taux d'absence · a reaplicação la demande de rattrapage · estimar estimer · pesar peser.")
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Avez-vous déjà vérifié vos réponses, ou préférez-vous attendre la note ? Écrivez deux phrases et envoyez-les.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　Parlez de vous", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Avez-vous déjà vérifié vos réponses, ou préférez-vous attendre la note ? Écrivez deux phrases et envoyez-les.", 20, "sans", False, GREY, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "estudo.jpg", ix, iy3, CW, 280)
caption(p, ix, iy3 + 280, CW,
        "Estudantes em uma biblioteca: depois do gabarito, a espera agora é pela nota, em janeiro.",
        "Foto: Gary Todd / Wikimedia Commons — CC0")
print("P5 col3 ends", iy3 + 280 + 110)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　EXERCICES DE LA PAGE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés — trouvez les réponses par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Lisez l'article de la page 5 et choisissez la bonne réponse.")
e.ex("B1", "Choix multiple", "B", "Le corrigé officiel paraît le mercredi 18 novembre",
     "O gabarito oficial sai... A. no dia 30 · B. na quarta, 18 de novembro · C. em janeiro de 2027", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Le corrigé officiel est sur le portail de l'Inep, dans la section des épreuves et des corrigés",
     "Onde conferir o gabarito? A. no cursinho · B. no portal do Inep, em Provas e Gabaritos · C. na escola", size=20, gap=8)
e.ex("B1", "Choix multiple", "A", "Chaque couleur de livret d'examen a son propre corrigé",
     "Cada caderno... A. tem o seu gabarito · B. tem o mesmo gabarito · C. não tem gabarito", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Le nombre de bonnes réponses n'est pas la note, TRI détermine la note",
     "O número de acertos... A. é a nota final · B. não é a nota: a TRI decide · C. não importa", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Les résultats individuels paraissent le 18 janvier 2027",
     "A nota individual sai... A. na noite do dia 15 · B. em 18 de janeiro de 2027 · C. no dia 20", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Complétez avec les mots de l'encadré.")
e.para("gabarito · caderno · conferir · abstenção · reaplicação · pesar", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Complétez la phrase", "gabarito", "gabarito = le corrigé",
     "Depois da prova, começa a espera pelo ___.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "caderno", "caderno = le livret d'examen",
     "Confira a cor do seu ___ antes de abrir o gabarito.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "conferir", "conferir = vérifier",
     "No portal do Inep, dá para ___ as respostas.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "abstenção", "abstenção = le taux d'absence",
     "O segundo dia teve 36% de ___.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "reaplicação", "reaplicação = la demande de rattrapage",
     "Quem teve problema pode pedir a ___ até o dia 20.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "pesa", "pesar, présent, forme ela : pesa",
     "A TRI ___ a coerência das respostas.", instr="Complétez", size=20, gap=8)
e.head("C　O FUTURO DO PRESENTE", 25)
e.bridge("Complétez au futur (futuro do presente).")
e.ex("B1", "Complétez la phrase", "sairá", "sair futur : sairá",
     "A nota individual ___ (sair) em 18 de janeiro de 2027.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "conferirão", "conferir, futur, forme eles : conferirão",
     "Os candidatos ___ (conferir) as respostas no portal do Inep.", instr="Complétez", size=20, gap=8)
e.ex("B2", "Complétez la phrase", "decidirá", "decidir futur : decidirá",
     "A TRI ___ (decidir) a nota de cada candidato.", instr="Complétez", size=20, gap=8)
e.ex("B2", "Complétez la phrase", "chegará", "chegar futur : chegará",
     "A Black Friday ___ (chegar) na sexta, dia 27.", instr="Complétez", size=20, gap=8)
e.head("D　VERDADEIRO OU FALSO?", 25)
e.ex("B1", "Vrai ou faux", "Verdadeiro", "Vrai : les corrigés officieux servent seulement à estimer votre performance",
     "Os gabaritos extraoficiais servem para estimar o desempenho. Verdadeiro ou falso?", instr="Vrai ou faux ?", size=20, gap=8)
e.ex("B1", "Vrai ou faux", "Falso", "Faux : le corrigé officiel est publié par l'Inep, pas par les cours de préparation",
     "O gabarito oficial é publicado pelos cursinhos. Verdadeiro ou falso?", instr="Vrai ou faux ?", size=20, gap=8)
e.ex("B2", "Vrai ou faux", "Verdadeiro", "Vrai : TRI note selon la cohérence de vos réponses et la difficulté des questions",
     "A TRI pesa a coerência das respostas e a dificuldade das questões. Verdadeiro ou falso?", instr="Vrai ou faux ?", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jovens.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APROFUNDAMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APROFUNDAMENTO　Approfondissement", "A Lucerna", "NÍVEL B2　O gabarito explicado　Le corrigé officiel, expliqué")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("O gabarito explicado: por que dia 18, e não dia 30", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B2")
f.para("O Enem 2026 tem dois domingos: 8 e 15 de novembro. No dia 8: redação, Linguagens e Ciências Humanas, das 13h30 às 19h. No dia 15: Natureza e Matemática, das 13h30 às 18h30, com 36% de abstenção. Esta edição explica a data que a semana esperava: o gabarito oficial.")
f.para("O edital (nº 64/2026) fixa um prazo, não uma data: os gabaritos saem «até o 10º dia útil após o 2º dia de aplicação». Contar dias úteis não é contar dias: sábados e domingos não contam — e o feriado do dia 20 também não conta. Pelas contas do edital, o prazo era 30 de novembro.")
f.para("Mas o Inep antecipou: o gabarito sai na quarta, 18 — o 3º dia útil depois do dia 15. Do dia 16 ao dia 30 são 10 dias úteis; do dia 16 ao dia 18, só 3. O Inep publicou 7 dias úteis antes do prazo. O caminho é o portal do Inep, na página de Provas e Gabaritos.")
f.para("E depois do gabarito, a nota: a TRI — a Teoria de Resposta ao Item — calcula a nota pela coerência das respostas. Dois candidatos com o mesmo número de acertos podem ter notas diferentes: a TRI olha quais questões cada um acertou. Lembre: o gabarito diz as respostas, não a nota — e o chute não vira nota: a nota só sai em janeiro.")
f.gloss("o prazo la date limite · o dia útil jour ouvré · antecipar en avance · a abstenção le taux d'absence · a coerência la cohérence · o chute une réponse au hasard.")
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
p.text(MX, gy + 10, "O GABARITO EM NÚMEROS　le corrigé officiel en chiffres (Edital nº 64/2026 do Inep)", 26, "sans", True, OLIVE)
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
p.text(bx2 + 22, gy + 68, "O QUE O GABARITO DIZ　ce que dit le corrigé", 21, "sans", True, INK)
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
p.text(MX, ey + 28, "EXERCÍCIOS　EXERCICES DE LA PAGE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés — trouvez les réponses par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LER OS GRÁFICOS", 25)
e.bridge("Regardez les deux graphiques ci-dessus et choisissez la bonne réponse.")
e.ex("B2", "Choix multiple", "A", "Entre le 16 et le 30 novembre, il y a 10 jours ouvrés",
     "De 16 a 30 de novembro são... A. 10 dias úteis · B. 15 dias · C. 3 dias úteis", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Le corrigé officiel est paru le 3e jour ouvré",
     "O gabarito saiu no... A. 10º dia útil · B. 3º dia útil · C. 1º dia útil", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Sept jours ouvrés plus tôt",
     "O Inep antecipou o gabarito em... A. 3 dias úteis · B. 7 dias úteis · C. 10 dias úteis", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Le corrigé officiel contient les réponses aux 180 questions à choix multiple",
     "O gabarito tem as respostas de... A. 90 questões · B. 180 questões · C. 45 questões", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Le corrigé officiel ne contient pas la note finale ; c'est la TRI qui décide de la note",
     "O gabarito diz... A. a nota final · B. as respostas corretas · C. a nota da redação", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Les résultats individuels paraissent le 18 janvier 2027",
     "A nota individual sai... A. em novembro · B. em 18 de janeiro de 2027 · C. no dia 15", size=17, gap=0)
e.head("B　COMPREENSÃO", 25)
e.ex("B2", "Choix multiple", "B", "L'Enem se déroule sur deux dimanches : 8 et 15",
     "O Enem tem... A. um só domingo · B. dois domingos: 8 e 15 · C. três domingos", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Le taux d'absence du 2e jour est de 36 %",
     "No dia 15, a abstenção foi de... A. 10% · B. 36% · C. 5%", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Les week-ends et le jour férié ne comptent pas comme jours ouvrés",
     "Na contagem dos dias úteis... A. tudo conta · B. sábados, domingos e o feriado não contam · C. só o feriado conta", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Demandes de rattrapage : 16–20 novembre",
     "O pedido de reaplicação vai... A. até o dia 30 · B. de 16 a 20 de novembro · C. até janeiro", size=17, gap=0)
e.head("C　OS TEMPOS DO TEXTO", 25)
e.bridge("Complétez avec la forme verbale correcte selon le sens de la phrase.")
e.ex("B2", "Complétez la phrase", "serão", "futur : serão",
     "Os gabaritos ___ (ser) publicados na quarta, 18.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "contam", "présent : contam",
     "Os fins de semana não ___ (contar) na conta.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "fixa", "présent : fixa",
     "O edital ___ (fixar) um prazo, não uma data.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "antecipou", "passé : antecipou",
     "O Inep ___ (antecipar) o gabarito em 7 dias úteis.", instr="Complétez", size=17, gap=0)
e.head("D　AS PALAVRAS DA PROVA", 25)
e.bridge("Complétez avec les mots de l'encadré : prazo · dia útil · coerência · chute")
e.ex("B2", "Complétez la phrase", "prazo", "prazo = la date limite",
     "O edital fixa um ___, não uma data.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "dia útil", "dia útil = jour ouvré",
     "O gabarito sai até o 10º ___ depois do dia 15.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "coerência", "coerência = la cohérence",
     "A TRI olha a ___ das respostas.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "chute", "chute = une réponse au hasard",
     "Um ___ certo vale menos do que um acerto consistente.", instr="Complétez", size=17, gap=0)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-aprofundamento.svg")
print("P6 saved, exercises so far:", len(REG))
