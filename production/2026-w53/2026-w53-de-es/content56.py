# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUGEND", "Die Lucerna", "LEVEL B1　Vorsätze, NEINhorn & Darts")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P5-main")
f.title("Weniger Stress, weniger Handy: die Vorsätze 2027", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B1")
f.para("Was nehmen sich die Menschen für 2027 vor? Die FOM Hochschule fragte über 5.200 Erwachsene. Platz eins: weniger Stress (55 Prozent). Etwa die Hälfte will mehr Sport und mehr Zeit mit Familie und Freunden. 44 Prozent wollen gesünder essen, 41 Prozent mehr Zeit für sich.")
f.para("Junge Menschen (18 bis 29) sind besonders sparsam: 38 Prozent wollen besser aufs Geld achten, bei Älteren nur 17 Prozent. 46 Prozent wollen im Beruf weiterkommen, 44 Prozent weniger Handy, 43 Prozent sich weiterbilden.")
f.para("Ein guter Vorsatz ist klein und klar: nicht „mehr Sport“, sondern „zweimal pro Woche laufen“. Weniger Handy? Abends in ein anderes Zimmer damit. Wichtig: Die Umfrage zeigt Wünsche, keine Garantie — aber ein Anfang ist sie allemal.")
f.para("Im Kino sagt ein kleines Einhorn zu allem „Nein!“: „Das NEINhorn“ startet am 1. Januar. Seine Freunde WASbär und NAhHUND spielen mit den Wörtern Nein, Doch, Was und Na und. Auf Deutsch antwortet man auf eine negative Frage mit „Doch!“: „Kommst du nicht mit?“ — „Doch, ich komme mit!“")
f.para("Und Darts? Die WM in London ist ein Fest für junge Fans: Kostüme, Gesänge, neun Deutsche — und jeder Pfeil zählt. Am 3. Januar ist das Finale, erstmals an einem Sonntag. Wer gewinnt, steht bei Redaktionsschluss noch nicht fest — aber die Party ist sicher.")
f.para("Auch die Sternsinger sind jung: Etwa 1.000 Kinder eröffnen die Aktion am 29. Dezember in Münster. Weniger Stress, mehr Zeit für andere — vielleicht der beste Vorsatz für 2027.")
f.para("Und Silvester? Tanzen in Berlin bei „Yeah 27!“, „Dinner for One“ auf dem Sofa oder Joko und Klaas um 20.15 Uhr auf ProSieben — Hauptsache zusammen. Am nächsten Morgen beginnt das neue Jahr — und mit ihm die Vorsätze. Kleine Schritte, jeden Tag.")
f.gloss("der Vorsatz: un plan para el año nuevo · sich vornehmen: hacer un plan · sparsam: gastar poco dinero · sich weiterbilden: aprender cosas nuevas para el trabajo · die Umfrage: muchas personas responden a preguntas.")
f.end_report()

ix = COLX[3]
facts = ["55 Prozent wollen weniger Stress.",
         "44 Prozent der Jungen: weniger Handy.",
         "„Doch!“ ist die Antwort auf Nein-Fragen."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "VORSÄTZE & NEINHORN", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 facts ends", sy3 + sh)
words = ["der Vorsatz — un plan para el año nuevo",
         "der Stress — demasiada presión en la vida diaria",
         "sparsam — gastar poco dinero",
         "das Handy — el teléfono móvil",
         "der Pfeil — el dardo en los dardos",
         "das Kostüm — ropa para disfrazarse"]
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
etvous = "¿Y usted? ¿Qué se propone para 2027: menos móvil, más deporte, más alemán? ¡Escriba dos frases en alemán!"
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
p.text(sx + 24, byy + 22, "ANTEILE IN PROZENT — ÜBER 5.200 ERWACHSENE, UMFRAGE DER FOM HOCHSCHULE.", 19.5, "sans", False, GREY)
p.para(sx + 24, byy + 56, "Die Balken zeigen die Anteile: 55 → 44 → 41 Prozent. Weniger Stress liegt klar vorn — mehr als die Hälfte der Befragten.", 20.5, "serif", False, INK, swd - 48, 1.42)

ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　LESEVERSTEHEN", 25, gap=6)
e.bridge("Lee otra vez con calma el artículo de la página 5 y elige después la respuesta correcta.", gap=6)
e.ex("B1", "Opción múltiple", "A", "weniger Stress",
     "Vorsatz Nummer eins ist... A. weniger Stress · B. mehr Handy · C. mehr Arbeit", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "55 Prozent",
     "Weniger Stress wollen... A. 41 Prozent · B. 55 Prozent · C. 38 Prozent", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "Doch",
     "„Kommst du nicht mit?“ — „___, ich komme mit!“ A. Nein · B. Doch · C. Was", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "44 Prozent",
     "Weniger Handy wollen bei den Jungen... A. 17 Prozent · B. 44 Prozent · C. 55 Prozent", size=22, gap=6)
e.ex("A2", "Opción múltiple", "B", "1. Januar",
     "„Das NEINhorn“ startet am... A. 31. Dezember · B. 1. Januar · C. 3. Januar", size=22, gap=6)
e.head("B　WÖRTER AUS DEM TEXT", 25, gap=6)
e.bridge("Completa con las palabras del recuadro.", gap=6)
e.para("Vorsatz · Stress · sparsam · Handy · Pfeil · Kostüm", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Texto con huecos", "Vorsatz", "Plan fürs neue Jahr",
     "Ein guter ___ ist klein und klar.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Stress", "zu viel Druck",
     "55 Prozent wollen weniger ___.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "sparsam", "wenig Geld ausgeben",
     "Junge Menschen sind besonders ___.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Handy", "Mobiltelefon",
     "44 Prozent wollen weniger ___ und soziale Medien.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "Pfeil", "der Wurfpfeil",
     "Bei Darts wirft man einen ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "Kostüm", "Verkleidung",
     "Die Darts-Fans tragen oft ein ___.", instr="Completa", size=22, gap=6)
e.head("C　SÄTZE MIT «NICHT»", 25, gap=6)
e.bridge("Reescribe las frases con „nicht“. Fíjate en la posición de „nicht“ en la frase.", gap=6)
e.ex("B1", "Construcción de oraciones", "Nimm nicht jeden Vorsatz auf einmal.", "nicht + Akkusativ",
     "Nimm jeden Vorsatz auf einmal. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Schau nicht den ganzen Tag aufs Handy.", "nicht + Zeitangabe",
     "Schau den ganzen Tag aufs Handy. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Ärgere dich nicht über jeden Fehler.", "sich ärgern",
     "Ärgere dich über jeden Fehler. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Feiere nicht allein, feiere zusammen.", "nicht allein",
     "Feiere allein, feiere zusammen. → ___", instr="Reescribe", size=22, gap=6)
e.head("D　RICHTIG ODER FALSCH?", 25, gap=6)
e.bridge("Decide: ¿verdadero o falso?", gap=6)
e.ex("A2", "Verdadero o falso", "Richtig", "über 5.200",
     "Über 5.200 Erwachsene haben geantwortet.", instr="Decide", size=22, gap=6)
e.ex("B1", "Verdadero o falso", "Falsch", "3. Januar",
     "Das Darts-Finale ist am 31. Dezember.", instr="Decide", size=22, gap=6)
e.ex("A2", "Verdadero o falso", "Richtig", "38 Prozent",
     "38 Prozent der Jungen wollen besser auf ihr Geld achten.", instr="Decide", size=22, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jugend.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERTIEFUNG", "Die Lucerna", "LEVEL B2　Neue Regeln, Bundesrat & Böller-Debatte")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P6-main")
f.title("Ab 1. Januar gilt es: die neuen Regeln 2027", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B2")
f.para("Am 18. Dezember billigte der Bundesrat die letzten großen Gesetze des Jahres: den Bundeshaushalt 2027 (fast 556 Milliarden Euro Ausgaben) und die erste Stufe der Pflegereform. Beide gelten überwiegend ab 1. Januar 2027.")
f.para("Für den Alltag heißt das: Der Mindestlohn steigt von 13,90 auf 14,60 Euro je Stunde, die Minijob-Grenze von 603 auf 633 Euro im Monat. Das Deutschlandticket kostet künftig 66,80 statt 63 Euro. Die Stromsteuer sinkt auf 0,1 Cent je Kilowattstunde, nur für 2027.")
f.para("In der Pflege bleibt der Entlastungsbetrag für Pflegegrad 2 bis 5: künftig bis zu 393 Euro je Quartal statt 131 Euro im Monat. Wer 2026 schon Pflegegrad 1 hatte, behält den Anspruch bis Ende Juni 2028. Die Verhinderungspflege sinkt auf 1.100 bis 3.000 Euro im Jahr, je nach Pflegegrad.")
f.para("Wichtig: beschlossen ist nicht geplant. Das Kindergeld bleibt bei 259 Euro — 267 Euro stehen nur in einem Entwurf. Nicht alles, was angekündigt wird, gilt schon.")
f.para("Und die Böller? Feuerwerk der Kategorie F2 darf man nur vom 29. bis 31. Dezember kaufen und nur an Silvester und Neujahr zünden. Die Grünen haben am 15. Dezember ein bundesweites Verbot für privates F2-Feuerwerk beantragt; am 18. Dezember wurde er beraten und an den Innenausschuss überwiesen.")
f.para("Die Argumente: Feuerwerk macht etwa 2.050 Tonnen Feinstaub (PM10) im Jahr, rund 75 Prozent in der Silvesternacht (Umweltbundesamt); 2024/25 gab es 905 Augenverletzungen. Dagegen: Tradition und etwa 192 Millionen Euro Umsatz (2025/26). Werte dieses Jahres: [TO-FILL 9 · fällig 1. Januar].")
f.para("Beschlossen oder geplant, erlaubt oder verboten: 2027 beginnt mit klaren Regeln — und einer offenen Debatte.")
f.gloss("billigen: aprobar oficialmente · der Entwurf: un proyecto, todavía no una ley · der Feinstaub: partículas muy pequeñas en el aire · die Debatte: una discusión con argumentos.")
f.end_report()

ix = COLX[3]
tl = [("18.12.", "Bundesrat billigt Haushalt und Pflegereform."),
      ("556 Mrd.", "Euro Ausgaben im Bundeshaushalt 2027."),
      ("14,60 €", "Mindestlohn ab 1. Januar — vorher 13,90 Euro."),
      ("66,80 €", "Deutschlandticket ab Januar — vorher 63 Euro."),
      ("259 €", "Kindergeld bleibt — 267 Euro sind nur geplant.")]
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
deb = "Beschlossen: mehr Mindestlohn, teureres Ticket, billigerer Strom. Geplant: mehr Kindergeld. Offen: das Böller-Verbot. Wer den Unterschied kennt, liest 2027 richtig."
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
p.text(sx + 24, 1162, "BESCHLOSSEN ODER GEPLANT?", 24, "sans", True, OLIVE)
p.text(sx + 24, 1210, "BESCHLOSSEN — GILT AB 1. JANUAR", 21, "sans", True, OLIVE)
p.text(sx + 24 + (swd - 48) // 2, 1210, "GEPLANT — GILT NOCH NICHT", 21, "sans", True, OLIVE)
pro = ["Mindestlohn 14,60 Euro je Stunde.",
       "Deutschlandticket 66,80 Euro im Monat."]
contra = ["Kindergeld 267 Euro — noch Entwurf.",
          "Böller-Verbot — beraten, jetzt im Innenausschuss."]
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
p.text(MX, cy + 28, "DER MINDESTLOHN STEIGT", 26, "sans", True, OLIVE)
bars = [("Heute", 13.9, "13,90 €"),
        ("Ab 2027", 14.6, "14,60 €")]
byy = cy + 54
for lab, v, zh in bars:
    p.text(MX, byy + 26, lab, 22, "serif", True, INK)
    p.text(MX + 360, byy + 26, zh, 20, "sans", False, GREY)
    p.rect(MX + 470, byy + 4, v * 40, 30, fill=OLIVE)
    p.text(MX + 470 + v * 40 + 16, byy + 26, f"{zh}", 22, "sans", True, OLIVE)
    byy += 46
p.text(MX, byy + 22, "MINDESTLOHN JE STUNDE IN EURO — HEUTE 13,90 EURO, AB 2027 14,60 EURO.", 19.5, "sans", False, GREY)

ey = 1700
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　DAS DIAGRAMM LESEN", 25, gap=6)
e.bridge("Lee el gráfico de arriba y elige la respuesta correcta.", gap=6)
e.ex("B1", "Opción múltiple", "A", "13,90 Euro",
     "Der Mindestlohn heute: A. 13,90 Euro · B. 14,60 Euro · C. 63 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "C", "14,60 Euro",
     "Der Mindestlohn ab 2027: A. 13,90 Euro · B. 14 Euro · C. 14,60 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "70 Cent mehr",
     "14,60 − 13,90 = ... A. 7 Cent · B. 70 Cent · C. 1,70 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "66,80 Euro",
     "Das Deutschlandticket kostet ab 2027... A. 63 Euro · B. 66,80 Euro · C. 60 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "259 Euro",
     "Das Kindergeld bleibt am 1. Januar bei... A. 267 Euro · B. 259 Euro · C. 393 Euro", size=22, gap=6)
e.ex("B2", "Opción múltiple", "A", "393 Euro je Quartal",
     "Der Entlastungsbetrag: A. 393 Euro je Quartal · B. 131 Euro je Quartal · C. 3.539 Euro je Monat", size=22, gap=6)
e.head("B　LESEVERSTEHEN (B2)", 25, gap=6)
e.bridge("Lee el artículo de la página 6 y elige la respuesta correcta.", gap=6)
e.ex("B2", "Opción múltiple", "A", "18. Dezember",
     "Der Bundesrat billigte die Gesetze am... A. 18. Dezember · B. 15. Dezember · C. 1. Januar", size=22, gap=6)
e.ex("B2", "Opción múltiple", "B", "556 Milliarden",
     "Der Haushalt 2027 hat Ausgaben von... A. 316 Milliarden Euro · B. 556 Milliarden Euro · C. 192 Milliarden Euro", size=22, gap=6)
e.ex("B2", "Opción múltiple", "A", "2.050 Tonnen",
     "Feinstaub durch Feuerwerk im Jahr: A. 2.050 Tonnen · B. 905 Tonnen · C. 192 Tonnen", size=22, gap=6)
e.ex("B1", "Opción múltiple", "C", "nur beantragt",
     "Das Böller-Verbot ist... A. beschlossen · B. schon Gesetz · C. nur beantragt", size=22, gap=6)
e.head("C　GRAMMATIK", 25, gap=6)
e.bridge("Completa con la forma correcta (la forma básica está entre paréntesis).", gap=6)
e.ex("B2", "Texto con huecos", "wurden", "Passiv Plural",
     "Die Gesetze ___ (werden) am 18. Dezember gebilligt.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "ob", "indirekte Frage",
     "Niemand weiß, ___ das Böller-Verbot kommt oder nicht.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "steigt", "steigen → steigt",
     "Der Mindestlohn ___ (steigen) auf 14,60 Euro.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "beginnen", "Plural: die neuen Regeln",
     "Mit dem neuen Jahr ___ (beginnen) die neuen Regeln.", instr="Completa", size=22, gap=6)
e.head("D　WÖRTER DER DEBATTE", 25, gap=6)
e.bridge("Completa con las palabras del recuadro.", gap=6)
e.para("Bundesrat · Mindestlohn · Entlastungsbetrag · Feinstaub", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Texto con huecos", "Bundesrat", "Bundesrat",
     "Der ___ billigte die Gesetze am 18. Dezember.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "Mindestlohn", "Mindestlohn",
     "Der ___ steigt auf 14,60 Euro je Stunde.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "Entlastungsbetrag", "Entlastungsbetrag",
     "Der ___ wird bis zu 393 Euro je Quartal.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Feinstaub", "Feinstaub",
     "Feuerwerk macht viel ___ in der Luft.", instr="Completa", size=22, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-vertiefung.svg")
print("P6 saved, exercises so far:", len(REG))
