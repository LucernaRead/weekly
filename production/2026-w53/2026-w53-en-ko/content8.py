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
    ("A2", "Thursday", "새해 전날은 12월 31일 목요일이에요"),
    ("A2", "writes", "writes = 3인칭 단수예요"),
    ("A2", "count", "count = 복수 주어예요"),
    ("A2", "play", "play = 복수 주어예요"),
    ("B1", "starts", "starts = 3인칭 단수예요"),
    ("B1", "writes", "writes = 3인칭 단수예요"),
    ("B1", "sail", "sail = 복수 주어예요"),
    ("B1", "watches", "watches = 3인칭 단수예요"),
]
cnums = [reg_ex(lv, "빈칸 채우기", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following the new year. On ({cnums[0]})___ evening, December 31, she watches the fireworks with her class. On Friday, she reads about Hogmanay. She learns a new word: a countdown is the last seconds before midnight. She ({cnums[1]})___ the word in her notebook. On Saturday, she writes a sentence: “Four cities ({cnums[2]})___ down to midnight, and the teams ({cnums[3]})___ on January 2.” Her teacher smiles: “The parade ({cnums[4]})___ at 1 p.m.” Maya ({cnums[5]})___ the numbers in her notebook: the yachts ({cnums[6]})___ 628 nautical miles. On Sunday, she ({cnums[7]})___ the darts final with her family. And on Monday, she sends her three sentences about the week to the newsroom.", 21.5)
bf.bridge("선택지:")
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
    ("A2", "C", "12월 29일에는 경기가 세 개예요", "Premier League matches on Tuesday, December 29: ... A. one　B. seven　C. three"),
    ("A2", "B", "새해 전날은 12월 31일 목요일이에요", "New Year's Eve is on... A. Fri, Jan 1　B. Thu, Dec 31　C. Sun, Jan 3"),
    ("A2", "C", "새해 첫날은 1월 1일 금요일이에요", "New Year's Day is on... A. Thu, Dec 31　B. Mon, Jan 4　C. Fri, Jan 1"),
    ("A2", "B", "호그마네이는 12월 29일에 시작해요", "Hogmanay in Edinburgh begins on... A. Dec 25　B. Tue, Dec 29　C. Jan 1"),
    ("A2", "A", "런던 퍼레이드는 오후 1시에 시작해요", "The London parade starts at... A. 1 p.m.　B. 8 p.m.　C. midnight"),
    ("B1", "B", "캐나다는 12월 31일에 체코와 경기해요", "Canada play Czechia on... A. Dec 28　B. Thu, Dec 31　C. Jan 2"),
    ("B1", "D", "다트 우승자는 100만 파운드를 받아요", "The darts winner takes... A. £5 million　B. £60,000　C. £31,000　D. £1 million"),
    ("B1", "A", "라두카누는 패리와 경기해요", "Raducanu's comeback match is against... A. Diane Parry　B. a Canadian　C. an Australian"),
    ("B1", "B", "다트 결승은 1월 3일 일요일이에요", "The darts final is on... A. Jan 1　B. Sun, Jan 3　C. Dec 31"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "객관식", k, nt, body, size=20.5)

bf.head("C　READING", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Thursday, December 31, his class is reading about the four midnights. “Auckland goes first,” he says. “And the countdown is the same in every city.” The class asks: “Is Toronto last?” “Yes,” says Tom. “And a resolution is a promise to yourself. Dry January runs for 31 days.” Then Tom opens the second story: “On Friday, the swimmers run into the cold sea in Vancouver.” The children smile — Tom is holding a toy boat.", 21.5)
read_qs = [
    ("B1", "A", "톰은 맨체스터의 교사예요", "Tom is... A. a teacher in Manchester　B. a student　C. a reporter"),
    ("B1", "B", "오클랜드가 가장 먼저 맞이해요", "The first midnight is in... A. Toronto　B. Auckland　C. London"),
    ("B1", "C", "톰은 장난감 배를 들고 있어요", "Tom is holding... A. a dart　B. a football　C. a toy boat"),
    ("B1", "B", "Dry January는 31일 동안 이어져요", "Dry January runs for... A. 7 days　B. 31 days　C. 60 days"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "객관식", k, nt, body, size=20.5)

bf.head("D　SENTENCES", 24, gap=8)
d_items = [
    ("B1", "The list will be published in The Gazette.", "will + 동사예요",
     "Will future: “The list (be published) in The Gazette.” → ___"),
    ("B1", "Three matches are played on Tuesday.", "are + 과거분사예요",
     "Passive: “Three matches (play) on Tuesday.” → ___"),
    ("B1", "colder", "cold → colder",
     "Comparative: “Toronto is ___ than Auckland at New Year.”"),
    ("B2", "Everybody sang Auld Lang Syne.", "sing → sang",
     "Past simple: “Everybody (sing) Auld Lang Syne.” → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "문장 완성", k, nt, body, size=20.5)

bf.head("E　PARAPHRASE", 24, gap=8)
e_items = [
    ("B2", "We learn the names in late December.", "자기 말로 바꿔 말해 보세요",
     "Say it in your own words: “The list is published in late December.”"),
    ("B2", "The parade walks from Piccadilly to Westminster.", "자기 말로 바꿔 말해 보세요",
     "Say it in your own words: “The parade starts at Piccadilly and ends at Westminster.”"),
    ("B2", "In Britain, days grow longer after Dec 21.", "자기 말로 바꿔 말해 보세요",
     "Say it in your own words: “In Britain, the days get longer after Dec 21.”"),
    ("B1", "The holiday moves to Monday.", "자기 말로 바꿔 말해 보세요",
     "Say it in your own words: “Scotland's holiday is on Monday this year.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "바꿔 말하기", k, nt, body, size=20.5)

bf.head("F　WORDS", 24, gap=8)
bf.match_set("A2", "단어 연결하기",
             ["a countdown", "a resolution", "Hogmanay", "fireworks"],
             ["lights in the sky",
              "a promise to yourself",
              "the last seconds before midnight",
              "New Year in Scotland"],
             ["c", "b", "d", "a"],
             ["countdown c", "resolution b", "Hogmanay d", "fireworks a"],
             instr="단어 연결하기")

dlg_defs = [
    ("A2", "Sunday", "결승은 일요일에 열려요"),
    ("A2", "start", "start = 결승이 시작돼요"),
    ("A2", "seats", "seats = 앉는 자리예요"),
    ("A2", "popcorn", "popcorn = 결승을 위한 거예요"),
    ("A2", "evening", "evening = 오후 6시 이후예요"),
]
gnums = [reg_ex(lv, "대화", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE", 24, gap=8)
bf.para(f"— Good evening! Two tickets for the darts final, please. — Saturday or Sunday? — ({gnums[0]})___, please — January 3. — Here you are. — Thank you. What time does it ({gnums[1]})___? — At 8 p.m. — Are the ({gnums[2]})___ good? — Yes, near the middle. — Do you sell ({gnums[3]})___? — Yes, popcorn and drinks. — Thank you. Good ({gnums[4]})___! — Goodbye!", 21.5)
bf.para(f"단계: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.head("CHECK YOURSELF", 24, gap=8)
bf.para("정답을 보기 전에 답을 세어 보세요. 어느 면이 가장 어려웠나요? 시계, 불, 서훈 중 무엇인가요? 그 면을 다시 읽고 글쓰기에 도전해 보세요. 매일 작은 걸음이에요.", 21.5)
bf.end_report()

wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "글쓰기", "open question — see the writing box; model text in the box", "내용 점수로 채점해요")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "짧은 글을 써 보세요. 80–100단어예요: “Is a New Year resolution a good idea?” 정답은 하나가 아니에요. 모범 글은 아래에 있어요. 결심을 세우나요, 올해 결심은 무엇인가요, 누구에게 말하나요? 그리고 다른 나라의 새해에 대해 한 문장을 써 보세요. 가장 좋은 글은 VOL.11에 실려요. 7면 “Readers' Corner”예요.", 21.5, "serif", False, INK, ww, 1.45)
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
p.text(MX, ky + 26, "ANSWERS　모든 정답과 간단한 설명(1–8면), 짧은 해설 73개", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— 제 {pg} 면 —", 17, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"] and (pg == 8 or len(e["note"]) <= 12 or e["type"] in ("틀린 곳 고치기", "차트 읽기")):
            s += f" ({e['note']})"
        parts.append(s)
    kf.para("　".join(parts), 15, "sans", False, INK, 1.3, 8)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
