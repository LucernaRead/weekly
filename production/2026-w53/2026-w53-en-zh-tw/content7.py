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
f.gloss("countdown = 午夜前的最後幾秒；New Year's Eve = 12月31日。")
f.para("countdown = the last seconds before midnight. “Ten, nine, eight... the countdown begins.”", 23.5)
f.para("A2: “Four cities count down to midnight.” A countdown ends at zero — and the year turns.", 23.5)
f.para("Try it: countdown / midnight / fireworks — “The countdown ends with fireworks.”", 23.5)

f.head("WORDS　B1　resolution", 28)
f.gloss("resolution = 你為新的一年對自己許下的承諾。")
f.para("resolution = a promise to yourself. “My resolution is to read English every day.”", 23.5)
f.para("B1: “Will you keep your resolution?” Keep a resolution = do what you promised. Break it = stop.", 23.5)
f.para("Try it: “A small resolution is a good resolution.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + 動詞 = 未來：承諾、計畫，以及將會發生的事。")
f.para("The fireworks will light the castle. The parade will start at 1 p.m. I will read English every day. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “In Gisborne on January 1, the sun will rise at 5:46.” Question: “Will you keep your resolution?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("過去簡單式 = 說明事情何時發生；現在完成式 = 事情發生了，而且現在仍有關係。")
f.para("On 29 December, the procession walked through the Old Town. (Past simple — finished, with a date.) English has changed. (Present perfect — it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The swim began in 1920.” “The swim has run since 1920.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("被動語態 = be + 過去分詞。做事的人不重要時，就用它。")
f.para("Three matches are played on Tuesday. The list is published in The Gazette. The holiday is moved to Monday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play three matches.” → “Three matches are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("第二條件句 = if + 過去簡單式，would + 動詞。用來談想像中的事。")
f.para("If New Year were in summer everywhere, the swimmers would be warm. If every match were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.para("Try it: “If the parade were in summer, the dancers would be warm.” “If I were in Edinburgh, I would carry a torch.” Imagined things, real English.")
f.head("WORDS　B2　service", 28)
f.gloss("service = 為他人做的工作，而且持續很長一段時間。")
f.para("service = work for other people. “Twenty years of service” is the honours list in four words. The word also means help in a shop or restaurant — but on page 6, it means a life of small work, thanked in public.", 23.5)
f.para("Try it: “Her service to the town lasted thirty years.” Duration is the point: service is measured in years, not moments.", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("金句（本報自己的句子）——學會它們，你也能這樣寫。")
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
f.bridge("用這些詞填空：midnights / page / fire / rounds / year / code / times / capitals。")
f.ex("A2", "補全金句", "midnights", "midnights 就是夜裡12點鐘",
     "“One night, four ___.”", instr="填空")
f.ex("B1", "補全金句", "page", "page 指的是紙張的其中一面",
     "“A new year, a clean ___.”", instr="填空")
f.ex("A2", "補全金句", "fire", "fire 指的就是火焰與光亮",
     "“Four days of ___, then the light comes back.”", instr="填空")
f.ex("B1", "補全金句", "rounds", "rounds 就是一輪一輪的比賽",
     "“Three ___ in six days.”", instr="填空")
f.ex("B1", "補全金句", "year", "year 指的是一整年的十二個月",
     "“The ___ turns, and all of them start again.”", instr="填空")
f.ex("B2", "補全金句", "code", "code 就是有含義的字母組合",
     "“The ___ is not hard. The country is in the details.”", instr="填空")
f.ex("A2", "補全金句", "times", "times 在這裡指四個午夜",
     "“Happy New Year — four ___.”", instr="填空")
f.ex("A2", "補全金句", "capitals", "capitals 就是主要的城市",
     "“Two ___, two ways to say the same thing.”", instr="填空")
f.head("ERROR CLINIC", 28)
f.ex("A2", "改正錯誤", "Correct: Three matches are played on Tuesday.", "matches 要配 are",
     "“Three matches is played on Tuesday.” (wrong verb)", instr="改正它")
f.ex("A2", "改正錯誤", "Correct: New Year's Eve is on Thursday.", "New Year's Eve 要配 is",
     "“New Year's Eve are on Thursday.” (wrong verb)", instr="改正它")
f.ex("B1", "改正錯誤", "Correct: The fireworks light the castle.", "fireworks 要配 light 原形",
     "“The fireworks lights the castle.” (wrong verb)", instr="改正它")
f.ex("B2", "改正錯誤", "Correct: If New Year were in summer, the swimmers would be warm.", "想像的事要用過去簡單式",
     "“If New Year is in summer, the swimmers would be warm.” (wrong tense)", instr="改正它")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "塞繆爾・詹森，約書亞・雷諾茲爵士約1772年繪。詹森編了第一部偉大的英語詞典——這一版幫你把動詞弄清楚。",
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
v7.para("VOL.9 曾承諾從 VOL.10 起刊登真實讀者來信。到截稿時還沒有來信。這一版把承諾留著：把你的來信、你的三句話，或你的五句短評寄到編輯部。真實來信——姓名與城市只在你願意提供時才刊出——將從 VOL.11 起刊在這裡。", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("這封信是編輯寫的，只是示範格式。它不是讀者來信。因為還沒有真實來信，所以不署名、也不寫城市。", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the four midnights story with my class. We talked about the numbers together — four cities, 31 days, 60 hours of rest. My question: why is January 2 a holiday in Scotland? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.11", 25)
v7.para("The Sydney Pink Test from Monday, January 4, the World Junior medal games on Tuesday, January 5, the darts final result — and your letters. See you in VOL.11.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
