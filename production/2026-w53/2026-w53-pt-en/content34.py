# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA", "A Lucerna", "A2 → B1 · Salvador, Fortaleza, São Paulo e Lisboa")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("Cinco noites em Salvador — e Lisboa olha para o rio", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2 → B1")
f.para("Em Salvador, a virada dura cinco noites: o Festival Virada Salvador vai de quarta, 30 de dezembro, a domingo, 3 de janeiro, na Arena O Canto da Cidade — tudo gratuito. Na quinta, 31, Ivete Sangalo faz a contagem regressiva, com Parangolé, Bell Marques e Dennis. Na sexta, 1º, Olodum e Timbalada; no sábado, 2, Ludmilla e Léo Santana; no domingo, 3, Daniela Mercury e o BaianaSystem fecham a festa. [TO-FILL: atração substituta de Jorge & Mateus, que cancelaram, em Salvador]")
f.para("Em Fortaleza, a festa é na areia da Praia de Iracema: duas noites, quarta, 30, e quinta, 31, com Ivete Sangalo, Alceu Valença e Biquini na primeira, e Alok, Luísa Sonza, Martinho da Vila com Mart\u2019nália e Diogo Nogueira na segunda. A prefeitura espera cerca de 2,7 milhões de pessoas — e os fogos da meia-noite são silenciosos, com pelo menos 11 minutos de luz e pouco barulho. Em São Paulo, a Avenida Paulista fecha para os carros e abre para a música: 14 horas de shows desde as 13h do dia 31, com Jão, Alcione e um especial de pagode dos anos 90 na contagem regressiva, e 16 minutos de fogos silenciosos.")
f.para("E em Lisboa o inverno é de verdade: no Terreiro do Paço, junto ao Tejo, a festa «VIVA 2027!» começa às 21h30 da quinta, 31. Antes da meia-noite, 300 drones fazem a contagem regressiva; à meia-noite, 10 minutos de fogos sobre o rio, e depois Mizzy Miles — tudo gratuito, de casaco. O Wonderland Lisboa fica aberto até domingo, 3. Mas o metrô de Lisboa anunciou greve de 24 horas no dia 31. [TO-FILL: serviços mínimos do metrô de Lisboa e plano de transporte da virada]")
f.para("E o Rio responde com a praia cheia: 13 palcos, Djavan pela primeira vez no Palco Rio de Copacabana e 12 minutos de fogos de 19 balsas. Salvador canta por cinco noites, Fortaleza e São Paulo apagam o barulho dos fogos, Lisboa olha para o rio de casaco. Cinco cidades, uma língua, cinco viradas — e uma palavra nova para o dicionário do ano: fogos silenciosos.")
f.gloss("palco — the place where the singer sings · contagem regressiva — ten, nine, eight... to midnight · fogos silenciosos — fireworks of light, without noise · gratuito — free, no ticket to pay for · greve — a strike, when workers stop work.")
f.end_report()

zx = COLX[2]
image(p, "terreiro.jpg", zx + 41, 200, 340, 640)
caption(p, zx, 200 + 640, CW,
        "The Terreiro do Paço, in Lisbon, in 1662: on Thursday, 31, the same square by the river hosts the «VIVA 2027!» party.",
        "Pintura: Dirk Stoop / Wikimedia Commons — Domínio público")

ix = COLX[3]
semana = ["Qua 30 — Salvador e Fortaleza começam a festa.",
          "Qui 31 — Ivete faz a contagem em Salvador; Lisboa, às 21h30.",
          "Sex 1º — Olodum e Timbalada em Salvador.",
          "Sáb 2 — Ludmilla e Léo Santana em Salvador.",
          "Dom 3 — Daniela Mercury fecha Salvador; o Wonderland fecha.",
          "Seg 4 — o país volta ao trabalho e às aulas em Portugal."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in semana) + 110
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "A VIRADA, DIA A DIA", 24, "sans", True, OLIVE)
yy3 += 52
for t in semana:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "And you? Which is your turn of the year — five nights in Salvador, the sand of Fortaleza or the river in Lisbon? Write two sentences in Portuguese."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
ky3 = ey3 + eh + 26
kb = "o palco · a contagem regressiva · os fogos silenciosos · a greve — quatro palavras da virada."
kh = 62 + len(wrap(kb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(ix, ky3, CW, kh, fill=BOX)
yy3 = ky3 + 16
p.text(ix + 22, yy3 + 26, "PALAVRAS DA VIRADA", 22, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, kb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", ky3 + kh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "The answers are on page 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Read the text on page 3 and choose the right answer.")
e.ex("A2", "Multiple choice", "A", "The Festival Virada Salvador lasts five nights, from 30 December to 3 January.",
     "O Festival Virada Salvador dura... A. cinco noites · B. uma noite · C. 88 dias", size=22, gap=16)
e.ex("A2", "Multiple choice", "B", "Ivete Sangalo does the countdown in Salvador.",
     "Quem faz a contagem regressiva em Salvador? A. Daniela Mercury · B. Ivete Sangalo · C. Ludmilla", size=22, gap=16)
e.ex("A2", "Multiple choice", "A", "The fireworks in Fortaleza and São Paulo are silent.",
     "Os fogos de Fortaleza e de São Paulo são... A. silenciosos · B. de manhã · C. pagos", size=22, gap=16)
e.ex("A2", "Multiple choice", "A", "In Lisbon, 300 drones do the countdown.",
     "Em Lisboa, a contagem regressiva é feita por... A. 300 drones · B. 19 balsas · C. 13 palcos", size=22, gap=16)
e.ex("B1", "Multiple choice", "B", "The Lisbon metro announced a 24-hour strike on the 31st.",
     "No dia 31, em Lisboa, o metrô... A. é gratuito · B. anunciou greve · C. fecha às 21h30", size=22, gap=16)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Use the words in the box.")
e.para("palco · contagem regressiva · fogos silenciosos · gratuito · greve · rio", 17, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Sentence completion", "palco", "palco = the place where the singer sings",
     "Djavan canta pela primeira vez no ___ Rio, em Copacabana.", instr="Fill in", size=22, gap=16)
e.ex("A2", "Sentence completion", "contagem regressiva", "contagem regressiva = ten, nine, eight... to midnight",
     "Ivete Sangalo faz a ___ em Salvador.", instr="Fill in", size=22, gap=16)
e.ex("A2", "Sentence completion", "silenciosos", "fogos silenciosos = fireworks of light, without noise",
     "Os fogos de São Paulo são ___.", instr="Fill in", size=22, gap=16)
e.ex("A2", "Sentence completion", "gratuito", "gratuito = free, no ticket to pay for",
     "O Festival Virada Salvador é ___.", instr="Fill in", size=22, gap=16)
e.ex("A2", "Sentence completion", "greve", "greve = a strike, when workers stop work",
     "O metrô de Lisboa anunciou ___ no dia 31.", instr="Fill in", size=22, gap=16)
e.ex("B1", "Sentence completion", "rio", "rio = the water that flows to the sea",
     "Os fogos de Lisboa são sobre o ___ Tejo.", instr="Fill in", size=22, gap=16)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("Complete with the verb in the past tense (pretérito perfeito).")
e.ex("B1", "Sentence completion", "cancelaram", "cancelar in the past (eles): cancelaram",
     "Jorge & Mateus ___ (cancelar) o show em Salvador.", instr="Fill in", size=22, gap=16)
e.ex("B1", "Sentence completion", "anunciou", "anunciar in the past (ele): anunciou",
     "O metrô de Lisboa ___ (anunciar) greve no dia 31.", instr="Fill in", size=22, gap=16)
e.ex("B1", "Sentence completion", "foi", "ser in the past (ela): foi",
     "A festa de Lisboa ___ (ser) gratuita no ano passado.", instr="Fill in", size=22, gap=16)
e.ex("B1", "Sentence completion", "fechou", "fechar in the past (ela): fechou",
     "A Avenida Paulista ___ (fechar) para os carros na virada passada.", instr="Fill in", size=22, gap=16)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("Put the words in the right order.")
e.ex("B1", "Sentence building", "O festival dura cinco noites.", "subject + verb + time",
     "o festival / dura / cinco noites → ___", instr="Build the sentence", size=22, gap=16)
e.ex("A2", "Sentence building", "A festa é gratuita.", "subject + verb + adjective",
     "a festa / é / gratuita → ___", instr="Build the sentence", size=22, gap=16)
e.ex("B1", "Sentence building", "Ivete faz a contagem regressiva.", "subject + verb + object",
     "ivete / faz / a contagem regressiva → ___", instr="Build the sentence", size=22, gap=16)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE", "A Lucerna", "NÍVEL B1 · A corrida, a Copinha e o dérbi")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1105, tag="P4-main")
f.title("De manhã, a corrida; à noite, a festa", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("Na quinta, 31 de dezembro, São Paulo acorda correndo: a 101ª Corrida Internacional de São Silvestre tem 15 quilômetros, partida e chegada na Avenida Paulista e 55 mil vagas. As largadas vão das 7h25 (cadeira de rodas) às 8h08 (público geral, em ondas), passando pela elite feminina, às 7h40, e a masculina, às 8h05. O percurso termina com a subida da Brigadeiro Luís Antônio, de cerca de 2 quilômetros. A retirada do kit vai de 26 a 30 de dezembro, no Pavilhão da Bienal. [TO-FILL: campeões e tempos da São Silvestre, 31 de dezembro]")
f.para("E no sábado, 2 de janeiro, o futebol volta com os jovens: a 57ª Copa São Paulo de Futebol Júnior, a Copinha, reúne 128 times sub-20, em 32 grupos e 28 cidades do estado de São Paulo, até a final de segunda, 25, aniversário da cidade. A abertura é no sábado, às 12h45: América-SP × Athletic-MG. No domingo, 3, o Corinthians — maior campeão, com 11 títulos — joga às 11h, e o Santos, às 19h; Vasco e Botafogo também estreiam. O Cruzeiro, atual campeão, estreia na terça, 5. Flamengo e Athletico-PR não participam. [TO-FILL: placares da Copinha, 2 e 3 de janeiro]")
f.para("Em Portugal, a bola não para nem entre as festas: na terça, 29 de dezembro, às 20h45 de Lisboa, o dérbi Benfica × Sporting, no Estádio da Luz, abre a 16ª jornada da Liga — um jogo entre o Natal e o Ano Novo, com os bilhetes à venda desde 18 de dezembro. Na segunda, 4 de janeiro, as aulas voltam em Portugal e abre a janela de transferências, que vai até 2 de março. [TO-FILL: resultado do dérbi Benfica × Sporting, 29 de dezembro]")
f.para("E ficam dois resultados da edição passada por registrar: a final da Copa Intercontinental, de quarta, 16 de dezembro, entre Paris Saint-Germain e Mamelodi Sundowns, e os jogos da Liga Portugal de 21, 22 e 27 de dezembro. [TO-FILL: resultado da final da Copa Intercontinental, 16 de dezembro] [TO-FILL: resultados da Liga Portugal, 21, 22 e 27 de dezembro] No Brasil, o futebol profissional está de férias: a conversa é o mercado da bola, mas a janela só abre na segunda, 4.")
f.gloss("kit — the race number and shirt · placar — the result of the game · dérbi — a match between rivals from the same city · janela — the period when clubs can sign players · estreia — a team's first game in the tournament.")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "15 quilômetros — a São Silvestre. 55 mil — as vagas da corrida. 128 — os times da Copinha. 11 — os títulos do Corinthians na Copinha. 29 de dezembro — o dérbi de Lisboa.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "And you? At the turn of the year, do you run in the morning like the São Silvestre — or only watch the party at night? Write two sentences in Portuguese."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1145
p.text(MX, ty, "A SEMANA DO ESPORTE, DIA A DIA", 26, "sans", True, OLIVE)
rows = [
    ("Ter 29.12", "Dérbi de Lisboa", "Benfica × Sporting, 20h45, no Estádio da Luz"),
    ("Qua 30.12", "São Silvestre", "Último dia da retirada do kit, até as 18h"),
    ("Qui 31.12", "São Silvestre", "A corrida de 15 km, de manhã, na Paulista"),
    ("Qui 31.12", "Réveillon", "À noite, a festa na mesma Avenida Paulista"),
    ("Sáb 02.01", "Copinha", "Abertura: América-SP × Athletic-MG, 12h45"),
    ("Dom 03.01", "Copinha", "Corinthians às 11h; Santos às 19h"),
    ("Seg 04.01", "Portugal", "As aulas voltam; abre a janela de transferências"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Nota: esta edição fechou em 21 de dezembro. Os resultados do dérbi, da São Silvestre e da Copinha ainda não tinham acontecido — entram no fechamento. [TO-FILL: resultados de 29 e 31 de dezembro e de 2 e 3 de janeiro]"
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1640
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "The answers are on page 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Read the text on page 4 and choose the right answer.")
e.ex("B1", "Multiple choice", "A", "The São Silvestre is on Thursday, 31 December, in the morning.",
     "A São Silvestre é... A. na quinta, 31, de manhã · B. no dia 25 · C. em janeiro", size=23, gap=20)
e.ex("B1", "Multiple choice", "B", "The transfer window opens on 4 January, until 2 March.",
     "A janela de transferências abre... A. no dia 29 · B. em 4 de janeiro · C. no dia 31", size=23, gap=20)
e.ex("B1", "Multiple choice", "A", "The Copinha has 128 under-20 teams.",
     "A Copinha reúne... A. 128 times sub-20 · B. 32 times · C. 28 times", size=23, gap=20)
e.ex("B1", "Multiple choice", "A", "The São Silvestre has 15 kilometres and 55 thousand places.",
     "A Corrida de São Silvestre tem... A. 15 quilômetros · B. 42 quilômetros · C. 5 quilômetros", size=23, gap=20)
e.ex("B1", "Multiple choice", "B", "The Benfica × Sporting derby is on Tuesday, 29 December, at 20h45.",
     "O dérbi de Lisboa, Benfica × Sporting, é... A. no dia 25 · B. na terça, 29 · C. no dia 4 de janeiro", size=23, gap=20)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "Vocabulary matching",
            ["o kit", "o placar", "o dérbi", "a janela"],
            ["o número e a camiseta da corrida",
             "o resultado do jogo",
             "o jogo entre rivais da mesma cidade",
             "o período das contratações"],
            ["a", "b", "c", "d"],
            ["kit = the race number and shirt (a)", "placar = the result of the game (b)", "dérbi = a match between rivals from the same city (c)", "janela = the signing period (d)"],
            instr="Match word to definition")
e.head("C　COMPARATIVOS", 25)
e.bridge("Complete with the right form of the comparative.")
e.ex("B1", "Sentence completion", "mais", "128 is more than 32: mais",
     "128 times são ___ do que 32 times. (mais / menos)", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "menos", "15 is less than 42: menos",
     "15 quilômetros são ___ do que 42 quilômetros. (mais / menos)", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "mais", "55 thousand is more than 15 thousand: mais",
     "55 mil vagas são ___ do que 15 mil. (mais / menos)", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "menos", "5 is less than 7: menos",
     "5 noites de festa são ___ do que 7 noites. (mais / menos)", instr="Fill in", size=23, gap=20)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("Complete with the verb in the past tense (pretérito perfeito).")
e.ex("B1", "Sentence completion", "começou", "começar in the past (ela): começou",
     "A retirada do kit ___ (começar) no sábado, 26.", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "cancelaram", "cancelar in the past (eles): cancelaram",
     "Jorge & Mateus ___ (cancelar) o show em Salvador.", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "anunciou", "anunciar in the past (ele): anunciou",
     "O metrô de Lisboa ___ (anunciar) greve no dia 31.", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "fechou", "fechar in the past (ela): fechou",
     "A Paulista ___ (fechar) para os carros na virada passada.", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "voltaram", "voltar in the past (elas): voltaram",
     "Os corredores ___ (voltar) para casa depois da corrida.", instr="Fill in", size=23, gap=20)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
