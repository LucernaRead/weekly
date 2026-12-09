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
f.ex("B1", "完成句子", "A", "星期一 7 日是 Fuvest 第二天。",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "13 薪分兩期發：十一月與十二月。",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "弗拉門戈以 82 分奪冠。",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 82 · B. 75)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "帕梅拉斯五度奪得巴西盃：5 座冠軍。",
     "O Palmeiras é o pentacampeão da Copa do Brasil: ___ títulos. (A. 5 · B. 6)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega da Virada 預估獎金超過 R$ 10 億。",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "第四根蠟燭（紫色）在星期日 20 日點燃。",
     "A quarta vela do Advento acende-se no dia ___ de dezembro. (A. 20 · B. 13)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Fuvest 第二階段在星期日 6 日。",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega da Virada 開獎：1 月 1 日星期五上午 11 點。",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "選擇題", "A", "第二期最晚星期五 18 日入帳。",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "選擇題", "B", "第一期是半個月薪水，不扣款。",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "選擇題", "B", "獎金不累積：歸中五個號碼的人。",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "選擇題", "A", "決賽在 Mané Garrincha：帕梅拉斯 × 格雷米奧。",
     "A final da Copa foi entre... A. Palmeiras e Grêmio · B. Flamengo e Chapecoense · C. Grêmio e Mirassol", size=14.5, gap=0)
f.ex("B1", "選擇題", "A", "2026 年 Multishow 大獎在星期三 9 日。",
     "O Prêmio Multishow 2026 é... A. na quarta, 9 · B. no domingo, 20 · C. na sexta, 25", size=14.5, gap=0)
f.ex("A2", "選擇題", "A", "將臨花環有四根蠟燭：三根紫色，一根粉紅色。",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "選擇題", "A", "50,4% 是新冠在已確認病毒的 SRAG 死亡中所佔的比例。",
     "O número 50,4%, na página 6, mede... A. a parte da covid nas mortes por SRAG · B. os casos leves · C. o preço do bacalhau", size=14.5, gap=0)
f.ex("B1", "選擇題", "C", "湯瑪斯·納斯特畫了《Merry Old Santa Claus》（1881 年）。",
     "Thomas Nast, no desenho da página 7, é... A. um jogador · B. um compositor · C. um desenhista", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Rafael mora em São Paulo. No domingo, 6, ele assistiu à final da Copa com a família: Palmeiras 2 × 1 Grêmio. Na segunda, 7, ele conferiu o resultado da Unesp na internet. Na quarta, 16, ele vai ao cinema ver «Vingadores: Doutor Destino». Na sexta, 18, chega a segunda parcela do 13º. No domingo, 20, ele acende a quarta vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "選擇題", "B", "Rafael 住在聖保羅。",
     "Onde mora Rafael? A. no Rio de Janeiro · B. em São Paulo · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "選擇題", "B", "星期一 7 日，他上網查 Unesp 的成績。",
     "Na segunda, 7, Rafael... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "選擇題", "A", "星期三 16 日，他去電影院看《Vingadores》。",
     "Na quarta, 16, Rafael... A. vai ao cinema ver «Vingadores» · B. vai ao cinema ver «Duna» · C. fica em casa", size=14.5, gap=0)
f.ex("A2", "選擇題", "A", "星期日 20 日，他點燃第四根將臨期蠟燭。",
     "No domingo, 20, Rafael... A. acende a quarta vela do Advento · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "O 13º chega na sexta.", "主詞 + 動詞 + 時間",
     "o 13º / chega / na sexta → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O Palmeiras venceu por 2 a 1.", "主詞 + 動詞 + 結果",
     "o palmeiras / venceu / por 2 a 1 → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "A Mega tem mais de R$ 1 bilhão.", "主詞 + 動詞 + 數量",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O Natal é na sexta, 25.", "主詞 + 動詞 + 時間",
     "o natal / é / na sexta, 25 → ___", instr="造句", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "改寫", "O Palmeiras venceu o Grêmio.", "過去式裡 «vence» 變成 «venceu»。",
     "O Palmeiras vence o Grêmio. → No passado: ___", instr="改寫", size=14.5, gap=0)
f.ex("B1", "改寫", "«Duna» vai estrear na quinta.", "未來式用 «vai + 不定詞»。",
     "«Duna» estreia na quinta. → No futuro: ___", instr="改寫", size=14.5, gap=0)
f.ex("B1", "改寫", "A covid subiu em dez estados.", "過去式裡 «sobe» 變成 «subiu»。",
     "A covid sobe em dez estados. → No passado: ___", instr="改寫", size=14.5, gap=0)
f.ex("B2", "改寫", "O verão começará na segunda, 21.", "未來式裡 «começa» 變成 «começará»。",
     "O verão começa na segunda, 21. → No futuro: ___", instr="改寫", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "詞語配對",
            ["a estreia", "o 13º salário", "a vela", "o penta"],
            ["o salário extra de dezembro",
             "a primeira exibição de um filme",
             "a luz que se acende no Advento",
             "cinco vezes campeão"],
            ["b", "a", "c", "d"],
            ["estreia = 電影第一次上映 (b)", "13º = 十二月的額外薪水 (a)", "vela = 將臨期點燃的蠟燭 (c)", "penta = 五次奪冠 (d)"],
            instr="把單字和釋義連起來")
f.head("G　NO CINEMA", 22, OLIVE, 5)
f.ex("B1", "完成句子", "A", "《Vingadores》星期三 16 日首映。",
     "— «Vingadores» estreia na ___? (A. quarta, 16 · B. quinta, 17)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "《Duna》星期四 17 日首映。",
     "— «Duna» estreia na ___? (A. quinta, 17 · B. sexta, 18)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "Mega 開獎在 1 月 1 日。",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "單注要 R$ 6,00。",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "完成句子", "A", "«Obrigado» = 謝謝。",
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
f.bridge(f"開放題（沒有唯一答案）；範文有 {NWORDS} 個單字，見下方。")
f.ex("B1", "寫作", "Texto modelo abaixo", f"範文在下方（{NWORDS} 個單字）",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (o cinema, o 13º, a final da Copa).", instr="寫作", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Copacabana, c. 1927-1933 (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "1927 至 1933 年間里約的科帕卡巴納區：12 月 26 日星期六，Palco Rio 舉辦聖誕聚會。",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　全部答案，按版面排列——找到題號即可", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每道題都附一句簡短說明。✓ 標示開放題。", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 第 {pg} 頁 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
