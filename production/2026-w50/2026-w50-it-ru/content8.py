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
f.ex("B1", "Выберите ответ", "A", "Жеребьёвка — в воскресенье 6 декабря",
     "Il sorteggio è domenica ___ dicembre. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Италия — первая сеяная",
     "L'Italia è ___ di serie. (A. seconda · B. testa)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "У Лацио 35 очков после 13 туров",
     "La Lazio ha ___ punti dopo 13 giornate. (A. 35 · B. 33)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Комо — Ювентус 3:0",
     "Como–Juventus finisce ___. (A. 3–0 · B. 1–5)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Ярмарка у Дуомо открывается 1 декабря",
     "Il mercatino del Duomo apre il ___ dicembre. (A. 1º · B. 8)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Финал Sanremo Giovani — 11 декабря",
     "La finale di Sanremo Giovani è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "Поправок к проекту бюджета — около 6 558",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Иммаколата — 8 декабря",
     "L'Immacolata è l'___ dicembre. (A. 7 · B. 8)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Выберите ответ", "B", "Жеребьёвка Евро-2028 — в Белфасте",
     "Il sorteggio di Euro 2028 è... A. a Roma · B. a Belfast · C. a Milano", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Отбор на Евро-2028 начинается в марте 2027 года",
     "Le qualificazioni a Euro 2028 cominciano... A. a marzo 2027 · B. a dicembre 2026 · C. a giugno 2028", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "BookCity проходит в 15-й раз",
     "BookCity è alla sua... A. 15ª edizione · B. 44ª edizione · C. 12ª edizione", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "На ярмарке в Больцано 112 домиков",
     "Il mercatino di Bolzano ha... A. 97 casette · B. 112 casette · C. 443 casette", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Одобрение ожидается к 30–31 декабря",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 30–31 dicembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "Выберите ответ", "B", "«Il governo propone» — ещё не закон",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Победителя выбирает жюри",
     "Il vincitore di Sanremo Giovani è scelto... A. dal televoto · B. dalla commissione musicale · C. dal pubblico", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "Сант-Амброджо — праздник только в Милане",
     "Sant'Ambrogio è festa... A. in tutta Italia · B. solo a Milano · C. solo a Roma", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Luca vive a Milano: lunedì 7 dicembre non va a scuola, è Sant'Ambrogio, e va a vedere la Prima Diffusa con suo padre. Anna vive a Roma: martedì 8 dicembre, festa dell'Immacolata, va al mercatino di piazza Navona con sua madre. Venerdì 11 dicembre, alle 21.30, Luca e Anna guardano «Sarà Sanremo» in televisione. Domenica 13 dicembre Luca guarda il derby Lazio–Roma, Anna prepara la cuccìa per Santa Lucia.", 16.5, lh=1.3, split=False)
f.ex("A2", "Выберите ответ", "B", "Лука идёт на Prima Diffusa",
     "Chi va a vedere la Prima Diffusa? A. Anna · B. Luca · C. i due", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Во вторник 8 декабря Анна идёт на ярмарку на пьяцца Навона",
     "Anna, martedì 8 dicembre, va... A. al mercatino di piazza Navona · B. a scuola · C. a Bolzano", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "«Sarà Sanremo» — в пятницу 11 декабря",
     "«Sarà Sanremo» è venerdì... A. 11 dicembre · B. 7 dicembre · C. 13 dicembre", size=15.5, gap=1)
f.ex("A2", "Выберите ответ", "A", "Лучший заголовок — «Due città, una settimana»",
     "Il titolo migliore è... A. «Due città, una settimana» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Составьте предложения", "Venerdì è l'11 dicembre.", "День недели стоит первым",
     "venerdì / è / l'11 dicembre → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "Il sorteggio è a Belfast.", "Soggetto + verbo + luogo",
     "il sorteggio / è / a Belfast → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "A che ora è la Prima?", "Вопрос начинается с «a che ora»",
     "a che ora / è / la Prima / ? → ___", instr="Составьте предложения", size=15.5, gap=1)
f.ex("B1", "Составьте предложения", "Il mercatino apre a Bolzano.", "Soggetto + verbo + luogo",
     "il mercatino / apre / a Bolzano → ___", instr="Составьте предложения", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Найдите ошибку", "Il sorteggio", "«sorteggio» — мужской род: il sorteggio",
     "«La sorteggio è domenica.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("A2", "Найдите ошибку", "le ferie", "«ferie» — женский род, множественное число: le ferie",
     "«Non serve la ferie.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("B1", "Найдите ошибку", "Domenica", "13 декабря 2026 года — воскресенье, а не суббота",
     "«Sabato 13 dicembre è Santa Lucia.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.ex("B2", "Найдите ошибку", "avessi", "После «se» употребляется имперфект congiuntivo: avessi",
     "«Se avrei tempo, leggerei.» L'errore è: ___", instr="Исправьте", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Соотнесите слова",
            ["il sorteggio", "la capolista", "il presepe", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il momento in cui si decide chi gioca contro chi",
             "il simbolo di Natale, a Napoli un'arte",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ["sorteggio = кто с кем играет (b)", "capolista = лидер таблицы (d)", "presepe = символ Рождества (c)", "Avvento = четыре воскресенья до Рождества (a)"],
            instr="Соотнесите слова и определения")
f.head("G　DIALOGO AL MERCATINO", 22, OLIVE, 5)
f.ex("B1", "Выберите ответ", "A", "regalo = подарок",
     "— Cerco un ___ di Natale. (A. regalo · B. biglietto)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "arte = искусство",
     "— Il presepe è un'___. (A. arte · B. film)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "B", "quanto costa? = сколько это стоит?",
     "— Quanto ___ questa candela? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "pagare con carta = платить картой",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Выберите ответ", "A", "В Больцано 112 домиков",
     "— A Bolzano le casette sono ___. (A. 112 · B. 443)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Venerdì 11 dicembre resto a casa e guardo «Sarà Sanremo» in televisione con mia sorella. "
          "Alle 21.30, dal Teatro del Casinò, sei giovani cantano per un solo posto tra i Big di Sanremo 2027. "
          "Io tifo per Florinda: la sua canzone «Senza 'e te» mi piace molto. "
          "Mia sorella, invece, preferisce Petit. "
          "Non c'è il televoto: decide solo la commissione musicale. "
          "Alle 23 il direttore artistico svela i 23 Big: io aspetto Emma Marrone, la più pronosticata al TotoFestival, con il 30,7% delle schedine. "
          "Una sera di musica, pronostici e risate.")
NWORDS = len(MODELO.split())
f.bridge(f"Письменное задание (без единственного правильного ответа); образец текста ({NWORDS} слов) — ниже.")
f.ex("B1", "Письмо", "(открытое задание, образец текста ниже)", f"Образец текста в рамке H ({NWORDS} слов)",
     "«La sera di Sanremo» Scrivi 80–100 parole: una sera davanti alla televisione, i finalisti, il tuo pronostico.", instr="Напишите", size=15.5, gap=1)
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
        if e_["type"] == "Scrittura":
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
