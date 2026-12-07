# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-nl/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("Taal　Language focus", "Lucerna", "Taalfocus　Drie niveaus　Drie thema's　Three levels, three topics")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　Kerstmarkt　Market words", 25)
a.para("Kerstmis komt eraan: leer eerst vier woorden: 聖誕, 市集, 燈飾, 熱紅酒.", 22)
a.expl("Vier kerstwoorden: 聖誕, 市集, 燈飾, 熱紅酒.")
a.para("聖誕 is Kerstmis, 市集 is een markt, 燈飾 zijn kerstlichtjes, 熱紅酒 is verwarmde rode wijn: als het koud is, word je er warm van. De Duitse kerstmarkt in Taipei opent op 11 december: 84 kramen, zondag tot 20.00 uur.", 22)
a.ex("A2", "完成句子", "燈飾", "De kerstverlichting van Christmasland is prachtig.",
     "耶誕城的___很漂亮，晚上去最美。", instr="Invullen", size=22, gap=10)
a.ex("A2", "單選", "A", "De Duitse kerstmarkt in Taipei is in het Yuanshan Expo Park.",
     "德國聖誕市集台北場在哪裡？", opts=["A. 圓山花博公園", "B. 市民廣場", "C. 中環"], size=22, gap=10)
a.ex("A2", "完成句子", "熱紅酒", "Als het koud is, word je warm van glühwein.",
     "德國市集有熱___。", instr="Invullen", size=22, gap=10)
a.ex("A2", "單選", "C", "Duitse kerstmarkt Taipei: zondag open tot 20.00 uur.",
     "德國市集台北場星期日到幾點？", opts=["A. 晚上9點", "B. 下午5點", "C. 晚上8點"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。冬天冷了，在家讀一本好書。",
              "Photo: Unknown author — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　Concerten　Concert words", 25)
b.para("Ook concerten hebben hun eigen woorden: 壓軸, 開場, 完售, 最終回.", 22)
b.expl("Vier concertwoorden: 壓軸, 開場, 完售, 最終回.")
b.para("壓軸 is de laatste zanger die het podium op gaat, 開場 de eerste, 完售 betekent dat alle kaartjes uitverkocht zijn, 最終回 is het laatste concert van een tournee. De 100.000 kaartjes voor twee dagen AAA zijn uitverkocht; 劉若英 zingt de laatste stop van 《飛行日》 op 5 december.", 22)
b.ex("B1", "完成句子", "壓軸", "盧廣仲 is de afsluiter van 12 december.",
     "盧廣仲是12月12日的___。", instr="Invullen", size=22, gap=10)
b.ex("B1", "單選", "B", "De kaartjes voor twee dagen AAA zijn allemaal uitverkocht.",
     "AAA兩天的門票怎麼樣？", opts=["A. 還有很多票", "B. 全部賣完了", "C. 還沒開始賣"], size=22, gap=10)
b.ex("B1", "完成句子", "最終回", "Laatste 《飛行日》-stop van 劉若英: Taipei Arena.",
     "劉若英《飛行日》巡演的___在台北小巨蛋。", instr="Invullen", size=22, gap=10)
b.ex("B1", "單選", "A", "JANNABI in Taipei beginnen om 18.00 uur.",
     "12月5日JANNABI台北場幾點開始？", opts=["A. 18:00", "B. 19:30", "C. 18:30"], size=22, gap=10)
b.para("Leer eerst 壓軸, dan 開場, dan 完售 en 最終回.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　Keuzes　Time & choice", 25)
c.para("Om je week te plannen, leer je de tijdwoorden: 時間軸, 取捨, 同夜, 預算.", 22)
c.expl("Vier woorden om je tijd te plannen: 時間軸, 取捨, 同夜, 預算.")
c.para("時間軸 is een lijn met de grote gebeurtenissen van elke dag. 取捨 is kiezen: je kunt niet alles zien, je moet eerst één ding kiezen. 同夜 is dezelfde avond: op 12 december zingen Taipei en Nieuw-Taipei op dezelfde avond. 預算 is hoeveel je van plan bent uit te geven.", 22)
c.ex("B2", "單選", "C", "Op de tijdlijn eerst: 大雪 en de nieuwe 零股-regels.",
     "時間軸上，12月12日之前最早的是哪一件？", opts=["A. 演唱會", "B. 菊展閉幕", "C. 大雪、零股新制"], size=22.5, gap=10)
c.ex("B2", "完成句子", "時間軸", "Kijk eerst naar de tijdlijn, beslis dan waar je naartoe gaat.",
     "先看___，再決定去哪一件。", instr="Invullen", size=22, gap=10)
c.ex("B2", "單選", "B", "Op de avond van 12 december zijn er twee grote shows.",
     "12月12日同一晚有幾場大秀？", opts=["A. 1場", "B. 2場", "C. 4場"], size=22.5, gap=10)
c.ex("B2", "完成句子", "取捨", "Je kunt niet alles zien: je moet leren kiezen.",
     "同一天看不完所有活動，要學會___。", instr="Invullen", size=22, gap=10)
c.para("Je hoeft niet veel tijdwoorden te leren: vier zijn genoeg, en je week is duidelijk.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「阿凡達12月19日上映」", "→「《阿凡達：火與燼》典藏版12月8日發行；12月19日是去年首映一週年，不是新上映」", "19 december is de eerste verjaardag van de première van vorig jaar; de collector's edition verschijnt op 8 december."),
    ("「德國市集台北場星期日到晚上9點」", "→「台北場星期日到晚上8點，星期五、六才到晚上9點」", "Op zondag tot 20.00 uur, niet tot 21.00 uur."),
    ("「TPBL 12月11日是星期六」", "→「12月11日是星期五，12日是星期六，13日是星期日」", "11 december is vrijdag, 12 zaterdag, 13 zondag."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "Foutenkliniek　Error clinic", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「耶誕城不但有演唱會，而且有聖誕市集。」 「不但……而且……」 betekent: niet alleen dit, maar ook dat. Maak zelf een zin: ___不但___，而且___."
wcn = "Structuur: 不但……而且……. Probeer zelf een zin te maken."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "Zinsstructuur　Sentence frame", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月12日晚上，我想和爸爸去新北市民廣場看耶誕城演唱會，看盧廣仲壓軸。12月13日，我想去士林官邸看菊展，菊展那天閉幕。——台北小讀者（編輯範例）」"
lcn = "Voorbeeld van de redactie; de belofte schuift door naar VOL.8."
lt2 = "延期披露：VOL.6曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lt3 = "編輯範例，不是真實來信。承諾順延至VOL.8。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lt3, "sans", False, 20, CW - 44)) + len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4 + 30
# +30 = +10 inter-para gap +20 first-baseline lead of the extra lt3 para
# (para() returns last baseline + one line step, so each added para costs
# lines*28.4 + gap 10 + lead 20; +10 alone under-counted by 20px and the
# last lcn line spilled 6px past the box bottom — caught by geometry check,
# occlusion audit does not cover body-text-vs-own-box spill).
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "De lezershoek　Readers' corner", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, lt3, 20, "sans", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "De zinnen van de week　Phrases of the week — word for word from this issue's articles", 27, "sans", True, OLIVE)
quotes = [
    ("「盧廣仲和玖壹壹壓軸登場」", "盧廣仲 en 玖壹壹 zijn de afsluiters, één per avond.", "p. 1"),
    ("「大雪在12月7日報到」", "大雪 valt op 7 december.", "p. 2"),
    ("「德國聖誕市集台北場開幕」", "De Duitse kerstmarkt in Taipei opent op 11 december.", "p. 1"),
    ("「香港冬日巡禮有三區小鎮」", "Het WinterFest in Hongkong heeft drie wijken: Central, Tsim Sha Tsui en Causeway Bay.", "p. 3"),
    ("「菊展12月13日閉幕」", "De chrysantententoonstelling eindigt op 13 december.", "p. 3"),
    ("「TPBL本週四場比賽」", "Deze week heeft de TPBL vier wedstrijden.", "p. 4"),
    ("「Stray Kids台北只有一場」", "Stray Kids geven maar één concert in Taipei.", "p. 5"),
    ("「先選一件，其他的留到下次」", "Kies eerst het ding dat je het liefst wilt zien.", "p. 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "Vooruitblik op het volgende nummer　Next week (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：德國聖誕市集桃園場開幕、HBL複賽新竹開打、台中耶誕嘉年華，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
