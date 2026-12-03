# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA", "A Lucerna", "A2 → B1 · A árvore do Ibirapuera acendeu")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("A árvore do Ibirapuera acendeu", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2 → B1")
f.para("A árvore do Ibirapuera tem 57 metros e mais de 200 mil LEDs: é a maior árvore de São Paulo. No sábado, 5, às 19h, a árvore acendeu entre os portões 9 e 10, com fogos de artifício. O tema de 2026 é «Vingadores: Doutor Destino», da Marvel — com visitação interna e um espaço de super-heróis. O filme estreia em 17 de dezembro.")
f.para("E a festa continua: tem espetáculo de luzes no lago e Papai Noel — e a temporada vai até 3 de janeiro de 2027. No Parque Villa-Lobos, a árvore tem 55 metros. E o Natal Iluminado da cidade abriu em 27 de novembro, na Praça da Sé, com uma árvore de 23 metros no Viaduto do Chá, uma pista de patinação na Praça do Patriarca e um túnel de luz no Viaduto Santa Ifigênia. A programação vai até 6 de janeiro de 2027.")
f.para("E o Advento continua: no domingo, 13, acende-se a terceira vela da coroa do Advento, a rosa, a cor da alegria. São três velas roxas e uma rosa: a primeira acendeu em 29 de novembro, a segunda, em 6 de dezembro, e a quarta acende em 20 de dezembro. O Natal é na sexta, 25 de dezembro.")
f.para("E o cinema brasileiro também é festa: na quinta, 3, estreou «Amadeo e o Hipotético Mundo Novo», uma animação brasileira em 2D, sem uso de inteligência artificial, com 104 minutos. Amadeo, um jovem africano, inventa a câmera fotográfica antes dos europeus, no Brasil escravocrata do século XIX. O filme passou pela 50ª Mostra de São Paulo — e a estreia mundial foi em junho, no Festival de Xangai.")
f.gloss("árvore — der geschmückte Weihnachtsbaum · vela — das Adventslicht · acender — anzünden · estreia — die erste Aufführung eines Films · inventa — erschafft etwas Neues.")
f.head("O NATAL E O CINEMA", 25)
f.para("Dezembro é o mês da luz e do cinema: no dia 5, a árvore; no dia 3, o filme «Amadeo». A luz cresce até o dia 25 — e o Réveillon do Rio já tem data: 31 de dezembro, em Copacabana, com 13 palcos e mais de 70 atrações.")
f.end_report()

# col 2: Honthorst Christmas painting (landscape -> 260x392 slice)
zx = COLX[2]
image(p, "natal.jpg", zx + 81, 200, 260, 392)
caption(p, zx, 200 + 392, CW,
        "«A Adoração do Menino», de Gerard van Honthorst (1619–1620): a luz do Natal na pintura antiga — a árvore do Ibirapuera acende a mesma luz em São Paulo.",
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
etvous = "E você? Qual é a sua luz de dezembro — a árvore, a vela ou o cinema? Schreiben Sie zwei Sätze auf Portugiesisch und schicken Sie sie an die Redaktion."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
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
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Die Antworten stehen auf Seite 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Lesen Sie den Text auf Seite 3 und wählen Sie die richtige Antwort.")
e.ex("A2", "Multiple Choice", "A", "Der im Ibirapuera ist 57 Meter hoch; der im Villa-Lobos 55.",
     "A árvore do Ibirapuera tem... A. 57 metros · B. 55 metros · C. 23 metros", size=20, gap=8)
e.ex("A2", "Multiple Choice", "A", "Der Baum wurde am Samstag, 5., um 19.00 Uhr angezündet.",
     "A árvore do Ibirapuera acendeu... A. no sábado, 5 · B. no domingo, 6 · C. na quarta, 30", size=20, gap=8)
e.ex("A2", "Multiple Choice", "A", "Das Thema 2026 ist «Vingadores: Doutor Destino», von Marvel.",
     "O tema da árvore de 2026 é... A. «Vingadores: Doutor Destino» · B. «Duna» · C. «Amadeo»", size=20, gap=8)
e.ex("A2", "Multiple Choice", "B", "Die dritte Kerze, am 13., ist rosa, die Farbe der Freude.",
     "A terceira vela do Advento é... A. roxa · B. rosa · C. branca", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Weihnachten ist am Freitag, 25. Dezember.",
     "O Natal é... A. no domingo, 6 · B. na sexta, 25 de dezembro · C. no domingo, 20", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Verwenden Sie die Wörter aus dem Kasten.")
e.para("árvore · vela · acender · estreia · inventa · Natal", 17, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Sätze vervollständigen", "árvore", "árvore = der geschmückte Weihnachtsbaum",
     "A ___ do Ibirapuera tem 57 metros.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "vela", "vela = das Adventslicht",
     "No domingo, 13, acende-se a terceira ___.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "acender", "acender = anzünden",
     "No sábado, 5, vamos ver a árvore ___ .", instr="Ergänzen Sie", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "estreia", "estreia = die erste Aufführung eines Films",
     "A ___ do filme «Amadeo» foi na quinta, 3.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "inventa", "inventa = erschafft etwas Neues",
     "Amadeo ___ a câmera fotográfica no Brasil do século XIX.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "Natal", "Natal = das Fest am 25. Dezember",
     "O ___ é na sexta, 25 de dezembro.", instr="Ergänzen Sie", size=20, gap=8)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("Ergänzen Sie das Verb in der Vergangenheit (pretérito perfeito).")
e.ex("B1", "Sätze vervollständigen", "acendeu", "acender, Vergangenheit, ela-Form: acendeu",
     "A árvore ___ (acender) no sábado, 5, às 19h.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "abriu", "abrir, Vergangenheit, ele-Form: abriu",
     "O Natal Iluminado ___ (abrir) em 27 de novembro.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "estreou", "estrear, Vergangenheit, ele-Form: estreou",
     "O filme «Amadeo» ___ (estrear) na quinta, 3.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "acendeu", "acender, Vergangenheit, ela-Form: acendeu",
     "A primeira vela ___ (acender) em 29 de novembro.", instr="Ergänzen Sie", size=20, gap=8)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("Bringen Sie die Wörter in die richtige Reihenfolge.")
e.ex("B1", "Satzbildung", "A árvore acendeu no sábado.", "Subjekt + Verb + Zeit",
     "a árvore / acendeu / no sábado → ___", instr="Satzbildung", size=20, gap=8)
e.ex("A2", "Satzbildung", "A terceira vela é rosa.", "Subjekt + Verb + Adjektiv",
     "a terceira vela / é / rosa → ___", instr="Satzbildung", size=20, gap=8)
e.ex("B1", "Satzbildung", "O Natal é na sexta, 25 de dezembro.", "Subjekt + Verb + Zeit",
     "o natal / é / na sexta, 25 de dezembro → ___", instr="Satzbildung", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE", "A Lucerna", "NÍVEL B1 · A rodada 38 e a Fórmula 1")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Quarta, 2: dez jogos, uma taça e duas vagas no Z-4", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("Na quarta, 2, às 21h30, dez jogos começam ao mesmo tempo — e a última rodada do Brasileirão decide quem cai. No Maracanã, Flamengo × Chapecoense: o campeão recebe a taça do décimo título, com 81 pontos. No Nubank Parque, Palmeiras × Coritiba. E a briga é feia: Chapecoense, com 24 pontos, e Remo, com 32, já caíram; duas vagas ainda estão abertas entre Internacional, com 41, Grêmio, com 41, Botafogo, com 43, e Mirassol, com 44.")
f.para("Os números do rebaixamento são projeções de modelos — e os modelos não concordam. O Valor Final dá 84,9% para o Internacional, 63,9% para o Grêmio, 39,2% para o Botafogo e 12,0% para o Mirassol; outro simulador dá 90,5% para o Internacional, 47,5% para o Botafogo e 45,3% para o Grêmio. Nenhum número é fato: é a conta de um modelo, antes da última rodada. Os últimos jogos: Grêmio × Mirassol e Internacional × Cruzeiro. [TO-FILL: resultados da rodada 38 e os dois últimos rebaixados, 2 de dezembro]")
f.para("E no domingo, 6, às 10h, a Fórmula 1 fecha a temporada em Abu Dhabi, no circuito de Yas Marina. O título já tem dono: Kimi Antonelli, da Mercedes, foi campeão no México e venceu o GP do Catar no domingo, 29. Dois brasileiros estão na pista: Gabriel Bortoleto, da Audi, 14º no campeonato, com 15 pontos, e Rafael Câmara, da Haas. Em jogo: o 7º lugar entre as equipes — Haas, com 31, contra Audi, com 29 — e o 3º lugar entre os pilotos. [TO-FILL: resultado do GP de Abu Dhabi, 6 de dezembro]")
f.para("E a semana é das decisões: no sábado, 28, o Palmeiras conquistou o tetra da Libertadores em Montevidéu, com o gol de Sosa aos 52 minutos. No domingo, 29, Flamengo e Coritiba empataram por 2 a 2, na rodada 37. E no domingo, 6, às 16h, Grêmio × Palmeiras decidem a Copa do Brasil, no Mané Garrincha. A final é em jogo único — a primeira da história da Copa.")
f.gloss("cair — in die Série B absteigen · rebaixamento — der Abstieg in die Série B · rodada — die Spiele einer Meisterschaftswoche · piloto — der Fahrer des Formel-1-Autos · taça — die Trophäe des Meisters.")
f.end_report()

# col 3: data box + e você (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Flamengo, 81 pontos — o campeão, com o décimo título. Palmeiras, 74 pontos — atrás do campeão. Palmeiras 1 × 0 Estudiantes — o tetra da Libertadores. Bortoleto, 15 pontos — 14º no campeonato. Haas 31 × Audi 29 — a briga pelo 7º lugar.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "E você? Quem cai para a Série B — Internacional, Grêmio, Botafogo ou Mirassol? Schreiben Sie zwei Sätze auf Portugiesisch und schicken Sie sie an die Redaktion."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1120
p.text(MX, ty, "A SEMANA DO FUTEBOL", 26, "sans", True, OLIVE)
rows = [
    ("Sáb 28.11", "Libertadores", "Palmeiras 1 × 0 Estudiantes — o tetra, em Montevidéu"),
    ("Dom 29.11", "Brasileirão", "Flamengo 2 × 2 Coritiba (rodada 37)"),
    ("Qua 02.12", "Brasileirão", "Rodada 38: dez jogos às 21h30 — TO-FILL: resultados"),
    ("Qua 02.12", "Brasileirão", "A festa do título no Maracanã — TO-FILL"),
    ("Sex 04.12", "Fórmula 1", "Treinos em Abu Dhabi"),
    ("Sáb 05.12", "Fórmula 1", "Classificação em Abu Dhabi, às 11h"),
    ("Dom 06.12", "Fórmula 1", "GP de Abu Dhabi, às 10h — TO-FILL: resultado"),
    ("Dom 06.12", "Copa do Brasil", "Grêmio × Palmeiras, às 16h — TO-FILL: resultado"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Nota: esta edição fechou em 30 de novembro. Os jogos de 2 e 6 de dezembro ainda não tinham acontecido — os resultados entram na revisão final desta edição."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1640
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Die Antworten stehen auf Seite 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Lesen Sie den Text auf Seite 4 und wählen Sie die richtige Antwort.")
e.ex("B1", "Multiple Choice", "A", "Die Runde 38 ist am Mittwoch, 2., um 21.30 Uhr.",
     "A rodada 38 é... A. na quarta, 2 · B. no domingo, 6 · C. no domingo, 27", size=20, gap=8)
e.ex("B1", "Multiple Choice", "A", "Das Tor erzielte Sosa, in der 52. Minute.",
     "A final da Libertadores, no sábado, 28, terminou... A. 1 a 0 para o Palmeiras · B. 2 a 0 · C. 0 a 0", size=20, gap=8)
e.ex("B1", "Multiple Choice", "A", "Die Titelparty ist im Maracanã.",
     "O Flamengo recebe a taça... A. no Maracanã · B. no Mané Garrincha · C. no Centenário", size=20, gap=8)
e.ex("B1", "Multiple Choice", "A", "Chapecoense, mit 24 Punkten, und Remo, mit 32, sind schon abgestiegen.",
     "Quem já caiu para a Série B? A. Chapecoense e Remo · B. Internacional e Grêmio · C. Botafogo e Mirassol", size=20, gap=8)
e.ex("B1", "Multiple Choice", "A", "Der GP von Abu Dhabi ist am Sonntag, 6., um 10.00 Uhr.",
     "O GP de Abu Dhabi é... A. no domingo, 6, às 10h · B. no sábado, 5 · C. na quarta, 2", size=20, gap=8)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "Wortschatz",
            ["o rebaixamento", "a rodada", "o piloto", "a taça"],
            ["os jogos de uma semana do campeonato",
             "a queda para a Série B",
             "o troféu do campeão",
             "quem dirige o carro de Fórmula 1"],
            ["b", "a", "d", "c"],
            ["rebaixamento = der Abstieg in die Série B (b)", "rodada = die Spiele einer Meisterschaftswoche (a)", "piloto = der Fahrer des Formel-1-Autos (d)", "taça = die Trophäe des Meisters (c)"],
            instr="Paare zuordnen")
e.head("C　COMPARATIVOS", 25)
e.bridge("Ergänzen Sie die richtige Komparativform.")
e.ex("B1", "Sätze vervollständigen", "mais", "81 ist mehr als 74: mais",
     "81 pontos são ___ do que 74 pontos. (mais / menos)", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "menos", "24 ist weniger als 41: menos",
     "24 pontos são ___ do que 41 pontos. (mais / menos)", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "mais", "57 ist mehr als 55: mais",
     "57 metros são ___ do que 55 metros. (mais / menos)", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "menos", "15 ist weniger als 31: menos",
     "15 pontos são ___ do que 31 pontos. (mais / menos)", instr="Ergänzen Sie", size=20, gap=8)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("Ergänzen Sie das Verb in der Vergangenheit (pretérito perfeito).")
e.ex("B1", "Sätze vervollständigen", "venceu", "vencer, Vergangenheit, ele-Form: venceu",
     "O Palmeiras ___ (vencer) o Estudiantes por 1 a 0.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "marcou", "marcar, Vergangenheit, ele-Form: marcou",
     "Sosa ___ (marcar) aos 52 minutos.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "empataram", "empatar, Vergangenheit, eles-Form: empataram",
     "Flamengo e Coritiba ___ (empatar) por 2 a 2.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "venceu", "vencer, Vergangenheit, ele-Form: venceu",
     "Antonelli ___ (vencer) o GP do Catar.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "terminou", "terminar, Vergangenheit, ele-Form: terminou",
     "Bortoleto ___ (terminar) em 10º no Catar.", instr="Ergänzen Sie", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
