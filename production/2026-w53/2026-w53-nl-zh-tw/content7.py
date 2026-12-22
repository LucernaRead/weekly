# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　語言", "De Lucerna", "聚焦語言　Drie niveaus, drie gereedschappen　三個級別，三件工具")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　OUD-EN-NIEUWWOORDEN", 24)
a.para("Drie woorden van deze week. De oliebol: een ronde bol van deeg met poedersuiker. «Op oudejaarsdag eten we oliebollen.» Sterretjes: klein vuurwerk dat vonken geeft. «Sterretjes mogen nog wel.» En de Nieuwjaarsduik: op 1 januari de koude zee in. «Om 12:00 uur is de Nieuwjaarsduik.»", 21.5)
a.bridge("de oliebol 油球；sterretjes 仙女棒；de Nieuwjaarsduik 元旦冬泳。")
a.ex("A2", "完成句子", "oliebollen", "oliebollen = 油球",
     "Op oudejaarsdag eten we ___ met poedersuiker.", instr="填空", size=20.5, gap=6)
a.ex("A2", "完成句子", "sterretjes", "sterretjes = 仙女棒",
     "Klein vuurwerk met vonken heet ___.", instr="填空", size=20.5, gap=6)
a.ex("A2", "單選", "B", "冬泳在 1 月 1 日正午",
     "De Nieuwjaarsduik is op... A. 31 december om middernacht · B. 1 januari om 12:00 uur · C. 3 januari om 21:00 uur", size=20.5, gap=6)
a.head("AFTELLEN TOT MIDDERNACHT", 24)
a.para("Aftellen is terugtellen: tien, negen, acht … drie, twee, één — gelukkig nieuwjaar! Om middernacht begint het nieuwe jaar. In Rotterdam en Amsterdam kijken mensen naar de show; thuis kijk je naar de klok en naar het laatste liedje van de Top 2000.", 21.5)
a.ex("A2", "單選", "C", "倒數從十數到一",
     "Aftellen gaat van... A. één naar tien · B. tien naar twintig · C. tien naar één", size=20.5, gap=6)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　MOGEN EN MOETEN", 24)
b.para("Met mogen zeg je wat kan of mag: «Sterretjes mogen nog wel.» «Je mag vanaf 12 jaar F1-vuurwerk kopen.» Met moeten zeg je wat nodig is: «Je moet carbidschieten vooraf melden.» En met kunnen zeg je wat mogelijk is: «De burgemeester kan een ontheffing geven.»", 21.5)
b.para("Let op de vorm: ik mag, jij mag, hij mag, wij mogen. Ik moet, jij moet, wij moeten. Ik kan, jij kunt of kan, wij kunnen. Het tweede werkwoord staat als infinitief aan het einde: «Je mag sterretjes afsteken.»", 21.5)
b.bridge("mogen 可以（許可）；moeten 必須；kunnen 能夠。第二動詞不定式在句末。")
b.ex("B1", "完成句子", "mogen", "wij + mogen",
     "Wij ___ sterretjes afsteken, maar geen pijlen. (mogen)", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "moet", "je + moet",
     "Je ___ carbidschieten vooraf melden. (moeten)", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "kan", "de burgemeester + kan",
     "De burgemeester ___ een ontheffing geven. (kunnen)", instr="填空", size=20.5, gap=10)
b.ex("B1", "單選", "A", "mogen 的 wij 形式是 mogen",
     "«Wij ___ naar de show kijken.» A. mogen · B. mag · C. magt", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　INVERSIE NA TIJD", 24)
c.para("Begint de zin met een tijd, dan komt het werkwoord op de tweede plaats en het onderwerp erna: «Op 31 december eten we oliebollen.» «Om middernacht begint het nieuwe jaar.» «Zaterdag kijken wij naar Wie is de Mol?»", 21.5)
c.para("Niet: «Op 31 december we eten oliebollen.» Maar: «Op 31 december eten we oliebollen.» Het werkwoord blijft altijd op plaats twee — dat is de regel van de Nederlandse zin.", 21.5)
c.bridge("時間開頭時動詞第二位、主詞在後：Op 31 december eten we…", w=370)
c.ex("B2", "完成句子", "eten", "eten 現在式：eten we",
     "Op 31 december ___ (eten) we oliebollen.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "begint", "beginnen 現在式：begint",
     "Om middernacht ___ (beginnen) het nieuwe jaar.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "kijken", "kijken 現在式：kijken wij",
     "Zaterdag ___ (kijken) wij naar «Wie is de Mol?».", instr="填空", size=20.5, gap=10)
c.ex("B2", "單選", "B", "時間開頭、動詞在第二位",
     "In «Op 1 januari duiken wij de zee in» staat het werkwoord... A. aan het einde · B. op de tweede plaats · C. op de eerste plaats", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«Ik mag geen vuurpijlen afsteken niet.»", "→ Eén keer «niet» is genoeg: «Ik mag geen vuurpijlen afsteken.»", "geen 本身已是否定，不要再加 niet。"),
    ("«Op 31 december we eten oliebollen.»", "→ «Op 31 december eten we oliebollen.» (werkwoord op plaats twee)", "時間開頭，動詞第二位：eten we"),
    ("«Ik kijk naar Wie is de Mol?»", "→ Dat klopt! Kijken doe je naar een programma.", "kijken 後面加 naar：kijken naar tv。"),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　易錯診所", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«sterretjes» betekent: klein F1-vuurwerk dat vonken geeft. Het mag het hele jaar door, vanaf 12 jaar."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("sterretjes = 仙女棒：F1 類小型煙火，全年可放，12歲起。", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　本週單字", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "sterretjes = 仙女棒：F1 類小型煙火，全年可放，12歲起。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Joris en ik leer Nederlands. Op oudejaarsavond eet ik oliebollen en kijk ik naar de conference. Om middernacht tel ik af: tien, negen, acht … gelukkig nieuwjaar!» — Joris (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.11."
dt_zh = "截稿時未收到真實來信，先刊範例信，承諾順延 VOL.11。"
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("編輯部範例信，非真實來信。歡迎寄來你的來信與作文，VOL.11 刊登！", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "範例信，非真實來信。歡迎投稿，VOL.11 刊登！", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- P7 photo ----
ix7, iw7 = span_x(0, 2)
image(p, "poes-oliebollen.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Een poes bij de oliebollen en de wekker (archiefbeeld). Aftellen tot middernacht — ook de poes wacht mee.",
              "Foto: Hans Peters / Anefo, Nationaal Archief — CC0")
print("P7 photo ends", cy7)

# ---- zinnen van de week (verbatim from this issue) ----
fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　本週金句（逐字摘自本期文章）", 27, "sans", True, OLIVE)
quotes = [
    ("«Dit jaar steekt Nederland zelf geen vuurwerk af.»", "今年荷蘭人不再自己放煙火。", "Pagina 1"),
    ("«Sterretjes mogen, pijlen niet.»", "仙女棒可以，火箭煙火不行。", "Pagina 1"),
    ("«Op 30 en 31 december staat er een lange rij bij de oliebollenkraam en bij de bakker.»", "12月30、31日油球攤與麵包店前大排長龍。", "Pagina 2"),
    ("«Eén cabaretier staat alleen op het podium en vertelt grappen over het hele jaar.»", "一位喜劇演員獨自站在舞台上，講一整年的笑話。", "Pagina 3"),
    ("«Maandag 28 december is de finaledag van het NK Allround & Sprint in Thialf in Heerenveen.»", "12月28日週一是 Thialf 全能與短距離全國錦標賽決賽日。", "Pagina 4"),
    ("«Zaterdag 2 januari om 20:30 uur begint op NPO 1 het 27e seizoen van «Wie is de Mol?».»", "1月2日週六20:30，NPO 1《誰是鼴鼠》第27季首播。", "Pagina 5"),
    ("«Alleen F1 mag nog: sterretjes, knalerwten, trektouwtjes en kleine fonteintjes, het hele jaar door en vanaf 12 jaar.»", "只有 F1 類還可以放：仙女棒、摔炮、拉炮和小噴泉。", "Pagina 6"),
    ("«Klein beginnen werkt beter dan groot beloven.»", "從小事開始，比許大願更管用。", "Pagina 5"),
]
colw = (RIGHT - MX - GUT) // 2
col_y = [fy + 66, fy + 66]
for i, (q, cn, pg) in enumerate(quotes):
    col = i // 4
    cx = MX + col * (colw + GUT)
    yyq = p.para(cx, col_y[col] + 14, q, 21.5, "serif", False, INK, colw, 1.38)
    yyc = p.para(cx, yyq + 13, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
    col_y[col] = yyc

# ---- volgende week ----
py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　下期預告 (VOL.11)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Volgende week: de school begint weer op maandag 4 januari. De Eredivisie start weer op vrijdag 8 januari, en op dezelfde dag begint het EK schaatsen in Thialf. Wij vertellen hoe de eerste oudejaarsavond zonder eigen vuurwerk was. En jullie brieven en de beste teksten van pagina 8. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
