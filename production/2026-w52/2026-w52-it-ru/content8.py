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
f.ex("B1", "Выберите ответ", "A", "Финал Суперкубка — во вторник, 22 декабря",
     "La finale di Supercoppa è martedì ___ dicembre. (A. 22 · B. 21)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Финал играют на «Сан-Сиро» в Милане",
     "La finale si gioca a ___. (A. San Siro · B. Roma)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "У «Лацио» 39 очков после 15 туров",
     "La Lazio ha ___ punti dopo 15 giornate. (A. 39 · B. 34)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "«Лацио» — «Рома» заканчивается 2–1",
     "Lazio–Roma finisce ___. (A. 2–1 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Рождество — в пятницу, 25 декабря",
     "Natale è venerdì ___ dicembre. (A. 25 · B. 26)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Campioni на Санремо-2027 — 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Поправок к проекту бюджета около 6 558",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Три новых фильма выходят 25 декабря",
     "Tre film nuovi escono il ___ dicembre. (A. 25 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Выберите ответ", "B", "День Святого Стефана — в субботу, 26 декабря",
     "Santo Stefano è... A. venerdì 25 dicembre · B. sabato 26 dicembre · C. domenica 27 dicembre", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Санремо-2027 проходит с 16 по 20 февраля",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Панеттоне незаменим для 42,0%",
     "Il panettone è irrinunciabile per... A. il 42,0% · B. il 38,8% · C. il 53%", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Слалом в Альта-Бадии — в понедельник, 21 декабря",
     "Lo slalom in notturna in Alta Badia è... A. martedì 22 dicembre · B. lunedì 21 dicembre · C. mercoledì 23 dicembre", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Проект бюджета должны принять до 31 декабря",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 31 dicembre · C. il 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Выберите ответ", "B", "«Il governo propone» — ещё не закон",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Самый искомый спортсмен — Янник Синнер",
     "Lo sportivo più cercato del 2026 è... A. Valentino Rossi · B. Jannik Sinner · C. Alex Vinatzer", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Серия А возобновляется в субботу, 2 января",
     "La Serie A riprende... A. sabato 2 gennaio · B. sabato 26 dicembre · C. giovedì 7 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: martedì 22 dicembre guarda la finale di Supercoppa in televisione con suo fratello, tifoso della Lazio. Marco vive a Milano: martedì sera va a San Siro con sua madre. Venerdì 25 dicembre Giulia va al cinema a vedere «Salute!», Marco prepara il pandoro. Sabato 26 dicembre Giulia guarda la pallavolo, Marco va a trovare i nonni con gli avanzi del pranzo.", 16.5, lh=1.3, split=False)
f.ex("A2", "Выберите ответ", "B", "Джулия смотрит финал по телевизору",
     "Chi guarda la finale in televisione? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Марко во вторник вечером идёт на «Сан-Сиро»",
     "Marco, martedì sera, va... A. a San Siro · B. al cinema · C. a scuola", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "День Святого Стефана — в субботу, 26 декабря",
     "Santo Stefano è sabato... A. 26 dicembre · B. 25 dicembre · C. 27 dicembre", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Лучший заголовок — «Una settimana di Natale»",
     "Il titolo migliore è... A. «Una settimana di Natale» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Составьте предложения", "Martedì è il 22 dicembre.", "День недели идёт первым",
     "martedì / è / il 22 dicembre → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "La finale è martedì.", "Подлежащее + глагол + день",
     "la finale / è / martedì → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "A che ora è la finale?", "Вопрос начинается с «a che ora»",
     "a che ora / è / la finale / ? → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "Il mercatino chiude a Bolzano.", "Подлежащее + глагол + место",
     "il mercatino / chiude / a Bolzano → ___", instr="Составьте предложения", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Найдите ошибку", "Martedì", "22 декабря 2026 года — вторник, а не понедельник",
     "«La finale è lunedì 22 dicembre.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("A2", "Найдите ошибку", "La manovra", "«manovra» — женского рода: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("B1", "Найдите ошибку", "Venerdì", "Рождество — в пятницу, 25 декабря, а не в субботу",
     "«Natale è sabato 25 dicembre.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("B2", "Найдите ошибку", "39 punti", "У «Лацио» 39 очков, а не 34",
     "«La Lazio ha 34 punti.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Соотнесите слова",
            ["la finale secca", "la capolista", "gli avanzi", "il solstizio"],
            ["самый короткий день в году",
             "один матч решает, кому достанется трофей",
             "еда, оставшаяся после рождественского обеда",
             "первая в таблице, команда на вершине"],
            ["b", "d", "c", "a"],
            ["finale secca = один матч (b)", "capolista = первая в таблице (d)",
             "avanzi = оставшаяся еда (c)", "solstizio = самый короткий день (a)"],
            instr="Соотнесите слова и определения")
f.head("G　DIALOGO ALLO STADIO", 22, OLIVE, 5)
f.ex("B1", "Выберите ответ", "A", "biglietti = места на стадионе",
     "— Cerco due ___ per Inter–Lazio. (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "alle 21 = время матча",
     "— La partita comincia ___. (A. alle 21 · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "quanto costa? = сколько стоит?",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "pagare con carta = платить картой",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Финал — 22 декабря на «Сан-Сиро»",
     "— La finale è il ___ dicembre. (A. 22 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Martedì 22 dicembre vado a San Siro con mia madre a vedere la finale di Supercoppa. "
          "Alle 21 la partita comincia: Inter e Lazio, una sola sera, un solo trofeo. "
          "Mia madre tifa Lazio, perché è prima in classifica e non ha mai perso. "
          "Io dico che l'Inter è più forte nelle finali: ha già vinto campionato e Coppa. "
          "Alla fine, chi vince alza la coppa sotto le luci di Milano. "
          "Il biglietto costa poco, e la sera è fredda ma bellissima. "
          "Una finale, due squadre, una sola notte: la Supercoppa è tornata a casa.")
NWORDS = len(MODELO.split())
f.bridge(f"Задание на письмо (одного правильного ответа нет); текст-образец ({NWORDS} слов) — ниже.")
f.ex("B1", "Письмо", "(открытая тема, текст-образец ниже)", f"Текст-образец в блоке H ({NWORDS} слов)",
     "«Una sera a San Siro» Scrivi 80–100 parole: la finale, le due squadre, il tuo pronostico.", instr="Напишите", size=15.5, gap=1)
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
