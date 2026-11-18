# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND　Язык под рукой", "The Lucerna", "A2 → B2　Phrases of the week　Фразы недели")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　bargain", 28)
f.gloss("bargain означает «выгодная покупка»: хорошая цена, а не обязательно плохой товар.")
f.para("bargain = a thing bought for less than its usual price. “A real bargain!” = a very good price.", 23.5)
f.para("A2: “I bought a book for £5 — a real bargain!” The price is low, and the book is good. A bargain is a good price, not a cheap thing.", 23.5)
f.para("Try it: sale / bargain — the sale is the event, the bargain is the thing you buy. “The sale is on. I found a bargain.”", 23.5)

f.head("WORDS　B1　more / less", 28)
f.gloss("comparative = сравнительная степень: с more than / less than мы говорим о количестве и размере.")
f.para("more than = a bigger number than. less than = a smaller number than. £100 is more than £5. £5 is less than £100.", 23.5)
f.para("B1: “£100 is more than the £5 I spent.” With numbers, use more than and less than: more people, less money, more seats, less time.", 23.5)
f.para("Try it: “The film is longer than the trailer.” “The book is cheaper than the film.”", 23.5)

f.head("GRAMMAR　A2　will + verb", 28)
f.gloss("will + инфинитив: о том, что будет; в вопросах will стоит первым.")
f.para("The sales will end on November 30. Advent will begin on Sunday. Will the price fall again? Nobody knows.", 23.5)
f.para("Rule: will + verb, no -s, no -ed. “She will buy.” “They will watch.” Question: “Will they shop on Friday?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("present perfect = Present Perfect: have/has + причастие прошедшего времени — о том, что началось и длится до сих пор.")
f.para("The sales have started already. The shops have opened early. “Have started” = they started, and they are still on.", 23.5)
f.para("Rule: have/has + past participle. “I have bought a book.” “She has lit the candle.” Question: “Have you bought a bargain?”", 23.5)

f.head("GRAMMAR　B2　headlines", 28)
f.gloss("headline present = настоящее время заголовков: газеты пишут в настоящем времени о том, что уже случилось.")
f.para("Newspapers often use the present in headlines for what already happened: “Shops Open Early for Black Friday” — the shops opened, but the headline says Open. The present makes the news feel fresh. This issue's headline does the opposite on purpose: “Black Friday Week: The Sales Started Early” uses Started, the past — because the news is the early start, not the day itself.", 23.5)

f.head("GRAMMAR　B2　if + will", 28)
f.gloss("first conditional = первое условное предложение: if + настоящее время, will + глагол — о возможном.")
f.para("If you buy early, you will save money. If the price falls, I will buy two. If = when this happens, that happens.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Золотые фразы (настоящие фразы из этого номера): выучи их, и в следующий раз ты сможешь так писать.")
gold = [
    ("Black Friday is one day. The sales last all month.", "P1"),
    ("A bargain is not a bargain if you did not need it.", "P1"),
    ("The tree stood on a table, not on the floor.", "P2"),
    ("Two witches, one fox — and a ballroom in Blackpool.", "P3"),
    ("The first international ended 0–0 — and football has never stopped since.", "P4"),
    ("In the jungle, a star is a meal.", "P5"),
    ("A budget is a plan, not a present.", "P6"),
    ("A hundred pounds does not buy a winter — but it buys a warmer one.", "P6"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"—— From page {src.replace('P', '')} of this issue.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS　Упражнения", 28)
f.bridge("Заполни пропуски этими словами: bargain / more / less / will / started / whether / chose / opens.")
f.ex("A2", "Золотые фразы", "bargain", "bargain = выгодная покупка",
     "“A ___ is a thing bought for less than usual.”", instr="Заполни")
f.ex("B1", "Сравнения", "more", "more than = больше, чем",
     "£100 is ___ than £5.", instr="Заполни")
f.ex("B1", "Сравнения", "less", "less than = меньше, чем",
     "£5 is ___ than £100.", instr="Заполни")
f.ex("A2", "Будущее время", "will", "will + инфинитив",
     "The sales ___ end on November 30.", instr="Заполни")
f.ex("B1", "Present Perfect", "started", "have started = уже начались",
     "The sales have ___ already.", instr="Заполни")
f.ex("B2", "Придаточные", "whether", "whether = ли (о том, чего не знаешь)",
     "Nobody knows ___ the price will fall again.", instr="Заполни")
f.ex("B2", "Прошедшее время", "chose", "choose → chose",
     "ITV ___ Monday for the launch.", instr="Заполни")
f.ex("A2", "Дополнить предложения", "opens", "open, 3-е лицо: opens",
     "“Zootropolis 2” ___ on November 26.", instr="Заполни")
f.head("ERROR CLINIC　Ошибки", 28)
f.ex("A2", "Исправление ошибок", "Correct: The sales are starting early.", "sales, множественное число: are",
     "“The sales is starting early.” (wrong verb)", instr="Исправь")
f.ex("A2", "Исправление ошибок", "Correct: A bargain is a good price.", "единственное число: is",
     "“A bargain are a good price.” (wrong verb)", instr="Исправь")
f.ex("B1", "Исправление ошибок", "Correct: £100 is more than £5.", "more than, конструкция",
     "“£100 is less then £5.” (wrong word)", instr="Исправь")
f.ex("B2", "Исправление ошибок", "Correct: Nobody knows whether the sales will end.", "whether вводит придаточное предложение",
     "“Nobody knows if the sales will end or not whether.” (wrong structure)", instr="Исправь")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX　Инструменты", [
    ("A2 — “A bargain is a good price.” Выгодная покупка — хорошая цена.", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£100 is more than £5.” 100 фунтов — это больше, чем 5 фунтов.", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If you buy early, you will save money.” Купишь раньше — сэкономишь.", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER　Письма", 25)
v7.para("VOL.4 promised real letters from VOL.5. No letters arrived by press time. This page keeps the promise open: send your letter, your three sentences, or your five-sentence film review to the newsroom. Real letters, with your name and city only if you give them, will appear here from VOL.6.", 22)
v7.para("VOL.4 обещал: с VOL.5 мы публикуем настоящие письма читателей. К моменту сдачи номера писем не пришло — обещание остаётся в силе: присылайте своё письмо, три предложения или рецензию на фильм из пяти предложений в редакцию. Настоящие письма появятся с VOL.6, с вашим именем и городом — только если вы разрешите.", 20, "sans", False, GREY, 1.4, 2)
v7.head("AN EXAMPLE LETTER　Пример", 23)
v7.para("This letter is written by the editor, only to show the shape. It is not a reader's letter. No name and no city are given, because no real letter has arrived yet.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Black Friday story with my class. We checked the prices together — £100, 5p, 88%. My question: is a bargain still a bargain if I buy two? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.para("Это письмо написала редакция — только как пример формы. Это не письмо читателя. Имени и города нет, потому что настоящее письмо ещё не пришло.", 20, "sans", False, GREY, 1.4, 2)
v7.head("NEXT WEEK　Анонс VOL.6", 25)
v7.para("Cyber Monday and the first week of December: the jungle final, the Strictly semi-final, the first Nations Championship final — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
