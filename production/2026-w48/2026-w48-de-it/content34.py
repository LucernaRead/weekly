# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("KULTUR　Cultura", "Die Lucerna", "A2 → B1　Weihnachtsmärkte in vollem Gang　I mercatini natalizi in pieno svolgimento")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Weihnachtsmärkte in vollem Gang: Dresden und Nürnberg öffnen", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2 → B1")
f.para("In dieser Woche öffnen die zwei berühmtesten Weihnachtsmärkte Deutschlands: Am Mittwoch, dem 25. November, öffnet der Striezelmarkt in Dresden. Am Freitag, dem 27. November, öffnet der Christkindlesmarkt in Nürnberg. In Köln sind die Märkte schon seit dem 16. November geöffnet.")
f.para("Der Striezelmarkt in Dresden ist der älteste Weihnachtsmarkt Deutschlands. Er wurde schon 1434 zum ersten Mal gehalten. In diesem Jahr ist es die 592. Ausgabe. Auf dem Altmarkt stehen Holzbuden mit Kunsthandwerk aus dem Erzgebirge — und natürlich Dresdner Stollen, der berühmte Weihnachtskuchen.")
f.para("Der Christkindlesmarkt in Nürnberg öffnet am Freitag um 17.30 Uhr: Das Christkind spricht vom Balkon der Frauenkirche den Prolog — ein Gedicht, das den Markt eröffnet. Der Markt steht auf dem Hauptmarkt, täglich von 10 bis 21 Uhr, bis zum 24. Dezember. Berühmt sind die Lebkuchen und die rot-weißen Stoffdächer der Buden.")
f.para("Auch in Köln ist alles voll: Der Markt am Dom und der Markt der Engel sind seit dem 16. November geöffnet. Vor dem Dom steht ein großer, geschmückter Weihnachtsbaum. Am Wochenende ist es voller — wer es ruhiger mag, kommt unter der Woche.")
f.para("Ein Blick zurück: Vor fast 100 Jahren sah ein Weihnachtsmarkt noch ganz anders aus. Ein Gemälde von Wilhelm Ritter aus dem Jahr 1930 zeigt einen Weihnachtsmarkt in Nürnberg — auf der vorderen Insel Schütt: Holzbuden, Menschen, Lichter — und doch schon dieselbe Stimmung wie heute. Mehr dazu beim Bild auf dieser Seite.")
f.para("Und was kostet ein Besuch? Der Eintritt ist frei — man zahlt nur, was man isst und trinkt. Ein Becher Glühwein kostet ein paar Euro, dazu ein Pfand für den Becher. Viele Besucher nehmen ihren Becher als Andenken mit nach Hause.")
f.para("Ein Tipp der Redaktion: Gehen Sie am besten an einem Wochentag — da ist es ruhiger als am Wochenende. Und nehmen Sie warme Kleidung mit: Abends wird es auf dem Markt schnell kalt.")
f.para("Und der Advent? Am Sonntag, dem 29. November, ist der erste Advent. Die Märkte sind dann schon überall geöffnet. Die Lichter leuchten, die erste Kerze brennt. Wer den ersten Advent feiern will, muss nicht mehr warten.")
f.gloss("der Striezelmarkt = mercatino natalizio di Dresda · der Christkindlesmarkt = mercatino natalizio di Norimberga · der Prolog = prologo · der Stollen = Stollen · der Glühwein = vin brulé.")
f.end_report()

# col 2: historical market painting (below the article flow; dynamic y so it never overlaps the flow)
ix2 = COLX[2]
iy3 = f.y + 20
image(p, "weihnachtsmarkt1930.jpg", ix2, iy3, CW, 323)
cy3 = caption(p, ix2, iy3 + 323, CW,
        "Weihnachtsmarkt in Nürnberg im Jahr 1930 — Gemälde von Wilhelm Ritter. Holzbuden, Menschen, Lichter: Die Stimmung ist heute noch dieselbe.",
        "Gemälde: Wilhelm Ritter (1860–1948) — public domain")
print("P3 image at", iy3, "ends", cy3)

# col 3: facts + vocab + Und Sie + Tipp (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
facts = ["Der Striezelmarkt öffnet am 25. November — die 592. Ausgabe.",
         "Der Christkindlesmarkt öffnet am 27. November um 17.30 Uhr.",
         "In Köln sind die Märkte schon seit dem 16. November geöffnet."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WEIHNACHTEN IN DEUTSCHLAND", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 facts ends", sy3 + sh)
words = ["der Striezelmarkt — mercatino natalizio di Dresda", "der Christkindlesmarkt — mercatino natalizio di Norimberga", "der Stollen — Stollen",
         "der Prolog — prologo", "der Glühwein — vin brulé", "der Lebkuchen — pan di zenzero"]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(words) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in words)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WEIHNACHTSWÖRTER　Parole", 22, "sans", True, OLIVE)
yy3 += 52
for t in words:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 vocab ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "Und Sie? Welcher Weihnachtsmarkt gefällt Ihnen? Dresden, Nürnberg oder Köln? Schreiben Sie zwei Sätze auf Deutsch!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 29 * (len(wrap("Quale mercatino natalizio ti piace di più: Dresda, Norimberga o Colonia? Scrivi due frasi in tedesco!", "sans", False, 20, CW - 44)) - 1)
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Quale mercatino natalizio ti piace di più: Dresda, Norimberga o Colonia? Scrivi due frasi in tedesco!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 undsie ends", ey3 + eh)
tipp = "Tipp: Kommen Sie an einem Wochentag — da ist der Markt ruhiger als am Wochenende."
sy3 = ey3 + eh + 26
sh = 45 + 33 + 30.53 * len(wrap(tipp, "serif", False, 21.5, CW - 44))
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER TIPP　Consiglio", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, tipp, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　Esercizi di p. 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a p. 8　I livelli si mescolano: cerca per numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　RICHTIG ODER FALSCH?", 25)
e.bridge("Leggi l'articolo di p. 3. Vero o falso?")
e.ex("A2", "vero o falso", "Richtig", "Mercatino di Dresda: 25 novembre",
     "Der Striezelmarkt öffnet am 25. November. Richtig oder falsch?", instr="Vero o falso?", size=22, gap=8)
e.ex("A2", "vero o falso", "Falsch", "Mercatino di Norimberga: 27 novembre",
     "Der Christkindlesmarkt öffnet am 25. November. Richtig oder falsch?", instr="Vero o falso?", size=22, gap=8)
e.ex("A2", "vero o falso", "Richtig", "Il mercatino di Dresda è il più antico della Germania",
     "Der Striezelmarkt ist der älteste Weihnachtsmarkt Deutschlands. Richtig oder falsch?", instr="Vero o falso?", size=22, gap=8)
e.ex("B1", "vero o falso", "Falsch", "Prologo alle 17.30",
     "Das Christkind spricht den Prolog um 19 Uhr. Richtig oder falsch?", instr="Vero o falso?", size=22, gap=8)
e.ex("A2", "vero o falso", "Richtig", "Ingresso gratuito ai mercatini natalizi",
     "Der Eintritt auf den Weihnachtsmarkt ist frei. Richtig oder falsch?", instr="Vero o falso?", size=22, gap=8)
e.head("B　WÖRTER AUS DEM TEXT", 25)
e.bridge("Completa con le parole del riquadro.")
e.para("Striezelmarkt · Christkindlesmarkt · Stollen · Prolog · Lebkuchen", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "completamento", "Striezelmarkt", "mercatino natalizio di Dresda",
     "Der ___ in Dresden ist der älteste Weihnachtsmarkt Deutschlands.", instr="Completa", size=22, gap=8)
e.ex("A2", "completamento", "Prolog", "prologo",
     "Das Christkind spricht den ___ vom Balkon der Frauenkirche.", instr="Completa", size=22, gap=8)
e.ex("A2", "completamento", "Stollen", "Stollen",
     "Der Dresdner ___ ist ein berühmter Weihnachtskuchen.", instr="Completa", size=22, gap=8)
e.ex("A2", "completamento", "Lebkuchen", "pan di zenzero",
     "In Nürnberg sind die ___ berühmt.", instr="Completa", size=22, gap=8)
e.ex("A2", "completamento", "Christkindlesmarkt", "mercatino natalizio di Norimberga",
     "Der ___ in Nürnberg öffnet am 27. November um 17.30 Uhr.", instr="Completa", size=22, gap=8)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Scegli la risposta giusta.")
e.ex("A2", "scelta multipla", "A", "Il mercatino di Dresda esiste dal 1434",
     "Seit wann gibt es den Striezelmarkt? A. seit 1434 · B. seit 1930 · C. seit 1903", size=22, gap=8)
e.ex("A2", "scelta multipla", "B", "Il mercatino di Norimberga è sulla piazza del Mercato",
     "Wo steht der Christkindlesmarkt? A. auf dem Altmarkt · B. auf dem Hauptmarkt · C. auf dem Neumarkt", size=22, gap=8)
e.ex("A2", "scelta multipla", "A", "Aperto tutti i giorni dalle 10.00 alle 21.00",
     "Wie lange ist der Christkindlesmarkt täglich geöffnet? A. von 10 bis 21 Uhr · B. von 9 bis 18 Uhr · C. von 12 bis 20 Uhr", size=22, gap=8)
e.ex("B1", "scelta multipla", "C", "Ingresso gratuito ai mercatini natalizi",
     "Was kostet der Eintritt auf den Weihnachtsmarkt? A. 5 Euro · B. 10 Euro · C. Der Eintritt ist frei.", size=22, gap=8)
e.head("D　SÄTZE BAUEN", 25)
e.bridge("Metti le parole in ordine.")
e.ex("A2", "costruzione di frasi", "Am 25. November öffnet der Striezelmarkt in Dresden.", "tempo, verbo al 2º posto",
     "am 25. November / öffnet / der Striezelmarkt / in Dresden → ___", instr="Costruisci frasi", size=22, gap=8)
e.ex("B1", "costruzione di frasi", "Um 17.30 Uhr spricht das Christkind den Prolog.", "tempo, verbo al 2º posto",
     "um 17.30 Uhr / spricht / das Christkind / den Prolog → ___", instr="Costruisci frasi", size=22, gap=8)
e.ex("A2", "costruzione di frasi", "Auf dem Hauptmarkt steht der Christkindlesmarkt in Nürnberg.", "luogo, verbo al 2º posto",
     "auf dem Hauptmarkt / steht / der Christkindlesmarkt / in Nürnberg → ___", instr="Costruisci frasi", size=22, gap=8)
e.ex("B1", "costruzione di frasi", "Ein Becher Glühwein kostet ein paar Euro.", "struttura soggetto-verbo-oggetto",
     "ein Becher Glühwein / kostet / ein paar Euro → ___", instr="Costruisci frasi", size=22, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　Sport", "Die Lucerna", "LEVEL B1　Ergebnisse & Europapokal　Risultati e coppe europee")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("3:1 in Serbien — heute Abend das Endspiel in Berlin", 32)
f.byline("Von der Lucerna-Sportredaktion　Leseniveau: B1")
f.para("Die Nationalmannschaft hat gewonnen: Am Freitag, dem 13. November, siegte Deutschland in Belgrad gegen Serbien mit 3:1. Schon nach drei Minuten führte Deutschland — durch ein Eigentor von Srdjan Babic. Florian Wirtz (14. Minute) machte das 2:0, Debütant Brajan Gruda (50.) das 3:0. Babic traf in der 56. Minute auch für Serbien.")
f.para("Es war ein Spiel vor fast leeren Rängen: Wegen einer UEFA-Strafe durften nur Kinder und rund 70 deutsche Fans ins Stadion. Serbien spielte am Ende mit neun Mann: Zwei Spieler sahen die Rote Karte. Serbien ist Letzter der Gruppe — mit null Punkten aus fünf Spielen.")
f.para("Heute Abend, am Montag, dem 16. November, spielt Deutschland in Berlin gegen die Niederlande (20.45 Uhr, ARD). Es ist das letzte Gruppenspiel der Nations League — und es geht um das Viertelfinale. Die Niederlande führen mit 11 Punkten, Deutschland und Griechenland haben je 8. Ein Sieg reicht Deutschland sicher zum Viertelfinale.")
f.para("Am Freitag, dem 20. November, kehrt die Bundesliga zurück: Bayern spielt in München gegen Köln (20.30 Uhr). Am Samstag folgen fünf Spiele um 15.30 Uhr, am Abend Schalke gegen Stuttgart. Der 10. Spieltag endet am Sonntag mit Bremen gegen Hamburg.")
f.para("Der 11. Spieltag beginnt am Freitag, dem 27. November, mit Bremen gegen Gladbach. Am Samstag spielt Bayern in Hamburg, am Sonntag heißt das Topspiel Dortmund gegen Leverkusen. Mehr dazu in der Tabelle unten.")
f.para("Auch in Europa wird gespielt: Am Dienstag spielen Arsenal gegen Dortmund und Leipzig gegen Lens; am Mittwoch Inter gegen Stuttgart und Lille gegen Bayern — alle um 21 Uhr. Am Donnerstag spielen Leverkusen, Hoffenheim und Freiburg.")
f.gloss("das Eigentor = autogol · der Debütant = esordiente · die Rote Karte = cartellino rosso · das Viertelfinale = quarti di finale · der Spieltag = giornata.")
f.end_report()

# col 3: kopfball image + Und Sie
bx = COLX[3]
image(p, "kopfball.jpg", bx, 200, CW, 470)
cy3 = caption(p, bx, 670, CW, "Kopfball im Spiel: So sieht ein Duell in der Luft aus — um jeden Ball wird gekämpft. Heute Abend spielt die Nationalelf in Berlin gegen die Niederlande. (Seite 4)",
              "Foto: DVIDS (Armed Forces Soccer Championship, Destin, Florida, 2010) — public domain")
ey3 = cy3 + 26
etvous = "Und Sie? Bundesliga oder Nationalelf? Wer gewinnt in Berlin? Schreiben Sie zwei Sätze auf Deutsch!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 29 * (len(wrap("Bundesliga o nazionale? Chi vince a Berlino? Scrivi due frasi in tedesco!", "sans", False, 20, CW - 44)) - 1)
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "UND SIE?　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Bundesliga o nazionale? Chi vince a Berlino? Scrivi due frasi in tedesco!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- results + fixture table (full width) ----
ty = 1140
p.text(MX, ty, "DIE ERGEBNISSE & DER SPIELPLAN　Risultati e calendario", 26, "sans", True, OLIVE)
rows = [
    ("Fr 13.11.", "20.45", "Nations League: Serbien – Deutschland 1:3 (Babic ET 3., Wirtz 14., Gruda 50.)"),
    ("Mo 16.11.", "20.45", "Nations League: Deutschland – Niederlande (Berlin, ARD)"),
    ("Fr 20.11.", "20.30", "Bundesliga: Bayern – Köln"),
    ("Sa 21.11.", "15.30", "Bundesliga: fünf Spiele um 15.30 Uhr"),
    ("Sa 21.11.", "18.30", "Bundesliga: Schalke – Stuttgart"),
    ("So 22.11.", "15.30", "Bundesliga: Augsburg – Mainz"),
    ("So 22.11.", "17.30", "Bundesliga: Bremen – Hamburg"),
    ("Di 24.11.", "21.00", "Champions League: Arsenal – Dortmund · Leipzig – Lens"),
    ("Mi 25.11.", "21.00", "Champions League: Inter – Stuttgart · Lille – Bayern"),
    ("Do 26.11.", "18.45", "Europapokale: Dinamo Zagreb – Leverkusen 18.45 · Hoffenheim – Sturm Graz 21.00 · Freiburg – Twente 21.00"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Alle Zeiten in MEZ. Der 11. Spieltag: Freitag, 27. November, 20.30 Uhr Bremen – Gladbach. Samstag: Köln – Elversberg, Hamburg – Bayern, Mainz – Union und Paderborn – Schalke um 15.30 Uhr, Stuttgart – Frankfurt um 18.30 Uhr. Sonntag: Freiburg – Leipzig (15.30 Uhr), Hoffenheim – Augsburg (17.30 Uhr), Dortmund – Leverkusen (19.30 Uhr)."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1740
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　Esercizi di p. 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a p. 8　I livelli si mescolano: cerca per numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　LESEVERSTEHEN", 25)
e.bridge("Leggi p. 4 e scegli la risposta giusta.")
e.ex("B1", "scelta multipla", "B", "La Germania batte la Serbia 3-1",
     "Wie spielte Deutschland in Belgrad? A. 1:3 gewonnen · B. 3:1 gewonnen · C. 1:1", size=22, gap=8)
e.ex("B1", "scelta multipla", "C", "Wirtz segna il secondo gol al 14º minuto",
     "Wer schoss das 2:0 für Deutschland? A. Gruda · B. Babic · C. Wirtz", size=22, gap=8)
e.ex("B1", "scelta multipla", "B", "Paesi Bassi: 11 punti",
     "Wie viele Punkte haben die Niederlande? A. 8 · B. 11 · C. 5", size=22, gap=8)
e.ex("B1", "scelta multipla", "A", "Bayern-Colonia, venerdì 20.30",
     "Wann spielt Bayern gegen Köln? A. Freitag, 20. November, 20.30 Uhr · B. Samstag, 21. November · C. Sonntag, 22. November", size=22, gap=8)
e.ex("B1", "scelta multipla", "C", "Germania–Paesi Bassi a Berlino",
     "Wo spielt Deutschland gegen die Niederlande? A. in Belgrad · B. in München · C. in Berlin", size=22, gap=8)
e.head("B　DIE WÖRTER", 25)
e.match_set("B1", "abbinamento",
            ["das Eigentor", "der Debütant", "die Rote Karte", "das Viertelfinale"],
            ["die Runde der letzten acht Mannschaften",
             "ein Tor ins eigene Netz",
             "der Schiedsrichter zeigt sie — der Spieler muss vom Platz",
             "ein Spieler, der zum ersten Mal für die Nationalelf spielt"],
            ["b", "d", "c", "a"],
            ["Eigentor=autogol b", "Debütant=esordiente d", "Rote Karte=cartellino rosso c", "Viertelfinale=quarti di finale a"],
            instr="Abbina le parole")
e.head("C　KOMPARATIV", 25)
e.bridge("Completa con il comparativo (la parola tra parentesi è al positivo).")
e.ex("B1", "completamento", "früher", "früh → früher (Wirtz al 14º minuto, Gruda al 50º)",
     "Wirtz schoss sein Tor ___ (früh) als Gruda.", instr="Completa", size=22, gap=8)
e.ex("B1", "completamento", "mehr", "viel → mehr (Paesi Bassi 11, Grecia 8)",
     "Die Niederlande haben ___ (viel) Punkte als Griechenland.", instr="Completa", size=22, gap=8)
e.ex("B1", "completamento", "später", "spät → später (le 19.30 è più tardi delle 15.30)",
     "Dortmund gegen Leverkusen beginnt ___ (spät) als Freiburg gegen Leipzig.", instr="Completa", size=22, gap=8)
e.ex("B1", "completamento", "später", "spät → später (l'11ª giornata è più tardi della 10ª)",
     "Der 11. Spieltag endet ___ (spät) als der 10. Spieltag.", instr="Completa", size=22, gap=8)
e.head("D　DIE UHRZEITEN", 25)
e.bridge("Guarda il calendario qui sopra e scegli la risposta giusta.")
e.ex("B1", "scelta multipla", "A", "Germania–Paesi Bassi, lunedì 20.45",
     "Deutschland–Niederlande ist am Montag um... A. 20.45 Uhr · B. 18.45 Uhr · C. 15.30 Uhr", size=22, gap=8)
e.ex("B1", "scelta multipla", "B", "Bayern-Colonia, venerdì 20.30",
     "Bayern–Köln beginnt am Freitag um... A. 15.30 Uhr · B. 20.30 Uhr · C. 18.30 Uhr", size=22, gap=8)
e.ex("B1", "scelta multipla", "C", "Arsenal contro Dortmund, martedì 21.00",
     "Arsenal–Dortmund ist am Dienstag um... A. 18.45 Uhr · B. 20.45 Uhr · C. 21.00 Uhr", size=22, gap=8)
e.ex("B1", "scelta multipla", "A", "Dinamo Zagabria contro Leverkusen, giovedì 18.45",
     "Dinamo Zagreb–Leverkusen ist am Donnerstag um... A. 18.45 Uhr · B. 21.00 Uhr · C. 20.30 Uhr", size=22, gap=8)
e.ex("B1", "scelta multipla", "C", "Dortmund contro Leverkusen, domenica 19.30",
     "Dortmund–Leverkusen ist am Sonntag um... A. 15.30 Uhr · B. 17.30 Uhr · C. 19.30 Uhr", size=22, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
