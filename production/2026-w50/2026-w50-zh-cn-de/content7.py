# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-de/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Sprachfokus", "Lucerna", "语言聚焦　三个级别，三个主题　Drei Stufen, drei Themen")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　Winterwörter", 24)
a.para("Wörter für diese Woche: 大雪 (dàxuě, Großer Schnee), 降温 (jiàngwēn, von der Temperatur, sinken), 雨夹雪 (yǔjiāxuě, Schneeregen, Regen mit Schnee vermischt), 偏低 (piāndī, unter dem Normalwert).", 21.5)
a.glossline("Zählwörter zählen weiter: 一场雪 (ein Schneefall), 一股冷空气 (eine Kaltluftmasse), 一件厚外套 (ein dicker Mantel).")
a.ex("A2", "完成句子", "股", "一股冷空气 — eine Kaltluftmasse.",
     "一___冷空气来了，气温降下来了。", instr="Ergänzen", size=20, gap=10)
a.ex("A2", "单选", "A", "Ein dicker Mantel — 一件厚外套, ein Zählwort dieser Woche.",
     "冬天出门，要穿什么？ A. 一件厚外套 · B. 一场雪 · C. 一股冷空气", size=20, gap=10)
a.ex("A2", "完成句子", "雨夹雪", "yǔjiāxuě — Schneeregen; im Norden wird Regen zu Schnee oder Schneeregen.",
     "北方雨转雪或者___。", instr="Ergänzen", size=20, gap=10)
a.ex("A2", "单选", "C", "Ein Schneefall nimmt 场, nicht 股 oder 座.",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("Noch eine zum Üben: 「家里有暖气吗？」 (Läuft die Heizung zu Hause?) Wenn der Winter kommt, frag erst, dann zieh einen Mantel an.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Zeit & Daten", 24)
b.para("Im Chinesischen stehen Zeitangaben von groß nach klein: Jahr, Monat, Tag, Wochentag, Tageszeit, Stunde. Beispiele aus dieser Ausgabe: 「12月7日星期一」 (Mo., 7. Dez.), 「12月9日星期三」 (Mi., 9. Dez.), 「12月10日星期四」 (Do., 10. Dez.), 「12月12日星期六」 (Sa., 12. Dez.). Die größte Einheit zuerst, nichts durcheinander.", 21.5)
b.glossline("Aus dem englischen „Saturday, Dec 12“ wird also 12月12日星期六.")
b.ex("B1", "单选", "A", "Der 12. Dezember ist ein Samstag — 星期六.",
     "「12月12日」是星期几？ A. 星期六 · B. 星期五 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "3", "CET-6 läuft 15:00–17:25 Uhr.",
     "四级上午9点到11点20分，六级下午___点到5点25分。", instr="Ergänzen", size=20, gap=10)
b.ex("B1", "单选", "A", "Reihenfolge groß → klein: 12. Dezember, Samstag.",
     "哪个顺序对？ A. 12月12日星期六 · B. 星期六12月12日 · C. 星期六四六级12月12日", size=20, gap=10)
b.ex("B1", "完成句子", "10", "Die Nobelpreise werden am 10. Dezember verliehen.",
     "诺贝尔奖在12月___日星期四颁奖。", instr="Ergänzen", size=20, gap=10)
b.para("Zwei weitere Wörter: 上午 (shàngwǔ) ist der Vormittag, vor dem Mittag; 下午 (xiàwǔ) ist der Nachmittag; 晚上 (wǎnshang) ist der Abend. Am 12. Dezember: 上午考试，下午考试，晚上看电影。", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　Prognose/Fakten", 24)
c.para("Wenn es in einer Meldung um eine Behauptung (说法) geht, unterscheide drei Arten von Sätzen: Behauptungen (说法), Daten (数据) und Vorhersagen (预报). Seite 6 ist das Beispiel: 「12月5日之后要降温」 ist eine Vorhersage des Wetteramts: erwartet, noch nicht gezählt — während der Grippeanteil von 65,0 % gemeldete Daten sind, schon gezählt, keine Vermutung.", 21.5)
c.glossline("Frag bei jeder Zahl: Wessen Zahl ist das, und wann wurde sie gemessen?")
c.ex("B2", "单选", "C", "Eine Vorhersage des Wetteramts.",
     "「12月5日之后要降温」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — eine Vorhersage, erwartet, noch nicht sicher.",
     "「12月9日左右开放下载」是___，还没发生。", instr="Ergänzen", size=20, gap=10)
c.ex("B2", "单选", "B", "Erst die Daten und die Quelle; die Schlagzeile zuletzt.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数字", "shùzì — die Zahlen; erst die Zahlen prüfen, dann die Behauptungen.",
     "读新闻的时候，先看___，再看说法。", instr="Ergänzen", size=20, gap=10)
c.para("Probier es selbst: Im Kalenderkasten auf Seite 1 ist 「12月7日」 ein Datum — Daten. Die Wörter in einer Werbung sind Behauptungen. Kannst du sie unterscheiden?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「我报名了考研，录取了。」", "→ 「我报名了考研，还没录取。」", "报名 (sich anmelden) ist nicht 录取 (aufgenommen werden)."),
    ("「雪场开板了，就是全开了。」", "→ 「开板了，不等于全开了。」", "开板 (Saisoneröffnung) ist nicht 全开 (vollständig geöffnet)."),
    ("「《偷偷藏不住》定档了，就是上映了。」", "→ 「定档了，不等于上映了。」", "定档 (terminiert) ist nicht 上映 (im Kino angelaufen)."),
    ("「他高兴的去考试」", "→ 「他高兴地去考试。」", "地 (de) markiert, wie etwas getan wird."),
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
wt = "「先打准考证，再去考试。」Die Struktur 先…再… macht erst das eine, dann das nächste."
wcn = "Struktur: 先 … 再 … — erst X machen, dann Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Satzmuster", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月7日是大雪，我想吃涮羊肉。12月12日，我要考四级。考完试，我想去看《偷偷藏不住》。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.6曾预告本期（VOL.7）刊登真实来信和最佳作文；截至11月30日截稿，仍未收到，继续征集，顺延至VOL.8。延期不是取消。Anmerkung der Redaktion: VOL.6 versprach echte Briefe in VOL.7; bis zum 30. November kam keiner an. Verschoben, nicht gestrichen — weiter bis VOL.8."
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
    ("「大雪到了，采冰开始了」", "Der Große Schnee ist da, und die Eisernte beginnt.", "S. 1"),
    ("「先暖后冷」", "Erst warm, dann kalt.", "S. 6"),
    ("「得过一次，还会再得」", "Einmal erwischt, kannst du es wieder erwischen.", "S. 2"),
    ("「大圣回来了」", "Der Affenkönig ist zurück.", "S. 3"),
    ("「一周三赛」", "Drei Spiele in einer Woche.", "S. 4"),
    ("「一天三件事」", "Drei Dinge an einem Tag.", "S. 5"),
    ("「总体偏暖」", "Insgesamt wärmer als normal.", "S. 6"),
    ("「先看预报，再加衣服」", "Erst die Vorhersage prüfen, dann eine Jacke anziehen.", "S. 2"),
]
colw = (RIGHT - MX - GUT) // 2
# fix1b: row pitch 110 -> 100. Last-row German ink (baseline fy+66+3*100+70.7)
# then ends ~13px above the teaser rect top (fy+456); at 110 it sat at
# baseline fy+486.7 with ink to ~fy+493, i.e. inside the rect (fix1
# occlusion flag: 'Erst die Vorhersage ...' 81% covered). Teaser py/height
# (fix1 M1) untouched.
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 100
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 110 - 50
p.rect(MX, py, RIGHT - MX, 100, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　Nächste Woche (VOL.8)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 100)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
