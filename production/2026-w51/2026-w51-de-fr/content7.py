# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE FOCUS =================
CURPAGE[0] = 7
p = BSPage4()
p.band("SPRACHE", "Die Lucerna", "A2 → B2　Sätze der Woche & Fehlerklinik")

p.para(MX, 226, "Diese Seite gehört der Sprache: drei kleine Lektionen, die Sätze der Woche aus dieser Ausgabe, unsere Fehlerklinik — und Ihre Briefe.", 23, "serif", False, INK, RIGHT - MX, 1.4)
p.para(MX, 262, "Tout sur cette page est en allemand : leçons, exemples, exercices et lettres des lecteurs. Les explications sont courtes et simples — elles correspondent au niveau de leur rubrique.", 20, "sans", False, GREY, RIGHT - MX, 1.4)

CTOP, CBOT = 330, 1480
# --- col A2 ---
fa = Flow(p, [(COLX[0], CW)], CTOP, CBOT, tag="P7-A2")
fa.head("A2　DAS WORTFELD ADVENT", 24)
fa.para("So sprechen Sie über den Advent: Die Kerze leuchtet. Die Kerze brennt. Man zündet die Kerze an. Der Kranz hat vier Kerzen. Man trinkt Glühwein auf dem Weihnachtsmarkt.")
fa.box("BEISPIELE", [("„Die Kerze leuchtet.“　„Am Sonntag zünde ich die vierte Kerze an.“", "serif", False, INK, 21, 1.4)])
fa.ex("A2", "Texte à trous", "leuchtet", "3. Person",
      "Die Kerze ___ hell.", instr="Complétez", size=22, gap=8)
fa.ex("A2", "Texte à trous", "an", "trennbares Verb: anzünden → zünde … an",
      "Am Sonntag zünde ich die vierte Kerze ___.", instr="Complétez", size=22, gap=8)
fa.ex("A2", "Texte à trous", "Kerzen", "Plural: vier Kerzen",
      "Auf dem Adventskranz brennen vier ___.", instr="Complétez", size=22, gap=8)
fa.ex("A2", "Choix multiple", "A", "Gegenteil: dunkel",
      "„Hell“ ist das Gegenteil von... A. dunkel · B. warm · C. laut", size=22, gap=8)
fa.end_report()
# --- P7 image: reading room, below the A2 column (col 0 free space) ---
iy7 = fa.y + 16
image(p, "lesesaal.jpg", COLX[0], iy7, CW, 115)
cy7 = caption(p, COLX[0], iy7 + 120, CW,
              "Der große Lesesaal der Library of Congress in Washington.",
              "Foto: Carol M. Highsmith — public domain")
print("P7 image ends", cy7, "(A2 flow ended", fa.y, ")")
# --- col B1 ---
fb = Flow(p, [(COLX[1], CW)], CTOP, CBOT, tag="P7-B1")
fb.head("B1　KOMPOSITA BAUEN", 24)
fb.para("Lange Wörter baut man aus zwei Wörtern: Pflege + Reform = Pflegereform. Fahrplan + Wechsel = Fahrplanwechsel. Preis + Deckel = Preisdeckel. Entlastung + Betrag = Entlastungsbetrag.")
fb.box("BEISPIELE", [("„Pflegereform“　„Fahrplanwechsel“　„Preisdeckel“　„Entlastungsbetrag“", "serif", False, INK, 21, 1.4)])
fb.ex("B1", "Texte à trous", "Pflegereform", "Pflege + Reform",
      "Die ___ gilt ab 1. Januar 2027.", instr="Complétez", size=22, gap=8)
fb.ex("B1", "Texte à trous", "Fahrplanwechsel", "Fahrplan + Wechsel",
      "Der ___ ist am 13. Dezember.", instr="Complétez", size=22, gap=8)
fb.ex("B1", "Texte à trous", "Preisdeckel", "Preis + Deckel",
      "Die Linke fordert einen ___ von drei Euro.", instr="Complétez", size=22, gap=8)
fb.ex("B1", "Choix multiple", "A", "Entlastung + Betrag",
      "„Entlastungsbetrag“ heißt... A. Entlastung + Betrag · B. Entlastung + Steuer · C. Betrag + Steuer", size=22, gap=8)
fb.end_report()
# --- col B2 ---
fc = Flow(p, [(COLX[2], CW)], CTOP, CBOT, tag="P7-B2")
fc.head("B2　DAS PASSIV", 24)
fc.para("Im Passiv steht nicht der Handelnde im Mittelpunkt, sondern das, was geschieht: „Der Bundesrat entscheidet über die Pflege.“ wird zu „Über die Pflege wird entschieden.“ Das Verb „werden“ + Partizip II bildet das Passiv.")
fc.box("BEISPIELE", [("„Das Gesetz wird beschlossen.“　„Der Entlastungsbetrag wird erhöht.“", "serif", False, INK, 21, 1.4)])
fc.ex("B2", "Texte à trous", "wird", "Passiv: werden + Partizip II",
      "Das Gesetz ___ am 18. Dezember beschlossen.", instr="Complétez", size=22, gap=8)
fc.ex("B2", "Texte à trous", "wird", "Passiv: werden + Partizip II",
      "Der Entlastungsbetrag ___ auf 393 Euro erhöht.", instr="Complétez", size=22, gap=8)
fc.ex("B2", "Construction de phrases", "Über die Pflege wird am 18. Dezember entschieden.", "Passiv: wird + entschieden",
      "Der Bundesrat entscheidet am 18. Dezember über die Pflege. (Passiv) → ___", instr="Reformulez", size=22, gap=8)
fc.ex("B2", "Choix multiple", "B", "Passiv: das Geschehen steht im Mittelpunkt",
      "„Das Gesetz wird beschlossen“ heißt... A. Der Bundesrat ist wichtig. · B. Das Gesetz steht im Mittelpunkt. · C. Das Gesetz ist falsch.", size=22, gap=8)
fc.end_report()

# --- col 3 rail: toolbox + readers + word (post-patch geometry: gap 6, pad 110) ---
ix = COLX[3]
tb = ["20. Dezember = quatrième Avent",
      "die Kerze = la bougie",
      "anzünden = allumer une bougie",
      "Es steht noch aus. = Le résultat manque encore.",
      "verfallen = être perdu si on ne l'utilise pas",
      "Meiner Meinung nach ... = Je trouve ..."]
tbh = 62 + sum(len(wrap(t, "serif", False, 20.5, CW - 44)) * 29.5 + 6 for t in tb) + 110
p.rect(ix, CTOP, CW, tbh, fill=BOX)
yy3 = CTOP + 16
p.text(ix + 22, yy3 + 26, "DER WERKZEUGKASTEN", 23, "sans", True, OLIVE)
yy3 += 52
for t in tb:
    yy3 = p.para(ix + 22, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 44, 1.42) + 6
ry = CTOP + tbh + 16
label = "Ein Beispiel der Redaktion!"
defer = "Aucune vraie lettre ni aucun texte n'était arrivé à la clôture de la rédaction — ils paraîtront dans le VOL.9."
reader = "„Liebe Lucerna, am Sonntag zünde ich die vierte Kerze an. Am Freitag entscheidet der Bundesrat über die Pflege — das betrifft auch meine Familie. Viele Grüße — die Redaktion“"
invite = "Schreiben Sie uns Ihre Sätze und Ihre Texte von Seite 8! Die besten echten Briefe drucken wir in VOL.9."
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
p.para(ix + 22, wy3 + 78, "«der Adventskranz» (page 1) : une couronne de quatre bougies. Au quatrième Avent, les quatre brûlent.", 20.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", wy3 + 150)

# --- phrases of the week (verbatim from this issue) ---
py = 1560
p.hline(MX, RIGHT, py - 12, OLIVE, 2)
p.text(MX, py + 28, "SÄTZE DER WOCHE", 28, "sans", True, OLIVE)
p.text(RIGHT, py + 28, "Citées mot pour mot dans les articles de ce numéro — le numéro de page est indiqué", 20, "sans", False, GREY, anchor="end")
phrases = [
    ("Am Sonntag, dem 20. Dezember, ist der vierte Advent.", "Le dimanche où brûle la quatrième bougie.", "Seite 1 · A2"),
    ("Deutschland ist nach zwei Siegen in der Hauptrunde — das Halbfinale ist am Freitag, dem 18. Dezember, das Finale am Sonntag, dem 20. Dezember.", "Deux victoires — et la finale est en vue.", "Seite 1 · A2"),
    ("Rund 16 Millionen natürliche Weihnachtsbäume werden jedes Jahr in Deutschland verkauft.", "16 millions d'arbres — chaque année.", "Seite 2 · A2"),
    ("Eine Tasse (0,2 Liter) kostet 2026 im bundesweiten Durchschnitt etwa 4,60 Euro.", "Vin chaud : 4,60 euros en moyenne.", "Seite 3 · A2"),
    ("Dortmund gewann das Derby auf Schalke mit 1:0 und bleibt Tabellenführer mit 27 Punkten.", "Victoire dans le derby — Dortmund reste devant.", "Seite 4 · B1"),
    ("Die Prognose hat sich bestätigt: Wrapped 2026 erschien am Mittwoch, dem 2. Dezember — wie in jedem Jahr seit 2021 an einem Mittwoch.", "Le Wrapped est arrivé comme prévu.", "Seite 5 · B1"),
    ("Familien müssen Restbeträge bis zum 31. Dezember abrufen.", "Qui ne le réclame pas perd l'argent.", "Seite 6 · B2"),
    ("Wer zahlt, wenn mehr Menschen Pflege brauchen?", "La question ouverte des soins.", "Seite 6 · B2"),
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
p.text(MX, ey + 28, "FEHLERKLINIK", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Quatre erreurs fréquentes chez les apprenants — corrigez-les vous-même d'abord, puis comparez", 20, "sans", False, GREY, anchor="end")
clinic = [
    ("Am Sonntag die Kinder zünden die vierte Kerze an.", "Am Sonntag zünden die Kinder die vierte Kerze an.", "Le verbe est en deuxième position — même quand le sujet n'est pas en début de phrase."),
    ("Der Entlastungsbetrag sinkt auf 393 Euro.", "Der Entlastungsbetrag steigt auf 393 Euro.", "sinken signifie : vers le bas. steigen signifie : vers le haut. 393 est plus que 131 — donc le montant augmente."),
    ("Der Glühwein kostet fünf Euros.", "Der Glühwein kostet fünf Euro.", "Euro n'a pas de pluriel en -s : un euro, cinq euros. Mais : les Euros dans le langage familier."),
    ("Ich freue mich auf den vierten Advent, weil es brennen vier Kerzen.", "Ich freue mich auf den vierten Advent, weil vier Kerzen brennen.", "Dans la subordonnée avec „weil“, le verbe est à la fin — pas en deuxième position."),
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
p.text(MX + 26, ty + 46, "IN DER NÄCHSTEN AUSGABE　(VOL.9)", 24, "sans", True, ONCLOTH)
p.para(MX + 26, ty + 82, "Donnerstag, 24. Dezember: Heiligabend. Dazu die Ergebnisse vom 14. Spieltag, vom Handball-EM-Finale und von der ersten Darts-Runde — und Ihre Briefe: Die besten echten Briefe erscheinen in VOL.9! Die Wintersonnenwende ist am Montag, dem 21. Dezember — danach werden die Tage wieder länger.", 21, "serif", False, "#cac8ba", RIGHT - MX - 52, 1.4)
p.foot(7)
p.save(f"{OUT}/p7-sprache.svg")
print("P7 saved, exercises so far:", len(REG))
