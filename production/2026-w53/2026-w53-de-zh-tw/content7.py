# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("SPRACHE", "Die Lucerna", "A2 → B2　Sätze der Woche & Fehlerklinik")

p.para(MX, 226, "Diese Seite gehört der Sprache: drei kleine Lektionen, die Sätze der Woche aus dieser Ausgabe, unsere Fehlerklinik — und Ihre Briefe.", 23, "serif", False, INK, RIGHT - MX, 1.4)
p.para(MX, 262, "本頁的課程、例句、練習和讀者來信都是德語；講解用繁體中文，簡短好懂，和所在欄的閱讀程度相配。", 20, "sans", False, GREY, RIGHT - MX, 1.4)

CTOP, CBOT = 330, 1480
fa = Flow(p, [(COLX[0], CW)], CTOP, CBOT, tag="P7-A2")
fa.head("A2　DAS WORTFELD SILVESTER", 24)
fa.para("So sprechen Sie über Silvester: Man feiert mit Freunden. Um Mitternacht wünscht man sich ein frohes neues Jahr. Man sagt: „Guten Rutsch!“ Das Feuerwerk leuchtet am Himmel.")
fa.box("BEISPIELE", [("„Guten Rutsch!“　„Frohes neues Jahr!“　„Wir feiern zusammen.“", "serif", False, INK, 21, 1.4)])
fa.ex("A2", "完形填空", "leuchtet", "第三人稱",
      "Das Feuerwerk ___ am Himmel.", instr="填空", size=22, gap=8)
fa.ex("A2", "完形填空", "mit", "可分動詞：mitfeiern → feiere … mit",
      "An Silvester feiere ich in Berlin ___ und tanze bis eins.", instr="填空", size=22, gap=8)
fa.ex("A2", "完形填空", "Jahr", "frohes neues Jahr",
      "Um Mitternacht sagt man: „Frohes neues ___!“", instr="填空", size=22, gap=8)
fa.ex("A2", "選擇題", "A", "反義詞：dunkel",
      "„Hell“ ist das Gegenteil von... A. dunkel · B. warm · C. laut", size=22, gap=8)
fa.end_report()
iy7 = fa.y + 16
image(p, "lesesaal.jpg", COLX[0], iy7, CW, 115)
cy7 = caption(p, COLX[0], iy7 + 120, CW,
              "華盛頓美國國會圖書館的大閱覽室。",
              "照片：Carol M. Highsmith — 公共領域")
print("P7 image ends", cy7, "(A2 flow ended", fa.y, ")")
fb = Flow(p, [(COLX[1], CW)], CTOP, CBOT, tag="P7-B1")
fb.head("B1　KOMPOSITA BAUEN", 24)
fb.para("Lange Wörter baut man aus zwei Wörtern: Silvester + Lauf = Silvesterlauf. Neujahr + s + Springen = Neujahrsspringen. Brück(e) + Tag = Brückentag. Deutschland + Ticket = Deutschlandticket. Manchmal kommt ein s dazu, manchmal fällt ein e weg.")
fb.box("BEISPIELE", [("„Silvesterlauf“　„Neujahrsspringen“　„Brückentag“　„Deutschlandticket“", "serif", False, INK, 21, 1.4)])
fb.ex("B1", "完形填空", "Silvesterlauf", "Silvester + Lauf",
      "Am 31. Dezember laufen viele beim ___ mit.", instr="填空", size=22, gap=8)
fb.ex("B1", "完形填空", "Neujahrsspringen", "Neujahr + s + Springen",
      "Das ___ ist am 1. Januar in Garmisch.", instr="填空", size=22, gap=8)
fb.ex("B1", "完形填空", "Brückentag", "Brück(e) + Tag",
      "Ein ___ liegt zwischen Feiertag und Wochenende.", instr="填空", size=22, gap=8)
fb.ex("B1", "選擇題", "A", "Deutschland + Ticket",
      "„Deutschlandticket“ heißt... A. Deutschland + Ticket · B. Deutsch + Landkarte · C. Ticket + Land", size=22, gap=8)
fb.end_report()
fc = Flow(p, [(COLX[2], CW)], CTOP, CBOT, tag="P7-B2")
fc.head("B2　SICH VORNEHMEN + ZU", 24)
fc.para("Vorsätze bildet man mit „sich vornehmen“ und zu + Infinitiv: „Ich nehme mir vor, weniger Handy zu nutzen.“ Auch „beschlossen“ und „geplant“ muss man unterscheiden: Beschlossen gilt, geplant gilt noch nicht.")
fc.box("BEISPIELE", [("„Ich nehme mir vor, mehr zu laufen.“　„Sie nimmt sich vor, weniger zu rauchen.“", "serif", False, INK, 21, 1.4)])
fc.ex("B2", "完形填空", "vor", "nehme mir … vor",
      "Ich nehme mir ___, mehr Deutsch zu lernen.", instr="填空", size=22, gap=8)
fc.ex("B2", "完形填空", "zu", "zu + 不定式",
      "Sie nimmt sich vor, weniger Handy ___ nutzen.", instr="填空", size=22, gap=8)
fc.ex("B2", "造句", "Er nimmt sich vor, zweimal pro Woche zu laufen.", "sich vornehmen + zu",
      "Er will zweimal pro Woche laufen. (mit „sich vornehmen“) → ___", instr="改寫", size=22, gap=8)
fc.ex("B2", "選擇題", "B", "beschlossen 已生效",
      "„Beschlossen“ heißt... A. Es ist nur ein Plan. · B. Es gilt offiziell. · C. Es ist verboten.", size=22, gap=8)
fc.end_report()

ix = COLX[3]
tb = ["28. Dezember = 12月28日，女子跳台",
      "„Guten Rutsch!“ = 跨年夜的祝福語",
      "zwischen den Jahren = 聖誕節之後的日子",
      "Es steht noch aus. = 結果還沒公布。",
      "beschlossen = 已經生效，geplant = 還沒生效",
      "Meiner Meinung nach ... = 我認為……"]
tbh = 62 + sum(len(wrap(t, "serif", False, 20.5, CW - 44)) * 29.5 + 6 for t in tb) + 110
p.rect(ix, CTOP, CW, tbh, fill=BOX)
yy3 = CTOP + 16
p.text(ix + 22, yy3 + 26, "DER WERKZEUGKASTEN", 23, "sans", True, OLIVE)
yy3 += 52
for t in tb:
    yy3 = p.para(ix + 22, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 44, 1.42) + 6
ry = CTOP + tbh + 16
label = "Ein Beispiel der Redaktion!"
defer = "截稿前沒有收到真正的來信 [TO-FILL 8 · fällig vor VOL.11]——將刊於 VOL.11。"
reader = "„Liebe Lucerna, an Silvester tanze ich in Berlin mit. Am 1. Januar schaue ich das Neujahrsspringen. Mein Vorsatz: mehr Deutsch! Viele Grüße — die Redaktion“"
invite = "Schreiben Sie uns Ihre Sätze und Ihre Texte von Seite 8! Die besten echten Briefe drucken wir in VOL.11."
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
p.para(ix + 22, wy3 + 78, "«der Brückentag»（第2版）：國定假日與週末之間、請假連休的工作日。", 20.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", wy3 + 150)

py = 1560
p.hline(MX, RIGHT, py - 12, OLIVE, 2)
p.text(MX, py + 28, "SÄTZE DER WOCHE", 28, "sans", True, OLIVE)
p.text(RIGHT, py + 28, "逐字引自本期文章——附上版號", 20, "sans", False, GREY, anchor="end")
phrases = [
    ("Am Montag springen die Frauen in Oberstdorf.", "頭一回四站出賽。", "第1版 · A2"),
    ("Die Party ist kostenlos, aber man braucht ein Ticket.", "柏林歡慶「Yeah 27!」。", "第1版 · A2"),
    ("Silvester, der 31. Dezember, ist kein Feiertag.", "店家提早打烊。", "第2版 · A2"),
    ("Das Thema 2027 heißt: „Gutes Essen, starke Kinder“.", "門上的粉筆字。", "第3版 · A2"),
    ("Weiter geht es am Freitag, dem 8. Januar 2027, mit Dortmund gegen Mainz.", "聖誕積分榜。", "第4版 · B1"),
    ("Wichtig: Die Umfrage zeigt Wünsche, keine Garantie — aber ein Anfang ist sie allemal.", "少一點壓力，拜託。", "第5版 · B1"),
    ("Nicht alles, was angekündigt wird, gilt schon.", "已通過，還是只是計畫？", "第6版 · B2"),
    ("Beschlossen oder geplant, erlaubt oder verboten: 2027 beginnt mit klaren Regeln — und einer offenen Debatte.", "懸而未決的問題。", "第6版 · B2"),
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
    ("Am Montag die Frauen springen in Oberstdorf.", "Am Montag springen die Frauen in Oberstdorf.", "動詞放在第二位——就算主詞不在句首也一樣。"),
    ("Der Mindestlohn sinkt auf 14,60 Euro.", "Der Mindestlohn steigt auf 14,60 Euro.", "sinken 是往下，steigen 是往上。14,60 比 13,90 大——所以最低工資調漲。"),
    ("Kommst du nicht mit? — Nein, ich komme mit!", "Kommst du nicht mit? — Doch, ich komme mit!", "對否定問句給肯定回答時，用「Doch!」。"),
    ("Ich freue mich auf Silvester, weil es leuchtet das Feuerwerk.", "Ich freue mich auf Silvester, weil das Feuerwerk leuchtet.", "在 weil 引導的子句裡，動詞放在句尾——不在第二位。"),
]
for i, (wrong, right, note) in enumerate(clinic):
    cx = COLX[i]
    p.text(cx, ey + 84, "FALSCH", 19, "sans", True, OLIVE)
    yy = p.para(cx, ey + 112, wrong, 20.5, "serif", False, INK, CW, 1.38)
    p.text(cx, yy + 28, "RICHTIG", 19, "sans", True, OLIVE)
    yy = p.para(cx, yy + 56, right, 20.5, "serif", True, INK, CW, 1.38)
    p.para(cx, yy + 26, note, 19, "sans", False, GREY, CW, 1.35)

ty = 2400
p.rect(MX, ty, RIGHT - MX, 130, fill=CLOTH)
p.text(MX + 26, ty + 46, "IN DER NÄCHSTEN AUSGABE　(VOL.11)", 24, "sans", True, ONCLOTH)
p.para(MX + 26, ty + 82, "Heilige Drei Könige (Mi., 6. Januar), die Vierschanzen-Finale am 5. und 6. Januar, Tour de Ski in Oberstdorf und der Bundesliga-Neustart am 8. Januar — und Ihre Briefe!", 21, "serif", False, "#cac8ba", RIGHT - MX - 52, 1.4)
p.foot(7)
p.save(f"{OUT}/p7-sprache.svg")
print("P7 saved, exercises so far:", len(REG))
