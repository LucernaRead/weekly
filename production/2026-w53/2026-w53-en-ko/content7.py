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
f.gloss("countdown = 자정 직전의 마지막 몇 초예요. New Year's Eve = 12월 31일이에요.")
f.para("countdown = 자정 직전의 마지막 몇 초예요. “Ten, nine, eight... the countdown begins.”", 23.5)
f.para("A2: “Four cities count down to midnight.” 카운트다운은 0에서 끝나고, 해가 바뀌어요.", 23.5)
f.para("해 보세요: countdown / midnight / fireworks — “The countdown ends with fireworks.”", 23.5)

f.head("WORDS　B1　resolution", 28)
f.gloss("resolution = 새해를 맞아 자기 자신에게 하는 약속이에요.")
f.para("resolution = 자기 자신과의 약속이에요. “My resolution is to read English every day.”", 23.5)
f.para("B1: “Will you keep your resolution?” keep a resolution은 약속한 것을 하는 거예요. break it은 그만두는 거예요.", 23.5)
f.para("해 보세요: “A small resolution is a good resolution.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + 동사는 미래예요. 약속, 계획, 앞으로 일어날 일이에요.")
f.para("“The fireworks will light the castle. The parade will start at 1 p.m. I will read English every day.” will은 아직 일어나지 않은 일이에요.", 23.5)
f.para("규칙은 will + 동사예요. “In Gisborne on January 1, the sun will rise at 5:46.” 질문은 “Will you keep your resolution?”이에요.", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple은 언제 일어났는지예요. present perfect는 일어났고 지금도 중요하다는 뜻이에요.")
f.para("“On 29 December, the procession walked through the Old Town.” 과거 단순형은 날짜가 있고 끝난 일이에요. “English has changed.” 현재완료는 지금도 중요해요.", 23.5)
f.para("규칙이에요. past simple은 언제 일어났는지, present perfect는 일어났고 지금도 중요하다는 뜻이에요. “The swim began in 1920.” “The swim has run since 1920.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive는 be + 과거분사예요. 행위자가 중요하지 않을 때 써요.")
f.para("“Three matches are played on Tuesday. The list is published in The Gazette. The holiday is moved to Monday.” 수동태는 행위자가 아니라 사물을 먼저 놓아요.", 23.5)
f.para("규칙은 be + 과거분사예요. “They play three matches.” → “Three matches are played.” 행위자가 중요하지 않을 때 수동태를 써요.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional은 if + 과거 단순형, would + 동사예요. 상상하는 일에 써요.")
f.para("“If New Year were in summer everywhere, the swimmers would be warm. If every match were on television, the seats would empty.” if는 이것을 상상하면 저렇게 된다는 뜻이에요.", 23.5)

f.para("해 보세요: “If the parade were in summer, the dancers would be warm.” “If I were in Edinburgh, I would carry a torch.” 상상하는 일도 진짜 영어예요.")
f.head("WORDS　B2　service", 28)
f.gloss("service = 오랜 시간 다른 사람을 위해 하는 일이에요.")
f.para("service = 다른 사람을 위한 일이에요. “Twenty years of service”는 서훈 명단을 네 단어로 말해요. 이 단어는 가게나 식당의 도움도 뜻하지만, 6면에서는 공개적으로 감사받는 작은 일의 삶을 뜻해요.", 23.5)
f.para("해 보세요: “Her service to the town lasted thirty years.” 중요한 것은 기간이에요. service는 순간이 아니라 해로 재요.", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("금문장은 이 신문 자체의 문장이에요. 외워 두면 이렇게 쓸 수 있어요.")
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
    f.para(f"—— 이 호의 {src.replace('P', '')}면에서 가져왔어요.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("다음 단어로 빈칸을 채워 보세요: midnights / page / fire / rounds / year / code / times / capitals.")
f.ex("A2", "금문장 빈칸 채우기", "midnights", "midnights = 밤 12시예요",
     "“One night, four ___.”", instr="빈칸 채우기")
f.ex("B1", "금문장 빈칸 채우기", "page", "page = 종이의 한 면이에요",
     "“A new year, a clean ___.”", instr="빈칸 채우기")
f.ex("A2", "금문장 빈칸 채우기", "fire", "fire = 불꽃과 빛이에요",
     "“Four days of ___, then the light comes back.”", instr="빈칸 채우기")
f.ex("B1", "금문장 빈칸 채우기", "rounds", "rounds = 경기들의 묶음이에요",
     "“Three ___ in six days.”", instr="빈칸 채우기")
f.ex("B1", "금문장 빈칸 채우기", "year", "year = 열두 달이에요",
     "“The ___ turns, and all of them start again.”", instr="빈칸 채우기")
f.ex("B2", "금문장 빈칸 채우기", "code", "code = 뜻이 있는 글자들이에요",
     "“The ___ is not hard. The country is in the details.”", instr="빈칸 채우기")
f.ex("A2", "금문장 빈칸 채우기", "times", "times = 네 번의 자정이에요",
     "“Happy New Year — four ___.”", instr="빈칸 채우기")
f.ex("A2", "금문장 빈칸 채우기", "capitals", "capitals = 주요 도시들이에요",
     "“Two ___, two ways to say the same thing.”", instr="빈칸 채우기")
f.head("ERROR CLINIC", 28)
f.ex("A2", "틀린 곳 고치기", "Correct: Three matches are played on Tuesday.", "matches에는 are를 써요",
     "“Three matches is played on Tuesday.” (wrong verb)", instr="고치세요")
f.ex("A2", "틀린 곳 고치기", "Correct: New Year's Eve is on Thursday.", "New Year's Eve에는 is를 써요",
     "“New Year's Eve are on Thursday.” (wrong verb)", instr="고치세요")
f.ex("B1", "틀린 곳 고치기", "Correct: The fireworks light the castle.", "fireworks에는 light를 써요",
     "“The fireworks lights the castle.” (wrong verb)", instr="고치세요")
f.ex("B2", "틀린 곳 고치기", "Correct: If New Year were in summer, the swimmers would be warm.", "상상하는 일에는 과거 단순형을 써요",
     "“If New Year is in summer, the swimmers would be warm.” (wrong tense)", instr="고치세요")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "1772년쯤 조슈아 레이놀즈 경이 그린 새뮤얼 존슨이에요. 존슨은 첫 번째 위대한 영어 사전을 썼고, 이 면은 동사를 정리해 줘요.",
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
v7.para("VOL.9는 VOL.10부터 진짜 독자 편지를 약속했어요. 마감까지 편지가 도착하지 않았어요. 이 면은 약속을 열어 둬요. 편지나 세 문장, 다섯 문장 감상을 편집실로 보내 주세요. 진짜 편지는 이름과 도시를 주실 때만 함께 실어 VOL.11부터 여기에 나와요.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("이 편지는 모양을 보여 주기 위해 편집자가 쓴 거예요. 독자의 편지가 아니에요. 아직 진짜 편지가 오지 않아 이름도 도시도 없어요.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the four midnights story with my class. We talked about the numbers together — four cities, 31 days, 60 hours of rest. My question: why is January 2 a holiday in Scotland? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.11", 25)
v7.para("The Sydney Pink Test from Monday, January 4, the World Junior medal games on Tuesday, January 5, the darts final result — and your letters. See you in VOL.11.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
