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
p.para(MX, 262, "Tout sur cette page est en allemand : leçons, exemples, exercices et lettres des lecteurs. Les explications sont courtes et simples — elles correspondent au niveau de leur colonne.", 20, "sans", False, GREY, RIGHT - MX, 1.4)

CTOP, CBOT = 330, 1480
fa = Flow(p, [(COLX[0], CW)], CTOP, CBOT, tag="P7-A2")
fa.head("A2　DAS WORTFELD SILVESTER", 24)
fa.para("So sprechen Sie über Silvester: Man feiert mit Freunden. Um Mitternacht wünscht man sich ein frohes neues Jahr. Man sagt: „Guten Rutsch!“ Das Feuerwerk leuchtet am Himmel.")
fa.box("BEISPIELE", [("„Guten Rutsch!“　„Frohes neues Jahr!“　„Wir feiern zusammen.“", "serif", False, INK, 21, 1.4)])
fa.ex("A2", "Texte à trous", "leuchtet", "3. Person",
      "Das Feuerwerk ___ am Himmel.", instr="Complétez", size=22, gap=8)
fa.ex("A2", "Texte à trous", "mit", "trennbares Verb: mitfeiern → feiere … mit",
      "An Silvester feiere ich in Berlin ___ und tanze bis eins.", instr="Complétez", size=22, gap=8)
fa.ex("A2", "Texte à trous", "Jahr", "frohes neues Jahr",
      "Um Mitternacht sagt man: „Frohes neues ___!“", instr="Complétez", size=22, gap=8)
fa.ex("A2", "Choix multiple", "A", "Gegenteil: dunkel",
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
fb.para("Lange Wörter baut man aus zwei Wörtern: Silvester + Lauf = Silvesterlauf. Neujahr + s + Springen = Neujahrsspringen. Brück(e) + Tag = Brückentag. Deutschland + Ticket = Deutschlandticket. Manchmal kommt ein s dazu, manchmal fällt ein e weg.")
fb.box("BEISPIELE", [("„Silvesterlauf“　„Neujahrsspringen“　„Brückentag“　„Deutschlandticket“", "serif", False, INK, 21, 1.4)])
fb.ex("B1", "Texte à trous", "Silvesterlauf", "Silvester + Lauf",
      "Am 31. Dezember laufen viele beim ___ mit.", instr="Complétez", size=22, gap=8)
fb.ex("B1", "Texte à trous", "Neujahrsspringen", "Neujahr + s + Springen",
      "Das ___ ist am 1. Januar in Garmisch.", instr="Complétez", size=22, gap=8)
fb.ex("B1", "Texte à trous", "Brückentag", "Brück(e) + Tag",
      "Ein ___ liegt zwischen Feiertag und Wochenende.", instr="Complétez", size=22, gap=8)
fb.ex("B1", "Choix multiple", "A", "Deutschland + Ticket",
      "„Deutschlandticket“ heißt... A. Deutschland + Ticket · B. Deutsch + Landkarte · C. Ticket + Land", size=22, gap=8)
fb.end_report()
fc = Flow(p, [(COLX[2], CW)], CTOP, CBOT, tag="P7-B2")
fc.head("B2　SICH VORNEHMEN + ZU", 24)
fc.para("Vorsätze bildet man mit „sich vornehmen“ und zu + Infinitiv: „Ich nehme mir vor, weniger Handy zu nutzen.“ Auch „beschlossen“ und „geplant“ muss man unterscheiden: Beschlossen gilt, geplant gilt noch nicht.")
fc.box("BEISPIELE", [("„Ich nehme mir vor, mehr zu laufen.“　„Sie nimmt sich vor, weniger zu rauchen.“", "serif", False, INK, 21, 1.4)])
fc.ex("B2", "Texte à trous", "vor", "sich vornehmen: nehme mir … vor",
      "Ich nehme mir ___, mehr Deutsch zu lernen.", instr="Complétez", size=22, gap=8)
fc.ex("B2", "Texte à trous", "zu", "zu + Infinitiv",
      "Sie nimmt sich vor, weniger Handy ___ nutzen.", instr="Complétez", size=22, gap=8)
fc.ex("B2", "Construction de phrases", "Er nimmt sich vor, zweimal pro Woche zu laufen.", "sich vornehmen + zu",
      "Er will zweimal pro Woche laufen. (mit „sich vornehmen“) → ___", instr="Reformulez", size=22, gap=8)
fc.ex("B2", "Choix multiple", "B", "beschlossen gilt schon",
      "„Beschlossen“ heißt... A. Es ist nur ein Plan. · B. Es gilt offiziell. · C. Es ist verboten.", size=22, gap=8)
fc.end_report()

ix = COLX[3]
tb = ["28. Dezember = les femmes sur le tremplin",
      "„Guten Rutsch!“ = le souhait pour la Saint-Sylvestre",
      "zwischen den Jahren = les jours après Noël",
      "Es steht noch aus. = Le résultat manque encore.",
      "beschlossen = déjà en vigueur, geplant = pas encore en vigueur",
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
defer = "Aucune vraie lettre au bouclage [TO-FILL 8 · fällig vor VOL.11] — dans le VOL.11."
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
p.para(ix + 22, wy3 + 78, "« der Brückentag » (page 2) : jour entre un férié et le week-end, pris en congé.", 20.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", wy3 + 150)

py = 1560
p.hline(MX, RIGHT, py - 12, OLIVE, 2)
p.text(MX, py + 28, "SÄTZE DER WOCHE", 28, "sans", True, OLIVE)
p.text(RIGHT, py + 28, "Citations mot pour mot des articles de ce numéro — la page est indiquée", 20, "sans", False, GREY, anchor="end")
phrases = [
    ("Am Montag springen die Frauen in Oberstdorf.", "Pour la première fois à quatre endroits.", "Seite 1 · A2"),
    ("Die Party ist kostenlos, aber man braucht ein Ticket.", "Berlin fête „Yeah 27!“.", "Seite 1 · A2"),
    ("Silvester, der 31. Dezember, ist kein Feiertag.", "Les magasins ferment plus tôt.", "Seite 2 · A2"),
    ("Das Thema 2027 heißt: „Gutes Essen, starke Kinder“.", "De la craie sur la porte.", "Seite 3 · A2"),
    ("Weiter geht es am Freitag, dem 8. Januar 2027, mit Dortmund gegen Mainz.", "Le classement de Noël.", "Seite 4 · B1"),
    ("Wichtig: Die Umfrage zeigt Wünsche, keine Garantie — aber ein Anfang ist sie allemal.", "Moins de stress, s'il vous plaît.", "Seite 5 · B1"),
    ("Nicht alles, was angekündigt wird, gilt schon.", "Décidé ou prévu ?", "Seite 6 · B2"),
    ("Beschlossen oder geplant, erlaubt oder verboten: 2027 beginnt mit klaren Regeln — und einer offenen Debatte.", "La question ouverte.", "Seite 6 · B2"),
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
p.text(RIGHT, ey + 28, "Quatre erreurs que les apprenants font souvent — corrigez d'abord vous-même, puis comparez", 20, "sans", False, GREY, anchor="end")
clinic = [
    ("Am Montag die Frauen springen in Oberstdorf.", "Am Montag springen die Frauen in Oberstdorf.", "Le verbe est en deuxième position — même quand le sujet n'est pas au début de la phrase."),
    ("Der Mindestlohn sinkt auf 14,60 Euro.", "Der Mindestlohn steigt auf 14,60 Euro.", "sinken veut dire : descendre. steigen veut dire : monter. 14,60 est plus que 13,90 — le salaire monte donc."),
    ("Kommst du nicht mit? — Nein, ich komme mit!", "Kommst du nicht mit? — Doch, ich komme mit!", "À une question négative, on répond „Doch!“ quand la réponse est positive."),
    ("Ich freue mich auf Silvester, weil es leuchtet das Feuerwerk.", "Ich freue mich auf Silvester, weil das Feuerwerk leuchtet.", "Dans la subordonnée avec „weil“, le verbe est à la fin — pas en deuxième position."),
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
