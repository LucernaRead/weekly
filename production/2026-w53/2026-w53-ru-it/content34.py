# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · КУЛЬТУРА (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("КУЛЬТУРА　CULTURA", "Lucerna", "УРОВЕНЬ A2 → B1　Четыре сказки, телевидение и концерты")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Четыре сказки в один день: кино 1 января", 32)
f.byline("Dalla redazione Lucerna　Livello di lettura: A2 → B1")
f.para("1 января в кино — сразу четыре семейных фильма: «Чебурашка 3», «Волшебник Изумрудного города. Великий и Ужасный», «Умка» и «Хоттабыч». Все четыре — для зрителей от шести лет, и все четыре рассказывают истории, которые родители помнят с детства.")
f.para("Почему именно 1 января? Каникулы длинные — одиннадцать дней, и у семей есть время для кино. Первые два фильма о Чебурашке собрали в прокате около 6,8 и 6,1 миллиарда рублей, поэтому новая сказка выходит в самый сильный день года. [TO-FILL: сборы четырёх фильмов за 1–3 января — вписать после 3 января.]")
f.para("А вечером 1 и 2 января по телевизору — «Песня года»: большой концерт популярных песен, который семьи смотрят дома. А в саму новогоднюю ночь, 31 декабря, с 21:00 — «Новогодняя ночь» на Первом канале и «Новогодний огонёк» на канале «Россия 1» после полуночи. [TO-FILL: точная программа телевидения на 31 декабря — проверить перед печатью.]")
f.para("Для тех, кто любит живую музыку, 31 декабря в 17:00 в «Зарядье» — «Новогодний маскарад», а 3 января в 18:00 там же — оперетта «Летучая мышь», перед ней в 17:00 — лекция о музыке. А «Щелкунчик» в Большом театре после 31 декабря вернётся только 4 января: 1, 2 и 3 января спектакля там нет.")
f.para("Есть и тихий вариант праздника: в Третьяковской галерее идёт выставка «Русский стиль» о художниках конца XIX и начала XX века, она открыта до 27 июня. 1 января музей работает с 14:00, так что сначала — долгий завтрак, потом — картины, а вечером — кино или «Песня года».")
f.para("У каждой сказки — свой герой из детства родителей. Чебурашка — добрый зверёк с большими ушами, Умка — белый медвежонок из мультфильма 1969 года, Хоттабыч — волшебник из старой повести, а Элли идёт по дороге из жёлтого кирпича в Изумрудный город. Поэтому в кино 1 января идут не только дети, но и взрослые: они хотят снова увидеть своих героев.")
f.para("Телевизор в эти дни — тоже семейный ритуал: 31 декабря вечером смотрят новогодние программы, в полночь слушают куранты, а 1 января включают «Песню года» и поют знакомые песни вместе с артистами. Так праздник живёт сразу в трёх местах: в кино, в концертном зале и дома у телевизора.")
f.gloss("прокат la distribuzione: il periodo in cui un film è al cinema · сборы gli incassi, i soldi dei biglietti · оперетта un’operetta, uno spettacolo musicale leggero.")
f.head("А ЧТО ВЫБРАТЬ?", 25)
f.para("Хотите сказку с детьми — выбирайте один из четырёх фильмов: Чебурашку знают все, а Умка — для самых маленьких. Хотите музыку дома — включайте «Песню года» 1 января вечером.")
f.para("А какой фильм выберете вы? Напишите два предложения: «Я хочу посмотреть..., потому что...» Лучшие ответы — на странице 7 следующего номера.")
f.gloss("потому что perché, le parole della causa · самый маленький il più piccolo, più piccolo di tutti.")
f.end_report()

ix = COLX[3]
facts = ["1 января — четыре семейных фильма.",
         "«Чебурашка 3» — главный фильм дня.",
         "«Песня года» — 1 и 2 января по ТВ.",
         "31 декабря с 21:00 — новогодние программы.",
         "«Щелкунчик» в Большом — снова 4 января.",
         "«Русский стиль» — до 27 июня."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ГЛАВНОЕ — КОРОТКО", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ideas = ["С детьми: кино 1 января днём.",
         "Дома: «Песня года» вечером.",
         "Тихо: выставка «Русский стиль»."]
sy3b = sy3 + sh + 24
shb = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ideas) + 32
p.rect(ix, sy3b, CW, shb, fill="#f0eee5")
yy3 = sy3b + 16
p.text(ix + 22, yy3 + 26, "КАК ПРОВЕСТИ ДЕНЬ", 24, "sans", True, OLIVE)
yy3 += 52
for t in ideas:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
kino = ["31 декабря — «Новогодняя ночь» с 21:00.",
        "1 января — четыре сказки в кино.",
        "1 и 2 января — «Песня года» по ТВ.",
        "3 января — «Летучая мышь» в «Зарядье»."]
sy3c = sy3b + shb + 24
shc = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in kino) + 32
p.rect(ix, sy3c, CW, shc, fill=BOX)
yy3 = sy3c + 16
p.text(ix + 22, yy3 + 26, "КИНО И ТВ: ДАТЫ", 24, "sans", True, OLIVE)
yy3 += 52
for t in kino:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3c + shc)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　ESERCIZI PAGINA 3", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Risposte a pagina 8: cerca il numero dell’esercizio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Leggi il testo a pagina 3 e scegli la risposta giusta.")
e.ex("A2", "Scelta multipla", "A", "quattro film",
     "Сколько семейных фильмов выходит 1 января? A. Четыре · B. Один · C. Тринадцать", size=23, gap=12)
e.ex("A2", "Scelta multipla", "B", "dai sei anni in su",
     "Для кого эти фильмы? A. Только для взрослых · B. От шести лет · C. Только для малышей", size=23, gap=12)
e.ex("B1", "Scelta multipla", "B", "1 e 2 gennaio",
     "Когда покажут «Песню года»? A. 31 декабря · B. 1 и 2 января · C. 7 января", size=23, gap=12)
e.ex("B1", "Scelta multipla", "B", "4 gennaio",
     "Когда «Щелкунчик» вернётся в Большой? A. 1 января · B. 4 января · C. 27 июня", size=23, gap=12)
e.ex("B1", "Scelta multipla", "C", "fino al 27 giugno",
     "До какого дня открыта выставка «Русский стиль»? A. До 10 января · B. До 3 января · C. До 27 июня", size=23, gap=12)
e.head("B　ГЛАГОЛЫ И ФОРМЫ", 25)
e.bridge("Completa con il verbo nella forma giusta.")
e.ex("B1", "Completa la frase", "выходят", "выходить → выходят",
     "Четыре фильма ___ 1 января. (выходить)", instr="Completa", size=23, gap=12)
e.ex("B1", "Completa la frase", "покажут", "показать → покажут",
     "«Песню года» ___ 1 и 2 января. (показать)", instr="Completa", size=23, gap=12)
e.ex("B1", "Completa la frase", "собрали", "собрать → собрали",
     "Первые фильмы ___ миллиарды рублей. (собрать)", instr="Completa", size=23, gap=12)
e.ex("A2", "Completa la frase", "идёт", "идти → идёт",
     "Выставка «Русский стиль» ___ до 27 июня. (идти)", instr="Completa", size=23, gap=12)
e.ex("B1", "Completa la frase", "выбирайте", "выбирать → выбирайте",
     "___ фильм для всей семьи! (выбирать)", instr="Completa", size=23, gap=12)
e.head("C　КУЛЬТУРА", 25)
e.match_set("B1", "Abbinamento",
            ["«Чебурашка 3»", "«Песня года»", "«Летучая мышь»", "«Русский стиль»"],
            ["концерт по телевизору 1 января",
             "фильм в кино 1 января",
             "выставка в Третьяковской галерее",
             "оперетта в «Зарядье» 3 января"],
            ["b", "a", "d", "c"],
            ["Cheburashka b", "Canzone a", "Pipistrello d", "Stile c"],
            instr="Abbina le coppie")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Metti le parole nell’ordine giusto.")
e.ex("A2", "Formare frasi", "Дети смотрят сказку в кино.", "soggetto + verbo + luogo",
     "дети / смотрят сказку / в кино → ___", instr="Metti in ordine", size=23, gap=12)
e.ex("A2", "Formare frasi", "Мы включаем телевизор вечером.", "soggetto + verbo + tempo",
     "мы / включаем телевизор / вечером → ___", instr="Metti in ordine", size=23, gap=12)
e.ex("B1", "Formare frasi", "Фильм выходит 1 января.", "soggetto + verbo + tempo",
     "фильм / выходит / 1 января → ___", instr="Metti in ordine", size=23, gap=12)
e.ex("B1", "Formare frasi", "«Песню года» покажут 1 января.", "soggetto + verbo + tempo",
     "«Песню года» / покажут / 1 января → ___", instr="Metti in ordine", size=23, gap=12)
e.end_report()
fbx = COLX[3]
p.rect(fbx, 2060, CW, 480, fill="#f0eee5")
p.text(fbx + 22, 2106, "ДИАЛОГ У КАССЫ КИНО", 24, "sans", True, OLIVE)
yyf = 2152
for _ln in ["— Здравствуйте! Три билета на «Чебурашку 3», пожалуйста.", "— На какое время?", "— На двенадцать часов, 1 января.", "— Два взрослых и один детский?", "— Да, пожалуйста. Вот карта.", "— Приятного фильма! С Новым годом!"]:
    yyf = p.para(fbx + 22, yyf, _ln, 21.5, "serif", False, INK, CW - 44, 1.5) + 6
p.foot(3)
p.save(f"{OUT}/p3-kultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · СПОРТ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("СПОРТ　SPORT", "Lucerna", "УРОВЕНЬ B1　Бег в полночь, обещания утром и хоккей")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 960, tag="P4-main")
f.title("Сначала куранты, потом старт: спорт 1 января", 32)
f.byline("Redazione sportiva Lucerna　Livello: B1")
f.para("Новый год можно встретить не только за столом. В Лужниках в Москве 31 декабря в 23:00 — семейный забег, а ровно в полночь, 1 января в 00:00, стартует ночной забег на пять километров для участников от четырнадцати лет. На финише — медаль и горячий чай.")
f.para("А утром 1 января во многих городах — «Забег обещаний»: люди бегут 2027 метров, а на номере пишут обещание себе на новый год, например «читать по-русски каждый день». Во многих городах старт в 12:00, в Хабаровске — в 13:00. [TO-FILL: сколько людей пробежало 1 января — вписать после забегов.]")
f.para("Хоккей в эти дни отдыхает вместе со страной: КХЛ не играет с 31 декабря по 2 января. Последние матчи года — в среду, 30 декабря, например «Локомотив» — «Ак Барс» в 19:30. А в воскресенье, 3 января, лига играет снова: «Торпедо» — «Лада» и «Сибирь» — «Амур».")
f.para("Почему люди бегут именно 1 января? Потому что обещание легче дать в первый день года, а 2027 метров — дистанция для всех: можно бежать, можно идти пешком. Главное — не скорость, а слово, которое вы дали себе. А какое обещание напишете вы?")
f.para("А хоккейная неделя начинается ещё до праздника: в понедельник, 28 декабря, «Торпедо» играет с «Ак Барсом» в 19:30. Потом лига отдыхает три дня — и это тоже часть праздника: даже большой спорт в новогоднюю ночь смотрит куранты, а не шайбу.")
f.gloss("забег una corsa, una gara di corsa · дистанция la distanza, la lunghezza del percorso · стартовать partire in una gara · финиш il traguardo, la fine del percorso.")
f.end_report()

bx = COLX[3]
kor = ["31 декабря 23:00 — семейный забег.",
       "1 января 00:00 — пять километров.",
       "1 января — 2027 метров обещаний.",
       "На номере — обещание себе."]
sy4 = 200
sh4 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in kor) + 32
p.rect(bx, sy4, CW, sh4, fill=BOX)
yy4 = sy4 + 16
p.text(bx + 22, yy4 + 26, "БЕГ 1 ЯНВАРЯ", 24, "sans", True, OLIVE)
yy4 += 52
for t in kor:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ovi = ["28 декабря — «Торпедо» — «Ак Барс».",
       "30 декабря — последние матчи года.",
       "31 декабря — 2 января — перерыв.",
       "3 января — лига играет снова."]
sy4b = sy4 + sh4 + 24
sh4b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ovi) + 32
p.rect(bx, sy4b, CW, sh4b, fill="#f0eee5")
yy4 = sy4b + 16
p.text(bx + 22, yy4 + 26, "ХОККЕЙ: НЕДЕЛЯ", 24, "sans", True, OLIVE)
yy4 += 52
for t in ovi:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy4b + sh4b)

ty = 1000
p.text(MX, ty, "БЕГ: РАСПИСАНИЕ　CORSA: ORARI", 26, "sans", True, OLIVE)
fix16 = [
    ("31.12. 23:00", "Семейный забег, Лужники"),
    ("01.01. 00:00", "Ночной забег, пять километров"),
    ("01.01. 12:00", "«Забег обещаний», 2027 метров"),
    ("01.01. 13:00", "«Забег обещаний» в Хабаровске"),
    ("Номер", "На номере пишут обещание себе"),
    ("Финиш", "Медаль и горячий чай"),
    ("Итоги", "[TO-FILL: число участников 1 января]"),
]
half = (RIGHT - MX - 28) // 2
yy = ty + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = ty + 16
    for i, (d, m) in enumerate(fix16[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty2 = yy + 24
p.text(MX, ty2, "КХЛ: 28 ДЕКАБРЯ — 3 ЯНВАРЯ　KHL: 28 DICEMBRE – 3 GENNAIO", 26, "sans", True, OLIVE)
fix17 = [
    ("Пн 28.12.", "«Торпедо» — «Ак Барс», 19:30"),
    ("Ср 30.12.", "«Локомотив» — «Ак Барс», 19:30"),
    ("31.12.–02.01.", "Новогодний перерыв в лиге"),
    ("Вс 03.01.", "«Сибирь» — «Амур», 13:30"),
    ("Вс 03.01.", "«Торпедо» — «Лада», 17:00"),
    ("Слово", "Перерыв — время без матчей"),
    ("Итоги", "[TO-FILL: счёты 30 декабря и 3 января]"),
]
yy = ty2 + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = ty2 + 16
    for i, (d, m) in enumerate(fix17[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty3 = yy + 24
dy17 = p.para(MX, ty3 + 34, "Обратите внимание на время: матч «Сибирь» — «Амур» 3 января начинается в 13:30 по московскому времени, а в Новосибирске в этот момент уже 17:30. Один матч — а часы в разных городах показывают разное время, как и в новогоднюю ночь. [TO-FILL: счёты матчей 30 декабря и 3 января — вписать после матчей.]", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
print("P4 tables end", dy17)

ey = dy17 + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　ESERCIZI PAGINA 4", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Risposte a pagina 8: cerca il numero dell’esercizio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Leggi il testo a pagina 4 e scegli la risposta giusta.")
e.ex("B1", "Scelta multipla", "B", "a mezzanotte",
     "Когда стартует ночной забег в Лужниках? A. В 23:00 · B. В полночь · C. В 12:00", size=22, gap=10)
e.ex("B1", "Scelta multipla", "C", "2027 metri",
     "Какая дистанция у забега обещаний? A. Пять километров · B. Один километр · C. 2027 метров", size=22, gap=10)
e.ex("B1", "Scelta multipla", "A", "una promessa a se stessi",
     "Что пишут на номере? A. Обещание себе · B. Адрес дома · C. Название фильма", size=22, gap=10)
e.ex("B1", "Scelta multipla", "B", "3 gennaio",
     "Когда КХЛ играет снова? A. 31 декабря · B. 3 января · C. 11 января", size=22, gap=10)
e.ex("B1", "Scelta multipla", "C", "una medaglia e tè caldo",
     "Что получают на финише ночного забега? A. Книгу · B. Билет в кино · C. Медаль и горячий чай", size=22, gap=10)
e.head("B　СЧЁТ И ДАТЫ", 25)
e.bridge("Completa con numeri e date di pagina 4.")
e.ex("A2", "Completa la frase", "23:00", "alle 23:00",
     "Семейный забег — 31 декабря в ___.", instr="Completa", size=22, gap=10)
e.ex("B1", "Completa la frase", "пять", "cinque chilometri",
     "Ночной забег — ___ километров.", instr="Completa", size=22, gap=10)
e.ex("B1", "Completa la frase", "30", "30 dicembre",
     "Последние матчи года — ___ декабря.", instr="Completa", size=22, gap=10)
e.ex("A2", "Completa la frase", "13:00", "alle 13:00",
     "В Хабаровске забег обещаний — в ___.", instr="Completa", size=22, gap=10)
e.ex("B1", "Completa la frase", "17:30", "17:30 a Novosibirsk",
     "Когда в Москве 13:30, в Новосибирске ___.", instr="Completa", size=22, gap=10)
e.head("C　СПОРТ", 25)
e.match_set("B1", "Abbinamento",
            ["забег", "дистанция", "финиш", "перерыв"],
            ["время без матчей в лиге",
             "спортивный бег",
             "конец дистанции",
             "длина пути в спорте"],
            ["b", "d", "c", "a"],
            ["забег b", "дистанция d", "финиш c", "перерыв a"],
            instr="Abbina le coppie")
e.head("D　ВРЕМЯ ГЛАГОЛА", 25)
e.bridge("Completa con il verbo nella forma giusta.")
e.ex("B1", "Completa la frase", "стартует", "стартовать → стартует",
     "Ночной забег ___ в полночь. (стартовать)", instr="Completa", size=22, gap=10)
e.ex("B1", "Completa la frase", "бегут", "бежать → бегут",
     "Утром люди ___ 2027 метров. (бежать)", instr="Completa", size=22, gap=10)
e.ex("B1", "Completa la frase", "играет", "играть → играет",
     "3 января «Торпедо» ___ с «Ладой». (играть)", instr="Completa", size=22, gap=10)
e.ex("B1", "Completa la frase", "напишите", "написать → напишите",
     "___ обещание на номере! (написать)", instr="Completa", size=22, gap=10)
e.end_report()
fbx = COLX[3]
p.rect(fbx, 1780, CW, 700, fill="#f0eee5")
p.text(fbx + 22, 1826, "СЛОВА СПОРТА", 24, "sans", True, OLIVE)
yyf = 1872
for _ln in ["бег — la corsa, sport sulle gambe", "медаль — una medaglia al traguardo", "номер — il numero di gara sul petto del corridore", "шайба — il disco nero dell’hockey", "вратарь — il portiere", "гол — un gol, il disco in porta", "матч — una partita tra due squadre", "лига — una lega, molte squadre insieme"]:
    yyf = p.para(fbx + 22, yyf, _ln, 21.5, "serif", False, INK, CW - 44, 1.5) + 6
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
