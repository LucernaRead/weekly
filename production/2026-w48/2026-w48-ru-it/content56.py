# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · МОЛОДЁЖЬ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("МОЛОДЁЖЬ　GIOVANI", "Lucerna", "УРОВЕНЬ B1　«Чёрная пятница»: 27 ноября　«Black Friday»: 27 novembre")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P5-feature")
f.title("«Чёрная пятница»: 27 ноября", 32)
f.byline("От редакции Lucerna　Уровень чтения: B1")
f.para("В пятницу, 27 ноября, — «чёрная пятница»: большая распродажа в конце ноября. А в понедельник, 30 ноября, — «Киберпонедельник». В России «чёрную пятницу» проводят с 2013 года, а скидки на маркетплейсах идут весь ноябрь.")
f.para("Когда и где? На Ozon — с 13 ноября по 2 декабря, на Wildberries — с 16 по 30 ноября: это главная распродажа года на площадке. В «М.Видео» акции идут с 12 ноября, на «Яндекс Маркете» — предварительно с 25 по 27 ноября, на Lamoda — с 27 по 30 ноября.")
f.para("А 25 ноября — Всемирный день отказа от покупок: день без покупок, прямо перед «чёрной пятницей». Хороший вопрос: мне это правда нужно — или просто скидка?")
f.para("Умный покупатель не спешит: сначала список, потом цены, потом промокод. Проверьте старую цену: «скидка 90%» не всегда значит, что товар дешёвый. И помните: промокоды на электронику действуют обычно всего 4–7 дней. Если товар не подошёл, его можно вернуть.")
f.gloss("прямо перед subito prima · правда нужно serve davvero · старая цена il vecchio prezzo.")
f.head("А ЧТО ПОДАРИТЬ МАМЕ?", 25)
f.para("29 ноября — День матери, через два дня после «чёрной пятницы». Хороший план: купить подарок 27 ноября — и подарить 29 ноября. Цветы, открытка — или то, что мама давно хотела. Если подарок заказать в интернете, он придёт посылкой. Посылку нужно отследить, получить и проверить.")
f.para("А вы уже составили список? Напишите нам: что вы купите на «чёрную пятницу» — и что подарите маме?")
f.gloss("через два дня tra due giorni · давно хотела desiderato da tempo.")
f.end_report()

ix = COLX[3]
image(p, "market.jpg", ix, 200, CW, 280)
cy5 = caption(p, ix, 480, CW, "На рынке: свежие овощи и фрукты. Покупки — тоже выбор: сравнить цены и не спешить.",
              "Фото: Престон Керес (USDA) — общественное достояние (Wikimedia Commons)")
facts = ["«Чёрная пятница» — 27 ноября.",
         "Ozon: 13 ноября – 2 декабря.",
         "Wildberries: 16–30 ноября.",
         "«М.Видео»: с 12 ноября.",
         "«Яндекс Маркет»: 25–27 ноября.",
         "«Киберпонедельник» — 30 ноября."]
sy5 = cy5 + 24
sh5 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy5, CW, sh5, fill=BOX)
yy5 = sy5 + 16
p.text(ix + 22, yy5 + 26, "ЧЁРНАЯ ПЯТНИЦА: ДАТЫ", 24, "sans", True, OLIVE)
yy5 += 52
for t in facts:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 ends", sy5 + sh5)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　ESERCIZI DI PAGINA 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　I livelli possono essere mescolati; cerca per numero di esercizio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Leggi la pagina 5 e scegli la risposta corretta.")
e.ex("A2", "Scelta multipla", "B", "Il Black Friday del calendario è venerdì 27 novembre",
     "Календарная дата «чёрной пятницы» в 2026 году — это... A. 16 ноября · B. 27 ноября · C. 30 ноября", size=20, gap=8)
e.ex("A2", "Scelta multipla", "A", "Giornata del non acquisto il 25 novembre",
     "День отказа от покупок — это... A. 25 ноября · B. 27 ноября · C. 30 ноября", size=20, gap=8)
e.ex("B1", "Scelta multipla", "C", "Black Friday su Wildberries: 16–30 novembre",
     "«Чёрная пятница» на Wildberries идёт... A. 13 ноября – 2 декабря · B. 25–27 ноября · C. 16–30 ноября", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "Il Cyber Monday è il 30 novembre",
     "«Киберпонедельник» будет... A. 27 ноября · B. 30 ноября · C. 12 ноября", size=20, gap=8)
e.ex("A2", "Scelta multipla", "A", "In Russia il Black Friday esiste dal 2013",
     "В России «чёрную пятницу» проводят... A. с 2013 года · B. с 2025 года · C. с 2016 года", size=20, gap=8)
e.head("B　СЛОВА ПОКУПОК", 25)
e.bridge("Completa con le parole della pagina 5.")
e.ex("A2", "Completare", "распродажа", "распродажа = grande vendita",
     "«Чёрная пятница» — большая ___.", instr="Completare", size=20, gap=8)
e.ex("B1", "Completare", "вернуть", "вернуть = restituire",
     "Если товар не подошёл, его можно ___.", instr="Completare", size=20, gap=8)
e.ex("A2", "Completare", "промокод", "промокод = un codice promozionale",
     "Проверьте срок: ___ действует 4–7 дней.", instr="Completare", size=20, gap=8)
e.ex("B1", "Completare", "подарок", "подарок = regalo",
     "Купите ___ маме на День матери.", instr="Completare", size=20, gap=8)
e.ex("B1", "Completare", "скидка", "скидка = sconto",
     "«___ 90%» не всегда значит, что товар дешёвый.", instr="Completare", size=20, gap=8)
e.head("C　ПОКУПКИ", 25)
e.match_set("B1", "Abbinamento",
            ["распродажа", "возврат", "промокод", "скидка"],
            ["код со скидкой",
             "товар возвращают в магазин",
             "цена ниже обычной",
             "большая продажа со скидками"],
            ["d", "b", "a", "c"],
            ["Grande vendita d", "reso b", "codice promozionale a", "Sconto c"],
            instr="Abbina")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Forma frasi corrette con le parole.")
e.ex("B1", "Frasi", "Сначала список, потом цены, потом промокод.", "Prima la lista, poi i prezzi, poi il codice promozionale",
     "сначала / список, / потом / цены, / потом / промокод → ___", instr="Frasi", size=20, gap=8)
e.ex("A2", "Frasi", "Купите подарок маме 27 ноября.", "verbo + oggetto + tempo",
     "купите / подарок маме / 27 ноября → ___", instr="Frasi", size=20, gap=8)
e.ex("B1", "Frasi", "Промокод действует 4–7 дней.", "Soggetto + verbo + tempo",
     "промокод / действует / 4–7 дней → ___", instr="Frasi", size=20, gap=8)
e.ex("B1", "Frasi", "Не спешите с покупкой.", "Imperativo negativo: не спешите",
     "не спешите / с покупкой → ___", instr="Frasi", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-molodezh.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · БОЛЬШОЙ РАЗБОР (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("БОЛЬШОЙ РАЗБОР　APPROFONDIMENTO", "Lucerna", "УРОВЕНЬ B2　Неделя 23–29 ноября: как её прожить　La settimana dal 23 al 29 novembre: come viverla")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-main")
f.title("Неделя 23–29 ноября: как её прожить", 32)
f.byline("От редакции Lucerna　Уровень чтения: B2")
f.para("Неделя с 23 по 29 ноября — обычная: пять рабочих дней, а потом выходные. Никаких праздников посреди недели, никаких коротких дней. Такие недели — самые частые в году, и именно они задают ритм жизни.")
f.para("В ноябре 20 рабочих дней и 10 выходных. Профессиональные праздники — День моржа, День информации — не меняют календарь: они не дают выходных. Поэтому обычная неделя — это честные пять дней работы и учёбы.")
f.para("Как прожить такую неделю хорошо? Планируйте: в понедельник — самое трудное, в среду — середина, а в пятницу — уже почти выходные. Вечером в четверг можно пойти в кино: 26 ноября — «Голодные игры»! А в субботу — выспаться и посмотреть футбол: начинается 16-й тур! А в воскресенье — поздравить маму.")
f.para("Обычная неделя — это ещё и время подарков: «чёрная пятница» 27 ноября, а День матери — 29 ноября. Купите подарок в пятницу — и подарите в воскресенье. И не забудьте: ночью уже мороз до −7 градусов.")
f.gloss("задают ритм danno il ritmo · честные veri, autentici · середина il mezzo.")
f.end_report()

bx = COLX[3]
cal = ["23–27 ноября — пять рабочих дней",
       "24 ноября — День моржа (вторник)",
       "27 ноября — «чёрная пятница»",
       "28–29 ноября — выходные + 16-й тур"]
sy6 = 200
sh6 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(bx, sy6, CW, sh6, fill=BOX)
yy6 = sy6 + 16
p.text(bx + 22, yy6 + 26, "НЕДЕЛЯ 23–29 НОЯБРЯ", 24, "sans", True, OLIVE)
yy6 += 52
for t in cal:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
pc = ["За: ритм ровный, ничего не сбивается.",
      "Против: ни одного праздника посреди недели."]
sy6b = sy6 + sh6 + 24
sh6b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in pc) + 32
p.rect(bx, sy6b, CW, sh6b, fill="#f0eee5")
yy6 = sy6b + 16
p.text(bx + 22, yy6 + 26, "ЗА И ПРОТИВ　PRO E CONTRO", 24, "sans", True, OLIVE)
yy6 += 52
for t in pc:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", sy6b + sh6b)

dy = 1300
p.text(MX, dy + 26, "НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ　LA SETTIMANA GIORNO PER GIORNO", 26, "sans", True, OLIVE)
days = [("23", "пн"), ("24", "вт"), ("25", "ср"), ("26", "чт"), ("27", "пт"), ("28", "сб"), ("29", "вс")]
cellw = (RIGHT - MX) // 7
for i, (dn, wd) in enumerate(days):
    cx = MX + i * cellw
    if i in (5, 6):
        fillc = "#efe3bd"
    else:
        fillc = BOX
    p.rect(cx + 2, dy + 44, cellw - 4, 96, fill=fillc, stroke=LINE, sw=1.2)
    p.text(cx + cellw / 2, dy + 92, dn, 30, "serif", True, INK, anchor="middle")
    p.text(cx + cellw / 2, dy + 124, wd, 19, "sans", False, GREY, anchor="middle")
p.para(MX, dy + 168, "Светлое — рабочие дни (23–27 ноября) · жёлтое — выходные (28–29 ноября) · праздников посреди недели нет.", 20, "serif", False, GREY, RIGHT - MX, 1.35)

chy = dy + 226
p.text(MX, chy + 26, "ЧЕМ ЗАЙМУТСЯ НА ЭТОЙ НЕДЕЛЕ?　УЧЕБНЫЕ ДАННЫЕ　DATI DI ESERCIZIO", 26, "sans", True, OLIVE)
p.text(MX, chy + 56, "Это учебный опрос редакции для упражнений — не настоящая статистика. Questo è un sondaggio di esercizio della redazione — non statistiche vere.", 19.5, "sans", False, OLIVE)
chart = [("Покупки и подарки", 34), ("Работа и учёба", 30),
         ("Кино и книги", 16), ("Спорт и прогулки", 20)]
yy = chy + 84
for lab, val in chart:
    w_px = round(val * 600 / 38)
    p.text(MX, yy + 24, lab, 21.5, "serif", False, INK)
    p.rect(MX + 620, yy + 2, w_px, 30, fill=OLIVE)
    p.text(MX + 620 + w_px + 14, yy + 24, f"{val}%", 21.5, "sans", True, OLIVE)
    yy += 46
print("P6 chart ends", yy)

ey = yy + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　ESERCIZI DI PAGINA 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　I livelli possono essere mescolati; cerca per numero di esercizio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　КАЛЕНДАРЬ И ДИАГРАММА", 25)
e.bridge("Rispondi usando la striscia-calendario e il grafico di esercizio.")
e.ex("B2", "Scelta multipla", "B", "2 giorni liberi nella settimana (sabato e domenica)",
     "Сколько выходных дней в неделе 23–29 ноября? A. 0 · B. 2 · C. 5", size=20, gap=8)
e.ex("B2", "Completare", "5", "5 giorni lavorativi nella settimana",
     "На этой неделе ___ рабочих дней.", instr="Completare", size=20, gap=8)
e.ex("B2", "Scelta multipla", "B", "Dati di esercizio: acquisti e regali in testa",
     "По учебным данным, больше всего людей... A. пойдут в кино · B. займутся покупками и подарками · C. займутся спортом", size=20, gap=8)
e.ex("B2", "Completare", "30", "Dati di esercizio: 30%",
     "По учебным данным, работой и учёбой займутся ___ % людей.", instr="Completare", size=20, gap=8)
e.ex("B2", "Completare", "16", "Dati di esercizio: 16%",
     "По учебным данным, кино и книгами займутся ___ % людей.", instr="Completare", size=20, gap=8)
e.ex("B2", "Scelta multipla", "B", "Le feste professionali non danno giorni liberi",
     "Профессиональные праздники... A. дают выходной · B. не меняют календарь · C. переносят выходные", size=20, gap=8)
e.head("B　ПО ТЕКСТУ", 25)
e.bridge("Completa con le parole della pagina 6.")
e.ex("B2", "Completare", "ритм", "ритм = il ritmo",
     "Обычные недели задают ___ жизни.", instr="Completare", size=20, gap=8)
e.ex("B2", "Completare", "середина", "середина недели = metà settimana",
     "Среда — ___ недели.", instr="Completare", size=20, gap=8)
e.ex("B2", "Completare", "ровный", "ровный ритм = un ritmo regolare",
     "Ритм обычной недели — ___.", instr="Completare", size=20, gap=8)
e.ex("B2", "Completare", "пять", "Cinque giorni lavorativi di fila: пять дней",
     "Обычная неделя — это ___ рабочих дней подряд.", instr="Completare", size=20, gap=8)
e.ex("B1", "Completare", "рабочие", "рабочие дни = giorni lavorativi",
     "Понедельник–пятница — ___ дни.", instr="Completare", size=20, gap=8)
e.ex("B2", "Completare", "посреди", "посреди = in mezzo",
     "Праздников ___ недели нет.", instr="Completare", size=20, gap=8)
e.ex("B2", "Completare", "выспаться", "выспаться = dormire bene, riposarsi",
     "В субботу можно ___.", instr="Completare", size=20, gap=8)
e.ex("B2", "Completare", "мороз", "мороз = gelo intenso",
     "Ночью уже ___ до −7 градусов.", instr="Completare", size=20, gap=8)
e.head("C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Unisci le due frasi in una sola.")
e.ex("B2", "Trasformazione", "Неделя обычная, поэтому ритм ровный.", "поэтому = perciò",
     "Неделя обычная. Ритм ровный. → ___ (поэтому)", instr="Trasformazione", size=20, gap=8)
e.ex("B2", "Trasformazione", "В четверг можно пойти в кино, а в воскресенье — поздравить маму.", "а marca un contrasto",
     "В четверг можно пойти в кино. В воскресенье — поздравить маму. → ___ (а)", instr="Trasformazione", size=20, gap=8)
e.ex("B1", "Trasformazione", "Одни покупают подарки, а другие остаются дома.", "а marca un contrasto",
     "Одни покупают подарки. Другие остаются дома. → ___ (а)", instr="Trasformazione", size=20, gap=8)
e.ex("B1", "Trasformazione", "Люди проверяют цены или покупают подарки.", "или = o",
     "Люди проверяют цены. Люди покупают подарки. → ___ (или)", instr="Trasformazione", size=20, gap=8)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-razbor.svg")
print("P6 saved, exercises so far:", len(REG))
