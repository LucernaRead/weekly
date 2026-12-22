# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　ПРОВЕРКА И ОТВЕТЫ", "La Lucerna", "Страница 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Выберите ответ", "A", "Новый год на площади — в четверг, 31 декабря",
     "Il Capodanno in piazza è giovedì ___ dicembre. (A. 31 · B. 30)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Rai ведёт трансляцию из Палермо",
     "La Rai trasmette da ___. (A. Palermo · B. Alghero)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "В Милане 20 000 мест",
     "A Milano i posti in piazza sono ___. (A. 20.000 · B. 2.000)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Скоростной спуск в Бормио — 28 декабря",
     "La discesa libera di Bormio è il ___ dicembre. (A. 28 · B. 29)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Новый год — в пятницу, 1 января",
     "Capodanno è venerdì ___ gennaio. (A. 1 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Campioni в Санремо-2027 — 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Классический ченоне стоит 57,78 евро",
     "Il cenone classico costa ___ euro. (A. 57,78 · B. 33,27)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Три новых фильма выходят 1 января",
     "Tre film nuovi escono il ___ gennaio. (A. 1 · B. 31)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Выберите ответ", "B", "Богоявление — в среду, 6 января",
     "L'Epifania è... A. venerdì 1 gennaio · B. mercoledì 6 gennaio · C. sabato 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Санремо-2027 пройдёт с 16 по 20 февраля включительно",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "91% уезжающих на все праздники остаются в Италии",
     "Di chi parte per tutte le feste, resta in Italia... A. il 91% · B. il 33,5% · C. il 27,3%", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Четвертьфиналы Кубка Италии — 29 и 30 декабря",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Проект бюджета должен быть одобрен по 31 декабря включительно",
     "La manovra deve essere approvata entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=15.5, gap=1)
f.ex("B2", "Выберите ответ", "B", "«Il governo propone» — ещё не закон",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Концерт в «Ла Фениче» 1 января — в 11:15",
     "Il concerto della Fenice del 1 gennaio è... A. alle 16 · B. alle 11.15 · C. alle 20", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Серия А возобновляется в субботу, 2 января",
     "La Serie A riprende... A. sabato 2 gennaio · B. giovedì 31 dicembre · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Palermo: giovedì 31 dicembre va in piazza Ruggero Settimo per lo spettacolo Rai con sua sorella. Marco vive a Milano: giovedì sera resta a casa per il cenone con i genitori, lenticchie e cotechino. Venerdì 1 gennaio Giulia guarda il concerto della Fenice in televisione, Marco va al cinema a vedere «Angry Birds 3». Sabato 2 gennaio Giulia guarda Cagliari–Genoa, Marco prepara la calza per la Befana.", 16.5, lh=1.3, split=False)
f.ex("A2", "Выберите ответ", "B", "Джулия идёт на площадь в Палермо",
     "Chi va in piazza la notte di Capodanno? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Марко в четверг вечером остаётся дома на ченоне",
     "Marco, giovedì sera, resta... A. a casa per il cenone · B. in piazza a Palermo · C. al cinema", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Бефана — 6 января",
     "La Befana è mercoledì... A. 6 gennaio · B. 1 gennaio · C. 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Лучший заголовок — «Una settimana di Capodanno»",
     "Il titolo migliore è... A. «Una settimana di Capodanno» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Составьте предложения", "Giovedì è il 31 dicembre.", "День недели идёт первым",
     "giovedì / è / il 31 dicembre → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "Il concerto è giovedì.", "Подлежащее + глагол + день",
     "il concerto / è / giovedì → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "A che ora è il brindisi?", "Вопрос начинается с «a che ora»",
     "a che ora / è / il brindisi / ? → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "La Serie A riprende sabato.", "Подлежащее + глагол + день",
     "la Serie A / riprende / sabato → ___", instr="Составьте предложения", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Найдите ошибку", "Giovedì", "31 декабря 2026 года — четверг, а не пятница",
     "«Capodanno è venerdì 31 dicembre.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("A2", "Найдите ошибку", "La manovra", "«manovra» — женский род: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("B1", "Найдите ошибку", "2 gennaio", "Серия А возобновляется 2 января, а не 31 декабря",
     "«La Serie A riprende il 31 dicembre.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("B2", "Найдите ошибку", "25", "Campioni в Санремо 25, а не 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Соотнесите слова",
            ["il brindisi", "il cenone", "il ponte", "l'esercizio provvisorio"],
            ["два дня отпуска — шесть дней дома",
             "в полночь поднимают бокал",
             "государство тратит одну двенадцатую в месяц",
             "большой ужин 31 декабря"],
            ["b", "d", "a", "c"],
            ["brindisi —  бокал в полночь (b)", "cenone —  ужин 31 декабря (d)",
             "ponte —  отпуск между двумя праздниками (a)", "esercizio provvisorio —  одна двенадцатая (c)"],
            instr="Соотнесите слова и определения")
f.head("G　DIALOGO IN PIAZZA", 22, OLIVE, 5)
f.ex("B1", "Выберите ответ", "A", "prenotazione —  забронированное место",
     "— Per Milano serve la ___ gratuita. (A. prenotazione · B. lenticchia)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "a mezzanotte —  время тоста",
     "— Il brindisi è ___. (A. a mezzanotte · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "quanto costa? —  сколько стоит?",
     "— Quanto ___ il cenone classico? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "pagare con carta —  платить картой",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Праздник на площади — 31 декабря",
     "— La festa in piazza è il ___ dicembre. (A. 31 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Giovedì 31 dicembre festeggio il Capodanno in piazza con i miei amici. "
          "La sera comincia con il cenone a casa di mia sorella: lenticchie, cotechino e un dolce. "
          "Alle undici andiamo in piazza per il concerto: c'è tanta gente e la musica è bellissima. "
          "A mezzanotte facciamo il conto alla rovescia e brindiamo con lo spumante: «Buon anno!» "
          "Il mio proposito per il 2027 è semplice: leggere un libro in italiano ogni mese. "
          "Il primo gennaio dormo fino a tardi e guardo il concerto della Fenice in televisione.")
NWORDS = len(MODELO.split())
f.bridge(f"Задание на письмо (единственно верного ответа нет); текст-образец ({NWORDS} слов) — ниже.")
f.ex("B1", "Письмо", "(открытая тема, текст-образец ниже)", f"Текст-образец в блоке H ({NWORDS} слов)",
     "«La mia notte di Capodanno» Scrivi 80–100 parole: la cena, la piazza, il tuo proposito.", instr="Напишите", size=15.5, gap=1)
f.para("Текст-образец: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Писать и читать письмо: письмо — последнее упражнение недели.",
            "Фото: Johannes Vermeer — Wikimedia Commons, общественное достояние")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　ОТВЕТЫ — по страницам: найди свой номер", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Каждый ответ с кратким примечанием · ✓ = задание на письмо", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— СТРАНИЦА {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Письмо":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13, lh=1.14, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-valutazione.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
