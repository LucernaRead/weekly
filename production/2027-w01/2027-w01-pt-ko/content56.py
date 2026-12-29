# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JOVENS (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JOVENS", "A Lucerna", "NÍVEL B1 · As Casas de Vidro e a contagem do ENEM")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Sexta, 8: as Casas de Vidro abrem — e o BBB vem aí", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("O BBB 27 estreia só na segunda, 11 de janeiro, na TV Globo, com Tadeu Schmidt e cerca de 100 dias de casa — mas o jogo começa antes: de sexta, 8, a domingo, 10, a Seleção BBB abre cinco Casas de Vidro, uma em cada região do Brasil: Norte, Nordeste, Centro-Oeste, Sudeste e Sul. Os candidatos do grupo Pipoca, pessoas anônimas, ficam confinados nas vitrines, disputam provas diárias por vantagens — e o público vota para escolher quem entra na casa principal.")
f.para("Na sexta, 8, é também o Big Day, o dia da revelação dos primeiros nomes. Os grupos são três: Pipoca, Camarote (os famosos) e Veteranos (quem já esteve na casa). Até o fechamento desta edição, a Globo não tinha anunciado as cidades das casas, a lista de participantes nem o valor do prêmio — e nesta página não há nomes inventados. [TO-FILL: cidades das Casas de Vidro e nomes revelados no Big Day, 8 de janeiro]")
f.para("Para quem fez o ENEM, a contagem continua: as notas saem na segunda, 18 de janeiro, e as inscrições do Sisu vão de terça, 19, a sábado, 23 — gratuitas e pela internet. Dá para usar as notas de três edições do ENEM: 2024, 2025 e 2026. O resultado da chamada regular sai na sexta, 29. Ou seja: enquanto o BBB abre as portas, o vestibulando espera a nota que abre a universidade.")
f.para("E os calendários seguem opostos: em Portugal, as aulas voltaram na segunda, 4, e o segundo período vai até 19 de março; no Brasil, as férias de verão continuam até fevereiro, com a Copinha na televisão de manhã e o cinema novo na quinta, 7 — «Jumanji: Mundo Real» estreia. Um janeiro de mochila, outro de chinelo — e os dois com o celular na mão para votar nas Casas de Vidro.")
f.para("E há programas que não custam nada: os jogos da Copinha na televisão e na internet, as janeiras de porta em porta e o bolo-rei da quarta, 6. Para quem estuda português, a semana é uma sala de aula: o vocabulário do reality — confinamento, votação, prova, vantagem —, os nomes das cinco regiões e as datas do ENEM. Anote cinco palavras novas por dia: recomeço, janela, posse, rumor, vitrine.")
f.para("E a agenda das próximas semanas já está cheia: segunda, 11, a estreia do BBB 27 e o fim da fase de grupos da Copinha; terça, 12, começa o mata-mata dos jovens; segunda, 18, as notas do ENEM. A Lucerna volta na segunda, 11, com os resultados de Leiria e os nomes das Casas de Vidro. Até lá, boa votação — e bom recomeço.")
f.para("E há um programa para quem gosta de esporte: na terça, 5, Porto e Benfica decidem um lugar na final da Taça da Liga; no sábado, 9, a final em Leiria; e todos os dias, a Copinha mostra os craques de amanhã. Janeiro também é isso: torcer, votar, estudar — ou só assistir, com um desejo novo para 2027.")
f.box("O PLANO DE JANEIRO", [
    ("1. Segunda, 4: aulas em Portugal; abre o mercado", "serif", False, INK, 21, 1.36),
    ("2. Quinta, 7: «Jumanji: Mundo Real» no cinema", "serif", False, INK, 21, 1.36),
    ("3. Sexta, 8: as Casas de Vidro do BBB abrem", "serif", False, INK, 21, 1.36),
    ("4. Segunda, 11: o BBB 27 estreia", "serif", False, INK, 21, 1.36),
    ("5. Segunda, 18: as notas do ENEM", "serif", False, INK, 21, 1.36),
])
f.gloss("vitrine — 대중이 참가자를 지켜보는 유리집 · confinamento — 나가지 못하고 한곳에 갇혀 지내기 · votação — 대중 투표 · vantagem — 도전에서 얻은 혜택 · estreia — 처음 선보이는 첫 방송·개봉.")
f.end_report()

ix = COLX[3]
facts = ["As Casas de Vidro são cinco: uma em cada região do Brasil.",
         "O BBB 27 estreia na segunda, 11 de janeiro, com cerca de 100 dias.",
         "As notas do ENEM saem na segunda, 18 de janeiro."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JANEIRO EM NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은요? 유리집 투표를 기다리나요, ENEM 결과를 기다리나요 — 아니면 토요일 결승만 보고 싶나요? 포르투갈어로 두 문장을 써 보세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "cinema.jpg", ix, iy3, CW, 440)
caption(p, ix, iy3 + 440, CW,
        "몬태나 Washoe Theater, 오래된 영화관의 객석이에요. 7일 목요일, 브라질 영화관에 «Jumanji: Mundo Real»이 와요.",
        "Foto: Historic American Buildings Survey / Wikimedia Commons — Domínio público")
print("P5 col3 ends", iy3 + 440 + 110)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있어요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("5면 글을 읽고 알맞은 답을 고르세요.")
e.ex("B1", "선택", "A", "유리집은 다섯 곳이고 브라질의 각 지역에 하나씩 있어요.",
     "As Casas de Vidro são... A. cinco, uma por região · B. uma só, no Rio · C. dez", size=23, gap=20)
e.ex("B1", "선택", "B", "BBB 27은 1월 11일 월요일에 첫 방송을 해요.",
     "O BBB 27 estreia... A. na sexta, 8 · B. na segunda, 11 de janeiro · C. no dia 18", size=23, gap=20)
e.ex("B1", "선택", "A", "ENEM 결과는 1월 18일 월요일에 나와요.",
     "As notas do ENEM saem... A. na segunda, 18 de janeiro · B. no dia 4 · C. no dia 11", size=23, gap=20)
e.ex("B1", "선택", "A", "«Jumanji: Mundo Real»은 1월 7일 목요일에 개봉해요.",
     "«Jumanji: Mundo Real» estreia... A. na quinta, 7 de janeiro · B. no dia 1º · C. no dia 25", size=23, gap=20)
e.ex("B1", "선택", "B", "Pipoca 그룹은 일반 대중으로 이루어져요.",
     "O grupo Pipoca é formado por... A. famosos · B. pessoas anônimas · C. ex-participantes", size=23, gap=20)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("상자 속 단어를 쓰세요.")
e.para("vitrine · confinamento · votação · vantagem · estreia · rumor", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "문장 완성", "vitrine", "vitrine = 대중이 참가자를 지켜보는 유리집",
     "Os candidatos ficam na ___ das Casas de Vidro.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "votação", "votação = 대중 투표",
     "O público decide na ___ quem entra na casa.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "vantagem", "vantagem = 도전에서 얻은 혜택",
     "Nas provas, os candidatos disputam uma ___.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "estreia", "estreia = 처음 선보이는 첫 방송·개봉",
     "A ___ do BBB 27 é na segunda, 11 de janeiro.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "confinamento", "confinamento = 나가지 못하고 한곳에 갇혀 지내기",
     "São cerca de 100 dias de ___ na casa do BBB.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "rumor", "rumor = 아직 확인되지 않은 소식",
     "Sem anúncio oficial, o nome é só um ___.", instr="빈칸 채우기", size=23, gap=20)
e.head("C　O FUTURO COM «IR»", 25)
e.bridge("«ir + 부정사»(가까운 미래)로 빈칸을 채우세요.")
e.ex("B1", "문장 완성", "vou votar", "eu vou + votar: vou votar",
     "Na sexta, eu ___ (votar) nas Casas de Vidro.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "vai estrear", "vai + estrear: vai estrear",
     "«Jumanji» ___ (estrear) na quinta, 7.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B2", "문장 완성", "vão abrir", "vão + abrir (elas): vão abrir",
     "As Casas de Vidro ___ (abrir) na sexta, 8.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B2", "문장 완성", "vai começar", "vai + começar: vai começar",
     "O mata-mata da Copinha ___ (começar) na terça, 12.", instr="빈칸 채우기", size=23, gap=20)
e.head("D　VERDADEIRO OU FALSO?", 25)
e.ex("B1", "참/거짓", "Falso", "틀려요: 유리집은 8일 금요일에 열리고 첫 방송은 11일이에요.",
     "O BBB 27 estreia na sexta, 8 de janeiro. Verdadeiro ou falso?", instr="답하세요", size=23, gap=20)
e.ex("B1", "참/거짓", "Verdadeiro", "맞아요: 집이 다섯 곳이고 브라질의 각 지역에 하나씩 있어요.",
     "Há uma Casa de Vidro em cada região do Brasil. Verdadeiro ou falso?", instr="답하세요", size=23, gap=20)
e.ex("B2", "참/거짓", "Falso", "틀려요: 결과는 18일에 나오고 Sisu는 19일에 열려요.",
     "As notas do ENEM saem no mesmo dia da abertura do Sisu. Verdadeiro ou falso?", instr="답하세요", size=23, gap=20)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jovens.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APROFUNDAMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APROFUNDAMENTO", "A Lucerna", "NÍVEL B2 · A posse nova e os números do recomeço")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("A posse mudou de dia — e os números de janeiro", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B2")
f.para("Na terça, 5 de janeiro, o presidente e o vice tomam posse em Brasília — e a data é a notícia: pela Emenda Constitucional 111, de 2021, o mandato presidencial começa em 5 de janeiro, não mais no dia 1º. É a primeira posse fora do feriado desde 1988. Os governadores tomam posse na quarta, 6; deputados e senadores, em 1º de fevereiro. [TO-FILL: hora oficial da sessão solene de posse, 5 de janeiro]")
f.para("O TSE diplomou, em 10 de dezembro, o presidente reeleito Luiz Inácio Lula da Silva e o vice Geraldo Alckmin, vencedores do segundo turno com 51,79% dos votos válidos, contra 48,21% — uma diferença de 3,58 pontos. Diploma não é mandato: até a posse, o governo atual responde pelos atos da administração. Quem lê o número com calma pergunta: 51,79% de quê? Dos votos válidos — sem brancos e nulos. A percentagem muda com o denominador.")
f.para("E janeiro traz as duas regras novas em vigor ao mesmo tempo: o salário mínimo de R$ 1.743, desde o dia 1º — fixado pelo Decreto nº 13.219, de 23 de dezembro de 2026, publicado em edição extra do Diário Oficial da União; são R$ 122 a mais, cerca de 7,5%, com o salário de janeiro pago em fevereiro e cerca de 30,6 milhões de benefícios do INSS a subir junto — e a jornada máxima de 42 horas, com dois descansos, desde 16 de dezembro. Esta é a primeira semana completa do ano com salário novo e semana nova.")
f.para("Em Portugal, os números são outros: 20 dias de aulas em janeiro e saldos até 124 dias por ano em cada loja. E o mercado da bola: a janela abre na segunda, 4, e o prazo nacional fecha em 1º de fevereiro — embora a FIFA indique 6 de fevereiro. Duas fontes, duas datas: regista-se a divergência.")
f.para("E os números da virada pedem a mesma leitura: a Mega da Virada, com prêmio estimado de mais de R$ 1 bilhão, sorteou no dia 1º, às 11h. [TO-FILL: números sorteados, ganhadores e prêmio pago da Mega da Virada] A probabilidade de uma aposta simples continua a mesma: 1 em 50.063.860. Prêmio estimado não é prêmio pago; público esperado não é público contado.")
f.para("E a lição é a mesma da semana passada: diante de um número, pergunte quem mediu, quando e o que foi medido. Posse é emenda com data; voto é percentagem com denominador; salário é regra com fórmula; saldo é desconto com referência. Quem mistura tudo lê mal o ano.")
f.para("E há o número que ninguém publica: quantas pessoas recomeçam na segunda, 4. O calendário conta dias — 4, 5, 6, 9: escola, posse, Reis e final. O recomeço tem data marcada.")
f.para("E um detalhe prático dos saldos: guarde a fatura. A lei regula a etiqueta, não a troca. Comprar bem é ler a etiqueta inteira.")
f.gloss("posse — 임기가 공식적으로 시작되는 취임 · mandato — 선출직의 임기 · diploma — 당선자에게 주는 공식 문서 · denominador — 백분율을 계산할 때 기준이 되는 전체 · fatura — 낸 가격이 적힌 구매 영수증.")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 654, fill=BOX)
p.text(bx + 22, 240, "O CAMINHO DOS NÚMEROS", 22, "sans", True, OLIVE)
steps = [
    ("5 JAN.", "A posse do presidente, na terça."),
    ("6 JAN.", "A posse dos governadores, na quarta."),
    ("51,79%", "Os votos válidos do presidente reeleito."),
    ("R$ 1.743", "O salário mínimo, desde o dia 1º."),
    ("42 h", "A jornada máxima, com dois descansos."),
    ("124 dias", "O limite anual de saldos por loja."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    sy3 = p.para(bx + 164, sy3 + 21, t, 21, "serif", False, INK, CW - 186, 1.4) + 16
by3 = 866
bb = ("Diante de um número, faça três perguntas: quem mediu? Quando? "
      "E o que exatamente foi medido? Sem isso, um número diz pouco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LER OS NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "OS VOTOS DO SEGUNDO TURNO　(percentagem dos votos válidos)", 26, "sans", True, OLIVE)
bw_ = 2 * CW + GUT
bx1 = MX
p.rect(bx1, gy + 28, bw_, 322, fill=BOX)
p.text(bx1 + 22, gy + 68, "DE CADA 100 VOTOS VÁLIDOS", 21, "sans", True, INK)
sal = [("Vencedor", 51.79), ("Segundo", 48.21)]
yy = gy + 100
for lab, v in sal:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 7, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 7, yy + 24, f"{v:.2f}%".replace(".", ","), 20.5, "serif", False, INK)
    yy += 44
p.para(bx1 + 22, gy + 248, "51,79% menos 48,21% são 3,58 pontos de diferença — sobre os votos válidos, sem brancos e nulos.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx1 + 22, gy + 322 - 12, "Fonte: TSE, diplomação de 10 de dezembro de 2026; EC 111/2021.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, 322, fill=BOX)
p.text(bx2 + 22, gy + 68, "O QUE OS NÚMEROS DIZEM", 21, "sans", True, INK)
doms = [
    "Dizem — a posse é na terça, 5, não no dia 1º.",
    "Dizem — a diferença foi de 3,58 pontos.",
    "Não dizem — quantos votaram em branco ou nulo.",
    "Não dizem — quem vai ganhar a final de sábado.",
]
yy = gy + 100
for t in doms:
    p.text(bx2 + 22, yy + 24, t, 20, "serif", False, INK)
    yy += 40
p.para(bx2 + 22, gy + 322 - 34, "Fontes: TSE · EC 111/2021 · governo federal — regras e resultados.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있어요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LER OS GRÁFICOS", 25)
e.bridge("위 두 상자를 보고 알맞은 답을 고르세요.")
e.ex("B2", "선택", "B", "승자는 유효표의 51,79%를 얻었어요.",
     "O vencedor do segundo turno teve... A. 48,21% · B. 51,79% · C. 100%", size=17, gap=0)
e.ex("B2", "선택", "A", "51,79%에서 48,21%를 빼면 3,58포인트예요.",
     "A diferença entre 51,79% e 48,21% é de... A. 3,58 pontos · B. 100 pontos · C. 51,79 pontos", size=17, gap=0)
e.ex("B2", "선택", "A", "새 최저임금은 R$ 1.743이에요.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=17, gap=0)
e.ex("B2", "선택", "B", "51,79%에 48,21%를 더하면 유효표의 100%가 돼요.",
     "51,79% mais 48,21% somam... A. 90% · B. 100% · C. 3,58%", size=17, gap=0)
e.ex("B2", "선택", "A", "최대 주 노동 시간은 12월 16일부터 42시간이에요.",
     "A jornada máxima nova é de... A. 42 horas · B. 44 horas · C. 40 horas", size=17, gap=0)
e.ex("B2", "선택", "B", "각 가게는 1년에 최대 124일까지 할인 행사를 할 수 있어요.",
     "Cada loja, em Portugal, pode fazer saldos até... A. 30 dias · B. 124 dias · C. 365 dias", size=17, gap=0)
e.head("B　COMPREENSÃO", 25)
e.ex("B2", "선택", "A", "대통령 취임은 1월 5일 화요일이에요.",
     "A posse do presidente é... A. na terça, 5 de janeiro · B. no dia 1º · C. no dia 11", size=17, gap=0)
e.ex("B2", "선택", "A", "주지사 취임은 1월 6일 수요일이에요.",
     "A posse dos governadores é... A. na quarta, 6 de janeiro · B. no dia 1º · C. em fevereiro", size=17, gap=0)
e.ex("B2", "선택", "B", "2021년 헌법 개정 111호가 취임 날짜를 바꿨어요.",
     "A mudança das datas de posse vem da... A. EC 141/2026 · B. EC 111/2021 · C. lei dos saldos", size=17, gap=0)
e.ex("B2", "선택", "A", "51,79%는 백지와 무효표를 뺀 유효표의 백분율이에요.",
     "Os 51,79% são calculados sobre... A. os votos válidos · B. todos os eleitores · C. os votos nulos", size=17, gap=0)
e.head("C　OS TEMPOS DO TEXTO", 25)
e.bridge("동사의 알맞은 형태로 빈칸을 채우세요.")
e.ex("B2", "문장 완성", "é", "ser의 현재형(ela): é",
     "A posse ___ (ser) na terça, 5 de janeiro.", instr="빈칸 채우기", size=17, gap=0)
e.ex("B2", "문장 완성", "somam", "somar의 현재형(eles): somam",
     "51,79% e 48,21% ___ (somar) 100%.", instr="빈칸 채우기", size=17, gap=0)
e.ex("B2", "문장 완성", "sobem", "subir의 현재형(eles): sobem",
     "Os benefícios do INSS ___ (subir) com o salário novo.", instr="빈칸 채우기", size=17, gap=0)
e.ex("B2", "문장 완성", "fecha", "fechar의 현재형(ele): fecha",
     "O prazo nacional da janela ___ (fechar) em 1º de fevereiro.", instr="빈칸 채우기", size=17, gap=0)
e.head("D　AS PALAVRAS DA PROVA", 25)
e.bridge("상자 속 단어를 쓰세요: posse · mandato · diploma · fatura")
e.ex("B2", "문장 완성", "posse", "posse = 임기가 공식적으로 시작되는 취임",
     "A ___ do presidente é na terça, 5 de janeiro.", instr="빈칸 채우기", size=17, gap=0)
e.ex("B2", "문장 완성", "mandato", "mandato = 선출직의 임기",
     "O ___ presidencial começa em 5 de janeiro.", instr="빈칸 채우기", size=17, gap=0)
e.ex("B2", "문장 완성", "diploma", "diploma = 당선자에게 주는 공식 문서",
     "O TSE entregou o ___ em 10 de dezembro.", instr="빈칸 채우기", size=17, gap=0)
e.ex("B2", "문장 완성", "fatura", "fatura = 낸 가격이 적힌 구매 영수증",
     "Nos saldos, guarde a ___ da compra.", instr="빈칸 채우기", size=17, gap=0)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-aprofundamento.svg")
print("P6 saved, exercises so far:", len(REG))
