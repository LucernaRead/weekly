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
f.gloss("fixture = 목록에 있는 경기; Boxing Day = 12월 26일.")
f.para("fixture = a match in the list. “Seven fixtures fill Boxing Day.” = seven matches are played on December 26.", 23.5)
f.para("A2: “The first fixture is at 12:30.” fixture는 경기가 잡힌 날짜입니다.", 23.5)
f.para("Try it: fixture / match / game — “Our next fixture is on Sunday.”", 23.5)

f.head("WORDS　B1　blackout", 28)
f.gloss("blackout = 토요일 오후 영국 텔레비전에서 축구 생중계가 없는 것.")
f.para("blackout = a time with no live football on television. “The 3 p.m. matches are under the blackout.”", 23.5)
f.para("B1: “The blackout protects the stadiums.” The word also means a time with no electric light — but in football, it means no live television.", 23.5)
f.para("Try it: “The evening match is not under the blackout.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + 동사 = 미래: 약속, 계획, 앞으로 일어날 일.")
f.para("The days will get longer. The winner will be announced on Christmas Day. The yachts will sail to Hobart. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “The sun will rise at 8:09.” Question: “Will it snow on Christmas Day?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = 일어났던 때; present perfect = 일어났고, 지금도 중요합니다.")
f.para("Wham! were Christmas Number One in 2024. (Past simple — finished, with a date.) The songs have come back. (Present perfect — the news, no date.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The team was named on December 7.” “The team has been named.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + 과거분사. 행위자가 중요하지 않을 때 씁니다.")
f.para("Seven matches are played on Boxing Day. The winner will be announced at lunchtime. The holiday is moved to Monday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play seven matches.” → “Seven matches are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + 과거 단순형, would + 동사. 상상하는 일에 씁니다.")
f.para("If Boxing Day were in summer, the stadiums would be warm. If every match were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("금문장(신문의 문장 그대로) — 외워 두면 이렇게 쓸 수 있습니다.")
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
    f.para(f"—— 이 호의 {src.replace('P', '')}면에서.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("빈칸에 넣으세요: countries / light / episodes / song / Saturday / country / summer / leftovers.")
f.ex("A2", "금문장 빈칸 채우기", "countries", "countries = 나라들",
     "“One day, four ___, four sports.”", instr="빈칸 채우기")
f.ex("B1", "금문장 빈칸 채우기", "light", "light = 어둠의 반대",
     "“The shortest day is not the end of the ___.”", instr="빈칸 채우기")
f.ex("A2", "금문장 빈칸 채우기", "episodes", "episodes = 시리즈의 부분",
     "“Two ___ arrive with Christmas morning.”", instr="빈칸 채우기")
f.ex("B1", "금문장 빈칸 채우기", "song", "song = 가사가 있는 음악",
     "“A Christmas ___ can come back every year.”", instr="빈칸 채우기")
f.ex("B1", "금문장 빈칸 채우기", "Saturday", "Saturday = 12월 26일",
     "“Seven matches. One ___. A full house.”", instr="빈칸 채우기")
f.ex("B2", "금문장 빈칸 채우기", "summer", "summer = 더운 계절",
     "“In December, the same date can mean winter and ___.”", instr="빈칸 채우기")
f.ex("A2", "금문장 빈칸 채우기", "country", "자기 나라",
     "“Young players, far from home, play for their ___.”", instr="빈칸 채우기")
f.ex("A2", "금문장 빈칸 채우기", "leftovers", "leftovers = 저녁 식사에서 남은 음식",
     "“___ for lunch, sport all afternoon.”", instr="빈칸 채우기")
f.head("ERROR CLINIC", 28)
f.ex("A2", "틀린 곳 고치기", "Correct: Seven matches are played on Boxing Day.", "matches에는 are를 씁니다",
     "“Seven matches is played on Boxing Day.” (wrong verb)", instr="고치세요")
f.ex("A2", "틀린 곳 고치기", "Correct: Boxing Day is on Saturday.", "Boxing Day에는 is를 씁니다",
     "“Boxing Day are on Saturday.” (wrong verb)", instr="고치세요")
f.ex("B1", "틀린 곳 고치기", "Correct: The yachts sail to Hobart.", "yachts에는 sail을 씁니다",
     "“The yachts sails to Hobart.” (wrong verb)", instr="고치세요")
f.ex("B2", "틀린 곳 고치기", "Correct: If Boxing Day were in summer, the stadiums would be warm.", "상상하는 일에는 과거 단순형을 씁니다",
     "“If Boxing Day is in summer, the stadiums would be warm.” (wrong tense)", instr="고치세요")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "1772년 조슈아 레이놀즈 경이 그린 새뮤얼 존슨입니다. 존슨은 첫 위대한 영어 사전을 썼고, 이 면은 동사를 정리해 줍니다.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “Seven fixtures fill Boxing Day.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “The blackout protects the stadiums.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If Boxing Day were in summer, the stadiums would be warm.”", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.8은 VOL.9부터 진짜 독자 편지를 약속했습니다. 마감까지 편지가 오지 않았습니다. 이 면은 약속을 열어 둡니다: 편지, 세 문장, 또는 다섯 문장 감상을 편집실로 보내 주세요. 이름과 도시는 주실 때만 실으며, 진짜 편지는 VOL.10부터 이곳에 실립니다.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("이 편지는 모양을 보여 주기 위해 편집자가 쓴 것입니다. 독자의 편지가 아닙니다. 아직 진짜 편지가 오지 않아 이름도 도시도 없습니다.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Boxing Day story with my class. We talked about the numbers together — seven matches, 628 nautical miles, 7 hours 49 minutes of daylight. My question: why is December 26 called Boxing Day? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.10", 25)
v7.para("New Year's Eve on Thursday, December 31, the darts final on Sunday, January 3, the Boxing Day results in full — and your letters. See you in VOL.10.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
