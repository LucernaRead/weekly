# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA", "A Lucerna", "A2 → B1 · Sandy & Junior voltam")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("Sandy & Junior voltam — e o Natal acende", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2 → B1")
f.para("Vinte anos depois do fim da dupla, Sandy & Junior voltam aos palcos: a residência «Nada É Por Acaso» tem seis noites no Nubank Parque, em São Paulo — 1º, 3, 9, 11, 23 e 25 de julho de 2027. Os ingressos esgotaram tão rápido que a dupla ganhou mais seis datas: 29 e 31 de julho no Nubank Parque e 24, 26 e 30 de setembro e 2 de outubro no MorumBIS. Na venda geral, 363 mil pessoas ficaram na fila virtual ao mesmo tempo; a pré-venda esgotou em menos de duas horas. É o reencontro oito anos depois da turnê «Nossa História», de 2019.")
f.para("E a música brasileira teve a sua noite: na quarta, 9, o Prêmio Multishow 2026 ocupou a Farmasi Arena, no Rio de Janeiro, com Tadeu Schmidt e Kenya Sade na apresentação. Anitta, que liderava com 10 indicações, venceu cinco prêmios — Artista do Ano, Álbum do Ano por «Equilibrivm I e II», Show do Ano, Clipe TVZ do Ano com «Desgraça» e Brega/Arrocha do Ano com «Só Pra Tu». O Hit do Ano foi «Peão Todo Tatuado», de Jeninho e Mariana Fagundes, e a Revelação do Ano, NandaTsunami. Alceu Valença recebeu o Troféu Especial do Ano, pelos 80 anos. Pela primeira vez, o público votou em todas as 19 categorias.")
f.para("E a semana é de shows em São Paulo: na quinta, 17, o Slayer volta ao Brasil no Nubank Parque, celebrando os 40 anos de «Reign in Blood». Na sexta, 18, Roberto Carlos faz o seu tradicional show de fim de ano, no Ginásio do Corinthians. No sábado, 19, Lionel Richie toca no Nubank Parque; no domingo, 20, na Sala São Paulo. E em Salvador, o «Natal das Estrelas», no Teatro Castro Alves, reúne Ivete Sangalo, Zeca Baleiro e Maria Rita num concerto beneficente.")
f.para("E o Advento continua: no domingo, 20, acende-se a quarta vela da coroa do Advento, a roxa — a rosa acendeu no domingo, 13. O verão começa na segunda, 21, às 17h50, e o Natal é na sexta, 25 de dezembro. E o cinema brasileiro também é festa: na sexta, 4, estreou no Globoplay «Sócrates Brasileiro», a série documental de Walter Salles em cinco episódios sobre o Doutor. A estreia marca os 15 anos da morte do jogador. E o Encontro de Natal do Rio já tem data: sábado, 26, no Palco Rio, em Copacabana, com Zeca Pagodinho, Alcione e Jorge Aragão.")
f.gloss("dupla — dos cantantes juntos · fila virtual — la espera en internet para comprar la entrada · esgotar — vender todas las entradas · vela — la luz del Adviento · estreia — la primera exhibición de una película.")
f.end_report()

# col 2: concert photo (landscape -> 260x392 slice)
zx = COLX[2]
image(p, "show.jpg", zx + 81, 200, 260, 392)
caption(p, zx, 200 + 392, CW,
        "Un concierto en Budapest, en 2021: la luz del escenario y el cantante de gafas oscuras — esta semana, São Paulo recibe a Slayer, a Roberto Carlos y a Lionel Richie.",
        "Foto: Ruda Jesień / Wikimedia Commons — CC0")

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
etvous = "¿Y tú? ¿Cuál es tu concierto de diciembre — Sandy & Junior, Roberto Carlos o Slayer? Escribe dos frases en portugués y mándalas a la redacción."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
ky3 = ey3 + eh + 26
kb = "o show · o ingresso · a fila · o palco — quatro palavras para dezembro."
kh = 62 + len(wrap(kb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(ix, ky3, CW, kh, fill=BOX)
yy3 = ky3 + 16
p.text(ix + 22, yy3 + 26, "PALAVRAS DA MÚSICA", 22, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, kb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", ky3 + kh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Lee el texto de la página 3 y elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "A", "Sandy & Junior vuelven 20 años después del fin del dúo.",
     "Sandy & Junior voltam aos palcos... A. 20 anos depois do fim da dupla · B. 2 anos depois · C. 50 anos depois", size=20, gap=8)
e.ex("A2", "Opción múltiple", "A", "Anitta lidera el Multishow con 10 nominaciones.",
     "Quem lidera as indicações do Prêmio Multishow 2026? A. Anitta, com 10 · B. João Gomes, com 6 · C. Jão, com 5", size=20, gap=8)
e.ex("A2", "Opción múltiple", "A", "Slayer toca el jueves 17 en el Nubank Parque.",
     "O Slayer toca em São Paulo... A. na quinta, 17 · B. na sexta, 18 · C. no domingo, 20", size=20, gap=8)
e.ex("A2", "Opción múltiple", "B", "La 4.ª vela (día 20) es morada; la rosa se encendió el 13.",
     "A quarta vela do Advento é... A. rosa · B. roxa · C. branca", size=20, gap=8)
e.ex("B1", "Opción múltiple", "B", "La Navidad es el viernes 25 de diciembre.",
     "O Natal é... A. no domingo, 20 · B. na sexta, 25 de dezembro · C. na segunda, 21", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Usa las palabras del cuadro.")
e.para("dupla · fila · esgotar · vela · estreia · palco", 17, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completar la frase", "dupla", "dupla = dos cantantes juntos",
     "Sandy & Junior são uma ___ famosa.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "fila", "fila virtual = la espera en internet para comprar la entrada",
     "363 mil pessoas ficaram na ___ virtual.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "esgotar", "esgotar = vender todas las entradas",
     "Os ingressos vão ___ em poucas horas.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "vela", "vela = la luz del Adviento",
     "No domingo, 20, acende-se a quarta ___.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completar la frase", "estreia", "estreia = la primera exhibición de una película",
     "A ___ de «Sócrates Brasileiro» foi na sexta, 4.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "palco", "palco = el lugar donde canta el cantante",
     "Sandy & Junior voltam ao ___ em julho de 2027.", instr="Completa", size=20, gap=8)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("Completa con el verbo en pasado (pretérito perfecto).")
e.ex("B1", "Completar la frase", "anunciaram", "anunciar en pasado (ellos): anunciaram",
     "Sandy & Junior ___ (anunciar) a volta aos palcos.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "esgotou", "esgotar en pasado (ella): esgotou",
     "A pré-venda ___ (esgotar) em menos de duas horas.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "estreou", "estrear en pasado (él): estreou",
     "«Sócrates Brasileiro» ___ (estrear) na sexta, 4.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "acendeu", "acender en pasado (ella): acendeu",
     "A terceira vela ___ (acender) no domingo, 13.", instr="Completa", size=20, gap=8)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("Pon las palabras en el orden correcto.")
e.ex("B1", "Construir la frase", "Sandy & Junior voltam em julho.", "sujeto + verbo + tiempo",
     "sandy & junior / voltam / em julho → ___", instr="Construye", size=20, gap=8)
e.ex("A2", "Construir la frase", "A quarta vela é roxa.", "sujeto + verbo + adjetivo",
     "a quarta vela / é / roxa → ___", instr="Construye", size=20, gap=8)
e.ex("B1", "Construir la frase", "O Natal é na sexta, 25 de dezembro.", "sujeto + verbo + tiempo",
     "o natal / é / na sexta, 25 de dezembro → ___", instr="Construye", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE", "A Lucerna", "NÍVEL B1 · O fim da temporada")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("O Palmeiras é penta — e a temporada acabou", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("No domingo, 6, o Palmeiras venceu o Grêmio por 2 a 1, no Mané Garrincha, em Brasília, e é o pentacampeão da Copa do Brasil. Flaco López e Jhon Arias marcaram no primeiro tempo; Wallace descontou no segundo. Foi a primeira final em jogo único em 38 edições da Copa — e o Palmeiras segurou o resultado mesmo com um jogador a menos no fim, diante de mais de 67 mil torcedores. É o quinto título do Palmeiras na Copa — depois de 1998, 2012, 2015 e 2020. O Verdão agora tem cinco taças, como Grêmio e Flamengo; só o Cruzeiro tem mais, com seis.")
f.para("E o Brasileirão também já tem dono: o Flamengo é o campeão, com 82 pontos — o título foi decidido em 21 de novembro, no empate por 1 a 1 com o Palmeiras, e a taça foi erguida no Maracanã depois do 0 a 0 com a Chapecoense, na rodada 38. Na conta do clube, é o décimo título brasileiro — a conta inclui a Copa União de 1987; no registro oficial, são nove, porque o Supremo reconhece o Sport como o único campeão de 1987. O Palmeiras ficou em segundo, com 75 pontos. Botafogo e Internacional caíram para a Série B; o Grêmio se salvou ao vencer o Mirassol por 1 a 0. E Pedro, do Flamengo, foi o artilheiro, com 21 gols — empatado com Viveros, do Athletico-PR.")
f.para("E a Supercopa já tem data: no domingo, 24 de janeiro de 2027, Flamengo e Palmeiras decidem o primeiro título do ano — o campeão brasileiro contra o campeão da Copa. É o tira-teima entre os dois clubes: já se enfrentaram duas vezes na Supercopa, com uma vitória para cada lado.")
f.para("E em Portugal o futebol continua: o campeonato está no meio, e o Brasil já está de férias. Na jornada do fim de semana de 5 e 6 de dezembro, o Braga venceu pela margem mínima, o Porto empatou por 2 a 2 com o Santa Clara e o Benfica goleou o Nacional por 4 a 0. E a seleção feminina de Portugal não se classificou para a Copa do Mundo de 2027, depois de perder para a Islândia. Dois países, uma língua — e duas temporadas em tempos diferentes.")
f.gloss("penta — cinco veces campeón · artilheiro — quien marca más goles · cair — bajar a la Série B · rodada — los partidos de una semana del campeonato · goleou — ganó por muchos goles.")
f.end_report()

# col 3: data box + e você (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Flamengo, 82 pontos — o campeão brasileiro. Palmeiras, 75 pontos — o segundo. Palmeiras 2 × 1 Grêmio — o penta da Copa. Pedro, 21 gols — o artilheiro. Benfica 4 × 0 Nacional — a goleada em Portugal.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "¿Y tú? ¿Quién fue el mejor jugador de la temporada — Pedro, del Flamengo, o Flaco López, del Palmeiras? Escribe dos frases en portugués y mándalas a la redacción."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1120
p.text(MX, ty, "O FIM DA TEMPORADA, DIA A DIA", 26, "sans", True, OLIVE)
rows = [
    ("Sáb 21.11", "Brasileirão", "Palmeiras 1 × 1 Flamengo — o título é decidido"),
    ("Qua 02.12", "Brasileirão", "Flamengo 0 × 0 Chapecoense — a festa da taça no Maracanã"),
    ("Qua 02.12", "Brasileirão", "Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem"),
    ("Sáb 05.12", "Portugal", "Braga vence; Porto 2 × 2 Santa Clara"),
    ("Sáb 05.12", "Portugal", "Benfica 4 × 0 Nacional"),
    ("Dom 06.12", "Copa do Brasil", "Palmeiras 2 × 1 Grêmio — o penta, no Mané Garrincha"),
    ("Dom 24.01", "Supercopa 2027", "Flamengo × Palmeiras — o primeiro título do ano (prévia)"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Nota: esta edição fechou em 7 de dezembro. A final da Copa foi no dia 6 de dezembro, e os jogos de novembro e de 2 de dezembro já tinham acontecido — os resultados acima são os oficiais."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1640
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Lee el texto de la página 4 y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "A", "La final fue Palmeiras 2 × 1 Grêmio, en el Mané Garrincha.",
     "A final da Copa do Brasil foi... A. Palmeiras 2 × 1 Grêmio · B. Grêmio 2 × 1 Palmeiras · C. 0 a 0", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "El Palmeiras tiene 5 títulos de Copa; solo el Cruzeiro tiene más, con 6.",
     "O Palmeiras é pentacampeão da Copa: tem... A. 5 títulos · B. 6 títulos · C. 4 títulos", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "El Flamengo es el campeón brasileño con 82 puntos.",
     "O Flamengo é o campeão brasileiro com... A. 82 pontos · B. 75 pontos · C. 21 pontos", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "Botafogo e Internacional descendieron; el Grêmio se salvó.",
     "Quem caiu para a Série B? A. Botafogo e Internacional · B. Grêmio e Mirassol · C. Flamengo e Palmeiras", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "En Portugal, el Benfica goleó al Nacional por 4 a 0.",
     "Em Portugal, o Benfica... A. goleou o Nacional por 4 a 0 · B. empatou por 2 a 2 · C. perdeu para o Porto", size=20, gap=8)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "Relacionar las palabras",
            ["o penta", "o artilheiro", "cair", "a goleada"],
            ["cinco vezes campeão",
             "quem faz mais gols",
             "descer para a Série B",
             "vencer por muitos gols"],
            ["a", "b", "c", "d"],
            ["penta = cinco veces campeón (a)", "artilheiro = quien marca más goles (b)", "cair = bajar a la Série B (c)", "goleada = ganar por muchos goles (d)"],
            instr="Relaciona cada palabra")
e.head("C　COMPARATIVOS", 25)
e.bridge("Completa con la forma correcta del comparativo.")
e.ex("B1", "Completar la frase", "mais", "82 es más que 75: mais",
     "82 pontos são ___ do que 75 pontos. (mais / menos)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "menos", "5 es menos que 6: menos",
     "5 títulos são ___ do que 6 títulos. (mais / menos)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "mais", "4 es más que 2: mais",
     "4 gols são ___ do que 2 gols. (mais / menos)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "menos", "21 es menos que 82: menos",
     "21 gols são ___ do que 82 pontos. (mais / menos)", instr="Completa", size=20, gap=8)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("Completa con el verbo en pasado (pretérito perfecto).")
e.ex("B1", "Completar la frase", "venceu", "vencer en pasado (él): venceu",
     "O Palmeiras ___ (vencer) o Grêmio por 2 a 1.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "marcaram", "marcar en pasado (ellos): marcaram",
     "Flaco López e Jhon Arias ___ (marcar) no primeiro tempo.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "descontou", "descontar en pasado (él): descontou",
     "Wallace ___ (descontar) no segundo tempo.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "caíram", "cair en pasado (ellos): caíram",
     "Botafogo e Internacional ___ (cair) para a Série B.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "goleou", "golear en pasado (él): goleou",
     "O Benfica ___ (golear) o Nacional por 4 a 0.", instr="Completa", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
