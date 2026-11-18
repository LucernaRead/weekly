# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　文化", "A Lucerna", "A2 → B1　O Advento começa: quatro velas até o Natal")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("O Advento começa: quatro velas até o Natal", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: A2 → B1")
f.para("No domingo, 29 de novembro, começa o Advento: as quatro semanas antes do Natal. É o tempo da espera e da preparação — nas igrejas, nas casas e nas ruas, as luzes de Natal começam a aparecer.")
f.para("O símbolo do Advento é a coroa: um círculo de ramos verdes com quatro velas. A cada domingo, acende-se uma vela a mais — e a luz vai crescendo até o Natal. Três velas são roxas, a cor da espera; a terceira, acesa no dia 13, é rosa, a cor da alegria.")
f.para("Os quatro domingos do Advento em 2026 são 29 de novembro e 6, 13 e 20 de dezembro. O Natal é na sexta, 25 de dezembro. E a tradição é antiga: a primeira coroa do Advento, com uma vela para cada dia, foi feita em 1839, na Alemanha, para as crianças contarem os dias.")
f.para("E por que 29 de novembro? Porque o Advento começa sempre no quarto domingo antes do Natal. Em 2026, o Natal cai numa sexta — e o domingo mais perto de 30 de novembro é o dia 29. Sem pressa, uma vela de cada vez: o Natal chega com a luz.")
f.gloss("o Advento 將臨期 · a vela 蠟燭 · a coroa 花環 · a espera 等待 · a luz 光 · acender 點燃。")
f.head("UM CÍRCULO, QUATRO VELAS", 25)
f.para("Uma coroa é um círculo — sem começo e sem fim. No Advento, o círculo é de ramos verdes, e a luz cresce a cada domingo: uma vela, depois duas, três, quatro. No Natal, a luz está completa.")
f.end_report()

# col 2: Honthorst Nativity (1393x1000 -> 340x244)
zx = COLX[2]
image(p, "natal.jpg", zx + 41, 200, 340, 244)
caption(p, zx, 200 + 244, CW,
        "«A Adoração do Menino», de Gerard van Honthorst (1619–20): o Menino Jesus no centro, cercado de luz — a imagem do Natal que o Advento espera.",
        "Pintura: Gerard van Honthorst / Wikimedia Commons — Domínio público")

# col 3: calendar box + e você + words box (sequential)
ix = COLX[3]
semana = ["Dom 29 — o 1º domingo do Advento.",
          "Dom 6 — o 2º domingo do Advento.",
          "Dom 13 — o 3º domingo: a vela rosa.",
          "Dom 20 — o 4º domingo do Advento."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in semana) + 58  # W47 fix1 (+26): keeps the last line inside the box.
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "OS DOMINGOS DO ADVENTO", 24, "sans", True, OLIVE)
yy3 += 52
for t in semana:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E você? Na sua casa, há uma tradição de Natal — uma vela, uma árvore, um presépio? Escreva duas frases em português e mande para a redação."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("你家有聖誕傳統嗎？蠟燭、聖誕樹、馬槽？寫兩句寄來。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　說說你自己", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "你家有聖誕傳統嗎？蠟燭、聖誕樹、馬槽？寫兩句寄來。", 20, "sans", False, GREY, CW - 44, 1.42)
ky3 = ey3 + eh + 26
kb = "o Advento · a vela · a coroa · o Natal · «acender» — cinco palavras para a espera do Natal."
kh = 62 + len(wrap(kb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(ix, ky3, CW, kh, fill=BOX)
yy3 = ky3 + 16
p.text(ix + 22, yy3 + 26, "PALAVRAS DO NATAL", 22, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, kb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", ky3 + kh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　第 3 版練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第 8 版　題目可跨級混排，按題號找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("讀第 3 版文章，選出正確答案。")
e.ex("A2", "單選", "C", "將臨期 11 月 29 日開始",
     "O Advento começa... A. no dia 25 · B. na sexta, 27 · C. no domingo, 29 de novembro", size=20, gap=8)
e.ex("A2", "單選", "B", "將臨期花環有四支蠟燭",
     "A coroa do Advento tem... A. duas velas · B. quatro velas · C. dez velas", size=20, gap=8)
e.ex("A2", "單選", "A", "第三支蠟燭是粉色，代表喜樂",
     "A terceira vela é... A. rosa, a cor da alegria · B. roxa, a cor da espera · C. branca, a cor do Natal", size=20, gap=8)
e.ex("A2", "單選", "B", "聖誕節在 12 月 25 日週五",
     "O Natal é... A. no domingo, 29 · B. na sexta, 25 de dezembro · C. no sábado, 20", size=20, gap=8)
e.ex("B1", "單選", "A", "第一個將臨期花環 1839 年在德國製成",
     "A primeira coroa do Advento foi feita... A. em 1839, na Alemanha · B. em 2010, no Brasil · C. em 1572, em Lisboa", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("用方框裡的詞填空。")
e.para("Advento · vela · coroa · espera · luz · acender", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "完成句子", "Advento", "Advento = 將臨期",
     "No domingo, 29, começa o ___.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "vela", "vela = 蠟燭",
     "A cada domingo, acende-se uma ___ a mais.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "coroa", "coroa = 花環",
     "A ___ do Advento é um círculo de ramos verdes.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "espera", "espera = 等待",
     "O Advento é o tempo da ___ do Natal.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "luz", "luz = 光",
     "A ___ vai crescendo até o Natal.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "acender", "acender = 點燃",
     "No domingo, vamos ___ a primeira vela.", instr="填空", size=20, gap=8)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("用過去式（pretérito perfeito）補全。")
e.ex("B1", "完成句子", "começou", "começar 過去式 ele 形式：começou",
     "O Advento ___ (começar) no domingo, 29 de novembro.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "foi", "ser 過去式 ela 形式：foi",
     "A primeira coroa ___ (ser) feita em 1839.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "chegaram", "chegar 過去式 elas 形式：chegaram",
     "As luzes de Natal ___ (chegar) às ruas.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "pintou", "pintar 過去式 ele 形式：pintou",
     "Honthorst ___ (pintar) a Adoração do Menino em 1619.", instr="填空", size=20, gap=8)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("把詞組成正確的句子。")
e.ex("B1", "造句", "O Advento começa no domingo.", "主語 + 動詞 + 時間",
     "o advento / começa / no domingo → ___", instr="造句", size=20, gap=8)
e.ex("A2", "造句", "A coroa tem quatro velas.", "主語 + 動詞 + 受詞",
     "a coroa / tem / quatro velas → ___", instr="造句", size=20, gap=8)
e.ex("B1", "造句", "O Natal é na sexta, 25 de dezembro.", "主語 + 動詞 + 時間",
     "o natal / é / na sexta, 25 de dezembro → ___", instr="造句", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE　體育", "A Lucerna", "NÍVEL B1　A derrota para o Japão　輸給日本之後")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("O Brasil perdeu para o Japão: 3 a 2 em Singapura", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B1")
f.para("A pergunta da semana passada tem resposta: como foi a Seleção em Singapura? No sábado, 14, o Brasil perdeu para o Japão por 3 a 2, no Estádio Nacional de Singapura. O Japão abriu 2 a 0 em menos de 20 minutos, com Kubo e Nakamura.")
f.para("Vini Jr. marcou duas vezes — dois chutes de fora da área — e empatou o jogo. Mas a derrota veio no fim: Sakamoto decidiu aos 46 do segundo tempo, depois de um lance reclamado pelo Brasil. O Japão venceu por 3 a 2.")
f.para("O fim do jogo teve confusão: o técnico Carlo Ancelotti e o atacante Raphinha foram expulsos por reclamação. Na terça, 17, às 7h, a Seleção fecha o ano contra Singapura, no mesmo estádio. É o último jogo do Brasil em 2026.")
f.para("E o Brasileirão volta depois da pausa: no sábado, 14, Mirassol e Atlético-MG empataram por 0 a 0, na abertura da rodada 35. No sábado, 21, às 16h30, Palmeiras × Flamengo: o jogo que pode decidir o título. E no mesmo dia, às 19h30, o Atlético-MG joga a final da Sul-Americana contra o Boca Juniors, em Barranquilla. A final da Copa do Brasil é no domingo, 6 de dezembro, no Mané Garrincha, em Brasília.")
f.gloss("a derrota 失敗 · o empate 平局 · decidir 決定 · a confusão 混亂 · reclamar 抗議 · o título 冠軍頭銜。")
f.end_report()

# col 3: data box + e você (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Japão 3 × 2 Brasil — sábado, 14, em Singapura; Vini Jr. marca duas vezes. Mirassol 0 × 0 Atlético-MG — a abertura da rodada 35. 13 — os dias da segunda, 23, até a final da Copa, no dia 6 de dezembro.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "E você? Depois do 3 a 2, o que a Seleção precisa melhorar? Escreva duas frases em português e mande para a redação."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("3 比 2 之後，國家隊需要改進什麼？寫兩句寄來。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E VOCÊ?　說說你自己", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "3 比 2 之後，國家隊需要改進什麼？寫兩句寄來。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1140
p.text(MX, ty, "A SEMANA DO FUTEBOL　足球週曆", 26, "sans", True, OLIVE)
rows = [
    ("Sáb 14.11", "Seleção", "Japão 3 × 2 Brasil — Vini Jr. marca duas vezes; Sakamoto decide no fim"),
    ("Sáb 14.11", "Brasileirão", "Mirassol 0 × 0 Atlético-MG — a abertura da rodada 35"),
    ("Ter 17.11", "Seleção", "Singapura × Brasil, às 7h — o último jogo do ano"),
    ("Qua 18.11", "Brasileirão", "Cruzeiro × Palmeiras, às 20h30 — rodada 35; Flamengo × Athletico-PR, às 20h30"),
    ("Qui 19.11", "Brasileirão", "Vasco × Internacional, às 19h30; São Paulo × Fluminense, às 21h30"),
    ("Sáb 21.11", "Brasileirão", "Palmeiras × Flamengo, às 16h30 — o jogo do título"),
    ("Sáb 21.11", "Sul-Americana", "Atlético-MG × Boca, às 19h30 — a final, em Barranquilla"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Nota: esta edição fechou em 16 de novembro. Os jogos de 17 a 22 ainda não tinham acontecido — os resultados saem na próxima edição."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　第 4 版練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第 8 版　題目可跨級混排，按題號找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("讀第 4 版文章，選出正確答案。")
e.ex("B1", "單選", "B", "日本開場不到 20 分鐘就 2 比 0 領先",
     "O Japão abriu... A. 1 a 0 · B. 2 a 0 em menos de 20 minutos · C. 0 a 0", size=20, gap=8)
e.ex("B1", "單選", "B", "維尼修斯兩度破門扳平比分",
     "Vini Jr. marcou... A. uma vez · B. duas vezes e empatou o jogo · C. três vezes", size=20, gap=8)
e.ex("B1", "單選", "B", "坂本在下半場第 46 分鐘打入制勝球",
     "Sakamoto decidiu... A. no primeiro tempo · B. aos 46 do segundo tempo · C. nos pênaltis", size=20, gap=8)
e.ex("B1", "單選", "B", "安切洛蒂和拉菲尼亞因抗議被罰下",
     "No fim do jogo... A. nada aconteceu · B. Ancelotti e Raphinha foram expulsos por reclamação · C. o Brasil venceu", size=20, gap=8)
e.ex("B1", "單選", "A", "南美盃決賽：米內羅競技 × 博卡青年",
     "A final da Sul-Americana é entre... A. Atlético-MG e Boca Juniors · B. Palmeiras e Flamengo · C. Grêmio e Vasco", size=20, gap=8)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "詞彙配對",
            ["a derrota", "o empate", "a confusão", "reclamar"],
            ["o resultado de quem perde um jogo",
             "protestar contra uma decisão",
             "um jogo sem vencedor",
             "a briga no fim do jogo"],
            ["a", "c", "d", "b"],
            ["derrota=輸球的結果 a", "empate=無人獲勝的比賽 c", "confusão=比賽末段的混亂 d", "reclamar=對判罰提出抗議 b"],
            instr="把詞和釋義配對")
e.head("C　COMPARATIVOS", 25)
e.bridge("用括號裡正確的比較形式填空。")
e.ex("B1", "完成句子", "mais", "3 > 2：mais",
     "Três gols são ___ do que dois gols. (mais / menos)", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "mais", "2 > 0：mais",
     "Dois gols são ___ do que zero. (mais / menos)", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "mais", "7:00 < 7:15：mais cedo",
     "7h é ___ cedo do que 7h15. (mais / menos)", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "menos", "13 天 < 30 天：menos",
     "Treze dias são ___ do que um mês. (mais / menos)", instr="填空", size=20, gap=8)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("把句子補全成過去式（pretérito perfeito）。")
e.ex("B1", "完成句子", "perdeu", "perder 過去式 ele 形式：perdeu",
     "O Brasil ___ (perder) para o Japão por 3 a 2.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "marcou", "marcar 過去式 ele 形式：marcou",
     "Vini Jr. ___ (marcar) duas vezes.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "decidiu", "decidir 過去式 ele 形式：decidiu",
     "Sakamoto ___ (decidir) no fim do jogo.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "empataram", "empatar 過去式 eles 形式：empataram",
     "Mirassol e Atlético-MG ___ (empatar) por 0 a 0.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "foram", "ser 過去式複數：foram",
     "Ancelotti e Raphinha ___ (ser) expulsos.", instr="填空", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
