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
f.gloss("countdown＝真夜中前の最後の数秒。New Year's Eve＝12月31日。")
f.para("countdown＝真夜中前の最後の数秒。「Ten, nine, eight... the countdown begins.」", 23.5)
f.para("A2：「Four cities count down to midnight.」countdownはゼロで終わり、年が替わります。", 23.5)
f.para("やってみましょう：countdown / midnight / fireworks——「The countdown ends with fireworks.」", 23.5)

f.head("WORDS　B1　resolution", 28)
f.gloss("resolution＝新年に自分へする約束。")
f.para("resolution＝自分への約束。「My resolution is to read English every day.」", 23.5)
f.para("B1：「Will you keep your resolution?」keep a resolution＝約束を守ること。break it＝やめてしまうこと。", 23.5)
f.para("やってみましょう：「A small resolution is a good resolution.」", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will＋動詞＝未来。約束、計画、これから起こること。")
f.para("「The fireworks will light the castle. The parade will start at 1 p.m. I will read English every day.」（will——まだ起こっていないこと。）", 23.5)
f.para("ルール：will＋動詞。「In Gisborne on January 1, the sun will rise at 5:46.」疑問文：「Will you keep your resolution?」", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("過去形＝いつ起こったか。現在完了＝起こって、今も大事なこと。")
f.para("「On 29 December, the procession walked through the Old Town.」（過去形——日付があり、終わったこと。）「English has changed.」（現在完了——今も大事なこと。）", 23.5)
f.para("ルール：過去形＝いつ起こったか。現在完了＝起こって、今も大事なこと。「The swim began in 1920.」「The swim has run since 1920.」", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("受動態＝be＋過去分詞。行為者が大事でないときに使います。")
f.para("「Three matches are played on Tuesday. The list is published in The Gazette. The holiday is moved to Monday.」受動態は、した人ではなく物を先に置きます。", 23.5)
f.para("ルール：be＋過去分詞。「They play three matches.」→「Three matches are played.」行為者が大事でないときに受動態を使います。", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("仮定法過去（second conditional）＝if＋過去形、would＋動詞。想像のことに使います。")
f.para("「If New Year were in summer everywhere, the swimmers would be warm. If every match were on television, the seats would empty.」if＝これを想像すれば、ああなる、という形です。", 23.5)

f.para("やってみましょう：「If the parade were in summer, the dancers would be warm.」「If I were in Edinburgh, I would carry a torch.」想像のことでも、本物の英語です。")
f.head("WORDS　B2　service", 28)
f.gloss("service＝長い時間をかけた、他の人のための仕事。")
f.para("service＝他の人のための仕事。「Twenty years of service」は叙勲リストを4語で表します。この語は店やレストランでの接客も意味しますが、6ページでは、公に感謝される小さな仕事の人生を意味します。", 23.5)
f.para("やってみましょう：「Her service to the town lasted thirty years.」大事なのは長さです。serviceは瞬間ではなく年で測ります。", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("ゴールデンセンテンス（本紙自身の言葉）——覚えれば、あなたもこう書けます。")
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
    f.para(f"——本号の{src.replace('P', '')}ページより。", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("次の言葉で空欄を埋めましょう：midnights / page / fire / rounds / year / code / times / capitals。")
f.ex("A2", "ゴールデンセンテンスの空欄", "midnights", "midnights＝夜中の12時のこと",
     "“One night, four ___.”", instr="空欄を埋める")
f.ex("B1", "ゴールデンセンテンスの空欄", "page", "page＝紙の片面のことです",
     "“A new year, a clean ___.”", instr="空欄を埋める")
f.ex("A2", "ゴールデンセンテンスの空欄", "fire", "fire＝炎と光のことです",
     "“Four days of ___, then the light comes back.”", instr="空欄を埋める")
f.ex("B1", "ゴールデンセンテンスの空欄", "rounds", "rounds＝試合のまとまり",
     "“Three ___ in six days.”", instr="空欄を埋める")
f.ex("B1", "ゴールデンセンテンスの空欄", "year", "year＝12か月のことです",
     "“The ___ turns, and all of them start again.”", instr="空欄を埋める")
f.ex("B2", "ゴールデンセンテンスの空欄", "code", "code＝意味のある文字の並び",
     "“The ___ is not hard. The country is in the details.”", instr="空欄を埋める")
f.ex("A2", "ゴールデンセンテンスの空欄", "times", "times＝4つの真夜中のこと",
     "“Happy New Year — four ___.”", instr="空欄を埋める")
f.ex("A2", "ゴールデンセンテンスの空欄", "capitals", "capitals＝首都のことです",
     "“Two ___, two ways to say the same thing.”", instr="空欄を埋める")
f.head("ERROR CLINIC", 28)
f.ex("A2", "間違い直し", "Correct: Three matches are played on Tuesday.", "matchesはareを取ります",
     "“Three matches is played on Tuesday.” (wrong verb)", instr="直しましょう")
f.ex("A2", "間違い直し", "Correct: New Year's Eve is on Thursday.", "大晦日はisを取ります",
     "“New Year's Eve are on Thursday.” (wrong verb)", instr="直しましょう")
f.ex("B1", "間違い直し", "Correct: The fireworks light the castle.", "fireworksはlightです",
     "“The fireworks lights the castle.” (wrong verb)", instr="直しましょう")
f.ex("B2", "間違い直し", "Correct: If New Year were in summer, the swimmers would be warm.", "想像のことは過去形を取ります",
     "“If New Year is in summer, the swimmers would be warm.” (wrong tense)", instr="直しましょう")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "1772年ごろ、ジョシュア・レノルズ卿が描いたサミュエル・ジョンソン。ジョンソンは最初の本格的な英語辞書を書き、このページは動詞を整理します。",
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
v7.para("VOL.9はVOL.10からの本物の手紙を約束しました。締切までに手紙は届きませんでした。このページは約束を開いたままにします。あなたの手紙、3文、5文のレビューを編集部へ送ってください。本物の手紙は、あなたが許可した場合のみ名前と都市とともに、VOL.11からここに掲載されます。", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("この手紙は形を示すためだけに編集者が書いたものです。読者の手紙ではありません。本物の手紙がまだ届いていないため、名前も都市もありません。", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the four midnights story with my class. We talked about the numbers together — four cities, 31 days, 60 hours of rest. My question: why is January 2 a holiday in Scotland? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.11", 25)
v7.para("The Sydney Pink Test from Monday, January 4, the World Junior medal games on Tuesday, January 5, the darts final result — and your letters. See you in VOL.11.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
