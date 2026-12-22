# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JOVENS (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JOVENS", "A Lucerna", "NÍVEL B1 · Cinema, BBB e o resultado do ENEM")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Cinema no feriado — e janeiro já está na porta", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("O feriado tem cinema novo: «Angry Birds 3: O Filme», a animação com as vozes brasileiras de Marcelo Adnet e Fábio Porchat, estreia na virada do ano. [TO-FILL: data exata da estreia de «Angry Birds 3» no Brasil, 31 de dezembro ou 1º de janeiro] Na quinta, 31, também estreiam «Uivo de inverno» e «Covarde». E o filme brasileiro «Cinco Júlias», em cartaz desde 24 de dezembro, entra na segunda semana das férias. Na quinta, 7 de janeiro, chega «Jumanji: Mundo Real» — é o programa da semana que vem.")
f.para("E janeiro tem um programa gigante na televisão: o BBB 27 estreia na segunda, 11 de janeiro, na TV Globo, com Tadeu Schmidt e cerca de 100 dias de casa. Antes, de sexta, 8, a domingo, 10, a Seleção BBB, nas Casas de Vidro, deixa o público escolher parte dos participantes do grupo Pipoca. A lista oficial ainda não saiu — e nesta página não há nomes inventados: só as datas, que já são oficiais.")
f.para("Para quem fez o ENEM, janeiro é o mês da espera: as notas saem na segunda, 18 de janeiro, e as inscrições do Sisu vão de terça, 19, a sábado, 23 — gratuitas e pela internet. Neste ano, dá para usar as notas de três edições do ENEM: 2024, 2025 e 2026. O resultado da chamada regular sai na sexta, 29. Ou seja: a virada do ano, para o vestibulando, é também a contagem regressiva para a universidade.")
f.para("E as férias têm dois calendários: no Brasil, as aulas só voltam em fevereiro, no fim do verão; em Portugal, voltam já na segunda, 4 de janeiro. O jovem brasileiro tem o verão inteiro; o português tem a pausa de inverno — e os dois têm o mesmo problema: o que fazer com tanto tempo livre? Um filme, um dia de praia, um livro começado e terminado — e tempo para não fazer nada.")
f.para("E há programas que não custam nada: os shows gratuitos da virada em Salvador, Fortaleza, São Paulo e Rio, e a Copinha na televisão a partir de sábado, 2, com os jovens dos grandes clubes. Para quem estuda português, as férias são a melhor sala de aula: a letra da música do show, o nome dos peixes no mercado, a conversa na fila do cinema. Anote cinco palavras novas por dia — virada, contagem regressiva, fogos silenciosos, bolão, desejo.")
f.para("E a contagem de janeiro já começou: segunda, 4, aulas em Portugal e a janela de transferências; quinta, 7, «Jumanji» no cinema; segunda, 11, o BBB 27; segunda, 18, as notas do ENEM. A Lucerna volta na segunda, 4, com a posse do presidente, na terça, 5, e a dos governadores, na quarta, 6. Até lá, aproveite a virada.")
f.para("E há um programa para quem gosta de esporte: na terça, 29, o dérbi Benfica × Sporting para Lisboa; na quinta, 31, de manhã, a São Silvestre toma a Avenida Paulista; e no fim de semana, a Copinha mostra os craques de amanhã. Férias também são isso: torcer, correr ou só assistir, de branco, com um desejo para 2027.")
f.box("O PLANO DE JANEIRO", [
    ("1. Quinta, 31: a São Silvestre e o Réveillon", "serif", False, INK, 21, 1.36),
    ("2. Sexta, 1º: feriado e o sorteio da Mega às 11h", "serif", False, INK, 21, 1.36),
    ("3. Sábado, 2: a Copinha começa", "serif", False, INK, 21, 1.36),
    ("4. Segunda, 11: o BBB 27 estreia", "serif", False, INK, 21, 1.36),
    ("5. Segunda, 18: as notas do ENEM", "serif", False, INK, 21, 1.36),
])
f.gloss('estreia — la primera exhibición de un filme · dublagem — las voces en portugués · inscrição — el registro para participar · contagem regressiva — diez, nueve, ocho... · aproveitar — usar bien el tiempo.')
f.end_report()

ix = COLX[3]
facts = ["O BBB 27 estreia na segunda, 11 de janeiro, com cerca de 100 dias.",
         "As notas do ENEM saem na segunda, 18 de janeiro.",
         "Em Portugal, as aulas voltam na segunda, 4 de janeiro."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JANEIRO EM NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = '¿Y tú? En enero, ¿eres de cine, de BBB o de playa? Escribe dos frases en portugués.'
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "cinema.jpg", ix, iy3, CW, 440)
caption(p, ix, iy3 + 440, CW,
        'Un cine antiguo, el Washoe Theater, en Montana: en el feriado, Brasil recibe la nueva animación.',
        "Foto: Historic American Buildings Survey / Wikimedia Commons — Domínio público")
print("P5 col3 ends", iy3 + 440 + 110)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, 'Las respuestas están en la página 8', 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge('Lee el texto de la página 5 y elige la respuesta correcta.')
e.ex("B1", 'Opción múltiple', "A", '«Angry Birds 3» tiene las voces de Marcelo Adnet y Fábio Porchat.',
     "«Angry Birds 3», no Brasil, tem... A. as vozes de Adnet e Porchat · B. atores portugueses · C. só música", size=23, gap=20)
e.ex("B1", 'Opción múltiple', "B", 'El BBB 27 se estrena el lunes, 11 de enero.',
     "O BBB 27 estreia... A. no dia 1º · B. na segunda, 11 de janeiro · C. no dia 18", size=23, gap=20)
e.ex("B1", 'Opción múltiple', "A", 'Las notas del ENEM salen el lunes, 18 de enero.',
     "As notas do ENEM saem... A. na segunda, 18 de janeiro · B. no dia 4 · C. no dia 31", size=23, gap=20)
e.ex("B1", 'Opción múltiple', "A", 'En Portugal, las clases vuelven el lunes, 4 de enero.',
     "Em Portugal, as aulas voltam... A. na segunda, 4 de janeiro · B. em fevereiro · C. no dia 25", size=23, gap=20)
e.ex("B1", 'Opción múltiple', "B", 'En Brasil, las clases vuelven en febrero, después de las vacaciones de verano.',
     "No Brasil, as aulas voltam... A. no dia 4 de janeiro · B. em fevereiro · C. no dia 31", size=23, gap=20)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge('Usa las palabras del cuadro.')
e.para("estreia · dublagem · inscrição · virada · praia · desejo", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", 'Completar la frase', "estreia", 'estreia = la primera exhibición de una película',
     "A ___ de «Jumanji: Mundo Real» é na quinta, 7 de janeiro.", instr='Completa', size=23, gap=20)
e.ex("B1", 'Completar la frase', "dublagem", 'dublagem = las voces en portugués de una película extranjera',
     "A ___ brasileira de «Angry Birds 3» tem Adnet e Porchat.", instr='Completa', size=23, gap=20)
e.ex("B1", 'Completar la frase', "inscrição", 'inscrição = el registro para participar',
     "A ___ no Sisu é gratuita e pela internet.", instr='Completa', size=23, gap=20)
e.ex("B1", 'Completar la frase', "virada", 'virada = el cambio de año, a medianoche',
     "Os fogos da ___ são à meia-noite do dia 31.", instr='Completa', size=23, gap=20)
e.ex("B1", 'Completar la frase', "praia", 'praia = la arena junto al mar',
     "Copacabana é a ___ mais famosa do Rio.", instr='Completa', size=23, gap=20)
e.ex("B1", 'Completar la frase', "desejo", 'desejo = lo que pedimos para el año nuevo',
     "Na virada, muita gente faz um ___ para 2027.", instr='Completa', size=23, gap=20)
e.head("C　O FUTURO COM «IR»", 25)
e.bridge('Completa con «ir + infinitivo» (el futuro próximo).')
e.ex("B1", 'Completar la frase', "vou ver", "eu vou + ver: vou ver",
     "Nas férias, eu ___ (ver) «Angry Birds 3».", instr='Completa', size=23, gap=20)
e.ex("B1", 'Completar la frase', "vai fazer", "vai + fazer: vai fazer",
     "Amanhã ___ (fazer) calor na praia.", instr='Completa', size=23, gap=20)
e.ex("B2", 'Completar la frase', "vão voltar", "vão + voltar (elas): vão voltar",
     "Em Portugal, as aulas ___ (voltar) no dia 4 de janeiro.", instr='Completa', size=23, gap=20)
e.ex("B2", 'Completar la frase', "vai começar", "vai + começar: vai começar",
     "A Copinha ___ (começar) no sábado, 2.", instr='Completa', size=23, gap=20)
e.head("D　VERDADEIRO OU FALSO?", 25)
e.ex("B1", 'Verdadero o falso', "Falso", 'Falso: el BBB 27 se estrena el lunes, 11 de enero.',
     "O BBB 27 estreia no dia 1º de janeiro. Verdadeiro ou falso?", instr='Responde', size=23, gap=20)
e.ex("B1", 'Verdadero o falso', "Falso", 'Falso: Portugal vuelve el 4 de enero; Brasil, en febrero.',
     "No Brasil e em Portugal, as aulas voltam no mesmo dia. Verdadeiro ou falso?", instr='Responde', size=23, gap=20)
e.ex("B2", 'Verdadero o falso', "Falso", 'Falso: las notas del ENEM salen el día 18; el Sisu abre el día 19.',
     "As notas do ENEM saem no mesmo dia da abertura do Sisu. Verdadeiro ou falso?", instr='Responde', size=23, gap=20)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jovens.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APROFUNDAMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APROFUNDAMENTO", "A Lucerna", "NÍVEL B2 · Salário, jornada, clima e posse")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("Salário novo, semana nova — e os números de janeiro", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B2")
f.para("Na sexta, 1º de janeiro, o salário mínimo sobe de R$ 1.621 para R$ 1.743 — são R$ 122 a mais, cerca de 7,5%. A conta: inflação de 12 meses pelo INPC, 4,89%, mais crescimento real de 2,5%, o teto da regra. O valor exato, R$ 1.742,77, é arredondado para R$ 1.743. O salário de janeiro é pago em fevereiro, e cerca de 30,6 milhões de benefícios do INSS sobem junto. [TO-FILL: decreto do salário mínimo no Diário Oficial]")
f.para("A segunda regra já vale: desde 16 de dezembro, a jornada máxima é de 42 horas por semana, com dois descansos remunerados e sem corte de salário — o fim da escala 6x1, pela Emenda Constitucional 141/2026. Em dezembro de 2027, o teto cai para 40 horas. O STF formou maioria, em 15 de dezembro, para manter a data. [TO-FILL: acórdão do STF sobre a jornada de 42 horas] Este é, portanto, o primeiro Réveillon da semana de 42 horas: quem faz a festa dos outros descansa dois dias, não um.")
f.para("O terceiro número é o do clima. A perspectiva do INMET, do CPTEC/INPE e da Funceme para janeiro a março indica temperaturas acima da média na maior parte do país — no norte, mais de 3 °C acima em algumas áreas. Chuva acima da média no sudeste e no sul, abaixo no norte. O NOAA/CPC estima 49% de chance de El Niño «forte» e 32% de «muito forte». Perspectiva de estação não é previsão para a noite do dia 31.")
f.para("E há uma data nova no calendário: pela Emenda Constitucional 111/2021, o presidente e o vice tomam posse na terça, 5 de janeiro — não mais no dia 1º —, e os governadores, na quarta, 6. O TSE diplomou, em 10 de dezembro, o presidente reeleito Luiz Inácio Lula da Silva e o vice Geraldo Alckmin, vencedores do segundo turno com 51,79% dos votos, contra 48,21%. [TO-FILL: hora e programa oficial da cerimônia de posse, 5 de janeiro] Por isso, neste ano, Brasília passa o dia 1º em silêncio: a posse é na terça.")
f.para("E os números da festa pedem leitura calma. A prefeitura do Rio estima cerca de R$ 4 bilhões movimentados pelas festas — estimativa, não resultado contado. A Mega, com prêmio estimado de mais de R$ 1 bilhão, tem probabilidade de 1 em 50.063.860 e não acumula: 90% para a sena, 5% para a quina, 5% para a quadra.")
f.para("E a lição é a mesma: diante de um número, pergunte quem mediu, quando e o que foi medido. Salário é regra com fórmula; jornada é emenda; clima é probabilidade; R$ 4 bilhões são estimativa. Quem mistura tudo lê mal o ano.")
f.para("E há o número que ninguém publica: quantas pessoas vão trabalhar na virada. Com 42 horas e dois descansos, hotéis, restaurantes e hospitais precisam de mais gente em rodízio. O salário sobe, a semana encolhe, o clima esquenta — e o país, de branco, faz um desejo para 2027.")
f.para("E um detalhe prático da Mega: as cotas de bolão pela internet podem ser compradas até as 9h do dia 1º, duas horas antes do sorteio. Dividir o custo por dez divide também o prêmio por dez — a probabilidade de cada cota é a do jogo inteiro. Bolão bom é bolão com as regras escritas antes do sorteio, não depois.")
f.gloss('salário mínimo — el salario más bajo permitido por ley · jornada — las horas de trabajo de la semana · perspectiva — la estimación para los próximos meses · probabilidade — la probabilidad de que algo ocurra · posse — el inicio oficial de un cargo.')
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 654, fill=BOX)
p.text(bx + 22, 240, "O CAMINHO DOS NÚMEROS", 22, "sans", True, OLIVE)
steps = [
    ("1º JAN.", "O salário mínimo sobe para R$ 1.743."),
    ("42 h", "A jornada máxima, com dois descansos."),
    ("49% + 32%", "El Niño «forte» e «muito forte» até março."),
    ("51,79%", "Os votos do presidente reeleito no 2º turno."),
    ("5 JAN.", "A posse do presidente, na terça."),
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
p.text(MX, gy + 10, "EL NIÑO DE JANEIRO A MARÇO　(probabilidade, NOAA/CPC)", 26, "sans", True, OLIVE)
bw_ = 2 * CW + GUT
bx1 = MX
p.rect(bx1, gy + 28, bw_, 322, fill=BOX)
p.text(bx1 + 22, gy + 68, "DE CADA 100 CENÁRIOS", 21, "sans", True, INK)
sal = [("Forte", 49), ("Muito forte", 32)]
yy = gy + 100
for lab, v in sal:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 7, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 7, yy + 24, f"{v}%", 20.5, "serif", False, INK)
    yy += 44
p.para(bx1 + 22, gy + 248, "49% «forte» mais 32% «muito forte» somam 81% — o resto são outros cenários do trimestre.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx1 + 22, gy + 322 - 12, "Fonte: NOAA/CPC, perspectiva de janeiro a março de 2027; INMET/CPTEC-INPE/Funceme.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, 322, fill=BOX)
p.text(bx2 + 22, gy + 68, "O QUE OS NÚMEROS DIZEM", 21, "sans", True, INK)
doms = [
    "Dizem — o trimestre deve ser mais quente do que a média.",
    "Dizem — o salário sobe cerca de 7,5% no dia 1º.",
    "Não dizem — se vai chover na virada do dia 31.",
    "Não dizem — quem vai ganhar a Mega da Virada.",
]
yy = gy + 100
for t in doms:
    p.text(bx2 + 22, yy + 24, t, 20, "serif", False, INK)
    yy += 40
p.para(bx2 + 22, gy + 322 - 34, "Fontes: governo federal · EC 141/2026 · INMET/NOAA — regras e perspectivas.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, 'Las respuestas están en la página 8', 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LER OS GRÁFICOS", 25)
e.bridge('Mira los dos cuadros de arriba y elige la respuesta correcta.')
e.ex("B2", 'Opción múltiple', "B", 'El Niño «fuerte» tiene un 49 % de probabilidad.',
     "O El Niño «forte» tem probabilidade de... A. 32% · B. 49% · C. 81%", size=17, gap=0)
e.ex("B2", 'Opción múltiple', "A", '49 % más 32 % suman 81 %.',
     "49% mais 32% somam... A. 81% · B. 100% · C. 17%", size=17, gap=0)
e.ex("B2", 'Opción múltiple', "A", 'El salario mínimo sube a R$ 1743 el 1 de enero.',
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=17, gap=0)
e.ex("B2", 'Opción múltiple', "B", 'La diferencia entre el 49 % y el 32 % es de 17 puntos.',
     "A diferença entre 49% e 32% é de... A. 81 pontos · B. 17 pontos · C. 32 pontos", size=17, gap=0)
e.ex("B2", 'Opción múltiple', "A", 'La jornada máxima es de 42 horas, desde el 16 de diciembre.',
     "A jornada máxima nova é de... A. 42 horas · B. 44 horas · C. 40 horas", size=17, gap=0)
e.ex("B2", 'Opción múltiple', "B", 'La sena: 1 entre 50 063 860.',
     "A chance de acertar os seis números é de 1 em... A. 50 mil · B. 50.063.860 · C. 1 bilhão", size=17, gap=0)
e.head("B　COMPREENSÃO", 25)
e.ex("B2", 'Opción múltiple', "A", 'La posesión del presidente es el martes, 5 de enero.',
     "A posse do presidente é... A. na terça, 5 de janeiro · B. no dia 1º · C. no dia 11", size=17, gap=0)
e.ex("B2", 'Opción múltiple', "A", 'El presidente reelegido tuvo el 51,79 % de los votos válidos.',
     "O presidente reeleito teve... A. 51,79% dos votos · B. 48,21% · C. 81%", size=17, gap=0)
e.ex("B2", 'Opción múltiple', "B", 'Si nadie acierta los seis, el premio baja a la quina: no se acumula.',
     "Se ninguém acertar os seis números, o prêmio... A. acumula · B. desce para a quina · C. some", size=17, gap=0)
e.ex("B2", 'Opción múltiple', "A", 'La perspectiva habla del trimestre, no de la lluvia del día 31.',
     "A perspectiva do clima diz... A. como deve ser o trimestre · B. se chove na virada · C. quem ganha a Mega", size=17, gap=0)
e.head("C　OS TEMPOS DO TEXTO", 25)
e.bridge('Completa con la forma correcta del verbo.')
e.ex("B2", 'Completar la frase', "é", 'ser en presente (ela): é',
     "A jornada máxima ___ (ser) de 42 horas.", instr='Completa', size=17, gap=0)
e.ex("B2", 'Completar la frase', "somam", 'somar en presente (eles): somam',
     "49% e 32% ___ (somar) 81%.", instr='Completa', size=17, gap=0)
e.ex("B2", 'Completar la frase', "sobem", 'subir en presente (eles): sobem',
     "Os benefícios do INSS ___ (subir) com o salário novo.", instr='Completa', size=17, gap=0)
e.ex("B2", 'Completar la frase', "desce", 'descer en presente (ele): desce',
     "Sem sena, o prêmio ___ (descer) para a quina.", instr='Completa', size=17, gap=0)
e.head("D　AS PALAVRAS DA PROVA", 25)
e.bridge('Usa las palabras del cuadro: salário · jornada · perspectiva · posse')
e.ex("B2", 'Completar la frase', "salário", 'salário mínimo = el salario más bajo permitido por ley',
     "O ___ mínimo sobe para R$ 1.743 no dia 1º.", instr='Completa', size=17, gap=0)
e.ex("B2", 'Completar la frase', "jornada", 'jornada = las horas de trabajo de la semana',
     "A ___ máxima é de 42 horas por semana.", instr='Completa', size=17, gap=0)
e.ex("B2", 'Completar la frase', "perspectiva", 'perspectiva = la estimación para los próximos meses',
     "A ___ do clima é para janeiro a março.", instr='Completa', size=17, gap=0)
e.ex("B2", 'Completar la frase', "posse", 'posse = el inicio oficial de un cargo',
     "A ___ do presidente é na terça, 5 de janeiro.", instr='Completa', size=17, gap=0)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-aprofundamento.svg")
print("P6 saved, exercises so far:", len(REG))
