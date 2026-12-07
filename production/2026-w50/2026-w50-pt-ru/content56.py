# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JOVENS (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JOVENS　Молодёжь", "A Lucerna", "NÍVEL B1 · A Fuvest e a CCXP　Fuvest и CCXP")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Fuvest: a segunda fase é no domingo e na segunda", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("No domingo, 6, a final e a Fuvest no mesmo dia: a decisão da Copa do Brasil, no Mané Garrincha — e a segunda fase da Fuvest, o vestibular da USP. No domingo, 6, os candidatos fazem 10 questões discursivas de português e a redação, que valem 100 pontos; na segunda, 7, são 12 questões das matérias específicas, que também valem 100 pontos. Os portões abrem às 12h e fecham às 13h; a prova dura 4 horas. Os enunciados saem às 18h de cada dia. O tema da redação foi «O ser humano é mortal, mas suas criações, nem sempre» — ou, à escolha do candidato, uma narrativa em primeira pessoa sobre G.H., de «A paixão segundo G.H.», de Clarice Lispector.")
f.para("São cerca de 31,7 mil convocados para a segunda fase. A primeira fase foi no dia 1º de novembro, com 80 questões de múltipla escolha. Os locais saíram em 20 de novembro — e o local da segunda fase pode ser diferente do da primeira. As provas de competências específicas — Música, Artes Visuais e Artes Cênicas — são de 8 a 11 de dezembro. A primeira chamada sai em 26 de janeiro de 2027. E tem novidade: Fortaleza, no Ceará, é cidade de prova pela primeira vez.")
f.para("E a Unesp também decide a semana: na segunda, 7, saiu o resultado da primeira fase e os locais da segunda fase — a consulta é individual, na Área do Candidato da Vunesp, com CPF e senha; não há lista pública. A segunda fase é no domingo, 13, e na segunda, 14, com 36 questões discursivas e a redação, nas mesmas 35 cidades da primeira fase. São 65.706 candidatos para 5.850 vagas — e Medicina foi ampliada de 90 para 105 vagas. O resultado final sai em 27 de janeiro de 2027.")
f.para("E o fim de semana foi geek: a CCXP26, o maior festival de cultura pop do Brasil, foi de quinta, 3, a domingo, 6, no São Paulo Expo. Teve Elijah Wood e Christopher Lloyd, o painel dos 25 anos de «O Senhor dos Anéis» na sexta, 4, Samuel L. Jackson no sábado, 5 — Sylvester Stallone cancelou a viagem na véspera, por causa das gravações da quinta temporada de «Tulsa King», e mandou um recado em vídeo — e Marta, com o painel da Copa do Mundo Feminina, no domingo, 6. O sábado teve ingressos esgotados. No domingo, o encerramento trouxe o painel da nova série de «Harry Potter», da HBO Max, com Nick Frost e Daniel Rigby, a prévia da terceira temporada de «Percy Jackson e os Olimpianos» e o show de Emicida com a Crunchyroll. A CCXP26 reuniu 300 mil pessoas — e a edição de 2027 já tem data: de 2 a 5 de dezembro.")
f.para("E o Spotify Wrapped 2026? Saiu na quarta, 2 de dezembro — a data oficial, enfim. No mundo, o artista mais ouvido foi Bad Bunny, pela quinta vez; a música mais ouvida foi «End of Beginning», de Djo. No Brasil, o artista mais ouvido foi MC Ryan SP. A contagem cobre de 1º de janeiro a 15 de novembro — o que você ouve depois disso não entra.")
f.box("O PLANO DA FUVEST", [
    ("1. Confira o seu local de prova antes do domingo", "serif", False, INK, 21, 1.36),
    ("2. Leve documento com foto e caneta preta", "serif", False, INK, 21, 1.36),
    ("3. Chegue cedo: os portões fecham às 13h", "serif", False, INK, 21, 1.36),
    ("4. No domingo, é português e redação", "serif", False, INK, 21, 1.36),
    ("5. Na segunda, são as matérias específicas", "serif", False, INK, 21, 1.36),
])
f.gloss("vestibular — экзамен для поступления в университет · redação — текст-рассуждение · convocado — кандидат, прошедший в следующий этап · vaga — место в университете · chamada — список поступивших.")
f.end_report()

# col 3: facts + e você + estudo.jpg (sequential)
ix = COLX[3]
facts = ["A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.",
         "A Unesp tem 65.706 candidatos para 5.850 vagas.",
         "A CCXP26 foi de quinta, 3, a domingo, 6."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "OS JOVENS EM NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E você? Você fez a Fuvest no domingo — ou foi à CCXP? Escreva duas frases em português."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　Расскажи о себе", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "estudo.jpg", ix, iy3, CW, 280)
caption(p, ix, iy3 + 280, CW,
        "Студенты в библиотеке: в воскресенье, 6-го, — второй этап Fuvest: португальский и сочинение.",
        "Foto: Gary Todd / Wikimedia Commons — CC0")
print("P5 col3 ends", iy3 + 280 + 110)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　УПРАЖНЕНИЯ СО СТРАНИЦЫ 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на странице 8　Вопросы разных уровней перемешаны; ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Прочитай текст на странице 5 и выбери верный ответ.")
e.ex("B1", "Выбрать ответ", "A", "Второй этап — в воскресенье, 6-го, и в понедельник, 7-го.",
     "A segunda fase da Fuvest é... A. no domingo, 6, e na segunda, 7 · B. no sábado, 5 · C. em janeiro", size=20, gap=8)
e.ex("B1", "Выбрать ответ", "B", "В воскресенье — 10 вопросов по португальскому и сочинение.",
     "No domingo, 6, os candidatos fazem... A. 12 questões específicas · B. 10 questões de português e a redação · C. 80 questões", size=20, gap=8)
e.ex("B1", "Выбрать ответ", "A", "В Unesp — 65.706 кандидатов на 5.850 мест.",
     "A Unesp tem... A. 65.706 candidatos para 5.850 vagas · B. 31,7 mil candidatos · C. 80 vagas", size=20, gap=8)
e.ex("B1", "Выбрать ответ", "A", "CCXP26 проходил с четверга, 3-го, по воскресенье, 6-е.",
     "A CCXP26 foi... A. de quinta, 3, a domingo, 6 · B. só no sábado · C. em janeiro", size=20, gap=8)
e.ex("B1", "Выбрать ответ", "A", "У Wrapped 2026 есть официальная дата: 2 декабря.",
     "O Spotify Wrapped 2026... A. já tem data oficial: 2 de dezembro · B. ainda não tem data oficial · C. saiu em novembro", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Используй слова из рамки.")
e.para("vestibular · redação · convocados · vagas · chamada · portões", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Дополнить предложения", "vestibular", "vestibular = экзамен для поступления в университет",
     "A Fuvest é o ___ da USP.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "redação", "redação = текст-рассуждение",
     "No domingo, os candidatos fazem a ___.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "convocados", "convocado = кандидат, прошедший в следующий этап",
     "São cerca de 31,7 mil ___ para a segunda fase.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "vagas", "vaga = место в университете",
     "A Unesp tem 5.850 ___ para 65.706 candidatos.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "chamada", "chamada = список поступивших",
     "A primeira ___ sai em 26 de janeiro de 2027.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "portões", "portão = вход в место проведения экзамена",
     "Os ___ fecham às 13h.", instr="Заполни", size=20, gap=8)
e.head("C　O FUTURO DO PRESENTE", 25)
e.bridge("Дополни глаголом в будущем времени (futuro do presente).")
e.ex("B1", "Дополнить предложения", "começará", "начинать в будущем времени: começará",
     "A prova ___ (começar) às 13h.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "farão", "делать в будущем времени (они): farão",
     "Os candidatos ___ (fazer) a redação no domingo.", instr="Заполни", size=20, gap=8)
e.ex("B2", "Дополнить предложения", "sairá", "выходить в будущем времени: sairá",
     "A primeira chamada ___ (sair) no dia 26 de janeiro.", instr="Заполни", size=20, gap=8)
e.ex("B2", "Дополнить предложения", "sairá", "выходить в будущем времени: sairá",
     "O resultado final da Unesp ___ (sair) em 27 de janeiro de 2027.", instr="Заполни", size=20, gap=8)
e.head("D　VERDADEIRO OU FALSO?", 25)
e.ex("B1", "Верно или неверно", "Verdadeiro", "Верно: второй этап — два дня экзаменов.",
     "A segunda fase da Fuvest tem dois dias de prova. Verdadeiro ou falso?", instr="Верно или неверно?", size=20, gap=8)
e.ex("B1", "Верно или неверно", "Verdadeiro", "Верно: Wrapped 2026 вышел 2 декабря.",
     "O Spotify já anunciou a data oficial do Wrapped 2026. Verdadeiro ou falso?", instr="Верно или неверно?", size=20, gap=8)
e.ex("B2", "Верно или неверно", "Falso", "Неверно: CCXP26 проходил с четверга, 3-го, по воскресенье, 6-е.",
     "A CCXP26 foi só no sábado, 5. Verdadeiro ou falso?", instr="Верно или неверно?", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jovens.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APROFUNDAMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APROFUNDAMENTO　Подробнее", "A Lucerna", "NÍVEL B2 · O mínimo de 2027, em números　Минимальная зарплата 2027 года в цифрах")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("O mínimo de 2027: de R$ 1.621 a R$ 1.741", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B2")
f.para("O projeto de Orçamento de 2027 prevê o salário mínimo em R$ 1.741 a partir de 1º de janeiro de 2027: R$ 120 a mais do que os atuais R$ 1.621 — um aumento de 7,4%. A conta multiplica os dois índices: R$ 1.621 × 1,0493 × 1,023 = R$ 1.740,04, que arredonda para cima, para R$ 1.741. Mas atenção: o mínimo previsto é de R$ 1.741 — o valor oficial só sai por decreto, normalmente em dezembro.")
f.para("E o número ainda pode mudar: o INPC de novembro é o último dado que entra na conta — e o decreto oficial ainda não saiu. O projeto foi enviado ao Congresso em 31 de agosto de 2026. Até o decreto, R$ 1.741 é previsão, não fato.")
f.para("O que R$ 120 a mais significam? Para quem ganha o mínimo, é o reajuste do ano: o salário acompanha a inflação e o crescimento do país. E o mínimo puxa outros valores: aposentadorias, benefícios e o piso de várias categorias. Por isso, todo dezembro, o país olha para o mesmo número.")
f.para("E dezembro também é o mês do 13º: a segunda parcela vem até a sexta, 18 — e é nela que caem os descontos de INSS e de Imposto de Renda. Quem ganha até R$ 5 mil por mês, em regra, não sofre retenção de Imposto de Renda sobre o 13º. O mínimo e o 13º: dois números que decidem o fim de ano de milhões de brasileiros.")
f.gloss("mínimo — самая низкая зарплата, которую разрешает закон · previsão — ожидаемое число, пока неофициальное · decreto — официальное распоряжение правительства · reajuste — повышение зарплаты · inflação — общий рост цен.")
f.end_report()

# col 3: timeline + ler os números (sequential, measured)
bx = COLX[3]
p.rect(bx, 200, CW, 654, fill=BOX)
p.text(bx + 22, 240, "O CAMINHO ATÉ O NÚMERO", 22, "sans", True, OLIVE)
steps = [
    ("31 AGO.", "O projeto de Orçamento vai ao Congresso."),
    ("4,93%", "O INPC previsto para a conta."),
    ("2,3%", "O PIB de 2025, que entra na conta."),
    ("R$ 120", "O aumento: de R$ 1.621 a R$ 1.741."),
    ("7,4%", "O aumento, em porcentagem."),
    ("DEZ.", "O decreto oficial sai em dezembro."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    sy3 = p.para(bx + 164, sy3 + 21, t, 21, "serif", False, INK, CW - 186, 1.4) + 16
by3 = 866
bb = ("Diante de um número, faça três perguntas: quem prevê? Quando? "
      "É previsão ou fato? Sem essas respostas, um número diz pouco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LER OS NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

# ---- charts: o mínimo, em números + o que os números dizem ----
gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "O MÍNIMO, EM NÚMEROS　(projeto de Orçamento 2027)", 26, "sans", True, OLIVE)
bw_ = 2 * CW + GUT
# left box: 2026 vs 2027 previsto (scale 0.22 px per real)
bx1 = MX
p.rect(bx1, gy + 28, bw_, 322, fill=BOX)
p.text(bx1 + 22, gy + 68, "DE R$ 1.621 A R$ 1.741", 21, "sans", True, INK)
sal = [("2026", 1621), ("2027", 1741)]
yy = gy + 100
for lab, v in sal:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 0.22, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 0.22, yy + 24, f"R$ {v:,}".replace(",", "."), 20.5, "serif", False, INK)
    yy += 44
p.para(bx1 + 22, gy + 248, "De R$ 1.621 a R$ 1.741: R$ 120 a mais, +7,4%. O valor de 2027 é previsto — o oficial sai por decreto.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx1 + 22, gy + 322 - 12, "Fonte: projeto de Orçamento de 2027 (PLN 24/2026), enviado em 31 de agosto de 2026.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
# right box: o que os números dizem
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, 322, fill=BOX)
p.text(bx2 + 22, gy + 68, "O QUE OS NÚMEROS DIZEM", 21, "sans", True, INK)
doms = [
    "Dizem — o mínimo previsto para 2027.",
    "Dizem — o aumento de R$ 120, ou 7,4%.",
    "Não dizem — qual será o valor oficial.",
    "Não dizem — o que o decreto vai decidir.",
]
yy = gy + 100
for t in doms:
    p.text(bx2 + 22, yy + 24, t, 20, "serif", False, INK)
    yy += 40
p.para(bx2 + 22, gy + 322 - 34, "Fonte: projeto de Orçamento de 2027 — o valor oficial sai por decreto, em dezembro.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

# ---- P6 exercises ----
ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　УПРАЖНЕНИЯ СО СТРАНИЦЫ 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на странице 8　Вопросы разных уровней перемешаны; ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LER OS GRÁFICOS", 25)
e.bridge("Посмотри на две таблицы выше и выбери верный ответ.")
e.ex("B2", "Выбрать ответ", "B", "В 2026 году минимум — R$ 1.621.",
     "O salário mínimo de 2026 é... A. R$ 1.741 · B. R$ 1.621 · C. R$ 1.500", size=17, gap=0)
e.ex("B2", "Выбрать ответ", "B", "Проект предусматривает R$ 1.741 — пока неофициально.",
     "O salário mínimo previsto para 2027 é... A. R$ 1.621 · B. R$ 1.741 · C. R$ 1.861", size=17, gap=0)
e.ex("B2", "Выбрать ответ", "A", "Повышение — R$ 120.",
     "O aumento é de... A. R$ 120 · B. R$ 200 · C. R$ 12", size=17, gap=0)
e.ex("B2", "Выбрать ответ", "B", "Повышение в процентах — 7,4%.",
     "O aumento, em porcentagem, é de... A. 4,93% · B. 7,4% · C. 2,3%", size=17, gap=0)
e.ex("B2", "Выбрать ответ", "B", "Прогнозируемый INPC — 4,93%.",
     "O INPC previsto é de... A. 2,3% · B. 4,93% · C. 7,4%", size=17, gap=0)
e.ex("B2", "Выбрать ответ", "A", "Проект был отправлен 31 августа 2026 года.",
     "O projeto de Orçamento foi enviado... A. em 31 de agosto de 2026 · B. em 31 de dezembro · C. em 1º de janeiro", size=17, gap=0)
e.head("B　COMPREENSÃO", 25)
e.ex("B2", "Выбрать ответ", "A", "Официальная сумма выйдет указом в декабре.",
     "O valor oficial do mínimo sai... A. por decreto, em dezembro · B. por votação, em janeiro · C. pelo Congresso, em agosto", size=17, gap=0)
e.ex("B2", "Выбрать ответ", "A", "Минимум тянет за собой пенсии и пособия.",
     "O mínimo puxa outros valores, como... A. aposentadorias e benefícios · B. só o preço do cinema · C. só o dólar", size=17, gap=0)
e.ex("B2", "Выбрать ответ", "A", "Кто зарабатывает до R$ 5 тыс., с 13-й зарплаты, как правило, не удерживают подоходный налог.",
     "Quem ganha até R$ 5 mil por mês... A. não sofre retenção de IR sobre o 13º, em regra · B. paga mais imposto · C. não recebe o 13º", size=17, gap=0)
e.ex("B2", "Выбрать ответ", "A", "Вторая часть 13-й зарплаты придёт до пятницы, 18-го.",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 25", size=17, gap=0)
e.head("C　OS TEMPOS DO TEXTO", 25)
e.bridge("Дополни правильной формой глагола.")
e.ex("B2", "Дополнить предложения", "prevê", "предусматривать в настоящем времени: prevê",
     "O projeto ___ (prever) o mínimo em R$ 1.741.", instr="Заполни", size=17, gap=0)
e.ex("B2", "Дополнить предложения", "sai", "выходить в настоящем времени: sai",
     "O valor oficial ___ (sair) por decreto.", instr="Заполни", size=17, gap=0)
e.ex("B2", "Дополнить предложения", "acompanha", "сопровождать в настоящем времени: acompanha",
     "O salário ___ (acompanhar) a inflação.", instr="Заполни", size=17, gap=0)
e.ex("B2", "Дополнить предложения", "decidem", "решать в настоящем времени (они): decidem",
     "Os números ___ (decidir) o fim de ano de milhões de brasileiros.", instr="Заполни", size=17, gap=0)
e.head("D　AS PALAVRAS DA PROVA", 25)
e.bridge("Используй слова из рамки: mínimo · previsão · decreto · reajuste")
e.ex("B2", "Дополнить предложения", "previsão", "previsão = ожидаемое число",
     "O projeto traz a ___ do mínimo de 2027.", instr="Заполни", size=17, gap=0)
e.ex("B2", "Дополнить предложения", "mínimo", "mínimo = самая низкая зарплата, которую разрешает закон",
     "O ___ de 2027 é R$ 1.741, segundo o projeto.", instr="Заполни", size=17, gap=0)
e.ex("B2", "Дополнить предложения", "decreto", "decreto = официальное распоряжение правительства",
     "O valor oficial só sai por ___.", instr="Заполни", size=17, gap=0)
e.ex("B2", "Дополнить предложения", "reajuste", "reajuste = повышение зарплаты",
     "O ___ do ano é de R$ 120.", instr="Заполни", size=17, gap=0)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-aprofundamento.svg")
print("P6 saved, exercises so far:", len(REG))
