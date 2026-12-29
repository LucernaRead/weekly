# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7　LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND", "The Lucerna", "A2 → B2　Words of the week")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　term", 28)
f.gloss("term = учебный период между каникулами; the spring term = с января до Пасхи.")
f.para("term = the school season between holidays. “The spring term begins on Monday.”", 23.5)
f.para("A2: “Back to school!” A term begins, and so do we — the sentence is the plan.", 23.5)
f.para("Try it: term / school / Monday — “The term begins on Monday.”", 23.5)

f.head("WORDS　B1　tie", 28)
f.gloss("tie = один кубковый матч в футболе; командный матч в теннисе.")
f.para("tie = one match that decides who goes on. “Bradford play Arsenal in a cup tie.”", 23.5)
f.para("B1: “Win two matches, win the tie.” In tennis, a tie is three matches together.", 23.5)
f.para("Try it: “Thirty-two ties, one cup.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + глагол = будущее: обещания, планы и то, что случится.")
f.para("The tree will come down on Tuesday. The crowd will wear pink on Wednesday. I will read English every day. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “On Sunday, January 10, the final will begin at 5:30.” Question: “Will you keep your resolution?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = когда это случилось; present perfect = случилось, и сейчас это важно.")
f.para("On 26 December, Canada beat Switzerland 7-3. (Past simple — finished, with a date.) Wham! has won three times. (Present perfect — it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The song won in 2026.” “The song has won three times.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + причастие прошедшего времени. Используйте его, когда исполнитель не важен.")
f.para("Thirty-two ties are played this weekend. The list is published in The Gazette. Gold is won on Tuesday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play thirty-two ties.” → “Thirty-two ties are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + past simple, would + глагол. Для воображаемых вещей.")
f.para("If January were summer everywhere, the schoolchildren would be warm. If every cup tie were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.para("Try it: “If the festival were in winter, the dancers would be cold.” “If I were in Sydney, I would wear pink.” Imagined things, real English.")
f.head("WORDS　B2　service", 28)
f.gloss("service = работа для других людей долгое время.")
f.para("service = work for other people. “Twenty years of service” is the honours list in four words, and a cancer nurse's work is service too. The word also means help in a shop — but this week, it means care, thanked in public.", 23.5)
f.para("Try it: “Her service to the town lasted thirty years.” Duration is the point: service is measured in years, not moments.", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("Золотые предложения (собственные слова газеты) — выучите их, и вы тоже сможете так писать.")
gold = [
    ("The first Monday tells the truth.", "P1"),
    ("A term begins, and so do we.", "P2"),
    ("Summer is a stage in Sydney.", "P3"),
    ("League nights first, then the cup.", "P4"),
    ("Gold is won on Tuesday.", "P5"),
    ("Pink is a colour that works.", "P6"),
    ("Back to school, back to work.", "P1"),
    ("The tree comes down, the year goes on.", "P2"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"—— Со страницы {src.replace('P', '')} этого выпуска.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("Вставьте слова: Monday / term / stage / cup / Tuesday / colour / school / tree.")
f.ex("A2", "Дополните золотое предложение", "Monday", "Monday = первый учебный день",
     "“The first ___ tells the truth.”", instr="Вставьте")
f.ex("B1", "Дополните золотое предложение", "term", "term = учебный период",
     "“A ___ begins, and so do we.”", instr="Вставьте")
f.ex("A2", "Дополните золотое предложение", "stage", "stage = где играют актёры",
     "“Summer is a ___ in Sydney.”", instr="Вставьте")
f.ex("B1", "Дополните золотое предложение", "cup", "cup = FA Cup",
     "“League nights first, then the ___.”", instr="Вставьте")
f.ex("B1", "Дополните золотое предложение", "Tuesday", "Tuesday = день золота",
     "“Gold is won on ___.”", instr="Вставьте")
f.ex("B2", "Дополните золотое предложение", "colour", "colour = розовый",
     "“Pink is a ___ that works.”", instr="Вставьте")
f.ex("A2", "Дополните золотое предложение", "school", "school = где учатся дети",
     "“Back to ___, back to work.”", instr="Вставьте")
f.ex("A2", "Дополните золотое предложение", "tree", "tree = рождественская ёлка",
     "“The ___ comes down, the year goes on.”", instr="Вставьте")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Исправьте ошибку", "Correct: Thirty-two ties are played this weekend.", "ties сочетается с are",
     "“Thirty-two ties is played this weekend.” (wrong verb)", instr="Исправьте")
f.ex("A2", "Исправьте ошибку", "Correct: Twelfth Night is on Tuesday.", "Twelfth Night сочетается с is",
     "“Twelfth Night are on Tuesday.” (wrong verb)", instr="Исправьте")
f.ex("B1", "Исправьте ошибку", "Correct: The crowd wears pink on Wednesday.", "crowd сочетается с wears",
     "“The crowd wear pink on Wednesday.” (wrong verb)", instr="Исправьте")
f.ex("B2", "Исправьте ошибку", "Correct: If January were summer, the children would be warm.", "воображаемое — past simple",
     "“If January is summer, the children would be warm.” (wrong tense)", instr="Исправьте")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Сэмюэл Джонсон на портрете Джошуа Рейнольдса, около 1772 года. Джонсон написал первый великий английский словарь — а эта страница наведёт порядок в ваших глаголах.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “The spring term begins on Monday.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “Win two matches, win the tie.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If January were summer, the children would be warm.”", "serif", False, INK, 21.5, 1.42),
])
v7.box("SAY IT THIS WEEK", [
("“Back to school!” “Is it free?” “My resolution is small.” Three sentences, and the week is yours.", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.10 обещал настоящие письма с VOL.11. К сроку сдачи ни одного письма не пришло. Эта страница сохраняет обещание открытым: пришлите своё письмо, три предложения или рецензию в пять предложений в редакцию. Настоящие письма, с именем и городом только если вы их укажете, появятся здесь с VOL.12.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Это письмо написала редакция, только чтобы показать форму. Это не письмо читателя. Имени и города нет, потому что настоящее письмо ещё не пришло.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the first Monday story with my class. We talked about the numbers together — 32 ties, 18 countries, 118 runs. My question: why is the Sydney crowd pink? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.12", 25)
v7.para("The Australian Open from Sunday, January 17, the Masters snooker final the same day, the honours names in full — and your letters. See you in VOL.12.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
