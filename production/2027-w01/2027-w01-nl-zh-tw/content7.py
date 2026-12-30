# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　語言", "De Lucerna", "語言焦點　Drie niveaus, drie gereedschappen　三個級別、三件工具")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　JANUARIWOORDEN", 24)
a.para("Drie woorden van deze week. Het voornemen: een plan voor jezelf. «Mijn voornemen: elke dag tien minuten lopen.» De wekker: hij maakt je vroeg wakker. «Maandag gaat de wekker weer vroeg.» En de kerstboom: «Woensdag gaat de kerstboom de deur uit.»", 21.5)
a.bridge("het voornemen 新年決心；de wekker 鬧鐘；de kerstboom 聖誕樹。")
a.ex("A2", "完成句子", "voornemen", "voornemen = 新年決心",
     "Mijn ___ voor januari: geen alcohol.", instr="填空", size=20.5, gap=6)
a.ex("A2", "完成句子", "wekker", "wekker = 鬧鐘",
     "Maandag gaat de ___ weer vroeg.", instr="填空", size=20.5, gap=6)
a.ex("A2", "單選", "B", "聖誕樹週三撤走",
     "De kerstboom gaat de deur uit op... A. maandag 4 januari · B. woensdag 6 januari · C. zondag 10 januari", size=20.5, gap=6)
a.head("DAGEN VAN DE WEEK", 24)
a.para("Maandag begint de school, woensdag is het Driekoningen, vrijdag begint het sportweekend en zaterdag kijken wij naar «Wie is de Mol?». Zondag zijn de finales in Thialf en speelt Feyenoord tegen PSV.", 21.5)
a.ex("A2", "單選", "C", "一週的順序：週一、週三、週五、週六、週日",
     "Na vrijdag komt... A. maandag · B. woensdag · C. zaterdag", size=20.5, gap=6)
a.para("Zeg het hardop: maandag, woensdag, vrijdag, zaterdag, zondag. Dat zijn de dagen van deze week in De Lucerna.", 21.5)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　VOORNEMENS ZEGGEN", 24)
b.para("Met gaan + infinitief zeg je wat je van plan bent: «Ik ga elke dag tien minuten lopen.» «In januari ga ik geen alcohol drinken.» Ook kan: «Ik ben van plan om vroeg naar bed te gaan.» Het tweede werkwoord staat als infinitief aan het einde.", 21.5)
b.para("Let op de vorm: ik ga, jij gaat, hij gaat, wij gaan. En bij van plan zijn: ik ben van plan, wij zijn van plan. Na om komt te + infinitief: «van plan om te lopen».", 21.5)
b.bridge("gaan + 不定式表示計畫；van plan zijn om te… 打算做…。")
b.ex("B1", "完成句子", "lopen", "lopen 的不定式放在句尾：ga … lopen",
     "Ik ga elke dag tien minuten ___ (lopen).", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "gaat", "jij + gaat",
     "Jij ___ zaterdag naar «Wie is de Mol?» kijken. (gaan)", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "zijn", "wij + zijn van plan",
     "Wij ___ van plan om vroeg naar bed te gaan. (zijn)", instr="填空", size=20.5, gap=10)
b.ex("B1", "單選", "A", "gaan 的 wij 形式是 gaan",
     "«Wij ___ in januari geen alcohol drinken.» A. gaan · B. gaat · C. ga", size=20.5, gap=10)
b.para("Nog twee voorbeelden: «Zij gaat zondag naar Thialf.» «Wij zijn van plan om de koningentaart te bakken.»", 21.5)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　INVERSIE NA TIJD", 24)
c.para("Begint de zin met een tijd, dan komt het werkwoord op de tweede plaats en het onderwerp erna: «Maandag begint de school weer.» «Woensdag gaat de kerstboom de deur uit.» «Vrijdag begint het sportweekend.»", 21.5)
c.para("Niet: «Maandag de school begint weer.» Maar: «Maandag begint de school weer.» Het werkwoord blijft altijd op plaats twee — dat is de regel van de Nederlandse zin.", 21.5)
c.bridge("時間放句首時，動詞在第二位、主詞在動詞後面：Maandag begint de school…", w=370)
c.ex("B2", "完成句子", "begint", "beginnen 現在式：begint de school",
     "Maandag ___ (beginnen) de school weer.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "gaat", "gaan 現在式：gaat de kerstboom",
     "Woensdag ___ (gaan) de kerstboom de deur uit.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "kijken", "kijken 現在式：kijken wij",
     "Zaterdag ___ (kijken) wij naar «Wie is de Mol?»", instr="填空", size=20.5, gap=10)
c.ex("B2", "單選", "B", "時間放句首、動詞在第二位",
     "In «Vrijdag begint het sportweekend» staat het werkwoord... A. aan het einde · B. op de tweede plaats · C. op de eerste plaats", size=20.5, gap=10)
c.para("Ook met een plaats kan het: «In Thialf rijden de sprinters vrijdagavond.» De plaats staat vooraan, het werkwoord blijft op plaats twee.", 21.5)
c.end_report()

bx = COLX[3]
errs = [
    ("«Ik ga geen alcohol niet drinken.»", "→ Eén keer «niet» is genoeg: «Ik ga geen alcohol drinken.»", "geen 本身已經是否定，不要再加 niet。"),
    ("«Maandag de school begint weer.»", "→ «Maandag begint de school weer.» (werkwoord op plaats twee)", "時間放句首，動詞在第二位：begint de school。"),
    ("«Ik kijk naar Wie is de Mol?»", "→ Dat klopt! Kijken doe je naar een programma.", "kijken 後面要加 naar：kijken naar tv。"),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　常見錯誤診所", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«voornemen» betekent: een plan dat je maakt voor jezelf, bijvoorbeeld voor januari. Klein en concreet werkt het best."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("voornemen = 新年決心：替自己訂的計畫，小而具體最好。", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　本週單字", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "voornemen = 新年決心：替自己訂的計畫，小而具體最好。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Joris en ik leer Nederlands. Mijn voornemen voor januari: elke dag tien minuten lopen en op zaterdag kijken naar Wie is de Mol? Ik denk dat René de Mol is!» — Joris (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.12."
dt_zh = "截稿時還沒收到真正的來信，先刊範例信，承諾順延到 VOL.12。"
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("編輯部範例信，不是真正的來信。歡迎寄來你的來信和作文，VOL.12 刊登！", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "這是範例信，不是真正的來信。歡迎投稿，VOL.12 刊登！", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

ix7, iw7 = span_x(0, 2)
image(p, "poes-oliebollen.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Een poes bij de oliebollen en de wekker (archiefbeeld). Januari: de wekker gaat weer vroeg — ook voor de poes.",
              "Foto: Hans Peters / Anefo, Nationaal Archief — CC0")
print("P7 photo ends", cy7)

fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　本週金句（逐字摘自本期文章）", 27, "sans", True, OLIVE)
quotes = [
    ("«Maandag 4 januari begint de school weer.»", "1月4日週一學校重新開學。", "Pagina 1"),
    ("«Klein beginnen werkt beter dan groot beloven.»", "從小事開始，比許大願更有效。", "Pagina 1"),
    ("«Maandag 4 januari is een gewone maandag, maar hij voelt bijzonder.»", "1月4日週一是個普通的週一，卻感覺特別。", "Pagina 2"),
    ("«Wie de boon vindt, is voor één dag koning of koningin en draagt de papieren kroon.»", "找到豆子的人可以當一天國王或女王，戴上紙王冠。", "Pagina 3"),
    ("«Vrijdag 8 januari begint in Thialf in Heerenveen het EK Allround & Sprint schaatsen.»", "1月8日週五，滑冰全能與短距離歐洲錦標賽在 Thialf 開始。", "Pagina 4"),
    ("«Zaterdag 9 januari om 20:30 uur is op NPO 1 de tweede aflevering van het 27e seizoen van «Wie is de Mol?».»", "1月9日週六20:30，NPO 1《誰是鼴鼠》第27季第二集。", "Pagina 5"),
    ("«Het minimumuurloon voor volwassenen van 21 jaar en ouder is vanaf 1 januari 15,29 euro bruto per uur.»", "21歲及以上成人的最低時薪，自1月1日起是稅前15.29歐元。", "Pagina 6"),
    ("«Januari is koud, maar de sport is warm.»", "一月很冷，但體育很熱。", "Pagina 4"),
]
colw = (RIGHT - MX - GUT) // 2
col_y = [fy + 66, fy + 66]
for i, (q, cn, pg) in enumerate(quotes):
    col = i // 4
    cx = MX + col * (colw + GUT)
    yyq = p.para(cx, col_y[col] + 14, q, 21.5, "serif", False, INK, colw, 1.38)
    yyc = p.para(cx, yyq + 13, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
    col_y[col] = yyc

py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　下期預告 (VOL.12)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Volgende week: de Europese kampioenen schaatsen en de uitslagen van de Eredivisie. Zaterdag 16 januari is aflevering 3 van Wie is de Mol?, en het lichtfestival in Amsterdam eindigt op zondag 17 januari. En jullie brieven en de beste teksten van pagina 8. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
