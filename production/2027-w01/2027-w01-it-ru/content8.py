# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　ТЕСТ И ОТВЕТЫ", "La Lucerna", "Большая проверка недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Выберите ответ", "A", "Эпифания — в среду 6 января",
     "L'Epifania è mercoledì ___ gennaio. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Национальный праздник Бефаны — в Урбании",
     "La Festa Nazionale della Befana è a ___. (A. Urbania · B. Milano)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Первый приз Lotteria — 5 миллионов",
     "Il primo premio della Lotteria è di ___ milioni. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Распродажи начинаются 5 января",
     "I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "В школу возвращаются в четверг 7 января",
     "Si torna a scuola giovedì ___ gennaio. (A. 7 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Campioni в Сан-Ремо 2027 года — 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Билет Lotteria стоит 5 евро",
     "Un biglietto della Lotteria costa ___ euro. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Выход этого фильма — 5 января",
     "«Cambiare l'acqua ai fiori» esce il ___ gennaio. (A. 5 · B. 13)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Выберите ответ", "B", "Эпифания — в среду 6 января",
     "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Сан-Ремо 2027 проходит с 16 по 20 февраля",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 gennaio · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Прежняя цена — самая низкая за последние 30 дней",
     "Il prezzo «prima» ai saldi è... A. il più basso degli ultimi 30 giorni · B. il più alto · C. inventato", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Juventus–Torino — 6 января в 12.30",
     "Il derby Juventus–Torino è... A. il 5 gennaio · B. il 6 gennaio · C. il 10 gennaio", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Спуск в Валь-ди-Фасса — в субботу 9 января",
     "La discesa libera femminile in Val di Fassa è... A. domenica 10 gennaio · B. sabato 9 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Выберите ответ", "B", "«Il governo propone» — ещё не закон",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "De Martino ведёт Сан-Ремо впервые",
     "Stefano De Martino conduce Sanremo... A. da dieci anni · B. per la prima volta · C. mai", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Inter–Juventus — в воскресенье 10 января",
     "Inter–Juventus si gioca... A. domenica 10 gennaio · B. sabato 9 gennaio · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Urbania: martedì 5 gennaio va in piazza per la Festa della Befana e guarda la vecchina che scende dalla torre. Marco vive a Milano: mercoledì 6 gennaio guarda il Corteo dei Re Magi con i genitori. Giovedì 7 gennaio Giulia torna a scuola, Marco comincia a studiare per un esame all'università. Domenica 10 gennaio i due guardano Inter–Juventus in televisione.", 16.5, lh=1.3, split=False)
f.ex("A2", "Выберите ответ", "B", "Джулия смотрит, как Бефана спускается с башни",
     "Chi guarda la Befana che scende dalla torre? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Марко смотрит шествие волхвов в Милане",
     "Marco, mercoledì 6 gennaio, guarda... A. il Corteo dei Re Magi · B. la regata a Venezia · C. un film", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Бефана — 6 января",
     "La Befana è mercoledì... A. 6 gennaio · B. 5 gennaio · C. 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Лучшее название — «Una settimana di Epifania»",
     "Il titolo migliore è... A. «Una settimana di Epifania» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Порядок слов", "Mercoledì è il 6 gennaio.", "День недели идёт первым",
     "mercoledì / è / il 6 gennaio → ___", instr="Порядок слов", size=15.5, gap=1)
f.ex("B1", "Порядок слов", "Il corteo è mercoledì.", "Подлежащее + глагол + день",
     "il corteo / è / mercoledì → ___", instr="Порядок слов", size=15.5, gap=1)
f.ex("B1", "Порядок слов", "A che ora è l'estrazione?", "Вопрос начинается с «a che ora»",
     "a che ora / è / l'estrazione / ? → ___", instr="Порядок слов", size=15.5, gap=1)
f.ex("B1", "Порядок слов", "I saldi cominciano martedì.", "Подлежащее + глагол + день",
     "i saldi / cominciano / martedì → ___", instr="Порядок слов", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Найдите ошибку", "Mercoledì", "6 января 2027 года — среда, а не четверг",
     "«L'Epifania è giovedì 6 gennaio.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("A2", "Найдите ошибку", "5 gennaio", "Распродажи начинаются 5 января, а не 6-го",
     "«I saldi cominciano il 6 gennaio.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("B1", "Найдите ошибку", "7 gennaio", "В школу возвращаются 7 января, а не 6-го",
     "«Si torna a scuola il 6 gennaio.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("B2", "Найдите ошибку", "25", "Campioni в Сан-Ремо — 25, а не 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Соедините пары",
            ["la calza", "il cartellino", "il derby", "l'imponibile"],
            ["матч двух команд из одного города",
             "чулок со сладостями Бефаны",
             "база, с которой считается налог",
             "маленький ярлык с ценой"],
            ["b", "d", "a", "c"],
            ["calza = сладости Бефаны (b)", "cartellino = ярлык с ценой (d)",
             "derby = один город (a)", "imponibile = база налога (c)"],
            instr="Соедините слова")
f.head("G　DIALOGO AI SALDI", 22, OLIVE, 5)
f.ex("B1", "Выберите ответ", "A", "taglia = размер вещи",
     "— Scusi, avete la ___ M di questo cappotto? (A. taglia · B. calza)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "sconto = снижение цены",
     "— Che ___ c'è su questo capo? (A. sconto · B. derby)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "quanto costa? = сколько стоит?",
     "— Quanto ___ questo cappotto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "pagare con carta = платить картой",
     "— Pago con ___. (A. carta · B. carbone)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Распродажи начинаются 5 января",
     "— I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. "
          "La mattina trovo la calza con i dolci vicino alla finestra: cioccolato, caramelle e un pezzo di carbone di zucchero. "
          "Poi vado in centro con la mia famiglia per guardare il corteo dei Re Magi: ci sono costumi belli e tanta gente. "
          "Il pomeriggio andiamo al cinema a vedere un film nuovo. "
          "La sera guardiamo la Lotteria Italia in televisione, ma il nostro biglietto non vince. "
          "Giovedì si torna a scuola: le feste sono finite, ma gennaio è appena cominciato.")
NWORDS = len(MODELO.split())
f.bridge(f"Письменное задание (одного верного ответа нет); текст-образец ({NWORDS} слов) ниже.")
f.ex("B1", "Письмо", "(открытое задание, текст-образец ниже)", f"Текст-образец в рамке H ({NWORDS} слов)",
     "«La mia Epifania» Scrivi 80–100 parole: la calza, la piazza, la sera.", instr="Напишите", size=15.5, gap=1)
f.para("Текст-образец: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Писать и читать письмо: письмо — последнее задание недели.",
            "Фото: Johannes Vermeer — Wikimedia Commons, общественное достояние")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　ОТВЕТЫ — по страницам, ищите по номеру", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Каждый ответ с кратким пояснением · ✓ = письменное задание", 19.5, "sans", False, GREY, anchor="end")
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
