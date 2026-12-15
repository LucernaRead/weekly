# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA", "A Lucerna", "A2 → B1 · Gramado, Lisboa e Copacabana")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("Gramado faz neve de mentira — e Lisboa acende as luzes", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2 → B1")
f.para("Em Gramado, na Serra Gaúcha, o Natal é um produto: a 41ª edição do Natal Luz vai de 22 de outubro a 17 de janeiro — são 88 dias e mais de 400 atividades. Nesta semana, o espetáculo Nativitaten acontece na segunda, 21, na quarta, 23, e no sábado, 26; o Grande Desfile de Natal passa na terça, 22, na quinta, 24, na sexta, 25, e no domingo, 27, sempre às 20h. A Vila de Natal abre todos os dias, das 9h às 21h, com entrada gratuita — na quinta, 24, das 9h às 19h, e na sexta, 25, das 11h às 21h. É uma cidade do sul do Brasil a fazer um inverno europeu — com neve de mentira, no meio do verão de verdade.")
f.para("E em Lisboa o inverno é de verdade: a árvore de Natal da Praça do Comércio acendeu no domingo, 29 de novembro, e as luzes ficam até 6 de janeiro. O Wonderland Lisboa, no Parque Eduardo VII, abre na quinta, 24, das 10h às 16h, e na sexta, 25, das 16h à meia-noite. E o mercado de Natal do Rossio termina na segunda, 21 — o primeiro dia desta edição é o último dia do mercado. Casaco, luzes e bolo-rei: é o Natal português.")
f.para("E o Rio responde com samba na areia: no sábado, 26, o Encontro de Natal reúne Zeca Pagodinho, Alcione e Jorge Aragão no Palco Rio, em Copacabana, com a turnê «O Maior Encontro do Samba». O show é gratuito e abre a programação do Réveillon — na quinta, 31, são 13 palcos espalhados pela cidade, e Copacabana recebe os fogos da meia-noite. Três cidades, uma língua, três Natais.")
f.para("E a música brasileira já tem os seus vencedores: na quarta, 9 de dezembro, o Prêmio Multishow 2026, na Farmasi Arena, no Rio, deu cinco troféus a Anitta — Artista do Ano, Álbum do Ano por «Equilibrivm I e II», Show do Ano, Clipe TVZ do Ano com «Desgraça» e Brega/Arrocha do Ano com «Só pra tu». O Hit do Ano foi «Peão Todo Tatuado», de Jeninho e Mariana Fagundes; a Revelação do Ano, NandaTsunami; e Alceu Valença recebeu o Troféu Especial do Ano.")
f.gloss("desfile 遊行，節慶隊伍沿街而行 · luzes 燈飾，城市的聖誕燈光 · mercado 市集，聖誕市集 · gratuito 免費，不用買票 · troféu 獎盃，頒給得獎者的獎。")
f.end_report()

zx = COLX[2]
image(p, "gramado.jpg", zx + 41, 200, 340, 640)
caption(p, zx, 200 + 640, CW,
        "Gramado 的 Igreja Matriz São Pedro 教堂：這座 Serra Gaúcha 山區城市在巴西盛夏裡打造歐洲冬天的聖誕節。",
        "Foto: Fernando S. Aldado / Wikimedia Commons — Domínio público")

ix = COLX[3]
semana = ["Seg 21 — Nativitaten em Gramado; o mercado do Rossio termina.",
          "Ter 22 — o Grande Desfile de Natal, às 20h.",
          "Qui 24 — a ceia; o Wonderland Lisboa fecha às 16h.",
          "Sex 25 — o Natal; o Grande Desfile passa outra vez.",
          "Sáb 26 — o Encontro de Natal em Copacabana.",
          "Dom 27 — o Grande Desfile fecha a semana em Gramado."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in semana) + 110
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "TRÊS NATAIS, DIA A DIA", 24, "sans", True, OLIVE)
yy3 += 52
for t in semana:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "換你說說：你想要哪一種聖誕節 — Gramado 的人造雪、里斯本的燈飾，還是 Copacabana 的森巴？用葡萄牙語寫兩句。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
ky3 = ey3 + eh + 26
kb = "o desfile · as luzes · o mercado · o palco — quatro palavras para dezembro."
kh = 62 + len(wrap(kb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(ix, ky3, CW, kh, fill=BOX)
yy3 = ky3 + 16
p.text(ix + 22, yy3 + 26, "PALAVRAS DO NATAL", 22, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, kb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", ky3 + kh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("讀第3版的文章，選出正確答案。")
e.ex("A2", "單選", "A", "Gramado 的 Natal Luz 為期88天，有超過400項活動。",
     "O Natal Luz de Gramado dura... A. 88 dias · B. 8 dias · C. 400 dias", size=20, gap=8)
e.ex("A2", "單選", "B", "Rossio 的聖誕市集12月21日星期一結束。",
     "O mercado de Natal do Rossio termina... A. no dia 25 · B. na segunda, 21 · C. no dia 6 de janeiro", size=20, gap=8)
e.ex("A2", "單選", "A", "聖誕相聚演唱會12月26日星期六在 Copacabana 舉行，而且免費。",
     "O Encontro de Natal, em Copacabana, é... A. gratuito · B. só para convidados · C. no dia 31", size=20, gap=8)
e.ex("A2", "單選", "A", "Anitta 在2026年 Multishow 獎拿了五座獎盃。",
     "Anitta ganhou, no Multishow, ... A. cinco troféus · B. um troféu · C. dez troféus", size=20, gap=8)
e.ex("B1", "單選", "B", "年度熱門歌曲是 Jeninho 和 Mariana Fagundes 的「Peão Todo Tatuado」。",
     "O Hit do Ano do Multishow foi... A. «Desgraça» · B. «Peão Todo Tatuado» · C. «Só pra tu»", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("用框裡的詞。")
e.para("desfile · luzes · mercado · gratuito · troféu · palco", 17, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "完成句子", "desfile", "desfile = 節慶隊伍沿街而行",
     "O Grande ___ de Natal passa às 20h em Gramado.", instr="完成句子", size=20, gap=8)
e.ex("A2", "完成句子", "luzes", "luzes = 城市的聖誕燈光",
     "As ___ de Lisboa ficam até 6 de janeiro.", instr="完成句子", size=20, gap=8)
e.ex("A2", "完成句子", "mercado", "mercado = 聖誕市集",
     "O ___ de Natal do Rossio termina na segunda, 21.", instr="完成句子", size=20, gap=8)
e.ex("A2", "完成句子", "gratuito", "gratuito = 免費，不用買票",
     "O show de Copacabana é ___.", instr="完成句子", size=20, gap=8)
e.ex("A2", "完成句子", "troféu", "troféu = 頒給得獎者的獎盃",
     "Alceu Valença recebeu o ___ Especial do Ano.", instr="完成句子", size=20, gap=8)
e.ex("B1", "完成句子", "palco", "palco = 歌手演唱的舞台",
     "O Encontro de Natal é no ___ Rio, em Copacabana.", instr="完成句子", size=20, gap=8)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("用動詞的過去式（pretérito perfeito）完成句子。")
e.ex("B1", "完成句子", "acendeu", "acender 過去式（ela）：acendeu",
     "A árvore da Praça do Comércio ___ (acender) no dia 29 de novembro.", instr="完成句子", size=20, gap=8)
e.ex("B1", "完成句子", "ganhou", "ganhar 過去式（ela）：ganhou",
     "Anitta ___ (ganhar) cinco troféus no Multishow.", instr="完成句子", size=20, gap=8)
e.ex("B1", "完成句子", "foi", "ser 過去式（ele）：foi",
     "O Hit do Ano ___ (ser) «Peão Todo Tatuado».", instr="完成句子", size=20, gap=8)
e.ex("B1", "完成句子", "recebeu", "receber 過去式（ele）：recebeu",
     "Alceu Valença ___ (receber) o Troféu Especial do Ano.", instr="完成句子", size=20, gap=8)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("把詞語排成正確的順序。")
e.ex("B1", "造句", "O Natal Luz dura 88 dias.", "主詞 + 動詞 + 時間",
     "o natal luz / dura / 88 dias → ___", instr="造句", size=20, gap=8)
e.ex("A2", "造句", "O show é gratuito.", "主詞 + 動詞 + 形容詞",
     "o show / é / gratuito → ___", instr="造句", size=20, gap=8)
e.ex("B1", "造句", "Anitta ganhou cinco troféus.", "主詞 + 動詞 + 受詞",
     "anitta / ganhou / cinco troféus → ___", instr="造句", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE", "A Lucerna", "NÍVEL B1 · Férias no Brasil, jogo em Portugal")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("No Brasil, férias; em Portugal, a bola continua", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("O futebol brasileiro está de férias: o Brasileirão terminou na quarta, 2 de dezembro, com o Flamengo campeão, e a Copa do Brasil terminou no domingo, 6, com o Palmeiras pentacampeão. Nesta semana de Natal não há jogo oficial no Brasil — a conversa é o mercado da bola: quem sai, quem chega, quem muda de treinador. Mas a janela de transferências só abre na segunda, 4 de janeiro, e vai até 2 de março. Até lá, é só negociação e rumor. A Série A de 2027 deve começar no fim de janeiro.")
f.para("Fora do país, o Palmeiras ficou pelo caminho: depois de vencer o Toluca por 2 a 1, na quarta, 9, empatou 0 a 0 com o Mamelodi Sundowns no sábado, 12, e perdeu nos pênaltis, por 5 a 4. A final da Copa Intercontinental, na quarta, 16 de dezembro, é Paris Saint-Germain × Mamelodi Sundowns. [TO-FILL: resultado da final da Copa Intercontinental, 16 de dezembro] O resultado completo sai na próxima edição — nesta, fica o registro: o campeão da Copa do Brasil termina o ano sem a taça intercontinental.")
f.para("Em Portugal, ao contrário, a bola não para: a 15ª jornada da Liga entra nesta semana. Na segunda, 21, o Rio Ave recebe o Benfica, às 18h45, e o Famalicão recebe o Porto, às 20h45. Na terça, 22, o Braga recebe o Académico de Viseu e o Sporting recebe o Estoril. Depois, a Liga faz uma pausa de Natal — de 24 a 26 não há jogos — e volta no domingo, 27, com Santa Clara × Estrela da Amadora. E o dérbi de Lisboa, Benfica × Sporting, fica para a terça, 29: é o jogo da próxima edição.")
f.para("E quem corre não descansa: a 101ª Corrida de São Silvestre é na quinta, 31 de dezembro, de manhã, em São Paulo — 15 quilômetros, com partida e chegada na Avenida Paulista e 55 mil vagas. A retirada do kit começa no sábado, 26, e vai até o dia 30, no Pavilhão da Bienal, no Parque Ibirapuera. Ou seja: o Natal acaba e, no dia seguinte, o corredor já vai buscar o número de peito.")
f.gloss("janela 轉會窗，球會可以簽球員的期間 · mercado da bola 足球轉會市場 · jornada 輪次，葡萄牙聯賽的一輪比賽 · dérbi 德比，同城對手之間的比賽 · kit 參賽包，路跑的號碼布和上衣。")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "2 de dezembro — o fim do Brasileirão. 6 de dezembro — o penta do Palmeiras na Copa. 15 quilômetros — a São Silvestre. 55 mil — as vagas da corrida. 29 de dezembro — o dérbi Benfica × Sporting.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "換你說說：聖誕節你像巴西足球一樣休息 — 還是像 São Silvestre 路跑一樣奔跑？用葡萄牙語寫兩句。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1120
p.text(MX, ty, "A SEMANA DO FUTEBOL, DIA A DIA", 26, "sans", True, OLIVE)
rows = [
    ("Qua 16.12", "Intercontinental", "Final: Paris Saint-Germain × Mamelodi Sundowns"),
    ("Seg 21.12", "Liga Portugal", "Rio Ave × Benfica, 18h45 · Famalicão × Porto, 20h45"),
    ("Ter 22.12", "Liga Portugal", "Braga × Académico de Viseu · Sporting × Estoril, 20h45"),
    ("24–26.12", "Pausa de Natal", "Sem jogos em Portugal; no Brasil, férias"),
    ("Sáb 26.12", "São Silvestre", "Começa a retirada do kit, no Parque Ibirapuera"),
    ("Dom 27.12", "Liga Portugal", "Santa Clara × Estrela da Amadora, 15h30"),
    ("Ter 29.12", "Dérbi de Lisboa", "Benfica × Sporting, 20h45 — o jogo da próxima edição"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Nota: esta edição fechou em 14 de dezembro. Os jogos de 21, 22 e 27 de dezembro ainda não tinham acontecido — os resultados saem na próxima edição. [TO-FILL: resultados da Liga Portugal, 21, 22 e 27 de dezembro]"
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1640
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("讀第4版的文章，選出正確答案。")
e.ex("B1", "單選", "A", "Brasileirão 巴西甲級聯賽12月2日結束，Flamengo 奪冠。",
     "O Brasileirão terminou... A. em 2 de dezembro · B. no dia 25 · C. em janeiro", size=22, gap=16)
e.ex("B1", "單選", "B", "1月4日開啟，到3月2日為止。",
     "A janela de transferências abre... A. no dia 21 · B. em 4 de janeiro · C. no dia 31", size=22, gap=16)
e.ex("B1", "單選", "A", "12月21日星期一：Rio Ave × Benfica 和 Famalicão × Porto。",
     "Na segunda, 21, em Portugal, jogam... A. Rio Ave × Benfica e Famalicão × Porto · B. Benfica × Sporting · C. Santa Clara × Estrela", size=22, gap=16)
e.ex("B1", "單選", "A", "São Silvestre 路跑全長15公里，有5.5萬個名額。",
     "A Corrida de São Silvestre tem... A. 15 quilômetros · B. 42 quilômetros · C. 5 quilômetros", size=22, gap=16)
e.ex("B1", "單選", "B", "Benfica × Sporting 德比在12月29日星期二。",
     "O dérbi de Lisboa, Benfica × Sporting, é... A. no dia 25 · B. na terça, 29 · C. no dia 21", size=22, gap=16)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "詞彙配對",
            ["a janela", "a jornada", "o dérbi", "o kit"],
            ["o período das contratações",
             "a rodada do campeonato português",
             "o jogo entre rivais da mesma cidade",
             "o número e a camiseta da corrida"],
            ["a", "b", "c", "d"],
            ["janela = 簽球員的期間 (a)", "jornada = 葡萄牙聯賽的一輪 (b)", "dérbi = 同城對手之間的比賽 (c)", "kit = 路跑的號碼布和上衣 (d)"],
            instr="把詞語和定義配對")
e.head("C　COMPARATIVOS", 25)
e.bridge("用比較級的正確形式完成句子。")
e.ex("B1", "完成句子", "mais", "5.5萬比1.5萬多：mais",
     "55 mil vagas são ___ do que 15 mil. (mais / menos)", instr="完成句子", size=22, gap=16)
e.ex("B1", "完成句子", "menos", "15比42少：menos",
     "15 quilômetros são ___ do que 42 quilômetros. (mais / menos)", instr="完成句子", size=22, gap=16)
e.ex("B1", "完成句子", "mais", "88比7多：mais",
     "88 dias são ___ do que 7 dias. (mais / menos)", instr="完成句子", size=22, gap=16)
e.ex("B1", "完成句子", "menos", "3比7少：menos",
     "3 dias de folga são ___ do que 7 dias. (mais / menos)", instr="完成句子", size=22, gap=16)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("用動詞的過去式（pretérito perfeito）完成句子。")
e.ex("B1", "完成句子", "terminou", "terminar 過去式（ele）：terminou",
     "O Brasileirão ___ (terminar) em 2 de dezembro.", instr="完成句子", size=22, gap=16)
e.ex("B1", "完成句子", "venceu", "vencer 過去式（ele）：venceu",
     "O Palmeiras ___ (vencer) a Copa do Brasil no dia 6.", instr="完成句子", size=22, gap=16)
e.ex("B1", "完成句子", "ganhou", "ganhar 過去式（ela）：ganhou",
     "Anitta ___ (ganhar) cinco troféus no dia 9.", instr="完成句子", size=22, gap=16)
e.ex("B1", "完成句子", "acendeu", "acender 過去式（ela）：acendeu",
     "A árvore de Lisboa ___ (acender) em 29 de novembro.", instr="完成句子", size=22, gap=16)
e.ex("B1", "完成句子", "começou", "começar 過去式（ele）：começou",
     "O Natal Luz ___ (começar) em 22 de outubro.", instr="完成句子", size=22, gap=16)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
