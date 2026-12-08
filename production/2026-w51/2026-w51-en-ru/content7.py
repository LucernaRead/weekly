# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND", "The Lucerna", "A2 → B2　Words of the week")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　verdict", 28)
f.gloss("verdict = решение суда; guilty = суд говорит, что ты виновен.")
f.para("verdict = the decision of a court or a commission. “The commission found City guilty.” = the commission decided City did it.", 23.5)
f.para("A2: “The verdict is 958 pages long.” A verdict ends the argument — or starts the appeal.", 23.5)
f.para("Try it: verdict / guilty / appeal — “City say the verdict is unsafe. They will appeal.”", 23.5)

f.head("WORDS　B1　breach", 28)
f.gloss("breach = взлом компьютерной системы; to breach = взломать.")
f.para("breach = a break-in to a computer system. “Hackers breached the database.” = hackers broke into the database.", 23.5)
f.para("B1: “About 14 million records were in the database.” With computers, use breach: a data breach, to breach a system.", 23.5)
f.para("Try it: “Change your password after a breach.”", 23.5)

f.head("GRAMMAR　A2　have done", 28)
f.gloss("present perfect = has/have + причастие прошедшего времени. Для новостей, важных сейчас.")
f.para("Meta has removed 1,536,000 accounts. Littler has won two titles. The shortlist has come out. (Present perfect — it happened, and it matters now.)", 23.5)
f.para("Rule: has/have + past participle. “Meta has removed the accounts.” “The shortlist has come out.” Question: “Has the winner been announced?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = когда это случилось; present perfect = это случилось, и это важно сейчас.")
f.para("Buffett died on December 1. (Past simple — finished, with a date.) Buffett has died. (Present perfect — the news, no date.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “Woolworths disclosed the breach on December 4.” “Woolworths has disclosed a breach.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + причастие прошедшего времени. Когда неважно, кто сделал.")
f.para("City were found guilty of 114 charges. The winner will be announced on Sunday. The accounts were removed by Meta. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “The commission found City guilty.” → “City were found guilty.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + past simple, would + глагол. Для воображаемых вещей.")
f.para("If England won in Adelaide, the series would stay alive. If the Bank raised rates, mortgages would cost more. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Золотые предложения (слова самой газеты) — выучи их, и ты сможешь писать так же.")
gold = [
    ("Guilty on 114 charges — and the verdict is 958 pages long.", "P1"),
    ("Schools break up on Friday — and Christmas begins.", "P2"),
    ("Two films, two days — and one very busy cinema.", "P3"),
    ("England must win in Adelaide — or the Ashes stay in Australia.", "P4"),
    ("A ban can close an account. It cannot close a phone.", "P5"),
    ("Fourteen million names. One database. No passwords.", "P6"),
    ("A rate rise is not only a number. It is a mortgage.", "P6"),
    ("The race is open — and the songs are already playing.", "P3"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.32, 2)
    f.para(f"—— From page {src.replace('P', '')} of this issue.", 19, "sans", False, GREY, 1.30, 2)
f.head("THE DRILLS", 28)
f.bridge("Вставь: verdict / Christmas / films / Adelaide / phone / mortgage / would / were.")
f.ex("A2", "Вставьте золотую фразу", "verdict", "verdict = решение суда",
     "“The ___ is 958 pages long.”", instr="Заполните")
f.ex("B1", "Вставьте золотую фразу", "Christmas", "Christmas = 25 декабря",
     "“Schools break up on Friday — and ___ begins.”", instr="Заполните")
f.ex("A2", "Вставьте золотую фразу", "films", "films = в кино",
     "“Two ___, two days — and one very busy cinema.”", instr="Заполните")
f.ex("B1", "Вставьте золотую фразу", "Adelaide", "Adelaide = третий тест",
     "“England must win in ___ — or the Ashes stay in Australia.”", instr="Заполните")
f.ex("B1", "Вставьте золотую фразу", "phone", "phone = вещь в кармане",
     "“A ban can close an account. It cannot close a ___.”", instr="Заполните")
f.ex("B2", "Вставьте золотую фразу", "mortgage", "mortgage = кредит на дом",
     "“A rate rise is not only a number. It is a ___.”", instr="Заполните")
f.ex("B2", "Условное наклонение", "would", "would + verb",
     "If England won in Adelaide, the series ___ stay alive.", instr="Заполните")
f.ex("B2", "Пассивный залог", "were", "were found = пассивный залог",
     "City ___ found guilty of 114 charges.", instr="Заполните")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Исправьте ошибку", "Correct: The verdict is 958 pages long.", "verdict — с is",
     "“The verdict are 958 pages.” (wrong verb)", instr="Исправьте")
f.ex("A2", "Исправьте ошибку", "Correct: City were found guilty.", "City — с were (брит. мн. ч.)",
     "“City was found guilty.” (wrong verb)", instr="Исправьте")
f.ex("B1", "Исправьте ошибку", "Correct: 14 million records were taken.", "records — с were",
     "“14 million records was taken.” (wrong verb)", instr="Исправьте")
f.ex("B2", "Исправьте ошибку", "Correct: If England won in Adelaide, the series would stay alive.", "воображаемое: past simple",
     "“If England win in Adelaide, the series would stay alive.” (wrong tense)", instr="Исправьте")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Сэмюэл Джонсон, портрет кисти сэра Джошуа Рейнольдса, 1772 год. Джонсон написал первый большой словарь английского языка — а эта страница разбирается с твоими глаголами.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “The verdict is 958 pages long.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “14 million records were taken.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If England won in Adelaide, the series would stay alive.”", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.7 обещал настоящие письма с VOL.8. К печати писем не пришло. Эта страница держит обещание открытым: пришли своё письмо, три предложения или рецензию на фильм в пяти предложениях в редакцию. Настоящие письма — только с твоим именем и городом, если ты их укажешь, — появятся здесь с VOL.9.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Это письмо написал редактор — только чтобы показать форму. Это не письмо читателя. Имени и города нет, потому что настоящего письма пока не пришло.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Woolworths story with my class. We talked about the numbers together — 14 million records, 4%, £2,166. My question: if a password is not in the database, is my account safe? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.9", 25)
v7.para("The winter solstice on Monday, Christmas Day on Friday, the Harry Potter series on Christmas Day too — and the darts final on Sunday, January 3. See you in VOL.9.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
