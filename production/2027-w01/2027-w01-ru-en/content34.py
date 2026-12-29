# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · КУЛЬТУРА (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("КУЛЬТУРА　CULTURE", "Lucerna", "УРОВЕНЬ A2 → B1　Сказки в кино, колядки и концерты")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Сказки в кино и колядки на улице", 32)
f.byline("From the Lucerna editors　Reading level: A2 → B1")
f.para("Четыре семейные сказки, которые вышли 1 января, всё ещё идут в кино: «Чебурашка 3», «Волшебник Изумрудного города. Великий и Ужасный», «Умка» и «Хоттабыч». Все четыре — для зрителей от шести лет, и у каждой герой, которого родители помнят с детства.")
f.para("Новогодние каникулы — главный сезон кино: прошлой зимой кинотеатры собрали за праздники больше десяти миллиардов рублей. Сколько соберут четыре сказки в этом году, станет известно после 10 января. [TO-FILL: сборы четырёх фильмов за 1–10 января — вписать после 10 января.] А 4 января к ним добавился мультфильм «Грузовички: Новогоднее приключение».")
f.para("А 7 января, в Рождество, кино уже для взрослых: в этот день выходят, например, драма-комедия «Ночной гость». Так устроена неделя: сначала сказки для всей семьи, потом — фильмы для тех, кто постарше. Проверяйте возраст на афише: у сказок стоит «6+».")
f.para("Но культура этой недели — не только кино. С 7 января начинаются Святки: в деревнях и музеях поют колядки, ходят от дома к дому в костюмах и получают сладости. В Вологде 7 января — «Рождество на Русском Севере», а в музее «Семёнково» 7 и 8 января — «Приходила Коляда».")
f.para("В Москве 7 января в 13:00 в Доме музыки — мюзикл «Ночь перед Рождеством», а 10 января в Кремлёвском дворце — балет «Лебединое озеро». Есть и тихий вариант: ярмарки фестиваля «Путешествие в Рождество» работают каждый день до 20:00.")
f.para("У каждой сказки — свой герой из детства родителей. Чебурашка — добрый зверёк с большими ушами, Умка — белый медвежонок, Хоттабыч — волшебник из старой повести, а Элли идёт по дороге из жёлтого кирпича в Изумрудный город. Поэтому в кино идут не только дети, но и взрослые.")
f.para("Так праздник живёт сразу в трёх местах: в кино, на улице с колядками и дома за столом. А вечером 6 января, в сочельник, многие ждут первую звезду и едят сочиво — пшеницу или рис с мёдом, маком и орехами. Тихий вечер перед большим праздником.")
f.gloss("прокат a film’s run in cinemas · сборы box-office takings, money from tickets · колядки carols sung at Svyatki.")
f.head("А ЧТО ВЫБРАТЬ?", 25)
f.para("Хотите сказку с детьми — выбирайте один из четырёх фильмов: Чебурашку знают все, а Умка — для самых маленьких. Хотите улицу и песни — ищите колядки 7 и 8 января.")
f.para("А какой фильм выберете вы? Напишите два предложения: «Я хочу посмотреть..., потому что...» Лучшие ответы — на странице 7 следующего номера.")
f.gloss("потому что because, words of reason · самый маленький the smallest, smaller than all.")
f.end_report()

ix = COLX[3]
facts = ["Четыре сказки всё ещё в кино.",
         "«Чебурашка 3» — главный фильм недели.",
         "4 января — мультфильм «Грузовички».",
         "7 января — кино для взрослых.",
         "С 7 января — Святки и колядки.",
         "10 января — «Лебединое озеро»."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ГЛАВНОЕ — КОРОТКО", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ideas = ["С детьми: сказка в кино днём.",
         "Дома: сочиво в сочельник.",
         "Тихо: ярмарка до 20:00."]
sy3b = sy3 + sh + 24
shb = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ideas) + 32
p.rect(ix, sy3b, CW, shb, fill="#f0eee5")
yy3 = sy3b + 16
p.text(ix + 22, yy3 + 26, "КАК ПРОВЕСТИ ДЕНЬ", 24, "sans", True, OLIVE)
yy3 += 52
for t in ideas:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
kino = ["4 января — «Грузовички» в кино.",
        "6 января — сочельник, первая звезда.",
        "7 января — Рождество и колядки.",
        "10 января — балет в Кремлёвском дворце."]
sy3c = sy3b + shb + 24
shc = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in kino) + 32
p.rect(ix, sy3c, CW, shc, fill=BOX)
yy3 = sy3c + 16
p.text(ix + 22, yy3 + 26, "КИНО И ПРАЗДНИК: ДАТЫ", 24, "sans", True, OLIVE)
yy3 += 52
for t in kino:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3c + shc)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　PAGE 3 EXERCISES", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Answers on page 8 — find the exercise by its number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Read the text on page 3 and choose the right answer.")
e.ex("A2", "Multiple choice", "A", "four films",
     "Сколько семейных сказок идёт в кино? A. Четыре · B. Один · C. Тринадцать", size=23, gap=12)
e.ex("A2", "Multiple choice", "B", "from the age of six",
     "Для кого эти фильмы? A. Только для взрослых · B. От шести лет · C. Только для малышей", size=23, gap=12)
e.ex("B1", "Multiple choice", "B", "4 January",
     "Когда вышел мультфильм «Грузовички»? A. 1 января · B. 4 января · C. 7 января", size=23, gap=12)
e.ex("B1", "Multiple choice", "B", "7 January",
     "Когда начинаются Святки? A. 1 января · B. 7 января · C. 11 января", size=23, gap=12)
e.ex("B1", "Multiple choice", "C", "10 January",
     "Когда балет «Лебединое озеро»? A. 4 января · B. 7 января · C. 10 января", size=23, gap=12)
e.head("B　ГЛАГОЛЫ И ФОРМЫ", 25)
e.bridge("Fill in the verb in the right form.")
e.ex("B1", "Sentence completion", "идут", "идти → идут",
     "Четыре сказки ___ в кино всю неделю. (идти)", instr="Fill in", size=23, gap=12)
e.ex("B1", "Sentence completion", "поют", "петь → поют",
     "На Святки ___ колядки. (петь)", instr="Fill in", size=23, gap=12)
e.ex("B1", "Sentence completion", "соберут", "собрать → соберут",
     "Сколько ___ сказки, узнаем после 10 января. (собрать)", instr="Fill in", size=23, gap=12)
e.ex("A2", "Sentence completion", "работает", "работать → работает",
     "Ярмарка ___ каждый день до 20:00. (работать)", instr="Fill in", size=23, gap=12)
e.ex("B1", "Sentence completion", "выбирайте", "выбирать → выбирайте",
     "___ фильм для всей семьи! (выбирать)", instr="Fill in", size=23, gap=12)
e.head("C　КУЛЬТУРА", 25)
e.match_set("B1", "Matching",
            ["«Чебурашка 3»", "Колядки", "«Лебединое озеро»", "Сочиво"],
            ["песни на Святки",
             "фильм в кино",
             "блюдо в сочельник",
             "балет 10 января"],
            ["b", "a", "d", "c"],
            ["Cheburashka b", "Kolyadki a", "Swan Lake d", "Sochivo c"],
            instr="Match the pairs")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Put the words in the right order.")
e.ex("A2", "Sentence building", "Дети смотрят сказку в кино.", "subject + verb + place",
     "дети / смотрят сказку / в кино → ___", instr="Build the sentence", size=23, gap=12)
e.ex("A2", "Sentence building", "Мы поём колядки вечером.", "subject + verb + time",
     "мы / поём колядки / вечером → ___", instr="Build the sentence", size=23, gap=12)
e.ex("B1", "Sentence building", "Мультфильм вышел 4 января.", "subject + verb + time",
     "мультфильм / вышел / 4 января → ___", instr="Build the sentence", size=23, gap=12)
e.ex("B1", "Sentence building", "Святки начинаются 7 января.", "subject + verb + time",
     "Святки / начинаются / 7 января → ___", instr="Build the sentence", size=23, gap=12)
e.end_report()
fbx = COLX[3]
p.rect(fbx, 2060, CW, 480, fill="#f0eee5")
p.text(fbx + 22, 2106, "ДИАЛОГ У КАССЫ КИНО", 24, "sans", True, OLIVE)
yyf = 2152
for _ln in ["— Здравствуйте! Три билета на «Чебурашку 3», пожалуйста.", "— На какое время?", "— На двенадцать часов, 7 января.", "— Два взрослых и один детский?", "— Да, пожалуйста. Вот карта.", "— Приятного фильма! С Рождеством!"]:
    yyf = p.para(fbx + 22, yyf, _ln, 21.5, "serif", False, INK, CW - 44, 1.5) + 6
p.foot(3)
p.save(f"{OUT}/p3-kultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · СПОРТ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("СПОРТ　SPORT", "Lucerna", "УРОВЕНЬ B1　Хоккей почти каждый день и катки")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 960, tag="P4-main")
f.title("Хоккей без перерыва: матчи всю неделю", 32)
f.byline("Lucerna sports desk　Level: B1")
f.para("Хоккейная лига КХЛ вернулась после новогоднего перерыва 3 января — и теперь играет почти каждый день. В понедельник, 4 января, например «СКА» играет со «Спартаком» в Петербурге, а «Локомотив» — с «Адмиралом» в Ярославле. Каникулы — лучшее время для болельщиков.")
f.para("В Москве главные матчи — в конце недели. В пятницу, 8 января, на «ВТБ Арене» московское «Динамо» играет с минским «Динамо», а в воскресенье, 10 января, там же «Динамо» — ЦСКА. По афише билеты начинаются от 350 рублей за верхний ярус. [TO-FILL: счёты матчей 4–10 января — вписать после матчей.]")
f.para("А кто не смотрит хоккей, тот сам выходит на лёд. На ВДНХ в ночь с 6 на 7 января катаются до трёх часов ночи, а в Парке Горького до 10 января ледовые дорожки — сцена: там играют спектакли прямо на коньках. Билет днём — 1200 рублей, вечером — 1500.")
f.para("Почему спорт так популярен именно в каникулы? Потому что у людей есть время: можно днём кататься на коньках, а вечером смотреть хоккей. Главное — не результат, а движение после долгих праздников за столом. А вы за какую команду болеете?")
f.para("9 января в Москве ещё и фестиваль «Лыжник»: трассы в парках «Тушинский», «Лосиный Остров» и Измайловском. Точное расписание проверяйте у организаторов. А 11 января страна вернётся на работу — и спорт снова станет вечерним.")
f.gloss("болельщик a fan, a person who watches sport · ярус a tier, a row of seats at a stadium · трасса a ski track, a road for skis.")
f.end_report()

bx = COLX[3]
kor = ["4 января — «СКА» — «Спартак».",
       "8 января — «Динамо» — «Динамо» Минск.",
       "10 января — «Динамо» — ЦСКА.",
       "Билеты — от 350 рублей."]
sy4 = 200
sh4 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in kor) + 32
p.rect(bx, sy4, CW, sh4, fill=BOX)
yy4 = sy4 + 16
p.text(bx + 22, yy4 + 26, "ХОККЕЙ: МАТЧИ", 24, "sans", True, OLIVE)
yy4 += 52
for t in kor:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ovi = ["Ночь 6–7 января — каток ВДНХ.",
       "До 10 января — театр на льду.",
       "9 января — фестиваль «Лыжник».",
       "11 января — снова на работу."]
sy4b = sy4 + sh4 + 24
sh4b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ovi) + 32
p.rect(bx, sy4b, CW, sh4b, fill="#f0eee5")
yy4 = sy4b + 16
p.text(bx + 22, yy4 + 26, "КАТКИ И ЛЫЖИ", 24, "sans", True, OLIVE)
yy4 += 52
for t in ovi:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy4b + sh4b)

ty = 1000
p.text(MX, ty, "КАТКИ: РАСПИСАНИЕ　RINKS: TIMETABLE", 26, "sans", True, OLIVE)
fix16 = [
    ("06–07.01.", "Ночной каток на ВДНХ, до 03:00"),
    ("07.01.", "ВДНХ: сеансы в 14:30 и 19:00"),
    ("До 10.01.", "Парк Горького: спектакли на льду"),
    ("09.01.", "Фестиваль «Лыжник» в парках"),
    ("Билет", "Парк Горького: 1200 ₽ днём"),
    ("Вечер", "Парк Горького: 1500 ₽ вечером"),
    ("Итоги", "[TO-FILL: погода и лёд 9–10 января]"),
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
p.text(MX, ty2, "КХЛ: 4–10 ЯНВАРЯ　KHL: 4–10 JANUARY", 26, "sans", True, OLIVE)
fix17 = [
    ("Пн 04.01.", "«СКА» — «Спартак», Петербург"),
    ("Пн 04.01.", "«Локомотив» — «Адмирал»"),
    ("Вт 05.01.", "«Сибирь» — «Торпедо»"),
    ("Вт 05.01.", "ЦСКА — «Лада», Москва"),
    ("Пт 08.01.", "«Динамо» — «Динамо» Минск"),
    ("Вс 10.01.", "«Динамо» — ЦСКА, Москва"),
    ("Итоги", "[TO-FILL: счёты матчей 4–10 января]"),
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
dy17 = p.para(MX, ty3 + 34, "Обратите внимание: матчи идут почти каждый день, но счёты мы узнаем только после игр. [TO-FILL: счёты матчей 4–10 января — вписать после матчей.] Хороший болельщик проверяет результат, а не угадывает его.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
print("P4 tables end", dy17)

ey = dy17 + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　PAGE 4 EXERCISES", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Answers on page 8 — find the exercise by its number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Read the text on page 4 and choose the right answer.")
e.ex("B1", "Multiple choice", "B", "3 January",
     "Когда КХЛ вернулась после перерыва? A. 1 января · B. 3 января · C. 11 января", size=22, gap=10)
e.ex("B1", "Multiple choice", "C", "10 January",
     "Когда «Динамо» играет с ЦСКА? A. 4 января · B. 8 января · C. 10 января", size=22, gap=10)
e.ex("B1", "Multiple choice", "A", "from 350 roubles",
     "Сколько стоят билеты на хоккей? A. От 350 рублей · B. От 5000 рублей · C. Бесплатно", size=22, gap=10)
e.ex("B1", "Multiple choice", "B", "8 January",
     "Когда два «Динамо» играют друг с другом? A. 4 января · B. 8 января · C. 11 января", size=22, gap=10)
e.ex("B1", "Multiple choice", "C", "shows on the ice",
     "Что играют в Парке Горького? A. Хоккей · B. Футбол · C. Спектакли на льду", size=22, gap=10)
e.head("B　СЧЁТ И ДАТЫ", 25)
e.bridge("Fill in with numbers and dates from page 4.")
e.ex("A2", "Sentence completion", "03:00", "until 03:00",
     "Ночной каток на ВДНХ — до ___.", instr="Fill in", size=22, gap=10)
e.ex("B1", "Sentence completion", "350", "from 350 roubles",
     "Билеты на хоккей — от ___ рублей.", instr="Fill in", size=22, gap=10)
e.ex("B1", "Sentence completion", "10", "10 January",
     "«Динамо» — ЦСКА — ___ января.", instr="Fill in", size=22, gap=10)
e.ex("A2", "Sentence completion", "1200", "1200 roubles",
     "Билет в Парк Горького днём — ___ рублей.", instr="Fill in", size=22, gap=10)
e.ex("B1", "Sentence completion", "1500", "1500 roubles",
     "Вечером тот же билет — ___ рублей.", instr="Fill in", size=22, gap=10)
e.head("C　СПОРТ", 25)
e.match_set("B1", "Matching",
            ["болельщик", "ярус", "трасса", "перерыв"],
            ["время без матчей в лиге",
             "человек, который смотрит спорт",
             "ряд мест на стадионе",
             "дорога для лыж"],
            ["b", "c", "d", "a"],
            ["болельщик b", "ярус c", "трасса d", "перерыв a"],
            instr="Match the pairs")
e.head("D　ВРЕМЯ ГЛАГОЛА", 25)
e.bridge("Fill in the verb in the right form.")
e.ex("B1", "Sentence completion", "играет", "играть → играет",
     "4 января «СКА» ___ со «Спартаком». (играть)", instr="Fill in", size=22, gap=10)
e.ex("B1", "Sentence completion", "катаются", "кататься → катаются",
     "Ночью люди ___ на коньках. (кататься)", instr="Fill in", size=22, gap=10)
e.ex("B1", "Sentence completion", "болеете", "болеть → болеете",
     "А вы за какую команду ___? (болеть)", instr="Fill in", size=22, gap=10)
e.ex("B1", "Sentence completion", "проверяйте", "проверять → проверяйте",
     "___ расписание у организаторов! (проверять)", instr="Fill in", size=22, gap=10)
e.end_report()
fbx = COLX[3]
p.rect(fbx, 1780, CW, 700, fill="#f0eee5")
p.text(fbx + 22, 1826, "СЛОВА СПОРТА", 24, "sans", True, OLIVE)
yyf = 1872
for _ln in ["каток — an ice rink", "коньки — skates, shoes with a blade", "лыжи — skis, for snow and the track", "шайба — the black puck in hockey", "вратарь — the goalkeeper", "гол — a goal, the puck in the net", "матч — one game between two teams", "лига — a league, many teams together"]:
    yyf = p.para(fbx + 22, yyf, _ln, 21.5, "serif", False, INK, CW - 44, 1.5) + 6
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
