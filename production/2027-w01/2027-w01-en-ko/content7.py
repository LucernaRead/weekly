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
f.gloss("term = 방학 사이의 학기예요. the spring term = 1월부터 부활절까지예요.")
f.para("term = the school season between holidays. “The spring term begins on Monday.”", 23.5)
f.para("A2: “Back to school!” A term begins, and so do we — the sentence is the plan.", 23.5)
f.para("Try it: term / school / Monday — “The term begins on Monday.”", 23.5)

f.head("WORDS　B1　tie", 28)
f.gloss("tie = 축구에서는 컵 대회 한 경기, 테니스에서는 단체전 한 대결이에요.")
f.para("tie = one match that decides who goes on. “Bradford play Arsenal in a cup tie.”", 23.5)
f.para("B1: “Win two matches, win the tie.” In tennis, a tie is three matches together.", 23.5)
f.para("Try it: “Thirty-two ties, one cup.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + 동사 = 미래예요: 약속, 계획, 앞으로 일어날 일이에요.")
f.para("The tree will come down on Tuesday. The crowd will wear pink on Wednesday. I will read English every day. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “On Sunday, January 10, the final will begin at 5:30.” Question: “Will you keep your resolution?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = 언제 일어났는지예요. present perfect = 일어났고, 지금도 중요해요.")
f.para("On 26 December, Canada beat Switzerland 7-3. (Past simple — finished, with a date.) Wham! has won three times. (Present perfect — it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The song won in 2026.” “The song has won three times.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + 과거분사예요. 행위자가 중요하지 않을 때 써요.")
f.para("Thirty-two ties are played this weekend. The list is published in The Gazette. Gold is won on Tuesday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play thirty-two ties.” → “Thirty-two ties are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + past simple, would + 동사예요. 상상하는 일에 써요.")
f.para("If January were summer everywhere, the schoolchildren would be warm. If every cup tie were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.para("Try it: “If the festival were in winter, the dancers would be cold.” “If I were in Sydney, I would wear pink.” Imagined things, real English.")
f.head("WORDS　B2　service", 28)
f.gloss("service = 오랜 시간 다른 사람들을 위해 일하는 거예요.")
f.para("service = work for other people. “Twenty years of service” is the honours list in four words, and a cancer nurse's work is service too. The word also means help in a shop — but this week, it means care, thanked in public.", 23.5)
f.para("Try it: “Her service to the town lasted thirty years.” Duration is the point: service is measured in years, not moments.", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("금문장(이 신문 자신의 말)이에요 — 외우면 여러분도 이렇게 쓸 수 있어요.")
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
    f.para(f"—— 이 호의 {src.replace('P', '')}면에서.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("빈칸에 넣으세요: Monday / term / stage / cup / Tuesday / colour / school / tree.")
f.ex("A2", "금문장 빈칸 채우기", "Monday", "Monday = 첫 등교일",
     "“The first ___ tells the truth.”", instr="빈칸 채우기")
f.ex("B1", "금문장 빈칸 채우기", "term", "term = 학기",
     "“A ___ begins, and so do we.”", instr="빈칸 채우기")
f.ex("A2", "금문장 빈칸 채우기", "stage", "stage = 배우가 연기하는 곳",
     "“Summer is a ___ in Sydney.”", instr="빈칸 채우기")
f.ex("B1", "금문장 빈칸 채우기", "cup", "cup = FA컵",
     "“League nights first, then the ___.”", instr="빈칸 채우기")
f.ex("B1", "금문장 빈칸 채우기", "Tuesday", "Tuesday = 금의 날",
     "“Gold is won on ___.”", instr="빈칸 채우기")
f.ex("B2", "금문장 빈칸 채우기", "colour", "colour = 분홍",
     "“Pink is a ___ that works.”", instr="빈칸 채우기")
f.ex("A2", "금문장 빈칸 채우기", "school", "school = 아이들이 배우는 곳",
     "“Back to ___, back to work.”", instr="빈칸 채우기")
f.ex("A2", "금문장 빈칸 채우기", "tree", "tree = 크리스마스 트리",
     "“The ___ comes down, the year goes on.”", instr="빈칸 채우기")
f.head("ERROR CLINIC", 28)
f.ex("A2", "틀린 곳 고치기", "Correct: Thirty-two ties are played this weekend.", "ties에는 are를 써요",
     "“Thirty-two ties is played this weekend.” (wrong verb)", instr="고치기")
f.ex("A2", "틀린 곳 고치기", "Correct: Twelfth Night is on Tuesday.", "Twelfth Night에는 is를 써요",
     "“Twelfth Night are on Tuesday.” (wrong verb)", instr="고치기")
f.ex("B1", "틀린 곳 고치기", "Correct: The crowd wears pink on Wednesday.", "crowd에는 wears를 써요",
     "“The crowd wear pink on Wednesday.” (wrong verb)", instr="고치기")
f.ex("B2", "틀린 곳 고치기", "Correct: If January were summer, the children would be warm.", "상상하는 일은 past simple이에요",
     "“If January is summer, the children would be warm.” (wrong tense)", instr="고치기")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "조슈아 레이놀즈 경이 그린 1772년 무렵의 새뮤얼 존슨이에요. 존슨은 최초의 위대한 영어 사전을 썼어요 — 이 면은 여러분의 동사를 정리해요.",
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
v7.para("VOL.10은 VOL.11부터 진짜 편지를 약속했어요. 마감까지 편지는 오지 않았어요. 이 면은 약속을 열어 둬요: 편지, 세 문장, 다섯 문장 리뷰를 편집부로 보내 주세요. 진짜 편지는 이름과 도시를 적어 주신 경우에만 VOL.12부터 여기에 실려요.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("이 편지는 모양을 보여 주려고 편집부가 썼어요. 독자의 편지가 아니에요. 진짜 편지가 아직 오지 않아서 이름도 도시도 없어요.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the first Monday story with my class. We talked about the numbers together — 32 ties, 18 countries, 118 runs. My question: why is the Sydney crowd pink? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.12", 25)
v7.para("The Australian Open from Sunday, January 17, the Masters snooker final the same day, the honours names in full — and your letters. See you in VOL.12.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
