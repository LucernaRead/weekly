# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　练习与答案", "A Lucerna", "第8版　A grande prova da semana + todas as respostas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE A CRÔNICA", 22, OLIVE, 5)
f.ex("B1", "完形单选", "A", "11 月 27 日周五是黑色星期五",
     "Sexta, 27 de novembro, é ___ no Brasil. (A. Black Friday · B. o Natal)", size=14.5, gap=0)
f.ex("B1", "完形单选", "B", "黑五 2010 年来到巴西",
     "A Black Friday chegou ao Brasil em ___ . (A. 2000 · B. 2010)", size=14.5, gap=0)
f.ex("B1", "完形单选", "B", "官方答案 11 月 18 日周三公布",
     "O gabarito oficial saiu na quarta, ___ . (A. 30 · B. 18)", size=14.5, gap=0)
f.ex("B1", "完形单选", "A", "个人成绩 2027 年 1 月公布",
     "A nota individual sai em 18 de ___ de 2027. (A. janeiro · B. novembro)", size=14.5, gap=0)
f.ex("B1", "完形单选", "B", "日本 3 比 2 赢了巴西",
     "No sábado, 14, o Japão venceu o Brasil por ___ . (A. 2 a 1 · B. 3 a 2)", size=14.5, gap=0)
f.ex("B1", "完形单选", "A", "维尼修斯进了两个球",
     "Vini Jr. marcou ___ vezes contra o Japão. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "完形单选", "A", "将临期 11 月 29 日周日开始",
     "O Advento começa no domingo, ___ de novembro. (A. 29 · B. 25)", size=14.5, gap=0)
f.ex("B1", "完形单选", "B", "巴西杯决赛在 12 月 6 日",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "单选", "A", "黑五在美国是感恩节后的周五",
     "A Black Friday nos Estados Unidos é... A. na sexta depois do Dia de Ação de Graças · B. no Natal · C. na Páscoa", size=14.5, gap=0)
f.ex("B1", "单选", "B", "官方答案由 Inep 公布",
     "O gabarito oficial é publicado... A. pelos cursinhos · B. pelo Inep · C. pelas escolas", size=14.5, gap=0)
f.ex("B1", "单选", "B", "坂本打入日本队的制胜球",
     "O Japão venceu o Brasil com um gol de... A. Vini Jr. · B. Sakamoto · C. Kubo", size=14.5, gap=0)
f.ex("B1", "单选", "A", "南美杯决赛：米内罗竞技 × 博卡青年",
     "A final da Sul-Americana é entre... A. Atlético-MG e Boca Juniors · B. Palmeiras e Flamengo · C. Grêmio e Vasco", size=14.5, gap=0)
f.ex("B1", "单选", "B", "将临期有四个主日",
     "O Advento tem... A. três domingos · B. quatro domingos · C. cinco domingos", size=14.5, gap=0)
f.ex("A2", "单选", "A", "将临期花环有四支蜡烛",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "单选", "B", "3 是到官方答案为止的工作日天数",
     "O número 3, na página 6, mede... A. os gols do Japão · B. os dias úteis até o gabarito · C. os feriados", size=14.5, gap=0)
f.ex("B1", "单选", "A", "25 号大街在圣保罗",
     "A Rua 25 de Março, na pintura de Ferrigno, fica... A. em São Paulo · B. no Rio · C. em Brasília", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Mariana mora em São Paulo. Na sexta, 27, ela acorda cedo: é Black Friday. De manhã, ela compara os preços na internet e anota três ofertas. No domingo, 29, ela acende a primeira vela do Advento com a família. Na segunda, ela volta ao trabalho e conta: a semana teve ofertas, gabarito e Natal.", 15.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "玛丽安娜住在圣保罗",
     "Onde mora Mariana? A. no Rio · B. em São Paulo · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "单选", "B", "周五她在网上比价",
     "Na sexta, 27, Mariana... A. trabalha · B. compara os preços na internet · C. faz o Enem", size=14.5, gap=0)
f.ex("A2", "单选", "A", "周日她点燃将临期第一支蜡烛",
     "No domingo, 29, Mariana acende... A. a primeira vela do Advento · B. o gabarito · C. uma aula", size=14.5, gap=0)
f.ex("A2", "单选", "B", "周一她回去工作",
     "Na segunda, Mariana... A. confere a nota final · B. volta ao trabalho · C. faz o Enem", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "O gabarito saiu na quarta.", "主语 + 动词 + 时间",
     "o gabarito / saiu / na quarta → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "Vini Jr. marcou duas vezes.", "主语 + 动词 + 方式",
     "vini jr. / marcou / duas vezes → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O Advento começa no domingo.", "主语 + 动词 + 时间",
     "o advento / começa / no domingo → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "A Black Friday é no dia 27.", "主语 + 动词 + 时间",
     "a black friday / é / no dia 27 → ___", instr="造句", size=14.5, gap=0)
f.head("E　TRADUZA", 22, OLIVE, 5)
f.ex("A2", "翻译", "11 月 27 日周五是黑色星期五。", "对照第 1 版头条",
     "Sexta, 27 de novembro, é Black Friday. → ___", instr="翻译", size=14.5, gap=0)
f.ex("B1", "翻译", "巴西 2 比 3 输给了日本。", "perder para = 输给",
     "O Brasil perdeu para o Japão por 3 a 2. → ___", instr="翻译", size=14.5, gap=0)
f.ex("B1", "翻译", "A nota individual sai em 18 de janeiro de 2027.", "individual = 个人的",
     "“个人成绩 2027 年 1 月 18 日公布。” → ___", instr="翻译", size=14.5, gap=0)
f.ex("B2", "翻译", "O Advento tem quatro domingos.", "tem = 有",
     "“将临期有四个主日。” → ___", instr="翻译", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "词汇配对",
            ["a oferta", "o gabarito", "a vela", "a derrota"],
            ["as respostas oficiais das questões objetivas",
             "um preço mais baixo por um tempo curto",
             "a luz que se acende no Advento",
             "o resultado de quem perde um jogo"],
            ["b", "a", "c", "d"],
            ["oferta=限时低价 b", "gabarito=客观题官方答案 a", "vela=将临期点燃的光 c", "derrota=输球的结果 d"],
            instr="把词和释义配对")
f.head("G　DIÁLOGO NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "完形单选", "A", "马内·加林查体育场",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "完形单选", "A", "决赛在 12 月 6 日",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "完形单选", "A", "格雷米奥冲击第六冠",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "完形单选", "A", "门票在网上出售",
     "— Os ingressos estão à venda ___ internet. (A. na · B. no)", size=14.5, gap=0)
f.ex("B1", "完形单选", "A", "obrigado = 谢谢",
     "— Boa final! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Na segunda, 23 de novembro, começo a semana com uma lista: o que eu quero comprar na Black Friday. "
          "O gabarito do Enem já saiu na quarta, 18 — conferi as minhas respostas no portal do Inep. "
          "Na sexta, 27, acordo cedo e comparo os preços na internet. "
          "À tarde, vou à Rua 25 de Março e compro um livro com desconto. "
          "No sábado, conto os meus acertos e respiro: a nota só sai em janeiro. "
          "No domingo, 29, acendo a primeira vela do Advento com a família. "
          "Na segunda, volto ao trabalho: a semana teve ofertas, gabarito e Natal.")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word (99, not 100)
f.bridge(f"写作题（无唯一答案）；范文（{NWORDS} 词）见下。")
f.ex("B1", "写作", "（开放题，范文如下）", f"范文见本版 H 区（{NWORDS} 词）",
     "«A sua semana de 23 a 29 de novembro» Escreva 80–100 palavras: o que você faz na sexta, no sábado e no domingo, e o que a Black Friday e o Advento significam para você.", instr="写作", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)  # W47 fix1 D7: wrap at 395, not the full 422.5 column — Cairo renders Newsreader ~3% wider than PIL measures. Words, size (15) and strict 99-word count unchanged.
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: the final stadium (col 3, below the exercises flow) ----
# The exercise flow fills cols 0-2 to the bottom; only its last column has
# free space below f.y, so the image goes there, positioned dynamically.
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(250, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "garrincha.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "O estádio Mané Garrincha, em Brasília: a final é no dia 6 de dezembro.",
        "Foto: Luis Dantas — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　参考答案 — 按版面分页排列，找到题号即可", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每题附一句中文简析　带 ✓ 的为范文题", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "写作":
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
