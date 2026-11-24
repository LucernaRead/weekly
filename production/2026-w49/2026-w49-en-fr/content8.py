# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TEST (all levels) =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EXERCISES & ANSWERS　Exercices et réponses", "The Lucerna", "ALL LEVELS　Test yourself　Testez-vous")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "Sunday", "Dimanche 29 novembre"),
    ("A2", "writes", "writes, 3e personne"),
    ("A2", "are", "are, pluriel"),
    ("A2", "opened", "opened, passé"),
    ("B1", "writes", "writes, 3e personne"),
    ("B1", "change", "change, présent"),
    ("B1", "watches", "watches, 3e pers."),
    ("B1", "sends", "sends, 3e personne"),
]
cnums = [reg_ex(lv, "Texte à trous", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE　Texte à trous", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following the final. On ({cnums[0]})___ morning, November 29, she watches the rugby final with her class. On Monday, she reads the news about Cyber Monday. She learns a new word: a final is the last game of a competition. She ({cnums[1]})___ the word in her notebook. On Tuesday, she writes a sentence: “St Andrew's Day is on November 30, and the markets ({cnums[2]})___ open.” Her teacher smiles: “Winter Wonderland ({cnums[3]})___ on November 19.” Maya ({cnums[4]})___ the prices in her notebook: the shops ({cnums[5]})___ their prices every day. On Saturday, she ({cnums[6]})___ Strictly with her family. And on Sunday, she ({cnums[7]})___ her three sentences about the week to the newsroom.", 21.5)
bf.bridge("Les choix :")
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
bf.head("B　MULTIPLE CHOICE　QCM", 24, gap=8)
mcq = [
    ("A2", "C", "Première Nations Championship: 12 équipes", "How many teams played in the first Nations Championship? A. 48 · B. 19 · C. 12"),
    ("A2", "B", "La finale du Nations Championship, le 29 novembre", "The Nations Championship final is on... A. Fri, Nov 27 · B. Sun, Nov 29 · C. Sun, Dec 6"),
    ("A2", "C", "Coupe du monde féminine 2035: 48 équipes", "How many teams will play at the 2035 Women's World Cup? A. 12 · B. 19 · C. 48"),
    ("A2", "B", "« Zootropolis 2 », 26 novembre", "“Zootropolis 2” opens on... A. Nov 21 · B. Thu, Nov 26 · C. Dec 25"),
    ("A2", "A", "La Saint-André, le 30 novembre", "St Andrew's Day is on... A. Mon, Nov 30 · B. Tue, Dec 1 · C. Sun, Nov 29"),
    ("B1", "B", "Tableau de Van Gogh: 145 M £", "The Van Gogh painting sold for... A. £17.8 million · B. £145 million · C. £591 million"),
    ("B1", "B", "Inflation d'octobre: 3,6 %", "Inflation in October was... A. 2.6% · B. 3.6% · C. 26%"),
    ("B1", "D", "Étude EDITH: près de 700 000 femmes", "The EDITH trial will take... A. nearly 70,000 women · B. 30 women · C. 10 million women · D. nearly 700,000 women"),
    ("B1", "A", "Semaine des comédies musicales, 5 décembre", "Musicals Week is on... A. Sat, Dec 5 · B. Sun, Dec 6 · C. Sat, Nov 21"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "Choix multiple", k, nt, body, size=20.5)

# ---- C. reading ----
bf.head("C　READING　Compréhension", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, November 30, his class is reading about the rugby final. “France play South Africa on Sunday,” he says. “And Cyber Monday is on November 30.” The class asks: “Is a final always the last game?” “Yes,” says Tom. “And a record is the best result ever. The Van Gogh sold for £145 million — a record.” Then Tom opens the second story: “On Tuesday, World AIDS Day begins.” The children smile — Tom is holding a red ribbon.", 21.5)
read_qs = [
    ("B1", "B", "Tom enseigne à Manchester", "Tom is... A. a student · B. a teacher in Manchester · C. a reporter"),
    ("B1", "C", "Finale de rugby, dimanche 29 novembre", "The rugby final is on... A. December 6 · B. Monday · C. Sunday, November 29"),
    ("B1", "C", "Tom tient un ruban rouge", "Tom is holding... A. a turkey · B. a football · C. a red ribbon"),
    ("B1", "B", "La classe de Tom lit sur la finale de rugby", "Tom's class is reading about... A. the Ashes · B. the rugby final · C. the film"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "Compréhension écrite", k, nt, body, size=20.5)

# ---- D. sentence building ----
bf.head("D　SENTENCES　Phrases", 24, gap=8)
d_items = [
    ("B1", "The final will start at 4:40 p.m.", "will + verbe à l'infinitif",
     "Will future: “The final (start) at 4:40 p.m.” → ___"),
    ("B1", "The painting sold for £145 million.", "sell → sold",
     "Past simple: “The painting (sell) for £145 million.” → ___"),
    ("B1", "more", "more than, comparatif",
     "Comparative: “£2,166 is ___ than £1,716.”"),
    ("B2", "The trees were painted by Van Gogh.", "was/were + participe passé",
     "Passive: “The trees (paint) by Van Gogh.” → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "Compléter", k, nt, body, size=20.5)

# ---- E. translation ----
bf.head("E　TRANSLATION　Traduction", 24, gap=8)
e_items = [
    ("B2", "La finale, c'est dimanche 29 novembre.", "final=finale",
     "Translate: “The final is on Sunday, November 29.”"),
    ("B2", "Un record, c'est la meilleure performance de tous les temps.", "record=record",
     "Translate: “A record is the best result ever.”"),
    ("B2", "L'énergie n'est pas qu'une facture.", "energy=énergie",
     "Translate: “Energy is not only a bill.”"),
    ("B1", "Dans la jungle, la dernière semaine est la plus dure.", "the last week=la dernière semaine",
     "Translate: “In the jungle, the last week is the hardest week.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "Traduction", k, nt, body, size=20.5)

# ---- F. matching ----
bf.head("F　WORDS　Mots à associer", 24, gap=8)
bf.match_set("A2", "Appariement",
             ["a final", "a record", "a ribbon", "a trial"],
             ["a challenge that wins food",
              "a thin strip of cloth",
              "the best result ever",
              "the last game of a competition"],
             ["d", "c", "b", "a"],
             ["final=finale d", "record=record c", "ribbon=ruban b", "trial=épreuve a"],
             instr="Associez")

# ---- G. dialogue (register first) ----
dlg_defs = [
    ("A2", "bargain", "bargain = bonne affaire"),
    ("A2", "card", "card = carte"),
    ("A2", "Sunday", "Sunday = dimanche"),
    ("A2", "six", "six = six heures"),
    ("A2", "tomorrow", "tomorrow = demain"),
]
gnums = [reg_ex(lv, "Dialogue à compléter", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE　À compléter", 24, gap=8)
bf.para(f"— Good morning! How much is this scarf? — Ten pounds. — That's a real ({gnums[0]})___! — Yes, a very good price. — Do you take a ({gnums[1]})___? — Yes, cash or card. — I'll take two for Sunday, please. — Here you are. — Thank you. Is the market open on ({gnums[2]})___? — Yes, every day. — And it closes at ({gnums[3]})___? — At six. — See you ({gnums[4]})___! — Goodbye!", 21.5)
bf.para(f"Levels: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.end_report()

# ---- writing strip ----
wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Écriture", "Tâche ouverte — points dans le cadre d'écriture ; texte modèle dans le cadre de cette page", "Noté sur les points")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING　Écriture [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “My Monday, November 30”. Tell us: did you go shopping on Cyber Monday, what did you buy, what did you watch on television, what did you read about the rugby final — and one sentence about the markets. The best texts will appear in VOL.7 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
p.para(wx, wy + 190, "Écris en anglais 80–100 mots: « My Monday, November 30 ». Es-tu allé faire les soldes le Cyber Monday, qu'as-tu acheté, qu'as-tu regardé à la télévision le soir, qu'as-tu lu sur la finale de rugby — et une phrase sur les marchés.", 20, "sans", False, GREY, ww, 1.4)
mx2, mw2 = span_x(2, 2)
image(p, "readingroom.jpg", mx2, wy, mw2, 110)
p.text(mx2, wy + 128, "The Main Reading Room, Library of Congress — Carol M. Highsmith, public domain.", 15.5, "sans", False, GREY)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL　Texte modèle", 23, "sans", True, OLIVE)
MODEL_TEXT = "On Monday, November 30, I went shopping with my mother. The shops opened early for Cyber Monday, and the streets were full. I bought a scarf for £10 — a real bargain! In the evening, we watched the jungle on television together with my family. On Sunday, France played South Africa in the first Nations Championship final at Twickenham. On Saturday, we will watch Strictly Musicals Week. On Tuesday, World AIDS Day begins, and we will wear a red ribbon. It is a busy week of sales, finals and stories — and I am learning to say it all in English."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

# ---- keys ----
ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　Toutes les réponses commentées (pages 1 à 8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
PRINT_NOTES = [1, 2, 3, 4, 5, 6, 8, 11, 12, 13, 14, 15, 20, 21, 23, 25, 29, 36, 45, 47, 52, 53, 54, 56, 57, 58, 63, 65, 68, 82, 83, 84, 85, 86, 87, 88, 95, 100, 108, 109, 110, 111]
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— Page {pg} —", 16, "sans", True, OLIVE, 1.28, 3)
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
