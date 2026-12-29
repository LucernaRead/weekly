# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-nl/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Taal in focus", "Lucerna", "语言聚焦　三个级别，三个主题　Drie niveaus, drie thema's")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　本周的量词　Maatwoorden", 24)
a.para("Deze week heb je maatwoorden nodig: 一场球赛 (een wedstrijd), 一届冰雪节 (een editie van een festival), 一份年货 (een set nieuwjaarswaren), 一碗腊八粥 (een kom Laba-pap).", 21.5)
a.glossline("Zeg het: 我看了一场球赛，买了一份年货。")
a.ex("A2", "单选", "B", "Bij een wedstrijd gebruik je 场.", "哪个说法对？ A. 一座球赛 · B. 一场球赛 · C. 一碗球赛", size=20, gap=10)
a.ex("A2", "完成句子", "届", "Bij een festivaleditie gebruik je 届.", "今年是第43___冰雪节。", instr="Invullen", size=20, gap=10)
a.ex("A2", "单选", "C", "Bij een kom pap gebruik je 碗.", "哪个说法对？ A. 一场腊八粥 · B. 一届腊八粥 · C. 一碗腊八粥", size=20, gap=10)
a.ex("A2", "完成句子", "年货", "Nieuwjaarswaren.", "过年以前，我买了一份___。", instr="Invullen", size=20, gap=10)
a.para("Nog meer: 一张车票，一班火车。回家还是留下来，先买票。", 21.5)
a.para("Oefen: 一场球赛、一届冰雪节、一份年货、一碗腊八粥。 Zeg ze hardop en maak dan een zin: 我买了一份年货。", 21.5)
a.para("Woorden van de week: 年货 niánhuò, 小寒 xiǎohán, 腊月 làyuè. Welk heb je eerst nodig? Schrijf één zin: 我需要……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　先…再…　Eerst, dan", 24)
b.para("Het patroon 先…再… betekent eerst het een doen, dan het ander: 先列单，再下单。 先看规则，再看数字。 De volgorde telt: eerst, dan.", 21.5)
b.glossline("Ook: 过年以前，先买年货 — koop nieuwjaarswaren vóór het feest.")
b.ex("B1", "单选", "A", "Eerst een lijst, dan bestellen.", "“先列单，再下单”是什么意思？ A. 先列单，后下单 · B. 先下单，后列单 · C. 不列单也不下单", size=20, gap=10)
b.ex("B1", "完成句子", "再", "Eerst de regels, dan de cijfers.", "先看规则，___看数字。", instr="Invullen", size=20, gap=10)
b.ex("B1", "单选", "B", "Waren gekocht voor het Nieuwjaar.", "“年货”是什么意思？ A. 年轻人的货 · B. 过年以前买的东西 · C. 一年的工作", size=20, gap=10)
b.ex("B1", "完成句子", "年货", "Nieuwjaarswaren.", "过年以前买的东西，叫___。", instr="Invullen", size=20, gap=10)
b.para("Probeer: 先买票，再出发。先保暖，再出门。", 21.5)
b.para("Meer oefening: 先返岗，再买年货。先看排片，再买票。 Maak twee zinnen met 先…再… over je week.", 21.5)
b.para("Zeg het over de kou: 天气越冷，越要穿暖。年货越早买，越不慌。 Nu jij: maak één zin over deze week.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　满减与口径　Regels lezen", 24)
c.para("Twee woorden verklaren de verkoop: 满减 (korting vanaf een bedrag) en 返利 (teruggave). Bij het ene gaat er aan de kassa geld van het totaal af, bij het andere krijg je later geld terug. 规则是价格的一张快照 (een momentopname van de prijs)。", 21.5)
c.glossline("Vraag bij elke aanbieding: wat is de voorwaarde en wat is het maximum?")
c.ex("B2", "单选", "C", "Bespaar alleen als het totaal het bedrag haalt.", "“满减”强调什么？ A. 每件都便宜 · B. 先涨价 · C. 凑满才减", size=20, gap=10)
c.ex("B2", "完成句子", "30", "30 yuan korting per 200.", "每满200元减___元。", instr="Invullen", size=20, gap=10)
c.ex("B2", "单选", "A", "Geld later terug, niet nu eraf.", "“返利”是什么？ A. 买完以后返的钱 · B. 下单时少付的钱 · C. 一首歌", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "Een momentopname van de prijs.", "第7版说：规则是价格的一张___。", instr="Invullen", size=20, gap=10)
c.para("Probeer zelf: 你买年货先看什么？用中文写一句。", 21.5)
c.para("Nog een woord: 实付 (shífù) — werkelijk betaald bedrag. 满200减30，实付170元。 Gebruik het als je een rekening leest.", 21.5)
c.para("Denk na: wat telt meer — 满减， 返利 of 实付？ Schrijf je antwoord in het Chinees, met een reden: 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「小寒是最冷的一天。」", "→ 「小寒冷，还没到最冷。」", "Kleine Kou is koud, niet het koudst."),
    ("「满减就是每件都便宜。」", "→ 「满减是凑满才减。」", "Korting vanaf een bedrag vereist dat het totaal het bedrag haalt."),
    ("「返利就是下单时少付。」", "→ 「返利是买完以后返的钱。」", "Teruggave komt later terug."),
    ("「年货节都在同一天开售。」", "→ 「平台不同，日期不同。」", "Tmall 7 jan., JD 14 jan."),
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
wt = "「先列单，再下单。」先…再…：先做一件，再做下一件。"
wcn = "Patroon: 先 … 再 … — eerst …, dan …."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Zinspatroon", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。1月4日返岗，1月5日小寒，我穿了厚外套。周末我想去看冰雪，再买一份年货。我的2027年愿望是“稳”。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月28日，仍未收到，顺延至VOL.12。延期不是取消（TO-FILL-7，到期2027-01-11）。 Redactienoot: geen echte brieven op 28 dec. Uitgesteld tot VOL.12, niet afgelast."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Lezershoek", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 126)
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写新年愿望，先从一笔一画开始。", "Foto: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Zinnen van de week (letterlijk, uit de artikelen van dit nummer)", 27, "sans", True, OLIVE)
quotes = [
    ("「小寒遇上冰雪节」", "Kleine Kou ontmoet het ijsfeest.", "pag. 1"),
    ("「过年以前，先买年货」", "Koop nieuwjaarswaren vóór het feest.", "pag. 2"),
    ("「明天，会更好」", "Morgen wordt het beter.", "pag. 3"),
    ("「返岗第一天晚上，球赛先到」", "Eerste werkdag: 's avonds eerst de wedstrijden.", "pag. 4"),
    ("「先爱自己，再爱世界」", "Houd eerst van jezelf, dan van de wereld.", "pag. 5"),
    ("「先看规则，再看数字」", "Controleer eerst de regels, dan de cijfers.", "pag. 6"),
    ("「满减不是直降」", "Korting vanaf een bedrag is geen directe korting.", "pag. 6"),
    ("「北方看冰雪，南方买年货」", "IJs in het noorden, nieuwjaarswaren in het zuiden.", "pag. 1"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　Volgende week (VOL.12)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.12：1月14日京东年货节开售，1月15日腊八喝粥，春运的票一天一天近，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
