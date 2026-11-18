# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TEST (all levels) =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EXERCISES & ANSWERS　Esercizi e risposte", "The Lucerna", "ALL LEVELS　Test yourself　Mettiti alla prova")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "Thursday", "giovedì 26 novembre"),
    ("A2", "writes", "writes, terza persona singolare"),
    ("A2", "last", "last, presente"),
    ("A2", "started", "started, passato"),
    ("B1", "writes", "writes, terza persona singolare"),
    ("B1", "change", "change, presente"),
    ("B1", "lights", "lights, terza persona"),
    ("B1", "sends", "sends, terza persona"),
]
cnums = [reg_ex(lv, "Completa il testo", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE　Completa il testo", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following the sales. On ({cnums[0]})___ morning, November 26, she watches Zootropolis 2 with her class. On Friday, she reads the news about Black Friday. She learns a new word: a bargain is a thing bought for less than usual. She ({cnums[1]})___ the word in her notebook. On Saturday, she writes a sentence: “Black Friday is one day, but the sales ({cnums[2]})___ all month.” Her teacher smiles: “The shops ({cnums[3]})___ their sales on October 28.” Maya ({cnums[4]})___ the prices in her notebook: the shops ({cnums[5]})___ their prices every day. On Sunday, she ({cnums[6]})___ an advent candle with her family. And on Monday, she ({cnums[7]})___ her three sentences about the week to the newsroom.", 21.5)
bf.bridge("Opzioni:")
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
bf.head("B　MULTIPLE CHOICE　Scelta", 24, gap=8)
mcq = [
    ("A2", "B", "Dodici giorni di offerte su Amazon", "How many days is Amazon's Black Friday Week? A. 7 · B. 12 · C. 30"),
    ("A2", "A", "Il Black Friday è il 27 novembre", "Black Friday 2026 is on... A. Fri, Nov 27 · B. Thu, Nov 26 · C. Mon, Nov 30"),
    ("A2", "C", "Which? ha seguito 175 prodotti", "How many products did Which? track in 2024? A. 12 · B. 88 · C. 175"),
    ("A2", "B", "Zootropolis 2, 26 novembre", "“Zootropolis 2” opens on... A. Nov 21 · B. Thu, Nov 26 · C. Nov 29"),
    ("A2", "A", "Prima domenica di Avvento, 29 novembre", "The first Sunday of Advent is... A. Nov 29 · B. Dec 25 · C. Nov 22"),
    ("B1", "B", "Finale del Nations Championship, 29 novembre", "The Nations Championship final is on... A. Nov 21 · B. Sun, Nov 29 · C. Nov 27"),
    ("B1", "A", "Aiuto energia: 100 sterline", "The Budget gives £100 for... A. winter energy bills · B. new films · C. football tickets"),
    ("B1", "B", "La prima partita internazionale, 0–0", "The first international was... A. England 1–0 Scotland · B. Scotland 0–0 England · C. England 4–1 Scotland"),
    ("B1", "C", "Sant'Andrea, 30 novembre", "St Andrew's Day is on... A. Sun, Nov 29 · B. Fri, Nov 27 · C. Mon, Nov 30"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "Scelta multipla", k, nt, body, size=20.5)

# ---- C. reading ----
bf.head("C　READING　Comprensione", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, November 16, his class is reading about Black Friday. “The sales started in October,” he says. “And Black Friday is on November 27.” The class asks: “Is a bargain always a bargain?” “No,” says Tom. “Check the price first. Which? found no product at its cheapest price on the day.” Then Tom opens the second story: “On Sunday, Advent begins.” The children smile — Tom is holding an advent calendar with 24 little doors.", 21.5)
read_qs = [
    ("B1", "B", "Tom insegna a Manchester", "Tom is... A. a student · B. a teacher in Manchester · C. a reporter"),
    ("B1", "A", "I saldi sono cominciati in ottobre", "The sales started in... A. October · B. December · C. January"),
    ("B1", "C", "Tom tiene un calendario dell'Avvento", "Tom is holding... A. a turkey · B. a football · C. an advent calendar"),
    ("B1", "B", "La classe di Tom legge del Black Friday", "Tom's class is reading about... A. the Ashes · B. Black Friday · C. the film"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "Comprensione", k, nt, body, size=20.5)

# ---- D. sentence building ----
bf.head("D　SENTENCES　Completa", 24, gap=8)
d_items = [
    ("B1", "The shops will open early on Friday.", "will + infinito",
     "Will future: “The shops (open) early on Friday.” → ___"),
    ("B1", "The sales started in October.", "start → started",
     "Past simple: “The sales (start) in October.” → ___"),
    ("B1", "more", "more than, il comparativo",
     "Comparative: “£100 is ___ than £5.”"),
    ("B2", "whether", "whether = se",
     "Whether: “Nobody knows ___ the price will fall.”"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "Completare le frasi", k, nt, body, size=20.5)

# ---- E. translation ----
bf.head("E　TRANSLATION　Traduzione", 24, gap=8)
e_items = [
    ("B2", "Il Black Friday è il 27 novembre.", "Black Friday = Venerdì Nero",
     "Traduci: “Black Friday is on November 27.”"),
    ("B2", "L'Avvento comincia il 29 novembre.", "Advent = Avvento",
     "Traduci: “Advent begins on November 29.”"),
    ("B2", "Il bilancio è un piano, non un regalo.", "budget = il bilancio",
     "Traduci: “A budget is a plan, not a present.”"),
    ("B1", "Nella giungla, una stella è un pasto.", "a star = una stella",
     "Traduci: “In the jungle, a star is a meal.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "Traduzione", k, nt, body, size=20.5)

# ---- F. matching ----
bf.head("F　WORDS　Abbina", 24, gap=8)
bf.match_set("A2", "Abbinamento",
             ["a bargain", "a budget", "a trial", "a draw"],
             ["a game that ends with the same score",
              "a thing bought for less than usual",
              "the government's plan for the year",
              "a challenge that wins food"],
             ["b", "c", "d", "a"],
             ["bargain = un affare b", "budget = il bilancio c", "trial = una prova d", "draw = un pareggio a"],
             instr="Abbina")

# ---- G. dialogue (register first) ----
dlg_defs = [
    ("A2", "row", "row = una fila di posti"),
    ("A2", "film", "film = un film"),
    ("A2", "popcorn", "popcorn = i popcorn"),
    ("A2", "show", "show = uno spettacolo"),
    ("A2", "Thursday", "Thursday = giovedì"),
]
gnums = [reg_ex(lv, "Dialogo", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE　Dialogo", 24, gap=8)
bf.para(f"— Two tickets for Zootropolis 2, please. — Which ({gnums[0]})___? — The front row, please. — Here you are. Is this the ({gnums[1]})___ about Judy and Nick? — Yes, the rabbit and the fox. — One large ({gnums[2]})___ and two drinks, please. — What time is the next ({gnums[3]})___? — At eight. — And the film opens on ({gnums[4]})___, November 26? — Yes, Thursday. Enjoy the film!", 21.5)
bf.para(f"Levels: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.end_report()

# ---- writing strip ----
wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Scrittura", "Compito aperto — punti chiave nel riquadro di scrittura; testo modello nel riquadro a pagina 8", "Valutazione per punti chiave")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING　Scrittura [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “My Friday, November 27”. Tell us: did you go shopping, what did you buy, what did you watch on television, what did you read about the Budget — and one sentence about the film on Saturday. The best texts will appear in VOL.6 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
p.para(wx, wy + 190, "Scrivi in inglese da 80 a 100 parole: il mio venerdì 27 novembre. Di' se sei andato a fare shopping, cosa hai comprato, cosa hai visto in televisione la sera, cosa hai letto del bilancio e una frase sul film del sabato.", 20, "sans", False, GREY, ww, 1.4)
mx2, mw2 = span_x(2, 2)
image(p, "readingroom.jpg", mx2, wy, mw2, 110)
p.text(mx2, wy + 128, "The Main Reading Room, Library of Congress — Carol M. Highsmith, public domain.", 15.5, "sans", False, GREY)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL　Testo modello", 23, "sans", True, OLIVE)
MODEL_TEXT = "On Friday, November 27, I went shopping with my mother. The shops opened early, and the streets were full. I bought a book for £5 — a real bargain! In the evening, we watched the jungle on television together with my family. On Saturday, we will watch the new Wicked film. On Sunday, Advent begins, and we will light the first candle. I read about the Budget in class: the government gives £100 to help with winter bills. It is a busy week of sales, films and stories — and I am learning to say it all in English."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

# ---- keys ----
ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　Risposte e note (pagine 1–8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
PRINT_NOTES = [1, 2, 3, 4, 5, 9, 11, 12, 13, 14, 15, 21, 23, 27, 32, 35, 36, 37, 38, 45, 53, 55, 56, 57, 59, 66, 67, 68, 69, 71, 72, 76, 82, 83, 84, 85, 86, 87, 88, 89, 95, 96, 108, 109, 110, 111]
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— Pagina {pg} —", 17, "sans", True, OLIVE, 1.28, 3)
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
