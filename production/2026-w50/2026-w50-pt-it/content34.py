# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　Cultura", "A Lucerna", "A2 → B1 · A árvore do Ibirapuera acendeu　L'albero dell'Ibirapuera si è acceso")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("A árvore do Ibirapuera acendeu", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2 → B1")
f.para("A árvore do Ibirapuera tem 57 metros e mais de 200 mil LEDs: é a maior árvore de São Paulo. No sábado, 5, às 19h, a árvore acendeu entre os portões 9 e 10, com fogos de artifício. O tema de 2026 é «Vingadores: Doutor Destino», da Marvel — com visitação interna e um espaço de super-heróis. O filme estreia em 17 de dezembro.")
f.para("E a festa continua: tem espetáculo de luzes no lago e Papai Noel — e a temporada vai até 3 de janeiro de 2027. No Parque Villa-Lobos, a árvore tem 55 metros. E o Natal Iluminado da cidade abriu em 27 de novembro, na Praça da Sé, com uma árvore de 23 metros no Viaduto do Chá, uma pista de patinação na Praça do Patriarca e um túnel de luz no Viaduto Santa Ifigênia. A programação vai até 6 de janeiro de 2027.")
f.para("E o Advento continua: no domingo, 13, acende-se a terceira vela da coroa do Advento, a rosa, a cor da alegria. São três velas roxas e uma rosa: a primeira acendeu em 29 de novembro, a segunda, em 6 de dezembro, e a quarta acende em 20 de dezembro. O Natal é na sexta, 25 de dezembro.")
f.para("E o cinema brasileiro também é festa: na quinta, 3, estreou «Amadeo e o Hipotético Mundo Novo», uma animação brasileira em 2D, sem uso de inteligência artificial, com 104 minutos. Amadeo, um jovem africano, inventa a câmera fotográfica antes dos europeus, no Brasil escravocrata do século XIX. O filme passou pela 50ª Mostra de São Paulo — e a estreia mundial foi em junho, no Festival de Xangai.")
f.gloss("árvore — la pianta addobbata di Natale · vela — la luce dell'Avvento · acender — far cominciare la luce · estreia — la prima proiezione di un film · inventa — crea una cosa nuova.")
f.head("O NATAL E O CINEMA", 25)
f.para("Dezembro é o mês da luz e do cinema: no dia 5, a árvore; no dia 3, o filme «Amadeo». A luz cresce até o dia 25 — e o Réveillon do Rio já tem data: 31 de dezembro, em Copacabana, com 13 palcos e mais de 70 atrações.")
f.end_report()

# col 2: Honthorst Christmas painting (landscape -> 260x392 slice)
zx = COLX[2]
image(p, "natal.jpg", zx + 81, 200, 260, 392)
caption(p, zx, 200 + 392, CW,
        "«A Adoração do Menino», di Gerard van Honthorst (1619–1620): la luce del Natale nella pittura antica — l'albero dell'Ibirapuera accende la stessa luce a San Paolo.",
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
p.text(ix + 22, yy3 + 26, "E VOCÊ?　Parla di te", 24, "sans", True, OLIVE)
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
p.text(MX, ey + 28, "EXERCÍCIOS　ESERCIZI DI PAGINA 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　I livelli sono misti — cerca le risposte per numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Leggi l'articolo di pagina 3 e scegli la risposta corretta.")
e.ex("A2", "Scelta multipla", "A", "Quella dell'Ibirapuera è alta 57 metri; quella di Villa-Lobos 55.",
     "A árvore do Ibirapuera tem... A. 57 metros · B. 55 metros · C. 23 metros", size=20, gap=8)
e.ex("A2", "Scelta multipla", "A", "L'albero si è acceso sabato 5, alle 19.",
     "A árvore do Ibirapuera acendeu... A. no sábado, 5 · B. no domingo, 6 · C. na quarta, 30", size=20, gap=8)
e.ex("A2", "Scelta multipla", "A", "Il tema del 2026 è «Vingadores: Doutor Destino», della Marvel.",
     "O tema da árvore de 2026 é... A. «Vingadores: Doutor Destino» · B. «Duna» · C. «Amadeo»", size=20, gap=8)
e.ex("A2", "Scelta multipla", "B", "La terza candela, il giorno 13, è rosa, il colore della gioia.",
     "A terceira vela do Advento é... A. roxa · B. rosa · C. branca", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "Natale è venerdì 25 dicembre.",
     "O Natal é... A. no domingo, 6 · B. na sexta, 25 de dezembro · C. no domingo, 20", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Usa le parole del riquadro.")
e.para("árvore · vela · acender · estreia · inventa · Natal", 17, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completa la frase", "árvore", "árvore = la pianta addobbata di Natale",
     "A ___ do Ibirapuera tem 57 metros.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "vela", "vela = la luce dell'Avvento",
     "No domingo, 13, acende-se a terceira ___.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "acender", "acender = far cominciare la luce",
     "No sábado, 5, vamos ver a árvore ___ .", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "estreia", "estreia = la prima proiezione di un film",
     "A ___ do filme «Amadeo» foi na quinta, 3.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "inventa", "inventa = crea una cosa nuova",
     "Amadeo ___ a câmera fotográfica no Brasil do século XIX.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "Natal", "Natal = la festa del 25 dicembre",
     "O ___ é na sexta, 25 de dezembro.", instr="Completa", size=20, gap=8)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("Completa con il verbo al passato (pretérito perfeito).")
e.ex("B1", "Completa la frase", "acendeu", "acender al passato (lei): acendeu",
     "A árvore ___ (acender) no sábado, 5, às 19h.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "abriu", "aprire al passato (lui): abriu",
     "O Natal Iluminado ___ (abrir) em 27 de novembro.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "estreou", "debuttare al passato (lui): estreou",
     "O filme «Amadeo» ___ (estrear) na quinta, 3.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "acendeu", "acender al passato (lei): acendeu",
     "A primeira vela ___ (acender) em 29 de novembro.", instr="Completa", size=20, gap=8)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("Metti le parole nell'ordine giusto.")
e.ex("B1", "Costruzione di frasi", "A árvore acendeu no sábado.", "soggetto + verbo + il tempo",
     "a árvore / acendeu / no sábado → ___", instr="Costruzione di frasi", size=20, gap=8)
e.ex("A2", "Costruzione di frasi", "A terceira vela é rosa.", "soggetto + verbo + aggettivo",
     "a terceira vela / é / rosa → ___", instr="Costruzione di frasi", size=20, gap=8)
e.ex("B1", "Costruzione di frasi", "O Natal é na sexta, 25 de dezembro.", "soggetto + verbo + il tempo",
     "o natal / é / na sexta, 25 de dezembro → ___", instr="Costruzione di frasi", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE　Sport", "A Lucerna", "NÍVEL B1 · A rodada 38 e a Fórmula 1　La 38ª giornata e la Formula 1")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Quarta, 2: dez jogos, uma taça e duas vagas no Z-4", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("Na quarta, 2, às 21h30, dez jogos começam ao mesmo tempo — e a última rodada do Brasileirão decide quem cai. No Maracanã, Flamengo × Chapecoense: o campeão recebe a taça do décimo título, com 81 pontos. No Nubank Parque, Palmeiras × Coritiba. E a briga é feia: Chapecoense, com 24 pontos, e Remo, com 32, já caíram; duas vagas ainda estão abertas entre Internacional, com 41, Grêmio, com 41, Botafogo, com 43, e Mirassol, com 44.")
f.para("Os números do rebaixamento são projeções de modelos — e os modelos não concordam. O Valor Final dá 84,9% para o Internacional, 63,9% para o Grêmio, 39,2% para o Botafogo e 12,0% para o Mirassol; outro simulador dá 90,5% para o Internacional, 47,5% para o Botafogo e 45,3% para o Grêmio. Nenhum número é fato: é a conta de um modelo, antes da última rodada. Os últimos jogos: Grêmio × Mirassol e Internacional × Cruzeiro. [TO-FILL: resultados da rodada 38 e os dois últimos rebaixados, 2 de dezembro]")
f.para("E no domingo, 6, às 10h, a Fórmula 1 fecha a temporada em Abu Dhabi, no circuito de Yas Marina. O título já tem dono: Kimi Antonelli, da Mercedes, foi campeão no México e venceu o GP do Catar no domingo, 29. Dois brasileiros estão na pista: Gabriel Bortoleto, da Audi, 14º no campeonato, com 15 pontos, e Rafael Câmara, da Haas. Em jogo: o 7º lugar entre as equipes — Haas, com 31, contra Audi, com 29 — e o 3º lugar entre os pilotos. [TO-FILL: resultado do GP de Abu Dhabi, 6 de dezembro]")
f.para("E a semana é das decisões: no sábado, 28, o Palmeiras conquistou o tetra da Libertadores em Montevidéu, com o gol de Sosa aos 52 minutos. No domingo, 29, Flamengo e Coritiba empataram por 2 a 2, na rodada 37. E no domingo, 6, às 16h, Grêmio × Palmeiras decidem a Copa do Brasil, no Mané Garrincha. A final é em jogo único — a primeira da história da Copa.")
f.gloss("cair — scendere in Série B · rebaixamento — la retrocessione in Série B · rodada — le partite di una settimana di campionato · piloto — chi guida la macchina di Formula 1 · taça — il trofeo del campione.")
f.end_report()

# col 3: data box + e você (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Flamengo, 81 pontos — o campeão, com o décimo título. Palmeiras, 74 pontos — atrás do campeão. Palmeiras 1 × 0 Estudiantes — o tetra da Libertadores. Bortoleto, 15 pontos — 14º no campeonato. Haas 31 × Audi 29 — a briga pelo 7º lugar.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "E você? Quem cai para a Série B — Internacional, Grêmio, Botafogo ou Mirassol? Escreva duas frases em português e mande para a redação."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E VOCÊ?　Parla di te", 24, "sans", True, OLIVE)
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
p.text(MX, ey + 28, "EXERCÍCIOS　ESERCIZI DI PAGINA 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　I livelli sono misti — cerca le risposte per numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Leggi l'articolo di pagina 4 e scegli la risposta corretta.")
e.ex("B1", "Scelta multipla", "A", "La 38ª giornata è mercoledì 2, alle 21h30.",
     "A rodada 38 é... A. na quarta, 2 · B. no domingo, 6 · C. no domingo, 27", size=20, gap=8)
e.ex("B1", "Scelta multipla", "A", "Il gol è di Sosa, al 52º minuto.",
     "A final da Libertadores, no sábado, 28, terminou... A. 1 a 0 para o Palmeiras · B. 2 a 0 · C. 0 a 0", size=20, gap=8)
e.ex("B1", "Scelta multipla", "A", "La festa del titolo è al Maracanã.",
     "O Flamengo recebe a taça... A. no Maracanã · B. no Mané Garrincha · C. no Centenário", size=20, gap=8)
e.ex("B1", "Scelta multipla", "A", "Chapecoense, con 24 punti, e Remo, con 32, sono già retrocesse.",
     "Quem já caiu para a Série B? A. Chapecoense e Remo · B. Internacional e Grêmio · C. Botafogo e Mirassol", size=20, gap=8)
e.ex("B1", "Scelta multipla", "A", "Il GP di Abu Dhabi è domenica 6, alle 10.",
     "O GP de Abu Dhabi é... A. no domingo, 6, às 10h · B. no sábado, 5 · C. na quarta, 2", size=20, gap=8)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "Abbinare il lessico",
            ["o rebaixamento", "a rodada", "o piloto", "a taça"],
            ["os jogos de uma semana do campeonato",
             "a queda para a Série B",
             "o troféu do campeão",
             "quem dirige o carro de Fórmula 1"],
            ["b", "a", "d", "c"],
            ["rebaixamento = la retrocessione in Série B (b)", "rodada = le partite di una settimana di campionato (a)", "piloto = chi guida la macchina di Formula 1 (d)", "taça = il trofeo del campione (c)"],
            instr="Abbina")
e.head("C　COMPARATIVOS", 25)
e.bridge("Completa con la forma giusta del comparativo.")
e.ex("B1", "Completa la frase", "mais", "81 è più di 74: mais",
     "81 pontos são ___ do que 74 pontos. (mais / menos)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "menos", "24 è meno di 41: menos",
     "24 pontos são ___ do que 41 pontos. (mais / menos)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "mais", "57 è più di 55: mais",
     "57 metros são ___ do que 55 metros. (mais / menos)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "menos", "15 è meno di 31: menos",
     "15 pontos são ___ do que 31 pontos. (mais / menos)", instr="Completa", size=20, gap=8)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("Completa con il verbo al passato (pretérito perfeito).")
e.ex("B1", "Completa la frase", "venceu", "vincere al passato (lui): venceu",
     "O Palmeiras ___ (vencer) o Estudiantes por 1 a 0.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "marcou", "segnare al passato (lui): marcou",
     "Sosa ___ (marcar) aos 52 minutos.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "empataram", "pareggiare al passato (loro): empataram",
     "Flamengo e Coritiba ___ (empatar) por 2 a 2.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "venceu", "vincere al passato (lui): venceu",
     "Antonelli ___ (vencer) o GP do Catar.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "terminou", "finire al passato (lui): terminou",
     "Bortoleto ___ (terminar) em 10º no Catar.", instr="Completa", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
