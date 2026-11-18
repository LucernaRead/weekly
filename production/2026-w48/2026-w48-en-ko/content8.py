# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TEST (all levels) =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EXERCISES & ANSWERS　연습과 정답", "The Lucerna", "ALL LEVELS　Test yourself　실력 테스트")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "Thursday", "목요일, 11월 26일"),
    ("A2", "writes", "writes, 3인칭 단수"),
    ("A2", "last", "last는 현재형"),
    ("A2", "started", "started는 과거형"),
    ("B1", "writes", "writes, 3인칭 단수"),
    ("B1", "change", "change는 현재형"),
    ("B1", "lights", "light 3인칭 단수는 lights"),
    ("B1", "sends", "send 3인칭 단수는 sends"),
]
cnums = [reg_ex(lv, "빈칸 채우기", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE　빈칸 채우기", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following the sales. On ({cnums[0]})___ morning, November 26, she watches Zootropolis 2 with her class. On Friday, she reads the news about Black Friday. She learns a new word: a bargain is a thing bought for less than usual. She ({cnums[1]})___ the word in her notebook. On Saturday, she writes a sentence: “Black Friday is one day, but the sales ({cnums[2]})___ all month.” Her teacher smiles: “The shops ({cnums[3]})___ their sales on October 28.” Maya ({cnums[4]})___ the prices in her notebook: the shops ({cnums[5]})___ their prices every day. On Sunday, she ({cnums[6]})___ an advent candle with her family. And on Monday, she ({cnums[7]})___ her three sentences about the week to the newsroom.", 21.5)
bf.bridge("선택지:")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. Monday · B. Thursday · C. Friday",
    "A. write · B. writes · C. is wrote",
    "A. lasts · B. last · C. lasting",
    "A. started · B. start · C. starting",
    "A. write · B. writes · C. writing",
    "A. changes · B. changed · C. change",
    "A. lighting · B. light · C. lights",
    "A. sends · B. send · C. sending",
]):
    bf.para(f"{n}. [{lv}] {opts}", 19.5, "sans", False, INK, 1.32, 2)

# ---- B. single choice ----
bf.head("B　MULTIPLE CHOICE　객관식", 24, gap=8)
mcq = [
    ("A2", "B", "아마존 대세일 12일", "How many days is Amazon's Black Friday Week? A. 7 · B. 12 · C. 30"),
    ("A2", "A", "블랙프라이데이는 11월 27일", "Black Friday 2026 is on... A. Fri, Nov 27 · B. Thu, Nov 26 · C. Mon, Nov 30"),
    ("A2", "C", "Which?가 175개 상품을 조사했다", "How many products did Which? track in 2024? A. 12 · B. 88 · C. 175"),
    ("A2", "B", "《주토피아 2》 11월 26일", "“Zootropolis 2” opens on... A. Nov 21 · B. Thu, Nov 26 · C. Nov 29"),
    ("A2", "A", "대림 제1주일은 11월 29일", "The first Sunday of Advent is... A. Nov 29 · B. Dec 25 · C. Nov 22"),
    ("B1", "B", "네이션스 챔피언십 결승은 11월 29일", "The Nations Championship final is on... A. Nov 21 · B. Sun, Nov 29 · C. Nov 27"),
    ("B1", "A", "100파운드 에너지 지원", "The Budget gives £100 for... A. winter energy bills · B. new films · C. football tickets"),
    ("B1", "B", "첫 국제 경기는 0–0", "The first international was... A. England 1–0 Scotland · B. Scotland 0–0 England · C. England 4–1 Scotland"),
    ("B1", "C", "성 안드레아의 날은 11월 30일", "St Andrew's Day is on... A. Sun, Nov 29 · B. Fri, Nov 27 · C. Mon, Nov 30"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "객관식", k, nt, body, size=20.5)

# ---- C. reading ----
bf.head("C　READING　읽기 이해", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, November 16, his class is reading about Black Friday. “The sales started in October,” he says. “And Black Friday is on November 27.” The class asks: “Is a bargain always a bargain?” “No,” says Tom. “Check the price first. Which? found no product at its cheapest price on the day.” Then Tom opens the second story: “On Sunday, Advent begins.” The children smile — Tom is holding an advent calendar with 24 little doors.", 21.5)
read_qs = [
    ("B1", "B", "톰은 맨체스터에서 가르친다", "Tom is... A. a student · B. a teacher in Manchester · C. a reporter"),
    ("B1", "A", "세일은 10월에 시작됐다", "The sales started in... A. October · B. December · C. January"),
    ("B1", "C", "톰은 대림절 달력을 들고 있다", "Tom is holding... A. a turkey · B. a football · C. an advent calendar"),
    ("B1", "B", "톰의 반은 블랙프라이데이에 대해 읽고 있다", "Tom's class is reading about... A. the Ashes · B. Black Friday · C. the film"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "읽기 이해", k, nt, body, size=20.5)

# ---- D. sentence building ----
bf.head("D　SENTENCES　문장 완성과 바꾸기", 24, gap=8)
d_items = [
    ("B1", "The shops will open early on Friday.", "will + 동사 원형",
     "Will future: “The shops (open) early on Friday.” → ___"),
    ("B1", "The sales started in October.", "start → started",
     "Past simple: “The sales (start) in October.” → ___"),
    ("B1", "more", "more than, 비교급",
     "Comparative: “£100 is ___ than £5.”"),
    ("B2", "whether", "whether = ~인지",
     "Whether: “Nobody knows ___ the price will fall.”"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "문장 완성", k, nt, body, size=20.5)

# ---- E. translation ----
bf.head("E　TRANSLATION　번역", 24, gap=8)
e_items = [
    ("B2", "블랙프라이데이는 11월 27일입니다。", "Black Friday=블랙프라이데이",
     "번역：“Black Friday is on November 27.”"),
    ("B2", "대림절은 11월 29일에 시작합니다。", "Advent=대림절",
     "번역：“Advent begins on November 29.”"),
    ("B2", "예산은 계획이지, 선물이 아닙니다。", "budget=예산",
     "번역：“A budget is a plan, not a present.”"),
    ("B1", "정글에서는 별 하나가 밥 한 끼입니다。", "a star=별 하나",
     "번역：“In the jungle, a star is a meal.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "번역", k, nt, body, size=20.5)

# ---- F. matching ----
bf.head("F　WORDS　단어 짝짓기", 24, gap=8)
bf.match_set("A2", "단어 짝짓기",
             ["a bargain", "a budget", "a trial", "a draw"],
             ["a game that ends with the same score",
              "a thing bought for less than usual",
              "the government's plan for the year",
              "a challenge that wins food"],
             ["b", "c", "d", "a"],
             ["bargain=알뜰 구매 b", "budget=예산 c", "trial=도전 과제 d", "draw=무승부 a"],
             instr="짝짓기")

# ---- G. dialogue (register first) ----
dlg_defs = [
    ("A2", "row", "row = 한 줄 좌석"),
    ("A2", "film", "film = 영화"),
    ("A2", "popcorn", "popcorn = 팝콘"),
    ("A2", "show", "show = 상영"),
    ("A2", "Thursday", "Thursday = 목요일"),
]
gnums = [reg_ex(lv, "대화 완성", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE　대화 완성", 24, gap=8)
bf.para(f"— Two tickets for Zootropolis 2, please. — Which ({gnums[0]})___? — The front row, please. — Here you are. Is this the ({gnums[1]})___ about Judy and Nick? — Yes, the rabbit and the fox. — One large ({gnums[2]})___ and two drinks, please. — What time is the next ({gnums[3]})___? — At eight. — And the film opens on ({gnums[4]})___, November 26? — Yes, Thursday. Enjoy the film!", 21.5)
bf.para(f"Levels: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.end_report()

# ---- writing strip ----
wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "쓰기", "열린 문제 — 기준은 쓰기 칸에, 모범 답안은 8면 쓰기 칸 안에", "기준 항목대로 채점해요")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING　쓰기 [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “My Friday, November 27”. Tell us: did you go shopping, what did you buy, what did you watch on television, what did you read about the Budget — and one sentence about the film on Saturday. The best texts will appear in VOL.6 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
p.para(wx, wy + 190, "영어로 80–100단어 쓰세요: 「나의 11월 27일 금요일」. 쇼핑하러 갔는지, 무엇을 샀는지, 저녁에 텔레비전으로 무엇을 봤는지, 예산에 대해 무엇을 읽었는지 쓰고, 토요일 영화에 대해 한 문장을 더 쓰세요。", 20, "sans", False, GREY, ww, 1.4)
mx2, mw2 = span_x(2, 2)
image(p, "readingroom.jpg", mx2, wy, mw2, 110)
p.text(mx2, wy + 128, "The Main Reading Room, Library of Congress — Carol M. Highsmith, public domain.", 15.5, "sans", False, GREY)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL　모범 답안", 23, "sans", True, OLIVE)
MODEL_TEXT = "On Friday, November 27, I went shopping with my mother. The shops opened early, and the streets were full. I bought a book for £5 — a real bargain! In the evening, we watched the jungle on television together with my family. On Saturday, we will watch the new Wicked film. On Sunday, Advent begins, and we will light the first candle. I read about the Budget in class: the government gives £100 to help with winter bills. It is a busy week of sales, films and stories — and I am learning to say it all in English."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

# ---- keys ----
ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　모든 정답과 간단한 설명(1–8면)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
PRINT_NOTES = [1, 2, 3, 4, 5, 9, 11, 12, 13, 14, 15, 21, 23, 27, 32, 35, 36, 37, 38, 45, 53, 55, 56, 57, 59, 66, 67, 68, 69, 71, 72, 76, 82, 83, 84, 85, 86, 87, 88, 89, 95, 96, 108, 109, 110, 111]
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— 제 {pg} 면 —", 17, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"] and (pg == 8 or e["n"] in PRINT_NOTES):
            s += f" ({e['note']})"
        parts.append(s)
    kf.para(" · ".join(parts), 13.5, "sans", False, INK, 1.26, 9)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
