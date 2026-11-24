# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　練習與答案", "A Lucerna", "第8版　A grande prova da semana + todas as respostas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE A CRÔNICA", 22, OLIVE, 5)
f.ex("B1", "完形單選", "A", "11 月 30 日週一是網購星期一",
     "Segunda, 30 de novembro, é ___ no Brasil. (A. Cyber Monday · B. o Natal)", size=14.5, gap=0)
f.ex("B1", "完形單選", "A", "第十三薪分兩期發放",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "完形單選", "B", "佛朗明哥以 80 分奪冠",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 74 · B. 80)", size=14.5, gap=0)
f.ex("B1", "完形單選", "A", "博卡青年 2 比 0 贏了米內羅競技",
     "O Boca venceu o Atlético-MG por ___ . (A. 2 a 0 · B. 1 a 1)", size=14.5, gap=0)
f.ex("B1", "完形單選", "B", "巴西 7 比 0 贏了新加坡",
     "O Brasil venceu Singapura por ___ a 0. (A. 3 · B. 7)", size=14.5, gap=0)
f.ex("B1", "完形單選", "A", "森巴日是 12 月 2 日",
     "O Dia Nacional do Samba é no dia ___ de dezembro. (A. 2 · B. 25)", size=14.5, gap=0)
f.ex("B1", "完形單選", "A", "Fuvest 第二階段在週日 6 日",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 5)", size=14.5, gap=0)
f.ex("B1", "完形單選", "B", "巴西盃決賽在 12 月 6 日",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "單選", "A", "網購星期一在黑五後的週一",
     "A Cyber Monday é... A. na segunda depois da Black Friday · B. no Natal · C. na Páscoa", size=14.5, gap=0)
f.ex("B1", "單選", "B", "第十三薪首期是半個月工資",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "單選", "A", "GTA VI 距 GTA V 已 13 年",
     "O GTA VI chegou... A. 13 anos depois do GTA V · B. um ano depois do GTA V · C. no mesmo ano do GTA V", size=14.5, gap=0)
f.ex("B1", "單選", "A", "解放者盃決賽：帕爾梅拉斯 × 拉普拉塔大學生",
     "A final da Libertadores é entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Vasco", size=14.5, gap=0)
f.ex("B1", "單選", "A", "IBGE 研究於 11 月 18 日發布",
     "O estudo do IBGE foi publicado... A. na quarta, 18 · B. no domingo, 6 · C. na sexta, 27", size=14.5, gap=0)
f.ex("A2", "單選", "A", "將臨期花環有四支蠟燭",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "單選", "B", "55.1 是黑人占工人總數的比例",
     "O número 55,1, na página 6, mede... A. os gerentes pretos e pardos · B. os trabalhadores pretos e pardos · C. os feriados", size=14.5, gap=0)
f.ex("B1", "單選", "B", "第 3 版照片裡的是作曲家阿里·巴羅佐",
     "Ary Barroso, na foto da página 3, é... A. um jogador · B. um compositor · C. um técnico", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Rafael mora no Rio de Janeiro. Na segunda, 30, ele acorda cedo: é Cyber Monday — e o 13º cai na conta. De manhã, ele compara os preços na internet e anota três ofertas. No sábado, 5, ele vê a árvore do Ibirapuera acender na televisão. No domingo, 6, ele assiste à final da Copa com a família. Na segunda, ele volta ao trabalho e conta: a semana teve ofertas, 13º e final.", 15.5, lh=1.3, split=False)
f.ex("A2", "單選", "B", "拉斐爾住在里約熱內盧",
     "Onde mora Rafael? A. em São Paulo · B. no Rio de Janeiro · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "單選", "B", "週一他在網上比價",
     "Na segunda, 30, Rafael... A. trabalha · B. compara os preços na internet · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "單選", "A", "週六他看伊比拉普埃拉聖誕樹點燈",
     "No sábado, 5, Rafael vê... A. a árvore do Ibirapuera acender · B. o gabarito · C. uma aula", size=14.5, gap=0)
f.ex("A2", "單選", "B", "週日他和家人看巴西盃決賽",
     "No domingo, 6, Rafael... A. confere a nota final · B. assiste à final da Copa · C. faz o Enem", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "O 13º cai na segunda.", "主語 + 動詞 + 時間",
     "o 13º / cai / na segunda → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O Boca venceu por 2 a 0.", "主語 + 動詞 + 方式",
     "o boca / venceu / por 2 a 0 → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O samba é a cara do Brasil.", "主語 + 動詞 + 表語",
     "o samba / é / a cara do Brasil → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "A final é no domingo, 6.", "主語 + 動詞 + 時間",
     "a final / é / no domingo, 6 → ___", instr="造句", size=14.5, gap=0)
f.head("E　TRADUZA", 22, OLIVE, 5)
f.ex("A2", "翻譯", "11 月 30 日週一是網購星期一。", "對照第 1 版頭條",
     "Segunda, 30 de novembro, é Cyber Monday. → ___", instr="翻譯", size=14.5, gap=0)
f.ex("B1", "翻譯", "佛朗明哥是 2026 年巴西冠軍。", "é o campeão = 是冠軍",
     "O Flamengo é o campeão brasileiro de 2026. → ___", instr="翻譯", size=14.5, gap=0)
f.ex("B1", "翻譯", "O Boca venceu o Atlético-MG por 2 a 0.", "vencer = 贏",
     "“博卡青年 2 比 0 贏了米內羅競技。” → ___", instr="翻譯", size=14.5, gap=0)
f.ex("B2", "翻譯", "O Advento tem quatro domingos.", "tem = 有",
     "“將臨期有四個主日。” → ___", instr="翻譯", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["o título", "o 13º salário", "a vela", "o vice"],
            ["o salário extra de dezembro",
             "o prêmio de quem vence o campeonato",
             "a luz que se acende no Advento",
             "o segundo lugar de um campeonato"],
            ["b", "a", "c", "d"],
            ["título=冠軍頭銜 b", "13º=12 月的額外工資 a", "vela=將臨期點燃的光 c", "vice=錦標賽第二名 d"],
            instr="把詞和釋義配對")
f.head("G　DIÁLOGO NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "完形單選", "A", "馬內・加林查體育場",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "完形單選", "A", "決賽在 12 月 6 日",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "完形單選", "A", "格雷米歐衝擊第六冠",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "完形單選", "A", "門票 189 至 798 雷亞爾",
     "— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)", size=14.5, gap=0)
f.ex("B1", "完形單選", "A", "obrigado = 謝謝",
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
f.bridge(f"寫作題（無唯一答案）；範文（{NWORDS} 詞）見下。")
f.ex("B1", "寫作", "（開放題，範文如下）", f"範文見本版 H 區（{NWORDS} 詞）",
     "«A sua semana de 30 de novembro a 6 de dezembro» Escreva 80–100 palavras: o que você faz na segunda, no sábado e no domingo, e o que a Cyber Monday e a final da Copa significam para você.", instr="寫作", size=14.5, gap=0)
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
p.text(MX, 1302, "RESPOSTAS　參考答案 — 按版面分頁排列，找到題號即可", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每題附一句中文簡析　帶 ✓ 的為範文題", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "寫作":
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
