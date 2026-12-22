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
    ("A2", "Thursday", "oudejaarsavond is op donderdag"),
    ("A2", "writes", "writes = derde persoon"),
    ("A2", "count", "count = meervoud"),
    ("A2", "play", "play = meervoud"),
    ("B1", "starts", "starts = derde persoon"),
    ("B1", "writes", "writes = derde persoon"),
    ("B1", "sail", "sail = meervoud"),
    ("B1", "watches", "watches = derde persoon"),
]
cnums = [reg_ex(lv, "Gatentekst", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following the new year. On ({cnums[0]})___ evening, December 31, she watches the fireworks with her class. On Friday, she reads about Hogmanay. She learns a new word: a countdown is the last seconds before midnight. She ({cnums[1]})___ the word in her notebook. On Saturday, she writes a sentence: “Four cities ({cnums[2]})___ down to midnight, and the teams ({cnums[3]})___ on January 2.” Her teacher smiles: “The parade ({cnums[4]})___ at 1 p.m.” Maya ({cnums[5]})___ the numbers in her notebook: the yachts ({cnums[6]})___ 628 nautical miles. On Sunday, she ({cnums[7]})___ the darts final with her family. And on Monday, she sends her three sentences about the week to the newsroom.", 21.5)
bf.bridge("Opties:")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. Thursday　B. Sunday　C. Friday",
    "A. write　B. writes　C. is wrote",
    "A. counts　B. count　C. counting",
    "A. plays　B. play　C. playing",
    "A. start　B. starts　C. starting",
    "A. write　B. writes　C. writing",
    "A. sails　B. sail　C. sailing",
    "A. watching　B. watch　C. watches",
]):
    bf.para(f"{n}. [{lv}] {opts}", 19.5, "sans", False, INK, 1.32, 2)

bf.head("B　MULTIPLE CHOICE", 24, gap=8)
mcq = [
    ("A2", "C", "drie wedstrijden op 29 dec.", "Premier League matches on Tuesday, December 29: ... A. one　B. seven　C. three"),
    ("A2", "B", "oudejaarsavond: do. 31 dec.", "New Year's Eve is on... A. Fri, Jan 1　B. Thu, Dec 31　C. Sun, Jan 3"),
    ("A2", "C", "Nieuwjaarsdag: vr. 1 jan.", "New Year's Day is on... A. Thu, Dec 31　B. Mon, Jan 4　C. Fri, Jan 1"),
    ("A2", "B", "Hogmanay begint op 29 dec.", "Hogmanay in Edinburgh begins on... A. Dec 25　B. Tue, Dec 29　C. Jan 1"),
    ("A2", "A", "de parade in Londen begint om 13.00 uur", "The London parade starts at... A. 1 p.m.　B. 8 p.m.　C. midnight"),
    ("B1", "B", "Canada tegen Tsjechië op 31 dec.", "Canada play Czechia on... A. Dec 28　B. Thu, Dec 31　C. Jan 2"),
    ("B1", "D", "de dartswinnaar krijgt £1 miljoen", "The darts winner takes... A. £5 million　B. £60,000　C. £31,000　D. £1 million"),
    ("B1", "A", "Raducanu speelt tegen Parry", "Raducanu's comeback match is against... A. Diane Parry　B. a Canadian　C. an Australian"),
    ("B1", "B", "de dartsfinale is op zo. 3 jan.", "The darts final is on... A. Jan 1　B. Sun, Jan 3　C. Dec 31"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "Meerkeuze", k, nt, body, size=20.5)

bf.head("C　READING", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Thursday, December 31, his class is reading about the four midnights. “Auckland goes first,” he says. “And the countdown is the same in every city.” The class asks: “Is Toronto last?” “Yes,” says Tom. “And a resolution is a promise to yourself. Dry January runs for 31 days.” Then Tom opens the second story: “On Friday, the swimmers run into the cold sea in Vancouver.” The children smile — Tom is holding a toy boat.", 21.5)
read_qs = [
    ("B1", "A", "Tom is leraar in Manchester", "Tom is... A. a teacher in Manchester　B. a student　C. a reporter"),
    ("B1", "B", "Auckland gaat als eerste", "The first midnight is in... A. Toronto　B. Auckland　C. London"),
    ("B1", "C", "Tom houdt een speelgoedboot vast", "Tom is holding... A. a dart　B. a football　C. a toy boat"),
    ("B1", "B", "Dry January duurt 31 dagen", "Dry January runs for... A. 7 days　B. 31 days　C. 60 days"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "Meerkeuze", k, nt, body, size=20.5)

bf.head("D　SENTENCES", 24, gap=8)
d_items = [
    ("B1", "The list will be published in The Gazette.", "will + werkwoord",
     "Will future: “The list (be published) in The Gazette.” → ___"),
    ("B1", "Three matches are played on Tuesday.", "are + voltooid deelwoord",
     "Passive: “Three matches (play) on Tuesday.” → ___"),
    ("B1", "colder", "cold → colder",
     "Comparative: “Toronto is ___ than Auckland at New Year.”"),
    ("B2", "Everybody sang Auld Lang Syne.", "sing → sang",
     "Past simple: “Everybody (sing) Auld Lang Syne.” → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "Maak de zin af", k, nt, body, size=20.5)

bf.head("E　PARAPHRASE", 24, gap=8)
e_items = [
    ("B2", "We learn the names in late December.", "zeg het in je eigen woorden",
     "Say it in your own words: “The list is published in late December.”"),
    ("B2", "The parade walks from Piccadilly to Westminster.", "zeg het in je eigen woorden",
     "Say it in your own words: “The parade starts at Piccadilly and ends at Westminster.”"),
    ("B2", "In Britain, days grow longer after Dec 21.", "zeg het in je eigen woorden",
     "Say it in your own words: “In Britain, the days get longer after Dec 21.”"),
    ("B1", "The holiday moves to Monday.", "zeg het in je eigen woorden",
     "Say it in your own words: “Scotland's holiday is on Monday this year.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "Parafrase", k, nt, body, size=20.5)

bf.head("F　WORDS", 24, gap=8)
bf.match_set("A2", "Koppel de woorden",
             ["a countdown", "a resolution", "Hogmanay", "fireworks"],
             ["lights in the sky",
              "a promise to yourself",
              "the last seconds before midnight",
              "New Year in Scotland"],
             ["c", "b", "d", "a"],
             ["countdown c", "resolution b", "Hogmanay d", "fireworks a"],
             instr="Koppel de woorden")

dlg_defs = [
    ("A2", "Sunday", "de finale is op zondag"),
    ("A2", "start", "start = de finale begint"),
    ("A2", "seats", "seats = zitplaatsen"),
    ("A2", "popcorn", "popcorn = voor de finale"),
    ("A2", "evening", "evening = na 18.00 uur"),
]
gnums = [reg_ex(lv, "Dialoog", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE", 24, gap=8)
bf.para(f"— Good evening! Two tickets for the darts final, please. — Saturday or Sunday? — ({gnums[0]})___, please — January 3. — Here you are. — Thank you. What time does it ({gnums[1]})___? — At 8 p.m. — Are the ({gnums[2]})___ good? — Yes, near the middle. — Do you sell ({gnums[3]})___? — Yes, popcorn and drinks. — Thank you. Good ({gnums[4]})___! — Goodbye!", 21.5)
bf.para(f"Niveaus: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.head("CHECK YOURSELF", 24, gap=8)
bf.para("Tel je antwoorden voordat je naar de oplossingen kijkt. Welke pagina was het moeilijkst — de klokken, het vuur of de onderscheidingen? Lees die pagina opnieuw en probeer daarna de schrijfopdracht. Kleine stappen, elke dag.", 21.5)
bf.end_report()

wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Schrijven", "geen eenduidig antwoord — zie het schrijfblok; voorbeeldtekst in het blok", "beoordeeld op inhoudspunten")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “Is a New Year resolution a good idea?” Tell us: do you make resolutions, what is yours this year, who do you tell — and one sentence about New Year in another country. The best texts will appear in VOL.11 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
mx2, mw2 = span_x(2, 2)
p.rect(mx2, wy, mw2, 140, fill="#f0eee5")
p.text(mx2 + 22, wy + 38, "WORDS FOR YOUR TEXT", 23, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 72, "a resolution — a clean page — every day — small steps — in summer heat — for their country.", 20, "serif", False, INK, mw2 - 44, 1.42)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL", 23, "sans", True, OLIVE)
MODEL_TEXT = "I think a New Year resolution is a good idea, if it is small. A clean page is exciting, but a big promise breaks in a week. My resolution this year is to read English every day, for ten minutes, with my morning coffee. I tell my sister, because a promise with a witness is stronger. In Scotland, people sing at the bells and visit their friends; in Auckland, the year begins in summer. One date, many beginnings. A resolution is a story you tell about next year — tell it small, and keep it."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　Alle antwoorden (pagina 1–8), 73 met korte uitleg", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— Pagina {pg} —", 17, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"] and (pg == 8 or len(e["note"]) <= 12 or e["type"] in ("Verbeter de fout", "Grafieken lezen")):
            s += f" ({e['note']})"
        parts.append(s)
    kf.para("　".join(parts), 15, "sans", False, INK, 1.3, 8)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
