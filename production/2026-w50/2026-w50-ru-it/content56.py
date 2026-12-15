# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · МОЛОДЁЖЬ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("МОЛОДЁЖЬ", "Lucerna", "УРОВЕНЬ B1　GTA VI, ИИ-агенты и новогодние песни")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P5-feature")
f.title("GTA VI, Алиса и новогодние песни", 32)
f.byline("От редакции Lucerna　Уровень чтения: B1")
f.para("GTA VI вышла 19 ноября — и почти через три недели после релиза о ней всё ещё говорят: мемы, стримы из Вайс-Сити, поиски PS5. Игра — в топе поисковых запросов «Яндекса»: люди спрашивают «Вышла ли гта 6?»")
f.para("Играть можно только на PS5 и Xbox Series X|S: версии для компьютера нет. В России игра официально не продаётся, а российской картой её не оплатить — поэтому многие смотрят стримы и слушают саундтрек: он — на вершине чартов Billboard.")
f.para("А ещё в топе — нейросети. 26 ноября Сбер представил GigaChat 4: он сам планирует работу, пользуется инструментами и выполняет многошаговые задачи. А 24 ноября «Яндекс» показал Пин с Алисой AI — носимое устройство за 19 990 рублей: оно записывает разговоры и делает резюме встреч.")
f.para("В «Алисе AI» есть режим «Действуй!»: агенты ищут цены, бронируют столики и вызывают такси. Пока это бета: доступ открывают постепенно, а официальный запуск — в декабре. А в чартах — новогодние песни: «Новогодняя» «Дискотеки Аварии», «Зима в сердце» «Моей Мишель» и «Опять метель».")
f.gloss("саундтрек — musica di un gioco o di un film · бронировать — prenotare in anticipo · резюме — riassunto.")
f.head("А ВЫ ИГРАЕТЕ?", 25)
f.para("А вы играете в GTA VI — или только смотрите стримы? А «Алисой» пользуетесь: что вы любите спрашивать у «Алисы» — домашку или рецепты?")
f.para("Напишите нам два предложения: во что вы играете и что спрашиваете у «Алисы»? Лучшие письма — в VOL.8!")
f.gloss("домашка — compiti a casa (colloquiale) · рецепт — come preparare un piatto.")
f.end_report()

ix = COLX[3]
facts = ["GTA VI вышла 19 ноября.",
         "Только PS5 и Xbox, ПК нет.",
         "В России официально не продаётся.",
         "Саундтрек — в топе чартов.",
         "Мемы, стримы, поиски PS5.",
         "В топе запросов — «Вышла ли гта 6?»"]
sy5 = 200
sh5 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy5, CW, sh5, fill=BOX)
yy5 = sy5 + 16
p.text(ix + 22, yy5 + 26, "GTA VI: КОРОТКО", 24, "sans", True, OLIVE)
yy5 += 52
for t in facts:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
queries = ["GigaChat 4 — 26 ноября.",
           "Пин с Алисой AI — 24 ноября.",
           "«Действуй!»: цены, столики, такси.",
           "Нейросети — в топе вторую неделю."]
sy5b = sy5 + sh5 + 24
sh5b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in queries) + 32
p.rect(ix, sy5b, CW, sh5b, fill="#f0eee5")
yy5 = sy5b + 16
p.text(ix + 22, yy5 + 26, "ИИ-АГЕНТЫ НЕДЕЛИ", 24, "sans", True, OLIVE)
yy5 += 52
for t in queries:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
alice = ["«Новогодняя» — «Дискотека Авария».",
         "«Зима в сердце» — «Моя Мишель».",
         "«Опять метель» — Гагарина и MIRAVI."]
sy5c = sy5b + sh5b + 24
sh5c = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in alice) + 32
p.rect(ix, sy5c, CW, sh5c, fill=BOX)
yy5 = sy5c + 16
p.text(ix + 22, yy5 + 26, "ПЕСНИ ДЕКАБРЯ", 24, "sans", True, OLIVE)
yy5 += 52
for t in alice:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 ends", sy5c + sh5c)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, EX_NOTE, 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Leggi l'articolo di pagina 5 e scegli la risposta giusta.")
e.ex("A2", "Scelta multipla", "A", "19 novembre",
     "Когда вышла GTA VI? A. 19 ноября · B. 10 декабря · C. 1 декабря", size=20, gap=8)
e.ex("A2", "Scelta multipla", "A", "PS5",
     "Что ищут россияне после релиза? A. PS5 · B. Каток · C. Ярмарку", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "GigaChat 4",
     "Что представил Сбер 26 ноября? A. Новый каток · B. GigaChat 4 · C. Новый сериал", size=20, gap=8)
e.ex("B1", "Scelta multipla", "A", "registra conversazioni",
     "Что делает Пин с Алисой AI? A. Записывает разговоры · B. Показывает кино · C. Готовит обед", size=20, gap=8)
e.ex("A2", "Scelta multipla", "B", "«Moya Mishel»",
     "Кто исполняет песню «Зима в сердце»? A. «Дискотека Авария» · B. «Моя Мишель» · C. Гагарина и MIRAVI", size=20, gap=8)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Inserisci le parole di pagina 5.")
e.ex("A2", "Completamento di frasi", "стрим", "стрим — video del gioco",
     "___ из Вайс-Сити: видео из игры.", instr="Completamento di frasi", size=20, gap=8)
e.ex("B1", "Completamento di frasi", "мем", "мем — battuta su internet",
     "___ про GTA VI: шутка в интернете.", instr="Completamento di frasi", size=20, gap=8)
e.ex("B1", "Completamento di frasi", "бронируют", "бронировать — prenotano",
     "Агенты ___ столики в кафе. (бронировать)", instr="Completamento di frasi", size=20, gap=8)
e.ex("B1", "Completamento di frasi", "резюме", "резюме — riassunto",
     "Пин делает ___ встреч.", instr="Completamento di frasi", size=20, gap=8)
e.ex("B1", "Completamento di frasi", "рецепт", "рецепт — come preparare",
     "«Алиса» знает каждый ___.", instr="Completamento di frasi", size=20, gap=8)
e.head("C　ИНТЕРНЕТ", 25)
e.match_set("B1", "Abbinamento di parole",
            ["стрим", "мем", "саундтрек", "агент"],
            ["музыка из игры или фильма",
             "видео из игры в интернете",
             "программа, которая действует сама",
             "шутка в интернете"],
            ["b", "d", "a", "c"],
            ["стрим — b", "мем — d", "саундтрек — a", "агент — c"],
            instr="Abbina")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Forma frasi corrette con le parole.")
e.ex("B1", "Costruzione di frasi", "Россияне ищут PS5.", "soggetto + verbo + oggetto",
     "россияне / ищут / PS5 → ___", instr="Costruzione di frasi", size=20, gap=8)
e.ex("A2", "Costruzione di frasi", "GigaChat 4 планирует работу.", "soggetto + verbo + oggetto",
     "GigaChat 4 / планирует / работу → ___", instr="Costruzione di frasi", size=20, gap=8)
e.ex("B1", "Costruzione di frasi", "Алиса бронирует столики.", "soggetto + verbo + oggetto",
     "Алиса / бронирует / столики → ___", instr="Costruzione di frasi", size=20, gap=8)
e.ex("B1", "Costruzione di frasi", "Не ждите версию для компьютера.", "negazione + verbo + oggetto",
     "не ждите / версию для компьютера → ___", instr="Costruzione di frasi", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-molodezh.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · БОЛЬШОЙ РАЗБОР (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("БОЛЬШОЙ РАЗБОР", "Lucerna", "УРОВЕНЬ B2　ИИ-агенты и добрые дела")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-main")
f.title("ИИ-агенты: что они уже делают за нас", 32)
f.byline("От редакции Lucerna　Уровень чтения: B2")
f.para("В ноябре в России появились ИИ-агенты: программы, которые не просто отвечают на вопросы, а сами действуют. GigaChat 4 сам планирует работу, пользуется инструментами и выполняет многошаговые задачи. «ГигаАгент» читает почту и календарь и предлагает помощь сам.")
f.para("«Яндекс» показал Пин — носимое устройство с Алисой AI за 19 990 рублей: оно записывает разговоры и делает резюме встреч. А режим «Действуй!» в Алисе AI ищет цены, бронирует столики и вызывает такси. Пока это бета: доступ открывают постепенно.")
f.para("Что это меняет? С одной стороны, агенты экономят время: они помнят встречи, ищут билеты и сравнивают цены. С другой стороны, они знают о нас очень много: почту, календарь, разговоры. Вопрос недели: что мы готовы поручить машине, а что — нет?")
f.para("А в декабре в Москве — «Зима добрых дел»: с 1 декабря работают акции «Добрая ёлка» и «Исполни желание». 32 «Домика добра» принимают подарки для детей 3–17 лет: в центре — с 1 декабря, в других районах — с 11 декабря, до 28 февраля. А 5–6 декабря на Болотной площади прошёл фестиваль «Город неравнодушных»: ярмарка некоммерческих организаций, мастер-классы и игровые площадки; вырученные средства — на поддержку подопечных фондов.")
f.gloss("поручить — dare un incarico · экономить время — spendere meno tempo · благотворительный — per aiutare gli altri.")
f.end_report()

bx = COLX[3]
cal = ["7 декабря — итоги 17-го тура: «Динамо» первое",
       "10 декабря — три премьеры сразу",
       "11 декабря — «Домики добра» в районах",
       "12 декабря — День Конституции, рабочий день; ярмарки в Петербурге"]
sy6 = 200
sh6 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(bx, sy6, CW, sh6, fill=BOX)
yy6 = sy6 + 16
p.text(bx + 22, yy6 + 26, "НЕДЕЛЯ 07.12–13.12", 24, "sans", True, OLIVE)
yy6 += 52
for t in cal:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
pc = ["За: агенты экономят время и помнят всё.",
      "Против: агенты знают о нас слишком много."]
sy6b = sy6 + sh6 + 24
sh6b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in pc) + 32
p.rect(bx, sy6b, CW, sh6b, fill="#f0eee5")
yy6 = sy6b + 16
p.text(bx + 22, yy6 + 26, "ЗА И ПРОТИВ", 24, "sans", True, OLIVE)
yy6 += 52
for t in pc:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", sy6b + sh6b)

dy = 1300
p.text(MX, dy + 26, "НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ", 26, "sans", True, OLIVE)
days = [("7", "пн"), ("8", "вт"), ("9", "ср"), ("10", "чт"), ("11", "пт"), ("12", "сб"), ("13", "вс")]
cellw = (RIGHT - MX) // 7
for i, (dn, wd) in enumerate(days):
    cx = MX + i * cellw
    if i == 6:
        fillc = "#efe3bd"
    elif i == 5:
        fillc = "#dce6c3"
    else:
        fillc = BOX
    p.rect(cx + 2, dy + 44, cellw - 4, 96, fill=fillc, stroke=LINE, sw=1.2)
    p.text(cx + cellw / 2, dy + 92, dn, 30, "serif", True, INK, anchor="middle")
    p.text(cx + cellw / 2, dy + 124, wd, 19, "sans", False, GREY, anchor="middle")
p.para(MX, dy + 168, "Светлое — будни (7–11 декабря) · жёлтое — выходной (13 декабря) · зелёное — 12 декабря, суббота, рабочий день (День Конституции).", 20, "serif", False, GREY, RIGHT - MX, 1.35)

chy = dy + 226
p.text(MX, chy + 26, "ЧЕМ ЗАЙМУТСЯ НА ЭТОЙ НЕДЕЛЕ?　УЧЕБНЫЕ ДАННЫЕ", 26, "sans", True, OLIVE)
p.text(MX, chy + 56, "Это учебный опрос редакции для упражнений — не настоящая статистика.", 19.5, "sans", False, OLIVE)
chart = [("Катки и ярмарки", 32), ("Кино и премьеры", 28),
         ("Подарки и добрые дела", 22), ("Спорт по ТВ", 18)]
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
p.text(MX, ey + 28, "УПРАЖНЕНИЯ", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, EX_NOTE, 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　КАЛЕНДАРЬ И ДИАГРАММА", 25)
e.bridge("Guarda il calendario e il grafico e rispondi.")
e.ex("B2", "Scelta multipla", "B", "1 giorno libero",
     "Сколько выходных дней в неделе 7–13 декабря? A. 0 · B. 1 · C. 2", size=20, gap=8)
e.ex("B2", "Completamento di frasi", "6", "6 giorni lavorativi",
     "На этой неделе ___ рабочих дней.", instr="Completamento di frasi", size=20, gap=8)
e.ex("B2", "Scelta multipla", "B", "piste e fiere",
     "По учебным данным, больше всего людей... A. пойдут в кино · B. пойдут на катки и ярмарки · C. займутся спортом по ТВ", size=20, gap=8)
e.ex("B2", "Completamento di frasi", "28", "28%",
     "По учебным данным, кино и премьерами займутся ___ % людей.", instr="Completamento di frasi", size=20, gap=8)
e.ex("B2", "Completamento di frasi", "22", "22%",
     "По учебным данным, подарками и добрыми делами займутся ___ % людей.", instr="Completamento di frasi", size=20, gap=8)
e.ex("B2", "Scelta multipla", "B", "11 dicembre",
     "Когда «Домики добра» открываются в районах? A. 1 декабря · B. 11 декабря · C. 28 февраля", size=20, gap=8)
e.head("B　ПО ТЕКСТУ", 25)
e.bridge("Inserisci le parole di pagina 6.")
e.ex("B2", "Completamento di frasi", "планирует", "планировать — pianifica",
     "GigaChat 4 сам ___ работу. (планировать)", instr="Completamento di frasi", size=20, gap=8)
e.ex("B2", "Completamento di frasi", "записывает", "записывать — registra",
     "Пин ___ разговоры. (записывать)", instr="Completamento di frasi", size=20, gap=8)
e.ex("B2", "Completamento di frasi", "экономят", "экономить — risparmiano",
     "Агенты ___ время. (экономить)", instr="Completamento di frasi", size=20, gap=8)
e.ex("B2", "Completamento di frasi", "благотворительная", "iniziativa di beneficenza",
     "«Добрая ёлка» — это ___ акция. (благотворительный)", instr="Completamento di frasi", size=20, gap=8)
e.ex("B2", "Completamento di frasi", "много", "moltissimo",
     "Агенты знают о нас очень ___.", instr="Completamento di frasi", size=20, gap=8)
e.ex("B2", "Completamento di frasi", "поручить", "поручить — dare un incarico",
     "Что мы готовы ___ машине? (поручить)", instr="Completamento di frasi", size=20, gap=8)
e.ex("B1", "Completamento di frasi", "рабочий", "giorno lavorativo",
     "12 декабря — ___ день. (рабочий)", instr="Completamento di frasi", size=20, gap=8)
e.ex("B2", "Completamento di frasi", "февраля", "fino al 28 febbraio",
     "«Домики добра» работают до 28 ___.", instr="Completamento di frasi", size=20, gap=8)
e.head("C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Unisci le due frasi in una sola.")
e.ex("B2", "Riscrittura", "GigaChat 4 планирует работу сам, поэтому он экономит время.", "поэтому — vuol dire «quindi»",
     "GigaChat 4 планирует работу сам. Он экономит время. → ___ (поэтому)", instr="Riscrittura", size=20, gap=8)
e.ex("B2", "Riscrittura", "Агенты знают о нас много, а мы решаем, что им поручить.", "«а» — contrapposizione",
     "Агенты знают о нас много. Мы решаем, что им поручить. → ___ (а)", instr="Riscrittura", size=20, gap=8)
e.ex("B1", "Riscrittura", "Одни идут на каток, а другие помогают волонтёрам.", "«а» — contrapposizione",
     "Одни идут на каток. Другие помогают волонтёрам. → ___ (а)", instr="Riscrittura", size=20, gap=8)
e.ex("B1", "Riscrittura", "Люди смотрят кино или идут на ярмарку.", "«или» — scelta",
     "Люди смотрят кино. Люди идут на ярмарку. → ___ (или)", instr="Riscrittura", size=20, gap=8)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-razbor.svg")
print("P6 saved, exercises so far:", len(REG))
