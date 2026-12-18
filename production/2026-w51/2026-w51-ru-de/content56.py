# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · МОЛОДЁЖЬ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("МОЛОДЁЖЬ　JUGEND", "Lucerna", "УРОВЕНЬ B1　Кино 17 декабря: «Дюна» и «Простоквашино»")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P5-feature")
f.title("«Дюна», «Простоквашино» и богатыри: кино 17 декабря", 32)
f.byline("От редакции Lucerna　Уровень чтения: B1")
f.para("В четверг, 17 декабря, в кино — сразу три премьеры: «Дюна: Часть третья» Дени Вильнёва, «Зима в Простоквашино» и «Три богатыря и Гуси-лебеди». В мире «Дюна» выходит 18 декабря: этот день уже назвали «Днём Дюны».")
f.para("«Дюна: Часть третья» — финал трилогии по «Мессии Дюны» Фрэнка Герберта: Пол Атрейдес возвращается через много лет после победы. В ролях — Тимоти Шаламе и Зендея. А «Зима в Простоквашино» выходит 17 декабря: Матроскин и Шарик поссорились и поделили дом, а дядя Фёдор едет в деревню мирить всех к Новому году.")
f.para("«Три богатыря и Гуси-лебеди» — новый мультфильм студии «Мельница»: гуси-лебеди похищают детей, а богатырям помогают Баба-яга и Кощей — побеждать придётся смекалкой, а не силой. А «Ёлки 13» вышли 10 декабря: за первый уикенд (10–13 декабря) картина возглавила прокат: 218,8 млн рублей и 428 тысяч зрителей — лучший старт серии за пять лет.")
f.para("А 1 января в кино — «Чебурашка 3»: третья часть главного семейного хита. А вы что посмотрите 17 декабря: «Дюну» или «Простоквашино»? А вы играете — или только смотрите кино? Напишите нам два предложения: во что вы играете и что спрашиваете у «Алисы»? Лучшие письма — в VOL.9!")
f.gloss("трилогия — drei Filme über eine Welt · смекалка — Klugheit und Einfallsreichtum · хит — ein sehr beliebter Film.")
f.head("А ВЫ СМОТРЕЛИ?", 25)
f.para("А вы смотрели первую часть «Простоквашино»? Она вышла 1 января 2026 года и собрала 2,46 миллиарда рублей. А «Чебурашка 2» — 6,24 миллиарда: это самый кассовый фильм года.")
f.para("А «Дюну» вы смотрели? Первая часть — про пустыню Арракис, вторая — про войну Пола Атрейдеса. Третья — про то, что было потом.")
f.gloss("кассовый — hat im Kino viel Geld eingebracht · пустыня — ein Ort ohne Wasser, nur mit Sand.")
f.end_report()

ix = COLX[3]
facts = ["«Дюна: Часть третья» — Вильнёв.",
         "«Зима в Простоквашино» — Андреасян.",
         "«Три богатыря» — студия «Мельница».",
         "В мире «Дюна» — 18 декабря.",
         "«Чебурашка 3» — 1 января."]
sy5 = 200
sh5 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy5, CW, sh5, fill=BOX)
yy5 = sy5 + 16
p.text(ix + 22, yy5 + 26, "КИНО 17 ДЕКАБРЯ", 24, "sans", True, OLIVE)
yy5 += 52
for t in facts:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
queries = ["Дядя Фёдор — Роман Панков.",
           "Мама — Лиза Моряк.",
           "Папа — Павел Прилучный.",
           "Печкин — Иван Охлобыстин.",
           "Матроскин — голос Антона Табакова."]
sy5b = sy5 + sh5 + 24
sh5b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in queries) + 32
p.rect(ix, sy5b, CW, sh5b, fill="#f0eee5")
yy5 = sy5b + 16
p.text(ix + 22, yy5 + 26, "«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО", 24, "sans", True, OLIVE)
yy5 += 52
for t in queries:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
alice = ["GTA VI — вышла 19 ноября.",
         "«Алиса» знает рецепты.",
         "Ваши письма — на странице 7."]
sy5c = sy5b + sh5b + 24
sh5c = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in alice) + 32
p.rect(ix, sy5c, CW, sh5c, fill=BOX)
yy5 = sy5c + 16
p.text(ix + 22, yy5 + 26, "ИГРЫ И «АЛИСА»", 24, "sans", True, OLIVE)
yy5 += 52
for t in alice:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 ends", sy5c + sh5c)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　AUFGABEN AUF SEITE 5", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Antworten auf Seite 8 — suchen Sie die Aufgabe nach ihrer Nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lesen Sie den Text auf Seite 5 und wählen Sie die richtige Antwort.")
e.ex("A2", "Ankreuzen", "A", "17. Dezember",
     "Когда выходят три фильма? A. 17 декабря · B. 10 декабря · C. 1 января", size=20, gap=8)
e.ex("A2", "Ankreuzen", "B", "Villeneuve",
     "Кто режиссёр «Дюны: Часть третья»? A. Андреасян · B. Вильнёв · C. Дмитриев", size=20, gap=8)
e.ex("B1", "Ankreuzen", "A", "Melnitsa",
     "Какая студия сделала «Трёх богатырей»? A. «Мельница» · B. «Мосфильм» · C. «Ленфильм»", size=20, gap=8)
e.ex("B1", "Ankreuzen", "B", "2,46 Milliarden",
     "Сколько собрало первое «Простоквашино»? A. 6,24 миллиарда · B. 2,46 миллиарда · C. 344 миллиона", size=20, gap=8)
e.ex("A2", "Ankreuzen", "B", "1. Januar",
     "Когда выходит «Чебурашка 3»? A. 17 декабря · B. 1 января · C. 10 декабря", size=20, gap=8)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Setzen Sie Wörter von Seite 5 ein.")
e.ex("A2", "Ausfüllen", "смекалкой", "смекалка — Klugheit und Einfallsreichtum",
     "Побеждать придётся ___, а не силой.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Ausfüllen", "трилогия", "трилогия — drei Filme",
     "«Дюна» — это ___.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Ausfüllen", "хит", "хит — ein beliebter Film",
     "«Чебурашка 2» — главный ___ года.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Ausfüllen", "рецепт", "рецепт — ein Rezept",
     "«Алиса» знает каждый ___.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Ausfüllen", "пустыня", "пустыня — ein Ort mit Sand",
     "Арракис — это ___.", instr="Ausfüllen", size=20, gap=8)
e.head("C　КИНО", 25)
e.match_set("B1", "Zuordnen",
            ["«Дюна»", "«Простоквашино»", "«Три богатыря»", "«Чебурашка 3»"],
            ["третья часть — 1 января",
             "финал трилогии Вильнёва",
             "мультфильм студии «Мельница»",
             "Матроскин и Шарик поссорились"],
            ["b", "d", "c", "a"],
            ["«Dune» b", "«Prostokwaschino» d", "«Bogatyri» c", "«Tscheburaschka» a"],
            instr="Zuordnen")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Bilden Sie aus den Wörtern richtige Sätze.")
e.ex("B1", "Sätze bilden", "Три фильма выходят 17 декабря.", "Subjekt + Verb + Zeit",
     "три фильма / выходят / 17 декабря → ___", instr="Sätze bilden", size=20, gap=8)
e.ex("A2", "Sätze bilden", "Матроскин и Шарик поссорились.", "Subjekt + Verb",
     "Матроскин и Шарик / поссорились → ___", instr="Sätze bilden", size=20, gap=8)
e.ex("B1", "Sätze bilden", "Дядя Фёдор едет в деревню.", "Subjekt + Verb + Ort",
     "дядя Фёдор / едет / в деревню → ___", instr="Sätze bilden", size=20, gap=8)
e.ex("B1", "Sätze bilden", "«Чебурашка 3» выходит 1 января.", "Subjekt + Verb + Zeit",
     "«Чебурашка 3» / выходит / 1 января → ___", instr="Sätze bilden", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-molodezh.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · БОЛЬШОЙ РАЗБОР (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("БОЛЬШОЙ РАЗБОР　VERTIEFUNG", "Lucerna", "УРОВЕНЬ B2　Наука: нейросеть ищет палладий")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-main")
f.title("Нейросеть ищет палладий, а ДНК рассказывает историю", 32)
f.byline("От редакции Lucerna　Уровень чтения: B2")
f.para("Российские учёные научили нейросеть искать палладий — редкий металл, без которого не сделать многие лекарства. Нейросеть нашла палладий в данных масс-спектрометрии: прибор показывает состав смеси, а нейросеть — где в ней палладий. О работе сообщили 2 декабря: она вышла в журнале Nature Communications 11 сентября.")
f.para("Сначала алгоритм разбирает спектр на отдельные ионы, потом нейросеть смотрит на их узор и решает: есть здесь палладий или нет. Метод нашёл палладий в концентрации всего 10 наномоль на литр — это один грамм в тысяче тонн воды. Авторы — Сколтех и Институт органической химии имени Зелинского РАН.")
f.para("А ещё учёные прочитали больше 260 древних геномов из древнерусских захоронений IX–XIII веков: ДНК рассказывает, кто жил на этих землях тысячу лет назад. Результаты готовят к публикации в научных журналах. Наука — это тоже история: только по костям и генам, а не по летописям.")
f.para("Что это меняет? Лекарства и агрохимикаты делать быстрее и точнее, а историю — понимать глубже. Вопрос недели: что нейросеть найдёт следующей — новый металл или новую болезнь? А пока — учите слова: «нейросеть», «спектр», «геном».")
f.gloss("масс-спектрометрия — eine Methode zur Analyse der Zusammensetzung · геном — die gesamte Erbinformation · летопись — ein altes Buch über Geschichte.")
f.end_report()

bx = COLX[3]
cal = ["14 декабря — новый номер Lucerna",
       "15 декабря — КХЛ: дерби в Москве",
       "17 декабря — «Щелкунчик» и кино",
       "18 декабря — «Роза Хутор»: сезон"]
sy6 = 200
sh6 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(bx, sy6, CW, sh6, fill=BOX)
yy6 = sy6 + 16
p.text(bx + 22, yy6 + 26, "НЕДЕЛЯ 14.12–20.12", 24, "sans", True, OLIVE)
yy6 += 52
for t in cal:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
pc = ["За: нейросеть ищет палладий примерно в 8 раз быстрее.",
      "Против: без человека нейросеть — только инструмент."]
sy6b = sy6 + sh6 + 24
sh6b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in pc) + 32
p.rect(bx, sy6b, CW, sh6b, fill="#f0eee5")
yy6 = sy6b + 16
p.text(bx + 22, yy6 + 26, "ЗА И ПРОТИВ　Dafür & dagegen", 24, "sans", True, OLIVE)
yy6 += 52
for t in pc:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", sy6b + sh6b)

dy = 1300
p.text(MX, dy + 26, "НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ　DIE WOCHE TAG FÜR TAG", 26, "sans", True, OLIVE)
days = [("14", "пн"), ("15", "вт"), ("16", "ср"), ("17", "чт"), ("18", "пт"), ("19", "сб"), ("20", "вс")]
cellw = (RIGHT - MX) // 7
for i, (dn, wd) in enumerate(days):
    cx = MX + i * cellw
    if i >= 5:
        fillc = "#efe3bd"
    else:
        fillc = BOX
    p.rect(cx + 2, dy + 44, cellw - 4, 96, fill=fillc, stroke=LINE, sw=1.2)
    p.text(cx + cellw / 2, dy + 92, dn, 30, "serif", True, INK, anchor="middle")
    p.text(cx + cellw / 2, dy + 124, wd, 19, "sans", False, GREY, anchor="middle")
p.para(MX, dy + 168, "Светлое — будни (14–18 декабря) · жёлтое — выходные (19–20 декабря).", 20, "serif", False, GREY, RIGHT - MX, 1.35)

chy = dy + 226
p.text(MX, chy + 26, "ЧЕМ ЗАЙМУТСЯ НА КАНИКУЛАХ?　УЧЕБНЫЕ ДАННЫЕ　ÜBUNGSDATEN", 26, "sans", True, OLIVE)
p.text(MX, chy + 56, "Это учебный опрос редакции для упражнений — не настоящая статистика. Dies ist eine Übungsumfrage der Redaktion — keine echte Statistik.", 19.5, "sans", False, OLIVE)
chart = [("Каток и лыжи", 34), ("Кино и театр", 27),
         ("Дома с книгой", 21), ("В гости к Деду Морозу", 18)]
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
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　AUFGABEN AUF SEITE 6", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Antworten auf Seite 8 — suchen Sie die Aufgabe nach ihrer Nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　КАЛЕНДАРЬ И ДИАГРАММА", 25)
e.bridge("Schauen Sie auf den Kalender und das Diagramm und antworten Sie.")
e.ex("B2", "Ankreuzen", "B", "2 freie Tage",
     "Сколько выходных дней в неделе 14–20 декабря? A. 0 · B. 2 · C. 5", size=20, gap=8)
e.ex("B2", "Ausfüllen", "5", "5 Arbeitstage",
     "На этой неделе ___ рабочих дней.", instr="Ausfüllen", size=20, gap=8)
e.ex("B2", "Ankreuzen", "B", "die Eisbahn und die Ski",
     "По учебным данным, больше всего людей... A. пойдут в кино · B. пойдут на каток и лыжи · C. поедут к Деду Морозу", size=20, gap=8)
e.ex("B2", "Ausfüllen", "27", "27%",
     "По учебным данным, кино и театром займутся ___ % людей.", instr="Ausfüllen", size=20, gap=8)
e.ex("B2", "Ausfüllen", "18", "18%",
     "По учебным данным, в гости к Деду Морозу поедут ___ % людей.", instr="Ausfüllen", size=20, gap=8)
e.ex("B2", "Ankreuzen", "B", "15. Dezember",
     "Когда дерби «Динамо» — «Спартак» в КХЛ? A. 14 декабря · B. 15 декабря · C. 17 декабря", size=20, gap=8)
e.head("B　ПО ТЕКСТУ", 25)
e.bridge("Setzen Sie Wörter von Seite 6 ein.")
e.ex("B2", "Ausfüllen", "ищет", "искать → ищет",
     "Нейросеть ___ палладий в спектре. (искать)", instr="Ausfüllen", size=20, gap=8)
e.ex("B2", "Ausfüllen", "показывает", "показывать → показывает",
     "Прибор ___ состав смеси. (показывать)", instr="Ausfüllen", size=20, gap=8)
e.ex("B2", "Ausfüllen", "рассказывает", "рассказывать → рассказывает",
     "ДНК ___ историю. (рассказывать)", instr="Ausfüllen", size=20, gap=8)
e.ex("B2", "Ausfüllen", "готовят", "готовить → готовят",
     "Результаты ___ к публикации. (готовить)", instr="Ausfüllen", size=20, gap=8)
e.ex("B2", "Ausfüllen", "быстрее", "быстро → быстрее",
     "Лекарства делать ___ и точнее. (быстро)", instr="Ausfüllen", size=20, gap=8)
e.ex("B2", "Ausfüllen", "геном", "геном — Erbinformation",
     "___ — вся наследственная информация.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Ausfüllen", "рабочие", "Arbeitstage",
     "14–18 декабря — ___ дни. (рабочий)", instr="Ausfüllen", size=20, gap=8)
e.ex("B2", "Ausfüllen", "тысяче", "in tausend Tonnen Wasser",
     "Один грамм — в ___ тонн воды. (тысяча)", instr="Ausfüllen", size=20, gap=8)
e.head("C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Verbinden Sie zwei Sätze zu einem.")
e.ex("B2", "Umschreiben", "Нейросеть ищет палладий сама, поэтому учёные экономят время.", "поэтому — also, daher",
     "Нейросеть ищет палладий сама. Учёные экономят время. → ___ (поэтому)", instr="Umschreiben", size=20, gap=8)
e.ex("B2", "Umschreiben", "ДНК рассказывает историю, а летописи рассказывают её иначе.", "«а» — markiert einen Gegensatz",
     "ДНК рассказывает историю. Летописи рассказывают её иначе. → ___ (а)", instr="Umschreiben", size=20, gap=8)
e.ex("B1", "Umschreiben", "Одни идут на каток, а другие едут в горы.", "«а» — markiert einen Gegensatz",
     "Одни идут на каток. Другие едут в горы. → ___ (а)", instr="Umschreiben", size=20, gap=8)
e.ex("B1", "Umschreiben", "Люди смотрят кино или идут в театр.", "«или» — oder",
     "Люди смотрят кино. Люди идут в театр. → ___ (или)", instr="Umschreiben", size=20, gap=8)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-razbor.svg")
print("P6 saved, exercises so far:", len(REG))
