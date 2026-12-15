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
f.gloss("desfile — 通りを行くお祭りのパレード · luzes — 街のクリスマスイルミネーション · mercado — クリスマスマーケット · gratuito — 入場無料 · troféu — 勝者への賞。")
f.end_report()

zx = COLX[2]
image(p, "gramado.jpg", zx + 41, 200, 340, 640)
caption(p, zx, 200 + 640, CW,
        "グラマドの Igreja Matriz São Pedro。Serra Gaúcha のこの街は、ブラジルの真夏にヨーロッパの冬のクリスマスを作ります。",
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
etvous = "あなたは？　あなたのクリスマスは、グラマドの作り物の雪、リスボンのイルミネーション、それともコパカバーナのサンバですか。ポルトガル語で2文書きましょう。"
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
p.text(RIGHT, ey + 28, "解答は8ページにあります", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("3ページの本文を読んで、正しい答えを選んでください。")
e.ex("A2", "選択", "A", "グラマドの Natal Luz は88日間、400を超える行事があります。",
     "O Natal Luz de Gramado dura... A. 88 dias · B. 8 dias · C. 400 dias", size=20, gap=8)
e.ex("A2", "選択", "B", "Rossio のクリスマスマーケットは21日月曜に終わります。",
     "O mercado de Natal do Rossio termina... A. no dia 25 · B. na segunda, 21 · C. no dia 6 de janeiro", size=20, gap=8)
e.ex("A2", "選択", "A", "Encontro de Natal は26日土曜にコパカバーナで開かれ、無料です。",
     "O Encontro de Natal, em Copacabana, é... A. gratuito · B. só para convidados · C. no dia 31", size=20, gap=8)
e.ex("A2", "選択", "A", "Anitta は Prêmio Multishow 2026 で賞を5つ取りました。",
     "Anitta ganhou, no Multishow, ... A. cinco troféus · B. um troféu · C. dez troféus", size=20, gap=8)
e.ex("B1", "選択", "B", "年間ヒット賞は Jeninho と Mariana Fagundes の «Peão Todo Tatuado» でした。",
     "O Hit do Ano do Multishow foi... A. «Desgraça» · B. «Peão Todo Tatuado» · C. «Só pra tu»", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("枠の中の単語を使ってください。")
e.para("desfile · luzes · mercado · gratuito · troféu · palco", 17, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "文の完成", "desfile", "desfile ＝ 通りを行くお祭りのパレード",
     "O Grande ___ de Natal passa às 20h em Gramado.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文の完成", "luzes", "luzes ＝ 街のクリスマスイルミネーション",
     "As ___ de Lisboa ficam até 6 de janeiro.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文の完成", "mercado", "mercado ＝ クリスマスマーケット",
     "O ___ de Natal do Rossio termina na segunda, 21.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文の完成", "gratuito", "gratuito ＝ 入場無料",
     "O show de Copacabana é ___.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文の完成", "troféu", "troféu ＝ 勝者への賞",
     "Alceu Valença recebeu o ___ Especial do Ano.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文の完成", "palco", "palco ＝ 歌手が歌う舞台",
     "O Encontro de Natal é no ___ Rio, em Copacabana.", instr="穴埋め", size=20, gap=8)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("過去形（pretérito perfeito）の動詞で埋めてください。")
e.ex("B1", "文の完成", "acendeu", "acender の過去形（ela）：acendeu",
     "A árvore da Praça do Comércio ___ (acender) no dia 29 de novembro.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文の完成", "ganhou", "ganhar の過去形（ela）：ganhou",
     "Anitta ___ (ganhar) cinco troféus no Multishow.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文の完成", "foi", "ser の過去形（ele）：foi",
     "O Hit do Ano ___ (ser) «Peão Todo Tatuado».", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文の完成", "recebeu", "receber の過去形（ele）：recebeu",
     "Alceu Valença ___ (receber) o Troféu Especial do Ano.", instr="穴埋め", size=20, gap=8)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("単語を正しい順序に並べてください。")
e.ex("B1", "文を作る", "O Natal Luz dura 88 dias.", "主語＋動詞＋時",
     "o natal luz / dura / 88 dias → ___", instr="文を作りなさい", size=20, gap=8)
e.ex("A2", "文を作る", "O show é gratuito.", "主語＋動詞＋形容詞",
     "o show / é / gratuito → ___", instr="文を作りなさい", size=20, gap=8)
e.ex("B1", "文を作る", "Anitta ganhou cinco troféus.", "主語＋動詞＋目的語",
     "anitta / ganhou / cinco troféus → ___", instr="文を作りなさい", size=20, gap=8)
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
f.gloss("janela — クラブが選手を獲得できる移籍期間 · mercado da bola — サッカーの移籍市場 · jornada — ポルトガルリーグの節 · dérbi — 同じ街のライバル同士の試合 · kit — レースのゼッケンとシャツ。")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "2 de dezembro — o fim do Brasileirão. 6 de dezembro — o penta do Palmeiras na Copa. 15 quilômetros — a São Silvestre. 55 mil — as vagas da corrida. 29 de dezembro — o dérbi Benfica × Sporting.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "あなたは？　あなたのクリスマスはブラジルサッカーのように休みますか、それとも São Silvestre のように走りますか。ポルトガル語で2文書きましょう。"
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
p.text(RIGHT, ey + 28, "解答は8ページにあります", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("4ページの本文を読んで、正しい答えを選んでください。")
e.ex("B1", "選択", "A", "Brasileirão は12月2日に終わり、Flamengo が優勝しました。",
     "O Brasileirão terminou... A. em 2 de dezembro · B. no dia 25 · C. em janeiro", size=22, gap=16)
e.ex("B1", "選択", "B", "移籍期間は1月4日に始まり、3月2日までです。",
     "A janela de transferências abre... A. no dia 21 · B. em 4 de janeiro · C. no dia 31", size=22, gap=16)
e.ex("B1", "選択", "A", "Rio Ave × Benfica と Famalicão × Porto は21日月曜です。",
     "Na segunda, 21, em Portugal, jogam... A. Rio Ave × Benfica e Famalicão × Porto · B. Benfica × Sporting · C. Santa Clara × Estrela", size=22, gap=16)
e.ex("B1", "選択", "A", "São Silvestre は15キロで、定員は5万5千人です。",
     "A Corrida de São Silvestre tem... A. 15 quilômetros · B. 42 quilômetros · C. 5 quilômetros", size=22, gap=16)
e.ex("B1", "選択", "B", "Benfica × Sporting のダービーは12月29日火曜です。",
     "O dérbi de Lisboa, Benfica × Sporting, é... A. no dia 25 · B. na terça, 29 · C. no dia 21", size=22, gap=16)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "語彙",
            ["a janela", "a jornada", "o dérbi", "o kit"],
            ["o período das contratações",
             "a rodada do campeonato português",
             "o jogo entre rivais da mesma cidade",
             "o número e a camiseta da corrida"],
            ["a", "b", "c", "d"],
            ["janela ＝ 選手獲得の移籍期間 (a)", "jornada ＝ ポルトガルリーグの節 (b)", "dérbi ＝ 同じ街のライバル同士の試合 (c)", "kit ＝ レースのゼッケンとシャツ (d)"],
            instr="単語と意味を合わせなさい")
e.head("C　COMPARATIVOS", 25)
e.bridge("比較級の正しい形で埋めてください。")
e.ex("B1", "文の完成", "mais", "55 mil は15 mil より多いので mais",
     "55 mil vagas são ___ do que 15 mil. (mais / menos)", instr="穴埋め", size=22, gap=16)
e.ex("B1", "文の完成", "menos", "15は42より少ないので menos",
     "15 quilômetros são ___ do que 42 quilômetros. (mais / menos)", instr="穴埋め", size=22, gap=16)
e.ex("B1", "文の完成", "mais", "88は7より多いので mais",
     "88 dias são ___ do que 7 dias. (mais / menos)", instr="穴埋め", size=22, gap=16)
e.ex("B1", "文の完成", "menos", "3は7より少ないので menos",
     "3 dias de folga são ___ do que 7 dias. (mais / menos)", instr="穴埋め", size=22, gap=16)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("過去形（pretérito perfeito）の動詞で埋めてください。")
e.ex("B1", "文の完成", "terminou", "terminar の過去形（ele）：terminou",
     "O Brasileirão ___ (terminar) em 2 de dezembro.", instr="穴埋め", size=22, gap=16)
e.ex("B1", "文の完成", "venceu", "vencer の過去形（ele）：venceu",
     "O Palmeiras ___ (vencer) a Copa do Brasil no dia 6.", instr="穴埋め", size=22, gap=16)
e.ex("B1", "文の完成", "ganhou", "ganhar の過去形（ela）：ganhou",
     "Anitta ___ (ganhar) cinco troféus no dia 9.", instr="穴埋め", size=22, gap=16)
e.ex("B1", "文の完成", "acendeu", "acender の過去形（ela）：acendeu",
     "A árvore de Lisboa ___ (acender) em 29 de novembro.", instr="穴埋め", size=22, gap=16)
e.ex("B1", "文の完成", "começou", "começar の過去形（ele）：começou",
     "O Natal Luz ___ (começar) em 22 de outubro.", instr="穴埋め", size=22, gap=16)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
