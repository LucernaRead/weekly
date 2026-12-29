# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA", "A Lucerna", "A2 → B1 · O Dia de Reis, o bolo-rei e as janeiras")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("Quarta, 6: o bolo-rei, a fava e a Folia de Reis", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2 → B1")
f.para("Na quarta, 6 de janeiro, é o Dia de Reis, a festa que fecha o ciclo do Natal: doze dias depois do dia 25, a tradição lembra a visita dos Reis Magos — Melchior, Gaspar e Baltasar — ao Menino Jesus, com ouro, incenso e mirra. Em Portugal, o dia é de trabalho, não é feriado; no Brasil, também não é feriado nacional desde 1967. Mas a mesa guarda a festa: em Portugal, o bolo-rei não pode faltar.")
f.para("O bolo-rei é um bolo em forma de coroa, com frutas cristalizadas e frutos secos, comido entre o Natal e o Dia de Reis. Dentro, esconde-se uma fava — e, antigamente, um brinde. Quem encontra a fava na sua fatia tem uma obrigação simpática: trazer o bolo-rei no ano seguinte. A côdea dourada lembra o ouro, as frutas lembram a mirra e o aroma lembra o incenso: os três presentes dos Magos, num bolo só.")
f.para("E há música de porta em porta: em Portugal, grupos cantam as janeiras — ou «cantar os Reis» — na noite de 5 para 6 de janeiro, com versos sobre o nascimento de Jesus e votos de bom ano; as famílias oferecem doces, nozes e castanhas. Em Ovar, o Cantar os Reis sai nos dias 3, 5 e 6 de janeiro. [TO-FILL: horários do Cantar os Reis de Ovar, 3, 5 e 6 de janeiro] E em Aveiro, as Festas de São Gonçalinho vão de quinta, 7, a segunda, 11.")
f.para("No Brasil, a mesma tradição ganhou outro nome e outra cor: a Folia de Reis. De 24 de dezembro a 6 de janeiro, as Companhias de Reis — com bandeira, viola, versos e personagens como o mestre e os palhaços — visitam as casas e encenam a viagem dos Magos. É forte em Minas Gerais, São Paulo, Goiás, Rio de Janeiro, Espírito Santo e Bahia; em Minas, é patrimônio imaterial do estado desde 2017. E na quarta, 6, desmontam-se a árvore e o presépio: o Natal acaba, o ano recomeça.")
f.para("E a festa tem cheiro e som: o bolo-rei na montra, as janeiras à porta, a viola da Folia. Na quinta, 7, Aveiro abre as Festas de São Gonçalinho, até segunda, 11.")
f.gloss("fava — the dried bean hidden in the bolo-rei · brinde — the small gift inside the cake · janeiras — the door-to-door January songs · folia — the popular festival with music and dance · presépio — the scene of the birth of Jesus.")
f.end_report()

zx = COLX[2]
image(p, "folia.jpg", zx + 41, 200, 340, 640)
caption(p, zx, 200 + 640, CW,
        "A Folia de Reis band in Brazil: from 24 December to 6 January, the groups visit homes with music and verses.",
        "Foto: Gustavo Azevedo / Wikimedia Commons — Domínio público")

ix = COLX[3]
semana = ["Seg 4 — as aulas voltam; a rotina recomeça.",
          "Ter 5 — a noite de Reis: cantam-se as janeiras.",
          "Qua 6 — o Dia de Reis: bolo-rei e Folia.",
          "Qui 7 — começam as Festas de São Gonçalinho, em Aveiro.",
          "Sex 8 — as Casas de Vidro do BBB 27 abrem.",
          "Dom 10 — o último dia da semana do recomeço."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in semana) + 110
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "A CULTURA, DIA A DIA", 24, "sans", True, OLIVE)
yy3 += 52
for t in semana:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "And you? At home, who finds the bean in the bolo-rei — and who takes down the tree? Write two sentences in Portuguese."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
ky3 = ey3 + eh + 26
kb = "a fava · o brinde · as janeiras · a folia — quatro palavras dos Reis."
kh = 62 + len(wrap(kb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(ix, ky3, CW, kh, fill=BOX)
yy3 = ky3 + 16
p.text(ix + 22, yy3 + 26, "PALAVRAS DOS REIS", 22, "sans", True, OLIVE)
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
e.ex("A2", "Multiple choice", "A", "Epiphany is on Wednesday 6 January.",
     "O Dia de Reis é... A. na quarta, 6 de janeiro · B. no dia 25 · C. no dia 1º", size=22, gap=16)
e.ex("A2", "Multiple choice", "B", "Who finds the bean brings next year's bolo-rei.",
     "Quem encontra a fava... A. ganha um prêmio · B. traz o bolo no ano seguinte · C. canta as janeiras", size=22, gap=16)
e.ex("A2", "Multiple choice", "A", "The janeiras are sung from door to door, on the night of the 5th to the 6th.",
     "As janeiras são... A. cantos de porta em porta · B. um bolo · C. um jogo de futebol", size=22, gap=16)
e.ex("A2", "Multiple choice", "A", "The Folia de Reis runs from 24 December to 6 January.",
     "A Folia de Reis, no Brasil, vai... A. de 24 de dezembro a 6 de janeiro · B. só no dia 25 · C. em fevereiro", size=22, gap=16)
e.ex("B1", "Multiple choice", "B", "Epiphany is not a public holiday in Portugal or in Brazil.",
     "O Dia de Reis, em Portugal e no Brasil... A. é feriado nacional · B. não é feriado · C. é dia de eleições", size=22, gap=16)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Use the words in the box.")
e.para("fava · brinde · janeiras · folia · presépio · coroa", 17, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Sentence completion", "fava", "fava = the dried bean hidden in the bolo-rei",
     "Dentro do bolo-rei esconde-se uma ___.", instr="Fill in", size=22, gap=16)
e.ex("A2", "Sentence completion", "janeiras", "janeiras = the door-to-door January songs",
     "Na noite de 5 para 6, cantam-se as ___.", instr="Fill in", size=22, gap=16)
e.ex("A2", "Sentence completion", "folia", "folia = the popular festival with music and dance",
     "No Brasil, a festa chama-se ___ de Reis.", instr="Fill in", size=22, gap=16)
e.ex("A2", "Sentence completion", "presépio", "presépio = the scene of the birth of Jesus",
     "Na quarta, 6, desmonta-se a árvore e o ___.", instr="Fill in", size=22, gap=16)
e.ex("A2", "Sentence completion", "coroa", "coroa = the king's symbol, on his head",
     "O bolo-rei tem a forma de uma ___.", instr="Fill in", size=22, gap=16)
e.ex("B1", "Sentence completion", "brinde", "brinde = the small gift inside the cake",
     "Antigamente, o bolo escondia também um ___.", instr="Fill in", size=22, gap=16)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("Complete with the verb in the past tense (pretérito perfeito).")
e.ex("B1", "Sentence completion", "visitou", "visitar in the past (ele): visitou",
     "O grupo ___ (visitar) as casas da aldeia.", instr="Fill in", size=22, gap=16)
e.ex("B1", "Sentence completion", "cantaram", "cantar in the past (eles): cantaram",
     "Os vizinhos ___ (cantar) as janeiras à porta.", instr="Fill in", size=22, gap=16)
e.ex("B1", "Sentence completion", "foi", "ser in the past (ela): foi",
     "A festa ___ (ser) na quarta, 6 de janeiro.", instr="Fill in", size=22, gap=16)
e.ex("B1", "Sentence completion", "trouxe", "trazer in the past (ele): trouxe",
     "Quem achou a fava ___ (trazer) o bolo este ano.", instr="Fill in", size=22, gap=16)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("Put the words in the right order.")
e.ex("B1", "Sentence building", "O bolo-rei tem uma fava.", "subject + verb + object",
     "o bolo-rei / tem / uma fava → ___", instr="Build the sentence", size=22, gap=16)
e.ex("A2", "Sentence building", "A festa é na quarta.", "subject + verb + time",
     "a festa / é / na quarta → ___", instr="Build the sentence", size=22, gap=16)
e.ex("B1", "Sentence building", "Os grupos cantam as janeiras.", "subject + verb + object",
     "os grupos / cantam / as janeiras → ___", instr="Build the sentence", size=22, gap=16)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE", "A Lucerna", "NÍVEL B1 · A Taça da Liga, a Copinha e o mercado")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1105, tag="P4-main")
f.title("Leiria decide a Taça — e o mercado abre", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("Em Portugal, a semana é de Leiria: a fase final da Taça da Liga junta quatro equipas no Estádio Dr. Magalhães Pessoa, pelo sétimo ano seguido. Na terça, 5 de janeiro, às 20h15, o FC Porto enfrenta o Benfica; na quarta, 6, à mesma hora, o Sporting joga com o Famalicão, estreante nesta fase — eliminou o Braga nos penáltis, depois de um 2-2. A final é no sábado, 9, às 20h15. Sem prolongamento: empate aos 90 minutos decide-se nos penáltis. [TO-FILL: resultados das meias-finais da Taça da Liga, 5 e 6 de janeiro]")
f.para("E na segunda, 4, abre a janela de transferências: até 1º de fevereiro, às 23h59, pelo prazo nacional, os clubes portugueses podem inscrever jogadores novos. Portugal abre mais tarde do que a Inglaterra, a Alemanha e a França, que começam no dia 1º. A conversa da semana é o rumor: quem sai, quem entra, quem fica. Mas atenção — rumor não é contratação. Só o anúncio oficial do clube confirma a mudança. [TO-FILL: primeiras contratações oficiais da janela, a partir de 4 de janeiro]")
f.para("No Brasil, a Copinha entra na reta final da fase de grupos: são 128 times sub-20, 32 grupos e 28 cidades, com 192 jogos só na primeira fase, até segunda, 11 de janeiro. Na segunda, 4, o São Paulo joga às 19h; na terça, 5, o Palmeiras, às 21h, e o Cruzeiro, às 15h; na quarta, 6, Corinthians, Santos e Vasco voltam a campo. Os dois primeiros de cada grupo avançam para o mata-mata, em jogo único, até a final de segunda, 25, aniversário da cidade de São Paulo. [TO-FILL: classificados da fase de grupos da Copinha, até 11 de janeiro]")
f.para("E ficam os resultados da semana da virada por registrar, porque esta edição fechou antes: o dérbi Benfica × Sporting, de terça, 29 de dezembro; os campeões da São Silvestre, de quinta, 31; os placares da Copinha de sábado, 2, e domingo, 3; e ainda a final da Copa Intercontinental, de 16 de dezembro, e os jogos da Liga Portugal de 21, 22 e 27 de dezembro. [TO-FILL: resultados de 29 e 31 de dezembro e de 2 e 3 de janeiro] [TO-FILL: final da Copa Intercontinental e Liga Portugal de dezembro]")
f.gloss("meia-final — the match for a place in the final · penáltis — the shoot-out after a draw · rumor — unconfirmed news · mata-mata — knockout stage: loser out · classificado — through to the next round.")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "4 — as equipas da fase final em Leiria. 20h15 — a hora dos três jogos. 128 — os times da Copinha. 192 — os jogos da fase de grupos. 1º de fevereiro — o prazo nacional do fecho da janela em Portugal.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "And you? In Saturday's final, who are you supporting — or do you prefer the young players' Copinha in the morning? Write two sentences in Portuguese."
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
    ("Seg 04.01", "Mercado", "Abre a janela de transferências em Portugal"),
    ("Seg 04.01", "Copinha", "São Paulo × Quixadá-CE, às 19h"),
    ("Ter 05.01", "Taça da Liga", "FC Porto × Benfica, 20h15, em Leiria"),
    ("Qua 06.01", "Taça da Liga", "Sporting × Famalicão, 20h15, em Leiria"),
    ("Qui 07.01", "Taça da Liga", "Abre a venda de bilhetes para a final"),
    ("Sáb 09.01", "Taça da Liga", "A final, às 20h15, em Leiria"),
    ("Dom 10.01", "Liga Portugal", "Braga × FC Porto, na 17.ª jornada (data pode mudar se o Porto for à final)"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Nota: esta edição fechou em 28 de dezembro. Os resultados do dérbi, da São Silvestre, da Mega e dos primeiros jogos da Copinha ainda não tinham acontecido — entram no fechamento. [TO-FILL: resultados de 29 e 31 de dezembro, 1º, 2 e 3 de janeiro]"
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1640
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "The answers are on page 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Read the text on page 4 and choose the right answer.")
e.ex("B1", "Multiple choice", "A", "FC Porto and Benfica play on Tuesday the 5th, at 20:15, in Leiria.",
     "FC Porto × Benfica, na Taça da Liga, é... A. na terça, 5 · B. no sábado, 9 · C. na segunda, 4", size=23, gap=20)
e.ex("B1", "Multiple choice", "B", "The transfer window opens on Monday 4 January.",
     "A janela de transferências abre... A. no dia 1º · B. na segunda, 4 · C. no dia 11", size=23, gap=20)
e.ex("B1", "Multiple choice", "A", "The Copinha has 128 under-20 teams and 192 group matches.",
     "A fase de grupos da Copinha tem... A. 192 jogos · B. 32 jogos · C. 255 jogos", size=23, gap=20)
e.ex("B1", "Multiple choice", "A", "Famalicão are newcomers to the League Cup final stage.",
     "O Famalicão, na Taça da Liga, é... A. estreante na fase final · B. o campeão · C. o organizador", size=23, gap=20)
e.ex("B1", "Multiple choice", "B", "The League Cup final is on Saturday the 9th, at 20:15.",
     "A final da Taça da Liga é... A. na quarta, 6 · B. no sábado, 9 · C. no domingo, 10", size=23, gap=20)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "Vocabulary matching",
            ["a meia-final", "os penáltis", "o rumor", "o mata-mata"],
            ["o jogo que decide quem vai à final",
             "a decisão depois do empate",
             "a notícia ainda sem confirmação",
             "a fase em que quem perde sai"],
            ["a", "b", "c", "d"],
            ["meia-final = the match that decides who reaches the final (a)", "penáltis = the shoot-out after a draw (b)", "rumor = news not yet confirmed (c)", "mata-mata = the knockout stage, where the loser goes out (d)"],
            instr="Match word to definition")
e.head("C　COMPARATIVOS", 25)
e.bridge("Complete with the right form of the comparative.")
e.ex("B1", "Sentence completion", "mais", "128 is more than 32: mais",
     "128 times são ___ do que 32 grupos. (mais / menos)", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "menos", "4 is less than 128: menos",
     "4 equipas são ___ do que 128 times. (mais / menos)", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "mais", "192 is more than 63: mais",
     "192 jogos são ___ do que 63 jogos. (mais / menos)", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "menos", "7 is less than 20: menos",
     "7 dias são ___ do que 20 dias de aulas. (mais / menos)", instr="Fill in", size=23, gap=20)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("Complete with the verb in the past tense (pretérito perfeito).")
e.ex("B1", "Sentence completion", "eliminou", "eliminar in the past (ele): eliminou",
     "O Famalicão ___ (eliminar) o Braga nos penáltis.", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "abriu", "abrir in the past (ela): abriu",
     "A Zara ___ (abrir) os saldos online no dia 26 de dezembro.", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "jogaram", "jogar in the past (eles): jogaram",
     "Sporting e Marítimo ___ (jogar) em outubro, nos quartos da Taça.", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "fechou", "fechar in the past (ela): fechou",
     "Esta edição ___ (fechar) em 28 de dezembro.", instr="Fill in", size=23, gap=20)
e.ex("B1", "Sentence completion", "voltaram", "voltar in the past (elas): voltaram",
     "As equipas ___ (voltar) para casa depois dos jogos de outubro.", instr="Fill in", size=23, gap=20)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
