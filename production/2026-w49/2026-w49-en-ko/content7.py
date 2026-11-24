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

f.head("WORDS　A2　final", 28)
f.gloss("final은 “결승”이라는 뜻입니다: 마지막 경기이지 첫 경기가 아닙니다.")
f.para("final = the last game of a competition. “The final is on Sunday.” = the last game is on Sunday.", 23.5)
f.para("A2: “France play South Africa in the final.” The final is the last game — and the first final is history.", 23.5)
f.para("Try it: final / finale — the final is the game, the finale is the last part of a show. “The final is on Sunday. The finale is on Saturday.”", 23.5)

f.head("WORDS　B1　record", 28)
f.gloss("record는 “기록”이라는 뜻입니다: 지금까지 가장 좋은 성적입니다.")
f.para("record = the best result ever. “A record price.” = the highest price ever. “A record crowd.” = the biggest crowd ever.", 23.5)
f.para("B1: “£145 million is a record for Van Gogh.” With numbers, use record: a record price, a record crowd, a record year.", 23.5)
f.para("Try it: “Diesel hit a record 199.5p a litre.” “The evening total was a record too.”", 23.5)

f.head("GRAMMAR　A2　present", 28)
f.gloss("경기·영화·프로그램의 시간표는 현재형으로 말합니다.")
f.para("The final starts at 4:40 p.m. The film opens on Thursday. Musicals Week is on Saturday. For timetables, English uses the present simple — even for the future.", 23.5)
f.para("Rule: the present simple for fixed times. “The train leaves at 6.” “The show starts at 9.” Question: “What time does the final start?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("과거형과 현재완료형의 차이: 과거형은 끝난 일, 현재완료형은 지금까지 이어지는 일을 말합니다.")
f.para("The painting sold for £145 million. (Past simple — finished.) The sales have started already. (Present perfect — they started, and they are still on.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “Price won on Sunday.” “Price has won the Grand Slam.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("수동태: was/were + 과거분사 — “~되다”라고 말할 때 씁니다.")
f.para("The painting was sold for £145 million. The final is played at Twickenham. The winner will be announced at the ceremony. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “Van Gogh painted the trees.” → “The trees were painted by Van Gogh.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional, 가정법 과거: if + 과거형, would + 동사 — 가정에 대해 말합니다.")
f.para("If I had £145 million, I would buy the Van Gogh. If the final were today, I would watch it. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("명문장 (이번 호 본문의 원문)——외워 두면 다음에 당신도 이렇게 쓸 수 있어요.")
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
f.head("THE DRILLS　연습", 28)
f.bridge("다음 단어로 빈칸을 채우세요: final / record / starts / sold / were / would / whether / opens.")
f.ex("A2", "명문장 빈칸 채우기", "final", "final = 결승",
     "“France play South Africa in the ___.”", instr="빈칸 채우기")
f.ex("B1", "비교", "record", "record = 기록",
     "£145 million is a ___ for Van Gogh.", instr="빈칸 채우기")
f.ex("A2", "미래형", "starts", "start, 3인칭 단수: starts",
     "The final ___ at 4:40 p.m.", instr="빈칸 채우기")
f.ex("B1", "수동태", "sold", "was sold = 팔렸다",
     "The painting was ___ for £145 million.", instr="빈칸 채우기")
f.ex("B2", "수동태", "were", "were painted = 그려졌다",
     "The trees ___ painted by Van Gogh.", instr="빈칸 채우기")
f.ex("B2", "조건문", "would", "would + 동사 원형",
     "If I had £145 million, I ___ buy the Van Gogh.", instr="빈칸 채우기")
f.ex("B2", "종속절", "whether", "whether = ~인지（모르는 일）",
     "Nobody knows ___ the price will fall again.", instr="빈칸 채우기")
f.ex("A2", "문장 완성", "opens", "open 3인칭 단수는 opens",
     "“Zootropolis 2” ___ on November 26.", instr="빈칸 채우기")
f.head("ERROR CLINIC　오류", 28)
f.ex("A2", "오류 고치기", "Correct: The final is on Sunday.", "final, 단수: is",
     "“The final are on Sunday.” (wrong verb)", instr="오류 고치기")
f.ex("A2", "오류 고치기", "Correct: The painting was sold for £145 million.", "수동태",
     "“The painting was sell for £145 million.” (wrong form)", instr="오류 고치기")
f.ex("B1", "오류 고치기", "Correct: £145 million is a record.", "금액은 단수: is",
     "“£145 million are a record.” (wrong verb)", instr="오류 고치기")
f.ex("B2", "오류 고치기", "Correct: If I had £145 million, I would buy the Van Gogh.", "가정에는 과거형을 씁니다",
     "“If I have £145 million, I would buy the Van Gogh.” (wrong tense)", instr="오류 고치기")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX　도구 상자", [
    ("A2 — “The final is on Sunday.” 결승은 일요일입니다.", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£145 million is a record.” 1억 4500만 파운드는 기록입니다.", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If I had £145 million, I would buy the Van Gogh.” 1억 4500만 파운드가 있다면 고흐를 사겠습니다.", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER　독자의 편지", 25)
v7.para("VOL.5 promised real letters from VOL.6. No letters arrived by press time. This page keeps the promise open: send your letter, your three sentences, or your five-sentence film review to the newsroom. Real letters, with your name and city only if you give them, will appear here from VOL.7.", 22)
v7.para("VOL.5에서 약속했습니다: VOL.6부터 독자의 진짜 편지를 싣습니다. 이번 호 마감까지 편지가 도착하지 않았습니다 — 약속은 여전히 유효합니다. 당신의 편지, 세 문장, 또는 다섯 문장짜리 영화 평을 편집부로 보내 주세요. 진짜 편지는 VOL.7부터 싣습니다. 이름과 도시는 당신이 동의할 때만 적습니다.", 20, "sans", False, GREY, 1.4, 2)
v7.head("AN EXAMPLE LETTER　보기", 25)
v7.para("This letter is written by the editor, only to show the shape. It is not a reader's letter. No name and no city are given, because no real letter has arrived yet.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Van Gogh story with my class. We talked about the price together — £145 million, 48 teams, 26%. My question: is a record still a record if nobody can beat it? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.para("이 편지는 편집부가 형식의 보기로 쓴 것입니다. 독자의 편지가 아닙니다. 진짜 편지가 아직 오지 않아서 이름과 도시가 없습니다.", 20, "sans", False, GREY, 1.4, 2)
v7.head("NEXT WEEK　VOL.7 예고", 25)
v7.para("The jungle crowns its King or Queen, the Strictly semi-final dances on Saturday, SPOTY names its winners — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
