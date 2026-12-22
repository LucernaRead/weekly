# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　練習與答案", "A Lucerna", "A grande prova da semana + todas as respostas　本週大測驗與全部答案")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "完成句子", "A", "Réveillon在12月31日週四。",
     "O Réveillon é na quinta, ___ de dezembro. (A. 31 · B. 25)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "假日在1月1日週五。",
     "O feriado cai na sexta, ___ de janeiro. (A. 1º · B. 4)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "聖西爾維斯特路跑在週四31日上午。",
     "A São Silvestre é na quinta, ___ . (A. 31 · B. 29)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "長假有三天：週五、週六和週日。",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega da Virada獎金預計超過10億雷亞爾。",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "薩爾瓦多跨年節持續五夜。",
     "O Festival Virada Salvador dura ___ noites. (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "聖西爾維斯特路跑全程15公里。",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega開獎在1月1日週五11點。",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "單選", "A", "青年盃在1月2日週六開踢。",
     "A Copinha começa... A. no sábado, 2 · B. no dia 31 · C. no dia 11", size=14.5, gap=0)
f.ex("B1", "單選", "B", "在葡萄牙，這場慶祝叫passagem de ano。",
     "Em Portugal, a festa da meia-noite é a... A. virada · B. passagem de ano · C. ceia", size=14.5, gap=0)
f.ex("B1", "單選", "B", "如果沒人中六碼，獎金降到五碼獎。",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "單選", "A", "本菲卡對葡萄牙體育的德比在12月29日週二。",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "單選", "A", "Ivete Sangalo在薩爾瓦多倒數。",
     "Quem faz a contagem regressiva em Salvador? A. Ivete Sangalo · B. Daniela Mercury · C. Ludmilla", size=14.5, gap=0)
f.ex("A2", "單選", "A", "新最低工資是1743雷亞爾。",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "單選", "A", "49%是「強」聖嬰現象的機率。",
     "O número 49%, na página 6, mede... A. a chance de El Niño «forte» · B. o salário novo · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "單選", "C", "Dirk Stoop是1662年宮殿廣場那幅畫的畫家。",
     "Dirk Stoop, na imagem da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na terça, 29, ela viu o dérbi de Lisboa na televisão. Na quinta, 31, de manhã, ela correu 5 quilômetros no bairro — a São Silvestre era em São Paulo, longe demais. À noite, de branco, ela foi à praia com os amigos, pulou sete ondas e fez um desejo. Na sexta, 1º, ela descansou e viu o sorteio da Mega às 11h, com um bolão da família. Na segunda, 4, ela volta ao trabalho.", 15.5, lh=1.3, split=False)
f.ex("A2", "單選", "B", "Marina住在累西腓。",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "單選", "B", "週二29日，她在電視上看了里斯本德比。",
     "Na terça, 29, Marina... A. trabalhou · B. viu o dérbi na televisão · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "單選", "A", "週四31日晚上，她穿白衣去了海灘。",
     "Na quinta, 31, à noite, Marina... A. foi à praia de branco · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "單選", "A", "週五1日，她11點看了Mega開獎。",
     "Na sexta, 1º, Marina... A. viu o sorteio da Mega · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "A Copinha começa no sábado.", "主詞＋動詞＋時間",
     "a copinha / começa / no sábado → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O feriado é na sexta, 1º.", "主詞＋動詞＋時間",
     "o feriado / é / na sexta, 1º → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "A Mega tem mais de R$ 1 bilhão.", "主詞＋動詞＋數量",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "Ivete faz a contagem regressiva.", "主詞＋動詞＋受詞",
     "ivete / faz / a contagem regressiva → ___", instr="造句", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "改寫句子", "A Copinha começou no sábado.", "過去式裡«começa»變成«começou»。",
     "A Copinha começa no sábado. → No passado: ___", instr="改寫", size=14.5, gap=0)
f.ex("B1", "改寫句子", "«Jumanji» vai estrear na quinta.", "近未來式用«vai＋不定詞»。",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="改寫", size=14.5, gap=0)
f.ex("B1", "改寫句子", "Ivete fez a contagem regressiva.", "過去式裡«faz»變成«fez»。",
     "Ivete faz a contagem regressiva. → No passado: ___", instr="改寫", size=14.5, gap=0)
f.ex("B2", "改寫句子", "As aulas voltarão em fevereiro.", "將來式裡«voltam»變成«voltarão»。",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="改寫", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["a virada", "o feriado", "o desejo", "o bolão"],
            ["o dia de folga por lei",
             "a passagem do ano, à meia-noite",
             "a aposta em grupo",
             "o que a gente pede para o ano novo"],
            ["b", "a", "d", "c"],
            ["virada＝午夜跨年（b）", "feriado＝法定假日（a）", "desejo＝對新年的心願（d）", "bolão＝大家合買彩券（c）"],
            instr="把詞彙和釋義配對")
f.head("G　NA VIRADA", 22, OLIVE, 5)
f.ex("B1", "完成句子", "A", "«Feliz Ano Novo»是跨年時的問候。",
     "— Feliz ___ Novo! (A. Ano · B. Dia)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "假日在週五1日。",
     "— O feriado é na ___? (A. sexta, 1º · B. quinta, 31)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega開獎在1月1日。",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "每注售價6,00雷亞爾。",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "«Obrigado»＝道謝。",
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
f.bridge(f"開放題（無唯一答案）；範例{NWORDS}詞，見下。")
f.ex("B1", "寫作", "Texto modelo acima", f"範例見上（{NWORDS}詞）",
     "«A minha virada de ano» ou «O meu Ano Novo em Lisboa». Escreva 80–100 palavras: um cartão de Ano Novo para um amigo, contando a sua semana (a praia ou o rio, a festa, os planos).", instr="寫作", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "1927至1933年的里約科帕卡巴納：週四31日，同一海灘迎接Réveillon。",
        "照片：Instituto Moreira Salles / Wikimedia Commons — 公共領域")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　全部答案，按版排列——找到題號", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每題有一條簡短說明。✓標示開放題。", 19.5, "sans", False, GREY, anchor="end")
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
