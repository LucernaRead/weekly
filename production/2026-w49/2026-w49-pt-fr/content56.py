# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JOVENS (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JOVENS　Jeunesse", "A Lucerna", "NÍVEL B1　GTA VI e a Fuvest　GTA VI et la Fuvest")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("GTA VI chegou — e a Fuvest é no domingo", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B1")
f.para("A espera acabou para os jogadores: o GTA VI, o jogo eletrônico mais esperado do ano, chegou na quinta, 19 de novembro, para PlayStation 5 e Xbox Series X|S. São 13 anos depois do GTA V — e o jogo volta a Vice City, a cidade inspirada em Miami, com dois protagonistas: Lucia Caminos e Jason Duval.")
f.para("Quanto custa? A edição padrão sai por R$ 449,90 e a edição definitiva, por R$ 549,90. O jogo precisa de cerca de 212 GB livres — e a pré-carga começou no dia 10. A versão para PC ainda não tem data.")
f.para("E no domingo, 6, duas finais no mesmo dia: a final da Copa do Brasil, no Mané Garrincha — e a segunda fase da Fuvest, o vestibular da USP. No domingo, 6, os candidatos fazem 10 questões de português e a redação; na segunda, 7, são 12 questões das matérias específicas. As provas começam às 13h.")
f.para("A primeira fase foi no dia 1º de novembro, com 80 questões de múltipla escolha. A lista dos aprovados para a segunda fase saiu no dia 20 — e a primeira chamada sai no dia 26 de janeiro de 2027. Boa prova — e bom jogo!")
f.box("O PLANO DA FUVEST", [
    ("1. Confira o seu local de prova antes do domingo (Vérifiez votre lieu d'examen avant dimanche)", "serif", False, INK, 21, 1.36),
    ("2. Leve documento com foto e caneta preta (Apportez une pièce d'identité avec photo et un stylo noir)", "serif", False, INK, 21, 1.36),
    ("3. Chegue cedo: a prova começa às 13h (Arrivez tôt : l'examen commence à 13 h)", "serif", False, INK, 21, 1.36),
    ("4. No domingo, é português e redação (Le dimanche : portugais et rédaction)", "serif", False, INK, 21, 1.36),
    ("5. Na segunda, são as matérias específicas (Le lundi : les matières spécifiques)", "serif", False, INK, 21, 1.36),
])
f.gloss("o jogo eletrônico jeu vidéo · o protagonista personnage principal · a pré-carga préchargement · o vestibular examen d'entrée à l'université · a redação rédaction · a chamada liste des admis.")
f.end_report()

# col 3: facts + e você + estudo.jpg (sequential)
ix = COLX[3]
facts = ["O GTA VI chegou na quinta, 19 de novembro.",
         "São 13 anos depois do GTA V.",
         "A Fuvest é no domingo, 6, e na segunda, 7."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "OS JOVENS EM NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E você? Vai jogar GTA VI — ou vai fazer a Fuvest no domingo? Escreva duas frases em português."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Vous allez jouer à GTA VI ou passer la Fuvest dimanche ? Écrivez deux phrases et envoyez-les.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　Parlez de vous", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Vous allez jouer à GTA VI ou passer la Fuvest dimanche ? Écrivez deux phrases et envoyez-les.", 20, "sans", False, GREY, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "estudo.jpg", ix, iy3, CW, 280)
caption(p, ix, iy3 + 280, CW,
        "Estudantes em uma biblioteca: no domingo, 6, é a segunda fase da Fuvest — português e redação.",
        "Foto: Gary Todd / Wikimedia Commons — CC0")
print("P5 col3 ends", iy3 + 280 + 110)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　EXERCICES DE LA PAGE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés — trouvez les réponses par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Lisez l'article de la page 5 et choisissez la bonne réponse.")
e.ex("B1", "Choix multiple", "A", "GTA VI est sorti le jeudi 19 novembre",
     "O GTA VI chegou... A. na quinta, 19 · B. na sexta, 27 · C. no domingo, 6", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Le jeu revient à Vice City",
     "O jogo volta a... A. Los Santos · B. Vice City · C. São Paulo", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "L'édition standard coûte 449,90 R$",
     "A edição padrão do GTA VI custa... A. R$ 549,90 · B. R$ 449,90 · C. R$ 212,00", size=20, gap=8)
e.ex("B1", "Choix multiple", "A", "La deuxième phase de la Fuvest, c'est le dimanche 6 et le lundi 7 décembre",
     "A segunda fase da Fuvest é... A. no domingo, 6, e na segunda, 7 · B. no sábado, 5 · C. em janeiro", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Le dimanche : 10 questions de portugais plus une rédaction",
     "No domingo, 6, os candidatos fazem... A. 12 questões específicas · B. 10 questões de português e a redação · C. 80 questões", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Complétez avec les mots de l'encadré.")
e.para("jogo eletrônico · protagonista · pré-carga · vestibular · redação · chamada", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Complétez la phrase", "jogo eletrônico", "jogo eletrônico = jeu vidéo",
     "O GTA VI é o ___ mais esperado do ano.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "protagonistas", "protagonista = personnage principal (pluriel : protagonistas)",
     "Lucia Caminos é uma das ___ do jogo.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "pré-carga", "pré-carga = préchargement",
     "A ___ do jogo começou no dia 10.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "vestibular", "vestibular = examen d'entrée à l'université",
     "A Fuvest é o ___ da USP.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "redação", "redação = rédaction",
     "No domingo, os candidatos fazem a ___.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "chamada", "chamada = liste des admis",
     "A primeira ___ sai no dia 26 de janeiro.", instr="Complétez", size=20, gap=8)
e.head("C　O FUTURO DO PRESENTE", 25)
e.bridge("Complétez au futur (futuro do presente).")
e.ex("B1", "Complétez la phrase", "começará", "começar futur : começará",
     "A prova ___ (começar) às 13h.", instr="Complétez", size=20, gap=8)
e.ex("B1", "Complétez la phrase", "farão", "fazer futur eles forme: farão",
     "Os candidatos ___ (fazer) a redação no domingo.", instr="Complétez", size=20, gap=8)
e.ex("B2", "Complétez la phrase", "sairá", "sair futur : sairá",
     "A primeira chamada ___ (sair) no dia 26 de janeiro.", instr="Complétez", size=20, gap=8)
e.ex("B2", "Complétez la phrase", "chegará", "chegar futur : chegará",
     "O jogo para PC ___ (chegar) depois — ainda não tem data.", instr="Complétez", size=20, gap=8)
e.head("D　VERDADEIRO OU FALSO?", 25)
e.ex("B1", "Vrai ou faux", "Verdadeiro", "Vrai : GTA VI arrive 13 ans après GTA V",
     "O GTA VI chegou 13 anos depois do GTA V. Verdadeiro ou falso?", instr="Vrai ou faux ?", size=20, gap=8)
e.ex("B1", "Vrai ou faux", "Falso", "Faux : pas encore de date pour la version PC",
     "A versão para PC já tem data de lançamento. Verdadeiro ou falso?", instr="Vrai ou faux ?", size=20, gap=8)
e.ex("B2", "Vrai ou faux", "Verdadeiro", "Vrai : la deuxième phase de la Fuvest dure deux jours",
     "A segunda fase da Fuvest tem dois dias de prova. Verdadeiro ou falso?", instr="Vrai ou faux ?", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jovens.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APROFUNDAMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APROFUNDAMENTO　Approfondissement", "A Lucerna", "NÍVEL B2　A desigualdade, em números　L'inégalité, en chiffres")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("IBGE: 55,1% dos trabalhadores, 30,7% dos gerentes", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B2")
f.para("O IBGE publicou na quarta, 18 de novembro, o estudo «Desigualdades Sociais por Cor ou Raça no Brasil»: pretos e pardos são 55,1% dos trabalhadores do país — mas só 30,7% dos cargos de gerência. Os brancos são 43,8% dos trabalhadores — e 67,4% dos gerentes.")
f.para("No topo, a diferença cresce: entre os 20% de gerentes com os maiores salários, os pretos e pardos são só 19,6%; os brancos, 78,3%. E o salário por hora não é igual para todos: em média, R$ 27,20 para os brancos e R$ 16,60 para os pretos e pardos.")
f.para("A escolaridade não fecha a conta: com diploma universitário, o branco ganha em média R$ 46,10 por hora; o preto ou pardo, R$ 33,00. O desemprego também mostra a desigualdade: 4,3% entre os brancos, 7,1% entre os pretos e 6,5% entre os pardos. E o trabalho informal atinge 44,8% dos pretos e pardos, contra 33,4% dos brancos.")
f.para("Abaixo da linha da pobreza — US$ 8,30 por dia, pelo Banco Mundial — vivem 31,5% dos pretos e pardos e 16,1% dos brancos. O estudo usa os dados de 2025 da Pnad Contínua e foi lançado na Semana da Consciência Negra. Os números não são opinião: são a fotografia do país.")
f.gloss("a desigualdade inégalité · a gerência encadrement · o salário por hora salaire horaire · a escolaridade niveau d'études · o desemprego chômage · informal informel.")
f.end_report()

# col 3: timeline + ler os números (sequential, measured)
bx = COLX[3]
p.rect(bx, 200, CW, 654, fill=BOX)
p.text(bx + 22, 240, "O CAMINHO ATÉ O ESTUDO", 22, "sans", True, OLIVE)
steps = [
    ("18 NOV.", "O IBGE publica o estudo sobre cor ou raça."),
    ("20 NOV.", "O Dia da Consciência Negra."),
    ("2025", "Os dados são da Pnad Contínua de 2025."),
    ("55,1%", "Pretos e pardos entre os trabalhadores."),
    ("30,7%", "Pretos e pardos entre os gerentes."),
    ("31,5%", "Pretos e pardos abaixo da pobreza."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    sy3 = p.para(bx + 164, sy3 + 21, t, 21, "serif", False, INK, CW - 186, 1.4) + 16
by3 = 866
bb = ("Diante de um número, faça três perguntas: quem publica? Quando? "
      "É busca, prova ou pesquisa? Sem essas respostas, um número diz pouco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LER OS NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

# ---- charts: quem trabalha, quem manda + o que os números dizem ----
gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "A DESIGUALDADE EM NÚMEROS　(IBGE, Pnad Contínua 2025)", 26, "sans", True, OLIVE)
bw_ = 2 * CW + GUT
# left box: pretos e pardos em % (scale 8 px per point)
bx1 = MX
p.rect(bx1, gy + 28, bw_, 322, fill=BOX)
p.text(bx1 + 22, gy + 68, "QUEM TRABALHA, QUEM MANDA　pretos e pardos, em %", 21, "sans", True, INK)
desig = [("trabalhadores", 55.1), ("gerentes", 30.7)]
yy = gy + 100
for lab, v in desig:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 8, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 8, yy + 24, f"{str(v).replace('.', ',')}%", 20.5, "serif", False, INK)
    yy += 44
p.para(bx1 + 22, gy + 248, "Do total de trabalhadores, 55,1% são pretos e pardos; entre os gerentes, só 30,7%. Uma diferença de 24,4 pontos.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx1 + 22, gy + 322 - 12, "Fonte: IBGE — «Desigualdades Sociais por Cor ou Raça no Brasil», 3ª edição, 18 de novembro de 2026.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
# right box: o que os números dizem
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, 322, fill=BOX)
p.text(bx2 + 22, gy + 68, "O QUE OS NÚMEROS DIZEM", 21, "sans", True, INK)
doms = [
    "Dizem — quem trabalha e quem manda no país.",
    "Dizem — o salário por hora, por cor ou raça.",
    "Não dizem — por que a diferença existe.",
    "Não dizem — o que vai mudar no ano que vem.",
]
yy = gy + 100
for t in doms:
    p.text(bx2 + 22, yy + 24, t, 20, "serif", False, INK)
    yy += 40
p.para(bx2 + 22, gy + 322 - 34, "Fonte: IBGE — os dados são de 2025, da Pnad Contínua.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

# ---- P6 exercises ----
ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　EXERCICES DE LA PAGE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés — trouvez les réponses par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LER OS GRÁFICOS", 25)
e.bridge("Regardez les deux graphiques ci-dessus et choisissez la bonne réponse.")
e.ex("B2", "Choix multiple", "B", "Les personnes noires représentent 55,1 % des travailleurs",
     "Entre os trabalhadores, os pretos e pardos são... A. 30,7% · B. 55,1% · C. 43,8%", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Les personnes noires occupent 30,7 % des postes d'encadrement",
     "Entre os gerentes, os pretos e pardos são... A. 55,1% · B. 30,7% · C. 67,4%", size=17, gap=0)
e.ex("B2", "Choix multiple", "A", "Les deux chiffres diffèrent de 24,4 points",
     "A diferença entre os dois números é de... A. 24,4 pontos · B. 10 pontos · C. 30 pontos", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Les Blancs gagnent en moyenne 27,20 R$ par heure",
     "O salário por hora dos brancos é, em média... A. R$ 16,60 · B. R$ 27,20 · C. R$ 33,00", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "L'étude utilise des données de 2025",
     "O estudo do IBGE usa dados de... A. 2026 · B. 2025 · C. 2020", size=17, gap=0)
e.ex("B2", "Choix multiple", "A", "L'étude a été publiée le mercredi 18 novembre",
     "O estudo foi publicado... A. na quarta, 18 · B. no domingo, 6 · C. na sexta, 27", size=17, gap=0)
e.head("B　COMPREENSÃO", 25)
e.ex("B2", "Choix multiple", "B", "Les Blancs diplômés gagnent 46,10 R$ par heure",
     "Com diploma, o branco ganha por hora... A. R$ 33,00 · B. R$ 46,10 · C. R$ 27,20", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Le chômage des personnes noires est de 7,1 %",
     "O desemprego entre os pretos é de... A. 4,3% · B. 7,1% · C. 6,5%", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Travail informel : 44,8 % des personnes noires",
     "O trabalho informal atinge... A. 33,4% dos brancos · B. 44,8% dos pretos e pardos · C. 16,1% dos brancos", size=17, gap=0)
e.ex("B2", "Choix multiple", "B", "Sous le seuil de pauvreté : 31,5 % des personnes noires",
     "Abaixo da linha da pobreza vivem... A. 16,1% dos brancos · B. 31,5% dos pretos e pardos · C. 55,1% dos pretos e pardos", size=17, gap=0)
e.head("C　OS TEMPOS DO TEXTO", 25)
e.bridge("Complétez avec la forme verbale correcte selon le sens de la phrase.")
e.ex("B2", "Complétez la phrase", "publicou", "passé : publicou",
     "O IBGE ___ (publicar) o estudo na quarta, 18.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "mostram", "présent : mostram",
     "Os números ___ (mostrar) a desigualdade do país.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "fecha", "présent : fecha",
     "A escolaridade não ___ (fechar) a conta.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "usa", "présent : usa",
     "O estudo ___ (usar) os dados de 2025.", instr="Complétez", size=17, gap=0)
e.head("D　AS PALAVRAS DA PROVA", 25)
e.bridge("Complétez avec les mots de l'encadré : desigualdade · gerência · escolaridade · desemprego")
e.ex("B2", "Complétez la phrase", "desigualdade", "desigualdade = inégalité",
     "O estudo do IBGE mede a ___ no Brasil.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "gerência", "gerência = encadrement",
     "Os pretos e pardos são só 30,7% da ___.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "escolaridade", "escolaridade = niveau d'études",
     "A ___ não fecha a conta do salário.", instr="Complétez", size=17, gap=0)
e.ex("B2", "Complétez la phrase", "desemprego", "desemprego = chômage",
     "O ___ entre os pretos é de 7,1%.", instr="Complétez", size=17, gap=0)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-aprofundamento.svg")
print("P6 saved, exercises so far:", len(REG))
