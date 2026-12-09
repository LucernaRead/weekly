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
f.ex("B1", "完成句子", "A", "12 月 7 日星期一，是 Fuvest 第二天。",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "13 薪分两笔发：十一月和十二月。",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "弗拉门戈以 82 分夺冠。",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 82 · B. 75)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "帕尔梅拉斯五次夺得巴西杯：5 个冠军。",
     "O Palmeiras é o pentacampeão da Copa do Brasil: ___ títulos. (A. 5 · B. 6)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega da Virada 预计奖金超过 R$ 10 亿。",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "第四支蜡烛是紫色，12 月 20 日星期日点燃。",
     "A quarta vela do Advento acende-se no dia ___ de dezembro. (A. 20 · B. 13)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Fuvest 第二阶段在 12 月 6 日星期日。",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega da Virada 开奖：1 月 1 日星期五 11 点。",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "选择题", "A", "第二笔最晚 12 月 18 日星期五到账。",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "选择题", "B", "第一笔是半个月工资，不扣钱。",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "选择题", "B", "奖金不累积：归 quina（中五个号码）。",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "选择题", "A", "决赛：帕尔梅拉斯 × 格雷米奥，马内·加林查体育场。",
     "A final da Copa foi entre... A. Palmeiras e Grêmio · B. Flamengo e Chapecoense · C. Grêmio e Mirassol", size=14.5, gap=0)
f.ex("B1", "选择题", "A", "Multishow 奖：12 月 9 日星期三。",
     "O Prêmio Multishow 2026 é... A. na quarta, 9 · B. no domingo, 20 · C. na sexta, 25", size=14.5, gap=0)
f.ex("A2", "选择题", "A", "将临期花环有四支蜡烛：三支紫色，一支粉色。",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "选择题", "A", "50.4% 是已确认病毒的 SRAG 死亡中 covid 所占的比例。",
     "O número 50,4%, na página 6, mede... A. a parte da covid nas mortes por SRAG · B. os casos leves · C. o preço do bacalhau", size=14.5, gap=0)
f.ex("B1", "选择题", "C", "托马斯·纳斯特画了《快乐的老圣诞老人》（1881 年）。",
     "Thomas Nast, no desenho da página 7, é... A. um jogador · B. um compositor · C. um desenhista", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Rafael mora em São Paulo. No domingo, 6, ele assistiu à final da Copa com a família: Palmeiras 2 × 1 Grêmio. Na segunda, 7, ele conferiu o resultado da Unesp na internet. Na quarta, 16, ele vai ao cinema ver «Vingadores: Doutor Destino». Na sexta, 18, chega a segunda parcela do 13º. No domingo, 20, ele acende a quarta vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "选择题", "B", "Rafael 住在圣保罗。",
     "Onde mora Rafael? A. no Rio de Janeiro · B. em São Paulo · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "选择题", "B", "12 月 7 日星期一，他在网上查 Unesp 成绩。",
     "Na segunda, 7, Rafael... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "选择题", "A", "12 月 16 日星期三，他去电影院看《复仇者联盟》。",
     "Na quarta, 16, Rafael... A. vai ao cinema ver «Vingadores» · B. vai ao cinema ver «Duna» · C. fica em casa", size=14.5, gap=0)
f.ex("A2", "选择题", "A", "12 月 20 日星期日，他点燃第四支将临期蜡烛。",
     "No domingo, 20, Rafael... A. acende a quarta vela do Advento · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "O 13º chega na sexta.", "主语 + 动词 + 时间",
     "o 13º / chega / na sexta → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O Palmeiras venceu por 2 a 1.", "主语 + 动词 + 结果",
     "o palmeiras / venceu / por 2 a 1 → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "A Mega tem mais de R$ 1 bilhão.", "主语 + 动词 + 度量",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O Natal é na sexta, 25.", "主语 + 动词 + 时间",
     "o natal / é / na sexta, 25 → ___", instr="造句", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "改写", "O Palmeiras venceu o Grêmio.", "过去时里 «vence» 变成 «venceu»。",
     "O Palmeiras vence o Grêmio. → No passado: ___", instr="改写", size=14.5, gap=0)
f.ex("B1", "改写", "«Duna» vai estrear na quinta.", "将来时用 «vai + 不定式»。",
     "«Duna» estreia na quinta. → No futuro: ___", instr="改写", size=14.5, gap=0)
f.ex("B1", "改写", "A covid subiu em dez estados.", "过去时里 «sobe» 变成 «subiu»。",
     "A covid sobe em dez estados. → No passado: ___", instr="改写", size=14.5, gap=0)
f.ex("B2", "改写", "O verão começará na segunda, 21.", "将来时里 «começa» 变成 «começará»。",
     "O verão começa na segunda, 21. → No futuro: ___", instr="改写", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "词语配对",
            ["a estreia", "o 13º salário", "a vela", "o penta"],
            ["o salário extra de dezembro",
             "a primeira exibição de um filme",
             "a luz que se acende no Advento",
             "cinco vezes campeão"],
            ["b", "a", "c", "d"],
            ["estreia = 一部电影第一次上映 (b)", "13º = 十二月的额外工资 (a)", "vela = 将临期点燃的蜡烛 (c)", "penta = 五次夺冠 (d)"],
            instr="将单词与释义连线")
f.head("G　NO CINEMA", 22, OLIVE, 5)
f.ex("B1", "完成句子", "A", "《复仇者联盟》12 月 16 日星期三首映。",
     "— «Vingadores» estreia na ___? (A. quarta, 16 · B. quinta, 17)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "《沙丘》12 月 17 日星期四首映。",
     "— «Duna» estreia na ___? (A. quinta, 17 · B. sexta, 18)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega 开奖在 1 月 1 日。",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "单式投注 R$ 6,00。",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "«Obrigado» = 谢谢。",
     "— Bom filme! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querido amigo, o fim de ano chegou no Brasil. "
          "No domingo, 6, assisti à final da Copa com a família: Palmeiras 2 × 1 Grêmio, no Mané Garrincha. "
          "Foi uma festa. "
          "Na segunda, 7, conferi o resultado da Unesp na internet. "
          "Na quarta, 16, vou ao cinema ver «Vingadores: Doutor Destino». "
          "Na quinta, 17, é a vez de «Duna: Parte Três». "
          "Na sexta, 18, chega a segunda parcela do 13º. "
          "No domingo, 20, acendo a quarta vela do Advento com a família. "
          "O Natal está chegando — e eu te desejo um Feliz Natal, com luz, música e notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"开放题（没有唯一答案）；范文共 {NWORDS} 词，见下文。")
f.ex("B1", "写作", "Texto modelo abaixo", f"范文见下（{NWORDS} 词）",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (o cinema, o 13º, a final da Copa).", instr="写作", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Copacabana, c. 1927-1933 (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "里约的科帕卡巴纳区，1927 至 1933 年间：12 月 26 日星期六，Palco Rio 将举办圣诞音乐会。",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　全部答案，按版面排列——按题号查找", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每道题附一句简析。✓ 表示开放题。", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 第 {pg} 页 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "写作":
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
