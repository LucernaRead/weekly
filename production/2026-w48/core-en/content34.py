# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURE　文化", "The Lucerna", "A2 → B1　At the movies　看电影")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P3-main")
f.title("At the Movies: Two Witches and a Fox", 32)
f.byline("By The Lucerna newsroom　Reading level: A2 → B1")
f.para("On November 21, a familiar name returns to the cinema: Elphaba, the Wicked Witch of the West. “Wicked: For Good” is the second half of the story that began with “Wicked” in 2024. Cynthia Erivo plays Elphaba, and Ariana Grande plays Glinda, the Good Witch. Jonathan Bailey plays Fiyero, Jeff Goldblum plays the Wizard, and Michelle Yeoh plays Madame Morrible. Jon M. Chu directs.")
f.para("The first film was a hit: it took more than $750 million around the world. Now the second film is expected to open big. Early forecasts put the first weekend at $112 million to $115 million in North America alone, and about $200 million around the world. The story comes from L. Frank Baum's book “The Wonderful Wizard of Oz”, published in 1900 — the picture on this page is from that first book.")
f.para("Two witches, one fox — and a ballroom in Blackpool. That is this week in one line: two witches on the big screen, a fox on the big screen too — and dancing in Blackpool on Saturday night.")
f.para("The fox is Nick Wilde — and Judy Hopps, the rabbit police officer, is back with him. “Zootropolis 2” opens on Thursday, November 26. Judy and Nick chase a snake, Gary De'Snake, voiced by Ke Huy Quan. The first film, in 2016, took more than $1 billion around the world and won the Oscar for Best Animated Feature. The directors, Jared Bush and Byron Howard, are back too.")
f.para("And on the dance floor? On Saturday, November 21, at 6:35 p.m., Strictly Come Dancing goes to Blackpool. Eight couples dance in the Tower Ballroom. Last Sunday, Will Best and his partner Dianne Buswell left the show, one week before Blackpool — they lost the dance-off to Jaime Winstone and Carlos Gu. At the top of the leaderboard: Cach Mercer and Maddie Ingoldsby, with 39 points out of 40 for their Charleston.")
f.box("COMING SOON　即将上映", [
    ("Nov 21 — “Wicked: For Good” opens in cinemas. The first film took more than $750 million worldwide.", "serif", False, INK, 21.5, 1.4),
    ("Nov 21 — Strictly Come Dancing: Blackpool, 6:35 p.m., BBC One. Eight couples left.", "serif", False, INK, 21.5, 1.4),
    ("Nov 26 — “Zootropolis 2” opens in cinemas. Judy and Nick chase a snake.", "serif", False, INK, 21.5, 1.4),
])
f.para("A film is not only a story — it is also English practice. Listen for three things: the catchphrase (the line everybody repeats), the joke (why does the room laugh?), and the ending (happy, sad, or open?). After the film, try to tell the story in five English sentences.", 23.5)
f.para("And if you stay at home, the same rule works for a series: one episode, five sentences, in English. The best five-sentence reviews will be printed in VOL.6 — send yours to the newsroom.", 23.5)
f.gloss("讲解｜a witch 女巫 · a forecast 预测 · a dance-off 淘汰舞对决 · a leaderboard 排行榜。")
f.head("A　COMPREHENSION", 25)
f.bridge("读第 3 版文章，选出正确答案。")
f.ex("A2", "单选", "B", "新片 11 月 21 日上映",
     "“Wicked: For Good” opens on... A. November 20 · B. November 21 · C. November 26", size=22)
f.ex("A2", "单选", "A", "辛西娅·埃里沃饰演艾法芭",
     "Elphaba is played by... A. Cynthia Erivo · B. Ariana Grande · C. Michelle Yeoh", size=22)
f.ex("A2", "单选", "C", "第一部全球超 7.5 亿美元",
     "The first Wicked film took... A. less than $100 million · B. about $200 million · C. more than $750 million", size=22)
f.ex("B1", "单选", "B", "《疯狂动物城 2》11 月 26 日上映",
     "“Zootropolis 2” opens on... A. Nov 21 · B. Thu, Nov 26 · C. Nov 29", size=22)
f.ex("B1", "单选", "A", "关继威配音蛇反派",
     "The snake in Zootropolis 2 is voiced by... A. Ke Huy Quan · B. Jason Bateman · C. Jared Bush", size=22)
f.ex("B1", "单选", "C", "黑池之夜 11 月 21 日周六",
     "Blackpool night is on... A. Sunday · B. Friday · C. Saturday, November 21", size=22)
f.head("B　SENTENCES", 25)
f.bridge("用所给词补全句子。")
f.ex("A2", "完成句子", "opens", "open 三单 opens",
     "The film ___ on November 21.", instr="填空")
f.ex("A2", "完成句子", "fox", "fox = 狐狸",
     "Nick Wilde is a ___.", instr="填空")
f.ex("B1", "完成句子", "won", "win → won",
     "The first Zootropolis film ___ an Oscar.", instr="填空")
f.ex("B1", "完成句子", "points", "point = 分数",
     "Cach and Maddie scored 39 ___ out of 40.", instr="填空")
f.head("C　THE WORDS", 25)
f.match_set("A2", "词汇配对",
            ["a witch", "a forecast", "a dance-off", "a leaderboard"],
            ["a list that shows who is winning",
             "a woman with magic powers",
             "a dance that decides who leaves",
             "a guess about what will happen"],
            ["b", "d", "c", "a"],
            ["witch=女巫 b", "forecast=预测 d", "dance-off=淘汰舞对决 c", "leaderboard=排行榜 a"],
            instr="把词和释义配对")
f.head("D　PAST SIMPLE", 25)
f.bridge("用一般过去时改写（已经发生的事）。")
f.ex("A2", "句型转换", "The first film took more than $750 million.", "take → took",
     "The first film (take) more than $750 million. → ___", instr="改写")
f.ex("A2", "句型转换", "Baum published the book in 1900.", "publish → published",
     "Baum (publish) the book in 1900. → ___", instr="改写")
f.ex("B1", "句型转换", "Will Best left the show on Sunday.", "leave → left",
     "Will Best (leave) the show on Sunday. → ___", instr="改写")
f.ex("B1", "句型转换", "The first Zootropolis film won an Oscar.", "win → won",
     "The first film (win) an Oscar. → ___", instr="改写")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "witch.jpg", ix, 200, CW, 470)
cy3 = caption(p, ix, 670, CW, "The Wicked Witch of the West melts — W. W. Denslow's drawing from the first edition of “The Wonderful Wizard of Oz” (1900). The film's witches come from this book.",
              "W. W. Denslow — public domain, via Wikimedia Commons")
v3 = Flow(p, [(ix, CW)], int(cy3) + 18, 2560, tag="P3-col3")
v3.box("THE WITCHES　两个女巫", [
    ("Elphaba, the Wicked Witch of the West, and Glinda, the Good Witch: two friends, two choices, one story. The book is from 1900 — the film is from this week.", "serif", False, INK, 21.5, 1.42),
])
v3.head("FIVE SENTENCES", 25)
v3.para("After any film or episode, tell the story in five English sentences: who, where, what happened, the surprise, the ending. Five sentences are enough — and they are excellent practice.", 22)
v3.para("Example: “A witch leaves home. She meets a friend and loses her. She learns a hard truth. She flies away — free. Then the story starts again.” Now it is your turn.", 22)
v3.bridge("五句影评｜who、where、发生了什么、转折、结局——五句就够。")
v3.end_report()
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　体育", "The Lucerna", "LEVEL B1　Derby weekend　德比周末")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("Derby Weekend: Liverpool, Arsenal, Twickenham", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("Sunday, November 29, is derby day — twice. At 12:00, Everton play Liverpool in the Merseyside derby. At 4:30, Arsenal play Manchester City. Two derbies, one Sunday, and the title race in between. The Premier League's twelfth week begins on Friday, November 27: Nottingham Forest play Chelsea at 8 p.m. On Saturday, November 28, Manchester United play Brentford — and Leeds play Coventry.")
f.para("The league returns this Saturday, November 21, after the international break: Manchester City play Fulham at 12:30, and Newcastle play Arsenal at 5:30. On Sunday, November 22, Liverpool play Manchester United at 4:30 — and on Monday, November 23, Brentford play Everton at 8 p.m. Then, a week later, comes the derby weekend.")
f.para("Rugby has a final, too. The Nations Championship — the new name for the autumn internationals — ends with a Finals Weekend at Twickenham, from Friday, November 27, to Sunday, November 29. The first final is on Sunday, November 29. Before that, on Saturday, November 21, England play New Zealand at Twickenham at 2:10 p.m. — the biggest game of the autumn. England have already beaten Australia, 45–22, and Japan, 78–15, at Twickenham this month.")
f.para("And tennis ends its year in Turin. The ATP Finals run from Sunday, November 15, to Sunday, November 22. The eight best singles players of the year play in two groups of four. The champion of the last two years, Jannik Sinner, is out with a knee injury — so a new champion is certain. The semi-finals are on Saturday, November 21. The finals are on Sunday, November 22: the doubles final at 3 p.m. local time, and the singles final not before 6 p.m.")
f.para("The first international ended 0–0 — and football has never stopped since. That was Scotland against England, on November 30, 1872, at Hamilton Crescent in Glasgow. About 4,000 people watched. The picture on this page is from that day — and November 30 is still a football date: it is St Andrew's Day, and Cyber Monday, too.")
f.para("How do you follow three sports in one day? Choose one game to watch fully, and follow the others on your phone. That is the modern fan: one screen for the game, one screen for the scores.")
f.box("WHY NOVEMBER 30?　为什么是 11 月 30 日？", [
    ("November 30, 1872: the first international, Scotland 0–0 England. November 30, 2026: St Andrew's Day in Scotland — and Cyber Monday. Football began on a St Andrew's Day.", "serif", False, INK, 21.5, 1.4),
])
f.para("The ATP Finals in Turin run from Sunday, November 15, to Sunday, November 22. The eight best singles players of the year play in two groups of four: Alexander Zverev, Carlos Alcaraz, Ben Shelton, Daniil Medvedev, Flavio Cobolli, Arthur Fils, Frances Tiafoe and Rafael Jodar. The champion of the last two years, Jannik Sinner, is out with a knee injury.", 23.5)
f.gloss("讲解｜a derby 同城德比 · a final 决赛 · a break 间歇期 · a draw 平局。")
f.head("A　COMPREHENSION", 25)
f.bridge("读第 4 版文章，选出正确答案。")
f.ex("B1", "单选", "B", "默西塞德德比 11 月 29 日中午",
     "The Merseyside derby is on... A. Sat, Nov 28 · B. Sun, Nov 29, 12:00 · C. Mon, Nov 30", size=22)
f.ex("B1", "单选", "C", "阿森纳对曼城 11 月 29 日",
     "Arsenal play Manchester City on... A. Fri, Nov 27 · B. Sat, Nov 28 · C. Sun, Nov 29, 16:30", size=22)
f.ex("B1", "单选", "A", "国家锦标赛决赛 11 月 29 日",
     "The Nations Championship final is on... A. Sunday, November 29 · B. Saturday, November 21 · C. Friday, November 27", size=22)
f.ex("B1", "单选", "B", "英格兰对新西兰 11 月 21 日",
     "England play New Zealand on... A. Nov 14 · B. Sat, Nov 21, 2:10 p.m. · C. Nov 29", size=22)
f.ex("B1", "单选", "C", "ATP 单打决赛不早于 18 点",
     "The ATP singles final is not before... A. 3 p.m. · B. 12 p.m. · C. 6 p.m. local time", size=22)
f.ex("B1", "单选", "A", "首场国际比赛 1872 年 11 月 30 日",
     "The first international was played on... A. November 30, 1872 · B. November 30, 2026 · C. November 21, 1872", size=22)
f.head("B　SENTENCES", 25)
f.bridge("用所给词补全句子。")
f.ex("B1", "完成句子", "derby", "derby = 同城德比",
     "Everton v Liverpool is a ___.", instr="填空")
f.ex("B1", "完成句子", "final", "final = 决赛",
     "The Nations Championship ends with a ___.", instr="填空")
f.ex("B1", "完成句子", "beaten", "beat → beaten",
     "England have ___ Australia and Japan at Twickenham.", instr="填空")
f.ex("A2", "完成句子", "draw", "draw = 平局",
     "Scotland 0–0 England: the game was a ___.", instr="填空")
f.head("C　THE WORDS", 25)
f.match_set("B1", "词汇配对",
            ["a derby", "a final", "a break", "a draw"],
            ["a pause between parts of a season",
             "a game that ends with the same score",
             "the last game of a competition",
             "a game between two teams from the same city"],
            ["d", "c", "a", "b"],
            ["derby=德比 d", "final=决赛 c", "break=间歇期 a", "draw=平局 b"],
            instr="把词和释义配对")
f.head("D　PAST SIMPLE", 25)
f.bridge("用一般过去时改写（比赛已结束的说法）。")
f.ex("B1", "句型转换", "England beat Australia 45–22.", "beat → beat（不规则变化）",
     "England (beat) Australia 45–22 on November 8. → ___", instr="改写")
f.ex("B1", "句型转换", "Scotland played England in 1872.", "play → played",
     "Scotland (play) England in 1872. → ___", instr="改写")
f.ex("B1", "句型转换", "About 4,000 people watched the game.", "watch → watched",
     "About 4,000 people (watch) the game. → ___", instr="改写")
f.ex("B1", "句型转换", "Sinner missed the ATP Finals.", "miss → missed",
     "Sinner (miss) the ATP Finals with a knee injury. → ___", instr="改写")
f.end_report()

# col 3: image + fixtures
ix = COLX[3]
image(p, "football1872.jpg", ix, 200, CW, 470)
cy4 = caption(p, ix, 670, CW, "The first international: Scotland against England, November 30, 1872, at Hamilton Crescent, Glasgow. The game ended 0–0. The drawing is by William Ralston.",
              "William Ralston — public domain, via Wikimedia Commons")
v4 = Flow(p, [(ix, CW)], int(cy4) + 18, 2560, tag="P4-col3")
v4.box("DERBY WEEKEND　德比周末", [
    ("Fri Nov 27: Forest–Chelsea 20:00. Sat Nov 28: Man Utd–Brentford, Leeds–Coventry.", "serif", False, INK, 21.5, 1.42),
    ("Sun Nov 29: Everton–Liverpool 12:00, Arsenal–Man City 16:30.", "serif", False, INK, 21.5, 1.42),
    ("Rugby finals weekend: Fri Nov 27–Sun Nov 29, Twickenham.", "serif", False, INK, 21.5, 1.42),
])
v4.head("ONE SCREEN, TWO SCREENS", 25)
v4.para("The modern fan watches one game fully and follows the others on a phone. Try it in English: “The score is 1–0.” “Who scored?” “Liverpool are winning!” — short sentences, live English.", 22)
v4.bridge("看球英语｜比分、谁得分、谁领先——短句就是直播英语。")
v4.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
