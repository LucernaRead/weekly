# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · МОЛОДЁЖЬ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("МОЛОДЁЖЬ　GIOVANI", "Lucerna", "УРОВЕНЬ B1　Письма Деду Морозу и поезд в Москве")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P5-feature")
f.title("Пять миллионов писем: что просят у Деда Мороза", 32)
f.byline("Dalla redazione Lucerna　Livello di lettura: B1")
f.para("В Великий Устюг, дом Деда Мороза, за все годы пришло уже около пяти миллионов писем: в конце ноября их было больше 5,1 миллиона, а в начале декабря — около 5,2 миллиона. В ноябре, в самое горячее время, почта Деда Мороза получала до пяти тысяч писем в день — бумажных и электронных.")
f.para("Что просят дети в этом году? Не только игрушки. Многие пишут о чудесах: хотят уметь летать, читать мысли или иметь кота, который умеет говорить. А онлайн-письма чаще всего пишут из Перми, Москвы, Петербурга и Кузбасса. Взрослые, кстати, тоже пишут — и тоже просят не только вещи.")
f.para("А поезд Деда Мороза на этой неделе идёт через пять городов: в понедельник, 28 декабря, он в Иванове, во вторник — в Череповце, в среду — в Вологде, новогодней столице. В четверг, 31 декабря, поезд будет в Ярославле: там он и встретит Новый год. А 2 и 3 января поезд стоит в Москве, на Киевском вокзале. [TO-FILL: точное время остановок поезда на этой неделе — проверить перед печатью.]")
f.para("1 января у молодёжи трудный выбор: четыре фильма в кино в один день. «Чебурашка 3» — для всей семьи, «Умка» — для маленьких, а «Хоттабыч» и «Волшебник Изумрудного города» — для тех, кто любит волшебство. Какой фильм выберете вы и почему? Напишите нам два предложения.")
f.para("А вы играете — или только смотрите кино? Во что вы играете зимой: в настольные игры дома, в хоккей во дворе или в игры на телефоне? И что вы спрашиваете у «Алисы» перед Новым годом: рецепт оливье, идею подарка или сказку? Напишите нам — лучшие письма мы напечатаем в VOL.11!")
f.para("Письмо Деду Морозу — хорошая тренировка русского языка. Сначала напишите, кто вы и откуда. Потом — что вы хотите: «Я хочу...», «Я мечтаю...». А в конце дайте обещание: «Я обещаю читать по-русски каждый день». Так письмо становится планом на новый год.")
f.para("А если вы напишете письмо по-русски и пришлёте его нам, мы прочитаем его в редакции. Напишите три предложения: что вы хотите, о чём мечтаете и что обещаете себе в 2027 году. Лучшие письма — на странице 7 следующего номера, рядом с письмами о коньках, играх и «Алисе».")
f.gloss("чудо un miracolo, qualcosa che non succede nella vita normale · волшебство la magia delle fiabe · тренировка l’allenamento, esercizi per imparare.")
f.head("А ВЫ ЗНАЛИ?", 25)
f.para("Великий Устюг — дом Деда Мороза. Поэтому поезд 30 декабря останавливается в Вологде, в столице его области, а Новый год встречает в Ярославле.")
f.para("А бумажное письмо идёт дольше электронного, зато его можно украсить рисунком. Что выберете вы: бумагу и конверт или сообщение на телефоне?")
f.gloss("конверт una busta per una lettera · украсить decorare, rendere bello.")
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
queries = ["я хочу + una cosa: хочу книгу (voglio un libro).",
           "я мечтаю + verbo: мечтаю летать (sogno di volare).",
           "я обещаю + verbo: обещаю читать (prometto di leggere).",
           "спасибо за + una cosa: спасибо за подарок (grazie per il regalo).",
           "с Новым годом! — Buon anno!"]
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
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　ESERCIZI PAGINA 5", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Risposte a pagina 8: cerca il numero dell’esercizio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Leggi il testo a pagina 5 e scegli la risposta giusta.")
e.ex("A2", "Scelta multipla", "A", "circa 5,2 milioni",
     "Сколько писем пришло Деду Морозу к началу декабря? A. Около 5,2 миллиона · B. Пять тысяч · C. Пятьдесят", size=23, gap=15)
e.ex("A2", "Scelta multipla", "B", "a Jaroslavl",
     "Где поезд Деда Мороза встретит Новый год? A. В Вологде · B. В Ярославле · C. В Москве", size=23, gap=15)
e.ex("B1", "Scelta multipla", "A", "2 e 3 gennaio",
     "Когда поезд стоит в Москве? A. 2 и 3 января · B. 28 и 29 декабря · C. 31 декабря", size=23, gap=15)
e.ex("B1", "Scelta multipla", "B", "quattro film",
     "Сколько семейных фильмов выйдет 1 января? A. Один · B. Четыре · C. Тринадцать", size=23, gap=15)
e.ex("A2", "Scelta multipla", "B", "30 dicembre",
     "Когда поезд приедет в Вологду? A. 28 декабря · B. 30 декабря · C. 2 января", size=23, gap=15)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Completa con le parole di pagina 5.")
e.ex("A2", "Completa la frase", "чудо", "чудо = un miracolo",
     "Дети просят у Деда Мороза настоящее ___.", instr="Completa", size=23, gap=15)
e.ex("B1", "Completa la frase", "конверт", "конверт = una busta per una lettera",
     "Бумажное письмо кладут в ___.", instr="Completa", size=23, gap=15)
e.ex("B1", "Completa la frase", "мечтаю", "мечтать → мечтаю",
     "Я ___ уметь летать. (мечтать)", instr="Completa", size=23, gap=15)
e.ex("B1", "Completa la frase", "рецепт", "рецепт = una ricetta, come cucinare qualcosa",
     "«Алиса» знает каждый ___.", instr="Completa", size=23, gap=15)
e.ex("B1", "Completa la frase", "обещаю", "обещать → обещаю",
     "Я ___ читать по-русски каждый день. (обещать)", instr="Completa", size=23, gap=15)
e.head("C　МАРШРУТ ПОЕЗДА", 25)
e.match_set("B1", "Abbinamento",
            ["28 декабря", "30 декабря", "31 декабря", "2 января"],
            ["Ярославль, Новый год",
             "Иваново",
             "Москва, Киевский вокзал",
             "Вологда"],
            ["b", "d", "a", "c"],
            ["28 dicembre b", "30 dicembre d", "31 dicembre a", "2 gennaio c"],
            instr="Abbina date e città")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Metti le parole nell’ordine giusto.")
e.ex("B1", "Formare frasi", "Поезд останавливается в Вологде.", "soggetto + verbo + luogo",
     "поезд / останавливается / в Вологде → ___", instr="Metti in ordine", size=23, gap=15)
e.ex("A2", "Formare frasi", "Дети пишут письма Деду Морозу.", "soggetto + verbo + complemento",
     "дети / пишут письма / Деду Морозу → ___", instr="Metti in ordine", size=23, gap=15)
e.ex("B1", "Formare frasi", "Я мечтаю читать по-русски.", "soggetto + verbo + verbo",
     "я / мечтаю / читать по-русски → ___", instr="Metti in ordine", size=23, gap=15)
e.ex("B1", "Formare frasi", "«Чебурашка 3» выходит 1 января.", "soggetto + verbo + tempo",
     "«Чебурашка 3» / выходит / 1 января → ___", instr="Metti in ordine", size=23, gap=15)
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
p.band("БОЛЬШОЙ РАЗБОР　ANALISI", "Lucerna", "УРОВЕНЬ B2　Новые цифры года и почему сказки выходят 1 января")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-main")
f.title("С 1 января — новые цифры: что вступает в силу", 32)
f.byline("Dalla redazione Lucerna　Livello di lettura: B2")
f.para("1 января меняются не только календари на стене. С 1 января 2027 года минимальный размер оплаты труда — МРОТ — составляет 28 935 рублей в месяц. Год назад он был 27 093 рубля: разница — 1 842 рубля, или 6,8 процента. Это уже закон: цифра вступает в силу в первый день года.")
f.para("Прожиточный минимум с 1 января — 20 227 рублей: для работающих людей — 22 047 рублей, для пенсионеров — 17 395 рублей, для детей — 19 620 рублей. А вот пенсии в январе не меняются: их повышение запланировано на 1 февраля и 1 апреля, и точные цифры ещё не названы. «Запланировано» и «вступает в силу» — не одно и то же.")
f.para("Та же разница — между планом и фактом — видна в кино. 1 января выходят четыре семейные сказки, потому что каникулы длинные и семьи свободны. Первые фильмы о Чебурашке собрали около 6,8 и 6,1 миллиарда рублей, поэтому студии хотят именно этот день. А сколько соберут новые фильмы, мы узнаем только после 3 января.")
f.para("И ещё одна цифра недели — десять часов. Именно столько времени полночь 31 декабря идёт по одиннадцати часовым поясам страны: от Камчатки, где Новый год наступает в 15:00 по московскому времени, до Калининграда, где в Москве уже час ночи. Одна ночь — а даты в разных городах в один момент разные.")
f.para("Хороший читатель всегда спрашивает: эта цифра уже действует или только запланирована? По каким правилам её считали? И когда мы узнаем результат? На этой неделе у нас есть все три типа цифр: закон с 1 января, план на февраль и апрель и результат кино, который будет известен после 3 января.")
f.para("Читать новости — значит различать: закон, план и результат, который ещё не наступил.")
f.gloss("вступать в силу entrare in vigore, cominciare a valere · запланировано programmato: c’è un piano, ma non è ancora un fatto · прожиточный минимум il minimo vitale, il minimo di soldi per vivere.")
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
p.text(MX, dy + 26, "НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ　GIORNO PER GIORNO", 26, "sans", True, OLIVE)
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
p.para(MX, dy + 168, "Chiaro: giorni lavorativi (28–30 dicembre) · giallo: le vacanze (31 dicembre – 3 gennaio).", 20, "serif", False, GREY, RIGHT - MX, 1.35)

chy = dy + 226
p.text(MX, chy + 26, "НОВЫЕ ЦИФРЫ С 1 ЯНВАРЯ 2027 ГОДА, РУБЛИ В МЕСЯЦ　NUOVE CIFRE (RUBLI AL MESE)", 26, "sans", True, OLIVE)
p.text(MX, chy + 56, "Cifre federali stabilite per legge; a gennaio le pensioni non cambiano.", 19.5, "sans", False, OLIVE)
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
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　ESERCIZI PAGINA 6", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Risposte a pagina 8: cerca il numero dell’esercizio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　КАЛЕНДАРЬ И ДИАГРАММА", 25)
e.bridge("Guarda il calendario e il diagramma e rispondi.")
e.ex("B2", "Scelta multipla", "B", "4 giorni di vacanze",
     "Сколько дней каникул в неделе 28 декабря — 3 января? A. 2 · B. 4 · C. 7", size=20, gap=11)
e.ex("B2", "Completa la frase", "3", "3 giorni lavorativi",
     "На этой неделе ___ рабочих дня.", instr="Completa", size=20, gap=11)
e.ex("B2", "Scelta multipla", "B", "il salario minimo del 2027",
     "Какая цифра больше всех на диаграмме? A. Минимум для детей · B. МРОТ с 1 января 2027 года · C. Прожиточный минимум", size=20, gap=11)
e.ex("B2", "Completa la frase", "28 935", "28.935 rubli",
     "МРОТ с 1 января 2027 года — ___ рублей.", instr="Completa", size=20, gap=11)
e.ex("B2", "Completa la frase", "20 227", "20.227 rubli",
     "Прожиточный минимум — ___ рублей.", instr="Completa", size=20, gap=11)
e.ex("B2", "Scelta multipla", "B", "1.842 rubli",
     "Какая разница между 28 935 и 27 093? A. 842 рубля · B. 1 842 рубля · C. 2 842 рубля", size=20, gap=11)
e.head("B　ПО ТЕКСТУ", 25)
e.bridge("Completa con le parole di pagina 6.")
e.ex("B2", "Completa la frase", "силу", "вступать в силу = entrare in vigore",
     "Новый МРОТ вступает в ___ 1 января. (сила)", instr="Completa", size=20, gap=11)
e.ex("B2", "Completa la frase", "запланировано", "запланировано = programmato",
     "Повышение пенсий ___ на февраль и апрель. (запланировать)", instr="Completa", size=20, gap=11)
e.ex("B2", "Completa la frase", "больше", "много → больше (di più)",
     "МРОТ стал на 6,8 процента ___ . (много)", instr="Completa", size=20, gap=11)
e.ex("B2", "Completa la frase", "минимум", "прожиточный минимум = il minimo vitale",
     "Прожиточный ___ для детей — 19 620 рублей.", instr="Completa", size=20, gap=11)
e.ex("B2", "Completa la frase", "длинные", "длинные каникулы = vacanze lunghe",
     "Сказки выходят 1 января, потому что каникулы ___ . (длинный)", instr="Completa", size=20, gap=11)
e.ex("B2", "Completa la frase", "результат", "результат = il risultato",
     "___ кино мы узнаем после 3 января.", instr="Completa", size=20, gap=11)
e.ex("B1", "Completa la frase", "рабочие", "рабочие дни = giorni lavorativi",
     "28–30 декабря — ___ дни. (рабочий)", instr="Completa", size=20, gap=11)
e.ex("B2", "Completa la frase", "десять", "dieci ore",
     "Полночь идёт по стране ___ часов.", instr="Completa", size=20, gap=11)
e.head("C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Unisci le due frasi in una.")
e.ex("B2", "Trasformare frasi", "Каникулы длинные, поэтому сказки выходят 1 января.", "поэтому = perciò, quindi",
     "Каникулы длинные. Сказки выходят 1 января. → ___ (поэтому)", instr="Riscrivi", size=20, gap=11)
e.ex("B2", "Trasformare frasi", "МРОТ уже действует, а пенсии только запланированы.", "«а» = e/ma, un contrasto",
     "МРОТ уже действует. Пенсии только запланированы. → ___ (а)", instr="Riscrivi", size=20, gap=11)
e.ex("B1", "Trasformare frasi", "Одни идут в кино, а другие остаются дома.", "«а» = e/ma, un contrasto",
     "Одни идут в кино. Другие остаются дома. → ___ (а)", instr="Riscrivi", size=20, gap=11)
e.ex("B1", "Trasformare frasi", "Люди бегут или идут пешком.", "«или» = o, una scelta",
     "Люди бегут. Люди идут пешком. → ___ (или)", instr="Riscrivi", size=20, gap=11)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-razbor.svg")
print("P6 saved, exercises so far:", len(REG))
