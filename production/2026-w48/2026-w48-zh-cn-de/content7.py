# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-de/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Sprachfokus", "Lucerna", "语言聚焦　三个级别，三个主题　Drei Stufen, drei Themen")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冠军与供暖　Meister & Heizung", 24)
a.para("Wörter für diese Woche: 冠军 (guànjūn, der Meister), 亚军 (yàjūn, der Zweite), 供暖 (gōngnuǎn, die Zentralheizung), 暖气 (nuǎnqì, die Heizung, ein Heizkörper), 寒潮 (háncháo, ein Kälteeinbruch), 保暖 (bǎonuǎn, sich warm halten).", 21.5)
a.glossline("Zählwörter zählen weiter: 一座奖杯 (ein Pokal), 一股冷空气 (eine Kaltluftmasse), 一件厚外套 (ein dicker Mantel).")
a.ex("A2", "完成句子", "座", "奖杯 braucht das Zählwort 座 zuò.",
     "BLG捧起了___奖杯。", instr="Ergänzen", size=20, gap=10)
a.ex("A2", "单选", "A", "冠军 heißt der Meister, der Sieger.",
     "「冠军」是什么意思？ A. 比赛里第一名 · B. 比赛里第二名 · C. 练习赛", size=20, gap=10)
a.ex("A2", "完成句子", "冠军", "guànjūn — der Meister; BLG gewann ihn am 15. Nov.",
     "11月15日，BLG拿了___。", instr="Ergänzen", size=20, gap=10)
a.ex("A2", "单选", "A", "Ein dicker Mantel braucht 件, nicht 座 oder 股.",
     "哪个说法对？ A. 一件厚外套 · B. 一座厚外套 · C. 一股厚外套", size=20, gap=10)
a.para("Noch eine zum Üben: 「家里有暖气吗？」 (Läuft die Heizung zu Hause?) Wenn der Winter kommt, frag erst, dann zieh einen Mantel an.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Zeit & Daten", 24)
b.para("Chinesisch nennt Zeiten groß → klein: Jahr, Monat, Tag, Wochentag, Tageszeit, Stunde. Beispiele aus dieser Ausgabe: 「11月27日星期五」 (Fr., 27. Nov.), 「11月28日星期六」 (Sa., 28. Nov.), 「11月29日星期日」 (So., 29. Nov.). Die größte Einheit zuerst, nichts durcheinander.", 21.5)
b.glossline("Aus dem englischen „Friday, Nov 27“ wird also 11月27日星期五.")
b.ex("B1", "单选", "A", "Der 27. Nov. ist ein Freitag — 星期五.",
     "「11月27日」是星期几？ A. 星期五 · B. 星期六 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "五", "Black Friday ist am Freitag, 27. Nov.",
     "黑五在11月27日星期___。", instr="Ergänzen", size=20, gap=10)
b.ex("B1", "单选", "A", "Reihenfolge groß → klein: 27. Nov., Freitag.",
     "哪个顺序对？ A. 11月27日星期五 · B. 星期五11月27日 · C. 星期五黑五11月27日", size=20, gap=10)
b.ex("B1", "完成句子", "29", "Die Opernwoche schließt am 29. Nov.",
     "粤剧周闭幕在11月___日。", instr="Ergänzen", size=20, gap=10)
b.para("Noch zwei Wörter: 凌晨 (língchén) sind die frühen Stunden nach Mitternacht, vor der Morgendämmerung; 傍晚 (bàngwǎn) ist die kurze Zeit kurz vor Einbruch der Dunkelheit.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　读新闻　Nachrichten lesen", 24)
c.para("Wenn eine Meldung eine Behauptung (说法) enthält, trenne drei Arten von Sätzen: Behauptungen (说法), Daten (数据) und Vorhersagen (预报). Seite 6 ist das Beispiel: 「降温6到10℃」 ist eine Vorhersage des Wetteramts: erwartet, noch nicht gezählt — während der Kohlevorrat von 2.1亿吨 gemeldete Daten sind, schon gezählt, kein Ratespiel.", 21.5)
c.glossline("Frag bei jeder Zahl: Wessen Zahl ist das, und wann wurde sie gemessen?")
c.ex("B2", "单选", "B", "「降温6到10℃」 ist eine Vorhersage des Wetteramts.",
     "「降温6到10℃」在第6版里是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — gemessene Zahlen, keine Behauptungen.",
     "读新闻的时候，先看___，再看说法。", instr="Ergänzen", size=20, gap=10)
c.ex("B2", "单选", "B", "Erst die Daten und die Quelle; die Schlagzeile zuletzt.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — eine Vorhersage, noch keine Tatsache.",
     "「两股冷空气要来了」是___，还没发生。", instr="Ergänzen", size=20, gap=10)
c.para("Probier es selbst: Im Kalenderkasten auf Seite 1 ist 「11月27日」 ein Datum — Daten. Die Worte in einer Anzeige sind Behauptungen. Kannst du sie auseinanderhalten?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去开暖气」", "→ 「他开心地去开暖气。」", "地 (de) zeigt, wie eine Handlung ausgeführt wird."),
    ("「暖气来的很快」", "→ 「暖气来得很快。」", "得 (de) verbindet Verb + Grad: 来得快."),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "Reihenfolge: Zahl + Zählwort + Substantiv."),
    ("「黑五在星期五11月27日」", "→ 「黑五在11月27日，星期五。」", "Zeiten gehen groß → klein: Wochentag zuletzt."),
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
wt = "「先看预报，再加衣服。」Die Struktur 先…再… gibt die Reihenfolge der Handlungen an."
wcn = "Rahmen: 先 … 再 … — erst X, dann Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Satzmuster", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。11月15日凌晨3点，我早起看了S16总决赛，BLG 3比1赢了GEN，真好看！11月27日黑五，我想买一件厚外套。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.4曾预告本期刊登真实来信和最佳作文；截至11月16日截稿，仍未收到，继续征集。延期不是取消。Anmerkung der Redaktion: VOL.4 versprach echte Briefe in VOL.5; bis zum 16. Nov. kam keiner an. Verschoben, nicht abgesagt."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Leserecke", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- P7 image (brush) below the letters box ----
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 130)
cy7 = caption(p, bx, iy7 + 130, CW, "毛笔（资料图）。写中文，先从一笔一画开始。",
              "Foto: Mx. Granger — CC0 (Wikimedia Commons)")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Sätze der Woche (wörtlich, aus den Artikeln dieser Ausgabe)", 27, "sans", True, OLIVE)
quotes = [
    ("「BLG是冠军」", "BLG ist der Meister.", "S. 4"),
    ("「供暖来了」", "Die Heizung läuft.", "S. 2"),
    ("「粤剧唱了二十四天」", "Die Oper sang vierundzwanzig Tage lang.", "S. 3"),
    ("「让一追三」", "Eins verloren, dann drei gewonnen.", "S. 1"),
    ("「黑五买进口货」", "Black Friday ist für Importe da.", "S. 5"),
    ("「先看数据，再看广告」", "Erst die Daten, dann die Werbung.", "S. 6"),
    ("「先打开看一看，再确认收货」", "Erst öffnen und prüfen, dann bestätigen.", "S. 5"),
    ("「冬天怎么过」", "Wie man den Winter verbringt.", "S. 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 120
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 120 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　Nächste Woche (VOL.6)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.6：冬天更冷了，雪下得大不大？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
