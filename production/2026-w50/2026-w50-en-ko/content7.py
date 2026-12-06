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

f.head("WORDS　A2　vote", 28)
f.gloss("vote = 선택하다; a vote = 한 표; a voter = 투표하는 사람.")
f.para("vote = to choose by voting. “The public votes for the winner.” = the public chooses the winner.", 23.5)
f.para("A2: “Five of the nine awards are public votes.” A vote is one choice. A voter is the person who votes.", 23.5)
f.para("Try it: vote / voter / shortlist — “The shortlist is out. The voters vote on Sunday.”", 23.5)

f.head("WORDS　B1　chart", 28)
f.gloss("chart = 가장 많이 팔리는 노래 목록; to top the charts = 1위가 되다.")
f.para("chart = the list of best-selling songs. “To top the charts” = to be Number One. “A chart hit” = a song in the charts.", 23.5)
f.para("B1: “Wham! topped the charts in 2023 and 2024.” With music, use chart: a chart hit, the charts, to top the charts.", 23.5)
f.para("Try it: “Olivia Rodrigo's single started at Number 8 in the charts.”", 23.5)

f.head("GRAMMAR　A2　present", 28)
f.gloss("시간표, 영화, 공연은 미래라도 현재 단순형을 씁니다.")
f.para("The final starts at 5:45 p.m. The film opens on Saturday. The darts start on Friday. For timetables, English uses the present simple — even for the future.", 23.5)
f.para("Rule: the present simple for fixed times. “The train leaves at 6.” “The show starts at 9.” Question: “What time does the final start?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("past simple = 일어났던 때; present perfect = 일어났고, 지금도 중요하다.")
f.para("Moyin won Bake Off on November 24. (Past simple — finished.) Moyin has won Bake Off. (Present perfect — he won, and it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “Littler won in 2025.” “Littler has won two titles.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + 과거분사. 행위자가 중요하지 않을 때 씁니다.")
f.para("The winner will be announced at the ceremony. The final is played at Twickenham. The bid was passed by acclamation. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “FIFA confirmed the bid.” → “The bid was confirmed by FIFA.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + 과거 단순형, would + 동사. 상상하는 일에 씁니다.")
f.para("If I had £2,166, I would pay the bill. If the final were today, I would watch it. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("금문장(신문의 문장 그대로) — 외워 두면 이렇게 쓸 수 있습니다.")
gold = [
    ("On Sunday night, Britain votes — and the whole country watches.", "P1"),
    ("A timetable is a promise: more trains, more seats, more Sundays.", "P2"),
    ("The Christmas Number One is not a song. It is a race.", "P3"),
    ("France led 20–3 at half-time — and still had to win it in the 85th minute.", "P4"),
    ("At Ally Pally, Christmas starts with a dartboard.", "P5"),
    ("£2,166 is not only a number. It is a winter.", "P6"),
    ("A school that reads together learns together.", "P6"),
    ("A cake can be a landscape — and a student can be a champion.", "P3"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"—— From page {src.replace('P', '')} of this issue.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("빈칸에 넣으세요: vote / charts / starts / shortlist / was / would / whether / streams.")
f.ex("A2", "금문장 빈칸 채우기", "vote", "vote = 선택하다",
     "“The public ___ for the winner.”", instr="빈칸 채우기")
f.ex("B1", "금문장 빈칸 채우기", "charts", "charts = 베스트셀러 목록",
     "“Last Christmas” topped the ___ in 2023 and 2024.", instr="빈칸 채우기")
f.ex("A2", "현재 단순형으로 말하는 미래", "starts", "start → starts",
     "The final ___ at 5:45 p.m.", instr="빈칸 채우기")
f.ex("B1", "금문장 빈칸 채우기", "shortlist", "shortlist = 최종 명단",
     "The ___ comes out on Monday, December 7.", instr="빈칸 채우기")
f.ex("B2", "수동태", "was", "was passed = 수동태",
     "The bid ___ passed by acclamation.", instr="빈칸 채우기")
f.ex("B2", "조건문", "would", "would + 동사",
     "If I had £2,166, I ___ pay the bill.", instr="빈칸 채우기")
f.ex("B2", "절", "whether", "whether = if(모르는 일에 대해)",
     "Nobody knows ___ Wham! will win again.", instr="빈칸 채우기")
f.ex("A2", "문장 완성", "streams", "stream = 인터넷에서 한 번 재생",
     "Sales and ___ count until December 24.", instr="빈칸 채우기")
f.head("ERROR CLINIC", 28)
f.ex("A2", "틀린 곳 고치기", "Correct: The final is on Sunday.", "final은 is와 함께 씁니다",
     "“The final are on Sunday.” (wrong verb)", instr="고치세요")
f.ex("A2", "틀린 곳 고치기", "Correct: The winner will be announced on Sunday.", "수동태",
     "“The winner will announce on Sunday.” (wrong form)", instr="고치세요")
f.ex("B1", "틀린 곳 고치기", "Correct: £2,166 is a lot of money.", "금액은 is와 함께 씁니다",
     "“£2,166 are a lot of money.” (wrong verb)", instr="고치세요")
f.ex("B2", "틀린 곳 고치기", "Correct: If I had £2,166, I would pay the bill.", "상상하는 일은 과거 단순형",
     "“If I have £2,166, I would pay the bill.” (wrong tense)", instr="고치세요")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “The final is on Sunday.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£2,166 is a lot of money.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If I had £2,166, I would pay the bill.”", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.6에서는 VOL.7부터 실제 독자 편지를 싣겠다고 약속했습니다. 마감 때까지 도착한 편지가 없습니다. 약속은 계속 열려 있습니다. 편지, 세 문장, 또는 다섯 문장짜리 영화 감상을 편집부로 보내 주세요. 실제 편지는 이름과 도시를 알려 주신 경우에만 실으며, VOL.8부터 실립니다.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("이 편지는 모양을 보여 주기 위해 편집부가 쓴 것입니다. 독자의 편지가 아닙니다. 아직 실제 편지가 도착하지 않아 이름과 도시가 없습니다.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the darts story with my class. We talked about the numbers together — 128 players, £1 million, 26%. My question: is a record still a record if nobody can beat it? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.8", 25)
v7.para("The Strictly final dances on Saturday, the Christmas Number One counting week opens on Friday, the schools break up on Friday — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
