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
    ("A2", "Monday", "il solstizio è lunedì"),
    ("A2", "writes", "writes = terza persona"),
    ("A2", "arrive", "arrive = plurale"),
    ("A2", "play", "play = plurale"),
    ("B1", "starts", "starts = terza persona"),
    ("B1", "writes", "writes = terza persona"),
    ("B1", "sail", "sail = plurale"),
    ("B1", "watches", "watches = terza persona"),
]
cnums = [reg_ex(lv, "Testo a completamento", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following Christmas. On ({cnums[0]})___ evening, December 21, she watches the shortest day end with her class. On Tuesday, she reads about Stonehenge. She learns a new word: a fixture is a match in the list. She ({cnums[1]})___ the word in her notebook. On Friday, she writes a sentence: “Two episodes ({cnums[2]})___ on Christmas morning, and the teams ({cnums[3]})___ on Boxing Day.” Her teacher smiles: “The Test ({cnums[4]})___ in Melbourne.” Maya ({cnums[5]})___ the numbers in her notebook: the yachts ({cnums[6]})___ 628 nautical miles. On Saturday, she ({cnums[7]})___ the evening match with her family. And on Sunday, she sends her three sentences about the week to the newsroom.", 21.5)
bf.bridge("Opzioni:")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. Monday　B. Sunday　C. Friday",
    "A. write　B. writes　C. is wrote",
    "A. arrives　B. arrive　C. arriving",
    "A. plays　B. play　C. playing",
    "A. start　B. starts　C. starting",
    "A. write　B. writes　C. writing",
    "A. sails　B. sail　C. sailing",
    "A. watching　B. watch　C. watches",
]):
    bf.para(f"{n}. [{lv}] {opts}", 19.5, "sans", False, INK, 1.32, 2)

bf.head("B　MULTIPLE CHOICE", 24, gap=8)
mcq = [
    ("A2", "C", "sette partite di Boxing Day", "Premier League matches on Boxing Day: ... A. one　B. three　C. seven"),
    ("A2", "B", "solstizio lun. 21 dic.", "The winter solstice is on... A. Tue, Dec 22　B. Mon, Dec 21　C. Fri, Dec 25"),
    ("A2", "C", "Natale ven. 25 dic.", "Christmas Day is on... A. Sat, Dec 26　B. Mon, Dec 28　C. Fri, Dec 25"),
    ("A2", "B", "Harry Potter il 25 dic.", "The Harry Potter episodes arrive on... A. Dec 21　B. Dec 25　C. Dec 26"),
    ("A2", "A", "discorso del re alle 15", "The King's Speech is at... A. 3 p.m.　B. 8 a.m.　C. 1 p.m."),
    ("B1", "B", "Australia contro Nuova Zelanda", "The Boxing Day Test is Australia against... A. England　B. New Zealand　C. India"),
    ("B1", "D", "regata di 628 miglia nautiche", "The Sydney to Hobart race is... A. 81 nautical miles　B. 100 nautical miles　C. 26 nautical miles　D. 628 nautical miles"),
    ("B1", "A", "prima partita: Canada–Svizzera", "Canada play first against... A. Switzerland　B. Sweden　C. Norway"),
    ("B1", "B", "finale di freccette dom. 3 gen.", "The darts final is on... A. Dec 27　B. Sun, Jan 3　C. Dec 26"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "Scelta multipla", k, nt, body, size=20.5)

bf.head("C　READING", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, December 21, his class is reading about the solstice. “London has seven hours and forty-nine minutes of daylight,” he says. “And on Boxing Day, seven matches are played.” The class asks: “Is seven a lot?” “Yes,” says Tom. “And a fixture is a match in the list. Australia play New Zealand in Melbourne.” Then Tom opens the second story: “On Saturday, the yachts sail to Hobart.” The children smile — Tom is holding a toy boat.", 21.5)
read_qs = [
    ("B1", "A", "Tom, insegnante a Manchester", "Tom is... A. a teacher in Manchester　B. a student　C. a reporter"),
    ("B1", "B", "luce diurna a Londra: 7 h 49", "London daylight is... A. 6 hours 58 minutes　B. 7 hours 49 minutes　C. 12 hours"),
    ("B1", "C", "Tom tiene una barchetta giocattolo", "Tom is holding... A. a dart　B. a football　C. a toy boat"),
    ("B1", "B", "classe di Tom: il solstizio", "Tom's class is reading about... A. the darts　B. the solstice　C. the films"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "Scelta multipla", k, nt, body, size=20.5)

bf.head("D　SENTENCES", 24, gap=8)
d_items = [
    ("B1", "The winner will be announced on Christmas Day.", "will + verb",
     "Will future: “The winner (be announced) on Christmas Day.” → ___"),
    ("B1", "Seven matches are played on Boxing Day.", "are + participio passato",
     "Passive: “Seven matches (play) on Boxing Day.” → ___"),
    ("B1", "busier", "busy → busier",
     "Comparative: “Boxing Day is ___ than Christmas Day for sport.”"),
    ("B2", "Wham! were Christmas Number One in 2024.", "be → were",
     "Past simple: “Wham! (be) Christmas Number One in 2024.” → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "Completa la frase", k, nt, body, size=20.5)

bf.head("E　PARAPHRASE", 24, gap=8)
e_items = [
    ("B2", "We learn the winner at lunchtime.", "dillo con parole tue",
     "Say it in your own words: “The winner is announced at lunchtime.”"),
    ("B2", "The yachts leave Sydney at 1 p.m.", "dillo con parole tue",
     "Say it in your own words: “The yachts start from Sydney at 1 p.m.”"),
    ("B2", "The days grow longer after December 21.", "dillo con parole tue",
     "Say it in your own words: “The days get longer after December 21.”"),
    ("B1", "The holiday moves to Monday.", "dillo con parole tue",
     "Say it in your own words: “The bank holiday is on Monday this year.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "Parafrasi", k, nt, body, size=20.5)

bf.head("F　WORDS", 24, gap=8)
bf.match_set("A2", "Abbina le parole",
             ["a fixture", "the blackout", "the solstice", "leftovers"],
             ["no live football on Saturday afternoon television",
              "food left from Christmas dinner",
              "a match in the list",
              "the shortest day of the year"],
             ["c", "a", "d", "b"],
             ["fixture c", "blackout a", "solstice d", "leftovers b"],
             instr="Abbina le parole")

dlg_defs = [
    ("A2", "Saturday", "giorno della partita: sabato"),
    ("A2", "start", "start = la partita comincia"),
    ("A2", "seats", "seats = posti a sedere"),
    ("A2", "popcorn", "popcorn = per la partita"),
    ("A2", "evening", "evening = dopo le 18"),
]
gnums = [reg_ex(lv, "Dialogo", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE", 24, gap=8)
bf.para(f"— Good evening! Two tickets for the match, please. — Saturday or Sunday? — ({gnums[0]})___, please — Boxing Day. — Here you are. — Thank you. What time does it ({gnums[1]})___? — At 8 p.m. — Are the ({gnums[2]})___ good? — Yes, near the middle. — Do you sell ({gnums[3]})___? — Yes, popcorn and drinks. — Thank you. Good ({gnums[4]})___! — Goodbye!", 21.5)
bf.para(f"Livelli: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.end_report()

wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Scrittura", "domanda aperta — vedi il riquadro di scrittura; testo modello nel riquadro", "valutato sui contenuti")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “Is Boxing Day sport a good tradition?” Tell us: do you watch sport at Christmas, what do you watch, who do you watch with — and one sentence about sport in another country. The best texts will appear in VOL.10 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
mx2, mw2 = span_x(2, 2)
p.rect(mx2, wy, mw2, 140, fill="#f0eee5")
p.text(mx2 + 22, wy + 38, "WORDS FOR YOUR TEXT", 23, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 72, "a tradition — leftovers — a fixture — at half-time — in summer heat — for their country.", 20, "serif", False, INK, mw2 - 44, 1.42)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL", 23, "sans", True, OLIVE)
MODEL_TEXT = "I think Boxing Day sport is a good tradition. After Christmas dinner, my family is tired and happy, and sport gives the day a shape. I watch football with my brother, and we eat leftovers at half-time. The matches are not the most important of the year, but everybody is home, so everybody watches. In Australia, people watch cricket in summer heat, and in Canada young players play ice hockey. One date, many sports. A tradition is a story a country tells every year — and Boxing Day tells it well."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　Tutte le risposte (pagine 1–8), 75 con brevi note", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— Pagina {pg} —", 17, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"] and (pg == 8 or len(e["note"]) <= 12 or e["type"] in ("Correggi l’errore", "Lettura del grafico")):
            s += f" ({e['note']})"
        parts.append(s)
    kf.para("　".join(parts), 15, "sans", False, INK, 1.3, 8)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
