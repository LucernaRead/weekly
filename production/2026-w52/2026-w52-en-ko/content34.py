# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3　CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURE", "The Lucerna", "A2 → B1　Songs and Harry Potter")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P3-main")
f.title("A Song for Christmas, a Boy Wizard for Breakfast", 32)
f.byline("By The Lucerna newsroom　Reading level: A2 → B1")
f.para("Christmas Day, Friday, December 25, begins with a boy wizard. Two episodes of the new Harry Potter series arrive at 8 a.m. in London. The eight-episode first season tells the story of the first book, Harry Potter and the Philosopher's Stone, with Dominic McLaughlin as Harry, Arabella Stanton as Hermione and Alastair Stout as Ron. Two episodes arrive with Christmas morning.")
f.para("At lunchtime comes the song. The 75th Official Christmas Number One is announced on BBC Radio 1 from 1 to 3 p.m. — on Christmas Day itself, for the first time since 2020. Sales and streams count from Friday, December 18, to 11:59 p.m. on Thursday, December 24. A Christmas song can come back every year.")
f.box("NUMBER ONE — THE WINNER", [
("The winner was announced on Friday, December 25, from 1 to 3 p.m.: “Last Christmas” by Wham!, Christmas Number One for the third time — after 2023 and 2024, a record for one recording.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("Each contender wants the same prize. Who is running? Wham!, with “Last Christmas” — Christmas Number One in 2023 and 2024, and back at Number One in mid-December. Elton John and CMAT sing “Step Into Christmas”. Mariah Carey sings “All I Want for Christmas Is You” — a song that has never been Christmas Number One. Sam Fender sings the John Lewis advert song. And Kylie Minogue won last year.")
f.para("At 3 p.m., the King speaks. The King's Speech is on television at three o'clock, and then the family programmes begin: Strictly Come Dancing has its Christmas special at 5:20 p.m., and Call the Midwife is on in the evening, with more episodes on December 26 and 27. The pantomimes are busy too — at the London Palladium, Cinderella runs until January 10.")
f.para("A series is English practice, like a film. Listen for three things: the catchphrase (the line everybody repeats), the joke, and the ending. After the episode, tell the story in five English sentences: who, where, what happened, the surprise, the ending.", 23.5)
f.para("The best five-sentence reviews will be printed in VOL.10 — send yours to the newsroom. And if you sing along to the Christmas songs, sing in English: the words come back every year, and so does your English.", 23.5)
f.para("The theatre is busy too. Pantomime is the British Christmas play: a funny story, songs, and an audience that shouts back at the actors. In London, Cinderella at the Palladium runs from December 5 to January 10. In Glasgow and Manchester, families fill the theatres for Aladdin and Dick Whittington. For many children, a pantomime is their first theatre — and their first English shout: “Oh yes it is!”")
f.para("Television has its own fixtures. After the King's Speech at 3 p.m. and the Strictly special at 5:20 p.m., the evening belongs to drama: Call the Midwife begins a three-part Christmas story, with episodes on December 25, 26 and 27. Families argue about the remote control, eat leftovers, and watch together — the other Christmas tradition.")
f.box("CHRISTMAS DAY CLOCK", [
("8 a.m. — two episodes of Harry Potter arrive in London.", "serif", False, INK, 21.5, 1.4),
("1–3 p.m. — the Christmas Number One is announced on BBC Radio 1.", "serif", False, INK, 21.5, 1.4),
("3 p.m. — the King's Speech. 5:20 p.m. — the Strictly Christmas special.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("a contender = 이길 수 있는 사람이나 노래; a stream = 온라인에서 노래가 재생되는 것; a pantomime = 크리스마스에 하는 재미있는 가족 연극.")
f.head("A　COMPREHENSION", 25)
f.bridge("3면 기사를 읽고 정답을 고르세요.")
f.ex("A2", "객관식", "D", "해리 포터는 12월 25일에 옵니다",
"The Harry Potter episodes arrive on... A. Dec 21　B. Dec 24　C. Dec 26　D. Dec 25", size=22)
f.ex("A2", "객관식", "A", "크리스마스 아침에 두 편이 옵니다",
"How many episodes arrive on Christmas morning? A. two　B. eight　C. one", size=22)
f.ex("A2", "객관식", "D", "국왕의 연설은 오후 3시입니다",
"The King's Speech is at... A. 8 a.m.　B. 1 p.m.　C. 5:20 p.m.　D. 3 p.m.", size=22)
f.ex("B1", "객관식", "C", "집계 기간은 12월 24일에 끝납니다",
"The Christmas Number One counting ends... A. Dec 18　B. Dec 25　C. Dec 24", size=22)
f.ex("B1", "객관식", "D", "우승자는 12월 25일에 발표됩니다",
"The Christmas Number One is announced on... A. Dec 18　B. Dec 24　C. Dec 26　D. Dec 25", size=22)
f.ex("B1", "객관식", "C", "75번째 크리스마스 넘버원입니다",
"This Christmas Number One is the... A. 70th　B. 74th　C. 75th", size=22)
f.head("B　SENTENCES", 25)
f.bridge("기사에서 가져온 단어로 문장을 완성하세요.")
f.ex("A2", "문장 완성", "arrive", "arrive = 오다, 도착하다",
"Two episodes ___ on Christmas morning.", instr="빈칸 채우기")
f.ex("A2", "문장 완성", "plays", "play → plays",
"Dominic McLaughlin ___ Harry.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "starts", "start → starts",
"The counting week ___ on December 18.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "is", "be → is",
"The winner ___ announced on Christmas Day.", instr="빈칸 채우기")
f.head("C　THE WORDS", 25)
f.match_set("A2", "단어 연결하기",
["a contender", "a stream", "a pantomime", "a catchphrase"],
["a play of a song online",
"a funny family play at Christmas",
"the line everybody repeats",
"a song that can win"],
["d", "a", "b", "c"],
["contender d", "stream a", "pantomime b", "catchphrase c"],
instr="단어 연결하기")
f.head("D　PAST SIMPLE", 25)
f.bridge("과거 단순형으로 다시 쓰세요(이미 일어난 일).")
f.ex("A2", "다시 쓰기", "Wham! were Christmas Number One in 2023 and 2024.", "be → were",
"Wham! (be) Christmas Number One in 2023 and 2024. → ___", instr="다시 쓰기")
f.ex("A2", "다시 쓰기", "Kylie Minogue won last year.", "win → won",
"Kylie Minogue (win) last year. → ___", instr="다시 쓰기")
f.ex("B1", "다시 쓰기", "The counting week started on December 18.", "start → started",
"The counting week (start) on December 18. → ___", instr="다시 쓰기")
f.ex("B1", "다시 쓰기", "The songs came back in December.", "come → came",
"The songs (come) back in December. → ___", instr="다시 쓰기")
f.end_report()

ix = COLX[3]
image(p, "rialto.jpg", ix, 200, CW, 470)
cy3 = caption(p, ix, 670, CW, "눈 속의 캐나다 몬트리올 파크 애비뉴에 있는 리알토 극장입니다. 이번 주 런던에서는 팬터마임이 다시 한창입니다.",
"Shawn in Montreal — public domain, via Wikimedia Commons")
v3 = Flow(p, [(ix, CW)], int(cy3) + 18, 2560, tag="P3-col3")
v3.box("OH YES IT IS!", [
("At a pantomime, the audience shouts back. “He is behind you!” — “Oh no he isn't!” — “Oh yes he is!” Learn the shout, and you are in the play.", "serif", False, INK, 21.5, 1.42),
])
v3.head("FIVE SENTENCES", 25)
v3.para("After any episode, tell the story in five English sentences: who, where, what happened, the surprise, the ending. Five sentences are enough — and they are excellent practice.", 22)
v3.para("Example: “A boy gets a letter. He leaves home for a school of magic. He meets new friends. Something is hidden in the school. The story starts again.” Now it is your turn.", 22)
v3.bridge("참고: 다섯 문장 — 누구, 어디서, 무슨 일이 있었는지, 반전, 결말.")
v3.end_report()
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4　SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "The Lucerna", "LEVEL B1　Seven matches, one day")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("Seven Matches, One Saturday", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("Boxing Day football is back in full. On Saturday, December 26, seven Premier League matches are played in England: Aston Villa against Leeds at 12:30, four matches at 3 p.m., Hull against Liverpool at 5:30, and Newcastle against Manchester City at 8 p.m. under the lights. Three more matches follow on Sunday, December 27. Seven matches. One Saturday. A full house.")
f.para("Why can you not watch the 3 p.m. matches live on television in Britain? Because of the blackout: on Saturday afternoons, live football is not shown on UK television, so that fans go to the stadiums instead. The early match, the evening matches and the Sunday matches are on television. The 3 p.m. matches are for the people in the seats.")
f.box("SCORES — BOXING DAY", [
("The seven matches were played on Saturday, December 26. The scores: Aston Villa 2–0 Leeds; Everton 0–2 Sunderland; Fulham 0–4 Brighton; Ipswich 0–0 Brentford; Tottenham 1–0 Bournemouth; Hull 1–1 Liverpool; Newcastle 1–2 Manchester City.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("In Melbourne, the Boxing Day Test begins at 10:30 in the morning, in summer heat. Australia play New Zealand from December 26 to December 30 at the Melbourne Cricket Ground. There is no Ashes series this year: this is the third of four Tests between Australia and New Zealand, their first four-Test series. Tom Latham, the New Zealand captain, plays his 100th Test. A wicket falls each time a batter is out.")
f.box("TEST AND RACE — DAY TWO", [
("After two days of the Test, Australia were all out for 228 and New Zealand were 109 for 3, 119 runs behind. In the Sydney to Hobart race, Tribeca LOYAL led on the water on Sunday afternoon, ahead of InfoTrack.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("At 1 p.m. in Sydney, about a hundred yachts start the 81st Sydney to Hobart race: 628 nautical miles down the coast to Tasmania. The fastest yachts arrive in about two days. In the evening, Australia's Big Bash cricket plays two matches — Boxing Day has sport from breakfast to midnight.")
f.para("Sunday is full too. On December 27, Coventry play Chelsea at 2 p.m., Manchester United play Nottingham Forest at 4:30 p.m., and Crystal Palace play Arsenal at 7 p.m. Ten Premier League matches in two days — and then more football before the New Year. For players, it is the hardest week of the season. For fans, it is the best.")
f.para("Getting there is the hard part. On Christmas Day there are no trains in Britain, and on Boxing Day only a few trains run. Fans drive, share cars, or walk to the stadium in the cold. In Melbourne and Sydney, fans travel in summer clothes. The same fixture list, a different sky.")
f.gloss("a fixture = 목록에 있는 경기; the blackout = 토요일 오후 영국 텔레비전에서 축구 생중계가 없는 것; a wicket = 크리켓에서 아웃된 선수.")
f.head("A　COMPREHENSION", 25)
f.bridge("4면 기사를 읽고 정답을 고르세요.")
f.ex("B1", "객관식", "B", "Boxing Day에 경기 일곱 개",
"Premier League matches on Boxing Day: ... A. one　B. seven　C. three", size=22)
f.ex("B1", "객관식", "A", "뉴캐슬 대 맨시티, 오후 8시",
"The 8 p.m. match is... A. Newcastle v Man City　B. Hull v Liverpool　C. Villa v Leeds", size=22)
f.ex("B1", "객관식", "D", "블랙아웃은 팬들을 경기장에 있게 합니다",
"The 3 p.m. blackout is there so that fans... A. watch at home　B. sleep　C. shop　D. go to the stadiums", size=22)
f.ex("B1", "객관식", "C", "호주는 뉴질랜드와 경기합니다",
"The Boxing Day Test is Australia against... A. England　B. India　C. New Zealand", size=22)
f.ex("B1", "객관식", "A", "레이섬의 100번째 테스트 경기입니다",
"Tom Latham plays his... A. 100th Test　B. first Test　C. last Test", size=22)
f.ex("B1", "객관식", "D", "경주는 628해리 거리입니다",
"The Sydney to Hobart race is... A. 81 nautical miles　B. 100 nautical miles　C. 26 nautical miles　D. 628 nautical miles", size=22)
f.head("B　SENTENCES", 25)
f.bridge("기사에서 가져온 단어로 문장을 완성하세요.")
f.ex("B1", "문장 완성", "play", "play = 경기에 참가하다",
"Australia ___ New Zealand in Melbourne.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "starts", "start → starts",
"The race ___ at 1 p.m. in Sydney.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "follow", "follow = 뒤에 오다",
"Three more matches ___ on Sunday.", instr="빈칸 채우기")
f.ex("A2", "문장 완성", "summer", "summer = 더운 계절",
"The Test begins in ___ heat.", instr="빈칸 채우기")
f.head("C　THE WORDS", 25)
f.match_set("B1", "단어 연결하기",
["a fixture", "the blackout", "a wicket", "leftovers"],
["food left from Christmas dinner",
"a player out in cricket",
"a match in the list",
"no live football on Saturday afternoon television"],
["c", "d", "b", "a"],
["fixture c", "blackout d", "wicket b", "leftovers a"],
instr="단어 연결하기")
f.head("D　PAST SIMPLE", 25)
f.bridge("과거 단순형으로 다시 쓰세요(이미 일어난 일).")
f.ex("B1", "다시 쓰기", "Last season, only one match was played on Boxing Day.", "be → was",
"Last season, only one match (be) played on Boxing Day. → ___", instr="다시 쓰기")
f.ex("B1", "다시 쓰기", "Last year, the yachts left Sydney at 1 p.m.", "leave → left",
"Last year, the yachts (leave) Sydney at 1 p.m. → ___", instr="다시 쓰기")
f.ex("B1", "다시 쓰기", "Latham became a Test captain.", "become → became",
"Latham (become) a Test captain. → ___", instr="다시 쓰기")
f.ex("B1", "다시 쓰기", "Fans watched under the lights.", "watch → watched",
"Fans (watch) under the lights. → ___", instr="다시 쓰기")
f.end_report()

ix = COLX[3]
image(p, "wembley.jpg", ix, 200, CW, 470)
cy4 = caption(p, ix, 670, CW, "1923년의 웸블리: 그곳에서 열린 첫 FA컵 결승전의 관중, 볼턴 원더러스 대 웨스트햄 유나이티드입니다. 박싱데이는 여전히 경기장을 가득 채웁니다.",
"Unknown author — public domain, via Wikimedia Commons")
v4 = Flow(p, [(ix, CW)], int(cy4) + 18, 2560, tag="P4-col3")
v4.box("BOXING DAY FIXTURES", [
("12:30 Aston Villa v Leeds.", "serif", False, INK, 21.5, 1.42),
("15:00 Everton v Sunderland, Fulham v Brighton, Ipswich v Brentford, Tottenham v Bournemouth.", "serif", False, INK, 21.5, 1.42),
("17:30 Hull v Liverpool. 20:00 Newcastle v Man City.", "serif", False, INK, 21.5, 1.42),
("Scores in VOL.10.", "serif", False, INK, 21.5, 1.42),
])
v4.head("ONE SCREEN, TWO SCREENS", 25)
v4.para("The modern fan watches one match fully and follows the others on a phone. Try it in English: “The score is 1–0.” “Who scored?” “We are winning!” — short sentences, live English.", 22)
v4.bridge("참고: 짧은 문장이 살아 있는 영어입니다 — “The score is 1–0.” “Who scored?”")
v4.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
