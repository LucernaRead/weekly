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
f.ex("B1", "文の完成", "A", "Réveillonは12月31日木曜です。",
     "O Réveillon é na quinta, ___ de dezembro. (A. 31 · B. 25)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "祝日は1月1日金曜です。",
     "O feriado cai na sexta, ___ de janeiro. (A. 1º · B. 4)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "São Silvestreは31日木曜の朝です。",
     "A São Silvestre é na quinta, ___ . (A. 31 · B. 29)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "長い週末は金・土・日の3日間です。",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "Mega da Viradaの賞金はR$ 1 bilhão超と推定されています。",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "Festival Virada Salvadorは5夜続きます。",
     "O Festival Virada Salvador dura ___ noites. (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "São Silvestreは15キロメートルです。",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "Megaの抽選は1月1日金曜11時です。",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "選択", "A", "Copinhaは1月2日土曜に始まります。",
     "A Copinha começa... A. no sábado, 2 · B. no dia 31 · C. no dia 11", size=14.5, gap=0)
f.ex("B1", "選択", "B", "ポルトガルでは祭りはpassagem de anoです。",
     "Em Portugal, a festa da meia-noite é a... A. virada · B. passagem de ano · C. ceia", size=14.5, gap=0)
f.ex("B1", "選択", "B", "誰も6個当てなければ、賞金は5個的中へ下がります。",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "選択", "A", "Benfica × Sportingのダービーは12月29日火曜です。",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "選択", "A", "サルヴァドールでカウントダウンをするのはIvete Sangaloです。",
     "Quem faz a contagem regressiva em Salvador? A. Ivete Sangalo · B. Daniela Mercury · C. Ludmilla", size=14.5, gap=0)
f.ex("A2", "選択", "A", "新しい最低賃金はR$ 1.743です。",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "選択", "A", "49%は「強い」エルニーニョの確率です。",
     "O número 49%, na página 6, mede... A. a chance de El Niño «forte» · B. o salário novo · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "選択", "C", "Dirk Stoopは1662年のテレイロ・ド・パソの画家です。",
     "Dirk Stoop, na imagem da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na terça, 29, ela viu o dérbi de Lisboa na televisão. Na quinta, 31, de manhã, ela correu 5 quilômetros no bairro — a São Silvestre era em São Paulo, longe demais. À noite, de branco, ela foi à praia com os amigos, pulou sete ondas e fez um desejo. Na sexta, 1º, ela descansou e viu o sorteio da Mega às 11h, com um bolão da família. Na segunda, 4, ela volta ao trabalho.", 15.5, lh=1.3, split=False)
f.ex("A2", "選択", "B", "Marinaはレシフェに住んでいます。",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "選択", "B", "29日火曜、彼女はテレビでリスボンのダービーを見ました。",
     "Na terça, 29, Marina... A. trabalhou · B. viu o dérbi na televisão · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "選択", "A", "31日木曜の夜、彼女は白い服で海岸へ行きました。",
     "Na quinta, 31, à noite, Marina... A. foi à praia de branco · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "選択", "A", "1日金曜、彼女は11時にMegaの抽選を見ました。",
     "Na sexta, 1º, Marina... A. viu o sorteio da Mega · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "文を作る", "A Copinha começa no sábado.", "主語＋動詞＋時",
     "a copinha / começa / no sábado → ___", instr="文を作りなさい", size=14.5, gap=0)
f.ex("B1", "文を作る", "O feriado é na sexta, 1º.", "主語＋動詞＋時",
     "o feriado / é / na sexta, 1º → ___", instr="文を作りなさい", size=14.5, gap=0)
f.ex("B1", "文を作る", "A Mega tem mais de R$ 1 bilhão.", "主語＋動詞＋量",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="文を作りなさい", size=14.5, gap=0)
f.ex("B1", "文を作る", "Ivete faz a contagem regressiva.", "主語＋動詞＋目的語",
     "ivete / faz / a contagem regressiva → ___", instr="文を作りなさい", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "書きかえ", "A Copinha começou no sábado.", "過去では「começa」は「começou」になります。",
     "A Copinha começa no sábado. → No passado: ___", instr="書きかえなさい", size=14.5, gap=0)
f.ex("B1", "書きかえ", "«Jumanji» vai estrear na quinta.", "近い未来では「vai＋不定詞」を使います。",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="書きかえなさい", size=14.5, gap=0)
f.ex("B1", "書きかえ", "Ivete fez a contagem regressiva.", "過去では「faz」は「fez」になります。",
     "Ivete faz a contagem regressiva. → No passado: ___", instr="書きかえなさい", size=14.5, gap=0)
f.ex("B2", "書きかえ", "As aulas voltarão em fevereiro.", "未来では「voltam」は「voltarão」になります。",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="書きかえなさい", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "語彙",
            ["a virada", "o feriado", "o desejo", "o bolão"],
            ["o dia de folga por lei",
             "a passagem do ano, à meia-noite",
             "a aposta em grupo",
             "o que a gente pede para o ano novo"],
            ["b", "a", "d", "c"],
            ["virada = 真夜中の年越し（b）", "feriado = 法律で決まった休日（a）", "desejo = 新年に願うこと（d）", "bolão = 共同購入の賭け（c）"],
            instr="単語と意味を合わせなさい")
f.head("G　NA VIRADA", 22, OLIVE, 5)
f.ex("B1", "文の完成", "A", "「Feliz Ano Novo」は年越しの挨拶です。",
     "— Feliz ___ Novo! (A. Ano · B. Dia)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "祝日は1日金曜です。",
     "— O feriado é na ___? (A. sexta, 1º · B. quinta, 31)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "Megaの抽選は1月1日です。",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "単式はR$ 6,00です。",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "「Obrigado」は感謝の言葉です。",
     "— Feliz Ano Novo! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querida amiga, a minha virada é na praia. "
          "Na quinta, 31, de manhã, vi a São Silvestre na televisão e corri no meu bairro. "
          "À noite, de branco, fui à praia com os amigos e pulei sete ondas. "
          "Fiz um desejo para 2027 e vi os fogos silenciosos no céu. "
          "Na sexta, 1º, descansei em casa e vi o sorteio da Mega com a família. "
          "No sábado, a Copinha começa e eu vou torcer pelos jovens. "
          "Te desejo um Feliz Ano Novo, com saúde, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])
f.bridge(f"作文問題です。正解は一つではありません。モデル文は下記（{NWORDS}語）。")
f.ex("B1", "作文", "Texto modelo acima", f"モデル文は上記（{NWORDS}語）",
     "«A minha virada de ano» ou «O meu Ano Novo em Lisboa». Escreva 80–100 palavras: um cartão de Ano Novo para um amigo, contando a sua semana (a praia ou o rio, a festa, os planos).", instr="作文", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "1927年から1933年のリオのコパカバーナ。31日木曜、同じ海岸でRéveillonが開かれます。",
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
