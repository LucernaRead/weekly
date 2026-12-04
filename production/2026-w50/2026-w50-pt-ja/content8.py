# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　練習と解答", "A Lucerna", "8ページ　今週の大きなテスト＋すべての答え")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "文の完成", "A", "12月7日（月）はフヴェストの2日目。",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "13か月目の給与は2回に分けて払われる：11月と12月。",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "文の完成", "B", "フラメンゴは81ポイントで優勝。",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 74 · B. 81)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "パルメイラスは4度目の優勝：リベルタドーレス4回。",
     "O Palmeiras é o tetracampeão da Libertadores: ___ títulos. (A. 4 · B. 5)", size=14.5, gap=0)
f.ex("B1", "文の完成", "B", "サンパウロでいちばん高い木は57メートル。",
     "A árvore do Ibirapuera tem ___ metros. (A. 55 · B. 57)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "3本目のろうそく、ピンク色は12月13日（日）に灯る。",
     "A terceira vela do Advento acende-se no dia ___ de dezembro. (A. 13 · B. 20)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "フヴェストの第2段階は12月6日（日）に始まる。",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "文の完成", "B", "杯の決勝は12月6日（日）。",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "選択", "A", "13か月目の給与の第2回分は18日（金）までに届く。",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "選択", "B", "第1回分は給与の半分、控除なし。",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "選択", "B", "法案では1,741レアル。公式の金額は政令で出る。",
     "O salário mínimo previsto para 2027 é de... A. R$ 1.621 · B. R$ 1.741 · C. R$ 1.861", size=14.5, gap=0)
f.ex("B1", "選択", "A", "決勝はパルメイラス×エストゥディアンテス、モンテビデオで。",
     "A final da Libertadores foi entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Palmeiras", size=14.5, gap=0)
f.ex("B1", "選択", "B", "SpotifyはまだWrapped 2026の日付を発表していない。",
     "O Spotify Wrapped 2026... A. já tem data oficial · B. ainda não tem data oficial · C. saiu em novembro", size=14.5, gap=0)
f.ex("A2", "選択", "A", "アドヴェントリースには4本のろうそく：紫3本とピンク1本。",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "選択", "B", "1.741は法案による2027年の予想最低賃金。",
     "O número 1.741, na página 6, mede... A. o mínimo de 2026 · B. o mínimo previsto para 2027 · C. o 13º salário", size=14.5, gap=0)
f.ex("B1", "選択", "C", "ホントホルストは『幼子礼拝』（1619–1620年）の画家。",
     "Gerard van Honthorst, na pintura da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Beatriz mora em Belo Horizonte. No sábado, 5, ela vê a árvore do Ibirapuera acender na televisão. No domingo, 6, ela assiste à final da Copa com a família. Na segunda, 7, ela confere o resultado da Unesp na internet. Na terça, 8, é feriado na cidade dela: ela descansa e estuda para a segunda fase da Unesp. No domingo, 13, ela faz a segunda fase da Unesp — e acende a terceira vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "選択", "B", "ベアトリスはベロオリゾンテに住んでいる。",
     "Onde mora Beatriz? A. em São Paulo · B. em Belo Horizonte · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "選択", "B", "12月7日（月）、彼女はウネスピの結果を確認する。",
     "Na segunda, 7, Beatriz... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "選択", "A", "8日はベロオリゾンテの祝日、13の州都のひとつ。",
     "Na terça, 8, é feriado... A. em Belo Horizonte · B. em São Paulo · C. em todo o Brasil", size=14.5, gap=0)
f.ex("A2", "選択", "A", "12月13日（日）、彼女はウネスピの第2段階を受ける。",
     "No domingo, 13, Beatriz... A. faz a segunda fase da Unesp · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "文を作る", "O 13º cai na sexta.", "主語＋動詞＋時間",
     "o 13º / cai / na sexta → ___", instr="文を作る", size=14.5, gap=0)
f.ex("B1", "文を作る", "O Palmeiras venceu por 1 a 0.", "主語＋動詞＋結果",
     "o palmeiras / venceu / por 1 a 0 → ___", instr="文を作る", size=14.5, gap=0)
f.ex("B1", "文を作る", "A árvore tem 57 metros.", "主語＋動詞＋目安",
     "a árvore / tem / 57 metros → ___", instr="文を作る", size=14.5, gap=0)
f.ex("B1", "文を作る", "A final é no domingo, 6.", "主語＋動詞＋時間",
     "a final / é / no domingo, 6 → ___", instr="文を作る", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "書きかえ", "O Flamengo foi o campeão brasileiro de 2026.", "過去形では «é» が «foi» になる。",
     "O Flamengo é o campeão brasileiro de 2026. → No passado: ___", instr="書きかえ", size=14.5, gap=0)
f.ex("B1", "書きかえ", "A árvore vai acender no sábado.", "未来形では «vai + 不定詞» を使う。",
     "A árvore acendeu no sábado. → No futuro: ___", instr="書きかえ", size=14.5, gap=0)
f.ex("B1", "書きかえ", "Os jogadores do Palmeiras venceram o Estudiantes.", "複数形では «venceu» が «venceram» になる。",
     "O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras ___", instr="書きかえ", size=14.5, gap=0)
f.ex("B2", "書きかえ", "Em 2027, o mínimo será R$ 1.741.", "2027年、法案では1,741レアルとされている。",
     "O mínimo é R$ 1.621. → Em 2027: ___", instr="書きかえ", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "語彙",
            ["a taça", "o 13º salário", "a vela", "o rebaixamento"],
            ["o salário extra de dezembro",
             "o troféu do campeão",
             "a luz que se acende no Advento",
             "a queda para a Série B"],
            ["b", "a", "c", "d"],
            ["taça = 王者のトロフィー (b)", "13º = 12月の特別給与 (a)", "vela = アドヴェントにともされる光 (c)", "rebaixamento = セリエBへの降格 (d)"],
            instr="語と意味を結ぼう")
f.head("G　NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "文の完成", "A", "決勝の競技場はマネ・ガリンシャ。",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "決勝は12月6日。",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "グレミオは杯の6度目の優勝を目指す。",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "チケットは189レアルから798レアル。",
     "— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "«Obrigado»＝ありがとう。",
     "— Boa final! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querido amigo, o fim de ano chegou no Brasil. "
          "No domingo, 6, assisti à final da Copa com a família: Grêmio × Palmeiras, no Mané Garrincha. "
          "Foi uma festa. "
          "Na segunda, 7, conferi o resultado da Unesp na internet. "
          "No sábado, 5, vi a árvore do Ibirapuera acender na televisão: 57 metros de luz. "
          "No domingo, 13, acendo a terceira vela do Advento com a família. "
          "O Natal está chegando — e eu te desejo um Feliz Natal, com luz, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"自由記述問題（答えは一つではない）。モデル文は{NWORDS}語、下を見てください。")
f.ex("B1", "作文", "（自由記述問題——モデル文は下）", f"モデル文はこのページのH欄を見てください（{NWORDS}語）",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (a final, a árvore do Ibirapuera, o vestibular).", instr="作文", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Rua 25 de Março (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "rua25.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "サンパウロの3月25日通り、アントニオ・フェリーニョの絵画（1894年）。",
        "Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　解答——ページ順。自分の番号を探そう", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "答えごとに短い解説つき　✓はモデル文のしるし", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— {pg} ページ —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "作文":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-avaliacao.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
