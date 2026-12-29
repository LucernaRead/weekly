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
    ("A2", "Monday", "schoolperiode begint maandag"),
    ("A2", "writes", "writes = derde persoon"),
    ("A2", "play", "play = meervoud"),
    ("A2", "wears", "wears = derde persoon"),
    ("B1", "starts", "starts = derde persoon"),
    ("B1", "writes", "writes = derde persoon"),
    ("B1", "play", "play = meervoud"),
    ("B1", "watches", "watches = derde persoon"),
]
cnums = [reg_ex(lv, "Gatentekst", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is back at school. On ({cnums[0]})___ morning, January 4, she walks to the school gate with her class. On Tuesday, she reads about Twelfth Night. She learns a new word: a term is the school season between holidays. She ({cnums[1]})___ the word in her notebook. On Wednesday, she writes a sentence: “The young players ({cnums[2]})___ for gold, and the crowd ({cnums[3]})___ pink in Sydney.” Her teacher smiles: “The festival ({cnums[4]})___ on Thursday.” Maya ({cnums[5]})___ the numbers in her notebook: the clubs ({cnums[6]})___ in thirty-two cup ties. On Sunday, she ({cnums[7]})___ the tennis final with her family. And on Monday, she sends her three sentences about the week to the newsroom.", 21.5)
bf.bridge("Opties:")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. Monday　B. Sunday　C. Friday",
    "A. write　B. writes　C. is wrote",
    "A. plays　B. play　C. playing",
    "A. wears　B. wear　C. wearing",
    "A. start　B. starts　C. starting",
    "A. write　B. writes　C. writing",
    "A. plays　B. play　C. playing",
    "A. watching　B. watch　C. watches",
]):
    bf.para(f"{n}. [{lv}] {opts}", 19.5, "sans", False, INK, 1.32, 2)

bf.head("B　MULTIPLE CHOICE", 24, gap=8)
mcq = [
    ("A2", "C", "vijf wedstrijden op 5 jan.", "Premier League matches on Tuesday, January 5: ... A. four　B. ten　C. five"),
    ("A2", "B", "schoolperiode begint ma. 4 jan.", "The spring term begins on... A. Fri, Jan 1　B. Mon, Jan 4　C. Sun, Jan 10"),
    ("A2", "C", "Twelfth Night: di. 5 jan.", "Twelfth Night is on... A. Thu, Jan 7　B. Mon, Jan 4　C. Tue, Jan 5"),
    ("A2", "B", "het festival opent 7 jan.", "Sydney Festival opens on... A. Jan 25　B. Thu, Jan 7　C. Jan 10"),
    ("A2", "A", "de Pink Test begint 4 jan.", "The Pink Test begins on... A. Mon, Jan 4　B. Jan 6　C. midnight"),
    ("B1", "B", "Canada versloeg Zwitserland 7-3", "Canada beat Switzerland by... A. 3-1　B. 7-3　C. 5-2"),
    ("B1", "D", "32 duels", "FA Cup third-round ties: ... A. 16　B. 18　C. 64　D. 32"),
    ("B1", "A", "Wham! won drie keer", "“Last Christmas” has won the crown... A. three times　B. once　C. twice"),
    ("B1", "B", "de goudwedstrijd is di. 5 jan.", "The gold medal game is on... A. Jan 4　B. Tue, Jan 5　C. Jan 10"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "Meerkeuze", k, nt, body, size=20.5)

bf.head("C　READING", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, January 4, his class is back at school. “The term begins today,” he says. “And the tree comes down tomorrow.” The class asks: “Is Scotland back too?” “Not yet,” says Tom. “Scotland keeps Monday. And a tie is one cup match. The cup has thirty-two ties.” Then Tom opens the second story: “On Wednesday, the crowd wears pink in Sydney.” The children smile — Tom is holding a pink shirt.", 21.5)
read_qs = [
    ("B1", "A", "Tom is leraar in Manchester", "Tom is... A. a teacher in Manchester　B. a student　C. a reporter"),
    ("B1", "B", "de schoolperiode begint maandag", "The term begins on... A. Tuesday　B. Monday　C. Friday"),
    ("B1", "C", "Tom houdt een roze shirt vast", "Tom is holding... A. a dart　B. a football　C. a pink shirt"),
    ("B1", "B", "32 duels", "The cup has... A. 16 ties　B. 32 ties　C. 18 ties"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "Meerkeuze", k, nt, body, size=20.5)

bf.head("D　SENTENCES", 24, gap=8)
d_items = [
    ("B1", "The list will be published in The Gazette.", "will + werkwoord",
     "Will future: “The list (be published) in The Gazette.” → ___"),
    ("B1", "Thirty-two ties are played this weekend.", "are + voltooid deelwoord",
     "Passive: “Thirty-two ties (play) this weekend.” → ___"),
    ("B1", "colder", "cold → colder",
     "Comparative: “Edmonton is ___ than Sydney in January.”"),
    ("B2", "Everybody sang “Last Christmas”.", "sing → sang",
     "Past simple: “Everybody (sing) “Last Christmas”.” → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "Zin aanvullen", k, nt, body, size=20.5)

bf.head("E　PARAPHRASE", 24, gap=8)
e_items = [
    ("B2", "We learn the names in late December.", "zeg het in je eigen woorden",
     "Say it in your own words: “The list is published in late December.”"),
    ("B2", "The festival is in Sydney in summer.", "zeg het in je eigen woorden",
     "Say it in your own words: “Sydney Festival opens in the summer.”"),
    ("B2", "In Britain, days grow longer after Dec 21.", "zeg het in je eigen woorden",
     "Say it in your own words: “In Britain, the days get longer after Dec 21.”"),
    ("B1", "The holiday is on Monday in Scotland.", "zeg het in je eigen woorden",
     "Say it in your own words: “Scotland keeps Monday as a holiday.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "Parafrase", k, nt, body, size=20.5)

bf.head("F　WORDS", 24, gap=8)
bf.match_set("A2", "Woorden koppelen",
             ["a term", "a tie", "Twelfth Night", "pink"],
             ["the colour of Jane McGrath Day",
              "the evening of January 5",
              "the school season between holidays",
              "one cup match"],
             ["c", "d", "b", "a"],
             ["term c", "tie d", "Twelfth Night b", "pink a"],
             instr="Woorden koppelen")

dlg_defs = [
    ("A2", "Sunday", "de finale is op zondag"),
    ("A2", "start", "start = de finale begint"),
    ("A2", "seats", "seats = plaatsen om te zitten"),
    ("A2", "popcorn", "popcorn = voor de finale"),
    ("A2", "evening", "evening = na 18 uur"),
]
gnums = [reg_ex(lv, "Dialoog", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE", 24, gap=8)
bf.para(f"— Good evening! Two tickets for the tennis final, please. — Saturday or Sunday? — ({gnums[0]})___, please — January 10. — Here you are. — Thank you. What time does it ({gnums[1]})___? — At 5:30 p.m. — Are the ({gnums[2]})___ good? — Yes, near the middle. — Do you sell ({gnums[3]})___? — Yes, popcorn and drinks. — Thank you. Good ({gnums[4]})___! — Goodbye!", 21.5)
bf.para(f"Niveaus: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.head("CHECK YOURSELF", 24, gap=8)
bf.para("Tel je antwoorden voordat je naar de sleutel kijkt. Welke pagina was het moeilijkst — de schoolperiode, de beker of het roze? Lees die pagina nog eens en probeer daarna het schrijfdeel. Kleine stappen, elke dag.", 21.5)
bf.end_report()

wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Schrijven", "open vraag — zie het schrijfblok; voorbeeldtekst in het blok", "beoordeeld op inhoudspunten")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “Is the first Monday back hard?” Tell us: what is hard, what helps, who do you tell — and one sentence about January in another country. The best texts will appear in VOL.12 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
mx2, mw2 = span_x(2, 2)
p.rect(mx2, wy, mw2, 140, fill="#f0eee5")
p.text(mx2 + 22, wy + 38, "WORDS FOR YOUR TEXT", 23, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 72, "a term — the first Monday — every day — small steps — in summer heat — for their country.", 20, "serif", False, INK, mw2 - 44, 1.42)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL", 23, "sans", True, OLIVE)
MODEL_TEXT = "I think the first Monday back is hard, but only for one day. The alarm is early, the morning is dark, and my bag is heavy. What helps me is a small plan: ten minutes of English with my morning coffee, every day of the term. I tell my sister, because a promise with a witness is stronger. In Sydney, January is summer and the crowd wears pink; in Edmonton, young players chase gold on the ice. One Monday, many beginnings. The first Monday tells the truth — and then it gets easier."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　Alle antwoorden (pagina 1–8), 76 met korte uitleg", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— PAGINA {pg} —", 17, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"] and (pg == 8 or len(e["note"]) <= 12 or e["type"] in ("Fout verbeteren", "Grafiek lezen")):
            s += f" ({e['note']})"
        parts.append(s)
    kf.para("　".join(parts), 15, "sans", False, INK, 1.3, 8)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
