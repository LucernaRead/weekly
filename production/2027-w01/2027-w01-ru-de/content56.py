# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · МОЛОДЁЖЬ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("МОЛОДЁЖЬ　JUGEND", "Lucerna", "УРОВЕНЬ B1　Школьные каникулы, игры и «Алиса»")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P5-feature")
f.title("Каникулы школьников: последняя неделя свободы", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B1")
f.para("У школьников зимние каникулы — с 31 декабря по 10 января, одиннадцать дней. Так рекомендует министерство школам, которые учатся по четвертям. В понедельник, 11 января, начинается третья четверть. Но у каждой школы свой календарь, поэтому точные даты проверяйте в своей школе.")
f.para("Неделя с 4 по 10 января — вторая половина каникул. Сначала ещё праздник: 6 января сочельник, 7 января Рождество, потом Святки с колядками. А 9 и 10 января уже пора потихоньку вспоминать про школу: рюкзак, расписание и ранний подъём в понедельник.")
f.para("Чем заняться? В кино всё ещё четыре семейные сказки, а 4 января вышел мультфильм «Грузовички». На катках спектакли и ночное катание, в Вологде до 9 января большой праздник, а в Москве до 10 января ярмарки. Выбор трудный — как всегда в каникулы.")
f.para("А на Святки раньше гадали: бросали валенок через ворота или лили воск в холодную воду и смотрели на фигуру. Сегодня гадание — в основном весёлая игра на вечеринке. В «Евгении Онегине» Пушкина так гадает Татьяна — прочитайте эту сцену по-русски, она короткая и красивая.")
f.para("А вы играете — или только смотрите кино? Во что вы играете зимой: в настольные игры дома, в хоккей во дворе или в игры на телефоне? И что вы спрашиваете у «Алисы» на каникулах: рецепт сочива, идею подарка или сказку? Напишите нам — лучшие письма мы напечатаем в VOL.12!")
f.para("План на последнюю неделю каникул — хорошая тренировка русского языка. Сначала напишите, что вы хотите: «Я хочу...». Потом — о чём мечтаете: «Я мечтаю...». А в конце дайте обещание на третью четверть: «Я обещаю читать по-русски каждый день».")
f.para("А если вы напишете письмо по-русски и пришлёте его нам, мы прочитаем его в редакции. Напишите три предложения: во что вы играете, что спрашиваете у «Алисы» и как катаетесь на коньках. Лучшие письма — на странице 7 следующего номера.")
f.gloss("четверть ein Viertel des Schuljahrs · гадание Wahrsagen: der Versuch, die Zukunft zu erfahren · валенок ein warmer Winterstiefel aus Filz.")
f.head("А ВЫ ЗНАЛИ?", 25)
f.para("Первоклассникам зимой положены ещё одни каникулы — в феврале, по рекомендации с 15 по 21 февраля. Маленьким ученикам нужен отдых чаще.")
f.para("А третья четверть — самая длинная в году. Поэтому последние дни каникул лучше провести на воздухе, а не только с телефоном. Согласны?")
f.gloss("рюкзак ein Schulrucksack · подъём das Aufstehen am Morgen.")
f.end_report()

ix = COLX[3]
facts = ["4 января — мультфильм «Грузовички».",
         "6 января — сочельник.",
         "7 января — Рождество, Святки.",
         "9 января — закрытие в Вологде.",
         "11 января — снова в школу."]
sy5 = 200
sh5 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy5, CW, sh5, fill=BOX)
yy5 = sy5 + 16
p.text(ix + 22, yy5 + 26, "НЕДЕЛЯ ШКОЛЬНИКА　DIE WOCHE", 20, "sans", True, OLIVE)
yy5 += 52
for t in facts:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
queries = ["я хочу + eine Sache: хочу книгу (ein Buch).",
           "я мечтаю + Verb: мечтаю летать (vom Fliegen träumen).",
           "я обещаю + Verb: обещаю читать (zu lesen versprechen).",
           "спасибо за + eine Sache: спасибо за подарок (danke für das Geschenk).",
           "с Рождеством! — Frohe Weihnachten!"]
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
p.text(ix + 22, yy5 + 26, "ИГРЫ И «АЛИСА»　SPIELE", 24, "sans", True, OLIVE)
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
e.bridge("Lesen Sie den Text auf Seite 5 und kreuzen Sie die richtige Antwort an.")
e.ex("A2", "Ankreuzen", "A", "11 Tage",
     "Сколько дней длятся школьные каникулы? A. 11 дней · B. 5 дней · C. 30 дней", size=23, gap=15)
e.ex("A2", "Ankreuzen", "B", "11. Januar",
     "Когда начинается третья четверть? A. 7 января · B. 11 января · C. 15 февраля", size=23, gap=15)
e.ex("B1", "Ankreuzen", "A", "4. Januar",
     "Когда вышел мультфильм «Грузовички»? A. 4 января · B. 7 января · C. 11 января", size=23, gap=15)
e.ex("B1", "Ankreuzen", "B", "vier Filme",
     "Сколько семейных сказок идёт в кино? A. Один · B. Четыре · C. Тринадцать", size=23, gap=15)
e.ex("A2", "Ankreuzen", "B", "im Februar",
     "Когда дополнительные каникулы у первоклассников? A. В январе · B. В феврале · C. В марте", size=23, gap=15)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Setzen Sie die Wörter von Seite 5 ein.")
e.ex("A2", "Ausfüllen", "четверть", "четверть = ein Teil des Jahres",
     "11 января начинается третья ___.", instr="Ausfüllen", size=23, gap=15)
e.ex("B1", "Ausfüllen", "рюкзак", "рюкзак = ein Schulrucksack",
     "Перед школой соберите ___.", instr="Ausfüllen", size=23, gap=15)
e.ex("B1", "Ausfüllen", "мечтаю", "мечтать → мечтаю",
     "Я ___ кататься быстро. (мечтать)", instr="Ausfüllen", size=23, gap=15)
e.ex("B1", "Ausfüllen", "рецепт", "рецепт = ein Rezept, wie man etwas kocht",
     "«Алиса» знает каждый ___.", instr="Ausfüllen", size=23, gap=15)
e.ex("B1", "Ausfüllen", "обещаю", "обещать → обещаю",
     "Я ___ читать по-русски каждый день. (обещать)", instr="Ausfüllen", size=23, gap=15)
e.head("C　НЕДЕЛЯ И ДАТЫ", 25)
e.match_set("B1", "Zuordnen",
            ["6 января", "7 января", "9 января", "11 января"],
            ["закрытие в Вологде",
             "сочельник",
             "снова в школу",
             "Рождество"],
            ["b", "d", "a", "c"],
            ["6 января — b", "7 января — d", "9 января — a", "11 января — c"],
            instr="Daten zuordnen")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Bringen Sie die Wörter in die richtige Reihenfolge.")
e.ex("B1", "Sätze bilden", "Праздник закрывают в Вологде.", "Subjekt + Verb + Ort",
     "праздник / закрывают / в Вологде → ___", instr="Sätze bilden", size=23, gap=15)
e.ex("A2", "Sätze bilden", "Дети пишут письма в редакцию.", "Subjekt + Verb + Objekt",
     "дети / пишут письма / в редакцию → ___", instr="Sätze bilden", size=23, gap=15)
e.ex("B1", "Sätze bilden", "Я мечтаю читать по-русски.", "Subjekt + Verb + Verb",
     "я / мечтаю / читать по-русски → ___", instr="Sätze bilden", size=23, gap=15)
e.ex("B1", "Sätze bilden", "«Грузовички» вышли 4 января.", "Subjekt + Verb + Zeit",
     "«Грузовички» / вышли / 4 января → ___", instr="Sätze bilden", size=23, gap=15)
e.end_report()
fbx = COLX[3]
p.rect(fbx, 2020, CW, 470, fill="#f0eee5")
p.text(fbx + 22, 2066, "ПЛАН НА 7 ЯНВАРЯ", 24, "sans", True, OLIVE)
yyf = 2112
for _ln in ["Утром — долгий завтрак дома.", "Днём — кино: «Чебурашка 3» с друзьями.", "Вечером — гости и колядки.", "А потом — прогулка и горячий чай.", "А какой план у вас? Напишите нам!"]:
    yyf = p.para(fbx + 22, yyf, _ln, 21.5, "serif", False, INK, CW - 44, 1.5) + 6
p.foot(5)
p.save(f"{OUT}/p5-molodezh.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · БОЛЬШОЙ РАЗБОР (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("БОЛЬШОЙ РАЗБОР　VERTIEFUNG", "Lucerna", "УРОВЕНЬ B2　Январь в цифрах: работа, отдых и деньги")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-main")
f.title("Январь в цифрах: отдыхаем больше, чем работаем", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B2")
f.para("В январе 2027 года тридцать один день, но рабочих из них только пятнадцать, а выходных и праздничных — шестнадцать. Причина проста: каникулы с 31 декабря по 10 января съедают первую треть месяца. Отдыхаем в январе больше, чем работаем, — такое бывает не каждый месяц.")
f.para("А деньги? С 1 января минимальный размер оплаты труда — МРОТ — составляет 28 935 рублей в месяц, на 1 842 рубля больше, чем год назад. Прожиточный минимум — 20 227 рублей: для работающих — 22 047, для пенсионеров — 17 395, для детей — 19 620 рублей. Это уже закон, цифры действуют.")
f.para("А вот пенсии в январе не меняются: их повышение запланировано на 1 февраля, на 6,8 процента, и ещё на 1 апреля, на 3,3 процента. Коммунальные тарифы 1 января тоже не растут: их индексация — с 1 июля. «Запланировано» и «вступает в силу» — не одно и то же.")
f.para("Та же разница — между планом и фактом — видна в кино. Четыре семейные сказки вышли 1 января, потому что каникулы длинные и семьи свободны. Прошлой зимой кинотеатры собрали за праздники больше десяти миллиардов рублей. А сколько соберут новые фильмы, мы узнаем только после 10 января.")
f.para("Хороший читатель всегда спрашивает: эта цифра уже действует или только запланирована? По каким правилам её считали? И когда мы узнаем результат? На этой неделе у нас есть все три типа цифр: закон с 1 января, план на февраль и апрель и результат кино после 10 января.")
f.para("Читать новости — значит различать: закон, план и результат, который ещё не наступил.")
f.gloss("вступать в силу in Kraft treten, zu gelten beginnen · запланировано geplant: Es gibt einen Plan, aber noch keine Tatsache · тариф ein Tarif, der Preis einer Leistung.")
f.end_report()

bx = COLX[3]
cal = ["4 января — понедельник, каникулы",
       "6 января — сочельник",
       "7 января — Рождество",
       "10 января — последний день каникул"]
sy6 = 200
sh6 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(bx, sy6, CW, sh6, fill=BOX)
yy6 = sy6 + 16
p.text(bx + 22, yy6 + 26, "НЕДЕЛЯ 04.01–10.01", 24, "sans", True, OLIVE)
yy6 += 52
for t in cal:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
pc = ["Действует: МРОТ 28 935 рублей с 1 января.",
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
p.text(MX, dy + 26, "НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ　DIE WOCHE TAG FÜR TAG", 26, "sans", True, OLIVE)
days = [("4", "пн"), ("5", "вт"), ("6", "ср"), ("7", "чт"), ("8", "пт"), ("9", "сб"), ("10", "вс")]
cellw = (RIGHT - MX) // 7
for i, (dn, wd) in enumerate(days):
    cx = MX + i * cellw
    if i >= 0:
        fillc = "#efe3bd"
    else:
        fillc = BOX
    p.rect(cx + 2, dy + 44, cellw - 4, 96, fill=fillc, stroke=LINE, sw=1.2)
    p.text(cx + cellw / 2, dy + 92, dn, 30, "serif", True, INK, anchor="middle")
    p.text(cx + cellw / 2, dy + 124, wd, 19, "sans", False, GREY, anchor="middle")
p.para(MX, dy + 168, "Gelb: die ganze Ferienwoche (4.–10. Januar); 7. Januar Weihnachten, 9.–10. Januar Wochenende.", 20, "serif", False, GREY, RIGHT - MX, 1.35)

chy = dy + 226
p.text(MX, chy + 26, "НОВЫЕ ЦИФРЫ С 1 ЯНВАРЯ 2027 ГОДА, РУБЛИ В МЕСЯЦ　NEUE ZAHLEN (RUBEL PRO MONAT)", 26, "sans", True, OLIVE)
p.text(MX, chy + 56, "Bundesweite Zahlen nach dem Gesetz; die Renten ändern sich im Januar nicht.", 19.5, "sans", False, OLIVE)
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
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　AUFGABEN AUF SEITE 6", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Antworten auf Seite 8 — suchen Sie die Aufgabe nach ihrer Nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　КАЛЕНДАРЬ И ДИАГРАММА", 25)
e.bridge("Sehen Sie sich Kalender und Diagramm an und antworten Sie.")
e.ex("B2", "Ankreuzen", "C", "7 Ferientage",
     "Сколько дней каникул в неделе 4–10 января? A. 2 · B. 4 · C. 7", size=20, gap=11)
e.ex("B2", "Ausfüllen", "15", "15 Arbeitstage",
     "В январе ___ рабочих дней.", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ankreuzen", "B", "der Mindestlohn 2027",
     "Какая цифра больше всех на диаграмме? A. Минимум для детей · B. МРОТ с 1 января 2027 года · C. Прожиточный минимум", size=20, gap=11)
e.ex("B2", "Ausfüllen", "28 935", "28 935 Rubel",
     "МРОТ с 1 января 2027 года — ___ рублей.", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "20 227", "20 227 Rubel",
     "Прожиточный минимум — ___ рублей.", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ankreuzen", "B", "1 842 Rubel",
     "Какая разница между 28 935 и 27 093? A. 842 рубля · B. 1 842 рубля · C. 2 842 рубля", size=20, gap=11)
e.head("B　ПО ТЕКСТУ", 25)
e.bridge("Setzen Sie die Wörter von Seite 6 ein.")
e.ex("B2", "Ausfüllen", "силу", "вступать в силу = in Kraft treten",
     "Новый МРОТ вступает в ___ 1 января. (сила)", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "запланировано", "запланировано = geplant",
     "Повышение пенсий ___ на февраль и апрель. (запланировать)", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "больше", "много → больше (mehr)",
     "МРОТ стал на 6,8 процента ___ . (много)", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "минимум", "прожиточный минимум = das Existenzminimum",
     "Прожиточный ___ для детей — 19 620 рублей.", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "длинные", "длинные каникулы = lange Ferien",
     "Сказки вышли 1 января, потому что каникулы ___ . (длинный)", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "результат", "результат = das Ergebnis",
     "___ кино мы узнаем после 10 января.", instr="Ausfüllen", size=20, gap=11)
e.ex("B1", "Ausfüllen", "рабочих", "15 Arbeitstage",
     "В январе пятнадцать ___ дней. (рабочий)", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "шестнадцать", "16 freie Tage",
     "Выходных и праздничных в январе — ___.", instr="Ausfüllen", size=20, gap=11)
e.head("C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Verbinden Sie die zwei Sätze zu einem.")
e.ex("B2", "Umschreiben", "Каникулы длинные, поэтому сказки вышли 1 января.", "поэтому = also, deshalb",
     "Каникулы длинные. Сказки вышли 1 января. → ___ (поэтому)", instr="Umschreiben", size=20, gap=11)
e.ex("B2", "Umschreiben", "МРОТ уже действует, а пенсии только запланированы.", "«а» = und/aber, ein Gegensatz",
     "МРОТ уже действует. Пенсии только запланированы. → ___ (а)", instr="Umschreiben", size=20, gap=11)
e.ex("B1", "Umschreiben", "Одни идут в кино, а другие остаются дома.", "«а» = und/aber, ein Gegensatz",
     "Одни идут в кино. Другие остаются дома. → ___ (а)", instr="Umschreiben", size=20, gap=11)
e.ex("B1", "Umschreiben", "Люди катаются или гуляют пешком.", "«или» = oder, eine Wahl",
     "Люди катаются. Люди гуляют пешком. → ___ (или)", instr="Umschreiben", size=20, gap=11)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-razbor.svg")
print("P6 saved, exercises so far:", len(REG))
