# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · КУЛЬТУРА (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("КУЛЬТУРА　CULTURE", "Lucerna", "УРОВЕНЬ A2 → B1　«Ёлки 13» и «Декабрьские вечера»")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("«Ёлки 13»: Новый год начинается 10 декабря", 32)
f.byline("От редакции Lucerna　Уровень чтения: A2 → B1")
f.para("10 декабря, в четверг, в кино выходят «Ёлки 13» — тринадцатая часть главного новогоднего фильма страны. Пять новелл, режиссёр Жора Крыжовников. В ролях — Сергей Бурунов, Валентина Ляпина, Глеб Калюжный и другие. Фильм выходит на неделю раньше, чем планировали: сначала премьеру ждали 17 декабря.")
f.para("«Ёлки» — это истории про Новый год: про чудеса, про семью и про то, как люди помогают друг другу. Первая часть вышла в 2010 году — фильму уже 16 лет, а его смотрят каждый декабрь.")
f.para("А в тот же день, 10 декабря, начинается ледовое шоу «Щелкунчик» Татьяны Навки на «Навка Арене»: шоу идёт целый месяц, до 10 января. Камила Валиева играет Крысиную королеву — в двух составах с Аделиной Сотниковой. В шоу также Тарасова и Морозов, Степанова и Букин, Марк Кондратюк.")
f.para("1–24 декабря в Пушкинском музее — 45-й фестиваль «Декабрьские вечера Святослава Рихтера». Тема года — маркиза де Помпадур и эпоха рококо: музыка Франции XVIII века — Рамо и Куперен, а также Моцарт и Дебюсси. 12 декабря — вечер «Театр маркизы де Помпадур».")
f.gloss("новелла a short story in a film · премьера the first showing · состав who plays the part.")
f.head("А ЧТО ЕЩЁ 10 ДЕКАБРЯ?", 25)
f.para("В этот день — три премьеры сразу: кино, лёд и фигурное катание. В Чунцине начинается финал Гран-при: Александра Трусова — единственная россиянка. Об этом — на странице 4.")
f.para("А вы любите новогодние фильмы? Какой фильм вы смотрели в прошлом декабре? Напишите нам — что вы смотрите перед Новым годом?")
f.gloss("чудо something hard to explain · эпоха a time, a period.")
f.end_report()

ix = COLX[3]
facts = ["«Ёлки 13» — 10 декабря.",
         "Пять новелл, режиссёр Крыжовников.",
         "«Щелкунчик» — с 10 декабря по 10 января.",
         "Валиева — Крысиная королева.",
         "«Декабрьские вечера» — 1–24 декабря.",
         "Вечер 12.12 — «Театр маркизы де Помпадур»."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ГЛАВНОЕ — КОРОТКО", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ideas = ["В кино 10 декабря: «Ёлки 13».",
         "На лёд: шоу «Щелкунчик».",
         "В музей: «Декабрьские вечера»."]
sy3b = sy3 + sh + 24
shb = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ideas) + 32
p.rect(ix, sy3b, CW, shb, fill="#f0eee5")
yy3 = sy3b + 16
p.text(ix + 22, yy3 + 26, "КАК ПРОВЕСТИ ВЕЧЕР", 24, "sans", True, OLIVE)
yy3 += 52
for t in ideas:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3b + shb)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　PAGE 3 EXERCISES", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Answers on page 8 — find the exercise by its number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Read the text on page 3 and choose the right answer.")
e.ex("A2", "Multiple choice", "A", "10 December",
     "Когда выходят «Ёлки 13»? A. 10 декабря · B. 17 декабря · C. 23 декабря", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "five novellas",
     "Сколько новелл в фильме? A. Три · B. Пять · C. Тринадцать", size=20, gap=8)
e.ex("B1", "Multiple choice", "A", "Zhora Kryzhovnikov",
     "Кто режиссёр «Ёлок 13»? A. Жора Крыжовников · B. Татьяна Навка · C. Юрий Башмет", size=20, gap=8)
e.ex("B1", "Multiple choice", "B", "Valieva and Sotnikova",
     "Кто играет Крысиную королеву в «Щелкунчике»? A. Только Аделина Сотникова · B. Камила Валиева и Аделина Сотникова · C. Александра Трусова", size=20, gap=8)
e.ex("B1", "Multiple choice", "C", "12 December",
     "Когда вечер «Театр маркизы де Помпадур»? A. 1 декабря · B. 10 декабря · C. 12 декабря", size=20, gap=8)
e.head("B　ГЛАГОЛЫ И ФОРМЫ", 25)
e.bridge("Fill in the verb in the right form.")
e.ex("B1", "Sentence completion", "выходят", "выходить → выходят",
     "«Ёлки 13» ___ 10 декабря. (выйти)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "вышла", "выйти → вышла",
     "Первая часть «Ёлок» ___ в 2010 году. (выйти)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "идёт", "идти → идёт",
     "Шоу «Щелкунчик» ___ до 10 января. (идти)", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "начался", "начаться → начался",
     "Фестиваль ___ 1 декабря. (начаться)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "играет", "играть → играет",
     "Валиева ___ Крысиную королеву. (играть)", instr="Fill in", size=20, gap=8)
e.head("C　КИНО И МУЗЫКА", 25)
e.match_set("B1", "Matching",
            ["«Ёлки 13»", "«Щелкунчик»", "«Декабрьские вечера»", "«Зима в Простоквашино»"],
            ["музыкальный фестиваль в Пушкинском музее",
             "новогодняя комедия, выходит 10 декабря",
             "мультфильм, выходит 17 декабря (смотрите страницу 7)",
             "ледовое шоу, идёт с 10 декабря"],
            ["b", "d", "a", "c"],
            ["«Ёлки 13» b", "«Щелкунчик» d", "«Evenings» a", "«Простоквашино» c"],
            instr="Match the pairs")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Put the words in the right order.")
e.ex("A2", "Sentence building", "«Ёлки 13» выходят 10 декабря.", "Subject + verb + time",
     "«Ёлки 13» / выходят / 10 декабря → ___", instr="Build the sentence", size=20, gap=8)
e.ex("A2", "Sentence building", "Валиева играет Крысиную королеву.", "Subject + verb + object",
     "Валиева / играет / Крысиную королеву → ___", instr="Build the sentence", size=20, gap=8)
e.ex("B1", "Sentence building", "Фестиваль начался 1 декабря.", "Subject + verb + time",
     "фестиваль / начался / 1 декабря → ___", instr="Build the sentence", size=20, gap=8)
e.ex("B1", "Sentence building", "День трёх премьер — 10 декабря.", "Subject + time",
     "день трёх премьер / 10 декабря → ___", instr="Build the sentence", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · СПОРТ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("СПОРТ　SPORT", "Lucerna", "УРОВЕНЬ B1　16-й тур: итоги + финал Гран-при")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 960, tag="P4-main")
f.title("16-й тур: «Зенит» разгромил ЦСКА 4:1", 32)
f.byline("От спортивной редакции Lucerna　Уровень чтения: B1")
f.para("16-й тур играли 28–30 ноября — восемь матчей. ЦСКА — «Зенит» 1:4: «Зенит» разгромил ЦСКА на «ВЭБ Арене», Максим Глушенков забил два гола. «Рубин» выиграл у «Акрона» 3:0, «Балтика» — у «Ахмата» 1:0.")
f.para("«Оренбург» проиграл «Родине» 1:2, «Ростов» сыграл вничью с «Краснодаром» 1:1, «Крылья Советов» — с «Динамо» 0:0. «Локомотив» выиграл у «Динамо» из Махачкалы 2:1 — это первая домашняя победа «Локомотива» в сезоне. [TO-FILL: счёт матча «Факел» — «Спартак» (30 ноября) — вписать 7 декабря.]")
f.para("После 16 туров «Зенит» — первый, 34 очка: 11 побед, 1 ничья, 4 поражения, мячи 37–19. «Динамо» — второе, 33 очка, «Спартак» — третий, 30 очков после 15 игр. [TO-FILL: таблица после 17 туров — пересчитать 7 декабря.]")
f.para("А 10–13 декабря в Чунцине — финал Гран-при по фигурному катанию. Александра Трусова (Игнатова) — единственная россиянка в финале: два серебра этапов в Китае и США, 26 очков. Соперницы — Мао Симада, Ами Накаи, Монэ Тиба из Японии, Нина Петрыкина из Эстонии и Анастасия Губанова из Грузии. Мужской финал — без россиян.")
f.gloss("разгромить to win by a big score · сыграть вничью 1:1 or 0:0 · отобраться to reach the final.")
f.end_report()

bx = COLX[3]
image(p, "football1912.jpg", bx, 200, CW, 250)
cy4 = caption(p, bx, 450, CW, "Сборная России по футболу на Олимпиаде 1912 года. Футболу в России — больше ста лет.",
              "Фото: автор неизвестен, 1912 — общественное достояние (Wikimedia Commons)")
tab = ["1. «Зенит» — 34 очка.",
       "2. «Динамо» — 33 очка.",
       "3. «Спартак» — 30 очков (15 игр).",
       "4. «Краснодар» — 28 очков."]
sy4 = cy4 + 22
sh4 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in tab) + 32
p.rect(bx, sy4, CW, sh4, fill=BOX)
yy4 = sy4 + 16
p.text(bx + 22, yy4 + 26, "ТАБЛИЦА ПОСЛЕ 16 ТУРОВ", 24, "sans", True, OLIVE)
yy4 += 52
for t in tab:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy4 + sh4)

ty = 1000
p.text(MX, ty, "16-Й ТУР: РЕЗУЛЬТАТЫ　Round 16 results", 26, "sans", True, OLIVE)
fix16 = [
    ("Сб 28.11.", "«Рубин» — «Акрон» 3:0"),
    ("Сб 28.11.", "ЦСКА — «Зенит» 1:4"),
    ("Сб 28.11.", "«Балтика» — «Ахмат» 1:0"),
    ("Вс 29.11.", "«Оренбург» — «Родина» 1:2"),
    ("Вс 29.11.", "«Ростов» — «Краснодар» 1:1"),
    ("Вс 29.11.", "«Крылья Советов» — «Динамо» 0:0"),
    ("Вс 29.11.", "«Локомотив» — «Динамо» Мх 2:1"),
    ("Пн 30.11. 19:30", "«Факел» — «Спартак» [TO-FILL: счёт]"),
]
half = (RIGHT - MX - 28) // 2
yy = ty + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = yy
    for i, (d, m) in enumerate(fix16[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty2 = yy + 24
p.text(MX, ty2, "17-Й ТУР: 4–6 ДЕКАБРЯ　Round 17: 4–6 December", 26, "sans", True, OLIVE)
fix17 = [
    ("Пт 04.12. 19:30", "«Динамо» Мх — «Крылья Советов»"),
    ("Сб 05.12. 13:00", "«Акрон» — «Оренбург»"),
    ("Сб 05.12. 15:15", "«Родина» — ЦСКА"),
    ("Сб 05.12. 17:30", "«Зенит» — «Балтика»"),
    ("Сб 05.12. 19:45", "«Ахмат» — «Локомотив»"),
    ("Вс 06.12. 14:30", "«Факел» — «Ростов»"),
    ("Вс 06.12. 17:00", "«Спартак» — «Динамо»"),
    ("Вс 06.12. 19:30", "«Краснодар» — «Рубин»"),
]
yy = ty2 + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = yy
    for i, (d, m) in enumerate(fix17[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty3 = yy + 24
dy17 = p.para(MX, ty3 + 34, "17-й тур — последний перед зимней паузой. Дерби «Спартак» — «Динамо» — в воскресенье, 6 декабря, в 17:00. [TO-FILL: результаты 17-го тура — вписать 7 декабря.]", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
print("P4 tables end", dy17)

ey = dy17 + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　PAGE 4 EXERCISES", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Answers on page 8 — find the exercise by its number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Read the text on page 4 and choose the right answer.")
e.ex("B1", "Multiple choice", "A", "CSKA v Zenit 1:4",
     "Какой счёт матча ЦСКА — «Зенит»? A. 1:4 · B. 4:1 · C. 0:0", size=19.5, gap=6)
e.ex("B1", "Multiple choice", "B", "Glushenkov scored twice",
     "Кто забил два гола в матче ЦСКА — «Зенит»? A. Миранчук · B. Глушенков · C. Каримов", size=19.5, gap=6)
e.ex("B1", "Multiple choice", "C", "34 points",
     "Сколько очков у «Зенита» после 16 туров? A. 32 · B. 33 · C. 34", size=19.5, gap=6)
e.ex("B1", "Multiple choice", "C", "Zenit are first",
     "Кто первый после 16 туров? A. «Динамо» · B. «Спартак» · C. «Зенит»", size=19.5, gap=6)
e.ex("B1", "Multiple choice", "B", "Trusova is the only one",
     "Кто единственная россиянка в финале Гран-при? A. Петросян · B. Трусова · C. Валиева", size=19.5, gap=6)
e.head("B　СЧЁТ И ДАТЫ", 25)
e.bridge("Fill in with numbers and times from page 4.")
e.ex("A2", "Sentence completion", "1:4", "CSKA v Zenit 1:4",
     "ЦСКА — «Зенит» ___.", instr="Fill in", size=19.5, gap=6)
e.ex("B1", "Sentence completion", "34", "34 points",
     "У «Зенита» после 16 туров ___ очка.", instr="Fill in", size=19.5, gap=6)
e.ex("B1", "Sentence completion", "два", "two goals",
     "Глушенков забил ___ гола.", instr="Fill in", size=19.5, gap=6)
e.ex("A2", "Sentence completion", "17:00", "17:00",
     "Дерби «Спартак» — «Динамо» начнётся в ___.", instr="Fill in", size=19.5, gap=6)
e.ex("B1", "Sentence completion", "Чунцине", "the final is in Chongqing",
     "Финал Гран-при пройдёт в ___.", instr="Fill in", size=19.5, gap=6)
e.head("C　КОМАНДЫ И МАТЧИ", 25)
e.match_set("B1", "Matching",
            ["«Рубин»", "«Балтика»", "«Локомотив»", "«Ростов»"],
            ["сыграл вничью с «Краснодаром»",
             "выиграл у «Акрона» 3:0",
             "выиграл у «Динамо» Мх 2:1",
             "выиграл у «Ахмата» 1:0"],
            ["b", "d", "c", "a"],
            ["«Рубин» b", "«Балтика» d", "«Локомотив» c", "«Ростов» a"],
            instr="Match the pairs")
e.head("D　ВРЕМЯ ГЛАГОЛА", 25)
e.bridge("Fill in the verb in the right form.")
e.ex("B1", "Sentence completion", "разгромил", "разгромить → разгромил",
     "«Зенит» ___ ЦСКА 4:1. (разгромить)", instr="Fill in", size=19.5, gap=6)
e.ex("B1", "Sentence completion", "сыграл вничью", "сыграть вничью",
     "«Ростов» ___ с «Краснодаром» 1:1. (сыграть вничью)", instr="Fill in", size=19.5, gap=6)
e.ex("B1", "Sentence completion", "выиграл", "выиграть → выиграл",
     "«Локомотив» ___ у «Динамо» Мх 2:1. (выиграть)", instr="Fill in", size=19.5, gap=6)
e.ex("B1", "Sentence completion", "начнётся", "начаться → начнётся",
     "17-й тур ___ 4 декабря. (начаться)", instr="Fill in", size=19.5, gap=6)
e.end_report()
# --- KHL box in the free space below the exercises (col 3) ---
abx = COLX[3]
aby = 2170
atext = ("Хоккей: 26 ноября ЦСКА обыграл «Спартак» 5:1 в дерби — на «Мегаспорте». "
         "А 30 ноября ЦСКА играл с «Шанхайскими Драконами», 2 декабря — с «Северсталью», "
         "а «Авангард» — со «Спартаком». 3 декабря — «Металлург» — СКА, 5 декабря — «Автомобилист» — СКА.")
ah = 62 + len(wrap(atext, "serif", False, 20.5, CW - 44)) * 29 + 32
p.rect(abx, aby, CW, ah, fill="#f0eee5")
ayy = aby + 16
p.text(abx + 22, ayy + 26, "ХОККЕЙ: ЦСКА — «СПАРТАК» 5:1", 24, "sans", True, OLIVE)
ayy += 52
ayy = p.para(abx + 22, ayy + 21, atext, 20.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 khl ends", ayy)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
