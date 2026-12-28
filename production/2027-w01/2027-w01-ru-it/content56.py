# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · МОЛОДЁЖЬ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("МОЛОДЁЖЬ　GIOVANI", "Lucerna", "УРОВЕНЬ B1　Школьные каникулы, игры и «Алиса»")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P5-feature")
f.title("Каникулы школьников: последняя неделя свободы", 32)
f.byline("Dalla redazione di Lucerna　Livello di lettura: B1")
f.para("У школьников зимние каникулы — с 31 декабря по 10 января, одиннадцать дней. Так рекомендует министерство школам, которые учатся по четвертям. В понедельник, 11 января, начинается третья четверть. Но у каждой школы свой календарь, поэтому точные даты проверяйте в своей школе.")
f.para("Неделя с 4 по 10 января — вторая половина каникул. Сначала ещё праздник: 6 января сочельник, 7 января Рождество, потом Святки с колядками. А 9 и 10 января уже пора потихоньку вспоминать про школу: рюкзак, расписание и ранний подъём в понедельник.")
f.para("Чем заняться? В кино всё ещё четыре семейные сказки, а 4 января вышел мультфильм «Грузовички». На катках спектакли и ночное катание, в Вологде до 9 января большой праздник, а в Москве до 10 января ярмарки. Выбор трудный — как всегда в каникулы.")
f.para("А на Святки раньше гадали: бросали валенок через ворота или лили воск в холодную воду и смотрели на фигуру. Сегодня гадание — в основном весёлая игра на вечеринке. В «Евгении Онегине» Пушкина так гадает Татьяна — прочитайте эту сцену по-русски, она короткая и красивая.")
f.para("А вы играете — или только смотрите кино? Во что вы играете зимой: в настольные игры дома, в хоккей во дворе или в игры на телефоне? И что вы спрашиваете у «Алисы» на каникулах: рецепт сочива, идею подарка или сказку? Напишите нам — лучшие письма мы напечатаем в VOL.12!")
f.para("План на последнюю неделю каникул — хорошая тренировка русского языка. Сначала напишите, что вы хотите: «Я хочу...». Потом — о чём мечтаете: «Я мечтаю...». А в конце дайте обещание на третью четверть: «Я обещаю читать по-русски каждый день».")
f.para("А если вы напишете письмо по-русски и пришлёте его нам, мы прочитаем его в редакции. Напишите три предложения: во что вы играете, что спрашиваете у «Алисы» и как катаетесь на коньках. Лучшие письма — на странице 7 следующего номера.")
f.gloss("четверть trimestre, parte dell’anno scolastico · гадание divinazione, cercare di conoscere il futuro · валенок stivale di feltro, calda calzatura invernale.")
f.head("А ВЫ ЗНАЛИ?", 25)
f.para("Первоклассникам зимой положены ещё одни каникулы — в феврале, по рекомендации с 15 по 21 февраля. Маленьким ученикам нужен отдых чаще.")
f.para("А третья четверть — самая длинная в году. Поэтому последние дни каникул лучше провести на воздухе, а не только с телефоном. Согласны?")
f.gloss("рюкзак zaino di scuola · подъём alzarsi la mattina.")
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
p.text(ix + 22, yy5 + 26, "НЕДЕЛЯ ШКОЛЬНИКА", 24, "sans", True, OLIVE)
yy5 += 52
for t in facts:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
queries = ["я хочу + cosa: хочу книгу (voglio un libro).",
           "я мечтаю + verbo: мечтаю летать (sogno di volare).",
           "я обещаю + verbo: обещаю читать (prometto di leggere).",
           "спасибо за + cosa: спасибо за подарок (grazie per il regalo).",
           "с Рождеством! — Buon Natale!"]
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
e.ex("A2", "Scelta multipla", "A", "11 giorni",
     "Сколько дней длятся школьные каникулы? A. 11 дней · B. 5 дней · C. 30 дней", size=23, gap=15)
e.ex("A2", "Scelta multipla", "B", "11 gennaio",
     "Когда начинается третья четверть? A. 7 января · B. 11 января · C. 15 февраля", size=23, gap=15)
e.ex("B1", "Scelta multipla", "A", "4 gennaio",
     "Когда вышел мультфильм «Грузовички»? A. 4 января · B. 7 января · C. 11 января", size=23, gap=15)
e.ex("B1", "Scelta multipla", "B", "quattro film",
     "Сколько семейных сказок идёт в кино? A. Один · B. Четыре · C. Тринадцать", size=23, gap=15)
e.ex("A2", "Scelta multipla", "B", "a febbraio",
     "Когда дополнительные каникулы у первоклассников? A. В январе · B. В феврале · C. В марте", size=23, gap=15)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Completa con le parole di pagina 5.")
e.ex("A2", "Completa la frase", "четверть", "четверть = trimestre dell’anno",
     "11 января начинается третья ___.", instr="Completa", size=23, gap=15)
e.ex("B1", "Completa la frase", "рюкзак", "рюкзак = zaino di scuola",
     "Перед школой соберите ___.", instr="Completa", size=23, gap=15)
e.ex("B1", "Completa la frase", "мечтаю", "мечтать → мечтаю",
     "Я ___ кататься быстро. (мечтать)", instr="Completa", size=23, gap=15)
e.ex("B1", "Completa la frase", "рецепт", "рецепт = ricetta, come cucinare",
     "«Алиса» знает каждый ___.", instr="Completa", size=23, gap=15)
e.ex("B1", "Completa la frase", "обещаю", "обещать → обещаю",
     "Я ___ читать по-русски каждый день. (обещать)", instr="Completa", size=23, gap=15)
e.head("C　НЕДЕЛЯ И ДАТЫ", 25)
e.match_set("B1", "Abbinamento",
            ["6 января", "7 января", "9 января", "11 января"],
            ["закрытие в Вологде",
             "сочельник",
             "снова в школу",
             "Рождество"],
            ["b", "d", "a", "c"],
            ["6 gennaio b", "7 gennaio d", "9 gennaio a", "11 gennaio c"],
            instr="Abbina date ed eventi")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Metti le parole nell’ordine giusto.")
e.ex("B1", "Formare frasi", "Праздник закрывают в Вологде.", "soggetto + verbo + luogo",
     "праздник / закрывают / в Вологде → ___", instr="Metti in ordine", size=23, gap=15)
e.ex("A2", "Formare frasi", "Дети пишут письма в редакцию.", "soggetto + verbo + complemento",
     "дети / пишут письма / в редакцию → ___", instr="Metti in ordine", size=23, gap=15)
e.ex("B1", "Formare frasi", "Я мечтаю читать по-русски.", "soggetto + verbo + verbo",
     "я / мечтаю / читать по-русски → ___", instr="Metti in ordine", size=23, gap=15)
e.ex("B1", "Formare frasi", "«Грузовички» вышли 4 января.", "soggetto + verbo + tempo",
     "«Грузовички» / вышли / 4 января → ___", instr="Metti in ordine", size=23, gap=15)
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
p.band("БОЛЬШОЙ РАЗБОР　ANALISI", "Lucerna", "УРОВЕНЬ B2　Январь в цифрах: работа, отдых и деньги")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-main")
f.title("Январь в цифрах: отдыхаем больше, чем работаем", 32)
f.byline("Dalla redazione di Lucerna　Livello di lettura: B2")
f.para("В январе 2027 года тридцать один день, но рабочих из них только пятнадцать, а выходных и праздничных — шестнадцать. Причина проста: каникулы с 31 декабря по 10 января съедают первую треть месяца. Отдыхаем в январе больше, чем работаем, — такое бывает не каждый месяц.")
f.para("А деньги? С 1 января минимальный размер оплаты труда — МРОТ — составляет 28 935 рублей в месяц, на 1 842 рубля больше, чем год назад. Прожиточный минимум — 20 227 рублей: для работающих — 22 047, для пенсионеров — 17 395, для детей — 19 620 рублей. Это уже закон, цифры действуют.")
f.para("А вот пенсии в январе не меняются: их повышение запланировано на 1 февраля, на 6,8 процента, и ещё на 1 апреля, на 3,3 процента. Коммунальные тарифы 1 января тоже не растут: их индексация — с 1 июля. «Запланировано» и «вступает в силу» — не одно и то же.")
f.para("Та же разница — между планом и фактом — видна в кино. Четыре семейные сказки вышли 1 января, потому что каникулы длинные и семьи свободны. Прошлой зимой кинотеатры собрали за праздники больше десяти миллиардов рублей. А сколько соберут новые фильмы, мы узнаем только после 10 января.")
f.para("Хороший читатель всегда спрашивает: эта цифра уже действует или только запланирована? По каким правилам её считали? И когда мы узнаем результат? На этой неделе у нас есть все три типа цифр: закон с 1 января, план на февраль и апрель и результат кино после 10 января.")
f.para("Читать новости — значит различать: закон, план и результат, который ещё не наступил.")
f.gloss("вступать в силу entrare in vigore, cominciare a valere · запланировано programmato: c’è un piano, ma non è ancora un fatto · тариф tariffa, prezzo di un servizio.")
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
p.text(MX, dy + 26, "НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ　GIORNO PER GIORNO", 26, "sans", True, OLIVE)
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
p.para(MX, dy + 168, "Giallo: tutta la settimana di vacanze (4–10 gennaio); il 7 gennaio è Natale, il 9–10 gennaio il fine settimana.", 20, "serif", False, GREY, RIGHT - MX, 1.35)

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
e.bridge("Guarda il calendario e il grafico e rispondi.")
e.ex("B2", "Scelta multipla", "C", "7 giorni di vacanze",
     "Сколько дней каникул в неделе 4–10 января? A. 2 · B. 4 · C. 7", size=20, gap=11)
e.ex("B2", "Completa la frase", "15", "15 giorni lavorativi",
     "В январе ___ рабочих дней.", instr="Completa", size=20, gap=11)
e.ex("B2", "Scelta multipla", "B", "il salario minimo 2027",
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
e.ex("B2", "Completa la frase", "больше", "много → больше (più)",
     "МРОТ стал на 6,8 процента ___ . (много)", instr="Completa", size=20, gap=11)
e.ex("B2", "Completa la frase", "минимум", "прожиточный минимум = minimo di sussistenza",
     "Прожиточный ___ для детей — 19 620 рублей.", instr="Completa", size=20, gap=11)
e.ex("B2", "Completa la frase", "длинные", "длинные каникулы = vacanze lunghe",
     "Сказки вышли 1 января, потому что каникулы ___ . (длинный)", instr="Completa", size=20, gap=11)
e.ex("B2", "Completa la frase", "результат", "результат = il risultato",
     "___ кино мы узнаем после 10 января.", instr="Completa", size=20, gap=11)
e.ex("B1", "Completa la frase", "рабочих", "15 giorni lavorativi",
     "В январе пятнадцать ___ дней. (рабочий)", instr="Completa", size=20, gap=11)
e.ex("B2", "Completa la frase", "шестнадцать", "16 giorni liberi",
     "Выходных и праздничных в январе — ___.", instr="Completa", size=20, gap=11)
e.head("C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Unisci le due frasi in una.")
e.ex("B2", "Trasformare frasi", "Каникулы длинные, поэтому сказки вышли 1 января.", "поэтому = perciò, quindi",
     "Каникулы длинные. Сказки вышли 1 января. → ___ (поэтому)", instr="Riscrivi", size=20, gap=11)
e.ex("B2", "Trasformare frasi", "МРОТ уже действует, а пенсии только запланированы.", "«а» = e/ma, un contrasto",
     "МРОТ уже действует. Пенсии только запланированы. → ___ (а)", instr="Riscrivi", size=20, gap=11)
e.ex("B1", "Trasformare frasi", "Одни идут в кино, а другие остаются дома.", "«а» = e/ma, un contrasto",
     "Одни идут в кино. Другие остаются дома. → ___ (а)", instr="Riscrivi", size=20, gap=11)
e.ex("B1", "Trasformare frasi", "Люди катаются или гуляют пешком.", "«или» = o, una scelta",
     "Люди катаются. Люди гуляют пешком. → ___ (или)", instr="Riscrivi", size=20, gap=11)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-razbor.svg")
print("P6 saved, exercises so far:", len(REG))
