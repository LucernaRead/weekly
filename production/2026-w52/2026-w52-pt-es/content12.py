# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · CAPA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 9　NOVENA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "CADA SEMANA EN PORTUGUÉS　TEXTOS EN PORTUGUÉS　EXPLICACIONES EN ESPAÑOL", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "21 AL 27 DE DICIEMBRE DE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "A Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANARIO PORTUGUÉS　VOL.9　EL VERANO　LA NAVIDAD　LA MEGA DA VIRADA", 34, "serif", True, OLIVE, anchor="middle", spacing=0)
p.text(975, 372, "EL PERIÓDICO SEMANAL PARA APRENDER — EL BRASIL DE VERDAD, EN PORTUGUÉS, DESDE BRASIL", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "NATAL DE CHINELO, COM PROTETOR SOLAR!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Segunda, 21: começa o verão. Quinta, 24: a ceia. Sexta, 25: o Natal.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "TRÊS DIAS DE FOLGA", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "SEXTA, SÁBADO E DOMINGO", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "A NOTÍCIA　El titular", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Natal de chinelo: o verão chega na segunda, o Natal cai na sexta", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Da redação da Lucerna　Nível de leitura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("O verão chega na segunda, 21, e o Natal cai na sexta, 25. No Brasil, o Natal não é de neve: é de praia, de chinelo e de protetor solar. O verão começa na segunda, às 17h50, no horário de Brasília — é o dia mais longo do ano no hemisfério sul. E a estação vai até 20 de março de 2027.")
f.para("Na quinta, 24, é a véspera de Natal: a família se reúne para a ceia, com panetone, frutas geladas e a casa cheia. O dia 24 não é feriado nacional, mas os servidores federais têm ponto facultativo depois das 13h. Na sexta, 25, o Natal é feriado no Brasil e em Portugal — e, com o sábado e o domingo, forma um feriado prolongado de três dias.")
f.para("E o sábado, 26, tem festa na areia: o Encontro de Natal, no Palco Rio, em Copacabana, reúne Zeca Pagodinho, Alcione e Jorge Aragão num show gratuito. É a abertura da programação do Réveillon do Rio — cinco dias antes da virada do ano, a praia já canta.")
f.para("E a semana também é de bolão: a Mega da Virada tem prêmio estimado de mais de R$ 1 bilhão, e todo mundo quer um pedaço. A aposta simples custa R$ 6,00 e vai até as 22h da quinta, 31. Mas atenção à mudança: o sorteio não é na noite do dia 31 — é às 11h da sexta, 1º de janeiro de 2027, no horário de Brasília, no Espaço da Sorte, em São Paulo. Boa leitura — e um Feliz Natal de verão!")
f.para("E a música já escolheu a sua rainha de dezembro: no Prêmio Multishow, na quarta, 9, Anitta ganhou cinco troféus — Artista do Ano, Álbum do Ano, Show do Ano e mais dois. É o som que vai tocar nas ceias, nas praias e nas festas da virada. (Página 3)")
f.bridge("chinelo — el calzado ligero de la playa · ceia — la cena de Nochebuena · véspera — la víspera, el día anterior a la fiesta · feriado prolongado — el festivo pegado al fin de semana · protetor solar — la crema contra el sol · bolão — la apuesta en grupo.")
f.box("A SEMANA EM NÚMEROS", [
    ("21 — o verão começa, na segunda", "serif", False, INK, 20, 1.35),
    ("25 — o Natal, na sexta", "serif", False, INK, 20, 1.35),
    ("3 dias — sexta, sábado e domingo", "serif", False, INK, 20, 1.35),
    ("R$ 1 bilhão — a Mega da Virada", "serif", False, INK, 20, 1.35),
])
f.head("AGORA VOCÊ　Vamos praticar", 25)
f.ex("A2", "Completar la frase", "21", "El verano empieza el lunes 21 de diciembre.",
     "O verão começa na segunda, ___ de dezembro.", size=19, gap=4)
f.ex("A2", "Completar la frase", "25", "La Navidad cae el viernes 25 de diciembre.",
     "O Natal cai na sexta, ___ de dezembro.", size=19, gap=4)
f.ex("A2", "Completar la frase", "24", "La ceia es en la víspera, el jueves 24.",
     "A ceia de Natal é na quinta, ___.", size=19, gap=4)
f.ex("A2", "Completar la frase", "26", "El Encontro de Natal es el sábado 26, en Copacabana.",
     "O Encontro de Natal é no sábado, ___, em Copacabana.", size=19, gap=4)
f.ex("A2", "Completar la frase", "6", "La apuesta simple de la Mega da Virada cuesta R$ 6,00.",
     "A aposta simples da Mega custa R$ ___ .", size=19, gap=4)
f.ex("B1", "Completar la frase", "11", "El sorteo es a las 11 h del viernes 1 de enero de 2027.",
     "O sorteio da Mega é às ___h da sexta, 1º de janeiro.", size=19, gap=4)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
semana = ["Seg 21 — o verão começa às 17h50.",
          "Ter 22 — Sporting × Estoril, em Portugal.",
          "Qua 23 — o Nativitaten, em Gramado.",
          "Qui 24 — a véspera: a ceia em família.",
          "Sex 25 — o Natal: feriado nos dois países.",
          "Sáb 26 — o Encontro de Natal em Copacabana.",
          "Dom 27 — a Liga volta em Portugal."]
LHS = 21.5 * 1.35
sh = 104 + sum(8 + len(wrap(t, "serif", False, 21.5, gw - 44)) * LHS + 6 for t in semana) + 16
p.rect(gx, gy, gw, sh, fill=BOX)
p.text(gx + 22, gy + 40, "A SEMANA, DIA A DIA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "21 a 27 de dezembro", 19, "sans", False, GREY)
yy = gy + 104
for t in semana:
    yy = p.para(gx + 22, yy + 8, t, 21.5, "serif", False, INK, gw - 44, 1.35) + 6
print("P1 col3 semana ends", gy + sh)

sy = gy + sh + 26
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "NESTA EDIÇÃO", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "A ceia e a estrada", "A2"),
    ("Pág. 3", "Gramado e Lisboa", "A2→B1"),
    ("Pág. 4", "Futebol: férias e jogo", "B1"),
    ("Pág. 5", "Cinema e férias", "B1"),
    ("Pág. 6", "El Niño e os números", "B2"),
    ("Pág. 7", "Feriado prolongado", "A2→B2"),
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
p.text(gx, my + 76, "« o chinelo »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "el calzado ligero de la playa: esta Navidad, el Papá Noel brasileño lleva chanclas.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "o chinelo = el calzado de la playa; a bota = el calzado del invierno.", 19, "sans", False, GREY, gw, 1.35)
print("P1 col3 ends", wy + 60)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "copacabana-praia.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "La playa de Copacabana, en Río de Janeiro: es aquí, en el Palco Rio, donde el Encontro de Natal se celebra el sábado 26 — en chanclas, en pleno verano.",
        "Foto: Wilfredor / Wikimedia Commons — CC0")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-tv")
f2.head("A SEMANA EM DOIS TEMPOS", 25)
f2.para("Segunda, 21: o verão começa às 17h50 — e Portugal joga, com Benfica e Porto em campo.", 21.5)
f2.para("Sexta, 25: o Natal é feriado dos dois lados do Atlântico. No Brasil, com praia; em Portugal, com casaco.", 21.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 474, fill=BOX)
p.text(bx + 22, 1914, "EM POUCAS PALAVRAS", 24, "sans", True, OLIVE)
brefs = [
    ("O VERÃO", "Começa na segunda, 21, às 17h50 de Brasília — o dia mais longo do ano."),
    ("A CEIA", "Na quinta, 24, a família se reúne. Panetone no Brasil, bacalhau em Portugal. (Página 2)"),
    ("A MEGA DA VIRADA", "Mais de R$ 1 bilhão; o sorteio mudou para a manhã do dia 1º de janeiro."),
]
byy = 1938
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2350
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÂMPAGO", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lee la portada y elige la respuesta correcta. Las respuestas están en la página 8.", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Opción múltiple", "A", "El verano empieza el lunes 21 de diciembre.",
      "O verão começa... A. na segunda, 21 · B. na sexta, 25 · C. no domingo, 27", size=21)
qf.ex("A2", "Opción múltiple", "A", "La Navidad cae el viernes 25 de diciembre.",
      "O Natal cai... A. na sexta, 25 · B. na quinta, 24 · C. no sábado, 26", size=21)
qf.ex("A2", "Opción múltiple", "B", "El Encontro de Natal es el sábado 26, en Copacabana.",
      "O Encontro de Natal, em Copacabana, é... A. na sexta, 25 · B. no sábado, 26 · C. na quinta, 31", size=21)
qf.ex("A2", "Opción múltiple", "A", "Sorteo de la Mega: viernes 1 de enero de 2027, a las 11 h.",
      "O sorteio da Mega da Virada é... A. às 11h do dia 1º de janeiro · B. à meia-noite do dia 31 · C. no dia 25", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-capa.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA", "A Lucerna", "NÍVEL A2 · A ceia, o panetone e a estrada")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("A ceia, o panetone e a estrada para a praia", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2")
f.para("Na quinta, 24, a mesa brasileira tem um rei: o panetone. Na temporada passada, de outubro a janeiro, o panetone vendeu R$ 1,36 bilhão — mais de 50 mil toneladas. O clássico, com frutas, tem 44,6% das vendas; o chocotone, com chocolate, tem 40,5%; e o recheado, 10,7%. A ceia também tem peru, farofa, salada de maionese e frutas geladas — porque, com o calor de dezembro, ninguém quer comida pesada por muito tempo.")
f.para("E comprar o Natal custa caro: a CNC projeta vendas de Natal de R$ 103,7 bilhões no varejo, mas o crescimento real é de só 0,4% — quase tudo é inflação. Roupas e calçados são cerca de 35% das vendas; os supermercados, cerca de 31%. A cesta de produtos de Natal ficou cerca de 7,1% mais cara em um ano. E o comércio contratou cerca de 103 mil trabalhadores temporários para dezembro.")
f.para("E quem pode, viaja: nas buscas de Natal e Réveillon, os destinos mais procurados são todos brasileiros — Recife em primeiro, depois Salvador, Maceió, Rio de Janeiro e Fortaleza. Nove em cada dez buscas são para dentro do país. O dia mais barato para voar é a quarta, 30; o mais caro, o sábado, 26 — bem no meio do feriado prolongado. Só o aeroporto de Confins, em Belo Horizonte, tem 1,4 milhão de assentos em dezembro, com 250 voos extras.")
f.para("E as escolas já fecharam: em muitos estados, o ano letivo terminou na sexta, 18, e as aulas só voltam em fevereiro. Em Portugal, a pausa de Natal das escolas vai de 16 a 31 de dezembro, e as aulas voltam na segunda, 4 de janeiro. Duas línguas iguais, dois calendários: no Brasil, férias de verão; em Portugal, uma pausa no inverno.")
f.para("E em Portugal a ceia tem outro nome e outro peixe: a Consoada, na véspera, com bacalhau cozido, couves e batatas — e o bolo-rei, com frutas cristalizadas, para a sobremesa. Lá fora faz frio e as luzes da cidade acendem cedo; aqui, a ceia é com a janela aberta e o ventilador ligado. A língua é a mesma, a mesa é outra — e é isso que torna esta semana tão boa para aprender português: cada palavra nova vem com um país inteiro atrás.")
f.para("E os aeroportos sentem a semana: só em Confins, são cerca de 256 mil assentos entre 23 e 28 de dezembro. Quem viaja de ônibus ou de carro encontra a estrada cheia na quarta, 23, e no domingo, 27, na volta. A regra de ouro do feriado prolongado é simples: sair cedo, voltar sem pressa — e não deixar a compra do panetone para a quinta de manhã.")
f.para("E quem fica em casa também tem programa: o show gratuito de sábado em Copacabana passa na televisão, os dois filmes gigantes estão no cinema e, na quinta, 31, a virada fecha o ano. Dezembro no Brasil é assim: metade do país na estrada, a outra metade na ceia — e todo mundo com um bolão na gaveta.")
f.head("VAI VIAJAR NO FERIADO?", 25)
f.para("Saia cedo, leve água e protetor solar — e, na praia, não esqueça o chinelo. Na volta, o domingo, 27, é o dia da estrada cheia.", 23.5)
f.box("PARA NÃO ERRAR", [
    ("«Compre o panetone antes da quinta, guarde a nota e compare o preço.» Na véspera, a fila do supermercado é a maior do ano.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("ceia — la cena de Nochebuena · panetone — el dulce italiano de la Navidad brasileña · varejo — las tiendas que venden al público · temporário — el trabajador contratado solo para diciembre · ano letivo — el año escolar.")
f.end_report()

ix = COLX[3]
facts = ["O panetone de frutas tem 44,6% das vendas; o chocotone, 40,5%.",
         "Recife é o destino mais buscado para o Natal e o Réveillon.",
         "O voo mais caro da semana é o do sábado, 26."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 38
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "VOCÊ SABIA?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Tu Navidad es de playa o de abrigo? Escribe dos frases en portugués y mándalas a la redacción: las mejores salen en la página 7, «Cartas de los lectores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "panetone.jpg", ix, iy3, CW, 300)
caption(p, ix, iy3 + 300, CW,
        "Un panetone en casa, en época de Navidad: el clásico de frutas lidera las ventas en Brasil.",
        "Foto: NoPhysicist / Wikimedia Commons — CC0")
print("P2 col3 ends", iy3 + 300 + 110)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "A SEMANA DA CEIA, DIA A DIA", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Do verão ao feriado prolongado", 20, "sans", False, GREY, anchor="end")
times = [
    ("SEG 21", "o verão começa às 17h50"),
    ("QUI 24", "a ceia; ponto facultativo federal após as 13h"),
    ("SEX 25", "o Natal: feriado no Brasil e em Portugal"),
    ("SÁB 26", "o voo mais caro da semana; show em Copacabana"),
]
for i, (t, lab) in enumerate(times):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 116, t, 32, "serif", True, OLIVE)
    p.para(bx + 170, dy + 92, lab, 21.5, "serif", False, INK, CW - 192, 1.36)
p.para(MX, dy + 234, "Atenção: o dia 24 não é feriado nacional — é ponto facultativo depois das 13h para os servidores federais. Quem trabalha no comércio, em geral, trabalha até mais tarde.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　COMPREENSÃO", 22)
e.bridge("Lee el texto de la página 2 y elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "A", "El panetone de frutas lidera, con el 44,6 % de las ventas.",
     "O panetone que mais vende é... A. o de frutas · B. o recheado · C. o de chocolate", size=20, gap=8)
e.ex("A2", "Opción múltiple", "B", "Crecimiento real de las ventas: solo el 0,4 %.",
     "O crescimento real das vendas de Natal é de... A. 35% · B. 0,4% · C. 7,1%", size=20, gap=8)
e.ex("A2", "Opción múltiple", "A", "Recife lidera las búsquedas del festivo.",
     "O destino mais buscado para o Natal é... A. Recife · B. o Rio de Janeiro · C. Fortaleza", size=20, gap=8)
e.ex("A2", "Opción múltiple", "B", "El más caro es el del sábado 26.",
     "O dia mais caro para voar é... A. a quarta, 30 · B. o sábado, 26 · C. a segunda, 21", size=20, gap=8)
e.ex("A2", "Opción múltiple", "A", "En muchos estados, el año escolar terminó el viernes 18.",
     "No Brasil, o ano letivo terminou... A. na sexta, 18 · B. no dia 25 · C. em janeiro", size=20, gap=8)
e.head("B　O PRESENTE", 22)
e.bridge("Completa con el verbo en presente.")
e.ex("A2", "Completar la frase", "começa", "começar en presente (él): começa",
     "O verão ___ (começar) na segunda, 21.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "cai", "cair en presente (él): cai",
     "O Natal ___ (cair) na sexta, 25.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "viajamos", "viajar en presente (nosotros): viajamos",
     "Nós ___ (viajar) para a praia no feriado.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "custa", "custar en presente (él): custa",
     "A aposta simples ___ (custar) R$ 6,00.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "volta", "voltar en presente (él): volta",
     "Em Portugal, a escola ___ (voltar) no dia 4 de janeiro.", instr="Completa", size=20, gap=8)
e.head("C　COMPLETE COM OS NÚMEROS", 22)
e.bridge("Usa los números de las páginas 1 y 2.")
e.ex("A2", "Completar la frase", "44,6", "El panetone de frutas tiene el 44,6 % de las ventas.",
     "O panetone de frutas tem ___ % das vendas.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "35", "Ropa y calzado: cerca del 35 % de las ventas.",
     "Roupas e calçados são cerca de ___ % das vendas.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "103,7", "La CNC proyecta R$ 103,7 mil millones en ventas.",
     "As vendas de Natal projetadas são de R$ ___ bilhões.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "250", "Confins tiene 250 vuelos extra en diciembre.",
     "O aeroporto de Confins tem ___ voos extras em dezembro.", instr="Completa", size=20, gap=8)
e.head("D　AS PALAVRAS", 22)
e.match_set("A2", "Relacionar las palabras",
            ["a ceia", "o chinelo", "a véspera", "o varejo"],
            ["a refeição da véspera de Natal",
             "o calçado leve da praia",
             "o dia antes da festa",
             "as lojas que vendem ao público"],
            ["a", "b", "c", "d"],
            ["ceia = la cena de Nochebuena (a)", "chinelo = el calzado ligero de la playa (b)", "véspera = el día anterior a la fiesta (c)", "varejo = las tiendas que venden al público (d)"],
            instr="Relaciona cada palabra")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
