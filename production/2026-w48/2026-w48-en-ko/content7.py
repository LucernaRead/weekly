# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND　손안의 언어", "The Lucerna", "A2 → B2　Phrases of the week　이번 주 표현")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　bargain", 28)
f.gloss("bargain은 「알뜰 구매」：좋은 가격이지, 반드시 싸구려라는 뜻은 아니다。")
f.para("bargain = a thing bought for less than its usual price. “A real bargain!” = a very good price.", 23.5)
f.para("A2: “I bought a book for £5 — a real bargain!” The price is low, and the book is good. A bargain is a good price, not a cheap thing.", 23.5)
f.para("Try it: sale / bargain — the sale is the event, the bargain is the thing you buy. “The sale is on. I found a bargain.”", 23.5)

f.head("WORDS　B1　more / less", 28)
f.gloss("comparative = 비교급：more than / less than으로 수나 크기를 말한다。")
f.para("more than = a bigger number than. less than = a smaller number than. £100 is more than £5. £5 is less than £100.", 23.5)
f.para("B1: “£100 is more than the £5 I spent.” With numbers, use more than and less than: more people, less money, more seats, less time.", 23.5)
f.para("Try it: “The film is longer than the trailer.” “The book is cheaper than the film.”", 23.5)

f.head("GRAMMAR　A2　will + verb", 28)
f.gloss("will + 동사 원형: 앞으로 일어날 일. 의문문에서는 will이 앞에 온다.")
f.para("The sales will end on November 30. Advent will begin on Sunday. Will the price fall again? Nobody knows.", 23.5)
f.para("Rule: will + verb, no -s, no -ed. “She will buy.” “They will watch.” Question: “Will they shop on Friday?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("present perfect = 현재완료：have/has + 과거분사——이미 시작되어 지금도 이어지는 일。")
f.para("The sales have started already. The shops have opened early. “Have started” = they started, and they are still on.", 23.5)
f.para("Rule: have/has + past participle. “I have bought a book.” “She has lit the candle.” Question: “Have you bought a bargain?”", 23.5)

f.head("GRAMMAR　B2　headlines", 28)
f.gloss("headline present = 제목의 현재형: 신문 제목은 일어난 일을 현재형으로 쓴다.")
f.para("Newspapers often use the present in headlines for what already happened: “Shops Open Early for Black Friday” — the shops opened, but the headline says Open. The present makes the news feel fresh. This issue's headline does the opposite on purpose: “Black Friday Week: The Sales Started Early” uses Started, the past — because the news is the early start, not the day itself.", 23.5)

f.head("GRAMMAR　B2　if + will", 28)
f.gloss("first conditional = 제1조건문：if + 현재형, will + 동사——일어날 수 있는 일。")
f.para("If you buy early, you will save money. If the price falls, I will buy two. If = when this happens, that happens.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("명문장 (이번 호 본문의 원문)——외워 두면 다음에 당신도 이렇게 쓸 수 있어요.")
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
f.head("THE DRILLS　연습", 28)
f.bridge("다음 단어를 사용해 빈칸을 채우세요: bargain / more / less / will / started / whether / chose / opens。")
f.ex("A2", "명문장 빈칸 채우기", "bargain", "bargain = 알뜰 구매",
     "“A ___ is a thing bought for less than usual.”", instr="빈칸 채우기")
f.ex("B1", "비교", "more", "more than = …보다 많다",
     "£100 is ___ than £5.", instr="빈칸 채우기")
f.ex("B1", "비교", "less", "less than = …보다 적다",
     "£5 is ___ than £100.", instr="빈칸 채우기")
f.ex("A2", "미래형", "will", "will + 동사 원형",
     "The sales ___ end on November 30.", instr="빈칸 채우기")
f.ex("B1", "현재완료", "started", "have started = 이미 시작했다",
     "The sales have ___ already.", instr="빈칸 채우기")
f.ex("B2", "종속절", "whether", "whether = ~인지（모르는 일）",
     "Nobody knows ___ the price will fall again.", instr="빈칸 채우기")
f.ex("B2", "과거형", "chose", "choose → chose",
     "ITV ___ Monday for the launch.", instr="빈칸 채우기")
f.ex("A2", "문장 완성", "opens", "open 3인칭 단수는 opens",
     "“Zootropolis 2” ___ on November 26.", instr="빈칸 채우기")
f.head("ERROR CLINIC　오류", 28)
f.ex("A2", "오류 고치기", "Correct: The sales are starting early.", "sales는 복수, are",
     "“The sales is starting early.” (wrong verb)", instr="오류 고치기")
f.ex("A2", "오류 고치기", "Correct: A bargain is a good price.", "단수, is",
     "“A bargain are a good price.” (wrong verb)", instr="오류 고치기")
f.ex("B1", "오류 고치기", "Correct: £100 is more than £5.", "more than 구문",
     "“£100 is less then £5.” (wrong word)", instr="오류 고치기")
f.ex("B2", "오류 고치기", "Correct: Nobody knows whether the sales will end.", "whether는 종속절을 이끈다",
     "“Nobody knows if the sales will end or not whether.” (wrong structure)", instr="오류 고치기")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX　도구 상자", [
    ("A2 — “A bargain is a good price.” 알뜰 구매는 좋은 가격이다。", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£100 is more than £5.” 100파운드는 5파운드보다 많다。", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If you buy early, you will save money.” 일찍 사면 돈을 아낄 수 있다。", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER　독자의 편지", 25)
v7.para("VOL.4 promised real letters from VOL.5. No letters arrived by press time. This page keeps the promise open: send your letter, your three sentences, or your five-sentence film review to the newsroom. Real letters, with your name and city only if you give them, will appear here from VOL.6.", 22)
v7.para("VOL.4에서 약속했어요. VOL.5부터 독자의 진짜 편지를 싣겠다고요. 이번 호 마감 때까지 편지가 오지 않았지만 약속은 여전히 유효해요. 편지, 세 문장 연습, 다섯 문장 영화 감상을 편집부에 보내주세요. 진짜 편지는 VOL.6부터 실립니다. 이름과 도시는 당신이 동의할 때만 싣습니다。", 20, "sans", False, GREY, 1.4, 2)
v7.head("AN EXAMPLE LETTER　보기", 25)
v7.para("This letter is written by the editor, only to show the shape. It is not a reader's letter. No name and no city are given, because no real letter has arrived yet.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Black Friday story with my class. We checked the prices together — £100, 5p, 88%. My question: is a bargain still a bargain if I buy two? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.para("이 편지는 편집부가 형식의 보기로 쓴 것입니다. 독자의 편지가 아닙니다. 진짜 편지가 아직 오지 않아서 이름과 도시가 없습니다.", 20, "sans", False, GREY, 1.4, 2)
v7.head("NEXT WEEK　VOL.6 예고", 25)
v7.para("Cyber Monday and the first week of December: the jungle final, the Strictly semi-final, the first Nations Championship final — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
