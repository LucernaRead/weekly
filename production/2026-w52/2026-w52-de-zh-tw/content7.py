# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("SPRACHE", "Die Lucerna", "A2→B2級　本週句子與錯誤診所")

p.para(MX, 226, "這一版專講語言：三堂小課、本期文章中的本週句子、我們的錯誤診所——還有你們的來信。", 23, "serif", False, INK, RIGHT - MX, 1.4)
p.para(MX, 262, "這一版的課文、例句、練習和讀者來信都是德語；講解用繁體中文，簡短易懂，配合各欄的閱讀程度。", 20, "sans", False, GREY, RIGHT - MX, 1.4)

CTOP, CBOT = 330, 1480
fa = Flow(p, [(COLX[0], CW)], CTOP, CBOT, tag="P7-A2")
fa.head("A2　DAS WORTFELD SINGEN", 24)
fa.para("So sprechen Sie über das Singen: Die Kerze leuchtet. Man hält eine Kerze in der Hand. Alle singen zusammen. Das Lied heißt „O du fröhliche“. Man singt im Stadion und zu Hause.")
fa.box("BEISPIELE", [("„Alle singen zusammen.“　„Am Mittwoch singe ich im Stadion mit.“", "serif", False, INK, 21, 1.4)])
fa.ex("A2", "完形填空", "leuchtet", "第三人稱",
      "Die Kerze ___ hell.", instr="填空", size=22, gap=8)
fa.ex("A2", "完形填空", "mit", "可分離動詞：mitsingen → singe … mit",
      "Am Mittwoch singe ich im Stadion ___.", instr="填空", size=22, gap=8)
fa.ex("A2", "完形填空", "Kerzen", "複數：許多蠟燭",
      "Im Stadion leuchten viele ___.", instr="填空", size=22, gap=8)
fa.ex("A2", "選擇題", "A", "反義詞：dunkel（黑暗）",
      "„Hell“ ist das Gegenteil von... A. dunkel · B. warm · C. laut", size=22, gap=8)
fa.end_report()
iy7 = fa.y + 16
image(p, "lesesaal.jpg", COLX[0], iy7, CW, 115)
cy7 = caption(p, COLX[0], iy7 + 120, CW,
              "Der große Lesesaal der Library of Congress in Washington.",
              "Foto: Carol M. Highsmith — public domain")
print("P7 image ends", cy7, "(A2 flow ended", fa.y, ")")
fb = Flow(p, [(COLX[1], CW)], CTOP, CBOT, tag="P7-B1")
fb.head("B1　KOMPOSITA BAUEN", 24)
fb.para("Lange Wörter baut man aus zwei Wörtern: Weihnachts + Singen = Weihnachtssingen. Anpassung + Krise = Anpassungskrise. Winter + Pause = Winterpause. Entlastung + Betrag = Entlastungsbetrag.")
fb.box("BEISPIELE", [("„Weihnachtssingen“　„Anpassungskrise“　„Winterpause“　„Entlastungsbetrag“", "serif", False, INK, 21, 1.4)])
fb.ex("B1", "完形填空", "Weihnachtssingen", "Weihnachts + Singen",
      "Das ___ ist am 23. Dezember im Stadion.", instr="填空", size=22, gap=8)
fb.ex("B1", "完形填空", "Anpassungskrise", "Anpassung + Krise",
      "Die ___ ist das Wort des Jahres.", instr="填空", size=22, gap=8)
fb.ex("B1", "完形填空", "Winterpause", "Winter + Pause",
      "Die Bundesliga macht ___.", instr="填空", size=22, gap=8)
fb.ex("B1", "選擇題", "A", "Entlastung + Betrag",
      "„Entlastungsbetrag“ heißt... A. Entlastung + Betrag · B. Entlastung + Steuer · C. Betrag + Steuer", size=22, gap=8)
fb.end_report()
fc = Flow(p, [(COLX[2], CW)], CTOP, CBOT, tag="P7-B2")
fc.head("B2　DAS PASSIV", 24)
fc.para("Im Passiv steht nicht der Handelnde im Mittelpunkt, sondern das, was geschieht: „Alle singen das Lied.“ wird zu „Das Lied wird gesungen.“ Das Verb „werden“ + Partizip II bildet das Passiv.")
fc.box("BEISPIELE", [("„Das Lied wird gesungen.“　„Der Haushalt wird beraten.“", "serif", False, INK, 21, 1.4)])
fc.ex("B2", "完形填空", "wird", "被動式：werden＋過去分詞",
      "Das Lied ___ im Stadion gesungen.", instr="填空", size=22, gap=8)
fc.ex("B2", "完形填空", "wird", "被動式：werden＋過去分詞",
      "Der Mindestlohn ___ auf 14,60 Euro erhöht.", instr="填空", size=22, gap=8)
fc.ex("B2", "造句", "Über den Haushalt wird am 18. Dezember beraten.", "被動式：wird＋beraten",
      "Der Bundesrat berät am 18. Dezember über den Haushalt. (Passiv) → ___", instr="改寫", size=22, gap=8)
fc.ex("B2", "選擇題", "B", "被動式：焦點在事件本身",
      "„Das Lied wird gesungen“ heißt... A. Die Sänger sind wichtig. · B. Das Lied steht im Mittelpunkt. · C. Das Lied ist falsch.", size=22, gap=8)
fc.end_report()

ix = COLX[3]
tb = ["23. Dezember = 德國齊唱",
      "die Kerze = 蠟製的燈火（蠟燭）",
      "mitsingen = 和別人一起唱",
      "Es steht noch aus. = 結果還沒有出來。",
      "verfallen = 不用就會失效喪失",
      "Meiner Meinung nach ... = 我認為……"]
tbh = 62 + sum(len(wrap(t, "serif", False, 20.5, CW - 44)) * 29.5 + 6 for t in tb) + 110
p.rect(ix, CTOP, CW, tbh, fill=BOX)
yy3 = CTOP + 16
p.text(ix + 22, yy3 + 26, "DER WERKZEUGKASTEN", 23, "sans", True, OLIVE)
yy3 += 52
for t in tb:
    yy3 = p.para(ix + 22, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 44, 1.42) + 6
ry = CTOP + tbh + 16
label = "編輯部的範例！"
defer = "截稿前還沒有收到真正的來信 [TO-FILL 10 · fällig vor VOL.10]——來信將刊登在 VOL.10。"
reader = "„Liebe Lucerna, am Mittwoch singe ich im Stadion mit. An Heiligabend schließen die Geschäfte um 14 Uhr — dann feiern wir zu Hause. Viele Grüße — die Redaktion“"
invite = "把你的句子和第8版的作文寄給我們！最好的真實來信將刊登在 VOL.10。"
rh = 62 + 30 + len(wrap(label, "sans", True, 20, CW - 44)) * 29 \
    + len(wrap(defer, "serif", False, 20.5, CW - 44)) * 29.5 + 8 \
    + len(wrap(reader, "serif", False, 21, CW - 44)) * 30 + 8 \
    + len(wrap(invite, "serif", False, 20.5, CW - 44)) * 29.5 + 8 \
    + 40 + 16
p.rect(ix, ry, CW, rh, fill="#f0eee5")
yy3 = ry + 16
p.text(ix + 22, yy3 + 26, "LESERBRIEFE", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 20, label, 20, "sans", True, OLIVE, CW - 44, 1.42)
yy3 = p.para(ix + 22, yy3 + 20.5, defer, 20.5, "serif", False, INK, CW - 44, 1.42) + 8
yy3 = p.para(ix + 22, yy3 + 21, reader, 21, "serif", False, INK, CW - 44, 1.42) + 8
p.para(ix + 22, yy3 + 20.5, invite, 20.5, "serif", False, INK, CW - 44, 1.42)
wy3 = ry + rh + 16
p.rect(ix, wy3, CW, 150, fill=BOX)
p.text(ix + 22, wy3 + 40, "NOCH EIN WORT", 22, "sans", True, OLIVE)
p.para(ix + 22, wy3 + 78, "«das Weihnachtssingen»（第1版）：成千上萬的人在體育場裡一起唱歌，伴著燭光與歌聲。", 20.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", wy3 + 150)

py = 1560
p.hline(MX, RIGHT, py - 12, OLIVE, 2)
p.text(MX, py + 28, "SÄTZE DER WOCHE", 28, "sans", True, OLIVE)
p.text(RIGHT, py + 28, "逐字摘自本期文章——旁邊標有版號", 20, "sans", False, GREY, anchor="end")
phrases = [
    ("Am Mittwoch, dem 23. Dezember, singt Deutschland im Stadion.", "一個國家一起唱。", "第1版 · A2"),
    ("Das Original kommt aus Berlin: Bei Union Berlin singen die Fans seit 2003.", "一開始只有89人。", "第1版 · A2"),
    ("Heiligabend ist am Donnerstag, dem 24. Dezember — aber er ist kein Feiertag.", "下午2點就打烊。", "第2版 · A2"),
    ("Eine Tasse kostet 2026 im Durchschnitt etwa 4,60 Euro.", "熱紅酒：平均4.60歐元。", "第3版 · A2"),
    ("Kein Fußball an Weihnachten: Die Bundesliga macht Winterpause.", "休賽到1月8日。", "第4版 · B1"),
    ("In den deutschen Top 100 sind schon 54 Weihnachtssongs.", "聖誕節稱霸排行榜。", "第5版 · B1"),
    ("Familien müssen Restbeträge des Jahresbetrags von bis zu 3.539 Euro bis zum 31. Dezember abrufen, sonst verfallen sie.", "不申請領取，就會失去這筆錢。", "第6版 · B2"),
    ("Die Antwort gibt nicht die Sprache, sondern das nächste Jahr.", "今年懸而未決的問題。", "第6版 · B2"),
]
for i, (q, zh, tag) in enumerate(phrases):
    cx = COLX[i % 4]; cyy = py + 56 + (i // 4) * 190
    quote = "„" + q + "“"
    qlines = len(wrap(quote, "serif", True, 20.5, CW))
    p.para(cx, cyy + 21, quote, 20.5, "serif", True, INK, CW, 1.38)
    t_y = cyy + 21 + (qlines - 1) * 28.3 + 36
    tlines = len(wrap(zh, "sans", False, 19, CW))
    p.para(cx, t_y, zh, 19, "sans", False, GREY, CW, 1.35)
    p.text(cx, t_y + (tlines - 1) * 25.6 + 30, tag, 18, "sans", True, OLIVE)

ey = 2020
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "FEHLERKLINIK", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "學習者常犯的四個錯誤——先自己改，再對照", 20, "sans", False, GREY, anchor="end")
clinic = [
    ("Am Mittwoch die Fans singen im Stadion.", "Am Mittwoch singen die Fans im Stadion.", "動詞放在第二位——即使主詞不在句首也一樣。"),
    ("Der Mindestlohn sinkt auf 14,60 Euro.", "Der Mindestlohn steigt auf 14,60 Euro.", "sinken 是下降，steigen 是上升。14.60 比 13.90 多——所以最低工資上升。"),
    ("Der Glühwein kostet fünf Euros.", "Der Glühwein kostet fünf Euro.", "Euro 沒有加 -s 的複數：ein Euro、fünf Euro。不過口語裡會說 die Euros。"),
    ("Ich freue mich auf Heiligabend, weil es leuchten viele Kerzen.", "Ich freue mich auf Heiligabend, weil viele Kerzen leuchten.", "在 weil 引導的子句裡，動詞放在句尾——不是第二位。"),
]
for i, (wrong, right, note) in enumerate(clinic):
    cx = COLX[i]
    p.text(cx, ey + 84, "錯誤", 19, "sans", True, OLIVE)
    yy = p.para(cx, ey + 112, wrong, 20.5, "serif", False, INK, CW, 1.38)
    p.text(cx, yy + 28, "正確", 19, "sans", True, OLIVE)
    yy = p.para(cx, yy + 56, right, 20.5, "serif", True, INK, CW, 1.38)
    p.para(cx, yy + 26, note, 19, "sans", False, GREY, CW, 1.35)

ty = 2400
p.rect(MX, ty, RIGHT - MX, 130, fill=CLOTH)
p.text(MX + 26, ty + 46, "IN DER NÄCHSTEN AUSGABE　(VOL.10)", 24, "sans", True, ONCLOTH)
p.para(MX + 26, ty + 82, "Silvester (Do., 31. Dezember) und Neujahr (Fr., 1. Januar). Dazu Bundesrat-Entscheidung, Sportler des Jahres, 14. Spieltag, Handball-Finale, Darts-WM — und Ihre Briefe!", 21, "serif", False, "#cac8ba", RIGHT - MX - 52, 1.4)
p.foot(7)
p.save(f"{OUT}/p7-sprache.svg")
print("P7 saved, exercises so far:", len(REG))
