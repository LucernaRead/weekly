# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · GIOVANI (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("GIOVANI　МОЛОДЁЖЬ", "La Lucerna", "УРОВЕНЬ B1　Esami di gennaio e Sanremo　Январские экзамены и Сан-Ремо")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Gennaio degli studenti: esami, poi Sanremo", 37)
f.byline("La Lucerna　Уровень: B1")
f.para("Per gli studenti italiani gennaio è il mese degli esami. Giovedì 7 gennaio le scuole riaprono in quasi tutta Italia, e nelle università comincia la sessione invernale: alla Sapienza di Roma gli appelli vanno dal 7 gennaio al 13 febbraio, a Padova la prima sessione comincia il 18 gennaio, a Catania il 18 gennaio. Ogni ateneo ha il suo calendario.")
f.para("La strategia è semplice e difficile: dormire bene, studiare un po' ogni giorno, niente telefono sul tavolo. I buoni propositi di Capodanno — più sport, meno telefono — a gennaio diventano un piano vero, con date e orari.")
f.para("E la musica? Il Festival di Sanremo si avvicina: dal 16 al 20 febbraio, al Teatro Ariston, Stefano De Martino conduce per la prima volta, come conduttore e direttore artistico. I Campioni sono 25 e le canzoni sono ancora segrete: le ascolteremo solo a febbraio.")
f.para("Tra i Campioni ci sono Salmo, Ghali, Annalisa, Achille Lauro, Alfa, Tananai, Emma e The Kolors; tornano anche Jalisse e Paola & Chiara. E ci sono i due vincitori tra i Giovani, Primogenito e Santamarea, con «Una carezza a mano chiusa» e «Chiamami temporale».")
f.para("Gennaio, per i giovani, è quindi un mese doppio: la mattina i libri e gli esami, la sera le canzoni da aspettare. Prima il dovere, poi il Festival: è la regola non scritta degli studenti italiani.", 23.5)
f.box("IL PIANO DELLA SETTIMANA", [
    ("1. Lunedì e martedì: ultimi giorni di festa, saldi dal 5", "serif", False, INK, 21, 1.36),
    ("2. Mercoledì: Epifania, calza e Lotteria Italia la sera", "serif", False, INK, 21, 1.36),
    ("3. Giovedì: si torna a scuola, cominciano gli appelli", "serif", False, INK, 21, 1.36),
    ("4. Sabato e domenica: sci in Val di Fassa e Serie A", "serif", False, INK, 21, 1.36),
    ("5. A febbraio: Sanremo, cinque serate all'Ariston", "serif", False, INK, 21, 1.36),
])
f.para("E il vostro proposito per gennaio? Scrivetelo in italiano, in due frasi: a pagina 7 le lettere dei lettori aspettano le vostre parole vere.", 23.5)
f.para("Due titoli li conosciamo già: «Una carezza a mano chiusa» è una carezza che non arriva, «Chiamami temporale» è una tempesta improvvisa. I titoli delle canzoni italiane sono piccole poesie: a febbraio ascolteremo le parole intere.", 23.5)
f.para("Per chi studia italiano, Sanremo è una scuola gratuita: cinque serate di canzoni, interviste e parole nuove. Ma prima, a gennaio, ci sono gli esami: anche per noi.", 23.5)
f.para("Un dettaglio curioso: Stefano De Martino è anche il conduttore di «Affari Tuoi», il programma della Lotteria Italia di mercoledì 6 gennaio. In una settimana passa dai pacchi della Lotteria al conto alla rovescia di Sanremo: gennaio è il suo mese.", 23.5)
f.para("E perché i Campioni sono 25 e non 24? Perché tra i Giovani c'è stato un pareggio: Primogenito e Santamarea hanno vinto insieme, e il regolamento è stato cambiato per portarli tutti e due all'Ariston.", 23.5)
f.para("Per studiare bene: poco telefono, sonno regolare, ripassare a voce alta. Come le canzoni: le parole restano quando si cantano.", 23.5)
f.gloss("l'appello (дата экзамена) · la sessione (сессия) · l'ateneo (вуз) · il Campione (участник).")
f.para("Intanto, mercoledì 6 gennaio, la calza è anche per gli studenti: dolci per studiare meglio, carbone di zucchero per ridere. Buon rientro a tutti!", 23.5)
f.end_report()

ix = COLX[3]
image(p, "mina1960.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Mina на фестивале в Сан-Ремо в 1960 году: в 2027 году Campioni будет 25, со Stefano De Martino.",
              "Фото: автор неизвестен — Wikimedia Commons, общественное достояние")
facts = ["7 gennaio: scuole riaperte; alla Sapienza cominciano gli appelli.",
         "Sanremo, 16–20 febbraio: 25 Campioni, canzoni segrete.",
         "Stefano De Martino: prima volta come conduttore."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "I GIOVANI IN NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Qual è il tuo piano per gennaio: esami, saldi o canzoni? Напишите два предложения по-итальянски."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　А ВЫ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P5 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　ЗАДАНИЯ", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на странице 8 · Ищите задание по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Прочитайте страницу 5 и выберите верный ответ.")
e.ex("B1", "Выберите ответ", "A", "В Sapienza даты экзаменов: 7 января — 13 февраля",
     "Alla Sapienza di Roma gli appelli vanno... A. dal 7 gennaio al 13 febbraio · B. dal 16 al 20 febbraio · C. a giugno", size=20, gap=8)
e.ex("B1", "Выберите ответ", "C", "Stefano De Martino ведёт Сан-Ремо впервые",
     "Chi conduce Sanremo 2027? A. Carlo Conti · B. Marco Liorni · C. Stefano De Martino", size=20, gap=8)
e.ex("B1", "Выберите ответ", "A", "Песни Сан-Ремо пока в секрете",
     "Le canzoni di Sanremo 2027 sono... A. ancora segrete · B. già in radio · C. vecchie canzoni", size=20, gap=8)
e.ex("B1", "Выберите ответ", "A", "Школы открываются в четверг 7 января",
     "Le scuole riaprono... A. giovedì 7 gennaio · B. mercoledì 6 gennaio · C. lunedì 11 gennaio", size=20, gap=8)
e.ex("B1", "Выберите ответ", "B", "Campioni в Сан-Ремо — 25",
     "I Campioni di Sanremo 2027 sono... A. 24 · B. 25 · C. 19", size=20, gap=8)
e.keep_next(260)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Заполните словами из текста. Внимание: некоторые слова нужны во множественном числе.")
e.para("appello · sessione · ateneo · titolo · canzone · proposito", 20, "sans", True, OLIVE, 1.35, 6, split=False)
e.ex("B1", "Заполните пропуск", "appelli", "В Sapienza экзамены начинаются 7 января",
     "Alla Sapienza gli ___ cominciano il 7 gennaio.", instr="Заполните", size=20, gap=8)
e.ex("B1", "Заполните пропуск", "sessione", "Январь — месяц зимней сессии",
     "Nelle università comincia la ___ invernale degli esami.", instr="Заполните", size=20, gap=8)
e.ex("B1", "Заполните пропуск", "ateneo", "У каждого университета свой календарь",
     "Ogni ___ ha il suo calendario degli esami.", instr="Заполните", size=20, gap=8)
e.ex("B1", "Заполните пропуск", "titoli", "Мы знаем имена и названия песен",
     "Per ora conosciamo solo i nomi e i ___ delle canzoni.", instr="Заполните", size=20, gap=8)
e.ex("B1", "Заполните пропуск", "canzoni", "Песен в Сан-Ремо 25, и они в секрете",
     "Le ___ di Sanremo sono 25 e ancora segrete.", instr="Заполните", size=20, gap=8)
e.ex("B1", "Заполните пропуск", "proposito", "Доброе намерение на январь",
     "Qual è il tuo buon ___ per gennaio?", instr="Заполните", size=20, gap=8)
e.keep_next(200)
e.head("C　IL FUTURO", 25)
e.bridge("Заполните формой futuro semplice.")
e.ex("B1", "Заполните пропуск", "condurrà", "condurre — будущее: De Martino condurrà Sanremo",
     "Stefano De Martino ___ (condurre) il Festival a febbraio.", instr="Заполните", size=20, gap=8)
e.ex("B2", "Заполните пропуск", "ci saranno", "esserci — будущее, мн. число: ci saranno",
     "A Sanremo ___ (esserci) 25 Campioni.", instr="Заполните", size=20, gap=8)
e.ex("B1", "Заполните пропуск", "ascolteremo", "ascoltare — будущее, noi: ascolteremo",
     "A febbraio noi ___ (ascoltare) le canzoni nuove.", instr="Заполните", size=20, gap=8)
e.ex("B2", "Заполните пропуск", "durerà", "durare — будущее: il Festival durerà cinque giorni",
     "Il Festival ___ (durare) dal 16 al 20 febbraio.", instr="Заполните", size=20, gap=8)
e.keep_next(430)
e.head("D　VERO O FALSO?", 25)
e.ex("B1", "Верно или неверно", "Vero", "Песни Сан-Ремо новые и в секрете",
     "Le canzoni di Sanremo 2027 sono nuove e ancora segrete. Vero o falso?", instr="Верно или неверно", size=20, gap=8)
e.ex("B1", "Верно или неверно", "Falso", "De Martino ведёт Сан-Ремо впервые",
     "Stefano De Martino ha già condotto molte volte Sanremo. Vero o falso?", instr="Верно или неверно", size=20, gap=8)
e.ex("B2", "Верно или неверно", "Falso", "У каждого университета свой календарь экзаменов",
     "Tutte le università italiane hanno gli esami gli stessi giorni. Vero o falso?", instr="Верно или неверно", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-giovani.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APPROFONDIMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APPROFONDIMENTO　ПОДРОБНО", "La Lucerna", "УРОВЕНЬ B2　La manovra 2027 e i conti di gennaio　Бюджет 2027 года и январские счета")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("La manovra 2027: che cosa cambia a gennaio", 37)
f.byline("La Lucerna　Уровень: B2")
f.para("La manovra, la legge di bilancio 2027, è stata approvata dalla Camera il 22 dicembre, con 210 voti favorevoli e 139 contrari; il voto finale del Senato era atteso entro la fine dell'anno. L'esito definitivo e la pubblicazione in Gazzetta Ufficiale sono TO-FILL: una legge esiste solo alla fine dell'iter, quando il testo è pubblicato ed entra in vigore.")
f.para("La misura più discussa riguarda l'IRPEF, l'imposta sul reddito: per il 2027 l'aliquota del 33% si estende ai redditi fino a 55.000 euro, invece di 50.000. Chi dichiara fino a 50.000 euro non cambia nulla; il risparmio massimo è di 500 euro all'anno, per chi arriva a 55.000. Le altre aliquote restano: 23% fino a 28.000 euro, 43% sopra i 55.000.")
f.para("Per i giovani, chi firma il primo contratto a tempo indeterminato prima dei trent'anni paga l'IRPEF solo sul 70% del reddito, entro 40.000 euro all'anno: un taglio del 30% dell'imponibile. Per le famiglie, il bonus mamme diventa strutturale: 100 euro al mese per le lavoratrici madri con due figli e reddito da lavoro fino a 40.000 euro; con tre o più figli, nessun limite di reddito.")
f.para("E per i nuovi nati? Dal 1 gennaio 2027 il Fondo Valore nuovi nati apre una posizione per ogni bambino: lo Stato versa 100 euro all'anno fino ai diciotto anni, e i familiari possono aggiungere versamenti volontari. Per gli autonomi, la soglia del regime forfettario sale da 85.000 a 100.000 euro; l'esenzione dall'IVA resta a 85.000 euro.")
f.para("Gennaio è quindi un mese di conti: i saldi dal 5 gennaio, la Lotteria il 6, e le nuove regole fiscali per tutto l'anno. Davanti a una cifra, la domanda giusta resta la stessa: chi la pubblica, quando, e per chi vale?", 23.5)
f.para("Attenzione alle parole: «imponibile» è la parte del reddito su cui si calcola l'imposta; «aliquota» è la percentuale; «scaglione» è la fascia di reddito. Tre parole tecniche, ma necessarie per leggere le notizie economiche.", 23.5)
f.para("Un esempio concreto: con un imponibile di 52.500 euro, la parte tra 50.000 e 52.500 paga il 33% invece del 43%: il risparmio è di 250 euro all'anno. Con 55.000 euro, il risparmio arriva al massimo: 500 euro.", 23.5)
f.bridge("Примечание — голосование Сената и Gazzetta Ufficiale: TO-FILL.")
f.para("La parola della settimana è imponibile: la base su cui si calcola l'imposta.", 23.5)
f.para("Per i genitori, il congedo parentale pagato all'80% passa da tre a quattro mesi per il primo figlio, cinque per il secondo, sei dal terzo.", 23.5)
f.para("Per le pensioni, nel 2027 arriva in via sperimentale la Quota 64: 64 anni e 39 anni di contributi entro il 31 dicembre 2026, 38 per le donne.", 23.5)
f.para("Come si legge una misura fiscale? Servono tre numeri: chi la riceve, quanto vale e da quando. Il bonus mamme, per esempio: lavoratrici madri con due o più figli, 100 euro al mese, in modo strutturale. Senza questi tre numeri, una notizia economica è solo uno slogan.", 23.5)
f.para("Gennaio è anche il mese della prima busta paga dell'anno: è lì che molti vedranno se le nuove regole cambiano qualcosa.", 23.5)
f.gloss("l'aliquota (ставка) · lo scaglione (разряд) · l'imponibile (база) · entrare in vigore (вступить в силу).")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 640, fill=BOX)
p.text(bx + 22, 240, "LE MISURE IN BREVE", 22, "sans", True, OLIVE)
steps = [
    ("IRPEF", "Aliquota 33% fino a 55.000 euro; risparmio massimo 500 euro."),
    ("UNDER 30", "Primo contratto stabile: IRPEF sul 70% del reddito."),
    ("MAMME", "Bonus strutturale di 100 euro al mese, con due o più figli."),
    ("NUOVI NATI", "Fondo Valore: 100 euro all'anno fino ai 18 anni."),
    ("AUTONOMI", "Regime forfettario fino a 100.000 euro."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    sy3 = p.para(bx + 22, sy3 + 52, t, 21, "serif", False, INK, CW - 44, 1.4) + 16
by3 = 866
bb = ("Davanti a una cifra, fai tre domande: chi la pubblica? Quando? "
      "Per chi vale? Senza queste tre risposte, un numero dice poco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LEGGERE I NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "IL RISPARMIO IRPEF 2027, PER REDDITO IMPONIBILE", 26, "sans", True, OLIVE)
dpb = [("50.000 euro", 0, "0"), ("52.500 euro", 250, "250"),
       ("55.000 euro", 500, "500"), ("Bonus mamme / anno", 1200, "1.200")]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "ЕВРО В ГОД　расчёт по правилу MEF: 33% до 55 000", 19, "sans", True, INK)
yy = gy + 96
scales = [0.42, 0.42, 0.42, 0.42]
for (lab, v, vs), sc in zip(dpb, scales):
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    p.rect(bx1 + 262, yy + 6, max(v * sc, 2), 22, fill=OLIVE)
    p.text(bx1 + 280 + v * sc, yy + 24, vs, 20.5, "serif", False, INK)
    yy += 27
p.para(bx1 + 22, gy + bhh - 40, "Одна шкала: рассчитанная экономия IRPEF и bonus mamme (100 евро × 12 месяцев).", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, bhh, fill=BOX)
p.text(bx2 + 22, gy + 68, "I NUMERI DI GENNAIO", 21, "sans", True, INK)
p.para(bx2 + 22, gy + 118, "500 euro: risparmio IRPEF massimo all'anno", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 158, "100 euro al mese: il bonus mamme strutturale.", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 198, "Soglia forfettario 100.000 euro; Fondo nuovi nati 100 euro all'anno (MEF, misure della manovra 2027).", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx2 + 22, gy + bhh - 62, "ПРЕДЛОЖЕНИЕ ≠ ЗАКОН: окончательный текст известен только в конце пути в парламенте.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　ЗАДАНИЯ", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на странице 8 · Ищите задание по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEGGERE IL GRAFICO", 25)
e.bridge("Посмотрите на график с цифрами и выберите верный ответ.")
e.ex("B2", "Выберите ответ", "B", "При 55 000 евро экономия — 500 евро",
     "Con un imponibile di 55.000 euro il risparmio è... A. 250 euro · B. 500 euro · C. 0 euro", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "500 − 250 = 250 евро разницы",
     "La differenza tra il risparmio a 55.000 e a 52.500 euro è... A. 250 euro · B. 500 euro · C. 750 euro", size=18, gap=2)
e.ex("B2", "Выберите ответ", "C", "bonus mamme стоит 1 200 евро в год",
     "Il bonus mamme in un anno vale... A. 100 euro · B. 500 euro · C. 1.200 euro", size=18, gap=2)
e.ex("B2", "Выберите ответ", "B", "500 + 1 200 = 1 700",
     "500 + 1.200 fa... A. 1.200 · B. 1.700 · C. 700", size=18, gap=2)
e.ex("B2", "Выберите ответ", "B", "При 50 000 евро экономия — ноль",
     "Con un imponibile di 50.000 euro il risparmio è... A. 500 euro · B. 0 euro · C. 250 euro", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "График — расчёт по правилу MEF",
     "I dati del grafico sono... A. un calcolo dalla regola pubblica · B. dati inventati · C. un sondaggio", size=18, gap=2)
e.head("B　COMPRENSIONE", 25)
e.ex("B2", "Выберите ответ", "B", "Палата депутатов одобрила бюджетный закон 22 декабря",
     "La Camera ha approvato la manovra... A. il 31 dicembre · B. il 22 dicembre · C. il 6 gennaio", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "Ставка 33% распространяется до 55 000 евро",
     "L'aliquota del 33% si estende fino a... A. 55.000 euro · B. 28.000 euro · C. 100.000 euro", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "Молодые до 30 лет платят IRPEF с 70% дохода",
     "Chi firma il primo contratto stabile prima dei 30 anni paga l'IRPEF sul... A. 70% del reddito · B. 30% del reddito · C. 100% del reddito", size=18, gap=2)
e.ex("B2", "Выберите ответ", "B", "Порог упрощённого режима растёт до 100 000 евро",
     "La soglia del regime forfettario sale a... A. 85.000 euro · B. 100.000 euro · C. 55.000 euro", size=18, gap=2)
e.head("C　IL CONGIUNTIVO", 25)
e.ex("B2", "Заполните пропуск", "cambi", "è probabile che + congiuntivo: cambi",
     "Non è probabile che il testo ___ (cambiare) ancora in Senato.", instr="Заполните", size=18, gap=2)
e.ex("B2", "Заполните пропуск", "voti", "è possibile che + congiuntivo: voti",
     "È possibile che il Senato ___ (votare) entro fine anno.", instr="Заполните", size=18, gap=2)
e.ex("B2", "Заполните пропуск", "trovi", "bisogna che + congiuntivo: trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="Заполните", size=18, gap=2)
e.ex("B2", "Заполните пропуск", "decida", "è importante che + congiuntivo: decida",
     "È importante che il Parlamento ___ (decidere) entro il 31 dicembre.", instr="Заполните", size=18, gap=2)
e.head("D　LE PAROLE DELLA MANOVRA", 23)
e.bridge("Заполните: aliquota · imponibile · scaglione · manovra")
e.ex("B2", "Заполните пропуск", "manovra", "La manovra — бюджетный закон",
     "La ___ è la legge di bilancio 2027.", instr="Заполните", size=18, gap=2)
e.ex("B2", "Заполните пропуск", "aliquota", "L'aliquota — процент налога",
     "L'___ è la percentuale dell'imposta, per esempio il 33%.", instr="Заполните", size=18, gap=2)
e.ex("B2", "Заполните пропуск", "imponibile", "L'imponibile — база налога",
     "L'___ è la parte del reddito su cui si calcola l'imposta.", instr="Заполните", size=18, gap=2)
e.ex("B2", "Заполните пропуск", "scaglione", "Lo scaglione — разряд дохода",
     "Lo ___ è la fascia di reddito, per esempio fino a 55.000 euro.", instr="Заполните", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-approfondimento.svg")
print("P6 saved, exercises so far:", len(REG))
