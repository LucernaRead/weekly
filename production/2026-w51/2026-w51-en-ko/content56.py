# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("YOUTH", "The Lucerna", "LEVEL B1　A year without social media")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P5-main")
f.title("A Year Without Social Media — and the Biggest Game Ever", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("One year ago, Australia did something no country had done before: it banned social media for children under 16. The first anniversary is on Thursday, December 10. On Sunday, December 6, Meta, the company behind Facebook and Instagram, said it has removed 1,536,000 accounts that it assessed as belonging to Australians under 16 — 1,059,000 on Instagram and 477,000 on Facebook. That is more than double the 750,000 it reported at the end of June.")
f.para("But the numbers count accounts, not children — one child can hold several accounts. And the ban has not stopped young people from going online. A survey by the eSafety Commissioner in July found that 81% of under-16s were still using at least one age-restricted platform in March 2026 — down from 86% before the ban. The government has proposed doubling the maximum fine for companies that do not comply — to A$99 million. A ban can close an account. It cannot close a phone.")
f.para("And the biggest game ever is still selling. Grand Theft Auto VI launched on Thursday, November 19, on PlayStation 5 and Xbox. Take-Two, the publisher, announced 32.5 million units sold before release — a record — and $3.79 billion in day-one sales: the biggest entertainment launch in history, beating any film, book or album. The game scored 99 on Metacritic. One research firm estimated about 53 million copies and $4.7 billion in the first week.")
f.para("The game is everywhere — even the police are joining in. Police forces in Canada have posted videos in the style of the game, and its world, Leonida, is all over social media. Weeks after launch, the jokes have not stopped.")
f.para("The darts are under way. The World Darts Championship started on Friday, December 11, at Alexandra Palace in London — in the Great Hall for the first time, with a record of about 180,000 fans expected. The champion takes £1 million, from a total prize fund of £5 million. Defending champion Luke Littler opened the first night against Christian Kist. Round 1 ends on Saturday, December 19; round 2 starts on Sunday, December 20.")
f.box("THE BAN IN NUMBERS", [
("1,536,000 — accounts removed. 81% — of under-16s still on at least one platform. A$99m — the proposed maximum fine.", "serif", False, INK, 21.5, 1.4),
])
f.para("If you want to practise darts English, try this: watch one match, and say what happened in three English sentences. “He hit the treble 20. He needs 32 to finish. He wins!” Three sentences — and a whole evening of practice.", 23.5)
f.gloss("a ban = 무언가를 막는 규칙; an account = 웹사이트의 내 페이지; to comply = 규칙을 따르다.")
f.head("A　COMPREHENSION", 25)
f.bridge("5쪽 기사를 읽고 정답을 고르세요.")
f.ex("B1", "객관식", "A", "금지 1주년은 12월 10일",
"The under-16 ban anniversary is on... A. Thu, Dec 10 · B. Sun, Dec 6 · C. Fri, Dec 18", size=22)
f.ex("B1", "객관식", "D", "메타가 1,536,000개의 계정을 삭제했습니다",
"Meta removed... A. 750,000 accounts · B. 477,000 accounts · C. 1,059,000 accounts · D. 1,536,000 accounts", size=22)
f.ex("B1", "객관식", "B", "16세 미만의 81%가 여전히 플랫폼을 씁니다",
"Under-16s still using a platform: ... A. 86% · B. 81% · C. 99%", size=22)
f.ex("B1", "객관식", "C", "GTA VI가 11월 19일에 출시됐습니다",
"“GTA VI” launched on... A. Dec 11 · B. Nov 6 · C. Nov 19", size=22)
f.ex("B1", "객관식", "A", "첫날 매출은 37억 9천만 달러",
"Day-one sales were... A. $3.79 billion · B. $4.7 billion · C. $99 million", size=22)
f.ex("B1", "객관식", "D", "다트 챔피언은 100만 파운드를 받습니다",
"The darts champion takes... A. £5 million · B. 180,000 fans · C. £6 million · D. £1 million", size=22)
f.head("B　SENTENCES", 25)
f.bridge("기사에서 가져온 단어로 문장을 완성하세요.")
f.ex("B1", "문장 완성", "banned", "ban → banned",
"Australia ___ social media for children under 16.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "accounts", "account = 웹사이트의 내 페이지",
"Meta removed 1,536,000 ___.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "launched", "launch → launched",
"“GTA VI” ___ on November 19.", instr="빈칸 채우기")
f.ex("A2", "문장 완성", "phone", "phone = 주머니 속의 물건",
"A ban can close an account. It cannot close a ___.", instr="빈칸 채우기")
f.head("C　THE WORDS", 25)
f.match_set("B1", "단어 연결하기",
["a ban", "an account", "to comply", "a treble"],
["three times the number on the board",
"your page on a website",
"a rule that stops something",
"to follow the rule"],
["c", "b", "d", "a"],
["금지 c", "계정 b", "준수하다 d", "트리플 a"],
instr="단어 연결하기")
f.head("D　PRESENT CONTINUOUS", 25)
f.bridge("현재 진행형으로 다시 쓰세요(지금 일어나고 있는 일).")
f.ex("B1", "다시 쓰기", "The fans are watching at Alexandra Palace.", "watch → are watching",
"The fans (watch) at Alexandra Palace. → ___", instr="다시 쓰기")
f.ex("B1", "다시 쓰기", "Littler is defending his title.", "defend → is defending",
"Littler (defend) his title. → ___", instr="다시 쓰기")
f.ex("B1", "다시 쓰기", "Young people are going online.", "go → are going",
"Young people (go) online. → ___", instr="다시 쓰기")
f.ex("B1", "다시 쓰기", "The government is proposing a bigger fine.", "propose → is proposing",
"The government (propose) a bigger fine. → ___", instr="다시 쓰기")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "allypally.jpg", ix, 200, CW, 470)
cy5 = caption(p, ix, 670, CW, "Alexandra Palace in London — “Ally Pally”. The darts move into the Great Hall this year, with about 180,000 fans expected.",
"Mark Crombie — public domain, via Wikimedia Commons")
v5 = Flow(p, [(ix, CW)], int(cy5) + 18, 2560, tag="P5-col3")
v5.box("SPEAK UP AT ALLY PALLY", [
("“One hundred and eighty!” — the crowd shouts it every time. Learn three sentences: “Game on!” “He needs 32.” “He wins!” Friday night in English starts here.", "serif", False, INK, 21.5, 1.42),
])
v5.head("THE TREBLE", 25)
v5.para("A treble is three times the number. Treble 20 is 60 — the biggest score with one dart. Three treble 20s make 180. The last darts are the checkout — the darts that win the game.", 22)
v5.bridge("참고: treble 20 = 60점; treble 20 세 번 = 180점, 완벽한 차례.")
v5.head("AFTER THE DARTS", 25)
v5.para("After the final on January 3, one player lifts the trophy and takes £1 million. The others go home — to practice, to rest, and to next year. Ally Pally stays in London. The darts come back every December.", 22)
v5.end_report()
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("DEEP READ", "The Lucerna", "LEVEL B2　Fourteen million names")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P6-main")
f.title("Fourteen Million Names", 32)
f.byline("By The Lucerna newsroom　Reading level: B2")
f.para("How much is your name worth? On Friday, December 4, Woolworths, Australia's biggest supermarket group, said hackers had accessed a customer database holding about 14 million records — names, dates of birth, addresses, emails, phone numbers and Everyday Rewards card numbers. It may be the biggest data breach in Australian history. Fourteen million names. One database. No passwords.")
f.para("What was not taken? Woolworths says no credit-card details, no bank details, no passwords and no government ID numbers. Customers in New Zealand are not affected. The Everyday Rewards app and website were taken offline. But a seller on the dark web claims to hold 10.3 million records and is offering them for sale — a sample was published on December 7, and Woolworths has not verified it.")
f.para("On Thursday, December 17, at 12 noon, the Bank of England announced its last decision of 2026. Bank Rate was 4% — raised from 3.75% on November 5, by 8 votes to 1, the first rise in more than three years. The markets leaned towards a second rise, to 4.25%. But 64 of the 65 economists in a Reuters poll expected the Bank to hold until February. November's inflation figures came out on Wednesday, December 16, the day before. A rate rise is not only a number. It is a mortgage.")
f.box("THE BANK — THE DECISION", [
("On Thursday, December 17, the Bank of England kept Bank Rate at 4%. The Monetary Policy Committee voted 5–4, with four members preferring a rise to 4.25%; the Bank said a further increase as soon as February is possible.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("The bills are still coming. From January 1, 2027, the energy price cap rises by 26%: the typical household bill goes from £1,723 a year to £2,166 — £443 more. The Government will pay £100 to about 20 million households in England, from January 4. Citizens Advice says £100 covers less than two weeks of winter energy use for most households. VOL.8 is the last edition before households feel it.")
f.para("One more number from the year's business news. Warren Buffett, the chairman emeritus of Berkshire Hathaway and the “Oracle of Omaha”, died peacefully on Tuesday, December 1, aged 96. He built Berkshire from a struggling textile mill into a company worth about $1 trillion. Buffett had stepped down as chief executive at the end of 2025 — his successor, Greg Abel, is from Edmonton, in Canada — and as chairman in September 2026. His fortune, about $150–160 billion, will go to charitable foundations — not to his children.")
f.para("A note on numbers: this paper prints the figures as they were published in December 2026. VOL.9 will carry what changed.")
f.para("This issue went to press on Monday, December 7, 2026.", 23.5)
f.gloss("a breach = 컴퓨터 시스템 침입; a database = 정보 저장소; the dark web = 인터넷의 숨겨진 부분.")
# practice chart
f.head("READ THE CHART", 25)
f.para("How big was the breach? The chart is the published figures of December 2026 — not a prediction.", 22)
for lab in ["Everyday Rewards records: about 14 million",
    "Dark-web seller's claim: 10.3 million records (unverified)",
    "Bank Rate now: 4% (raised from 3.75% on November 5)",
    "Markets: about 75% chance of a rise to 4.25% on December 17",
    "Economists: 64 of 65 expect a hold until February",
    "Energy bill from January: £2,166 a year, up 26% (£443 more)",
    "Government payment: £100, one-off, from January 4"]:
    f.para(lab, 22, "serif", True, OLIVE, 1.3, 2)
f.head("A　CHART READING", 25)
f.bridge("위 12월 차트를 읽고 정답을 고르세요.")
f.ex("B2", "차트 읽기", "D", "유출된 기록은 약 1,400만 건",
"The breach took about... A. 1.5 million records · B. 750,000 records · C. 10.3 million records · D. 14 million records", size=22)
f.ex("B2", "차트 읽기", "B", "기준금리는 4%",
"Bank Rate is now... A. 3.75% · B. 4% · C. 4.25%", size=22)
f.ex("B2", "차트 읽기", "C", "시장은 인상 가능성을 약 75%로 봅니다",
"Markets put about... A. 25% · B. 64% · C. 75% on a December rise", size=22)
f.ex("B2", "차트 읽기", "D", "65명 중 64명의 경제학자가 동결을 예상합니다",
"Economists expecting a hold: ... A. 65 of 65 · B. 1 of 65 · C. 75 of 100 · D. 64 of 65", size=22)
f.ex("B2", "차트 읽기", "A", "1월부터 에너지 요금은 2,166파운드",
"The energy bill from January is... A. £2,166 · B. £1,723 · C. £443", size=22)
f.ex("B2", "차트 읽기", "D", "정부 지원금은 100파운드",
"The government payment is... A. £2,166 · B. £443 · C. £1,723 · D. £100", size=22)
f.head("B　COMPREHENSION", 25)
f.bridge("6쪽 기사를 읽고 정답을 고르세요.")
f.ex("B2", "객관식", "A", "이번 유출은 호주 역사상 최대일 수 있습니다",
"The breach may be... A. the biggest in Australian history · B. the first ever · C. a small one", size=22)
f.ex("B2", "객관식", "B", "뉴질랜드 고객은 영향이 없습니다",
"Customers in New Zealand are... A. affected · B. not affected · C. not mentioned", size=22)
f.ex("B2", "객관식", "C", "영란은행은 12월 17일 정오에 결정합니다",
"The Bank of England decides on... A. Dec 16 · B. Dec 4 · C. Dec 17, at noon", size=22)
f.ex("B2", "객관식", "B", "버핏은 12월 1일 96세로 세상을 떠났습니다",
"Warren Buffett died on... A. Nov 5 · B. Dec 1 · C. Dec 17", size=22)
f.ex("B2", "객관식", "B", "버핏의 후계자는 그레그 에이블",
"Buffett's successor is... A. Howard Buffett · B. Greg Abel · C. Sheikh Mansour", size=22)
f.ex("B2", "객관식", "A", "VOL.9에는 마감 뒤에 바뀐 내용이 실립니다",
"What will VOL.9 carry? A. what changed after press time · B. the 2024 news · C. the 2023 news", size=22)
f.head("C　SENTENCES", 25)
f.bridge("기사에서 가져온 단어로 문장을 완성하세요.")
f.ex("B2", "문장 완성", "accessed", "access → accessed",
"Hackers ___ a customer database holding about 14 million records.", instr="빈칸 채우기")
f.ex("B2", "문장 완성", "verified", "verify → verified",
"Woolworths has not ___ the seller's claim.", instr="빈칸 채우기")
f.ex("B2", "문장 완성", "rises", "rise → rises",
"The energy price cap ___ by 26% from January 1.", instr="빈칸 채우기")
f.ex("B2", "문장 완성", "covers", "cover → covers",
"£100 ___ less than two weeks of winter energy use.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "died", "die → died",
"Warren Buffett ___ on December 1, aged 96.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "built", "build → built",
"He ___ Berkshire from a struggling textile mill.", instr="빈칸 채우기")
f.end_report()

# col 3: terms box (no photo on this page; the chart carries it)
ix = COLX[3]
v6 = Flow(p, [(ix, CW)], 200, 2560, tag="P6-col3")
v6.box("WHAT TO DO AFTER A BREACH", [
("Change your password. Turn on two-factor authentication. Watch your accounts for strange messages. A breach takes your details — it does not take your money, unless you let it.", "serif", False, INK, 21.5, 1.4),
])
v6.box("THREE DECEMBER NUMBERS", [
("14 million records · 4% Bank Rate · £2,166 energy bill. Three numbers, one December.", "serif", False, INK, 21.5, 1.42),
])
v6.head("A NAME IS A NUMBER", 25)
v6.para("A name is a number — until somebody steals it. Learn the numbers, and the breach makes sense.", 22)
v6.bridge("참고: 이름은 숫자입니다 — 누군가 훔치기 전까지는.")
v6.head("WHAT IS THE BANK RATE?", 25)
v6.para("Bank Rate is the Bank of England's main interest rate. It sets the price of borrowing money — for mortgages, loans and savings. When it rises, borrowing costs more.", 22)
v6.bridge("참고: 금리는 가격입니다 — 돈을 빌리는 가격.")
v6.end_report()
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
