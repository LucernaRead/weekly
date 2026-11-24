# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE FOCUS =================
CURPAGE[0] = 7
p = BSPage4()
p.band("SPRACHE　Language", "Die Lucerna", "A2 → B2　Sätze der Woche & Fehlerklinik　Sentences of the week and the error clinic")

p.para(MX, 226, "Diese Seite gehört der Sprache: drei kleine Lektionen, die Sätze der Woche aus dieser Ausgabe, unsere Fehlerklinik — und Ihre Briefe.", 23, "serif", False, INK, RIGHT - MX, 1.4)
p.para(MX, 262, "This page is all about language: three short lessons, the sentences of the week (all quoted verbatim from this issue), the error clinic — and your letters.", 20, "sans", False, GREY, RIGHT - MX, 1.4)

CTOP, CBOT = 330, 1480
# --- col A2 ---
fa = Flow(p, [(COLX[0], CW)], CTOP, CBOT, tag="P7-A2")
fa.head("A2　NIKOLAUS SAGEN", 24)
fa.para("So sagen Sie Nikolaus: Am 6. Dezember ist Nikolaustag. Mit werden sprechen Sie über die Zukunft: Am 6. Dezember wird die zweite Kerze angezündet.")
fa.box("BEISPIELE　Examples", [("„Am 6. Dezember ist Nikolaustag.“　„Am 6. Dezember wird die zweite Kerze angezündet.“", "serif", False, INK, 21, 1.4)])
fa.ex("A2", "fill-in", "wird", "wird + past participle",
      "Am Sonntag ___ die zweite Kerze angezündet.", instr="Fill in", size=22, gap=8)
fa.ex("A2", "fill-in", "werden", "Plural: werden",
      "Die Stiefel ___ am 5. Dezember vor die Tür gestellt.", instr="Fill in", size=22, gap=8)
fa.ex("A2", "fill-in", "wird", "werden + infinitive: future",
      "Der Nikolaus ___ am 6. Dezember kommen.", instr="Fill in", size=22, gap=8)
fa.ex("A2", "multiple choice", "A", "passive",
      "„Die Kerze wird angezündet“ ist... A. Passiv · B. Perfekt · C. Futur", size=22, gap=8)
fa.end_report()
# --- P7 image: reading room, below the A2 column (col 0 free space) ---
# W48: height 125 (was 145) — keeps the caption clear of the 1548 rule,
# same remedy as W47 D1 (150 -> 145). W49: 115 — the A2 column runs longer.
iy7 = fa.y + 16
image(p, "lesesaal.jpg", COLX[0], iy7, CW, 115)
cy7 = caption(p, COLX[0], iy7 + 120, CW,
              "Der große Lesesaal der Library of Congress in Washington.",
              "Foto: Carol M. Highsmith — public domain")
print("P7 image ends", cy7, "(A2 flow ended", fa.y, ")")
# --- col B1 ---
fb = Flow(p, [(COLX[1], CW)], CTOP, CBOT, tag="P7-B1")
fb.head("B1　VERGLEICHE & GRÜNDE", 24)
fb.para("Vergleichen geht mit dem Komparativ: Der Dezember ist kälter als der November. Gründe geben Sie mit weil: Ich backe Plätzchen, weil der Nikolaus kommt — das Verb steht am Ende des Satzes.")
fb.box("BEISPIELE　Examples", [("„Der Dezember ist kälter als der November.“　„Ich backe Plätzchen, weil der Nikolaus kommt.“", "serif", False, INK, 21, 1.4)])
fb.ex("B1", "fill-in", "kälter", "kalt → kälter (December colder than November)",
      "Der Dezember ist ___ (kalt) als der November.", instr="Fill in", size=22, gap=8)
fb.ex("B1", "fill-in", "weil", "weil: reason",
      "Es wird früher dunkel, ___ die Tage kürzer werden.", instr="Fill in", size=22, gap=8)
fb.ex("B1", "transformation", "Ich backe Plätzchen, weil der Nikolaus kommt.", "weil: verb last",
      "Ich backe Plätzchen. Der Nikolaus kommt. (weil) → ___", instr="Rewrite", size=22, gap=8)
fb.ex("B1", "multiple choice", "A", "kälter als = colder than",
      "„Kälter als sonst“ means... A. colder than usual · B. the same as usual · C. hotter than usual", size=22, gap=8)
fb.end_report()
# --- col B2 ---
fc = Flow(p, [(COLX[2], CW)], CTOP, CBOT, tag="P7-B2")
fc.head("B2　MEINUNG SAGEN", 24)
fc.para("Eine Meinung sagen Sie höflich so: Meiner Meinung nach ... Oder: Ich finde, dass ... — bei dass steht das Verb am Ende! Nicht sicher? Dann: Es ist fraglich, ob ...")
fc.box("BEISPIELE　Examples", [("„Meiner Meinung nach braucht der Dezember Stille.“　„Niemand weiß, ob die Stromsteuer nach 2027 niedrig bleibt.“", "serif", False, INK, 21, 1.4)])
fc.ex("B2", "fill-in", "ob", "ob: indirect question",
      "Ich weiß nicht, ___ der Bundestag die Stromsteuer-Senkung beschließt.", instr="Fill in", size=22, gap=8)
fc.ex("B2", "fill-in", "fraglich", "fraglich: whether … is still doubtful",
      "Es ist ___ , ob die Stromsteuer nach 2027 niedrig bleibt.", instr="Fill in", size=22, gap=8)
fc.ex("B2", "transformation", "Ich finde, dass der Haushalt eine Einigung braucht.", "dass: verb last",
      "Ich finde: Der Haushalt braucht eine Einigung. (dass) → ___", instr="Rewrite", size=22, gap=8)
fc.ex("B2", "multiple choice", "B", "polite opinion",
      "„Die Märkte brauchen Ruhe“ höflich sagen: A. „Ruhe, sofort!“ · B. „Meiner Meinung nach brauchen die Märkte Ruhe.“ · C. „Die Politik macht alles falsch.“", size=22, gap=8)
fc.end_report()

# --- col 3 rail: toolbox + readers + word (post-patch geometry: gap 6, pad 110) ---
ix = COLX[3]
tb = ["6. Dezember = 6 December",
      "der Nikolaus = St Nicholas",
      "Das Ergebnis steht noch aus. = The result is not out yet (at press time)",
      "Es wird gespielt. = The match will be played (passive)",
      "Meiner Meinung nach = In my opinion",
      "Es ist fraglich, ob ... = Whether … is open"]
tbh = 62 + sum(len(wrap(t, "serif", False, 20.5, CW - 44)) * 29.5 + 6 for t in tb) + 110
p.rect(ix, CTOP, CW, tbh, fill=BOX)
yy3 = CTOP + 16
p.text(ix + 22, yy3 + 26, "DER WERKZEUGKASTEN　Toolbox", 21, "sans", True, OLIVE)
yy3 += 52
for t in tb:
    yy3 = p.para(ix + 22, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 44, 1.42) + 6
ry = CTOP + tbh + 16
label = "Ein Beispiel der Redaktion!"
defer = "Bis Redaktionsschluss keine Briefe oder Texte — sie erscheinen in VOL.7."
reader = "„Liebe Lucerna, am Sonntag zünde ich die zweite Kerze an. Am 5. Dezember stelle ich abends meine Stiefel vor die Tür. Viele Grüße — die Redaktion“"
invite = "Schreiben Sie uns Ihre Sätze und Ihre Texte von Seite 8! Die besten echten Briefe drucken wir in VOL.7."
chinese = "Editor's example, not a real letter: nothing had arrived by press time — see VOL.7. Send us your work; the best will appear in VOL.7."
rh = 62 + 30 + len(wrap(label, "sans", True, 20, CW - 44)) * 29 \
    + len(wrap(defer, "serif", False, 20.5, CW - 44)) * 29.5 + 8 \
    + len(wrap(reader, "serif", False, 21, CW - 44)) * 30 + 8 \
    + len(wrap(invite, "serif", False, 20.5, CW - 44)) * 29.5 + 8 \
    + len(wrap(chinese, "sans", False, 19.5, CW - 44)) * 28 + 40 + 16
p.rect(ix, ry, CW, rh, fill="#f0eee5")
yy3 = ry + 16
p.text(ix + 22, yy3 + 26, "LESERBRIEFE　Readers' letters", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 20, label, 20, "sans", True, OLIVE, CW - 44, 1.42)
yy3 = p.para(ix + 22, yy3 + 20.5, defer, 20.5, "serif", False, INK, CW - 44, 1.42) + 8
yy3 = p.para(ix + 22, yy3 + 21, reader, 21, "serif", False, INK, CW - 44, 1.42) + 8
yy3 = p.para(ix + 22, yy3 + 20.5, invite, 20.5, "serif", False, INK, CW - 44, 1.42) + 8
p.para(ix + 22, yy3 + 19.5, chinese, 19.5, "sans", False, GREY, CW - 44, 1.42)
wy3 = ry + rh + 16
p.rect(ix, wy3, CW, 150, fill=BOX)
p.text(ix + 22, wy3 + 40, "NOCH EIN WORT　One more word", 22, "sans", True, OLIVE)
p.para(ix + 22, wy3 + 78, "«der Nikolaus» (page 3): der Geschenkebringer am 6. Dezember. St Nicholas.", 20.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", wy3 + 150)

# --- phrases of the week (verbatim from this issue) ---
py = 1560
p.hline(MX, RIGHT, py - 12, OLIVE, 2)
p.text(MX, py + 28, "SÄTZE DER WOCHE　Sentences of the week", 28, "sans", True, OLIVE)
p.text(RIGHT, py + 28, "Quoted verbatim from this issue　Source in brackets", 20, "sans", False, GREY, anchor="end")
phrases = [
    ("Der Nikolaus kommt in der Nacht vom 5. auf den 6. Dezember.", "St Nicholas comes in the night from 5 to 6 December.", "Seite 3 · A2"),
    ("Am Dienstag, dem 1. Dezember, öffnet sich das erste Türchen des Adventskalenders.", "On Tuesday, 1 December, the first little door of the Advent calendar opens.", "Seite 2 · A2"),
    ("Der Striezelmarkt in Dresden ist der älteste Weihnachtsmarkt Deutschlands.", "The Dresden Christmas market is Germany's oldest Christmas market.", "Seite 2 · A2"),
    ("Die Märkte sind in dieser Woche in vollem Gang.", "This week, the markets are open everywhere.", "Seite 2 · A2"),
    ("Hinter jedem Türchen wartet eine kleine Überraschung.", "Behind every little door waits a small surprise.", "Seite 2 · A2"),
    ("Die Bayern spielen am Freitagabend gegen Paderborn.", "Bayern play Paderborn on Friday evening.", "Seite 4 · B1"),
    ("Die Politik rechnet, die Märkte leuchten: Der Dezember kann beides.", "Politics counts the money, the markets glow with light: December has both.", "Seite 6 · B2"),
    ("Am Sonntag beginnt die zweite Adventswoche — mit Kerzen, Liedern und dem Nikolaus.", "On Sunday, the second week of Advent begins — with candles, songs and St Nicholas.", "Seite 6 · B2"),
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

# --- error clinic ---
ey = 2020
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "FEHLERKLINIK　Error clinic", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Learners' four most common mistakes　Correct them first, then check", 20, "sans", False, GREY, anchor="end")
clinic = [
    ("Am Sonntag die Kinder zünden die zweite Kerze an.", "Am Sonntag zünden die Kinder die zweite Kerze an.", "Verb second: even when the subject is not first, the verb stays second."),
    ("Halb neun ist 9.30 Uhr.", "Halb neun ist 8.30 Uhr.", "halb neun = half past eight (before neun)."),
    ("Die Mannschaft ist nach Berlin gereist am Montag.", "Die Mannschaft ist am Montag nach Berlin gereist.", "Perfekt: participle last"),
    ("Er fragt, ob spielt die Nationalelf am Montag?", "Er fragt, ob die Nationalelf am Montag spielt.", "ob: verb last"),
]
for i, (wrong, right, note) in enumerate(clinic):
    cx = COLX[i]
    p.text(cx, ey + 84, "FALSCH", 19, "sans", True, OLIVE)
    yy = p.para(cx, ey + 112, wrong, 20.5, "serif", False, INK, CW, 1.38)
    p.text(cx, yy + 28, "RICHTIG", 19, "sans", True, OLIVE)
    yy = p.para(cx, yy + 56, right, 20.5, "serif", True, INK, CW, 1.38)
    p.para(cx, yy + 26, note, 19, "sans", False, GREY, CW, 1.35)

# --- next issue teaser ---
ty = 2400
p.rect(MX, ty, RIGHT - MX, 130, fill=CLOTH)
p.text(MX + 26, ty + 46, "IN DER NÄCHSTEN AUSGABE　Next issue (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 26, ty + 82, "Sonntag, 13. Dezember: Der dritte Advent beginnt. Dazu die Ergebnisse vom 12. Spieltag und vom DFB-Pokal, die Handball-EM geht weiter — und Ihre Briefe: Die besten echten Briefe erscheinen in VOL.7!", 21, "serif", False, "#cac8ba", RIGHT - MX - 52, 1.4)
p.foot(7)
p.save(f"{OUT}/p7-sprache.svg")
print("P7 saved, exercises so far:", len(REG))
