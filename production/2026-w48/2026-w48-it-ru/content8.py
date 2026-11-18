# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-it-ru/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　ТЕСТ И ОТВЕТЫ", "La Lucerna", "Стр. 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Вставьте слово", "A", "Италия победила Францию 3–1",
     "L'Italia batte 3–1 la ___ a San Siro. (A. Francia · B. Belgio)", size=15.5, gap=1)
f.ex("B1", "Вставьте слово", "B", "Бельгия победила Италию 4–1",
     "Il Belgio vince ___ contro l'Italia. (A. 3–1 · B. 4–1)", size=15.5, gap=1)
f.ex("B1", "Вставьте слово", "A", "Франция первая в группе с 13 очками",
     "La Francia chiude il girone con ___ punti. (A. 13 · B. 10)", size=15.5, gap=1)
f.ex("B1", "Вставьте слово", "B", "BookCity открывается в Милане",
     "BookCity apre lunedì 23 novembre a ___. (A. Torino · B. Milano)", size=15.5, gap=1)
f.ex("B1", "Вставьте слово", "B", "Туринский кинофестиваль открывается 24 ноября",
     "Il Torino Film Festival apre martedì ___ novembre. (A. 23 · B. 24)", size=15.5, gap=1)
f.ex("B1", "Вставьте слово", "A", "Срок поправок — 17 ноября",
     "Il termine per gli emendamenti è il ___ novembre. (A. 17 · B. 23)", size=15.5, gap=1)
f.ex("B1", "Вставьте слово", "A", "Адвент начинается 29 ноября",
     "L'Avvento comincia domenica ___ novembre. (A. 29 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Вставьте слово", "A", "Чёрная пятница — в пятницу, 27 ноября",
     "Il Black Friday è venerdì ___ novembre. (A. 27 · B. 30)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Выберите ответ", "B", "Италия третья в группе с 10 очками",
     "L'Italia ha chiuso il girone con... A. 13 punti · B. 10 punti · C. 12 punti", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "B", "Пио Эспозито забил Франции два гола",
     "Pio Esposito segna contro la Francia... A. un gol · B. due gol · C. tre gol", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "BookCity проходит в 15-й раз",
     "BookCity è alla sua... A. 15ª edizione · B. 44ª edizione · C. 32ª edizione", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "C", "Телефон помощи против насилия — 1522",
     "Il numero contro la violenza è... A. 112 · B. 97 · C. 1522", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "На ярмарке в Больцано 112 деревянных домиков",
     "Il mercatino di Bolzano ha... A. 97 casette · B. 112 casette · C. 443 casette", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Закон должен быть принят до 31 декабря",
     "La manovra deve essere approvata entro... A. il 31 dicembre · B. il 17 novembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "Выберите ответ", "B", "Предложение правительства — ещё не закон",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Первая красная скамейка была в Турине",
     "La prima panchina rossa nasce... A. a Roma · B. a Torino · C. a Milano", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Sara vive a Milano: lunedì 23 novembre va all'apertura di BookCity e ascolta Colson Whitehead. Marco vive a Torino: martedì 24 novembre va all'apertura del Torino Film Festival e vede il film di Roland Joffé. Venerdì 27 novembre, Sara compra un libro in sconto e Marco compra un biglietto per il cinema: è il Black Friday, ma la cultura non va in sconto.", 16.5, lh=1.3, split=False)
f.ex("A2", "Выберите ответ", "B", "Сара идёт на открытие BookCity",
     "Chi va all'apertura di BookCity? A. Marco · B. Sara · C. i due", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Марко во вторник идёт на Туринский кинофестиваль",
     "Marco, martedì, va... A. al Torino Film Festival · B. a BookCity · C. al mercatino", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "B", "Книгу со скидкой купила Сара",
     "Il libro in sconto è comprato da... A. Marco · B. Sara · C. nessuno", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Заголовок объединяет два города, два открытия",
     "Il titolo migliore è... A. «Due città, due aperture» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Составьте предложения", "Lunedì è il 23 novembre.", "Сначала слово времени",
     "lunedì / è / il 23 novembre → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "BookCity apre a Milano il 23 novembre.", "Подлежащее + глагол",
     "BookCity / apre / a Milano / il 23 novembre → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "A che ora apre il festival?", "Вопрос — в начале",
     "a che ora / apre / il festival / ? → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "Il libro si legge a Milano.", "Подлежащее + глагол + место",
     "il libro / si legge / a Milano → ___", instr="Составьте предложения", size=15.5, gap=1)
f.head("E　TRADUCI", 22, OLIVE, 5)
f.ex("A2", "Переведите", "25 ноября нужен номер 1522.", "См. оригинал",
     "Per il 25 novembre serve il numero 1522. → ___", instr="Переведите на русский", size=15.5, gap=1)
f.ex("B1", "Переведите", "В понедельник в Милане открывается BookCity.", "См. оригинал",
     "Lunedì apre BookCity a Milano. → ___", instr="Переведите на русский", size=15.5, gap=1)
f.ex("B1", "Переведите", "Пятница — чёрная пятница.", "См. оригинал",
     "Venerdì è il Black Friday. → ___", instr="Переведите на русский", size=15.5, gap=1)
f.ex("B2", "Переведите", "Текст ещё может измениться.", "См. оригинал",
     "Il testo può ancora cambiare. → ___", instr="Переведите на русский", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Подберите слова",
            ["la rimonta", "il girone", "la panchina rossa", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il recupero di una squadra che va sotto",
             "il simbolo delle donne uccise",
             "il gruppo di squadre in un torneo"],
            ["b", "d", "c", "a"],
            ["rimonta = камбэк, b", "girone = группа, d", "panchina rossa = красная скамейка, c", "Avvento = Адвент, a"],
            instr="Соедините слова")
f.head("G　DIALOGO A BOOKCITY", 22, OLIVE, 5)
f.ex("B1", "Вставьте слово", "B", "libro = книга",
     "— Cerco un ___ di Ariosto. (A. biglietto · B. libro)", size=15.5, gap=1)
f.ex("B1", "Вставьте слово", "A", "poema = длинная поэма",
     "— L'Orlando furioso è un ___. (A. poema · B. film)", size=15.5, gap=1)
f.ex("B1", "Вставьте слово", "B", "quanto costa? = сколько это стоит?",
     "— Quanto ___ questo libro? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Вставьте слово", "A", "pagare con carta = платить картой",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Вставьте слово", "B", "BookCity идёт до 29 ноября",
     "— BookCity dura fino al ___. (A. 6 dicembre · B. 29 novembre)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Lunedì 23 novembre vado a BookCity, a Milano: è il primo giorno della festa dei libri e ascolto Colson Whitehead al Teatro Dal Verme. "
          "Martedì guardo un film a Torino, al festival del cinema: 120 titoli, e io ne scelgo uno solo. "
          "Mercoledì leggo in piazza, con un libro nuovo. Venerdì compro un libro in sconto: è il Black Friday, ma la lettura non va in sconto. "
          "Domenica 29 novembre torno a casa, accendo la prima candela dell'Avvento e finisco il libro: una settimana di libri, cinema e calcio, come nel giornale.")
NWORDS = len(MODELO.split())
f.bridge(f"Письменное задание (без единственного ответа); образец ({NWORDS} слов) ниже.")
f.ex("B1", "Письмо", "(Открытое задание — образец текста ниже)", f"Образец в разделе H ниже ({NWORDS} слов)",
     "«La tua settimana di libri» Scrivi 80–100 parole: un libro, un film, un mercatino.", instr="Напишите", size=15.5, gap=1)
f.para("Testo modello: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
# ---- Vermeer image under the exercises flow (measured slot, col 3) ----
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Una donna scrive una lettera: la scrittura è l'ultimo esercizio della settimana.",
            "Foto: Johannes Vermeer — Wikimedia Commons, dominio pubblico")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

# ================= RISPOSTE =================
p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　ОТВЕТЫ — ПО СТРАНИЦАМ: НАЙДИТЕ СВОЙ НОМЕР", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "У каждого ответа — короткое примечание на русском　✓ = задание с образцом текста", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
