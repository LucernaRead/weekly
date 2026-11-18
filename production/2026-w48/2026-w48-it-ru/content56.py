# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-it-ru/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · GIOVANI (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("GIOVANI　МОЛОДЁЖЬ", "La Lucerna", "LIVELLO B1　Cinema e Black Friday　Кино и чёрная пятница")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Torino, il cinema: 120 film e una stella per Travolta", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: B1")
f.para("Martedì 24 novembre, a Torino, apre il Torino Film Festival, la 44ª edizione, fino al 2 dicembre: nove giorni di film, incontri e anteprime per chi ama il cinema. Sono 120 i titoli, scelti tra più di 5.000 opere: 104 lungometraggi e 16 cortometraggi, con 21 anteprime mondiali.")
f.para("L'apertura è al Teatro Regio, con Giulio Base e Ambra Angiolini. Il film d'apertura è «Novembre 1963 – L'assassinio di J. F. Kennedy», di Roland Joffé, con John Travolta e Robert Carlyle. Travolta riceve la Stella della Mole e presenta anche il suo primo film da regista, «Propeller: One-Way Night Coach».")
f.para("Il festival ha anche una retrospettiva per i cent'anni di Marilyn Monroe e dodici Stelle della Mole: tra gli altri, Isabelle Huppert, Fanny Ardant, Andy Garcia, Pamela Anderson e Luc Besson. La chiusura è mercoledì 2 dicembre, al Cinema Massimo, con «Villeneuve: The Rise of a Legend».")
f.para("E venerdì 27 novembre arriva il Black Friday: un giorno di sconti, online e nei negozi. Attenzione, però: uno sconto vero deve dire il prezzo più basso degli ultimi 30 giorni. Online avete 14 giorni per cambiare idea e due anni di garanzia: sono regole che vi proteggono.")
f.box("IL PIANO DELLA SETTIMANA", [
    ("1. Lunedì: apre BookCity a Milano (Понедельник: BookCity открывается в Милане)", "serif", False, INK, 21, 1.36),
    ("2. Martedì: apre il Torino Film Festival (Вторник: открывается Туринский кинофестиваль)", "serif", False, INK, 21, 1.36),
    ("3. Mercoledì: Giornata contro la violenza (Среда: день борьбы с насилием)", "serif", False, INK, 21, 1.36),
    ("4. Venerdì: Black Friday, occhio ai prezzi (Пятница: чёрная пятница, следи за ценами)", "serif", False, INK, 21, 1.36),
    ("5. Domenica: chiude BookCity, comincia l'Avvento (Воскресенье: BookCity закрывается, начинается Адвент)", "serif", False, INK, 21, 1.36),
])
f.gloss("l'anteprima, премьера · il lungometraggio, полнометражный фильм · il cortometraggio, короткометражный фильм · lo sconto, скидка · la garanzia, гарантия.")
f.end_report()

# col 3: chaplin image + facts + e tu? (sequential)
ix = COLX[3]
image(p, "chaplin.jpg", ix, 200, CW, 300)
cy3 = caption(p, ix, 500, CW, "Charlie Chaplin ne «La febbre dell'oro» (1925): il cinema muto fa ridere ancora oggi.",
              "Foto: United Artists — Wikimedia Commons, dominio pubblico")
facts = ["Torino Film Festival: dal 24 novembre al 2 dicembre, 44ª edizione, 120 titoli.",
         "Black Friday: venerdì 27 novembre; Cyber Monday lunedì 30 novembre.",
         "BookCity: 1.360 eventi, 2.487 protagonisti, 443 sedi."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "I GIOVANI IN NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Preferisci un film, un libro o uno sconto? Scrivi due frasi in italiano."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Что ты предпочитаешь: фильм, книгу или скидку? Напиши два предложения и пришли их.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　А ТЫ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Что ты предпочитаешь: фильм, книгу или скидку? Напиши два предложения и пришли их.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　УПРАЖНЕНИЯ СТР. 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на стр. 8　Уровни перемешаны — ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Прочитайте статью на стр. 5 и выберите правильный ответ.")
e.ex("B1", "Выберите ответ", "B", "Туринский кинофестиваль проходит в 44-й раз",
     "Il Torino Film Festival è alla sua... A. 15ª edizione · B. 44ª edizione · C. 32ª edizione", size=20, gap=8)
e.ex("B1", "Выберите ответ", "B", "Фестиваль открывается 24 ноября",
     "Il festival apre... A. il 23 novembre · B. il 24 novembre · C. il 2 dicembre", size=20, gap=8)
e.ex("B1", "Выберите ответ", "C", "Фильм открытия — Роланда Йоффе",
     "Il film d'apertura è di... A. Travolta · B. Fellini · C. Roland Joffé", size=20, gap=8)
e.ex("B1", "Выберите ответ", "A", "Чёрная пятница — в пятницу, 27 ноября",
     "Il Black Friday è... A. venerdì 27 novembre · B. lunedì 30 novembre · C. sabato 28 novembre", size=20, gap=8)
e.ex("B1", "Выберите ответ", "A", "Ретроспектива посвящена Мэрилин Монро",
     "La retrospettiva è per... A. Marilyn Monroe · B. Charlie Chaplin · C. John Travolta", size=20, gap=8)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Вставьте слова из рамки. Внимание: некоторые слова нужно поставить во множественное число.")
e.para("anteprima · lungometraggio · cortometraggio · sconto · garanzia · protagonista", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Дополните предложение", "lungometraggi", "lungometraggi = полнометражные фильмы (мн. ч.)",
     "Il festival ha 104 ___ e 16 cortometraggi.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "anteprima", "anteprima = премьера",
     "Il film d'apertura è un'___ internazionale.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "sconti", "sconti = скидки (мн. ч.)",
     "Il Black Friday è un giorno di ___.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "garanzia", "garanzia = гарантия",
     "Online avete due anni di ___ legale.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "protagonisti", "protagonisti = главные герои / гости (мн. ч.)",
     "Travolta è uno dei ___ del festival.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "cortometraggio", "cortometraggio = короткометражный фильм",
     "Un ___ dura pochi minuti, non due ore.", instr="Вставьте", size=20, gap=8)
e.head("C　IL FUTURO", 25)
e.bridge("Дополните формы futuro semplice.")
e.ex("B1", "Дополните предложение", "andremo", "andare, будущее время, noi: andremo",
     "Martedì noi ___ (andare) al Torino Film Festival.", instr="Вставьте", size=20, gap=8)
e.ex("B2", "Дополните предложение", "ci sarà", "esserci, будущее время: ci sarà (будет)",
     "A Torino ___ (esserci) tanti film da vedere.", instr="Вставьте", size=20, gap=8)
e.ex("B1", "Дополните предложение", "compreremo", "comprare, будущее время, noi: compreremo",
     "Venerdì noi ___ (comprare) un libro in sconto.", instr="Вставьте", size=20, gap=8)
e.ex("B2", "Дополните предложение", "durerà", "durare, будущее время: durerà",
     "Il festival ___ (durare) fino al 2 dicembre.", instr="Вставьте", size=20, gap=8)
e.head("D　VERO O FALSO?", 25)
e.ex("B1", "Верно или неверно", "Vero", "На Туринском кинофестивале 120 фильмов",
     "Il Torino Film Festival ha 120 titoli. Vero o falso?", instr="Верно или неверно", size=20, gap=8)
e.ex("B1", "Верно или неверно", "Falso", "Фестиваль закрывается 2 декабря, не 24 ноября",
     "Il festival chiude il 24 novembre. Vero o falso?", instr="Верно или неверно", size=20, gap=8)
e.ex("B2", "Верно или неверно", "Falso", "Чёрная пятница длится целый день, не час",
     "Il Black Friday dura solo un'ora. Vero o falso?", instr="Верно или неверно", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-giovani.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APPROFONDIMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APPROFONDIMENTO　ПОДРОБНО", "La Lucerna", "LIVELLO B2　La manovra in Parlamento　Бюджетный законопроект в парламенте")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("La manovra: dopo gli emendamenti, tocca alla Camera", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: B2　La legge di bilancio e i numeri")
f.para("La manovra è la legge di bilancio: il documento che dice come lo Stato spende e dove trova i soldi. Il Documento programmatico di bilancio (DPB), mandato a Bruxelles il 15 ottobre, prevede per il 2027 una crescita del +0,8% e un deficit del 3,4% del PIL. Il 28 ottobre il Consiglio dei ministri ha approvato il disegno di legge: circa 26 miliardi di euro, 157 articoli.")
f.para("Dal 9 al 12 novembre, le commissioni Bilancio di Camera e Senato ascoltano enti e istituzioni: quattro giorni di audizioni, fino a giovedì 12 novembre, con la Banca d'Italia, l'Ufficio parlamentare di bilancio e il ministro Giorgetti. Il ministro ha detto che i muri portanti non si toccano: ogni modifica deve avere una copertura.")
f.para("Il termine per presentare gli emendamenti è martedì 17 novembre, alle 18. Lunedì 23 novembre, alle 13, arriva la comunicazione sull'ammissibilità; martedì 24 si decidono i riesami, mercoledì 25 i gruppi indicano gli emendamenti da portare avanti. Poi il voto in commissione, l'Aula e il Senato: l'approvazione definitiva deve arrivare entro il 31 dicembre.")
f.para("Attenzione, però: approvato dal governo non vuol dire già legge. Il Parlamento decide, non il governo da solo. Il testo, alla Camera con il numero C. 3174-bis, può ancora cambiare. Tra le misure raccontate dai giornali: l'allargamento del secondo scaglione Irpef al 33%, da 50 mila a 55 mila euro, e più soldi per la sanità. Sono misure raccontate, non ancora votate.")
f.bridge("На момент сдачи номера срок поправок ещё не истёк: в этом номере только даты, цифры DPB и меры из новостей, без результата голосования.")
f.gloss("la manovra, бюджетный законопроект · l'audizione, слушания · l'emendamento, поправка · il deficit, дефицит · la copertura, финансирование · lo scaglione, ступень налоговой шкалы · l'iter, процедура.")
f.end_report()

# col 3: timeline + leggere i numeri (sequential, measured)
bx = COLX[3]
p.rect(bx, 200, CW, 640, fill=BOX)
p.text(bx + 22, 240, "LA STRADA DELLA MANOVRA", 22, "sans", True, OLIVE)
steps = [
    ("28 OTT.", "Il Consiglio dei ministri approva il disegno di legge."),
    ("9–12 NOV.", "Audizioni in commissione Bilancio, con Giorgetti."),
    ("MAR 17 NOV.", "Scade il termine per gli emendamenti, alle ore 18."),
    ("LUN 23 NOV.", "Comunicazione sull'ammissibilità, alle ore 13."),
    ("31 DIC.", "Le Camere devono votare il testo."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    # "LUN 23 NOV." (12 chars) is wider than "MAR 17 NOV." (11): same F-2 rule,
    # body at bx+178 (gap ~10px); other rows keep bx+164.
    bx_body = bx + 178 if w in ("MAR 17 NOV.", "LUN 23 NOV.") else bx + 164
    sy3 = p.para(bx_body, sy3 + 21, t, 21, "serif", False, INK, CW - 22 - (bx_body - bx), 1.4) + 16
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

# ---- Practice-data chart (explicitly labeled as exercise data) ----
gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "ORE DI LETTURA DI ESEMPIO　ПРИМЕРНОЕ ВРЕМЯ ЧТЕНИЯ ДЛЯ УПРАЖНЕНИЯ (ДАННЫЕ ВЫДУМАНЫ ДЛЯ УПРАЖНЕНИЯ)", 26, "sans", True, OLIVE)
dpb = [("Lunedì", 1),
       ("Martedì", 2),
       ("Mercoledì", 3),
       ("Giovedì", 2),
       ("Venerdì", 4)]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "ORE DI LETTURA　ore al giorno, dati inventati", 21, "sans", True, INK)
yy = gy + 96
for lab, v in dpb:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 34, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 34, yy + 24, f"{v} h", 20.5, "serif", False, INK)
    yy += 38
p.para(bx1 + 22, gy + bhh - 26, "Questi numeri sono inventati per l'esercizio: servono per imparare a leggere un grafico, NON sono dati reali.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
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
e.bridge("Посмотрите на учебную диаграмму выше и выберите правильный ответ.")
e.ex("B2", "Выберите ответ", "B", "В пятницу дольше всего: 4 часа",
     "Il giorno con più ore di lettura è... A. lunedì · B. venerdì · C. martedì", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "В понедельник меньше всего: 1 час",
     "Il giorno con meno ore è... A. lunedì · B. venerdì · C. giovedì", size=18, gap=2)
e.ex("B2", "Выберите ответ", "B", "4 − 1 = 3",
     "La differenza tra venerdì (4 h) e lunedì (1 h) è... A. 2 h · B. 3 h · C. 5 h", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "2 + 2 = 4",
     "Martedì (2 h) e giovedì (2 h) insieme fanno... A. 4 h · B. 3 h · C. 5 h", size=18, gap=2)
e.ex("B2", "Выберите ответ", "B", "Данные графика — для упражнения, не реальные данные",
     "I numeri del grafico sono... A. dati reali · B. dati inventati per l'esercizio · C. ore di ieri", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "Предложение правительства — ещё не закон",
     "«Il governo propone»... A. non è ancora legge · B. è già legge · C. è un errore", size=18, gap=2)
e.head("B　COMPRENSIONE", 25)
e.ex("B2", "Выберите ответ", "B", "Законопроект — это закон о бюджете",
     "La manovra è... A. una festa · B. la legge di bilancio · C. un film", size=18, gap=2)
e.ex("B2", "Выберите ответ", "A", "Срок подачи поправок — 17 ноября, 18:00",
     "Il termine per gli emendamenti è... A. il 17 novembre · B. il 9 novembre · C. il 31 dicembre", size=18, gap=2)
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
e.ex("B2", "Дополните предложение", "scaglione", "scaglione = ступень налоговой шкалы",
     "Il secondo ___ Irpef si allarga, secondo le ricostruzioni.", instr="Вставьте", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-approfondimento.svg")
print("P6 saved, exercises so far:", len(REG))
