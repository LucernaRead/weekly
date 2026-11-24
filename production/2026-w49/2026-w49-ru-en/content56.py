# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · МОЛОДЁЖЬ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("МОЛОДЁЖЬ　YOUNG PEOPLE", "Lucerna", "УРОВЕНЬ B1　GTA VI и «Алиса»　GTA VI and Alisa")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P5-feature")
f.title("GTA VI: первая неделя после релиза", 32)
f.byline("От редакции Lucerna　Уровень чтения: B1")
f.para("GTA VI вышла 19 ноября — и первую неделю о ней говорят все: мемы о переносах, поиски PS5, стримы из Вайс-Сити. Игра стала главным событием месяца для молодёжи.")
f.para("Играть можно только на PS5 и Xbox Series X|S: версии для компьютера нет. В России игра официально не продаётся, а российской картой её не оплатить — поэтому многие смотрят стримы и ждут.")
f.para("Нейросети вторую неделю подряд в топе запросов. «Яндекс» запустил персональные ИИ-подсказки для «Алисы AI»: к ней идут и школьники с домашкой, и бабушки с вопросом, как солить капусту.")
f.para("А ещё на прошлой неделе были День студента (17 ноября) и день рождения Деда Мороза (18 ноября, Великий Устюг). Впереди — Новый год: ёлки, подарки и «Ёлки 13» в кино 10 декабря.")
f.gloss("мем meme · стрим stream · школьник schoolchild.")
f.head("А ВЫ ИГРАЕТЕ?", 25)
f.para("А вы играете в GTA VI — или только смотрите стримы? А «Алисой» пользуетесь: что вы любите спрашивать у «Алисы» — домашку или рецепты?")
f.para("Напишите нам два предложения: во что вы играете и что спрашиваете у «Алисы»? Лучшие письма — в VOL.7!")
f.gloss("рецепт recipe · спросить to ask.")
f.end_report()

ix = COLX[3]
facts = ["GTA VI вышла 19 ноября.",
         "Только PS5 и Xbox, ПК нет.",
         "За сутки — больше $2,3 млрд.",
         "13 лет ожидания, два переноса.",
         "Мемы, стримы, поиски PS5.",
         "«Алиса» — в топе вторую неделю."]
sy5 = 200
sh5 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy5, CW, sh5, fill=BOX)
yy5 = sy5 + 16
p.text(ix + 22, yy5 + 26, "GTA VI: КОРОТКО", 24, "sans", True, OLIVE)
yy5 += 52
for t in facts:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
queries = ["«Вышла ли гта 6».",
           "PS5 — где купить.",
           "Стриптиз-клуб в игре.",
           "«Алиса» и нейросети.",
           "День студента — 17 ноября.",
           "День рождения Деда Мороза."]
sy5b = sy5 + sh5 + 24
sh5b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in queries) + 32
p.rect(ix, sy5b, CW, sh5b, fill="#f0eee5")
yy5 = sy5b + 16
p.text(ix + 22, yy5 + 26, "ЧТО ИЩУТ В «ЯНДЕКСЕ»", 24, "sans", True, OLIVE)
yy5 += 52
for t in queries:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
alice = ["«Алиса» отвечает на вопросы.",
         "Школьники — про домашку.",
         "Бабушки — как солить капусту."]
sy5c = sy5b + sh5b + 24
sh5c = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in alice) + 32
p.rect(ix, sy5c, CW, sh5c, fill=BOX)
yy5 = sy5c + 16
p.text(ix + 22, yy5 + 26, "АЛИСА AI", 24, "sans", True, OLIVE)
yy5 += 52
for t in alice:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 ends", sy5c + sh5c)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　PAGE 5 EXERCISES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels may be mixed; find answers by exercise number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Read page 5 and choose the correct answer.")
e.ex("A2", "multiple choice", "A", "GTA VI came out on 19 November",
     "Когда вышла GTA VI? A. 19 ноября · B. 10 декабря · C. 1 декабря", size=20, gap=8)
e.ex("A2", "multiple choice", "A", "Everyone is hunting for a PS5",
     "Что ищут россияне после релиза? A. PS5 · B. Каток · C. Ярмарку", size=20, gap=8)
e.ex("B1", "multiple choice", "B", "Alisa AI’s personal tips",
     "Что запустил «Яндекс» для «Алисы»? A. Новый каток · B. Персональные ИИ-подсказки · C. Новый сериал", size=20, gap=8)
e.ex("B1", "multiple choice", "B", "Ded Moroz’s birthday on 18 November",
     "Когда день рождения Деда Мороза? A. 17 ноября · B. 18 ноября · C. 5 декабря", size=20, gap=8)
e.ex("A2", "multiple choice", "A", "International Students’ Day on 17 November",
     "Когда Международный день студента? A. 17 ноября · B. 18 ноября · C. 1 декабря", size=20, gap=8)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Fill in the gaps with words from page 5.")
e.ex("A2", "fill-in", "мем", "мем = meme",
     "___ о переносах: шутка в интернете.", instr="Fill in the gap", size=20, gap=8)
e.ex("B1", "fill-in", "стрим", "стрим = stream",
     "___ из Вайс-Сити: видео из игры.", instr="Fill in the gap", size=20, gap=8)
e.ex("A2", "fill-in", "школьник", "школьник = schoolchild",
     "___ спрашивает у «Алисы» домашку.", instr="Fill in the gap", size=20, gap=8)
e.ex("B1", "fill-in", "бабушка", "бабушка = granny",
     "___ спрашивает, как солить капусту.", instr="Fill in the gap", size=20, gap=8)
e.ex("B1", "fill-in", "рецепт", "рецепт = recipe",
     "«Алиса» знает каждый ___.", instr="Fill in the gap", size=20, gap=8)
e.head("C　ИНТЕРНЕТ", 25)
e.match_set("B1", "matching",
            ["мем", "стрим", "подсказка", "сериал"],
            ["видео из игры в интернете",
             "шутка в интернете",
             "фильм из нескольких серий",
             "совет от «Алисы»"],
            ["b", "a", "d", "c"],
            ["meme b", "stream a", "tip d", "TV series c"],
            instr="Match words and meanings")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Put the words in the right order.")
e.ex("B1", "sentence building", "Россияне ищут PS5.", "Subject + verb + object",
     "россияне / ищут / PS5 → ___", instr="Build the sentence", size=20, gap=8)
e.ex("A2", "sentence building", "Школьники спрашивают у «Алисы» домашку.", "Subject + verb + object",
     "школьники / спрашивают у «Алисы» / домашку → ___", instr="Build the sentence", size=20, gap=8)
e.ex("B1", "sentence building", "Бабушки спрашивают, как солить капусту.", "Subject + verb + clause",
     "бабушки / спрашивают, / как солить капусту → ___", instr="Build the sentence", size=20, gap=8)
e.ex("B1", "sentence building", "Не ждите версию для компьютера.", "Negative imperative: не ждите",
     "не ждите / версию для компьютера → ___", instr="Build the sentence", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-molodezh.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · БОЛЬШОЙ РАЗБОР (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("БОЛЬШОЙ РАЗБОР　IN DEPTH", "Lucerna", "УРОВЕНЬ B2　Хоккей и Новый год　Ice hockey and the New Year")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-main")
f.title("Зима, хоккей и Новый год", 32)
f.byline("От редакции Lucerna　Уровень чтения: B2")
f.para("1 декабря — Всероссийский день хоккея: этот день отмечают с 2007 года, по инициативе Владислава Третьяка. А в 2026 году появился и официальный День хоккея — 22 декабря, день первых матчей первого чемпионата СССР, 1946 года. В ночь с 1 на 2 декабря Федерация хоккея проводит акцию «Ночь хоккея».")
f.para("Хоккей — часть русской зимы: от «Красной машины» до дворовых катков. Сборная СССР выиграла семь олимпийских золотых и 22 титула чемпионов мира. Имена Третьяка, Харламова и Буре знают все — а сегодня играют в КХЛ и катаются на дворовых катках.")
f.para("А 5 декабря — День добровольца. В декабре федеральных выходных нет, но 31 декабря — выходной: выходной день — по постановлению правительства №1466. Доброволец — человек, который помогает бесплатно: пожилым людям, приютам для животных и на новогодних акциях. А в декабре в Москве проходит фестиваль «Город неравнодушных» — праздник добрых дел.")
f.para("Месяц до Нового года: ярмарки, ёлочные базары, подарки. ГУМ-ярмарка открывается 1 декабря, а 31 декабря — выходной: можно спокойно готовиться к празднику. А в субботу — выспаться и посмотреть футбол: 17-й тур!")
f.gloss("доброволец volunteer · приют shelter · базар market.")
f.end_report()

bx = COLX[3]
cal = ["30 ноября — 16-й тур: «Факел» — «Спартак»",
       "1 декабря — День хоккея, «Зима в Москве»",
       "4 декабря — каток в Парке Горького",
       "5 декабря — День добровольца",
       "6 декабря — дерби «Спартак» — «Динамо»"]
sy6 = 200
sh6 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(bx, sy6, CW, sh6, fill=BOX)
yy6 = sy6 + 16
p.text(bx + 22, yy6 + 26, "НЕДЕЛЯ 30.11–06.12", 24, "sans", True, OLIVE)
yy6 += 52
for t in cal:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
pc = ["За: зима — время катков и ярмарок.",
      "Против: мороз до −9 градусов."]
sy6b = sy6 + sh6 + 24
sh6b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in pc) + 32
p.rect(bx, sy6b, CW, sh6b, fill="#f0eee5")
yy6 = sy6b + 16
p.text(bx + 22, yy6 + 26, "ЗА И ПРОТИВ　FOR & AGAINST", 24, "sans", True, OLIVE)
yy6 += 52
for t in pc:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", sy6b + sh6b)

dy = 1300
p.text(MX, dy + 26, "НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ　THE WEEK DAY BY DAY", 26, "sans", True, OLIVE)
days = [("30", "пн"), ("1", "вт"), ("2", "ср"), ("3", "чт"), ("4", "пт"), ("5", "сб"), ("6", "вс")]
cellw = (RIGHT - MX) // 7
for i, (dn, wd) in enumerate(days):
    cx = MX + i * cellw
    if i in (5, 6):
        fillc = "#efe3bd"
    else:
        fillc = BOX
    p.rect(cx + 2, dy + 44, cellw - 4, 96, fill=fillc, stroke=LINE, sw=1.2)
    p.text(cx + cellw / 2, dy + 92, dn, 30, "serif", True, INK, anchor="middle")
    p.text(cx + cellw / 2, dy + 124, wd, 19, "sans", False, GREY, anchor="middle")
p.para(MX, dy + 168, "Светлое — будни (30 ноября — 4 декабря) · жёлтое — выходные (5–6 декабря) · 1 декабря — первый день зимы.", 20, "serif", False, GREY, RIGHT - MX, 1.35)

chy = dy + 226
p.text(MX, chy + 26, "ЧЕМ ЗАЙМУТСЯ НА ЭТОЙ НЕДЕЛЕ?　УЧЕБНЫЕ ДАННЫЕ　PRACTICE DATA", 26, "sans", True, OLIVE)
p.text(MX, chy + 56, "Это учебный опрос редакции для упражнений — не настоящая статистика. This is a practice survey made up by the editors for the exercises — not real statistics.", 19.5, "sans", False, OLIVE)
chart = [("Катки и прогулки", 32), ("Подарки и ярмарки", 28),
         ("Кино и сериалы", 22), ("Спорт по ТВ", 18)]
yy = chy + 84
for lab, val in chart:
    w_px = round(val * 600 / 38)
    p.text(MX, yy + 24, lab, 21.5, "serif", False, INK)
    p.rect(MX + 620, yy + 2, w_px, 30, fill=OLIVE)
    p.text(MX + 620 + w_px + 14, yy + 24, f"{val}%", 21.5, "sans", True, OLIVE)
    yy += 46
print("P6 chart ends", yy)

ey = yy + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　PAGE 6 EXERCISES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels may be mixed; find answers by exercise number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　КАЛЕНДАРЬ И ДИАГРАММА", 25)
e.bridge("Answer using the calendar strip and the practice chart.")
e.ex("B2", "multiple choice", "B", "2 days off in the week (Saturday and Sunday)",
     "Сколько выходных дней в неделе 30 ноября — 6 декабря? A. 0 · B. 2 · C. 5", size=20, gap=8)
e.ex("B2", "fill-in", "5", "5 working days in the week",
     "На этой неделе ___ рабочих дней.", instr="Fill in the gap", size=20, gap=8)
e.ex("B2", "multiple choice", "B", "Practice data: rinks and walks most popular",
     "По учебным данным, больше всего людей... A. пойдут в кино · B. пойдут на катки и прогулки · C. займутся спортом по ТВ", size=20, gap=8)
e.ex("B2", "fill-in", "28", "Practice data: 28%",
     "По учебным данным, подарками и ярмарками займутся ___ % людей.", instr="Fill in the gap", size=20, gap=8)
e.ex("B2", "fill-in", "22", "Practice data: 22%",
     "По учебным данным, кино и сериалами займутся ___ % людей.", instr="Fill in the gap", size=20, gap=8)
e.ex("B2", "multiple choice", "B", "Volunteers’ Day on 5 December",
     "Когда День добровольца? A. 1 декабря · B. 5 декабря · C. 6 декабря", size=20, gap=8)
e.head("B　ПО ТЕКСТУ", 25)
e.bridge("Fill in the gaps with words from page 6.")
e.ex("B2", "fill-in", "хоккей", "хоккей = ice hockey",
     "1 декабря — Всероссийский день ___.", instr="Fill in the gap", size=20, gap=8)
e.ex("B2", "fill-in", "доброволец", "доброволец = volunteer",
     "___ помогает бесплатно.", instr="Fill in the gap", size=20, gap=8)
e.ex("B2", "fill-in", "приютам", "приют → приютам",
     "Волонтёры помогают пожилым людям и ___ для животных. (приют)", instr="Fill in the gap", size=20, gap=8)
e.ex("B2", "fill-in", "семь", "Seven Olympic golds",
     "Сборная СССР выиграла ___ олимпийских золотых.", instr="Fill in the gap", size=20, gap=8)
e.ex("B2", "fill-in", "22", "22 world championship titles",
     "Сборная СССР выиграла ___ титула чемпионов мира.", instr="Fill in the gap", size=20, gap=8)
e.ex("B2", "fill-in", "Третьяка", "Третьяк → genitive Третьяка",
     "День хоккея отмечают по инициативе Владислава ___.", instr="Fill in the gap", size=20, gap=8)
e.ex("B1", "fill-in", "выходной", "выходной = day off",
     "31 декабря — ___ день.", instr="Fill in the gap", size=20, gap=8)
e.ex("B2", "fill-in", "мороз", "мороз = severe frost",
     "В декабре ночью ___ до −9 градусов.", instr="Fill in the gap", size=20, gap=8)
e.head("C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Join the two sentences into one.")
e.ex("B2", "rewrite", "1 декабря — День хоккея, поэтому зима — время хоккея.", "поэтому = therefore",
     "1 декабря — День хоккея. Зима — время хоккея. → ___ (поэтому)", instr="Rewrite", size=20, gap=8)
e.ex("B2", "rewrite", "5 декабря — День добровольца, а 6 декабря — дерби «Спартак» — «Динамо».", "а marks a contrast",
     "5 декабря — День добровольца. 6 декабря — дерби «Спартак» — «Динамо». → ___ (а)", instr="Rewrite", size=20, gap=8)
e.ex("B1", "rewrite", "Одни идут на каток, а другие остаются дома.", "а marks a contrast",
     "Одни идут на каток. Другие остаются дома. → ___ (а)", instr="Rewrite", size=20, gap=8)
e.ex("B1", "rewrite", "Люди смотрят хоккей или идут на каток.", "или = or",
     "Люди смотрят хоккей. Люди идут на каток. → ___ (или)", instr="Rewrite", size=20, gap=8)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-razbor.svg")
print("P6 saved, exercises so far:", len(REG))
