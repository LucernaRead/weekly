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
f.ex("B1", "文の完成", "A", "ポルトガルでは授業は1月4日月曜に戻ります。",
     "As aulas voltam na segunda, ___ de janeiro. (A. 4 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "大統領の就任は1月5日火曜です。",
     "A posse do presidente é na terça, ___ de janeiro. (A. 5 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "三王の日は1月6日水曜です。",
     "O Dia de Reis é na quarta, ___ . (A. 6 · B. 25)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "第2学期は3月19日までです。",
     "O segundo período vai até ___ de março. (A. 19 · B. 4)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "移籍期間の国内の期限は2月1日に閉まります。",
     "O prazo nacional da janela fecha em ___ de fevereiro. (A. 1º · B. 19)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "Casas de Vidro は五つで、地域ごとに一つです。",
     "As Casas de Vidro são ___ . (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "Copinha には20歳以下の128チームがあります。",
     "A Copinha tem ___ times sub-20. (A. 128 · B. 32)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "リーグカップの決勝は9日土曜の20時15分です。",
     "A final da Taça é às ___ de sábado, 9. (A. 20h15 · B. 11h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "選択", "A", "BBB 27 は1月11日月曜に始まります。",
     "O BBB 27 estreia... A. na segunda, 11 · B. na sexta, 8 · C. no dia 18", size=14.5, gap=0)
f.ex("B1", "選択", "B", "豆を見つけた人が翌年の bolo-rei を持ってきます。",
     "Quem encontra a fava... A. ganha um prêmio · B. traz o bolo no ano seguinte · C. canta", size=14.5, gap=0)
f.ex("B1", "選択", "B", "ポルトガルではセールに公式な日付がありません。",
     "Os saldos, em Portugal... A. começam no dia 4 · B. não têm data oficial · C. são proibidos", size=14.5, gap=0)
f.ex("B1", "選択", "A", "FC Porto と Benfica は5日火曜に Leiria で試合をします。",
     "FC Porto × Benfica é... A. na terça, 5 · B. no sábado, 9 · C. na segunda, 4", size=14.5, gap=0)
f.ex("B1", "選択", "A", "Famalicão はペナルティで Braga を破りました。",
     "Quem eliminou o Braga nos penáltis? A. o Famalicão · B. o Sporting · C. o Benfica", size=14.5, gap=0)
f.ex("A2", "選択", "A", "新しい最低賃金は R$ 1,743 です。",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "選択", "A", "51.79%は再選された大統領の有効票の割合です。",
     "O número 51,79%, na página 6, mede... A. os votos válidos · B. o salário · C. os saldos", size=14.5, gap=0)
f.ex("B1", "選択", "C", "Dirk Stoop は1662年の Terreiro do Paço の画家です。",
     "Dirk Stoop, na imagem da página 1, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 4, ela voltou ao trabalho depois das festas e viu a Copinha na televisão. Na terça, 5, ela acompanhou a posse do presidente de manhã e, à noite, o Porto × Benfica de Leiria. Na quarta, 6, ela desmontou a árvore de Natal e comeu bolo de reis com a família. Na sexta, 8, ela votou nas Casas de Vidro do BBB. No sábado, 9, ela vai ver a final da Taça da Liga.", 15.5, lh=1.3, split=False)
f.ex("A2", "選択", "B", "Marina は Recife に住んでいます。",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "選択", "B", "5日火曜、彼女は就任と Porto × Benfica を見ました。",
     "Na terça, 5, Marina... A. viajou de avião · B. viu a posse e o jogo · C. foi à escola", size=14.5, gap=0)
f.ex("A2", "選択", "A", "6日水曜、彼女はクリスマスツリーを片づけました。",
     "Na quarta, 6, Marina... A. desmontou a árvore · B. foi ao cinema · C. correu uma maratona", size=14.5, gap=0)
f.ex("A2", "選択", "A", "8日金曜、彼女は BBB の Casas de Vidro に投票しました。",
     "Na sexta, 8, Marina... A. votou nas Casas de Vidro · B. foi a Leiria · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "文を作る", "As aulas voltam na segunda.", "主語 + 動詞 + 時",
     "as aulas / voltam / na segunda → ___", instr="文を作りなさい", size=14.5, gap=0)
f.ex("B1", "文を作る", "A posse é na terça, 5.", "主語 + 動詞 + 時",
     "a posse / é / na terça, 5 → ___", instr="文を作りなさい", size=14.5, gap=0)
f.ex("B1", "文を作る", "O bolo-rei tem uma fava.", "主語 + 動詞 + 目的語",
     "o bolo-rei / tem / uma fava → ___", instr="文を作りなさい", size=14.5, gap=0)
f.ex("B1", "文を作る", "O mercado abre na segunda.", "主語 + 動詞 + 時",
     "o mercado / abre / na segunda → ___", instr="文を作りなさい", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "書きかえ", "As aulas voltaram na segunda.", "過去では「voltam」は「voltaram」になります。",
     "As aulas voltam na segunda. → No passado: ___", instr="書きかえなさい", size=14.5, gap=0)
f.ex("B1", "書きかえ", "«Jumanji» vai estrear na quinta.", "近い未来には「vai + 不定詞」を使います。",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="書きかえなさい", size=14.5, gap=0)
f.ex("B1", "書きかえ", "O Famalicão eliminou o Braga.", "過去では「elimina」は「eliminou」になります。",
     "O Famalicão elimina o Braga. → No passado: ___", instr="書きかえなさい", size=14.5, gap=0)
f.ex("B2", "書きかえ", "As aulas voltarão em fevereiro.", "未来では「voltam」は「voltarão」になります。",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="書きかえなさい", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "語彙の組み合わせ",
            ["o recomeço", "a posse", "a fava", "o rumor"],
            ["o início oficial de um cargo",
             "começar outra vez, depois da pausa",
             "a notícia ainda sem confirmação",
             "o feijão seco escondido no bolo-rei"],
            ["b", "a", "d", "c"],
            ["recomeço = 休みのあと、もう一度始めること（b）", "posse = 役職の公式な始まり（a）", "fava = bolo-rei の中に隠れた乾燥豆（d）", "rumor = まだ確認されていないニュース（c）"],
            instr="単語と意味を合わせなさい")
f.head("G　NO RECOMEÇO", 22, OLIVE, 5)
f.ex("B1", "文の完成", "A", "「Bom recomeço」は今週のあいさつです。",
     "— Bom ___! (A. recomeço · B. feriado)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "授業は4日月曜に戻ります。",
     "— As aulas voltam na ___? (A. segunda, 4 · B. sexta, 1º)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "就任は1月5日です。",
     "— A posse é no dia ___? (A. 5 de janeiro · B. 1º de janeiro)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "準決勝のチケットは16〜26ユーロ、決勝は21ユーロからです。",
     "— Os bilhetes das meias-finais custam de ___ euros? (A. 16 a 26 · B. 100 a 200)", size=14.5, gap=0)
f.ex("B1", "文の完成", "A", "「Obrigado」= 感謝。",
     "— Bom recomeço! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querida amiga, o meu recomeço é na segunda. "
          "Voltei às aulas com a mochila cheia e vi os saldos na rua da escola. "
          "Na terça, acompanhei a posse na televisão e, à noite, o Porto contra o Benfica. "
          "Na quarta, comi bolo-rei com a família e desmontei a árvore de Natal. "
          "Na sexta, votei nas Casas de Vidro e, no sábado, vou ver a final da Taça. "
          "Te desejo um bom recomeço, com saúde, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])
f.bridge(f"作文問題です。正解は一つではありません。モデル文は下記（{NWORDS}語）。")
f.ex("B1", "作文", "モデル文は上記", f"モデル文は上記（{NWORDS}語）",
     "«O meu recomeço de janeiro» ou «A minha volta às aulas». Escreva 80–100 palavras: um cartão para um amigo, contando a sua semana (a escola ou o trabalho, a festa, os planos).", instr="作文", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "1927年から1933年のリオの Copacabana：1月、海岸はブラジルの夏休みを迎えます。",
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
