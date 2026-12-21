# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · МОЛОДЁЖЬ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("МОЛОДЁЖЬ　YOUNG PEOPLE", "Lucerna", "УРОВЕНЬ B1　Письма Деду Морозу и поезд в Москве")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P5-feature")
f.title("Пять миллионов писем: что просят у Деда Мороза", 32)
f.byline("From the Lucerna editors　Reading level: B1")
f.para("В Великий Устюг, дом Деда Мороза, за все годы пришло уже около пяти миллионов писем: в конце ноября их было больше 5,1 миллиона, а в начале декабря — около 5,2 миллиона. В ноябре, в самое горячее время, почта Деда Мороза получала до пяти тысяч писем в день — бумажных и электронных.")
f.para("Что просят дети в этом году? Не только игрушки. Многие пишут о чудесах: хотят уметь летать, читать мысли или иметь кота, который умеет говорить. А онлайн-письма чаще всего пишут из Перми, Москвы, Петербурга и Кузбасса. Взрослые, кстати, тоже пишут — и тоже просят не только вещи.")
f.para("А поезд Деда Мороза на этой неделе идёт через пять городов: в понедельник, 28 декабря, он в Иванове, во вторник — в Череповце, в среду — в Вологде, новогодней столице. В четверг, 31 декабря, поезд будет в Ярославле: там он и встретит Новый год. А 2 и 3 января поезд стоит в Москве, на Киевском вокзале. [TO-FILL: точное время остановок поезда на этой неделе — проверить перед печатью.]")
f.para("1 января у молодёжи трудный выбор: четыре фильма в кино в один день. «Чебурашка 3» — для всей семьи, «Умка» — для маленьких, а «Хоттабыч» и «Волшебник Изумрудного города» — для тех, кто любит волшебство. Какой фильм выберете вы и почему? Напишите нам два предложения.")
f.para("А вы играете — или только смотрите кино? Во что вы играете зимой: в настольные игры дома, в хоккей во дворе или в игры на телефоне? И что вы спрашиваете у «Алисы» перед Новым годом: рецепт оливье, идею подарка или сказку? Напишите нам — лучшие письма мы напечатаем в VOL.11!")
f.para("Письмо Деду Морозу — хорошая тренировка русского языка. Сначала напишите, кто вы и откуда. Потом — что вы хотите: «Я хочу...», «Я мечтаю...». А в конце дайте обещание: «Я обещаю читать по-русски каждый день». Так письмо становится планом на новый год.")
f.para("А если вы напишете письмо по-русски и пришлёте его нам, мы прочитаем его в редакции. Напишите три предложения: что вы хотите, о чём мечтаете и что обещаете себе в 2027 году. Лучшие письма — на странице 7 следующего номера, рядом с письмами о коньках, играх и «Алисе».")
f.gloss("чудо a miracle, something that does not happen in ordinary life · волшебство magic in fairy tales · тренировка practice, exercises for learning.")
f.head("А ВЫ ЗНАЛИ?", 25)
f.para("Великий Устюг — дом Деда Мороза. Поэтому поезд 30 декабря останавливается в Вологде, в столице его области, а Новый год встречает в Ярославле.")
f.para("А бумажное письмо идёт дольше электронного, зато его можно украсить рисунком. Что выберете вы: бумагу и конверт или сообщение на телефоне?")
f.gloss("конверт an envelope for a letter · украсить to decorate, to make beautiful.")
f.end_report()

ix = COLX[3]
facts = ["28 декабря — Иваново, 09:00–14:00.",
         "29 декабря — Череповец.",
         "30 декабря — Вологда.",
         "31 декабря — Ярославль, Новый год.",
         "2–3 января — Москва, Киевский вокзал."]
sy5 = 200
sh5 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy5, CW, sh5, fill=BOX)
yy5 = sy5 + 16
p.text(ix + 22, yy5 + 26, "ПОЕЗД: ПЯТЬ ГОРОДОВ", 24, "sans", True, OLIVE)
yy5 += 52
for t in facts:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
queries = ["я хочу + a thing: хочу книгу (I want a book).",
           "я мечтаю + verb: мечтаю летать (I dream of flying).",
           "я обещаю + verb: обещаю читать (I promise to read).",
           "спасибо за + a thing: спасибо за подарок (thank you for the present).",
           "с Новым годом! — Happy New Year!"]
sy5b = sy5 + sh5 + 24
sh5b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in queries) + 32
p.rect(ix, sy5b, CW, sh5b, fill="#f0eee5")
yy5 = sy5b + 16
p.text(ix + 22, yy5 + 26, "ХОЧУ, МЕЧТАЮ, ОБЕЩАЮ", 24, "sans", True, OLIVE)
yy5 += 52
for t in queries:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
alice = ["Игры: во что вы играете зимой?",
         "«Алиса» знает рецепты и сказки.",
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
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　PAGE 5 EXERCISES", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Answers on page 8 — find the exercise by its number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Read the text on page 5 and choose the right answer.")
e.ex("A2", "Multiple choice", "A", "about 5.2 million",
     "Сколько писем пришло Деду Морозу к началу декабря? A. Около 5,2 миллиона · B. Пять тысяч · C. Пятьдесят", size=23, gap=15)
e.ex("A2", "Multiple choice", "B", "in Yaroslavl",
     "Где поезд Деда Мороза встретит Новый год? A. В Вологде · B. В Ярославле · C. В Москве", size=23, gap=15)
e.ex("B1", "Multiple choice", "A", "2 and 3 January",
     "Когда поезд стоит в Москве? A. 2 и 3 января · B. 28 и 29 декабря · C. 31 декабря", size=23, gap=15)
e.ex("B1", "Multiple choice", "B", "four films",
     "Сколько семейных фильмов выйдет 1 января? A. Один · B. Четыре · C. Тринадцать", size=23, gap=15)
e.ex("A2", "Multiple choice", "B", "30 December",
     "Когда поезд приедет в Вологду? A. 28 декабря · B. 30 декабря · C. 2 января", size=23, gap=15)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Fill in with words from page 5.")
e.ex("A2", "Sentence completion", "чудо", "чудо = a miracle",
     "Дети просят у Деда Мороза настоящее ___.", instr="Fill in", size=23, gap=15)
e.ex("B1", "Sentence completion", "конверт", "конверт = an envelope for a letter",
     "Бумажное письмо кладут в ___.", instr="Fill in", size=23, gap=15)
e.ex("B1", "Sentence completion", "мечтаю", "мечтать → мечтаю",
     "Я ___ уметь летать. (мечтать)", instr="Fill in", size=23, gap=15)
e.ex("B1", "Sentence completion", "рецепт", "рецепт = a recipe, how to cook something",
     "«Алиса» знает каждый ___.", instr="Fill in", size=23, gap=15)
e.ex("B1", "Sentence completion", "обещаю", "обещать → обещаю",
     "Я ___ читать по-русски каждый день. (обещать)", instr="Fill in", size=23, gap=15)
e.head("C　МАРШРУТ ПОЕЗДА", 25)
e.match_set("B1", "Matching",
            ["28 декабря", "30 декабря", "31 декабря", "2 января"],
            ["Ярославль, Новый год",
             "Иваново",
             "Москва, Киевский вокзал",
             "Вологда"],
            ["b", "d", "a", "c"],
            ["28 December b", "30 December d", "31 December a", "2 January c"],
            instr="Match the dates and cities")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Put the words in the right order.")
e.ex("B1", "Sentence building", "Поезд останавливается в Вологде.", "subject + verb + place",
     "поезд / останавливается / в Вологде → ___", instr="Build the sentence", size=23, gap=15)
e.ex("A2", "Sentence building", "Дети пишут письма Деду Морозу.", "subject + verb + object",
     "дети / пишут письма / Деду Морозу → ___", instr="Build the sentence", size=23, gap=15)
e.ex("B1", "Sentence building", "Я мечтаю читать по-русски.", "subject + verb + verb",
     "я / мечтаю / читать по-русски → ___", instr="Build the sentence", size=23, gap=15)
e.ex("B1", "Sentence building", "«Чебурашка 3» выходит 1 января.", "subject + verb + time",
     "«Чебурашка 3» / выходит / 1 января → ___", instr="Build the sentence", size=23, gap=15)
e.end_report()
fbx = COLX[3]
p.rect(fbx, 2020, CW, 470, fill="#f0eee5")
p.text(fbx + 22, 2066, "ПЛАН НА 1 ЯНВАРЯ", 24, "sans", True, OLIVE)
yyf = 2112
for _ln in ["Утром — забег обещаний, 2027 метров.", "Днём — кино: «Чебурашка 3» с друзьями.", "Вечером — «Песня года» по телевизору.", "А потом — прогулка и горячий чай.", "А какой план у вас? Напишите нам!"]:
    yyf = p.para(fbx + 22, yyf, _ln, 21.5, "serif", False, INK, CW - 44, 1.5) + 6
p.foot(5)
p.save(f"{OUT}/p5-molodezh.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · БОЛЬШОЙ РАЗБОР (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("БОЛЬШОЙ РАЗБОР　IN DEPTH", "Lucerna", "УРОВЕНЬ B2　Новые цифры года и почему сказки выходят 1 января")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-main")
f.title("С 1 января — новые цифры: что вступает в силу", 32)
f.byline("From the Lucerna editors　Reading level: B2")
f.para("1 января меняются не только календари на стене. С 1 января 2027 года минимальный размер оплаты труда — МРОТ — составляет 28 935 рублей в месяц. Год назад он был 27 093 рубля: разница — 1 842 рубля, или 6,8 процента. Это уже закон: цифра вступает в силу в первый день года.")
f.para("Прожиточный минимум с 1 января — 20 227 рублей: для работающих людей — 22 047 рублей, для пенсионеров — 17 395 рублей, для детей — 19 620 рублей. А вот пенсии в январе не меняются: их повышение запланировано на 1 февраля и 1 апреля, и точные цифры ещё не названы. «Запланировано» и «вступает в силу» — не одно и то же.")
f.para("Та же разница — между планом и фактом — видна в кино. 1 января выходят четыре семейные сказки, потому что каникулы длинные и семьи свободны. Первые фильмы о Чебурашке собрали около 6,8 и 6,1 миллиарда рублей, поэтому студии хотят именно этот день. А сколько соберут новые фильмы, мы узнаем только после 3 января.")
f.para("И ещё одна цифра недели — десять часов. Именно столько времени полночь 31 декабря идёт по одиннадцати часовым поясам страны: от Камчатки, где Новый год наступает в 15:00 по московскому времени, до Калининграда, где в Москве уже час ночи. Одна ночь — а даты в разных городах в один момент разные.")
f.para("Хороший читатель всегда спрашивает: эта цифра уже действует или только запланирована? По каким правилам её считали? И когда мы узнаем результат? На этой неделе у нас есть все три типа цифр: закон с 1 января, план на февраль и апрель и результат кино, который будет известен после 3 января.")
f.para("Читать новости — значит различать: закон, план и результат, который ещё не наступил.")
f.gloss("вступать в силу to come into force, to start to apply · запланировано planned: there is a plan, but it is not yet a fact · прожиточный минимум the subsistence minimum, the least money needed to live on.")
f.end_report()

bx = COLX[3]
cal = ["28 декабря — понедельник, работа",
       "30 декабря — последний рабочий день",
       "31 декабря — каникулы и полночь",
       "1 января — праздник и четыре фильма"]
sy6 = 200
sh6 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(bx, sy6, CW, sh6, fill=BOX)
yy6 = sy6 + 16
p.text(bx + 22, yy6 + 26, "НЕДЕЛЯ 28.12–03.01", 24, "sans", True, OLIVE)
yy6 += 52
for t in cal:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
pc = ["Вступает в силу: МРОТ 28 935 рублей с 1 января.",
      "Запланировано: пенсии — 1 февраля и 1 апреля."]
sy6b = sy6 + sh6 + 24
sh6b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in pc) + 32
p.rect(bx, sy6b, CW, sh6b, fill="#f0eee5")
yy6 = sy6b + 16
p.text(bx + 22, yy6 + 26, "ФАКТ ИЛИ ПЛАН?", 24, "sans", True, OLIVE)
yy6 += 52
for t in pc:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", sy6b + sh6b)

dy = 1300
p.text(MX, dy + 26, "НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ　THE WEEK DAY BY DAY", 26, "sans", True, OLIVE)
days = [("28", "пн"), ("29", "вт"), ("30", "ср"), ("31", "чт"), ("1", "пт"), ("2", "сб"), ("3", "вс")]
cellw = (RIGHT - MX) // 7
for i, (dn, wd) in enumerate(days):
    cx = MX + i * cellw
    if i >= 3:
        fillc = "#efe3bd"
    else:
        fillc = BOX
    p.rect(cx + 2, dy + 44, cellw - 4, 96, fill=fillc, stroke=LINE, sw=1.2)
    p.text(cx + cellw / 2, dy + 92, dn, 30, "serif", True, INK, anchor="middle")
    p.text(cx + cellw / 2, dy + 124, wd, 19, "sans", False, GREY, anchor="middle")
p.para(MX, dy + 168, "Pale: working days (28–30 December) · yellow: the holidays (31 December – 3 January).", 20, "serif", False, GREY, RIGHT - MX, 1.35)

chy = dy + 226
p.text(MX, chy + 26, "НОВЫЕ ЦИФРЫ С 1 ЯНВАРЯ 2027 ГОДА, РУБЛИ В МЕСЯЦ　NEW FIGURES (ROUBLES A MONTH)", 26, "sans", True, OLIVE)
p.text(MX, chy + 56, "Federal figures set by law; pensions do not change in January.", 19.5, "sans", False, OLIVE)
chart = [("МРОТ в 2026 году", 27093), ("МРОТ с 1 января 2027 года", 28935),
         ("Прожиточный минимум", 20227), ("Минимум для детей", 19620)]
yy = chy + 84
for lab, val in chart:
    w_px = round(val * 600 / 30000)
    p.text(MX, yy + 24, lab, 21.5, "serif", False, INK)
    p.rect(MX + 620, yy + 2, w_px, 30, fill=OLIVE)
    p.text(MX + 620 + w_px + 14, yy + 24, f"{val:,}".replace(",", " "), 21.5, "sans", True, OLIVE)
    yy += 46
print("P6 chart ends", yy)

ey = yy + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　PAGE 6 EXERCISES", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Answers on page 8 — find the exercise by its number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　КАЛЕНДАРЬ И ДИАГРАММА", 25)
e.bridge("Look at the calendar and the chart and answer.")
e.ex("B2", "Multiple choice", "B", "4 days of holidays",
     "Сколько дней каникул в неделе 28 декабря — 3 января? A. 2 · B. 4 · C. 7", size=20, gap=11)
e.ex("B2", "Sentence completion", "3", "3 working days",
     "На этой неделе ___ рабочих дня.", instr="Fill in", size=20, gap=11)
e.ex("B2", "Multiple choice", "B", "the 2027 minimum wage",
     "Какая цифра больше всех на диаграмме? A. Минимум для детей · B. МРОТ с 1 января 2027 года · C. Прожиточный минимум", size=20, gap=11)
e.ex("B2", "Sentence completion", "28 935", "28,935 roubles",
     "МРОТ с 1 января 2027 года — ___ рублей.", instr="Fill in", size=20, gap=11)
e.ex("B2", "Sentence completion", "20 227", "20,227 roubles",
     "Прожиточный минимум — ___ рублей.", instr="Fill in", size=20, gap=11)
e.ex("B2", "Multiple choice", "B", "1,842 roubles",
     "Какая разница между 28 935 и 27 093? A. 842 рубля · B. 1 842 рубля · C. 2 842 рубля", size=20, gap=11)
e.head("B　ПО ТЕКСТУ", 25)
e.bridge("Fill in with words from page 6.")
e.ex("B2", "Sentence completion", "силу", "вступать в силу = to come into force",
     "Новый МРОТ вступает в ___ 1 января. (сила)", instr="Fill in", size=20, gap=11)
e.ex("B2", "Sentence completion", "запланировано", "запланировано = planned",
     "Повышение пенсий ___ на февраль и апрель. (запланировать)", instr="Fill in", size=20, gap=11)
e.ex("B2", "Sentence completion", "больше", "много → больше (more)",
     "МРОТ стал на 6,8 процента ___ . (много)", instr="Fill in", size=20, gap=11)
e.ex("B2", "Sentence completion", "минимум", "прожиточный минимум = the subsistence minimum",
     "Прожиточный ___ для детей — 19 620 рублей.", instr="Fill in", size=20, gap=11)
e.ex("B2", "Sentence completion", "длинные", "длинные каникулы = long holidays",
     "Сказки выходят 1 января, потому что каникулы ___ . (длинный)", instr="Fill in", size=20, gap=11)
e.ex("B2", "Sentence completion", "результат", "результат = the result",
     "___ кино мы узнаем после 3 января.", instr="Fill in", size=20, gap=11)
e.ex("B1", "Sentence completion", "рабочие", "рабочие дни = working days",
     "28–30 декабря — ___ дни. (рабочий)", instr="Fill in", size=20, gap=11)
e.ex("B2", "Sentence completion", "десять", "ten hours",
     "Полночь идёт по стране ___ часов.", instr="Fill in", size=20, gap=11)
e.head("C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Join the two sentences into one.")
e.ex("B2", "Rewrite", "Каникулы длинные, поэтому сказки выходят 1 января.", "поэтому = so, therefore",
     "Каникулы длинные. Сказки выходят 1 января. → ___ (поэтому)", instr="Rewrite", size=20, gap=11)
e.ex("B2", "Rewrite", "МРОТ уже действует, а пенсии только запланированы.", "«а» = and/but, a contrast",
     "МРОТ уже действует. Пенсии только запланированы. → ___ (а)", instr="Rewrite", size=20, gap=11)
e.ex("B1", "Rewrite", "Одни идут в кино, а другие остаются дома.", "«а» = and/but, a contrast",
     "Одни идут в кино. Другие остаются дома. → ___ (а)", instr="Rewrite", size=20, gap=11)
e.ex("B1", "Rewrite", "Люди бегут или идут пешком.", "«или» = or, a choice",
     "Люди бегут. Люди идут пешком. → ___ (или)", instr="Rewrite", size=20, gap=11)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-razbor.svg")
print("P6 saved, exercises so far:", len(REG))
