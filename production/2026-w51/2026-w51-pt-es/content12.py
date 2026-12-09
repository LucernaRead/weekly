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
p.text(MX, 92, "VOL. 8　OCTAVA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "CADA SEMANA EN PORTUGUÉS　TEXTOS Y EXPLICACIONES EN ESPAÑOL", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "14 A 20 DE DICIEMBRE DE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "A Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANARIO PORTUGUÉS　VOL.8　EL CINE　EL 13.º　LA MEGA DA VIRADA", 34, "serif", True, OLIVE, anchor="middle", spacing=0)
p.text(975, 372, "TEXTOS EN PORTUGUÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "A SEMANA DO CINEMA E DO 13º!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Quarta, 16: «Vingadores». Quinta, 17: «Duna». Sexta, 18: a segunda parcela do 13º.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "DOIS FILMES, UM SALÁRIO", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "E UM PRÊMIO DE MAIS DE UM BILHÃO", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "A NOTÍCIA　Titular", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Dois gigantes do cinema em dois dias", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Da redação da Lucerna　Nível de leitura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Dezembro é o mês das franquias — e esta semana traz as duas maiores estreias do ano, com um dia de diferença. Na quarta, 16, chega «Vingadores: Doutor Destino», dos irmãos Russo, com Robert Downey Jr. como o vilão Doutor Destino e Chris Evans de volta como Steve Rogers. Na quinta, 17, estreia «Duna: Parte Três», que adapta «Duna: Messias», com Timothée Chalamet. Nas redes, os dois filmes já têm um nome só: «Dunesday».")
f.para("E sexta, 18, é o dia do dinheiro: é o prazo final da segunda parcela do 13º. O prazo legal é 20 de dezembro, mas o dia 20 cai num domingo — por isso as empresas devem depositar até a sexta. É na segunda parcela que caem os descontos: o INSS, de 7,5% a 14%, e o Imposto de Renda.")
f.para("E a Mega da Virada já começou: as vendas exclusivas do concurso especial abrem na quarta, 16. O prêmio estimado passa de R$ 1 bilhão — o maior da história. A aposta simples custa R$ 6,00. As apostas vão até as 22h do dia 31 — e o sorteio mudou de data: é às 11h da sexta, 1º de janeiro de 2027, no Espaço da Sorte, em São Paulo.")
f.para("E o futebol fechou a temporada com festa: no domingo, 6, o Palmeiras venceu o Grêmio por 2 a 1, no Mané Garrincha, em Brasília, e é o pentacampeão da Copa do Brasil — Flaco López e Jhon Arias marcaram no primeiro tempo, Wallace descontou no segundo. E o Flamengo é o campeão brasileiro, com 82 pontos — o décimo na conta do clube, que inclui a Copa União de 1987; no registro oficial, são nove. Boa leitura — e bom cinema!")
f.bridge("estreia — la primera exhibición de una película · pré-estreia — la sesión antes del estreno · parcela — una parte del pago · desconto — el valor que se quita del salario · bolão — la apuesta en grupo · quina — acertar cinco números en la Mega.")
f.box("A SEMANA EM NÚMEROS", [
    ("2 — dois filmes gigantes em dois dias", "serif", False, INK, 20, 1.35),
    ("R$ 1 bilhão — a Mega da Virada", "serif", False, INK, 20, 1.35),
    ("18 — a 2ª parcela do 13º", "serif", False, INK, 20, 1.35),
    ("2 a 1 — Palmeiras × Grêmio", "serif", False, INK, 20, 1.35),
])
f.head("AGORA VOCÊ　Vamos praticar", 25)
f.ex("A2", "Completar la frase", "16", "«Vengadores: Doctor Destino» se estrena el miércoles 16.",
     "«Vingadores: Doutor Destino» estreia na quarta, ___.", size=19, gap=4)
f.ex("A2", "Completar la frase", "17", "«Dune: Parte Tres» se estrena el jueves 17.",
     "«Duna: Parte Três» estreia na quinta, ___.", size=19, gap=4)
f.ex("A2", "Completar la frase", "18", "La segunda cuota del 13.º llega hasta el viernes 18.",
     "A segunda parcela do 13º vem até a sexta, ___.", size=19, gap=4)
f.ex("A2", "Completar la frase", "6", "La apuesta simple de la Mega da Virada cuesta R$ 6,00.",
     "A aposta simples custa R$ ___ .", size=19, gap=4)
f.ex("A2", "Completar la frase", "2", "La final de la Copa fue Palmeiras 2 × 1 Grêmio.",
     "A final da Copa foi Palmeiras ___ × 1 Grêmio.", size=19, gap=4)
f.ex("B1", "Completar la frase", "82", "El Flamengo es el campeón brasileño con 82 puntos.",
     "O Flamengo é o campeão brasileiro com ___ pontos.", size=19, gap=4)
f.end_report()

# ---- a semana, dia a dia (col 3) ----
gx, gw = COLX[3], CW
gy = 588
semana = ["Seg 14 — a 2ª fase da Unesp, dia 2, e a semana do cinema.",
          "Ter 15 — a reaplicação do Enem, dia 1, e as pré-estreias de «Duna».",
          "Qua 16 — «Vingadores» estreia; as vendas da Mega da Virada começam.",
          "Qui 17 — «Duna: Parte Três» estreia; Slayer em São Paulo.",
          "Sex 18 — a 2ª parcela do 13º; Roberto Carlos em São Paulo.",
          "Sáb 19 — Lionel Richie no Nubank Parque; o Natal das Estrelas em Salvador.",
          "Dom 20 — a 4ª vela do Advento; Lionel Richie na Sala São Paulo."]
LHS = 21.5 * 1.35
sh = 104 + sum(8 + len(wrap(t, "serif", False, 21.5, gw - 44)) * LHS + 6 for t in semana) + 16
p.rect(gx, gy, gw, sh, fill=BOX)
p.text(gx + 22, gy + 40, "A SEMANA, DIA A DIA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "14 a 20 de dezembro", 19, "sans", False, GREY)
yy = gy + 104
for t in semana:
    yy = p.para(gx + 22, yy + 8, t, 21.5, "serif", False, INK, gw - 44, 1.35) + 6
print("P1 col3 semana ends", gy + sh)

# ---- conteúdo (col 3) ----
sy = gy + sh + 26
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "NESTA EDIÇÃO", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "O 13º e o Bolsa Família", "A2"),
    ("Pág. 3", "Sandy & Junior voltam", "A2→B1"),
    ("Pág. 4", "O fim da temporada", "B1"),
    ("Pág. 5", "A Fuvest e o Enem", "B1"),
    ("Pág. 6", "A covid volta a subir", "B2"),
    ("Pág. 7", "Papai Noel × Pai Natal", "A2→B2"),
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
p.text(gx, my + 76, "« a estreia »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "la primera exhibición de una película: esta semana, dos estrenos gigantes.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "a estreia = la primera exhibición; a pré-estreia = la sesión anterior.", 19, "sans", False, GREY, gw, 1.35)
print("P1 col3 ends", wy + 60)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "cinema.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "La sala de un cine antiguo, el Washoe Theater, en Montana, en Estados Unidos: esta semana, las salas de cine de Brasil reciben dos películas gigantes en dos días.",
        "Foto: Historic American Buildings Survey / Wikimedia Commons — Domínio público")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-tv")
f2.head("A SEMANA EM DOIS TEMPOS", 25)
f2.para("Quarta, 16: «Vingadores: Doutor Destino» estreia nos cinemas — e as vendas exclusivas da Mega da Virada começam.", 21.5)
f2.para("Quinta, 17: «Duna: Parte Três» estreia — e o Slayer toca em São Paulo, no Nubank Parque.", 21.5)
f2.end_report()
# col 3 EM POUCAS PALAVRAS
bx = COLX[3]
p.rect(bx, 1874, CW, 474, fill=BOX)
p.text(bx + 22, 1914, "EM POUCAS PALAVRAS", 24, "sans", True, OLIVE)
brefs = [
    ("O DUNESDAY", "Dois filmes gigantes em dois dias: «Vingadores» na quarta, 16, e «Duna» na quinta, 17."),
    ("O 13º", "A segunda parcela vem até a sexta, 18 — e é nela que caem os descontos. (Página 2)"),
    ("A MEGA DA VIRADA", "Prêmio de mais de R$ 1 bilhão; o sorteio é às 11h do dia 1º de janeiro."),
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
qf.ex("A2", "Opción múltiple", "A", "«Vengadores: Doctor Destino» se estrena el miércoles 16.",
      "«Vingadores: Doutor Destino» estreia... A. na quarta, 16 · B. na quinta, 17 · C. na sexta, 18", size=21)
qf.ex("A2", "Opción múltiple", "A", "La segunda cuota del 13.º llega hasta el viernes 18.",
      "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=21)
qf.ex("A2", "Opción múltiple", "A", "La apuesta simple de la Mega da Virada cuesta R$ 6,00.",
      "A aposta simples da Mega da Virada custa... A. R$ 6,00 · B. R$ 60,00 · C. R$ 600,00", size=21)
qf.ex("A2", "Opción múltiple", "A", "La final de la Copa fue Palmeiras 2 × 1 Grêmio.",
      "A final da Copa do Brasil foi... A. Palmeiras 2 × 1 Grêmio · B. Grêmio 2 × 1 Palmeiras · C. 0 a 0", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-capa.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA", "A Lucerna", "NÍVEL A2 · O 13º e o Bolsa Família")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("O dinheiro de dezembro: o 13º e o Bolsa Família", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2")
f.para("Em dezembro, o dinheiro tem data marcada: a segunda parcela do 13º chega até a sexta, 18. O prazo legal é o dia 20, mas o dia 20 cai num domingo — por isso as empresas devem depositar até a sexta. A primeira parcela, metade do salário e sem desconto, venceu em 30 de novembro. É na segunda parcela que caem os descontos: o INSS, de 7,5% a 14%, e o Imposto de Renda sobre o 13º integral.")
f.para("E 2026 traz uma novidade: o 13º de até R$ 5 mil por mês, em regra, não sofre retenção de Imposto de Renda. Aposentados e pensionistas do INSS já receberam o 13º de 2026 antecipado, de abril a junho; só quem começou a receber a partir de maio recebe entre 24 de novembro e 7 de dezembro.")
f.para("E o Bolsa Família de dezembro também já está na conta: o governo decidiu antecipar e unificar o pagamento — todas as famílias puderam movimentar os valores a partir de 10 de dezembro, sem esperar o final do NIS. O calendário anterior previa 10, 11 e 14 de dezembro. O valor mínimo por família é de R$ 691. Junto com o 13º, é o «dinheiro de dezembro» que circula nas compras de Natal.")
f.para("E o Natal também pesa no bolso em Portugal: por lá, o preço do bacalhau subiu 34% em um ano, e a cesta de 16 produtos básicos de Natal chegou ao recorde de € 60,22 — o bacalhau custa, em média, € 22,42 o quilo. Dois países, uma língua, duas ceias com o mesmo problema: o Natal está mais caro dos dois lados do Atlântico.")
f.head("COMPRAR EM DEZEMBRO?", 25)
f.para("Com a segunda parcela na conta, o comércio espera um dezembro forte. Antes de comprar, compare o preço em mais de um lugar — e guarde o anúncio e o comprovante.", 23.5)
f.box("PARA NÃO ERRAR", [
    ("«Compare o preço antes, guarde o anúncio e compre com calma.» Três passos e a compra fica tranquila: em dezembro, confira também a política de troca.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("parcela — una parte del pago · desconto — el valor que se quita del salario · antecipar — pagar antes de la fecha · unificar — juntar todo en un solo día · cesta — el conjunto de productos de la cena.")
f.end_report()

# col 3: facts + e você? (sequential, measured)
ix = COLX[3]
facts = ["O 13º salário é pago em duas parcelas: novembro e dezembro.",
         "A segunda parcela é a que tem desconto de INSS e de Imposto de Renda.",
         "O Bolsa Família de dezembro foi unificado: todo mundo recebeu em 10 de dezembro."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 38
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "VOCÊ SABIA?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Qué vas a hacer con la segunda cuota del 13.º? Escribe dos frases en portugués y mándalas a la redacción: las mejores salen en la página 7, «Cartas de los lectores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- A semana do dinheiro, dia a dia: 4 day boxes ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "A SEMANA DO DINHEIRO, DIA A DIA", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Da Mega da Virada à segunda parcela do 13º", 20, "sans", False, GREY, anchor="end")
times = [
    ("QUA 16", "as vendas exclusivas da Mega da Virada começam"),
    ("SEX 18", "a 2ª parcela do 13º (prazo final)"),
    ("SÁB 19", "as compras de Natal com o 13º na conta"),
    ("DOM 20", "o prazo legal do 13º — cai num domingo"),
]
for i, (t, lab) in enumerate(times):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 116, t, 32, "serif", True, OLIVE)
    p.para(bx + 170, dy + 92, lab, 21.5, "serif", False, INK, CW - 192, 1.36)
p.para(MX, dy + 234, "Atenção: a segunda parcela quase nunca é igual à primeira — é nela que caem os descontos. Anote o valor antes do dia 18 e confira o contracheque.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　COMPREENSÃO", 22)
e.bridge("Lee el texto de la página 2 y elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "A", "El plazo es el viernes 18, porque el día 20 cae en domingo.",
     "A segunda parcela do 13º é paga até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=20, gap=8)
e.ex("A2", "Opción múltiple", "B", "La primera cuota es la mitad del salario, sin descuento.",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço", size=20, gap=8)
e.ex("A2", "Opción múltiple", "B", "En la segunda cuota caen el INSS y el IR.",
     "Na segunda parcela caem os descontos de... A. só o INSS · B. INSS e Imposto de Renda · C. só o Imposto de Renda", size=20, gap=8)
e.ex("A2", "Opción múltiple", "B", "La Bolsa Família de diciembre se unificó: todos el 10 de diciembre.",
     "O Bolsa Família de dezembro foi pago... A. em 14 de dezembro · B. em 10 de dezembro, para todo mundo · C. em 31 de dezembro", size=20, gap=8)
e.ex("A2", "Opción múltiple", "A", "Bolsa Família: mínimo de R$ 691 por familia.",
     "O valor mínimo do Bolsa Família por família é de... A. R$ 691 · B. R$ 600 · C. R$ 5 mil", size=20, gap=8)
e.head("B　O PRESENTE", 22)
e.bridge("Completa con el verbo en presente.")
e.ex("A2", "Completar la frase", "compara", "comparar en presente (tú): compara",
     "Você ___ (comparar) os preços antes de comprar.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "espera", "esperar en presente (él): espera",
     "O comércio ___ (esperar) um dezembro forte.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "recebemos", "recibir en presente (nosotros): recibimos",
     "Nós ___ (receber) a segunda parcela em dezembro.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "começa", "começar en presente (él): começa",
     "O verão ___ (começar) na segunda, 21.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "cai", "cair en presente (él): cai",
     "O 13º ___ (cair) na conta na sexta, 18.", instr="Completa", size=20, gap=8)
e.head("C　COMPLETE COM OS NÚMEROS", 22)
e.bridge("Usa los números de las páginas 1 y 2.")
e.ex("A2", "Completar la frase", "18", "La segunda cuota llega hasta el 18 de diciembre.",
     "A segunda parcela do 13º vem até o dia ___ de dezembro.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "7,5", "El INSS va del 7,5 % al 14 %.",
     "O desconto do INSS vai de ___ % a 14%.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "691", "Bolsa Família: mínimo de R$ 691 por familia.",
     "O valor mínimo do Bolsa Família por família é de R$ ___.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "34", "El precio del bacalao en Portugal subió un 34 % en un año.",
     "O preço do bacalhau em Portugal subiu ___ % em um ano.", instr="Completa", size=20, gap=8)
e.head("D　AS PALAVRAS", 22)
e.match_set("A2", "Relacionar las palabras",
            ["a parcela", "o desconto", "antecipar", "a cesta"],
            ["uma parte do pagamento",
             "o valor que se tira do salário",
             "pagar antes da data",
             "o conjunto de produtos da ceia"],
            ["a", "b", "c", "d"],
            ["parcela = una parte del pago (a)", "desconto = el valor que se quita del salario (b)", "antecipar = pagar antes de la fecha (c)", "cesta = el conjunto de productos de la cena (d)"],
            instr="Relaciona cada palabra")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
