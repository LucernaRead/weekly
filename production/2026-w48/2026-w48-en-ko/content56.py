# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("YOUTH　청년", "The Lucerna", "LEVEL B1　Into the jungle　정글로")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P5-main")
f.title("Into the Jungle: Eleven Campmates, Three Weeks", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("On Monday, November 16, at 9 p.m., eleven famous faces walk into the Australian jungle. “I'm a Celebrity... Get Me Out of Here!” is back on ITV1 — and it will be on every night for about three weeks. Ant and Dec are back too, live from the camp near Murwillumbah in New South Wales.")
f.para("Who is in the camp? Wayne Rooney, the former England captain, leads the line-up. Joanna Page, who plays Stacey in “Gavin & Stacey”, is there. So is Ade Adepitan, the Paralympic medallist and television presenter — the first wheelchair user ever to take part in the show. ITV has changed the camp for him: the paths and the trials are built so a wheelchair can use them.")
f.para("The other eight are AJ Odudu, the Big Brother presenter; Ricky Wilson, the Kaiser Chiefs singer; Sharky, the YouTuber from the Beta Squad; Chloe Burrows, from Love Island; Claire Sweeney, the actress; Jack Skipper, the comedian; Leomie Anderson, the model; and Mariella Frostrup, the broadcaster. Eleven campmates — and more may arrive later. Late arrivals are a tradition on this show.")
f.para("What do they do in the jungle? They live together, cook together, and take Bushtucker Trials — the challenges that win food for the camp. Each star is a meal: win ten stars, and the camp eats ten meals. The public votes, and the last one standing is the King or Queen of the Jungle.")
f.para("In the jungle, a star is a meal. That is the sentence to remember — and the reason the trials matter. A star is not a prize for the wall. It is dinner.")
f.para("Why does Britain watch? Because the jungle is honest television: famous people, no make-up, no phones, and rice and beans for dinner. And because the launch is a national moment: the show usually starts on a Sunday, but this year it starts on a Monday — because England played Spain in the Nations League on Sunday, November 15.")
f.box("THE CAMP IN NUMBERS　캠프", [
    ("11 — campmates on the first night. 3 — weeks in the jungle, about. 1 — first wheelchair user in the show's history.", "serif", False, INK, 21.5, 1.4),
], tsize=20.5)
f.para("If you want to practise jungle English, try this: watch one trial, and say what happened in three English sentences. “He ate the bug. He won five stars. The camp eats tonight.” Three sentences — and a whole evening of practice.", 23.5)
f.gloss("a campmate = 캠프 친구 · a trial = 도전 과제 · a star = 별（= 밥 한 끼） · the public = 시청자")
f.head("A　COMPREHENSION", 25)
f.bridge("5면 기사를 읽고 정답을 고르세요.")
f.ex("B1", "객관식", "B", "정글 프로그램, 11월 16일 밤 9시",
     "“I'm a Celebrity” starts on... A. Sun, Nov 15 · B. Mon, Nov 16, 9 p.m. · C. Fri, Nov 20", size=22)
f.ex("B1", "객관식", "A", "최초의 휠체어 참가자는 아데 아데피탄",
     "The first wheelchair user in the show is... A. Ade Adepitan · B. Wayne Rooney · C. Ricky Wilson", size=22)
f.ex("B1", "객관식", "C", "캠프는 뉴사우스웨일스주에 있다",
     "The camp is near... A. Sydney · B. Perth · C. Murwillumbah, New South Wales", size=22)
f.ex("B1", "객관식", "B", "첫날 밤 참가자는 11명",
     "How many campmates on the first night? A. 8 · B. 11 · C. 12", size=22)
f.ex("B1", "객관식", "A", "별 하나 = 밥 한 끼",
     "A star in a trial means... A. one meal for the camp · B. one vote · C. one night", size=22)
f.ex("B1", "객관식", "C", "잉글랜드 경기 때문에 하루 늦어짐",
     "The show starts a day late because... A. of the rain · B. of the film · C. England played Spain on Sunday", size=22)
f.head("B　SENTENCES", 25)
f.bridge("주어진 단어로 문장을 완성하세요.")
f.ex("B1", "문장 완성", "jungle", "jungle = 정글",
     "Eleven famous faces walk into the ___.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "stars", "star = 별",
     "Win ten ___, and the camp eats ten meals.", instr="빈칸 채우기")
f.ex("A2", "문장 완성", "vote", "vote = 투표",
     "The public ___ for the King or Queen of the Jungle.", instr="빈칸 채우기")
f.ex("A2", "문장 완성", "arrive", "arrive = 도착",
     "More campmates may ___ later.", instr="빈칸 채우기")
f.head("C　THE WORDS", 25)
f.match_set("B1", "단어 짝짓기",
            ["a campmate", "a trial", "a star", "the public"],
            ["the people who watch and vote",
             "a person who lives with you in the jungle camp",
             "a challenge that wins food",
             "one meal, won in a trial"],
            ["b", "c", "d", "a"],
            ["campmate=캠프 친구 b", "trial=도전 과제 c", "star=별 d", "public=시청자 a"],
            instr="단어와 뜻 짝짓기")
f.head("D　PRESENT CONTINUOUS", 25)
f.bridge("현재진행형으로 바꿔 쓰세요(지금 일어나는 일).")
f.ex("B1", "문장 바꾸기", "The campmates are living in the jungle.", "live → are living",
     "The campmates (live) in the jungle. → ___", instr="바꿔 쓰기")
f.ex("B1", "문장 바꾸기", "Ant and Dec are presenting the show.", "present → are presenting",
     "Ant and Dec (present) the show. → ___", instr="바꿔 쓰기")
f.ex("B1", "문장 바꾸기", "The public is voting every night.", "vote → is voting",
     "The public (vote) every night. → ___", instr="바꿔 쓰기")
f.ex("B1", "문장 바꾸기", "They are cooking rice for the camp.", "cook → are cooking",
     "They (cook) rice for the camp. → ___", instr="바꿔 쓰기")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "tiger.jpg", ix, 200, CW, 470)
cy5 = caption(p, ix, 670, CW, "A tiger in a painted jungle: Henri Rousseau's “Surprised!” (1891). The real jungle is on television every night — and the campmates are in it.",
              "Henri Rousseau — public domain, via Wikimedia Commons")
v5 = Flow(p, [(ix, CW)], int(cy5) + 18, 2560, tag="P5-col3")
v5.box("SPEAK UP IN THE JUNGLE　정글", [
    ("“I'm a Celebrity — get me out of here!” “Ten stars!” “The camp eats tonight!” — three sentences for three weeks. Learn them, and Monday night in English is yours.", "serif", False, INK, 21.5, 1.42),
], tsize=20.5)
v5.head("THE TRIALS", 25)
v5.para("A trial is a test: eat it, hold it, find it. The stars are counted in public, and the camp watches every one. The worst trial is the one with no stars at all.", 22)
v5.bridge("도전｜먹기, 들기, 찾기——별은 모두 앞에서 세고, 캠프 모두가 지켜본다。")
v5.head("AFTER THE JUNGLE", 25)
v5.para("After three weeks, one campmate is crowned King or Queen of the Jungle. The others go home — to showers, to phones, and to real food. The jungle stays in Australia. The stories come home with them.", 22)
v5.end_report()
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("DEEP READ　시사 심층", "The Lucerna", "LEVEL B2　The Budget　예산안")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P6-main")
f.title("The Budget and Your Winter Bills", 32)
f.byline("By The Lucerna newsroom　Reading level: B2")
f.para("On Wednesday, October 28, the Chancellor of the Exchequer, John Healey, stood up in the House of Commons and read the Budget. It was his first Budget — and the first Budget of the new Prime Minister, Andy Burnham. The slogan was “Breathing Space now, Hope for the Future”. In plain English: help now, hope later.")
f.para("What is a budget? It is the government's plan for the year: how much money it will take in tax, and how much it will spend. A budget is a plan, not a present. The money has to come from somewhere — and this Budget says it will not come from higher taxes on working people. That promise was in the government's 2024 manifesto, and the Chancellor says he will keep it.")
f.para("So what changes for you? Three things this winter. First, £100 for energy: households in Council Tax bands A to D in England get a £100 Household Energy Payment this winter. Second, the 5p cut in fuel duty — the tax on petrol and diesel — runs until July 2027. Third, the VAT cut on electricity at home runs until July 2027 too. A hundred pounds does not buy a winter — but it buys a warmer one.")
f.para("What else? The Budget also raises money in other places: a temporary 3% rise in the tax on the profits of banks and building societies, for fifteen months from January 2027. And the Finance Bill — the law that turns the Budget into rules — was introduced in Parliament on November 3.")
f.para("What happens next? The Budget is not one day. The Welsh Government publishes its draft budget on November 17. The Scottish Parliament sets its tax rates on December 3. Parliament debates the Finance Bill, line by line. And the help arrives in the winter — when the bills arrive too.")
f.para("A note on numbers in this issue: this paper prints the Budget of October 28, and says so. The numbers are the ones the Chancellor read to the House of Commons. When the Finance Bill becomes law, VOL.6 will report what changed.")
f.box("A PRACTICE BILL　연습용 청구서", [
    ("Your winter bill: electricity £120 a month · gas £90 a month. The £100 payment covers most of one month of electricity. The numbers are practice numbers — they teach how to read a bill, not what you will pay.", "serif", False, INK, 21.5, 1.4),
])
f.para("This issue went to press on Monday, November 16, 2026. The Welsh draft budget comes out on Tuesday, November 17 — one day after press time. VOL.6 will carry the Welsh numbers.", 23.5)
f.gloss("a budget = 예산 · a manifesto = 선거 공약 · fuel duty = 연료세 · a bill = 청구서；법안。")
# practice chart
f.head("READ THE CHART　도표 읽기", 25)
f.para("How big was the help? The chart is the Budget of October 28 — not a prediction.", 22)
for lab in ["Budget day: Wednesday, October 28, 2026",
            "Energy payment: £100, Council Tax bands A–D, England",
            "Fuel duty cut: 5p a litre, until July 2027",
            "VAT cut on home electricity: until July 2027",
            "Bank tax rise: 3%, fifteen months from January 2027",
            "Next dates: Wales November 17 · Scotland December 3"]:
    f.para(lab, 22, "serif", True, OLIVE, 1.3, 2)
f.head("A　CHART READING", 25)
f.bridge("위의 예산 도표를 읽고 정답을 고르세요。")
f.ex("B2", "그래프 읽기", "B", "예산안은 10월 28일",
     "The Budget was read on... A. Nov 16 · B. Wed, Oct 28 · C. Dec 3", size=22)
f.ex("B2", "그래프 읽기", "A", "에너지 지원 100파운드",
     "The energy payment is... A. £100 · B. £5 · C. £1,000", size=22)
f.ex("B2", "그래프 읽기", "C", "연료세 인하는 2027년 7월까지",
     "The fuel duty cut runs until... A. Nov 2026 · B. Jan 2027 · C. July 2027", size=22)
f.ex("B2", "그래프 읽기", "B", "은행 추가 과세는 15개월",
     "The bank tax rise lasts... A. 3 months · B. 15 months · C. 3 years", size=22)
f.ex("B2", "그래프 읽기", "A", "웨일스 예산안 초안은 11월 17일",
     "Wales publishes its draft budget on... A. November 17 · B. November 3 · C. December 3", size=22)
f.ex("B2", "그래프 읽기", "C", "스코틀랜드 세율은 12월 3일",
     "Scotland sets its tax rates on... A. Nov 17 · B. Oct 28 · C. Dec 3", size=22)
f.head("B　COMPREHENSION", 25)
f.bridge("6면 기사를 읽고 정답을 고르세요.")
f.ex("B2", "객관식", "B", "예산은 1년 계획이다",
     "A budget is... A. a present · B. a plan for the year · C. a bank", size=22)
f.ex("B2", "객관식", "A", "일하는 사람의 세금은 오르지 않는다",
     "The Chancellor says taxes on working people will... A. not rise · B. rise a lot · C. fall to zero", size=22)
f.ex("B2", "객관식", "C", "지원은 잉글랜드 A–D 밴드만",
     "The £100 payment is for... A. shops · B. every home in the UK · C. homes in bands A–D in England", size=22)
f.ex("B2", "객관식", "B", "재정 법안은 11월 3일에 제출됐다",
     "The Finance Bill was introduced on... A. Oct 28 · B. Nov 3 · C. Dec 3", size=22)
f.ex("B2", "객관식", "A", "슬로건: 지금은 숨 돌리기, 미래는 희망",
     "The Budget's slogan is... A. “Breathing Space now, Hope for the Future” · B. “Black November” · C. “Don't give up on giving”", size=22)
f.ex("B2", "객관식", "C", "VOL.6에서 법안이 된 뒤의 변화",
     "What will VOL.6 report? A. the 2024 sales · B. the jungle final · C. what changed when the Bill becomes law", size=22)
f.head("C　SENTENCES", 25)
f.bridge("주어진 단어로 문장을 완성하세요.")
f.ex("B2", "문장 완성", "budget", "budget = 예산",
     "The ___ is the government's plan for the year.", instr="빈칸 채우기")
f.ex("B2", "문장 완성", "keep", "keep = 지키다",
     "The Chancellor says he will ___ his promise.", instr="빈칸 채우기")
f.ex("B2", "문장 완성", "until", "until = ~까지",
     "The fuel duty cut runs ___ July 2027.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "debates", "debate 3인칭 단수는 debates",
     "Parliament ___ the Finance Bill, line by line.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "arrives", "arrive 3인칭 단수는 arrives",
     "The help ___ in the winter.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "raises", "raise 3인칭 단수는 raises",
     "The Budget ___ money from the banks.", instr="빈칸 채우기")
f.end_report()

# col 3: terms box (no photo on this page; the chart carries it)
ix = COLX[3]
v6 = Flow(p, [(ix, CW)], 200, 2560, tag="P6-col3")
v6.box("THREE WINTER HELPS　겨울 지원", [
    ("£100 energy payment · 5p fuel duty cut · VAT cut on home electricity. All three run this winter.", "serif", False, INK, 21.5, 1.42),
], tsize=19)
v6.head("A PLAN, NOT A PRESENT", 25)
v6.para("A budget is a plan, not a present. Learn the plan, and the winter makes sense.", 22)
v6.bridge("계획은 선물이 아니다｜예산은 계획이지 선물이 아니다——계획을 알면 겨울이 보인다。")
v6.head("WHO PAYS?", 25)
v6.para("Every budget has two sides: who gets help, and who pays. This Budget helps homes with their bills — and asks the banks to pay a little more, for fifteen months.", 22)
v6.bridge("누가 도움을 받고, 누가 내는가｜모든 예산에는 두 면이 있다: 누가 도움을 받고, 누가 내는가。")
v6.end_report()
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
