# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · FRONT PAGE (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 5", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WEEKLY IN ENGLISH　Каждую неделю　О чём говорит англоязычный мир", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK OF NOVEMBER 23 TO 29, 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "The Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "АНГЛИЙСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.5　ПОКУПКИ　РОЖДЕСТВО　КИНО", 36, "serif", True, OLIVE, anchor="middle", spacing=7.2)
p.text(975, 372, "ТЕКСТЫ НА АНГЛИЙСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# dark band: black friday
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "BLACK FRIDAY WEEK IS HERE!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Friday, November 27: the big day. The sales began in October — and run to Monday, November 30.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Пятница, 27 ноября　Чёрная пятница уже началась", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Бюджет и зимние счета　См. стр. 6", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "THE BIG STORY　Главная тема", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Black Friday Week: The Sales Started Early", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "By The Lucerna newsroom　Reading level: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("On Friday, November 27, the shops open early for Black Friday — the biggest shopping day of the year. But the sales did not wait for Friday. In Britain, Currys started its sale on October 28, and Argos opened its sale at the end of October. Amazon's Black Friday Week runs from Thursday, November 19, to Cyber Monday, Monday, November 30 — twelve days of deals.")
f.para("Black Friday is one day. The sales last all month. The shops call it “Black November”: a month of offers, not a day. And the warnings are out too. Which?, the consumer group, tracked 175 products through the 2024 sales — and found none of them at its cheapest price of the year on Black Friday itself. For Amazon, 88% of the deals it tracked in 2024 were the same price, or cheaper, at another time of the year.")
f.para("So the rule for this week is simple: check the price before you buy. A bargain is not a bargain if you did not need it. A price cut is only a cut if the old price was real. This issue shows you how to read a deal — and how to say “no” to it, in English.")
f.para("There is help with winter, too. The Budget of October 28 gives £100 to many homes in England this winter, to help pay for energy — for homes in Council Tax bands A to D. The 5p cut in fuel duty, and the VAT cut on home electricity, run until July 2027.")
f.para("Welcome to VOL.5 — and to the Christmas countdown.")
f.bridge("Пояснение — Black Friday = Чёрная пятница (большой день распродаж после Дня благодарения) · a bargain = выгодная покупка · Cyber Monday = Киберпонедельник.")
f.box("THE WEEK IN NUMBERS　Цифры", [
    ("Nov 27 — Black Friday (Чёрная пятница) · Nov 30 — Cyber Monday", "serif", False, INK, 20.5, 1.35),
    ("12 — дней Чёрной пятницы на Amazon", "serif", False, INK, 20.5, 1.35),
    ("175 — товаров проверила Which? в 2024 году (ни один не был дешевле в этот день)", "serif", False, INK, 20.5, 1.35),
    ("£100 — помощь на энергию этой зимой (100 фунтов)", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.head("TRY IT NOW　Попробуй сразу", 25)
f.ex("A2", "Дополнить предложения", "Friday", "пятница",
     "Black Friday is on ___, November 27.", size=20.5, gap=9)
f.ex("A2", "Дополнить предложения", "Monday", "понедельник",
     "Cyber Monday is on ___, November 30.", size=20.5, gap=9)
f.ex("A2", "Дополнить предложения", "sales", "sales = распродажа",
     "The ___ started before Black Friday.", size=20.5, gap=9)
f.ex("A2", "Дополнить предложения", "cheapest", "самый дешёвый",
     "Which? found no product at its ___ price.", size=20.5, gap=9)
f.ex("B1", "Дополнить предложения", "100", "100 фунтов",
     "The Budget gives £___ for winter bills.", size=20.5, gap=9)
f.ex("B1", "Дополнить предложения", "bargain", "bargain = выгодная покупка",
     "A ___ is a thing bought for less than usual.", size=20.5, gap=9)
f.end_report()

# ---- searches chart (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "SEARCHES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "OF THE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Поиски недели　Google Trends", 19, "sans", False, GREY)
gt = [
    ("black friday", 250),
    ("wicked for good", 218),
    ("i'm a celebrity", 186),
    ("strictly blackpool", 140),
    ("advent calendar", 108),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 86
p.text(gx + 22, byy + 16, "Snapshots, mid-November:", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "search interest changes during the day.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "Интерес относителен, цифры неточны.", 19, "sans", False, GREY)

# ---- sommaire (col 3) ----
sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN THIS ISSUE　В этом номере", 24, "sans", True, OLIVE)
som = [
    ("p.2", "Advent begins", "A2"),
    ("p.3", "Two witches and a fox", "A2→B1"),
    ("p.4", "Derby weekend", "B1"),
    ("p.5", "Into the jungle", "B1"),
    ("p.6", "The Budget and your bills", "B2"),
    ("p.7", "Phrases of the week", "A2→B2"),
    ("p.8", "Exercises & answers", "all"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- word of the week (col 3) ----
my = 1652
p.text(gx, my + 24, "THE WORD OF THE WEEK", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "“bargain”", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "a thing bought for less than its usual price. “A real bargain!” = a very good price.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Выгодная покупка. A bargain is a good price, not a cheap thing.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1862, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "turkey.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "A wild turkey, drawn by John James Audubon. Thanksgiving is on Thursday, November 26 — the day before Black Friday, and the first day of the long shopping weekend.",
        "John James Audubon — public domain, via Wikimedia Commons")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-countries")
f2.head("ONE DAY, FOUR DAYS", 25)
f2.para("Black Friday is one day: Friday, November 27. But the sales run for four days — Friday, Saturday, Sunday, and Cyber Monday, November 30. That is why the shops say “Black Friday Weekend”.", 22.5)
f2.para("Read page 6 for the Budget — and the numbers behind the sales.", 22.5)
f2.end_report()
# col 3 IN BRIEF
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "IN BRIEF　Коротко", 24, "sans", True, OLIVE)
brefs = [
    ("BUDGET", "Oct 28: the Chancellor's first Budget. £100 for winter energy bills. (p. 6)"),
    ("JUNGLE", "Mon, Nov 16, 9 p.m.: I'm a Celebrity returns to ITV1. (p. 5)"),
    ("WICKED", "Nov 21: Wicked: For Good opens in cinemas. (p. 3)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "LIGHTNING QUIZ　Блиц-опрос", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Прочитай первую страницу и выбери правильный ответ　Ответы на стр. 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Выбрать ответ", "B", "Чёрная пятница — 27 ноября",
      "Black Friday 2026 is on... A. Nov 26 · B. Nov 27 · C. Nov 30", size=21)
qf.ex("A2", "Выбрать ответ", "A", "Киберпонедельник, 30 ноября",
      "Cyber Monday is on... A. Mon, Nov 30 · B. Fri, Nov 27 · C. Thu, Nov 26", size=21)
qf.ex("A2", "Выбрать ответ", "C", "Двенадцать дней распродаж на Amazon",
      "Amazon's Black Friday Week runs... A. 2 days · B. 7 days · C. 12 days", size=21)
qf.ex("B1", "Выбрать ответ", "B", "Помощь на энергию — только для групп A–D в Англии",
      "The £100 energy payment is for... A. every home in the UK · B. homes in Council Tax bands A–D in England · C. shops", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LIFE　Жизнь", "The Lucerna", "LEVEL A2　Advent begins　Начинается Адвент")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("The First Sunday of Advent: Four Candles, Four Weeks", 32)
f.byline("By The Lucerna newsroom　Reading level: A2")
f.para("On Sunday, November 29, the first candle is lit. It is the first Sunday of Advent — four Sundays of waiting, four candles, and then Christmas Day, on Friday, December 25. In Britain, Advent is the quiet start of Christmas: the markets open, the lights go on, and the countdown begins.")
f.para("The Christmas tree has a long story in Britain. The first royal tree stood at Windsor in December 1800, put up by Queen Charlotte, the German-born wife of King George III. But the tree became famous in 1848, when the Illustrated London News printed a picture of Queen Victoria, Prince Albert and their children around a candlelit tree at Windsor Castle. The tree in the picture stood on a table — not on the floor. In 1850, an American magazine printed the same picture, with the royal family changed into an ordinary family.")
f.para("The tree stood on a table, not on the floor. That is the sentence to remember from this page — and the picture on this page is the American copy, from Godey's Lady's Book, December 1850.")
f.para("This year, the Christmas countdown has a new face. On Tuesday, November 3, John Lewis showed its Christmas advert for 2026: “Gloria and Pickles”. Gloria, played by Dame Kristin Scott Thomas, is a grandmother who wants to give her grandchildren a real present — not money in a card. Pickles, her old toy dog, comes to life and talks her into one last shopping trip. The song is Sam Fender's cover of the Rolling Stones' “You Can't Always Get What You Want”. The line is: “Don't give up on giving.” It is the twentieth John Lewis Christmas advert.")
f.para("And on Monday, November 30, Scotland has its own day: St Andrew's Day, a bank holiday in Scotland. St Andrew is Scotland's patron saint — and the day is the last day of the sales, Cyber Monday, too. One day, two reasons to stay at home — or to go out.")
f.para("Four candles, four weeks. Light one each Sunday, and Christmas will come.")
f.box("THE CALENDAR　Календарь", [
    ("Nov 29 — Первое воскресенье Адвента · Nov 30 — День святого Андрея, Шотландия", "serif", False, INK, 21.5, 1.4),
    ("Dec 25 — Christmas Day, Friday (Рождество, пятница) · Nov 3 — реклама John Lewis (премьера)", "serif", False, INK, 21.5, 1.4),
])
f.head("WHAT IS ON THIS WEEK?", 25)
f.para("Second story of the week — and it is on your screen. On Saturday, November 21, the dancers go to Blackpool for Strictly Come Dancing, and the new Wicked film opens in cinemas. On Thursday, November 26, Zootropolis 2 opens — and on Friday, November 27, the sales reach their peak. Page 3 has the film guide, page 4 the sport.", 23.5)
f.para("On television, the week is just as full. I'm a Celebrity is on every night from the jungle, and the shops are full every day. Advent begins on Sunday — and the first candle is lit.", 23.5)
f.para("How do you say the date of Christmas? “On Friday, December 25.” is the sentence of the week. The phrase box below shows three ways to say it.", 23.5)
f.gloss("Advent = Адвент · a candle = свеча · a patron saint = святой покровитель.")
f.end_report()

# col 3: image + facts (sequential, measured)
ix = COLX[3]
image(p, "christmastree.jpg", ix, 200, CW, 440)
cy3 = caption(p, ix, 640, CW, "“The Christmas Tree”, from Godey's Lady's Book, December 1850 — the American copy of the famous 1848 Windsor picture. The tree stands on a table, with the family around it.",
              "After Joseph Lionel Williams — public domain, via Wikimedia Commons")
sav = ["Advent means “coming”: four Sundays before Christmas.",
       "Queen Charlotte's tree of 1800 was the first royal Christmas tree in Britain.",
       "The 1848 tree was a fir about eight feet high, with six tiers of branches."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 14
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DID YOU KNOW?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "What does your family do in the last week of November? Do you light a candle, open a calendar, or go to a market? Write three sentences in English for VOL.6."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Что делает твоя семья 23–29 ноября? Три предложения по-английски.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "AND YOU?　А ты?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Что делает твоя семья 23–29 ноября? Три предложения по-английски.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- Say it wide box ----
dy = 1540
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "SAY IT: MERRY CHRISTMAS!　Как поздравить с Рождеством", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Three greetings for the season　Три праздничных поздравления", 20, "sans", False, GREY, anchor="end")

def phrase_panel(cx, label, sub, w=280):
    p.rect(cx - w // 2, dy + 66, w, 132, fill="#f0eee5")
    p.text(cx, dy + 126, label, 20, "serif", True, INK, anchor="middle")
    p.text(cx, dy + 168, sub, 20, "sans", False, GREY, anchor="middle")

phrase_panel(299, "Happy Advent!", "Счастливого Адвента!")
phrase_panel(750, "Merry Christmas!", "С Рождеством!", w=380)
phrase_panel(1200, "Happy St Andrew's Day!", "С Днём святого Андрея!")
lx = 1370
ly = dy + 66
for line in [
    ("an advent calendar", "= a calendar with 24 doors"),
    ("a candle", "= a stick of wax that burns"),
    ("a market", "= small shops outside (рынок)"),
    ("a saint", "= a holy person (святой)"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 230, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36

# ---- P2 exercises ----
ey = dy + 265
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCISES　Упражнения стр. 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на стр. 8　Упражнения разных уровней; ищи по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　THE DATE", 25, gap=11)
e.bridge("Дополни по-английски: дата и время.", gap=7)
e.ex("A2", "Дополнить предложения", "29", "29 ноября",
     "Advent begins on Sunday, November ___.", instr="Заполни", size=20.5, gap=9)
e.ex("A2", "Дополнить предложения", "Friday", "Рождество, пятница",
     "Christmas Day is on ___, December 25.", instr="Заполни", size=20.5, gap=9)
e.ex("A2", "Дополнить предложения", "Monday", "День святого Андрея в понедельник",
     "St Andrew's Day is on ___, November 30.", instr="Заполни", size=20.5, gap=9)
e.ex("A2", "Дополнить предложения", "3", "3 ноября",
     "The advert came out on November ___.", instr="Заполни", size=20.5, gap=9)
e.ex("A2", "Дополнить предложения", "1800", "1800 год",
     "The first royal tree dates from ___.", instr="Заполни", size=20.5, gap=9)
e.head("B　WILL", 25, gap=11)
e.bridge("Перепиши с will + глагол (обещания).", gap=7)
e.ex("A2", "Преобразовать предложения", "Families will light the first candle on Sunday.", "light → will light",
     "Families (light) the first candle on Sunday. → ___", instr="Перепиши", size=21.5, gap=9)
e.ex("A2", "Преобразовать предложения", "Christmas will come in four weeks.", "come → will come",
     "Christmas (come) in four weeks. → ___", instr="Перепиши", size=21.5, gap=9)
e.ex("A2", "Преобразовать предложения", "We will open the calendar on December 1.", "open → will open",
     "We (open) the calendar on December 1. → ___", instr="Перепиши", size=21.5, gap=9)
e.ex("B1", "Преобразовать предложения", "Will they watch the advert again?", "Вопрос: will выносится вперёд",
     "They (watch) the advert again? → ___", instr="Перепиши", size=21.5, gap=9)
e.head("C　COMPREHENSION", 25, gap=11)
e.bridge("Прочитай страницу 2 и выбери ответ.", gap=7)
e.ex("A2", "Выбрать ответ", "B", "Первое воскресенье Адвента, 29 ноября",
     "The first Sunday of Advent is... A. Nov 22 · B. Nov 29 · C. Dec 25", size=20.5, gap=9)
e.ex("A2", "Выбрать ответ", "C", "Ёлка стоит на столе",
     "The 1848 tree stood... A. on the floor · B. in the garden · C. on a table", size=20.5, gap=9)
e.ex("A2", "Выбрать ответ", "A", "Реклама называется «Глория и Пиклз»",
     "The advert is called... A. “Gloria and Pickles” · B. “Happy Advent” · C. “The Christmas Tree”", size=20.5, gap=9)
e.ex("A2", "Выбрать ответ", "B", "Банковский выходной в Шотландии",
     "St Andrew's Day is a bank holiday in... A. England · B. Scotland · C. Wales", size=20.5, gap=9)
e.head("D　THE WORDS", 25, gap=11)
e.match_set("A2", "Подобрать пары",
            ["an advent calendar", "a candle", "a market", "a saint"],
            ["a holy person",
             "a calendar with 24 little doors",
             "a place with small shops outside",
             "a stick of wax that burns"],
            ["b", "d", "c", "a"],
            ["advent calendar = адвент-календарь b", "candle = свеча d", "market = рынок c", "saint = святой a"],
            instr="Подбери пары", gap=10)
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
