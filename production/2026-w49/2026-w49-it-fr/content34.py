# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　CULTURE", "La Lucerna", "A2 → B1　BookCity, una settimana dopo　BookCity, une semaine après")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("BookCity, una settimana dopo: i libri restano", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: A2 → B1")
f.para("Dal 23 al 29 novembre, Milano è stata la capitale dei libri: BookCity, quindicesima edizione, con il tema «Il senno sulla Luna», da Ariosto: sette giorni di libri, ragioni e follie, con 1.360 eventi, 2.487 protagonisti e 1.164 libri presentati, in 443 sedi.")
f.para("L'apertura è stata lunedì 23 novembre, alle 20, al Teatro Dal Verme, con Colson Whitehead, due volte vincitore del Premio Pulitzer, in dialogo con Francesco Costa. Il sindaco Giuseppe Sala gli ha consegnato il Sigillo della Città. Il curatore del programma, per la prima volta, è uno scrittore: Marco Balzano.")
f.para("La settimana è stata piena: martedì 24 novembre Daniel Pennac, mercoledì 25 novembre l'astronauta Samantha Cristoforetti, giovedì 26 novembre Milena Gabanelli e Fabio Volo al Castello Sforzesco. Mercoledì 25 novembre, per la Giornata contro la violenza sulle donne, BookCity ha proposto un palinsesto speciale. Ogni incontro è una lezione di lingua viva.")
f.para("La chiusura era domenica 29 novembre, alle 20, al Teatro Franco Parenti: Samantha Harvey, vincitrice del Booker Prize 2024, e Paolo Giordano, «Dallo spazio profondo al cuore della Terra». E giovedì 3 dicembre arriva al cinema «Novembre 1963», di Roland Joffé, con John Travolta: il film d'apertura del Torino Film Festival.")
f.gloss("la chiusura, clôture · il bilancio, bilan / comptes · il palinsesto, programme · il protagonista, protagoniste / invité · il curatore, commissaire.")
f.head("LA CHIUSURA", 25)
f.para("Domenica 29 novembre, al Teatro Franco Parenti, Samantha Harvey e Paolo Giordano hanno chiuso BookCity. Il programma: 537 appuntamenti curati da BookCity, 439 eventi promossi dalla città e 241 nella Città metropolitana. Prossima edizione: dal 22 al 28 novembre 2027.", 23.5)
f.head("IL SENNO SULLA LUNA", 25)
f.para("Nell'Orlando furioso, Astolfo vola sulla Luna per recuperare il senno perduto di Orlando, custodito in un'ampolla. La Luna, per Ariosto, è il luogo dove finiscono le cose perdute sulla Terra: il senno, il tempo, le speranze. BookCity prende questa immagine e la fa diventare una settimana di libri: leggere è un modo per ritrovare il senno.", 23.5)
f.end_report()

# col 3: ariosto portrait (260x330 centred) + facts + e tu? (sequential)
ix = COLX[3]
image(p, "ariosto.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Ludovico Ariosto, l'autore dell'Orlando furioso: il tema di BookCity viene da lui.",
              "Foto: Dosso Dossi — Wikimedia Commons, dominio pubblico")
facts = ["Lunedì 23, ore 20: apertura con Colson Whitehead, Teatro Dal Verme.",
         "Mercoledì 25, ore 20: Samantha Cristoforetti al Museo della Scienza.",
         "Domenica 29, ore 20: chiusura con Samantha Harvey e Paolo Giordano."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "IL PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale libro hai letto questa settimana? Scrivi due frasi in italiano e mandale alla redazione."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Quel livre as-tu lu cette semaine ? Écris deux phrases et envoie-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　ET TOI ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Quel livre as-tu lu cette semaine ? Écris deux phrases et envoie-les-nous.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EXERCICES PAGE 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés — cherche par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lis l'article de la page 3 et choisis la bonne réponse.")
e.ex("A2", "Choix multiple", "B", "BookCity ouvre le 23 novembre",
     "BookCity apre... A. il 22 novembre · B. il 23 novembre · C. il 29 novembre", size=20, gap=8)
e.ex("A2", "Choix multiple", "C", "BookCity en est à sa 15e édition",
     "BookCity è alla sua... A. 14ª edizione · B. 13ª edizione · C. 15ª edizione", size=20, gap=8)
e.ex("A2", "Choix multiple", "B", "Le thème de cette année vient d'Ariosto",
     "Il tema viene da... A. Dante · B. Ariosto · C. Manzoni", size=20, gap=8)
e.ex("B1", "Choix multiple", "A", "Le commissaire de cette édition est Marco Balzano",
     "Il curatore del programma è... A. Marco Balzano · B. Francesco Costa · C. Giuseppe Sala", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "La clôture est le 29 novembre",
     "La chiusura è... A. il 28 novembre · B. il 29 novembre · C. il 30 novembre", size=20, gap=8)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Complète avec les mots de l'encadré.")
e.para("chiusura · bilancio · palinsesto · protagonista · curatore · incontro", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Complète la phrase", "chiusura", "chiusura = clôture",
     "La ___ è domenica 29 novembre, al Teatro Franco Parenti.", instr="Complète", size=20, gap=8)
e.ex("A2", "Complète la phrase", "protagonista", "protagonista = protagoniste / invité",
     "Colson Whitehead è il ___ dell'apertura.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "curatore", "curatore = commissaire",
     "Il ___ del programma è Marco Balzano.", instr="Complète", size=20, gap=8)
e.ex("A2", "Complète la phrase", "palinsesto", "palinsesto = programme",
     "Mercoledì 25 novembre BookCity propone un ___ speciale.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "bilancio", "bilancio = bilan",
     "Il ___ della chiusura: 537 appuntamenti curati da BookCity.", instr="Complète", size=20, gap=8)
e.ex("A2", "Complète la phrase", "incontro", "incontro = rencontre",
     "Ogni ___ è una lezione di lingua viva.", instr="Complète", size=20, gap=8)
e.head("C　IL PASSATO PROSSIMO", 25)
e.bridge("Complète avec le passato prossimo — attention aux auxiliaires avere / essere.")
e.ex("B1", "Complète la phrase", "ha vinto", "vincere prend avere : ha vinto",
     "Whitehead ___ (vincere) due volte il Premio Pulitzer.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "è volato", "volare prend essere : è volato",
     "Astolfo ___ (volare) sulla Luna per il senno di Orlando.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "sono arrivati", "arrivare avec essere, pluriel sono arrivati",
     "I lettori ___ (arrivare) a Milano per BookCity.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "abbiamo letto", "leggere prend avere : abbiamo letto",
     "Noi ___ (leggere) l'Orlando furioso a scuola.", instr="Complète", size=20, gap=8)
e.head("D　COSTRUISCI LE FRASI", 25)
e.bridge("Remets les mots dans le bon ordre.")
e.ex("B1", "Forme des phrases", "BookCity chiude a Milano il 29 novembre.", "S + V + lieu + date",
     "BookCity / chiude / a Milano / il 29 novembre → ___", instr="Forme des phrases", size=20, gap=8)
e.ex("A2", "Forme des phrases", "La Luna custodisce il senno di Orlando.", "Sujet + verbe + objet",
     "la Luna / custodisce / il senno / di Orlando → ___", instr="Forme des phrases", size=20, gap=8)
e.ex("B1", "Forme des phrases", "La chiusura è al Teatro Franco Parenti.", "Sujet + verbe + lieu",
     "la chiusura / è / al Teatro Franco Parenti → ___", instr="Forme des phrases", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　SPORT", "La Lucerna", "LIVELLO B1　Serie A: risultati e classifica　Serie A : résultats et classement")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La 12ª giornata: gol, rimonte e la Lazio in vetta", 37)
f.byline("Dalla redazione sportiva de La Lucerna　Livello di lettura: B1")
f.para("La 12ª giornata regala gol e spettacolo: nove partite giocate, tanti gol. La Lazio vince 3–0 con il Lecce, con due gol di Noslin e uno di Frattesi, e resta capolista con 32 punti. La Roma vince 5–1 a Parma: Malen segna quattro gol in una sera.")
f.para("La partita più bella è Atalanta–Inter, domenica sera a Bergamo: finisce 4–4. Pio Esposito segna tre gol, De Ketelaere due; al 90' + 1' Kessié segna il rigore del pareggio. Il Milan vince 5–1 con il Frosinone, la Juventus 4–0 con il Venezia, il Napoli 1–0 con il Torino, con il gol di McTominay al 73'.")
f.para("Lunedì 23 novembre, Monza–Fiorentina ha chiuso la giornata: 3–0 per il Monza, con due gol di Varela e uno di Robinson. Il Monza sale a 10 punti, quattordicesimo; la Fiorentina resta a 9, sedicesima. La classifica qui sotto è dopo 12 giornate.")
f.para("E adesso? La 13ª giornata (27–30 novembre): la Lazio vince 2–1 a Torino e sale a 35 punti, la Roma batte il Monza 4–0 (33 punti), l'Inter il Genoa 4–0 (32); poi Milan 30, Como 29. Venerdì 4 dicembre comincia la 14ª giornata con Bologna–Roma.")
f.para("E in Europa? In Champions League, quinta giornata: Como–AEK Atene 1–0 (Milla), Manchester City–Napoli 2–2 (il Napoli due volte in vantaggio), Inter–Stoccarda 2–0 (Sučić, Lautaro), Paris Saint-Germain–Roma 2–2 (Malen pareggia su rigore). Punti: Como 12, Inter 9, Roma 5, Napoli 4. E in Coppa Italia, ottavi di finale: Inter–Genoa 1–0, Como–Cremonese 0–2, Juventus–Sassuolo 2–1: Inter, Cremonese e Juventus vanno ai quarti di finale.")
f.gloss("la capolista, leader · il rigore, penalty · il pareggio, match nul · la rimonta, remontée · il girone, groupe.")
f.end_report()

# col 3: nazionale image + classifica + e tu? (sequential)
bx = COLX[3]
image(p, "nazionale1938.jpg", bx, 200, CW, 110)
cy3 = caption(p, bx, 310, CW, "Una vecchia foto della Nazionale italiana: la maglia azzurra non cambia mai.",
              "Foto: Wikimedia Commons — dominio pubblico")
cb = cy3 + 24
p.rect(bx, cb, CW, 470, fill=BOX)
p.text(bx + 22, cb + 40, "LA CLASSIFICA　DOPO 12 GIORNATE", 18.5, "sans", True, OLIVE)
classifica = [
    "1. Lazio — 32 punti",
    "2. Roma — 30 punti",
    "3. Inter — 29 punti",
    "4. Milan — 27 punti",
    "5. Como — 26 punti",
    "20. Venezia — 6 punti",
]
yy3 = cb + 78
for t in classifica:
    yy3 = p.para(bx + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 4
p.para(bx + 22, yy3 + 14, "Monza quattordicesimo (10 punti), Fiorentina sedicesima (9).", 19, "sans", False, GREY, CW - 44, 1.35)
ey3 = cb + 470 + 26
etvous = "E tu? Quale partita guardi domenica 6 dicembre? Scrivi due frasi in italiano."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Quel match verras-tu dimanche 6 décembre ? Deux phrases en italien.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E TU?　ET TOI ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Quel match verras-tu dimanche 6 décembre ? Deux phrases en italien.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- schedule table (full width, compact) ----
ty = 1140
p.text(MX, ty, "IL PROGRAMMA DELLA 13ª GIORNATA　La 13e journée (27–30 novembre)", 26, "sans", True, OLIVE)
rows = [
    ("VEN 27.11", "Venezia – Bologna 20.45", ""),
    ("SAB 28.11", "Frosinone – Parma 15.00", "Torino – Lazio 18.00"),
    ("SAB 28.11", "Inter – Genoa 20.45", ""),
    ("DOM 29.11", "Udinese – Fiorentina 12.30", "Sassuolo – Napoli 15.00"),
    ("DOM 29.11", "Roma – Monza 18.00", "Como – Juventus 20.45"),
    ("LUN 30.11", "Lecce – Atalanta 18.30", "Cagliari – Milan 20.45"),
]
yy = ty + 16
for i, (d, m1, m2) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 58, fill=BOX if i % 2 == 0 else PAPER)
    p.text(MX + 18, yy + 27, d, 20, "sans", True, OLIVE)
    p.text(MX + 185, yy + 38, m1, 21, "serif", True, INK)
    if m2:
        p.text(MX + 700, yy + 38, m2, 21, "serif", False, INK)
    yy += 58
p.para(MX, yy + 26, "I risultati: Venezia–Bologna 0–0, Frosinone–Parma 3–0, Torino–Lazio 1–2, Inter–Genoa 4–0, Udinese–Fiorentina 1–0, Sassuolo–Napoli 0–0, Roma–Monza 4–0, Como–Juventus 3–0, Lecce–Atalanta 1–2, Cagliari–Milan 0–1.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EXERCICES PAGE 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés — cherche par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lis l'article de la page 4 et choisis la bonne réponse.")
e.ex("B1", "Choix multiple", "B", "La Lazio mène avec 32 points",
     "La Lazio ha... A. 30 punti · B. 32 punti · C. 29 punti", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Atalanta–Inter 4–4",
     "Atalanta–Inter finisce... A. 4–1 · B. 4–4 · C. 1–5", size=20, gap=8)
e.ex("B1", "Choix multiple", "A", "Malen marque quatre buts contre Parme",
     "Malen segna... A. quattro gol · B. due gol · C. tre gol", size=20, gap=8)
e.ex("B1", "Choix multiple", "C", "Pio Esposito marque trois buts contre l'Atalanta",
     "Pio Esposito segna contro l'Atalanta... A. un gol · B. due gol · C. tre gol", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "La 12e journée se termine lundi",
     "La 12ª giornata si chiude... A. domenica · B. lunedì · C. sabato", size=20, gap=8)
e.keep_next(520)  # F7-class: B head must stay with its match_set block
e.head("B　LE PAROLE", 25)
e.match_set("B1", "Associe les mots",
            ["la capolista", "il rigore", "il pareggio", "la rimonta"],
            ["il gol dal dischetto, dopo un fallo in area",
             "il recupero di una squadra che va sotto",
             "il risultato di parità, 4–4",
             "la prima in classifica, la squadra in vetta"],
            ["d", "a", "c", "b"],
            ["capolista = leader d", "rigore = penalty a", "pareggio = match nul c", "rimonta = remontée, b"],
            instr="Associe mots et définitions")
e.head("C　I COMPARATIVI", 25)
e.bridge("Complète avec le comparatif (voir le classement).")
e.ex("B1", "Complète la phrase", "più", "La Lazio a 32 points, de plus que la Roma : più",
     "La Lazio ha ___ punti della Roma. (molti)", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "meno", "Venise a 6 points, de moins que la Lazio : meno",
     "Il Venezia ha ___ punti della Lazio. (pochi)", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "più bella", "più + bella : le plus beau match (subjectif)",
     "Per i tifosi, Atalanta–Inter è la partita ___ della giornata. (bella)", instr="Complète", size=20, gap=8)
e.ex("B2", "Structures de phrases", "meglio", "Le comparatif de bene est irrégulier : meglio",
     "La Lazio gioca bene. → La Lazio gioca ___ (bene).", instr="Complète", size=20, gap=8)
e.head("D　IL PASSATO DELLO SPORT", 25)
e.bridge("Complète avec le passato prossimo.")
e.ex("B1", "Complète la phrase", "ha vinto", "vincere: ha vinto",
     "La Lazio ___ (vincere) 3–0 con il Lecce.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "ha segnato", "segnare: ha segnato",
     "Malen ___ (segnare) quattro gol a Parma.", instr="Complète", size=20, gap=8)
e.ex("B2", "Complète la phrase", "sono arrivati", "arrivare avec essere, pluriel sono arrivati",
     "I tifosi ___ (arrivare) allo stadio alle cinque.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "abbiamo guardato", "guardare avec avere : abbiamo guardato",
     "Noi ___ (guardare) la partita in televisione.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "ha pareggiato", "pareggiare: ha pareggiato",
     "Kessié ___ (pareggiare) al 90' + 1', con il rigore.", instr="Complète", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
