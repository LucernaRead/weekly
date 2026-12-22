# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA", "A Lucerna", "A2 → B1 · Salvador, Fortaleza, São Paulo e Lisboa")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("Cinco noites em Salvador — e Lisboa olha para o rio", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2 → B1")
f.para("Em Salvador, a virada dura cinco noites: o Festival Virada Salvador vai de quarta, 30 de dezembro, a domingo, 3 de janeiro, na Arena O Canto da Cidade — tudo gratuito. Na quinta, 31, Ivete Sangalo faz a contagem regressiva, com Parangolé, Bell Marques e Dennis. Na sexta, 1º, Olodum e Timbalada; no sábado, 2, Ludmilla e Léo Santana; no domingo, 3, Daniela Mercury e o BaianaSystem fecham a festa. [TO-FILL: atração substituta de Jorge & Mateus, que cancelaram, em Salvador]")
f.para("Em Fortaleza, a festa é na areia da Praia de Iracema: duas noites, quarta, 30, e quinta, 31, com Ivete Sangalo, Alceu Valença e Biquini na primeira, e Alok, Luísa Sonza, Martinho da Vila com Mart\u2019nália e Diogo Nogueira na segunda. A prefeitura espera cerca de 2,7 milhões de pessoas — e os fogos da meia-noite são silenciosos, com pelo menos 11 minutos de luz e pouco barulho. Em São Paulo, a Avenida Paulista fecha para os carros e abre para a música: 14 horas de shows desde as 13h do dia 31, com Jão, Alcione e um especial de pagode dos anos 90 na contagem regressiva, e 16 minutos de fogos silenciosos.")
f.para("E em Lisboa o inverno é de verdade: no Terreiro do Paço, junto ao Tejo, a festa «VIVA 2027!» começa às 21h30 da quinta, 31. Antes da meia-noite, 300 drones fazem a contagem regressiva; à meia-noite, 10 minutos de fogos sobre o rio, e depois Mizzy Miles — tudo gratuito, de casaco. O Wonderland Lisboa fica aberto até domingo, 3. Mas o metrô de Lisboa anunciou greve de 24 horas no dia 31. [TO-FILL: serviços mínimos do metrô de Lisboa e plano de transporte da virada]")
f.para("E o Rio responde com a praia cheia: 13 palcos, Djavan pela primeira vez no Palco Rio de Copacabana e 12 minutos de fogos de 19 balsas. Salvador canta por cinco noites, Fortaleza e São Paulo apagam o barulho dos fogos, Lisboa olha para o rio de casaco. Cinco cidades, uma língua, cinco viradas — e uma palavra nova para o dicionário do ano: fogos silenciosos.")
f.gloss("palco — 가수가 노래하는 곳 · contagem regressiva — 자정까지 열, 아홉, 여덟… · fogos silenciosos — 소리 없이 빛만 나는 불꽃 · gratuito — 표를 사지 않는 무료 · greve — 노동자들이 일을 멈추는 파업.")
f.end_report()

zx = COLX[2]
image(p, "terreiro.jpg", zx + 41, 200, 340, 640)
caption(p, zx, 200 + 640, CW,
        "1662년 리스본의 테레이루 두 파수예요: 31일 목요일, 강가의 같은 광장에서 «VIVA 2027!» 축제가 열려요.",
        "Pintura: Dirk Stoop / Wikimedia Commons — Domínio público")

ix = COLX[3]
semana = ["Qua 30 — Salvador e Fortaleza começam a festa.",
          "Qui 31 — Ivete faz a contagem em Salvador; Lisboa, às 21h30.",
          "Sex 1º — Olodum e Timbalada em Salvador.",
          "Sáb 2 — Ludmilla e Léo Santana em Salvador.",
          "Dom 3 — Daniela Mercury fecha Salvador; o Wonderland fecha.",
          "Seg 4 — o país volta ao trabalho e às aulas em Portugal."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in semana) + 110
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "A VIRADA, DIA A DIA", 24, "sans", True, OLIVE)
yy3 += 52
for t in semana:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은요? 당신의 새해맞이는 무엇인가요 — 사우바도르의 닷새 밤, 포르탈레자의 모래사장, 리스본의 강 중 무엇인가요? 포르투갈어로 두 문장을 쓰세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
ky3 = ey3 + eh + 26
kb = "o palco · a contagem regressiva · os fogos silenciosos · a greve — quatro palavras da virada."
kh = 62 + len(wrap(kb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(ix, ky3, CW, kh, fill=BOX)
yy3 = ky3 + 16
p.text(ix + 22, yy3 + 26, "PALAVRAS DA VIRADA", 22, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, kb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", ky3 + kh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있습니다", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("3면 기사를 읽고 알맞은 답을 고르세요.")
e.ex("A2", "선택", "A", "Festival Virada Salvador는 12월 30일부터 1월 3일까지 닷새 밤 이어져요.",
     "O Festival Virada Salvador dura... A. cinco noites · B. uma noite · C. 88 dias", size=22, gap=16)
e.ex("A2", "선택", "B", "사우바도르에서는 Ivete Sangalo가 카운트다운을 해요.",
     "Quem faz a contagem regressiva em Salvador? A. Daniela Mercury · B. Ivete Sangalo · C. Ludmilla", size=22, gap=16)
e.ex("A2", "선택", "A", "포르탈레자와 상파울루의 불꽃은 소리가 없어요.",
     "Os fogos de Fortaleza e de São Paulo são... A. silenciosos · B. de manhã · C. pagos", size=22, gap=16)
e.ex("A2", "선택", "A", "리스본에서는 드론 300대가 카운트다운을 해요.",
     "Em Lisboa, a contagem regressiva é feita por... A. 300 drones · B. 19 balsas · C. 13 palcos", size=22, gap=16)
e.ex("B1", "선택", "B", "리스본 지하철은 31일에 24시간 파업을 발표했어요.",
     "No dia 31, em Lisboa, o metrô... A. é gratuito · B. anunciou greve · C. fecha às 21h30", size=22, gap=16)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("상자 속 단어를 쓰세요.")
e.para("palco · contagem regressiva · fogos silenciosos · gratuito · greve · rio", 17, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "문장 완성", "palco", "palco = 가수가 노래하는 곳",
     "Djavan canta pela primeira vez no ___ Rio, em Copacabana.", instr="빈칸 채우기", size=22, gap=16)
e.ex("A2", "문장 완성", "contagem regressiva", "contagem regressiva = 자정까지 열, 아홉, 여덟…",
     "Ivete Sangalo faz a ___ em Salvador.", instr="빈칸 채우기", size=22, gap=16)
e.ex("A2", "문장 완성", "silenciosos", "fogos silenciosos = 소리 없이 빛만 나는 불꽃",
     "Os fogos de São Paulo são ___.", instr="빈칸 채우기", size=22, gap=16)
e.ex("A2", "문장 완성", "gratuito", "gratuito = 표를 사지 않는 무료",
     "O Festival Virada Salvador é ___.", instr="빈칸 채우기", size=22, gap=16)
e.ex("A2", "문장 완성", "greve", "greve = 노동자들이 일을 멈추는 파업",
     "O metrô de Lisboa anunciou ___ no dia 31.", instr="빈칸 채우기", size=22, gap=16)
e.ex("B1", "문장 완성", "rio", "rio = 바다로 흘러가는 물",
     "Os fogos de Lisboa são sobre o ___ Tejo.", instr="빈칸 채우기", size=22, gap=16)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("동사의 과거형(pretérito perfeito)으로 채우세요.")
e.ex("B1", "문장 완성", "cancelaram", "cancelar의 과거형(eles): cancelaram",
     "Jorge & Mateus ___ (cancelar) o show em Salvador.", instr="빈칸 채우기", size=22, gap=16)
e.ex("B1", "문장 완성", "anunciou", "anunciar의 과거형(ele): anunciou",
     "O metrô de Lisboa ___ (anunciar) greve no dia 31.", instr="빈칸 채우기", size=22, gap=16)
e.ex("B1", "문장 완성", "foi", "ser의 과거형(ela): foi",
     "A festa de Lisboa ___ (ser) gratuita no ano passado.", instr="빈칸 채우기", size=22, gap=16)
e.ex("B1", "문장 완성", "fechou", "fechar의 과거형(ela): fechou",
     "A Avenida Paulista ___ (fechar) para os carros na virada passada.", instr="빈칸 채우기", size=22, gap=16)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("단어를 알맞은 순서로 놓으세요.")
e.ex("B1", "문장 만들기", "O festival dura cinco noites.", "주어 + 동사 + 시간",
     "o festival / dura / cinco noites → ___", instr="문장을 만드세요", size=22, gap=16)
e.ex("A2", "문장 만들기", "A festa é gratuita.", "주어 + 동사 + 형용사",
     "a festa / é / gratuita → ___", instr="문장을 만드세요", size=22, gap=16)
e.ex("B1", "문장 만들기", "Ivete faz a contagem regressiva.", "주어 + 동사 + 목적어",
     "ivete / faz / a contagem regressiva → ___", instr="문장을 만드세요", size=22, gap=16)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE", "A Lucerna", "NÍVEL B1 · A corrida, a Copinha e o dérbi")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1105, tag="P4-main")
f.title("De manhã, a corrida; à noite, a festa", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("Na quinta, 31 de dezembro, São Paulo acorda correndo: a 101ª Corrida Internacional de São Silvestre tem 15 quilômetros, partida e chegada na Avenida Paulista e 55 mil vagas. As largadas vão das 7h25 (cadeira de rodas) às 8h08 (público geral, em ondas), passando pela elite feminina, às 7h40, e a masculina, às 8h05. O percurso termina com a subida da Brigadeiro Luís Antônio, de cerca de 2 quilômetros. A retirada do kit vai de 26 a 30 de dezembro, no Pavilhão da Bienal. [TO-FILL: campeões e tempos da São Silvestre, 31 de dezembro]")
f.para("E no sábado, 2 de janeiro, o futebol volta com os jovens: a 57ª Copa São Paulo de Futebol Júnior, a Copinha, reúne 128 times sub-20, em 32 grupos e 28 cidades do estado de São Paulo, até a final de segunda, 25, aniversário da cidade. A abertura é no sábado, às 12h45: América-SP × Athletic-MG. No domingo, 3, o Corinthians — maior campeão, com 11 títulos — joga às 11h, e o Santos, às 19h; Vasco e Botafogo também estreiam. O Cruzeiro, atual campeão, estreia na terça, 5. Flamengo e Athletico-PR não participam. [TO-FILL: placares da Copinha, 2 e 3 de janeiro]")
f.para("Em Portugal, a bola não para nem entre as festas: na terça, 29 de dezembro, às 20h45 de Lisboa, o dérbi Benfica × Sporting, no Estádio da Luz, abre a 16ª jornada da Liga — um jogo entre o Natal e o Ano Novo, com os bilhetes à venda desde 18 de dezembro. Na segunda, 4 de janeiro, as aulas voltam em Portugal e abre a janela de transferências, que vai até 2 de março. [TO-FILL: resultado do dérbi Benfica × Sporting, 29 de dezembro]")
f.para("E ficam dois resultados da edição passada por registrar: a final da Copa Intercontinental, de quarta, 16 de dezembro, entre Paris Saint-Germain e Mamelodi Sundowns, e os jogos da Liga Portugal de 21, 22 e 27 de dezembro. [TO-FILL: resultado da final da Copa Intercontinental, 16 de dezembro] [TO-FILL: resultados da Liga Portugal, 21, 22 e 27 de dezembro] No Brasil, o futebol profissional está de férias: a conversa é o mercado da bola, mas a janela só abre na segunda, 4.")
f.gloss("kit — 대회 번호와 티셔츠 · placar — 경기 결과 · dérbi — 같은 도시 라이벌끼리의 경기 · janela — 구단이 선수를 영입할 수 있는 기간 · estreia — 대회에서 팀의 첫 경기.")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "15 quilômetros — a São Silvestre. 55 mil — as vagas da corrida. 128 — os times da Copinha. 11 — os títulos do Corinthians na Copinha. 29 de dezembro — o dérbi de Lisboa.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "당신은요? 새해맞이에 São Silvestre처럼 아침에 뛰나요, 아니면 밤 축제만 보나요? 포르투갈어로 두 문장을 쓰세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1145
p.text(MX, ty, "A SEMANA DO ESPORTE, DIA A DIA", 26, "sans", True, OLIVE)
rows = [
    ("Ter 29.12", "Dérbi de Lisboa", "Benfica × Sporting, 20h45, no Estádio da Luz"),
    ("Qua 30.12", "São Silvestre", "Último dia da retirada do kit, até as 18h"),
    ("Qui 31.12", "São Silvestre", "A corrida de 15 km, de manhã, na Paulista"),
    ("Qui 31.12", "Réveillon", "À noite, a festa na mesma Avenida Paulista"),
    ("Sáb 02.01", "Copinha", "Abertura: América-SP × Athletic-MG, 12h45"),
    ("Dom 03.01", "Copinha", "Corinthians às 11h; Santos às 19h"),
    ("Seg 04.01", "Portugal", "As aulas voltam; abre a janela de transferências"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Nota: esta edição fechou em 21 de dezembro. Os resultados do dérbi, da São Silvestre e da Copinha ainda não tinham acontecido — entram no fechamento. [TO-FILL: resultados de 29 e 31 de dezembro e de 2 e 3 de janeiro]"
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1640
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있습니다", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("4면 기사를 읽고 알맞은 답을 고르세요.")
e.ex("B1", "선택", "A", "São Silvestre는 12월 31일 목요일 아침에 열려요.",
     "A São Silvestre é... A. na quinta, 31, de manhã · B. no dia 25 · C. em janeiro", size=23, gap=20)
e.ex("B1", "선택", "B", "이적 시장은 1월 4일에 열려 3월 2일까지예요.",
     "A janela de transferências abre... A. no dia 29 · B. em 4 de janeiro · C. no dia 31", size=23, gap=20)
e.ex("B1", "선택", "A", "Copinha에는 20세 이하 팀이 128개 있어요.",
     "A Copinha reúne... A. 128 times sub-20 · B. 32 times · C. 28 times", size=23, gap=20)
e.ex("B1", "선택", "A", "São Silvestre는 15킬로미터에 참가 자리가 5만 5천 개예요.",
     "A Corrida de São Silvestre tem... A. 15 quilômetros · B. 42 quilômetros · C. 5 quilômetros", size=23, gap=20)
e.ex("B1", "선택", "B", "Benfica × Sporting 더비는 12월 29일 화요일 20시 45분에 열려요.",
     "O dérbi de Lisboa, Benfica × Sporting, é... A. no dia 25 · B. na terça, 29 · C. no dia 4 de janeiro", size=23, gap=20)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "어휘",
            ["o kit", "o placar", "o dérbi", "a janela"],
            ["o número e a camiseta da corrida",
             "o resultado do jogo",
             "o jogo entre rivais da mesma cidade",
             "o período das contratações"],
            ["a", "b", "c", "d"],
            ["kit = 대회 번호와 티셔츠 (a)", "placar = 경기 결과 (b)", "dérbi = 같은 도시 라이벌끼리의 경기 (c)", "janela = 선수 영입 기간 (d)"],
            instr="단어와 뜻을 연결하세요")
e.head("C　COMPARATIVOS", 25)
e.bridge("비교급의 알맞은 형태로 채우세요.")
e.ex("B1", "문장 완성", "mais", "128은 32보다 많아요: mais",
     "128 times são ___ do que 32 times. (mais / menos)", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "menos", "15는 42보다 적어요: menos",
     "15 quilômetros são ___ do que 42 quilômetros. (mais / menos)", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "mais", "5만 5천은 1만 5천보다 많아요: mais",
     "55 mil vagas são ___ do que 15 mil. (mais / menos)", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "menos", "5는 7보다 적어요: menos",
     "5 noites de festa são ___ do que 7 noites. (mais / menos)", instr="빈칸 채우기", size=23, gap=20)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("동사의 과거형(pretérito perfeito)으로 채우세요.")
e.ex("B1", "문장 완성", "começou", "começar의 과거형(ela): começou",
     "A retirada do kit ___ (começar) no sábado, 26.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "cancelaram", "cancelar의 과거형(eles): cancelaram",
     "Jorge & Mateus ___ (cancelar) o show em Salvador.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "anunciou", "anunciar의 과거형(ele): anunciou",
     "O metrô de Lisboa ___ (anunciar) greve no dia 31.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "fechou", "fechar의 과거형(ela): fechou",
     "A Paulista ___ (fechar) para os carros na virada passada.", instr="빈칸 채우기", size=23, gap=20)
e.ex("B1", "문장 완성", "voltaram", "voltar의 과거형(elas): voltaram",
     "Os corredores ___ (voltar) para casa depois da corrida.", instr="빈칸 채우기", size=23, gap=20)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
