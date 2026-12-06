# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-nl/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Taalfocus", "Lucerna", "语言聚焦　三个级别，三个主题　Drie niveaus, drie onderwerpen")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　Winterwoorden", 24)
a.para("De woorden van deze week: 大雪 (dàxuě, Grote Sneeuw), 降温 (jiàngwēn, daling van de temperatuur), 雨夹雪 (yǔjiāxuě, natte sneeuw, regen vermengd met sneeuw), 偏低 (piāndī, onder normaal).", 21.5)
a.glossline("Telwoorden blijven belangrijk: 一场雪 (een sneeuwbui), 一股冷空气 (een koude luchtmassa), 一件厚外套 (een dikke jas).")
a.ex("A2", "完成句子", "股", "一股冷空气 — een massa koude lucht.",
     "一___冷空气来了，气温降下来了。", instr="Vul in", size=20, gap=10)
a.ex("A2", "单选", "A", "Een dikke jas — 一件厚外套, een van de telwoorden van deze week.",
     "冬天出门，要穿什么？ A. 一件厚外套 · B. 一场雪 · C. 一股冷空气", size=20, gap=10)
a.ex("A2", "完成句子", "雨夹雪", "yǔjiāxuě — natte sneeuw; in het noorden wordt regen sneeuw of natte sneeuw.",
     "北方雨转雪或者___。", instr="Vul in", size=20, gap=10)
a.ex("A2", "单选", "C", "Een sneeuwbui neemt 场, niet 股 of 座.",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("Nog eentje om te oefenen: 「家里有暖气吗？」 (Is de verwarming aan thuis?) Als de winter komt, kijk eerst naar de voorspelling, trek dan een jas aan.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Tijd & data", 24)
b.para("Het Chinees zet tijden van groot naar klein: jaar, maand, dag, weekdag, dagdeel, uur. Voorbeelden uit dit nummer: 「12月7日星期一」 (ma. 7 dec.), 「12月9日星期三」 (wo. 9 dec.), 「12月10日星期四」 (do. 10 dec.), 「12月12日星期六」 (za. 12 dec.). Eerst de grootste eenheid, niets in de verkeerde volgorde.", 21.5)
b.glossline("Zo wordt het Engelse «Saturday, Dec 12» dus 12月12日星期六.")
b.ex("B1", "单选", "A", "12 dec. is een zaterdag — 星期六.",
     "「12月12日」是星期几？ A. 星期六 · B. 星期五 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "3", "De CET-6 duurt van 15:00 tot 17:25.",
     "四级上午9点到11点20分，六级下午___点到5点25分。", instr="Vul in", size=20, gap=10)
b.ex("B1", "单选", "A", "Volgorde van groot naar klein: 12 dec., zaterdag.",
     "哪个顺序对？ A. 12月12日星期六 · B. 星期六12月12日 · C. 星期六四六级12月12日", size=20, gap=10)
b.ex("B1", "完成句子", "10", "De Nobelprijzen worden uitgereikt op 10 dec.",
     "诺贝尔奖在12月___日星期四颁奖。", instr="Vul in", size=20, gap=10)
b.para("Nog twee woorden: 上午 (shàngwǔ) is de ochtend, vóór de middag; 下午 (xiàwǔ) is de middag; 晚上 (wǎnshang) is de avond. Op 12 dec.: 上午考试，下午考试，晚上看电影。", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　Prognose en feiten", 24)
c.para("Als een verhaal een bewering (说法) bevat, onderscheid dan drie soorten zinnen: beweringen (说法), gegevens (数据) en voorspellingen (预报). Pagina 6 is het voorbeeld: 「12月5日之后要降温」 is een voorspelling van het weerbureau: verwacht, nog niet geteld — terwijl het aandeel van 65,0% griep gerapporteerde gegevens zijn, al geteld, geen gok.", 21.5)
c.glossline("Vraag bij elk getal: van wie is het, en wanneer is het gemeten?")
c.ex("B2", "单选", "C", "Een voorspelling van het weerbureau.",
     "「12月5日之后要降温」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — een voorspelling, verwacht, nog niet zeker.",
     "「12月9日左右开放下载」是___，还没发生。", instr="Vul in", size=20, gap=10)
c.ex("B2", "单选", "B", "Eerst de gegevens en de bron; de kop als laatste.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数字", "shùzì — gemeten getallen, geen beweringen.",
     "读新闻的时候，先看___，再看说法。", instr="Vul in", size=20, gap=10)
c.para("Probeer het zelf: in het kalendervak op pagina 1 is 「12月7日」 een datum — een gegeven. De woorden in een advertentie zijn beweringen. Kun jij ze uit elkaar houden?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「我报名了考研，录取了。」", "→ 「我报名了考研，还没录取。」", "报名 (zich inschrijven) is niet 录取 (toegelaten worden)."),
    ("「雪场开板了，就是全开了。」", "→ 「开板了，不等于全开了。」", "开板 (opening van het seizoen) is niet 全开 (volledig open)."),
    ("「《偷偷藏不住》定档了，就是上映了。」", "→ 「定档了，不等于上映了。」", "定档 (gepland) is niet 上映 (uitgebracht)."),
    ("「他高兴的去考试」", "→ 「他高兴地去考试。」", "地 (de) markeert hoe iets gebeurt."),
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
wt = "「先打准考证，再去考试。」Het patroon 先…再… doet eerst het ene, dan het volgende."
wcn = "Patroon: 先 … 再 … — doe eerst X, dan Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Zinspatroon", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月7日是大雪，我想吃涮羊肉。12月12日，我要考四级。考完试，我想去看《偷偷藏不住》。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.6曾预告本期（VOL.7）刊登真实来信和最佳作文；截至11月30日截稿，仍未收到，继续征集，顺延至VOL.8。延期不是取消。Opmerking van de redactie: VOL.6 beloofde echte brieven in VOL.7; tot 30 nov. kwam er geen aan. Uitgesteld, niet afgelast — doorgeschoven naar VOL.8."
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
    ("「大雪到了，采冰开始了」", "Grote Sneeuw is aangebroken en de ijsoogst begint.", "p. 1"),
    ("「先暖后冷」", "Eerst warm, dan koud.", "p. 6"),
    ("「得过一次，还会再得」", "Eén keer gehad, kun je het opnieuw krijgen.", "p. 2"),
    ("「大圣回来了」", "De Apenkoning is terug.", "p. 3"),
    ("「一周三赛」", "Drie wedstrijden in één week.", "p. 4"),
    ("「一天三件事」", "Drie dingen op één dag.", "p. 5"),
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
p.text(MX + 28, py + 44, "下期预告　Volgende week (VOL.8)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
