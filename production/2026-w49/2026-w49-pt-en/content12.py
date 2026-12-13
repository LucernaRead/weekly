# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · CAPA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 6　SEXTA EDIÇÃO", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "TODA SEMANA EM PORTUGUÊS　Every week　The Portuguese that Brazil is reading", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "30 DE NOVEMBRO A 6 DE DEZEMBRO DE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "A Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "PORTUGUESE WEEKLY　VOL.6　FLAMENGO CAMPEÃO　A LIBERTADORES　A FINAL DA COPA", 32, "serif", True, OLIVE, anchor="middle", spacing=0)
p.text(975, 372, "TEXT IN PORTUGUESE　EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "A SEMANA DAS FINAIS!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Sábado, 28: a Libertadores. Domingo, 6: a final da Copa — e o Flamengo já é campeão.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Finals week", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Libertadores final, 28 November · Copa final, 6 December", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "A NOTÍCIA　Top story", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Flamengo é campeão brasileiro: o décimo título", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Da redação da A Lucerna　Nível de leitura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("No sábado, 21 de novembro, o Flamengo empatou com o Palmeiras por 1 a 1, no Nubank Parque, em São Paulo — e é o campeão brasileiro de 2026. Com 80 pontos contra 74 do Palmeiras, o time não pode mais ser alcançado. É o décimo título nacional do Flamengo — e o terceiro bicampeonato da história do clube.", size=24)
f.para("E a semana é das finais: no sábado, 28, às 17h, o Palmeiras joga a final da Libertadores contra o Estudiantes, no Centenário, em Montevidéu. O Palmeiras busca o quarto título; o Estudiantes, o quinto. O Palmeiras venceu por 1 a 0, com gol de Ramón Sosa no segundo tempo, e conquistou o quarto título; o Estudiantes ficou com o vice.", size=24)
f.para("Na terça, 17, o Brasil venceu Singapura por 7 a 0, no Estádio Nacional de Singapura. Vini Jr. marcou três vezes — aos 9, 15 e 21 minutos — e Endrick, Estêvão e Rayan completaram; o sétimo foi contra, de Suhaimi. É o último jogo da Seleção em 2026.", size=24)
f.para("Na segunda, 30, cai a primeira parcela do 13º salário — e é também a Cyber Monday, o dia das ofertas na internet. O 13º é o salário extra de dezembro: a primeira parcela é metade do salário, sem desconto. E o Natal já chega: no sábado, 5, acende-se a árvore do Ibirapuera, a maior de São Paulo.", size=24)
f.para("A semana fecha no domingo, 6: a final da Copa é no domingo, 6 de dezembro, no Mané Garrincha, em Brasília — Grêmio × Palmeiras, a primeira final em jogo único da história da Copa. No mesmo dia, é o segundo domingo do Advento — e a segunda fase da Fuvest. Boa leitura — e boa final!", size=24)
f.bridge("Key words｜o título: title · o campeão: champion · a final: the final · o 13º salário: 13th-month salary.")
f.box("A SEMANA EM NÚMEROS　In numbers", [
    ("10 — o décimo título do Flamengo (Flamengo's 10th title)", "serif", False, INK, 20, 1.35),
    ("80 — os pontos do campeão Flamengo (champion Flamengo, 80 points)", "serif", False, INK, 20, 1.35),
    ("7–0 — Brasil × Singapura, terça 17 (Brazil 7–0 Singapore)", "serif", False, INK, 20, 1.35),
    ("30 — a Cyber Monday e o 13º (30 November: Cyber Monday and the 13th-month salary)", "serif", False, INK, 20, 1.35),
], tsize=19)
f.head("AGORA VOCÊ　Now you try", 25)
f.ex("A2", "Complete the sentence", "décimo", "Flamengo's 10th title",
     "O Flamengo conquistou o seu ___ título nacional.", size=19, gap=4)
f.ex("A2", "Complete the sentence", "7", "Brazil beat Singapore 7–0",
     "O Brasil venceu Singapura por ___ a 0.", size=19, gap=4)
f.ex("A2", "Complete the sentence", "28", "The Libertadores final is on 28 November",
     "A final da Libertadores é no sábado, ___ de novembro.", size=19, gap=4)
f.ex("A2", "Complete the sentence", "30", "Cyber Monday is on 30 November",
     "A Cyber Monday é na segunda, ___ de novembro.", size=19, gap=4)
f.ex("A2", "Complete the sentence", "6", "The final is on 6 December",
     "A final da Copa é no dia ___ de dezembro.", size=19, gap=4)
f.ex("B1", "Complete the sentence", "5", "The Ibirapuera Christmas tree lights up on 5 December",
     "A árvore do Ibirapuera acende no sábado, ___ de dezembro.", size=19, gap=4)
f.end_report()

# ---- a semana, dia a dia (col 3) ----
gx, gw = COLX[3], CW
gy = 588
semana = ["Seg 30 — a Cyber Monday e o 13º salário.",
          "Ter 1 — começa o Dezembro Vermelho.",
          "Qua 2 — o Dia Nacional do Samba.",
          "Qui 3 — estreia o filme «Amadeo».",
          "Sex 4 — a semana da final da Copa.",
          "Sáb 5 — a árvore do Ibirapuera acende.",
          "Dom 6 — a final da Copa e a Fuvest."]
LHS = 21.5 * 1.35
sh = 104 + sum(8 + len(wrap(t, "serif", False, 21.5, gw - 44)) * LHS + 6 for t in semana) + 16
p.rect(gx, gy, gw, sh, fill=BOX)
p.text(gx + 22, gy + 40, "A SEMANA, DIA A DIA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "30 de novembro a 6 de dezembro", 19, "sans", False, GREY)
yy = gy + 104
for t in semana:
    yy = p.para(gx + 22, yy + 8, t, 21.5, "serif", False, INK, gw - 44, 1.35) + 6
print("P1 col3 semana ends", gy + sh)

# ---- conteúdo (col 3) ----
sy = gy + sh + 26
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "NESTA EDIÇÃO　In this issue", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "Cyber Monday e o 13º", "A2"),
    ("Pág. 3", "O Dia Nacional do Samba", "A2→B1"),
    ("Pág. 4", "Boca é campeão", "B1"),
    ("Pág. 5", "GTA VI e a Fuvest", "B1"),
    ("Pág. 6", "A desigualdade, em números", "B2"),
    ("Pág. 7", "Frases da semana", "A2→B2"),
    ("Pág. 8", "Exercícios e respostas", "todos"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- palavra da semana (col 3) ----
my = sy + 340 + 26
p.text(gx, my + 24, "A PALAVRA DA SEMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« o título »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "o prêmio de quem vence o campeonato.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "o título = title; o campeão = champion.", 19, "sans", False, GREY, gw, 1.35)
print("P1 col3 ends", wy + 60)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "garrincha.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "O estádio Mané Garrincha, em Brasília, em foto de Luis Dantas: no domingo, 6, ele recebe a final da Copa do Brasil — Grêmio × Palmeiras, a primeira final em jogo único. (Página 4)",
        "Foto: Luis Dantas / Wikimedia Commons — Domínio público")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-tv")
f2.head("A SEMANA EM DOIS TEMPOS", 25)
f2.para("Sábado, 28: Palmeiras 1 × 0 Estudiantes, em Montevidéu — gol de Ramón Sosa; o Palmeiras é tetracampeão da Libertadores.", 21.5)
f2.para("Domingo, 6: a final da Copa, Grêmio × Palmeiras, às 17h, no Mané Garrincha — e a segunda fase da Fuvest, no mesmo dia.", 21.5)
f2.end_report()
# col 3 EM POUCAS PALAVRAS
bx = COLX[3]
p.rect(bx, 1874, CW, 474, fill=BOX)
p.text(bx + 22, 1914, "EM POUCAS PALAVRAS　In brief", 22, "sans", True, OLIVE)
brefs = [
    ("O CAMPEÃO", "O Flamengo é o campeão de 2026, com 80 pontos. (Página 4)"),
    ("A LIBERTADORES", "Sábado, 28: Palmeiras × Estudiantes, em Montevidéu. (Página 4)"),
    ("O 13º E AS COMPRAS", "Na segunda, 30, a Cyber Monday e o 13º. (Página 2)"),
]
byy = 1938
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2350
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÂMPAGO　Lightning quiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Read the front page and choose the right answer　Answers on page 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Multiple choice", "A", "Flamengo won the title with 80 points",
      "O Flamengo é o campeão brasileiro de 2026 com... A. 80 pontos · B. 74 pontos · C. 70 pontos", size=21)
qf.ex("A2", "Multiple choice", "A", "7–0 against Singapore",
      "O jogo contra Singapura terminou... A. 7 a 0 para o Brasil · B. 3 a 2 para o Brasil · C. 0 a 0", size=21)
qf.ex("A2", "Multiple choice", "A", "The Libertadores final is on 28 November",
      "A final da Libertadores é... A. no dia 28 · B. no dia 21 · C. no dia 6", size=21)
qf.ex("A2", "Multiple choice", "A", "The Copa do Brasil final is on 6 December",
      "A final da Copa do Brasil é... A. no dia 6 de dezembro · B. no dia 6 de novembro · C. no dia 30", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-capa.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA　Life", "A Lucerna", "NÍVEL A2　Cyber Monday e o 13º　Cyber Monday and the 13th-month salary")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Segunda, 30 de novembro: Cyber Monday e o 13º", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: A2")
f.para("Segunda, 30 de novembro, é a Cyber Monday: o dia das ofertas na internet, logo depois da Black Friday. É a segunda-feira das compras online — celulares, roupas, livros e eletrodomésticos com desconto, sem sair de casa.")
f.para("E a segunda, 30, é também o dia do 13º: cai a primeira parcela do 13º salário. Na segunda, 30, o 13º cai na conta — metade do salário de novembro, sem desconto de INSS nem de Imposto de Renda. É o salário extra de dezembro.")
f.para("A segunda parcela vem até o dia 18 de dezembro — porque o dia 20, o prazo da lei, cai num domingo. E 2026 traz uma novidade: é o primeiro 13º com a nova regra do Imposto de Renda — quem ganha até R$ 5 mil por mês não paga imposto sobre o salário.")
f.para("E dezembro é também o mês do Natal: no sábado, 5, acende-se a árvore do Ibirapuera, com 57 metros — a maior de São Paulo. A festa vai até o dia 3 de janeiro, com show de luzes no lago. E no dia 1º, começa o Dezembro Vermelho, o mês de prevenção da Aids, e o Dezembro Laranja, contra o câncer de pele.")
f.head("E O COMÉRCIO NA SEGUNDA?", 25)
f.para("Na Cyber Monday, compre só em sites conhecidos e guarde o comprovante. Antes de comprar, confira o preço em mais de um lugar — e veja o prazo de entrega: na semana das ofertas, a entrega pode demorar mais.", 23.5)
f.box("PARA NÃO ERRAR　The mantra", [
    ("«Compare o preço antes, guarde o anúncio e compre com calma.» Três passos e a compra fica tranquila: na Cyber Monday, confira também a política de troca.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("o 13º salário 13th-month salary · a parcela instalment · o desconto discount; deduction · o comprovante receipt · a entrega delivery · a prevenção prevention.")
f.end_report()

# col 3: facts + e você? (sequential, measured)
ix = COLX[3]
facts = ["O 13º salário é pago em duas parcelas: novembro e dezembro.",
         "A Cyber Monday é a segunda depois da Black Friday.",
         "Em 2026, quem ganha até R$ 5 mil por mês não paga Imposto de Renda."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 38
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "VOCÊ SABIA?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E você? Na Cyber Monday, você compra na internet ou na loja? Escreva duas frases em português e mande para a redação: as melhores saem na página 7, «Cartas dos leitores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Do you shop for Cyber Monday online or in a shop? Write two sentences and send them in.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　Tell us about yourself", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Do you shop for Cyber Monday online or in a shop? Write two sentences and send them in.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- A semana do dinheiro, dia a dia: 4 day boxes ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "A SEMANA DO DINHEIRO, DIA A DIA　Money week, day by day", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Da Cyber Monday à final da Copa　From Cyber Monday to the Copa final", 20, "sans", False, GREY, anchor="end")
times = [
    ("SEG 30", "a Cyber Monday e o 13º salário", "Monday: Cyber Monday, 13th-month salary"),
    ("TER 1", "o Dezembro Vermelho começa", "Tuesday: Dezembro Vermelho begins"),
    ("SÁB 5", "a árvore do Ibirapuera acende", "Saturday: the Ibirapuera Christmas tree lights up"),
    ("DOM 6", "a final da Copa e a Fuvest", "Sunday: the Copa final and Fuvest"),
]
for i, (t, lab, cn) in enumerate(times):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 116, t, 32, "serif", True, OLIVE)
    yy = p.para(bx + 170, dy + 92, lab, 21.5, "serif", False, INK, CW - 192, 1.36)
    p.para(bx + 170, yy + 20, cn, 19, "sans", False, GREY, CW - 192, 1.3)
p.para(MX, dy + 234, "Atenção: nem toda oferta é oferta de verdade. Anote o preço antes da segunda e compare na hora de comprar — e guarde o anúncio e o comprovante.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　PAGE 2 EXERCISES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed — find answers by number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　COMPREENSÃO", 22)
e.bridge("Read page 2 and choose the right answer.")
e.ex("A2", "Multiple choice", "B", "Cyber Monday is on Monday 30 November",
     "A Cyber Monday é... A. na sexta · B. na segunda, 30 · C. no domingo", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "The 13th-month salary is extra pay for December",
     "O 13º salário é... A. um desconto · B. um salário extra de dezembro · C. um imposto", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "The first instalment is half a month's pay",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "The second instalment is due by 18 December at the latest",
     "A segunda parcela do 13º vem até... A. o dia 20 · B. o dia 18 de dezembro · C. o dia 30", size=20, gap=8)
e.ex("A2", "Multiple choice", "A", "The Christmas tree lights up on Saturday 5 December",
     "A árvore do Ibirapuera acende... A. no sábado, 5 · B. na segunda, 30 · C. no dia 25", size=20, gap=8)
e.head("B　O PRESENTE", 22)
e.bridge("Fill in the present-tense form of the verb.")
e.ex("A2", "Complete the sentence", "compara", "comparar present tense você form: compara",
     "Você ___ (comparar) os preços antes de comprar.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Complete the sentence", "fazem", "fazer present tense eles form: fazem",
     "Os sites ___ (fazer) promoções o dia todo.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Complete the sentence", "compramos", "comprar present tense nós form: compramos",
     "Nós ___ (comprar) na internet.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Complete the sentence", "chega", "chegar present tense ele form: chega",
     "O Natal ___ (chegar) com as luzes nas ruas.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Complete the sentence", "cai", "cair, present tense, ele form: cai",
     "O 13º ___ (cair) na conta na segunda, 30.", instr="Fill in", size=20, gap=8)
e.head("C　COMPLETE COM OS NÚMEROS", 22)
e.bridge("Fill in with numbers from pages 1 and 2.")
e.ex("A2", "Complete the sentence", "30", "Cyber Monday is on 30 November",
     "A Cyber Monday é no dia ___ de novembro.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Complete the sentence", "50", "The first instalment is half a month's pay, i.e. 50%",
     "A primeira parcela do 13º é ___ % do salário.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "57", "The Christmas tree is 57 metres tall",
     "A árvore do Ibirapuera tem ___ metros.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Complete the sentence", "18", "The second instalment is due by 18 December at the latest",
     "A segunda parcela do 13º vem até o dia ___ de dezembro.", instr="Fill in", size=20, gap=8)
e.head("D　AS PALAVRAS", 22)
e.match_set("A2", "Vocabulary matching",
            ["o 13º salário", "a parcela", "o comprovante", "a prevenção"],
            ["o salário extra de dezembro",
             "uma parte do pagamento",
             "a prova da compra",
             "o cuidado para evitar uma doença"],
            ["a", "b", "c", "d"],
            ["13º=extra pay for December a", "parcela=part of a payment b", "comprovante=proof of purchase c", "prevenção=prevention to avoid illness d"],
            instr="Match the pairs")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
