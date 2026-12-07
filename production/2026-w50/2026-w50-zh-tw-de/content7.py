# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-de/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Sprachfokus", "Lucerna", "語言聚焦　三個級別　三個主題　Drei Stufen, drei Themen")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕市集的話　Marktwörter", 25)
a.para("Weihnachten ist da — lerne zuerst vier Wörter: 聖誕, 市集, 燈飾, 熱紅酒.", 22)
a.expl("Vier Weihnachtswörter: 聖誕, 市集, 燈飾, 熱紅酒.")
a.para("聖誕 heißt Weihnachten; 市集 ist ein Markt; 燈飾 sind Weihnachtslichter; 熱紅酒 ist erhitzter Rotwein — an kalten Tagen ein warmes Getränk. Der deutsche Weihnachtsmarkt in Taipei öffnet am 11. Dez., mit 84 Ständen, sonntags bis 20:00 Uhr.", 22)
a.ex("A2", "完成句子", "燈飾", "Christmaslands Lichter sind wunderschön.",
     "耶誕城的___很漂亮，晚上去最美。", instr="Lückentext", size=22, gap=10)
a.ex("A2", "單選", "A", "Weihnachtsmarkt Taipei: Yuanshan Expo Park.",
     "德國聖誕市集台北場在哪裡？", opts=["A. 圓山花博公園", "B. 市民廣場", "C. 中環"], size=22, gap=10)
a.ex("A2", "完成句子", "熱紅酒", "Wenn es kalt ist, wärmt heißer Glühwein auf.",
     "德國市集有熱___。", instr="Lückentext", size=22, gap=10)
a.ex("A2", "單選", "C", "Sonntags bis 20:00 Uhr.",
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
b.head("B1　演唱會的話　Konzertwörter", 25)
b.para("Konzerte haben auch ihre eigenen Wörter: 壓軸, 開場, 完售, 最終回.", 22)
b.expl("Vier Konzertwörter: 壓軸, 開場, 完售, 最終回.")
b.para("壓軸 ist der letzte Sänger auf der Bühne; 開場 der erste; 完售 heißt alle Karten ausverkauft; 最終回 ist die letzte Show einer Tour. Die 100.000 AAA-Karten für zwei Tage sind ausverkauft, und Rene Liu singt am 5. Dez. das 《飛行日》-Finale.", 22)
b.ex("B1", "完成句子", "壓軸", "Crowd Lu ist der Schlussact am 12. Dez.",
     "盧廣仲是12月12日的___。", instr="Lückentext", size=22, gap=10)
b.ex("B1", "單選", "B", "Die AAA-Karten für zwei Tage sind alle ausverkauft.",
     "AAA兩天的門票怎麼樣？", opts=["A. 還有很多票", "B. 全部賣完了", "C. 還沒開始賣"], size=22, gap=10)
b.ex("B1", "完成句子", "最終回", "《飛行日》-Finale: Taipei Arena.",
     "劉若英《飛行日》巡演的___在台北小巨蛋。", instr="Lückentext", size=22, gap=10)
b.ex("B1", "單選", "A", "JANNABIs Taipei-Show beginnt um 18:00 Uhr.",
     "12月5日JANNABI台北場幾點開始？", opts=["A. 18:00", "B. 19:30", "C. 18:30"], size=22, gap=10)
b.para("Lerne zuerst 壓軸, dann 開場, dann 完售 und 最終回.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與選擇　Zeit & Wahl", 25)
c.para("Um eine Woche zu planen, braucht man Zeitwörter: 時間軸, 取捨, 同夜, 預算.", 22)
c.expl("Vier Planungswörter: 時間軸, 取捨, 同夜, 預算.")
c.para("時間軸 ist eine Linie mit den wichtigen Terminen jedes Tages. 取捨 heißt auswählen: Man kann nicht alles sehen, also wählt man zuerst eine Sache. 同夜 heißt dieselbe Nacht — am 12. Dez. gibt es in Taipei und New Taipei Konzerte. 預算 ist, wie viel Geld man ausgeben will.", 22)
c.ex("B2", "單選", "C", "Zeitachse beginnt: Großer Schnee + Odd Lots.",
     "時間軸上，12月12日之前最早的是哪一件？", opts=["A. 演唱會", "B. 菊展閉幕", "C. 大雪、零股新制"], size=22.5, gap=10)
c.ex("B2", "完成句子", "時間軸", "Erst Zeitachse, dann entscheiden.",
     "先看___，再決定去哪一件。", instr="Lückentext", size=22, gap=10)
c.ex("B2", "單選", "B", "Am Abend des 12. Dez. gibt es zwei große Shows.",
     "12月12日同一晚有幾場大秀？", opts=["A. 1場", "B. 2場", "C. 4場"], size=22.5, gap=10)
c.ex("B2", "完成句子", "取捨", "Man kann nicht alles sehen — man muss auswählen lernen.",
     "同一天看不完所有活動，要學會___。", instr="Lückentext", size=22, gap=10)
c.para("Man braucht nicht viele Zeitwörter — lerne vier, und die Woche ist klar.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「阿凡達12月19日上映」", "→「《阿凡達：火與燼》典藏版12月8日發行；12月19日是去年首映一週年，不是新上映」", "Der 19. Dez. ist der erste Jahrestag der Premiere vom letzten Jahr; die Sammleredition erscheint am 8. Dez."),
    ("「德國市集台北場星期日到晚上9點」", "→「台北場星期日到晚上8點，星期五、六才到晚上9點」", "Sonntags bis 20:00 Uhr, nicht 21:00 Uhr."),
    ("「TPBL 12月11日是星期六」", "→「12月11日是星期五，12日是星期六，13日是星期日」", "Der 11. Dez. ist ein Freitag, der 12. ein Samstag, der 13. ein Sonntag."),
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
wt = "「耶誕城不但有演唱會，而且有聖誕市集。」Das Muster 不但……而且…… heißt „nicht nur …, sondern auch …“. Bilde deinen eigenen Satz: ___不但___，而且___."
wcn = "Muster: 不但……而且……. Probier es mit einem eigenen Satz."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　Satzmuster", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月12日晚上，我想和爸爸去新北市民廣場看耶誕城演唱會，看盧廣仲壓軸。12月13日，我想去士林官邸看菊展，菊展那天閉幕。——台北小讀者（編輯範例）」"
lcn = "Ein Beispielbrief der Redaktion, kein echter Brief. Das Versprechen gilt jetzt für VOL.8."
lt2 = "延期披露：VOL.6曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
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
    ("「盧廣仲和玖壹壹壓軸登場」", "Crowd Lu und Nine One One sind die Schlussacts.", "S. 1"),
    ("「大雪在12月7日報到」", "„Großer Schnee“ beginnt am 7. Dez.", "S. 2"),
    ("「德國聖誕市集台北場開幕」", "Der deutsche Weihnachtsmarkt in Taipei öffnet am 11. Dez.", "S. 1"),
    ("「香港冬日巡禮有三區小鎮」", "Hongkongs WinterFest hat drei Stadtteile: Central, Tsim Sha Tsui, Causeway Bay.", "S. 3"),
    ("「菊展12月13日閉幕」", "Die Chrysanthemenausstellung endet am 13. Dez.", "S. 3"),
    ("「TPBL本週四場比賽」", "Die TPBL hat diese Woche vier Spiele.", "S. 4"),
    ("「Stray Kids台北只有一場」", "Stray Kids spielen nur eine Show in Taipei.", "S. 5"),
    ("「先選一件，其他的留到下次」", "Wähle zuerst eine Sache aus, und lass den Rest für das nächste Mal.", "S. 6"),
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
p.text(MX + 28, py + 44, "下期預告　Nächste Woche (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：德國聖誕市集桃園場開幕、HBL複賽新竹開打、台中耶誕嘉年華，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
