# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND", "The Lucerna", "A2 → B2　Words of the week")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　vote", 28)
f.gloss("vote = 選ぶこと；a vote = 1票；a voter = 投票する人。")
f.para("vote = to choose by voting. “The public votes for the winner.” = the public chooses the winner.", 23.5)
f.para("A2: “Five of the nine awards are public votes.” A vote is one choice. A voter is the person who votes.", 23.5)
f.para("Try it: vote / voter / shortlist — “The shortlist is out. The voters vote on Sunday.”", 23.5)

f.head("WORDS　B1　chart", 28)
f.gloss("chart = 売れている曲のリスト；to top the charts = ナンバーワンになること。")
f.para("chart = the list of best-selling songs. “To top the charts” = to be Number One. “A chart hit” = a song in the charts.", 23.5)
f.para("B1: “Wham! topped the charts in 2023 and 2024.” With music, use chart: a chart hit, the charts, to top the charts.", 23.5)
f.para("Try it: “Olivia Rodrigo's single started at Number 8 in the charts.”", 23.5)

f.head("GRAMMAR　A2　present", 28)
f.gloss("時刻表、映画、番組は現在形を使います——未来のことでも。")
f.para("The final starts at 5:45 p.m. The film opens on Saturday. The darts start on Friday. For timetables, English uses the present simple — even for the future.", 23.5)
f.para("Rule: the present simple for fixed times. “The train leaves at 6.” “The show starts at 9.” Question: “What time does the final start?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("past simple = いつ起きたか；present perfect = 起きて、今も大切なこと。")
f.para("Moyin won Bake Off on November 24. (Past simple — finished.) Moyin has won Bake Off. (Present perfect — he won, and it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “Littler won in 2025.” “Littler has won two titles.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + 過去分詞。誰がしたかが大切でないときに使います。")
f.para("The winner will be announced at the ceremony. The final is played at Twickenham. The bid was passed by acclamation. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “FIFA confirmed the bid.” → “The bid was confirmed by FIFA.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + 過去形、would + 動詞。想像したことに使います。")
f.para("If I had £2,166, I would pay the bill. If the final were today, I would watch it. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("金の文（新聞自身の言葉）——覚えれば、あなたもこんなふうに書けます。")
gold = [
    ("On Sunday night, Britain votes — and the whole country watches.", "P1"),
    ("A timetable is a promise: more trains, more seats, more Sundays.", "P2"),
    ("The Christmas Number One is not a song. It is a race.", "P3"),
    ("France led 20–3 at half-time — and still had to win it in the 85th minute.", "P4"),
    ("At Ally Pally, Christmas starts with a dartboard.", "P5"),
    ("£2,166 is not only a number. It is a winter.", "P6"),
    ("A school that reads together learns together.", "P6"),
    ("A cake can be a landscape — and a student can be a champion.", "P3"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"—— From page {src.replace('P', '')} of this issue.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("空欄に次の語を入れましょう：vote / charts / starts / shortlist / was / would / whether / streams。")
f.ex("A2", "金の文を完成させる", "vote", "vote = 選ぶこと",
     "“The public ___ for the winner.”", instr="空欄に入れる")
f.ex("B1", "金の文を完成させる", "charts", "charts = 売れている曲のリスト",
     "“Last Christmas” topped the ___ in 2023 and 2024.", instr="空欄に入れる")
f.ex("A2", "present simpleで表す未来", "starts", "start → starts",
     "The final ___ at 5:45 p.m.", instr="空欄に入れる")
f.ex("B1", "金の文を完成させる", "shortlist", "shortlist = 最終候補者名",
     "The ___ comes out on Monday, December 7.", instr="空欄に入れる")
f.ex("B2", "受動態", "was", "was passed = 受動態",
     "The bid ___ passed by acclamation.", instr="空欄に入れる")
f.ex("B2", "条件法", "would", "would + 動詞",
     "If I had £2,166, I ___ pay the bill.", instr="空欄に入れる")
f.ex("B2", "節", "whether", "whether = if（わからないことについて）",
     "Nobody knows ___ Wham! will win again.", instr="空欄に入れる")
f.ex("A2", "文を完成させる", "streams", "stream = インターネットでの1回の再生",
     "Sales and ___ count until December 24.", instr="空欄に入れる")
f.head("ERROR CLINIC", 28)
f.ex("A2", "まちがいを直す", "Correct: The final is on Sunday.", "finalはisをとる",
     "“The final are on Sunday.” (wrong verb)", instr="直しましょう")
f.ex("A2", "まちがいを直す", "Correct: The winner will be announced on Sunday.", "受動態",
     "“The winner will announce on Sunday.” (wrong form)", instr="直しましょう")
f.ex("B1", "まちがいを直す", "Correct: £2,166 is a lot of money.", "金額はisをとる",
     "“£2,166 are a lot of money.” (wrong verb)", instr="直しましょう")
f.ex("B2", "まちがいを直す", "Correct: If I had £2,166, I would pay the bill.", "想像したことは過去形",
     "“If I have £2,166, I would pay the bill.” (wrong tense)", instr="直しましょう")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “The final is on Sunday.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£2,166 is a lot of money.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If I had £2,166, I would pay the bill.”", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.6はVOL.7から本物の手紙を約束しました。締め切りまでに手紙は届きませんでした。約束は続きます：あなたの手紙、3文、または5文の映画レビューを編集部へ送ってください。本物の手紙はVOL.8からここに載ります——名前と街は、あなたが教えてくれた場合のみ。", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("この手紙は、形を示すためだけに編集部が書いたものです。読者からの手紙ではありません。まだ本物の手紙が届いていないので、名前も街も書かれていません。", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the darts story with my class. We talked about the numbers together — 128 players, £1 million, 26%. My question: is a record still a record if nobody can beat it? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.8", 25)
v7.para("The Strictly final dances on Saturday, the Christmas Number One counting week opens on Friday, the schools break up on Friday — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
