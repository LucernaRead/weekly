# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS", "A Lucerna", "A grande prova da semana + todas as respostas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "Completar la frase", "A", "El lunes 7 es el segundo día de la Fuvest.",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "El 13.º se paga en dos cuotas: noviembre y diciembre.",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "El Flamengo es el campeón con 82 puntos.",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 82 · B. 75)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "El Palmeiras es pentacampeón: 5 títulos de Copa.",
     "O Palmeiras é o pentacampeão da Copa do Brasil: ___ títulos. (A. 5 · B. 6)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "La Mega da Virada tiene un premio estimado de más de R$ 1.000 millones.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "La cuarta vela, la morada, se enciende el domingo 20.",
     "A quarta vela do Advento acende-se no dia ___ de dezembro. (A. 20 · B. 13)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "La segunda fase de la Fuvest es el domingo 6.",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "El sorteo de la Mega da Virada es a las 11 h del viernes 1.º de enero.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Opción múltiple", "A", "La segunda cuota llega hasta el viernes 18.",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "Opción múltiple", "B", "La primera cuota es la mitad del salario, sin descuento.",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "Opción múltiple", "B", "El premio no se acumula: va para la quina.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "Opción múltiple", "A", "La final fue Palmeiras × Grêmio, en el Mané Garrincha.",
     "A final da Copa foi entre... A. Palmeiras e Grêmio · B. Flamengo e Chapecoense · C. Grêmio e Mirassol", size=14.5, gap=0)
f.ex("B1", "Opción múltiple", "A", "El Premio Multishow 2026 es el miércoles 9.",
     "O Prêmio Multishow 2026 é... A. na quarta, 9 · B. no domingo, 20 · C. na sexta, 25", size=14.5, gap=0)
f.ex("A2", "Opción múltiple", "A", "La corona del Adviento tiene cuatro velas: tres moradas y una rosa.",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "Opción múltiple", "A", "El 50,4 % es la parte de la covid en las muertes por SRAG con virus identificado.",
     "O número 50,4%, na página 6, mede... A. a parte da covid nas mortes por SRAG · B. os casos leves · C. o preço do bacalhau", size=14.5, gap=0)
f.ex("B1", "Opción múltiple", "C", "Thomas Nast es el dibujante de «Merry Old Santa Claus» (1881).",
     "Thomas Nast, no desenho da página 7, é... A. um jogador · B. um compositor · C. um desenhista", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Rafael mora em São Paulo. No domingo, 6, ele assistiu à final da Copa com a família: Palmeiras 2 × 1 Grêmio. Na segunda, 7, ele conferiu o resultado da Unesp na internet. Na quarta, 16, ele vai ao cinema ver «Vingadores: Doutor Destino». Na sexta, 18, chega a segunda parcela do 13º. No domingo, 20, ele acende a quarta vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "Opción múltiple", "B", "Rafael vive en São Paulo.",
     "Onde mora Rafael? A. no Rio de Janeiro · B. em São Paulo · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "Opción múltiple", "B", "El lunes 7, él consulta el resultado de la Unesp.",
     "Na segunda, 7, Rafael... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "Opción múltiple", "A", "El miércoles 16, él va al cine a ver «Vengadores».",
     "Na quarta, 16, Rafael... A. vai ao cinema ver «Vingadores» · B. vai ao cinema ver «Duna» · C. fica em casa", size=14.5, gap=0)
f.ex("A2", "Opción múltiple", "A", "El domingo 20, él enciende la cuarta vela del Adviento.",
     "No domingo, 20, Rafael... A. acende a quarta vela do Advento · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Construir la frase", "O 13º chega na sexta.", "sujeto + verbo + tiempo",
     "o 13º / chega / na sexta → ___", instr="Construye", size=14.5, gap=0)
f.ex("B1", "Construir la frase", "O Palmeiras venceu por 2 a 1.", "sujeto + verbo + resultado",
     "o palmeiras / venceu / por 2 a 1 → ___", instr="Construye", size=14.5, gap=0)
f.ex("B1", "Construir la frase", "A Mega tem mais de R$ 1 bilhão.", "sujeto + verbo + medida",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="Construye", size=14.5, gap=0)
f.ex("B1", "Construir la frase", "O Natal é na sexta, 25.", "sujeto + verbo + tiempo",
     "o natal / é / na sexta, 25 → ___", instr="Construye", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Reescribir", "O Palmeiras venceu o Grêmio.", "En pasado, «vence» se convierte en «venceu».",
     "O Palmeiras vence o Grêmio. → No passado: ___", instr="Reescribe", size=14.5, gap=0)
f.ex("B1", "Reescribir", "«Duna» vai estrear na quinta.", "En futuro, usa «vai + infinitivo».",
     "«Duna» estreia na quinta. → No futuro: ___", instr="Reescribe", size=14.5, gap=0)
f.ex("B1", "Reescribir", "A covid subiu em dez estados.", "En pasado, «sobe» se convierte en «subiu».",
     "A covid sobe em dez estados. → No passado: ___", instr="Reescribe", size=14.5, gap=0)
f.ex("B2", "Reescribir", "O verão começará na segunda, 21.", "En futuro, «começa» se convierte en «começará».",
     "O verão começa na segunda, 21. → No futuro: ___", instr="Reescribe", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Relacionar las palabras",
            ["a estreia", "o 13º salário", "a vela", "o penta"],
            ["o salário extra de dezembro",
             "a primeira exibição de um filme",
             "a luz que se acende no Advento",
             "cinco vezes campeão"],
            ["b", "a", "c", "d"],
            ["estreia = la primera exhibición de una película (b)", "13º = el salario extra de diciembre (a)", "vela = la luz que se enciende en el Adviento (c)", "penta = cinco veces campeón (d)"],
            instr="Relaciona cada palabra")
f.head("G　NO CINEMA", 22, OLIVE, 5)
f.ex("B1", "Completar la frase", "A", "«Vengadores» se estrena el miércoles 16.",
     "— «Vingadores» estreia na ___? (A. quarta, 16 · B. quinta, 17)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "«Dune» se estrena el jueves 17.",
     "— «Duna» estreia na ___? (A. quinta, 17 · B. sexta, 18)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "El sorteo de la Mega es el 1.º de enero.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "La apuesta simple cuesta R$ 6,00.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "«Obrigado» = gracias.",
     "— Bom filme! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querido amigo, o fim de ano chegou no Brasil. "
          "No domingo, 6, assisti à final da Copa com a família: Palmeiras 2 × 1 Grêmio, no Mané Garrincha. "
          "Foi uma festa. "
          "Na segunda, 7, conferi o resultado da Unesp na internet. "
          "Na quarta, 16, vou ao cinema ver «Vingadores: Doutor Destino». "
          "Na quinta, 17, é a vez de «Duna: Parte Três». "
          "Na sexta, 18, chega a segunda parcela do 13º. "
          "No domingo, 20, acendo a quarta vela do Advento com a família. "
          "O Natal está chegando — e eu te desejo um Feliz Natal, com luz, música e notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"Pregunta abierta (sin respuesta única); el modelo, de {NWORDS} palabras, está abajo.")
f.ex("B1", "Redacción", "Texto modelo abaixo", f"Texto modelo abajo ({NWORDS} palabras)",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (o cinema, o 13º, a final da Copa).", instr="Escribe", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Copacabana, c. 1927-1933 (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "El barrio de Copacabana, en Río, entre 1927 y 1933: el sábado 26, el Palco Rio recibe el Encontro de Natal.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Todas las respuestas, por página — busca el número de la pregunta", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Cada pregunta trae una nota corta. El ✓ marca la pregunta abierta.", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Página {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Redacción":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.14, gap=0, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-avaliacao.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
