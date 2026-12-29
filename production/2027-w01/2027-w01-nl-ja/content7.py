# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　言葉", "De Lucerna", "言葉に注目　Drie niveaus, drie gereedschappen　三つのレベル、三つの道具")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　JANUARIWOORDEN", 24)
a.para("Drie woorden van deze week. Het voornemen: een plan voor jezelf. «Mijn voornemen: elke dag tien minuten lopen.» De wekker: hij maakt je vroeg wakker. «Maandag gaat de wekker weer vroeg.» En de kerstboom: «Woensdag gaat de kerstboom de deur uit.»", 21.5)
a.bridge("het voornemen 決意；de wekker 目覚まし時計；de kerstboom クリスマスツリー。")
a.ex("A2", "穴埋め", "voornemen", "voornemen = 決意",
     "Mijn ___ voor januari: geen alcohol.", instr="穴埋め", size=20.5, gap=6)
a.ex("A2", "穴埋め", "wekker", "wekker = 目覚まし時計",
     "Maandag gaat de ___ weer vroeg.", instr="穴埋め", size=20.5, gap=6)
a.ex("A2", "選択問題", "B", "ツリーは水曜日に片づける",
     "De kerstboom gaat de deur uit op... A. maandag 4 januari · B. woensdag 6 januari · C. zondag 10 januari", size=20.5, gap=6)
a.head("DAGEN VAN DE WEEK", 24)
a.para("Maandag begint de school, woensdag is het Driekoningen, vrijdag begint het sportweekend en zaterdag kijken wij naar «Wie is de Mol?». Zondag zijn de finales in Thialf en speelt Feyenoord tegen PSV.", 21.5)
a.ex("A2", "選択問題", "C", "週の順序：月、水、金、土、日",
     "Na vrijdag komt... A. maandag · B. woensdag · C. zaterdag", size=20.5, gap=6)
a.para("Zeg het hardop: maandag, woensdag, vrijdag, zaterdag, zondag. Dat zijn de dagen van deze week in De Lucerna.", 21.5)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　VOORNEMENS ZEGGEN", 24)
b.para("Met gaan + infinitief zeg je wat je van plan bent: «Ik ga elke dag tien minuten lopen.» «In januari ga ik geen alcohol drinken.» Ook kan: «Ik ben van plan om vroeg naar bed te gaan.» Het tweede werkwoord staat als infinitief aan het einde.", 21.5)
b.para("Let op de vorm: ik ga, jij gaat, hij gaat, wij gaan. En bij van plan zijn: ik ben van plan, wij zijn van plan. Na om komt te + infinitief: «van plan om te lopen».", 21.5)
b.bridge("gaan + 不定詞は予定を表します；van plan zijn om te… は「…するつもりです」。")
b.ex("B1", "穴埋め", "lopen", "不定詞は文末：ga … lopen",
     "Ik ga elke dag tien minuten ___ (lopen).", instr="穴埋め", size=20.5, gap=10)
b.ex("B1", "穴埋め", "gaat", "jij + gaat",
     "Jij ___ zaterdag naar «Wie is de Mol?» kijken. (gaan)", instr="穴埋め", size=20.5, gap=10)
b.ex("B1", "穴埋め", "zijn", "wij + zijn van plan",
     "Wij ___ van plan om vroeg naar bed te gaan. (zijn)", instr="穴埋め", size=20.5, gap=10)
b.ex("B1", "選択問題", "A", "gaan の wij 形は gaan",
     "«Wij ___ in januari geen alcohol drinken.» A. gaan · B. gaat · C. ga", size=20.5, gap=10)
b.para("Nog twee voorbeelden: «Zij gaat zondag naar Thialf.» «Wij zijn van plan om de koningentaart te bakken.»", 21.5)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　INVERSIE NA TIJD", 24)
c.para("Begint de zin met een tijd, dan komt het werkwoord op de tweede plaats en het onderwerp erna: «Maandag begint de school weer.» «Woensdag gaat de kerstboom de deur uit.» «Vrijdag begint het sportweekend.»", 21.5)
c.para("Niet: «Maandag de school begint weer.» Maar: «Maandag begint de school weer.» Het werkwoord blijft altijd op plaats twee — dat is de regel van de Nederlandse zin.", 21.5)
c.bridge("時間を文頭に置くと動詞は2番目、主語は動詞の後です：Maandag begint de school…", w=370)
c.ex("B2", "穴埋め", "begint", "beginnen の現在形：begint de school",
     "Maandag ___ (beginnen) de school weer.", instr="穴埋め", size=20.5, gap=10)
c.ex("B2", "穴埋め", "gaat", "gaan の現在形：gaat de kerstboom",
     "Woensdag ___ (gaan) de kerstboom de deur uit.", instr="穴埋め", size=20.5, gap=10)
c.ex("B2", "穴埋め", "kijken", "kijken の現在形：kijken wij",
     "Zaterdag ___ (kijken) wij naar «Wie is de Mol?»", instr="穴埋め", size=20.5, gap=10)
c.ex("B2", "選択問題", "B", "時間が文頭、動詞は2番目",
     "In «Vrijdag begint het sportweekend» staat het werkwoord... A. aan het einde · B. op de tweede plaats · C. op de eerste plaats", size=20.5, gap=10)
c.para("Ook met een plaats kan het: «In Thialf rijden de sprinters vrijdagavond.» De plaats staat vooraan, het werkwoord blijft op plaats twee.", 21.5)
c.end_report()

bx = COLX[3]
errs = [
    ("«Ik ga geen alcohol niet drinken.»", "→ Eén keer «niet» is genoeg: «Ik ga geen alcohol drinken.»", "geen はすでに否定です。niet を重ねないでください。"),
    ("«Maandag de school begint weer.»", "→ «Maandag begint de school weer.» (werkwoord op plaats twee)", "時間が文頭なら動詞は2番目です：begint de school。"),
    ("«Ik kijk naar Wie is de Mol?»", "→ Dat klopt! Kijken doe je naar een programma.", "kijken の後には naar が来ます：kijken naar tv。"),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　間違いやすいところ", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«voornemen» betekent: een plan dat je maakt voor jezelf, bijvoorbeeld voor januari. Klein en concreet werkt het best."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("voornemen = 決意：自分のための計画です。小さく具体的なものが一番です。", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　今週の言葉", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "voornemen = 決意：自分のための計画です。小さく具体的なものが一番です。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Joris en ik leer Nederlands. Mijn voornemen voor januari: elke dag tien minuten lopen en op zaterdag kijken naar Wie is de Mol? Ik denk dat René de Mol is!» — Joris (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.12."
dt_zh = "締め切りまでに本当の手紙は届かなかったので、例の手紙を載せ、約束は VOL.12 に延ばします。"
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("編集部の例の手紙で、本当の手紙ではありません。手紙や作文を送ってください。VOL.12 に載せます！", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "例の手紙で、本当の手紙ではありません。投稿をお待ちしています。VOL.12 に載せます！", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

ix7, iw7 = span_x(0, 2)
image(p, "poes-oliebollen.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Een poes bij de oliebollen en de wekker (archiefbeeld). Januari: de wekker gaat weer vroeg — ook voor de poes.",
              "Foto: Hans Peters / Anefo, Nationaal Archief — CC0")
print("P7 photo ends", cy7)

fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　今週の文（今号の記事からそのまま引用）", 27, "sans", True, OLIVE)
quotes = [
    ("«Maandag 4 januari begint de school weer.»", "1月4日月曜日に学校が再び始まります。", "Pagina 1"),
    ("«Klein beginnen werkt beter dan groot beloven.»", "小さく始める方が、大きな約束より効きます。", "Pagina 1"),
    ("«Maandag 4 januari is een gewone maandag, maar hij voelt bijzonder.»", "1月4日月曜日は普通の月曜日ですが、特別に感じます。", "Pagina 2"),
    ("«Wie de boon vindt, is voor één dag koning of koningin en draagt de papieren kroon.»", "豆を見つけた人が一日だけ王様か女王になり、紙の王冠をかぶります。", "Pagina 3"),
    ("«Vrijdag 8 januari begint in Thialf in Heerenveen het EK Allround & Sprint schaatsen.»", "1月8日金曜日、スケートのオールラウンドとスプリントの欧州選手権が Thialf で始まります。", "Pagina 4"),
    ("«Zaterdag 9 januari om 20:30 uur is op NPO 1 de tweede aflevering van het 27e seizoen van «Wie is de Mol?».»", "1月9日土曜日20:30、NPO 1 で Wie is de Mol? シーズン27の第2話です。", "Pagina 5"),
    ("«Het minimumuurloon voor volwassenen van 21 jaar en ouder is vanaf 1 januari 15,29 euro bruto per uur.»", "21歳以上の成人の最低時給は、1月1日から税引き前15.29ユーロです。", "Pagina 6"),
    ("«Januari is koud, maar de sport is warm.»", "1月は寒いですが、スポーツは熱いです。", "Pagina 4"),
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
p.text(MX + 28, py + 44, "VOLGENDE WEEK　次号予告 (VOL.12)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Volgende week: de Europese kampioenen schaatsen en de uitslagen van de Eredivisie. Zaterdag 16 januari is aflevering 3 van Wie is de Mol?, en het lichtfestival in Amsterdam eindigt op zondag 17 januari. En jullie brieven en de beste teksten van pagina 8. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
