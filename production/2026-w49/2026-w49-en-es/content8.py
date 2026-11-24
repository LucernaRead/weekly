# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TEST (all levels) =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EXERCISES & ANSWERS　Ejercicios y respuestas", "The Lucerna", "ALL LEVELS　Test yourself　Ponte a prueba")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "Sunday", "Domingo, 29 de noviembre"),
    ("A2", "writes", "writes, tercera persona del singular"),
    ("A2", "are", "are, plural"),
    ("A2", "opened", "opened, pasado"),
    ("B1", "writes", "writes, tercera persona del singular"),
    ("B1", "change", "change, presente"),
    ("B1", "watches", "watches, 3.ª persona"),
    ("B1", "sends", "sends, tercera persona"),
]
cnums = [reg_ex(lv, "Completar el texto", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　CLOZE　Completa el texto", 24, gap=8)
bf.para(f"Maya is a student in London. This week, she is following the final. On ({cnums[0]})___ morning, November 29, she watches the rugby final with her class. On Monday, she reads the news about Cyber Monday. She learns a new word: a final is the last game of a competition. She ({cnums[1]})___ the word in her notebook. On Tuesday, she writes a sentence: “St Andrew's Day is on November 30, and the markets ({cnums[2]})___ open.” Her teacher smiles: “Winter Wonderland ({cnums[3]})___ on November 19.” Maya ({cnums[4]})___ the prices in her notebook: the shops ({cnums[5]})___ their prices every day. On Saturday, she ({cnums[6]})___ Strictly with her family. And on Sunday, she ({cnums[7]})___ her three sentences about the week to the newsroom.", 21.5)
bf.bridge("Opciones:")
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
bf.head("B　MULTIPLE CHOICE　Opción", 24, gap=8)
mcq = [
    ("A2", "C", "Primera Nations Championship: 12 equipos", "How many teams played in the first Nations Championship? A. 48 · B. 19 · C. 12"),
    ("A2", "B", "Final del Nations Championship, 29 de noviembre", "The Nations Championship final is on... A. Fri, Nov 27 · B. Sun, Nov 29 · C. Sun, Dec 6"),
    ("A2", "C", "Mundial femenino 2035: 48 equipos", "How many teams will play at the 2035 Women's World Cup? A. 12 · B. 19 · C. 48"),
    ("A2", "B", "Zootropolis 2, 26 de noviembre", "“Zootropolis 2” opens on... A. Nov 21 · B. Thu, Nov 26 · C. Dec 25"),
    ("A2", "A", "Día de San Andrés, 30 de noviembre", "St Andrew's Day is on... A. Mon, Nov 30 · B. Tue, Dec 1 · C. Sun, Nov 29"),
    ("B1", "B", "Cuadro de Van Gogh: 145 M £", "The Van Gogh painting sold for... A. £17.8 million · B. £145 million · C. £591 million"),
    ("B1", "B", "Inflación en octubre: 3,6 %", "Inflation in October was... A. 2.6% · B. 3.6% · C. 26%"),
    ("B1", "D", "Estudio EDITH: casi 700.000 mujeres", "The EDITH trial will take... A. nearly 70,000 women · B. 30 women · C. 10 million women · D. nearly 700,000 women"),
    ("B1", "A", "Semana de los musicales, 5 de diciembre", "Musicals Week is on... A. Sat, Dec 5 · B. Sun, Dec 6 · C. Sat, Nov 21"),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "Opción múltiple", k, nt, body, size=20.5)

# ---- C. reading ----
bf.head("C　READING　Comprensión", 24, gap=8)
bf.para("Tom is a teacher in Manchester. On Monday, November 30, his class is reading about the rugby final. “France play South Africa on Sunday,” he says. “And Cyber Monday is on November 30.” The class asks: “Is a final always the last game?” “Yes,” says Tom. “And a record is the best result ever. The Van Gogh sold for £145 million — a record.” Then Tom opens the second story: “On Tuesday, World AIDS Day begins.” The children smile — Tom is holding a red ribbon.", 21.5)
read_qs = [
    ("B1", "B", "Tom es profesor en Mánchester", "Tom is... A. a student · B. a teacher in Manchester · C. a reporter"),
    ("B1", "C", "Final de rugby, domingo 29 de noviembre", "The rugby final is on... A. December 6 · B. Monday · C. Sunday, November 29"),
    ("B1", "C", "Tom lleva una cinta roja", "Tom is holding... A. a turkey · B. a football · C. a red ribbon"),
    ("B1", "B", "La clase de Tom lee sobre la final de rugby", "Tom's class is reading about... A. the Ashes · B. the rugby final · C. the film"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "Comprensión lectora", k, nt, body, size=20.5)

# ---- D. sentence building ----
bf.head("D　SENTENCES　A completar", 24, gap=8)
d_items = [
    ("B1", "The final will start at 4:40 p.m.", "will + infinitivo",
     "Will future: “The final (start) at 4:40 p.m.” → ___"),
    ("B1", "The painting sold for £145 million.", "sell → sold",
     "Past simple: “The painting (sell) for £145 million.” → ___"),
    ("B1", "more", "more than, el comparativo",
     "Comparative: “£2,166 is ___ than £1,716.”"),
    ("B2", "The trees were painted by Van Gogh.", "was/were + participio",
     "Passive: “The trees (paint) by Van Gogh.” → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "Completar frases", k, nt, body, size=20.5)

# ---- E. translation ----
bf.head("E　TRANSLATION　Traducción", 24, gap=8)
e_items = [
    ("B2", "La final es el domingo 29 de noviembre.", "final=final",
     "Translate: “The final is on Sunday, November 29.”"),
    ("B2", "Un récord es la mejor marca de la historia.", "record=récord",
     "Translate: “A record is the best result ever.”"),
    ("B2", "La energía no es solo una factura.", "energy=energía",
     "Translate: “Energy is not only a bill.”"),
    ("B1", "En la jungla, la última semana es la más dura.", "the last week=la última semana",
     "Translate: “In the jungle, the last week is the hardest week.”"),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "Traducir", k, nt, body, size=20.5)

# ---- F. matching ----
bf.head("F　WORDS　Empareja", 24, gap=8)
bf.match_set("A2", "Emparejar",
             ["a final", "a record", "a ribbon", "a trial"],
             ["a challenge that wins food",
              "a thin strip of cloth",
              "the best result ever",
              "the last game of a competition"],
             ["d", "c", "b", "a"],
             ["final=final d", "record=récord c", "ribbon=cinta b", "trial=prueba a"],
             instr="Empareja")

# ---- G. dialogue (register first) ----
dlg_defs = [
    ("A2", "bargain", "bargain = ganga"),
    ("A2", "card", "card = tarjeta"),
    ("A2", "Sunday", "Sunday = domingo"),
    ("A2", "six", "six = las seis"),
    ("A2", "tomorrow", "tomorrow = mañana"),
]
gnums = [reg_ex(lv, "Completar el diálogo", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE　El diálogo", 24, gap=8)
bf.para(f"— Good morning! How much is this scarf? — Ten pounds. — That's a real ({gnums[0]})___! — Yes, a very good price. — Do you take a ({gnums[1]})___? — Yes, cash or card. — I'll take two for Sunday, please. — Here you are. — Thank you. Is the market open on ({gnums[2]})___? — Yes, every day. — And it closes at ({gnums[3]})___? — At six. — See you ({gnums[4]})___! — Goodbye!", 21.5)
bf.para(f"Levels: {gnums[0]}–{gnums[-1]} [A2]", 19.5, "sans", False, GREY, 1.32, 2)
bf.end_report()

# ---- writing strip ----
wy = 1570
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Redacción", "Pregunta abierta — véanse los puntos en el recuadro de redacción; el modelo está en el recuadro de esta página", "Se puntúa por puntos")
wx, ww = span_x(0, 2)
p.text(wx, wy + 26, "H　WRITING　Escritura [B1]", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Write a short text (80 to 100 words): “My Monday, November 30”. Tell us: did you go shopping on Cyber Monday, what did you buy, what did you watch on television, what did you read about the rugby final — and one sentence about the markets. The best texts will appear in VOL.7 (page 7, “Readers' Corner”).", 21.5, "serif", False, INK, ww, 1.45)
p.para(wx, wy + 190, "Escribe en inglés 80–100 palabras: “My Monday, November 30”. ¿Fuiste de compras el Cyber Monday, qué compraste, qué viste en la televisión por la noche, qué leíste sobre la final de rugby — y una frase sobre los mercados.", 20, "sans", False, GREY, ww, 1.4)
mx2, mw2 = span_x(2, 2)
image(p, "readingroom.jpg", mx2, wy, mw2, 110)
p.text(mx2, wy + 128, "The Main Reading Room, Library of Congress — Carol M. Highsmith, public domain.", 15.5, "sans", False, GREY)
p.rect(mx2, wy + 150, mw2, 280, fill=BOX)
p.text(mx2 + 22, wy + 188, "MODEL　Modelo", 23, "sans", True, OLIVE)
MODEL_TEXT = "On Monday, November 30, I went shopping with my mother. The shops opened early for Cyber Monday, and the streets were full. I bought a scarf for £10 — a real bargain! In the evening, we watched the jungle on television together with my family. On Sunday, France played South Africa in the first Nations Championship final at Twickenham. On Saturday, we will watch Strictly Musicals Week. On Tuesday, World AIDS Day begins, and we will wear a red ribbon. It is a busy week of sales, finals and stories — and I am learning to say it all in English."
p.para(mx2 + 22, wy + 224, MODEL_TEXT, 20, "serif", False, INK, mw2 - 44, 1.42)
print("MODEL words:", sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t)))

# ---- keys ----
ky = wy + 462
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANSWERS　Respuestas y notas (páginas 1–8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
PRINT_NOTES = [1, 2, 3, 4, 5, 6, 8, 11, 12, 13, 14, 15, 20, 21, 23, 25, 29, 36, 45, 47, 52, 53, 54, 56, 57, 58, 63, 65, 68, 82, 83, 84, 85, 86, 87, 88, 95, 100, 108, 109, 110, 111]
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— Página {pg} —", 17, "sans", True, OLIVE, 1.28, 3)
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
