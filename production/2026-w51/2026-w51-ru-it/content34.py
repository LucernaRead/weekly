# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · КУЛЬТУРА (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("КУЛЬТУРА　CULTURA", "Lucerna", "УРОВЕНЬ A2 → B1　«Щелкунчик» и зимние фестивали")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("«Щелкунчик» в Большом: билеты — только по паспорту", 32)
f.byline("От редакции Lucerna　Уровень чтения: A2 → B1")
f.para("«Щелкунчик» идёт в Большом с 17 декабря: балет Петра Чайковского в постановке Юрия Григоровича 1966 года. Спектакли — до 11 января. Билеты — от 5 000 до 50 000 рублей, часть — через аукцион: в прошлом сезоне комплект из четырёх мест стоил больше миллиона рублей. Билеты — только на сайте bolshoi.ru, и только именные: на входе проверят паспорт.")
f.para("А если в Большой не попасть — «Щелкунчик» идёт и на других сценах: в Музыкальном театре имени Станиславского и Немировича-Данченко — 19, 20, 23, 25 и 27–31 декабря, на Кремлёвской сцене — 19–22 декабря, а в Мариинском театре в Петербурге — 18–31 декабря. А на «Навка Арене» с 10 декабря по 10 января — ледовое шоу «Щелкунчик» с Камилой Валиевой. В первых отзывах зрителей шоу хвалят за живой оркестр, свет и па-де-де.")
f.para("1–24 декабря в Пушкинском музее — 45-й фестиваль «Декабрьские вечера Святослава Рихтера». Тема года — маркиза де Помпадур и эпоха рококо: музыка Франции XVIII века, исторические инструменты, барочные ансамбли. 18 декабря, в пятницу, — один из вечеров фестиваля. Художественный руководитель — Юрий Башмет.")
f.para("А в Петербурге — XXVI зимний фестиваль «Площадь Искусств»: 10–25 декабря, Филармония имени Шостаковича. Открыли фестиваль Денис Мацуев и Третья симфония Рахманинова. А 5 декабря в Москве сняли «Песню года — 2026»: фестивалю — 55 лет. Телеверсию покажут 1 и 2 января на канале «Россия 1».")
f.gloss("именной билет un biglietto a tuo nome · ансамбль un gruppo di musicisti · телеверсия un film per la televisione.")
f.head("А ЧТО ЕЩЁ 17 ДЕКАБРЯ?", 25)
f.para("В этот день — и балет, и кино: в прокат выходят «Дюна: Часть третья», «Зима в Простоквашино» и «Три богатыря и Гуси-лебеди». Об этом — на странице 5.")
f.para("А вы любите «Щелкунчика»? Смотрели ли вы балет в театре или только по телевизору? Напишите нам — какой «Щелкунчик» ваш любимый?")
f.gloss("постановка come è stato messo in scena lo spettacolo · смотреть по телевизору guardarlo a casa, sullo schermo.")
f.end_report()

ix = COLX[3]
facts = ["«Щелкунчик» — в Большом с 17 декабря.",
         "Билеты — от 5 000 до 50 000 рублей.",
         "Только bolshoi.ru, билеты именные.",
         "«Декабрьские вечера» — 1–24 декабря.",
         "«Площадь Искусств» — 10–25 декабря.",
         "«Песня года» — в эфире 1 и 2 января."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ГЛАВНОЕ — КОРОТКО", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ideas = ["В Большой театр: «Щелкунчик».",
         "В музей: «Декабрьские вечера».",
         "Дома: «Песня года» 1 января."]
sy3b = sy3 + sh + 24
shb = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ideas) + 32
p.rect(ix, sy3b, CW, shb, fill="#f0eee5")
yy3 = sy3b + 16
p.text(ix + 22, yy3 + 26, "КАК ПРОВЕСТИ ВЕЧЕР", 24, "sans", True, OLIVE)
yy3 += 52
for t in ideas:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3b + shb)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　ESERCIZI DELLA PAGINA 3", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Risposte a pagina 8 — cerca per numero di esercizio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Leggi il testo di pagina 3 e scegli la risposta corretta.")
e.ex("A2", "Scelta multipla", "A", "17 dicembre",
     "Когда «Щелкунчик» начинается в Большом? A. 17 декабря · B. 10 декабря · C. 1 января", size=20, gap=8)
e.ex("A2", "Scelta multipla", "B", "Григоровича",
     "Чья постановка «Щелкунчика» в Большом? A. Башмета · B. Григоровича · C. Навки", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "50 000 rubli",
     "Сколько стоят самые дорогие билеты? A. 5 000 · B. 50 000 · C. 1 000 000", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "Мацуев",
     "Кто открыл «Площадь Искусств»? A. Башмет · B. Мацуев · C. Валиева", size=20, gap=8)
e.ex("B1", "Scelta multipla", "C", "1 e 2 gennaio",
     "Когда покажут «Песню года»? A. 5 декабря · B. 24 декабря · C. 1 и 2 января", size=20, gap=8)
e.head("B　ГЛАГОЛЫ И ФОРМЫ", 25)
e.bridge("Inserisci il verbo nella forma corretta.")
e.ex("B1", "Completamento di frasi", "идёт", "идти → идёт",
     "«Щелкунчик» ___ в Большом с 17 декабря. (идти)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completamento di frasi", "покажут", "показать → покажут",
     "Телеверсию «Песни года» ___ 1 и 2 января. (показать)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completamento di frasi", "начался", "начаться → начался",
     "Фестиваль «Площадь Искусств» ___ 10 декабря. (начаться)", instr="Completa", size=20, gap=8)
e.ex("A2", "Completamento di frasi", "идёт", "идти → идёт",
     "Ледовое шоу «Щелкунчик» ___ до 10 января. (идти)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completamento di frasi", "играет", "играть → играет",
     "Валиева ___ Крысиную королеву. (играть)", instr="Completa", size=20, gap=8)
e.head("C　КУЛЬТУРА", 25)
e.match_set("B1", "Abbinamento di parole",
            ["«Щелкунчик»", "«Декабрьские вечера»", "«Площадь Искусств»", "«Песня года»"],
            ["музыкальный фестиваль в Пушкинском музее",
             "балет в Большом театре с 17 декабря",
             "зимний фестиваль в Петербурге",
             "новогодняя телесъёмка 5 декабря"],
            ["b", "a", "c", "d"],
            ["«Щелкунчик» b", "«Serate» a", "«Piazza» c", "«Песня года» d"],
            instr="Collega le coppie")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Forma frasi corrette con le parole.")
e.ex("A2", "Costruzione di frasi", "Билеты продают только на сайте театра.", "Soggetto + verbo + luogo",
     "билеты / продают / только на сайте театра → ___", instr="Forma la frase", size=20, gap=8)
e.ex("A2", "Costruzione di frasi", "Валиева играет Крысиную королеву.", "Soggetto + verbo + complemento",
     "Валиева / играет / Крысиную королеву → ___", instr="Forma la frase", size=20, gap=8)
e.ex("B1", "Costruzione di frasi", "Фестиваль начался 10 декабря.", "Soggetto + verbo + tempo",
     "фестиваль / начался / 10 декабря → ___", instr="Forma la frase", size=20, gap=8)
e.ex("B1", "Costruzione di frasi", "Телеверсию покажут 1 и 2 января.", "Soggetto + verbo + tempo",
     "телеверсию / покажут / 1 и 2 января → ___", instr="Forma la frase", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · СПОРТ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("СПОРТ　SPORT", "Lucerna", "УРОВЕНЬ B1　Корнев: три золота + Овечкин: гол в Калгари")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 960, tag="P4-main")
f.title("Три золота Корнева и гол Овечкина в Калгари", 32)
f.byline("От спортивной редакции Lucerna　Уровень чтения: B1")
f.para("Чемпионат мира по плаванию на короткой воде прошёл в Пекине 1–6 декабря. Сборная России — 16 медалей: 3 золотые, 9 серебряных и 4 бронзовые — и четвёртое место. Корнев выиграл три золота: 50 метров баттерфляем, 100 метров вольным стилем и 100 метров комплексным плаванием.")
f.para("Все три золота — у Егора Корнева, 22 лет, из Петербурга. 2 декабря — 50 метров баттерфляем (21,31 секунды, рекорд чемпионатов), 3 декабря — 100 метров вольным стилем (44,66 секунды, рекорд Европы), 4 декабря — 100 метров комплексным плаванием (49,96 секунды, рекорд чемпионатов) — и победа над девятикратным олимпийским чемпионом Калебом Дресселом. Всего у Корнева семь медалей турнира.")
f.para("Впервые с 2019 года в честь российского пловца на чемпионате мира прозвучал российский гимн. А Министерство спорта назвало Корнева лучшим спортсменом года. Корнев — капитан сборной и претендент на звание лучшего пловца года по версии World Aquatics.")
f.para("А в хоккее — прощание легенды. Александр Овечкин, 41 год, проводит последний сезон в НХЛ — 22-й в лиге. 4 декабря в Эдмонтоне его серия без голов стала 21 матчем: он повторил антирекорд Уэйна Гретцки. А 5 декабря Овечкин забил в Калгари: «Вашингтон» выиграл 10:3, а серия из 21 матча без голов прервалась. Это был 1600-й матч Овечкина в НХЛ и его второй гол в сезоне.")
f.gloss("короткая вода una piscina di 25 metri · серия без голов partite senza gol segnati · антирекорд il peggior risultato.")
f.end_report()

bx = COLX[3]
kor = ["50 м баттерфляем — 21,31.",
       "100 м вольным стилем — 44,66.",
       "100 м комплексом — 49,96.",
       "Всего медалей — 7."]
sy4 = 200
sh4 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in kor) + 32
p.rect(bx, sy4, CW, sh4, fill=BOX)
yy4 = sy4 + 16
p.text(bx + 22, yy4 + 26, "КОРНЕВ: ТРИ ЗОЛОТА", 24, "sans", True, OLIVE)
yy4 += 52
for t in kor:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ovi = ["41 год, 22-й сезон в НХЛ.",
       "Гол — 12 октября, «Сиэтлу».",
       "21 матч без голов.",
       "1600-й матч — в Калгари."]
sy4b = sy4 + sh4 + 24
sh4b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ovi) + 32
p.rect(bx, sy4b, CW, sh4b, fill="#f0eee5")
yy4 = sy4b + 16
p.text(bx + 22, yy4 + 26, "ОВЕЧКИН: ЦИФРЫ", 24, "sans", True, OLIVE)
yy4 += 52
for t in ovi:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy4b + sh4b)

ty = 1000
p.text(MX, ty, "КУБОК ПЕРВОГО КАНАЛА: 9–13 ДЕКАБРЯ　Coppa del Primo Canale: 9–13 dicembre", 26, "sans", True, OLIVE)
fix16 = [
    ("Чт 10.12.", "Турнир 3×3"),
    ("Пт 11.12.", "Беларусь — Казахстан 3:2 (ОТ)"),
    ("Пт 11.12.", "Мастер-шоу"),
    ("Сб 12.12. 15:30", "«Россия 25» — Беларусь 5:2"),
    ("Вс 13.12.", "Матч легенд"),
    ("Вс 13.12. 15:30", "«Россия 25» — Казахстан 5:1"),
    ("Вс 13.12.", "Итоги: 1. «Россия 25» · 2. Беларусь · 3. Казахстан"),
]
half = (RIGHT - MX - 28) // 2
yy = ty + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = yy
    for i, (d, m) in enumerate(fix16[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty2 = yy + 24
p.text(MX, ty2, "КХЛ: 15–17 ДЕКАБРЯ　KHL: 15–17 dicembre", 26, "sans", True, OLIVE)
fix17 = [
    ("Вт 15.12. 19:30", "«Динамо» — «Спартак»"),
    ("Вт 15.12.", "«Сибирь» — СКА"),
    ("Вт 15.12.", "«Авангард» — «Барыс»"),
    ("Вт 15.12.", "«Адмирал» — «Амур»"),
    ("Ср 16.12.", "«Ак Барс» — «Салават Юлаев»"),
    ("Чт 17.12.", "«Авангард» — СКА"),
    ("Чт 17.12.", "«Динамо» — «Металлург»"),
]
yy = ty2 + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = yy
    for i, (d, m) in enumerate(fix17[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty3 = yy + 24
dy17 = p.para(MX, ty3 + 34, "Кубок Первого канала — к 80-летию отечественного хоккея. Турнир выиграла «Россия 25» — четвёртый год подряд: Беларусь обыграна 5:2, Казахстан — 5:1, а Беларусь в овертайме победила Казахстан 3:2. КХЛ вернулась после паузы. Дерби 15 декабря выиграл «Спартак» — 2:1 в гостях у «Динамо»: Сикьюра открыл счёт, Комтуа сравнял, а Котляров забил победную шайбу на 57-й минуте.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
print("P4 tables end", dy17)

ey = dy17 + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　ESERCIZI DELLA PAGINA 4", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Risposte a pagina 8 — cerca per numero di esercizio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Leggi il testo di pagina 4 e scegli la risposta corretta.")
e.ex("B1", "Scelta multipla", "B", "16 medaglie",
     "Сколько медалей у сборной России в Пекине? A. 7 · B. 16 · C. 21", size=19.5, gap=6)
e.ex("B1", "Scelta multipla", "C", "tre ori di Kornev",
     "Сколько золотых медалей у Корнева? A. Одна · B. Две · C. Три", size=19.5, gap=6)
e.ex("B1", "Scelta multipla", "A", "44,66 secondi",
     "Рекорд Европы Корнева — ___ секунды. A. 44,66 · B. 49,96 · C. 21,31", size=19.5, gap=6)
e.ex("B1", "Scelta multipla", "B", "a Calgary",
     "Где Овечкин забил 5 декабря? A. В Эдмонтоне · B. В Калгари · C. В Вашингтоне", size=19.5, gap=6)
e.ex("B1", "Scelta multipla", "C", "la partita numero 1600",
     "Какой по счёту матч в НХЛ сыграл Овечкин в Калгари? A. 1500-й · B. 1550-й · C. 1600-й", size=19.5, gap=6)
e.head("B　СЧЁТ И ДАТЫ", 25)
e.bridge("Inserisci i numeri e le ore di pagina 4.")
e.ex("A2", "Completamento di frasi", "3", "3 medaglie d'oro",
     "У сборной России в Пекине ___ золотые медали.", instr="Completa", size=19.5, gap=6)
e.ex("B1", "Completamento di frasi", "44,66", "44,66 secondi",
     "100 метров вольным стилем Корнев проплыл за ___ секунды.", instr="Completa", size=19.5, gap=6)
e.ex("B1", "Completamento di frasi", "49,96", "49,96 secondi",
     "100 метров комплексом — за ___ секунды.", instr="Completa", size=19.5, gap=6)
e.ex("A2", "Completamento di frasi", "21", "21 partite",
     "Серия Овечкина без голов — ___ матч.", instr="Completa", size=19.5, gap=6)
e.ex("B1", "Completamento di frasi", "10:3", "Washington — Calgary 10:3",
     "«Вашингтон» выиграл у «Калгари» ___.", instr="Completa", size=19.5, gap=6)
e.head("C　СПОРТСМЕНЫ", 25)
e.match_set("B1", "Abbinamento di parole",
            ["Корнев", "Овечкин", "Дрессел", "Гретцки"],
            ["девять олимпийских золотых медалей",
             "три золота в Пекине",
             "21 матч без голов в 1996/97 году",
             "второй гол в сезоне — в Калгари"],
            ["b", "d", "a", "c"],
            ["Kornev b", "Ovechkin d", "Dressel a", "Gretzky c"],
            instr="Collega le coppie")
e.head("D　ВРЕМЯ ГЛАГОЛА", 25)
e.bridge("Inserisci il verbo nella forma corretta.")
e.ex("B1", "Completamento di frasi", "выиграл", "выиграть → выиграл",
     "Корнев ___ три золота в Пекине. (выиграть)", instr="Completa", size=19.5, gap=6)
e.ex("B1", "Completamento di frasi", "повторил", "повторить → повторил",
     "Овечкин ___ антирекорд Гретцки. (повторить)", instr="Completa", size=19.5, gap=6)
e.ex("B1", "Completamento di frasi", "забил", "забить → забил",
     "5 декабря Овечкин ___ в Калгари. (забить)", instr="Completa", size=19.5, gap=6)
e.ex("B1", "Completamento di frasi", "прозвучал", "прозвучать → прозвучал",
     "Впервые с 2019 года российский гимн ___ на чемпионате мира. (прозвучать)", instr="Completa", size=19.5, gap=6)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
