# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-nl/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Taalfocus", "Lucerna", "语言聚焦　三个级别，三个主题　Drie niveaus, drie onderwerpen")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冠军与供暖　Kampioen", 24)
a.para("Woorden van deze week: 冠军 (guànjūn, de kampioen), 亚军 (yàjūn, de nummer twee), 供暖 (gōngnuǎn, de centrale verwarming), 暖气 (nuǎnqì, de verwarming, een radiator), 寒潮 (háncháo, een koudegolf), 保暖 (bǎonuǎn, warm blijven).", 21.5)
a.glossline("Telwoorden blijven ertoe doen: 一座奖杯 (een trofee), 一股冷空气 (een koude luchtmassa), 一件厚外套 (een dikke jas).")
a.ex("A2", "完成句子", "座", "奖杯 krijgt het telwoord 座 zuò.",
     "BLG捧起了___奖杯。", instr="Vul in", size=20, gap=10)
a.ex("A2", "单选", "A", "冠军 betekent de kampioen, de winnaar.",
     "「冠军」是什么意思？ A. 比赛里第一名 · B. 比赛里第二名 · C. 练习赛", size=20, gap=10)
a.ex("A2", "完成句子", "冠军", "guànjūn — de kampioen; BLG won hem op 15 nov.",
     "11月15日，BLG拿了___。", instr="Vul in", size=20, gap=10)
a.ex("A2", "单选", "A", "Een dikke jas krijgt 件, niet 座 of 股.",
     "哪个说法对？ A. 一件厚外套 · B. 一座厚外套 · C. 一股厚外套", size=20, gap=10)
a.para("Nog eentje om te oefenen: 「家里有暖气吗？」 (Is de verwarming aan thuis?) Als de winter komt, vraag het eerst, trek dan een jas aan.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Tijd & data", 24)
b.para("Chinees geeft tijden van groot naar klein: jaar, maand, dag, weekdag, dagdeel, uur. Voorbeelden uit dit nummer: 「11月27日星期五」 (vr. 27 nov.), 「11月28日星期六」 (za. 28 nov.), 「11月29日星期日」 (zo. 29 nov.). De grootste eenheid eerst, niets door elkaar.", 21.5)
b.glossline("Het Engelse «Friday, Nov 27» wordt dus 11月27日星期五.")
b.ex("B1", "单选", "A", "27 nov. is een vrijdag — 星期五.",
     "「11月27日」是星期几？ A. 星期五 · B. 星期六 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "五", "Black Friday is op vrijdag 27 nov.",
     "黑五在11月27日星期___。", instr="Vul in", size=20, gap=10)
b.ex("B1", "单选", "A", "Volgorde groot → klein: 27 nov., vrijdag.",
     "哪个顺序对？ A. 11月27日星期五 · B. 星期五11月27日 · C. 星期五黑五11月27日", size=20, gap=10)
b.ex("B1", "完成句子", "29", "De operaweek sluit op 29 nov.",
     "粤剧周闭幕在11月___日。", instr="Vul in", size=20, gap=10)
b.para("Nog twee woorden: 凌晨 (língchén) zijn de kleine uurtjes na middernacht, vóór de dageraad; 傍晚 (bàngwǎn) is het korte stukje vlak voor het donker.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　读新闻　Nieuws lezen", 24)
c.para("Als een bericht een bewering (说法) bevat, onderscheid dan drie soorten zinnen: beweringen (说法), gegevens (数据) en voorspellingen (预报). Pagina 6 is het voorbeeld: 「降温6到10℃」 is een voorspelling van het weerbureau: verwacht, nog niet geteld — terwijl de kolenvoorraad van 2.1亿吨 gerapporteerde gegevens zijn, al geteld, geen gok.", 21.5)
c.glossline("Vraag bij elk getal: van wie is het, en wanneer is het gemeten?")
c.ex("B2", "单选", "B", "「降温6到10℃」 is een voorspelling van het weerbureau.",
     "「降温6到10℃」在第6版里是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — gemeten getallen, geen beweringen.",
     "读新闻的时候，先看___，再看说法。", instr="Vul in", size=20, gap=10)
c.ex("B2", "单选", "B", "Eerst de gegevens en de bron; de kop als laatste.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — een voorspelling, nog geen feit.",
     "「两股冷空气要来了」是___，还没发生。", instr="Vul in", size=20, gap=10)
c.para("Probeer het zelf: in het kalenderkader op pagina 1 is 「11月27日」 een datum — gegevens. De woorden in een advertentie zijn beweringen. Kun jij ze uit elkaar houden?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去开暖气」", "→ 「他开心地去开暖气。」", "地 (de) markeert hoe een handeling gebeurt."),
    ("「暖气来的很快」", "→ 「暖气来得很快。」", "得 (de) verbindt werkwoord + graad: 来得快."),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "Volgorde: getal + telwoord + naamwoord."),
    ("「黑五在星期五11月27日」", "→ 「黑五在11月27日，星期五。」", "Tijden gaan groot → klein: weekdag het laatst."),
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
wt = "「先看预报，再加衣服。」Het patroon 先…再… geeft de volgorde van de handelingen aan."
wcn = "Structuur: 先 … 再 … — eerst X, dan Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Zinspatroon", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。11月15日凌晨3点，我早起看了S16总决赛，BLG 3比1赢了GEN，真好看！11月27日黑五，我想买一件厚外套。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.4曾预告本期刊登真实来信和最佳作文；截至11月16日截稿，仍未收到，继续征集。延期不是取消。Opmerking van de redactie: VOL.4 beloofde echte brieven in VOL.5; er kwam er geen aan vóór 16 nov. Uitgesteld, niet afgelast."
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
              "Foto: Mx. Granger — CC0 (Wikimedia Commons)")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Zinnen van de week (letterlijk, uit de artikelen van dit nummer)", 27, "sans", True, OLIVE)
quotes = [
    ("「BLG是冠军」", "De kampioen is BLG.", "p. 4"),
    ("「供暖来了」", "De verwarming is aan.", "p. 2"),
    ("「粤剧唱了二十四天」", "De opera zong vierentwintig dagen lang.", "p. 3"),
    ("「让一追三」", "Eentje verloren, daarna drie gewonnen.", "p. 1"),
    ("「黑五买进口货」", "Black Friday is voor import.", "p. 5"),
    ("「先看数据，再看广告」", "Eerst de gegevens, dan de reclame.", "p. 6"),
    ("「先打开看一看，再确认收货」", "Open en controleer eerst, bevestig daarna.", "p. 5"),
    ("「冬天怎么过」", "Hoe breng je de winter door.", "p. 2"),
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
p.text(MX + 28, py + 44, "下期预告　Volgende week (VOL.6)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.6：冬天更冷了，雪下得大不大？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
