# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-it/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Focus sulla lingua", "Lucerna", "语言聚焦　三个级别，三个主题　Tre livelli, tre temi")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　跨年的量词　Classificatori", 24)
a.para("Le parole di Capodanno vogliono i classificatori: 一张车票 (un biglietto del treno), 一班火车 (un treno), 一场晚会 (un galà), 一座山 (una montagna). Il classificatore dice la forma.", 21.5)
a.glossline("Dillo: 我买了一张车票，跨年夜看一场晚会。")
a.ex("A2", "单选", "B", "Per il biglietto del treno si usa 张.", "哪个说法对？ A. 一座车票 · B. 一张车票 · C. 一场车票", size=20, gap=10)
a.ex("A2", "完成句子", "场", "Per il galà si usa 场.", "跨年夜看一___晚会。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "C", "Per la montagna si usa 座.", "哪个说法对？ A. 一张山 · B. 一班山 · C. 一座山", size=20, gap=10)
a.ex("A2", "完成句子", "车票", "Un biglietto del treno.", "12月17日，我抢到一张___。", instr="Completa", size=20, gap=10)
a.para("Ancora: 一班火车，一架飞机。去北方还是去南方，先买票。", 21.5)
a.para("Pratica: 一张车票、一班火车、一场晚会、一座山。 Dille ad alta voce, poi fai una frase: 元旦我爬一座山。", 21.5)
a.para("Parole di viaggio: 车票 chēpiào, 候补 hòubǔ, 返程 fǎnchéng. Quale ti serve per prima? Scrivi una frase: 我需要……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　先…再…　Prima… poi…", 24)
b.para("La struttura 先…再… vuol dire prima una cosa, poi un'altra: 先锁房，再抢票。 先看口径，再看数字。 L'ordine conta: prima, poi.", 21.5)
b.glossline("Anche: 请四天假，休九天 — quattro giorni di ferie, nove giorni liberi.")
b.ex("B1", "单选", "A", "Prima la stanza, poi il biglietto.", "“先锁房，再抢票”是什么意思？ A. 先订房，后抢票 · B. 先抢票，后订房 · C. 不订房也不抢票", size=20, gap=10)
b.ex("B1", "完成句子", "再", "Prima la base di calcolo, poi i numeri.", "先看口径，___看数字。", instr="Completa", size=20, gap=10)
b.ex("B1", "单选", "B", "Attaccare le ferie annuali a una festa.", "“拼假”是什么意思？ A. 请假去拼图 · B. 把年假和假期拼在一起 · C. 不请假", size=20, gap=10)
b.ex("B1", "完成句子", "拼假", "Attaccare le ferie annuali a una festa.", "请四天年假连休九天，叫___。", instr="Completa", size=20, gap=10)
b.para("Prova: 先买票，再出发。先登高，再看球。", 21.5)
b.para("Altra pratica: 先倒数，再说新年快乐。先返程，再返岗。 Fai due frasi con 先…再… sulla tua settimana.", 21.5)
b.para("Dillo sul viaggio: 票越难买，越要早买。房越难订，越要先锁房。 Tocca a te: fai una frase sulla vigilia di Capodanno.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　词元与爱你老己　Istantanea", 24)
c.para("Due parole raccontano l'anno: 词元 (token, come l'IA legge il testo) e 爱你老己 (amati). Una guarda le macchine, l'altra guarda te. 年度词是这一年的一张快照 (un'istantanea dell'anno)。", 21.5)
c.glossline("Di ogni parola dell'anno chiedi: chi l'ha scelta, e come?")
c.ex("B2", "单选", "C", "Token, l'unità che legge l'IA.", "“词元”强调什么？ A. 歌词 · B. 词典 · C. AI读文本的单位", size=20, gap=10)
c.ex("B2", "完成句子", "智", "Zhi, carattere dell'anno.", "国内年度字是“___”。", instr="Completa", size=20, gap=10)
c.ex("B2", "单选", "A", "Amati.", "“爱你老己”是什么？ A. 年末对自己说的话 · B. 一首歌 · C. 一部电影", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "Un'istantanea dell'anno.", "第7版说：年度词是这一年的一张___。", instr="Completa", size=20, gap=10)
c.para("Prova tu: 你的2026年度字是什么？用中文写一句。", 21.5)
c.para("Ancora una parola: 超级周末 (chāojí zhōumò) — un super fine settimana. 这个周末太满了，真是超级周末。 Usala con gli amici, non nella scrittura formale.", 21.5)
c.para("Pensa: quale parola vivrà ancora l'anno prossimo — 词元， 爱你老己， o 超级周末？ Scrivi la risposta in cinese, con un motivo: 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「元旦放假7天。」", "→ 「元旦放假3天，无调休。」", "Capodanno: tre giorni, 1-3 gen."),
    ("「预订热度就是客流。」", "→ 「预订热度不是实际客流。」", "Il calore delle prenotazioni non è flusso di passeggeri."),
    ("「超过225%比10%大，所以同程更热。」", "→ 「口径不同，不能直接比。」", "Basi diverse non si confrontano direttamente."),
    ("「跨年晚会嘉宾看网传名单。」", "→ 「嘉宾名单要等官宣。」", "Aspetta l'annuncio ufficiale."),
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
wt = "「先锁房，再抢票。」先…再…：先做一件，再做下一件。"
wcn = "Struttura: 先 … 再 … — prima …, poi …."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Struttura della frase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月31日跨年夜，我和朋友看晚会，一起倒数。1月1日元旦，我去登高。我的2026年度字是“行”。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月21日，仍未收到，顺延至VOL.11。延期不是取消（TO-FILL-7，到期2027-01-04）。 Nota della redazione: nessuna lettera vera entro il 21 dic. Rimandata al VOL.11, non annullata."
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
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写年度字，先从一笔一画开始。", "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Frasi della settimana (testuali, da questo numero)", 27, "sans", True, OLIVE)
quotes = [
    ("「南北两头热」", "Caldo alle due estremità, nord e sud.", "pag. 1"),
    ("「请四天假，休九天」", "Quattro giorni di ferie, nove liberi.", "pag. 2"),
    ("「先锁房，再抢票」", "Prima la stanza, poi il biglietto.", "pag. 3"),
    ("「新年第一天，先爬一座山」", "Il giorno di Capodanno, prima sali su una montagna.", "pag. 4"),
    ("「年末忙了一年，先爱自己」", "Dopo un anno pieno, prima amati.", "pag. 5"),
    ("「先看口径，再看数字」", "Prima la base di calcolo, poi i numeri.", "pag. 6"),
    ("「预订热度不是实际客流」", "Il calore delle prenotazioni non è flusso di passeggeri.", "pag. 6"),
    ("「假期不长，拼假的人把假期拼长了」", "La festa è breve; le ferie la allungano.", "pag. 1"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　La prossima settimana (VOL.11)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.11：1月4日返岗，1月5日小寒、哈尔滨国际冰雪节开幕，春节档慢慢热起来，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
