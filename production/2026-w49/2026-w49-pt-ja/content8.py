# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　練習と解答", "A Lucerna", "8ページ　今週の大テスト + すべての解答")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE A CRÔNICA", 22, OLIVE, 5)
f.ex("B1", "空所補充", "A", "11月30日月曜日はサイバーマンデーです",
     "Segunda, 30 de novembro, é ___ no Brasil. (A. Cyber Monday · B. o Natal)", size=14.5, gap=0)
f.ex("B1", "空所補充", "A", "13か月目の給与は2回に分けて支払われます",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "空所補充", "B", "フラメンゴは80ポイントで優勝しました",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 74 · B. 80)", size=14.5, gap=0)
f.ex("B1", "空所補充", "A", "ボカはアトレチコ・ミネイロに2対0で勝ちました",
     "O Boca venceu o Atlético-MG por ___ . (A. 2 a 0 · B. 1 a 1)", size=14.5, gap=0)
f.ex("B1", "空所補充", "B", "ブラジルはシンガポールに7対0で勝ちました",
     "O Brasil venceu Singapura por ___ a 0. (A. 3 · B. 7)", size=14.5, gap=0)
f.ex("B1", "空所補充", "A", "サンバの日は12月2日です",
     "O Dia Nacional do Samba é no dia ___ de dezembro. (A. 2 · B. 25)", size=14.5, gap=0)
f.ex("B1", "空所補充", "A", "Fuvestの第2段階は12月6日日曜日です",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 5)", size=14.5, gap=0)
f.ex("B1", "空所補充", "B", "コパ・ド・ブラジルの決勝は12月6日です",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "1つ選ぼう", "A", "サイバーマンデーはブラックフライデー後の月曜日です",
     "A Cyber Monday é... A. na segunda depois da Black Friday · B. no Natal · C. na Páscoa", size=14.5, gap=0)
f.ex("B1", "1つ選ぼう", "B", "13か月目の給与の初回は半月分の給与です",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "1つ選ぼう", "A", "GTA VIはGTA Vから13年後の発売です",
     "O GTA VI chegou... A. 13 anos depois do GTA V · B. um ano depois do GTA V · C. no mesmo ano do GTA V", size=14.5, gap=0)
f.ex("B1", "1つ選ぼう", "A", "リベルタドーレス決勝：パルメイラス × エストゥディアンテス・ラプラタ",
     "A final da Libertadores é entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Vasco", size=14.5, gap=0)
f.ex("B1", "1つ選ぼう", "A", "IBGEの研究は11月18日に発表されました",
     "O estudo do IBGE foi publicado... A. na quarta, 18 · B. no domingo, 6 · C. na sexta, 27", size=14.5, gap=0)
f.ex("A2", "1つ選ぼう", "A", "アドベントリースにはろうそくが4本あります",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "1つ選ぼう", "B", "55.1は黒人が労働者全体に占める割合です",
     "O número 55,1, na página 6, mede... A. os gerentes pretos e pardos · B. os trabalhadores pretos e pardos · C. os feriados", size=14.5, gap=0)
f.ex("B1", "1つ選ぼう", "B", "3ページの写真は作曲家アリ・バホーゾです",
     "Ary Barroso, na foto da página 3, é... A. um jogador · B. um compositor · C. um técnico", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Rafael mora no Rio de Janeiro. Na segunda, 30, ele acorda cedo: é Cyber Monday — e o 13º cai na conta. De manhã, ele compara os preços na internet e anota três ofertas. No sábado, 5, ele vê a árvore do Ibirapuera acender na televisão. No domingo, 6, ele assiste à final da Copa com a família. Na segunda, ele volta ao trabalho e conta: a semana teve ofertas, 13º e final.", 15.5, lh=1.3, split=False)
f.ex("A2", "1つ選ぼう", "B", "ハファエルはリオデジャネイロに住んでいます",
     "Onde mora Rafael? A. em São Paulo · B. no Rio de Janeiro · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "1つ選ぼう", "B", "月曜日に彼はネットで値段を比べます",
     "Na segunda, 30, Rafael... A. trabalha · B. compara os preços na internet · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "1つ選ぼう", "A", "土曜日に彼はイビラプエラのクリスマスツリー点灯を見ます",
     "No sábado, 5, Rafael vê... A. a árvore do Ibirapuera acender · B. o gabarito · C. uma aula", size=14.5, gap=0)
f.ex("A2", "1つ選ぼう", "B", "日曜日に彼は家族とコパ・ド・ブラジル決勝を見ます",
     "No domingo, 6, Rafael... A. confere a nota final · B. assiste à final da Copa · C. faz o Enem", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "文を作ろう", "O 13º cai na segunda.", "主語 + 動詞 + 時間",
     "o 13º / cai / na segunda → ___", instr="文を作ろう", size=14.5, gap=0)
f.ex("B1", "文を作ろう", "O Boca venceu por 2 a 0.", "主語 + 動詞 + 方法",
     "o boca / venceu / por 2 a 0 → ___", instr="文を作ろう", size=14.5, gap=0)
f.ex("B1", "文を作ろう", "O samba é a cara do Brasil.", "主語 + 動詞 + 補語",
     "o samba / é / a cara do Brasil → ___", instr="文を作ろう", size=14.5, gap=0)
f.ex("B1", "文を作ろう", "A final é no domingo, 6.", "主語 + 動詞 + 時間",
     "a final / é / no domingo, 6 → ___", instr="文を作ろう", size=14.5, gap=0)
f.head("E　TRADUZA", 22, OLIVE, 5)
f.ex("A2", "訳", "11月30日月曜日はサイバーマンデーです。", "1ページの見出しを見よう",
     "Segunda, 30 de novembro, é Cyber Monday. → ___", instr="訳", size=14.5, gap=0)
f.ex("B1", "訳", "フラメンゴは2026年のブラジル優勝者です。", "é o campeão = 優勝者である",
     "O Flamengo é o campeão brasileiro de 2026. → ___", instr="訳", size=14.5, gap=0)
f.ex("B1", "訳", "O Boca venceu o Atlético-MG por 2 a 0.", "vencer = 勝つ",
     "“ボカはアトレチコ・ミネイロに2対0で勝ちました。” → ___", instr="訳", size=14.5, gap=0)
f.ex("B2", "訳", "O Advento tem quatro domingos.", "tem = ある",
     "「アドベントには日曜日が4回あります。」→ ___", instr="訳", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "語彙の組み合わせ",
            ["o título", "o 13º salário", "a vela", "o vice"],
            ["o salário extra de dezembro",
             "o prêmio de quem vence o campeonato",
             "a luz que se acende no Advento",
             "o segundo lugar de um campeonato"],
            ["b", "a", "c", "d"],
            ["título=優勝/タイトル b", "13º=12月の追加給与 a", "vela=アドベントでともす光 c", "vice=大会準優勝 d"],
            instr="ペアを作ろう")
f.head("G　DIÁLOGO NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "空所補充", "A", "マネ・ガリンシャ競技場",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "空所補充", "A", "決勝は12月6日です",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "空所補充", "A", "グレミオは6度目の優勝をねらいます",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "空所補充", "A", "チケットはR$ 189からR$ 798です",
     "— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)", size=14.5, gap=0)
f.ex("B1", "空所補充", "A", "obrigado = ありがとう",
     "— Boa final! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Na segunda, 30 de novembro, começo a semana com uma lista: o que eu quero comprar na Cyber Monday. "
          "O 13º cai na conta — metade do salário, sem desconto. "
          "De manhã, comparo os preços na internet e anoto três ofertas. "
          "Na sexta, acordo cedo e compro um livro com desconto. "
          "No sábado, 5, vejo a árvore do Ibirapuera acender na televisão. "
          "No domingo, 6, assisto à final da Copa com a família: Grêmio × Palmeiras, no Mané Garrincha. "
          "Na segunda, volto ao trabalho: a semana teve ofertas, 13º e final.")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"作文の課題（正解は1つではありません）。模範文（{NWORDS}語）は下です。")
f.ex("B1", "作文", "（自由課題 — 模範文は下です）", f"模範文はこのページのHの部分にあります（{NWORDS}語）",
     "«A sua semana de 30 de novembro a 6 de dezembro» Escreva 80–100 palavras: o que você faz na segunda, no sábado e no domingo, e o que a Cyber Monday e a final da Copa significam para você.", instr="作文", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Rua 25 de Março (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(250, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "rua25.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "A Rua 25 de Março, em São Paulo, em pintura de Antonio Ferrigno (1894).",
        "Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　解答 — ページごとに並んでいます。番号を探そう", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "答えごとに短い解説があります　✓ は模範文です", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
