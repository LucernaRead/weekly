# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　Culture", "A Lucerna", "A2 → B1　O Advento começa: quatro velas até o Natal")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("O Advento começa: quatro velas até o Natal", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: A2 → B1")
f.para("No domingo, 29 de novembro, começa o Advento: as quatro semanas antes do Natal. É o tempo da espera e da preparação — nas igrejas, nas casas e nas ruas, as luzes de Natal começam a aparecer.")
f.para("O símbolo do Advento é a coroa: um círculo de ramos verdes com quatro velas. A cada domingo, acende-se uma vela a mais — e a luz vai crescendo até o Natal. Três velas são roxas, a cor da espera; a terceira, acesa no dia 13, é rosa, a cor da alegria.")
f.para("Os quatro domingos do Advento em 2026 são 29 de novembro e 6, 13 e 20 de dezembro. O Natal é na sexta, 25 de dezembro. E a tradição é antiga: a primeira coroa do Advento, com uma vela para cada dia, foi feita em 1839, na Alemanha, para as crianças contarem os dias.")
f.para("E por que 29 de novembro? Porque o Advento começa sempre no quarto domingo antes do Natal. Em 2026, o Natal cai numa sexta — e o domingo mais perto de 30 de novembro é o dia 29. Sem pressa, uma vela de cada vez: o Natal chega com a luz.")
f.gloss("o Advento Advent · a vela candle · a coroa wreath · a espera waiting · a luz light · acender to light.")
f.head("UM CÍRCULO, QUATRO VELAS", 25)
f.para("Uma coroa é um círculo — sem começo e sem fim. No Advento, o círculo é de ramos verdes, e a luz cresce a cada domingo: uma vela, depois duas, três, quatro. No Natal, a luz está completa.")
f.end_report()

# col 2: Honthorst Nativity (1393x1000 -> 340x244)
zx = COLX[2]
image(p, "natal.jpg", zx + 41, 200, 340, 244)
caption(p, zx, 200 + 244, CW,
        "«A Adoração do Menino», de Gerard van Honthorst (1619–20): o Menino Jesus no centro, cercado de luz — a imagem do Natal que o Advento espera.",
        "Pintura: Gerard van Honthorst / Wikimedia Commons — Domínio público")

# col 3: calendar box + e você + words box (sequential)
ix = COLX[3]
semana = ["Dom 29 — o 1º domingo do Advento.",
          "Dom 6 — o 2º domingo do Advento.",
          "Dom 13 — o 3º domingo: a vela rosa.",
          "Dom 20 — o 4º domingo do Advento."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in semana) + 58  # W47 fix1 (+26): keeps the last line inside the box.
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "OS DOMINGOS DO ADVENTO", 24, "sans", True, OLIVE)
yy3 += 52
for t in semana:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E você? Na sua casa, há uma tradição de Natal — uma vela, uma árvore, um presépio? Escreva duas frases em português e mande para a redação."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Does your family have Christmas traditions — candles, a Christmas tree, a nativity scene? Write two sentences and send them in.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　Tell us about yourself", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Does your family have Christmas traditions — candles, a Christmas tree, a nativity scene? Write two sentences and send them in.", 20, "sans", False, GREY, CW - 44, 1.42)
ky3 = ey3 + eh + 26
kb = "o Advento · a vela · a coroa · o Natal · «acender» — cinco palavras para a espera do Natal."
kh = 62 + len(wrap(kb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(ix, ky3, CW, kh, fill=BOX)
yy3 = ky3 + 16
p.text(ix + 22, yy3 + 26, "PALAVRAS DO NATAL", 22, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, kb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", ky3 + kh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　PAGE 3 EXERCISES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed — find answers by number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Read page 3 and choose the right answer.")
e.ex("A2", "Multiple choice", "C", "Advent begins on 29 November",
     "O Advento começa... A. no dia 25 · B. na sexta, 27 · C. no domingo, 29 de novembro", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "The Advent wreath has four candles",
     "A coroa do Advento tem... A. duas velas · B. quatro velas · C. dez velas", size=20, gap=8)
e.ex("A2", "Multiple choice", "A", "The third candle is pink; it stands for joy",
     "A terceira vela é... A. rosa, a cor da alegria · B. roxa, a cor da espera · C. branca, a cor do Natal", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "Christmas is on Friday 25 December",
     "O Natal é... A. no domingo, 29 · B. na sexta, 25 de dezembro · C. no sábado, 20", size=20, gap=8)
e.ex("B1", "Multiple choice", "A", "The first Advent wreath was made in Germany in 1839",
     "A primeira coroa do Advento foi feita... A. em 1839, na Alemanha · B. em 2010, no Brasil · C. em 1572, em Lisboa", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Fill in with the words from the box.")
e.para("Advento · vela · coroa · espera · luz · acender", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Complete the sentence", "Advento", "Advento = Advent",
     "No domingo, 29, começa o ___.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Complete the sentence", "vela", "vela = candle",
     "A cada domingo, acende-se uma ___ a mais.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Complete the sentence", "coroa", "coroa = wreath",
     "A ___ do Advento é um círculo de ramos verdes.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Complete the sentence", "espera", "espera = waiting",
     "O Advento é o tempo da ___ do Natal.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Complete the sentence", "luz", "luz = light",
     "A ___ vai crescendo até o Natal.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "acender", "acender = to light",
     "No domingo, vamos ___ a primeira vela.", instr="Fill in", size=20, gap=8)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("Fill in with the past tense (pretérito perfeito).")
e.ex("B1", "Complete the sentence", "começou", "começar past tense ele form: começou",
     "O Advento ___ (começar) no domingo, 29 de novembro.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "foi", "ser past tense ela form: foi",
     "A primeira coroa ___ (ser) feita em 1839.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "chegaram", "chegar past tense elas form: chegaram",
     "As luzes de Natal ___ (chegar) às ruas.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "pintou", "pintar past tense ele form: pintou",
     "Honthorst ___ (pintar) a Adoração do Menino em 1619.", instr="Fill in", size=20, gap=8)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("Put the words in order to make sentences.")
e.ex("B1", "Sentence building", "O Advento começa no domingo.", "Subject + verb + time",
     "o advento / começa / no domingo → ___", instr="Sentence building", size=20, gap=8)
e.ex("A2", "Sentence building", "A coroa tem quatro velas.", "Subject + verb + object",
     "a coroa / tem / quatro velas → ___", instr="Sentence building", size=20, gap=8)
e.ex("B1", "Sentence building", "O Natal é na sexta, 25 de dezembro.", "Subject + verb + time",
     "o natal / é / na sexta, 25 de dezembro → ___", instr="Sentence building", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE　Sport", "A Lucerna", "NÍVEL B1　A derrota para o Japão　after losing to Japan")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("O Brasil perdeu para o Japão: 3 a 2 em Singapura", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B1")
f.para("A pergunta da semana passada tem resposta: como foi a Seleção em Singapura? No sábado, 14, o Brasil perdeu para o Japão por 3 a 2, no Estádio Nacional de Singapura. O Japão abriu 2 a 0 em menos de 20 minutos, com Kubo e Nakamura.")
f.para("Vini Jr. marcou duas vezes — dois chutes de fora da área — e empatou o jogo. Mas a derrota veio no fim: Sakamoto decidiu aos 46 do segundo tempo, depois de um lance reclamado pelo Brasil. O Japão venceu por 3 a 2.")
f.para("O fim do jogo teve confusão: o técnico Carlo Ancelotti e o atacante Raphinha foram expulsos por reclamação. Na terça, 17, às 7h, a Seleção fecha o ano contra Singapura, no mesmo estádio. É o último jogo do Brasil em 2026.")
f.para("E o Brasileirão volta depois da pausa: no sábado, 14, Mirassol e Atlético-MG empataram por 0 a 0, na abertura da rodada 35. No sábado, 21, às 16h30, Palmeiras × Flamengo: o jogo que pode decidir o título. E no mesmo dia, às 19h30, o Atlético-MG joga a final da Sul-Americana contra o Boca Juniors, em Barranquilla. A final da Copa do Brasil é no domingo, 6 de dezembro, no Mané Garrincha, em Brasília.")
f.gloss("a derrota defeat · o empate a draw · decidir to decide · a confusão confusion · reclamar to protest · o título title.")
f.end_report()

# col 3: data box + e você (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Japão 3 × 2 Brasil — sábado, 14, em Singapura; Vini Jr. marca duas vezes. Mirassol 0 × 0 Atlético-MG — a abertura da rodada 35. 13 — os dias da segunda, 23, até a final da Copa, no dia 6 de dezembro.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "E você? Depois do 3 a 2, o que a Seleção precisa melhorar? Escreva duas frases em português e mande para a redação."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("After the 3–2, what does the national team need to improve? Write two sentences and send them in.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E VOCÊ?　Tell us about yourself", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "After the 3–2, what does the national team need to improve? Write two sentences and send them in.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1140
p.text(MX, ty, "A SEMANA DO FUTEBOL　Football week", 26, "sans", True, OLIVE)
rows = [
    ("Sáb 14.11", "Seleção", "Japão 3 × 2 Brasil — Vini Jr. marca duas vezes; Sakamoto decide no fim"),
    ("Sáb 14.11", "Brasileirão", "Mirassol 0 × 0 Atlético-MG — a abertura da rodada 35"),
    ("Ter 17.11", "Seleção", "Singapura × Brasil, às 7h — o último jogo do ano"),
    ("Qua 18.11", "Brasileirão", "Cruzeiro × Palmeiras, às 20h30 — rodada 35; Flamengo × Athletico-PR, às 20h30"),
    ("Qui 19.11", "Brasileirão", "Vasco × Internacional, às 19h30; São Paulo × Fluminense, às 21h30"),
    ("Sáb 21.11", "Brasileirão", "Palmeiras × Flamengo, às 16h30 — o jogo do título"),
    ("Sáb 21.11", "Sul-Americana", "Atlético-MG × Boca, às 19h30 — a final, em Barranquilla"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Nota: esta edição fechou em 16 de novembro. Os jogos de 17 a 22 ainda não tinham acontecido — os resultados saem na próxima edição."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　PAGE 4 EXERCISES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed — find answers by number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Read page 4 and choose the right answer.")
e.ex("B1", "Multiple choice", "B", "Japan led 2–0 less than 20 minutes into the match",
     "O Japão abriu... A. 1 a 0 · B. 2 a 0 em menos de 20 minutos · C. 0 a 0", size=20, gap=8)
e.ex("B1", "Multiple choice", "B", "Vinícius scored twice to level the score",
     "Vini Jr. marcou... A. uma vez · B. duas vezes e empatou o jogo · C. três vezes", size=20, gap=8)
e.ex("B1", "Multiple choice", "B", "Sakamoto scored the winner in the 46th minute of the second half",
     "Sakamoto decidiu... A. no primeiro tempo · B. aos 46 do segundo tempo · C. nos pênaltis", size=20, gap=8)
e.ex("B1", "Multiple choice", "B", "Ancelotti and Raphinha were sent off for protesting",
     "No fim do jogo... A. nada aconteceu · B. Ancelotti e Raphinha foram expulsos por reclamação · C. o Brasil venceu", size=20, gap=8)
e.ex("B1", "Multiple choice", "A", "South American Cup final: Atlético-MG × Boca Juniors",
     "A final da Sul-Americana é entre... A. Atlético-MG e Boca Juniors · B. Palmeiras e Flamengo · C. Grêmio e Vasco", size=20, gap=8)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "Vocabulary matching",
            ["a derrota", "o empate", "a confusão", "reclamar"],
            ["o resultado de quem perde um jogo",
             "protestar contra uma decisão",
             "um jogo sem vencedor",
             "a briga no fim do jogo"],
            ["a", "c", "d", "b"],
            ["derrota=the result of losing the match a", "empate=a match nobody wins c", "confusão=the confusion at the end of the match d", "reclamar=to protest against a refereeing decision b"],
            instr="Match the pairs")
e.head("C　COMPARATIVOS", 25)
e.bridge("Fill in with the correct comparative form in brackets.")
e.ex("B1", "Complete the sentence", "mais", "3 > 2: mais",
     "Três gols são ___ do que dois gols. (mais / menos)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "mais", "2 > 0: mais",
     "Dois gols são ___ do que zero. (mais / menos)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "mais", "7:00 < 7:15: mais cedo",
     "7h é ___ cedo do que 7h15. (mais / menos)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "menos", "13 days < 30 days: menos",
     "Treze dias são ___ do que um mês. (mais / menos)", instr="Fill in", size=20, gap=8)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("Complete the sentences in the past tense (pretérito perfeito).")
e.ex("B1", "Complete the sentence", "perdeu", "perder past tense ele form: perdeu",
     "O Brasil ___ (perder) para o Japão por 3 a 2.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "marcou", "marcar past tense ele form: marcou",
     "Vini Jr. ___ (marcar) duas vezes.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "decidiu", "decidir past tense ele form: decidiu",
     "Sakamoto ___ (decidir) no fim do jogo.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "empataram", "empatar past tense eles form: empataram",
     "Mirassol e Atlético-MG ___ (empatar) por 0 a 0.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Complete the sentence", "foram", "ser past tense, plural: foram",
     "Ancelotti e Raphinha ___ (ser) expulsos.", instr="Fill in", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
