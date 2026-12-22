# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURE", "The Lucerna", "A2 → B1　Two films, one final")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P3-main")
f.title("Two Films, One Final", 32)
f.byline("By The Lucerna newsroom　Reading level: A2 → B1")
f.para("Two of the biggest films of the year open two days apart. Avengers: Doomsday opens in cinemas on Wednesday, December 16. Robert Downey Jr. plays Doctor Doom — and the Fantastic Four and the X-Men share a film with the Avengers for the first time. Dune: Part Three opens on Friday, December 18. Denis Villeneuve adapts Dune Messiah, and previews start on Tuesday, December 15. Two films, two days — and one very busy cinema.")
f.para("On Saturday, December 19, at 6:30 p.m., Strictly Come Dancing had its final, live on BBC One. The Glitterball Trophy was decided by the public vote. The semi-final was on Saturday, December 12 — each couple danced two new routines. The new hosts were Emma Willis, Josh Widdicombe and Johannes Radebe. The Christmas special is on Friday, December 25, at 5:20 p.m.")
f.box("STRICTLY FINAL — THE WINNERS", [
("Tabby Stoecker, the Winter Olympic skeleton champion, and Mark Karmalita, in his first year on the show, won the final on Saturday, December 19. All three couples tied on 118 points with the judges, so the public vote decided. Delta Goodrem with Kai Widdrington and John Nellis with Katya Jones were runners-up.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("The judges were Shirley Ballas, Craig Revel Horwood, Motsi Mabuse and Anton Du Beke. The final is one of the biggest nights in British television — millions watch, and millions vote. The winners lifted the Glitterball Trophy, and the Christmas special follows six days later, on Friday, December 25.")
f.para("And the race is open. The Christmas Number One counting week starts on Friday, December 18. Sales and streams count until Thursday, December 24, at 11:59 p.m. The winner is announced on Christmas Day, Friday, December 25, on BBC Radio 1, from 1 to 3 p.m. — the first Christmas Day reveal since 2020. The race is open — and the songs are already playing.")
f.para("Who is running? Wham!, with “Last Christmas” — Number One in 2023 and 2024, and the bookmakers' favourite again. Olivia Rodrigo, with “take me home (4 christmas)”. Elton John and CMAT, with “Step Into Christmas”. James Blunt, with “Another Year”. Lana Del Rey, with “Calico Christmas”. And Kylie Minogue — last year's winner. This is the 75th Christmas Number One. Who will win? Nobody knows — and the race is still open.")
f.para("A film is not only a story — it is also English practice. Listen for three things: the catchphrase (the line everybody repeats), the joke (why does the room laugh?), and the ending (happy, sad, or open?). After the film, try to tell the story in five English sentences.", 23.5)
f.para("And if you stay at home, the same rule works for a series: one episode, five sentences, in English. The best five-sentence reviews will be printed in VOL.9 — send yours to the newsroom.", 23.5)
f.box("COMING SOON", [
("Dec 16 — Avengers: Doomsday opens in cinemas.", "serif", False, INK, 21.5, 1.4),
("Dec 18 — Dune: Part Three opens; the Christmas Number One counting week starts.", "serif", False, INK, 21.5, 1.4),
("Dec 19 — Tabby Stoecker and Mark Karmalita won the Strictly final.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("a blockbuster = 非常卖座的大片；a preview = 首映前的预映；a race = 争第一的比赛。")
f.head("A　COMPREHENSION", 25)
f.bridge("读第3版文章，选出正确答案。")
f.ex("A2", "选择题", "D", "《复仇者联盟：毁灭日》于12月16日上映",
"“Avengers: Doomsday” opens on... A. Dec 15 · B. Dec 18 · C. Dec 25 · D. Dec 16", size=22)
f.ex("A2", "选择题", "A", "《沙丘3》于12月18日上映",
"“Dune: Part Three” opens on... A. Dec 18 · B. Dec 16 · C. Dec 19", size=22)
f.ex("A2", "选择题", "D", "《舞动奇迹》决赛在12月19日",
"The Strictly final is on... A. Dec 12 · B. Dec 16 · C. Dec 25 · D. Dec 19", size=22)
f.ex("B1", "选择题", "C", "统计周于12月24日结束",
"The Christmas Number One counting week ends... A. Dec 18 · B. Dec 19 · C. Dec 24", size=22)
f.ex("B1", "选择题", "D", "获奖者于12月25日公布",
"The Christmas Number One is announced on... A. Dec 18 · B. Dec 24 · C. Dec 19 · D. Dec 25", size=22)
f.ex("B1", "选择题", "C", "这是第75首圣诞冠军单曲",
"This Christmas Number One is the... A. 70th · B. 74th · C. 75th", size=22)
f.head("B　SENTENCES", 25)
f.bridge("用文章中的词语完成句子。")
f.ex("A2", "完成句子", "opens", "open → opens",
"“Avengers: Doomsday” (open) ___ on December 16.", instr="填空")
f.ex("A2", "完成句子", "plays", "play → plays",
"Robert Downey Jr. ___ Doctor Doom.", instr="填空")
f.ex("B1", "完成句子", "starts", "start → starts",
"The counting week ___ on December 18.", instr="填空")
f.ex("B1", "完成句子", "is", "be → is",
"The winner ___ announced on Christmas Day.", instr="填空")
f.head("C　THE WORDS", 25)
f.match_set("A2", "词语配对",
["a blockbuster", "a preview", "a race", "a catchphrase"],
["a showing before the opening day",
"a very big, very popular film",
"the line everybody repeats",
"a competition to be first"],
["b", "a", "d", "c"],
["大片 b", "预映 a", "比赛 d", "口头禅 c"],
instr="词语配对")
f.head("D　PAST SIMPLE", 25)
f.bridge("用过去时改写（已经发生的事）。")
f.ex("A2", "改写", "Wham! were Number One in 2023 and 2024.", "be → were",
"Wham! (be) Number One in 2023 and 2024. → ___", instr="改写")
f.ex("A2", "改写", "Kylie Minogue won last year.", "win → won",
"Kylie Minogue (win) last year. → ___", instr="改写")
f.ex("B1", "改写", "Denis Villeneuve adapted Dune Messiah.", "adapt → adapted",
"Denis Villeneuve (adapt) Dune Messiah. → ___", instr="改写")
f.ex("B1", "改写", "The previews started on December 15.", "start → started",
"The previews (start) on December 15. → ___", instr="改写")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "rialto.jpg", ix, 200, CW, 470)
cy3 = caption(p, ix, 670, CW, "The Rialto Theatre auditorium in 1923 — rows of seats, waiting for the film to start. This week, the cinemas are full again.",
"Unknown author — public domain, via Wikimedia Commons")
v3 = Flow(p, [(ix, CW)], int(cy3) + 18, 2560, tag="P3-col3")
v3.box("THE CINEMA", [
("Two films open this week: Avengers: Doomsday on Wednesday, Dune: Part Three on Friday. Book early — the first weekend is always busy.", "serif", False, INK, 21.5, 1.42),
])
v3.head("FIVE SENTENCES", 25)
v3.para("After any film or episode, tell the story in five English sentences: who, where, what happened, the surprise, the ending. Five sentences are enough — and they are excellent practice.", 22)
v3.para("Example: “A hero comes home. He meets old friends and a new enemy. He learns a hard truth. He fights — and wins. Then the story starts again.” Now it is your turn.", 22)
v3.bridge("提示：五句话——谁、在哪里、发生了什么、意外、结局。")
v3.end_report()
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "The Lucerna", "LEVEL B1　England must win")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("England Must Win in Adelaide", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("The third Test starts on Thursday, December 17, at Adelaide Oval — and it is the biggest Test of the series. Australia lead 2–0 after eight-wicket wins in Perth and Brisbane. A draw in Adelaide is enough for Australia to keep the Ashes. England must win to keep the series alive. It is not the final Test — two more follow, in Melbourne and Sydney. England must win in Adelaide — or the Ashes stay in Australia.")
f.para("Australia's captain is back. Pat Cummins returns to the side after injury. England have made one change: Josh Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of the series with a knee injury. The Test runs from Thursday, December 17, to Monday, December 21. Fifty thousand fans are expected at Adelaide Oval — and the whole of England will be watching, late at night.")
f.box("THE THIRD TEST — ASHES KEPT", [
("Australia won the third Test by 82 runs and kept the Ashes. England, chasing a record 435, were bowled out for 352 on the final day, Monday, December 21. Alex Carey, who made 106 and 72, was player of the match; Travis Head made 170 in Australia’s second innings. Australia lead the series 3–0, with two Tests still to play.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("There is more good news — from Ireland. On Saturday, December 5, the Republic of Ireland women beat Poland 2–0 — 3–0 on aggregate — to qualify for the 2027 Women's World Cup in Brazil. The players paid tribute to Ciara Mageean, the European champion runner, who died last month, aged 34. On Sunday, December 6, Ireland were drawn in Euro 2028 qualifying Group B — against one of Spain or France, plus North Macedonia and Armenia. And on the same day, Alex Dunne became Ireland's first Formula 2 champion, in Abu Dhabi, after his rival crashed on the first lap.")
f.para("The league does not stop. Matchweek 16 was played from Saturday, December 19, to Monday, December 21. Arsenal lead the table with 37 points after 16 games, six clear of Manchester City on 31, with Brighton third on 30 and Liverpool fourth on 29. The full results are in the box below.")
f.box("MATCHWEEK 16 — SIX CLEAR", [
("Arsenal beat Manchester United 3–2 on Sunday, December 20, and spend Christmas six points clear at the top, on 37 points; United are bottom, on 11. Liverpool beat Tottenham 2–1, Manchester City beat Hull 2–1, and Brighton beat Ipswich 4–0 to go third. On Monday, Aston Villa won 2–0 at Chelsea, with two first-half goals from Alysson, and finished with ten men.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("One more date: the World Darts Championship is under way at Alexandra Palace. Page 5 has the darts — and the 19-year-old who wants to win it for the third time in a row.")
f.box("WHY ADELAIDE?", [
("Adelaide Oval, in South Australia, is one of the great cricket grounds. The third Test is played in daylight, with a red ball — and the first session, in the Adelaide heat, is the hardest time to bat. Five days, one urn, everything to play for.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("the urn = 灰烬杯争夺的小奖杯；a draw = 平局；aggregate = 两场比赛的总比分。")
f.head("A　COMPREHENSION", 25)
f.bridge("读第4版文章，选出正确答案。")
f.ex("B1", "选择题", "B", "第三场测试赛于12月17日开始",
"The third Ashes Test starts on... A. Dec 11 · B. Dec 17 · C. Dec 21", size=22)
f.ex("B1", "选择题", "A", "澳大利亚以2比0领先",
"Australia lead the series... A. 2–0 · B. 3–0 · C. 1–0", size=22)
f.ex("B1", "选择题", "D", "平局足以让澳大利亚保住灰烬杯",
"A draw in Adelaide is enough for... A. England to win · B. a new series · C. nobody · D. Australia to keep the Ashes", size=22)
f.ex("B1", "选择题", "C", "爱尔兰以2比0击败波兰",
"Ireland beat Poland... A. 3–0 · B. 1–0 · C. 2–0", size=22)
f.ex("B1", "选择题", "A", "阿森纳以31分领跑",
"Arsenal lead the table with... A. 31 points · B. 27 points · C. 25 points", size=22)
f.ex("B1", "选择题", "D", "阿森纳于星期日下午4点30分对阵曼联",
"Arsenal play Manchester United at... A. 5:30 p.m. · B. 3 p.m. · C. 7 p.m. · D. 4:30 p.m.", size=22)
f.head("B　SENTENCES", 25)
f.bridge("用文章中的词语完成句子。")
f.ex("B1", "完成句子", "win", "win = 赢下比赛",
"England must ___ to keep the series alive.", instr="填空")
f.ex("B1", "完成句子", "returns", "return → returns",
"Pat Cummins ___ to the side after injury.", instr="填空")
f.ex("B1", "完成句子", "lead", "lead = 领先",
"Arsenal ___ the table with 31 points.", instr="填空")
f.ex("A2", "完成句子", "final", "final = 最后一场比赛",
"The third Test is not the ___ — two more Tests follow.", instr="填空")
f.head("C　THE WORDS", 25)
f.match_set("B1", "词语配对",
["the urn", "a draw", "aggregate", "a rival"],
["a game with no winner",
"the score over two games",
"the small cup the Ashes are played for",
"the person you play against"],
["c", "a", "b", "d"],
["奖杯 c", "平局 a", "总比分 b", "对手 d"],
instr="词语配对")
f.head("D　PAST SIMPLE", 25)
f.bridge("用过去时改写（已经结束的比赛）。")
f.ex("B1", "改写", "Australia won in Perth by eight wickets.", "win → won",
"Australia (win) in Perth by eight wickets. → ___", instr="改写")
f.ex("B1", "改写", "Ireland beat Poland 2–0.", "beat → beat（不规则）",
"Ireland (beat) Poland 2–0. → ___", instr="改写")
f.ex("B1", "改写", "Alex Dunne became Ireland's first Formula 2 champion.", "become → became",
"Alex Dunne (become) Ireland's first Formula 2 champion. → ___", instr="改写")
f.ex("B1", "改写", "His rival crashed on the first lap.", "crash → crashed",
"His rival (crash) on the first lap. → ___", instr="改写")
f.end_report()

# col 3: image + fixtures
ix = COLX[3]
image(p, "ashesurn.jpg", ix, 200, CW, 470)
cy4 = caption(p, ix, 670, CW, "The Ashes urn in the centre of a 1924 newspaper page — “Knights of the Willow”. The urn is small. The series is not.",
"Western Mail, December 18, 1924 — public domain, via Wikimedia Commons")
v4 = Flow(p, [(ix, CW)], int(cy4) + 18, 2560, tag="P4-col3")
v4.box("MATCHWEEK 16", [
("Sat Dec 19: Liverpool 2–1 Tottenham.", "serif", False, INK, 21.5, 1.42),
("Sun Dec 20: Arsenal 3–2 Man Utd.", "serif", False, INK, 21.5, 1.42),
("Table after 16 games: Arsenal 37, Man City 31, Brighton 30.", "serif", False, INK, 21.5, 1.42),
("Mon Dec 21: Chelsea 0–2 Aston Villa.", "serif", False, INK, 21.5, 1.42),
])
v4.head("ONE SCREEN, TWO SCREENS", 25)
v4.para("The modern fan watches one game fully and follows the others on a phone. Try it in English: “The score is 1–0.” “Who scored?” “England are winning!” — short sentences, live English.", 22)
v4.bridge("提示：短句就是鲜活的英语——“The score is 1–0.”“Who scored?”")
v4.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
