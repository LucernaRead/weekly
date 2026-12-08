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
    ("A2", "Monday", "la finale della giungla è lunedì"),
    ("A2", "writes", "writes = 3ª persona"),
    ("A2", "opens", "opens = 3ª persona"),
    ("A2", "break", "break = plurale"),
    ("B1", "start", "start = plurale"),
    ("B1", "writes", "writes = 3ª persona"),
    ("B1", "rises", "rises = 3ª persona"),
    ("B1", "watches", "watches = 3ª persona"),
]
cnums = [reg_ex(lv, "Testo con buchi", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following the news. On ({cnums[0]})___ evening, December 7, she watches the jungle final with her class. On Tuesday, she reads the news about the verdict. She learns a new word: a verdict is the decision of a court. She ({cnums[1]})___ the word in her notebook. On Wednesday, she writes a sentence: “Avengers: Doomsday ({cnums[2]})___ on December 16, and the schools ({cnums[3]})___ up on December 18.” Her teacher smiles: “The darts ({cnums[4]})___ on December 11.” Maya ({cnums[5]})___ the prices in her notebook: the bill ({cnums[6]})___ by 26% in January. On Saturday, she ({cnums[7]})___ Strictly with her family. And on Sunday, she sends her three sentences about the week to the newsroom.", 21.5)
bf.bridge("Opzioni:")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. Monday · B. Sunday · C. Friday",
    "A. write · B. writes · C. is wrote",
    "A. opens · B. open · C. opening",
    "A. breaks · B. break · C. breaking",
    "A. start · B. starts · C. starting",
    "A. write · B. writes · C. writing",
    "A. rises · B. rise · C. rising",
    "A. watching · B. watch · C. watches",
]):
    bf.para(f"{n}. [{lv}] {opts}", 19.5, "sans", False, INK, 1.32, 2)

# ---- B. single choice ----
bf.head("B　MULTIPLE CHOICE", 24, gap=8)
mcq = [
    ("A2", "C", "colpevole di 114 accuse su 115", "City were found guilty of how many charges? A. 115 · B. 113 · C. 114"),
    ("A2", "B", "vincitore SPOTY dom. 13 dic.", "The SPOTY winner is announced on... A. Mon, Dec 7 · B. Sun, Dec 13 · C. Sat, Dec 19"),
    ("A2", "C", "le scuole chiudono ven. 18 dic.", "Schools break up on... A. Mon, Dec 21 · B. Mon, Jan 4 · C. Fri, Dec 18"),
    ("A2", "B", "Avengers esce mer. 16 dic.", "“Avengers: Doomsday” opens on... A. Fri, Dec 18 · B. Wed, Dec 16 · C. Fri, Dec 25"),
    ("A2", "A", "la finale di Strictly è sab. 19 dic.", "The Strictly final is on... A. Sat, Dec 19 · B. Sun, Dec 13 · C. Mon, Dec 7"),
    ("B1", "B", "il terzo Test comincia il 17 dic.", "The third Ashes Test starts on... A. Dec 11 · B. Dec 17 · C. Dec 25"),
    ("B1", "D", "circa 14 milioni di record", "The Woolworths breach took about... A. 1.5 million records · B. 750,000 records · C. 10.3 million records · D. 14 million records"),
    ("B1", "A", "il tasso ufficiale è al 4%", "Bank Rate is now... A. 4% · B. 3.75% · C. 4.25%"),
    ("B1", "B", "bolletta sale a 2.166 sterline", "The energy bill rises to... A. £1,723 · B. £2,166 · C. £443"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "Scelta multipla", k, nt, body, size=20.5)

# ---- C. reading ----
bf.head("C　READING", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, December 7, his class is reading about the verdict. “City were found guilty of 114 charges,” he says. “And the verdict is 958 pages long.” The class asks: “Is 958 pages a lot?” “Yes,” says Tom. “And a ban is a rule that stops something. Australia banned social media for children under 16.” Then Tom opens the second story: “On Thursday, the Ashes start.” The children smile — Tom is holding a cricket ball.", 21.5)
read_qs = [
    ("B1", "A", "Tom è insegnante a Manchester", "Tom is... A. a teacher in Manchester · B. a student · C. a reporter"),
    ("B1", "B", "il verdetto è di 958 pagine", "The verdict is... A. 114 pages · B. 958 pages · C. 14 pages"),
    ("B1", "C", "Tom tiene una palla da cricket in mano", "Tom is holding... A. a dart · B. a football · C. a cricket ball"),
    ("B1", "B", "la classe di Tom legge del verdetto", "Tom's class is reading about... A. the darts · B. the verdict · C. the films"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "Scelta multipla", k, nt, body, size=20.5)

# ---- D. sentence building ----
bf.head("D　SENTENCES", 24, gap=8)
d_items = [
    ("B1", "The Bank will decide on December 17.", "will + verb",
     "Will future: “The Bank (decide) on December 17.” → ___"),
    ("B1", "City were found guilty of 114 charges.", "were/was + participio passato",
     "Passive: “City (find) guilty of 114 charges.” → ___"),
    ("B1", "more", "more than = comparativo",
     "Comparative: “£2,166 is ___ than £1,723.”"),
    ("B2", "Australia banned social media for under-16s one year ago.", "ban → banned",
     "Past simple: “Australia (ban) social media for under-16s one year ago.” → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "Completa la frase", k, nt, body, size=20.5)

# ---- E. paraphrase ----
bf.head("E　PARAPHRASE", 24, gap=8)
e_items = [
    ("B2", "The commission decided City did it.", "dillo con le tue parole",
     "Say it in your own words: “The commission found City guilty.”"),
    ("B2", "We learn the SPOTY winner on Sunday.", "dillo con le tue parole",
     "Say it in your own words: “The SPOTY winner is announced on Sunday.”"),
    ("B2", "The bill goes up by 26%.", "dillo con le tue parole",
     "Say it in your own words: “The bill rises by 26%.”"),
    ("B1", "The schools close for Christmas on December 18.", "dillo con le tue parole",
     "Say it in your own words: “The schools break up on December 18.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "Parafrasi", k, nt, body, size=20.5)

# ---- F. matching ----
bf.head("F　WORDS", 24, gap=8)
bf.match_set("A2", "Abbina le parole",
             ["a verdict", "a breach", "a draw", "the urn"],
             ["a break-in to a computer system",
              "the small cup the Ashes are played for",
              "the decision of a court",
              "a game with no winner"],
             ["c", "a", "d", "b"],
             ["verdetto c", "violazione a", "pareggio d", "urna b"],
             instr="Abbina le parole")

# ---- G. dialogue (register first) ----
dlg_defs = [
    ("A2", "Wednesday", "il giorno del film è mercoledì"),
    ("A2", "start", "start = il film comincia"),
    ("A2", "3D", "3D = tre dimensioni"),
    ("A2", "popcorn", "popcorn = per il film"),
    ("A2", "tonight", "tonight = questa sera"),
]
gnums = [reg_ex(lv, "Dialogo", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE", 24, gap=8)
bf.para(f"— Good evening! Two tickets for Avengers, please. — Wednesday or Friday? — ({gnums[0]})___, please — the opening day. — Here you are. — Thank you. What time does it ({gnums[1]})___? — At 7 p.m. — Is it in ({gnums[2]})___? — Yes, in 3D. — Do you sell ({gnums[3]})___? — Yes, popcorn and drinks. — Thank you. See you ({gnums[4]})___! — Goodbye!", 21.5)
bf.para(f"Levels: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.end_report()

# ---- writing strip ----
wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Scrittura", "domanda aperta — vedi il riquadro di scrittura; testo modello nel riquadro", "valutato sul contenuto")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “Should children under 16 use social media?” Tell us: do you use social media, what do you use it for, when do you use it — and one sentence about the Australian ban. The best texts will appear in VOL.9 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
mx2, mw2 = span_x(2, 2)
image(p, "readingroom.jpg", mx2, wy, mw2, 110)
p.text(mx2, wy + 128, "The Main Reading Room, Library of Congress — Carol M. Highsmith, public domain.", 15.5, "sans", False, GREY)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL", 23, "sans", True, OLIVE)
MODEL_TEXT = "I think children under 16 should use social media — but not all day. I use it to talk to my friends and to watch videos about football. I use it after school, for about one hour, and never at night. Social media is good for learning new words in English. But it can also waste time, and some posts are not true. Australia banned social media for under-16s, and one year later most children are still online. A ban is not enough: children need rules, and parents need to help. A phone is a tool — and tools need rules."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

# ---- keys ----
ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　Tutte le risposte con brevi note (pagine 1–8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— PAGINA {pg} —", 17, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"] and (pg == 8 or len(e["note"]) <= 12 or e["type"] in ("Correggi l'errore", "Lettura di un grafico")):
            s += f" ({e['note']})"
        parts.append(s)
    kf.para(" · ".join(parts), 15, "sans", False, INK, 1.3, 8)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
