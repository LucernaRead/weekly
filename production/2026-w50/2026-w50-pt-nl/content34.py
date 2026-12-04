# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　Cultuur", "A Lucerna", "A2 → B1 · A árvore do Ibirapuera acendeu　De boom van Ibirapuera is aangestoken")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("A árvore do Ibirapuera acendeu", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2 → B1")
f.para("A árvore do Ibirapuera tem 57 metros e mais de 200 mil LEDs: é a maior árvore de São Paulo. No sábado, 5, às 19h, a árvore acendeu entre os portões 9 e 10, com fogos de artifício. O tema de 2026 é «Vingadores: Doutor Destino», da Marvel — com visitação interna e um espaço de super-heróis. O filme estreia em 17 de dezembro.")
f.para("E a festa continua: tem espetáculo de luzes no lago e Papai Noel — e a temporada vai até 3 de janeiro de 2027. No Parque Villa-Lobos, a árvore tem 55 metros. E o Natal Iluminado da cidade abriu em 27 de novembro, na Praça da Sé, com uma árvore de 23 metros no Viaduto do Chá, uma pista de patinação na Praça do Patriarca e um túnel de luz no Viaduto Santa Ifigênia. A programação vai até 6 de janeiro de 2027.")
f.para("E o Advento continua: no domingo, 13, acende-se a terceira vela da coroa do Advento, a rosa, a cor da alegria. São três velas roxas e uma rosa: a primeira acendeu em 29 de novembro, a segunda, em 6 de dezembro, e a quarta acende em 20 de dezembro. O Natal é na sexta, 25 de dezembro.")
f.para("E o cinema brasileiro também é festa: na quinta, 3, estreou «Amadeo e o Hipotético Mundo Novo», uma animação brasileira em 2D, sem uso de inteligência artificial, com 104 minutos. Amadeo, um jovem africano, inventa a câmera fotográfica antes dos europeus, no Brasil escravocrata do século XIX. O filme passou pela 50ª Mostra de São Paulo — e a estreia mundial foi em junho, no Festival de Xangai.")
f.gloss("árvore — de versierde kerstboom · vela — het licht van de Advent · acender — het licht laten beginnen · estreia — de eerste vertoning van een film · inventa — iets nieuws bedenken.")
f.head("O NATAL E O CINEMA", 25)
f.para("Dezembro é o mês da luz e do cinema: no dia 5, a árvore; no dia 3, o filme «Amadeo». A luz cresce até o dia 25 — e o Réveillon do Rio já tem data: 31 de dezembro, em Copacabana, com 13 palcos e mais de 70 atrações.")
f.end_report()

# col 2: Honthorst Christmas painting (landscape -> 260x392 slice)
zx = COLX[2]
image(p, "natal.jpg", zx + 81, 200, 260, 392)
caption(p, zx, 200 + 392, CW,
        "«A Adoração do Menino», van Gerard van Honthorst (1619–1620): het licht van Kerstmis in de oude schilderkunst — de boom van Ibirapuera ontsteekt hetzelfde licht in São Paulo.",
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
p.text(ix + 22, yy3 + 26, "E VOCÊ?　Vertel over jezelf", 24, "sans", True, OLIVE)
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
p.text(MX, ey + 28, "EXERCÍCIOS　OEFENINGEN VAN PAGINA 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antwoorden op pagina 8　Vragen kunnen niveaus mengen; zoek op nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Lees de tekst op pagina 3 en kies het juiste antwoord.")
e.ex("A2", "Meerkeuze", "A", "Die van Ibirapuera is 57 meter hoog; die van Villa-Lobos 55.",
     "A árvore do Ibirapuera tem... A. 57 metros · B. 55 metros · C. 23 metros", size=20, gap=8)
e.ex("A2", "Meerkeuze", "A", "De boom ging aan op zaterdag 5, om 19 uur.",
     "A árvore do Ibirapuera acendeu... A. no sábado, 5 · B. no domingo, 6 · C. na quarta, 30", size=20, gap=8)
e.ex("A2", "Meerkeuze", "A", "Het thema van 2026 is «Vingadores: Doutor Destino», van Marvel.",
     "O tema da árvore de 2026 é... A. «Vingadores: Doutor Destino» · B. «Duna» · C. «Amadeo»", size=20, gap=8)
e.ex("A2", "Meerkeuze", "B", "De derde kaars, op dag 13, is roze, de kleur van vreugde.",
     "A terceira vela do Advento é... A. roxa · B. rosa · C. branca", size=20, gap=8)
e.ex("B1", "Meerkeuze", "B", "Kerstmis is op vrijdag 25 december.",
     "O Natal é... A. no domingo, 6 · B. na sexta, 25 de dezembro · C. no domingo, 20", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Gebruik de woorden uit het kader.")
e.para("árvore · vela · acender · estreia · inventa · Natal", 17, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Zinnen aanvullen", "árvore", "árvore = de versierde kerstboom",
     "A ___ do Ibirapuera tem 57 metros.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "vela", "vela = het licht van de Advent",
     "No domingo, 13, acende-se a terceira ___.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "acender", "acender = het licht laten beginnen",
     "No sábado, 5, vamos ver a árvore ___ .", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "estreia", "estreia = de eerste vertoning van een film",
     "A ___ do filme «Amadeo» foi na quinta, 3.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "inventa", "inventa = iets nieuws bedenken",
     "Amadeo ___ a câmera fotográfica no Brasil do século XIX.", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "Natal", "Natal = het feest van 25 december",
     "O ___ é na sexta, 25 de dezembro.", instr="Vul in", size=20, gap=8)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("Vul in met het werkwoord in de verleden tijd (pretérito perfeito).")
e.ex("B1", "Zinnen aanvullen", "acendeu", "aansteken in de verleden tijd (zij): acendeu",
     "A árvore ___ (acender) no sábado, 5, às 19h.", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "abriu", "openen in de verleden tijd (hij): abriu",
     "O Natal Iluminado ___ (abrir) em 27 de novembro.", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "estreou", "in première gaan in de verleden tijd (hij): estreou",
     "O filme «Amadeo» ___ (estrear) na quinta, 3.", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "acendeu", "aansteken in de verleden tijd (zij): acendeu",
     "A primeira vela ___ (acender) em 29 de novembro.", instr="Vul in", size=20, gap=8)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("Zet de woorden in de juiste volgorde.")
e.ex("B1", "Zinnen vormen", "A árvore acendeu no sábado.", "onderwerp + werkwoord + de tijd",
     "a árvore / acendeu / no sábado → ___", instr="Zinnen vormen", size=20, gap=8)
e.ex("A2", "Zinnen vormen", "A terceira vela é rosa.", "onderwerp + werkwoord + bijvoeglijk naamwoord",
     "a terceira vela / é / rosa → ___", instr="Zinnen vormen", size=20, gap=8)
e.ex("B1", "Zinnen vormen", "O Natal é na sexta, 25 de dezembro.", "onderwerp + werkwoord + de tijd",
     "o natal / é / na sexta, 25 de dezembro → ___", instr="Zinnen vormen", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE　Sport", "A Lucerna", "NÍVEL B1 · A rodada 38 e a Fórmula 1　Speelronde 38 en de Formule 1")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Quarta, 2: dez jogos, uma taça e duas vagas no Z-4", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("Na quarta, 2, às 21h30, dez jogos começam ao mesmo tempo — e a última rodada do Brasileirão decide quem cai. No Maracanã, Flamengo × Chapecoense: o campeão recebe a taça do décimo título, com 81 pontos. No Nubank Parque, Palmeiras × Coritiba. E a briga é feia: Chapecoense, com 24 pontos, e Remo, com 32, já caíram; duas vagas ainda estão abertas entre Internacional, com 41, Grêmio, com 41, Botafogo, com 43, e Mirassol, com 44.")
f.para("Os números do rebaixamento são projeções de modelos — e os modelos não concordam. O Valor Final dá 84,9% para o Internacional, 63,9% para o Grêmio, 39,2% para o Botafogo e 12,0% para o Mirassol; outro simulador dá 90,5% para o Internacional, 47,5% para o Botafogo e 45,3% para o Grêmio. Nenhum número é fato: é a conta de um modelo, antes da última rodada. Os últimos jogos: Grêmio × Mirassol e Internacional × Cruzeiro. [TO-FILL: resultados da rodada 38 e os dois últimos rebaixados, 2 de dezembro]")
f.para("E no domingo, 6, às 10h, a Fórmula 1 fecha a temporada em Abu Dhabi, no circuito de Yas Marina. O título já tem dono: Kimi Antonelli, da Mercedes, foi campeão no México e venceu o GP do Catar no domingo, 29. Dois brasileiros estão na pista: Gabriel Bortoleto, da Audi, 14º no campeonato, com 15 pontos, e Rafael Câmara, da Haas. Em jogo: o 7º lugar entre as equipes — Haas, com 31, contra Audi, com 29 — e o 3º lugar entre os pilotos. [TO-FILL: resultado do GP de Abu Dhabi, 6 de dezembro]")
f.para("E a semana é das decisões: no sábado, 28, o Palmeiras conquistou o tetra da Libertadores em Montevidéu, com o gol de Sosa aos 52 minutos. No domingo, 29, Flamengo e Coritiba empataram por 2 a 2, na rodada 37. E no domingo, 6, às 16h, Grêmio × Palmeiras decidem a Copa do Brasil, no Mané Garrincha. A final é em jogo único — a primeira da história da Copa.")
f.gloss("cair — afdalen naar de Série B · rebaixamento — de degradatie naar de Série B · rodada — de wedstrijden van een kampioensweek · piloto — wie de Formule 1-auto bestuurt · taça — de trofee van de kampioen.")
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
p.text(bx + 22, yy3 + 26, "E VOCÊ?　Vertel over jezelf", 24, "sans", True, OLIVE)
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
p.text(MX, ey + 28, "EXERCÍCIOS　OEFENINGEN VAN PAGINA 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antwoorden op pagina 8　Vragen kunnen niveaus mengen; zoek op nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Lees de tekst op pagina 4 en kies het juiste antwoord.")
e.ex("B1", "Meerkeuze", "A", "Speelronde 38 is op woensdag 2, om 21.30 uur.",
     "A rodada 38 é... A. na quarta, 2 · B. no domingo, 6 · C. no domingo, 27", size=20, gap=8)
e.ex("B1", "Meerkeuze", "A", "Het doelpunt was van Sosa, in de 52e minuut.",
     "A final da Libertadores, no sábado, 28, terminou... A. 1 a 0 para o Palmeiras · B. 2 a 0 · C. 0 a 0", size=20, gap=8)
e.ex("B1", "Meerkeuze", "A", "Het kampioensfeest is in het Maracanã.",
     "O Flamengo recebe a taça... A. no Maracanã · B. no Mané Garrincha · C. no Centenário", size=20, gap=8)
e.ex("B1", "Meerkeuze", "A", "Chapecoense, met 24 punten, en Remo, met 32, zijn al gedegradeerd.",
     "Quem já caiu para a Série B? A. Chapecoense e Remo · B. Internacional e Grêmio · C. Botafogo e Mirassol", size=20, gap=8)
e.ex("B1", "Meerkeuze", "A", "De GP van Abu Dhabi is op zondag 6, om 10 uur.",
     "O GP de Abu Dhabi é... A. no domingo, 6, às 10h · B. no sábado, 5 · C. na quarta, 2", size=20, gap=8)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "Woorden combineren",
            ["o rebaixamento", "a rodada", "o piloto", "a taça"],
            ["os jogos de uma semana do campeonato",
             "a queda para a Série B",
             "o troféu do campeão",
             "quem dirige o carro de Fórmula 1"],
            ["b", "a", "d", "c"],
            ["rebaixamento = de degradatie naar de Série B (b)", "rodada = de wedstrijden van een kampioensweek (a)", "piloto = wie de Formule 1-auto bestuurt (d)", "taça = de trofee van de kampioen (c)"],
            instr="Combineer de woorden")
e.head("C　COMPARATIVOS", 25)
e.bridge("Vul in met de juiste vorm van de vergrotende trap.")
e.ex("B1", "Zinnen aanvullen", "mais", "81 is meer dan 74: mais",
     "81 pontos são ___ do que 74 pontos. (mais / menos)", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "menos", "24 is minder dan 41: menos",
     "24 pontos são ___ do que 41 pontos. (mais / menos)", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "mais", "57 is meer dan 55: mais",
     "57 metros são ___ do que 55 metros. (mais / menos)", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "menos", "15 is minder dan 31: menos",
     "15 pontos são ___ do que 31 pontos. (mais / menos)", instr="Vul in", size=20, gap=8)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("Vul in met het werkwoord in de verleden tijd (pretérito perfeito).")
e.ex("B1", "Zinnen aanvullen", "venceu", "winnen in de verleden tijd (hij): venceu",
     "O Palmeiras ___ (vencer) o Estudiantes por 1 a 0.", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "marcou", "scoren in de verleden tijd (hij): marcou",
     "Sosa ___ (marcar) aos 52 minutos.", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "empataram", "gelijkspelen in de verleden tijd (zij): empataram",
     "Flamengo e Coritiba ___ (empatar) por 2 a 2.", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "venceu", "winnen in de verleden tijd (hij): venceu",
     "Antonelli ___ (vencer) o GP do Catar.", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "terminou", "eindigen in de verleden tijd (hij): terminou",
     "Bortoleto ___ (terminar) em 10º no Catar.", instr="Vul in", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
