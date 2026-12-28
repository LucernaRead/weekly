# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　КУЛЬТУРА", "La Lucerna", "A2 → B1　Natale al cinema e presepi　Рождество в кино и вертепы")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Natale al cinema: tre film il 25 dicembre", 37)
f.byline("Dalla redazione de La Lucerna　Livello: A2 → B1")
f.para("Venerdì 25 dicembre, il giorno di Natale, nelle sale italiane arrivano tre film nuovi. Due sono commedie italiane: «Bentornati al Sud» di Luca Miniero, con Claudio Bisio e Alessandro Siani, e «Salute!» di Riccardo Milani, con Antonio Albanese e Virginia Raffaele. Il terzo è «Jumanji: Open World» di Jake Kasdan, per tutta la famiglia.")
f.para("Ma la battaglia vera è con i giganti della settimana scorsa: mercoledì 16 dicembre sono usciti insieme «Dune – Parte Tre» e «Avengers: Doomsday», il Dunesday, e giovedì 17 «Nella gioia e nel dolore» di Ferzan Özpetek. Il duello al botteghino lo ha vinto «Avengers: Doomsday», e di molto: il bilancio dei primi giorni, con presenze e incassi, è qui sotto.")
f.para("E Sanremo? Venerdì 11 dicembre, a «Sarà Sanremo», Stefano De Martino ha svelato i 23 Big del Festival 2027, dal 16 al 20 febbraio all'Ariston. Tra i Giovani hanno vinto in due, a pari merito: Primogenito e Santamarea. Così i Campioni di Sanremo 2027 sono 25, non 24: una sorpresa che nessuno aspettava.")
f.para("E i presepi viventi? A Greccio, dove san Francesco fece il primo presepe nel 1223, le rappresentazioni sono anche la sera del 24 e il 26 e 27 dicembre. A Matera, nei Sassi, il presepe vivente ha più di 200 figuranti e un percorso di un chilometro e mezzo: appuntamento il 26 e il 27 dicembre, con prenotazione.")
f.gloss("il botteghino · le presenze · a pari merito · il figurante · la prenotazione.")
f.head("IL BILANCIO: VINCE DOOMSDAY", 25)
f.para("Nei primi cinque giorni, dal 16 al 20 dicembre, «Avengers: Doomsday» ha incassato 15.925.870 euro con 1.775.708 presenze; «Dune – Parte Tre» 3.074.509 euro con 337.086 presenze (dati Cinetel).", 23.5)
f.head("ROMA A NATALE", 25)
f.para("A Roma, giovedì 24 dicembre alle 22, papa Leone XIV celebra la messa della notte a San Pietro; venerdì 25 alle 10 la messa di Natale e alle 12, dalla loggia centrale, la benedizione Urbi et Orbi, «alla città e al mondo». Domenica 27, a mezzogiorno, l'Angelus.", 23.5)
f.para("E a Gubbio? Sulla montagna sopra la città brilla l'albero di luci più grande: acceso il 7 dicembre, resta fino all'Epifania.", 23.5)
f.head("IL CONSIGLIO", 25)
f.para("Il 25 dicembre: pranzo in famiglia, poi una commedia italiana al cinema. Il 26: avanzi, parenti e un presepe vivente. Buon Natale!", 23.5)
f.head("E LA MUSICA DI NATALE?", 25)
f.para("A Natale la musica è ovunque: nelle chiese, nei mercatini, nelle case. E a febbraio, a Sanremo, canteranno anche Primogenito con «Una carezza a mano chiusa» e Santamarea con «Chiamami temporale»: i titoli delle loro canzoni per il Festival. Tra i 23 Big ci sono anche Salmo, Emma, Loredana Berté, Annalisa, Tananai, Ghali e Achille Lauro.", 23.5)
f.para("Intanto, per chi resta a casa, il Natale in televisione è una tradizione: film per tutta la famiglia il pomeriggio del 25, e la sera una commedia italiana. La scelta, quest'anno, è davvero difficile: cinema o divano?", 23.5)
f.end_report()

ix = COLX[3]
image(p, "mina1960.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Мина на фестивале в Санремо в 1960 году: в 2027 году Campioni будет 25.",
              "Фото: автор неизвестен — Wikimedia Commons, общественное достояние")
facts = ["Venerdì 25 dicembre: tre film nuovi al cinema.",
         "Sanremo 2027: 25 Campioni, dal 16 al 20 febbraio.",
         "26 e 27 dicembre: presepe vivente a Matera."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "IL PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale film guardi a Natale? Напишите два предложения по-итальянски и отправьте их в редакцию."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　А ВЫ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P3 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　УПРАЖНЕНИЯ СТР. 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на странице 8 · Ищите упражнение по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Прочитайте страницу 3 и выберите правильный ответ.")
e.ex("A2", "Выберите ответ", "B", "Три новых фильма выходят 25 декабря",
     "I tre film nuovi escono... A. il 16 dicembre · B. il 25 dicembre · C. il 27 dicembre", size=20, gap=8)
e.ex("A2", "Выберите ответ", "C", "Campioni на Санремо-2027 — 25",
     "I Campioni di Sanremo 2027 sono... A. 23 · B. 24 · C. 25", size=20, gap=8)
e.ex("B1", "Выберите ответ", "B", "Среди Giovani победили Primogenito и Santamarea",
     "Tra i Giovani hanno vinto... A. Florinda e Petit · B. Primogenito e Santamarea · C. Lens e Nausica", size=20, gap=8)
e.ex("A2", "Выберите ответ", "A", "Живой вертеп в Матере — 26 и 27 декабря",
     "Il presepe vivente di Matera è... A. il 26 e 27 dicembre · B. il 24 dicembre · C. il 6 gennaio", size=20, gap=8)
e.ex("B1", "Выберите ответ", "C", "«Salute!» снял Riccardo Milani",
     "«Salute!» è un film di... A. Luca Miniero · B. Jake Kasdan · C. Riccardo Milani", size=20, gap=8)
e.keep_next(260)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Дополните словами из текста. Внимание: некоторые слова — во множественном числе.")
e.para("botteghino · figurante · prenotazione · presenze · Campione · loggia", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Дополните предложение", "botteghino", "botteghino = там продают билеты",
     "Chi ha vinto al ___? Lo scopriremo con i numeri.", instr="Дополните", size=20, gap=8)
e.ex("A2", "Дополните предложение", "figuranti", "figuranti = люди в живом вертепе",
     "A Matera ci sono più di 200 ___ nel presepe vivente.", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "prenotazione", "С prenotazione вы бронируете место",
     "Per Matera serve la ___ del posto.", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "presenze", "presenze = зрители в зале",
     "Il bilancio del Dunesday conta ___ e incassi.", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "Campioni", "Campioni на Санремо-2027 — 25",
     "I ___ di Sanremo 2027 sono 25.", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "loggia", "Благословение — с центральной лоджии",
     "La benedizione Urbi et Orbi è dalla ___ centrale di San Pietro.", instr="Дополните", size=20, gap=8)
e.keep_next(260)
e.head("C　I DUE PASSATI", 25)
e.bridge("Дополните passato prossimo.")
e.ex("B1", "Дополните предложение", "sono usciti", "uscire con essere, plurale: sono usciti",
     "Dune e Avengers ___ (uscire) il 16 dicembre.", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "ha svelato", "svelare con avere: ha svelato i 23 Big",
     "De Martino ___ (svelare) i 23 Big l'11 dicembre.", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "hanno vinto", "vincere al passato prossimo: hanno vinto in due",
     "Primogenito e Santamarea ___ (vincere) tra i Giovani.", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "è stato", "essere al passato prossimo: è stato acceso il 7 dicembre",
     "L'albero di Gubbio ___ (essere) acceso il 7 dicembre.", instr="Дополните", size=20, gap=8)
e.keep_next(430)
e.head("D　COSTRUISCI LE FRASI", 25)
e.bridge("Поставьте слова в правильном порядке.")
e.ex("B1", "Составьте предложения", "Tre film nuovi escono il 25 dicembre.", "Подлежащее + глагол",
     "tre film nuovi / escono / il 25 dicembre → ___", instr="Составьте предложения", size=20, gap=8)
e.ex("A2", "Составьте предложения", "I Campioni di Sanremo sono 25.", "Подлежащее + глагол",
     "i Campioni di Sanremo / sono / 25 → ___", instr="Составьте предложения", size=20, gap=8)
e.ex("B1", "Составьте предложения", "Il presepe di Matera ha più di 200 figuranti.", "Подлежащее + глагол",
     "il presepe di Matera / ha / più di 200 figuranti → ___", instr="Составьте предложения", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　СПОРТ", "La Lucerna", "LIVELLO B1　Finale, sci e Santo Stefano　Финал, лыжи и Святой Стефан")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Una finale, due notti di sci, niente calcio il 26", 37)
f.byline("Dalla redazione sportiva de La Lucerna　Livello: B1")
f.para("La settimana di Natale comincia con la Lazio prima e imbattuta: domenica 13 dicembre ha vinto il derby con la Roma 2–1, con gol di Noslin e Zaccagni su rigore, e ha 39 punti. L'Inter, seconda con 34, ha pareggiato 3–3 con il Torino: due gol di Lautaro, ma non sono bastati. Martedì 22, a San Siro, le due squadre si sono ritrovate per la Supercoppa, vinta dalla Lazio 2–1.")
f.para("Gli altri risultati della 15ª giornata: Udinese–Frosinone 2–3, Cagliari–Venezia 0–0, Lecce–Sassuolo 0–1, Como–Bologna 2–1, Parma–Fiorentina 1–0, Napoli–Milan 1–1. Lunedì 14, a chiudere la giornata, l'Atalanta ha battuto il Genoa 3–0 e il Monza ha vinto 2–1 in casa della Juventus, rimasta settima a 24 punti. La 16ª giornata, dal 18 al 20 dicembre, ha chiuso l'anno del campionato: Lazio travolgente a Frosinone (6–2) e prima a 42 punti, Inter seconda a 37 dopo il 5–1 a Lecce, Milan fermato 1–1 dal Como e Juventus vittoriosa 3–0 a Roma.")
f.para("E l'Europa? In Champions League, l'8 e il 9 dicembre, il Napoli ha battuto il Club Brugge 2–1, la Roma ha pareggiato 0–0 con lo Sporting, il Como 0–0 con il Betis; l'Inter ha perso 2–1 a Dortmund, con un gol al 95'. La Champions riprende a gennaio.")
f.para("E lo sci? Lunedì 21 dicembre, in Alta Badia, sulla Gran Risa, si è corso il primo slalom in notturna della sua storia: ha vinto lo svizzero Loïc Meillard in 1’42”65, davanti a Noël e Hallberg; Alex Vinatzer, unico azzurro in classifica, ventesimo. Mercoledì 23, a Madonna di Campiglio, la 3Tre è andata al francese Paco Rassat (1’40”47), davanti a Pinheiro Braathen e Nef; migliore italiano Alessandro Pizio, quindicesimo, con Vinatzer diciannovesimo.")
f.para("E Santo Stefano? Sabato 26 dicembre la Serie A di calcio è in pausa, ma lo sport non si ferma: la SuperLega di pallavolo gioca cinque partite, e la Serie A di basket ricomincia. Domenica 27, alle 18, il derby di pallavolo Milano–Monza. In Italia, il 26 dicembre, il pallone è quello della pallavolo.")
f.gloss("imbattuta · la manche · in notturna · la pausa · il derby.")
f.end_report()

bx = COLX[3]
image(p, "stadio.jpg", bx, 200, CW, 110)
cy3 = caption(p, bx, 310, CW, "Олимпийский стадион в Риме: здесь «Лацио» выиграл дерби 2–1 13 декабря.",
              "Фото: Wikimedia Commons — общественное достояние")
cb = cy3 + 24
p.rect(bx, cb, CW, 470, fill=BOX)
p.text(bx + 22, cb + 40, "LA CLASSIFICA DOPO LE PARTITE", 18.5, "sans", True, OLIVE)
p.text(bx + 22, cb + 66, "DI DOMENICA 13 DICEMBRE", 18.5, "sans", True, OLIVE)
classifica = [
    "1. Lazio — 39 punti",
    "2. Inter — 34 punti",
    "3. Milan — 34 punti",
    "4. Roma — 33 punti",
    "5. Como — 32 punti",
    "6. Frosinone — 27 punti",
    "7. Juventus — 24 punti*",
]
yy3 = cb + 96
for t in classifica:
    p.text(bx + 22, yy3 + 21, t, 21, "serif", False, INK)
    yy3 += 40
p.para(bx + 22, yy3 + 14, "*Juventus settima a 24 punti: lunedì 14 dicembre ha perso in casa 1–2 con il Monza.", 19, "sans", False, GREY, CW - 44, 1.35)
ey3 = cb + 470 + 26
etvous = "E tu? La finale di martedì 22 l'ha vinta la Lazio: eri per l'Inter o per la Lazio? Напишите два предложения по-итальянски."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E TU?　А ВЫ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P4 col3 ends", ey3 + eh)

ty = max(1140, f.y + 36)  # below P4 gloss box (clamped at bottom=1080)
p.text(MX, ty, "IL PROGRAMMA DELLA SETTIMANA DI NATALE　РАСПИСАНИЕ РОЖДЕСТВЕНСКОЙ НЕДЕЛИ", 26, "sans", True, OLIVE)
rows = [
    ("LUN 21.12", "Sci, Alta Badia: slalom in notturna 17.45 / 21.00", ""),
    ("MAR 22.12", "Supercoppa: Inter – Lazio, San Siro 21.00", ""),
    ("MER 23.12", "Sci, Madonna di Campiglio: 3Tre 17.45 / 21.00", ""),
    ("SAB 26.12", "Pallavolo SuperLega: cinque partite", "Basket Serie A: si ricomincia"),
    ("DOM 27.12", "Pallavolo: Milano – Monza 18.00", "Basket: 13ª giornata"),
    ("SAB 02.01", "Serie A di calcio: riprende la 17ª giornata", ""),
]
yy = ty + 16
for i, (d, m1, m2) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 50, fill=BOX if i % 2 == 0 else PAPER)
    p.text(MX + 18, yy + 25, d, 20, "sans", True, OLIVE)
    p.text(MX + 185, yy + 34, m1, 21, "serif", True, INK)
    if m2:
        p.text(MX + 1050, yy + 34, m2, 21, "serif", False, INK)
    yy += 50
p.para(MX, yy + 26, "Niente calcio a Santo Stefano: il campionato riprende sabato 2 gennaio, dopo la sosta natalizia.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = max(1580, yy + 72)  # exercises follow the table's actual end
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　УПРАЖНЕНИЯ СТР. 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на странице 8 · Ищите упражнение по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Прочитайте страницу 4 и выберите правильный ответ.")
e.ex("B1", "Выберите ответ", "B", "У «Лацио» 39 очков",
     "La Lazio ha... A. 34 punti · B. 39 punti · C. 33 punti", size=20, gap=8)
e.ex("B1", "Выберите ответ", "B", "«Лацио» — «Рома» заканчивается 2–1",
     "Il derby Lazio–Roma finisce... A. 0–0 · B. 2–1 · C. 3–3", size=20, gap=8)
e.ex("B1", "Выберите ответ", "A", "«Интер» — «Торино» заканчивается 3–3",
     "Inter–Torino finisce... A. 3–3 · B. 2–1 · C. 1–1", size=20, gap=8)
e.ex("B1", "Выберите ответ", "B", "3Tre — в среду, 23 декабря",
     "La 3Tre di Campiglio è... A. lunedì 21 dicembre · B. mercoledì 23 dicembre · C. sabato 26 dicembre", size=20, gap=8)
e.ex("B1", "Выберите ответ", "A", "26 декабря играют в волейбол и баскетбол",
     "A Santo Stefano in Italia si gioca a... A. pallavolo e basket · B. calcio di Serie A · C. tennis", size=20, gap=8)
e.keep_next(520)
e.head("B　LE PAROLE", 25)
e.match_set("B1", "Соотнесите слова",
            ["imbattuta", "la manche", "in notturna", "la sosta"],
            ["одна из двух попыток в слаломе",
             "команда, которая никогда не проигрывала",
             "пауза в чемпионате",
             "вечером, при свете на трассе"],
            ["b", "a", "d", "c"],
            ["imbattuta = никогда не проигрывала (b)", "manche = одна попытка в слаломе (a)",
             "in notturna = вечером при свете (d)", "sosta = пауза в чемпионате (c)"],
            instr="Соотнесите слова и определения")
e.head("C　I COMPARATIVI", 25)
e.bridge("Дополните сравнительной степенью (смотрите таблицу).")
e.ex("B1", "Дополните предложение", "più", "У «Лацио» (39) больше очков, чем у «Интера» (34)",
     "La Lazio ha ___ punti dell'Inter. (molti)", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "meno", "У «Ромы» (33) меньше очков, чем у «Милана» (34)",
     "La Roma ha ___ punti del Milan. (pochi)", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "più bella", "Финал — самый красивый матч недели",
     "Per i tifosi, la finale è la partita ___ della settimana. (bella)", instr="Дополните", size=20, gap=8)
e.ex("B2", "Дополните предложение", "meglio", "bene: неправильная сравнительная степень — meglio",
     "La Lazio gioca bene. → La Lazio gioca ___ (bene).", instr="Дополните", size=20, gap=8)
e.head("D　IL PASSATO DELLO SPORT", 25)
e.bridge("Дополните passato prossimo.")
e.ex("B1", "Дополните предложение", "ha vinto", "vincere: la Lazio ha vinto il derby 2–1",
     "La Lazio ___ (vincere) il derby 2–1.", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "ha pareggiato", "pareggiare: l'Inter ha pareggiato 3–3",
     "L'Inter ___ (pareggiare) 3–3 con il Torino.", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "ha perso", "perdere: l'Inter ha perso 2–1 a Dortmund",
     "In Champions l'Inter ___ (perdere) 2–1 a Dortmund.", instr="Дополните", size=20, gap=8)
e.ex("B2", "Дополните предложение", "sono arrivati", "arrivare con essere, plurale: sono arrivati",
     "I tifosi ___ (arrivare) a San Siro alle sette.", instr="Дополните", size=20, gap=8)
e.ex("B1", "Дополните предложение", "abbiamo guardato", "guardare con avere: abbiamo guardato",
     "Noi ___ (guardare) il derby in televisione.", instr="Дополните", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
