# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-it-de/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PRIMA PAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 5　QUINTA EDIZIONE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "OGNI SETTIMANA IN ITALIANO　JEDE WOCHE　DAS ITALIENISCH, DAS ITALIEN LIEST", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SETTIMANA DAL 23 AL 29 NOVEMBRE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "ITALIENISCHE WOCHENZEITUNG　VOL.5　LA NAZIONALE　BOOKCITY　TORINO", 36, "serif", True, OLIVE, anchor="middle", spacing=6.0)
p.text(975, 372, "IL GIORNALE SETTIMANALE PER IMPARARE — L'ITALIA VERA, IN ITALIANO, DALL'ITALIA", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "L'ITALIA ESCE, LA FRANCIA PASSA!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Belgio–Italia 4–1: gli Azzurri chiudono terzi e salutano la Nations League.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Die Nations League endet diese Woche", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Frankreich Erster mit 13 Punkten　Siehe Seite 4", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "LA NOTIZIA　TITELTHEMA", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "L'Italia cade a Bruxelles: addio ai quarti", 44, "serif", True, INK, 1388, 1.2)
p.text(MX, hy + 28, "Dalla redazione de La Lucerna　Livello di lettura: A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Giovedì 12 novembre, a San Siro, l'Italia batte 3–1 la Francia: va sotto dopo dieci minuti, con il gol di Olise, poi rimonta con due gol di Pio Esposito e uno di Frattesi. È la prima sconfitta della Francia di Zidane: gli Azzurri salgono in vetta.")
f.para("Domenica 15 novembre, a Bruxelles, tutto cambia: il Belgio vince 4–1. Pio Esposito segna ancora dopo undici minuti, poi i padroni di casa segnano tre gol in undici minuti. All'Italia bastava un pareggio per i quarti: non arriva.")
f.para("La classifica finale del girone A1 dice: Francia 13 punti, Belgio 12, Italia 10, Turchia 0. Ai quarti vanno Francia e Belgio; l'Italia chiude terza ed è eliminata, ma resta in Lega A. Il prossimo appuntamento è il sorteggio delle qualificazioni a Euro 2028, il 6 dicembre a Belfast.")
f.para("E il campionato? La Serie A torna sabato 21 novembre con la 12ª giornata: sabato la Lazio capolista gioca in casa con il Lecce, domenica sera, a Bergamo, c'è Atalanta–Inter. Lunedì 23 novembre, alle 20.45, Monza–Fiorentina chiude la giornata.")
f.para("Lunedì 23 novembre apre anche BookCity a Milano: sette giorni di libri, con Colson Whitehead al Teatro Dal Verme. E martedì 24 novembre, a Torino, apre il Torino Film Festival. Benvenuti in una settimana di calcio, libri e cinema!")
f.bridge("HINWEIS · la rimonta, Aufholjagd · il girone, Gruppe · l'eliminazione, Ausscheiden · bastare, ausreichen.")
f.box("LA SETTIMANA IN CIFRE　ZAHLEN", [
    ("3–1 — Italien–Frankreich, 12. November (Italien gewinnt 3–1)", "serif", False, INK, 20.5, 1.35),
    ("4–1 — Belgien–Italien, 15. November (Belgien gewinnt 4–1)", "serif", False, INK, 20.5, 1.35),
    ("10 — Italiens Punkte, Dritter in Gruppe A1 (10 Punkte, Platz 3)", "serif", False, INK, 20.5, 1.35),
    ("1.360 — Veranstaltungen der BookCity (1.360 Veranstaltungen)", "serif", False, INK, 20.5, 1.35),
], tsize=17.5)
f.head("ADESSO TU　ÜBE JETZT", 25)
f.ex("A2", "Vervollständige den Satz", "Francia", "Italien schlägt Frankreich 3–1",
     "L'Italia batte 3–1 la ___ a San Siro.", size=20, gap=7)
f.ex("A2", "Vervollständige den Satz", "due", "Pio Esposito schießt zwei Tore gegen Frankreich",
     "Pio Esposito segna ___ gol contro la Francia.", size=20, gap=7)
f.ex("A2", "Vervollständige den Satz", "4–1", "Belgien schlägt Italien 4–1",
     "Il Belgio vince ___ contro l'Italia.", size=20, gap=7)
f.ex("A2", "Vervollständige den Satz", "13", "Frankreich führt die Gruppe mit 13 Punkten an",
     "La Francia chiude il girone con ___ punti.", size=20, gap=7)
f.ex("A2", "Vervollständige den Satz", "Milano", "Die BookCity eröffnet in Mailand",
     "BookCity apre lunedì 23 novembre a ___.", size=20, gap=7)
f.ex("B1", "Vervollständige den Satz", "24", "Das Torino Film Festival eröffnet am 24. November",
     "Il Torino Film Festival apre martedì ___ novembre.", size=20, gap=7)
f.end_report()

# ---- la settimana (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "LA SETTIMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "GIORNO PER GIORNO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Die Woche　Cosa succede, giorno per giorno", 19, "sans", False, GREY)
sett = [
    "LUN 23 — Apre BookCity a Milano; manovra: ammissibilità alle 13.",
    "MAR 24 — Apre il Torino Film Festival; Champions: City–Napoli.",
    "MER 25 — Giornata contro la violenza sulle donne; Inter–Stoccarda.",
    "VEN 27 — Black Friday; Venezia–Bologna, ore 20.45.",
    "SAB 28 — Torino–Lazio, ore 18; Inter–Genoa, ore 20.45.",
    "DOM 29 — Prima domenica di Avvento; Roma–Monza e Como–Juventus.",
]  # 6 items (not 7): a 7th item would end the box past its 1288 bottom, as in W47 (D12).
# No Nov-26 item: the Bolzano inauguration is covered on P2 (facts box + article).
byy = gy + 148
for t in sett:
    byy = p.para(gx + 22, byy + 16, t, 19, "serif", False, INK, gw - 44, 1.36) + 2
byy = p.para(gx + 22, byy + 16, "Le date sono quelle degli eventi; gli orari possono cambiare.", 18.5, "sans", False, GREY, gw - 44, 1.36) + 4
p.para(gx + 22, byy + 2, "Die Termine richten sich nach den Kalendern der Veranstaltungen; Zeiten können sich ändern.", 16.5, "sans", False, GREY, gw - 44, 1.35)
print("P1 settimana ends", byy)

# ---- sommario (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "IN QUESTO NUMERO　INHALT", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Il 25 novembre e l'Avvento", "A2"),
    ("Pag. 3", "BookCity e la Luna", "A2→B1"),
    ("Pag. 4", "Nations League e Serie A", "B1"),
    ("Pag. 5", "Il cinema a Torino", "B1"),
    ("Pag. 6", "La manovra in Parlamento", "B2"),
    ("Pag. 7", "Frasi della settimana", "A2→B2"),
    ("Pag. 8", "Esercizi e risposte", "tutti"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- parola della settimana (col 3) ----
my = 1652
p.text(gx, my + 24, "LA PAROLA DELLA SETTIMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "« la rimonta » : quando una squadra va sotto e poi vince.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "„la rimonta“: Aufholjagd. Italien holte gegen Frankreich auf, gegen Belgien nicht.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1864, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "stadio.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Il calcio italiano: da più di cent'anni, ogni domenica gli stadi si riempiono di tifosi. (Pagina 4)",
        "Foto: Wikimedia Commons — dominio pubblico")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-domenica")
f2.head("LA DOMENICA DEL 29", 25)
f2.para("Domenica 29 novembre è una giornata da ricordare: a Milano chiude BookCity con Samantha Harvey e Paolo Giordano, a Roma c'è Roma–Monza e a Como c'è Como–Juventus. E in chiesa comincia l'Avvento.", 22.5)
f2.para("Il consiglio della redazione: scegliete un libro e guardate una partita!", 22.5)
f2.end_report()
# col 3 IN BREVE
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN BREVE　KURZ GEMELDET", 24, "sans", True, OLIVE)
brefs = [
    ("BOOKCITY", "BookCity apre lunedì 23 novembre a Milano, con Colson Whitehead. (Pagina 3)"),
    ("MANOVRA", "Ammissibilità degli emendamenti lunedì 23 novembre, alle 13. (Pagina 6)"),
    ("BLACK FRIDAY", "Venerdì 27 novembre è il Black Friday: sconti e regole da conoscere. (Pagina 5)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.30) + 8

# ---- quiz lampo ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ LAMPO　BLITZQUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lies Seite 1 und wähle die richtige Antwort　Antworten auf Seite 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Mehrfachauswahl", "A", "Italien schlägt Frankreich 3–1",
      "L'Italia batte la Francia... A. 3–1 · B. 4–1 · C. 1–0", size=21)
qf.ex("A2", "Mehrfachauswahl", "B", "Belgien schlägt Italien 4–1",
      "Il Belgio batte l'Italia... A. 3–1 · B. 4–1 · C. 0–0", size=21)
qf.ex("A2", "Mehrfachauswahl", "C", "BookCity eröffnet am 23. November",
      "BookCity apre... A. il 22 novembre · B. il 24 novembre · C. il 23 novembre", size=21)
qf.ex("A2", "Mehrfachauswahl", "B", "Das Torino Film Festival eröffnet in Turin",
      "Il Torino Film Festival apre... A. a Milano · B. a Torino · C. a Roma", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-prima.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VITA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VITA　ALLTAG", "La Lucerna", "LIVELLO A2　Il 25 novembre e l'Avvento　25. November und Advent")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Il 25 novembre: una panchina rossa, un numero da ricordare", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: A2")
f.para("Mercoledì 25 novembre è la Giornata internazionale per l'eliminazione della violenza contro le donne. In tutta Italia ci sono incontri, letture e panchine rosse: una panchina dipinta di rosso ricorda le donne uccise e dice che il posto vuoto non si dimentica.")
f.para("Il simbolo nasce in Messico, con le scarpe rosse dell'artista Elina Chauvet, e arriva in Italia con le panchine rosse: la prima idea nasce a Torino nel 2014. Oggi le panchine rosse sono in quasi tutte le città italiane, e molte portano il numero 1522.")
f.para("Il 1522 è il numero nazionale contro la violenza e lo stalking: è gratuito, risponde giorno e notte, da qualsiasi telefono. I dati del Ministero dell'Interno dicono che nel 2025 sono state uccise 97 donne, 85 in ambito familiare; nei primi nove mesi del 2026, le donne uccise sono 67, circa una ogni quattro giorni.")
f.para("Domenica 29 novembre comincia anche l'Avvento: quattro domeniche prima di Natale, con la prima candela della corona. E in Alto Adige aprono i mercatini: a Bolzano, il 27 novembre, 112 casette in piazza Walther; a Trento le casette sono aperte già dal 20 novembre.")
f.head("E LA SETTIMANA SCORSA?", 25)
f.para("La settimana scorsa si è chiusa con due sere azzurre: giovedì 12 novembre l'Italia ha battuto 3–1 la Francia, domenica 15 ha perso 4–1 con il Belgio. A Cremona e a Perugia hanno chiuso le feste dolci, e domenica 22 novembre c'è stata l'anteprima di BookCity con Edmund de Waal.", 23.5)
f.para("Anche la manovra ha fatto un passo: le audizioni in Parlamento si sono chiuse giovedì 12 novembre, con il ministro Giorgetti. Il termine per gli emendamenti è martedì 17 novembre, alle 18: ne parliamo a pagina 6.", 23.5)
f.bridge("Bei Redaktionsschluss war die Frist für Änderungsanträge noch nicht abgelaufen und die Abstimmung hatte noch nicht begonnen — siehe Seite 6.")
f.box("LA FRASE PER RICORDARE　MERKE", [
    ("«Non sei sola.» Il 25 novembre ricorda che chiedere aiuto è possibile: il numero è il 1522, gratuito, giorno e notte.", "serif", False, INK, 21.5, 1.4),
], tsize=21.5)
f.gloss("la panchina, Bank · la violenza, Gewalt · lo stalking, Stalking / Nachstellung · gratuito, kostenlos · la corona, (Advents-)Kranz · il mercatino, Weihnachtsmarkt.")
f.end_report()

# col 3: bruegel image + facts + e tu? (sequential)
ix = COLX[3]
image(p, "bruegel.jpg", ix, 200, CW, 270)
cy3 = caption(p, ix, 470, CW, "Pieter Bruegel il Vecchio, «Cacciatori nella neve» (1565): arriva l'inverno, con i mercatini e l'Avvento.",
              "Foto: Pieter Bruegel il Vecchio — Wikimedia Commons, dominio pubblico")
facts = ["25 novembre: Giornata internazionale contro la violenza sulle donne, numero 1522.",
         "29 novembre: prima domenica di Avvento, con la prima candela.",
         "27 novembre: a Bolzano apre il mercatino di Natale, 112 casette."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LO SAPEVI?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Hai mai visto una panchina rossa nella tua città? Scrivi due frasi in italiano e mandale alla redazione: le migliori escono nel VOL.6 (pagina 7, «Lettere dei lettori»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Hast du in deiner Stadt schon eine rote Bank gesehen? Schreib zwei Sätze auf Italienisch und schick sie an die Redaktion.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　UND DU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Hast du in deiner Stadt schon eine rote Bank gesehen? Schreib zwei Sätze auf Italienisch und schick sie an die Redaktion.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- Il 25 novembre wide box ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "IL 25 NOVEMBRE　25. NOVEMBER", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Un giorno per ricordare, un numero per aiutare", 20, "sans", False, GREY, anchor="end")
p.para(MX, dy + 72, "Il 25 novembre non è una festa: è una giornata per ricordare e per agire. L'ONU l'ha istituita nel 1999, e ogni anno le città italiane si riempiono di scarpe rosse, panchine rosse e letture. Il messaggio è semplice: la violenza contro le donne non è un fatto privato, e nessuno deve restare solo.", 22.5, "serif", False, INK, RIGHT - MX, 1.45)
p.para(MX, dy + 196, "Attenzione alla parola: «violenza» vuol dire fare male a qualcuno, con le mani o con le parole. «Stalking» vuol dire seguire e controllare una persona, sempre. Se succede, il numero è il 1522: gratuito, giorno e notte.", 21, "serif", False, INK, RIGHT - MX, 1.45)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　ÜBUNGEN SEITE 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Die Stufen sind gemischt — Antworten nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　CHE COSA SERVE?", 25)
e.bridge("Vervollständige die Sätze auf Italienisch.")
e.ex("A2", "Vervollständige den Satz", "donne", "der Tag gegen Gewalt",
     "Il 25 novembre è la Giornata contro la violenza sulle ___.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "uccise", "Rote Bänke erinnern an die getöteten Frauen",
     "Le panchine rosse ricordano le donne ___.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "1522", "Die Hilfenummer gegen Gewalt ist die 1522",
     "Il numero nazionale contro la violenza è il ___.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "29", "Der Advent beginnt am 29. November",
     "L'Avvento comincia domenica ___ novembre.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "112", "Der Bozner Markt hat 112 Holzhütten",
     "A Bolzano il mercatino ha ___ casette.", instr="Einsetzen", size=20, gap=8)
e.head("B　IL PRESENTE", 25)
e.bridge("Ergänze die Verben im Präsens.")
e.ex("A2", "Vervollständige den Satz", "sono", "essere: le panchine → sono",
     "Le panchine rosse ___ in quasi tutte le città.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "risponde", "rispondere: il numero → risponde",
     "Il numero 1522 ___ giorno e notte.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "accendiamo", "accendere: noi → accendiamo",
     "Noi ___ una candela la prima domenica di Avvento.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "va", "andare: la famiglia → va",
     "La famiglia ___ al mercatino di Bolzano.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "durano", "durare: i mercatini → durano",
     "I mercatini ___ fino al 6 gennaio.", instr="Einsetzen", size=20, gap=8)
e.head("C　COMPRENSIONE", 25)
e.bridge("Lies den Artikel auf Seite 2 und wähle die richtige Antwort.")
e.ex("A2", "Mehrfachauswahl", "B", "Rote Schuhe sind ein Symbol gegen Gewalt",
     "Le scarpe rosse sono un simbolo... A. del Natale · B. contro la violenza · C. del calcio", size=20, gap=8)
e.ex("A2", "Mehrfachauswahl", "A", "Die erste rote Bank stand 2014 in Turin",
     "La prima panchina rossa nasce... A. a Torino nel 2014 · B. a Roma nel 2000 · C. a Milano nel 2026", size=20, gap=8)
e.ex("A2", "Mehrfachauswahl", "C", "Der Advent beginnt am 29. November",
     "L'Avvento comincia... A. il 25 novembre · B. il 27 novembre · C. il 29 novembre", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "B", "2025 wurden in Italien 97 Frauen getötet",
     "Nel 2025 le donne uccise in Italia sono... A. 67 · B. 97 · C. 1522", size=20, gap=8)
e.head("D　LE PAROLE DEL 25 NOVEMBRE", 22)
e.match_set("A2", "Wörter zuordnen",
            ["la panchina rossa", "lo stalking", "la corona", "il mercatino"],
            ["seguire e controllare una persona, sempre",
             "le casette di legno con dolci e regali",
             "il simbolo delle donne uccise",
             "quattro candele prima di Natale"],
            ["c", "a", "d", "b"],
            ["panchina rossa = rote Bank, c", "stalking = Stalking, a", "corona = Adventskranz, d", "mercatino = Weihnachtsmarkt, b"],
            instr="Wörter zuordnen")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vita.svg")
print("P2 saved, exercises so far:", len(REG))
