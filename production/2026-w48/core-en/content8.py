# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TEST (all levels) =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EXERCISES & ANSWERS　练习与答案", "The Lucerna", "ALL LEVELS　Test yourself　自测")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "Thursday", "周四 11 月 26 日"),
    ("A2", "writes", "writes 三单"),
    ("A2", "last", "last 现在时"),
    ("A2", "started", "started 过去时"),
    ("B1", "writes", "writes 三单"),
    ("B1", "change", "change 现在时"),
    ("B1", "lights", "lights 三单"),
    ("B1", "sends", "sends 三单"),
]
cnums = [reg_ex(lv, "完形填空", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE　完形填空", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following the sales. On ({cnums[0]})___ morning, November 26, she watches Zootropolis 2 with her class. On Friday, she reads the news about Black Friday. She learns a new word: a bargain is a thing bought for less than usual. She ({cnums[1]})___ the word in her notebook. On Saturday, she writes a sentence: “Black Friday is one day, but the sales ({cnums[2]})___ all month.” Her teacher smiles: “The shops ({cnums[3]})___ their sales on October 28.” Maya ({cnums[4]})___ the prices in her notebook: the shops ({cnums[5]})___ their prices every day. On Sunday, she ({cnums[6]})___ an advent candle with her family. And on Monday, she ({cnums[7]})___ her three sentences about the week to the newsroom.", 21.5)
bf.bridge("选项：")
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
bf.head("B　MULTIPLE CHOICE　单选", 24, gap=8)
mcq = [
    ("A2", "B", "亚马逊大促 12 天", "How many days is Amazon's Black Friday Week? A. 7 · B. 12 · C. 30"),
    ("A2", "A", "黑色星期五 11 月 27 日", "Black Friday 2026 is on... A. Fri, Nov 27 · B. Thu, Nov 26 · C. Mon, Nov 30"),
    ("A2", "C", "Which? 追踪 175 件商品", "How many products did Which? track in 2024? A. 12 · B. 88 · C. 175"),
    ("A2", "B", "《疯狂动物城 2》11 月 26 日", "“Zootropolis 2” opens on... A. Nov 21 · B. Thu, Nov 26 · C. Nov 29"),
    ("A2", "A", "将临期第一主日 11 月 29 日", "The first Sunday of Advent is... A. Nov 29 · B. Dec 25 · C. Nov 22"),
    ("B1", "B", "国家锦标赛决赛 11 月 29 日", "The Nations Championship final is on... A. Nov 21 · B. Sun, Nov 29 · C. Nov 27"),
    ("B1", "A", "100 英镑能源补贴", "The Budget gives £100 for... A. winter energy bills · B. new films · C. football tickets"),
    ("B1", "B", "首场国际赛 0–0", "The first international was... A. England 1–0 Scotland · B. Scotland 0–0 England · C. England 4–1 Scotland"),
    ("B1", "C", "圣安德鲁日 11 月 30 日", "St Andrew's Day is on... A. Sun, Nov 29 · B. Fri, Nov 27 · C. Mon, Nov 30"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "单选", k, nt, body, size=20.5)

# ---- C. reading ----
bf.head("C　READING　阅读理解", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, November 16, his class is reading about Black Friday. “The sales started in October,” he says. “And Black Friday is on November 27.” The class asks: “Is a bargain always a bargain?” “No,” says Tom. “Check the price first. Which? found no product at its cheapest price on the day.” Then Tom opens the second story: “On Sunday, Advent begins.” The children smile — Tom is holding an advent calendar with 24 little doors.", 21.5)
read_qs = [
    ("B1", "B", "汤姆在曼彻斯特教书", "Tom is... A. a student · B. a teacher in Manchester · C. a reporter"),
    ("B1", "A", "促销 10 月开始", "The sales started in... A. October · B. December · C. January"),
    ("B1", "C", "汤姆拿着将临期日历", "Tom is holding... A. a turkey · B. a football · C. an advent calendar"),
    ("B1", "B", "汤姆的课在读黑色星期五", "Tom's class is reading about... A. the Ashes · B. Black Friday · C. the film"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "阅读理解", k, nt, body, size=20.5)

# ---- D. sentence building ----
bf.head("D　SENTENCES　完成句子与转换", 24, gap=8)
d_items = [
    ("B1", "The shops will open early on Friday.", "will + 动词原形",
     "Will future: “The shops (open) early on Friday.” → ___"),
    ("B1", "The sales started in October.", "start → started",
     "Past simple: “The sales (start) in October.” → ___"),
    ("B1", "more", "more than 比较级",
     "Comparative: “£100 is ___ than £5.”"),
    ("B2", "whether", "whether = 是否",
     "Whether: “Nobody knows ___ the price will fall.”"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "完成句子", k, nt, body, size=20.5)

# ---- E. translation ----
bf.head("E　TRANSLATION　翻译", 24, gap=8)
e_items = [
    ("B2", "黑色星期五是 11 月 27 日。", "Black Friday=黑色星期五",
     "Translate: “Black Friday is on November 27.”"),
    ("B2", "将临期从 11 月 29 日开始。", "Advent=将临期",
     "Translate: “Advent begins on November 29.”"),
    ("B2", "预算是一个计划，不是一份礼物。", "budget=预算",
     "Translate: “A budget is a plan, not a present.”"),
    ("B1", "在丛林里，一颗星就是一份饭。", "a star=一颗星",
     "Translate: “In the jungle, a star is a meal.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "翻译", k, nt, body, size=20.5)

# ---- F. matching ----
bf.head("F　WORDS　词汇配对", 24, gap=8)
bf.match_set("A2", "词汇配对",
             ["a bargain", "a budget", "a trial", "a draw"],
             ["a game that ends with the same score",
              "a thing bought for less than usual",
              "the government's plan for the year",
              "a challenge that wins food"],
             ["b", "c", "d", "a"],
             ["bargain=便宜货 b", "budget=预算 c", "trial=挑战任务 d", "draw=平局 a"],
             instr="配对")

# ---- G. dialogue (register first) ----
dlg_defs = [
    ("A2", "row", "row = 一排座位"),
    ("A2", "film", "film = 电影"),
    ("A2", "popcorn", "popcorn = 爆米花"),
    ("A2", "show", "show = 场次"),
    ("A2", "Thursday", "Thursday = 星期四"),
]
gnums = [reg_ex(lv, "对话补全", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE　对话补全", 24, gap=8)
bf.para(f"— Two tickets for Zootropolis 2, please. — Which ({gnums[0]})___? — The front row, please. — Here you are. Is this the ({gnums[1]})___ about Judy and Nick? — Yes, the rabbit and the fox. — One large ({gnums[2]})___ and two drinks, please. — What time is the next ({gnums[3]})___? — At eight. — And the film opens on ({gnums[4]})___, November 26? — Yes, Thursday. Enjoy the film!", 21.5)
bf.para(f"Levels: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.end_report()

# ---- writing strip ----
wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "写作", "开放题 — 要点见写作框，范文在第 8 版写作框内", "按要点给分")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING　写作 [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “My Friday, November 27”. Tell us: did you go shopping, what did you buy, what did you watch on television, what did you read about the Budget — and one sentence about the film on Saturday. The best texts will appear in VOL.6 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
p.para(wx, wy + 190, "用英语写 80–100 词：我的 11 月 27 日周五。写清你是否去购物、买了什么、晚上看了什么电视、读了什么预算案新闻，再写一句周六的电影。", 20, "sans", False, GREY, ww, 1.4)
mx2, mw2 = span_x(2, 2)
image(p, "readingroom.jpg", mx2, wy, mw2, 110)
p.text(mx2, wy + 128, "The Main Reading Room, Library of Congress — Carol M. Highsmith, public domain.", 15.5, "sans", False, GREY)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL　范文", 23, "sans", True, OLIVE)
MODEL_TEXT = "On Friday, November 27, I went shopping with my mother. The shops opened early, and the streets were full. I bought a book for £5 — a real bargain! In the evening, we watched the jungle on television together with my family. On Saturday, we will watch the new Wicked film. On Sunday, Advent begins, and we will light the first candle. I read about the Budget in class: the government gives £100 to help with winter bills. It is a busy week of sales, films and stories — and I am learning to say it all in English."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

# ---- keys ----
ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　全部答案与简析（第1–8版）", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— 第{pg}版 —", 17, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"] and (pg == 8 or len(e["note"]) <= 10 or e["type"] in ("改错", "纠错", "图表读数")):
            s += f"（{e['note']}）"
        parts.append(s)
    kf.para(" · ".join(parts), 15, "sans", False, INK, 1.3, 8)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
