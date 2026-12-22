# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · КУЛЬТУРА (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("КУЛЬТУРА　CULTUUR", "Lucerna", "УРОВЕНЬ A2 → B1　Четыре сказки, телевидение и концерты")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Четыре сказки в один день: кино 1 января", 32)
f.byline("Van de redactie van Lucerna　Leesniveau: A2 → B1")
f.para("1 января в кино — сразу четыре семейных фильма: «Чебурашка 3», «Волшебник Изумрудного города. Великий и Ужасный», «Умка» и «Хоттабыч». Все четыре — для зрителей от шести лет, и все четыре рассказывают истории, которые родители помнят с детства.")
f.para("Почему именно 1 января? Каникулы длинные — одиннадцать дней, и у семей есть время для кино. Первые два фильма о Чебурашке собрали в прокате около 6,8 и 6,1 миллиарда рублей, поэтому новая сказка выходит в самый сильный день года. [TO-FILL: сборы четырёх фильмов за 1–3 января — вписать после 3 января.]")
f.para("А вечером 1 и 2 января по телевизору — «Песня года»: большой концерт популярных песен, который семьи смотрят дома. А в саму новогоднюю ночь, 31 декабря, с 21:00 — «Новогодняя ночь» на Первом канале и «Новогодний огонёк» на канале «Россия 1» после полуночи. [TO-FILL: точная программа телевидения на 31 декабря — проверить перед печатью.]")
f.para("Для тех, кто любит живую музыку, 31 декабря в 17:00 в «Зарядье» — «Новогодний маскарад», а 3 января в 18:00 там же — оперетта «Летучая мышь», перед ней в 17:00 — лекция о музыке. А «Щелкунчик» в Большом театре после 31 декабря вернётся только 4 января: 1, 2 и 3 января спектакля там нет.")
f.para("Есть и тихий вариант праздника: в Третьяковской галерее идёт выставка «Русский стиль» о художниках конца XIX и начала XX века, она открыта до 27 июня. 1 января музей работает с 14:00, так что сначала — долгий завтрак, потом — картины, а вечером — кино или «Песня года».")
f.para("У каждой сказки — свой герой из детства родителей. Чебурашка — добрый зверёк с большими ушами, Умка — белый медвежонок из мультфильма 1969 года, Хоттабыч — волшебник из старой повести, а Элли идёт по дороге из жёлтого кирпича в Изумрудный город. Поэтому в кино 1 января идут не только дети, но и взрослые: они хотят снова увидеть своих героев.")
f.para("Телевизор в эти дни — тоже семейный ритуал: 31 декабря вечером смотрят новогодние программы, в полночь слушают куранты, а 1 января включают «Песню года» и поют знакомые песни вместе с артистами. Так праздник живёт сразу в трёх местах: в кино, в концертном зале и дома у телевизора.")
f.gloss("прокат de vertoningsperiode: de tijd dat een film in de bioscoop draait · сборы de opbrengst, het geld van de kaartjes · оперетта een operette, een lichte muzikale voorstelling.")
f.head("А ЧТО ВЫБРАТЬ?", 25)
f.para("Хотите сказку с детьми — выбирайте один из четырёх фильмов: Чебурашку знают все, а Умка — для самых маленьких. Хотите музыку дома — включайте «Песню года» 1 января вечером.")
f.para("А какой фильм выберете вы? Напишите два предложения: «Я хочу посмотреть..., потому что...» Лучшие ответы — на странице 7 следующего номера.")
f.gloss("потому что omdat, de woorden van de reden · самый маленький het kleinst, kleiner dan alle andere.")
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
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　OEFENINGEN PAGINA 3", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Antwoorden op pagina 8: zoek het nummer van de oefening", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lees de tekst op pagina 3 en kies het juiste antwoord.")
e.ex("A2", "Meerkeuze", "A", "vier films",
     "Сколько семейных фильмов выходит 1 января? A. Четыре · B. Один · C. Тринадцать", size=23, gap=12)
e.ex("A2", "Meerkeuze", "B", "vanaf 6 jaar",
     "Для кого эти фильмы? A. Только для взрослых · B. От шести лет · C. Только для малышей", size=23, gap=12)
e.ex("B1", "Meerkeuze", "B", "1 en 2 januari",
     "Когда покажут «Песню года»? A. 31 декабря · B. 1 и 2 января · C. 7 января", size=23, gap=12)
e.ex("B1", "Meerkeuze", "B", "4 januari",
     "Когда «Щелкунчик» вернётся в Большой? A. 1 января · B. 4 января · C. 27 июня", size=23, gap=12)
e.ex("B1", "Meerkeuze", "C", "tot 27 juni",
     "До какого дня открыта выставка «Русский стиль»? A. До 10 января · B. До 3 января · C. До 27 июня", size=23, gap=12)
e.head("B　ГЛАГОЛЫ И ФОРМЫ", 25)
e.bridge("Vul het werkwoord in de juiste vorm in.")
e.ex("B1", "Vul de zin aan", "выходят", "выходить → выходят",
     "Четыре фильма ___ 1 января. (выходить)", instr="Vul in", size=23, gap=12)
e.ex("B1", "Vul de zin aan", "покажут", "показать → покажут",
     "«Песню года» ___ 1 и 2 января. (показать)", instr="Vul in", size=23, gap=12)
e.ex("B1", "Vul de zin aan", "собрали", "собрать → собрали",
     "Первые фильмы ___ миллиарды рублей. (собрать)", instr="Vul in", size=23, gap=12)
e.ex("A2", "Vul de zin aan", "идёт", "идти → идёт",
     "Выставка «Русский стиль» ___ до 27 июня. (идти)", instr="Vul in", size=23, gap=12)
e.ex("B1", "Vul de zin aan", "выбирайте", "выбирать → выбирайте",
     "___ фильм для всей семьи! (выбирать)", instr="Vul in", size=23, gap=12)
e.head("C　КУЛЬТУРА", 25)
e.match_set("B1", "Koppel de woorden",
            ["«Чебурашка 3»", "«Песня года»", "«Летучая мышь»", "«Русский стиль»"],
            ["концерт по телевизору 1 января",
             "фильм в кино 1 января",
             "выставка в Третьяковской галерее",
             "оперетта в «Зарядье» 3 января"],
            ["b", "a", "d", "c"],
            ["Tsjeboerasjka b", "Lied a", "Vleermuis d", "Stijl c"],
            instr="Koppel de paren")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Zet de woorden in de juiste volgorde.")
e.ex("A2", "Maak zinnen", "Дети смотрят сказку в кино.", "onderwerp–ww–plaats",
     "дети / смотрят сказку / в кино → ___", instr="Zet in de juiste volgorde", size=23, gap=12)
e.ex("A2", "Maak zinnen", "Мы включаем телевизор вечером.", "onderwerp–ww–tijd",
     "мы / включаем телевизор / вечером → ___", instr="Zet in de juiste volgorde", size=23, gap=12)
e.ex("B1", "Maak zinnen", "Фильм выходит 1 января.", "onderwerp–ww–tijd",
     "фильм / выходит / 1 января → ___", instr="Zet in de juiste volgorde", size=23, gap=12)
e.ex("B1", "Maak zinnen", "«Песню года» покажут 1 января.", "onderwerp–ww–tijd",
     "«Песню года» / покажут / 1 января → ___", instr="Zet in de juiste volgorde", size=23, gap=12)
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
f.byline("Sportredactie van Lucerna　Niveau: B1")
f.para("Новый год можно встретить не только за столом. В Лужниках в Москве 31 декабря в 23:00 — семейный забег, а ровно в полночь, 1 января в 00:00, стартует ночной забег на пять километров для участников от четырнадцати лет. На финише — медаль и горячий чай.")
f.para("А утром 1 января во многих городах — «Забег обещаний»: люди бегут 2027 метров, а на номере пишут обещание себе на новый год, например «читать по-русски каждый день». Во многих городах старт в 12:00, в Хабаровске — в 13:00. [TO-FILL: сколько людей пробежало 1 января — вписать после забегов.]")
f.para("Хоккей в эти дни отдыхает вместе со страной: КХЛ не играет с 31 декабря по 2 января. Последние матчи года — в среду, 30 декабря, например «Локомотив» — «Ак Барс» в 19:30. А в воскресенье, 3 января, лига играет снова: «Торпедо» — «Лада» и «Сибирь» — «Амур».")
f.para("Почему люди бегут именно 1 января? Потому что обещание легче дать в первый день года, а 2027 метров — дистанция для всех: можно бежать, можно идти пешком. Главное — не скорость, а слово, которое вы дали себе. А какое обещание напишете вы?")
f.para("А хоккейная неделя начинается ещё до праздника: в понедельник, 28 декабря, «Торпедо» играет с «Ак Барсом» в 19:30. Потом лига отдыхает три дня — и это тоже часть праздника: даже большой спорт в новогоднюю ночь смотрит куранты, а не шайбу.")
f.gloss("забег een hardloopwedstrijd · дистанция de afstand, de lengte van het parcours · стартовать van start gaan · финиш de finish, het einde van het parcours.")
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
p.text(MX, ty, "БЕГ: РАСПИСАНИЕ　HARDLOPEN: TIJDEN", 26, "sans", True, OLIVE)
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
p.text(MX, ty2, "КХЛ: 28 ДЕКАБРЯ — 3 ЯНВАРЯ　KHL: 28 DECEMBER – 3 JANUARI", 26, "sans", True, OLIVE)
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
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　OEFENINGEN PAGINA 4", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Antwoorden op pagina 8: zoek het nummer van de oefening", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lees de tekst op pagina 4 en kies het juiste antwoord.")
e.ex("B1", "Meerkeuze", "B", "om middernacht",
     "Когда стартует ночной забег в Лужниках? A. В 23:00 · B. В полночь · C. В 12:00", size=22, gap=10)
e.ex("B1", "Meerkeuze", "C", "2027 meter",
     "Какая дистанция у забега обещаний? A. Пять километров · B. Один километр · C. 2027 метров", size=22, gap=10)
e.ex("B1", "Meerkeuze", "A", "belofte aan jezelf",
     "Что пишут на номере? A. Обещание себе · B. Адрес дома · C. Название фильма", size=22, gap=10)
e.ex("B1", "Meerkeuze", "B", "3 januari",
     "Когда КХЛ играет снова? A. 31 декабря · B. 3 января · C. 11 января", size=22, gap=10)
e.ex("B1", "Meerkeuze", "C", "medaille en hete thee",
     "Что получают на финише ночного забега? A. Книгу · B. Билет в кино · C. Медаль и горячий чай", size=22, gap=10)
e.head("B　СЧЁТ И ДАТЫ", 25)
e.bridge("Vul in met getallen en datums van pagina 4.")
e.ex("A2", "Vul de zin aan", "23:00", "om 23.00 uur",
     "Семейный забег — 31 декабря в ___.", instr="Vul in", size=22, gap=10)
e.ex("B1", "Vul de zin aan", "пять", "vijf kilometer",
     "Ночной забег — ___ километров.", instr="Vul in", size=22, gap=10)
e.ex("B1", "Vul de zin aan", "30", "30 december",
     "Последние матчи года — ___ декабря.", instr="Vul in", size=22, gap=10)
e.ex("A2", "Vul de zin aan", "13:00", "om 13.00 uur",
     "В Хабаровске забег обещаний — в ___.", instr="Vul in", size=22, gap=10)
e.ex("B1", "Vul de zin aan", "17:30", "17.30 Novosibirsk",
     "Когда в Москве 13:30, в Новосибирске ___.", instr="Vul in", size=22, gap=10)
e.head("C　СПОРТ", 25)
e.match_set("B1", "Koppel de woorden",
            ["забег", "дистанция", "финиш", "перерыв"],
            ["время без матчей в лиге",
             "спортивный бег",
             "конец дистанции",
             "длина пути в спорте"],
            ["b", "d", "c", "a"],
            ["забег b", "дистанция d", "финиш c", "перерыв a"],
            instr="Koppel de paren")
e.head("D　ВРЕМЯ ГЛАГОЛА", 25)
e.bridge("Vul het werkwoord in de juiste vorm in.")
e.ex("B1", "Vul de zin aan", "стартует", "стартовать → стартует",
     "Ночной забег ___ в полночь. (стартовать)", instr="Vul in", size=22, gap=10)
e.ex("B1", "Vul de zin aan", "бегут", "бежать → бегут",
     "Утром люди ___ 2027 метров. (бежать)", instr="Vul in", size=22, gap=10)
e.ex("B1", "Vul de zin aan", "играет", "играть → играет",
     "3 января «Торпедо» ___ с «Ладой». (играть)", instr="Vul in", size=22, gap=10)
e.ex("B1", "Vul de zin aan", "напишите", "написать → напишите",
     "___ обещание на номере! (написать)", instr="Vul in", size=22, gap=10)
e.end_report()
fbx = COLX[3]
p.rect(fbx, 1780, CW, 700, fill="#f0eee5")
p.text(fbx + 22, 1826, "СЛОВА СПОРТА", 24, "sans", True, OLIVE)
yyf = 1872
for _ln in ["бег — hardlopen, sport op je benen", "медаль — een medaille bij de finish", "номер — het startnummer op de borst van de loper", "шайба — de zwarte puck bij ijshockey", "вратарь — de keeper", "гол — een goal, de puck in het doel", "матч — een wedstrijd tussen twee teams", "лига — een competitie, veel teams samen"]:
    yyf = p.para(fbx + 22, yyf, _ln, 21.5, "serif", False, INK, CW - 44, 1.5) + 6
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
