# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE FOCUS =================
CURPAGE[0] = 7
p = BSPage4()
p.band("SPRACHE　言語", "Die Lucerna", "A2 → B2　Sätze der Woche & Fehlerklinik　今週の文と間違いクリニック")

p.para(MX, 226, "Diese Seite gehört der Sprache: drei kleine Lektionen, die Sätze der Woche aus dieser Ausgabe, unsere Fehlerklinik — und Ihre Briefe.", 23, "serif", False, INK, RIGHT - MX, 1.4)
p.para(MX, 262, "このページは言葉のページ：3つの短いレッスン、今週の文（今号からの引用）、間違いクリニック — そして読者の手紙。", 20, "sans", False, GREY, RIGHT - MX, 1.4)

CTOP, CBOT = 330, 1480
# --- col A2 ---
fa = Flow(p, [(COLX[0], CW)], CTOP, CBOT, tag="P7-A2")
fa.head("A2　NIKOLAUS SAGEN", 24)
fa.para("So sagen Sie Nikolaus: Am 6. Dezember ist Nikolaustag. Mit werden sprechen Sie über die Zukunft: Am 6. Dezember wird die zweite Kerze angezündet.")
fa.box("BEISPIELE　例", [("„Am 6. Dezember ist Nikolaustag.“　„Am 6. Dezember wird die zweite Kerze angezündet.“", "serif", False, INK, 21, 1.4)])
fa.ex("A2", "穴埋め", "wird", "受動態：wird + 過去分詞",
      "Am Sonntag ___ die zweite Kerze angezündet.", instr="入れよう", size=22, gap=8)
fa.ex("A2", "穴埋め", "werden", "複数形：werden",
      "Die Stiefel ___ am 5. Dezember vor die Tür gestellt.", instr="入れよう", size=22, gap=8)
fa.ex("A2", "穴埋め", "wird", "werden + 不定詞：未来",
      "Der Nikolaus ___ am 6. Dezember kommen.", instr="入れよう", size=22, gap=8)
fa.ex("A2", "選択問題", "A", "受動態",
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
fb.box("BEISPIELE　例", [("„Der Dezember ist kälter als der November.“　„Ich backe Plätzchen, weil der Nikolaus kommt.“", "serif", False, INK, 21, 1.4)])
fb.ex("B1", "穴埋め", "kälter", "kalt → kälter (12月は11月より寒い)",
      "Der Dezember ist ___ (kalt) als der November.", instr="入れよう", size=22, gap=8)
fb.ex("B1", "穴埋め", "weil", "weil：理由",
      "Es wird früher dunkel, ___ die Tage kürzer werden.", instr="入れよう", size=22, gap=8)
fb.ex("B1", "書き換え", "Ich backe Plätzchen, weil der Nikolaus kommt.", "weil：動詞は最後",
      "Ich backe Plätzchen. Der Nikolaus kommt. (weil) → ___", instr="書き換えよう", size=22, gap=8)
fb.ex("B1", "選択問題", "A", "kälter als = 〜より寒い",
      "„Kälter als sonst“ とは... A. いつもより寒い · B. いつもと同じ · C. いつもより暑い", size=22, gap=8)
fb.end_report()
# --- col B2 ---
fc = Flow(p, [(COLX[2], CW)], CTOP, CBOT, tag="P7-B2")
fc.head("B2　MEINUNG SAGEN", 24)
fc.para("Eine Meinung sagen Sie höflich so: Meiner Meinung nach ... Oder: Ich finde, dass ... — bei dass steht das Verb am Ende! Nicht sicher? Dann: Es ist fraglich, ob ...")
fc.box("BEISPIELE　例", [("„Meiner Meinung nach braucht der Dezember Stille.“　„Niemand weiß, ob die Stromsteuer nach 2027 niedrig bleibt.“", "serif", False, INK, 21, 1.4)])
fc.ex("B2", "穴埋め", "ob", "ob：間接疑問文",
      "Ich weiß nicht, ___ der Bundestag die Stromsteuer-Senkung beschließt.", instr="入れよう", size=22, gap=8)
fc.ex("B2", "穴埋め", "fraglich", "fraglich：まだ疑わしい",
      "Es ist ___ , ob die Stromsteuer nach 2027 niedrig bleibt.", instr="入れよう", size=22, gap=8)
fc.ex("B2", "書き換え", "Ich finde, dass der Haushalt eine Einigung braucht.", "dass：動詞は最後",
      "Ich finde: Der Haushalt braucht eine Einigung. (dass) → ___", instr="書き換えよう", size=22, gap=8)
fc.ex("B2", "選択問題", "B", "丁寧な意見",
      "„Die Märkte brauchen Ruhe“ höflich sagen: A. „Ruhe, sofort!“ · B. „Meiner Meinung nach brauchen die Märkte Ruhe.“ · C. „Die Politik macht alles falsch.“", size=22, gap=8)
fc.end_report()

# --- col 3 rail: toolbox + readers + word (post-patch geometry: gap 6, pad 110) ---
ix = COLX[3]
tb = ["6. Dezember = 12月6日",
      "der Nikolaus = 聖ニコラス",
      "Das Ergebnis steht noch aus. = 結果はまだ出ていない (締め切り時点)",
      "Es wird gespielt. = 試合が行われる（受動態）",
      "Meiner Meinung nach = 私の意見では",
      "Es ist fraglich, ob ... = まだ不明"]
tbh = 62 + sum(len(wrap(t, "serif", False, 20.5, CW - 44)) * 29.5 + 6 for t in tb) + 110
p.rect(ix, CTOP, CW, tbh, fill=BOX)
yy3 = CTOP + 16
p.text(ix + 22, yy3 + 26, "DER WERKZEUGKASTEN　道具箱", 22, "sans", True, OLIVE)
yy3 += 52
for t in tb:
    yy3 = p.para(ix + 22, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 44, 1.42) + 6
ry = CTOP + tbh + 16
label = "Ein Beispiel der Redaktion!"
defer = "Bis Redaktionsschluss keine Briefe oder Texte — sie erscheinen in VOL.7."
reader = "„Liebe Lucerna, am Sonntag zünde ich die zweite Kerze an. Am 5. Dezember stelle ich abends meine Stiefel vor die Tür. Viele Grüße — die Redaktion“"
invite = "Schreiben Sie uns Ihre Sätze und Ihre Texte von Seite 8! Die besten echten Briefe drucken wir in VOL.7."
chinese = "編集部による例:手紙は届かず、VOL.7参照。作文を送ってください!"
rh = 62 + 30 + len(wrap(label, "sans", True, 20, CW - 44)) * 29 \
    + len(wrap(defer, "serif", False, 20.5, CW - 44)) * 29.5 + 8 \
    + len(wrap(reader, "serif", False, 21, CW - 44)) * 30 + 8 \
    + len(wrap(invite, "serif", False, 20.5, CW - 44)) * 29.5 + 8 \
    + len(wrap(chinese, "sans", False, 19.5, CW - 44)) * 28 + 40 + 16
p.rect(ix, ry, CW, rh, fill="#f0eee5")
yy3 = ry + 16
p.text(ix + 22, yy3 + 26, "LESERBRIEFE　読者の手紙", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 20, label, 20, "sans", True, OLIVE, CW - 44, 1.42)
yy3 = p.para(ix + 22, yy3 + 20.5, defer, 20.5, "serif", False, INK, CW - 44, 1.42) + 8
yy3 = p.para(ix + 22, yy3 + 21, reader, 21, "serif", False, INK, CW - 44, 1.42) + 8
yy3 = p.para(ix + 22, yy3 + 20.5, invite, 20.5, "serif", False, INK, CW - 44, 1.42) + 8
p.para(ix + 22, yy3 + 19.5, chinese, 19.5, "sans", False, GREY, CW - 44, 1.42)
wy3 = ry + rh + 16
p.rect(ix, wy3, CW, 150, fill=BOX)
p.text(ix + 22, wy3 + 40, "NOCH EIN WORT　もう一言", 22, "sans", True, OLIVE)
p.para(ix + 22, wy3 + 78, "«der Nikolaus» (3ページ): der Geschenkebringer am 6. Dezember. 聖ニコラス。", 20.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", wy3 + 150)

# --- phrases of the week (verbatim from this issue) ---
py = 1560
p.hline(MX, RIGHT, py - 12, OLIVE, 2)
p.text(MX, py + 28, "SÄTZE DER WOCHE　今週の文", 28, "sans", True, OLIVE)
p.text(RIGHT, py + 28, "今号からの引用　出典はかっこ内", 20, "sans", False, GREY, anchor="end")
phrases = [
    ("Der Nikolaus kommt in der Nacht vom 5. auf den 6. Dezember.", "聖ニコラスは12月5日の夜から6日にやって来る。", "Seite 3 · A2"),
    ("Am Dienstag, dem 1. Dezember, öffnet sich das erste Türchen des Adventskalenders.", "12月1日火曜日、アドベントカレンダーの最初の小窓が開く。", "Seite 2 · A2"),
    ("Der Striezelmarkt in Dresden ist der älteste Weihnachtsmarkt Deutschlands.", "ドレスデンのクリスマス市はドイツ最古のクリスマス市だ。", "Seite 2 · A2"),
    ("Die Märkte sind in dieser Woche in vollem Gang.", "今週、市場はいたるところで開いている。", "Seite 2 · A2"),
    ("Hinter jedem Türchen wartet eine kleine Überraschung.", "小窓の裏には小さな驚きが待つ。", "Seite 2 · A2"),
    ("Die Bayern spielen am Freitagabend gegen Paderborn.", "バイエルンは金曜の夜、パーダーボルンと対戦する。", "Seite 4 · B1"),
    ("Die Politik rechnet, die Märkte leuchten: Der Dezember kann beides.", "政界はお金を数え、市場は明かりに輝く: 12月はその両方がある。", "Seite 6 · B2"),
    ("Am Sonntag beginnt die zweite Adventswoche — mit Kerzen, Liedern und dem Nikolaus.", "日曜日、待降節第2週が始まる——ろうそくの光、歌声、聖ニコラスとともに。", "Seite 6 · B2"),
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
p.text(MX, ey + 28, "FEHLERKLINIK　間違いクリニック", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "学習者によくある4つの間違い　まず直して、次に確認", 20, "sans", False, GREY, anchor="end")
clinic = [
    ("Am Sonntag die Kinder zünden die zweite Kerze an.", "Am Sonntag zünden die Kinder die zweite Kerze an.", "動詞は2番目：主語が最初でなくても、動詞は2番目。"),
    ("Halb neun ist 9.30 Uhr.", "Halb neun ist 8.30 Uhr.", "halb neun = 8時半（neun の前）。"),
    ("Die Mannschaft ist nach Berlin gereist am Montag.", "Die Mannschaft ist am Montag nach Berlin gereist.", "Perfekt：分詞は最後"),
    ("Er fragt, ob spielt die Nationalelf am Montag?", "Er fragt, ob die Nationalelf am Montag spielt.", "ob の文：動詞は最後"),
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
p.text(MX + 26, ty + 46, "IN DER NÄCHSTEN AUSGABE　次号予告 (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 26, ty + 82, "Sonntag, 13. Dezember: Der dritte Advent beginnt. Dazu die Ergebnisse vom 12. Spieltag und vom DFB-Pokal, die Handball-EM geht weiter — und Ihre Briefe: Die besten echten Briefe erscheinen in VOL.7!", 21, "serif", False, "#cac8ba", RIGHT - MX - 52, 1.4)
p.foot(7)
p.save(f"{OUT}/p7-sprache.svg")
print("P7 saved, exercises so far:", len(REG))
