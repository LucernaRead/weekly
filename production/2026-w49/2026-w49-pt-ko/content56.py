# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JOVENS (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JOVENS　청년", "A Lucerna", "NÍVEL B1　GTA VI e a Fuvest　GTA VI와 Fuvest")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("GTA VI chegou — e a Fuvest é no domingo", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B1")
f.para("A espera acabou para os jogadores: o GTA VI, o jogo eletrônico mais esperado do ano, chegou na quinta, 19 de novembro, para PlayStation 5 e Xbox Series X|S. São 13 anos depois do GTA V — e o jogo volta a Vice City, a cidade inspirada em Miami, com dois protagonistas: Lucia Caminos e Jason Duval.")
f.para("Quanto custa? A edição padrão sai por R$ 449,90 e a edição definitiva, por R$ 549,90. O jogo precisa de cerca de 212 GB livres — e a pré-carga começou no dia 10. A versão para PC ainda não tem data.")
f.para("E no domingo, 6, duas finais no mesmo dia: a final da Copa do Brasil, no Mané Garrincha — e a segunda fase da Fuvest, o vestibular da USP. No domingo, 6, os candidatos fazem 10 questões de português e a redação; na segunda, 7, são 12 questões das matérias específicas. As provas começam às 13h.")
f.para("A primeira fase foi no dia 1º de novembro, com 80 questões de múltipla escolha. A lista dos aprovados para a segunda fase saiu no dia 20 — e a primeira chamada sai no dia 26 de janeiro de 2027. Boa prova — e bom jogo!")
f.box("O PLANO DA FUVEST", [
    ("1. Confira o seu local de prova antes do domingo (일요일 전에 시험 장소를 확인하세요)", "serif", False, INK, 21, 1.36),
    ("2. Leve documento com foto e caneta preta (사진이 있는 신분증과 검은색 펜을 가져가세요)", "serif", False, INK, 21, 1.36),
    ("3. Chegue cedo: a prova começa às 13h (일찍 가세요. 시험은 13시에 시작해요)", "serif", False, INK, 21, 1.36),
    ("4. No domingo, é português e redação (일요일: 포르투갈어와 작문)", "serif", False, INK, 21, 1.36),
    ("5. Na segunda, são as matérias específicas (월요일: 전공 과목 시험)", "serif", False, INK, 21, 1.36),
])
f.gloss("o jogo eletrônico 비디오 게임 · o protagonista 주인공 · a pré-carga 프리로드 · o vestibular 대학 입학시험 · a redação 작문 · a chamada 합격자 명단.")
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("GTA VI를 할 거예요, 아니면 일요일에 Fuvest 시험을 볼 거예요? 두 문장을 써서 보내 주세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　자기 얘기를 해 봐요", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "GTA VI를 할 거예요, 아니면 일요일에 Fuvest 시험을 볼 거예요? 두 문장을 써서 보내 주세요.", 20, "sans", False, GREY, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "estudo.jpg", ix, iy3, CW, 280)
caption(p, ix, iy3 + 280, CW,
        "Estudantes em uma biblioteca: no domingo, 6, é a segunda fase da Fuvest — português e redação.",
        "Foto: Gary Todd / Wikimedia Commons — CC0")
print("P5 col3 ends", iy3 + 280 + 110)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　5면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면　수준이 섞여 있어요. 번호로 정답을 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("5면 기사를 읽고 바른 답을 고르세요.")
e.ex("B1", "하나 고르기", "A", "GTA VI는 11월 19일 목요일에 출시됐어요",
     "O GTA VI chegou... A. na quinta, 19 · B. na sexta, 27 · C. no domingo, 6", size=20, gap=8)
e.ex("B1", "하나 고르기", "B", "게임은 바이스 시티로 돌아가요",
     "O jogo volta a... A. Los Santos · B. Vice City · C. São Paulo", size=20, gap=8)
e.ex("B1", "하나 고르기", "B", "스탠더드 에디션은 R$ 449,90예요",
     "A edição padrão do GTA VI custa... A. R$ 549,90 · B. R$ 449,90 · C. R$ 212,00", size=20, gap=8)
e.ex("B1", "하나 고르기", "A", "Fuvest 2단계는 12월 6일 일요일과 7일 월요일이에요",
     "A segunda fase da Fuvest é... A. no domingo, 6, e na segunda, 7 · B. no sábado, 5 · C. em janeiro", size=20, gap=8)
e.ex("B1", "하나 고르기", "B", "일요일: 포르투갈어 서술형 10문제와 작문",
     "No domingo, 6, os candidatos fazem... A. 12 questões específicas · B. 10 questões de português e a redação · C. 80 questões", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("네모 안의 단어로 채워요.")
e.para("jogo eletrônico · protagonista · pré-carga · vestibular · redação · chamada", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "문장을 완성하기", "jogo eletrônico", "jogo eletrônico = 비디오 게임",
     "O GTA VI é o ___ mais esperado do ano.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "protagonistas", "protagonista = 주인공 (복수: protagonistas)",
     "Lucia Caminos é uma das ___ do jogo.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "pré-carga", "pré-carga = 프리로드",
     "A ___ do jogo começou no dia 10.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "vestibular", "vestibular = 대학 입학시험",
     "A Fuvest é o ___ da USP.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "redação", "redação = 작문",
     "No domingo, os candidatos fazem a ___.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "chamada", "chamada = 합격자 명단",
     "A primeira ___ sai no dia 26 de janeiro.", instr="채우기", size=20, gap=8)
e.head("C　O FUTURO DO PRESENTE", 25)
e.bridge("미래형（futuro do presente）으로 채워요.")
e.ex("B1", "문장을 완성하기", "começará", "começar 미래형: começará",
     "A prova ___ (começar) às 13h.", instr="채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하기", "farão", "fazer 미래형 eles 형태: farão",
     "Os candidatos ___ (fazer) a redação no domingo.", instr="채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하기", "sairá", "sair 미래형: sairá",
     "A primeira chamada ___ (sair) no dia 26 de janeiro.", instr="채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하기", "chegará", "chegar 미래형: chegará",
     "O jogo para PC ___ (chegar) depois — ainda não tem data.", instr="채우기", size=20, gap=8)
e.head("D　VERDADEIRO OU FALSO?", 25)
e.ex("B1", "정오 판단", "Verdadeiro", "맞아요: GTA VI는 GTA V보다 13년 뒤에 나왔어요",
     "O GTA VI chegou 13 anos depois do GTA V. Verdadeiro ou falso?", instr="맞는지 틀린지", size=20, gap=8)
e.ex("B1", "정오 판단", "Falso", "틀려요: PC 버전 날짜는 아직 발표되지 않았어요",
     "A versão para PC já tem data de lançamento. Verdadeiro ou falso?", instr="맞는지 틀린지", size=20, gap=8)
e.ex("B2", "정오 판단", "Verdadeiro", "맞아요: Fuvest 2단계는 이틀 동안 봐요",
     "A segunda fase da Fuvest tem dois dias de prova. Verdadeiro ou falso?", instr="맞는지 틀린지", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jovens.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APROFUNDAMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APROFUNDAMENTO　깊이 읽기", "A Lucerna", "NÍVEL B2　A desigualdade, em números　숫자로 보는 불평등")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("IBGE: 55,1% dos trabalhadores, 30,7% dos gerentes", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B2")
f.para("O IBGE publicou na quarta, 18 de novembro, o estudo «Desigualdades Sociais por Cor ou Raça no Brasil»: pretos e pardos são 55,1% dos trabalhadores do país — mas só 30,7% dos cargos de gerência. Os brancos são 43,8% dos trabalhadores — e 67,4% dos gerentes.")
f.para("No topo, a diferença cresce: entre os 20% de gerentes com os maiores salários, os pretos e pardos são só 19,6%; os brancos, 78,3%. E o salário por hora não é igual para todos: em média, R$ 27,20 para os brancos e R$ 16,60 para os pretos e pardos.")
f.para("A escolaridade não fecha a conta: com diploma universitário, o branco ganha em média R$ 46,10 por hora; o preto ou pardo, R$ 33,00. O desemprego também mostra a desigualdade: 4,3% entre os brancos, 7,1% entre os pretos e 6,5% entre os pardos. E o trabalho informal atinge 44,8% dos pretos e pardos, contra 33,4% dos brancos.")
f.para("Abaixo da linha da pobreza — US$ 8,30 por dia, pelo Banco Mundial — vivem 31,5% dos pretos e pardos e 16,1% dos brancos. O estudo usa os dados de 2025 da Pnad Contínua e foi lançado na Semana da Consciência Negra. Os números não são opinião: são a fotografia do país.")
f.gloss("a desigualdade 불평등 · a gerência 관리직 · o salário por hora 시간당 임금 · a escolaridade 학력 · o desemprego 실업 · informal 비공식적인.")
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
p.text(MX, ey + 28, "EXERCÍCIOS　6면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면　수준이 섞여 있어요. 번호로 정답을 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LER OS GRÁFICOS", 25)
e.bridge("위 두 그림을 보고 바른 답을 고르세요.")
e.ex("B2", "하나 고르기", "B", "흑인은 전체 노동자의 55.1%를 차지해요",
     "Entre os trabalhadores, os pretos e pardos são... A. 30,7% · B. 55,1% · C. 43,8%", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "흑인은 관리직의 30.7%를 차지해요",
     "Entre os gerentes, os pretos e pardos são... A. 55,1% · B. 30,7% · C. 67,4%", size=17, gap=0)
e.ex("B2", "하나 고르기", "A", "두 수치는 24.4%포인트 차이가 나요",
     "A diferença entre os dois números é de... A. 24,4 pontos · B. 10 pontos · C. 30 pontos", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "백인의 평균 시간당 임금은 R$ 27.20예요",
     "O salário por hora dos brancos é, em média... A. R$ 16,60 · B. R$ 27,20 · C. R$ 33,00", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "이 연구는 2025년 데이터를 썼어요",
     "O estudo do IBGE usa dados de... A. 2026 · B. 2025 · C. 2020", size=17, gap=0)
e.ex("B2", "하나 고르기", "A", "이 연구는 11월 18일 수요일에 발표됐어요",
     "O estudo foi publicado... A. na quarta, 18 · B. no domingo, 6 · C. na sexta, 27", size=17, gap=0)
e.head("B　COMPREENSÃO", 25)
e.ex("B2", "하나 고르기", "B", "학위가 있는 백인의 시간당 임금은 R$ 46.10예요",
     "Com diploma, o branco ganha por hora... A. R$ 33,00 · B. R$ 46,10 · C. R$ 27,20", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "흑인의 실업률은 7.1%예요",
     "O desemprego entre os pretos é de... A. 4,3% · B. 7,1% · C. 6,5%", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "비공식 고용: 흑인 44.8%",
     "O trabalho informal atinge... A. 33,4% dos brancos · B. 44,8% dos pretos e pardos · C. 16,1% dos brancos", size=17, gap=0)
e.ex("B2", "하나 고르기", "B", "빈곤선 아래: 흑인 31.5%",
     "Abaixo da linha da pobreza vivem... A. 16,1% dos brancos · B. 31,5% dos pretos e pardos · C. 55,1% dos pretos e pardos", size=17, gap=0)
e.head("C　OS TEMPOS DO TEXTO", 25)
e.bridge("문장 뜻에 맞는 바른 동사 형태로 채워요.")
e.ex("B2", "문장을 완성하기", "publicou", "과거형: publicou",
     "O IBGE ___ (publicar) o estudo na quarta, 18.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "mostram", "현재형: mostram",
     "Os números ___ (mostrar) a desigualdade do país.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "fecha", "현재형: fecha",
     "A escolaridade não ___ (fechar) a conta.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "usa", "현재형: usa",
     "O estudo ___ (usar) os dados de 2025.", instr="채우기", size=17, gap=0)
e.head("D　AS PALAVRAS DA PROVA", 25)
e.bridge("네모 안의 단어로 채워요: desigualdade · gerência · escolaridade · desemprego")
e.ex("B2", "문장을 완성하기", "desigualdade", "desigualdade = 불평등",
     "O estudo do IBGE mede a ___ no Brasil.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "gerência", "gerência = 관리직",
     "Os pretos e pardos são só 30,7% da ___.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "escolaridade", "escolaridade = 학력",
     "A ___ não fecha a conta do salário.", instr="채우기", size=17, gap=0)
e.ex("B2", "문장을 완성하기", "desemprego", "desemprego = 실업",
     "O ___ entre os pretos é de 7,1%.", instr="채우기", size=17, gap=0)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-aprofundamento.svg")
print("P6 saved, exercises so far:", len(REG))
