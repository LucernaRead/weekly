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
f.ex("B1", "完成句子", "A", "夏天從12月21日星期一開始。",
     "O verão começa na segunda, ___ de dezembro. (A. 21 · B. 25)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "聖誕節是12月25日星期五。",
     "O Natal cai na sexta, ___ de dezembro. (A. 25 · B. 24)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "聖誕夜晚餐在前一天，12月24日星期四。",
     "A ceia de Natal é na quinta, ___ . (A. 24 · B. 26)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "連假有三天：星期五、星期六和星期日。",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega da Virada 的預估獎金超過 R$ 1 bilhão（10億雷亞爾）。",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Gramado 的 Natal Luz 為期88天。",
     "O Natal Luz de Gramado dura ___ dias. (A. 88 · B. 8)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "São Silvestre 路跑全長15公里。",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega 的開獎是1月1日星期五11點。",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "單選", "A", "聖誕相聚演唱會12月26日星期六在 Copacabana 舉行。",
     "O Encontro de Natal, em Copacabana, é... A. no sábado, 26 · B. no dia 31 · C. no dia 25", size=14.5, gap=0)
f.ex("B1", "單選", "B", "在葡萄牙，聖誕老人叫 Pai Natal。",
     "Em Portugal, o bom velhinho é o... A. Papai Noel · B. Pai Natal · C. Papai do Céu", size=14.5, gap=0)
f.ex("B1", "單選", "B", "如果沒有人猜中六個號碼，獎金下放到五碼獎。",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "單選", "A", "Benfica × Sporting 德比在12月29日星期二。",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "單選", "A", "Anitta 在2026年 Multishow 獎拿了五座獎盃。",
     "Anitta ganhou, no Multishow, ... A. cinco troféus · B. um troféu · C. dez troféus", size=14.5, gap=0)
f.ex("A2", "單選", "A", "水果口味 panetone 銷量領先，占44.6%。",
     "O panetone que mais vende é... A. o de frutas · B. o recheado · C. o de chocolate", size=14.5, gap=0)
f.ex("B2", "單選", "A", "79%是「非常強」El Niño 的機率。",
     "O número 79%, na página 6, mede... A. a chance de El Niño «muito forte» · B. as vendas de Natal · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "單選", "C", "Thomas Nast 是「Merry Old Santa Claus」（1881年）的畫家。",
     "Thomas Nast, no desenho da página 7, é... A. um jogador · B. um compositor · C. um desenhista", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 21, ela foi à praia no primeiro dia de verão. Na quinta, 24, ela fez a ceia com a família: peru, farofa e panetone de frutas. Na sexta, 25, ela descansou em casa. No sábado, 26, ela viu o Encontro de Natal na televisão — o show era em Copacabana, no Rio. Na quinta, 31, ela vai apostar na Mega da Virada com os amigos, num bolão.", 15.5, lh=1.3, split=False)
f.ex("A2", "單選", "B", "Marina 住在 Recife。",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "單選", "B", "12月21日星期一，夏天第一天，她去了海灘。",
     "Na segunda, 21, Marina... A. trabalhou · B. foi à praia · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "單選", "A", "12月24日星期四，她和家人一起吃聖誕夜晚餐。",
     "Na quinta, 24, Marina... A. fez a ceia com a família · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "單選", "A", "12月26日星期六，她在電視上看了 Copacabana 的演唱會。",
     "No sábado, 26, Marina... A. viu o show na televisão · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "O verão começa na segunda.", "主詞 + 動詞 + 時間",
     "o verão / começa / na segunda → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O Natal é na sexta, 25.", "主詞 + 動詞 + 時間",
     "o natal / é / na sexta, 25 → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "A Mega tem mais de R$ 1 bilhão.", "主詞 + 動詞 + 數量",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "Anitta ganhou cinco troféus.", "主詞 + 動詞 + 受詞",
     "anitta / ganhou / cinco troféus → ___", instr="造句", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "改寫", "O verão começou na segunda.", "過去式裡「começa」變成「começou」。",
     "O verão começa na segunda. → No passado: ___", instr="改寫", size=14.5, gap=0)
f.ex("B1", "改寫", "«Duna» vai estrear na quinta.", "近未來式用「vai + 不定式」。",
     "«Duna» estreia na quinta. → No futuro: ___", instr="改寫", size=14.5, gap=0)
f.ex("B1", "改寫", "Anitta ganhou cinco troféus.", "過去式裡「ganha」變成「ganhou」。",
     "Anitta ganha cinco troféus. → No passado: ___", instr="改寫", size=14.5, gap=0)
f.ex("B2", "改寫", "As aulas voltarão em fevereiro.", "未來式裡「voltam」變成「voltarão」。",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="改寫", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["o chinelo", "a ceia", "a véspera", "o bolão"],
            ["a refeição da véspera de Natal",
             "o calçado leve da praia",
             "a aposta em grupo",
             "o dia antes da festa"],
            ["b", "a", "d", "c"],
            ["chinelo = 海邊的輕便拖鞋 (b)", "ceia = 聖誕夜晚餐 (a)", "véspera = 節日的前一天 (d)", "bolão = 大家一起合買彩券 (c)"],
            instr="把詞語和定義配對")
f.head("G　NO FERIADO", 22, OLIVE, 5)
f.ex("B1", "完成句子", "A", "「Feliz Natal」是巴西的聖誕祝福語。",
     "— ___ Natal! (A. Feliz · B. Bom dia)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "聖誕節是12月25日星期五。",
     "— O Natal é na ___? (A. sexta, 25 · B. quinta, 24)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega 的開獎在1月1日。",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "基本單注（最小投注金額）是 R$ 6,00。",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "「Obrigado」= 謝謝，表示感謝。",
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
f.bridge(f"開放題（沒有唯一答案）；範例文章有 {NWORDS} 個詞，見下方。")
f.ex("B1", "寫作", "Texto modelo abaixo", f"範例文章見下方（{NWORDS} 個詞）",
     "«O meu Natal de verão» ou «O meu Natal de inverno». Escreva 80–100 palavras: um cartão de Natal para um amigo, contando a sua semana (o verão ou o inverno, a ceia, os planos).", instr="寫作", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "1927至1933年間里約的 Copacabana：12月31日星期四，同一片海灘迎接跨年夜。",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　全部答案按版面排列 — 按題號找答案", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每題都有一則簡短說明。✓ 標示開放題。", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 第{pg}版 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "寫作":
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
