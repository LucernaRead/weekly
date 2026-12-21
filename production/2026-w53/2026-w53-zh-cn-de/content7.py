# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-de/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Sprachfokus", "Lucerna", "语言聚焦　三个级别，三个主题　Drei Stufen, drei Themen")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　跨年的量词　Zählwörter", 24)
a.para("Wörter zum Jahreswechsel brauchen Zählwörter: 一张车票 (eine Zugkarte), 一班火车 (ein Zug), 一场晚会 (eine Gala), 一座山 (ein Berg). Das Zählwort zeigt die Form.", 21.5)
a.glossline("Sag es: 我买了一张车票，跨年夜看一场晚会。")
a.ex("A2", "单选", "B", "Eine Zugkarte nimmt 张.", "哪个说法对？ A. 一座车票 · B. 一张车票 · C. 一场车票", size=20, gap=10)
a.ex("A2", "完成句子", "场", "Eine Gala nimmt 场.", "跨年夜看一___晚会。", instr="Ausfüllen", size=20, gap=10)
a.ex("A2", "单选", "C", "Ein Berg nimmt 座.", "哪个说法对？ A. 一张山 · B. 一班山 · C. 一座山", size=20, gap=10)
a.ex("A2", "完成句子", "车票", "Eine Zugkarte.", "12月17日，我抢到一张___。", instr="Ausfüllen", size=20, gap=10)
a.para("Noch eins: 一班火车，一架飞机。去北方还是去南方，先买票。", 21.5)
a.para("Übe: 一张车票、一班火车、一场晚会、一座山。 Sprich jedes laut und bilde dann einen Satz: 元旦我爬一座山。", 21.5)
a.para("Reisewörter: 车票 chēpiào, 候补 hòubǔ, 返程 fǎnchéng. Welches brauchst du zuerst? Schreib einen Satz: 我需要……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　先…再…　Zuerst, dann", 24)
b.para("Das Muster 先…再… heißt: zuerst das eine, dann das andere: 先锁房，再抢票。 先看口径，再看数字。 Die Reihenfolge zählt: zuerst, dann.", 21.5)
b.glossline("Auch: 请四天假，休九天 — vier Urlaubstage, neun freie Tage.")
b.ex("B1", "单选", "A", "Zuerst das Zimmer buchen, dann die Karte.", "“先锁房，再抢票”是什么意思？ A. 先订房，后抢票 · B. 先抢票，后订房 · C. 不订房也不抢票", size=20, gap=10)
b.ex("B1", "完成句子", "再", "Zuerst die Berechnungsgrundlage, dann die Zahlen.", "先看口径，___看数字。", instr="Ausfüllen", size=20, gap=10)
b.ex("B1", "单选", "B", "Urlaubstage an Feiertage hängen.", "“拼假”是什么意思？ A. 请假去拼图 · B. 把年假和假期拼在一起 · C. 不请假", size=20, gap=10)
b.ex("B1", "完成句子", "拼假", "Urlaubstage an Feiertage hängen.", "请四天年假连休九天，叫___。", instr="Ausfüllen", size=20, gap=10)
b.para("Probier es: 先买票，再出发。先登高，再看球。", 21.5)
b.para("Mehr Übung: 先倒数，再说新年快乐。先返程，再返岗。 Bilde zwei Sätze mit 先…再… über deine Woche.", 21.5)
b.para("Sag es zum Reisen: 票越难买，越要早买。房越难订，越要先锁房。 Jetzt du: bilde einen Satz über Silvester.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　词元与爱你老己　Jahresbild", 24)
c.para("Zwei Wörter erzählen das Jahr: 词元 (Token, wie KI Text liest) und 爱你老己 (liebe dich selbst). Ein Wort schaut auf Maschinen, eins auf dich selbst. 年度词是这一年的一张快照 (eine Momentaufnahme des Jahres)。", 21.5)
c.glossline("Frag bei jedem Jahreswort: Wer hat es gewählt, und wie?")
c.ex("B2", "单选", "C", "Token, die Einheit, die KI liest.", "“词元”强调什么？ A. 歌词 · B. 词典 · C. AI读文本的单位", size=20, gap=10)
c.ex("B2", "完成句子", "智", "Zhi, Schriftzeichen des Jahres.", "国内年度字是“___”。", instr="Ausfüllen", size=20, gap=10)
c.ex("B2", "单选", "A", "Liebe dich selbst.", "“爱你老己”是什么？ A. 年末对自己说的话 · B. 一首歌 · C. 一部电影", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "Eine Momentaufnahme des Jahres.", "第7版说：年度词是这一年的一张___。", instr="Ausfüllen", size=20, gap=10)
c.para("Probier es selbst: 你的2026年度字是什么？用中文写一句。", 21.5)
c.para("Noch ein Wort: 超级周末 (chāojí zhōumò) — ein Super-Wochenende. 这个周末太满了，真是超级周末。 Benutze es mit Freunden, nicht in formellen Texten.", 21.5)
c.para("Überleg: Welches Wort lebt nächstes Jahr noch — 词元， 爱你老己 oder 超级周末？ Schreib deine Antwort auf Chinesisch, mit Begründung: 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「元旦放假7天。」", "→ 「元旦放假3天，无调休。」", "Neujahr: drei Tage, 1. bis 3. Januar."),
    ("「预订热度就是客流。」", "→ 「预订热度不是实际客流。」", "Buchungsinteresse ist kein Passagieraufkommen."),
    ("「超过225%比10%大，所以同程更热。」", "→ 「口径不同，不能直接比。」", "Verschiedene Berechnungsgrundlagen lassen sich nicht direkt vergleichen."),
    ("「跨年晚会嘉宾看网传名单。」", "→ 「嘉宾名单要等官宣。」", "Auf die offizielle Bekanntgabe warten."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　Fehlerklinik", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「先锁房，再抢票。」先…再…：先做一件，再做下一件。"
wcn = "Muster: 先 … 再 … — zuerst …, dann …."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Satzmuster", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月31日跨年夜，我和朋友看晚会，一起倒数。1月1日元旦，我去登高。我的2026年度字是“行”。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月21日，仍未收到，顺延至VOL.11。延期不是取消（TO-FILL-7，到期2027-01-04）。 Anmerkung der Redaktion: bis zum 21. Dezember keine echten Briefe. Auf VOL.11 verschoben, nicht abgesagt."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Leserecke", 23, "sans", True, OLIVE)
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
p.text(MX, fy + 24, "本周金句　Sätze der Woche (wörtlich, aus den Artikeln dieser Ausgabe)", 27, "sans", True, OLIVE)
quotes = [
    ("「南北两头热」", "Heiß an beiden Enden, Norden und Süden.", "S. 1"),
    ("「请四天假，休九天」", "Vier Urlaubstage, neun freie Tage.", "S. 2"),
    ("「先锁房，再抢票」", "Zuerst das Zimmer buchen, dann die Karte.", "S. 3"),
    ("「新年第一天，先爬一座山」", "An Neujahr zuerst auf einen Berg steigen.", "S. 4"),
    ("「年末忙了一年，先爱自己」", "Nach einem vollen Jahr zuerst dich selbst lieben.", "S. 5"),
    ("「先看口径，再看数字」", "Zuerst die Berechnungsgrundlage prüfen, dann die Zahlen.", "S. 6"),
    ("「预订热度不是实际客流」", "Buchungsinteresse ist kein Passagieraufkommen.", "S. 6"),
    ("「假期不长，拼假的人把假期拼长了」", "Die Feiertage sind kurz; Urlaub macht sie lang.", "S. 1"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　Nächste Woche (VOL.11)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.11：1月4日返岗，1月5日小寒、哈尔滨国际冰雪节开幕，春节档慢慢热起来，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
