# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1　FRONT PAGE (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 10", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WEEKLY IN ENGLISH　Один выпуск в неделю　Настоящая жизнь по-английски", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "28 ДЕК. 2026 — 3 ЯНВ. 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "The Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "АНГЛИЙСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.10　НОВЫЙ ГОД　ЧЕТЫРЕ ПОЛУНОЧИ", 36, "serif", True, OLIVE, anchor="middle", spacing=2)
p.text(975, 372, "АНГЛИЙСКИЙ　ТЕКСТ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "ONE NIGHT, FOUR MIDNIGHTS!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Auckland, Sydney, London and Toronto — Thursday, December 31.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "DECEMBER 31　The countdown", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "From summer to winter", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "THE BIG STORY　Главная тема", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "One Night, Four Midnights", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "By The Lucerna newsroom　Reading level: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("On Thursday, December 31, four cities count down to midnight. Auckland goes first: lights on the Sky Tower from 9 p.m., then fireworks at midnight, in summer. Sydney is next, with a smoking ceremony at 7:30 p.m., family fireworks at 9 p.m. and the big harbour fireworks at midnight. One night, four midnights.")
f.para("London waits in the cold. Each ticketed vantage point by the Thames opens at 8 p.m., and the fireworks come at midnight. In Edinburgh, the street party fills Princes Street from 8 p.m., with fireworks over the castle and everybody singing Auld Lang Syne. Toronto is last of the four: a free party by the lake from 10 p.m., ten minutes of fireworks at midnight, and free TTC travel from 7 p.m. to 8 a.m.")
f.box("FROM VOL.9 — THE RESULTS", [
("VOL.9 promised the Boxing Day scores and the Christmas Number One. They were not known at press time; they are printed here. 【TO-FILL T1/T2】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5, gap=8)
f.para("The clocks tell the story. When Auckland reaches midnight, London is still at 11 a.m. on December 31. When Sydney reaches midnight, London is at 1 p.m. And when Toronto reaches midnight, London is at 5 a.m. on January 1 — the new year is already five hours old there.")
f.para("Also this week: Hogmanay in Edinburgh (page 3), the darts final on Sunday, January 3 (page 4), and a cold swim in Vancouver (page 2).")
f.box("DARTS FINAL — SUNDAY", [
("The World Darts Championship final is on Sunday, January 3, at 8 p.m. in London. The winner is not known at press time; VOL.11 will report it. 【TO-FILL T7】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5, gap=8)
f.para("Why count down? The last ten seconds are the same in every city: ten, nine, eight... Then the fireworks, the singing, and the first minute of the new year. In Auckland it is a summer night; in Toronto it is deep winter. The countdown is the same. Happy New Year — four times.")
f.para("There is a quieter countdown too: the last working day, the last train home, the last phone call of the year. Then the bells, the fireworks, and the first morning — a parade in London, a cold swim in Vancouver, and resolutions everywhere. The year turns in public, but it starts in private.")
f.bridge("Прим.: a countdown = последние секунды перед полуночью; fireworks = яркие огни в небе; a vantage point = удобное место, откуда смотреть.", gap=6)
f.head("TRY IT NOW", 25, gap=6)
f.ex("A2", "Дополните предложение", "Thursday", "канун — четверг",
"New Year's Eve is on ___, December 31.", size=19.5, gap=4)
f.ex("A2", "Дополните предложение", "Auckland", "Окленд — первым",
"___ goes first, with lights on the Sky Tower.", size=19.5, gap=4)
f.ex("A2", "Дополните предложение", "Sydney", "гавань Сиднея",
"The big harbour fireworks are in ___.", size=19.5, gap=4)
f.ex("A2", "Дополните предложение", "Toronto", "Торонто — последний",
"___ is last of the four cities.", size=19.5, gap=4)
f.ex("B1", "Дополните предложение", "11 a.m.", "Лондон: 11:00",
"At Auckland midnight, London is at ___.", size=19.5, gap=4)
f.ex("B1", "Дополните предложение", "Sunday", "финал — в воскресенье",
"The darts final is on ___, January 3.", size=19.5, gap=4)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "SEARCHES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "OF THE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Учебные данные: читайте столбцы", 19, "sans", False, GREY)
gt = [
("new year fireworks", 250),
("hogmanay edinburgh", 218),
("darts final", 186),
("dry january", 140),
("polar bear swim", 108),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 86
p.text(gx + 22, byy + 16, "Учебные данные для этого урока:", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "столбцы — относительный интерес,", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "не настоящие числа запросов.", 19, "sans", False, GREY)

sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN THIS ISSUE", 24, "sans", True, OLIVE)
som = [
("p.2", "A clean page for January", "A2"),
("p.3", "Hogmanay: four days", "A2→B1"),
("p.4", "Football, darts and cricket", "B1"),
("p.5", "Young players, summer tennis", "B1"),
("p.6", "Honours: who gets a medal?", "B2"),
("p.7", "Words of the week", "A2→B2"),
("p.8", "Exercises & answers", "all"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "THE WORD OF THE WEEK", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "“countdown”", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "последние секунды перед полуночью. “Ten, nine, eight... the countdown begins.”", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Каждый город ведёт обратный отсчёт. Ночь одна и та же.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1862, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "skytower.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
"Башня Sky Tower в Окленде, Новая Зеландия, над деревьями. В канун Нового года её огни загораются в 21:00, а в полночь — фейерверк.",
"August Dominus — CC0, via Wikimedia Commons")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-clocks")
f2.head("ONE NIGHT, FOUR CLOCKS", 25)
f2.para("Auckland midnight is 11 a.m. in London. Sydney midnight is 1 p.m. in London. Toronto midnight is 5 a.m. in London, on January 1.", 22.5)
f2.para("One night, four clocks — and summer at one end, winter at the other.", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "IN BRIEF", 24, "sans", True, OLIVE)
brefs = [
("HOGMANAY", "Edinburgh celebrates for four days, from Tuesday, December 29. (p. 3)"),
("DARTS", "The darts final is on Sunday, January 3, at 8 p.m. in London. (p. 4)"),
("HONOURS", "The New Year Honours list is published this week. (p. 6)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "LIGHTNING QUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Прочитайте первую страницу и выберите верный ответ. Ответы — на странице 8.", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Выбор ответа", "C", "канун — 31 декабря",
"New Year's Eve is on... A. Dec 28　B. Jan 1　C. Dec 31", size=21)
qf.ex("A2", "Выбор ответа", "B", "Окленд — первым",
"The first midnight is in... A. Sydney　B. Auckland　C. London", size=21)
qf.ex("A2", "Выбор ответа", "A", "Торонто — последний",
"The last midnight of the four is in... A. Toronto　B. London　C. Sydney", size=21)
qf.ex("B1", "Выбор ответа", "D", "финал — 3 января",
"The darts final is on... A. Dec 31　B. Jan 1　C. Jan 2　D. Jan 3", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2　LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LIFE", "The Lucerna", "LEVEL A2　A clean page for January")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P2-feature")
f.title("A Clean Page for January", 32)
f.byline("By The Lucerna newsroom　Reading level: A2")
f.para("On Friday, January 1, two British challenges begin, and both run for 31 days. Dry January, from the charity Alcohol Change UK, asks people to give up alcohol for the month, with a free app and daily emails to help. Veganuary asks people to eat plant-based food for January, with 31 emails and recipes. A new year, a clean page.")
f.para("A clean page needs care. If you drink heavily every day, stopping suddenly can be dangerous — the charity says so itself. Talk to a doctor first. For most people, the challenge is simpler: say no at parties, drink water, and see how the month feels. Small steps, every day, for 31 days.")
f.para("January 1 is a holiday, and the cities celebrate in the street. In London, the New Year's Day parade starts at 1 p.m. near Piccadilly and walks to Westminster; watching is free. In Vancouver, Canada, the Polar Bear Swim starts at English Bay: a costume contest at 1:20 p.m., then everybody runs into the cold Pacific at 2:30 p.m. It is the 107th swim, and it is free.")
f.para("The holidays are not the same everywhere. January 1 is a bank holiday across Britain. In Scotland, January 2 is a holiday too; this year it falls on a Saturday, so the holiday moves to Monday, January 4. In New Zealand, January 1 and January 2 are public holidays, and the Saturday holiday also moves to Monday, January 4. Same new year, different days off.")
f.box("THE CALENDAR", [
("Dec 31 — New Year's Eve, Thursday　Jan 1 — New Year's Day, Friday", "serif", False, INK, 21.5, 1.4),
("Jan 1 — Dry January and Veganuary begin　Jan 4 — Scotland's moved holiday", "serif", False, INK, 21.5, 1.4),
])
f.head("WHAT IS ON THIS WEEK?", 25)
f.para("On New Year's Eve: fireworks in four cities (page 1) and Hogmanay in Edinburgh (page 3). On January 1: the London parade, the Vancouver swim, and two new challenges.", 23.5)
f.para("How do you say it? “Happy New Year!” is the sentence of the week. Then try the phrases below: three things to say this week.", 23.5)
f.para("The challenges work because they are shared. Friends do Dry January together and compare notes; families cook Veganuary recipes and argue about them happily. A resolution alone is hard. A resolution with a calendar, an app and a friend is a game — and games are easier to keep.")
f.para("And the cold swim? Nobody has to swim. Watching is free, the costumes are funny, and hot drinks wait on the beach. The brave run in; the wise watch. Both start the year with a story.")
f.box("31 DAYS, SMALL STEPS", [
("Week 1: say no, drink water, cook one new recipe. Week 2: tell a friend. Week 3: the hard week — small steps. Week 4: nearly there. January 31: you did it.", "serif", False, INK, 21.5, 1.4),
])
f.para("Not every resolution needs a charity. Read ten minutes a day. Walk after lunch. Phone an old friend every Sunday. The best resolutions are small, daily and shared — like this paper. A clean page is not an empty page; it is a page with room for one good sentence a day.")
f.gloss("a resolution = обещание, которое даёшь себе; a challenge = трудное дело, за которое берёшься; a bank holiday = официальный выходной.")
f.end_report()

ix = COLX[3]
image(p, "englishbay.jpg", ix, 200, CW, 440)
cy3 = caption(p, ix, 640, CW, "Бухта English Bay в Ванкувере, Канада, на старой открытке. 1 января пловцы бегут в эту холодную воду на заплыв Polar Bear Swim.",
"Unknown author — public domain, via Wikimedia Commons")
sav = ["Dry January and Veganuary both run for 31 days, from January 1.",
"The Vancouver Polar Bear Swim began in 1920; this year is the 107th.",
"In Scotland, the January 2 holiday moves to Monday, January 4, this year."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 14
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DID YOU KNOW?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Какое у вас обещание на этот год? Будете больше читать, больше гулять или каждый день учить английский? Напишите три предложения по-английски для VOL.11."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "А ВЫ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

dy = 1540
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "SAY IT: HAPPY NEW YEAR!", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Три фразы на эту неделю", 20, "sans", False, GREY, anchor="end")

def phrase_panel(cx, label, sub, w=280):
    p.rect(cx - w // 2, dy + 66, w, 132, fill="#f0eee5")
    p.text(cx, dy + 126, label, 20, "serif", True, INK, anchor="middle")
    p.text(cx, dy + 168, sub, 20, "sans", False, GREY, anchor="middle")

phrase_panel(299, "Happy New Year!", "скажите это 1 января")
phrase_panel(750, "See you next year!", "скажите это 31 декабря", w=380)
phrase_panel(1200, "All the best!", "на новый год")
lx = 1370
ly = dy + 66
for line in [
    ("a resolution", "= обещание себе"),
    ("a countdown", "= последние секунды"),
    ("fireworks", "= огни в небе"),
    ("a parade", "= люди идут по улице"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 190, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36

ey = dy + 265
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCISES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы — на странице 8. Ищите по номеру вопроса.", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　THE DATE", 25, gap=11)
e.bridge("Дополните предложения днём недели.", gap=7)
e.ex("A2", "Дополните предложение", "Thursday", "канун — четверг",
"New Year's Eve is on ___, December 31.", instr="Вставьте", size=20.5, gap=9)
e.ex("A2", "Дополните предложение", "Friday", "1 января — пятница",
"New Year's Day is on ___, January 1.", instr="Вставьте", size=20.5, gap=9)
e.ex("A2", "Дополните предложение", "Tuesday", "факельное шествие — во вторник",
"The Edinburgh torchlight procession is on ___, December 29.", instr="Вставьте", size=20.5, gap=9)
e.ex("A2", "Дополните предложение", "Sunday", "финал — в воскресенье",
"The darts final is on ___, January 3.", instr="Вставьте", size=20.5, gap=9)
e.ex("A2", "Дополните предложение", "Monday", "перенесённый выходной в Шотландии — понедельник",
"Scotland's moved holiday is on ___, January 4.", instr="Вставьте", size=20.5, gap=9)
e.head("B　WILL", 25, gap=11)
e.bridge("Перепишите с will + глагол (обещания и то, что случится).", gap=7)
e.ex("A2", "Перепишите", "I will read English every day.", "read → will read",
"I (read) English every day. → ___", instr="Перепишите", size=21.5, gap=9)
e.ex("A2", "Перепишите", "The parade will start at 1 p.m.", "start → will start",
"The parade (start) at 1 p.m. → ___", instr="Перепишите", size=21.5, gap=9)
e.ex("A2", "Перепишите", "We will swim in the cold sea.", "swim → will swim",
"We (swim) in the cold sea. → ___", instr="Перепишите", size=21.5, gap=9)
e.ex("B1", "Перепишите", "Will you keep your resolution?", "вопрос: will — первым",
"You (keep) your resolution? → ___", instr="Перепишите", size=21.5, gap=9)
e.head("C　COMPREHENSION", 25, gap=11)
e.bridge("Прочитайте статью на странице 2 и выберите верный ответ.", gap=7)
e.ex("A2", "Выбор ответа", "B", "оба челленджа длятся 31 день",
"Dry January and Veganuary run for... A. 7 days　B. 31 days　C. 12 days", size=20.5, gap=9)
e.ex("A2", "Выбор ответа", "A", "парад в Лондоне начинается в 13:00",
"The London parade starts at... A. 1 p.m.　B. 8 p.m.　C. midnight", size=20.5, gap=9)
e.ex("A2", "Выбор ответа", "C", "заплыв — в Ванкувере",
"The Polar Bear Swim is in... A. London　B. Toronto　C. Vancouver", size=20.5, gap=9)
e.ex("A2", "Выбор ответа", "B", "выходной в Шотландии переносится на 4 января",
"Scotland's January 2 holiday moves to... A. Jan 1　B. Mon, Jan 4　C. Dec 31", size=20.5, gap=9)
e.head("D　THE WORDS", 25, gap=11)
e.match_set("A2", "Сопоставьте слова",
["a resolution", "a countdown", "fireworks", "a parade"],
["lights in the sky",
"people walking in the street",
"a promise to yourself",
"the last seconds before midnight"],
["c", "d", "a", "b"],
["resolution c", "countdown d", "fireworks a", "parade b"],
instr="Сопоставьте слова", gap=10)
e.box("YOUR TURN", [
("Напишите своё обещание одним английским предложением: “This year, I will ___ every day.” Произнесите его вслух. Затем напишите три предложения для VOL.11 (страница 2, «А вы?»).", "serif", False, INK, 20.5, 1.4),
], tsize=20.5)
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
