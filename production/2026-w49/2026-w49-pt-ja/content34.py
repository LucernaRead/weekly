# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　文化", "A Lucerna", "A2 → B1　O Dia Nacional do Samba: 2 de dezembro")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("Dia Nacional do Samba: 2 de dezembro", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: A2 → B1")
f.para("Na quarta, 2 de dezembro, é o Dia Nacional do Samba: o dia da música que é a cara do Brasil. O samba nasceu nos terreiros da Bahia e virou o som do país — do Carnaval à roda de samba de fim de semana.")
f.para("E por que 2 de dezembro? A data lembra a primeira visita do compositor Ary Barroso a Salvador, em 1940. O vereador Luís Monteiro da Costa propôs a data — e, em 1963, o dia virou uma festa nacional. Ary Barroso é o autor de «Aquarela do Brasil» (1939), um dos sambas mais conhecidos do mundo.")
f.para("Em dezembro, São Paulo tem mais de 65 shows de samba gratuitos, em 47 lugares da cidade. E o samba também está no cinema: na quinta, 3, estreia «Amadeo e o Hipotético Mundo Novo», uma animação brasileira sobre ciência e liberdade.")
f.para("E o Natal se aproxima: no domingo, 6, acende-se a segunda vela do Advento — e a luz cresce a cada domingo. Três velas são roxas; a terceira, no dia 13, é rosa, a cor da alegria. O Natal é na sexta, 25 de dezembro.")
f.gloss("o samba サンバ · o compositor 作曲家 · a roda de samba サンバの輪 · o Carnaval カーニバル · a vela ろうそく · acender ともす。")
f.head("O SAMBA E O NATAL", 25)
f.para("Dezembro é o mês do samba e do Natal: no dia 2, o samba; no dia 6, a segunda vela. A música e a luz crescem juntas até o dia 25.")
f.end_report()

# col 2: Ary Barroso portrait (850x1494 -> 260x392)
zx = COLX[2]
image(p, "ary1939.jpg", zx + 81, 200, 260, 392)
caption(p, zx, 200 + 392, CW,
        "Ary Barroso (1903–1964), em foto de 1939: o compositor de «Aquarela do Brasil» — a visita dele a Salvador, em 1940, deu a data do Dia do Samba.",
        "Foto: autor desconhecido / Wikimedia Commons — Domínio público")

# col 3: calendar box + e você + words box (sequential)
ix = COLX[3]
semana = ["Dom 29 — o 1º domingo do Advento.",
          "Dom 6 — o 2º domingo do Advento.",
          "Dom 13 — o 3º domingo: a vela rosa.",
          "Dom 20 — o 4º domingo do Advento."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in semana) + 58
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "OS DOMINGOS DO ADVENTO", 24, "sans", True, OLIVE)
yy3 += 52
for t in semana:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E você? Qual é o seu samba favorito — ou a sua música favorita de dezembro? Escreva duas frases em português e mande para a redação."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("いちばん好きなサンバは何ですか。あるいは12月にいちばん好きな歌は何ですか。2文書いて送ってください。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　自分のことを話そう", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "いちばん好きなサンバは何ですか。あるいは12月にいちばん好きな歌は何ですか。2文書いて送ってください。", 20, "sans", False, GREY, CW - 44, 1.42)
ky3 = ey3 + eh + 26
kb = "o samba · o compositor · a roda · o Natal · «acender» — cinco palavras para dezembro."
kh = 62 + len(wrap(kb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(ix, ky3, CW, kh, fill=BOX)
yy3 = ky3 + 16
p.text(ix + 22, yy3 + 26, "PALAVRAS DO SAMBA", 22, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, kb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", ky3 + kh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　3ページの練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "解答は8ページ　レベルは混ざっています。番号で答えを探そう", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("3ページの記事を読んで正しい答えを選ぼう。")
e.ex("A2", "1つ選ぼう", "B", "サンバの日は12月2日です",
     "O Dia Nacional do Samba é... A. no dia 25 · B. no dia 2 de dezembro · C. no dia 29", size=20, gap=8)
e.ex("A2", "1つ選ぼう", "A", "この日はアリ・バホーゾが1940年にサルヴァドールを初めて訪れたことを記念します",
     "A data lembra... A. a primeira visita de Ary Barroso a Salvador · B. o Carnaval · C. o Natal", size=20, gap=8)
e.ex("A2", "1つ選ぼう", "A", "アリ・バホーゾは「アクアレラ・ド・ブラジル」を書きました",
     "Ary Barroso é o autor de... A. «Aquarela do Brasil» · B. «Os Lusíadas» · C. «O Guarani»", size=20, gap=8)
e.ex("A2", "1つ選ぼう", "A", "サンパウロでは12月に無料のサンバ公演が65回以上あります",
     "Em dezembro, São Paulo tem... A. mais de 65 shows de samba gratuitos · B. 10 shows · C. nenhum show", size=20, gap=8)
e.ex("B1", "1つ選ぼう", "B", "クリスマスは12月25日金曜日です",
     "O Natal é... A. no domingo, 6 · B. na sexta, 25 de dezembro · C. no domingo, 20", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("枠の中の言葉で埋めよう。")
e.para("samba · compositor · roda · Carnaval · vela · acender", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "文を完成させよう", "Samba", "Samba = サンバ",
     "No dia 2, é o Dia Nacional do ___.", instr="補おう", size=20, gap=8)
e.ex("A2", "文を完成させよう", "compositor", "compositor = 作曲家",
     "Ary Barroso foi um grande ___.", instr="補おう", size=20, gap=8)
e.ex("A2", "文を完成させよう", "roda", "roda de samba = サンバの輪",
     "O samba se ouve na ___ de samba.", instr="補おう", size=20, gap=8)
e.ex("A2", "文を完成させよう", "Carnaval", "Carnaval = カーニバル",
     "O ___ é a grande festa do samba.", instr="補おう", size=20, gap=8)
e.ex("A2", "文を完成させよう", "vela", "vela = ろうそく",
     "No domingo, 6, acende-se a segunda ___.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "acender", "acender = ともす",
     "No domingo, vamos ___ a segunda vela.", instr="補おう", size=20, gap=8)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("過去形（pretérito perfeito）で補おう。")
e.ex("B1", "文を完成させよう", "visitou", "visitar 過去形 ele 形：visitou",
     "Ary Barroso ___ (visitar) Salvador em 1940.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "virou", "virar 過去形 ele 形：virou",
     "O dia ___ (virar) uma festa nacional em 1963.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "nasceu", "nascer、過去形、eleの形：nasceu",
     "O samba ___ (nascer) na Bahia.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "lembrou", "lembrar 過去形 ela 形：lembrou",
     "A data ___ (lembrar) a visita de Ary Barroso.", instr="補おう", size=20, gap=8)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("言葉を正しい順番に並べよう。")
e.ex("B1", "文を作ろう", "O samba é a cara do Brasil.", "主語 + 動詞 + 補語",
     "o samba / é / a cara do Brasil → ___", instr="文を作ろう", size=20, gap=8)
e.ex("A2", "文を作ろう", "A segunda vela acende-se no domingo.", "主語 + 動詞 + 時間",
     "a segunda vela / acende-se / no domingo → ___", instr="文を作ろう", size=20, gap=8)
e.ex("B1", "文を作ろう", "O Natal é na sexta, 25 de dezembro.", "主語 + 動詞 + 時間",
     "o natal / é / na sexta, 25 de dezembro → ___", instr="文を作ろう", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE　スポーツ", "A Lucerna", "NÍVEL B1　Boca campeão da Sul-Americana　ボカ、コパ・スダメリカーナ優勝")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Boca é campeão da Sul-Americana: 2 a 0 no Atlético-MG", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: B1")
f.para("No sábado, 21, o Boca Juniors venceu o Atlético-MG por 2 a 0, em Barranquilla, e é o campeão da Sul-Americana. Ascacíbar abriu o placar aos 16 minutos e Merentiel fechou o jogo no segundo tempo. O Boca venceu por 2 a 0 e é o campeão — o terceiro título do clube na competição, depois de 2004 e 2005.")
f.para("Para o Atlético-MG, é o segundo vice seguido: em 2025, o time perdeu a final para o Lanús, nos pênaltis, por 5 a 4. O técnico do Boca comemorou o fim de 18 anos sem título internacional — e o Galo volta para casa com mais uma derrota numa final.")
f.para("E o Brasileirão tem campeão: no sábado, 21, Palmeiras e Flamengo empataram por 1 a 1 — e o Flamengo é o campeão, com 80 pontos. O técnico é Leonardo Jardim. O time recebe a taça na quarta, 2, no Maracanã, depois do jogo contra a Chapecoense, na última rodada. A rodada 35 teve 10 jogos; a rodada 36 terminou na quarta, 25.")
f.para("E a semana é das finais: no sábado, 28, às 17h, Palmeiras × Estudiantes decidem a Libertadores, em Montevidéu. O Palmeiras busca o quarto título; o Estudiantes, o quinto. O Palmeiras venceu por 1 a 0, com gol de Ramón Sosa no segundo tempo, e é tetracampeão. E no domingo, 6, Grêmio × Palmeiras decidem a Copa do Brasil, em Brasília.")
f.para("E a Seleção fecha 2026 com o 7 a 0 em Singapura: a próxima data Fifa é só no fim de março de 2027.")
f.gloss("a derrota 敗北 · o vice 準優勝 · o placar スコアボード · fechar o jogo 勝利を決める · a taça カップ · o título 優勝/タイトル。")
f.end_report()

# col 3: data box + e você (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Boca 2 × 0 Atlético-MG — sábado, 21, em Barranquilla; Ascacíbar marca aos 16. Palmeiras 1 × 1 Flamengo — o jogo do título. 10 — os títulos nacionais do Flamengo. 18 — os anos do Boca sem título internacional.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "E você? O Boca mereceu o título — ou o Galo merecia mais? Escreva duas frases em português e mande para a redação."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("ボカは優勝にふさわしいですか。それとも雄鶏（アトレチコ・ミネイロ）のほうがふさわしいですか。2文書いて送ってください。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E VOCÊ?　自分のことを話そう", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "ボカは優勝にふさわしいですか。それとも雄鶏（アトレチコ・ミネイロ）のほうがふさわしいですか。2文書いて送ってください。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1120
p.text(MX, ty, "A SEMANA DO FUTEBOL　サッカーの1週間", 26, "sans", True, OLIVE)
rows = [
    ("Ter 17.11", "Seleção", "Singapura 0 × 7 Brasil — Vini Jr. marca três vezes"),
    ("Sáb 21.11", "Brasileirão", "Palmeiras 1 × 1 Flamengo — o jogo do título"),
    ("Sáb 21.11", "Sul-Americana", "Atlético-MG 0 × 2 Boca — a final, em Barranquilla"),
    ("23–25.11", "Brasileirão", "Últimos jogos da rodada 36: Internacional 2 × 5 Vitória, Botafogo 1 × 1 São Paulo, Santos 0 × 2 Grêmio, Atlético-MG 1 × 1 Corinthians"),
    ("Sáb 28.11", "Libertadores", "Palmeiras 1 × 0 Estudiantes — gol de Ramón Sosa; tetracampeonato do Palmeiras"),
    ("Dom 29.11", "Brasileirão", "Coritiba 2 × 2 Flamengo (rodada 37) — empate no Couto Pereira"),
    ("Qua 02.12", "Brasileirão", "Rodada 38: dez jogos às 21h30 — a festa do título no Maracanã"),
    ("Dom 06.12", "Copa do Brasil", "Grêmio × Palmeiras, às 17h — a final, em Brasília"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Nota: esta edição fechou em 23 de novembro; os resultados de 23 a 29 de novembro foram inseridos na revisão final."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1640
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　4ページの練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "解答は8ページ　レベルは混ざっています。番号で答えを探そう", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("4ページの記事を読んで正しい答えを選ぼう。")
e.ex("B1", "1つ選ぼう", "B", "ボカはアトレチコ・ミネイロに2対0で勝ちました",
     "O Boca venceu o Atlético-MG por... A. 1 a 0 · B. 2 a 0 · C. 3 a 2", size=20, gap=8)
e.ex("B1", "1つ選ぼう", "B", "ボカの先制ゴールはアスカシバルが決めました",
     "O primeiro gol do Boca foi de... A. Merentiel · B. Ascacíbar · C. Vini Jr.", size=20, gap=8)
e.ex("B1", "1つ選ぼう", "B", "アトレチコ・ミネイロは2年連続で準優勝でした",
     "O Atlético-MG é vice da Sul-Americana... A. pela primeira vez · B. pelo segundo ano seguido · C. pela terceira vez", size=20, gap=8)
e.ex("B1", "1つ選ぼう", "B", "フラメンゴは80ポイントで優勝しました",
     "O Flamengo é o campeão brasileiro com... A. 74 pontos · B. 80 pontos · C. 70 pontos", size=20, gap=8)
e.ex("B1", "1つ選ぼう", "A", "リベルタドーレス決勝：パルメイラス × エストゥディアンテス・ラプラタ",
     "A final da Libertadores é entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Palmeiras", size=20, gap=8)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "語彙の組み合わせ",
            ["a derrota", "o vice", "o placar", "fechar o jogo"],
            ["o segundo lugar de um campeonato",
             "o resultado de quem perde um jogo",
             "o quadro com o resultado do jogo",
             "decidir o jogo com um gol no fim"],
            ["b", "a", "c", "d"],
            ["derrota=負けた結果 b", "vice=大会準優勝 a", "placar=得点を表示するボード c", "fechar o jogo=ゴールで勝利を決める d"],
            instr="ペアを作ろう")
e.head("C　COMPARATIVOS", 25)
e.bridge("かっこ内の正しい比較の形で埋めよう。")
e.ex("B1", "文を完成させよう", "mais", "2 > 1：mais",
     "Dois gols são ___ do que um gol. (mais / menos)", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "mais", "18 > 10：mais",
     "Dezoito anos são ___ do que dez anos. (mais / menos)", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "mais", "7 > 3：mais",
     "Sete gols são ___ do que três gols. (mais / menos)", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "menos", "30 < 80：menos",
     "Trinta pontos são ___ do que oitenta pontos. (mais / menos)", instr="補おう", size=20, gap=8)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("文を過去形（pretérito perfeito）で完成させよう。")
e.ex("B1", "文を完成させよう", "venceu", "vencer、過去形、eleの形：venceu",
     "O Boca ___ (vencer) o Atlético-MG por 2 a 0.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "abriu", "abrir、過去形、eleの形：abriu",
     "Ascacíbar ___ (abrir) o placar aos 16 minutos.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "fechou", "fechar 過去形 ele 形：fechou",
     "Merentiel ___ (fechar) o jogo no segundo tempo.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "empataram", "empatar、過去形、elesの形：empataram",
     "Palmeiras e Flamengo ___ (empatar) por 1 a 1.", instr="補おう", size=20, gap=8)
e.ex("B1", "文を完成させよう", "conquistou", "conquistar 過去形 ele 形：conquistou",
     "O Flamengo ___ (conquistar) o décimo título.", instr="補おう", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
