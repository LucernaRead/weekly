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

f.head("WORDS　A2　fixture", 28)
f.gloss("fixture是赛程表上的一场比赛；Boxing Day是12月26日。")
f.para("fixture = a match in the list. “Seven fixtures fill Boxing Day.” = seven matches are played on December 26.", 23.5)
f.para("A2: “The first fixture is at 12:30.” A fixture is a date with a game on it.", 23.5)
f.para("Try it: fixture / match / game — “Our next fixture is on Sunday.”", 23.5)

f.head("WORDS　B1　blackout", 28)
f.gloss("blackout指周六下午英国电视不直播足球。")
f.para("blackout = a time with no live football on television. “The 3 p.m. matches are under the blackout.”", 23.5)
f.para("B1: “The blackout protects the stadiums.” The word also means a time with no electric light — but in football, it means no live television.", 23.5)
f.para("Try it: “The evening match is not under the blackout.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will+动词表示将来：承诺、计划和将要发生的事。")
f.para("The days will get longer. The winner will be announced on Christmas Day. The yachts will sail to Hobart. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “The sun will rise at 8:09.” Question: “Will it snow on Christmas Day?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("一般过去时说明事情何时发生；现在完成时说明事情已发生、且与现在有关。")
f.para("Wham! were Christmas Number One in 2024. (Past simple — finished, with a date.) The songs have come back. (Present perfect — the news, no date.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The team was named on December 7.” “The team has been named.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("被动语态=be+过去分词。做事的人不重要时用它。")
f.para("Seven matches are played on Boxing Day. The winner will be announced at lunchtime. The holiday is moved to Monday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play seven matches.” → “Seven matches are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("第二条件句=if+一般过去时，would+动词。用于想象的情形。")
f.para("If Boxing Day were in summer, the stadiums would be warm. If every match were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("金句（本报自己的句子）——学会它们，你也能这样写。")
gold = [
    ("One day, four countries, four sports.", "P1"),
    ("The shortest day is not the end of the light.", "P2"),
    ("Two episodes arrive with Christmas morning.", "P3"),
    ("A Christmas song can come back every year.", "P3"),
    ("Seven matches. One Saturday. A full house.", "P4"),
    ("Young players, far from home, play for their country.", "P5"),
    ("In December, the same date can mean winter and summer.", "P6"),
    ("Leftovers for lunch, sport all afternoon.", "P1"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"——出自本期第{src.replace('P', '')}版。", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("用这些词填空：countries / light / episodes / song / Saturday / country / summer / leftovers。")
f.ex("A2", "补全金句", "countries", "countries是国家的意思",
     "“One day, four ___, four sports.”", instr="填空")
f.ex("B1", "补全金句", "light", "light是光，与dark（黑暗）相对",
     "“The shortest day is not the end of the ___.”", instr="填空")
f.ex("A2", "补全金句", "episodes", "episodes是一部剧的集数",
     "“Two ___ arrive with Christmas morning.”", instr="填空")
f.ex("B1", "补全金句", "song", "song是带有歌词的音乐作品",
     "“A Christmas ___ can come back every year.”", instr="填空")
f.ex("B1", "补全金句", "Saturday", "Saturday是12月26日星期六",
     "“Seven matches. One ___. A full house.”", instr="填空")
f.ex("B2", "补全金句", "summer", "summer的意思是炎热的夏季",
     "“In December, the same date can mean winter and ___.”", instr="填空")
f.ex("A2", "补全金句", "country", "你的国家",
     "“Young players, far from home, play for their ___.”", instr="填空")
f.ex("A2", "补全金句", "leftovers", "leftovers是大餐剩下的食物",
     "“___ for lunch, sport all afternoon.”", instr="填空")
f.head("ERROR CLINIC", 28)
f.ex("A2", "改正错误", "Correct: Seven matches are played on Boxing Day.", "matches要用are",
     "“Seven matches is played on Boxing Day.” (wrong verb)", instr="改正它")
f.ex("A2", "改正错误", "Correct: Boxing Day is on Saturday.", "Boxing Day要用is",
     "“Boxing Day are on Saturday.” (wrong verb)", instr="改正它")
f.ex("B1", "改正错误", "Correct: The yachts sail to Hobart.", "yachts要用sail",
     "“The yachts sails to Hobart.” (wrong verb)", instr="改正它")
f.ex("B2", "改正错误", "Correct: If Boxing Day were in summer, the stadiums would be warm.", "想象的情形用一般过去时",
     "“If Boxing Day is in summer, the stadiums would be warm.” (wrong tense)", instr="改正它")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "塞缪尔·约翰逊，约书亚·雷诺兹爵士1772年所绘。约翰逊编了第一部伟大的英语词典——这一版帮你理清动词。",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “Seven fixtures fill Boxing Day.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “The blackout protects the stadiums.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If Boxing Day were in summer, the stadiums would be warm.”", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.8曾承诺从VOL.9起刊登真实来信。截稿时还没有来信收到。这一版继续留着这个承诺：把你的来信、你的三句话，或你的五句短评寄到编辑部。真实来信只在你提供时才刊登你的姓名和城市，将从VOL.10起在这里刊登。", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("这封信是编辑写的，只是为了展示格式。它不是读者的来信。没有署名和城市，因为还没有真实来信收到。", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Boxing Day story with my class. We talked about the numbers together — seven matches, 628 nautical miles, 7 hours 49 minutes of daylight. My question: why is December 26 called Boxing Day? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.10", 25)
v7.para("New Year's Eve on Thursday, December 31, the darts final on Sunday, January 3, the Boxing Day results in full — and your letters. See you in VOL.10.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
