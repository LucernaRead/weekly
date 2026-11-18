# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-nl/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Taal", "Lucerna", "語言聚焦　三個級別　三個主題　Drie niveaus, drie thema's")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕的話　Kerstwoorden", 25)
a.para("Kerstmis brengt zijn eigen woorden. Deze week: 聖誕 (Kerstmis), 市集 (markt), 亮燈 (lichtjes aansteken) en 打卡 (een foto maken).", 22)
a.expl("Vier kerstwoorden in dit nummer: 聖誕, 市集, 亮燈, 打卡.")
a.para("聖誕 is Kerstmis — het seizoen begint in Central. 市集 is een markt — de wintermarkt in World of Frozen. 亮燈 betekent de lichtjes aansteken: de boomverlichtingsceremonie. 打卡 betekent een foto maken voor sociale media.", 22)
a.ex("A2", "完成句子", "聖誕", "25 december is eerste kerstdag.",
     "12月25日是___節。", instr="Invullen", size=22, gap=10)
a.ex("A2", "單選", "A", "De Christmas Town is op Statue Square.",
     "中環聖誕小鎮在哪裡？", opts=["A. 皇后像廣場", "B. 天母棒球場", "C. 駁二"], size=22, gap=10)
a.ex("A2", "完成句子", "市集", "Een markt is 市集.",
     "賣東西、逛街的地方，叫___。", instr="Invullen", size=22, gap=10)
a.ex("A2", "單選", "A", "De boomverlichtingsceremonie is 亮燈禮.",
     "聖誕樹亮燈的儀式，叫什麼？", opts=["A. 亮燈禮", "B. 感謝祭", "C. 閉幕禮"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。",
              "Foto: onbekende auteur — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　金馬與設計　Film & design", 25)
b.para("Film en design delen de koppen van deze week. Groepeer de woorden: film （入圍、頒獎、得獎） en design （設計、展區、作品）.", 22)
b.expl("Groepeer de woorden: film (入圍/頒獎), design (設計/作品).")
b.para("入圍 betekent genomineerd zijn; 頒獎 betekent de prijzen uitreiken. 得獎 betekent een prijs winnen. 設計 betekent design — deTour toont 14 werken in drie zones.", 22)
b.ex("B1", "完成句子", "入圍", "Genomineerd zijn is 入圍.",
     "被選進最後的得獎名單，叫___。", instr="Invullen", size=22, gap=10)
b.ex("B1", "單選", "A", "De ceremonie begint om 18:30 op 22 nov.",
     "金馬獎頒獎典禮幾點開始？", opts=["A. 晚上6點30分", "B. 下午2點", "C. 上午10點"], size=22, gap=10)
b.ex("B1", "完成句子", "設計", "Een idee omzetten in iets nuttigs is 設計.",
     "把想法變成好用的東西，叫___。", instr="Invullen", size=22, gap=10)
b.ex("B1", "單選", "C", "deTour toont 14 werken.",
     "deTour設計節一共展出幾件作品？", opts=["A. 4件", "B. 10件", "C. 14件"], size=22, gap=10)
b.para("Geheugensteuntje: leer eerst 入圍, dan 星光大道 (de rode loper om 17:00 uur, vóór de ceremonie), dan de ceremonie （頒獎） om 18:30 uur.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與安排　Plannen", 25)
c.para("Een week plannen vraagt om tijdwoorden. Deze week: 時間軸 (tijdlijn), 取捨 (kiezen), 開幕 (opening) en 閉幕 (sluiting).", 22)
c.expl("Vier planwoorden in dit nummer: 時間軸, 取捨, 開幕, 閉幕.")
c.para("時間軸 is een tijdlijn — vijf belangrijke data op één lijn. 取捨 betekent kiezen: je kunt niet alles zien. 開幕 is een opening; 閉幕 is een sluiting — deTour sluit op 29 nov.", 22)
c.ex("B2", "單選", "A", "MegaBox opent op 23 nov., de eerste markering.",
     "時間軸上，最早開始的是哪一件大事？", opts=["A. MegaBox開幕", "B. 爵士閉幕", "C. 電競總決賽"], size=22, gap=10)
c.ex("B2", "完成句子", "時間軸", "Lees de tijdlijn om de week te plannen.",
     "先看___，再決定去哪一件。", instr="Invullen", size=22, gap=10)
c.ex("B2", "單選", "C", "deTour sluit op 29 nov.",
     "deTour設計節哪天閉幕？", opts=["A. 11月22日", "B. 11月24日", "C. 11月29日"], size=22, gap=10)
c.ex("B2", "完成句子", "取捨", "Je kunt niet alles zien: kies.",
     "五件大事同一週，要學會___。", instr="Invullen", size=22, gap=10)
c.para("Je hebt niet veel planwoorden nodig — leer er vier en de week voelt dichterbij.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「deTour 11月20日到12月29日」", "→「deTour 11月20日到11月29日，一共10天」", "deTour duurt van 20 tot 29 nov., 10 dagen — niet tot 29 dec."),
    ("「黑色星期五是11月28日」", "→「黑色星期五是11月27日（週五），11月28日是週六」", "Black Friday is op vrijdag 27 nov.; 28 nov. is zaterdag."),
    ("「主燈秀每小時一次」", "→「主燈秀每半小時一次，17:30到23:00一共12場」", "De hoofdlichtshow is elk halfuur: 12 voorstellingen van 17:30 tot 23:00."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易錯診所　Foutenkliniek", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「一到週末，耶誕城就熱鬧起來。」 — 一…就… betekent zodra X, dan Y. Maak je eigen: 一看到聖誕樹，就想拍照 (zodra je de boom ziet, wil je een foto maken)."
wcn = "Kader: 一…就… — zodra X, dan Y. Maak je eigen zin."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　Zinspatroon", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：上週日，我穿紅色衣服去看封王遊行，為龍隊喝采。晚上回家看金馬獎轉播，等得獎名單揭曉。這個週末，我想去新北耶誕市集看電競總決賽。——台北小讀者（編輯範例）」"
lcn = "Voorbeeldbrief van de redactie — geen echte brief. Opmerking: VOL.4 beloofde echte brieven; er kwam geen op tijd voor de druk. Het voorbeeld blijft, de uitnodiging blijft open."
lt2 = "延期披露：VOL.4曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "讀者園地　Lezershoek", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本週金句　Zinnen van de week — woord voor woord uit de artikelen van dit nummer", 27, "sans", True, OLIVE)
quotes = [
    ("「得獎名單在典禮當天晚上揭曉」", "De winnaars worden die avond zelf bekendgemaakt.", "p. 1"),
    ("「封王遊行從天母棒球場出發」", "De kampioensparade vertrekt vanaf het Tianmu Baseball Stadium.", "p. 1"),
    ("「小雪之後，天氣一天比一天冷」", "Na Xiaoxue wordt elke dag kouder dan de vorige.", "p. 2"),
    ("「主燈秀每半小時一次，每次5分鐘」", "De hoofdlichtshow elk halfuur, telkens 5 minuten.", "p. 2"),
    ("「得獎片進戲院，不要錯過」", "De winnende films komen in de bioscoop — mis ze niet.", "p. 3"),
    ("「不完美，更美好」", "Beter, niet perfect.", "p. 3"),
    ("「穿上紅色衣服，一起上街為龍隊喝采」", "Draag rood, ga de straat op, moedig de Dragons aan.", "p. 4"),
    ("「香港聖誕，從中環開始」", "Kerstmis in Hongkong begint in Central.", "p. 5"),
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
p.text(MX + 28, py + 44, "下期預告　Volgende week (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：金馬獎得獎名單完整報導、得獎片進戲院、聖誕市集與耶誕演唱會，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
