# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · CAPA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 10　TENTH EDITION", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "EVERY WEEK IN PORTUGUESE　PORTUGUESE TEXT, ENGLISH EXPLANATIONS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "28 DECEMBER 2026 TO 3 JANUARY 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "A Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "PORTUGUESE WEEKLY　VOL.10　THE RÉVEILLON　THE MEGA　THE COPINHA", 34, "serif", True, OLIVE, anchor="middle", spacing=0)
p.text(975, 372, "PORTUGUESE TEXT　ENGLISH EXPLANATIONS — THE EDITION FOR ENGLISH-SPEAKING READERS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "DE BRANCO NA AREIA, À MEIA-NOITE!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Quinta, 31: o Réveillon. Sexta, 1º: feriado. Sábado, 2: a Copinha.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "TRÊS DIAS DE FOLGA", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "SEXTA, SÁBADO E DOMINGO", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "A NOTÍCIA　Top story", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "De branco na areia: o Brasil vira o ano na praia", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Da redação da Lucerna　Nível de leitura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Na quinta, 31, o Brasil vira o ano de branco, na areia. Em Copacabana, no Rio, são 13 palcos e mais de 70 shows gratuitos pela cidade. No Palco Rio, desde as 18h: DJ JP, Djavan — pela primeira vez neste palco —, Simone Mendes e, depois da meia-noite, Xande de Pilares, Pedro Sampaio e a Unidos do Viradouro. À meia-noite, são 12 minutos de fogos, de 19 balsas no mar, com um show de drones. A prefeitura espera cerca de 2,5 milhões de pessoas na praia.")
f.para("E a roupa é branca: na virada, muita gente veste branco, pula sete ondas no mar e faz um desejo para o ano novo. Na mesa, lentilha e romã são os símbolos da sorte e da prosperidade. O metrô vende o Passaporte Réveillon 2027, por R$ 15,80, ida e volta: das 19h do dia 31 às 5h do dia 1º, é o único bilhete de entrada.")
f.para("E não é só o Rio: em Salvador, o Festival Virada vai de quarta, 30, a domingo, 3, com Ivete Sangalo na contagem do dia 31. Em Fortaleza, são duas noites na Praia de Iracema, com cerca de 2,7 milhões de pessoas. Em São Paulo, a Paulista tem 14 horas de shows desde as 13h do dia 31. A novidade são os fogos silenciosos: Fortaleza e São Paulo trocam o barulho por luz.")
f.para("E a semana também é de bolão: a Mega da Virada, no concurso 3100, tem prêmio estimado de mais de R$ 1 bilhão. A aposta simples custa R$ 6,00 e vai até as 22h da quinta, 31; as cotas de bolão pela internet, até as 9h do dia 1º. O sorteio é às 11h da sexta, 1º de janeiro, no horário de Brasília, no Espaço da Sorte, em São Paulo. [TO-FILL: números sorteados e ganhadores da Mega da Virada, 1º de janeiro]")
f.para("E janeiro começa com salário novo e bola rolando: na sexta, 1º, o salário mínimo sobe para R$ 1.743; no sábado, 2, começa a Copinha, com 128 times. Antes, na terça, 29, Lisboa para para o dérbi Benfica × Sporting. (Páginas 4 e 6)")
f.bridge("virada — the turn of the year, at midnight · réveillon — the party on the night of 31 December · contagem regressiva — ten, nine, eight... · fogos silenciosos — light, without noise · bolão — a group bet · desejo — what we wish for the new year.")
f.box("A SEMANA EM NÚMEROS", [
    ("31 — o Réveillon, na quinta", "serif", False, INK, 20, 1.35),
    ("12 minutos — os fogos de Copacabana", "serif", False, INK, 20, 1.35),
    ("2,5 milhões — a praia de Copacabana", "serif", False, INK, 20, 1.35),
    ("R$ 1 bilhão — a Mega da Virada", "serif", False, INK, 20, 1.35),
])
f.head("AGORA VOCÊ　Vamos praticar", 25)
f.ex("A2", "Sentence completion", "31", "The Réveillon is on Thursday, 31 December.",
     "O Réveillon é na quinta, ___ de dezembro.", size=19, gap=4)
f.ex("A2", "Sentence completion", "12", "The Copacabana fireworks last 12 minutes.",
     "Os fogos de Copacabana duram ___ minutos.", size=19, gap=4)
f.ex("A2", "Sentence completion", "19", "The fireworks come from 19 barges at sea.",
     "Os fogos saem de ___ balsas no mar.", size=19, gap=4)
f.ex("A2", "Sentence completion", "6", "A single Mega da Virada bet costs R$ 6.00.",
     "A aposta simples da Mega custa R$ ___ .", size=19, gap=4)
f.ex("B1", "Sentence completion", "11", "The draw is at 11h on Friday, 1 January 2027.",
     "O sorteio da Mega é às ___h da sexta, 1º de janeiro.", size=19, gap=4)
f.ex("B1", "Sentence completion", "1.743", "The minimum wage rises to R$ 1,743 on 1 January.",
     "O salário mínimo sobe para R$ ___ no dia 1º.", size=19, gap=4)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
semana = ["Seg 28 — a estrada cheia para a praia.",
          "Ter 29 — o dérbi Benfica × Sporting, em Lisboa.",
          "Qua 30 — Salvador e Fortaleza começam a festa.",
          "Qui 31 — a São Silvestre de manhã; o Réveillon à noite.",
          "Sex 1º — feriado; o sorteio da Mega às 11h.",
          "Sáb 2 — a Copinha começa, com 128 times.",
          "Dom 3 — a volta para casa; Salvador fecha a festa."]
LHS = 21.5 * 1.35
sh = 104 + sum(8 + len(wrap(t, "serif", False, 21.5, gw - 44)) * LHS + 6 for t in semana) + 16
p.rect(gx, gy, gw, sh, fill=BOX)
p.text(gx + 22, gy + 40, "A SEMANA, DIA A DIA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "28 de dezembro a 3 de janeiro", 19, "sans", False, GREY)
yy = gy + 104
for t in semana:
    yy = p.para(gx + 22, yy + 8, t, 21.5, "serif", False, INK, gw - 44, 1.35) + 6
print("P1 col3 semana ends", gy + sh)

sy = gy + sh + 26
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "NESTA EDIÇÃO", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "Folga e estrada", "A2"),
    ("Pág. 3", "As cidades da virada", "A2→B1"),
    ("Pág. 4", "Corrida, Copinha, dérbi", "B1"),
    ("Pág. 5", "Cinema e janeiro", "B1"),
    ("Pág. 6", "Salário e semana nova", "B2"),
    ("Pág. 7", "A virada e as datas", "A2→B2"),
    ("Pág. 8", "Exercícios e respostas", "todos"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = sy + 340 + 26
p.text(gx, my + 24, "A PALAVRA DA SEMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« a virada »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "the turn of the year, at midnight on the 31st: in white, on the sand, with a wish.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "a virada = the turn of the year; a véspera = the day before the party.", 19, "sans", False, GREY, gw, 1.35)
print("P1 col3 ends", wy + 60)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "copacabana-praia.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Copacabana beach, in Rio de Janeiro: on Thursday, 31, about 2.5 million people wait for the midnight fireworks.",
        "Foto: Wilfredor / Wikimedia Commons — CC0")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-tv")
f2.head("A SEMANA EM DOIS TEMPOS", 25)
f2.para("Terça, 29: Lisboa para para o dérbi Benfica × Sporting, às 20h45, no Estádio da Luz.", 21.5)
f2.para("Quinta, 31: de manhã, a São Silvestre em São Paulo; à noite, o Réveillon nas praias. E na sexta, 1º, o feriado.", 21.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 474, fill=BOX)
p.text(bx + 22, 1914, "EM POUCAS PALAVRAS", 24, "sans", True, OLIVE)
brefs = [
    ("O RÉVEILLON", "Na quinta, 31, o Brasil vira o ano de branco, na areia. (Página 3)"),
    ("OS FOGOS SILENCIOSOS", "Fortaleza e São Paulo trocam o barulho por luz na virada."),
    ("A MEGA DA VIRADA", "Mais de R$ 1 bilhão; apostas até as 22h do dia 31, sorteio às 11h do dia 1º."),
]
byy = 1938
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2350
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÂMPAGO", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Read the front page and choose the right answer. The answers are on page 8.", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Multiple choice", "A", "The Réveillon is on Thursday, 31 December.",
      "O Réveillon é... A. na quinta, 31 · B. na sexta, 25 · C. no domingo, 3", size=21)
qf.ex("A2", "Multiple choice", "A", "The Copacabana fireworks last 12 minutes.",
      "Os fogos de Copacabana duram... A. 12 minutos · B. 2 minutos · C. 60 minutos", size=21)
qf.ex("A2", "Multiple choice", "B", "The Copinha starts on Saturday, 2 January.",
      "A Copinha começa... A. na sexta, 1º · B. no sábado, 2 · C. na quinta, 31", size=21)
qf.ex("A2", "Multiple choice", "A", "The Mega draw is at 11h on Friday, 1 January 2027.",
      "O sorteio da Mega da Virada é... A. às 11h do dia 1º de janeiro · B. à meia-noite do dia 31 · C. no dia 25", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-capa.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA", "A Lucerna", "NÍVEL A2 · Três dias de folga e a estrada")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Três dias de folga — e o país inteiro na estrada", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2")
f.para("Na sexta, 1º de janeiro, é feriado nacional no Brasil: a Confraternização Universal, o dia da paz entre os povos. Com o sábado e o domingo, são três dias de folga — e, na segunda, 4, o país volta ao trabalho. Já a quinta, 31, não é feriado: para os servidores federais, a tarde é ponto facultativo, ou seja, o governo libera os seus funcionários, mas as lojas e os serviços podem abrir. [TO-FILL: hora de início do ponto facultativo federal de 31 de dezembro] Feriado é lei para todos; ponto facultativo é folga só para quem trabalha para o governo.")
f.para("E quem pode, viaja para a praia: nas buscas de hospedagem para o fim de ano, os cinco destinos mais procurados são todos de mar — Rio de Janeiro, Florianópolis, Ubatuba, Cabo Frio e João Pessoa. Nas buscas de voos, a lista é outra: Recife, Salvador, Rio, Fortaleza e Brasília. Atenção à palavra: são buscas, não reservas. Muita gente procura, compara o preço — e fica em casa mesmo, com a família e a televisão.")
f.para("E as agências de viagem contam outra história: nas vendas de pacotes para o Réveillon, o primeiro destino é o Rio, depois Maceió, Gramado, Fortaleza e Porto de Galinhas. Por que os dois rankings são diferentes? Porque um mede buscas na internet e o outro mede vendas de verdade. Ler um ranking é perguntar: quem contou, e o que exatamente foi contado?")
f.para("E quem trabalha na virada tem uma regra nova: desde quarta, 16 de dezembro, a semana de trabalho no Brasil tem no máximo 42 horas, com dois dias de descanso por semana e sem corte de salário. É o fim da escala 6x1 — seis dias de trabalho, um de folga. Neste Réveillon, o garçom, a camareira e o motorista fazem a festa dos outros com uma escala nova: dois descansos, não um só.")
f.para("E em Portugal a semana também muda de ritmo: na segunda, 4 de janeiro, as aulas voltam depois da pausa de Natal e do Ano Novo, e abre a janela de transferências do futebol. No Brasil, as escolas só voltam em fevereiro, no fim do verão. A mesma língua, dois calendários: aqui, a virada é de chinelo; lá, de casaco — e o ano novo começa com a escola na segunda-feira.")
f.para("E a volta tem dia marcado: no domingo, 3, as estradas enchem de quem passou a virada na praia. Com o calor forte do verão — segundo a OMM, o El Niño deve atingir o pico entre dezembro e janeiro —, a regra é simples: água, protetor solar, sombra no meio do dia e paciência no trânsito. Quem sai cedo volta bem; quem deixa para a noite encontra a estrada parada.")
f.para("E quem fica em casa também tem programa: os shows da virada são gratuitos nas grandes cidades, em São Paulo o ônibus é gratuito o dia inteiro do dia 1º, e o sorteio da Mega, às 11h da sexta, vira conversa de almoço. Três dias de folga, uma virada na praia ou no sofá — e um desejo novo para 2027.")
f.head("VAI VIAJAR NA VIRADA?", 25)
f.para("Saia cedo, leve água e protetor solar — e, na praia, não esqueça o chinelo. Na volta, o domingo, 3, é o dia da estrada cheia.", 23.5)
f.box("PARA NÃO ERRAR", [
    ("«Feriado é lei; ponto facultativo é só para o governo.» Na quinta, 31, a loja pode abrir — o servidor federal é que sai mais cedo.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("feriado — a day off by law · ponto facultativo — the time off the government gives its own staff · destino — the place you travel to · busca — a search online, not yet a booking · escala — the pattern of work days and rest days.")
f.end_report()

ix = COLX[3]
facts = ["Os cinco destinos de hospedagem mais buscados são todos de praia.",
         "Nas buscas de voos, Recife vem em primeiro lugar.",
         "A semana de trabalho nova tem 42 horas e dois descansos."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 38
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "VOCÊ SABIA?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "And you? Is your turn of the year on the beach, in the street or on the sofa? Write two sentences in Portuguese and send them to the newsroom: the best will appear on page 7, «Readers' letters»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "ipanema.jpg", ix, iy3, CW, 460)
caption(p, ix, iy3 + 460, CW,
        "Ipanema and Leblon, in Rio de Janeiro: at the end of the year, the whole of Brazil looks for a beach like this.",
        "Foto: Wilfredor / Wikimedia Commons — CC0")
print("P2 col3 ends", iy3 + 460 + 110)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "A SEMANA DA VIRADA, DIA A DIA", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Do dérbi ao domingo da volta", 20, "sans", False, GREY, anchor="end")
times = [
    ("SEG 28", "a estrada cheia para a praia"),
    ("QUI 31", "o Réveillon; ponto facultativo federal à tarde"),
    ("SEX 1º", "feriado nacional; o sorteio da Mega às 11h"),
    ("DOM 3", "a volta para casa; Salvador fecha a festa"),
]
for i, (t, lab) in enumerate(times):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 116, t, 32, "serif", True, OLIVE)
    p.para(bx + 170, dy + 92, lab, 21.5, "serif", False, INK, CW - 192, 1.36)
p.para(MX, dy + 234, "Atenção: a quinta, 31, não é feriado nacional — a tarde é ponto facultativo só para os servidores federais. Quem trabalha no comércio, em geral, trabalha até mais tarde.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "The answers are on page 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　COMPREENSÃO", 22)
e.bridge("Read the text on page 2 and choose the right answer.")
e.ex("A2", "Multiple choice", "A", "1 January is a national holiday in Brazil.",
     "O dia 1º de janeiro, no Brasil, é... A. feriado nacional · B. ponto facultativo · C. dia de aula", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "Thursday, 31, is not a holiday: the afternoon is a federal ponto facultativo.",
     "A quinta, 31, para os servidores federais, é... A. feriado nacional · B. ponto facultativo à tarde · C. férias", size=20, gap=8)
e.ex("A2", "Multiple choice", "A", "Rio leads the searches for New Year accommodation.",
     "O destino de hospedagem mais buscado é... A. o Rio de Janeiro · B. Gramado · C. Brasília", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "In agency sales, Maceió comes after Rio.",
     "Nas vendas de pacotes, depois do Rio vem... A. Ubatuba · B. Maceió · C. João Pessoa", size=20, gap=8)
e.ex("A2", "Multiple choice", "A", "The new week has 42 hours and two rest days.",
     "A semana de trabalho nova tem... A. 42 horas · B. 44 horas · C. 40 horas", size=20, gap=8)
e.head("B　O PRESENTE", 22)
e.bridge("Complete with the verb in the present tense.")
e.ex("A2", "Sentence completion", "cai", "cair in the present (ele): cai",
     "O feriado ___ (cair) na sexta, 1º de janeiro.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "custa", "custar in the present (ele): custa",
     "O Passaporte Réveillon ___ (custar) R$ 15,80.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "viajamos", "viajar in the present (nós): viajamos",
     "Nós ___ (viajar) para a praia na virada.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "volta", "voltar in the present (ele): volta",
     "O país ___ (voltar) ao trabalho na segunda, 4.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "voltam", "voltar in the present (elas): voltam",
     "Em Portugal, as aulas ___ (voltar) no dia 4 de janeiro.", instr="Fill in", size=20, gap=8)
e.head("C　COMPLETE COM OS NÚMEROS", 22)
e.bridge("Use the numbers from pages 1 and 2.")
e.ex("A2", "Sentence completion", "42", "The new working week has 42 hours.",
     "A semana de trabalho nova tem ___ horas.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "3", "Three days off: Friday, Saturday and Sunday.",
     "O feriado prolongado tem ___ dias de folga.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "15,80", "The Passaporte Réveillon costs R$ 15.80.",
     "O Passaporte Réveillon custa R$ ___.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "128", "The Copinha has 128 youth teams.",
     "A Copinha começa com ___ times de jovens.", instr="Fill in", size=20, gap=8)
e.head("D　AS PALAVRAS", 22)
e.match_set("A2", "Vocabulary matching",
            ["o feriado", "o ponto facultativo", "o destino", "a escala"],
            ["o dia de folga por lei",
             "a folga dos servidores federais",
             "o lugar da viagem",
             "os dias de trabalho e de descanso"],
            ["a", "b", "c", "d"],
            ["feriado = a day off by law (a)", "ponto facultativo = the time off for federal staff (b)", "destino = the place you travel to (c)", "escala = the pattern of work and rest days (d)"],
            instr="Match word to definition")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
