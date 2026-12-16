# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-de/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Sprachfokus", "Lucerna", "语言聚焦　三个级别，三个主题　Drei Stufen, drei Themen")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬至的量词　Zählwörter", 24)
a.para("Winterwörter brauchen Zählwörter: 一盘饺子 (ein Teller Jiaozi), 一碗汤圆 (eine Schale Tangyuan), 一个平安果 (ein Friedensapfel), 一张门票 (eine Eintrittskarte). Das Zählwort zeigt die Form.", 21.5)
a.glossline("Sag es: 冬至吃一盘饺子，平安夜送一个平安果。")
a.ex("A2", "单选", "B", "Ein Teller Jiaozi.", "哪个说法对？ A. 一碗饺子皮 · B. 一盘饺子 · C. 一张饺子", size=20, gap=10)
a.ex("A2", "完成句子", "碗", "Eine Schale Tangyuan.", "冬至吃一___汤圆。", instr="Ausfüllen", size=20, gap=10)
a.ex("A2", "单选", "C", "Für eine Eintrittskarte nimmt man 张.", "哪个说法对？ A. 一个门票 · B. 一盘门票 · C. 一张门票", size=20, gap=10)
a.ex("A2", "完成句子", "平安果", "Ein Friedensapfel am Heiligabend.", "平安夜送一个___。", instr="Ausfüllen", size=20, gap=10)
a.para("Noch eins: 数九的“九”是九天。81天以后，春天就不远了。", 21.5)
a.para("Übe: 一盘饺子、一碗汤圆、一个平安果、一张门票。 Sprich jedes laut aus und bilde dann einen Satz: 我买了一张门票。", 21.5)
a.para("Winter-Essenswörter: 饺子 jiǎozi, 汤圆 tāngyuán, 羊肉汤 yángròu tāng. Welches möchtest du zuerst probieren? Schreib einen Satz: 我想吃……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　越…越…　Je …, desto …", 24)
b.para("Das Muster 越…越… heißt je …, desto …: 白天一点一点变长，天气越来越暖和。 AI越方便，亲手做越显认真。 Zwei 越， eine Veränderung.", 21.5)
b.glossline("Auch: ××友好型 (freundlich zu xx) — 老年友好型，儿童友好型。")
b.ex("B1", "单选", "A", "Je bequemer KI ist, desto mehr fällt Handgemachtes auf.", "“AI越方便，亲手做越显认真”是什么意思？ A. AI越方便，手搓越显认真 · B. AI不方便 · C. 亲手做不认真", size=20, gap=10)
b.ex("B1", "完成句子", "越", "Immer wärmer.", "过了冬至，天气___来越暖和。", instr="Ausfüllen", size=20, gap=10)
b.ex("B1", "单选", "B", "Freundlich zu älteren Menschen.", "“老年友好型”是什么意思？ A. 老年人喜欢型 · B. 对老年人友好的 · C. 老年人的朋友", size=20, gap=10)
b.ex("B1", "完成句子", "友好型", "Freundlich zu Kindern.", "对儿童友好的设计，叫儿童___。", instr="Ausfüllen", size=20, gap=10)
b.para("Probier es: 雪越大，冰城越好看。票越难买，越要早买。", 21.5)
b.para("Mehr Übung: 天气越冷，冰城越好看。朋友越多，跨年夜越热闹。 Bilde zwei Sätze mit 越…越… über deine Woche.", 21.5)
b.para("Sag es zum Wetter: 天气越冷，我越想喝热汤。朋友越多，饺子包得越快。 Jetzt du: bilde einen Satz über Dongzhi.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　手搓与大结果　Jahresbild", 24)
c.para("Zwei Modewörter erzählen das Jahr: 手搓 (von Hand gemacht) und 大结果 (kleiner Erfolg, groß genannt). Die Menschen nutzen mehr KI und schätzen Handarbeit und kleine Erfolge mehr. 流行语是这一年的一张快照 (eine Momentaufnahme des Jahres)。", 21.5)
c.glossline("Frag bei jedem Modewort: Wer benutzt es, und woher kommt es?")
c.ex("B2", "单选", "C", "Von Hand gemacht, nicht per KI-Klick.", "“手搓”强调什么？ A. 速度快 · B. 价格低 · C. 亲手打磨", size=20, gap=10)
c.ex("B2", "完成句子", "大结果", "Ein kleiner Erfolg, groß genannt.", "把小收获也叫___。", instr="Ausfüllen", size=20, gap=10)
c.ex("B2", "单选", "A", "Eine Person arbeitet mit KI.", "“一人公司”是什么？ A. 一个人借助AI做事 · B. 一家大公司 · C. 一个人的办公室", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "Eine Momentaufnahme des Jahres.", "第7版说：流行语是这一年的一张___。", instr="Ausfüllen", size=20, gap=10)
c.para("Probier es selbst: 你今年的大结果是什么？用中文写一句。", 21.5)
c.para("Noch ein Wort: 夯爆了 (hāngbào le) — durch die Decke gehen, viral werden. 这部电影夯爆了，到处都在说。 Benutze es mit Freunden, nicht in formellen Texten.", 21.5)
c.para("Denk nach: Welches Modewort lebt nächstes Jahr noch — 手搓， 大结果 oder 一人公司？ Schreib deine Antwort auf Chinesisch, mit Begründung: 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「冬至是12月21日。」", "→ 「今年冬至是12月22日星期二。」", "Dongzhi dieses Jahr: 22. Dezember."),
    ("「圣诞节放假。」", "→ 「大陆圣诞节不是法定假日。」", "Weihnachten: kein gesetzlicher Feiertag auf dem Festland."),
    ("「冰雪大世界12月24日开园。」", "→ 「12月16日10时开园，24日起票价328元。」", "16. Dezember, 10 Uhr eröffnet; 298 Yuan bis einschließlich 23. Dezember, 328 ab dem 24. Dezember."),
    ("「练习预算就是真实价格。」", "→ 「练习数据不是真实价格。」", "Übungsdaten ≠ echte Preise."),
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
wt = "「AI越方便，亲手做越显认真。」越…越…：一个变，另一个也跟着变。"
wcn = "Muster: 越 … 越 … — je …, desto …."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Satzmuster", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小梅。12月22日冬至，我和妈妈包饺子。12月24日平安夜，我给朋友送一个平安果。12月27日，我想去滑雪。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月14日，仍未收到，顺延至VOL.10。延期不是取消（TO-FILL-9，到期2026-12-28）。 Anmerkung: keine echten Briefe bis einschließlich 14. Dezember; auf VOL.10 verschoben, nicht gestrichen."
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
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写中文，先从一笔一画开始。", "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Sätze der Woche (wörtlich, aus den Artikeln dieser Ausgabe)", 27, "sans", True, OLIVE)
quotes = [
    ("「赶在圣诞周迎客」", "Gäste in der Weihnachtswoche begrüßen.", "S. 1"),
    ("「北饺子，南汤圆」", "Jiaozi im Norden, Tangyuan im Süden.", "S. 2"),
    ("「国产片唱主角」", "Chinesische Filme spielen die Hauptrolle.", "S. 3"),
    ("「滑雪季正热」", "Die Skisaison ist in vollem Gang.", "S. 4"),
    ("「手搓也是一种认真」", "Handgemacht ist auch eine Art Sorgfalt.", "S. 5"),
    ("「先算账，再出发」", "Erst rechnen, dann losfahren.", "S. 6"),
    ("「81天以后，春天就不远了」", "Nach 81 Tagen ist der Frühling nah.", "S. 1"),
    ("「先看数字，再看说法」", "Erst die Zahlen prüfen, dann die Aussagen.", "S. 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　Nächste Woche (VOL.10)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.10：跨年夜12月31日《沙丘3》来了，元旦放假3天，1月5日冰雪节开幕，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
