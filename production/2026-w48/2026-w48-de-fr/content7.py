# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE FOCUS =================
CURPAGE[0] = 7
p = BSPage4()
p.band("SPRACHE　Langue", "Die Lucerna", "A2 → B2　Sätze der Woche & Fehlerklinik　Phrases de la semaine et clinique des erreurs")

p.para(MX, 226, "Diese Seite gehört der Sprache: drei kleine Lektionen, die Sätze der Woche aus dieser Ausgabe, unsere Fehlerklinik — und Ihre Briefe.", 23, "serif", False, INK, RIGHT - MX, 1.4)
p.para(MX, 262, "Cette page est consacrée à la langue : trois petites leçons, les phrases de la semaine (citées mot pour mot dans ce numéro), la clinique des erreurs — et vos lettres.", 20, "sans", False, GREY, RIGHT - MX, 1.4)

CTOP, CBOT = 330, 1480
# --- col A2 ---
fa = Flow(p, [(COLX[0], CW)], CTOP, CBOT, tag="P7-A2")
fa.head("A2　ADVENT SAGEN", 24)
fa.para("So sagen Sie Advent: Am 29. November ist der erste Advent. Am 6. Dezember ist Nikolaustag. Mit werden sprechen Sie über die Zukunft: Am 1. Dezember wird das erste Türchen geöffnet.")
fa.box("BEISPIELE　Exemples", [("„Am 29. November ist der erste Advent.“　„Am 1. Dezember wird das erste Türchen geöffnet.“", "serif", False, INK, 21, 1.4)])
fa.ex("A2", "à compléter", "wird", "passif : wird + Part. II",
      "Am Sonntag ___ die erste Kerze angezündet.", instr="Complétez", size=22, gap=8)
fa.ex("A2", "à compléter", "werden", "Pluriel : werden",
      "Die Märkte ___ am 29. November geöffnet.", instr="Complétez", size=22, gap=8)
fa.ex("A2", "à compléter", "wird", "werden + infinitif : futur",
      "Der Nikolaus ___ am 6. Dezember kommen.", instr="Complétez", size=22, gap=8)
fa.ex("A2", "choix multiple", "A", "voix passive",
      "„Die Kerze wird angezündet“ ist... A. Passiv · B. Perfekt · C. Futur", size=22, gap=8)
fa.end_report()
# --- P7 image: reading room, below the A2 column (col 0 free space) ---
# W48: height 125 (was 145) — keeps the caption clear of the 1548 rule,
# same remedy as W47 D1 (150 -> 145).
iy7 = fa.y + 16
image(p, "lesesaal.jpg", COLX[0], iy7, CW, 119)  # W48 fr: 125 -> 119 (caption must clear the 1548 Satze rule)
cy7 = caption(p, COLX[0], iy7 + 124, CW,
              "Der große Lesesaal der Library of Congress in Washington.",
              "Foto: Carol M. Highsmith — public domain")
print("P7 image ends", cy7, "(A2 flow ended", fa.y, ")")
# --- col B1 ---
fb = Flow(p, [(COLX[1], CW)], CTOP, CBOT, tag="P7-B1")
fb.head("B1　VERGLEICHE & GRÜNDE", 24)
fb.para("Vergleichen geht mit dem Komparativ: Der Advent ist schöner als der November. Gründe geben Sie mit weil: Ich backe Plätzchen, weil der Advent beginnt — das Verb steht am Ende des Satzes.")
fb.box("BEISPIELE　Exemples", [("„Der Advent ist schöner als der November.“　„Ich backe Plätzchen, weil der Advent beginnt.“", "serif", False, INK, 21, 1.4)])
fb.ex("B1", "à compléter", "kälter", "kalt → kälter (décembre est plus froid que novembre)",
      "Der Dezember ist ___ (kalt) als der November.", instr="Complétez", size=22, gap=8)
fb.ex("B1", "à compléter", "weil", "weil : la cause",
      "Es wird früher dunkel, ___ die Tage kürzer werden.", instr="Complétez", size=22, gap=8)
fb.ex("B1", "transformation", "Ich backe Plätzchen, weil der Advent beginnt.", "weil : verbe en fin",
      "Ich backe Plätzchen. Der Advent beginnt. (weil) → ___", instr="Réécrivez", size=22, gap=8)
fb.ex("B1", "choix multiple", "A", "schöner als = plus beau que …",
      "„Schöner als sonst“ heißt... A. plus beau que d'habitude · B. comme d'habitude · C. plus laid que d'habitude", size=22, gap=8)
fb.end_report()
# --- col B2 ---
fc = Flow(p, [(COLX[2], CW)], CTOP, CBOT, tag="P7-B2")
fc.head("B2　MEINUNG SAGEN", 24)
fc.para("Eine Meinung sagen Sie höflich so: Meiner Meinung nach ... Oder: Ich finde, dass ... — bei dass steht das Verb am Ende! Nicht sicher? Dann: Es ist fraglich, ob ...")
fc.box("BEISPIELE　Exemples", [("„Meiner Meinung nach braucht der Advent Stille.“　„Niemand weiß, ob die Stromsteuer sinkt.“", "serif", False, INK, 21, 1.4)])
fc.ex("B2", "à compléter", "ob", "ob : question indirecte",
      "Ich weiß nicht, ___ die Stromsteuer sinkt.", instr="Complétez", size=22, gap=8)
fc.ex("B2", "à compléter", "fraglich", "fraglich : encore ouvert",
      "Es ist ___ , ob sich Union und SPD einigen.", instr="Complétez", size=22, gap=8)
fc.ex("B2", "transformation", "Ich finde, dass der Haushalt eine Einigung braucht.", "dass : verbe en fin",
      "Ich finde: Der Haushalt braucht eine Einigung. (dass) → ___", instr="Réécrivez", size=22, gap=8)
fc.ex("B2", "choix multiple", "B", "donner poliment son avis",
      "„Die Märkte brauchen Ruhe“ höflich sagen: A. „Ruhe, sofort!“ · B. „Meiner Meinung nach brauchen die Märkte Ruhe.“ · C. „Die Politik macht alles falsch.“", size=22, gap=8)
fc.end_report()

# --- col 3 rail: toolbox + readers + word (post-patch geometry: gap 6, pad 110) ---
ix = COLX[3]
tb = ["29. November = 29 novembre",
      "der Adventskranz = couronne de l'Avent",
      "vor fast leeren Rängen = devant des tribunes presque vides",
      "Es wird gespielt. = Le match sera joué (passif)",
      "Meiner Meinung nach = À mon avis",
      "Es ist fraglich, ob ... = encore ouvert"]
tbh = 62 + sum(len(wrap(t, "serif", False, 20.5, CW - 44)) * 29.5 + 6 for t in tb) + 110
p.rect(ix, CTOP, CW, tbh, fill=BOX)
yy3 = CTOP + 16
p.text(ix + 22, yy3 + 26, "DER WERKZEUGKASTEN　Outils", 22, "sans", True, OLIVE)  # W48 fr: @23pt 401.7px ran 1.2px past the box; @22pt fits 400.5
yy3 += 52
for t in tb:
    yy3 = p.para(ix + 22, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 44, 1.42) + 6
ry = CTOP + tbh + 16
label = "Ein Beispiel der Redaktion!"
defer = "Bis Redaktionsschluss keine Briefe oder Texte — sie erscheinen in VOL.6."
reader = "„Liebe Lucerna, am Sonntag zünde ich die erste Kerze an. Am 1. Dezember öffne ich das erste Türchen. Viele Grüße — die Redaktion“"
invite = "Schreiben Sie uns Ihre Sätze und Ihre Texte von Seite 8! Die besten echten Briefe drucken wir in VOL.6."
chinese = "Exemple de la rédaction — aucune vraie lettre n'était arrivée avant le bouclage. Envoyez vos textes pour le VOL.6."
rh = 62 + 30 + len(wrap(label, "sans", True, 20, CW - 44)) * 29 \
    + len(wrap(defer, "serif", False, 20.5, CW - 44)) * 29.5 + 8 \
    + len(wrap(reader, "serif", False, 21, CW - 44)) * 30 + 8 \
    + len(wrap(invite, "serif", False, 20.5, CW - 44)) * 29.5 + 8 \
    + len(wrap(chinese, "sans", False, 19.5, CW - 44)) * 28 + 40 + 16
p.rect(ix, ry, CW, rh, fill="#f0eee5")
yy3 = ry + 16
p.text(ix + 22, yy3 + 26, "LESERBRIEFE　Courrier", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 20, label, 20, "sans", True, OLIVE, CW - 44, 1.42)
yy3 = p.para(ix + 22, yy3 + 20.5, defer, 20.5, "serif", False, INK, CW - 44, 1.42) + 8
yy3 = p.para(ix + 22, yy3 + 21, reader, 21, "serif", False, INK, CW - 44, 1.42) + 8
yy3 = p.para(ix + 22, yy3 + 20.5, invite, 20.5, "serif", False, INK, CW - 44, 1.42) + 8
p.para(ix + 22, yy3 + 19.5, chinese, 19.5, "sans", False, GREY, CW - 44, 1.42)
wy3 = ry + rh + 16
p.rect(ix, wy3, CW, 150, fill=BOX)
p.text(ix + 22, wy3 + 40, "NOCH EIN WORT　Un mot de plus", 22, "sans", True, OLIVE)
p.para(ix + 22, wy3 + 78, "«der Adventskranz» (page 2) : une couronne à quatre bougies pour les dimanches de l'Avent. Couronne de l'Avent.", 20.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", wy3 + 150)

# --- phrases of the week (verbatim from this issue) ---
py = 1560
p.hline(MX, RIGHT, py - 12, OLIVE, 2)
p.text(MX, py + 28, "SÄTZE DER WOCHE　Phrases de la semaine", 28, "sans", True, OLIVE)
p.text(RIGHT, py + 28, "Citées mot pour mot dans ce numéro　Source entre parenthèses", 20, "sans", False, GREY, anchor="end")
phrases = [
    ("Der Adventskranz hat vier Kerzen — für jeden Adventssonntag eine.", "La couronne de l'Avent a quatre bougies — une par dimanche de l'Avent.", "Seite 2 · A2"),
    ("Ein Sieg reicht Deutschland sicher zum Viertelfinale.", "Une victoire suffit à l'Allemagne pour le quart de finale.", "Seite 4 · B1"),
    ("Der Striezelmarkt in Dresden ist der älteste Weihnachtsmarkt Deutschlands.", "Le marché de Noël de Dresde est le plus ancien d'Allemagne.", "Seite 3 · A2"),
    ("Die Märkte sind dann schon überall geöffnet.", "À ce moment-là, les marchés sont déjà ouverts partout.", "Seite 3 · A2"),
    ("Hinter jedem Türchen wartet eine kleine Überraschung.", "Derrière chaque petite porte se cache une surprise.", "Seite 5 · B1"),
    ("Die Bayern führen die Tabelle an.", "Le Bayern est en tête du classement.", "Seite 1 · A2"),
    ("Die Politik rechnet, die Märkte leuchten: Der November kann beides.", "La politique compte, les marchés brillent : novembre fait les deux.", "Seite 6 · B2"),
    ("Am Sonntag beginnt die Adventszeit — mit Kerzen, Liedern und dem ersten Türchen.", "Dimanche, l'Avent commence — bougies, chants et première petite porte.", "Seite 6 · B2"),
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
p.text(MX, ey + 28, "FEHLERKLINIK　Clinique des erreurs", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Les quatre erreurs les plus fréquentes　Corrigez d'abord, puis vérifiez", 20, "sans", False, GREY, anchor="end")
clinic = [
    ("Am Sonntag die Kinder zünden die erste Kerze an.", "Am Sonntag zünden die Kinder die erste Kerze an.", "Verbe en 2e place : le verbe reste deuxième, même sans sujet en tête."),
    ("Halb neun ist 9.30 Uhr.", "Halb neun ist 8.30 Uhr.", "halb neun = huit heures et demie (avant neun)."),
    ("Die Mannschaft ist nach Berlin gereist am Montag.", "Die Mannschaft ist am Montag nach Berlin gereist.", "Au Perfekt, le participe II est en fin de phrase."),
    ("Er fragt, ob spielt die Nationalelf am Montag?", "Er fragt, ob die Nationalelf am Montag spielt.", "Dans la subordonnée en ob, le verbe est en fin de phrase."),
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
p.text(MX + 26, ty + 46, "IN DER NÄCHSTEN AUSGABE　Dans le prochain numéro (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 26, ty + 82, "Sonntag, 6. Dezember: Der Nikolaus kommt — und der zweite Advent beginnt. Dazu der 12. Spieltag, die Champions League (8. und 9. Dezember) und die Weihnachtsmärkte in vollem Gang. Und Ihre Briefe: Die besten echten Briefe erscheinen in VOL.6!", 21, "serif", False, "#cac8ba", RIGHT - MX - 52, 1.4)
p.foot(7)
p.save(f"{OUT}/p7-sprache.svg")
print("P7 saved, exercises so far:", len(REG))
