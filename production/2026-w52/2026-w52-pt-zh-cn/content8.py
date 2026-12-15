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
f.ex("B1", "完成句子", "A", "夏天从12月21日周一开始。",
     "O verão começa na segunda, ___ de dezembro. (A. 21 · B. 25)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "圣诞节在12月25日周五。",
     "O Natal cai na sexta, ___ de dezembro. (A. 25 · B. 24)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "ceia 在前夜，即12月24日周四。",
     "A ceia de Natal é na quinta, ___ . (A. 24 · B. 26)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "长周末有三天：周五、周六和周日。",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega da Virada 预计奖金超过R$ 1 bilhão。",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Gramado 的 Natal Luz 持续88天。",
     "O Natal Luz de Gramado dura ___ dias. (A. 88 · B. 8)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "São Silvestre 全长15公里。",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega 开奖在1月1日周五11时。",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "选择题", "A", "Encontro de Natal 在12月26日周六，于 Copacabana 举行。",
     "O Encontro de Natal, em Copacabana, é... A. no sábado, 26 · B. no dia 31 · C. no dia 25", size=14.5, gap=0)
f.ex("B1", "选择题", "B", "在葡萄牙，圣诞老人叫 Pai Natal。",
     "Em Portugal, o bom velhinho é o... A. Papai Noel · B. Pai Natal · C. Papai do Céu", size=14.5, gap=0)
f.ex("B1", "选择题", "B", "若无人猜中六个号码，奖金降到 quina。",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "选择题", "A", "Benfica × Sporting 德比在12月29日周二。",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "选择题", "A", "Anitta 在 Prêmio Multishow 2026 赢得五座奖杯。",
     "Anitta ganhou, no Multishow, ... A. cinco troféus · B. um troféu · C. dez troféus", size=14.5, gap=0)
f.ex("A2", "选择题", "A", "水果味 panetone 以44,6%领跑销量。",
     "O panetone que mais vende é... A. o de frutas · B. o recheado · C. o de chocolate", size=14.5, gap=0)
f.ex("B2", "选择题", "A", "79%是 El Niño«muito forte»的概率。",
     "O número 79%, na página 6, mede... A. a chance de El Niño «muito forte» · B. as vendas de Natal · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "选择题", "C", "Thomas Nast 是«Merry Old Santa Claus»（1881年）的画家。",
     "Thomas Nast, no desenho da página 7, é... A. um jogador · B. um compositor · C. um desenhista", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 21, ela foi à praia no primeiro dia de verão. Na quinta, 24, ela fez a ceia com a família: peru, farofa e panetone de frutas. Na sexta, 25, ela descansou em casa. No sábado, 26, ela viu o Encontro de Natal na televisão — o show era em Copacabana, no Rio. Na quinta, 31, ela vai apostar na Mega da Virada com os amigos, num bolão.", 15.5, lh=1.3, split=False)
f.ex("A2", "选择题", "B", "Marina 住在 Recife。",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "选择题", "B", "12月21日周一，夏天第一天，她去了海滩。",
     "Na segunda, 21, Marina... A. trabalhou · B. foi à praia · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "选择题", "A", "12月24日周四，她和家人一起吃了 ceia。",
     "Na quinta, 24, Marina... A. fez a ceia com a família · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "选择题", "A", "12月26日周六，她在电视上看了 Copacabana 的演出。",
     "No sábado, 26, Marina... A. viu o show na televisão · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "O verão começa na segunda.", "主语 + 动词 + 时间",
     "o verão / começa / na segunda → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O Natal é na sexta, 25.", "主语 + 动词 + 时间",
     "o natal / é / na sexta, 25 → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "A Mega tem mais de R$ 1 bilhão.", "主语 + 动词 + 数量",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "Anitta ganhou cinco troféus.", "主语 + 动词 + 宾语",
     "anitta / ganhou / cinco troféus → ___", instr="造句", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "改写", "O verão começou na segunda.", "过去时里，«começa»变为«começou»。",
     "O verão começa na segunda. → No passado: ___", instr="改写", size=14.5, gap=0)
f.ex("B1", "改写", "«Duna» vai estrear na quinta.", "近将来时用«vai + 不定式»。",
     "«Duna» estreia na quinta. → No futuro: ___", instr="改写", size=14.5, gap=0)
f.ex("B1", "改写", "Anitta ganhou cinco troféus.", "过去时里，«ganha»变为«ganhou»。",
     "Anitta ganha cinco troféus. → No passado: ___", instr="改写", size=14.5, gap=0)
f.ex("B2", "改写", "As aulas voltarão em fevereiro.", "将来时里，«voltam»变为«voltarão»。",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="改写", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "词汇配对",
            ["o chinelo", "a ceia", "a véspera", "o bolão"],
            ["a refeição da véspera de Natal",
             "o calçado leve da praia",
             "a aposta em grupo",
             "o dia antes da festa"],
            ["b", "a", "d", "c"],
            ["chinelo = 海滩穿的轻便拖鞋 (b)", "ceia = 圣诞前夜的晚餐 (a)", "véspera = 节日前一天 (d)", "bolão = 集体合买的彩票 (c)"],
            instr="将单词与释义连线")
f.head("G　NO FERIADO", 22, OLIVE, 5)
f.ex("B1", "完成句子", "A", "«Feliz Natal»是巴西的圣诞问候。",
     "— ___ Natal! (A. Feliz · B. Bom dia)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "圣诞节在12月25日周五。",
     "— O Natal é na ___? (A. sexta, 25 · B. quinta, 24)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega 开奖在1月1日。",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "单注（最小注）为R$ 6,00。",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "«Obrigado» = 谢谢。",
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
f.bridge(f"开放题（没有唯一答案）；范文共{NWORDS}词，见下文。")
f.ex("B1", "写作", "Texto modelo abaixo", f"范文见下文（{NWORDS}词）",
     "«O meu Natal de verão» ou «O meu Natal de inverno». Escreva 80–100 palavras: um cartão de Natal para um amigo, contando a sua semana (o verão ou o inverno, a ceia, os planos).", instr="写作", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "1927年至1933年间的里约 Copacabana：12月31日周四，同一片海滩迎来 Réveillon 跨年夜。",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　全部答案按版排列 — 找到你的题号", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每道题都附简短讲解。✓标记开放题。", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 第{pg}版 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
