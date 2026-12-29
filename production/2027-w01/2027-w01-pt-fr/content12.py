# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · CAPA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 11　ONZIÈME ÉDITION", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "CHAQUE SEMAINE EN PORTUGAIS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "4 AU 10 JANVIER 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "A Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "HEBDOMADAIRE PORTUGAIS　VOL.11　LA REPRISE　L'INVESTITURE　LA COUPE", 34, "serif", True, OLIVE, anchor="middle", spacing=0)
p.text(975, 372, "TEXTES EN PORTUGAIS　EXPLICATIONS EN FRANÇAIS — POUR LES LECTEURS FRANCOPHONES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "SEGUNDA, 4: O ANO COMEÇA DE VERDADE!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Segunda: aulas e mercado. Terça: a posse. Sábado: a final da Taça.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "A SEMANA DO RECOMEÇO", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "DE 4 A 10 DE JANEIRO", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "A NOTÍCIA　A manchete", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Segunda de recomeço: aulas e mercado abrem juntos", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Da redação da Lucerna　Nível de leitura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Na segunda, 4, Portugal volta às aulas e o mercado abre. Os alunos das escolas públicas do continente começam o segundo período, até 19 de março; na Madeira, o regresso é no mesmo dia. É a primeira segunda-feira do ano: mochila, autocarro e o despertador outra vez — o ano começa de verdade agora.")
f.para("E o futebol português abre a mesma porta: na segunda, 4, começa a janela de transferências de inverno, o período em que os clubes podem inscrever jogadores novos. O prazo nacional vai até 1º de fevereiro, às 23h59 — mas o calendário da FIFA indica 6 de fevereiro. [TO-FILL: data oficial de fecho da janela, 1º ou 6 de fevereiro]")
f.para("No Brasil, a semana é de posse: na terça, 5, o presidente toma posse em Brasília — pela primeira vez, não no dia 1º. Na quarta, 6, é a vez dos governadores. A mudança vem da Emenda 111, de 2021. E a quarta também é o Dia de Reis: bolo-rei em Portugal, Folia de Reis no Brasil.")
f.para("E a bola não para: na terça, 5, FC Porto e Benfica jogam a meia-final da Taça da Liga, em Leiria; na quarta, 6, o Sporting enfrenta o Famalicão; a final é no sábado, 9. No Brasil, a Copinha entra na reta final dos grupos e, de sexta, 8, a domingo, 10, as Casas de Vidro do BBB 27 abrem nas cinco regiões.")
f.para("E ficam os resultados da virada por registrar. [TO-FILL: dérbi Benfica × Sporting, 29 de dezembro] [TO-FILL: campeões da São Silvestre, 31 de dezembro] [TO-FILL: números da Mega da Virada, 1º de janeiro] (Páginas 4 e 6)")
f.bridge("recomeço — recommencer après la pause · período — la partie de l'année scolaire · janela — la période des transferts au football · posse — le début officiel d'un mandat · rumor — une nouvelle non confirmée.")
f.box("A SEMANA EM NÚMEROS", [
    ("4 — a volta às aulas em Portugal", "serif", False, INK, 20, 1.35),
    ("5 — a posse do presidente, na terça", "serif", False, INK, 20, 1.35),
    ("6 — o Dia de Reis e os governadores", "serif", False, INK, 20, 1.35),
    ("9 — a final da Taça da Liga, em Leiria", "serif", False, INK, 20, 1.35),
])
f.head("AGORA VOCÊ　Vamos praticar", 25)
f.ex("A2", "Compléter des phrases", "4", "Reprise des cours lundi 4 janvier, au Portugal.",
     "As aulas voltam na segunda, ___ de janeiro.", size=19, gap=4)
f.ex("A2", "Compléter des phrases", "19", "Le deuxième trimestre va jusqu'au 19 mars.",
     "O segundo período vai até ___ de março.", size=19, gap=4)
f.ex("A2", "Compléter des phrases", "5", "L'investiture du président : mardi 5 janvier.",
     "A posse do presidente é na terça, ___ de janeiro.", size=19, gap=4)
f.ex("A2", "Compléter des phrases", "6", "L'Épiphanie tombe mercredi 6 janvier.",
     "O Dia de Reis é na quarta, ___ de janeiro.", size=19, gap=4)
f.ex("B1", "Compléter des phrases", "20h15", "FC Porto–Benfica mardi 5 à 20h15.",
     "FC Porto e Benfica jogam às ___ de terça, 5.", size=19, gap=4)
f.ex("B1", "Compléter des phrases", "9", "La finale de la Taça da Liga : samedi 9 janvier.",
     "A final da Taça da Liga é no sábado, ___ de janeiro.", size=19, gap=4)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
semana = ["Seg 4 — as aulas voltam em Portugal; abre o mercado.",
          "Ter 5 — a posse do presidente; Porto × Benfica em Leiria.",
          "Qua 6 — o Dia de Reis; a posse dos governadores.",
          "Qui 7 — «Jumanji: Mundo Real» estreia no cinema.",
          "Sex 8 — as Casas de Vidro do BBB 27 abrem.",
          "Sáb 9 — a final da Taça da Liga, às 20h15.",
          "Dom 10 — a Copinha na reta final dos grupos."]
LHS = 21.5 * 1.35
sh = 104 + sum(8 + len(wrap(t, "serif", False, 21.5, gw - 44)) * LHS + 6 for t in semana) + 16
p.rect(gx, gy, gw, sh, fill=BOX)
p.text(gx + 22, gy + 40, "A SEMANA, DIA A DIA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "4 a 10 de janeiro de 2027", 19, "sans", False, GREY)
yy = gy + 104
for t in semana:
    yy = p.para(gx + 22, yy + 8, t, 21.5, "serif", False, INK, gw - 44, 1.35) + 6
print("P1 col3 semana ends", gy + sh)

sy = gy + sh + 26
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "NESTA EDIÇÃO", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "Rotina e saldos", "A2"),
    ("Pág. 3", "Os Reis e o bolo-rei", "A2→B1"),
    ("Pág. 4", "Taça, Copinha, mercado", "B1"),
    ("Pág. 5", "BBB e a contagem", "B1"),
    ("Pág. 6", "A posse e os números", "B2"),
    ("Pág. 7", "O recomeço e as datas", "A2→B2"),
    ("Pág. 8", "Exercícios e respostas", "todos"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = sy + 340 + 26
p.text(gx, my + 24, "A PALAVRA DA SEMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« o recomeço »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "recommencer après la pause : l'école, le travail et le football reprennent ensemble.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "o recomeço = recommencer ; a pausa = le temps de repos.", 19, "sans", False, GREY, gw, 1.35)
print("P1 col3 ends", wy + 60)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "terreiro.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Le Terreiro do Paço, à Lisbonne, en 1662 : lundi 4, la ville reprend l'école et le travail après les fêtes.",
        "Pintura: Dirk Stoop / Wikimedia Commons — Domínio público")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-tv")
f2.head("A SEMANA EM DOIS TEMPOS", 25)
f2.para("Terça, 5: a posse do presidente em Brasília e, à noite, Porto × Benfica em Leiria.", 21.5)
f2.para("Sábado, 9: a final da Taça da Liga. E no domingo, 10, a Copinha decide os grupos.", 21.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 474, fill=BOX)
p.text(bx + 22, 1914, "EM POUCAS PALAVRAS", 24, "sans", True, OLIVE)
brefs = [
    ("A VOLTA ÀS AULAS", "Na segunda, 4, Portugal começa o segundo período. (Página 2)"),
    ("A POSSE NOVA", "O presidente toma posse na terça, 5 — não no dia 1º. (Página 6)"),
    ("A TAÇA DA LIGA", "Meias na terça e na quarta; final no sábado, 9, em Leiria."),
]
byy = 1938
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2350
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÂMPAGO", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lisez la une et choisissez la bonne réponse. Les réponses sont à la page 8.", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Choix multiple", "A", "Reprise des cours lundi 4 janvier, au Portugal.",
      "As aulas voltam em Portugal... A. na segunda, 4 · B. na sexta, 1º · C. no domingo, 10", size=21)
qf.ex("A2", "Choix multiple", "B", "L'investiture du président : mardi 5 janvier.",
      "A posse do presidente é... A. no dia 1º · B. na terça, 5 · C. no dia 11", size=21)
qf.ex("A2", "Choix multiple", "A", "La finale de la Taça da Liga : samedi 9 janvier.",
      "A final da Taça da Liga é... A. no sábado, 9 · B. na segunda, 4 · C. no domingo, 10", size=21)
qf.ex("A2", "Choix multiple", "C", "L'Épiphanie tombe mercredi 6 janvier.",
      "O Dia de Reis é... A. no dia 25 · B. no dia 1º · C. na quarta, 6", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-capa.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA", "A Lucerna", "NÍVEL A2 · A rotina volta e os saldos começam")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("A rotina volta — e as lojas baixam os preços", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2")
f.para("Na segunda, 4 de janeiro, Portugal acorda cedo outra vez: as aulas voltam depois da pausa de Natal, de 16 a 31 de dezembro, e do feriado de Ano Novo, na sexta, 1º. O segundo período vai de 4 de janeiro a 19 de março, com uma pausa de Carnaval de 8 a 10 de fevereiro. Nas escolas com semestres, o calendário pode ser outro — por isso, cada família confirma as datas no seu agrupamento. Janeiro tem, em regra, 20 dias de aulas.")
f.para("E as lojas estão em saldos: em Portugal, não há uma data oficial para todas. Cada loja escolhe o seu período, até 124 dias por ano, e avisa a ASAE, a autoridade que fiscaliza o comércio. A Zara abriu online no dia 26 de dezembro, às 22h, e nas lojas no dia 27; os outlets de Alcochete e de Vila do Conde vão de 26 de dezembro a 28 de fevereiro, com descontos até 80%. Em janeiro, os preços baixam mais — e a fase final é em fevereiro.")
f.para("Mas atenção à etiqueta: o desconto tem de ser calculado sobre o preço mais baixo dos 30 dias anteriores, incluindo promoções. Uma saia de 35,95 € por 12,99 € é menos 63% — se o preço de referência for mesmo o mais baixo do mês. Ler um saldo é perguntar: desconto sobre qual preço? A loja tem de mostrar o preço anterior, o tipo de venda e as datas.")
f.para("No Brasil, janeiro é o mês das contas e do salário novo: o salário mínimo de R$ 1.743 vale desde o dia 1º, mas o salário de janeiro só é pago em fevereiro. E é a primeira semana completa com a jornada de 42 horas e dois descansos, a regra nova desde 16 de dezembro. Quem trabalha no comércio, no hotel ou no restaurante sente as duas mudanças ao mesmo tempo: salário maior, semana mais curta.")
f.para("E os dois países têm calendários opostos: em Portugal, casaco, aulas e saldos de inverno; no Brasil, verão, férias escolares até fevereiro e a Copinha na televisão de manhã. A mesma língua, dois janeiros: um de mochila, outro de chinelo. Na quarta, 6, os dois celebram o Dia de Reis — e desmontam a árvore de Natal.")
f.para("E a semana pede organização: na segunda, o trânsito volta às cidades; na terça e na quarta, as posses enchem Brasília e as capitais dos estados de autoridades e jornalistas. Quem viaja para Leiria, para a Taça da Liga, encontra bilhetes das meias-finais de 16 a 26 euros — e a venda para a final de sábado, com bilhetes desde 21 euros, abre na quinta, 7, quando os finalistas já são conhecidos.")
f.para("E quem fica em casa também tem programa: a Copinha todos os dias, o cinema novo na quinta, 7, e as Casas de Vidro do BBB a partir de sexta, 8. Janeiro começa devagar, mas esta semana já tem escola, saldos, posse, futebol e televisão. É o recomeço — com a agenda cheia outra vez.")
f.head("VAI AOS SALDOS?", 25)
f.para("Compare o preço anterior, o mais baixo dos 30 dias — e não compre só porque a etiqueta diz «menos 70%».", 23.5)
f.box("PARA NÃO ERRAR", [
    ("«Saldos não têm data oficial em Portugal.» Cada loja escolhe o período, até 124 dias por ano, com aviso à ASAE.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("saldos — les remises des magasins pour écouler le stock · etiqueta — l'étiquette avec le prix · período — la partie de l'année scolaire · agrupamento — le groupe d'écoles d'un même secteur · rotina — le rythme normal des jours.")
f.end_report()

ix = COLX[3]
facts = ["O segundo período vai de 4 de janeiro a 19 de março.",
         "Os saldos podem durar até 124 dias por ano em cada loja.",
         "O desconto é sobre o preço mais baixo dos 30 dias anteriores."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 38
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "VOCÊ SABIA?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Et vous ? Votre janvier, c'est cartable ou tongs — cours ou vacances ? Écrivez deux phrases en portugais et envoyez-les à la rédaction : les meilleures paraîtront page 7, «Cartas dos leitores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "ipanema.jpg", ix, iy3, CW, 460)
caption(p, ix, iy3 + 460, CW,
        "Ipanema et Leblon, à Rio de Janeiro : pendant que le Portugal reprend l'école, le Brésil est en vacances d'été.",
        "Foto: Wilfredor / Wikimedia Commons — CC0")
print("P2 col3 ends", iy3 + 460 + 110)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "A SEMANA DO RECOMEÇO, DIA A DIA", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Da escola à final da Taça", 20, "sans", False, GREY, anchor="end")
times = [
    ("SEG 4", "as aulas voltam em Portugal; abre o mercado"),
    ("TER 5", "a posse do presidente; Porto × Benfica"),
    ("QUA 6", "o Dia de Reis; a posse dos governadores"),
    ("SÁB 9", "a final da Taça da Liga, em Leiria"),
]
for i, (t, lab) in enumerate(times):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 116, t, 32, "serif", True, OLIVE)
    p.para(bx + 170, dy + 92, lab, 21.5, "serif", False, INK, CW - 192, 1.36)
p.para(MX, dy + 234, "Atenção: os saldos não têm data única em Portugal — cada loja escolhe o seu período. O desconto é sobre o preço mais baixo dos 30 dias anteriores.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Les réponses sont à la page 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　COMPREENSÃO", 22)
e.bridge("Lisez le texte de la page 2 et choisissez la bonne réponse.")
e.ex("A2", "Choix multiple", "A", "Le deuxième trimestre commence lundi 4 janvier.",
     "O segundo período, em Portugal, começa... A. na segunda, 4 de janeiro · B. no dia 1º · C. em fevereiro", size=20, gap=8)
e.ex("A2", "Choix multiple", "B", "Pas de date officielle : chaque magasin choisit sa période.",
     "Os saldos, em Portugal... A. começam todos no dia 4 · B. não têm data oficial · C. são proibidos", size=20, gap=8)
e.ex("A2", "Choix multiple", "A", "La remise porte sur le prix le plus bas des 30 jours précédents.",
     "O desconto é calculado sobre... A. o preço mais baixo dos 30 dias · B. o preço mais alto · C. o preço de Natal", size=20, gap=8)
e.ex("A2", "Choix multiple", "B", "Le salaire de janvier est payé en février.",
     "O salário de janeiro, no Brasil, é pago... A. no dia 4 · B. em fevereiro · C. em dezembro", size=20, gap=8)
e.ex("A2", "Choix multiple", "A", "La nouvelle semaine : 42 heures et deux repos.",
     "A jornada nova tem... A. 42 horas · B. 44 horas · C. 40 horas", size=20, gap=8)
e.head("B　O PRESENTE", 22)
e.bridge("Complétez avec le verbe au présent.")
e.ex("A2", "Compléter des phrases", "voltam", "voltar au présent (elas) : voltam",
     "As aulas ___ (voltar) na segunda, 4 de janeiro.", instr="Complétez", size=20, gap=8)
e.ex("A2", "Compléter des phrases", "abre", "abrir au présent (ele) : abre",
     "O mercado de inverno ___ (abrir) na segunda, 4.", instr="Complétez", size=20, gap=8)
e.ex("A2", "Compléter des phrases", "baixam", "baixar au présent (eles) : baixam",
     "Em janeiro, os preços ___ (baixar) mais.", instr="Complétez", size=20, gap=8)
e.ex("A2", "Compléter des phrases", "começa", "começar au présent (ele) : começa",
     "O segundo período ___ (começar) no dia 4.", instr="Complétez", size=20, gap=8)
e.ex("A2", "Compléter des phrases", "tem", "ter au présent (ele) : tem",
     "Janeiro ___ (ter), em regra, 20 dias de aulas.", instr="Complétez", size=20, gap=8)
e.head("C　COMPLETE COM OS NÚMEROS", 22)
e.bridge("Utilisez les chiffres des pages 1 et 2.")
e.ex("A2", "Compléter des phrases", "124", "Chaque magasin : soldes jusqu'à 124 jours par an.",
     "Cada loja pode fazer saldos até ___ dias por ano.", instr="Complétez", size=20, gap=8)
e.ex("A2", "Compléter des phrases", "30", "La remise porte sur le prix le plus bas des 30 jours précédents.",
     "O preço de referência é o mais baixo dos ___ dias.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "1.743", "Le nouveau salaire minimum : R$ 1.743.",
     "O salário mínimo novo é de R$ ___.", instr="Complétez", size=20, gap=8)
e.ex("A2", "Compléter des phrases", "20", "En janvier, en règle générale, 20 jours de cours au Portugal.",
     "Janeiro tem, em regra, ___ dias de aulas.", instr="Complétez", size=20, gap=8)
e.head("D　AS PALAVRAS", 22)
e.match_set("A2", "Associer les mots",
            ["os saldos", "a etiqueta", "o período", "a rotina"],
            ["os descontos das lojas",
             "o papel com o preço",
             "a parte do ano letivo",
             "o ritmo normal dos dias"],
            ["a", "b", "c", "d"],
            ["saldos = les remises des magasins (a)", "etiqueta = l'étiquette avec le prix (b)", "período = la partie de l'année scolaire (c)", "rotina = le rythme normal des jours (d)"],
            instr="Associer")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
