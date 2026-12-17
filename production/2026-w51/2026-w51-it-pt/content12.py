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
p.text(MX, 92, "VOL. 8　OTTAVA EDIZIONE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "OGNI SETTIMANA IN ITALIANO　TODA SEMANA EM ITALIANO", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SETTIMANA DAL 14 AL 20 DICEMBRE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANÁRIO ITALIANO　VOL.8　CINEMA　SANREMO　NATAL", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "IL GIORNALE SETTIMANALE PER IMPARARE — L'ITALIA VERA, IN ITALIANO, DALL'ITALIA", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "MERCOLEDÌ 16 DICEMBRE: DUE FILM, UN SOLO GIORNO!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Dune – Parte Tre e Avengers: Doomsday escono lo stesso giorno, in Italia due giorni prima degli Stati Uniti.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Il Dunesday", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "In Italia il 16 dicembre · negli USA il 18", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "LA NOTIZIA　A NOTÍCIA", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Mercoledì al cinema: Dune e Avengers lo stesso giorno", 44, "serif", True, INK, 1388, 1.2)
p.text(MX, hy + 28, "Dalla redazione de La Lucerna　Livello di lettura: A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Mercoledì 16 dicembre, in Italia, escono lo stesso giorno due film attesissimi: «Dune – Parte Tre», il terzo capitolo di Denis Villeneuve, e «Avengers: Doomsday», il nuovo film Marvel. Negli Stati Uniti i due film arrivano venerdì 18 dicembre: l'Italia li vede due giorni prima.")
f.para("Online lo scontro è già diventato il «Dunesday»: come «Barbenheimer» nel 2023, quando «Barbie» e «Oppenheimer» uscirono lo stesso giorno, anche stavolta il pubblico deve scegliere — o vedere tutti e due. «Dune» chiude la trilogia sul pianeta Arrakis, un mondo di sabbia; «Avengers» apre una nuova storia dei supereroi Marvel.")
f.para("E in Italia? Giovedì 17 dicembre arriva anche «Nella gioia e nel dolore», il nuovo film di Ferzan Özpetek: la controproposta italiana d'autore, il giorno dopo il grande duello. E i cinema italiani? La settimana scorsa in testa c'era «Succederà questa notte» di Nanni Moretti: ne parliamo a pagina 3.")
f.para("E poi? Venerdì 11 dicembre «Sarà Sanremo» ha svelato i 25 Big di Sanremo 2027; sabato 19 dicembre c'è la finale di «Ballando con le Stelle» e Roma–Juventus alle 20.45. Benvenuti in una settimana di cinema, musica e calcio!")
f.bridge("Nota — il Dunesday: o dia em que saem Dune e Avengers juntos. Il blockbuster: o filme de grande sucesso, com um grande orçamento.")
f.head("I DUE FILM", 25)
f.para("«Dune – Parte Tre» chiude la trilogia di Villeneuve, dal romanzo di Frank Herbert. «Avengers: Doomsday» è il nuovo capitolo Marvel: gli eroi tornano al cinema dopo anni. Quale vedrete per primo? La redazione vi racconta tutti e due a pagina 3.", 23.5)
f.box("LA SETTIMANA IN CIFRE", [
    ("16 — dicembre: il giorno del Dunesday, in Italia", "serif", False, INK, 20.5, 1.35),
    ("18 — dicembre: i due film escono negli Stati Uniti", "serif", False, INK, 20.5, 1.35),
    ("25 — i Big di Sanremo 2027, svelati venerdì 11 dicembre", "serif", False, INK, 20.5, 1.35),
    ("20.45 — sabato 19 dicembre: Roma–Juventus, il big match", "serif", False, INK, 20.5, 1.35),
], tsize=17.5)
f.head("ADESSO TU　AGORA TU", 25)
f.ex("A2", "Completa a frase", "16", "O Dunesday em Itália é a 16 de dezembro",
     "Il Dunesday in Italia è il ___ dicembre.", size=20, gap=7)
f.ex("A2", "Completa a frase", "Dunesday", "O confronto Dune–Avengers chama-se Dunesday",
     "Lo scontro tra Dune e Avengers si chiama ___.", size=20, gap=7)
f.ex("A2", "Completa a frase", "Villeneuve", "Dune é de Denis Villeneuve",
     "«Dune – Parte Tre» è di Denis ___.", size=20, gap=7)
f.ex("A2", "Completa a frase", "dicembre", "Os dois filmes saem em dezembro",
     "I due film escono a ___.", size=20, gap=7)
f.ex("A2", "Completa a frase", "18", "Nos Estados Unidos os dois filmes saem a 18 de dezembro",
     "Negli Stati Uniti i due film escono il ___ dicembre.", size=20, gap=7)
f.ex("B1", "Completa a frase", "17", "O filme de Özpetek sai a 17 de dezembro",
     "Il film di Özpetek esce il ___ dicembre.", size=20, gap=7)
f.end_report()

# ---- la settimana (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "LA SETTIMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "GIORNO PER GIORNO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "O que acontece, dia a dia", 19, "sans", False, GREY)
sett = [
    "LUN 14 — Serie A: Atalanta–Genoa, Juventus–Monza; si chiude la 15ª giornata.",
    "MAR 15 — Coppa Italia: Bologna–Palermo, ore 21.00.",
    "MER 16 — Il Dunesday: Dune e Avengers al cinema; saldo IMU.",
    "GIO 17 — «Nella gioia e nel dolore» di Özpetek al cinema.",
    "VEN 18 — Sciopero dell'autotrasporto merci; Lecce–Inter, ore 20.45.",
    "SAB 19 — Finale di «Ballando con le Stelle»; Roma–Juventus, ore 20.45.",
    "DOM 20 — Atalanta–Napoli, ore 20.45; quarta domenica di Avvento.",
]  # 7 items: one per day of the issue week.
byy = gy + 148
for t in sett:
    byy = p.para(gx + 22, byy + 12, t, 19, "serif", False, INK, gw - 44, 1.36) + 2
byy = p.para(gx + 22, byy + 12, "Date e orari possono cambiare.", 18.5, "sans", False, GREY, gw - 44, 1.36) + 4
print("P1 settimana ends", byy)

# ---- sommario (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "IN QUESTO NUMERO", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Caro Natale: 17,8 miliardi", "A2"),
    ("Pag. 3", "Sanremo 2027: il cast", "A2→B1"),
    ("Pag. 4", "Serie A: la 14ª giornata", "B1"),
    ("Pag. 5", "Alex Fontana vince X Factor", "B1"),
    ("Pag. 6", "La manovra e il caro bollette", "B2"),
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
y2 = p.para(gx, my + 76, "« il Dunesday » : il giorno in cui Dune e Avengers escono insieme al cinema.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "In Italia è mercoledì 16 dicembre; negli Stati Uniti è venerdì 18 dicembre.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1864, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "dune.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Le dune del deserto: «Dune – Parte Tre» racconta il pianeta Arrakis, un mondo di sabbia.",
        "Foto: Joe Mania — Wikimedia Commons, CC0")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-cinema17")
f2.head("IL CINEMA DEL 17", 25)
f2.para("Giovedì 17 dicembre esce «Nella gioia e nel dolore» di Ferzan Özpetek: la storia di Adriana Parigi, una diva del cinema, tra amici, un matrimonio cambiato negli anni e un amore nascosto.", 22.5)
f2.para("Il consiglio: mercoledì il Dunesday, giovedì Özpetek!", 22.5)
f2.end_report()
# col 3 IN BREVE
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN BREVE　EM RESUMO", 24, "sans", True, OLIVE)
brefs = [
    ("SANREMO", "«Sarà Sanremo» é na sexta-feira, 11 de dezembro: 25 Big e um vencedor. (Página 3)"),
    ("MANOVRA", "O fecho na comissão é esperado até 16 de dezembro. (Página 6)"),
    ("SERIE A", "O dérbi é no domingo, 13 de dezembro; Roma–Juventus no sábado, 19. (Página 4)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.30) + 8

# ---- quiz lampo ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ LAMPO　QUIZ RELÂMPAGO", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lê a primeira página e escolhe a resposta certa　Respostas na página 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Escolha múltipla", "B", "O Dunesday em Itália é na quarta-feira, 16 de dezembro",
      "Il Dunesday in Italia è... A. lunedì · B. mercoledì · C. sabato", size=21)
qf.ex("A2", "Escolha múltipla", "B", "Nos Estados Unidos os dois filmes saem a 18 de dezembro",
      "Negli Stati Uniti i due film escono... A. il 16 dicembre · B. il 18 dicembre · C. il 20 dicembre", size=21)
qf.ex("A2", "Escolha múltipla", "A", "O filme de Özpetek sai na quinta-feira, 17 de dezembro",
      "Il film di Özpetek esce... A. giovedì 17 dicembre · B. mercoledì 16 dicembre · C. venerdì 18 dicembre", size=21)
qf.ex("A2", "Escolha múltipla", "A", "Roma–Juventus é no sábado, 19 de dezembro, às 20.45",
      "Roma–Juventus è... A. sabato 19 dicembre · B. domenica 20 dicembre · C. venerdì 18 dicembre", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-prima.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VITA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VITA　VIDA QUOTIDIANA", "La Lucerna", "LIVELLO A2　Caro Natale　Querido Natal")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Caro Natale: la spesa sale a 17,8 miliardi", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: A2")
f.para("Il Natale 2026 costa di più: secondo il rapporto «Caro Natale» di Facile.it e Consumerismo No Profit, gli italiani spenderanno 17,8 miliardi di euro, l'8,4% in più del 2025. I regali valgono 9,2 miliardi, con una media di 216 euro a persona, il 6% in più; ma un intervistato su quattro dice che il suo budget è più basso dell'anno scorso.")
f.para("E a tavola? I pranzi e i cenoni tra la Vigilia e Natale costano in media 74 euro a testa, il 17% in più: patate +10,4%, carne bovina +5,7%, pesce +3,3%, agrumi +2,4%. Il panettone classico confezionato costa tra 5,49 e 13,99 euro al chilo. E il riscaldamento pesa di più: +26% per una famiglia tipo.")
f.para("E la tredicesima? Le tredicesime di dicembre valgono circa 57,4 miliardi di euro netti, ma la tredicesima detassata, a lungo promessa, non è rientrata nella manovra: ne parliamo a pagina 6. Intanto i mercatini sono aperti in tutta Italia: a Milano il Mercatino in Duomo, con 78 baite, resta aperto fino al 6 gennaio, tutti i giorni dalle 9 alle 21.")
f.para("E le scadenze? Mercoledì 16 dicembre scade il saldo IMU 2026, la seconda rata dell'imposta sulla casa: riguarda seconde case, negozi e uffici, non l'abitazione principale. E venerdì 18 dicembre c'è lo sciopero di 24 ore dell'autotrasporto merci: possibili ritardi nelle consegne natalizie. Ma dal 17–18 dicembre scatta la tregua di Natale: niente scioperi nei trasporti passeggeri fino al 7 gennaio.")
f.head("E LA SETTIMANA SCORSA?", 25)
f.para("La settimana scorsa si è chiusa con la 14ª giornata: Lazio–Atalanta 2–2, Frosinone–Inter 4–4, Juventus–Udinese 4–0. La Lazio resta capolista con 36 punti. E domenica 6 dicembre Andrea Kimi Antonelli ha chiuso la stagione di Formula 1 con il terzo posto ad Abu Dhabi: è campione del mondo. I risultati sono a pagina 4.", 23.5)
f.para("Mercoledì 16 dicembre è anche il giorno del Dunesday: ne parliamo a pagina 1.", 23.5)
f.bridge("Nota — la tredicesima: a mensalidade extra que chega em dezembro. O saldo IMU: a segunda prestação do imposto sobre a casa.")
f.box("LA FRASE PER RICORDARE", [
    ("«Caro Natale!» Quando tutto costa di più, si dice così: il Natale è caro, quest'anno.", "serif", False, INK, 21.5, 1.4),
], tsize=21.5)
f.gloss("la tredicesima · il saldo · la baita · il cenone · la tregua.")
f.end_report()

# col 3: mercatino image + facts + e tu? (sequential)
ix = COLX[3]
image(p, "mercatino.jpg", ix, 200, CW, 270)
cy3 = caption(p, ix, 470, CW, "Carl Wenzel Zajicek, «Mercatino di Natale ad Am Hof, Vienna» (1908): i mercatini sono una tradizione antica.",
              "Foto: Carl Wenzel Zajicek — Wikimedia Commons, dominio pubblico")
facts = ["17,8 miliardi: la spesa di Natale 2026, +8,4% sul 2025.",
         "16 dicembre: scade il saldo IMU 2026.",
         "18 dicembre: sciopero dell'autotrasporto merci, 24 ore."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LO SAPEVI?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quanto spendi per i regali di Natale? Escreve duas frases em italiano e envia-as à redação: as melhores saem no VOL.9 (página 7, «Lettere dei lettori»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　E TU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

# ---- Tregua wide box ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "LA TREGUA DI NATALE: PERCHÉ I TRENI NON SI FERMANO", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Dal 17–18 dicembre al 7 gennaio", 20, "sans", False, GREY, anchor="end")
p.para(MX, dy + 72, "In Italia, a Natale, i trasporti passeggeri non possono fermarsi: è la tregua natalizia, prevista dalla legge 146 del 1990. Dal 17 dicembre per bus, metro e taxi e dal 18 dicembre per treni, aerei e strade, gli scioperi sono vietati fino a giovedì 7 gennaio 2027. I viaggi delle feste sono, di solito, al sicuro.", 22.5, "serif", False, INK, RIGHT - MX, 1.45)
p.para(MX, dy + 196, "Attenzione: lo sciopero di venerdì 18 dicembre riguarda solo l'autotrasporto merci, non i treni né gli autobus. Le merci possono arrivare in ritardo, ma i passeggeri viaggiano. E dal 15 al 19 dicembre è previsto anche il blocco delle prestazioni straordinarie nei servizi essenziali.", 21, "serif", False, INK, RIGHT - MX, 1.45)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EXERCÍCIOS PÁGINA 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "As respostas estão na página 8 · Encontra o exercício pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　CHE COSA SERVE?", 25)
e.bridge("Completa as frases com palavras do texto.")
e.ex("A2", "Completa a frase", "17,8", "A despesa de Natal de 2026 é de 17,8 mil milhões de euros",
     "La spesa di Natale 2026 è ___ miliardi di euro.", instr="Completa a frase", size=20, gap=8)
e.ex("A2", "Completa a frase", "216", "A despesa média com prendas é de 216 euros por pessoa",
     "La spesa media per i regali è ___ euro a persona.", instr="Completa a frase", size=20, gap=8)
e.ex("A2", "Completa a frase", "74", "As ceias custam em média 74 euros por pessoa",
     "I cenoni costano in media ___ euro a testa.", instr="Completa a frase", size=20, gap=8)
e.ex("A2", "Completa a frase", "16", "O saldo do IMU vence a 16 de dezembro",
     "Il saldo IMU scade il ___ dicembre.", instr="Completa a frase", size=20, gap=8)
e.ex("A2", "Completa a frase", "18", "A greve do transporte rodoviário é a 18 de dezembro",
     "Lo sciopero dell'autotrasporto è il ___ dicembre.", instr="Completa a frase", size=20, gap=8)
e.keep_next(200)  # B head + bridge + first ex must stay in one column (no orphan head at a column foot)
e.head("B　IL PRESENTE", 25)
e.bridge("Completa com o verbo no presente.")
e.ex("A2", "Completa a frase", "spendiamo", "spendere: noi spendiamo 216 euro per i regali",
     "Noi ___ (spendere) 216 euro per i regali.", instr="Completa a frase", size=20, gap=8)
e.ex("A2", "Completa a frase", "costa", "costare: il panettone costa tra 5,49 e 13,99 euro",
     "Il panettone ___ (costare) tra 5,49 e 13,99 euro al chilo.", instr="Completa a frase", size=20, gap=8)
e.ex("A2", "Completa a frase", "apre", "aprire: il mercatino apre alle 9",
     "Il Mercatino in Duomo ___ (aprire) alle 9.", instr="Completa a frase", size=20, gap=8)
e.ex("A2", "Completa a frase", "arrivano", "arrivare: le consegne arrivano in ritardo",
     "Le consegne ___ (arrivare) in ritardo venerdì 18 dicembre.", instr="Completa a frase", size=20, gap=8)
e.ex("A2", "Completa a frase", "comincia", "cominciare: la tregua comincia il 17 dicembre",
     "La tregua di Natale ___ (cominciare) il 17 dicembre.", instr="Completa a frase", size=20, gap=8)
e.keep_next(200)  # C head + bridge + first ex must stay in one column
e.head("C　COMPRENSIONE", 25)
e.bridge("Lê a página 2 e escolhe a resposta certa.")
e.ex("A2", "Escolha múltipla", "B", "O saldo do IMU diz respeito às segundas habitações",
     "Il saldo IMU riguarda... A. l'abitazione principale · B. le seconde case · C. le scuole", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "A", "A trégua proíbe as greves nos transportes de passageiros",
     "La tregua di Natale vieta... A. gli scioperi dei passeggeri · B. i mercatini · C. i regali", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "O Mercatino do Duomo fecha a 6 de janeiro",
     "Il Mercatino in Duomo chiude... A. il 20 dicembre · B. il 6 gennaio · C. il 25 dicembre", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "O aquecimento custa mais 26%",
     "Il riscaldamento costa... A. il 26% in più · B. il 26% in meno · C. uguale all'anno scorso", size=20, gap=8)
e.keep_next(520)  # D head must stay with its match_set block
e.head("D　LE PAROLE DEL NATALE", 22)
e.match_set("A2", "Associa as palavras",
            ["la tredicesima", "il saldo", "la baita", "la tregua"],
            ["la casetta di legno del mercatino",
             "la mensilità in più che arriva a dicembre",
             "il divieto di sciopero per le feste",
             "la seconda rata di un'imposta"],
            ["b", "d", "a", "c"],
            ["tredicesima = a mensalidade extra (b)", "saldo = a segunda prestação (d)", "baita = a casinha de madeira (a)", "tregua = a proibição de greve (c)"],
            instr="Associa palavras")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vita.svg")
print("P2 saved, exercises so far:", len(REG))
