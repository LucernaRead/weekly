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
p.para(MX, 262, "このページのレッスン、例文、練習問題、読者の手紙はすべてドイツ語です。解説は短くやさしく、各コラムのレベルに合わせています。", 20, "sans", False, GREY, RIGHT - MX, 1.4)

CTOP, CBOT = 330, 1480
fa = Flow(p, [(COLX[0], CW)], CTOP, CBOT, tag="P7-A2")
fa.head("A2　TRENNBARE VERBEN", 24)
fa.para("Viele Verben trennen sich: zurückkommen, anfangen, aufstehen. Der erste Teil geht ans Satzende: „Am Montag komme ich zurück.“ „Die Schule fängt an.“ „Ich stehe früh auf.“ Das Verb bleibt an zweiter Stelle.")
fa.box("BEISPIELE", [("„Ich komme am Montag zurück.“　„Die Schule fängt an.“　„Stehst du früh auf?“", "serif", False, INK, 21, 1.4)])
fa.ex("A2", "穴埋め", "zurück", "zurückkommen: komme … zurück",
      "Am Montag komme ich aus den Ferien ___.", instr="補う", size=22, gap=8)
fa.ex("A2", "穴埋め", "an", "anfangen: fängt … an",
      "Die Schule fängt am 4. Januar ___.", instr="補う", size=22, gap=8)
fa.ex("A2", "穴埋め", "auf", "aufstehen: stehe … auf",
      "Ich stehe am Montag früh ___.", instr="補う", size=22, gap=8)
fa.ex("A2", "選択問題", "A", "動詞は2番目、分離部分は文末",
      "„Am Mittwoch habe ich frei.“ Das Verb steht... A. an zweiter Stelle · B. am Ende · C. am Anfang", size=22, gap=8)
fa.end_report()
iy7 = fa.y + 16
image(p, "lesesaal.jpg", COLX[0], iy7, CW, 115)
cy7 = caption(p, COLX[0], iy7 + 120, CW,
              "Der große Lesesaal der Library of Congress in Washington.",
              "写真: Carol M. Highsmith — public domain")
print("P7 image ends", cy7, "(A2 flow ended", fa.y, ")")
fb = Flow(p, [(COLX[1], CW)], CTOP, CBOT, tag="P7-B1")
fb.head("B1　OBWOHL & TROTZDEM", 24)
fb.para("Gegensätze: „Obwohl“ schickt das Verb ans Ende: „Obwohl kein Feiertag ist, kommen die Sternsinger.“ „Trotzdem“ steht am Anfang, Verb an zweiter Stelle: „Es ist kein Feiertag. Trotzdem kommen die Sternsinger.“")
fb.box("BEISPIELE", [("„Obwohl es kalt ist, laufen wir.“　„Es ist kalt. Trotzdem laufen wir.“", "serif", False, INK, 21, 1.4)])
fb.ex("B1", "穴埋め", "Obwohl", "obwohl＋動詞は文末",
      "___ kein Feiertag ist, kommen die Sternsinger.", instr="補う", size=22, gap=8)
fb.ex("B1", "穴埋め", "Trotzdem", "trotzdem＋動詞は2番目",
      "Es ist kein Feiertag. ___ kommen die Sternsinger.", instr="補う", size=22, gap=8)
fb.ex("B1", "穴埋め", "ist", "obwohlの後では動詞は文末",
      "Obwohl die Schule wieder da ___, ist es noch ruhig.", instr="補う", size=22, gap=8)
fb.ex("B1", "選択問題", "A", "obwohl：動詞は文末へ",
      "Nach „obwohl“ steht das Verb... A. am Ende · B. an zweiter Stelle · C. am Anfang", size=22, gap=8)
fb.end_report()
fc = Flow(p, [(COLX[2], CW)], CTOP, CBOT, tag="P7-B2")
fc.head("B2　WÜNSCHE: KONJUNKTIV II", 24)
fc.para("Wünsche für das neue Jahr: „Ich hätte gern mehr Zeit.“ „Es wäre schön, wenn alle frei hätten.“ „Ich würde gern in Bayern wohnen.“ hätte, wäre und würde + Infinitiv machen den Satz weich und höflich.")
fc.box("BEISPIELE", [("„Ich hätte gern einen Feiertag.“　„Es wäre schön.“　„Ich würde gern reisen.“", "serif", False, INK, 21, 1.4)])
fc.ex("B2", "穴埋め", "hätte", "habenの接続法II",
      "Ich ___ gern mehr Zeit für Deutsch.", instr="補う", size=22, gap=8)
fc.ex("B2", "穴埋め", "wäre", "seinの接続法II",
      "Es ___ schön, wenn alle Länder frei hätten.", instr="補う", size=22, gap=8)
fc.ex("B2", "文の組み立て", "Ich würde gern in Bayern wohnen.", "würde＋不定詞は文末",
      "Ich will in Bayern wohnen. (höflich, mit „würde“) → ___", instr="書き換える", size=22, gap=8)
fc.ex("B2", "選択問題", "B", "würde＋不定詞",
      "„Ich würde gern reisen“ heißt... A. Ich reise jetzt. · B. Ich möchte reisen. · C. Ich bin gereist.", size=22, gap=8)
fc.end_report()

ix = COLX[3]
tb = ["6. Januar = 三王の日（公現祭）",
      "20*C+M+B+27 = ドアのチョーク書き",
      "Ich komme zurück. = 分離動詞",
      "Es steht noch aus. = 結果はまだ出ていません。",
      "obwohl ... , trotzdem ... = 対比",
      "Ich hätte gern ... = 丁寧な願い"]
tbh = 62 + sum(len(wrap(t, "serif", False, 20.5, CW - 44)) * 29.5 + 6 for t in tb) + 110
p.rect(ix, CTOP, CW, tbh, fill=BOX)
yy3 = CTOP + 16
p.text(ix + 22, yy3 + 26, "DER WERKZEUGKASTEN", 23, "sans", True, OLIVE)
yy3 += 52
for t in tb:
    yy3 = p.para(ix + 22, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 44, 1.42) + 6
ry = CTOP + tbh + 16
label = "Ein Beispiel der Redaktion!"
defer = "締め切りまでに本物の読者の手紙は届きませんでした [TO-FILL 12 · fällig vor VOL.12] — VOL.12に掲載します。"
reader = "„Liebe Lucerna, am 6. Januar habe ich frei, weil ich in Bayern arbeite. Am Freitag schaue ich die Bundesliga. Mein Vorsatz: mehr Deutsch! Viele Grüße — die Redaktion“"
invite = "Schreiben Sie uns Ihre Sätze und Ihre Texte von Seite 8! Die besten echten Briefe drucken wir in VOL.12."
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
p.para(ix + 22, wy3 + 78, "«der Feiertag» (1ページ): 働かない日。でも、どの州でも同じではありません。", 20.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", wy3 + 150)

py = 1560
p.hline(MX, RIGHT, py - 12, OLIVE, 2)
p.text(MX, py + 28, "SÄTZE DER WOCHE", 28, "sans", True, OLIVE)
p.text(RIGHT, py + 28, "この号の記事からそのまま引用しています。ページ番号が付いています", 20, "sans", False, GREY, anchor="end")
phrases = [
    ("Am Mittwoch ist in drei Ländern Feiertag.", "13の州は働きます。", "Seite 1 · A2"),
    ("In dreizehn Ländern ist ein normaler Arbeitstag.", "1月6日です。", "Seite 1 · A2"),
    ("Der Wecker klingelt wieder früh.", "月曜日に学校が始まります。", "Seite 2 · A2"),
    ("Das Thema 2027 heißt: „Gutes Essen, starke Kinder — Sternsingen für gesunde Ernährung“.", "ドアのチョーク書き。", "Seite 3 · A2"),
    ("Eine Woche, fünf Sportarten — der Winter hat keine Pause.", "決勝の週。", "Seite 4 · B1"),
    ("Probieren zählt, nicht Perfektion.", "Dry January und Veganuary.", "Seite 5 · B1"),
    ("Wer Deutschland verstehen will, muss sechzehn Kalender lesen.", "連邦制。", "Seite 6 · B2"),
    ("Drei Länder haben frei, dreizehn arbeiten — und alle feiern denselben Tag auf ihre Weise.", "まだ開かれた問い。", "Seite 6 · B2"),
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
p.text(RIGHT, ey + 28, "学習者がよくする4つの間違い。まず自分で直して、比べてください", 20, "sans", False, GREY, anchor="end")
clinic = [
    ("Am Montag ich komme zurück.", "Am Montag komme ich zurück.", "動詞は2番目に来ます。時間の表現が最初にあっても同じです。„zurück“の部分は文末に行きます。"),
    ("Obwohl ist kein Feiertag, kommen die Sternsinger.", "Obwohl kein Feiertag ist, kommen die Sternsinger.", "„obwohl“の後では、動詞は従属節の文末に来ます。2番目ではありません。"),
    ("Ich habe gern mehr Zeit.", "Ich hätte gern mehr Zeit.", "願いには接続法IIを使います。hätte gern、wäre schön、würde gernです。"),
    ("Die Schule anfängt am Montag.", "Die Schule fängt am Montag an.", "分離動詞は分かれます。fängt … anです。最初の部分は文末に来ます。"),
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
p.text(MX + 26, ty + 46, "IN DER NÄCHSTEN AUSGABE　(VOL.12)", 24, "sans", True, ONCLOTH)
p.para(MX + 26, ty + 82, "Bundesliga-Englische Woche (12. bis 14. Januar), Biathlon in Antholz (14. bis 17. Januar), Schulstart in Hessen — und Ihre Briefe!", 21, "serif", False, "#cac8ba", RIGHT - MX - 52, 1.4)
p.foot(7)
p.save(f"{OUT}/p7-sprache.svg")
print("P7 saved, exercises so far:", len(REG))
