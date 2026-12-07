# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　Культура", "A Lucerna", "A2 → B1 · A árvore do Ibirapuera acendeu　Дерево в парке Ибирапуэра зажглось")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("A árvore do Ibirapuera acendeu", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2 → B1")
f.para("A árvore do Ibirapuera tem 57 metros e mais de 200 mil LEDs: é a maior árvore de São Paulo. No sábado, 5, às 19h, a árvore acendeu entre os portões 9 e 10, com fogos de artifício. O tema de 2026 é «Vingadores: Doutor Destino», da Marvel — com visitação interna e um espaço de super-heróis. O filme estreia em 16 de dezembro.")
f.para("E a festa continua: tem espetáculo de luzes no lago e Papai Noel — e a temporada vai até 3 de janeiro de 2027. No Parque Villa-Lobos, a árvore tem 55 metros. E o Natal Iluminado da cidade abriu em 27 de novembro, na Praça da Sé, com uma árvore de 23 metros no Viaduto do Chá, uma pista de patinação na Praça do Patriarca e um túnel de luz no Viaduto Santa Ifigênia. A programação vai até 6 de janeiro de 2027.")
f.para("E o Advento continua: no domingo, 13, acende-se a terceira vela da coroa do Advento, a rosa, a cor da alegria. São três velas roxas e uma rosa: a primeira acendeu em 29 de novembro, a segunda, em 6 de dezembro, e a quarta acende em 20 de dezembro. O Natal é na sexta, 25 de dezembro.")
f.para("E o cinema brasileiro também é festa: na quinta, 3, estreou «Amadeo e o Hipotético Mundo Novo», uma animação brasileira em 2D, sem uso de inteligência artificial, com 104 minutos. Amadeo, um jovem africano, inventa a câmera fotográfica antes dos europeus, no Brasil escravocrata do século XIX. O filme passou pela 50ª Mostra de São Paulo — e a estreia mundial foi em junho, no Festival de Xangai.")
f.gloss("árvore — украшенное рождественское дерево · vela — свет Адвента · acender — зажечь свет · estreia — первый показ фильма · inventa — придумывает что-то новое.")
f.head("O NATAL E O CINEMA", 25)
f.para("Dezembro é o mês da luz e do cinema: no dia 5, a árvore; no dia 3, o filme «Amadeo». A luz cresce até o dia 25 — e o Réveillon do Rio já tem data: 31 de dezembro, em Copacabana, com 13 palcos e mais de 70 atrações.")
f.end_report()

# col 2: Honthorst Christmas painting (landscape -> 260x392 slice)
zx = COLX[2]
image(p, "natal.jpg", zx + 81, 200, 260, 392)
caption(p, zx, 200 + 392, CW,
        "«Поклонение Младенцу» Герарда ван Хонтхорста (1619–1620): свет Рождества в старой живописи — дерево в Ибирапуэре зажигает тот же свет в Сан-Паулу.",
        "Pintura: Gerard van Honthorst / Wikimedia Commons — Domínio público")

# col 3: calendar box + e você + words box (sequential)
ix = COLX[3]
semana = ["Dom 29 — o 1º domingo do Advento.",
          "Dom 6 — o 2º domingo do Advento.",
          "Dom 13 — o 3º domingo: a vela rosa.",
          "Dom 20 — o 4º domingo do Advento."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in semana) + 58
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "OS DOMINGOS DO ADVENTO", 24, "sans", True, OLIVE)
yy3 += 52
for t in semana:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E você? Qual é a sua luz de dezembro — a árvore, a vela ou o cinema? Escreva duas frases em português e mande para a redação."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　Расскажи о себе", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
ky3 = ey3 + eh + 26
kb = "a árvore · a vela · o Natal · «acender» — quatro palavras para dezembro."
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
p.text(MX, ey + 28, "EXERCÍCIOS　УПРАЖНЕНИЯ СО СТРАНИЦЫ 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на странице 8　Вопросы разных уровней перемешаны; ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Прочитай текст на странице 3 и выбери верный ответ.")
e.ex("A2", "Выбрать ответ", "A", "Дерево в Ибирапуэре — 57 метров, а в Вила-Лобос — 55.",
     "A árvore do Ibirapuera tem... A. 57 metros · B. 55 metros · C. 23 metros", size=20, gap=8)
e.ex("A2", "Выбрать ответ", "A", "Дерево зажглось в субботу, 5-го, в 19 часов.",
     "A árvore do Ibirapuera acendeu... A. no sábado, 5 · B. no domingo, 6 · C. na quarta, 30", size=20, gap=8)
e.ex("A2", "Выбрать ответ", "A", "Тема 2026 года — «Vingadores: Doutor Destino» от Marvel.",
     "O tema da árvore de 2026 é... A. «Vingadores: Doutor Destino» · B. «Duna» · C. «Amadeo»", size=20, gap=8)
e.ex("A2", "Выбрать ответ", "B", "Третья свеча, 13-го числа, розовая — цвет радости.",
     "A terceira vela do Advento é... A. roxa · B. rosa · C. branca", size=20, gap=8)
e.ex("B1", "Выбрать ответ", "B", "Рождество — в пятницу, 25 декабря.",
     "O Natal é... A. no domingo, 6 · B. na sexta, 25 de dezembro · C. no domingo, 20", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Используй слова из рамки.")
e.para("árvore · vela · acender · estreia · inventa · Natal", 17, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Дополнить предложения", "árvore", "árvore = украшенное рождественское дерево",
     "A ___ do Ibirapuera tem 57 metros.", instr="Заполни", size=20, gap=8)
e.ex("A2", "Дополнить предложения", "vela", "vela = свет Адвента",
     "No domingo, 13, acende-se a terceira ___.", instr="Заполни", size=20, gap=8)
e.ex("A2", "Дополнить предложения", "acender", "acender = зажечь свет",
     "No sábado, 5, vamos ver a árvore ___ .", instr="Заполни", size=20, gap=8)
e.ex("A2", "Дополнить предложения", "estreia", "estreia = первый показ фильма",
     "A ___ do filme «Amadeo» foi na quinta, 3.", instr="Заполни", size=20, gap=8)
e.ex("A2", "Дополнить предложения", "inventa", "inventa = придумывает что-то новое",
     "Amadeo ___ a câmera fotográfica no Brasil do século XIX.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "Natal", "Natal = праздник 25 декабря",
     "O ___ é na sexta, 25 de dezembro.", instr="Заполни", size=20, gap=8)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("Дополни глаголом в прошедшем времени (pretérito perfeito).")
e.ex("B1", "Дополнить предложения", "acendeu", "зажигать в прошедшем времени: она — acendeu",
     "A árvore ___ (acender) no sábado, 5, às 19h.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "abriu", "открывать в прошедшем времени (он): abriu",
     "O Natal Iluminado ___ (abrir) em 27 de novembro.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "estreou", "выходить на экраны в прошедшем времени (он): estreou",
     "O filme «Amadeo» ___ (estrear) na quinta, 3.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "acendeu", "зажигать в прошедшем времени: она — acendeu",
     "A primeira vela ___ (acender) em 29 de novembro.", instr="Заполни", size=20, gap=8)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("Поставь слова в правильном порядке.")
e.ex("B1", "Составить предложения", "A árvore acendeu no sábado.", "подлежащее + глагол + время",
     "a árvore / acendeu / no sábado → ___", instr="Составить предложения", size=20, gap=8)
e.ex("A2", "Составить предложения", "A terceira vela é rosa.", "подлежащее + глагол + прилагательное",
     "a terceira vela / é / rosa → ___", instr="Составить предложения", size=20, gap=8)
e.ex("B1", "Составить предложения", "O Natal é na sexta, 25 de dezembro.", "подлежащее + глагол + время",
     "o natal / é / na sexta, 25 de dezembro → ___", instr="Составить предложения", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE　Спорт", "A Lucerna", "NÍVEL B1 · A rodada 38 e a Fórmula 1　38-й тур и Формула-1")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Quarta, 2: dez jogos, uma taça e duas vagas no Z-4", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("Na quarta, 2, às 21h30, dez jogos começaram ao mesmo tempo — e a última rodada do Brasileirão decidiu quem cai. No Maracanã, Flamengo 0 × 0 Chapecoense: o campeão recebeu a taça do décimo título, com 82 pontos. No Nubank Parque, Palmeiras 1 × 1 Coritiba. E a briga foi feia: Chapecoense, com 25 pontos, e Remo, com 32, já tinham caído — e duas vagas ainda estavam abertas.")
f.para("A rodada decidiu nos minutos finais. O Grêmio venceu o Mirassol por 1 a 0, com gol de Gustavo Martins, e ficou na Série A, com 44 pontos — os mesmos do Mirassol, que também escapou. O Internacional perdeu de virada para o Cruzeiro por 3 a 2 e caiu, com 41 pontos; o Botafogo levou 4 a 0 do Santos e caiu, com 43. Os quatro rebaixados de 2026: Chapecoense, Remo, Botafogo e Internacional.")
f.para("E no domingo, 6, às 10h, a Fórmula 1 fechou a temporada em Abu Dhabi, no circuito de Yas Marina. O título já tinha dono: Kimi Antonelli, da Mercedes, foi campeão no México e venceu o GP do Catar no domingo, 29. O resultado: Max Verstappen, da Red Bull, venceu a corrida, com Oscar Piastri, da McLaren, em segundo e Kimi Antonelli em terceiro. Gabriel Bortoleto abandonou a prova. A Haas ficou com o 7º lugar, com 32 pontos contra 29 da Audi, e George Russell, da Mercedes, ficou com o 3º lugar entre os pilotos, com 294 pontos.")
f.para("E a semana é das decisões: no sábado, 28, o Palmeiras conquistou o tetra da Libertadores em Montevidéu, com o gol de Sosa aos 52 minutos. No domingo, 29, Flamengo e Coritiba empataram por 2 a 2, na rodada 37. E no domingo, 6, às 16h, Grêmio × Palmeiras decidiram a Copa do Brasil, no Mané Garrincha. O Palmeiras venceu por 2 a 1 — Flaco López, de pênalti, e Jhon Arias — e é o pentacampeão.")
f.gloss("cair — вылететь в Серию B · rebaixamento — вылет в Серию B · rodada — матчи одной недели чемпионата · piloto — тот, кто управляет машиной Формулы-1 · taça — трофей чемпиона.")
f.end_report()

# col 3: data box + e você (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Flamengo, 82 pontos — o campeão, com o décimo título. Palmeiras, 75 pontos — atrás do campeão. Palmeiras 1 × 0 Estudiantes — o tetra da Libertadores. Bortoleto, 15 pontos — 14º no campeonato. Haas 32 × Audi 29 — o 7º lugar é da Haas.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "E você? O que você achou da queda do Internacional e do Botafogo? Escreva duas frases em português e mande para a redação."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E VOCÊ?　Расскажи о себе", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1120
p.text(MX, ty, "A SEMANA DO FUTEBOL", 26, "sans", True, OLIVE)
rows = [
    ("Sáb 28.11", "Libertadores", "Palmeiras 1 × 0 Estudiantes — o tetra, em Montevidéu"),
    ("Dom 29.11", "Brasileirão", "Flamengo 2 × 2 Coritiba (rodada 37)"),
    ("Qua 02.12", "Brasileirão", "Rodada 38: Grêmio 1 × 0 Mirassol; Cruzeiro 3 × 2 Internacional; Santos 4 × 0 Botafogo"),
    ("Qua 02.12", "Brasileirão", "A festa do título no Maracanã: Flamengo 0 × 0 Chapecoense — 82 pontos"),
    ("Sex 04.12", "Fórmula 1", "Treinos em Abu Dhabi"),
    ("Sáb 05.12", "Fórmula 1", "Classificação em Abu Dhabi, às 11h"),
    ("Dom 06.12", "Fórmula 1", "GP de Abu Dhabi, às 10h — Verstappen vence; Piastri em 2º, Antonelli em 3º"),
    ("Dom 06.12", "Copa do Brasil", "Grêmio 1 × 2 Palmeiras — o penta, no Mané Garrincha"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Nota: esta edição fechou em 30 de novembro. Os jogos de 6 de dezembro já aconteceram — os resultados entraram na revisão final desta edição."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1640
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　УПРАЖНЕНИЯ СО СТРАНИЦЫ 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на странице 8　Вопросы разных уровней перемешаны; ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Прочитай текст на странице 4 и выбери верный ответ.")
e.ex("B1", "Выбрать ответ", "A", "38-й тур — в среду, 2-го, в 21:30.",
     "A rodada 38 é... A. na quarta, 2 · B. no domingo, 6 · C. no domingo, 27", size=20, gap=8)
e.ex("B1", "Выбрать ответ", "A", "Гол забил Соса, на 52-й минуте.",
     "A final da Libertadores, no sábado, 28, terminou... A. 1 a 0 para o Palmeiras · B. 2 a 0 · C. 0 a 0", size=20, gap=8)
e.ex("B1", "Выбрать ответ", "A", "Праздник чемпионства — на «Маракане».",
     "O Flamengo recebe a taça... A. no Maracanã · B. no Mané Garrincha · C. no Centenário", size=20, gap=8)
e.ex("B1", "Выбрать ответ", "A", "«Шапекоэнсе» с 25 очками и «Ремо» с 32 уже вылетели.",
     "Quem já caiu para a Série B? A. Chapecoense e Remo · B. Internacional e Grêmio · C. Botafogo e Mirassol", size=20, gap=8)
e.ex("B1", "Выбрать ответ", "A", "Гран-при Абу-Даби — в воскресенье, 6-го, в 10 часов.",
     "O GP de Abu Dhabi é... A. no domingo, 6, às 10h · B. no sábado, 5 · C. na quarta, 2", size=20, gap=8)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "Сопоставить слова",
            ["o rebaixamento", "a rodada", "o piloto", "a taça"],
            ["os jogos de uma semana do campeonato",
             "a queda para a Série B",
             "o troféu do campeão",
             "quem dirige o carro de Fórmula 1"],
            ["b", "a", "d", "c"],
            ["rebaixamento = вылет в Серию B (b)", "rodada = матчи одной недели чемпионата (a)", "piloto = тот, кто управляет машиной Формулы-1 (d)", "taça = трофей чемпиона (c)"],
            instr="Подбери пары")
e.head("C　COMPARATIVOS", 25)
e.bridge("Дополни правильной формой сравнительной степени.")
e.ex("B1", "Дополнить предложения", "mais", "82 больше, чем 75: mais",
     "82 pontos são ___ do que 75 pontos. (mais / menos)", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "menos", "25 меньше, чем 41: menos",
     "25 pontos são ___ do que 41 pontos. (mais / menos)", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "mais", "57 больше, чем 55: mais",
     "57 metros são ___ do que 55 metros. (mais / menos)", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "menos", "15 меньше, чем 32: menos",
     "15 pontos são ___ do que 32 pontos. (mais / menos)", instr="Заполни", size=20, gap=8)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("Дополни глаголом в прошедшем времени (pretérito perfeito).")
e.ex("B1", "Дополнить предложения", "venceu", "побеждать в прошедшем времени (он): venceu",
     "O Palmeiras ___ (vencer) o Estudiantes por 1 a 0.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "marcou", "забивать в прошедшем времени (он): marcou",
     "Sosa ___ (marcar) aos 52 minutos.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "empataram", "играть вничью в прошедшем времени (они): empataram",
     "Flamengo e Coritiba ___ (empatar) por 2 a 2.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "venceu", "побеждать в прошедшем времени (он): venceu",
     "Antonelli ___ (vencer) o GP do Catar.", instr="Заполни", size=20, gap=8)
e.ex("B1", "Дополнить предложения", "terminou", "заканчивать в прошедшем времени (он): terminou",
     "Bortoleto ___ (terminar) em 10º no Catar.", instr="Заполни", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
