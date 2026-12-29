# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("SPRACHE", "Die Lucerna", "A2 → B2　Zinnen van de week en foutenkliniek")

p.para(MX, 226, "Diese Seite gehört der Sprache: drei kleine Lektionen, die Sätze der Woche aus dieser Ausgabe, unsere Fehlerklinik — und Ihre Briefe.", 23, "serif", False, INK, RIGHT - MX, 1.4)
p.para(MX, 262, "Alles op deze pagina is in het Duits: lessen, voorbeelden, oefeningen en de lezersbrieven. De uitleg is kort en eenvoudig, passend bij het niveau van elke kolom.", 20, "sans", False, GREY, RIGHT - MX, 1.4)

CTOP, CBOT = 330, 1480
fa = Flow(p, [(COLX[0], CW)], CTOP, CBOT, tag="P7-A2")
fa.head("A2　TRENNBARE VERBEN", 24)
fa.para("Viele Verben trennen sich: zurückkommen, anfangen, aufstehen. Der erste Teil geht ans Satzende: „Am Montag komme ich zurück.“ „Die Schule fängt an.“ „Ich stehe früh auf.“ Das Verb bleibt an zweiter Stelle.")
fa.box("BEISPIELE", [("„Ich komme am Montag zurück.“　„Die Schule fängt an.“　„Stehst du früh auf?“", "serif", False, INK, 21, 1.4)])
fa.ex("A2", "Invultekst", "zurück", "zurückkommen: komme … zurück",
      "Am Montag komme ich aus den Ferien ___.", instr="Vul in", size=22, gap=8)
fa.ex("A2", "Invultekst", "an", "anfangen: fängt … an",
      "Die Schule fängt am 4. Januar ___.", instr="Vul in", size=22, gap=8)
fa.ex("A2", "Invultekst", "auf", "aufstehen: stehe … auf",
      "Ich stehe am Montag früh ___.", instr="Vul in", size=22, gap=8)
fa.ex("A2", "Meerkeuze", "A", "werkwoord 2e plaats, deel aan het einde",
      "„Am Mittwoch habe ich frei.“ Das Verb steht... A. an zweiter Stelle · B. am Ende · C. am Anfang", size=22, gap=8)
fa.end_report()
iy7 = fa.y + 16
image(p, "lesesaal.jpg", COLX[0], iy7, CW, 115)
cy7 = caption(p, COLX[0], iy7 + 120, CW,
              "De grote leeszaal van de Library of Congress in Washington.",
              "Foto: Carol M. Highsmith — public domain")
print("P7 image ends", cy7, "(A2 flow ended", fa.y, ")")
fb = Flow(p, [(COLX[1], CW)], CTOP, CBOT, tag="P7-B1")
fb.head("B1　OBWOHL & TROTZDEM", 24)
fb.para("Gegensätze: „Obwohl“ schickt das Verb ans Ende: „Obwohl kein Feiertag ist, kommen die Sternsinger.“ „Trotzdem“ steht am Anfang, Verb an zweiter Stelle: „Es ist kein Feiertag. Trotzdem kommen die Sternsinger.“")
fb.box("BEISPIELE", [("„Obwohl es kalt ist, laufen wir.“　„Es ist kalt. Trotzdem laufen wir.“", "serif", False, INK, 21, 1.4)])
fb.ex("B1", "Invultekst", "Obwohl", "obwohl + werkwoord aan het einde",
      "___ kein Feiertag ist, kommen die Sternsinger.", instr="Vul in", size=22, gap=8)
fb.ex("B1", "Invultekst", "Trotzdem", "trotzdem + werkwoord op de 2e plaats",
      "Es ist kein Feiertag. ___ kommen die Sternsinger.", instr="Vul in", size=22, gap=8)
fb.ex("B1", "Invultekst", "ist", "werkwoord aan het einde na obwohl",
      "Obwohl die Schule wieder da ___, ist es noch ruhig.", instr="Vul in", size=22, gap=8)
fb.ex("B1", "Meerkeuze", "A", "obwohl: werkwoord naar het einde",
      "Nach „obwohl“ steht das Verb... A. am Ende · B. an zweiter Stelle · C. am Anfang", size=22, gap=8)
fb.end_report()
fc = Flow(p, [(COLX[2], CW)], CTOP, CBOT, tag="P7-B2")
fc.head("B2　WÜNSCHE: KONJUNKTIV II", 24)
fc.para("Wünsche für das neue Jahr: „Ich hätte gern mehr Zeit.“ „Es wäre schön, wenn alle frei hätten.“ „Ich würde gern in Bayern wohnen.“ hätte, wäre und würde + Infinitiv machen den Satz weich und höflich.")
fc.box("BEISPIELE", [("„Ich hätte gern einen Feiertag.“　„Es wäre schön.“　„Ich würde gern reisen.“", "serif", False, INK, 21, 1.4)])
fc.ex("B2", "Invultekst", "hätte", "Konjunktiv II van haben",
      "Ich ___ gern mehr Zeit für Deutsch.", instr="Vul in", size=22, gap=8)
fc.ex("B2", "Invultekst", "wäre", "Konjunktiv II van sein",
      "Es ___ schön, wenn alle Länder frei hätten.", instr="Vul in", size=22, gap=8)
fc.ex("B2", "Zinsbouw", "Ich würde gern in Bayern wohnen.", "würde + infinitief aan het einde",
      "Ich will in Bayern wohnen. (höflich, mit „würde“) → ___", instr="Herschrijf", size=22, gap=8)
fc.ex("B2", "Meerkeuze", "B", "würde + infinitief",
      "„Ich würde gern reisen“ heißt... A. Ich reise jetzt. · B. Ich möchte reisen. · C. Ich bin gereist.", size=22, gap=8)
fc.end_report()

ix = COLX[3]
tb = ["6 januari = Heilige Drei Könige (Driekoningen)",
      "20*C+M+B+27 = krijt op de deur",
      "Ich komme zurück. = scheidbaar werkwoord",
      "Es steht noch aus. = de uitslag ontbreekt nog",
      "obwohl ... , trotzdem ... = tegenstelling",
      "Ich hätte gern ... = beleefde wens"]
tbh = 62 + sum(len(wrap(t, "serif", False, 20.5, CW - 44)) * 29.5 + 6 for t in tb) + 110
p.rect(ix, CTOP, CW, tbh, fill=BOX)
yy3 = CTOP + 16
p.text(ix + 22, yy3 + 26, "DER WERKZEUGKASTEN", 23, "sans", True, OLIVE)
yy3 += 52
for t in tb:
    yy3 = p.para(ix + 22, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 44, 1.42) + 6
ry = CTOP + tbh + 16
label = "Ein Beispiel der Redaktion!"
defer = "Geen echte brieven voor de deadline [TO-FILL 12 · fällig vor VOL.12]: ze verschijnen in VOL.12."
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
p.para(ix + 22, wy3 + 78, "«der Feiertag» (pagina 1): een dag waarop je niet werkt, maar niet in elk Land hetzelfde.", 20.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", wy3 + 150)

py = 1560
p.hline(MX, RIGHT, py - 12, OLIVE, 2)
p.text(MX, py + 28, "SÄTZE DER WOCHE", 28, "sans", True, OLIVE)
p.text(RIGHT, py + 28, "Letterlijk uit de artikelen van deze uitgave, met het paginanummer erbij", 20, "sans", False, GREY, anchor="end")
phrases = [
    ("Am Mittwoch ist in drei Ländern Feiertag.", "Dertien werken.", "Pagina 1 · A2"),
    ("In dreizehn Ländern ist ein normaler Arbeitstag.", "6 januari.", "Pagina 1 · A2"),
    ("Der Wecker klingelt wieder früh.", "Schoolstart op maandag.", "Pagina 2 · A2"),
    ("Das Thema 2027 heißt: „Gutes Essen, starke Kinder — Sternsingen für gesunde Ernährung“.", "Krijt op de deur.", "Pagina 3 · A2"),
    ("Eine Woche, fünf Sportarten — der Winter hat keine Pause.", "Finaleweek.", "Pagina 4 · B1"),
    ("Probieren zählt, nicht Perfektion.", "Dry January en Veganuary.", "Pagina 5 · B1"),
    ("Wer Deutschland verstehen will, muss sechzehn Kalender lesen.", "Federalisme.", "Pagina 6 · B2"),
    ("Drei Länder haben frei, dreizehn arbeiten — und alle feiern denselben Tag auf ihre Weise.", "De open vraag.", "Pagina 6 · B2"),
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
p.text(RIGHT, ey + 28, "Vier fouten die leerlingen vaak maken: verbeter ze eerst zelf, vergelijk daarna", 20, "sans", False, GREY, anchor="end")
clinic = [
    ("Am Montag ich komme zurück.", "Am Montag komme ich zurück.", "Het werkwoord staat op de tweede plaats, ook als de tijd vooraan staat. Het deel ‘zurück’ gaat naar het einde."),
    ("Obwohl ist kein Feiertag, kommen die Sternsinger.", "Obwohl kein Feiertag ist, kommen die Sternsinger.", "Na ‘obwohl’ staat het werkwoord aan het einde van de bijzin, niet op de tweede plaats."),
    ("Ich habe gern mehr Zeit.", "Ich hätte gern mehr Zeit.", "Voor wensen gebruik je de Konjunktiv II: hätte gern, wäre schön, würde gern."),
    ("Die Schule anfängt am Montag.", "Die Schule fängt am Montag an.", "Scheidbare werkwoorden splitsen zich: fängt … an. Het eerste deel staat aan het einde van de zin."),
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
