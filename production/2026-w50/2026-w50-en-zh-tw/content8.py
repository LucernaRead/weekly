# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TEST (all levels) =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EXERCISES & ANSWERS", "The Lucerna", "ALL LEVELS　Test yourself")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "Sunday", "SPOTY 在星期日"),
    ("A2", "writes", "writes = 第三人稱單數"),
    ("A2", "starts", "starts = 第三人稱單數"),
    ("A2", "have", "have = 複數"),
    ("B1", "start", "start = 複數"),
    ("B1", "writes", "writes = 第三人稱單數"),
    ("B1", "change", "change = 現在簡單式"),
    ("B1", "watches", "watches = 第三人稱單數"),
]
cnums = [reg_ex(lv, "克漏字填空", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following SPOTY. On ({cnums[0]})___ morning, December 13, she watches the show with her class. On Monday, she reads the news about the shortlist. She learns a new word: a shortlist is the list of final names. She ({cnums[1]})___ the word in her notebook. On Tuesday, she writes a sentence: “The timetable ({cnums[2]})___ on December 13, and the trains ({cnums[3]})___ more seats.” Her teacher smiles: “The darts ({cnums[4]})___ on December 11.” Maya ({cnums[5]})___ the prices in her notebook: the shops ({cnums[6]})___ their prices every day. On Saturday, she ({cnums[7]})___ Strictly with her family. And on Sunday, she sends her three sentences about the week to the newsroom.", 21.5)
bf.bridge("選項：")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. Monday · B. Sunday · C. Friday",
    "A. write · B. writes · C. is wrote",
    "A. start · B. starts · C. starting",
    "A. is · B. have · C. has",
    "A. starts · B. start · C. starting",
    "A. write · B. writes · C. writing",
    "A. changes · B. changed · C. change",
    "A. watching · B. watch · C. watches",
]):
    bf.para(f"{n}. [{lv}] {opts}", 19.5, "sans", False, INK, 1.32, 2)

# ---- B. single choice ----
bf.head("B　MULTIPLE CHOICE", 24, gap=8)
mcq = [
    ("A2", "C", "飛鏢比賽有 128 名選手", "How many players are in the World Darts Championship? A. 48 · B. 19 · C. 128"),
    ("A2", "B", "SPOTY 在 12 月 13 日星期日", "The SPOTY show is on... A. Fri, Dec 11 · B. Sun, Dec 13 · C. Sun, Dec 6"),
    ("A2", "C", "2035 年女子世界盃有 48 支球隊", "How many teams will play at the 2035 Women's World Cup? A. 12 · B. 19 · C. 48"),
    ("A2", "B", "《動物方城市2》於 11 月 28 日星期六上映", "“Zootropolis 2” opened on... A. Nov 21 · B. Sat, Nov 28 · C. Dec 25"),
    ("A2", "A", "學校於 12 月 18 日星期五放假", "Schools break up on... A. Fri, Dec 18 · B. Tue, Dec 1 · C. Sun, Dec 13"),
    ("B1", "B", "統計週於 12 月 24 日結束", "The Christmas Number One counting week ends... A. Dec 18 · B. Dec 24 · C. Dec 25"),
    ("B1", "B", "帳單上漲 443 英鎊", "The energy bill rises by how much money... A. 26% · B. £443 · C. £100"),
    ("B1", "D", "龐德蘭於 11 月 25 日進入破產管理", "Poundland entered administration on... A. Nov 23 · B. Dec 13 · C. Nov 30 · D. Nov 25"),
    ("B1", "A", "《舞動奇蹟》準決賽在 12 月 12 日星期六", "The Strictly semi-final is on... A. Sat, Dec 12 · B. Sun, Dec 13 · C. Sat, Dec 5"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "選擇題", k, nt, body, size=20.5)

# ---- C. reading ----
bf.head("C　READING", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, December 7, his class is reading about SPOTY. “Harry Kane won the Ballon d'Or,” he says. “And the shortlist comes out today.” The class asks: “Is a shortlist always short?” “Yes,” says Tom. “And a record is the best result ever. France beat South Africa 40–34 — a first final.” Then Tom opens the second story: “On Friday, the darts start.” The children smile — Tom is holding a dart.", 21.5)
read_qs = [
    ("B1", "B", "湯姆是曼徹斯特的一名老師", "Tom is... A. a student · B. a teacher in Manchester · C. a reporter"),
    ("B1", "C", "入圍名單於 12 月 7 日星期一公布", "The SPOTY shortlist comes out on... A. December 13 · B. Sunday · C. Monday, December 7"),
    ("B1", "C", "湯姆手裡拿著一支飛鏢", "Tom is holding... A. a turkey · B. a football · C. a dart"),
    ("B1", "B", "湯姆的班正在讀 SPOTY 的文章", "Tom's class is reading about... A. the darts · B. SPOTY · C. the films"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "選擇題", k, nt, body, size=20.5)

# ---- D. sentence building ----
bf.head("D　SENTENCES", 24, gap=8)
d_items = [
    ("B1", "The final will start at 5:45 p.m.", "will + 動詞",
     "Will future: “The final (start) at 5:45 p.m.” → ___"),
    ("B1", "France beat South Africa 40–34.", "beat → beat（不規則）",
     "Past simple: “France (beat) South Africa 40–34.” → ___"),
    ("B1", "more", "more than = 比較級",
     "Comparative: “£2,166 is ___ than £1,723.”"),
    ("B2", "The bid was passed by acclamation.", "was/were + 過去分詞",
     "Passive: “The bid (pass) by acclamation.” → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "完成句子", k, nt, body, size=20.5)

# ---- E. paraphrase ----
bf.head("E　PARAPHRASE", 24, gap=8)
e_items = [
    ("B2", "The show comes from Salford, live.", "用你自己的話說",
     "Say it in your own words: “The show is live from Salford.”"),
    ("B2", "We learn the shortlist on Monday.", "用你自己的話說",
     "Say it in your own words: “The shortlist comes out on Monday.”"),
    ("B2", "The bill goes up by 26%.", "用你自己的話說",
     "Say it in your own words: “The bill rises by 26%.”"),
    ("B1", "The schools close for Christmas on December 18.", "用你自己的話說",
     "Say it in your own words: “The schools break up on December 18.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "改寫", k, nt, body, size=20.5)

# ---- F. matching ----
bf.head("F　WORDS", 24, gap=8)
bf.match_set("A2", "詞語配對",
             ["a final", "a shortlist", "a timetable", "a try"],
             ["five points in rugby",
              "the list of train times",
              "the last game of a competition",
              "the list of final names"],
             ["c", "d", "b", "a"],
             ["決賽 c", "入圍名單 d", "時刻表 b", "達陣 a"],
             instr="詞語配對")

# ---- G. dialogue (register first) ----
dlg_defs = [
    ("A2", "Christmas", "在聖誕節前到達"),
    ("A2", "Monday", "最後寄件日是星期一"),
    ("A2", "Friday", "12 月 18 日是星期五"),
    ("A2", "stamps", "stamps = 寄信用"),
    ("A2", "tomorrow", "tomorrow = 第二天"),
]
gnums = [reg_ex(lv, "對話", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE", 24, gap=8)
bf.para(f"— Good morning! I want to post this parcel. — Second Class or First Class? — First Class, please. — Here you are. — Thank you. Will it arrive by ({gnums[0]})___? — Yes, by Monday. — And the last posting day is ({gnums[1]})___? — Monday, December 21. — I will post it on ({gnums[2]})___, December 18. — Good idea. — Do you sell ({gnums[3]})___? — Yes, Christmas stamps. — I'll take ten, please. — Here you are. — Thank you. See you ({gnums[4]})___! — Goodbye!", 21.5)
bf.para(f"Levels: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.end_report()

# ---- writing strip ----
wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "寫作", "開放題：見寫作框；範文在框內", "按內容要點評分")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “Should schools make time to read for pleasure?” Tell us: do you like to read for pleasure, what do you read, when do you read — and one sentence about the new reading plan. The best texts will appear in VOL.8 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
mx2, mw2 = span_x(2, 2)
image(p, "readingroom.jpg", mx2, wy, mw2, 110)
p.text(mx2, wy + 128, "The Main Reading Room, Library of Congress — Carol M. Highsmith, public domain.", 15.5, "sans", False, GREY)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL", 23, "sans", True, OLIVE)
MODEL_TEXT = "I think schools should make time to read for pleasure. I read every night before bed — usually a story about sport or a funny book. Reading for pleasure is not homework: nobody tests me, and I can stop when I want. At school, we read extracts from books, but we never finish one. If we had twenty minutes a day to read what we like, more of us would love books. The new plan says daily reading time in primary schools — and I hope it comes to my school too. A school that reads together learns together."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

# ---- keys ----
ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　全部答案及簡要註解（第 1–8 頁）", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— 第{pg}頁 —", 17, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"] and (pg == 8 or len(e["note"]) <= 12 or e["type"] in ("改正錯誤", "讀圖表")):
            s += f" ({e['note']})"
        parts.append(s)
    kf.para(" · ".join(parts), 15, "sans", False, INK, 1.3, 8)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
