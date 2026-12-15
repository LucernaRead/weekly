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
p.text(MX, 92, "VOL. 7　SÉTIMA EDIÇÃO", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "TODA SEMANA EM PORTUGUÊS　Elke week　Het Portugees dat Brazilië leest", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "7 A 13 DE DEZEMBRO DE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "A Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "PORTUGEES WEEKBLAD　VOL.7　A FINAL DA COPA　A LIBERTADORES　A RODADA 38", 30, "serif", True, OLIVE, anchor="middle", spacing=0)
p.text(975, 372, "TEKSTEN IN HET PORTUGEES　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "A SEMANA DAS DECISÕES!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Sábado, 28: o tetra do Palmeiras. Quarta, 2: a rodada 38. Domingo, 6: a final da Copa.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Brazilië beslist", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "De finale, speelronde 38 en de Fuvest", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "A NOTÍCIA　Op de voorpagina", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Grêmio × Palmeiras: a final em jogo único", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Da redação da Lucerna　Nível de leitura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("No domingo, 6 de dezembro, às 16h, Grêmio e Palmeiras decidiram a Copa do Brasil no Mané Garrincha, em Brasília. Foi a primeira final em jogo único em 38 edições da Copa: o Palmeiras venceu por 2 a 1 e levantou a taça. O Grêmio buscava o sexto título; o Palmeiras conquistou o quinto.")
f.para("O Palmeiras é o pentacampeão da Copa do Brasil: Flaco López, de pênalti, e Jhon Arias marcaram no primeiro tempo; Wallace descontou para o Grêmio no segundo tempo. A final teve 67 mil torcedores no Mané Garrincha.")
f.para("E a semana traz um campeão: no sábado, 28 de novembro, o Palmeiras venceu o Estudiantes por 1 a 0, no Centenário, em Montevidéu, e é o tetracampeão da Libertadores. Ramón Sosa marcou aos 52 minutos, no segundo tempo. É o quarto título do Palmeiras — depois de 1999, 2020 e 2021.")
f.para("A rodada 38 decidiu tudo na quarta, 2, às 21h30: dez jogos ao mesmo tempo. No Maracanã, Flamengo 0 × 0 Chapecoense — e a entrega da taça ao Flamengo, campeão com 82 pontos e o décimo título. Grêmio 1 × 0 Mirassol, Cruzeiro 3 × 2 Internacional, Santos 4 × 0 Botafogo: os dois últimos rebaixados são Internacional e Botafogo; Grêmio e Mirassol escaparam.")
f.para("E dezembro é o mês dos vestibulares: no domingo, 6, começa a segunda fase da Fuvest — português e redação; na segunda, 7, são as matérias específicas. Na segunda, 7, a Unesp divulga o resultado da primeira fase. E o Natal já acendeu: no sábado, 5, às 19h, acendeu-se a árvore do Ibirapuera, a maior de São Paulo. Boa leitura — e boa final!")
f.bridge("título — de prijs voor wie het kampioenschap wint · taça — de trofee van de kampioen · pênalti — de trap vanaf 11 meter · jogo único — één wedstrijd beslist de titel.")
f.box("A SEMANA EM NÚMEROS　In cijfers", [
    ("1–0 — Palmeiras × Estudiantes, a final da Libertadores", "serif", False, INK, 20, 1.35),
    ("82 — os pontos do Flamengo, o campeão brasileiro", "serif", False, INK, 20, 1.35),
    ("57 — os metros da árvore do Ibirapuera", "serif", False, INK, 20, 1.35),
    ("1.741 — o salário mínimo previsto para 2027, em reais", "serif", False, INK, 20, 1.35),
], tsize=20)
f.head("AGORA VOCÊ　Jouw beurt", 25)
f.ex("A2", "Zinnen aanvullen", "quarta", "Palmeiras heeft 4 titels: 1999, 2020, 2021 en 2026.",
     "O Palmeiras conquistou a sua ___ Libertadores.", size=19, gap=4)
f.ex("A2", "Zinnen aanvullen", "52", "Sosa scoorde in de 52e minuut, volgens de CONMEBOL.",
     "Ramón Sosa marcou aos ___ minutos, no segundo tempo.", size=19, gap=4)
f.ex("A2", "Zinnen aanvullen", "6", "De finale is op zondag 6 december.",
     "A final da Copa é no dia ___ de dezembro.", size=19, gap=4)
f.ex("A2", "Zinnen aanvullen", "2", "Speelronde 38 is op woensdag 2, om 21.30 uur.",
     "A rodada 38 é na quarta, ___ de dezembro.", size=19, gap=4)
f.ex("A2", "Zinnen aanvullen", "82", "Flamengo is kampioen met 82 punten.",
     "O Flamengo é o campeão com ___ pontos.", size=19, gap=4)
f.ex("B1", "Zinnen aanvullen", "57", "De hoogste boom van São Paulo is 57 meter hoog.",
     "A árvore do Ibirapuera tem ___ metros.", size=19, gap=4)
f.end_report()

# ---- a semana, dia a dia (col 3) ----
gx, gw = COLX[3], CW
gy = 588
semana = ["Seg 7 — a Fuvest, dia 2, e o resultado da Unesp.",
          "Ter 8 — feriado da Conceição em 13 capitais.",
          "Qua 9 — os jornais trazem os números da final e da rodada 38.",
          "Qui 10 — faltam 15 dias para o Natal.",
          "Sex 11 — o último dia das provas da Fuvest.",
          "Sáb 12 — véspera da 2ª fase da Unesp.",
          "Dom 13 — a 3ª vela do Advento e a Unesp."]
LHS = 21.5 * 1.35
sh = 104 + sum(8 + len(wrap(t, "serif", False, 21.5, gw - 44)) * LHS + 6 for t in semana) + 16
p.rect(gx, gy, gw, sh, fill=BOX)
p.text(gx + 22, gy + 40, "A SEMANA, DIA A DIA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "7 a 13 de dezembro", 19, "sans", False, GREY)
yy = gy + 104
for t in semana:
    yy = p.para(gx + 22, yy + 8, t, 21.5, "serif", False, INK, gw - 44, 1.35) + 6
print("P1 col3 semana ends", gy + sh)

# ---- conteúdo (col 3) ----
sy = gy + sh + 26
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "NESTA EDIÇÃO　Dit nummer", 23, "sans", True, OLIVE)
som = [
    ("Pág. 2", "A segunda parcela do 13º", "A2"),
    ("Pág. 3", "A árvore do Ibirapuera", "A2→B1"),
    ("Pág. 4", "A rodada 38 e a F1", "B1"),
    ("Pág. 5", "A Fuvest e a CCXP", "B1"),
    ("Pág. 6", "O mínimo de 2027", "B2"),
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
p.text(gx, my + 76, "« a taça »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "o troféu do campeão: quem vence a final levanta a taça.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "a taça = de trofee; o campeão = wie wint.", 19, "sans", False, GREY, gw, 1.35)
print("P1 col3 ends", wy + 60)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "garrincha.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Het Mané Garrincha-stadion, in Brasília, op een foto van Luis Dantas: op zondag 6 ontvangt het de finale van de Copa do Brasil — Grêmio × Palmeiras, de eerste finale in één wedstrijd. (Página 4)",
        "Foto: Luis Dantas / Wikimedia Commons — Domínio público")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-tv")
f2.head("A SEMANA EM DOIS TEMPOS", 25)
f2.para("Sábado, 28: a final da Libertadores, Palmeiras × Estudiantes, às 17h, em Montevidéu — o Palmeiras é o tetracampeão.", 21.5)
f2.para("Domingo, 6: a final da Copa, Grêmio × Palmeiras, às 16h, no Mané Garrincha — e a segunda fase da Fuvest, no mesmo dia.", 21.5)
f2.end_report()
# col 3 EM POUCAS PALAVRAS
bx = COLX[3]
p.rect(bx, 1874, CW, 474, fill=BOX)
p.text(bx + 22, 1914, "EM POUCAS PALAVRAS　KORT", 20, "sans", True, OLIVE)
brefs = [
    ("O TETRA", "O Palmeiras é o tetracampeão da Libertadores: 1 a 0 no Estudiantes. (Página 4)"),
    ("A RODADA 38", "Quarta, 2: dez jogos às 21h30 e a festa do título no Maracanã. (Página 4)"),
    ("O 13º E O NATAL", "Na sexta, 18: a segunda parcela do 13º. No sábado, 5: a árvore do Ibirapuera. (Páginas 2 e 3)"),
]
byy = 1938
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2350
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÂMPAGO　Bliksemquiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lees de voorpagina en kies het juiste antwoord　Antwoorden op pagina 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Meerkeuze", "A", "Palmeiras heeft 4 Libertadores-titels: 1999, 2020, 2021 en 2026.",
      "O Palmeiras é o tetracampeão da Libertadores com... A. 4 títulos · B. 5 títulos · C. 3 títulos", size=21)
qf.ex("A2", "Meerkeuze", "A", "De finale is op zondag 6 december.",
      "A final da Copa do Brasil é... A. no dia 6 de dezembro · B. no dia 6 de novembro · C. no dia 30", size=21)
qf.ex("A2", "Meerkeuze", "A", "Speelronde 38 is op woensdag 2, om 21.30 uur.",
      "A rodada 38 do Brasileirão é... A. na quarta, 2 · B. no domingo, 6 · C. no domingo, 27", size=21)
qf.ex("A2", "Meerkeuze", "A", "De boom is 57 meter hoog: de hoogste van São Paulo.",
      "A árvore do Ibirapuera tem... A. 57 metros · B. 55 metros · C. 23 metros", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-capa.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA　Dagelijks leven", "A Lucerna", "NÍVEL A2 · A segunda parcela do 13º　Het tweede deel van de dertiende maand")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("A segunda parcela do 13º: o dinheiro de dezembro", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2")
f.para("Em dezembro, o dinheiro tem data marcada: a segunda parcela do 13º chega na sexta, 18 — o mesmo dia do último dia de aula da rede estadual de São Paulo. A primeira parcela, metade do salário e sem desconto, venceu na segunda, 30 de novembro. É na segunda parcela que caem os descontos: o INSS, de 7,5% a 14%, e o Imposto de Renda sobre o 13º integral.")
f.para("E 2026 traz uma novidade: o 13º de até R$ 5 mil por mês, em regra, não sofre retenção de Imposto de Renda. Aposentados e pensionistas do INSS já receberam o 13º de 2026 antecipado, de abril a junho; só quem começou a receber a partir de maio recebe entre 24 de novembro e 7 de dezembro.")
f.para("E a terça, 8, é feriado para muita gente: é o dia de Nossa Senhora da Conceição, feriado municipal em 13 capitais — Aracaju, Belo Horizonte, Boa Vista, Belém, Cuiabá, João Pessoa, Macapá, Maceió, Manaus, Recife, Salvador, São Luís e Teresina. Não é feriado nacional, mas é feriado estadual no Amazonas e no Maranhão. Em São Paulo, na capital, em Brasília e em Campo Grande, o dia 8 é dia normal. Onde é feriado, os bancos fecham.")
f.para("E as férias chegam: na rede estadual de São Paulo, o último dia de aula é na sexta, 18; o recesso vai de 19 a 31 de dezembro e as aulas voltam em 11 de fevereiro de 2027. Na rede municipal da capital, o ano letivo vai até 22 de dezembro. E o verão começa na segunda, 21, às 17h50 — o dia mais longo do ano no Hemisfério Sul.")
f.head("COMPRAR EM DEZEMBRO?", 25)
f.para("Com a segunda parcela na conta, o comércio espera um dezembro forte. Antes de comprar, compare o preço em mais de um lugar — e guarde o anúncio e o comprovante.", 23.5)
f.box("PARA NÃO ERRAR　De regel", [
    ("«Compare o preço antes, guarde o anúncio e compre com calma.» Três passos e a compra fica tranquila: em dezembro, confira também a política de troca.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("parcela — een deel van de betaling · desconto — het bedrag dat van het loon wordt afgetrokken · feriado — een dag zonder werk · recesso — de schoolvakantie · verão — het warmste seizoen van het jaar.")
f.end_report()

# col 3: facts + e você? (sequential, measured)
ix = COLX[3]
facts = ["O 13º salário é pago em duas parcelas: novembro e dezembro.",
         "A segunda parcela é a que tem desconto de INSS e de Imposto de Renda.",
         "O dia 8 de dezembro é feriado em 13 capitais — mas não é feriado nacional."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 38
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "VOCÊ SABIA?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E você? O que você vai fazer com a segunda parcela do 13º? Escreva duas frases em português e mande para a redação: as melhores saem na página 7, «Cartas dos leitores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　Vertel over jezelf", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- A semana do dinheiro, dia a dia: 4 day boxes ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "A SEMANA DO DINHEIRO, DIA A DIA　De week van het geld", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Da Unesp à segunda parcela do 13º　Van de Unesp tot het tweede deel van de dertiende maand", 20, "sans", False, GREY, anchor="end")
times = [
    ("SEG 7", "a Unesp divulga o resultado da 1ª fase"),
    ("TER 8", "feriado da Conceição em 13 capitais"),
    ("SEX 18", "a 2ª parcela do 13º (agenda)"),
    ("DOM 13", "a 3ª vela do Advento e a Unesp"),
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
p.text(MX, ey + 28, "EXERCÍCIOS　OEFENINGEN VAN PAGINA 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antwoorden op pagina 8　Vragen kunnen niveaus mengen; zoek op nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　COMPREENSÃO", 22)
e.bridge("Lees de tekst op pagina 2 en kies het juiste antwoord.")
e.ex("A2", "Meerkeuze", "A", "De deadline is dag 18, omdat dag 20 op een zondag valt.",
     "A segunda parcela do 13º é paga até... A. o dia 18 de dezembro · B. o dia 20 · C. o dia 30", size=20, gap=8)
e.ex("A2", "Meerkeuze", "B", "Het eerste deel is de helft van het loon, zonder aftrek.",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço", size=20, gap=8)
e.ex("A2", "Meerkeuze", "B", "Op het tweede deel worden de INSS en de inkomstenbelasting ingehouden.",
     "Na segunda parcela caem os descontos de... A. só o INSS · B. INSS e Imposto de Renda · C. só o Imposto de Renda", size=20, gap=8)
e.ex("A2", "Meerkeuze", "B", "Het is een gemeentelijke feestdag in 13 hoofdsteden; het is geen nationale feestdag.",
     "O dia 8 de dezembro é feriado... A. em todo o Brasil · B. só em 13 capitais · C. só em São Paulo", size=20, gap=8)
e.ex("A2", "Meerkeuze", "A", "De laatste schooldag in het staatsonderwijs is op vrijdag 18.",
     "O último dia de aula na rede estadual de São Paulo é... A. na sexta, 18 · B. na segunda, 21 · C. no dia 25", size=20, gap=8)
e.head("B　O PRESENTE", 22)
e.bridge("Vul in met het werkwoord in de tegenwoordige tijd.")
e.ex("A2", "Zinnen aanvullen", "compara", "vergelijken in de tegenwoordige tijd (jij): compara",
     "Você ___ (comparar) os preços antes de comprar.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "fecham", "sluiten in de tegenwoordige tijd (zij): fecham",
     "Os bancos ___ (fechar) no feriado.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "recebemos", "ontvangen in de tegenwoordige tijd (wij): recebemos",
     "Nós ___ (receber) a segunda parcela em dezembro.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "começa", "beginnen in de tegenwoordige tijd (hij): começa",
     "O verão ___ (começar) na segunda, 21.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "cai", "vallen in de tegenwoordige tijd (hij): cai",
     "O 13º ___ (cair) na conta na sexta, 18.", instr="Vul in", size=20, gap=8)
e.head("C　COMPLETE COM OS NÚMEROS", 22)
e.bridge("Gebruik de getallen van pagina 1 en 2.")
e.ex("A2", "Zinnen aanvullen", "18", "Het tweede deel komt uiterlijk op 18 december.",
     "A segunda parcela do 13º vem até o dia ___ de dezembro.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "7,5", "De INSS gaat van 7,5% tot 14%.",
     "O desconto do INSS vai de ___ % a 14%.", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "13", "Dag 8 is een feestdag in 13 hoofdsteden.",
     "O dia 8 é feriado em ___ capitais.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "2027", "De lessen beginnen weer op 11 februari 2027.",
     "As aulas voltam em 11 de fevereiro de ___.", instr="Vul in", size=20, gap=8)
e.head("D　AS PALAVRAS", 22)
e.match_set("A2", "Woorden combineren",
            ["a parcela", "o desconto", "o feriado", "o recesso"],
            ["uma parte do pagamento",
             "o valor que se tira do salário",
             "o dia sem trabalho",
             "as férias da escola"],
            ["a", "b", "c", "d"],
            ["parcela = een deel van de betaling (a)", "desconto = het bedrag dat van het loon wordt afgetrokken (b)", "feriado = een dag zonder werk (c)", "recesso = de schoolvakantie (d)"],
            instr="Combineer de woorden")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
