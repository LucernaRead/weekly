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
    ("A2", "Sunday", "O SPOTY é no domingo"),
    ("A2", "writes", "writes = terceira pessoa"),
    ("A2", "starts", "starts = terceira pessoa"),
    ("A2", "have", "have = plural"),
    ("B1", "start", "start = plural"),
    ("B1", "writes", "writes = terceira pessoa"),
    ("B1", "change", "change = present simple"),
    ("B1", "watches", "watches = terceira pessoa"),
]
cnums = [reg_ex(lv, "Texto com lacunas", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following SPOTY. On ({cnums[0]})___ morning, December 13, she watches the show with her class. On Monday, she reads the news about the shortlist. She learns a new word: a shortlist is the list of final names. She ({cnums[1]})___ the word in her notebook. On Tuesday, she writes a sentence: “The timetable ({cnums[2]})___ on December 13, and the trains ({cnums[3]})___ more seats.” Her teacher smiles: “The darts ({cnums[4]})___ on December 11.” Maya ({cnums[5]})___ the prices in her notebook: the shops ({cnums[6]})___ their prices every day. On Saturday, she ({cnums[7]})___ Strictly with her family. And on Sunday, she sends her three sentences about the week to the newsroom.", 21.5)
bf.bridge("Opções:")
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
    ("A2", "C", "128 jogadores nos dardos", "How many players are in the World Darts Championship? A. 48 · B. 19 · C. 128"),
    ("A2", "B", "O SPOTY é no domingo, 13 de dezembro", "The SPOTY show is on... A. Fri, Dec 11 · B. Sun, Dec 13 · C. Sun, Dec 6"),
    ("A2", "C", "o Mundial feminino de 2035 tem 48 equipas", "How many teams will play at the 2035 Women's World Cup? A. 12 · B. 19 · C. 48"),
    ("A2", "B", "Zootropolis 2 estreou no sábado, 28 de novembro", "“Zootropolis 2” opened on... A. Nov 21 · B. Sat, Nov 28 · C. Dec 25"),
    ("A2", "A", "as escolas fecham na sexta-feira, 18 de dezembro", "Schools break up on... A. Fri, Dec 18 · B. Tue, Dec 1 · C. Sun, Dec 13"),
    ("B1", "B", "a semana de contagem termina a 24 de dezembro", "The Christmas Number One counting week ends... A. Dec 18 · B. Dec 24 · C. Dec 25"),
    ("B1", "B", "a conta sobe £443", "The energy bill rises by how much money... A. 26% · B. £443 · C. £100"),
    ("B1", "D", "A Poundland entrou em administração a 25 de novembro", "Poundland entered administration on... A. Nov 23 · B. Dec 13 · C. Nov 30 · D. Nov 25"),
    ("B1", "A", "a semifinal do Strictly é no sábado, 12 de dezembro", "The Strictly semi-final is on... A. Sat, Dec 12 · B. Sun, Dec 13 · C. Sat, Dec 5"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "Escolha múltipla", k, nt, body, size=20.5)

# ---- C. reading ----
bf.head("C　READING", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, December 7, his class is reading about SPOTY. “Harry Kane won the Ballon d'Or,” he says. “And the shortlist comes out today.” The class asks: “Is a shortlist always short?” “Yes,” says Tom. “And a record is the best result ever. France beat South Africa 40–34 — a first final.” Then Tom opens the second story: “On Friday, the darts start.” The children smile — Tom is holding a dart.", 21.5)
read_qs = [
    ("B1", "B", "O Tom é professor em Manchester", "Tom is... A. a student · B. a teacher in Manchester · C. a reporter"),
    ("B1", "C", "a lista final sai na segunda-feira, 7 de dezembro", "The SPOTY shortlist comes out on... A. December 13 · B. Sunday · C. Monday, December 7"),
    ("B1", "C", "O Tom está a segurar um dardo", "Tom is holding... A. a turkey · B. a football · C. a dart"),
    ("B1", "B", "A turma do Tom está a ler sobre o SPOTY", "Tom's class is reading about... A. the darts · B. SPOTY · C. the films"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "Escolha múltipla", k, nt, body, size=20.5)

# ---- D. sentence building ----
bf.head("D　SENTENCES", 24, gap=8)
d_items = [
    ("B1", "The final will start at 5:45 p.m.", "will + verbo",
     "Will future: “The final (start) at 5:45 p.m.” → ___"),
    ("B1", "France beat South Africa 40–34.", "beat → beat (irregular)",
     "Past simple: “France (beat) South Africa 40–34.” → ___"),
    ("B1", "more", "more than = comparativo",
     "Comparative: “£2,166 is ___ than £1,723.”"),
    ("B2", "The bid was passed by acclamation.", "was/were + past participle",
     "Passive: “The bid (pass) by acclamation.” → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "Completar a frase", k, nt, body, size=20.5)

# ---- E. paraphrase ----
bf.head("E　PARAPHRASE", 24, gap=8)
e_items = [
    ("B2", "The show comes from Salford, live.", "diz com as tuas palavras",
     "Say it in your own words: “The show is live from Salford.”"),
    ("B2", "We learn the shortlist on Monday.", "diz com as tuas palavras",
     "Say it in your own words: “The shortlist comes out on Monday.”"),
    ("B2", "The bill goes up by 26%.", "diz com as tuas palavras",
     "Say it in your own words: “The bill rises by 26%.”"),
    ("B1", "The schools close for Christmas on December 18.", "diz com as tuas palavras",
     "Say it in your own words: “The schools break up on December 18.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "Paráfrase", k, nt, body, size=20.5)

# ---- F. matching ----
bf.head("F　WORDS", 24, gap=8)
bf.match_set("A2", "Ligar as palavras",
             ["a final", "a shortlist", "a timetable", "a try"],
             ["five points in rugby",
              "the list of train times",
              "the last game of a competition",
              "the list of final names"],
             ["c", "d", "b", "a"],
             ["Final c", "Lista final d", "Horário b", "Ensaio a"],
             instr="Ligar as palavras")

# ---- G. dialogue (register first) ----
dlg_defs = [
    ("A2", "Christmas", "chegar até ao Natal"),
    ("A2", "Monday", "o último dia de envio é segunda-feira"),
    ("A2", "Friday", "18 de dezembro é sexta-feira"),
    ("A2", "stamps", "stamps = para cartas"),
    ("A2", "tomorrow", "tomorrow = o dia seguinte"),
]
gnums = [reg_ex(lv, "Diálogo", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE", 24, gap=8)
bf.para(f"— Good morning! I want to post this parcel. — Second Class or First Class? — First Class, please. — Here you are. — Thank you. Will it arrive by ({gnums[0]})___? — Yes, by Monday. — And the last posting day is ({gnums[1]})___? — Monday, December 21. — I will post it on ({gnums[2]})___, December 18. — Good idea. — Do you sell ({gnums[3]})___? — Yes, Christmas stamps. — I'll take ten, please. — Here you are. — Thank you. See you ({gnums[4]})___! — Goodbye!", 21.5)
bf.para(f"Levels: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.end_report()

# ---- writing strip ----
wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Escrita", "pergunta aberta — ver a caixa de escrita; texto modelo na caixa", "Avaliação por pontos de conteúdo")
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
p.text(MX, ky + 26, "ANSWERS　Todas as respostas com notas curtas (páginas 1–8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— Página {pg} —", 17, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"] and (pg == 8 or len(e["note"]) <= 12 or e["type"] in ("Corrigir o erro", "Ler gráficos")):
            s += f" ({e['note']})"
        parts.append(s)
    kf.para(" · ".join(parts), 15, "sans", False, INK, 1.3, 8)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
