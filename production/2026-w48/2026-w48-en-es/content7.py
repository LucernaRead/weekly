# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND　La lengua en mano", "The Lucerna", "A2 → B2　Phrases of the week　Frases de la semana")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　bargain", 28)
f.gloss("bargain significa «ganga»: buen precio, no necesariamente mala calidad.")
f.para("bargain = a thing bought for less than its usual price. “A real bargain!” = a very good price.", 23.5)
f.para("A2: “I bought a book for £5 — a real bargain!” The price is low, and the book is good. A bargain is a good price, not a cheap thing.", 23.5)
f.para("Try it: sale / bargain — the sale is the event, the bargain is the thing you buy. “The sale is on. I found a bargain.”", 23.5)

f.head("WORDS　B1　more / less", 28)
f.gloss("comparative = el comparativo: con more than / less than hablamos de cantidad y de tamaño.")
f.para("more than = a bigger number than. less than = a smaller number than. £100 is more than £5. £5 is less than £100.", 23.5)
f.para("B1: “£100 is more than the £5 I spent.” With numbers, use more than and less than: more people, less money, more seats, less time.", 23.5)
f.para("Try it: “The film is longer than the trailer.” “The book is cheaper than the film.”", 23.5)

f.head("GRAMMAR　A2　will + verb", 28)
f.gloss("will + infinitivo: para lo que va a pasar; en las preguntas, will va al principio.")
f.para("The sales will end on November 30. Advent will begin on Sunday. Will the price fall again? Nobody knows.", 23.5)
f.para("Rule: will + verb, no -s, no -ed. “She will buy.” “They will watch.” Question: “Will they shop on Friday?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("present perfect = el presente perfecto: have/has + participio pasado, para lo que empezó y sigue vigente.")
f.para("The sales have started already. The shops have opened early. “Have started” = they started, and they are still on.", 23.5)
f.para("Rule: have/has + past participle. “I have bought a book.” “She has lit the candle.” Question: “Have you bought a bargain?”", 23.5)

f.head("GRAMMAR　B2　headlines", 28)
f.gloss("headline present = el presente de los titulares: los periódicos cuentan en presente lo que ya ha pasado.")
f.para("Newspapers often use the present in headlines for what already happened: “Shops Open Early for Black Friday” — the shops opened, but the headline says Open. The present makes the news feel fresh. This issue's headline does the opposite on purpose: “Black Friday Week: The Sales Started Early” uses Started, the past — because the news is the early start, not the day itself.", 23.5)

f.head("GRAMMAR　B2　if + will", 28)
f.gloss("first conditional = el primer condicional: if + presente, will + verbo, para hablar de lo posible.")
f.para("If you buy early, you will save money. If the price falls, I will buy two. If = when this happens, that happens.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Frases de oro (frases originales de este número): memorízalas y la próxima vez podrás escribir así.")
gold = [
    ("Black Friday is one day. The sales last all month.", "P1"),
    ("A bargain is not a bargain if you did not need it.", "P1"),
    ("The tree stood on a table, not on the floor.", "P2"),
    ("Two witches, one fox — and a ballroom in Blackpool.", "P3"),
    ("The first international ended 0–0 — and football has never stopped since.", "P4"),
    ("In the jungle, a star is a meal.", "P5"),
    ("A budget is a plan, not a present.", "P6"),
    ("A hundred pounds does not buy a winter — but it buys a warmer one.", "P6"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"—— From page {src.replace('P', '')} of this issue.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS　Ejercicios", 28)
f.bridge("Completa con estas palabras: bargain / more / less / will / started / whether / chose / opens.")
f.ex("A2", "Frases de oro", "bargain", "bargain = ganga",
     "“A ___ is a thing bought for less than usual.”", instr="Completa")
f.ex("B1", "Comparativos", "more", "more than = más que",
     "£100 is ___ than £5.", instr="Completa")
f.ex("B1", "Comparativos", "less", "less than = menos que",
     "£5 is ___ than £100.", instr="Completa")
f.ex("A2", "Futuro", "will", "will + infinitivo",
     "The sales ___ end on November 30.", instr="Completa")
f.ex("B1", "Presente perfecto", "started", "have started = ya han empezado",
     "The sales have ___ already.", instr="Completa")
f.ex("B2", "Subordinadas", "whether", "whether = si (para lo que no se sabe)",
     "Nobody knows ___ the price will fall again.", instr="Completa")
f.ex("B2", "Pasado", "chose", "choose → chose",
     "ITV ___ Monday for the launch.", instr="Completa")
f.ex("A2", "Completar frases", "opens", "open, tercera persona: opens",
     "“Zootropolis 2” ___ on November 26.", instr="Completa")
f.head("ERROR CLINIC　Errores", 28)
f.ex("A2", "Corrección", "Correct: The sales are starting early.", "sales, plural: are",
     "“The sales is starting early.” (wrong verb)", instr="Corrige")
f.ex("A2", "Corrección", "Correct: A bargain is a good price.", "singular: is",
     "“A bargain are a good price.” (wrong verb)", instr="Corrige")
f.ex("B1", "Corrección", "Correct: £100 is more than £5.", "more than, la estructura",
     "“£100 is less then £5.” (wrong word)", instr="Corrige")
f.ex("B2", "Corrección", "Correct: Nobody knows whether the sales will end.", "whether introduce una subordinada",
     "“Nobody knows if the sales will end or not whether.” (wrong structure)", instr="Corrige")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX　Herramientas", [
    ("A2 — “A bargain is a good price.” Una ganga es un buen precio.", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£100 is more than £5.” 100 libras son más que 5 libras.", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If you buy early, you will save money.” Si compras pronto, ahorrarás dinero.", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER　Cartas", 25)
v7.para("VOL.4 promised real letters from VOL.5. No letters arrived by press time. This page keeps the promise open: send your letter, your three sentences, or your five-sentence film review to the newsroom. Real letters, with your name and city only if you give them, will appear here from VOL.6.", 22)
v7.para("El VOL.4 lo prometió: a partir del VOL.5 publicamos las cartas reales de los lectores. Cuando fuimos a imprenta no había llegado ninguna carta — la promesa sigue en pie: envía tu carta, tus tres frases o tu crítica de cine en cinco frases a la redacción. Las cartas reales aparecerán a partir del VOL.6, con tu nombre y tu ciudad solo si lo aceptas.", 20, "sans", False, GREY, 1.4, 2)
v7.head("AN EXAMPLE LETTER　Ejemplo", 24)  # W47 es precedent: 25->24, HEAD TOO WIDE at 25
v7.para("This letter is written by the editor, only to show the shape. It is not a reader's letter. No name and no city are given, because no real letter has arrived yet.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Black Friday story with my class. We checked the prices together — £100, 5p, 88%. My question: is a bargain still a bargain if I buy two? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.para("Esta carta la ha escrito la redacción, solo para mostrar el formato. No es una carta de un lector. No lleva nombre ni ciudad, porque aún no ha llegado ninguna carta real.", 20, "sans", False, GREY, 1.4, 2)
v7.head("NEXT WEEK　Avance del VOL.6", 25)
v7.para("Cyber Monday and the first week of December: the jungle final, the Strictly semi-final, the first Nations Championship final — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
