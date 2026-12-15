# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JOVENS (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JOVENS", "A Lucerna", "NÍVEL B1 · Cinema, férias e o primeiro fim de semana")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Dois gigantes no cinema — e as férias começaram", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("Esta é a primeira semana completa dos dois filmes mais falados do ano: «Vingadores: Doutor Destino» chegou aos cinemas do Brasil na quarta, 16 de dezembro, e «Duna: Parte Três», na quinta, 17 — um dia depois. Os fãs esperavam um «Dunesday», os dois filmes no mesmo dia, mas no Brasil eles chegaram com um dia de diferença. Agora, com as férias e o feriado prolongado, as salas enchem: é o programa clássico de quem não viajou para a praia. E há uma opção brasileira para a família: a animação «Malu Tatu» também estreou no dia 17.")
f.para("E as férias são oficiais: em muitos estados brasileiros, o ano letivo terminou na sexta, 18, e as aulas só voltam em fevereiro — são quase dois meses de verão. Em Portugal, a pausa é mais curta: as escolas param de 16 a 31 de dezembro e voltam na segunda, 4 de janeiro. O jovem brasileiro tem o verão inteiro; o português tem duas semanas de inverno — e os dois têm o mesmo problema: o que fazer com tanto tempo livre?")
f.para("A resposta, nesta semana, tem calendário: segunda, 21, o primeiro dia de verão; quinta, 24, a ceia; sexta, 25, o Natal; sábado, 26, o show gratuito em Copacabana para quem está no Rio — e, para quem corre, o primeiro dia de retirada do kit da São Silvestre. E na quinta, 31, a virada do ano: fogos em Copacabana, a corrida de manhã em São Paulo e as apostas da Mega até as 22h.")
f.para("E um conselho de quem já passou por isso: férias boas não são férias cheias. Um filme, um dia de praia, um livro começado e terminado — e tempo para não fazer nada. Em janeiro, a conversa muda: resultados de vestibular, volta às aulas em Portugal e a janela de transferências do futebol. Até lá, aproveite o chinelo.")
f.para("E há um programa que não custa nada: o Encontro de Natal, no sábado, 26, em Copacabana, com Zeca Pagodinho, Alcione e Jorge Aragão. Para quem está longe do Rio, o show passa na televisão — e a conversa da segunda-feira já tem assunto. Em Gramado, o Grande Desfile de Natal passa na sexta, 25, e no domingo, 27; em Lisboa, as luzes da Praça do Comércio ficam acesas até 6 de janeiro.")
f.para("E para quem estuda português, as férias são a melhor sala de aula: o cardápio da ceia, a letra do samba, o nome dos peixes no mercado, a conversa na fila do cinema. Anote cinco palavras novas por dia — chinelo, véspera, ceia, virada, bolão — e em janeiro você volta com o vocabulário do verão inteiro. A Lucerna volta na segunda, 28, com o dérbi de Lisboa e a contagem para a virada.")
f.para("E há um programa para quem gosta de esporte: na terça, 29, o dérbi Benfica × Sporting para Lisboa — e a conversa atravessa o Atlântico. Na quinta, 31, de manhã, a São Silvestre, com 55 mil vagas, toma as ruas de São Paulo. Férias também são isso: torcer, correr ou só assistir, com um panetone do lado.")
f.box("O PLANO DAS FÉRIAS", [
    ("1. Segunda, 21: o primeiro dia de verão", "serif", False, INK, 21, 1.36),
    ("2. Quinta, 24: a ceia em família", "serif", False, INK, 21, 1.36),
    ("3. Sexta, 25: o Natal, feriado", "serif", False, INK, 21, 1.36),
    ("4. Sábado, 26: show gratuito em Copacabana", "serif", False, INK, 21, 1.36),
    ("5. Quinta, 31: a São Silvestre e a virada", "serif", False, INK, 21, 1.36),
])
f.gloss("estreia — la première projection d'un film · animação — le film d'animation · ano letivo — l'année scolaire · virada — le passage à la nouvelle année, à minuit · aproveitar — bien profiter du temps.")
f.end_report()

ix = COLX[3]
facts = ["«Vingadores» estreou na quarta, 16; «Duna: Parte Três», na quinta, 17.",
         "A animação brasileira «Malu Tatu» também estreou no dia 17.",
         "Em Portugal, as aulas voltam na segunda, 4 de janeiro."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "OS JOVENS EM NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Et vous ? Pendant les vacances, vous êtes cinéma, plage ou canapé ? Écrivez deux phrases en portugais."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "cinema.jpg", ix, iy3, CW, 280)
caption(p, ix, iy3 + 280, CW,
        "La salle d'un vieux cinéma, le Washoe Theater, dans le Montana : cette semaine, les salles du Brésil reçoivent les deux géants.",
        "Foto: Historic American Buildings Survey / Wikimedia Commons — Domínio público")
print("P5 col3 ends", iy3 + 280 + 110)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Les réponses sont page 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Lisez le texte de la page 5 et choisissez la bonne réponse.")
e.ex("B1", "Choix multiple", "A", "« Vingadores » est sorti le mercredi 16 ; « Duna », le jeudi 17.",
     "«Vingadores» e «Duna: Parte Três» estrearam... A. com um dia de diferença · B. no dia 25 · C. em janeiro", size=21, gap=12)
e.ex("B1", "Choix multiple", "B", "« Dunesday » : le nom des fans pour les deux films le même jour.",
     "«Dunesday» é... A. um filme novo · B. o nome da estreia dos dois filmes no mesmo dia · C. um cinema", size=21, gap=12)
e.ex("B1", "Choix multiple", "A", "« Malu Tatu » est un film d'animation brésilien sorti le 17.",
     "«Malu Tatu» é... A. uma animação brasileira · B. um show · C. uma corrida", size=21, gap=12)
e.ex("B1", "Choix multiple", "A", "Au Portugal, reprise des cours le lundi 4 janvier.",
     "Em Portugal, as aulas voltam... A. na segunda, 4 de janeiro · B. em fevereiro · C. no dia 25", size=21, gap=12)
e.ex("B1", "Choix multiple", "B", "Au Brésil, reprise en février, après les vacances d'été.",
     "No Brasil, as aulas voltam... A. no dia 4 de janeiro · B. em fevereiro · C. no dia 31", size=21, gap=12)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Utilisez les mots de l'encadré.")
e.para("estreia · animação · férias · virada · praia · chinelo", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Complétez la phrase", "estreia", "estreia = la première projection d'un film",
     "A ___ de «Duna: Parte Três» foi na quinta, 17.", instr="Complétez", size=21, gap=12)
e.ex("B1", "Complétez la phrase", "animação", "animação = le film d'animation",
     "«Malu Tatu» é uma ___ brasileira.", instr="Complétez", size=21, gap=12)
e.ex("B1", "Complétez la phrase", "férias", "férias = le temps sans cours ni travail",
     "As ___ de verão vão até fevereiro.", instr="Complétez", size=21, gap=12)
e.ex("B1", "Complétez la phrase", "virada", "virada = le passage à la nouvelle année, à minuit",
     "Os fogos da ___ são à meia-noite do dia 31.", instr="Complétez", size=21, gap=12)
e.ex("B1", "Complétez la phrase", "praia", "praia = le sable au bord de la mer",
     "Copacabana é a ___ mais famosa do Rio.", instr="Complétez", size=21, gap=12)
e.ex("B1", "Complétez la phrase", "chinelo", "chinelo = la chaussure légère de plage",
     "No Natal brasileiro, o Papai Noel usa ___.", instr="Complétez", size=21, gap=12)
e.head("C　O FUTURO COM «IR»", 25)
e.bridge("Complétez avec « ir + infinitif » (le futur proche).")
e.ex("B1", "Complétez la phrase", "vou ver", "eu vou + ver : vou ver",
     "Nas férias, eu ___ (ver) «Duna: Parte Três».", instr="Complétez", size=21, gap=12)
e.ex("B1", "Complétez la phrase", "vai fazer", "vai + fazer : vai fazer",
     "Amanhã ___ (fazer) calor na praia.", instr="Complétez", size=21, gap=12)
e.ex("B2", "Complétez la phrase", "vão voltar", "vão + voltar (elles) : vão voltar",
     "Em Portugal, as aulas ___ (voltar) no dia 4 de janeiro.", instr="Complétez", size=21, gap=12)
e.ex("B2", "Complétez la phrase", "vai começar", "vai + começar : vai começar",
     "O verão ___ (começar) na segunda, 21.", instr="Complétez", size=21, gap=12)
e.head("D　VERDADEIRO OU FALSO?", 25)
e.ex("B1", "Vrai ou faux", "Falso", "Faux : « Vingadores » est sorti le 16 et « Duna », le 17.",
     "«Vingadores» e «Duna» estrearam no mesmo dia. Verdadeiro ou falso?", instr="Répondez", size=21, gap=12)
e.ex("B1", "Vrai ou faux", "Falso", "Faux : le Portugal reprend le 4 janvier ; le Brésil, en février.",
     "No Brasil e em Portugal, as aulas voltam no mesmo dia. Verdadeiro ou falso?", instr="Répondez", size=21, gap=12)
e.ex("B2", "Vrai ou faux", "Falso", "Faux : l'Encontro de Natal a lieu le samedi 26 ; la virada, le 31.",
     "O Encontro de Natal, em Copacabana, é na noite da virada. Verdadeiro ou falso?", instr="Répondez", size=21, gap=12)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jovens.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APROFUNDAMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APROFUNDAMENTO", "A Lucerna", "NÍVEL B2 · El Niño, o varejo e a probabilidade")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("Um verão de El Niño — e três números para ler com calma", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B2")
f.para("O sexto boletim do Painel El Niño 2026–2027, publicado em 1º de dezembro por sete instituições, entre elas o INPE e o INMET, é direto: de dezembro a fevereiro, a probabilidade de El Niño é de 100% — 79% para um El Niño «muito forte» e 19% para um El Niño «forte». Não é uma previsão de chuva para a ceia: é a fotografia da estação. O sul e o sudeste devem ter chuva normal ou acima do normal; o norte e o nordeste, abaixo. E quase todo o país deve ter temperaturas acima da média — a exceção é o centro-sul do Rio Grande do Sul.")
f.para("O segundo número é o do Natal nas lojas. A CNC projeta vendas de Natal de R$ 103,7 bilhões no varejo, com crescimento real de só 0,4%. Já a CNDL e o SPC estimam R$ 82,9 bilhões só em presentes: 76% dos consumidores pretendem comprar presentes, em média quatro, a R$ 172 cada um. Os dois números não se somam nem se comparam diretamente: um mede o varejo inteiro, o outro mede só os presentes. Quem soma os dois conta o mesmo Natal duas vezes.")
f.para("O terceiro número é o da Mega da Virada: mais de R$ 1 bilhão de prêmio estimado, no concurso 3100. A probabilidade de acertar os seis números com uma aposta simples de R$ 6,00 é de 1 em 50.063.860. E o prêmio não acumula: se ninguém acertar os seis, ele desce para a quina — 90% para a sena, 5% para a quina e 5% para a quadra. O bolão divide o custo, mas também divide o prêmio: a matemática não tem Papai Noel.")
f.para("E a lição desta página é a mesma de sempre: diante de um número, faça três perguntas — quem mediu, quando e o que exatamente foi medido. O boletim do El Niño é de 1º de dezembro e fala da estação, não do dia 25. As vendas de Natal são projeções, não resultados. E a probabilidade da Mega é um fato matemático: 1 em 50 milhões, faça sol ou faça chuva.")
f.para("E há ainda o número que ninguém publica: quantas pessoas vão trabalhar no Natal. O comércio contratou cerca de 103 mil temporários para dezembro; os hotéis da praia, os restaurantes da ceia e os motoristas da estrada cheia fazem a festa dos outros acontecer. Ler os números também é isso: perguntar quem não aparece neles. O El Niño aquece a estação, o varejo conta as vendas, a Mega conta os sonhos — e o país, no meio, tenta descansar três dias.")
f.para("E um detalhe prático da Mega: as cotas de bolão vendidas pela internet podem ser compradas até as 9h do dia 1º de janeiro — duas horas antes do sorteio. É a última chance de entrar num grupo. Mas a conta continua a mesma: dividir o custo por dez divide também o prêmio por dez, e a probabilidade de cada cota é a probabilidade do jogo inteiro. Bolão bom é bolão com amigos e com as regras escritas antes do sorteio, não depois.")
f.para("E o calor tem endereço: com temperaturas acima da média em quase todo o país, a ceia pede comida leve, muita água e sombra no dia seguinte. O protetor solar, nesta semana, não é vaidade — é o item mais sério da mala. O verão de El Niño começa na segunda, 21, e vai até março: dezembro é só o primeiro capítulo.")
f.gloss("probabilidade — la chance qu'une chose arrive · acima da média — plus que la normale · varejo — les magasins qui vendent au public · projeção — l'estimation pour l'avenir · acumular — reporter le prix au tirage suivant.")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 654, fill=BOX)
p.text(bx + 22, 240, "O CAMINHO DOS NÚMEROS", 22, "sans", True, OLIVE)
steps = [
    ("1º DEZ.", "O Painel El Niño publica o sexto boletim."),
    ("100%", "A probabilidade de El Niño até fevereiro."),
    ("79% + 19%", "«Muito forte» e «forte»: quase tudo."),
    ("R$ 103,7 bi", "As vendas de Natal projetadas pela CNC."),
    ("R$ 82,9 bi", "Só os presentes, na conta da CNDL/SPC."),
    ("1 em 50 mi", "A chance da sena com uma aposta simples."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    sy3 = p.para(bx + 164, sy3 + 21, t, 21, "serif", False, INK, CW - 186, 1.4) + 16
by3 = 866
bb = ("Diante de um número, faça três perguntas: quem mediu? Quando? "
      "E o que exatamente foi medido? Sem isso, um número diz pouco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LER OS NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "EL NIÑO DE DEZEMBRO A FEVEREIRO　(probabilidade, boletim de 1º de dezembro)", 26, "sans", True, OLIVE)
bw_ = 2 * CW + GUT
bx1 = MX
p.rect(bx1, gy + 28, bw_, 322, fill=BOX)
p.text(bx1 + 22, gy + 68, "DE CADA 100 CENÁRIOS", 21, "sans", True, INK)
sal = [("Muito forte", 79), ("Forte", 19)]
yy = gy + 100
for lab, v in sal:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 7, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 7, yy + 24, f"{v}%", 20.5, "serif", False, INK)
    yy += 44
p.para(bx1 + 22, gy + 248, "79% «muito forte» mais 19% «forte» somam 98% — e a probabilidade total de El Niño é de 100%.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx1 + 22, gy + 322 - 12, "Fonte: Painel El Niño 2026–2027, sexto boletim (INPE/INMET), 1º de dezembro de 2026.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, 322, fill=BOX)
p.text(bx2 + 22, gy + 68, "O QUE OS NÚMEROS DIZEM", 21, "sans", True, INK)
doms = [
    "Dizem — o verão deve ser mais quente do que a média.",
    "Dizem — 76% dos consumidores querem comprar presentes.",
    "Não dizem — se vai chover na ceia do dia 24.",
    "Não dizem — quem vai ganhar a Mega da Virada.",
]
yy = gy + 100
for t in doms:
    p.text(bx2 + 22, yy + 24, t, 20, "serif", False, INK)
    yy += 40
p.para(bx2 + 22, gy + 322 - 34, "Fontes: Painel El Niño (INPE/INMET) · CNC · CNDL/SPC — projeções, não resultados.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Les réponses sont page 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LER OS GRÁFICOS", 25)
e.bridge("Regardez les deux encadrés ci-dessus et choisissez la bonne réponse.")
e.ex("B2", "Choix multiple", "B", "Un El Niño « muito forte » a 79 % de probabilité.",
     "O El Niño «muito forte» tem probabilidade de... A. 19% · B. 79% · C. 100%", size=17, gap=0)
e.ex("B2", "Choix multiple", "A", "79 % plus 19 % font 98 %.",
     "79% mais 19% somam... A. 98% · B. 100% · C. 60%", size=17, gap=0)
e.ex("B2", "Choix multiple", "A", "Probabilité totale d'El Niño jusqu'en février : 100 %.",
     "A probabilidade total de El Niño é de... A. 100% · B. 79% · C. 50%", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "La différence entre 79 % et 19 % est de 60 points.",
     "A diferença entre 79% e 19% é de... A. 98 pontos · B. 60 pontos · C. 19 pontos", size=17, gap=0)
e.ex("B2", "Choix multiple", "A", "Le bulletin du Painel El Niño date du 1er décembre 2026.",
     "O boletim do Painel El Niño é de... A. 1º de dezembro · B. 25 de dezembro · C. 1º de janeiro", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "La chance de la sena est de 1 sur 50 063 860.",
     "A chance de acertar os seis números é de 1 em... A. 50 mil · B. 50.063.860 · C. 1 bilhão", size=17, gap=0)
e.head("B　COMPREENSÃO", 25)
e.ex("B2", "Choix multiple", "A", "Des choses différentes : on ne les additionne pas.",
     "Os R$ 103,7 bilhões e os R$ 82,9 bilhões... A. não se somam: medem coisas diferentes · B. somam R$ 186,6 bilhões · C. são o mesmo número", size=17, gap=0)
e.ex("B2", "Choix multiple", "A", "76 % comptent acheter des cadeaux, quatre en moyenne.",
     "Pretendem comprar presentes... A. 76% dos consumidores · B. 35% · C. 0,4%", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Sans les six numéros, le prix descend à la quina : pas de report.",
     "Se ninguém acertar os seis números, o prêmio... A. acumula · B. desce para a quina · C. some", size=17, gap=0)
e.ex("B2", "Choix multiple", "A", "Le bulletin vise la saison, pas la pluie du 24.",
     "O boletim do El Niño diz... A. como deve ser a estação · B. se chove na ceia · C. quem ganha a Mega", size=17, gap=0)
e.head("C　OS TEMPOS DO TEXTO", 25)
e.bridge("Complétez avec la bonne forme du verbe.")
e.ex("B2", "Complétez la phrase", "é", "ser, présent (elle) : é",
     "A probabilidade de El Niño ___ (ser) de 100%.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "somam", "somar, présent (ils) : somam",
     "79% e 19% ___ (somar) 98%.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "pretendem", "pretender, présent (ils) : pretendem",
     "76% dos consumidores ___ (pretender) comprar presentes.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "desce", "descer, présent (il) : desce",
     "Sem sena, o prêmio ___ (descer) para a quina.", instr="Complétez", size=17, gap=0)
e.head("D　AS PALAVRAS DA PROVA", 25)
e.bridge("Utilisez les mots de l'encadré : probabilidade · varejo · projeção · acumular")
e.ex("B2", "Complétez la phrase", "probabilidade", "probabilidade = la chance qu'une chose arrive",
     "A ___ de El Niño «muito forte» é de 79%.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "varejo", "varejo = les magasins qui vendent au public",
     "A CNC mede as vendas do ___ inteiro.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "projeção", "projeção = l'estimation pour l'avenir",
     "Os R$ 103,7 bilhões são uma ___, não um resultado.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "acumular", "acumular = reporter le prix au tirage suivant",
     "O prêmio da Mega da Virada não vai ___.", instr="Complétez", size=17, gap=0)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-aprofundamento.svg")
print("P6 saved, exercises so far:", len(REG))
