# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-it/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Focus lingua", "Lucerna", "语言聚焦　三个级别，三个主题　Tre livelli, tre temi")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　本周的量词　Classificatori", 24)
a.para("Questa settimana servono i classificatori: 一场球赛 (una partita), 一届冰雪节 (un'edizione di festival), 一份年货 (un set di prodotti di Capodanno), 一碗腊八粥 (una ciotola di zuppa di Laba).", 21.5)
a.glossline("Dillo: 我看了一场球赛，买了一份年货。")
a.ex("A2", "单选", "B", "Una partita prende 场.", "哪个说法对？ A. 一座球赛 · B. 一场球赛 · C. 一碗球赛", size=20, gap=10)
a.ex("A2", "完成句子", "届", "Un'edizione di festival prende 届.", "今年是第43___冰雪节。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "C", "Una ciotola di zuppa prende 碗.", "哪个说法对？ A. 一场腊八粥 · B. 一届腊八粥 · C. 一碗腊八粥", size=20, gap=10)
a.ex("A2", "完成句子", "年货", "Prodotti di Capodanno.", "过年以前，我买了一份___。", instr="Completa", size=20, gap=10)
a.para("Ancora uno: 一张车票，一班火车。回家还是留下来，先买票。", 21.5)
a.para("Prova: 一场球赛、一届冰雪节、一份年货、一碗腊八粥。 Dillo ad alta voce, poi fai una frase: 我买了一份年货。", 21.5)
a.para("Parole della settimana: 年货 niánhuò, 小寒 xiǎohán, 腊月 làyuè. Quale ti serve prima? Scrivi una frase: 我需要……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　先…再…　Prima, poi", 24)
b.para("La struttura 先…再… significa prima una cosa, poi un'altra: 先列单，再下单。 先看规则，再看数字。 L'ordine conta: prima, poi.", 21.5)
b.glossline("Anche: 过年以前，先买年货 — comprare i prodotti di Capodanno prima della festa.")
b.ex("B1", "单选", "A", "Prima la lista, poi l'ordine.", "“先列单，再下单”是什么意思？ A. 先列单，后下单 · B. 先下单，后列单 · C. 不列单也不下单", size=20, gap=10)
b.ex("B1", "完成句子", "再", "Prima le regole, poi le cifre.", "先看规则，___看数字。", instr="Completa", size=20, gap=10)
b.ex("B1", "单选", "B", "Prodotti comprati per il Capodanno.", "“年货”是什么意思？ A. 年轻人的货 · B. 过年以前买的东西 · C. 一年的工作", size=20, gap=10)
b.ex("B1", "完成句子", "年货", "Prodotti di Capodanno.", "过年以前买的东西，叫___。", instr="Completa", size=20, gap=10)
b.para("Prova: 先买票，再出发。先保暖，再出门。", 21.5)
b.para("Altra pratica: 先返岗，再买年货。先看排片，再买票。 Fai due frasi con 先…再… sulla tua settimana.", 21.5)
b.para("Dillo sul freddo: 天气越冷，越要穿暖。年货越早买，越不慌。 Tocca a te: fai una frase su questa settimana.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　满减与口径　Leggi le regole", 24)
c.para("Due parole spiegano l'offerta: 满减 (sconto a soglia) e 返利 (rimborso). Una toglie soldi alla cassa; l'altra li restituisce dopo. 规则是价格的一张快照 (un'istantanea del prezzo)。", 21.5)
c.glossline("Chiedi di ogni offerta: qual è la condizione, e qual è il tetto?")
c.ex("B2", "单选", "C", "Risparmi solo se il totale raggiunge la soglia.", "“满减”强调什么？ A. 每件都便宜 · B. 先涨价 · C. 凑满才减", size=20, gap=10)
c.ex("B2", "完成句子", "30", "30 yuan in meno ogni 200.", "每满200元减___元。", instr="Completa", size=20, gap=10)
c.ex("B2", "单选", "A", "Soldi restituiti dopo, non sconto ora.", "“返利”是什么？ A. 买完以后返的钱 · B. 下单时少付的钱 · C. 一首歌", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "Un'istantanea del prezzo.", "第7版说：规则是价格的一张___。", instr="Completa", size=20, gap=10)
c.para("Prova tu: 你买年货先看什么？用中文写一句。", 21.5)
c.para("Ancora una parola: 实付 (shífù) — importo realmente pagato. 满200减30，实付170元。 Usala leggendo una ricevuta.", 21.5)
c.para("Pensa: che cosa conta di più — 满减， 返利 o 实付？ Scrivi la risposta in cinese, con una ragione: 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「小寒是最冷的一天。」", "→ 「小寒冷，还没到最冷。」", "Il Piccolo Freddo è freddo, non il più freddo."),
    ("「满减就是每件都便宜。」", "→ 「满减是凑满才减。」", "Lo sconto a soglia richiede di raggiungere il minimo."),
    ("「返利就是下单时少付。」", "→ 「返利是买完以后返的钱。」", "Un rimborso arriva dopo."),
    ("「年货节都在同一天开售。」", "→ 「平台不同，日期不同。」", "Tmall 7 gen., JD 14 gen."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　Clinica degli errori", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「先列单，再下单。」先…再…：先做一件，再做下一件。"
wcn = "Struttura: 先 … 再 … — prima …, poi …."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Struttura della settimana", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。1月4日返岗，1月5日小寒，我穿了厚外套。周末我想去看冰雪，再买一份年货。我的2027年愿望是“稳”。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月28日，仍未收到，顺延至VOL.12。延期不是取消（TO-FILL-7，到期2027-01-11）。 Nota della redazione: nessuna lettera vera entro il 28 dic. Rimandato al VOL.12, non annullato."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Angolo dei lettori", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 126)
cy7 = caption(p, bx, iy7 + 126, CW, "Un pennello (foto d'archivio). Scrivere il desiderio di Capodanno inizia tratto dopo tratto.", "Foto: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Frasi della settimana (letterali, dagli articoli di questo numero)", 27, "sans", True, OLIVE)
quotes = [
    ("「小寒遇上冰雪节」", "Il Piccolo Freddo incontra il festival del ghiaccio.", "p. 1"),
    ("「过年以前，先买年货」", "Compra i prodotti di Capodanno prima della festa.", "p. 2"),
    ("「明天，会更好」", "Domani andrà meglio.", "p. 3"),
    ("「返岗第一天晚上，球赛先到」", "Ritorno al lavoro, e le partite vengono prima.", "p. 4"),
    ("「先爱自己，再爱世界」", "Ama prima te stesso, poi il mondo.", "p. 5"),
    ("「先看规则，再看数字」", "Controlla prima le regole, poi le cifre.", "p. 6"),
    ("「满减不是直降」", "Lo sconto a soglia non è uno sconto diretto.", "p. 6"),
    ("「北方看冰雪，南方买年货」", "Ghiaccio al nord, prodotti di Capodanno al sud.", "p. 1"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　La prossima settimana (VOL.12)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.12：1月14日京东年货节开售，1月15日腊八喝粥，春运的票一天一天近，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
