# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Taalfocus", "Lucerna", "语言聚焦　三个级别，三个主题　Drie niveaus, drie onderwerpen")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　Winterwoorden", 24)
a.para("Woorden voor deze week: 寒潮 (háncháo, een koudegolf), 降温 (jiàngwēn, (van de temperatuur) dalen), 偏高 (piāngāo, boven normaal), 偏低 (piāndī, onder normaal), 略 (lüè, een beetje, iets).", 21.5)
a.glossline("Telwoorden blijven ertoe doen: 一股冷空气 (een massa koude lucht), 一场雪 (een sneeuwbui), 一件厚外套 (een dikke jas).")
a.ex("A2", "完成句子", "股", "一股冷空气 — een massa koude lucht.",
     "一___冷空气来了，气温降下来了。", instr="Vul in", size=20, gap=10)
a.ex("A2", "单选", "B", "寒潮 betekent koudegolf.",
     "「寒潮」是什么意思？ A. 天气很热 · B. 很冷的空气来了，气温一下子降下来 · C. 下雨", size=20, gap=10)
a.ex("A2", "完成句子", "偏低", "1–3℃ onder normaal.",
     "华北北部、东北气温___1到3℃。", instr="Vul in", size=20, gap=10)
a.ex("A2", "单选", "C", "Een sneeuwbui neemt 场, niet 股 of 座.",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("Nog eentje om te oefenen: 「家里有暖气吗？」 (Is de verwarming aan thuis?) Als de winter komt, vraag het eerst, trek dan een jas aan.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Tijd & data", 24)
b.para("In het Chinees gaan tijdstippen van groot naar klein: jaar, maand, dag, weekdag, dagdeel, uur. Voorbeelden uit dit nummer: 「12月1日星期二」 (di 1 dec.), 「12月5日星期六」 (za 5 dec.), 「12月6日星期日」 (zo 6 dec.), 「12月7日星期一」 (ma 7 dec.). De grootste eenheid eerst, niets door elkaar.", 21.5)
b.glossline("Zo wordt het Engelse «Saturday, Dec 5» dus 12月5日星期六.")
b.ex("B1", "单选", "A", "1 dec. is een dinsdag — 星期二.",
     "「12月1日」是星期几？ A. 星期二 · B. 星期一 · C. 星期六", size=20, gap=10)
b.ex("B1", "完成句子", "六", "《西游记之真假美猴王》 gaat op zaterdag 5 dec. in première.",
     "《西游记之真假美猴王》在12月5日星期___上映。", instr="Vul in", size=20, gap=10)
b.ex("B1", "单选", "A", "Groot → klein: 6 dec., zondag.",
     "哪个顺序对？ A. 12月6日星期日 · B. 星期日12月6日 · C. 星期日 CBA 12月6日", size=20, gap=10)
b.ex("B1", "完成句子", "7", "Grote Sneeuw valt op 7 dec.",
     "大雪在12月___日星期一。", instr="Vul in", size=20, gap=10)
b.para("Nog twee woorden: 凌晨 (língchén) zijn de kleine uurtjes na middernacht, vóór de dageraad; 傍晚 (bàngwǎn) is het korte stukje vlak voor het donker.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　Prognose en feiten", 24)
c.para("Als een verhaal een bewering (说法) bevat, onderscheid dan drie soorten zinnen: beweringen (说法), gegevens (数据) en voorspellingen (预报). Pagina 6 is het voorbeeld: 「降温4到6℃」 is een voorspelling van het weerbureau: verwacht, nog niet geteld — terwijl de kolenvoorraad van 2.1亿吨 gerapporteerde gegevens zijn, al geteld, geen gok.", 21.5)
c.glossline("Vraag bij elk getal: van wie is het, en wanneer is het gemeten?")
c.ex("B2", "单选", "C", "Een voorspelling van het weerbureau.",
     "「12月3日到6日偏低1到3℃」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — een voorspelling, nog geen feit.",
     "「26到28日要降温」是___，还没发生。", instr="Vul in", size=20, gap=10)
c.ex("B2", "单选", "B", "Eerst de gegevens en de bron; de kop als laatste.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — gemeten getallen, geen beweringen.",
     "读新闻的时候，先看___，再看说法。", instr="Vul in", size=20, gap=10)
c.para("Probeer het zelf: in het kalenderkader op pagina 1 is 「12月1日」 een datum — data. De woorden in een advertentie zijn beweringen. Kun jij ze uit elkaar houden?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去打疫苗」", "→ 「他开心地去打疫苗。」", "地 (de) markeert hoe iets gebeurt."),
    ("「雪下的很大」", "→ 「雪下得很大。」", "得 (de) koppelt werkwoord + graad: 下得大."),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "Volgorde: getal + telwoord + naamwoord."),
    ("「寒潮来了，天气更热了」", "→ 「寒潮来了，天气更冷了。」", "Een koudegolf brengt kou, geen warmte."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　Foutenkliniek", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「一边看预报，一边加衣服。」Het patroon 一边…一边… doet twee dingen tegelijk."
wcn = "Patroon: 一边 … 一边 … — terwijl je X doet, doe je ook Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Zinspatroon", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月1日，我打印了四六级准考证。12月5日，我想去看《西游记之真假美猴王》。12月6日晚上，我要看辽宁对广东的比赛。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.5曾预告本期（VOL.6）刊登真实来信和最佳作文；截至11月23日截稿，仍未收到，继续征集，顺延至VOL.7。延期不是取消。Noot van de redactie: VOL.5 beloofde echte brieven in VOL.6; tot 23 nov. kwam er geen aan. Uitgesteld, niet afgelast — doorgeschoven naar VOL.7."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Lezershoek", 23, "sans", True, OLIVE)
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
p.text(MX, fy + 24, "本周金句　Zinnen van de week (letterlijk, uit de artikelen van dit nummer)", 27, "sans", True, OLIVE)
quotes = [
    ("「冬天到底冷不冷」", "Is de winter koud, of niet?", "p. 1"),
    ("「冷一阵、暖一阵」", "Soms koud, soms mild.", "p. 1"),
    ("「小到中雪为主」", "Meestal lichte tot matige sneeuw.", "p. 1"),
    ("「先打疫苗，再出门」", "Eerst de prik, dan naar buiten.", "p. 2"),
    ("「大圣回来了」", "De Apenkoning is terug.", "p. 3"),
    ("「辽宁打广东」", "Liaoning speelt tegen Guangdong.", "p. 4"),
    ("「总体偏暖」", "Over het geheel warmer dan normaal.", "p. 6"),
    ("「先看预报，再加衣服」", "Kijk eerst naar de voorspelling, trek dan een jas aan.", "p. 2"),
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
p.text(MX + 28, py + 44, "下期预告　Volgende week (VOL.7)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.7：大雪过了，四六级考完了，冬天怎么过？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
