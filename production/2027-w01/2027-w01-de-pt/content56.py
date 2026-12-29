# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUGEND", "Die Lucerna", "NÍVEL B1　Resoluções: primeira semana, Dry January e escola")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P5-main")
f.title("Woche eins: Halten die Vorsätze noch?", 32)
f.byline("Redação Lucerna　Nível: B1")
f.para("Eine Woche ist das neue Jahr alt — und die Vorsätze? 5.211 Erwachsene nahmen an der FOM-Umfrage teil, 5.184 beantworteten die Wunschfrage: 55 Prozent wollen weniger Stress, 44 Prozent gesünder essen, 41 Prozent mehr Zeit für sich. Jetzt kommt die erste echte Woche.")
f.para("Junge Menschen (18 bis 29) wollen besonders: im Beruf weiterkommen (46 Prozent), weniger Handy (44 Prozent), sich weiterbilden (43 Prozent) und besser aufs Geld achten (38 Prozent). Woche eins ist der Test: Hält der Vorsatz auch am Montagmorgen?")
f.para("Zwei Aktionen helfen beim Durchhalten: Dry January — ein Monat ohne Alkohol — und Veganuary — ein Monat vegan. In Cafés und Bars gibt es im Januar mehr alkoholfreie Getränke und pflanzliche Gerichte. Wichtig: Probieren zählt, nicht Perfektion. Ein Fehler ist kein Ende.")
f.para("Für Schülerinnen und Schüler beginnt die Schule wieder: in acht Ländern am 4. Januar, in anderen erst am 7., 11. oder 13. Januar. Wer noch Ferien hat, schaut Sport: Vierschanzen-Finale, Tour de Ski in Oberstdorf, Biathlon in Ruhpolding — und am Freitag Bundesliga.")
f.para("Auch Darts war ein Fest für junge Fans: Kostüme, Gesänge — und Martin Schindlers Neun-Darter am 27. Dezember, der erste eines Deutschen bei einer WM. Neun Pfeile, 501 Punkte, ein perfektes Spiel. Das Finale am 3. Januar: [TO-FILL 9 · fällig 3. Januar].")
f.para("Und im Kino? „Das NEINhorn“ läuft weiter, am 7. Januar starten „Fjord“ und „Werwulf“. Weniger Handy, mehr Kino — auch das ist ein Vorsatz. Kleine Schritte, jeden Tag: So wird aus Woche eins ein ganzes Jahr.")
f.para("Unser Tipp für Woche eins: Schreiben Sie Ihren Vorsatz auf einen Zettel und hängen Sie ihn an die Tür — neben die Kreide der Sternsinger. Wer ihn jeden Tag sieht, hält länger durch.")
f.gloss("der Vorsatz: uma resolução para o ano novo · durchhalten: aguentar, não desistir · alkoholfrei: sem álcool · pflanzlich: vegetal, sem produtos animais · der Wecker: o despertador · der Zettel: um papelinho.")
f.end_report()

ix = COLX[3]
facts = ["55 Prozent wollen weniger Stress.",
         "44 Prozent der Jungen: weniger Handy.",
         "Dry January: ein Monat ohne Alkohol."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "VORSÄTZE & JANUAR", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 facts ends", sy3 + sh)
words = ["der Vorsatz — uma resolução para o ano novo",
         "durchhalten — aguentar, não desistir",
         "alkoholfrei — sem álcool",
         "pflanzlich — vegetal, de plantas",
         "der Pfeil — a seta que se lança",
         "das Kostüm — o fato de disfarce"]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(words) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in words)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JUGENDWÖRTER", 24, "sans", True, OLIVE)
yy3 += 52
for t in words:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 vocab ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "E você? A sua resolução ainda aguenta: menos telemóvel, mais desporto, mais alemão? Qual é o seu plano para a segunda semana? Escreva duas frases em alemão!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P5 col3 undsie ends", ey3 + eh)

sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 390, fill=BOX)
p.text(sx + 24, 1162, "DIE VORSÄTZE FÜR 2027 (UMFRAGE)", 24, "sans", True, OLIVE)
bars = [("Weniger Stress", 55, "55 %"),
        ("Gesünder essen", 44, "44 %"),
        ("Mehr Zeit für sich", 41, "41 %")]
byy = 1184
for lab, v, zh in bars:
    p.text(sx + 24, byy + 26, lab, 22, "serif", True, INK)
    p.text(sx + 300, byy + 26, zh, 20, "sans", False, GREY)
    p.rect(sx + 400, byy + 4, v * 7, 30, fill=OLIVE)
    p.text(sx + 400 + v * 7 + 16, byy + 26, f"{zh}", 22, "sans", True, OLIVE)
    byy += 46
p.text(sx + 24, byy + 22, "ANTEILE IN PROZENT — 5.184 ANTWORTEN ZUR WUNSCHFRAGE, UMFRAGE DER FOM HOCHSCHULE.", 19.5, "sans", False, GREY)
p.para(sx + 24, byy + 56, "Die Balken zeigen die Anteile: 55 → 44 → 41 Prozent. Weniger Stress liegt klar vorn — mehr als die Hälfte der Befragten.", 20.5, "serif", False, INK, swd - 48, 1.42)

ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　LESEVERSTEHEN", 25, gap=6)
e.bridge("Relê com calma o artigo na página 5 e escolhe a resposta certa.", gap=6)
e.ex("B1", "Escolha múltipla", "A", "menos stress",
     "Vorsatz Nummer eins ist... A. weniger Stress · B. mehr Handy · C. mehr Arbeit", size=22, gap=6)
e.ex("B1", "Escolha múltipla", "B", "55 por cento",
     "Weniger Stress wollen... A. 41 Prozent · B. 55 Prozent · C. 38 Prozent", size=22, gap=6)
e.ex("B1", "Escolha múltipla", "B", "nada de álcool",
     "Dry January heißt... A. kein Fleisch · B. kein Alkohol · C. kein Sport", size=22, gap=6)
e.ex("B1", "Escolha múltipla", "B", "44 por cento",
     "Weniger Handy wollen bei den Jungen... A. 17 Prozent · B. 44 Prozent · C. 55 Prozent", size=22, gap=6)
e.ex("A2", "Escolha múltipla", "B", "7 de janeiro",
     "„Fjord“ und „Werwulf“ starten am... A. 4. Januar · B. 7. Januar · C. 10. Januar", size=22, gap=6)
e.head("B　WÖRTER AUS DEM TEXT", 25, gap=6)
e.bridge("Completa com as palavras da caixa.", gap=6)
e.para("Vorsatz · durchhalten · alkoholfrei · pflanzlich · Pfeil · Kostüm", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Texto com lacunas", "Vorsatz", "resolução para o ano novo",
     "Ein guter ___ ist klein und klar.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto com lacunas", "durchhalten", "não desistir",
     "Woche eins ist der Test: Wer kann ___?", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto com lacunas", "alkoholfrei", "sem álcool",
     "Die Getränke in Bars sind im Januar oft ___.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto com lacunas", "pflanzlich", "de plantas",
     "Veganuary-Gerichte sind ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "Pfeil", "a seta",
     "Bei Darts wirft man einen ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "Kostüm", "disfarce",
     "Die Darts-Fans tragen oft ein ___.", instr="Completa", size=22, gap=6)
e.head("C　SÄTZE MIT «NICHT»", 25, gap=6)
e.bridge("Reescreve as frases com «nicht». Atenção à posição de «nicht» na frase.", gap=6)
e.ex("B1", "Construção de frases", "Nimm nicht jeden Vorsatz auf einmal.", "nicht + acusativo",
     "Nimm jeden Vorsatz auf einmal. → ___", instr="Reescreve", size=22, gap=6)
e.ex("B1", "Construção de frases", "Schau nicht den ganzen Tag aufs Handy.", "nicht + tempo",
     "Schau den ganzen Tag aufs Handy. → ___", instr="Reescreve", size=22, gap=6)
e.ex("B1", "Construção de frases", "Ärgere dich nicht über jeden Fehler.", "sich ärgern (irritar-se)",
     "Ärgere dich über jeden Fehler. → ___", instr="Reescreve", size=22, gap=6)
e.ex("B1", "Construção de frases", "Trink nicht jeden Abend Alkohol.", "nicht + tempo",
     "Trink jeden Abend Alkohol. → ___", instr="Reescreve", size=22, gap=6)
e.head("D　RICHTIG ODER FALSCH?", 25, gap=6)
e.bridge("Decide: verdadeiro ou falso?", gap=6)
e.ex("A2", "Verdadeiro ou falso", "Richtig", "5.184 respostas",
     "5.184 Erwachsene beantworteten die Wunschfrage.", instr="Decide", size=22, gap=6)
e.ex("B1", "Verdadeiro ou falso", "Falsch", "3 de janeiro",
     "Das Darts-Finale ist am 10. Januar.", instr="Decide", size=22, gap=6)
e.ex("A2", "Verdadeiro ou falso", "Richtig", "38 por cento",
     "38 Prozent der Jungen wollen besser auf ihr Geld achten.", instr="Decide", size=22, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jugend.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERTIEFUNG", "Die Lucerna", "NÍVEL B2　Federalismo: feriados, férias e local de trabalho")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P6-main")
f.title("Warum drei Länder frei haben und dreizehn nicht", 32)
f.byline("Redação Lucerna　Nível: B2")
f.para("Deutschland ist ein Bundesstaat: Sechzehn Länder machen viele Regeln selbst — auch Feiertage und Schulferien. Deshalb ist der 6. Januar nur in Baden-Württemberg, Bayern und Sachsen-Anhalt gesetzlicher Feiertag. In dreizehn Ländern wird gearbeitet.")
f.para("Bayern und Baden-Württemberg sind traditionell katholisch; in Sachsen-Anhalt ist der Tag gesetzlicher Feiertag, obwohl dort wenige Katholiken leben. Entscheidend ist der Arbeitsort: Wer in Bayern arbeitet und in Hessen wohnt, hat frei — und umgekehrt.")
f.para("Die Weihnachtsferien enden gestaffelt: Schulstart am 4. Januar in acht Ländern, am 7. in NRW und Schleswig-Holstein, am 11. in fünf Ländern, am 13. in Hessen. Nur die Sommerferien plant die Kultusministerkonferenz gemeinsam.")
f.para("Für Familien heißt das: Urlaub und Betreuung landesgenau planen. Ein Kind in Hessen hat noch Ferien, wenn ein Kind in Berlin schon Hausaufgaben macht. Föderalismus ist hier ein Kalender an der Küchenwand.")
f.para("Seit dem 1. Januar gelten bundesweite Regeln: Mindestlohn 14,60 Euro, Minijob-Grenze 633 Euro, Deutschlandticket 66,80 Euro, Kindergeld 259 Euro. 267 Euro stehen nur in einem Entwurf.")
f.para("Die Böller-Debatte geht weiter: Der Verbotsantrag liegt im Innenausschuss. Feinstaub-Werte der Silvesternacht: [TO-FILL 11 · fällig 1. Januar]. Tradition ist Ländersache, Luft ist Bundessache.")
f.para("Wer Deutschland verstehen will, muss sechzehn Kalender lesen. Drei Länder haben frei, dreizehn arbeiten — und alle feiern denselben Tag auf ihre Weise.")
f.gloss("der Bundesstaat: um Estado formado por vários Länder · gesetzlich: estabelecido por lei · der Arbeitsort: o local de trabalho, não o de residência · gestaffelt: escalonado, não tudo no mesmo dia · die Betreuung: o cuidado das crianças.")
f.end_report()

ix = COLX[3]
tl = [("3", "Länder mit Feiertag am 6. Januar."),
      ("13", "Länder arbeiten am 6. Januar normal."),
      ("8", "Länder: Schulstart am 4. Januar."),
      ("13.1.", "Schulstart Hessen, am spätesten."),
      ("16", "Bundesländer, sechzehn Kalender.")]
NW = max(text_w(yr, "sans", True, 21) for yr, _t in tl)
tlh = 45 + 30.5 * len(tl) + 29.11 * sum(len(wrap(t, "serif", False, 20.5, CW - NW - 34)) for yr, t in tl)
p.rect(ix, 200, CW, tlh, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DIE ZAHLEN", 24, "sans", True, OLIVE)
yy3 += 52
for yr, t in tl:
    p.text(ix + 22, yy3 + 21, yr, 21, "sans", True, OLIVE)
    yy3 = p.para(ix + 22 + NW + 12, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - NW - 34, 1.42) + 10
print("P6 col3 numbers ends", 200 + tlh)
deb = "Feiertage und Ferien: Ländersache. Mindestlohn und Ticket: Bundessache. Wer den Unterschied kennt, liest den Januar richtig."
hy3 = 200 + tlh + 26
hh = 140 + 29.82 * len(wrap(deb, "serif", False, 21, CW - 44))
p.rect(ix, hy3, CW, hh, fill="#f0eee5")
yy3 = hy3 + 16
p.text(ix + 22, yy3 + 26, "DIE DEBATTE IN EINEM SATZ", 22.5, "sans", True, OLIVE)
yy3 += 50
p.para(ix + 22, yy3 + 21, deb, 21, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", hy3 + hh)

sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 252, fill="#f0eee5")
p.text(sx + 24, 1162, "LÄNDERSACHE ODER BUNDESSACHE?", 24, "sans", True, OLIVE)
p.text(sx + 24, 1210, "LÄNDERSACHE — JEDES LAND SELBST", 21, "sans", True, OLIVE)
p.text(sx + 24 + (swd - 48) // 2, 1210, "BUNDESSACHE — FÜR ALLE GLEICH", 21, "sans", True, OLIVE)
pro = ["Feiertag am 6. Januar in drei Ländern.",
       "Schulferien mit sechzehn Kalendern."]
contra = ["Mindestlohn 14,60 Euro je Stunde.",
          "Deutschlandticket 66,80 Euro im Monat."]
pyy = 1232
for t in pro:
    pyy2 = p.para(sx + 24, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8
pyy = 1232
for t in contra:
    pyy2 = p.para(sx + 24 + (swd - 48) // 2, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8

cy = 1420
p.hline(MX, RIGHT, cy - 12, OLIVE, 2)
p.text(MX, cy + 28, "DER SCHULSTART: WIE VIELE LÄNDER?", 26, "sans", True, OLIVE)
bars = [("Mo 4. Januar", 8, "8 Länder"),
        ("Do 7. Januar", 2, "2 Länder"),
        ("Mo 11. Januar", 5, "5 Länder"),
        ("Mi 13. Januar", 1, "1 Land")]
byy = cy + 54
for lab, v, zh in bars:
    p.text(MX, byy + 26, lab, 22, "serif", True, INK)
    p.text(MX + 360, byy + 26, zh, 20, "sans", False, GREY)
    p.rect(MX + 470, byy + 4, v * 70, 30, fill=OLIVE)
    p.text(MX + 470 + v * 70 + 16, byy + 26, f"{zh}", 22, "sans", True, OLIVE)
    byy += 46
p.text(MX, byy + 22, "ERSTER SCHULTAG NACH DEN WEIHNACHTSFERIEN — 8 + 2 + 5 + 1 = 16 BUNDESLÄNDER.", 19.5, "sans", False, GREY)

ey = 1700
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　DAS DIAGRAMM LESEN", 25, gap=6)
e.bridge("Lê o gráfico acima e escolhe a resposta certa.", gap=6)
e.ex("B1", "Escolha múltipla", "A", "8 Länder",
     "Schulstart am 4. Januar in... A. 8 Ländern · B. 2 Ländern · C. 5 Ländern", size=22, gap=6)
e.ex("B1", "Escolha múltipla", "C", "5 Länder",
     "Schulstart am 11. Januar in... A. 1 Land · B. 2 Ländern · C. 5 Ländern", size=22, gap=6)
e.ex("B1", "Escolha múltipla", "B", "16 Länder",
     "8 + 2 + 5 + 1 = ... A. 15 Länder · B. 16 Länder · C. 13 Länder", size=22, gap=6)
e.ex("B1", "Escolha múltipla", "B", "Hessen",
     "Am spätesten beginnt die Schule in... A. Bayern · B. Hessen · C. Berlin", size=22, gap=6)
e.ex("B1", "Escolha múltipla", "B", "3 Länder",
     "Feiertag am 6. Januar in... A. 13 Ländern · B. 3 Ländern · C. 16 Ländern", size=22, gap=6)
e.ex("B2", "Escolha múltipla", "A", "local de trabalho",
     "Am 6. Januar entscheidet... A. der Arbeitsort · B. der Wohnort · C. die Schule", size=22, gap=6)
e.head("B　LESEVERSTEHEN (B2)", 25, gap=6)
e.bridge("Lê o artigo na página 6 e escolhe a resposta certa.", gap=6)
e.ex("B2", "Escolha múltipla", "A", "feriado legal",
     "Der 6. Januar ist in Sachsen-Anhalt... A. gesetzlicher Feiertag · B. normaler Arbeitstag · C. nur ein Kirchenfest", size=22, gap=6)
e.ex("B2", "Escolha múltipla", "B", "férias de verão",
     "Gemeinsam geplant werden nur die... A. Weihnachtsferien · B. Sommerferien · C. Feiertage", size=22, gap=6)
e.ex("B2", "Escolha múltipla", "A", "259 Euro",
     "Das Kindergeld bleibt bei... A. 259 Euro · B. 267 Euro · C. 633 Euro", size=22, gap=6)
e.ex("B1", "Escolha múltipla", "C", "comissão de Assuntos Internos",
     "Der Böller-Antrag liegt im... A. Kino · B. Rathaus · C. Innenausschuss", size=22, gap=6)
e.head("C　GRAMMATIK", 25, gap=6)
e.bridge("Completa com a forma certa (a forma base está entre parênteses).", gap=6)
e.ex("B2", "Texto com lacunas", "wird", "passivo singular",
     "In dreizehn Ländern ___ (werden) am 6. Januar gearbeitet.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto com lacunas", "ob", "pergunta indireta",
     "Niemand weiß, ___ das Böller-Verbot kommt oder nicht.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto com lacunas", "beginnt", "beginnen → beginnt",
     "Die Schule ___ (beginnen) in Hessen am 13. Januar.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto com lacunas", "gelten", "plural: die Regeln",
     "Seit dem 1. Januar ___ (gelten) die neuen Regeln.", instr="Completa", size=22, gap=6)
e.head("D　WÖRTER DER DEBATTE", 25, gap=6)
e.bridge("Completa com as palavras da caixa.", gap=6)
e.para("Bundesland · Feiertag · Arbeitsort · Sommerferien", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Texto com lacunas", "Bundesland", "Land federado",
     "Jedes ___ macht seinen eigenen Ferienkalender.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto com lacunas", "Feiertag", "feriado",
     "Der 6. Januar ist in drei Ländern ein ___.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto com lacunas", "Arbeitsort", "local de trabalho",
     "Entscheidend ist der ___, nicht der Wohnort.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto com lacunas", "Sommerferien", "férias de verão",
     "Nur die ___ plant man gemeinsam.", instr="Completa", size=22, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-vertiefung.svg")
print("P6 saved, exercises so far:", len(REG))
