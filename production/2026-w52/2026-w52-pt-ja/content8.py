# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS", "A Lucerna", "A grande prova da semana + todas as respostas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "文の完成", "A", "夏は12月21日月曜に始まります。",
     "O verão começa na segunda, ___ de dezembro. (A. 21 · B. 25)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "クリスマスは12月25日金曜です。",
     "O Natal cai na sexta, ___ de dezembro. (A. 25 · B. 24)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "ceia はイブの24日木曜です。",
     "A ceia de Natal é na quinta, ___ . (A. 24 · B. 26)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "長い週末は金曜、土曜、日曜の3日間です。",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "Mega da Virada の賞金は R$ 1 bilhão を超える見込みです。",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "グラマドの Natal Luz は88日間続きます。",
     "O Natal Luz de Gramado dura ___ dias. (A. 88 · B. 8)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "São Silvestre は15キロです。",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "Mega の抽選は1月1日金曜11時です。",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "選択", "A", "Encontro de Natal は26日土曜、コパカバーナです。",
     "O Encontro de Natal, em Copacabana, é... A. no sábado, 26 · B. no dia 31 · C. no dia 25", size=14.5, gap=0)
f.ex("B1", "選択", "B", "ポルトガルではサンタは Pai Natal です。",
     "Em Portugal, o bom velhinho é o... A. Papai Noel · B. Pai Natal · C. Papai do Céu", size=14.5, gap=0)
f.ex("B1", "選択", "B", "6つ全部当てた人がいなければ、賞金は quina へ下がります。",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "選択", "A", "Benfica × Sporting のダービーは12月29日火曜です。",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "選択", "A", "Anitta は Prêmio Multishow 2026 で賞を5つ取りました。",
     "Anitta ganhou, no Multishow, ... A. cinco troféus · B. um troféu · C. dez troféus", size=14.5, gap=0)
f.ex("A2", "選択", "A", "フルーツ味パネトーネが44,6%で売り上げ首位です。",
     "O panetone que mais vende é... A. o de frutas · B. o recheado · C. o de chocolate", size=14.5, gap=0)
f.ex("B2", "選択", "A", "79%は «muito forte» の El Niño の確率です。",
     "O número 79%, na página 6, mede... A. a chance de El Niño «muito forte» · B. as vendas de Natal · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "選択", "C", "Thomas Nast は «Merry Old Santa Claus»（1881年）の画家です。",
     "Thomas Nast, no desenho da página 7, é... A. um jogador · B. um compositor · C. um desenhista", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 21, ela foi à praia no primeiro dia de verão. Na quinta, 24, ela fez a ceia com a família: peru, farofa e panetone de frutas. Na sexta, 25, ela descansou em casa. No sábado, 26, ela viu o Encontro de Natal na televisão — o show era em Copacabana, no Rio. Na quinta, 31, ela vai apostar na Mega da Virada com os amigos, num bolão.", 15.5, lh=1.3, split=False)
f.ex("A2", "選択", "B", "Marina は Recife に住んでいます。",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "選択", "B", "21日月曜、夏の初日に彼女はビーチへ行きました。",
     "Na segunda, 21, Marina... A. trabalhou · B. foi à praia · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "選択", "A", "24日木曜、彼女は家族と ceia をしました。",
     "Na quinta, 24, Marina... A. fez a ceia com a família · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "選択", "A", "26日土曜、彼女はコパカバーナのショーをテレビで見ました。",
     "No sábado, 26, Marina... A. viu o show na televisão · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "文を作る", "O verão começa na segunda.", "主語＋動詞＋時",
     "o verão / começa / na segunda → ___", instr="文を作りなさい", size=14.5, gap=0)
f.ex("B1", "文を作る", "O Natal é na sexta, 25.", "主語＋動詞＋時",
     "o natal / é / na sexta, 25 → ___", instr="文を作りなさい", size=14.5, gap=0)
f.ex("B1", "文を作る", "A Mega tem mais de R$ 1 bilhão.", "主語＋動詞＋数量",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="文を作りなさい", size=14.5, gap=0)
f.ex("B1", "文を作る", "Anitta ganhou cinco troféus.", "主語＋動詞＋目的語",
     "anitta / ganhou / cinco troféus → ___", instr="文を作りなさい", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "書きかえ", "O verão começou na segunda.", "過去形では «começa» は «começou» になります。",
     "O verão começa na segunda. → No passado: ___", instr="書きかえなさい", size=14.5, gap=0)
f.ex("B1", "書きかえ", "«Duna» vai estrear na quinta.", "近い未来では «vai + 不定詞» を使います。",
     "«Duna» estreia na quinta. → No futuro: ___", instr="書きかえなさい", size=14.5, gap=0)
f.ex("B1", "書きかえ", "Anitta ganhou cinco troféus.", "過去形では «ganha» は «ganhou» になります。",
     "Anitta ganha cinco troféus. → No passado: ___", instr="書きかえなさい", size=14.5, gap=0)
f.ex("B2", "書きかえ", "As aulas voltarão em fevereiro.", "未来形では «voltam» は «voltarão» になります。",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="書きかえなさい", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "語彙",
            ["o chinelo", "a ceia", "a véspera", "o bolão"],
            ["a refeição da véspera de Natal",
             "o calçado leve da praia",
             "a aposta em grupo",
             "o dia antes da festa"],
            ["b", "a", "d", "c"],
            ["chinelo ＝ ビーチ用の軽い履き物 (b)", "ceia ＝ クリスマスイブの食事 (a)", "véspera ＝ 祝日の前日 (d)", "bolão ＝ グループで買う宝くじ (c)"],
            instr="単語と意味を合わせなさい")
f.head("G　NO FERIADO", 22, OLIVE, 5)
f.ex("B1", "文の完成", "A", "«Feliz Natal» はブラジルの挨拶です。",
     "— ___ Natal! (A. Feliz · B. Bom dia)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "クリスマスは25日金曜です。",
     "— O Natal é na ___? (A. sexta, 25 · B. quinta, 24)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "Mega の抽選は1月1日です。",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "最小の賭け金は R$ 6,00 です。",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "«Obrigado» ＝ ありがとう。",
     "— Feliz Natal! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querida amiga, o meu Natal é de verão. "
          "Na segunda, 21, o verão começou e eu fui à praia de chinelo. "
          "Na quinta, 24, fizemos a ceia em família: peru, farofa e panetone de frutas. "
          "Na sexta, 25, descansamos em casa, sem pressa. "
          "No sábado, 26, vi o show de Copacabana na televisão e cantei junto. "
          "Agora espero a virada do ano com os amigos — e um bolão da Mega, só pela festa. "
          "Te desejo um Feliz Natal, com sol, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])
f.bridge(f"自由作文（答えは一つではありません）。モデル文は{NWORDS}語、下にあります。")
f.ex("B1", "作文", "Texto modelo abaixo", f"モデル文は下（{NWORDS}語）",
     "«O meu Natal de verão» ou «O meu Natal de inverno». Escreva 80–100 palavras: um cartão de Natal para um amigo, contando a sua semana (o verão ou o inverno, a ceia, os planos).", instr="作文", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "1927年から1933年のリオのコパカバーナ。木曜31日、同じ海岸で Réveillon が開かれます。",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　解答——ページ順。自分の番号を探そう", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "各問題に短い解説がつきます。✓ は自由作文の問題の印です。", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— {pg} ページ —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "作文":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.14, gap=0, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-avaliacao.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
