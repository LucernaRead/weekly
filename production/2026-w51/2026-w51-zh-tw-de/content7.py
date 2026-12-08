# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-de/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Sprachfokus", "Lucerna", "語言聚焦　三個級別　三個主題　Drei Stufen, drei Themen")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　流星雨的話　Meteorwörter", 25)
a.para("Die Sternschnuppen sind da — lerne zuerst vier Wörter: 流星雨, 極大期, 輻射點, 火流星.", 22)
a.expl("Vier Sternschnuppen-Wörter: 流星雨, 極大期, 輻射點, 火流星.")
a.para("流星雨 heißt: viele Sternschnuppen auf einmal; 極大期 ist die Zeit mit den meisten Sternschnuppen; 輻射點 ist der Punkt, von dem die Sternschnuppen zu kommen scheinen; 火流星 ist eine besonders helle Sternschnuppe. Die Geminiden erreichen ihr Maximum am 14. Dez. um 22:00 Uhr.", 22)
a.ex("A2", "完成句子", "極大期", "Maximum der Geminiden: 14. Dez., 22:00 Uhr.",
     "雙子座流星雨12月14日晚上10點到___。", instr="Lückentext", size=22, gap=10)
a.ex("A2", "單選", "A", "Mutterkörper: Asteroid 3200 Phaethon.",
     "雙子座流星雨的母體是什麼？", opts=["A. 小行星3200法厄同", "B. 哈雷彗星", "C. 月亮"], size=22, gap=10)
a.ex("A2", "完成句子", "火流星", "Geminiden: oft helle Feuerkugeln (火流星).",
     "雙子座流星雨常常出現明亮的___。", instr="Lückentext", size=22, gap=10)
a.ex("A2", "單選", "C", "Sternschnuppen: mit bloßem Auge, kein Teleskop.",
     "看流星雨需要望遠鏡嗎？", opts=["A. 需要", "B. 需要兩支", "C. 不用，肉眼就能看"], size=22, gap=10)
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
b.head("B1　漲價與福袋的話　Preiswörter", 25)
b.para("Zum Jahresende braucht man Wörter für Preise und Glücksbeutel: 漲價, 福袋, 兌換, 刪帳號.", 22)
b.expl("Vier Wörter zum Jahresende: 漲價, 福袋, 兌換, 刪帳號.")
b.para("漲價: etwas wird teurer; 福袋: ein Beutel voller Überraschungen; 兌換: Punkte gegen etwas eintauschen; 刪帳號: ein Konto löschen. 50嵐 im Norden ab 30. Dez. teurer, Health Coins ab 1.000 einlösbar, LINE nur mit Facebook braucht bis 31. Dez. eine Nummer.", 22)
b.ex("B1", "完成句子", "漲價", "50嵐 im Norden erhöht ab 30. Dez. die Preise.",
     "北區50嵐12月30日起___。", instr="Lückentext", size=22, gap=10)
b.ex("B1", "單選", "B", "Ein Hi-Life-Glücksbeutel kostet NT$249.",
     "萊爾富福袋一袋幾元？", opts=["A. 231元", "B. 249元", "C. 10元"], size=22, gap=10)
b.ex("B1", "完成句子", "兌換", "Health Coins kann man ab 1.000 Stück einlösen.",
     "健康幣滿1,000幣可以___。", instr="Lückentext", size=22, gap=10)
b.ex("B1", "單選", "A", "LINE: Telefonnummer bis 31. Dez. hinterlegen.",
     "LINE只綁臉書的帳號，幾號前要綁電話？", opts=["A. 12月31日", "B. 12月14日", "C. 12月20日"], size=22, gap=10)
b.para("Lerne zuerst 漲價, dann 福袋, dann 兌換 und 刪帳號.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　馬拉松的話　Laufwörter", 25)
c.para("Der Marathon kommt — lerne vier Laufwörter: 封路, 起跑, 限額, 金標籤.", 22)
c.expl("Vier Marathonwörter: 封路, 起跑, 限額, 金標籤.")
c.para("封路 heißt: Straßen werden gesperrt; 起跑 ist der Start des Rennens; 限額 ist die maximale Teilnehmerzahl; 金標籤 ist das Gütesiegel von World Athletics für hochklassige Rennen. Der Taipei-Marathon startet am 20. Dez. um 6:30 Uhr, die volle Strecke ist auf 9.000 Läufer begrenzt.", 22)
c.ex("B2", "單選", "C", "Der Taipei-Marathon startet am 20. Dez. um 6:30 Uhr.",
     "臺北馬拉松幾點起跑？", opts=["A. 上午9點", "B. 下午5點", "C. 上午6點半"], size=22.5, gap=10)
c.ex("B2", "完成句子", "封路", "Am Marathontag: Straßensperren in der ganzen Stadt.",
     "馬拉松當天___管制，影響全市交通。", instr="Lückentext", size=22, gap=10)
c.ex("B2", "單選", "B", "Die volle Strecke ist auf 9.000 Läufer begrenzt.",
     "臺北馬拉松全馬限額幾人？", opts=["A. 19,000人", "B. 9,000人", "C. 2.8萬人"], size=22.5, gap=10)
c.ex("B2", "完成句子", "金標籤", "Der Taipei-Marathon ist ein Gold-Label-Rennen.",
     "臺北馬拉松是___賽事。", instr="Lückentext", size=22, gap=10)
c.para("Man braucht nicht viele Laufwörter — lerne vier, und der Marathon ist klar.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「流星雨12月14日白天看」", "→「極大期是12月14日晚上10點，白天看不到流星雨」", "Das Maximum ist um 22:00 Uhr — nicht tagsüber."),
    ("「50嵐漲價是全台一起漲」", "→「這次公告的是北區門市，南北售價本來就不一樣」", "Diesmal haben nur die Filialen im Norden eine Preiserhöhung angekündigt."),
    ("「臺北馬拉松12月19日開跑」", "→「12月19日是耶誕歡樂早餐跑，馬拉松是12月20日星期日早上6點半」", "Am 19. Dez. ist der Frühstückslauf, der Marathon ist am 20. Dez."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易錯診所　Fehlerklinik", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「越晚，流星越多。」Das Muster 越……越…… heißt „je …, desto …“: Wenn das eine zunimmt, nimmt auch das andere zu. Bilde deinen eigenen Satz: ___越___，___越___。"
wcn = "Muster: 越……越……. Probier es mit einem eigenen Satz."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　Satzmuster", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月14日晚上，我想和爸爸去圓山河濱公園看雙子座流星雨，聽說每小時有150顆。12月20日早上，我想去市政府前廣場看臺北馬拉松起跑，幫跑者加油。——台北小讀者（編輯範例）」"
lcn = "Ein Beispielbrief der Redaktion, kein echter Brief. Das Versprechen gilt jetzt für VOL.9."
lt2 = "延期披露：VOL.7曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "讀者園地　Leserecke", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本週金句　Sätze der Woche — wörtlich aus den Artikeln dieser Ausgabe", 27, "sans", True, OLIVE)
quotes = [
    ("「雙子座流星雨今晚到極大」", "Heute Nacht ist das Maximum der Geminiden.", "S. 1"),
    ("「《沙丘》星期二先上，《復聯》星期三接著來」", "Zwei Filme laufen an zwei Tagen hintereinander an.", "S. 3"),
    ("「臺北馬拉松星期日早上六點半起跑」", "Der Marathon startet am Sonntagmorgen.", "S. 4"),
    ("「暖冬還沒走，首波冷氣團還沒來」", "Der Winter ist noch nicht richtig da.", "S. 2"),
    ("「劉德華星期五在紅館開唱」", "Andy Lau singt ab Freitag.", "S. 3"),
    ("「莫內《睡蓮》來台北了」", "Monets Originale sind in Taipei zu sehen.", "S. 3"),
    ("「福袋一袋249元，頭獎是台積電股票」", "Der Hauptpreis des Glücksbeutels ist eine Aktie.", "S. 5"),
    ("「先看時間軸，再排一週的行程」", "Erst die Zeitachse, dann der Plan.", "S. 6"),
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
p.text(MX + 28, py + 44, "下期預告　Nächste Woche (VOL.9)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
