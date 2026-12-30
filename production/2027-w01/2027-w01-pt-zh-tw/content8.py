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
f.ex("B1", "填空", "A", "葡萄牙在1月4日星期一開學。",
     "As aulas voltam na segunda, ___ de janeiro. (A. 4 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "填空", "A", "總統就職在1月5日星期二。",
     "A posse do presidente é na terça, ___ de janeiro. (A. 5 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "填空", "A", "三王節在1月6日星期三。",
     "O Dia de Reis é na quarta, ___ . (A. 6 · B. 25)", size=14.5, gap=0)
f.ex("B1", "填空", "A", "第二學期到3月19日。",
     "O segundo período vai até ___ de março. (A. 19 · B. 4)", size=14.5, gap=0)
f.ex("B1", "填空", "A", "轉會期的國內期限在2月1日截止。",
     "O prazo nacional da janela fecha em ___ de fevereiro. (A. 1º · B. 19)", size=14.5, gap=0)
f.ex("B1", "填空", "A", "玻璃屋有五間，每個地區一間。",
     "As Casas de Vidro são ___ . (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "填空", "A", "青年盃有128支20歲以下隊伍。",
     "A Copinha tem ___ times sub-20. (A. 128 · B. 32)", size=14.5, gap=0)
f.ex("B1", "填空", "A", "聯賽盃決賽在星期六9日的20h15。",
     "A final da Taça é às ___ de sábado, 9. (A. 20h15 · B. 11h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "選擇", "A", "BBB 27 在1月11日星期一首播。",
     "O BBB 27 estreia... A. na segunda, 11 · B. na sexta, 8 · C. no dia 18", size=14.5, gap=0)
f.ex("B1", "選擇", "B", "找到蠶豆的人，隔年負責帶國王蛋糕。",
     "Quem encontra a fava... A. ganha um prêmio · B. traz o bolo no ano seguinte · C. canta", size=14.5, gap=0)
f.ex("B1", "選擇", "B", "葡萄牙的特賣沒有官方日期。",
     "Os saldos, em Portugal... A. começam no dia 4 · B. não têm data oficial · C. são proibidos", size=14.5, gap=0)
f.ex("B1", "選擇", "A", "FC Porto 和 Benfica 星期二5日在 Leiria 比賽。",
     "FC Porto × Benfica é... A. na terça, 5 · B. no sábado, 9 · C. na segunda, 4", size=14.5, gap=0)
f.ex("B1", "選擇", "A", "Famalicão 在十二碼決勝淘汰了 Braga。",
     "Quem eliminou o Braga nos penáltis? A. o Famalicão · B. o Sporting · C. o Benfica", size=14.5, gap=0)
f.ex("A2", "選擇", "A", "新的最低工資是 R$ 1.743。",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "選擇", "A", "51,79%是連任總統的有效票。",
     "O número 51,79%, na página 6, mede... A. os votos válidos · B. o salário · C. os saldos", size=14.5, gap=0)
f.ex("B1", "選擇", "C", "Dirk Stoop 是1662年 Terreiro do Paço 的畫家。",
     "Dirk Stoop, na imagem da página 1, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 4, ela voltou ao trabalho depois das festas e viu a Copinha na televisão. Na terça, 5, ela acompanhou a posse do presidente de manhã e, à noite, o Porto × Benfica de Leiria. Na quarta, 6, ela desmontou a árvore de Natal e comeu bolo de reis com a família. Na sexta, 8, ela votou nas Casas de Vidro do BBB. No sábado, 9, ela vai ver a final da Taça da Liga.", 15.5, lh=1.3, split=False)
f.ex("A2", "選擇", "B", "Marina 住在 Recife。",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "選擇", "B", "星期二5日，她看了就職典禮和 Porto × Benfica。",
     "Na terça, 5, Marina... A. viajou de avião · B. viu a posse e o jogo · C. foi à escola", size=14.5, gap=0)
f.ex("A2", "選擇", "A", "星期三6日，她收了聖誕樹。",
     "Na quarta, 6, Marina... A. desmontou a árvore · B. foi ao cinema · C. correu uma maratona", size=14.5, gap=0)
f.ex("A2", "選擇", "A", "星期五8日，她投了 BBB 玻璃屋的票。",
     "Na sexta, 8, Marina... A. votou nas Casas de Vidro · B. foi a Leiria · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "造句", "As aulas voltam na segunda.", "主詞 + 動詞 + 時間",
     "as aulas / voltam / na segunda → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "A posse é na terça, 5.", "主詞 + 動詞 + 時間",
     "a posse / é / na terça, 5 → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O bolo-rei tem uma fava.", "主詞 + 動詞 + 受詞",
     "o bolo-rei / tem / uma fava → ___", instr="造句", size=14.5, gap=0)
f.ex("B1", "造句", "O mercado abre na segunda.", "主詞 + 動詞 + 時間",
     "o mercado / abre / na segunda → ___", instr="造句", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "改寫", "As aulas voltaram na segunda.", "過去式裡，「voltam」變成「voltaram」。",
     "As aulas voltam na segunda. → No passado: ___", instr="改寫句子", size=14.5, gap=0)
f.ex("B1", "改寫", "«Jumanji» vai estrear na quinta.", "近未來用「vai + 不定式」。",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="改寫句子", size=14.5, gap=0)
f.ex("B1", "改寫", "O Famalicão eliminou o Braga.", "過去式裡，「elimina」變成「eliminou」。",
     "O Famalicão elimina o Braga. → No passado: ___", instr="改寫句子", size=14.5, gap=0)
f.ex("B2", "改寫", "As aulas voltarão em fevereiro.", "未來式裡，「voltam」變成「voltarão」。",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="改寫句子", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["o recomeço", "a posse", "a fava", "o rumor"],
            ["o início oficial de um cargo",
             "começar outra vez, depois da pausa",
             "a notícia ainda sem confirmação",
             "o feijão seco escondido no bolo-rei"],
            ["b", "a", "d", "c"],
            ["recomeço = 假期過後重新開始（b）", "posse = 正式就職（a）", "fava = 藏在國王蛋糕裡的乾蠶豆（d）", "rumor = 尚未證實的消息（c）"],
            instr="把詞和定義連起來")
f.head("G　NO RECOMEÇO", 22, OLIVE, 5)
f.ex("B1", "填空", "A", "「Bom recomeço」是本週的問候語。",
     "— Bom ___! (A. recomeço · B. feriado)", size=14.5, gap=0)
f.ex("B1", "填空", "A", "星期一4日開學。",
     "— As aulas voltam na ___? (A. segunda, 4 · B. sexta, 1º)", size=14.5, gap=0)
f.ex("B1", "填空", "A", "就職在1月5日。",
     "— A posse é no dia ___? (A. 5 de janeiro · B. 1º de janeiro)", size=14.5, gap=0)
f.ex("B1", "填空", "A", "準決賽門票16至26歐元，決賽門票21歐元起。",
     "— Os bilhetes das meias-finais custam de ___ euros? (A. 16 a 26 · B. 100 a 200)", size=14.5, gap=0)
f.ex("B1", "填空", "A", "「Obrigado」= 謝謝。",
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
f.bridge(f"開放式寫作題（沒有唯一答案）；範文共{NWORDS}個詞，見下方。")
f.ex("B1", "寫作", "範文在上方", f"範文在上方（{NWORDS}個詞）",
     "«O meu recomeço de janeiro» ou «A minha volta às aulas». Escreva 80–100 palavras: um cartão para um amigo, contando a sua semana (a escola ou o trabalho, a festa, os planos).", instr="寫作", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "1927至1933年間里約的 Copacabana：一月，海灘迎來巴西的暑假。",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　全部答案，依版次排列——找你的題號", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每題附一句簡短講解。✓ 標記開放式寫作題。", 19.5, "sans", False, GREY, anchor="end")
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
