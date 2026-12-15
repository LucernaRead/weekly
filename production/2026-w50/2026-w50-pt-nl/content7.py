# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LÍNGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LÍNGUA　Taal", "A Lucerna", "De taal centraal　Três níveis, três ferramentas　Drie niveaus, drie instrumenten")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　O 13º E AS DATAS", 24)
a.para("Para falar do 13º, usamos «em» com a data: «em 18 de dezembro». E, para o dia, «na sexta, 18». E o verbo da semana é «cair»: o 13º cai na conta na sexta, 18.", 21.5)
a.para("E «a segunda parcela» é a expressão da semana: é a parte do 13º que vem em dezembro, com os descontos. «A parcela» é uma parte do pagamento: a primeira parcela é metade do salário.", 21.5)
a.bridge("Om over de 13e maand te praten, gebruik je «em» met de datum («em 18 de dezembro») en «na sexta, 18» voor de dag; het werkwoord «cair» en het woord «parcela».")
a.ex("A2", "Zinnen aanvullen", "em", "«em» met de datum: em 18 de dezembro",
     "A segunda parcela é ___ 18 de dezembro.", instr="Vul in", size=20.5, gap=10)
a.ex("A2", "Zinnen aanvullen", "na", "«cair na conta»: het geld komt op de rekening",
     "O 13º cai ___ conta na sexta, 18.", instr="Vul in", size=20.5, gap=10)
a.ex("A2", "Zinnen aanvullen", "é", "«ser» in de tegenwoordige tijd (zij): é",
     "Que dia ___ (ser) a final da Copa?", instr="Vul in", size=20.5, gap=10)
a.ex("A2", "Meerkeuze", "B", "«comparar»: de vorm van «nós» is «comparamos»",
     "«Nós ___ os preços antes de comprar.» A. compara · B. comparamos · C. comparo", size=20.5, gap=10)
a.end_report()
a_end = a.y

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar a final em Montevidéu, usamos o pretérito perfeito: o Palmeiras venceu, Sosa marcou, Antonelli venceu. Vencer é regular no perfeito: eu venci, ele venceu.", 21.5)
b.para("E o modelo é simples: vencer → venceu; marcar → marcou; empatar → empatou. Atenção às formas do plural: venceram, marcaram, empataram.", 21.5)
b.bridge("Om de finale in Montevideo te vertellen, gebruik je de pretérito perfeito: vencer, marcar en empatar in de verleden tijd, enkelvoud en meervoud.")
b.ex("B1", "Zinnen aanvullen", "venceu", "«vencer» in de verleden tijd: venceu",
     "O Palmeiras ___ (vencer) por 1 a 0.", instr="Vul in", size=20.5, gap=10)
b.ex("B1", "Zinnen aanvullen", "marcou", "«marcar» in de verleden tijd: marcou",
     "Sosa ___ (marcar) aos 52 minutos.", instr="Vul in", size=20.5, gap=10)
b.ex("B1", "Zinnen aanvullen", "empataram", "«empatar» in de verleden tijd (zij): empataram",
     "Flamengo e Coritiba ___ (empatar) por 2 a 2.", instr="Vul in", size=20.5, gap=10)
b.ex("B1", "Meerkeuze", "B", "«venceram» is de verleden tijd van «vencer» in het meervoud",
     "«Os jogadores ___ por 1 a 0.» A. vencem · B. venceram · C. vencerão", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a final, o país para.» «Se o Palmeiras ganhar a Copa, é o quinto título.»", 21.5)
c.para("E a crase marca a hora: «às 21h30», «às 16h», «à meia-noite». Chegar → chegar; ganhar → ganhar; ser → for; ter → tiver. Não confunda com o presente: é a gramática das hipóteses sobre as finais.", 21.5)
c.bridge("Na «quando», «se» en «quem» gebruik je de futuro do subjuntivo: chegar, ganhar, for, tiver. En de crase markeert de tijd: «às 21h30».")
c.ex("B2", "Zinnen aanvullen", "chegar", "«quando» + futuro do subjuntivo: chegar",
     "Quando ___ (chegar) a final, o país para.", instr="Vul in", size=20.5, gap=10)
c.ex("B2", "Zinnen aanvullen", "ganhar", "«se» + futuro do subjuntivo: ganhar",
     "Se o Palmeiras ___ (ganhar) a Copa, é o quinto título.", instr="Vul in", size=20.5, gap=10)
c.ex("B2", "Zinnen aanvullen", "tiver", "«quem» + futuro do subjuntivo: tiver",
     "Quem ___ (ter) ingresso vai ao estádio.", instr="Vul in", size=20.5, gap=10)
c.ex("B2", "Meerkeuze", "B", "«quando» + de toekomst vraagt om de subjuntivo «levantar»",
     "«Quando ___ a taça, o Maracanã canta.» A. levanta · B. levantar · C. levante", size=20.5, gap=10)
c.end_report()

# ---- image under the A2 column: Os Lusíadas, 1572 ----
iy7 = a_end + 30
image(p, "lusiadas.jpg", COLX[0] + 81, iy7, 260, 392)
caption(p, COLX[0], iy7 + 392, CW,
        "De eerste editie van «Os Lusíadas», van Luís de Camões, Lissabon, 1572: de Portugese taal al meer dan 450 jaar in druk.",
        "Domínio público / Wikimedia Commons")
print("P7 image ends ~", iy7 + 392 + 110)

# ---- col 3: erros comuns + a palavra + cartas ----
bx = COLX[3]
errs = [
    ("«O Palmeiras é o campeão de 2025.»", "→ «É o campeão de 2026.» O tetra veio no sábado, 28."),
    ("«A final da Copa é no dia 6 de novembro.»", "→ «É no dia 6 de dezembro.» A final é no domingo, 6 de dezembro."),
    ("«A rodada 38 é no domingo, 6.»", "→ «É na quarta, 2.» A rodada 38 é na quarta, 2, às 21h30."),
    ("«A Fuvest é no sábado, 5.»", "→ «É no domingo, 6.» A Fuvest é no domingo, 6, e na segunda, 7."),
]
eh = 86 + sum(52 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 21.5 * 1.36 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 20.5 * 1.36 + 10 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERROS COMUNS　Veel fouten", 21, "sans", True, OLIVE)
yy3 += 54
for wrong, right in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36) + 10
wy = 200 + eh + 22
wt = "« a taça »: o troféu do campeão. «O campeão» é quem ganha o título."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("a taça = de trofee; o campeão = wie wint.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA　Het woord", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "a taça = de trofee; o campeão = wie wint.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Vou comparar os preços antes de comprar o presente de Natal. Boas compras!» — EXEMPLO DA REDAÇÃO"
lab = "Voorbeeld van de redactie — geen echte brief. Stuur je brieven naar de redactie!"
disc_nl = "Nota van de redactie: geen echte brieven en geen beste teksten van VOL.6 — het voorbeeld blijft, de belofte gaat mee naar VOL.8."
lh = 115 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 21.5 * 1.42 + 20 + len(wrap(lab, "sans", False, 20, CW - 44)) * 20 * 1.42 + 10 + len(wrap(disc_nl, "serif", False, 21.5, CW - 44)) * 21.5 * 1.42
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DOS LEITORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, lab, 20, "sans", False, GREY, CW - 44, 1.42)
p.para(bx + 22, yy3 + 10, disc_nl, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases da semana (verbatim from this issue) ----
fy = max(1712, ly + lh + 36)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DA SEMANA　De zinnen van de week (woord voor woord uit dit nummer)", 27, "sans", True, OLIVE)
quotes = [
    ("«Grêmio × Palmeiras: a final em jogo único»", "De titel van de voorpagina.", "Página 1"),
    ("«o Palmeiras venceu o Estudiantes por 1 a 0»", "De vierde Libertadores-titel.", "Página 1"),
    ("«a segunda parcela do 13º chega na sexta, 18»", "Het geld van december.", "Página 2"),
    ("«no domingo, 13, acende-se a terceira vela»", "De roze Adventskaars.", "Página 3"),
    ("«dez jogos, uma taça e duas vagas no Z-4»", "De laatste speelronde van het Brasileirão.", "Página 4"),
    ("«a final e a Fuvest no mesmo dia»", "Zondag 6, twee evenementen.", "Página 5"),
    ("«o mínimo previsto é de R$ 1.741»", "Het minimumloon van 2027.", "Página 6"),
    ("«A árvore do Ibirapuera tem 57 metros»", "De hoogste boom van São Paulo.", "Página 3"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 96
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- próxima semana ----
py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　Volgende week (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Domingo, 20 de dezembro: a quarta vela do Advento — e o verão começa na segunda, 21, às 17h50. Terça, 15, e quarta, 16: a reaplicação do Enem. Quarta, 16: estreia «Vingadores: Doutor Destino». Quinta, 17: estreia «Duna: Parte Três». Sábado, 26: o Encontro de Natal no Rio. E na sexta, 25: o Natal. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
