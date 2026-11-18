# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TEST (all levels) =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EXERCISES & ANSWERS　Oefeningen en antwoorden", "The Lucerna", "ALL LEVELS　Test yourself　Test jezelf")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "Thursday", "Donderdag 26 november"),
    ("A2", "writes", "writes, derde persoon enkelvoud"),
    ("A2", "last", "last, tegenwoordige tijd"),
    ("A2", "started", "started, verleden tijd"),
    ("B1", "writes", "writes, derde persoon enkelvoud"),
    ("B1", "change", "change, tegenwoordige tijd"),
    ("B1", "lights", "lights, derde persoon"),
    ("B1", "sends", "sends, derde persoon"),
]
cnums = [reg_ex(lv, "Gatentekst", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE　Gatentekst", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following the sales. On ({cnums[0]})___ morning, November 26, she watches Zootropolis 2 with her class. On Friday, she reads the news about Black Friday. She learns a new word: a bargain is a thing bought for less than usual. She ({cnums[1]})___ the word in her notebook. On Saturday, she writes a sentence: “Black Friday is one day, but the sales ({cnums[2]})___ all month.” Her teacher smiles: “The shops ({cnums[3]})___ their sales on October 28.” Maya ({cnums[4]})___ the prices in her notebook: the shops ({cnums[5]})___ their prices every day. On Sunday, she ({cnums[6]})___ an advent candle with her family. And on Monday, she ({cnums[7]})___ her three sentences about the week to the newsroom.", 21.5)
bf.bridge("Opties:")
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
bf.head("B　MULTIPLE CHOICE　Meerkeuze", 22, gap=8)
mcq = [
    ("A2", "B", "Twaalf dagen aanbiedingen bij Amazon", "How many days is Amazon's Black Friday Week? A. 7 · B. 12 · C. 30"),
    ("A2", "A", "Black Friday is op 27 november", "Black Friday 2026 is on... A. Fri, Nov 27 · B. Thu, Nov 26 · C. Mon, Nov 30"),
    ("A2", "C", "Which? volgde 175 producten", "How many products did Which? track in 2024? A. 12 · B. 88 · C. 175"),
    ("A2", "B", "“Zootropolis 2”, 26 november", "“Zootropolis 2” opens on... A. Nov 21 · B. Thu, Nov 26 · C. Nov 29"),
    ("A2", "A", "Eerste zondag van Advent, 29 november", "The first Sunday of Advent is... A. Nov 29 · B. Dec 25 · C. Nov 22"),
    ("B1", "B", "Finale van het Nations Championship, 29 november", "The Nations Championship final is on... A. Nov 21 · B. Sun, Nov 29 · C. Nov 27"),
    ("B1", "A", "100 pond energietoeslag", "The Budget gives £100 for... A. winter energy bills · B. new films · C. football tickets"),
    ("B1", "B", "De eerste interland, 0–0", "The first international was... A. England 1–0 Scotland · B. Scotland 0–0 England · C. England 4–1 Scotland"),
    ("B1", "C", "St Andrew's Day, 30 november", "St Andrew's Day is on... A. Sun, Nov 29 · B. Fri, Nov 27 · C. Mon, Nov 30"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "Meerkeuze", k, nt, body, size=20.5)

# ---- C. reading ----
bf.head("C　READING　Leestekst", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, November 16, his class is reading about Black Friday. “The sales started in October,” he says. “And Black Friday is on November 27.” The class asks: “Is a bargain always a bargain?” “No,” says Tom. “Check the price first. Which? found no product at its cheapest price on the day.” Then Tom opens the second story: “On Sunday, Advent begins.” The children smile — Tom is holding an advent calendar with 24 little doors.", 21.5)
read_qs = [
    ("B1", "B", "Tom geeft les in Manchester", "Tom is... A. a student · B. a teacher in Manchester · C. a reporter"),
    ("B1", "A", "De uitverkoop begon in oktober", "The sales started in... A. October · B. December · C. January"),
    ("B1", "C", "Tom houdt een adventskalender vast", "Tom is holding... A. a turkey · B. a football · C. an advent calendar"),
    ("B1", "B", "Toms klas leest over Black Friday", "Tom's class is reading about... A. the Ashes · B. Black Friday · C. the film"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "Begrijpend lezen", k, nt, body, size=20.5)

# ---- D. sentence building ----
bf.head("D　SENTENCES　Zinnen vormen", 24, gap=8)
d_items = [
    ("B1", "The shops will open early on Friday.", "will + hele werkwoord",
     "Will future: “The shops (open) early on Friday.” → ___"),
    ("B1", "The sales started in October.", "start → started",
     "Past simple: “The sales (start) in October.” → ___"),
    ("B1", "more", "more than, de vergrotende trap",
     "Comparative: “£100 is ___ than £5.”"),
    ("B2", "whether", "whether = of",
     "Whether: “Nobody knows ___ the price will fall.”"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "Zinnen aanvullen", k, nt, body, size=20.5)

# ---- E. translation ----
bf.head("E　TRANSLATION　Vertalen", 24, gap=8)
e_items = [
    ("B2", "Black Friday is op 27 november.", "Black Friday = de koopjesdag",
     "Vertaal: “Black Friday is on November 27.”"),
    ("B2", "Advent begint op 29 november.", "Advent = Advent",
     "Vertaal: “Advent begins on November 29.”"),
    ("B2", "Een begroting is een plan, geen cadeau.", "budget = een begroting",
     "Vertaal: “A budget is a plan, not a present.”"),
    ("B1", "In de jungle is een ster een maaltijd.", "a star = een ster",
     "Vertaal: “In the jungle, a star is a meal.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "Vertalen", k, nt, body, size=20.5)

# ---- F. matching ----
bf.head("F　WORDS　Woorden combineren", 24, gap=8)
bf.match_set("A2", "Woorden combineren",
             ["a bargain", "a budget", "a trial", "a draw"],
             ["a game that ends with the same score",
              "a thing bought for less than usual",
              "the government's plan for the year",
              "a challenge that wins food"],
             ["b", "c", "d", "a"],
             ["bargain = een koopje b", "budget = een begroting c", "trial = een proef d", "draw = een gelijkspel a"],
             instr="Combineer")

# ---- G. dialogue (register first) ----
dlg_defs = [
    ("A2", "row", "row = een rij stoelen"),
    ("A2", "film", "film = een film"),
    ("A2", "popcorn", "popcorn = popcorn"),
    ("A2", "show", "show = een voorstelling"),
    ("A2", "Thursday", "Thursday = donderdag"),
]
gnums = [reg_ex(lv, "Dialoog aanvullen", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE　Dialoog aanvullen", 24, gap=8)
bf.para(f"— Two tickets for Zootropolis 2, please. — Which ({gnums[0]})___? — The front row, please. — Here you are. Is this the ({gnums[1]})___ about Judy and Nick? — Yes, the rabbit and the fox. — One large ({gnums[2]})___ and two drinks, please. — What time is the next ({gnums[3]})___? — At eight. — And the film opens on ({gnums[4]})___, November 26? — Yes, Thursday. Enjoy the film!", 21.5)
bf.para(f"Levels: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.end_report()

# ---- writing strip ----
wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Schrijven", "Open vraag — punten in het schrijfblok; voorbeeldtekst in het kader op pagina 8", "Beoordeel op punten")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING　Schrijven [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “My Friday, November 27”. Tell us: did you go shopping, what did you buy, what did you watch on television, what did you read about the Budget — and one sentence about the film on Saturday. The best texts will appear in VOL.6 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
p.para(wx, wy + 190, "Schrijf in het Engels 80 tot 100 woorden: mijn vrijdag, 27 november. Vertel of je bent gaan winkelen, wat je kocht, wat je 's avonds op televisie zag, wat je las over de begroting en één zin over de film van zaterdag.", 20, "sans", False, GREY, ww, 1.4)
mx2, mw2 = span_x(2, 2)
image(p, "readingroom.jpg", mx2, wy, mw2, 110)
p.text(mx2, wy + 128, "The Main Reading Room, Library of Congress — Carol M. Highsmith, public domain.", 15.5, "sans", False, GREY)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL　Voorbeeldtekst", 23, "sans", True, OLIVE)
MODEL_TEXT = "On Friday, November 27, I went shopping with my mother. The shops opened early, and the streets were full. I bought a book for £5 — a real bargain! In the evening, we watched the jungle on television together with my family. On Saturday, we will watch the new Wicked film. On Sunday, Advent begins, and we will light the first candle. I read about the Budget in class: the government gives £100 to help with winter bills. It is a busy week of sales, films and stories — and I am learning to say it all in English."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

# ---- keys ----
ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　Alle antwoorden met toelichting (pagina 1–8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
PRINT_NOTES = [1, 2, 3, 4, 5, 9, 11, 12, 13, 14, 15, 21, 23, 27, 32, 35, 36, 37, 38, 45, 53, 55, 56, 57, 59, 66, 67, 68, 69, 71, 72, 76, 82, 83, 84, 85, 86, 87, 88, 89, 95, 96, 108, 109, 110, 111]
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— Pagina {pg} —", 16, "sans", True, OLIVE, 1.28, 3)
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
