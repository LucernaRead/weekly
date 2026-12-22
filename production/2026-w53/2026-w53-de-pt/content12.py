# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · FRONT PAGE (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 10　ZEHNTE AUSGABE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WÖCHENTLICH AUF DEUTSCH　UM NÚMERO POR SEMANA", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WOCHE VOM 28. DEZEMBER 2026 BIS 3. JANUAR 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Die Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANÁRIO ALEMÃO　VOL.10　MULHERES NA RAMPA", 27, "serif", True, OLIVE, anchor="middle", spacing=5)
p.text(975, 372, "TEXTOS EM ALEMÃO　EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA OS LEITORES PORTUGUESES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "SILVESTER UND NEUJAHR!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Donnerstag, 31. Dezember, und Freitag, 1. Januar: Berlin feiert — kostenlos, aber nur mit Ticket", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "GUTEN RUTSCH!", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Mais na página 3", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "DIE SCHLAGZEILE", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Frauen springen über vier Schanzen", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Von der Lucerna-Redaktion　Leseniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Am Montag springen die Frauen in Oberstdorf. Am 28. Dezember um 15.15 Uhr beginnt dort die Vierschanzentournee der Frauen — zum ersten Mal springen sie an allen vier Orten mit: Oberstdorf, Garmisch-Partenkirchen, Innsbruck und Bischofshofen.")
f.para("Am Dienstag, dem 29. Dezember, springen die Männer in Oberstdorf. Am Donnerstag, dem 31. Dezember, sind die Frauen in Garmisch-Partenkirchen, und am Freitag, dem 1. Januar, ist dort das Neujahrsspringen der Männer. Die Finale sind am 5. und 6. Januar in Bischofshofen. (Seite 4)")
f.para("Am Donnerstag ist Silvester: In Berlin heißt die Party am Brandenburger Tor „Yeah 27!“. Einlass ist um 20 Uhr, um Mitternacht gibt es ein großes Feuerwerk — live im Fernsehen. Die Party ist kostenlos, aber man braucht ein Ticket. (Seite 3)")
f.para("Am Freitag, dem 1. Januar, ist Neujahr — ein Feiertag, die Geschäfte sind zu. Im Kino startet der Film „Das NEINhorn“, und neue Regeln beginnen: Der Mindestlohn steigt auf 14,60 Euro. (Seiten 2 und 6)")
f.para("Und die Ergebnisse aus der letzten Ausgabe? Der Bundesrat hat am 18. Dezember Haushalt und Pflegereform gebilligt. Sportler und Sportlerin des Jahres sind Alexander Zverev und Emma Aicher. Im Handball holte Deutschland Silber, und in der Bundesliga führt Leverkusen. (Seiten 4 und 6)")
f.para("Auch Darts geht weiter: Sechs von neun Deutschen kamen in die zweite Runde, das Finale ist am Sonntag, dem 3. Januar. Und am Dienstag kommen etwa 1.000 Sternsinger nach Münster. (Seiten 3 und 4)")
f.bridge("die Schanze: a grande rampa dos saltos de esqui · erstmals: pela primeira vez · das Ticket: o bilhete de entrada · der Feiertag: um dia em que quase toda a gente está de folga · das Silber: o segundo lugar, a medalha de prata.")
f.box("DIE WOCHE IN ZAHLEN", [
    ("4 Schanzen: Die Frauen springen erstmals überall mit", "serif", False, INK, 20.5, 1.35),
    ("20 Uhr: Einlass zur Berliner Silvesterparty", "serif", False, INK, 20.5, 1.35),
    ("14,60 Euro: der neue Mindestlohn ab 1. Januar", "serif", False, INK, 20.5, 1.35),
], tsize=21)
f.head("JETZT ÜBEN", 25)
f.ex("A2", "Texto com lacunas", "28. Dezember", "28. Dezember",
     "Die Frauen springen am Montag, dem ___ in Oberstdorf.", size=22, gap=6)
f.ex("A2", "Texto com lacunas", "vier", "vier Schanzen",
     "Die Frauen springen an ___ Orten mit.", size=22, gap=6)
f.ex("A2", "Texto com lacunas", "31. Dezember", "31. Dezember",
     "Silvester ist am Donnerstag, dem ___.", size=22, gap=6)
f.ex("A2", "Texto com lacunas", "1. Januar", "1. Januar",
     "Neujahr ist am Freitag, dem ___.", size=22, gap=6)
f.ex("B1", "Texto com lacunas", "20 Uhr", "20 Uhr",
     "Einlass zur Berliner Party ist um ___.", size=22, gap=6)
f.ex("B1", "Texto com lacunas", "14,60 Euro", "14,60 Euro",
     "Der neue Mindestlohn ist ___ je Stunde.", size=22, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "FRAGEN", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "DER WOCHE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Die Fragen der Woche", 19, "sans", False, GREY)
gt = [
    ("„Frauen auf vier Schanzen?“", 250),
    ("„Kostenlos — mit Ticket?“", 226),
    ("„Weniger Stress, bitte?“", 196),
    ("„Nein! — und dann?“", 158),
    ("„Böller: ja oder nein?“", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "Die fünf Fragen, über die Deutschland", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in dieser Woche spricht.", 18.5, "sans", False, GREY)

sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DIESER AUSGABE", 24, "sans", True, OLIVE)
som = [
    ("S.2", "Zwischen den Jahren", "A2"),
    ("S.3", "Kronen & Klassiker", "A2→B1"),
    ("S.4", "Schanze & Ergebnisse", "B1"),
    ("S.5", "Vorsätze & NEINhorn", "B1"),
    ("S.6", "Neue Regeln 2027", "B2"),
    ("S.7", "Sätze der Woche", "A2→B2"),
    ("S.8", "Übungen & Lösungen", "alle"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "DAS WORT DER WOCHE", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« der Brückentag »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "der Brückentag: um dia de trabalho entre um feriado e o fim de semana, que se tira de folga.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Mais na página 2.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "berlin-feuerwerk.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Feuerwerk über dem Brandenburger Tor in Berlin — zum Neujahr 2021, wie jedes Jahr um Mitternacht.",
        "Foto: Leonhard Lenz — CC0")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-berlin")
f2.head("BERLIN FEIERT", 22)
f2.para("„Yeah 27!“: DJs ab 21 Uhr, Feuerwerk um Mitternacht, Party bis 1 Uhr. Wie viele Menschen kommen: [TO-FILL 3 · fällig 31. Dezember].", 22.5)
f2.para("Privates Feuerwerk ist in der Party-Zone verboten.", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "KURZ & GUT", 24, "sans", True, OLIVE)
brefs = [
    ("STERNSINGER", "Dienstag, 29. Dezember: Eröffnung in Münster, etwa 1.000 Kinder. (Seite 3)"),
    ("DARTS-FINALE", "Sonntag, 3. Januar, 21 Uhr: Finale in London. (Seite 4)"),
    ("NEUE REGELN", "Ab 1. Januar: Mindestlohn 14,60 Euro, Ticket 66,80 Euro. (Seite 6)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLITZQUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lê a primeira página e escolhe a resposta certa. Respostas na página 8.", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Escolha múltipla", "C", "Oberstdorf",
      "Die Frauen beginnen in... A. Innsbruck · B. Berlin · C. Oberstdorf", size=22, gap=6)
qf.ex("A2", "Escolha múltipla", "B", "31. Dezember",
      "Silvester ist am... A. 1. Januar · B. 31. Dezember · C. 28. Dezember", size=22, gap=6)
qf.ex("A2", "Escolha múltipla", "B", "kostenlos mit Ticket",
      "Die Berliner Party ist... A. teuer · B. kostenlos, mit Ticket · C. nur für DJs", size=22, gap=6)
qf.ex("A2", "Escolha múltipla", "A", "Leverkusen",
      "In der Bundesliga führt... A. Leverkusen · B. Bayern · C. Dortmund", size=22, gap=6)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEBEN", "Die Lucerna", "LEVEL A2　Zwischen den Jahren, Umtausch & Feuerwerk")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1490, tag="P2-feature")
f.title("Zwischen den Jahren: vier Tage Urlaub, neun Tage frei", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2")
f.para("Die Tage zwischen Weihnachten und Neujahr heißen auf Deutsch: zwischen den Jahren. In diesem Jahr ist das besonders schön: Wer vom 28. bis zum 31. Dezember Urlaub nimmt — vier Tage —, hat vom 26. Dezember bis zum 3. Januar frei: neun Tage am Stück. Der 1. Januar ist ein Freitag und ein Feiertag.")
f.para("Achtung: Silvester, der 31. Dezember, ist kein Feiertag. Ob man frei hat, steht im Arbeitsvertrag. Auch Heiligabend war kein Feiertag. Die Geschäfte machen an Silvester oft früher zu — in manchen Bundesländern um 14 Uhr, anderswo später. Am 1. Januar ist fast alles zu, am 2. Januar öffnen die Geschäfte wieder, am 3. Januar ist Sonntag.")
f.para("Also: Einkaufen für Silvester muss man bis zum Nachmittag des 31. Dezember. Danach ist am 1. Januar fast alles zu — nur Bahnhöfe, Flughäfen und Tankstellen sind offen. Wer Raclette oder Berliner Pfannkuchen will, kauft besser schon am 30. Dezember.")
f.para("Und die Geschenke? Der 28. Dezember ist der erste normale Arbeitstag nach Weihnachten — und der große Umtausch-Tag. Im Geschäft gibt es kein Recht auf Umtausch: Viele Geschäfte machen es aus Kulanz, oft nur mit Gutschein. Kassenzettel nicht vergessen!")
f.para("Online ist es anders: Wer im Internet gekauft hat, hat 14 Tage Widerrufsrecht ab der Lieferung. Viele große Shops geben für Weihnachtsgeschenke mehr Zeit, manche bis zum 31. Januar. Ist ein Geschenk kaputt, gilt die Gewährleistung: zwei Jahre, erst Reparatur oder Ersatz.")
f.para("Feuerwerk der Kategorie F2 darf man nur drei Tage kaufen: vom 29. bis zum 31. Dezember, und nur ab 18 Jahren. Zünden darf man es nur an Silvester und Neujahr. In vielen Städten gibt es Verbotszonen, zum Beispiel rund um den Kölner Dom.")
f.para("Und die Schule? Die Ferien enden nicht überall gleich: Im Saarland schon am 31. Dezember, in Hamburg am 1. Januar, in Hessen erst am 12. Januar. Zwischen den Jahren ist eben alles ein bisschen langsamer — und das ist gut so.")
f.para("Am Neujahrstag selbst ist es still: Viele Menschen schlafen lange, gehen spazieren oder besuchen Freunde. In Berlin und anderen Städten gibt es am 1. Januar einen Neujahrslauf — in Berlin etwa vier Kilometer ab dem Brandenburger Tor. Wer an Silvester getanzt hat, läuft langsam, aber stolz.")
f.para("Und was isst man? An Silvester gibt es oft Raclette oder Fondue mit Freunden, dazu Berliner Pfannkuchen mit Marmelade. Um Mitternacht stoßen viele mit Sekt an — oder mit Saft. Am 2. Januar, einem Samstag, öffnen die Geschäfte wieder, und das normale Leben beginnt langsam von vorn.")
f.para("Wer arbeiten muss, hat es ruhiger als sonst: Viele Büros sind fast leer, E-Mails kommen kaum. Die Stadt ist leise — Zeit für ein langes Frühstück.")
f.gloss("zwischen den Jahren: os dias entre o Natal e o Ano Novo · der Urlaub: dias de férias do trabalho · der Umtausch: devolver uma prenda e levar outra · der Kassenzettel: o talão da loja · der Gutschein: um vale com valor em dinheiro para uma loja · die Kulanz: uma loja ajuda por vontade própria.")
f.end_report()

ix = COLX[3]
zapf = ["28. bis 31. Dezember Urlaub: neun Tage frei am Stück.",
        "31. Dezember: kein Feiertag, Geschäfte machen früher zu.",
        "1. Januar: Feiertag — fast alles ist zu."]
sy3 = 200
sh = 45 + 33 * len(zapf) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zapf)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ZWISCHEN DEN JAHREN", 24, "sans", True, OLIVE)
yy3 += 52
for t in zapf:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box1 ends", sy3 + sh)
sav = ["Im Geschäft: Umtausch nur aus Kulanz, oft mit Gutschein.",
       "Online: 14 Tage Widerrufsrecht ab Lieferung.",
       "Kaputt? Zwei Jahre Gewährleistung."]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(sav) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in sav)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WUSSTEN SIE DAS?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box2 ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "E tu? Tens folga entre o Natal e o Ano Novo? Vais trocar alguma prenda? Escreve duas frases em alemão!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P2 col3 box3 ends", ey3 + eh)
zew = ["29. bis 31. Dezember — F2-Feuerwerk kaufen (ab 18).",
       "31. Dezember — Silvester, kein Feiertag.",
       "1. Januar — Neujahr, Feiertag.",
       "2. Januar — Geschäfte öffnen wieder."]
sy3 = ey3 + eh + 26
sh = 45 + 33 * len(zew) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zew)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DIE TAGE", 24, "sans", True, OLIVE)
yy3 += 52
for t in zew:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box4 ends", sy3 + sh)

dy = sy3 + sh + 26
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "RECHNEN WIR MAL", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Os dados da semana", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for line in [
    ("Wochenende + 4 Urlaubstage + Feiertag + Wochenende", "= 9 freie Tage am Stück"),
    ("Deutschlandticket: 66,80 − 63 Euro", "= 3,80 Euro mehr im Monat"),
    ("Mindestlohn: 14,60 − 13,90 Euro", "= 70 Cent mehr je Stunde"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + text_w(line[0], "serif", True, 24) + 14, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36
p.para(1090, ly - 108 + 22, "Achtung: Silvester ist kein Feiertag — die Geschäfte machen trotzdem früher zu. Wer am 31. Dezember noch einkaufen muss, geht am Vormittag.", 20.5, "serif", False, INK, RIGHT - 1090, 1.42)

ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　WELCHES DATUM?", 25)
e.bridge("Completa as datas a partir do artigo.")
e.ex("A2", "Texto com lacunas", "31. Dezember", "31. Dezember",
     "Silvester ist am Donnerstag, dem ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "1. Januar", "1. Januar",
     "Neujahr ist am Freitag, dem ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "28. Dezember", "28. Dezember",
     "Der große Umtausch-Tag ist der ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "2. Januar", "2. Januar",
     "Die Geschäfte öffnen wieder am ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "29. Dezember", "29. Dezember",
     "F2-Feuerwerk kaufen darf man ab dem ___.", instr="Completa", size=22, gap=6)
e.head("B　RECHNEN", 25)
e.bridge("Calcula com os números do artigo.")
e.ex("A2", "Texto com lacunas", "9", "9 Tage",
     "4 Urlaubstage geben ___ freie Tage am Stück.", instr="Calcula", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "3,80", "66,80 − 63 = 3,80",
     "Das Ticket kostet ___ Euro mehr im Monat.", instr="Calcula", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "70", "70 Cent",
     "Der Mindestlohn steigt um ___ Cent je Stunde.", instr="Calcula", size=22, gap=6)
e.ex("B1", "Texto com lacunas", "14", "14 Tage",
     "Online hat man ___ Tage Widerrufsrecht.", instr="Calcula", size=22, gap=6)
e.ex("B1", "Texto com lacunas", "18", "ab 18 Jahren",
     "F2-Feuerwerk kaufen darf man ab ___ Jahren.", instr="Calcula", size=22, gap=6)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Escolhe a resposta certa.")
e.ex("A2", "Escolha múltipla", "B", "kein Feiertag",
     "Silvester ist... A. ein Feiertag · B. kein Feiertag · C. ein Sonntag", size=22, gap=6)
e.ex("A2", "Escolha múltipla", "A", "Kulanz",
     "Umtausch im Geschäft geht nur aus... A. Kulanz · B. Gesetz · C. Zufall", size=22, gap=6)
e.ex("A2", "Escolha múltipla", "B", "zwei Jahre",
     "Die Gewährleistung gilt... A. 14 Tage · B. zwei Jahre · C. neun Tage", size=22, gap=6)
e.ex("A2", "Escolha múltipla", "C", "Hessen",
     "Wo enden die Ferien am spätesten? A. im Saarland · B. in Hamburg · C. in Hessen", size=22, gap=6)
e.head("D　DIE WÖRTER", 25)
e.match_set("A2", "Ligar as palavras",
            ["der Brückentag", "der Umtausch", "der Gutschein", "die Kulanz"],
            ["ein Geschäft hilft freiwillig",
             "ein Geschenk zurückgeben",
             "ein Arbeitstag zwischen Feiertag und Wochenende",
             "ein Papier mit Geldwert für ein Geschäft"],
            ["c", "b", "d", "a"],
            ["zwischen: c", "zurückgeben: b", "Papier: d", "freiwillig: a"],
            instr="Ligar as palavras")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leben.svg")
print("P2 saved, exercises so far:", len(REG))
