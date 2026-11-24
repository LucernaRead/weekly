# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-de/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Sprachfokus", "Lucerna", "语言聚焦　三个级别，三个主题　Drei Stufen, drei Themen")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　Winterwörter", 24)
a.para("Wörter für diese Woche: 寒潮 (háncháo, ein Kälteeinbruch), 降温 (jiàngwēn, (von der Temperatur) fallen), 偏高 (piāngāo, über dem Normalwert), 偏低 (piāndī, unter dem Normalwert), 略 (lüè, ein bisschen, ein wenig).", 21.5)
a.glossline("Zählwörter zählen weiter: 一股冷空气 (eine Kaltluftmasse), 一场雪 (ein Schneefall), 一件厚外套 (ein dicker Mantel).")
a.ex("A2", "完成句子", "股", "一股冷空气 — eine Kaltluftmasse.",
     "一___冷空气来了，气温降下来了。", instr="Ergänzen", size=20, gap=10)
a.ex("A2", "单选", "B", "寒潮 heißt Kältewelle.",
     "「寒潮」是什么意思？ A. 天气很热 · B. 很冷的空气来了，气温一下子降下来 · C. 下雨", size=20, gap=10)
a.ex("A2", "完成句子", "偏低", "1–3℃ unter dem Normalwert.",
     "华北北部、东北气温___1到3℃。", instr="Ergänzen", size=20, gap=10)
a.ex("A2", "单选", "C", "Ein Schneefall nimmt 场, nicht 股 oder 座.",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("Noch eine zum Üben: 「家里有暖气吗？」 (Läuft die Heizung zu Hause?) Wenn der Winter kommt, frag erst, dann zieh einen Mantel an.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Zeit & Daten", 24)
b.para("Chinesisch nennt Zeiten groß → klein: Jahr, Monat, Tag, Wochentag, Tageszeit, Stunde. Beispiele aus dieser Ausgabe: 「12月1日星期二」 (Di, 1. Dez.), 「12月5日星期六」 (Sa, 5. Dez.), 「12月6日星期日」 (So, 6. Dez.), 「12月7日星期一」 (Mo, 7. Dez.). Die größte Einheit zuerst, nichts durcheinander.", 21.5)
b.glossline("So wird aus dem englischen «Saturday, Dec 5» der 12月5日星期六.")
b.ex("B1", "单选", "A", "Der 1. Dez. ist ein Dienstag — 星期二.",
     "「12月1日」是星期几？ A. 星期二 · B. 星期一 · C. 星期六", size=20, gap=10)
b.ex("B1", "完成句子", "六", "《西游记之真假美猴王》 läuft am Samstag, 5. Dez., an.",
     "《西游记之真假美猴王》在12月5日星期___上映。", instr="Ergänzen", size=20, gap=10)
b.ex("B1", "单选", "A", "Groß → klein: 6. Dez., Sonntag.",
     "哪个顺序对？ A. 12月6日星期日 · B. 星期日12月6日 · C. 星期日 CBA 12月6日", size=20, gap=10)
b.ex("B1", "完成句子", "7", "Großer Schnee ist am 7. Dez.",
     "大雪在12月___日星期一。", instr="Ergänzen", size=20, gap=10)
b.para("Noch zwei Wörter: 凌晨 (língchén) sind die frühen Stunden nach Mitternacht, vor der Morgendämmerung; 傍晚 (bàngwǎn) ist die kurze Zeit kurz vor Einbruch der Dunkelheit.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　Prognose/Fakten", 24)
c.para("Wenn eine Meldung eine Behauptung (说法) enthält, trenne drei Arten von Sätzen: Behauptungen (说法), Daten (数据) und Vorhersagen (预报). Seite 6 ist das Beispiel: 「降温4到6℃」 ist eine Vorhersage des Wetteramts: erwartet, noch nicht gezählt — während der Kohlevorrat von 2.1亿吨 gemeldete Daten sind, schon gezählt, kein Ratespiel.", 21.5)
c.glossline("Frag bei jeder Zahl: Wessen Zahl ist das, und wann wurde sie gemessen?")
c.ex("B2", "单选", "C", "Eine Vorhersage des Wetteramts.",
     "「12月3日到6日偏低1到3℃」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — eine Vorhersage, noch keine Tatsache.",
     "「26到28日要降温」是___，还没发生。", instr="Ergänzen", size=20, gap=10)
c.ex("B2", "单选", "B", "Erst die Daten und die Quelle; die Schlagzeile zuletzt.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — gemessene Zahlen, keine Behauptungen.",
     "读新闻的时候，先看___，再看说法。", instr="Ergänzen", size=20, gap=10)
c.para("Probier es selbst: Im Kalenderkasten auf Seite 1 ist 「12月1日」 ein Datum — Daten. Die Wörter in einer Werbung sind Behauptungen. Kannst du sie unterscheiden?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去打疫苗」", "→ 「他开心地去打疫苗。」", "地 (de) markiert, wie etwas getan wird."),
    ("「雪下的很大」", "→ 「雪下得很大。」", "得 (de) verbindet Verb + Grad: 下得大."),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "Ordnung: Zahl + Zählwort + Substantiv."),
    ("「寒潮来了，天气更热了」", "→ 「寒潮来了，天气更冷了。」", "Ein Kälteeinbruch bringt Kälte, keine Wärme: auf den Sinn achten."),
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
wt = "「一边看预报，一边加衣服。」Das Muster 一边…一边… drückt zwei Dinge gleichzeitig aus."
wcn = "Muster: 一边 … 一边 … — während man X tut, tut man auch Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Satzmuster", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月1日，我打印了四六级准考证。12月5日，我想去看《西游记之真假美猴王》。12月6日晚上，我要看辽宁对广东的比赛。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.5曾预告本期（VOL.6）刊登真实来信和最佳作文；截至11月23日截稿，仍未收到，继续征集，顺延至VOL.7。延期不是取消。Anmerkung der Redaktion: VOL.5 versprach echte Briefe in VOL.6; bis zum 23. Nov. kam keiner an. Verschoben, nicht abgesagt — übertragen auf VOL.7."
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
              "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Sätze der Woche (wörtlich, aus den Artikeln dieser Ausgabe)", 27, "sans", True, OLIVE)
quotes = [
    ("「冬天到底冷不冷」", "Ist der Winter kalt, oder nicht?", "S. 1"),
    ("「冷一阵、暖一阵」", "Mal kalt, mal warm.", "S. 1"),
    ("「小到中雪为主」", "Meist leichter bis mäßiger Schnee.", "S. 1"),
    ("「先打疫苗，再出门」", "Erst impfen, dann rausgehen.", "S. 2"),
    ("「大圣回来了」", "Der Affenkönig ist zurück.", "S. 3"),
    ("「辽宁打广东」", "Liaoning spielt gegen Guangdong.", "S. 4"),
    ("「总体偏暖」", "Insgesamt wärmer als normal.", "S. 6"),
    ("「先看预报，再加衣服」", "Erst die Vorhersage prüfen, dann eine Jacke anziehen.", "S. 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　Nächste Woche (VOL.7)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.7：大雪过了，四六级考完了，冬天怎么过？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
