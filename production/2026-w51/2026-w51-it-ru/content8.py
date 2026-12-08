# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　ПРОВЕРКА И ОТВЕТЫ", "La Lucerna", "Страница 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Выберите ответ", "A", "Dunesday в Италии — в среду 16 декабря",
     "Il Dunesday in Italia è mercoledì ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "«Dune – Parte Tre» — фильм Вильнева",
     "«Dune – Parte Tre» è di ___. (A. Villeneuve · B. Özpetek)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "У Лацио 36 очков после 14 туров",
     "La Lazio ha ___ punti dopo 14 giornate. (A. 36 · B. 33)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Болонья — Рома 1:0",
     "Bologna–Roma finisce ___. (A. 1–0 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Срок уплаты saldo IMU — 16 декабря",
     "Il saldo IMU scade il ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "«Sarà Sanremo» — 11 декабря",
     "«Sarà Sanremo» è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Поправок к проекту бюджета — около 6 558",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Фильм Озпетека выходит 17 декабря",
     "Il film di Özpetek esce il ___ dicembre. (A. 17 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Выберите ответ", "B", "Dunesday в США — в пятницу 18 декабря",
     "Il Dunesday negli Stati Uniti è... A. mercoledì 16 dicembre · B. venerdì 18 dicembre · C. domenica 20 dicembre", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Санремо-2027 пройдёт с 16 по 20 февраля",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Фильм Моретти — первый по числу зрителей",
     "Il film di Moretti è primo per... A. numero di spettatori · B. incassi · C. durata", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Ярмарка в Дуомо закрывается 6 января",
     "Il Mercatino in Duomo chiude... A. il 20 dicembre · B. il 6 gennaio · C. il 25 dicembre", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Проект бюджета должен быть одобрен к 30–31 декабря",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 30–31 dicembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "Выберите ответ", "B", "«Il governo propone» — ещё не закон",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Алекс Фонтана был в команде Джейка Ла Фурии",
     "Alex Fontana era nella squadra di... A. Emma Marrone · B. Jake La Furia · C. Stefano De Martino", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Рождественское перемирие действует до 7 января",
     "La tregua di Natale dura fino a... A. giovedì 7 gennaio · B. domenica 20 dicembre · C. venerdì 25 dicembre", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: mercoledì 16 dicembre va al cinema a vedere «Dune – Parte Tre» con suo fratello. Marco vive a Milano: giovedì 17 dicembre va a vedere il film di Özpetek con sua madre. Venerdì 18 dicembre Giulia compra i regali al mercatino, Marco prepara il panettone. Sabato 19 dicembre Giulia guarda la finale di «Ballando», Marco guarda Roma–Juventus.", 16.5, lh=1.3, split=False)
f.ex("A2", "Выберите ответ", "B", "Джулия идёт смотреть «Dune»",
     "Chi va a vedere Dune? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "В четверг 17 декабря Марко идёт в кино на Озпетека",
     "Marco, giovedì 17 dicembre, va... A. al cinema a vedere Özpetek · B. al mercatino · C. a scuola", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Финал «Ballando» — в субботу 19 декабря",
     "La finale di «Ballando» è sabato... A. 19 dicembre · B. 17 dicembre · C. 16 dicembre", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Лучший заголовок — «Una settimana al cinema»",
     "Il titolo migliore è... A. «Una settimana al cinema» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Составьте предложения", "Mercoledì è il 16 dicembre.", "День недели стоит первым",
     "mercoledì / è / il 16 dicembre → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "Il Dunesday è mercoledì.", "Soggetto + verbo + giorno",
     "il Dunesday / è / mercoledì → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "A che ora è la finale?", "Вопрос начинается с «a che ora»",
     "a che ora / è / la finale / ? → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "Il mercatino apre a Milano.", "Soggetto + verbo + luogo",
     "il mercatino / apre / a Milano → ___", instr="Составьте предложения", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Найдите ошибку", "Mercoledì", "16 декабря 2026 года — среда, а не вторник",
     "«Il Dunesday è martedì 16 dicembre.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("A2", "Найдите ошибку", "La manovra", "«manovra» — женский род: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("B1", "Найдите ошибку", "18 dicembre", "Забастовка — в пятницу 18 декабря, а не 19-го",
     "«Lo sciopero è venerdì 19 dicembre.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("B2", "Найдите ошибку", "36 punti", "У Лацио 36 очков, а не 33",
     "«La Lazio ha 33 punti.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Соотнесите слова",
            ["il Dunesday", "la capolista", "la tredicesima", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il giorno in cui escono Dune e Avengers insieme",
             "la mensilità in più che arriva a dicembre",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ["Dunesday = день Dune и Avengers (b)", "capolista = лидер таблицы (d)", "tredicesima = дополнительная зарплата (c)", "Avvento = четыре воскресенья до Рождества (a)"],
            instr="Соотнесите слова и определения")
f.head("G　DIALOGO AL CINEMA", 22, OLIVE, 5)
f.ex("B1", "Выберите ответ", "A", "biglietti = места в кино",
     "— Cerco due ___ per «Dune – Parte Tre». (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "due ore e mezza = продолжительность фильма",
     "— Il film dura ___. (A. due ore e mezza · B. tre euro)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "quanto costa? = сколько это стоит?",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "pagare con carta = платить картой",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "«Dune» выходит 16 декабря в Италии",
     "— «Dune» esce il ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 16 dicembre vado al cinema con mio fratello a vedere «Dune – Parte Tre». "
          "Alle 20.45 il film comincia: il deserto di Arrakis, la sabbia, le dune. "
          "Mio fratello, invece, vuole vedere «Avengers: Doomsday»: dice che i supereroi sono più divertenti. "
          "Io dico che Dune è più bello: la storia, le immagini, la musica. "
          "Alla fine vediamo Dune, e giovedì torniamo per il film di Özpetek. "
          "Il biglietto costa poco, e il popcorn è buono. "
          "Una sera al cinema, due film, un solo giorno: il Dunesday.")
NWORDS = len(MODELO.split())
f.bridge(f"Письменное задание (без единственного правильного ответа); образец текста ({NWORDS} слов) — ниже.")
f.ex("B1", "Письмо", "(открытое задание, образец текста ниже)", f"Образец текста в рамке H ({NWORDS} слов)",
     "«Una sera al cinema» Scrivi 80–100 parole: una sera al cinema, i film, il tuo pronostico.", instr="Напишите", size=15.5, gap=1)
f.para("Образец текста: " + MODELO, 16, lh=1.3, split=False)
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
p.text(MX, 1382, "RISPOSTE　ОТВЕТЫ — по страницам: найди свой номер", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Каждый ответ с короткой пометкой · ✓ = письменное задание", 19.5, "sans", False, GREY, anchor="end")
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
        af.para(txt, 13, lh=1.14, gap=0, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-valutazione.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
