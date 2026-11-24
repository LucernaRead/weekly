# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND　語言在手", "The Lucerna", "A2 → B2　Phrases of the week　本週句型")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　final", 28)
f.gloss("final 是「決賽」：最後一場比賽，不是第一場。")
f.para("final = the last game of a competition. “The final is on Sunday.” = the last game is on Sunday.", 23.5)
f.para("A2: “France play South Africa in the final.” The final is the last game — and the first final is history.", 23.5)
f.para("Try it: final / finale — the final is the game, the finale is the last part of a show. “The final is on Sunday. The finale is on Saturday.”", 23.5)

f.head("WORDS　B1　record", 28)
f.gloss("record 是「紀錄」：有史以來最好的成績。")
f.para("record = the best result ever. “A record price.” = the highest price ever. “A record crowd.” = the biggest crowd ever.", 23.5)
f.para("B1: “£145 million is a record for Van Gogh.” With numbers, use record: a record price, a record crowd, a record year.", 23.5)
f.para("Try it: “Diesel hit a record 199.5p a litre.” “The evening total was a record too.”", 23.5)

f.head("GRAMMAR　A2　present", 28)
f.gloss("比賽、電影、節目都用一般現在式說時刻表。")
f.para("The final starts at 4:40 p.m. The film opens on Thursday. Musicals Week is on Saturday. For timetables, English uses the present simple — even for the future.", 23.5)
f.para("Rule: the present simple for fixed times. “The train leaves at 6.” “The show starts at 9.” Question: “What time does the final start?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("一般過去式 vs 現在完成式：過去式說完的事，完成式說到現在還成立的事。")
f.para("The painting sold for £145 million. (Past simple — finished.) The sales have started already. (Present perfect — they started, and they are still on.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “Price won on Sunday.” “Price has won the Grand Slam.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("被動語態：was/were + 過去分詞——說「被……」時用。")
f.para("The painting was sold for £145 million. The final is played at Twickenham. The winner will be announced at the ceremony. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “Van Gogh painted the trees.” → “The trees were painted by Van Gogh.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional 第二條件句：if + 過去式，would + 動詞——說假設的事。")
f.para("If I had £145 million, I would buy the Van Gogh. If the final were today, I would watch it. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("金句（本期正文原句）——背下來，下次你也可以這樣寫。")
gold = [
    ("France against South Africa: the first final of a new tournament.", "P1"),
    ("A market is not only shopping — it is winter, outside, together.", "P2"),
    ("A painting can cost £145 million — and still be a tree in spring.", "P3"),
    ("Sunday, December 6, is derby day — twice.", "P4"),
    ("In the jungle, the last week is the hardest week.", "P5"),
    ("Energy is not only a bill. It is heat, light, and winter.", "P6"),
    ("A bill is a number — until you have to pay it.", "P6"),
    ("The Christmas Number One is not a song. It is a race.", "P3"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"—— From page {src.replace('P', '')} of this issue.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS　本週小練", 28)
f.bridge("用下列詞填空：final / record / starts / sold / were / would / whether / opens。")
f.ex("A2", "金句填空", "final", "final = 決賽",
     "“France play South Africa in the ___.”", instr="填空")
f.ex("B1", "比較填空", "record", "record = 紀錄",
     "£145 million is a ___ for Van Gogh.", instr="填空")
f.ex("A2", "將來時", "starts", "start 三單 starts",
     "The final ___ at 4:40 p.m.", instr="填空")
f.ex("B1", "被動語態", "sold", "was sold = 被賣出",
     "The painting was ___ for £145 million.", instr="填空")
f.ex("B2", "被動語態", "were", "were painted = 被畫",
     "The trees ___ painted by Van Gogh.", instr="填空")
f.ex("B2", "條件句", "would", "would + 動詞原形",
     "If I had £145 million, I ___ buy the Van Gogh.", instr="填空")
f.ex("B2", "從句", "whether", "whether = 是否（不知道的事）",
     "Nobody knows ___ the price will fall again.", instr="填空")
f.ex("A2", "完成句子", "opens", "open三單 opens",
     "“Zootropolis 2” ___ on November 26.", instr="填空")
f.head("ERROR CLINIC　糾錯門診", 28)
f.ex("A2", "糾錯", "Correct: The final is on Sunday.", "final 單數 is",
     "“The final are on Sunday.” (wrong verb)", instr="糾錯")
f.ex("A2", "糾錯", "Correct: The painting was sold for £145 million.", "被動",
     "“The painting was sell for £145 million.” (wrong form)", instr="糾錯")
f.ex("B1", "糾錯", "Correct: £145 million is a record.", "錢數單數 is",
     "“£145 million are a record.” (wrong verb)", instr="糾錯")
f.ex("B2", "糾錯", "Correct: If I had £145 million, I would buy the Van Gogh.", "假設用過去式",
     "“If I have £145 million, I would buy the Van Gogh.” (wrong tense)", instr="糾錯")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX　句型工具箱", [
    ("A2 — “The final is on Sunday.” 決賽在週日。", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£145 million is a record.” 1.45 億英鎊是紀錄。", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If I had £145 million, I would buy the Van Gogh.” 假如我有 1.45 億英鎊，我就買下這幅梵谷。", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER　讀者來信", 25)
v7.para("VOL.5 promised real letters from VOL.6. No letters arrived by press time. This page keeps the promise open: send your letter, your three sentences, or your five-sentence film review to the newsroom. Real letters, with your name and city only if you give them, will appear here from VOL.7.", 22)
v7.para("VOL.5 曾承諾：從 VOL.6 起刊登讀者來信。本期截稿時沒有收到來信——這個承諾仍然有效：請把你的信、三句話或五句影評寄給編輯部。真實來信將從 VOL.7 起刊登，姓名與城市只在你同意時寫出。", 20, "sans", False, GREY, 1.4, 2)
v7.head("AN EXAMPLE LETTER　示例信", 25)
v7.para("This letter is written by the editor, only to show the shape. It is not a reader's letter. No name and no city are given, because no real letter has arrived yet.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Van Gogh story with my class. We talked about the price together — £145 million, 48 teams, 26%. My question: is a record still a record if nobody can beat it? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.para("這封信是編輯寫的示例，僅供參考格式，不是讀者來信。沒有寫姓名與城市，因為尚未收到真實來信。", 20, "sans", False, GREY, 1.4, 2)
v7.head("NEXT WEEK　VOL.7 預告", 25)
v7.para("The jungle crowns its King or Queen, the Strictly semi-final dances on Saturday, SPOTY names its winners — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
