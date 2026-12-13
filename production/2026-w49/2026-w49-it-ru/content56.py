# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · GIOVANI (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("GIOVANI　МОЛОДЁЖЬ", "La Lucerna", "LIVELLO B1　Sanremo Giovani e Travolta　Санремо Джовани и Траволта")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Sanremo Giovani: sei finalisti, un posto tra i Big", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: B1")
f.para("Sabato 21 novembre sono stati annunciati i sei finalisti di Sanremo Giovani: Florinda, Petit e Santamarea, dal percorso di Sanremo Giovani, e Lens, Nausica e l'inganno e Primogenito, da Area Sanremo: sei giovani, sei canzoni, un solo posto tra i Big di Sanremo 2027.")
f.para("La finale è venerdì 11 dicembre, alle 21.30, su Rai 1, dal Teatro del Casinò: si chiama «Sarà Sanremo». Vince chi sceglie la commissione musicale: non c'è il televoto. Chi vince diventa il ventiquattresimo Campione di Sanremo 2027: gli altri ventitré li annuncia la stessa sera il direttore artistico Stefano De Martino.")
f.para("Sanremo 2027 si tiene dal 16 al 20 febbraio, al Teatro Ariston. Tra gli eliminati, due nomi noti: rob, vincitore di X Factor 2025, e eroCaddeo, secondo classificato. La musica dei giovani, insomma, non è solo un gioco: è una gara vera.")
f.para("E il cinema? Al Torino Film Festival, John Travolta, 72 anni, ha ricevuto la Stella della Mole e ha presentato il suo primo film da regista, «Propeller: One-Way Night Coach». Da Tony Manero de «La febbre del sabato sera» a regista: una lezione per chi sogna il cinema. Il festival ha chiuso mercoledì 2 dicembre: miglior film «L'Espèce explosive» di Sarah Arnold, premio speciale della giuria a «Girl in the Night» di Luka Marčetić. Stella della Mole anche a Pamela Anderson, Fanny Ardant e Mira Sorvino.")
f.box("IL PIANO DELLA SETTIMANA", [
    ("1. Lunedì: si chiude la 13ª giornata (понедельник: завершается 13-й тур)", "serif", False, INK, 21, 1.36),
    ("2. Martedì: Coppa Italia, Inter–Genoa (вторник: Кубок Италии, «Интер» — «Дженоа»)", "serif", False, INK, 21, 1.36),
    ("3. Mercoledì: chiude il Torino Film Festival (среда: закрывается Туринский кинофестиваль)", "serif", False, INK, 21, 1.36),
    ("4. Giovedì: «Novembre 1963» al cinema (четверг: «Ноябрь 1963» в кино)", "serif", False, INK, 21, 1.36),
    ("5. Domenica: il sorteggio di Euro 2028 (воскресенье: жеребьёвка Евро-2028)", "serif", False, INK, 21, 1.36),
])
f.gloss("il finalista, финалист · il televoto, телеголосование · la commissione, жюри · il direttore artistico, художественный руководитель · il vincitore, победитель.")
f.end_report()

# col 3: mina portrait (260x330 centred) + facts + e tu? (sequential)
ix = COLX[3]
image(p, "mina1960.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Mina al Festival di Sanremo del 1960: Sanremo è la storia della musica italiana.",
              "Foto: autore sconosciuto — Wikimedia Commons, dominio pubblico")
facts = ["Sanremo Giovani: sei finalisti, un posto tra i Big di Sanremo 2027.",
         "«Sarà Sanremo»: venerdì 11 dicembre, ore 21.30, Rai 1.",
         "Sanremo 2027: dal 16 al 20 febbraio, al Teatro Ariston."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "I GIOVANI IN NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale giovane cantante ti piace di più? Scrivi due frasi in italiano."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Кто твой любимый молодой певец? Напиши два предложения и пришли нам.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　А ТЫ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Кто твой любимый молодой певец? Напиши два предложения и пришли нам.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　УПРАЖНЕНИЯ СТР. 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на стр. 8　Уровни перемешаны — ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Прочитайте статью на стр. 5 и выберите правильный ответ.")
e.ex("B1", "Выберите ответ", "B", "В финале «Санремо Джовани» шесть участников",
     "I finalisti di Sanremo Giovani sono... A. quattro · B. sei · C. ventiquattro", size=20, gap=8)
e.ex("B1", "Выберите ответ", "B", "Финал в пятницу, 11 декабря",
     "La finale «Sarà Sanremo» è... A. il 6 dicembre · B. l'11 dicembre · C. il 16 febbraio", size=20, gap=8)
e.ex("B1", "Выберите ответ", "C", "Победитель: муз. комиссия, без телеголосования",
     "Il vincitore è scelto... A. dal televoto · B. dal pubblico · C. dalla commissione musicale", size=20, gap=8)
e.ex("B1", "Выберите ответ", "A", "Санремо-2027: 16–20 февраля",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=20, gap=8)
e.ex("B1", "Выберите ответ", "A", "Траволта в 72 года получает награду за вклад в кино",
     "John Travolta ha... A. 72 anni · B. 44 anni · C. 60 anni", size=20, gap=8)
e.keep_next(260)  # F7/F8-class: B head + bridge + word box + first ex must stay in one column
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Вставьте слова из рамки. Внимание: некоторые слова нужно поставить во множественное число.")
e.para("finalista · televoto · commissione · vincitore · direttore · canzone", 20, "sans", True, OLIVE, 1.35, 6, split=False)
e.ex("B1", "Дополните предложение", "finalisti", "finalisti = финалисты (мн. ч.)",
     "I sei ___ di Sanremo Giovani aspettano la finale.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "televoto", "televoto = телеголосование",
     "Alla finale non c'è il ___.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "commissione", "commissione = жюри",
     "Il vincitore è scelto dalla ___ musicale.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "vincitore", "vincitore = победитель",
     "Il ___ diventa il 24º Campione di Sanremo 2027.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "direttore", "direttore artistico = художественный руководитель",
     "Stefano De Martino è il ___ artistico di Sanremo.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "canzoni", "canzoni = песни (мн. ч.)",
     "Sei giovani, sei ___, un solo posto.", instr="Вставьте", size=20, gap=8)
e.keep_next(200)  # F7-class: C head + bridge + first ex must stay in one column
e.head("C　IL FUTURO", 25)
e.bridge("Дополните формы futuro semplice.")
e.ex("B1", "Дополните предложение", "vedremo", "vedere в будущем времени, noi: vedremo",
     "Venerdì 11 dicembre noi ___ (vedere) la finale in televisione.", instr="Вставьте", size=20, gap=8)
e.ex("B2", "Дополните предложение", "ci sarà", "esserci, будущее время: ci sarà (будет)",
     "A Sanremo ___ (esserci) una sola vincitrice o un solo vincitore.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "canteranno", "cantare в будущем времени, loro: canteranno",
     "I sei finalisti ___ (cantare) dal Teatro del Casinò.", instr="Вставьте", size=20, gap=8)
e.ex("B2", "Дополните предложение", "durerà", "durare, будущее время: durerà",
     "Sanremo 2027 ___ (durare) dal 16 al 20 febbraio.", instr="Вставьте", size=20, gap=8)
e.head("D　VERO O FALSO?", 25)
e.ex("B1", "Верно или неверно", "Vero", "В финале «Санремо Джовани» шесть участников",
     "I finalisti di Sanremo Giovani sono sei. Vero o falso?", instr="Верно или неверно", size=20, gap=8)
e.ex("B1", "Верно или неверно", "Falso", "Победитель: муз. комиссия, не телеголосование",
     "Il vincitore è scelto dal televoto. Vero o falso?", instr="Верно или неверно", size=20, gap=8)
e.ex("B2", "Верно или неверно", "Falso", "Туринский фестиваль: 2 декабря, не 24 ноября",
     "Il Torino Film Festival chiude il 24 novembre. Vero o falso?", instr="Верно или неверно", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-giovani.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APPROFONDIMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APPROFONDIMENTO　ПОДРОБНО", "La Lucerna", "LIVELLO B2　La manovra verso il voto　Закон о бюджете идёт к голосованию")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("La manovra: la settimana delle decisioni", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: B2　La legge di bilancio e i numeri")
f.para("La manovra è la legge di bilancio: il documento che dice come lo Stato spende e dove trova i soldi. Il Documento programmatico di bilancio (DPB), mandato a Bruxelles il 15 ottobre, prevede per il 2027 una crescita del +0,8% e un deficit del 3,4% del PIL. Il 28 ottobre il Consiglio dei ministri ha approvato il disegno di legge: circa 26 miliardi di euro, 157 articoli.")
f.para("E adesso comincia la settimana delle decisioni: sono arrivati circa 6.600 emendamenti, un terzo dalla maggioranza: Fratelli d'Italia 307, Forza Italia circa 800, Lega quasi 900. Lunedì 23 novembre, alle 18, arriva la comunicazione sull'ammissibilità; martedì 24 scadono i ricorsi; giovedì 26 i gruppi indicano gli emendamenti «segnalati», quelli da portare avanti.")
f.para("Poi il calendario è stretto: dal 9 dicembre la discussione generale, dal 12 dicembre i voti; entro il 22 dicembre il mandato al relatore, il 23 dicembre l'Aula della Camera; dopo Natale, il Senato in fretta. L'approvazione definitiva deve arrivare entro il 29 dicembre: altrimenti, esercizio provvisorio.")
f.para("I nodi? Le pensioni: Fratelli d'Italia chiede l'indicizzazione piena fino a 3.000 euro, il testo ora arriva a 2.447,40 euro. La sanità: più soldi, ma quanti? La Lega insiste su «Quota 64», il fondo per andare in pensione a 64 anni: 850 milioni di euro per la prima tranche, dice Salvini. E tre capitoli di condono edilizio. E le tasse? Il disegno di legge, all'articolo 9, allarga il secondo scaglione Irpef: l'aliquota del 33% arriva fino a 55.000 euro di reddito, invece di 50.000. Ma è solo una proposta: decide il Parlamento. Attenzione: approvato dal governo non vuol dire già legge.")
f.bridge("На момент сдачи номера голосование ещё не началось: в этом выпуске только процедура, даты и публичные позиции — без результатов, без выдуманных опросов и цитат.")
f.gloss("l'emendamento, поправка · l'ammissibilità, допустимость · il ricorso, апелляция · il segnalato, приоритетная поправка · l'indicizzazione, индексация · il condono, амнистия · lo scaglione, налоговая ставка.")
f.end_report()

# col 3: timeline + leggere i numeri (sequential, measured)
bx = COLX[3]
p.rect(bx, 200, CW, 640, fill=BOX)
p.text(bx + 22, 240, "LA STRADA DELLA MANOVRA", 22, "sans", True, OLIVE)
steps = [
    ("23 NOV.", "Ammissibilità degli emendamenti, alle ore 18."),
    ("24 NOV.", "Scadono i ricorsi contro l'inammissibilità."),
    ("26 NOV.", "I gruppi indicano gli emendamenti «segnalati»."),
    ("9 DIC.", "Comincia la discussione generale in commissione."),
    ("29 DIC.", "Approvazione definitiva, o esercizio provvisorio."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    # "23 NOV." (7 chars) is shorter than W48's "MAR 17 NOV." (11): body at bx+164.
    sy3 = p.para(bx + 164, sy3 + 21, t, 21, "serif", False, INK, CW - 22 - 164, 1.4) + 16
by3 = 866
bb = ("Davanti a una cifra della manovra, fai tre domande: chi la pubblica? Quando? "
      "È una proposta del governo o una legge votata? Senza queste tre risposte, un numero dice poco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LEGGERE I NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

# ---- Real-data chart: Serie A classifica after MD12 (before Monza-Fiorentina) ----
gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "LA CLASSIFICA DOPO 12 GIORNATE　Таблица после 12 туров (до «Монца» — «Фиорентина»)", 26, "sans", True, OLIVE)
dpb = [("Lazio", 32),
       ("Roma", 30),
       ("Inter", 29),
       ("Milan", 27),
       ("Como", 26),
       ("Juventus", 21)]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "PUNTI DOPO 12 GIORNATE　dati reali, dalla Serie A", 21, "sans", True, INK)
yy = gy + 96
for lab, v in dpb:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 16, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 16, yy + 24, f"{v}", 20.5, "serif", False, INK)
    yy += 34
p.para(bx1 + 22, gy + bhh - 10, "Monza e Fiorentina hanno una partita in meno (23 novembre, ore 20.45).", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
# right box: probabilities
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, bhh, fill=BOX)
p.text(bx2 + 22, gy + 68, "PROPOSTA ≠ LEGGE", 21, "sans", True, INK)
p.para(bx2 + 22, gy + 118, "«Il governo propone» ≠ «la legge dice»", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 158, "Una cifra raccontata ≠ una cifra votata", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 198, "Il testo definitivo si conosce solo alla fine dell'iter in Parlamento.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx2 + 22, gy + bhh - 62, "Le cifre della manovra si aggiornano con il dibattito: controllale prima di citarle.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

# ---- P6 exercises ----
ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　УПРАЖНЕНИЯ СТР. 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на стр. 8　Уровни перемешаны — ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEGGERE IL GRAFICO", 25)
e.bridge("Посмотри на таблицу выше и выбери правильный ответ.")
e.ex("B2", "Выберите ответ", "B", "На первом месте «Лацио» с 32 очками",
     "La prima in classifica è... A. la Roma · B. la Lazio · C. l'Inter", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "У «Ромы» 30 очков, на 2 меньше, чем у «Лацио»",
     "La Roma ha... A. 30 punti · B. 32 punti · C. 29 punti", size=18, gap=2)
e.ex("B2", "Выберите ответ", "B", "32 − 30 = 2",
     "La differenza tra Lazio (32) e Roma (30) è... A. 1 · B. 2 · C. 3", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "30 + 29 = 59",
     "Roma (30) e Inter (29) insieme fanno... A. 59 punti · B. 61 punti · C. 57 punti", size=18, gap=2)
e.ex("B2", "Выберите ответ", "B", "У «Комо» 26 очков, пятое место",
     "Il Como ha... A. 21 punti · B. 26 punti · C. 27 punti", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "Данные таблицы — настоящие официальные цифры",
     "I punti del grafico sono... A. dati reali · B. dati inventati per l'esercizio · C. punti di ieri", size=18, gap=2)
e.head("B　COMPRENSIONE", 25)
e.ex("B2", "Выберите ответ", "B", "Законопроект — это закон о бюджете",
     "La manovra è... A. una festa · B. la legge di bilancio · C. un film", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "Около 6 600 поправок",
     "Gli emendamenti sono circa... A. 6.600 · B. 660 · C. 66.000", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "DPB отправлен в Брюссель 15 октября",
     "Il DPB è stato mandato a Bruxelles... A. il 15 ottobre · B. il 19 ottobre · C. il 28 ottobre", size=18, gap=2)
e.ex("B2", "Выберите ответ", "B", "Прогноз роста на 2027 год: +0,8 %",
     "La crescita prevista per il 2027 è... A. +3,4% · B. +0,8% · C. +5%", size=18, gap=2)
e.head("C　IL CONGIUNTIVO", 25)
e.ex("B2", "Дополните предложение", "cambi", "è probabile che + конъюнктив cambi",
     "È probabile che il testo ___ (cambiare) ancora prima del voto.", instr="Вставьте", size=18, gap=2)
e.ex("B2", "Дополните предложение", "voti", "è possibile che + конъюнктив voti",
     "È possibile che la Camera ___ (votare) il testo a dicembre.", instr="Вставьте", size=18, gap=2)
e.ex("B2", "Дополните предложение", "trovi", "bisogna che + конъюнктив trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="Вставьте", size=18, gap=2)
e.ex("B2", "Дополните предложение", "decida", "è importante che + конъюнктив decida",
     "È importante che il Parlamento ___ (decidere) in tempo.", instr="Вставьте", size=18, gap=2)
e.head("D　LE PAROLE DELLA MANOVRA", 23)
e.bridge("Вставьте слова из рамки: manovra · deficit · copertura · scaglione")
e.ex("B2", "Дополните предложение", "manovra", "manovra = бюджетный законопроект",
     "La ___ è la legge di bilancio.", instr="Вставьте", size=18, gap=2)
e.ex("B2", "Дополните предложение", "deficit", "deficit = дефицит",
     "Il ___ previsto per il 2027 è del 3,4% del PIL.", instr="Вставьте", size=18, gap=2)
e.ex("B2", "Дополните предложение", "copertura", "copertura = финансирование",
     "Ogni misura deve avere la sua ___.", instr="Вставьте", size=18, gap=2)
e.ex("B2", "Дополните предложение", "scaglione", "scaglione = налоговая ставка; 2-я ставка 50 000 → 55 000 евро (ст. 9)",
     "Il secondo ___ Irpef si allarga fino a 55.000 euro.", instr="Вставьте", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-approfondimento.svg")
print("P6 saved, exercises so far:", len(REG))
