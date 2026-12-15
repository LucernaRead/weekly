# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　CULTURA", "La Lucerna", "A2 → B1　Otello alla Scala　Otello no La Scala")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Otello alla Scala: la Prima del 7 dicembre", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: A2 → B1")
f.para("Lunedì 7 dicembre, alle 18, il Teatro alla Scala apre la stagione 2026/27 con «Otello» di Giuseppe Verdi: è la Prima, la serata più importante dell'anno per il teatro di Milano. Dirige Myung-Whun Chung, al debutto come direttore musicale; la regia è di Damiano Michieletto, alla sua prima Prima.")
f.para("Nel cast: Brian Jagde è Otello, Eleonora Buratto è Desdemona, Luca Salsi è Jago. La diretta è su Rai 1 dalle 17.45 e su Rai Radio 3. E la Scala esce dal teatro: la Prima Diffusa, dal 30 novembre al 7 dicembre, porta l'opera in circa 40 luoghi di Milano; venerdì 4 dicembre c'è stata l'anteprima per gli Under 30.")
f.para("Cinquant'anni fa, il 7 dicembre 1976, la Prima della Scala andò in televisione per la prima volta: lo stesso «Otello», diretto da Carlos Kleiber, con la regia di Franco Zeffirelli. È solo una riga di storia: la notizia è la Prima di quest'anno.")
f.gloss("la Prima · il direttore musicale · la regia · il cast · la diretta.")
f.head("SANTA LUCIA: DUE ITALIE", 25)
f.para("Domenica 13 dicembre è Santa Lucia. A Siracusa, la città della santa, la mattina c'è il pontificale in Cattedrale, alle 10.30; il pomeriggio, dalle 15.00, la grande processione del simulacro d'argento, del 1599, dal Duomo di Ortigia alla basilica di Santa Lucia al Sepolcro. In Sicilia il 13 dicembre non si mangiano pane e pasta: si prepara la cuccìa, grano bollito con ricotta, e a Palermo le arancine.", 23.5)
f.para("Al Nord, invece, Santa Lucia porta i doni ai bambini nella notte tra il 12 e il 13 dicembre: la letterina, il fieno e le carote per l'asinello, i dolci e i regali al mattino. Due Italie, una sola santa: il nome Lucia viene da «lux», la luce.", 23.5)
f.head("TORINO FILM FESTIVAL", 25)
f.para("Il Torino Film Festival, 44ª edizione, ha chiuso mercoledì 2 dicembre. Lungometraggi: miglior film «L'Espèce explosive» di Sarah Arnold; premio speciale della giuria a «Girl in the Night» di Luka Marčetić; migliori interpretazioni a Renate Reinsve e Helene Bjørnebye («Butterfly») e ad Alicia Vikander e Victoria Pedretti («The Last Day»); miglior sceneggiatura «Paradise». Documentari: miglior film «Dream of Another Summer» di Irene Bartolomé; premio speciale a «Les Survivants du Che». Cortometraggi: miglior film ex aequo «Qué tú hace, Sara?» e «Monochrome»; premio speciale a «Madre mía».", 23.5)
f.head("BOOKCITY: IL BILANCIO", 25)
f.para("BookCity Milano, 15ª edizione, si è chiusa domenica 29 novembre al Teatro Franco Parenti, con Samantha Harvey e Paolo Giordano. Il bilancio ufficiale: 537 appuntamenti curati da BookCity con editori, fondazioni e sponsor, più gli eventi della città e delle province. La prossima edizione è dal 22 al 28 novembre 2027.", 23.5)
f.end_report()

# col 3: verdi portrait (260x330 centred) + facts + e tu? (sequential)
ix = COLX[3]
image(p, "verdi.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Giuseppe Verdi (1813–1901): «Otello» è la sua penultima opera, dal dramma di Shakespeare.",
              "Foto: Ferdinand Mulnier — Wikimedia Commons, dominio pubblico")
facts = ["Lunedì 7, ore 18: la Prima della Scala, «Otello» di Verdi.",
         "Venerdì 4: l'anteprima Under 30 della Prima.",
         "Domenica 13: Santa Lucia a Siracusa e al Nord."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "IL PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale opera o quale film hai visto quest'anno? Escreve duas frases em italiano e envia-as à redação."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　E TU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EXERCÍCIOS PÁGINA 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "As respostas estão na página 8 · Encontra o exercício pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lê a página 3 e escolhe a resposta certa.")
e.ex("A2", "Escolha múltipla", "B", "A Prima é na segunda-feira, 7 de dezembro",
     "La Prima della Scala è... A. il 6 dicembre · B. il 7 dicembre · C. l'11 dicembre", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "C", "Otello é uma ópera de Verdi",
     "«Otello» è un'opera di... A. Puccini · B. Rossini · C. Verdi", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "O diretor musical é Myung-Whun Chung",
     "Il direttore musicale è... A. Myung-Whun Chung · B. Damiano Michieletto · C. Brian Jagde", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "Santa Luzia é domingo, 13 de dezembro",
     "Santa Lucia è... A. sabato 12 dicembre · B. domenica 13 dicembre · C. martedì 8 dicembre", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "A próxima BookCity é de 22 a 28 de novembro de 2027",
     "La prossima BookCity è... A. dal 22 al 28 novembre 2027 · B. dal 23 al 29 novembre 2026 · C. dal 16 al 20 febbraio 2027", size=20, gap=8)
e.keep_next(260)  # B head + bridge + word box + first ex must stay in one column
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Completa com palavras do texto.")
e.para("Prima · regia · diretta · cast · processione · bilancio", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completa a frase", "Prima", "A Prima é a noite mais importante do La Scala",
     "La ___ è la serata più importante della Scala.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa a frase", "regia", "A encenação é de Damiano Michieletto",
     "La ___ è di Damiano Michieletto.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "diretta", "Em direto na Rai 1 a partir das 17.45",
     "La ___ è su Rai 1 dalle 17.45.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa a frase", "cast", "No elenco: Jagde, Buratto e Salsi",
     "Nel ___: Jagde, Buratto e Salsi.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "processione", "A procissão sai do Duomo de Ortigia",
     "La ___ parte dal Duomo di Ortigia.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "bilancio", "BookCity em números: 537 eventos organizados",
     "Il ___ di BookCity: 537 appuntamenti curati.", instr="Completa", size=20, gap=8)
e.keep_next(260)  # C head + bridge + first ex must stay in one column
e.head("C　I DUE PASSATI", 25)
e.bridge("Completa com o passato prossimo ou com o imperfetto.")
e.ex("B1", "Completa a frase", "ha aperto", "aprire al passato prossimo: ha aperto",
     "La Scala ___ (aprire) la stagione con «Otello».", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "è andata", "andare al passato prossimo: è andata (la Prima)",
     "Cinquant'anni fa la Prima ___ (andare) in televisione.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "portava", "portare all'imperfetto: portava i doni",
     "Santa Lucia ___ (portare) i doni ai bambini.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "si è chiusa", "chiudersi al passato prossimo: si è chiusa",
     "BookCity ___ (chiudersi) domenica 29 novembre.", instr="Completa", size=20, gap=8)
e.head("D　COSTRUISCI LE FRASI", 25)
e.bridge("Põe as palavras na ordem certa.")
e.ex("B1", "Forma frases", "La Scala apre la stagione con Otello.", "Soggetto + verbo",
     "la Scala / apre / la stagione / con Otello → ___", instr="Forma frases", size=20, gap=8)
e.ex("A2", "Forma frases", "Santa Lucia è domenica 13 dicembre.", "Soggetto + verbo + data",
     "Santa Lucia / è / domenica 13 dicembre → ___", instr="Forma frases", size=20, gap=8)
e.ex("B1", "Forma frases", "La diretta è su Rai 1 dalle 17.45.", "Soggetto + verbo + luogo + ora",
     "la diretta / è / su Rai 1 / dalle 17.45 → ___", instr="Forma frases", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　DESPORTO", "La Lucerna", "LIVELLO B1　Serie A: risultati e classifica　Série A: resultados e classificação")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La 13ª giornata: la Lazio in vetta", 37)
f.byline("Dalla redazione sportiva de La Lucerna　Livello di lettura: B1")
f.para("La 13ª giornata regala gol e spettacolo: otto partite giocate, dal 27 al 29 novembre. La Lazio vince 2–1 a Torino e resta capolista con 35 punti. La Roma vince 4–0 con il Monza, l'Inter vince 4–0 con il Genoa, il Como batte 3–0 la Juventus.")
f.para("Gli altri: Venezia–Bologna 0–0, Frosinone–Parma 3–0, Udinese–Fiorentina 1–0, Sassuolo–Napoli 0–0 — due pareggi senza gol. Lunedì 30 novembre le ultime due: Lecce–Atalanta 1–2 (Elmas e Krstović per l'Atalanta, Berisha per il Lecce) e Cagliari–Milan 0–1, gol di Rabiot all'8'. Il Milan sale a 30 punti, quarto; il Como è quinto con 29.")
f.para("E la 12ª giornata? Si è chiusa lunedì 23 novembre con Monza–Fiorentina 3–0: doppietta di Varela, al 45' su rigore e al 51', e gol di Robinson al 59'. Il Monza sale a 10 punti, la Fiorentina resta a 9.")
f.para("E adesso? La 14ª giornata si gioca dal 4 al 7 dicembre. Domenica 13 dicembre c'è il derby: Lazio–Roma alle 12.30, allo Stadio Olimpico; poi Napoli–Milan alle 20.45. La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista. Venerdì 11 dicembre la 15ª giornata comincia con Udinese–Frosinone, alle 20.45.")
f.para("E in Europa? La 5ª giornata di Champions è stata una festa per le italiane: Como–AEK Atene 1–0, Manchester City–Napoli 2–2, Inter–Stoccarda 2–0, Paris Saint-Germain–Roma 2–2. Il Como è terzo con 12 punti, l'Inter è 12ª con 9, la Roma è 25ª con 5, il Napoli è 28º con 4. La 6ª giornata è l'8 e il 9 dicembre. E in Coppa Italia? Martedì 1º dicembre Inter–Genoa, mercoledì 2 Como–Cremonese, giovedì 3 Juventus–Sassuolo: gara secca, chi vince va ai quarti. Risultati: Inter–Genoa 1–0 (Pavard), Como–Cremonese 0–2 (Fellipe Jack e Berti), Juventus–Sassuolo 2–1 (Douglas Luiz, autogol di Cabal, rigore di Kolo Muani). Inter, Cremonese e Juventus sono ai quarti di finale. Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.")
f.gloss("la capolista · il pareggio · la rimonta · il girone · i rigori.")
f.end_report()

# col 3: nazionale image + classifica + e tu? (sequential)
bx = COLX[3]
image(p, "nazionale1938.jpg", bx, 200, CW, 110)
cy3 = caption(p, bx, 310, CW, "Una vecchia foto della Nazionale italiana: la maglia azzurra non cambia mai.",
              "Foto: Wikimedia Commons — dominio pubblico")
cb = cy3 + 24
p.rect(bx, cb, CW, 470, fill=BOX)
p.text(bx + 22, cb + 40, "LA CLASSIFICA　DOPO 13 GIORNATE", 18.5, "sans", True, OLIVE)
classifica = [
    "1. Lazio — 35 punti",
    "2. Roma — 33 punti",
    "3. Inter — 32 punti",
    "4. Milan — 30 punti",
    "5. Como — 29 punti",
    "6. Frosinone — 23 punti",
    "7. Juventus — 21 punti",
]
yy3 = cb + 78
for t in classifica:
    p.text(bx + 22, yy3 + 21, t, 21, "serif", False, INK)
    yy3 += 44  # 7 rows now: 54.4px steps overflowed the 470 box + note into the E TU? box
p.para(bx + 22, yy3 + 14, "Classifica completa dopo la 13ª giornata: lunedì 30 novembre il Milan ha vinto 1–0 a Cagliari.", 19, "sans", False, GREY, CW - 44, 1.35)
ey3 = cb + 470 + 26
etvous = "E tu? Quale partita guardi domenica 13 dicembre? Escreve duas frases em italiano."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E TU?　E TU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P4 col3 ends", ey3 + eh)

# ---- schedule table (full width, compact) ----
ty = 1140
p.text(MX, ty, "IL PROGRAMMA DELLA 15ª GIORNATA　O PROGRAMA DA 15.ª JORNADA (11–14 DE DEZEMBRO)", 26, "sans", True, OLIVE)
rows = [
    ("VEN 11.12", "Udinese – Frosinone 20.45", ""),
    ("SAB 12.12", "Cagliari – Venezia 15.00", "Lecce – Sassuolo 18.00"),
    ("SAB 12.12", "Como – Bologna 20.45", ""),
    ("DOM 13.12", "Lazio – Roma 12.30", "Inter – Torino 15.00"),
    ("DOM 13.12", "Parma – Fiorentina 18.00", "Napoli – Milan 20.45"),
    ("LUN 14.12", "Atalanta – Genoa 18.30", "Juventus – Monza 20.45"),
]
yy = ty + 16
for i, (d, m1, m2) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 58, fill=BOX if i % 2 == 0 else PAPER)
    p.text(MX + 18, yy + 27, d, 20, "sans", True, OLIVE)
    p.text(MX + 185, yy + 38, m1, 21, "serif", True, INK)
    if m2:
        p.text(MX + 700, yy + 38, m2, 21, "serif", False, INK)
    yy += 58
p.para(MX, yy + 26, "La 15ª giornata si gioca dall'11 al 14 dicembre: il derby Lazio–Roma è domenica 13 dicembre alle 12.30.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EXERCÍCIOS PÁGINA 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "As respostas estão na página 8 · Encontra o exercício pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lê a página 4 e escolhe a resposta certa.")
e.ex("B1", "Escolha múltipla", "B", "A Lazio tem 35 pontos",
     "La Lazio ha... A. 32 punti · B. 35 punti · C. 33 punti", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "Inter–Genoa termina 4–0",
     "Inter–Genoa finisce... A. 4–4 · B. 4–0 · C. 1–5", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "O Como vence 3–0 a Juventus",
     "Como–Juventus finisce... A. 3–0 · B. 0–0 · C. 4–0", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "C", "Monza–Fiorentina termina 3–0, com dois golos de Varela",
     "Monza–Fiorentina finisce... A. 0–0 · B. 1–0 · C. 3–0", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "O dérbi é no domingo, 13 de dezembro, às 12.30",
     "Il derby Lazio–Roma è... A. sabato 12 dicembre · B. domenica 13 dicembre · C. lunedì 14 dicembre", size=20, gap=8)
e.keep_next(520)  # B head must stay with its match_set block
e.head("B　LE PAROLE", 25)
e.match_set("B1", "Associa as palavras",
            ["la capolista", "il rigore", "il pareggio", "la rimonta"],
            ["il gol dal dischetto, dopo un fallo in area",
             "il recupero di una squadra che va sotto",
             "il risultato di parità, 4–4",
             "la prima in classifica, la squadra in vetta"],
            ["d", "a", "c", "b"],
            ["capolista = primeira na classificação (d)", "rigore = golo de penálti (a)", "pareggio = um empate (c)", "rimonta = uma reviravolta (b)"],
            instr="Associa palavras")
e.head("C　I COMPARATIVI", 25)
e.bridge("Completa com o comparativo (olha para a classificação).")
e.ex("B1", "Completa a frase", "più", "A Lazio (35) tem mais pontos do que a Roma (33)",
     "La Lazio ha ___ punti della Roma. (molti)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "meno", "A Juventus (21) tem menos pontos do que o Como (29)",
     "La Juventus ha ___ punti del Como. (pochi)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "più bella", "Como–Juventus é o melhor jogo da jornada",
     "Per i tifosi, Como–Juventus è la partita ___ della giornata. (bella)", instr="Completa", size=20, gap=8)
e.ex("B2", "Completa a frase", "meglio", "bene: o comparativo irregular é meglio",
     "La Lazio gioca bene. → La Lazio gioca ___ (bene).", instr="Completa", size=20, gap=8)
e.head("D　IL PASSATO DELLO SPORT", 25)
e.bridge("Completa com o passato prossimo.")
e.ex("B1", "Completa a frase", "ha vinto", "vincere: la Lazio ha vinto 2–1 a Torino",
     "La Lazio ___ (vincere) 2–1 a Torino.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "ha segnato", "segnare: Varela ha segnato due gol",
     "Varela ___ (segnare) due gol contro la Fiorentina.", instr="Completa", size=20, gap=8)
e.ex("B2", "Completa a frase", "sono arrivati", "arrivare con essere, plurale: sono arrivati",
     "I tifosi ___ (arrivare) allo stadio alle cinque.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "abbiamo guardato", "guardare con avere: abbiamo guardato",
     "Noi ___ (guardare) la partita in televisione.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "ha pareggiato", "pareggiare: il Napoli ha pareggiato 2–2 a Manchester",
     "Il Napoli ___ (pareggiare) 2–2 a Manchester.", instr="Completa", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
