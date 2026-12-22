# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8　TEST (all levels) =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EXERCISES & ANSWERS", "The Lucerna", "ALL LEVELS　Test yourself")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

cloze_defs = [
    ("A2", "Thursday", "大晦日は12月31日の木曜日です"),
    ("A2", "writes", "writes＝三人称単数"),
    ("A2", "count", "count＝複数主語"),
    ("A2", "play", "play＝複数主語"),
    ("B1", "starts", "starts＝三人称単数"),
    ("B1", "writes", "writes＝三人称単数"),
    ("B1", "sail", "sail＝複数主語"),
    ("B1", "watches", "watches＝三人称単数"),
]
cnums = [reg_ex(lv, "空欄補充", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following the new year. On ({cnums[0]})___ evening, December 31, she watches the fireworks with her class. On Friday, she reads about Hogmanay. She learns a new word: a countdown is the last seconds before midnight. She ({cnums[1]})___ the word in her notebook. On Saturday, she writes a sentence: “Four cities ({cnums[2]})___ down to midnight, and the teams ({cnums[3]})___ on January 2.” Her teacher smiles: “The parade ({cnums[4]})___ at 1 p.m.” Maya ({cnums[5]})___ the numbers in her notebook: the yachts ({cnums[6]})___ 628 nautical miles. On Sunday, she ({cnums[7]})___ the darts final with her family. And on Monday, she sends her three sentences about the week to the newsroom.", 21.5)
bf.bridge("選択肢：")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. Thursday　B. Sunday　C. Friday",
    "A. write　B. writes　C. is wrote",
    "A. counts　B. count　C. counting",
    "A. plays　B. play　C. playing",
    "A. start　B. starts　C. starting",
    "A. write　B. writes　C. writing",
    "A. sails　B. sail　C. sailing",
    "A. watching　B. watch　C. watches",
]):
    bf.para(f"{n}. [{lv}] {opts}", 19.5, "sans", False, INK, 1.32, 2)

bf.head("B　MULTIPLE CHOICE", 24, gap=8)
mcq = [
    ("A2", "C", "12月29日に3試合が行われます", "Premier League matches on Tuesday, December 29: ... A. one　B. seven　C. three"),
    ("A2", "B", "大晦日は12月31日（木）です", "New Year's Eve is on... A. Fri, Jan 1　B. Thu, Dec 31　C. Sun, Jan 3"),
    ("A2", "C", "元日は1月1日（金）です", "New Year's Day is on... A. Thu, Dec 31　B. Mon, Jan 4　C. Fri, Jan 1"),
    ("A2", "B", "ホグマナイは12月29日に始まります", "Hogmanay in Edinburgh begins on... A. Dec 25　B. Tue, Dec 29　C. Jan 1"),
    ("A2", "A", "ロンドンのパレードは午後1時開始です", "The London parade starts at... A. 1 p.m.　B. 8 p.m.　C. midnight"),
    ("B1", "B", "カナダは大晦日にチェコと対戦します", "Canada play Czechia on... A. Dec 28　B. Thu, Dec 31　C. Jan 2"),
    ("B1", "D", "ダーツ勝者は100万ポンドです", "The darts winner takes... A. £5 million　B. £60,000　C. £31,000　D. £1 million"),
    ("B1", "A", "ラドゥカヌはパリーと対戦します", "Raducanu's comeback match is against... A. Diane Parry　B. a Canadian　C. an Australian"),
    ("B1", "B", "ダーツ決勝は1月3日（日）です", "The darts final is on... A. Jan 1　B. Sun, Jan 3　C. Dec 31"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "選択問題", k, nt, body, size=20.5)

bf.head("C　READING", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Thursday, December 31, his class is reading about the four midnights. “Auckland goes first,” he says. “And the countdown is the same in every city.” The class asks: “Is Toronto last?” “Yes,” says Tom. “And a resolution is a promise to yourself. Dry January runs for 31 days.” Then Tom opens the second story: “On Friday, the swimmers run into the cold sea in Vancouver.” The children smile — Tom is holding a toy boat.", 21.5)
read_qs = [
    ("B1", "A", "トムはマンチェスターの教師です", "Tom is... A. a teacher in Manchester　B. a student　C. a reporter"),
    ("B1", "B", "オークランドが最初に迎えます", "The first midnight is in... A. Toronto　B. Auckland　C. London"),
    ("B1", "C", "トムはおもちゃの船を持っています", "Tom is holding... A. a dart　B. a football　C. a toy boat"),
    ("B1", "B", "Dry Januaryは31日間続きます", "Dry January runs for... A. 7 days　B. 31 days　C. 60 days"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "選択問題", k, nt, body, size=20.5)

bf.head("D　SENTENCES", 24, gap=8)
d_items = [
    ("B1", "The list will be published in The Gazette.", "will＋動詞",
     "Will future: “The list (be published) in The Gazette.” → ___"),
    ("B1", "Three matches are played on Tuesday.", "are＋過去分詞（受動態）",
     "Passive: “Three matches (play) on Tuesday.” → ___"),
    ("B1", "colder", "cold → colder",
     "Comparative: “Toronto is ___ than Auckland at New Year.”"),
    ("B2", "Everybody sang Auld Lang Syne.", "sing → sang",
     "Past simple: “Everybody (sing) Auld Lang Syne.” → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "文の完成", k, nt, body, size=20.5)

bf.head("E　PARAPHRASE", 24, gap=8)
e_items = [
    ("B2", "We learn the names in late December.", "自分の言葉で言い換える",
     "Say it in your own words: “The list is published in late December.”"),
    ("B2", "The parade walks from Piccadilly to Westminster.", "自分の言葉で言い換える",
     "Say it in your own words: “The parade starts at Piccadilly and ends at Westminster.”"),
    ("B2", "In Britain, days grow longer after Dec 21.", "自分の言葉で言い換える",
     "Say it in your own words: “In Britain, the days get longer after Dec 21.”"),
    ("B1", "The holiday moves to Monday.", "自分の言葉で言い換える",
     "Say it in your own words: “Scotland's holiday is on Monday this year.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "言い換え", k, nt, body, size=20.5)

bf.head("F　WORDS", 24, gap=8)
bf.match_set("A2", "言葉のマッチング",
             ["a countdown", "a resolution", "Hogmanay", "fireworks"],
             ["lights in the sky",
              "a promise to yourself",
              "the last seconds before midnight",
              "New Year in Scotland"],
             ["c", "b", "d", "a"],
             ["countdown c", "resolution b", "Hogmanay d", "fireworks a"],
             instr="言葉のマッチング")

dlg_defs = [
    ("A2", "Sunday", "決勝は日曜日に行われます"),
    ("A2", "start", "start＝決勝が始まる"),
    ("A2", "seats", "seats＝座る場所"),
    ("A2", "popcorn", "popcorn＝決勝のお供"),
    ("A2", "evening", "evening＝午後6時以降"),
]
gnums = [reg_ex(lv, "対話", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE", 24, gap=8)
bf.para(f"— Good evening! Two tickets for the darts final, please. — Saturday or Sunday? — ({gnums[0]})___, please — January 3. — Here you are. — Thank you. What time does it ({gnums[1]})___? — At 8 p.m. — Are the ({gnums[2]})___ good? — Yes, near the middle. — Do you sell ({gnums[3]})___? — Yes, popcorn and drinks. — Thank you. Good ({gnums[4]})___! — Goodbye!", 21.5)
bf.para(f"レベル：{gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.head("CHECK YOURSELF", 24, gap=8)
bf.para("答えを見る前に数えましょう。いちばん難しかったのはどのページですか——時計、火、それとも叙勲ですか。そのページをもう一度読んで、ライティングに挑戦しましょう。小さな一歩を、毎日。", 21.5)
bf.end_report()

wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "ライティング", "open question — see the writing box; model text in the box", "内容ポイントで採点")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "短い文を書きましょう（80–100語）：「Is a New Year resolution a good idea?」正解は一つではありません。モデル文は下記。抱負を立てますか、今年の抱負は何ですか、誰に伝えますか——そして他国の新年について1文。優れた作品はVOL.11に掲載されます（7ページ「Readers' Corner」）。", 21.5, "serif", False, INK, ww, 1.45)
mx2, mw2 = span_x(2, 2)
p.rect(mx2, wy, mw2, 140, fill="#f0eee5")
p.text(mx2 + 22, wy + 38, "WORDS FOR YOUR TEXT", 23, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 72, "a resolution — a clean page — every day — small steps — in summer heat — for their country.", 20, "serif", False, INK, mw2 - 44, 1.42)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL", 23, "sans", True, OLIVE)
MODEL_TEXT = "I think a New Year resolution is a good idea, if it is small. A clean page is exciting, but a big promise breaks in a week. My resolution this year is to read English every day, for ten minutes, with my morning coffee. I tell my sister, because a promise with a witness is stronger. In Scotland, people sing at the bells and visit their friends; in Auckland, the year begins in summer. One date, many beginnings. A resolution is a story you tell about next year — tell it small, and keep it."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　全ての答え（1–8ページ）、73問に短い注付き", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— {pg}ページ —", 17, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"] and (pg == 8 or len(e["note"]) <= 12 or e["type"] in ("間違い直し", "グラフ読解")):
            s += f" ({e['note']})"
        parts.append(s)
    kf.para("　".join(parts), 15, "sans", False, INK, 1.3, 8)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
