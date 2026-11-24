# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PRIMA PAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 6　SESTA EDIZIONE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "OGNI SETTIMANA IN ITALIANO　ELKE WEEK IN HET ITALIAANS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SETTIMANA DAL 30 NOVEMBRE AL 6 DICEMBRE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "HET WEEKBLAD　VOL.6　SORTEGGIO　SERIE A　MERCATINI", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "IL GIORNALE SETTIMANALE PER IMPARARE — L'ITALIA VERA, IN ITALIANO, DALL'ITALIA", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "IL SORTEGGIO È STASERA!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Domenica 6 dicembre, alle 18, a Belfast: l'Italia scopre il girone di Euro 2028.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "De avond van de EK-loting", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Italië als eerste geplaatst　Loting 18:00", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "LA NOTIZIA　HET HOOFDNIEUWS", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Stasera a Belfast: l'Italia conosce le avversarie", 44, "serif", True, INK, 1388, 1.2)
p.text(MX, hy + 28, "Dalla redazione de La Lucerna　Livello di lettura: A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Domenica 6 dicembre, alle 18, a Belfast, l'Italia scopre le avversarie: è il sorteggio delle qualificazioni a Euro 2028. Cinquantaquattro squadre, dodici gironi: le prime di ogni girone e le otto migliori seconde vanno alla fase finale, dal 9 giugno al 9 luglio 2028, in Inghilterra, Scozia, Galles e Irlanda.")
f.para("L'Italia è testa di serie: nel sorteggio evita Francia, Belgio, Olanda, Germania, Spagna, Inghilterra, Portogallo, Danimarca, Norvegia, Croazia e Grecia. Le qualificazioni cominciano a marzo 2027 e finiscono a novembre: partite di andata e ritorno, in casa e fuori.")
f.para("Per arrivare qui, l'Italia ha chiuso terza nel girone A1 di Nations League, con 10 punti: 3–1 con la Francia a San Siro, il 12 novembre, e 1–4 con il Belgio a Bruxelles, il 15 novembre. Ai quarti vanno Francia e Belgio; l'Italia resta in Lega A e guarda al 2028.")
f.para("E in campionato? La 12ª giornata regala gol: Atalanta–Inter finisce 4–4, con tre gol di Pio Esposito; Malen segna quattro gol in Parma–Roma 1–5. La Lazio vince 3–0 con il Lecce e resta capolista, con 32 punti. I risultati e la classifica sono a pagina 4.")
f.para("Lunedì 30 novembre si chiude la 13ª giornata con Lecce–Atalanta e Cagliari–Milan; martedì 1º dicembre apre il mercatino in piazza Duomo a Milano. Benvenuti in una settimana di calcio, sorteggio e Natale!")
f.bridge("Uitleg — il sorteggio, loting · la testa di serie, als eerste geplaatste ploeg · il girone, groep · l'avversaria, tegenstander.")
f.box("LA SETTIMANA IN CIFRE　CIJFERS", [
    ("54 — le squadre al sorteggio di Euro 2028 (54 ploegen in de loting)", "serif", False, INK, 20.5, 1.35),
    ("12 — i gironi delle qualificazioni (12 kwalificatiegroepen)", "serif", False, INK, 20.5, 1.35),
    ("32 — i punti della Lazio, capolista dopo 12 giornate (Lazio leidt na 12 speelronden met 32 punten)", "serif", False, INK, 20.5, 1.35),
    ("4–4 — Atalanta–Inter, la partita più bella della 12ª giornata (Atalanta–Inter 4–4)", "serif", False, INK, 20.5, 1.35),
], tsize=17.5)
f.head("ADESSO TU　NU JIJ", 25)
f.ex("A2", "Maak de zin af", "6", "De loting is op zondag 6 december",
     "Il sorteggio è domenica ___ dicembre.", size=20, gap=7)
f.ex("A2", "Maak de zin af", "testa", "Italië is als eerste geplaatst",
     "L'Italia è ___ di serie.", size=20, gap=7)
f.ex("A2", "Maak de zin af", "marzo", "De kwalificatie begint in maart 2027",
     "Le qualificazioni cominciano a ___ 2027.", size=20, gap=7)
f.ex("A2", "Maak de zin af", "32", "Lazio heeft 32 punten na 12 speelronden",
     "La Lazio ha ___ punti dopo 12 giornate.", size=20, gap=7)
f.ex("A2", "Maak de zin af", "4–4", "Atalanta–Inter 4–4",
     "Atalanta–Inter finisce ___.", size=20, gap=7)
f.ex("B1", "Maak de zin af", "quattro", "Malen scoort vier keer tegen Parma",
     "Malen segna ___ gol in Parma–Roma.", size=20, gap=7)
f.end_report()

# ---- la settimana (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "LA SETTIMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "GIORNO PER GIORNO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Deze week　Cosa succede, giorno per giorno", 19, "sans", False, GREY)
sett = [
    "LUN 30 — Lecce–Atalanta e Cagliari–Milan chiudono la 13ª giornata.",
    "MAR 1 — Coppa Italia: Inter–Genoa, ore 21; apre il mercatino del Duomo.",
    "MER 2 — Chiude il Torino Film Festival; Coppa Italia: Como–Cremonese.",
    "GIO 3 — «Novembre 1963» al cinema; Coppa Italia: Juventus–Sassuolo.",
    "VEN 4 — Bologna–Roma apre la 14ª giornata, ore 20.45.",
    "SAB 5 — Monza–Como, Frosinone–Inter, Napoli–Lecce; apre Oh Bej! Oh Bej!",
    "DOM 6 — Il sorteggio di Euro 2028, ore 18; Lazio–Atalanta, ore 15.",
]  # 7 items: one per day of the issue week.
byy = gy + 148
for t in sett:
    byy = p.para(gx + 22, byy + 12, t, 19, "serif", False, INK, gw - 44, 1.36) + 2
byy = p.para(gx + 22, byy + 12, "Date e orari possono cambiare.", 18.5, "sans", False, GREY, gw - 44, 1.36) + 4
p.para(gx + 22, byy + 2, "Data volgen de kalender van elk evenement; tijden kunnen veranderen.", 16.5, "sans", False, GREY, gw - 44, 1.35)
print("P1 settimana ends", byy)

# ---- sommario (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "IN QUESTO NUMERO　INHOUD", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Il ponte dell'Immacolata", "A2"),
    ("Pag. 3", "BookCity: il bilancio", "A2→B1"),
    ("Pag. 4", "Serie A: risultati e classifica", "B1"),
    ("Pag. 5", "Sanremo Giovani: i sei finalisti", "B1"),
    ("Pag. 6", "La manovra verso il voto", "B2"),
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
y2 = p.para(gx, my + 76, "« il sorteggio » : quando si decide chi gioca contro chi.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "„il sorteggio”: de loting. Zondagavond loot Italië zijn EK-tegenstanders.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1864, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "stadio.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Domenica 6 dicembre: Lazio–Atalanta alle 15, poi il sorteggio alle 18.",
        "Foto: Wikimedia Commons — dominio pubblico")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-domenica")
f2.head("LA DOMENICA DEL 6", 25)
f2.para("Domenica 6 dicembre è la giornata del sorteggio: alle 15 Lazio–Atalanta, la sfida tra la capolista e la squadra del 4–4 con l'Inter; alle 18, a Belfast, l'Italia scopre il girone. E in chiesa è la seconda domenica di Avvento.", 22.5)
f2.para("Il consiglio della redazione: guardate la partita, poi il sorteggio!", 22.5)
f2.end_report()
# col 3 IN BREVE
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN BREVE　IN HET KORT", 24, "sans", True, OLIVE)
brefs = [
    ("BOOKCITY", "BookCity chiude domenica 29 novembre a Milano, con Samantha Harvey. (Pagina 3)"),
    ("MANOVRA", "Ammissibilità degli emendamenti lunedì 23 novembre, alle 18. (Pagina 6)"),
    ("MERCATINI", "Martedì 1º dicembre aprono i mercatini del Duomo e di piazza Navona. (Pagina 2)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.30) + 8

# ---- quiz lampo ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ LAMPO　BLIKSENSE QUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lees pagina 1 en kies het juiste antwoord　Antwoorden op pagina 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Meerkeuze", "B", "De loting is op zondag 6 december",
      "Il sorteggio è... A. lunedì · B. domenica · C. sabato", size=21)
qf.ex("A2", "Meerkeuze", "B", "Italië is als eerste geplaatst",
      "L'Italia al sorteggio è... A. seconda fascia · B. testa di serie · C. ultima fascia", size=21)
qf.ex("A2", "Meerkeuze", "C", "Lazio heeft 32 punten na 12 speelronden",
      "La Lazio dopo 12 giornate ha... A. 29 punti · B. 30 punti · C. 32 punti", size=21)
qf.ex("A2", "Meerkeuze", "A", "Atalanta–Inter 4–4",
      "Atalanta–Inter finisce... A. 4–4 · B. 1–5 · C. 3–0", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-prima.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VITA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VITA　DAGELIJKS LEVEN", "La Lucerna", "LIVELLO A2　Il ponte dell'Immacolata　Het lange weekend van Maria Onbevlekt Ontvangen")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Il ponte dell'Immacolata: quattro giorni di mercatini", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: A2")
f.para("Martedì 8 dicembre è l'Immacolata, festa nazionale: chi prende un giorno di ferie lunedì 7 dicembre fa quattro giorni di vacanza: il ponte va dal 5 all'8 dicembre. A Milano non servono nemmeno le ferie: lunedì 7 dicembre è Sant'Ambrogio, il patrono della città.")
f.para("E i mercatini sono già aperti: a Bolzano, dal 27 novembre, 112 casette in piazza Walther; a Trento dal 20 novembre, ad Aosta dal 21, a Verona dal 20. Martedì 1º dicembre aprono le casette in piazza Duomo a Milano e in piazza Navona a Roma.")
f.para("A Napoli, in via San Gregorio Armeno, il presepe è un'arte: le botteghe degli artigiani sono aperte dal 1º novembre al 10 gennaio. A Bologna, la Fiera di Santa Lucia va dal 6 novembre al 27 dicembre.")
f.para("Domenica 6 dicembre è la seconda domenica di Avvento: si accende la seconda candela della corona. E le luci? A Torino, le Luci d'Artista sono accese dal 23 ottobre; a Salerno, le luminarie dal 7 novembre.")
f.head("E LA SETTIMANA SCORSA?", 25)
f.para("La settimana scorsa si è chiusa con la 12ª giornata: Atalanta–Inter 4–4, Malen quattro gol in Parma–Roma, Lazio capolista con 32 punti. E domenica 29 novembre ha chiuso BookCity a Milano: il bilancio è a pagina 3.", 23.5)
f.para("Lunedì 23 novembre, alle 18, è arrivata la comunicazione sull'ammissibilità degli emendamenti alla manovra: ne parliamo a pagina 6.", 23.5)
f.bridge("Bij het ter perse gaan was er nog niet over de amendementen gestemd — zie pagina 6.")
f.box("LA FRASE PER RICORDARE　OM TE ONTHOUDEN", [
    ("«Facciamo il ponte!» Quando una festa cade di martedì, si prende il lunedì di ferie: è il «ponte».", "serif", False, INK, 21.5, 1.4),
], tsize=21.5)
f.gloss("il ponte, lang weekend · le ferie, vakantie · il patrono, patroonheilige · la casetta, hutje · il presepe, kerststal · la luminaria, lichtjes.")
f.end_report()

# col 3: mercatino image + facts + e tu? (sequential)
ix = COLX[3]
image(p, "mercatino.jpg", ix, 200, CW, 270)
cy3 = caption(p, ix, 470, CW, "Carl Wenzel Zajicek, «Mercatino di Natale ad Am Hof, Vienna» (1908): i mercatini sono una tradizione antica.",
              "Foto: Carl Wenzel Zajicek — Wikimedia Commons, dominio pubblico")
facts = ["8 dicembre: l'Immacolata, festa nazionale; il ponte va dal 5 all'8 dicembre.",
         "7 dicembre: Sant'Ambrogio, patrono di Milano; solo a Milano è festa.",
         "1º dicembre: aprono i mercatini del Duomo a Milano e di piazza Navona a Roma."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LO SAPEVI?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale mercatino visiti quest'anno? Scrivi due frasi in italiano e mandale alla redazione: le migliori escono nel VOL.7 (pagina 7, «Lettere dei lettori»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Welke kerstmarkt bezoek jij dit jaar? Schrijf twee zinnen in het Italiaans aan de redactie.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　EN JIJ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Welke kerstmarkt bezoek jij dit jaar? Schrijf twee zinnen in het Italiaans aan de redactie.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- Il ponte wide box ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "IL PONTE DELL'IMMACOLATA　Het lange weekend van Maria Onbevlekt Ontvangen", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Quattro giorni di vacanza, dal 5 all'8 dicembre", 20, "sans", False, GREY, anchor="end")
p.para(MX, dy + 72, "Il «ponte» è un'invenzione italiana: quando una festa cade di martedì, si prende il lunedì di ferie e si fa un ponte fino al weekend. L'8 dicembre, festa dell'Immacolata, cade di martedì: con un solo giorno di ferie, le vacanze sono quattro, dal sabato 5 al martedì 8 dicembre.", 22.5, "serif", False, INK, RIGHT - MX, 1.45)
p.para(MX, dy + 196, "Attenzione alla parola: «Immacolata» vuol dire Maria senza peccato originale, la festa dell'8 dicembre. «Sant'Ambrogio» è il vescovo patrono di Milano: il 7 dicembre è festa solo a Milano, e i milanesi fanno il ponte senza ferie.", 21, "serif", False, INK, RIGHT - MX, 1.45)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　OEFENINGEN PAGINA 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antwoorden op pagina 8　De niveaus zijn gemengd — zoek op nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　CHE COSA SERVE?", 25)
e.bridge("Maak de zinnen af in het Italiaans.")
e.ex("A2", "Maak de zin af", "8", "Maria Onbevlekt Ontvangen is op 8 december",
     "L'Immacolata è l'___ dicembre.", instr="Invullen", size=20, gap=8)
e.ex("A2", "Maak de zin af", "7", "Sant'Ambrogio is op 7 december",
     "Sant'Ambrogio è il ___ dicembre.", instr="Invullen", size=20, gap=8)
e.ex("A2", "Maak de zin af", "112", "De markt van Bolzano heeft 112 houten huisjes",
     "A Bolzano il mercatino ha ___ casette.", instr="Invullen", size=20, gap=8)
e.ex("A2", "Maak de zin af", "6", "De tweede zondag van de advent is 6 december",
     "La seconda domenica di Avvento è il ___ dicembre.", instr="Invullen", size=20, gap=8)
e.ex("A2", "Maak de zin af", "1º", "De markt bij de Duomo van Milaan opent op 1 december",
     "Il mercatino del Duomo apre il ___ dicembre.", instr="Invullen", size=20, gap=8)
e.keep_next(200)  # F7: B head + bridge + first ex must stay in one column (no orphan head at a column foot)
e.head("B　IL PRESENTE", 25)
e.bridge("Vul in met de tegenwoordige tijd.")
e.ex("A2", "Maak de zin af", "sono", "essere: i mercatini → sono",
     "I mercatini ___ aperti in tutta Italia.", instr="Invullen", size=20, gap=8)
e.ex("A2", "Maak de zin af", "apre", "aprire: il mercatino → apre",
     "Martedì 1º dicembre il mercatino del Duomo ___.", instr="Invullen", size=20, gap=8)
e.ex("A2", "Maak de zin af", "andiamo", "andare: noi → andiamo",
     "Noi ___ al mercatino di Bolzano.", instr="Invullen", size=20, gap=8)
e.ex("A2", "Maak de zin af", "accendiamo", "accendere: noi → accendiamo",
     "Noi ___ la seconda candela dell'Avvento.", instr="Invullen", size=20, gap=8)
e.ex("A2", "Maak de zin af", "dura", "durare: il ponte → dura",
     "Il ponte dell'Immacolata ___ quattro giorni.", instr="Invullen", size=20, gap=8)
e.keep_next(200)  # F7-class: C head + bridge + first ex must stay in one column
e.head("C　COMPRENSIONE", 25)
e.bridge("Lees het artikel op pagina 2 en kies het juiste antwoord.")
e.ex("A2", "Meerkeuze", "B", "Maria Onbevlekt Ontvangen is een nationale feestdag",
     "L'Immacolata è... A. solo a Milano · B. festa nazionale · C. solo a Roma", size=20, gap=8)
e.ex("A2", "Meerkeuze", "A", "Sant'Ambrogio is alleen in Milaan een feestdag",
     "Sant'Ambrogio è festa... A. solo a Milano · B. in tutta Italia · C. solo a Roma", size=20, gap=8)
e.ex("A2", "Meerkeuze", "C", "Napels is beroemd om zijn kerststalambacht",
     "Il presepe è un'arte... A. a Bolzano · B. a Trento · C. a Napoli", size=20, gap=8)
e.ex("B1", "Meerkeuze", "B", "Het lange weekend loopt van 5 tot 8 december",
     "Il ponte va... A. dal 1º al 4 dicembre · B. dal 5 all'8 dicembre · C. dal 7 al 10 dicembre", size=20, gap=8)
e.keep_next(520)  # F7-class: D head must stay with its match_set block
e.head("D　LE PAROLE DEL NATALE", 22)
e.match_set("A2", "Koppel de woorden",
            ["il ponte", "la casetta", "il presepe", "la luminaria"],
            ["la piccola casa di legno del mercatino",
             "la luce di Natale in strada",
             "la vacanza lunga con un giorno di ferie",
             "la scena della Natività, a Napoli un'arte"],
            ["c", "a", "d", "b"],
            ["ponte = lang weekend c", "casetta = hutje a", "presepe = kerststal d", "luminaria = lichtjes b"],
            instr="Koppel de woorden")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vita.svg")
print("P2 saved, exercises so far:", len(REG))
