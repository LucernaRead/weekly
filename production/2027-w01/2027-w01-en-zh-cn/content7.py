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
f.gloss("term＝假期之间的学期；the spring term＝1月到复活节的春季学期。")
f.para("term = the school season between holidays. “The spring term begins on Monday.”", 23.5)
f.para("A2: “Back to school!” A term begins, and so do we — the sentence is the plan.", 23.5)
f.para("Try it: term / school / Monday — “The term begins on Monday.”", 23.5)

f.head("WORDS　B1　tie", 28)
f.gloss("tie＝足球里指杯赛的一场比赛；网球里指团体赛的一场对决。")
f.para("tie = one match that decides who goes on. “Bradford play Arsenal in a cup tie.”", 23.5)
f.para("B1: “Win two matches, win the tie.” In tennis, a tie is three matches together.", 23.5)
f.para("Try it: “Thirty-two ties, one cup.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will＋动词原形＝将来：承诺、计划和将要发生的事。")
f.para("The tree will come down on Tuesday. The crowd will wear pink on Wednesday. I will read English every day. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “On Sunday, January 10, the final will begin at 5:30.” Question: “Will you keep your resolution?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple（一般过去时）＝事情在何时发生；present perfect（现在完成时）＝事情已发生，而且现在仍有影响。")
f.para("On 26 December, Canada beat Switzerland 7-3. (Past simple — finished, with a date.) Wham! has won three times. (Present perfect — it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The song won in 2026.” “The song has won three times.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive（被动语态）＝be＋过去分词。做事的人不重要时用它。")
f.para("Thirty-two ties are played this weekend. The list is published in The Gazette. Gold is won on Tuesday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play thirty-two ties.” → “Thirty-two ties are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional（第二条件句）＝if＋一般过去时，would＋动词原形。用来谈想象中的事。")
f.para("If January were summer everywhere, the schoolchildren would be warm. If every cup tie were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.para("Try it: “If the festival were in winter, the dancers would be cold.” “If I were in Sydney, I would wear pink.” Imagined things, real English.")
f.head("WORDS　B2　service", 28)
f.gloss("service＝长期为他人做事，服务。")
f.para("service = work for other people. “Twenty years of service” is the honours list in four words, and a cancer nurse's work is service too. The word also means help in a shop — but this week, it means care, thanked in public.", 23.5)
f.para("Try it: “Her service to the town lasted thirty years.” Duration is the point: service is measured in years, not moments.", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("金句（本报自己的句子）——学会它们，你也能这样写。")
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
    f.para(f"——出自本期第{src.replace('P', '')}版。", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("用这些词填空：Monday / term / stage / cup / Tuesday / colour / school / tree。")
f.ex("A2", "补全金句", "Monday", "Monday＝第一个上学日，星期一",
     "“The first ___ tells the truth.”", instr="填空")
f.ex("B1", "补全金句", "term", "term＝学期",
     "“A ___ begins, and so do we.”", instr="填空")
f.ex("A2", "补全金句", "stage", "stage＝演员表演的地方，舞台",
     "“Summer is a ___ in Sydney.”", instr="填空")
f.ex("B1", "补全金句", "cup", "cup＝足总杯",
     "“League nights first, then the ___.”", instr="填空")
f.ex("B1", "补全金句", "Tuesday", "Tuesday＝金牌日，星期二",
     "“Gold is won on ___.”", instr="填空")
f.ex("B2", "补全金句", "colour", "colour＝粉红色",
     "“Pink is a ___ that works.”", instr="填空")
f.ex("A2", "补全金句", "school", "school＝孩子学习的地方，学校",
     "“Back to ___, back to work.”", instr="填空")
f.ex("A2", "补全金句", "tree", "tree＝圣诞树",
     "“The ___ comes down, the year goes on.”", instr="填空")
f.head("ERROR CLINIC", 28)
f.ex("A2", "改正错误", "Correct: Thirty-two ties are played this weekend.", "ties是复数，用are",
     "“Thirty-two ties is played this weekend.” (wrong verb)", instr="改错")
f.ex("A2", "改正错误", "Correct: Twelfth Night is on Tuesday.", "Twelfth Night是单数，用is",
     "“Twelfth Night are on Tuesday.” (wrong verb)", instr="改错")
f.ex("B1", "改正错误", "Correct: The crowd wears pink on Wednesday.", "crowd在这里用wears",
     "“The crowd wear pink on Wednesday.” (wrong verb)", instr="改错")
f.ex("B2", "改正错误", "Correct: If January were summer, the children would be warm.", "想象的事用一般过去时",
     "“If January is summer, the children would be warm.” (wrong tense)", instr="改错")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "塞缪尔·约翰逊，约书亚·雷诺兹爵士作，约1772年。约翰逊编了第一部伟大的英语词典——这一版来帮你理清动词。",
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
v7.para("VOL.10承诺从VOL.11起刊登真实来信。截稿时没有来信。这一版把承诺留着：把你的来信、你的三句话，或你的五句短评寄到编辑部。真实来信从VOL.12起刊登在这里，姓名和城市只在你愿意提供时才登。", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("这封信是编辑部写的，只为示范格式。它不是读者来信。还没有真实来信，所以没有姓名，也没有城市。", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the first Monday story with my class. We talked about the numbers together — 32 ties, 18 countries, 118 runs. My question: why is the Sydney crowd pink? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.12", 25)
v7.para("The Australian Open from Sunday, January 17, the Masters snooker final the same day, the honours names in full — and your letters. See you in VOL.12.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
