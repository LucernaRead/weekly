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
    ("A2", "Sunday", "Zondag 29 november"),
    ("A2", "writes", "writes, derde persoon enkelvoud"),
    ("A2", "are", "are, meervoud"),
    ("A2", "opened", "opened, verleden tijd"),
    ("B1", "writes", "writes, derde persoon enkelvoud"),
    ("B1", "change", "change, tegenwoordige tijd"),
    ("B1", "watches", "watches, 3e persoon"),
    ("B1", "sends", "sends, derde persoon"),
]
cnums = [reg_ex(lv, "Gatentekst", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE　Gatentekst", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following the final. On ({cnums[0]})___ morning, November 29, she watches the rugby final with her class. On Monday, she reads the news about Cyber Monday. She learns a new word: a final is the last game of a competition. She ({cnums[1]})___ the word in her notebook. On Tuesday, she writes a sentence: “St Andrew's Day is on November 30, and the markets ({cnums[2]})___ open.” Her teacher smiles: “Winter Wonderland ({cnums[3]})___ on November 19.” Maya ({cnums[4]})___ the prices in her notebook: the shops ({cnums[5]})___ their prices every day. On Saturday, she ({cnums[6]})___ Strictly with her family. And on Sunday, she ({cnums[7]})___ her three sentences about the week to the newsroom.", 21.5)
bf.bridge("Opties:")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. Monday · B. Sunday · C. Friday",
    "A. write · B. writes · C. is wrote",
    "A. is · B. are · C. am",
    "A. opened · B. open · C. opening",
    "A. write · B. writes · C. writing",
    "A. changes · B. changed · C. change",
    "A. watching · B. watch · C. watches",
    "A. sends · B. send · C. sending",
]):
    bf.para(f"{n}. [{lv}] {opts}", 19.5, "sans", False, INK, 1.32, 2)

# ---- B. single choice ----
bf.head("B　MULTIPLE CHOICE　Meerkeuze", 22, gap=8)
mcq = [
    ("A2", "C", "Eerste Nations Championship: 12 teams", "How many teams played in the first Nations Championship? A. 48 · B. 19 · C. 12"),
    ("A2", "B", "Finale van het Nations Championship, 29 november", "The Nations Championship final is on... A. Fri, Nov 27 · B. Sun, Nov 29 · C. Sun, Dec 6"),
    ("A2", "C", "WK vrouwen 2035: 48 teams", "How many teams will play at the 2035 Women's World Cup? A. 12 · B. 19 · C. 48"),
    ("A2", "B", "“Zootropolis 2”, 26 november", "“Zootropolis 2” opens on... A. Nov 21 · B. Thu, Nov 26 · C. Dec 25"),
    ("A2", "A", "St Andrew's Day, 30 november", "St Andrew's Day is on... A. Mon, Nov 30 · B. Tue, Dec 1 · C. Sun, Nov 29"),
    ("B1", "B", "Van Gogh-schilderij: £ 145 mln", "The Van Gogh painting sold for... A. £17.8 million · B. £145 million · C. £591 million"),
    ("B1", "B", "Inflatie in oktober: 3,6 %", "Inflation in October was... A. 2.6% · B. 3.6% · C. 26%"),
    ("B1", "D", "EDITH-onderzoek: bijna 700.000 vrouwen", "The EDITH trial will take... A. nearly 70,000 women · B. 30 women · C. 10 million women · D. nearly 700,000 women"),
    ("B1", "A", "Musicalweek, 5 december", "Musicals Week is on... A. Sat, Dec 5 · B. Sun, Dec 6 · C. Sat, Nov 21"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "Meerkeuze", k, nt, body, size=20.5)

# ---- C. reading ----
bf.head("C　READING　Leestekst", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, November 30, his class is reading about the rugby final. “France play South Africa on Sunday,” he says. “And Cyber Monday is on November 30.” The class asks: “Is a final always the last game?” “Yes,” says Tom. “And a record is the best result ever. The Van Gogh sold for £145 million — a record.” Then Tom opens the second story: “On Tuesday, World AIDS Day begins.” The children smile — Tom is holding a red ribbon.", 21.5)
read_qs = [
    ("B1", "B", "Tom geeft les in Manchester", "Tom is... A. a student · B. a teacher in Manchester · C. a reporter"),
    ("B1", "C", "Rugbyfinale, zondag 29 november", "The rugby final is on... A. December 6 · B. Monday · C. Sunday, November 29"),
    ("B1", "C", "Tom houdt een rood lint vast", "Tom is holding... A. a turkey · B. a football · C. a red ribbon"),
    ("B1", "B", "Toms klas leest over de rugbyfinale", "Tom's class is reading about... A. the Ashes · B. the rugby final · C. the film"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "Begrijpend lezen", k, nt, body, size=20.5)

# ---- D. sentence building ----
bf.head("D　SENTENCES　Zinnen vormen", 24, gap=8)
d_items = [
    ("B1", "The final will start at 4:40 p.m.", "will + hele werkwoord",
     "Will future: “The final (start) at 4:40 p.m.” → ___"),
    ("B1", "The painting sold for £145 million.", "sell → sold",
     "Past simple: “The painting (sell) for £145 million.” → ___"),
    ("B1", "more", "more than, de vergrotende trap",
     "Comparative: “£2,166 is ___ than £1,716.”"),
    ("B2", "The trees were painted by Van Gogh.", "was/were + voltooid deelwoord",
     "Passive: “The trees (paint) by Van Gogh.” → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "Zinnen aanvullen", k, nt, body, size=20.5)

# ---- E. translation ----
bf.head("E　TRANSLATION　Vertalen", 24, gap=8)
e_items = [
    ("B2", "De finale is op zondag 29 november.", "final=finale",
     "Translate: “The final is on Sunday, November 29.”"),
    ("B2", "Een record is de beste prestatie ooit.", "record=record",
     "Translate: “A record is the best result ever.”"),
    ("B2", "Energie is niet zomaar een rekening.", "energy=energie",
     "Translate: “Energy is not only a bill.”"),
    ("B1", "In de jungle is de laatste week de zwaarste week.", "the last week=de laatste week",
     "Translate: “In the jungle, the last week is the hardest week.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "Vertalen", k, nt, body, size=20.5)

# ---- F. matching ----
bf.head("F　WORDS　Woorden combineren", 24, gap=8)
bf.match_set("A2", "Woorden combineren",
             ["a final", "a record", "a ribbon", "a trial"],
             ["a challenge that wins food",
              "a thin strip of cloth",
              "the best result ever",
              "the last game of a competition"],
             ["d", "c", "b", "a"],
             ["final=finale d", "record=record c", "ribbon=lint b", "trial=proef a"],
             instr="Combineer")

# ---- G. dialogue (register first) ----
dlg_defs = [
    ("A2", "bargain", "bargain = koopje"),
    ("A2", "card", "card = kaart"),
    ("A2", "Sunday", "Sunday = zondag"),
    ("A2", "six", "six = zes uur"),
    ("A2", "tomorrow", "tomorrow = morgen"),
]
gnums = [reg_ex(lv, "Dialoog aanvullen", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE　Dialoog aanvullen", 24, gap=8)
bf.para(f"— Good morning! How much is this scarf? — Ten pounds. — That's a real ({gnums[0]})___! — Yes, a very good price. — Do you take a ({gnums[1]})___? — Yes, cash or card. — I'll take two for Sunday, please. — Here you are. — Thank you. Is the market open on ({gnums[2]})___? — Yes, every day. — And it closes at ({gnums[3]})___? — At six. — See you ({gnums[4]})___! — Goodbye!", 21.5)
bf.para(f"Levels: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.end_report()

# ---- writing strip ----
wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Schrijven", "Open vraag — punten in het schrijfblok; voorbeeldtekst in het kader op pagina 8", "Beoordeel op punten")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING　Schrijven [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “My Monday, November 30”. Tell us: did you go shopping on Cyber Monday, what did you buy, what did you watch on television, what did you read about the rugby final — and one sentence about the markets. The best texts will appear in VOL.7 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
p.para(wx, wy + 190, "Schrijf in het Engels 80–100 woorden: “My Monday, November 30”. Ging je winkelen op Cyber Monday, wat kocht je, wat keek je 's avonds op tv, wat las je over de rugbyfinale — en één zin over de markten.", 20, "sans", False, GREY, ww, 1.4)
mx2, mw2 = span_x(2, 2)
image(p, "readingroom.jpg", mx2, wy, mw2, 110)
p.text(mx2, wy + 128, "The Main Reading Room, Library of Congress — Carol M. Highsmith, public domain.", 15.5, "sans", False, GREY)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL　Voorbeeldtekst", 23, "sans", True, OLIVE)
MODEL_TEXT = "On Monday, November 30, I went shopping with my mother. The shops opened early for Cyber Monday, and the streets were full. I bought a scarf for £10 — a real bargain! In the evening, we watched the jungle on television together with my family. On Sunday, France played South Africa in the first Nations Championship final at Twickenham. On Saturday, we will watch Strictly Musicals Week. On Tuesday, World AIDS Day begins, and we will wear a red ribbon. It is a busy week of sales, finals and stories — and I am learning to say it all in English."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

# ---- keys ----
ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　Alle antwoorden met toelichting (pagina 1–8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
PRINT_NOTES = [1, 2, 3, 4, 5, 6, 8, 11, 12, 13, 14, 15, 20, 21, 23, 25, 29, 36, 45, 47, 52, 53, 54, 56, 57, 58, 63, 65, 68, 82, 83, 84, 85, 86, 87, 88, 95, 100, 108, 109, 110, 111]
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— Pagina {pg} —", 16, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"] and (pg == 8 or e["n"] in PRINT_NOTES):
            s += f" ({e['note']})"
        parts.append(s)
    kf.para(" · ".join(parts), 13.5, "sans", False, INK, 1.26, 9)  # W48 en fit: reader-lang notes longer, keys 15->13.5
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
