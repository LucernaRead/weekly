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

f.head("WORDS　A2　countdown", 28)
f.gloss("countdown是午夜前的最后几秒；New Year's Eve是12月31日。")
f.para("countdown = the last seconds before midnight. “Ten, nine, eight... the countdown begins.”", 23.5)
f.para("A2: “Four cities count down to midnight.” A countdown ends at zero — and the year turns.", 23.5)
f.para("Try it: countdown / midnight / fireworks — “The countdown ends with fireworks.”", 23.5)

f.head("WORDS　B1　resolution", 28)
f.gloss("resolution是你为新年对自己许下的承诺。")
f.para("resolution = a promise to yourself. “My resolution is to read English every day.”", 23.5)
f.para("B1: “Will you keep your resolution?” Keep a resolution = do what you promised. Break it = stop.", 23.5)
f.para("Try it: “A small resolution is a good resolution.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will加动词表示将来：承诺、计划和将要发生的事。")
f.para("The fireworks will light the castle. The parade will start at 1 p.m. I will read English every day. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “In Gisborne on January 1, the sun will rise at 5:46.” Question: “Will you keep your resolution?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("一般过去时说明事情何时发生；现在完成时说明事情已发生、且与现在有关。")
f.para("On 29 December, the procession walked through the Old Town. (Past simple — finished, with a date.) English has changed. (Present perfect — it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The swim began in 1920.” “The swim has run since 1920.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("被动语态=be加过去分词。做事的人不重要时用它。")
f.para("Three matches are played on Tuesday. The list is published in The Gazette. The holiday is moved to Monday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play three matches.” → “Three matches are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("第二条件句=if加一般过去时、would加动词。用于想象中的事情。")
f.para("If New Year were in summer everywhere, the swimmers would be warm. If every match were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.para("Try it: “If the parade were in summer, the dancers would be warm.” “If I were in Edinburgh, I would carry a torch.” Imagined things, real English.")
f.head("WORDS　B2　service", 28)
f.gloss("service是长期为他人做的工作。")
f.para("service = work for other people. “Twenty years of service” is the honours list in four words. The word also means help in a shop or restaurant — but on page 6, it means a life of small work, thanked in public.", 23.5)
f.para("Try it: “Her service to the town lasted thirty years.” Duration is the point: service is measured in years, not moments.", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("金句（本报自己的句子）——学会它们，你也能这样写。")
gold = [
    ("One night, four midnights.", "P1"),
    ("A new year, a clean page.", "P2"),
    ("Four days of fire, then the light comes back.", "P3"),
    ("Three rounds in six days.", "P4"),
    ("The year turns, and all of them start again.", "P5"),
    ("The code is not hard. The country is in the details.", "P6"),
    ("Happy New Year — four times.", "P1"),
    ("Two capitals, two ways to say the same thing: the year has turned.", "P3"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"——出自本期第{src.replace('P', '')}版。", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("用这些词填空：midnights / page / fire / rounds / year / code / times / capitals。")
f.ex("A2", "补全金句", "midnights", "midnights指夜里12点整",
     "“One night, four ___.”", instr="填空")
f.ex("B1", "补全金句", "page", "page在这里指的是纸的一面",
     "“A new year, a clean ___.”", instr="填空")
f.ex("A2", "补全金句", "fire", "fire在这里指火焰和光亮",
     "“Four days of ___, then the light comes back.”", instr="填空")
f.ex("B1", "补全金句", "rounds", "rounds在这里指一轮轮比赛",
     "“Three ___ in six days.”", instr="填空")
f.ex("B1", "补全金句", "year", "year在这里指的是十二个月",
     "“The ___ turns, and all of them start again.”", instr="填空")
f.ex("B2", "补全金句", "code", "code指有含义的字母组合",
     "“The ___ is not hard. The country is in the details.”", instr="填空")
f.ex("A2", "补全金句", "times", "times在这里指四次午夜",
     "“Happy New Year — four ___.”", instr="填空")
f.ex("A2", "补全金句", "capitals", "capitals指主要城市",
     "“Two ___, two ways to say the same thing.”", instr="填空")
f.head("ERROR CLINIC", 28)
f.ex("A2", "改正错误", "Correct: Three matches are played on Tuesday.", "matches是复数，用are",
     "“Three matches is played on Tuesday.” (wrong verb)", instr="改正")
f.ex("A2", "改正错误", "Correct: New Year's Eve is on Thursday.", "New Year's Eve是单数，用is",
     "“New Year's Eve are on Thursday.” (wrong verb)", instr="改正")
f.ex("B1", "改正错误", "Correct: The fireworks light the castle.", "fireworks是复数，用light",
     "“The fireworks lights the castle.” (wrong verb)", instr="改正")
f.ex("B2", "改正错误", "Correct: If New Year were in summer, the swimmers would be warm.", "想象中的事情用一般过去时",
     "“If New Year is in summer, the swimmers would be warm.” (wrong tense)", instr="改正")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "塞缪尔·约翰逊，约1772年由约书亚·雷诺兹爵士所绘。约翰逊编了第一部伟大的英语词典——这一版帮你理清动词。",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “Four cities count down to midnight.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “Will you keep your resolution?”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If New Year were in summer, the swimmers would be warm.”", "serif", False, INK, 21.5, 1.42),
])
v7.box("SAY IT THIS WEEK", [
("“Happy New Year!” “See you at the bells!” “My resolution is small.” Three sentences, and the week is yours.", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.9承诺从VOL.10起刊登真实读者来信。截稿时还没有来信。这一版继续保留这个承诺：把你的信、你的三句话或五句话短评寄给编辑部。真实来信将从VOL.11起刊登在这里，姓名和城市只在你提供时才刊登。", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("这封信由编辑撰写，只是为了展示形式。它不是读者来信。信中没有姓名和城市，因为还没有真实来信寄到。", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the four midnights story with my class. We talked about the numbers together — four cities, 31 days, 60 hours of rest. My question: why is January 2 a holiday in Scotland? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.11", 25)
v7.para("The Sydney Pink Test from Monday, January 4, the World Junior medal games on Tuesday, January 5, the darts final result — and your letters. See you in VOL.11.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
