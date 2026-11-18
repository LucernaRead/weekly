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

f.head("WORDS　A2　bargain", 28)
f.gloss("bargain是「便宜貨」：價格好，不一定東西差。")
f.para("bargain = a thing bought for less than its usual price. “A real bargain!” = a very good price.", 23.5)
f.para("A2: “I bought a book for £5 — a real bargain!” The price is low, and the book is good. A bargain is a good price, not a cheap thing.", 23.5)
f.para("Try it: sale / bargain — the sale is the event, the bargain is the thing you buy. “The sale is on. I found a bargain.”", 23.5)

f.head("WORDS　B1　more / less", 28)
f.gloss("comparative = 比較級：用more than / less than說數量和大小。")
f.para("more than = a bigger number than. less than = a smaller number than. £100 is more than £5. £5 is less than £100.", 23.5)
f.para("B1: “£100 is more than the £5 I spent.” With numbers, use more than and less than: more people, less money, more seats, less time.", 23.5)
f.para("Try it: “The film is longer than the trailer.” “The book is cheaper than the film.”", 23.5)

f.head("GRAMMAR　A2　will + verb", 28)
f.gloss("will + 動詞原形：說將要發生的事；疑問句will提前。")
f.para("The sales will end on November 30. Advent will begin on Sunday. Will the price fall again? Nobody knows.", 23.5)
f.para("Rule: will + verb, no -s, no -ed. “She will buy.” “They will watch.” Question: “Will they shop on Friday?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("present perfect = 現在完成式：have/has + 過去分詞，說已經開始、到現在還成立的事。")
f.para("The sales have started already. The shops have opened early. “Have started” = they started, and they are still on.", 23.5)
f.para("Rule: have/has + past participle. “I have bought a book.” “She has lit the candle.” Question: “Have you bought a bargain?”", 23.5)

f.head("GRAMMAR　B2　headlines", 28)
f.gloss("headline present = 標題現在時：報紙標題用現在時說已經發生的事。")
f.para("Newspapers often use the present in headlines for what already happened: “Shops Open Early for Black Friday” — the shops opened, but the headline says Open. The present makes the news feel fresh. This issue's headline does the opposite on purpose: “Black Friday Week: The Sales Started Early” uses Started, the past — because the news is the early start, not the day itself.", 23.5)

f.head("GRAMMAR　B2　if + will", 28)
f.gloss("first conditional = 第一條件句：if + 現在時，will + 動詞——說可能發生的事。")
f.para("If you buy early, you will save money. If the price falls, I will buy two. If = when this happens, that happens.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("金句（本期正文原句）——背下來，下次你也可以這樣寫。")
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
f.head("THE DRILLS　本週小練", 28)
f.bridge("用下列詞填空：bargain / more / less / will / started / whether / chose / opens。")
f.ex("A2", "金句填空", "bargain", "bargain = 便宜貨",
     "“A ___ is a thing bought for less than usual.”", instr="填空")
f.ex("B1", "比較填空", "more", "more than = 比……多",
     "£100 is ___ than £5.", instr="填空")
f.ex("B1", "比較填空", "less", "less than = 比……少",
     "£5 is ___ than £100.", instr="填空")
f.ex("A2", "將來時", "will", "will + 動詞原形",
     "The sales ___ end on November 30.", instr="填空")
f.ex("B1", "現在完成式", "started", "have started = 已經開始",
     "The sales have ___ already.", instr="填空")
f.ex("B2", "從句", "whether", "whether = 是否（不知道的事）",
     "Nobody knows ___ the price will fall again.", instr="填空")
f.ex("B2", "過去時", "chose", "choose → chose",
     "ITV ___ Monday for the launch.", instr="填空")
f.ex("A2", "完成句子", "opens", "open三單 opens",
     "“Zootropolis 2” ___ on November 26.", instr="填空")
f.head("ERROR CLINIC　糾錯門診", 28)
f.ex("A2", "糾錯", "Correct: The sales are starting early.", "sales複數 are",
     "“The sales is starting early.” (wrong verb)", instr="糾錯")
f.ex("A2", "糾錯", "Correct: A bargain is a good price.", "單數 is",
     "“A bargain are a good price.” (wrong verb)", instr="糾錯")
f.ex("B1", "糾錯", "Correct: £100 is more than £5.", "more than結構",
     "“£100 is less then £5.” (wrong word)", instr="糾錯")
f.ex("B2", "糾錯", "Correct: Nobody knows whether the sales will end.", "whether引導從句",
     "“Nobody knows if the sales will end or not whether.” (wrong structure)", instr="糾錯")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX　句型工具箱", [
    ("A2 — “A bargain is a good price.” 便宜貨就是好價錢。", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£100 is more than £5.” 100英鎊比5英鎊多。", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If you buy early, you will save money.” 早買就省錢。", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER　讀者來信", 25)
v7.para("VOL.4 promised real letters from VOL.5. No letters arrived by press time. This page keeps the promise open: send your letter, your three sentences, or your five-sentence film review to the newsroom. Real letters, with your name and city only if you give them, will appear here from VOL.6.", 22)
v7.para("VOL.4曾承諾：從VOL.5起刊登真實讀者來信。本期截稿時沒有收到來信——這個承諾仍然有效：請把你的信、三句話練習或五句影評寄給編輯部。真實來信將從VOL.6起刊登，姓名與城市只在你同意時寫出。", 20, "sans", False, GREY, 1.4, 2)
v7.head("AN EXAMPLE LETTER　示例信", 25)
v7.para("This letter is written by the editor, only to show the shape. It is not a reader's letter. No name and no city are given, because no real letter has arrived yet.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Black Friday story with my class. We checked the prices together — £100, 5p, 88%. My question: is a bargain still a bargain if I buy two? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.para("這封信是編輯寫的示例，僅供參考格式，不是讀者來信。沒有寫姓名與城市，因為尚未收到真實來信。", 20, "sans", False, GREY, 1.4, 2)
v7.head("NEXT WEEK　VOL.6預告", 25)
v7.para("Cyber Monday and the first week of December: the jungle final, the Strictly semi-final, the first Nations Championship final — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
