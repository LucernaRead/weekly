# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURE　문화", "The Lucerna", "A2 → B1　At the movies　영화관에서")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P3-main")
f.title("At the Movies: Two Witches and a Fox", 32)
f.byline("By The Lucerna newsroom　Reading level: A2 → B1")
f.para("On November 21, a familiar name returns to the cinema: Elphaba, the Wicked Witch of the West. “Wicked: For Good” is the second half of the story that began with “Wicked” in 2024. Cynthia Erivo plays Elphaba, and Ariana Grande plays Glinda, the Good Witch. Jonathan Bailey plays Fiyero, Jeff Goldblum plays the Wizard, and Michelle Yeoh plays Madame Morrible. Jon M. Chu directs.")
f.para("The first film was a hit: it took more than $750 million around the world. Now the second film is expected to open big. Early forecasts put the first weekend at $112 million to $115 million in North America alone, and about $200 million around the world. The story comes from L. Frank Baum's book “The Wonderful Wizard of Oz”, published in 1900 — the picture on this page is from that first book.")
f.para("Two witches, one fox — and a ballroom in Blackpool. That is this week in one line: two witches on the big screen, a fox on the big screen too — and dancing in Blackpool on Saturday night.")
f.para("The fox is Nick Wilde — and Judy Hopps, the rabbit police officer, is back with him. “Zootropolis 2” opens on Thursday, November 26. Judy and Nick chase a snake, Gary De'Snake, voiced by Ke Huy Quan. The first film, in 2016, took more than $1 billion around the world and won the Oscar for Best Animated Feature. The directors, Jared Bush and Byron Howard, are back too.")
f.para("And on the dance floor? On Saturday, November 21, at 6:35 p.m., Strictly Come Dancing goes to Blackpool. Eight couples dance in the Tower Ballroom. Last Sunday, Will Best and his partner Dianne Buswell left the show, one week before Blackpool — they lost the dance-off to Jaime Winstone and Carlos Gu. At the top of the leaderboard: Cach Mercer and Maddie Ingoldsby, with 39 points out of 40 for their Charleston.")
f.box("COMING SOON　곧 개봉", [
    ("Nov 21 — “Wicked: For Good” opens in cinemas. The first film took more than $750 million worldwide.", "serif", False, INK, 21.5, 1.4),
    ("Nov 21 — Strictly Come Dancing: Blackpool, 6:35 p.m., BBC One. Eight couples left.", "serif", False, INK, 21.5, 1.4),
    ("Nov 26 — “Zootropolis 2” opens in cinemas. Judy and Nick chase a snake.", "serif", False, INK, 21.5, 1.4),
])
f.para("A film is not only a story — it is also English practice. Listen for three things: the catchphrase (the line everybody repeats), the joke (why does the room laugh?), and the ending (happy, sad, or open?). After the film, try to tell the story in five English sentences.", 23.5)
f.para("And if you stay at home, the same rule works for a series: one episode, five sentences, in English. The best five-sentence reviews will be printed in VOL.6 — send yours to the newsroom.", 23.5)
f.gloss("a witch = 마녀 · a forecast = 예상 · a dance-off = 댄스 대결 · a leaderboard = 순위표。")
f.head("A　COMPREHENSION", 25)
f.bridge("3면 기사를 읽고 정답을 고르세요.")
f.ex("A2", "객관식", "B", "새 영화는 11월 21일 개봉",
     "“Wicked: For Good” opens on... A. November 20 · B. November 21 · C. November 26", size=22)
f.ex("A2", "객관식", "A", "신시아 에리보가 엘파바를 연기",
     "Elphaba is played by... A. Cynthia Erivo · B. Ariana Grande · C. Michelle Yeoh", size=22)
f.ex("A2", "객관식", "C", "1편은 전 세계 7억 5천만 달러 이상",
     "The first Wicked film took... A. less than $100 million · B. about $200 million · C. more than $750 million", size=22)
f.ex("B1", "객관식", "B", "《주토피아 2》 11월 26일 개봉",
     "“Zootropolis 2” opens on... A. Nov 21 · B. Thu, Nov 26 · C. Nov 29", size=22)
f.ex("B1", "객관식", "A", "키 호이 콴이 뱀 악당의 목소리",
     "The snake in Zootropolis 2 is voiced by... A. Ke Huy Quan · B. Jason Bateman · C. Jared Bush", size=22)
f.ex("B1", "객관식", "C", "블랙풀의 밤은 11월 21일 토요일",
     "Blackpool night is on... A. Sunday · B. Friday · C. Saturday, November 21", size=22)
f.head("B　SENTENCES", 25)
f.bridge("주어진 단어로 문장을 완성하세요.")
f.ex("A2", "문장 완성", "opens", "open 3인칭 단수는 opens",
     "The film ___ on November 21.", instr="빈칸 채우기")
f.ex("A2", "문장 완성", "fox", "fox = 여우",
     "Nick Wilde is a ___.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "won", "win → won",
     "The first Zootropolis film ___ an Oscar.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "points", "point = 점수",
     "Cach and Maddie scored 39 ___ out of 40.", instr="빈칸 채우기")
f.head("C　THE WORDS", 25)
f.match_set("A2", "단어 짝짓기",
            ["a witch", "a forecast", "a dance-off", "a leaderboard"],
            ["a list that shows who is winning",
             "a woman with magic powers",
             "a dance that decides who leaves",
             "a guess about what will happen"],
            ["b", "d", "c", "a"],
            ["witch=마녀 b", "forecast=예상 d", "dance-off=댄스 대결 c", "leaderboard=순위표 a"],
            instr="단어와 뜻 짝짓기")
f.head("D　PAST SIMPLE", 25)
f.bridge("일반 과거형으로 바꿔 쓰세요(이미 일어난 일).")
f.ex("A2", "문장 바꾸기", "The first film took more than $750 million.", "take → took",
     "The first film (take) more than $750 million. → ___", instr="바꿔 쓰기")
f.ex("A2", "문장 바꾸기", "Baum published the book in 1900.", "publish → published",
     "Baum (publish) the book in 1900. → ___", instr="바꿔 쓰기")
f.ex("B1", "문장 바꾸기", "Will Best left the show on Sunday.", "leave → left",
     "Will Best (leave) the show on Sunday. → ___", instr="바꿔 쓰기")
f.ex("B1", "문장 바꾸기", "The first Zootropolis film won an Oscar.", "win → won",
     "The first film (win) an Oscar. → ___", instr="바꿔 쓰기")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "witch.jpg", ix, 200, CW, 470)
cy3 = caption(p, ix, 670, CW, "The Wicked Witch of the West melts — W. W. Denslow's drawing from the first edition of “The Wonderful Wizard of Oz” (1900). The film's witches come from this book.",
              "W. W. Denslow — public domain, via Wikimedia Commons")
v3 = Flow(p, [(ix, CW)], int(cy3) + 18, 2560, tag="P3-col3")
v3.box("THE WITCHES　두 마녀", [
    ("Elphaba, the Wicked Witch of the West, and Glinda, the Good Witch: two friends, two choices, one story. The book is from 1900 — the film is from this week.", "serif", False, INK, 21.5, 1.42),
])
v3.head("FIVE SENTENCES", 25)
v3.para("After any film or episode, tell the story in five English sentences: who, where, what happened, the surprise, the ending. Five sentences are enough — and they are excellent practice.", 22)
v3.para("Example: “A witch leaves home. She meets a friend and loses her. She learns a hard truth. She flies away — free. Then the story starts again.” Now it is your turn.", 22)
v3.bridge("다섯 문장 평｜who, where, 무슨 일, 반전, 결말 — 다섯 문장이면 돼요.")
v3.end_report()
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　스포츠", "The Lucerna", "LEVEL B1　Derby weekend　더비 주말")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("Derby Weekend: Liverpool, Arsenal, Twickenham", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("Sunday, November 29, is derby day — twice. At 12:00, Everton play Liverpool in the Merseyside derby. At 4:30, Arsenal play Manchester City. Two derbies, one Sunday, and the title race in between. The Premier League's twelfth week begins on Friday, November 27: Nottingham Forest play Chelsea at 8 p.m. On Saturday, November 28, Manchester United play Brentford — and Leeds play Coventry.")
f.para("The league returns this Saturday, November 21, after the international break: Manchester City play Fulham at 12:30, and Newcastle play Arsenal at 5:30. On Sunday, November 22, Liverpool play Manchester United at 4:30 — and on Monday, November 23, Brentford play Everton at 8 p.m. Then, a week later, comes the derby weekend.")
f.para("Rugby has a final, too. The Nations Championship — the new name for the autumn internationals — ends with a Finals Weekend at Twickenham, from Friday, November 27, to Sunday, November 29. The first final is on Sunday, November 29. Before that, on Saturday, November 21, England play New Zealand at Twickenham at 2:10 p.m. — the biggest game of the autumn. England have already beaten Australia, 45–22, and Japan, 78–15, at Twickenham this month.")
f.para("And tennis ends its year in Turin. The ATP Finals run from Sunday, November 15, to Sunday, November 22. The eight best singles players of the year play in two groups of four. The champion of the last two years, Jannik Sinner, is out with a knee injury — so a new champion is certain. The semi-finals are on Saturday, November 21. The finals are on Sunday, November 22: the doubles final at 3 p.m. local time, and the singles final not before 6 p.m.")
f.para("The first international ended 0–0 — and football has never stopped since. That was Scotland against England, on November 30, 1872, at Hamilton Crescent in Glasgow. About 4,000 people watched. The picture on this page is from that day — and November 30 is still a football date: it is St Andrew's Day, and Cyber Monday, too.")
f.para("How do you follow three sports in one day? Choose one game to watch fully, and follow the others on your phone. That is the modern fan: one screen for the game, one screen for the scores.")
f.box("WHY NOVEMBER 30?　왜 11월 30일?", [
    ("November 30, 1872: the first international, Scotland 0–0 England. November 30, 2026: St Andrew's Day in Scotland — and Cyber Monday. Football began on a St Andrew's Day.", "serif", False, INK, 21.5, 1.4),
], tsize=19)
f.para("The ATP Finals in Turin run from Sunday, November 15, to Sunday, November 22. The eight best singles players of the year play in two groups of four: Alexander Zverev, Carlos Alcaraz, Ben Shelton, Daniil Medvedev, Flavio Cobolli, Arthur Fils, Frances Tiafoe and Rafael Jodar. The champion of the last two years, Jannik Sinner, is out with a knee injury.", 23.5)
f.gloss("a derby = 더비 · a final = 결승 · a break = 휴식기 · a draw = 무승부。")
f.head("A　COMPREHENSION", 25)
f.bridge("4면 기사를 읽고 정답을 고르세요.")
f.ex("B1", "객관식", "B", "머지사이드 더비는 11월 29일 정오",
     "The Merseyside derby is on... A. Sat, Nov 28 · B. Sun, Nov 29, 12:00 · C. Mon, Nov 30", size=22)
f.ex("B1", "객관식", "C", "아스널 대 맨시티, 11월 29일",
     "Arsenal play Manchester City on... A. Fri, Nov 27 · B. Sat, Nov 28 · C. Sun, Nov 29, 16:30", size=22)
f.ex("B1", "객관식", "A", "네이션스 챔피언십 결승은 11월 29일",
     "The Nations Championship final is on... A. Sunday, November 29 · B. Saturday, November 21 · C. Friday, November 27", size=22)
f.ex("B1", "객관식", "B", "잉글랜드 대 뉴질랜드, 11월 21일",
     "England play New Zealand on... A. Nov 14 · B. Sat, Nov 21, 2:10 p.m. · C. Nov 29", size=22)
f.ex("B1", "객관식", "C", "ATP 단식 결승은 18시 이후",
     "The ATP singles final is not before... A. 3 p.m. · B. 12 p.m. · C. 6 p.m. local time", size=22)
f.ex("B1", "객관식", "A", "첫 국제 경기는 1872년 11월 30일",
     "The first international was played on... A. November 30, 1872 · B. November 30, 2026 · C. November 21, 1872", size=22)
f.head("B　SENTENCES", 25)
f.bridge("주어진 단어로 문장을 완성하세요.")
f.ex("B1", "문장 완성", "derby", "derby = 더비",
     "Everton v Liverpool is a ___.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "final", "final = 결승",
     "The Nations Championship ends with a ___.", instr="빈칸 채우기")
f.ex("B1", "문장 완성", "beaten", "beat → beaten",
     "England have ___ Australia and Japan at Twickenham.", instr="빈칸 채우기")
f.ex("A2", "문장 완성", "draw", "draw = 무승부",
     "Scotland 0–0 England: the game was a ___.", instr="빈칸 채우기")
f.head("C　THE WORDS", 25)
f.match_set("B1", "단어 짝짓기",
            ["a derby", "a final", "a break", "a draw"],
            ["a pause between parts of a season",
             "a game that ends with the same score",
             "the last game of a competition",
             "a game between two teams from the same city"],
            ["d", "c", "a", "b"],
            ["derby=더비 d", "final=결승 c", "break = 휴식기 a", "draw=무승부 b"],
            instr="단어와 뜻 짝짓기")
f.head("D　PAST SIMPLE", 25)
f.bridge("일반 과거형으로 바꿔 쓰세요(끝난 경기 말하기).")
f.ex("B1", "문장 바꾸기", "England beat Australia 45–22.", "beat → beat（불규칙 변화）",
     "England (beat) Australia 45–22 on November 8. → ___", instr="바꿔 쓰기")
f.ex("B1", "문장 바꾸기", "Scotland played England in 1872.", "play → played",
     "Scotland (play) England in 1872. → ___", instr="바꿔 쓰기")
f.ex("B1", "문장 바꾸기", "About 4,000 people watched the game.", "watch → watched",
     "About 4,000 people (watch) the game. → ___", instr="바꿔 쓰기")
f.ex("B1", "문장 바꾸기", "Sinner missed the ATP Finals.", "miss → missed",
     "Sinner (miss) the ATP Finals with a knee injury. → ___", instr="바꿔 쓰기")
f.end_report()

# col 3: image + fixtures
ix = COLX[3]
image(p, "football1872.jpg", ix, 200, CW, 470)
cy4 = caption(p, ix, 670, CW, "The first international: Scotland against England, November 30, 1872, at Hamilton Crescent, Glasgow. The game ended 0–0. The drawing is by William Ralston.",
              "William Ralston — public domain, via Wikimedia Commons")
v4 = Flow(p, [(ix, CW)], int(cy4) + 18, 2560, tag="P4-col3")
v4.box("DERBY WEEKEND　더비 주말", [
    ("Fri Nov 27: Forest–Chelsea 20:00. Sat Nov 28: Man Utd–Brentford, Leeds–Coventry.", "serif", False, INK, 21.5, 1.42),
    ("Sun Nov 29: Everton–Liverpool 12:00, Arsenal–Man City 16:30.", "serif", False, INK, 21.5, 1.42),
    ("Rugby finals weekend: Fri Nov 27–Sun Nov 29, Twickenham.", "serif", False, INK, 21.5, 1.42),
])
v4.head("ONE SCREEN, TWO SCREENS", 25)
v4.para("The modern fan watches one game fully and follows the others on a phone. Try it in English: “The score is 1–0.” “Who scored?” “Liverpool are winning!” — short sentences, live English.", 22)
v4.bridge("경기 영어｜점수, 누가 득점했는지, 누가 앞서는지 — 짧은 문장이 생중계 영어예요.")
v4.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
