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
f.gloss("fixture＝一覧にある試合。Boxing Day＝12月26日。")
f.para("fixture = a match in the list. “Seven fixtures fill Boxing Day.” = seven matches are played on December 26.", 23.5)
f.para("A2: “The first fixture is at 12:30.” fixtureは、試合が入った日付のことです。", 23.5)
f.para("Try it: fixture / match / game — “Our next fixture is on Sunday.”", 23.5)

f.head("WORDS　B1　blackout", 28)
f.gloss("blackout＝土曜午後にイギリスのテレビでサッカーの生中継がないこと。")
f.para("blackout = a time with no live football on television. “The 3 p.m. matches are under the blackout.”", 23.5)
f.para("B1: “The blackout protects the stadiums.” The word also means a time with no electric light — but in football, it means no live television.", 23.5)
f.para("Try it: “The evening match is not under the blackout.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will＋動詞＝未来。約束、計画、これから起こること。")
f.para("The days will get longer. The winner will be announced on Christmas Day. The yachts will sail to Hobart. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “The sun will rise at 8:09.” Question: “Will it snow on Christmas Day?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("過去形＝いつ起こったか。現在完了＝起こって、今も大事なこと。")
f.para("Wham! were Christmas Number One in 2024. (Past simple — finished, with a date.) The songs have come back. (Present perfect — the news, no date.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The team was named on December 7.” “The team has been named.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("受動態＝be＋過去分詞。行為者が大事でないときに使います。")
f.para("Seven matches are played on Boxing Day. The winner will be announced at lunchtime. The holiday is moved to Monday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play seven matches.” → “Seven matches are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("仮定法過去（second conditional）＝if＋過去形、would＋動詞。想像のことに使います。")
f.para("If Boxing Day were in summer, the stadiums would be warm. If every match were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("ゴールデンセンテンス（本紙自身の言葉）——覚えれば、あなたもこう書けます。")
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
    f.para(f"——本号の{src.replace('P', '')}ページより。", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("次の言葉で空欄を埋めましょう：countries / light / episodes / song / Saturday / country / summer / leftovers。")
f.ex("A2", "ゴールデンセンテンスの空欄", "countries", "countries＝国々のことです",
     "“One day, four ___, four sports.”", instr="空欄を埋める")
f.ex("B1", "ゴールデンセンテンスの空欄", "light", "light＝暗さの反対の明るさ",
     "“The shortest day is not the end of the ___.”", instr="空欄を埋める")
f.ex("A2", "ゴールデンセンテンスの空欄", "episodes", "episodes＝シリーズの各話",
     "“Two ___ arrive with Christmas morning.”", instr="空欄を埋める")
f.ex("B1", "ゴールデンセンテンスの空欄", "song", "song＝歌詞のある音楽のことです",
     "“A Christmas ___ can come back every year.”", instr="空欄を埋める")
f.ex("B1", "ゴールデンセンテンスの空欄", "Saturday", "Saturday＝12月26日",
     "“Seven matches. One ___. A full house.”", instr="空欄を埋める")
f.ex("B2", "ゴールデンセンテンスの空欄", "summer", "summer＝暑い季節のことです",
     "“In December, the same date can mean winter and ___.”", instr="空欄を埋める")
f.ex("A2", "ゴールデンセンテンスの空欄", "country", "あなたの国",
     "“Young players, far from home, play for their ___.”", instr="空欄を埋める")
f.ex("A2", "ゴールデンセンテンスの空欄", "leftovers", "leftovers＝夕食の残り物",
     "“___ for lunch, sport all afternoon.”", instr="空欄を埋める")
f.head("ERROR CLINIC", 28)
f.ex("A2", "間違い直し", "Correct: Seven matches are played on Boxing Day.", "matchesはare",
     "“Seven matches is played on Boxing Day.” (wrong verb)", instr="直しましょう")
f.ex("A2", "間違い直し", "Correct: Boxing Day is on Saturday.", "Boxing Dayはis",
     "“Boxing Day are on Saturday.” (wrong verb)", instr="直しましょう")
f.ex("B1", "間違い直し", "Correct: The yachts sail to Hobart.", "yachtsはsail",
     "“The yachts sails to Hobart.” (wrong verb)", instr="直しましょう")
f.ex("B2", "間違い直し", "Correct: If Boxing Day were in summer, the stadiums would be warm.", "想像は過去形を取ります",
     "“If Boxing Day is in summer, the stadiums would be warm.” (wrong tense)", instr="直しましょう")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "1772年にジョシュア・レノルズ卿が描いたサミュエル・ジョンソン。ジョンソンは最初の本格的な英語辞書を書き、このページは動詞を整理します。",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “Seven fixtures fill Boxing Day.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “The blackout protects the stadiums.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If Boxing Day were in summer, the stadiums would be warm.”", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.8はVOL.9からの本物の手紙を約束しました。締切までに手紙は届きませんでした。このページは約束を開いたままにします。あなたの手紙、3文、5文のレビューを編集部へ送ってください。本物の手紙は、あなたが許可した場合のみ名前と都市とともに、VOL.10からここに掲載されます。", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("この手紙は形を示すためだけに編集者が書いたものです。読者の手紙ではありません。本物の手紙がまだ届いていないため、名前も都市もありません。", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Boxing Day story with my class. We talked about the numbers together — seven matches, 628 nautical miles, 7 hours 49 minutes of daylight. My question: why is December 26 called Boxing Day? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.10", 25)
v7.para("New Year's Eve on Thursday, December 31, the darts final on Sunday, January 3, the Boxing Day results in full — and your letters. See you in VOL.10.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
