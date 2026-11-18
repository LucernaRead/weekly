# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURE　Cultura", "The Lucerna", "A2 → B1　At the movies　No cinema")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P3-main")
f.title("At the Movies: Two Witches and a Fox", 32)
f.byline("By The Lucerna newsroom　Reading level: A2 → B1")
f.para("On November 21, a familiar name returns to the cinema: Elphaba, the Wicked Witch of the West. “Wicked: For Good” is the second half of the story that began with “Wicked” in 2024. Cynthia Erivo plays Elphaba, and Ariana Grande plays Glinda, the Good Witch. Jonathan Bailey plays Fiyero, Jeff Goldblum plays the Wizard, and Michelle Yeoh plays Madame Morrible. Jon M. Chu directs.")
f.para("The first film was a hit: it took more than $750 million around the world. Now the second film is expected to open big. Early forecasts put the first weekend at $112 million to $115 million in North America alone, and about $200 million around the world. The story comes from L. Frank Baum's book “The Wonderful Wizard of Oz”, published in 1900 — the picture on this page is from that first book.")
f.para("Two witches, one fox — and a ballroom in Blackpool. That is this week in one line: two witches on the big screen, a fox on the big screen too — and dancing in Blackpool on Saturday night.")
f.para("The fox is Nick Wilde — and Judy Hopps, the rabbit police officer, is back with him. “Zootropolis 2” opens on Thursday, November 26. Judy and Nick chase a snake, Gary De'Snake, voiced by Ke Huy Quan. The first film, in 2016, took more than $1 billion around the world and won the Oscar for Best Animated Feature. The directors, Jared Bush and Byron Howard, are back too.")
f.para("And on the dance floor? On Saturday, November 21, at 6:35 p.m., Strictly Come Dancing goes to Blackpool. Eight couples dance in the Tower Ballroom. Last Sunday, Will Best and his partner Dianne Buswell left the show, one week before Blackpool — they lost the dance-off to Jaime Winstone and Carlos Gu. At the top of the leaderboard: Cach Mercer and Maddie Ingoldsby, with 39 points out of 40 for their Charleston.")
f.box("COMING SOON　Em breve", [
    ("Nov 21 — “Wicked: For Good” opens in cinemas. The first film took more than $750 million worldwide.", "serif", False, INK, 21.5, 1.4),
    ("Nov 21 — Strictly Come Dancing: Blackpool, 6:35 p.m., BBC One. Eight couples left.", "serif", False, INK, 21.5, 1.4),
    ("Nov 26 — “Zootropolis 2” opens in cinemas. Judy and Nick chase a snake.", "serif", False, INK, 21.5, 1.4),
])
f.para("A film is not only a story — it is also English practice. Listen for three things: the catchphrase (the line everybody repeats), the joke (why does the room laugh?), and the ending (happy, sad, or open?). After the film, try to tell the story in five English sentences.", 23.5)
f.para("And if you stay at home, the same rule works for a series: one episode, five sentences, in English. The best five-sentence reviews will be printed in VOL.6 — send yours to the newsroom.", 23.5)
f.gloss("a witch = uma bruxa · a forecast = uma previsão · a dance-off = um duelo de dança · a leaderboard = uma classificação.")
f.head("A　COMPREHENSION", 25)
f.bridge("Leia o artigo da página 3 e escolha a resposta certa.")
f.ex("A2", "Múltipla escolha", "B", "O filme novo estreia em 21 de novembro",
     "“Wicked: For Good” opens on... A. November 20 · B. November 21 · C. November 26", size=22)
f.ex("A2", "Múltipla escolha", "A", "Cynthia Erivo interpreta Elphaba",
     "Elphaba is played by... A. Cynthia Erivo · B. Ariana Grande · C. Michelle Yeoh", size=22)
f.ex("A2", "Múltipla escolha", "C", "O primeiro passou de 750 milhões de dólares no mundo",
     "The first Wicked film took... A. less than $100 million · B. about $200 million · C. more than $750 million", size=22)
f.ex("B1", "Múltipla escolha", "B", "Zootropolis 2 estreia em 26 de novembro",
     "“Zootropolis 2” opens on... A. Nov 21 · B. Thu, Nov 26 · C. Nov 29", size=22)
f.ex("B1", "Múltipla escolha", "A", "Ke Huy Quan dá voz à serpente vilã",
     "The snake in Zootropolis 2 is voiced by... A. Ke Huy Quan · B. Jason Bateman · C. Jared Bush", size=22)
f.ex("B1", "Múltipla escolha", "C", "A noite de Blackpool, sábado, 21 de novembro",
     "Blackpool night is on... A. Sunday · B. Friday · C. Saturday, November 21", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Complete as frases com as palavras dadas.")
f.ex("A2", "Completar frases", "opens", "open, terceira pessoa: opens",
     "The film ___ on November 21.", instr="Complete")
f.ex("A2", "Completar frases", "fox", "fox = uma raposa",
     "Nick Wilde is a ___.", instr="Complete")
f.ex("B1", "Completar frases", "won", "win → won",
     "The first Zootropolis film ___ an Oscar.", instr="Complete")
f.ex("B1", "Completar frases", "points", "point = um ponto",
     "Cach and Maddie scored 39 ___ out of 40.", instr="Complete")
f.head("C　THE WORDS", 25)
f.match_set("A2", "Emparelhamento",
            ["a witch", "a forecast", "a dance-off", "a leaderboard"],
            ["a list that shows who is winning",
             "a woman with magic powers",
             "a dance that decides who leaves",
             "a guess about what will happen"],
            ["b", "d", "c", "a"],
            ["witch = uma bruxa b", "forecast = uma previsão d", "dance-off = um duelo de dança c", "leaderboard = uma classificação a"],
            instr="Emparelhe")
f.head("D　PAST SIMPLE", 25)
f.bridge("Reescreva no passado simples (coisas que já aconteceram).")
f.ex("A2", "Transformação", "The first film took more than $750 million.", "take → took",
     "The first film (take) more than $750 million. → ___", instr="Reescreva")
f.ex("A2", "Transformação", "Baum published the book in 1900.", "publish → published",
     "Baum (publish) the book in 1900. → ___", instr="Reescreva")
f.ex("B1", "Transformação", "Will Best left the show on Sunday.", "leave → left",
     "Will Best (leave) the show on Sunday. → ___", instr="Reescreva")
f.ex("B1", "Transformação", "The first Zootropolis film won an Oscar.", "win → won",
     "The first film (win) an Oscar. → ___", instr="Reescreva")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "witch.jpg", ix, 200, CW, 470)
cy3 = caption(p, ix, 670, CW, "The Wicked Witch of the West melts — W. W. Denslow's drawing from the first edition of “The Wonderful Wizard of Oz” (1900). The film's witches come from this book.",
              "W. W. Denslow — public domain, via Wikimedia Commons")
v3 = Flow(p, [(ix, CW)], int(cy3) + 18, 2560, tag="P3-col3")
v3.box("THE WITCHES　As duas bruxas", [
    ("Elphaba, the Wicked Witch of the West, and Glinda, the Good Witch: two friends, two choices, one story. The book is from 1900 — the film is from this week.", "serif", False, INK, 21.5, 1.42),
])
v3.head("FIVE SENTENCES", 25)
v3.para("After any film or episode, tell the story in five English sentences: who, where, what happened, the surprise, the ending. Five sentences are enough — and they are excellent practice.", 22)
v3.para("Example: “A witch leaves home. She meets a friend and loses her. She learns a hard truth. She flies away — free. Then the story starts again.” Now it is your turn.", 22)
v3.bridge("Cinco frases de crítica: quem, onde, o que aconteceu, a reviravolta e o final; cinco bastam.")
v3.end_report()
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　Desporto", "The Lucerna", "LEVEL B1　Derby weekend　Fim de semana de clássicos")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("Derby Weekend: Liverpool, Arsenal, Twickenham", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("Sunday, November 29, is derby day — twice. At 12:00, Everton play Liverpool in the Merseyside derby. At 4:30, Arsenal play Manchester City. Two derbies, one Sunday, and the title race in between. The Premier League's twelfth week begins on Friday, November 27: Nottingham Forest play Chelsea at 8 p.m. On Saturday, November 28, Manchester United play Brentford — and Leeds play Coventry.")
f.para("The league returns this Saturday, November 21, after the international break: Manchester City play Fulham at 12:30, and Newcastle play Arsenal at 5:30. On Sunday, November 22, Liverpool play Manchester United at 4:30 — and on Monday, November 23, Brentford play Everton at 8 p.m. Then, a week later, comes the derby weekend.")
f.para("Rugby has a final, too. The Nations Championship — the new name for the autumn internationals — ends with a Finals Weekend at Twickenham, from Friday, November 27, to Sunday, November 29. The first final is on Sunday, November 29. Before that, on Saturday, November 21, England play New Zealand at Twickenham at 2:10 p.m. — the biggest game of the autumn. England have already beaten Australia, 45–22, and Japan, 78–15, at Twickenham this month.")
f.para("And tennis ends its year in Turin. The ATP Finals run from Sunday, November 15, to Sunday, November 22. The eight best singles players of the year play in two groups of four. The champion of the last two years, Jannik Sinner, is out with a knee injury — so a new champion is certain. The semi-finals are on Saturday, November 21. The finals are on Sunday, November 22: the doubles final at 3 p.m. local time, and the singles final not before 6 p.m.")
f.para("The first international ended 0–0 — and football has never stopped since. That was Scotland against England, on November 30, 1872, at Hamilton Crescent in Glasgow. About 4,000 people watched. The picture on this page is from that day — and November 30 is still a football date: it is St Andrew's Day, and Cyber Monday, too.")
f.para("How do you follow three sports in one day? Choose one game to watch fully, and follow the others on your phone. That is the modern fan: one screen for the game, one screen for the scores.")
f.box("WHY NOVEMBER 30?　Por que o 30?", [
    ("November 30, 1872: the first international, Scotland 0–0 England. November 30, 2026: St Andrew's Day in Scotland — and Cyber Monday. Football began on a St Andrew's Day.", "serif", False, INK, 21.5, 1.4),
], tsize=19)
f.para("The ATP Finals in Turin run from Sunday, November 15, to Sunday, November 22. The eight best singles players of the year play in two groups of four: Alexander Zverev, Carlos Alcaraz, Ben Shelton, Daniil Medvedev, Flavio Cobolli, Arthur Fils, Frances Tiafoe and Rafael Jodar. The champion of the last two years, Jannik Sinner, is out with a knee injury.", 23.5)
f.gloss("a derby = um clássico local · a final = uma final · a break = uma pausa · a draw = um empate.")
f.head("A　COMPREHENSION", 25)
f.bridge("Leia o artigo da página 4 e escolha a resposta certa.")
f.ex("B1", "Múltipla escolha", "B", "O clássico de Merseyside, 29 de novembro ao meio-dia",
     "The Merseyside derby is on... A. Sat, Nov 28 · B. Sun, Nov 29, 12:00 · C. Mon, Nov 30", size=22)
f.ex("B1", "Múltipla escolha", "C", "Arsenal contra Manchester City, 29 de novembro",
     "Arsenal play Manchester City on... A. Fri, Nov 27 · B. Sat, Nov 28 · C. Sun, Nov 29, 16:30", size=22)
f.ex("B1", "Múltipla escolha", "A", "Final do Nations Championship, 29 de novembro",
     "The Nations Championship final is on... A. Sunday, November 29 · B. Saturday, November 21 · C. Friday, November 27", size=22)
f.ex("B1", "Múltipla escolha", "B", "Inglaterra contra Nova Zelândia, 21 de novembro",
     "England play New Zealand on... A. Nov 14 · B. Sat, Nov 21, 2:10 p.m. · C. Nov 29", size=22)
f.ex("B1", "Múltipla escolha", "C", "A final de simples da ATP não começa antes das 18h",
     "The ATP singles final is not before... A. 3 p.m. · B. 12 p.m. · C. 6 p.m. local time", size=22)
f.ex("B1", "Múltipla escolha", "A", "A primeira partida internacional, 30 de novembro de 1872",
     "The first international was played on... A. November 30, 1872 · B. November 30, 2026 · C. November 21, 1872", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Complete as frases com as palavras dadas.")
f.ex("B1", "Completar frases", "derby", "derby = um clássico local",
     "Everton v Liverpool is a ___.", instr="Complete")
f.ex("B1", "Completar frases", "final", "final = uma final",
     "The Nations Championship ends with a ___.", instr="Complete")
f.ex("B1", "Completar frases", "beaten", "beat → beaten",
     "England have ___ Australia and Japan at Twickenham.", instr="Complete")
f.ex("A2", "Completar frases", "draw", "draw = um empate",
     "Scotland 0–0 England: the game was a ___.", instr="Complete")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Emparelhamento",
            ["a derby", "a final", "a break", "a draw"],
            ["a pause between parts of a season",
             "a game that ends with the same score",
             "the last game of a competition",
             "a game between two teams from the same city"],
            ["d", "c", "a", "b"],
            ["derby = um clássico d", "final = uma final c", "break = uma pausa a", "draw = um empate b"],
            instr="Emparelhe")
f.head("D　PAST SIMPLE", 25)
f.bridge("Reescreva no passado simples (o jogo já terminou).")
f.ex("B1", "Transformação", "England beat Australia 45–22.", "beat → beat (verbo irregular)",
     "England (beat) Australia 45–22 on November 8. → ___", instr="Reescreva")
f.ex("B1", "Transformação", "Scotland played England in 1872.", "play → played",
     "Scotland (play) England in 1872. → ___", instr="Reescreva")
f.ex("B1", "Transformação", "About 4,000 people watched the game.", "watch → watched",
     "About 4,000 people (watch) the game. → ___", instr="Reescreva")
f.ex("B1", "Transformação", "Sinner missed the ATP Finals.", "miss → missed",
     "Sinner (miss) the ATP Finals with a knee injury. → ___", instr="Reescreva")
f.end_report()

# col 3: image + fixtures
ix = COLX[3]
image(p, "football1872.jpg", ix, 200, CW, 470)
cy4 = caption(p, ix, 670, CW, "The first international: Scotland against England, November 30, 1872, at Hamilton Crescent, Glasgow. The game ended 0–0. The drawing is by William Ralston.",
              "William Ralston — public domain, via Wikimedia Commons")
v4 = Flow(p, [(ix, CW)], int(cy4) + 18, 2560, tag="P4-col3")
v4.box("DERBY WEEKEND　Fim de semana", [
    ("Fri Nov 27: Forest–Chelsea 20:00. Sat Nov 28: Man Utd–Brentford, Leeds–Coventry.", "serif", False, INK, 21.5, 1.42),
    ("Sun Nov 29: Everton–Liverpool 12:00, Arsenal–Man City 16:30.", "serif", False, INK, 21.5, 1.42),
    ("Rugby finals weekend: Fri Nov 27–Sun Nov 29, Twickenham.", "serif", False, INK, 21.5, 1.42),
], tsize=20.5)
v4.head("ONE SCREEN, TWO SCREENS", 25)
v4.para("The modern fan watches one game fully and follows the others on a phone. Try it in English: “The score is 1–0.” “Who scored?” “Liverpool are winning!” — short sentences, live English.", 22)
v4.bridge("Inglês de jogo: o placar, quem marcou, quem está na frente; frases curtas, como ao vivo.")
v4.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
