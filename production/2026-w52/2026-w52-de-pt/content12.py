# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · FRONT PAGE (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 9　NEUNTE AUSGABE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WÖCHENTLICH AUF DEUTSCH　UM NÚMERO POR SEMANA", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WOCHE VOM 21. BIS 27. DEZEMBER 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Die Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANÁRIO ALEMÃO　VOL.9　A ALEMANHA CANTA", 27, "serif", True, OLIVE, anchor="middle", spacing=5)
p.text(975, 372, "TEXTOS EM ALEMÃO　EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA OS LEITORES PORTUGUESES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "DEUTSCHLAND SINGT!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Mittwoch, 23. Dezember: sechs Stadien sangen live — 28.500 Menschen allein bei Union Berlin", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "EIN LAND, EIN LIED", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Mais na página 7", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "DIE SCHLAGZEILE", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Deutschland singt im Stadion", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Von der Lucerna-Redaktion　Leseniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Am Mittwoch, dem 23. Dezember, sang Deutschland im Stadion. In der Merkur Spiel-Arena in Düsseldorf sang ein riesiger Chor. Die ARD zeigte das große Weihnachtssingen ab 20.15 Uhr im Ersten — mit Sarah Connor und Jonas Kaufmann.")
f.para("Fünf andere Stadien waren live dabei: Berlin, Köln, Magdeburg, Nürnberg und Rostock. In Deutschland gibt es mehr als 30 Stadien mit Weihnachtssingen — über eine Million Menschen haben mitgesungen. (Seite 7)")
f.para("Das Original kommt aus Berlin: Bei Union Berlin singen die Fans seit 2003. Damals waren es nur 89 Menschen. 2025 waren es 28.500 — 2026 wieder 28.500, nur für Mitglieder. (Seite 4)")
f.para("Zu Hause wird es festlich: Am Montag, dem 21. Dezember, um 21.50 Uhr ist die Wintersonnenwende — die längste Nacht des Jahres. Am Donnerstag, dem 24. Dezember, ist Heiligabend: Die Geschäfte schließen um 14 Uhr. (Seite 2)")
f.para("Und die Ergebnisse? In Sachsen-Anhalt wurde Ulrich Siegmund am 8. Dezember gewählt — mit 44 von 83 Stimmen. Bundesliga, Handball und Darts: die Ergebnisse stehen auf Seite 4.")
f.para("In Köln heißt es „Loss mer Weihnachtsleeder singe“ — am 22. und 23. Dezember; der zweite Abend ist ausverkauft. Insgesamt gibt es 40 Singabende in 38 Stadien (Stand: 29. November).")
f.bridge("das Weihnachtssingen: muitas pessoas cantam juntas canções de Natal · die Arena: um estádio grande · das Mitglied: uma pessoa de um clube · die Wintersonnenwende: a noite mais longa do ano.")
f.box("DIE WOCHE IN ZAHLEN", [
    ("Deutschland sang: 28.500 Menschen bei Union Berlin", "serif", False, INK, 20.5, 1.35),
    ("89 Menschen: So begann das Singen bei Union Berlin 2003", "serif", False, INK, 20.5, 1.35),
    ("14 Uhr: Dann schließen die Geschäfte an Heiligabend", "serif", False, INK, 20.5, 1.35),
], tsize=21)
f.head("JETZT ÜBEN", 25)
f.ex("A2", "Texto com lacunas", "23. Dezember", "23. Dezember",
     "Deutschland singt am Mittwoch, dem ___.", size=22, gap=6)
f.ex("A2", "Texto com lacunas", "Düsseldorf", "Düsseldorf",
     "Die ARD-Show kam aus ___.", size=22, gap=6)
f.ex("A2", "Texto com lacunas", "89", "89 Menschen",
     "Bei Union Berlin begann es 2003 mit ___ Menschen.", size=22, gap=6)
f.ex("A2", "Texto com lacunas", "21. Dezember", "21. Dezember",
     "Die Wintersonnenwende ist am Montag, dem ___.", size=22, gap=6)
f.ex("B1", "Texto com lacunas", "14 Uhr", "14 Uhr",
     "An Heiligabend schließen die Geschäfte um ___.", size=22, gap=6)
f.ex("B1", "Texto com lacunas", "44", "44 von 83",
     "Ulrich Siegmund bekam ___ von 83 Stimmen.", size=22, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "FRAGEN", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "DER WOCHE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Die Fragen der Woche", 19, "sans", False, GREY)
gt = [
    ("„Singen im Stadion?“", 250),
    ("„14 Uhr — alles zu?“", 226),
    ("„Glühwein — fünf Euro?“", 196),
    ("„Ragebait — was ist das?“", 158),
    ("„Weiß oder warm?“", 122),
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
    ("S.2", "Heiligabend & Reise", "A2"),
    ("S.3", "Märkte, Film & Sterne", "A2→B1"),
    ("S.4", "Winterpause & Schanze", "B1"),
    ("S.5", "Ragebait & Charts", "B1"),
    ("S.6", "Anpassungskrise", "B2"),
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
p.text(gx, my + 76, "« das Weihnachtssingen »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "das Weihnachtssingen: milhares de pessoas cantam juntas no estádio — com velas e canções.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Mais nas páginas 1 e 7.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "adventskranz4.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Ein Adventskranz mit drei violetten und einer rosa Kerze — alle vier brennen schon.",
        "Foto: PHILIP János, 2015 — CC0")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-advent")
f2.head("EIN ABEND, SECHS STADIEN", 22)
f2.para("Düsseldorf sang, Berlin sang, Köln sang: Am 23. Dezember waren sechs Stadien live verbunden — ein Land, ein Lied, ein Abend. In Berlin sangen 28.500 Menschen bei Union.", 22.5)
f2.para("Am nächsten Tag ist Heiligabend: Um 14 Uhr schließen die Geschäfte.", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "KURZ & GUT", 24, "sans", True, OLIVE)
brefs = [
    ("WINTERSONNENWENDE", "Montag, 21. Dezember, 21.50 Uhr: die längste Nacht des Jahres. (Seite 2)"),
    ("VIERSCHANZE", "Sonntag, 27. Dezember: Eröffnung in Oberstdorf — Frauen erstmals überall. (Seite 4)"),
    ("WORT DES JAHRES", "„Anpassungskrise“ ist das Wort des Jahres 2026. (Seite 6)"),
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
qf.ex("A2", "Escolha múltipla", "C", "23. Dezember",
      "Deutschland singt am... A. 21. Dezember · B. 24. Dezember · C. 23. Dezember", size=22, gap=6)
qf.ex("A2", "Escolha múltipla", "B", "20.15 Uhr",
      "Die ARD zeigt das Singen ab... A. 19 Uhr · B. 20.15 Uhr · C. 21.50 Uhr", size=22, gap=6)
qf.ex("A2", "Escolha múltipla", "B", "Union Berlin",
      "Das Original kommt von... A. Bayern München · B. Union Berlin · C. Borussia Dortmund", size=22, gap=6)
qf.ex("A2", "Escolha múltipla", "A", "14 Uhr",
      "Die Geschäfte schließen an Heiligabend um... A. 14 Uhr · B. 18 Uhr · C. 20 Uhr", size=22, gap=6)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEBEN", "Die Lucerna", "LEVEL A2　Heiligabend, Reise & Ferien")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Heiligabend am Donnerstag — um 14 Uhr ist Schluss", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2")
f.para("Heiligabend ist am Donnerstag, dem 24. Dezember — aber er ist kein Feiertag. Trotzdem schließen die Geschäfte um 14 Uhr. Am Freitag, dem 25. Dezember, und am Samstag, dem 26. Dezember, sind Feiertage: Dann ist fast alles zu — von Donnerstagmittag bis Montagmorgen, fast dreieinhalb Tage.")
f.para("Wer clever plant, nimmt fünf Tage Urlaub: den 24. und den 28. bis 31. Dezember. Dann hat man vom 24. Dezember bis zum 3. Januar frei — elf Tage am Stück. Einen Brückentag — einen Arbeitstag zwischen Feiertag und Wochenende, den man frei nimmt — braucht man dafür nicht: Der Freitag, der 25. Dezember, ist selbst ein Feiertag.")
f.para("Und die Reise? Der ADAC sagt: Mittwoch, der 23. Dezember, ist der vollste Tag auf den Autobahnen. Auch die Züge sind am 22., 23. und 27. Dezember am vollsten — besonders Berlin–Köln, Berlin–München und Frankfurt–Köln. Am 24. und 25. Dezember sind die Straßen dagegen fast leer.")
f.para("Die Schulferien beginnen nicht überall gleich: In fünf Ländern schon am Montag, dem 21. Dezember — Hamburg, Mecklenburg-Vorpommern, Saarland, Sachsen-Anhalt und Schleswig-Holstein. In zehn Ländern am 23. Dezember, in Bayern erst am 24. Dezember.")
f.para("Und der Baum? Die Nordmanntanne kostet 25 bis 33 Euro je Meter, ein Baum von zwei Metern also 50 bis 66 Euro. Rund 16 Millionen echte Bäume werden jedes Jahr verkauft. Wer erst jetzt kauft, hat einen frischen Baum — zahlt aber den vollen Preis.")
f.para("Und das Wetter? Weiße Weihnachten oder warm? Die Modelle waren sich nicht einig: Erst hieß es Schnee, dann 8 bis 12 Grad und Regen im Süden. Das Wort dafür: Weihnachtstauwetter. Das Wetter an Heiligabend war mild und nass: meist bedeckt mit Regen und 7 bis 12 Grad, im östlichen Bergland um 4 Grad. Nur im Norden und Nordosten blieb es zeitweise trocken. Schnee fiel nur oben in den Bergen und in den Alpen — keine weiße Weihnachten im Flachland.")
f.para("Und die längste Nacht? Am Montag, dem 21. Dezember, um 21.50 Uhr ist Wintersonnenwende. In Berlin ist es dann nur etwa 7 Stunden und 39 Minuten hell, in München etwa 8 Stunden und 21 Minuten. Danach werden die Tage wieder länger — zuerst nur um wenige Sekunden, aber jeden Tag ein bisschen mehr.")
f.gloss("der Feiertag: um dia em que quase todos têm folga · der Brückentag: um dia de trabalho entre um feriado e o fim de semana · die Autobahn: uma estrada grande para carros · je Meter: por metro de comprimento · das Tauwetter: tempo quente, a neve derrete.")
f.end_report()

ix = COLX[3]
zapf = ["Heiligabend, 24. Dezember: Geschäfte schließen um 14 Uhr.",
        "25. und 26. Dezember: Feiertage — fast alles ist zu.",
        "Fünf Urlaubstage geben elf freie Tage am Stück."]
sy3 = 200
sh = 45 + 33 * len(zapf) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zapf)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "HEILIGABEND", 24, "sans", True, OLIVE)
yy3 += 52
for t in zapf:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box1 ends", sy3 + sh)
sav = ["23. Dezember: der vollste Tag auf Straße und Schiene.",
       "24. und 25. Dezember: die leersten Autobahnen des Jahres.",
       "27. Dezember: viele fahren zurück — oder in den Schnee."]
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
etvous = "E tu? Vais para casa no Natal? De comboio ou de carro? Escreve duas frases em alemão!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P2 col3 box3 ends", ey3 + eh)
zew = ["21. Dezember — Ferien in fünf Ländern.",
       "23. Dezember — Ferien in zehn Ländern.",
       "24. Dezember — Ferien in Bayern.",
       "21. Dezember, 21.50 Uhr — längste Nacht."]
sy3 = ey3 + eh + 26
sh = 45 + 33 * len(zew) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zew)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "FERIEN & NACHT", 24, "sans", True, OLIVE)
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
    ("2 Meter Nordmanntanne: 2 × 25 Euro", "= 50 Euro (günstig) bis 66 Euro (teuer)"),
    ("Glühwein 5 Euro + Pfand 5 Euro", "= 10 Euro an der Kasse"),
    ("5 Urlaubstage + Feiertage", "= 11 freie Tage am Stück"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + text_w(line[0], "serif", True, 24) + 14, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36
p.para(1090, ly - 108 + 22, "Achtung: Heiligabend ist kein Feiertag — die Geschäfte schließen trotzdem um 14 Uhr. Wer am 23. Dezember reist, braucht Geduld: Straße und Zug sind dann am vollsten.", 20.5, "serif", False, INK, RIGHT - 1090, 1.42)

ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　WELCHES DATUM?", 25)
e.bridge("Completa as datas a partir do artigo.")
e.ex("A2", "Texto com lacunas", "24. Dezember", "24. Dezember",
     "Heiligabend ist am Donnerstag, dem ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "23. Dezember", "23. Dezember",
     "Der vollste Reisetag ist Mittwoch, der ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "21. Dezember", "21. Dezember",
     "Die Ferien beginnen in fünf Ländern am ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "25. Dezember", "25. Dezember",
     "Der erste Feiertag ist Freitag, der ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "14 Uhr", "14 Uhr",
     "Die Geschäfte schließen an Heiligabend um ___.", instr="Completa", size=22, gap=6)
e.head("B　RECHNEN", 25)
e.bridge("Calcula com os números do artigo.")
e.ex("A2", "Texto com lacunas", "50", "2 × 25 = 50",
     "2 Meter Nordmanntanne (günstig): 2 × 25 = ___ Euro.", instr="Calcula", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "66", "2 × 33 = 66",
     "2 Meter Nordmanntanne (teuer): 2 × 33 = ___ Euro.", instr="Calcula", size=22, gap=6)
e.ex("A2", "Texto com lacunas", "10", "5 + 5 = 10",
     "Glühwein 5 Euro + Pfand 5 Euro = ___ Euro.", instr="Calcula", size=22, gap=6)
e.ex("B1", "Texto com lacunas", "11", "11 Tage",
     "5 Urlaubstage geben ___ freie Tage am Stück.", instr="Calcula", size=22, gap=6)
e.ex("B1", "Texto com lacunas", "16", "16 Millionen",
     "Rund ___ Millionen echte Bäume werden verkauft.", instr="Calcula", size=22, gap=6)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Escolhe a resposta certa.")
e.ex("A2", "Escolha múltipla", "B", "kein Feiertag",
     "Heiligabend ist... A. ein Feiertag · B. kein Feiertag · C. ein Sonntag", size=22, gap=6)
e.ex("A2", "Escolha múltipla", "A", "Bayern",
     "Wo beginnen die Ferien am spätesten? A. in Bayern · B. in Hamburg · C. im Saarland", size=22, gap=6)
e.ex("A2", "Escolha múltipla", "B", "23. Dezember",
     "Die Züge sind am vollsten am... A. 24. Dezember · B. 23. Dezember · C. 26. Dezember", size=22, gap=6)
e.ex("A2", "Escolha múltipla", "C", "Weihnachtstauwetter",
     "Warm und Regen an Weihnachten heißt... A. Wintersonnenwende · B. Brückentag · C. Weihnachtstauwetter", size=22, gap=6)
e.head("D　DIE WÖRTER", 25)
e.match_set("A2", "Ligar as palavras",
            ["der Feiertag", "der Brückentag", "die Autobahn", "das Tauwetter"],
            ["warmes Wetter, der Schnee schmilzt",
             "ein Tag, an dem fast alle frei haben",
             "eine große Straße für Autos",
             "ein Arbeitstag zwischen Feiertag und Wochenende"],
            ["b", "d", "c", "a"],
            ["frei: b", "zwischen: d", "Straße: c", "warm: a"],
            instr="Ligar as palavras")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leben.svg")
print("P2 saved, exercises so far:", len(REG))
