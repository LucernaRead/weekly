# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("KULTUR", "Die Lucerna", "A2 → B1　Märkte, Märchenfilm & Sternsinger")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Letzte Runde auf dem Weihnachtsmarkt", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2 → B1")
f.para("Diese Woche ist die letzte Woche der Weihnachtsmärkte. In Köln endet der Markt am Dom am Mittwoch, dem 23. Dezember. In Nürnberg, Dresden und München ist am Donnerstag, dem 24. Dezember, um 14 Uhr Schluss. Nur in Berlin geht es länger: am Gendarmenmarkt bis zum 31. Dezember.")
f.para("Und was kostet der Glühwein? Eine Tasse kostet 2026 im Durchschnitt etwa 4,60 Euro. In Dresden und Köln sind es oft 5 Euro — plus 5 Euro Pfand für die Tasse. In München kostet eine Tasse oft 5 bis 7 Euro. Fünf Euro sind der neue Normalpreis, sagen viele.")
f.para("Zu Hause läuft der Fernseher: „Drei Haselnüsse für Aschenbrödel“ läuft in dieser Weihnachtszeit fast zwanzigmal. An Heiligabend um 11.35 Uhr im Ersten und um 20.15 Uhr im WDR. Auch am 25., 26. und 27. Dezember läuft der Film wieder — ein echtes Ritual.")
f.para("Kino der Woche: Am Mittwoch, dem 23. Dezember, startet „Jumanji: Open World“. Eine Woche vorher kämpften schon „Avengers: Doomsday“ und „Dune: Part Three“ um die Zuschauer — die Fans nennen das „Dunesday“. Die ersten Schätzungen von InsideKino: „Jumanji: Open World“ erreichte bis Sonntag rund 487.500 Besucher. „Avengers: Doomsday“ blieb vorn und steht bei rund 2,53 Millionen Besuchern, „Dune: Part Three“ bei rund 1,19 Millionen.")
f.para("Und die Sternsinger? Kinder mit Kronen ziehen Anfang Januar von Haus zu Haus und sammeln Geld für Kinder in Not. Am Dienstag, dem 29. Dezember, ist die große Eröffnung in Münster — mit etwa 1.000 Sternsingern. Diese Woche üben die Gruppen und probieren ihre Kostüme.")
f.para("Auf die Tür schreiben die Sternsinger mit Kreide: 20*C+M+B+27. Das heißt auf Latein: Christus segne dieses Haus. Die Zahlen 20 und 27 stehen für das neue Jahr 2027, die Sterne für den Stern von Bethlehem — ein Segen für alle im Haus.")
f.para("Auch „Sissi“ gehört zu Weihnachten: RTL zeigt die drei Filme in diesem Jahr schon ab Mittwoch, dem 23. Dezember, um 20.15 Uhr — an Heiligabend folgt die Fortsetzung. Das ZDF zeigt an Heiligabend um 15 Uhr den neuen Märchenfilm „Der magische Apfel“. Alt oder neu: Hauptsache, die ganze Familie schaut zusammen.")
f.gloss("der Durchschnitt: um valor médio · das Pfand: depósito da chávena, devolvido ao entregá-la — não faz parte do preço · das Ritual: algo que se faz da mesma maneira todos os anos · die Krone: um chapéu dourado para um rei · der Segen: bons desejos de Deus.")
f.end_report()

ix2 = COLX[2]
iy3 = 560  # fixed: article cols 0-1 run to 1560
image(p, "dresden-stallhof.jpg", ix2, iy3, CW, 500)
cy3 = caption(p, ix2, iy3 + 500, CW,
        "Weihnachtsmarkt im Stallhof in Dresden: Bis Heiligabend um 14 Uhr ist hier noch geöffnet.",
        "Foto: Leonhard Lenz, 2025 — CC0")
print("P3 image at", iy3, "ends", cy3)

ix = COLX[3]
facts = ["Köln: Markt am Dom bis 23. Dezember.",
         "Glühwein im Schnitt 4,60 Euro — plus Pfand.",
         "Sternsinger-Eröffnung: 29. Dezember in Münster."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LETZTE WOCHE", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 facts ends", sy3 + sh)
words = ["der Weihnachtsmarkt — mercado em dezembro",
         "der Glühwein — vinho quente com especiarias",
         "das Pfand — depósito da chávena, devolvido ao entregá-la",
         "das Märchen — um conto antigo e bonito",
         "der Sternsinger — uma criança com coroa",
         "die Kreide — com ela escreve-se na porta"]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(words) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in words)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "FESTWÖRTER", 22, "sans", True, OLIVE)
yy3 += 52
for t in words:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 vocab ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "E tu? Ainda vais ao mercado de Natal? O que bebes e comes lá? Escreve duas frases em alemão!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 undsie ends", ey3 + eh)
tipp = "Tipp: „Aschenbrödel“ an Heiligabend — 11.35 Uhr im Ersten, 20.15 Uhr im WDR. Wer den Film verpasst, sieht ihn am 25., 26. oder 27. Dezember wieder."
sy3 = ey3 + eh + 26
sh = 45 + 33 + 30.53 * len(wrap(tipp, "serif", False, 21.5, CW - 44))
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER TIPP", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, tipp, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", sy3 + sh)

ey = 1720  # fixed below article columns
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　RICHTIG ODER FALSCH?", 25)
e.bridge("Decide: verdadeiro ou falso?")
e.ex("A2", "Verdadeiro ou falso", "Richtig", "23. Dezember",
     "Der Kölner Markt am Dom endet am 23. Dezember.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadeiro ou falso", "Falsch", "4,60 Euro",
     "Glühwein kostet im Schnitt 7 Euro.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadeiro ou falso", "Richtig", "fast zwanzigmal",
     "„Aschenbrödel“ läuft fast zwanzigmal.", instr="Decide", size=22, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Falsch", "29. Dezember, Münster",
     "Die Sternsinger-Eröffnung ist am 24. Dezember in Berlin.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadeiro ou falso", "Richtig", "23. Dezember",
     "„Jumanji: Open World“ startet am 23. Dezember.", instr="Decide", size=22, gap=8)
e.head("B　WÖRTER AUS DEM TEXT", 25)
e.bridge("Completa com as palavras da caixa.")
e.para("Weihnachtsmarkt · Glühwein · Pfand · Märchen · Sternsinger · Kreide", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Texto com lacunas", "Weihnachtsmarkt", "Markt im Dezember",
     "Im Dezember geht man auf den ___.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto com lacunas", "Glühwein", "warmer Wein",
     "Auf dem Markt trinkt man heißen ___.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto com lacunas", "Pfand", "Geld zurück",
     "Für die Tasse zahlt man ___ — man bekommt es zurück.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto com lacunas", "Sternsinger", "Kind mit Krone",
     "Ein ___ trägt eine Krone und sammelt Geld.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto com lacunas", "Kreide", "an die Tür schreiben",
     "Die Sternsinger schreiben mit ___ an die Tür.", instr="Completa", size=22, gap=8)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Escolhe a resposta certa.")
e.ex("A2", "Escolha múltipla", "B", "4,60 Euro",
     "Eine Tasse Glühwein kostet im Schnitt... A. 3 Euro · B. 4,60 Euro · C. 7 Euro", size=22, gap=8)
e.ex("A2", "Escolha múltipla", "A", "Berlin",
     "Wo ist der Markt bis 31. Dezember offen? A. in Berlin · B. in Köln · C. in Dresden", size=22, gap=8)
e.ex("B1", "Escolha múltipla", "C", "1.000",
     "Wie viele Sternsinger kommen nach Münster? A. 100 · B. 500 · C. etwa 1.000", size=22, gap=8)
e.ex("A2", "Escolha múltipla", "A", "11.35 Uhr",
     "„Aschenbrödel“ läuft an Heiligabend im Ersten um... A. 11.35 Uhr · B. 20.15 Uhr · C. 14 Uhr", size=22, gap=8)
e.head("D　SÄTZE BAUEN", 25)
e.bridge("Ordena as palavras!")
e.ex("A2", "Construção de frases", "Am 23. Dezember endet der Markt in Köln.", "Verb an 2. Stelle",
     "am 23. Dezember / endet / der Markt in Köln → ___", instr="Ordena", size=22, gap=8)
e.ex("B1", "Construção de frases", "Die Kinder singen vor den Häusern.", "Subjekt-Verb-Objekt",
     "die Kinder / singen / vor den Häusern → ___", instr="Ordena", size=22, gap=8)
e.ex("A2", "Construção de frases", "Am 29. Dezember ist die Eröffnung in Münster.", "Verb an 2. Stelle",
     "am 29. Dezember / ist / die Eröffnung in Münster → ___", instr="Ordena", size=22, gap=8)
e.ex("B1", "Construção de frases", "Nach Weihnachten werden die Tage länger.", "werden + Adjektiv: Zustandsänderung",
     "nach Weihnachten / werden / die Tage / länger → ___", instr="Ordena", size=22, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "Die Lucerna", "LEVEL B1　Winterpause, Handball & Vierschanze")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Winterpause in der Bundesliga — die Schanze ruft", 32)
f.byline("Von der Lucerna-Sportredaktion　Leseniveau: B1")
f.para("Kein Fußball an Weihnachten: Die Bundesliga macht Winterpause. Der 14. Spieltag vom 18. bis 20. Dezember war der letzte des Jahres — Bayern gegen Bremen am Freitag, Leipzig gegen Dortmund am Samstag. Leverkusen führt die Weihnachtstabelle mit 31 Punkten an, vor Freiburg und Dortmund (je 30) und Bayern (29). Weiter geht es erst am Freitag, dem 8. Januar 2027.")
f.para("Nach dem 13. Spieltag war es oben ganz eng: Dortmund 30 Punkte, Leverkusen 28, Freiburg 27, Bayern 26 — nur vier Punkte zwischen Platz eins und vier.")
f.para("Handball-EM der Frauen: Halbfinale am Freitag, dem 18. Dezember, Finale am Sonntag, dem 20. Dezember, in Kattowitz. Deutschland schlug im Halbfinale Ungarn 29:25. Im Finale gewann Frankreich 28:18 gegen Deutschland — Silber für Deutschland.")
f.para("Darts-WM in London: Neun Deutsche waren dabei — so viele wie nie. Die erste Runde lief vom 11. bis 19. Dezember, die zweite Runde bis zum 23. Dezember. Schindler (3:0 gegen Sedláček), Springer (3:1 gegen Arihara) und Hopp (3:0 gegen Nijman) stehen in Runde drei. An Weihnachten ist Pause, am Sonntag, dem 27. Dezember, geht es mit der dritten Runde weiter.")
f.para("Und dann die Schanze: Am Sonntag, dem 27. Dezember, um 19 Uhr ist die Eröffnung der Vierschanzentournee in Oberstdorf. Neu in diesem Jahr: Die Frauen springen erstmals an allen vier Orten mit — Oberstdorf, Garmisch-Partenkirchen, Innsbruck und Bischofshofen.")
f.para("Am Sonntag, dem 20. Dezember, wurden in Baden-Baden die Sportler des Jahres geehrt — zum 80. Mal. Die Sieger: Alexander Zverev (Tennis), Emma Aicher (Ski alpin) und die Hockey-Männer als Mannschaft des Jahres.")
f.gloss("die Winterpause: a pausa da liga no inverno · der Tabellenführer: a equipa em primeiro lugar · die Schanze: a colina grande para os saltadores de esqui · die Eröffnung: o início solene · erstmals: pela primeira vez.")
f.end_report()

bx = COLX[3]
image(p, "kopfball.jpg", bx, 200, CW, 470)
cy3 = caption(p, bx, 670, CW, "Kopfball im Spiel: In der Bundesliga ist jetzt Winterpause — weiter geht es am 8. Januar 2027. (Seite 4)",
              "Foto: DVIDS (Armed Forces Soccer Championship, Destin, Florida, 2010) — public domain")
ey3 = cy3 + 26
etvous = "E tu? Vês desporto no Natal — dardos, basquetebol ou saltos de esqui? Escreve duas frases em alemão!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "DER SPORTKALENDER　(21. bis 27. Dezember)", 26, "sans", True, OLIVE)
rows = [
    ("Mo 21.12.", "abends", "Darts-WM, 2. Runde: Martin Schindler spielt in London"),
    ("Di 22.12.", "ganztags", "Handball-Bundesliga, 18. Spieltag (auch am 23. Dezember)"),
    ("Mi 23.12.", "19.00", "Weihnachtssingen: Union Berlin im Stadion An der Alten Försterei"),
    ("Mi 23.12.", "ganztags", "Darts-WM: Ende der 2. Runde — dann Weihnachtspause"),
    ("Do 24.12.", "—", "Heiligabend: kein Sport, alle Ligen pausieren"),
    ("Fr 25.12.", "—", "1. Weihnachtsfeiertag: Darts-Pause bis 26. Dezember"),
    ("Sa 26.12.", "15.00", "Basketball: Phoenix Hagen gegen Bayern München"),
    ("So 27.12.", "ganztags", "Basketball: Hamburg Towers gegen ALBA Berlin"),
    ("So 27.12.", "ganztags", "Darts-WM, 3. Runde: Neustart nach der Pause"),
    ("So 27.12.", "19.00", "Vierschanzentournee: Eröffnung in Oberstdorf"),
    ("Fr 08.01.", "abends", "Bundesliga, 15. Spieltag: Neustart nach der Winterpause"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 200, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Alle Zeiten in MEZ. Tabelle nach dem 13. Spieltag: Dortmund 30, Leverkusen 28, Freiburg 27, Bayern 26. Ergebnisse des 14. Spieltags: siehe oben."
p.para(MX, yy + 29, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1740
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　LESEVERSTEHEN", 25)
e.bridge("Lê o artigo na página 4 e escolhe a resposta certa.")
e.ex("B1", "Escolha múltipla", "A", "30 Punkte",
     "Wie viele Punkte hatte Dortmund nach dem 13. Spieltag? A. 30 · B. 26 · C. 28", size=22, gap=8)
e.ex("B1", "Escolha múltipla", "B", "8. Januar 2027",
     "Die Bundesliga startet wieder am... A. 27. Dezember · B. 8. Januar 2027 · C. 1. Januar 2027", size=22, gap=8)
e.ex("B1", "Escolha múltipla", "C", "Oberstdorf",
     "Die Vierschanzentournee beginnt in... A. Innsbruck · B. Garmisch · C. Oberstdorf", size=22, gap=8)
e.ex("B1", "Escolha múltipla", "A", "neun",
     "Wie viele Deutsche waren bei der Darts-WM? A. neun · B. fünf · C. zwölf", size=22, gap=8)
e.ex("B1", "Escolha múltipla", "C", "Frauen überall",
     "Neu bei der Tournee: A. ein fünfter Ort · B. kein Schnee · C. Frauen an allen vier Orten", size=22, gap=8)
e.head("B　DIE WÖRTER", 25)
e.match_set("B1", "Ligar as palavras",
            ["die Winterpause", "der Tabellenführer", "die Schanze", "die Eröffnung"],
            ["der große Hügel für Skispringer",
             "die Pause der Liga im Winter",
             "der feierliche Anfang",
             "das Team auf Platz 1 der Tabelle"],
            ["b", "d", "a", "c"],
            ["Pause: b", "Platz 1: d", "Hügel: a", "Anfang: c"],
            instr="Ligar as palavras")
e.head("C　KOMPARATIV", 25)
e.bridge("Completa com o comparativo (a forma base está entre parênteses).")
e.ex("B1", "Texto com lacunas", "mehr", "30 > 26",
     "Dortmund hatte ___ (viel) Punkte als Bayern.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto com lacunas", "später", "27.12. > 23.12.",
     "Die Tournee-Eröffnung ist ___ (spät) als das Weihnachtssingen.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto com lacunas", "früher", "21.12. vor 27.12.",
     "Schindler spielt ___ (früh) als die Skispringer.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto com lacunas", "weniger", "26 < 30",
     "Bayern hatte ___ (wenig) Punkte als Dortmund.", instr="Completa", size=22, gap=8)
e.head("D　DER KALENDER", 25)
e.bridge("Lê o calendário acima e escolhe a resposta certa.")
e.ex("B1", "Escolha múltipla", "A", "27. Dezember, 19 Uhr",
     "Die Eröffnung in Oberstdorf ist am... A. 27.12., 19 Uhr · B. 23.12., 19 Uhr · C. 26.12., 15 Uhr", size=22, gap=8)
e.ex("B1", "Escolha múltipla", "B", "Hagen – Bayern",
     "Basketball am 26. Dezember: A. Hamburg – Berlin · B. Hagen – Bayern · C. Berlin – Hagen", size=22, gap=8)
e.ex("B1", "Escolha múltipla", "C", "3. Runde",
     "Darts am 27. Dezember: A. Finale · B. 1. Runde · C. 3. Runde", size=22, gap=8)
e.ex("B1", "Escolha múltipla", "A", "19 Uhr",
     "Union Berlin singt am 23. Dezember um... A. 19 Uhr · B. 20.15 Uhr · C. 15 Uhr", size=22, gap=8)
e.ex("B1", "Escolha múltipla", "C", "vier Punkte",
     "Zwischen Platz eins und vier lagen... A. zwei Punkte · B. zehn Punkte · C. vier Punkte", size=22, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
