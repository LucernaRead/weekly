# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　练习与答案", "A Lucerna", "本周大考 + 全部答案")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "完成句子", "A", "12 月 7 日周一是 Fuvest 的第二天。",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "第十三薪分两期发：11 月和 12 月。",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "完成句子", "B", "弗拉门戈以 82 分夺冠。",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 75 · B. 82)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "帕尔梅拉斯是四冠王：4 个解放者杯冠军。",
     "O Palmeiras é o tetracampeão da Libertadores: ___ títulos. (A. 4 · B. 5)", size=14.5, gap=0)
f.ex("B1", "完成句子", "B", "圣保罗最大的树有 57 米。",
     "A árvore do Ibirapuera tem ___ metros. (A. 55 · B. 57)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "第三支蜡烛，粉色的那支，在 12 月 13 日周日点燃。",
     "A terceira vela do Advento acende-se no dia ___ de dezembro. (A. 13 · B. 20)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Fuvest 第二阶段 12 月 6 日周日开始。",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "完成句子", "B", "巴西杯决赛在 12 月 6 日周日。",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "单选", "A", "第二期最晚 12 月 18 日周五。",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "单选", "B", "第一期是半个月工资，没有扣款。",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "单选", "B", "草案预计 1,741 雷亚尔，官方数字由政令确定。",
     "O salário mínimo previsto para 2027 é de... A. R$ 1.621 · B. R$ 1.741 · C. R$ 1.861", size=14.5, gap=0)
f.ex("B1", "单选", "A", "决赛在蒙得维的亚举行：帕尔梅拉斯 × 拉普拉塔大学生。",
     "A final da Libertadores foi entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Palmeiras", size=14.5, gap=0)
f.ex("B1", "单选", "A", "Spotify Wrapped 2026 已于 12 月 2 日发布。",
     "O Spotify Wrapped 2026... A. já tem data oficial · B. ainda não tem data oficial · C. saiu em novembro", size=14.5, gap=0)
f.ex("A2", "单选", "A", "将临期花环有四支蜡烛：三支紫色，一支粉色。",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "单选", "B", "按草案，1,741 是 2027 年预计的最低工资。",
     "O número 1.741, na página 6, mede... A. o mínimo de 2026 · B. o mínimo previsto para 2027 · C. o 13º salário", size=14.5, gap=0)
f.ex("B1", "单选", "C", "洪特霍斯特是《朝拜圣婴》（1619–1620 年）的画家。",
     "Gerard van Honthorst, na pintura da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Beatriz mora em Belo Horizonte. No sábado, 5, ela vê a árvore do Ibirapuera acender na televisão. No domingo, 6, ela assiste à final da Copa com a família. Na segunda, 7, ela confere o resultado da Unesp na internet. Na terça, 8, é feriado na cidade dela: ela descansa e estuda para a segunda fase da Unesp. No domingo, 13, ela faz a segunda fase da Unesp — e acende a terceira vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "比阿特丽斯住在贝洛奥里藏特。",
     "Onde mora Beatriz? A. em São Paulo · B. em Belo Horizonte · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "单选", "B", "12 月 7 日周一，她查 Unesp 的成绩。",
     "Na segunda, 7, Beatriz... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "单选", "A", "12 月 8 日在贝洛奥里藏特放假，它是 13 个首府之一。",
     "Na terça, 8, é feriado... A. em Belo Horizonte · B. em São Paulo · C. em todo o Brasil", size=14.5, gap=0)
f.ex("A2", "单选", "A", "12 月 13 日周日，她参加 Unesp 第二阶段考试。",
     "No domingo, 13, Beatriz... A. faz a segunda fase da Unesp · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "O 13º cai na sexta.", "主语 + 动词 + 时间",
     "o 13º / cai / na sexta → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O Palmeiras venceu por 1 a 0.", "主语 + 动词 + 结果",
     "o palmeiras / venceu / por 1 a 0 → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "A árvore tem 57 metros.", "主语 + 动词 + 度量",
     "a árvore / tem / 57 metros → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "A final é no domingo, 6.", "主语 + 动词 + 时间",
     "a final / é / no domingo, 6 → ___", instr="造句", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "改写", "O Flamengo foi o campeão brasileiro de 2026.", "过去时 «é» 变成 «foi»。",
     "O Flamengo é o campeão brasileiro de 2026. → No passado: ___", instr="改写", size=14.5, gap=0)
f.ex("B1", "改写", "A árvore vai acender no sábado.", "将来时用 «vai + 不定式»。",
     "A árvore acendeu no sábado. → No futuro: ___", instr="改写", size=14.5, gap=0)
f.ex("B1", "改写", "Os jogadores do Palmeiras venceram o Estudiantes.", "复数时 «venceu» 变成 «venceram»。",
     "O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras ___", instr="改写", size=14.5, gap=0)
f.ex("B2", "改写", "Em 2027, o mínimo será R$ 1.741.", "草案预计 2027 年为 1,741 雷亚尔。",
     "O mínimo é R$ 1.621. → Em 2027: ___", instr="改写", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "词汇配对",
            ["a taça", "o 13º salário", "a vela", "o rebaixamento"],
            ["o salário extra de dezembro",
             "o troféu do campeão",
             "a luz que se acende no Advento",
             "a queda para a Série B"],
            ["b", "a", "c", "d"],
            ["taça = 冠军奖杯（b）", "13º = 12 月的额外工资（a）", "vela = 将临期点燃的光（c）", "rebaixamento = 降到乙级（d）"],
            instr="把词和释义配对")
f.head("G　NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "完成句子", "A", "决赛球场是马内·加林查体育场。",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "决赛在 12 月 6 日。",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "格雷米奥冲击巴西杯第六冠。",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "门票 189 至 798 雷亚尔。",
     "— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "«Obrigado» = 谢谢。",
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
f.bridge(f"写作题（无唯一答案）；范文（{NWORDS} 词）见下。")
f.ex("B1", "写作", "Texto modelo abaixo", f"范文见本版 H 区（{NWORDS} 词）",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (a final, a árvore do Ibirapuera, o vestibular).", instr="写作", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Rua 25 de Março (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "rua25.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "圣保罗三月二十五日街，安东尼奥·费里尼奥绘（1894 年）。",
        "Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　参考答案 — 按版面分页排列，找到题号即可", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每题附一句简析。✓ 标记的是开放题。", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 第 {pg} 页 —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
