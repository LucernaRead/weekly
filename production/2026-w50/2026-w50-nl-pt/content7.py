# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　Língua", "De Lucerna", "Em foco: a língua　Drie niveaus, drie gereedschappen　Três níveis, três ferramentas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　KERSTWOORDEN", 24)
a.para("De woorden van deze week horen bij afscheid en Kerstmis: uitzwaaien, de kaars, de kerstmarkt en het kaarslicht. Op 6 december zwaaien we Sinterklaas uit: tot volgend jaar! Op 11 december gaan de kaarsen aan in Gouda.", 21.5)
a.para("Een kaars geeft licht in het donker. Op de kerstmarkt koop je kaarsen, cadeaus en lekkers. En kaarslicht is het licht van de kaarsen — zacht, warm en gezellig. Onthoud ook: stemmen is kiezen — je stemt op de Top 2000.", 21.5)
a.bridge("uitzwaaien = despedir-se; de kaars = vela. de kerstmarkt = mercado de Natal; het kaarslicht = luz de velas.")
a.ex("A2", "Completar frases", "uitzwaaien", "uitzwaaien = despedir-se",
     "Op 6 december gaan wij Sinterklaas ___.", instr="Complete", size=20.5, gap=10)
a.ex("A2", "Completar frases", "kaars", "kaars = vela",
     "Een ___ geeft licht in het donker.", instr="Complete", size=20.5, gap=10)
a.ex("A2", "Múltipla escolha", "B", "kerstmarkt é um mercado com luzes e presentes",
     "«De kerstmarkt» is... A. een liedje · B. een markt met lichtjes en cadeaus · C. een boek", size=20.5, gap=10)
a.ex("A2", "Completar frases", "Kaarslicht", "kaarslicht = luz de velas",
     "Gouda bij ___ is een feest van licht.", instr="Complete", size=20.5, gap=10)
a.head("WOORDEN VAN HET JAAR", 24)
a.para("Elk jaar kiezen woordenboeken een woord van het jaar. Cambridge koos human, Collins koos mogging. Oxford maakte de winnaar bekend op 1 december. Wat is jouw Nederlandse woord van 2026?", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　HET PERFECTUM", 24)
b.para("Nederlands vertelt over het verleden met het perfectum: hebben of zijn + voltooid deelwoord. Voorbeelden: «Ik heb gestemd op de Top 2000.» «Wij zijn naar Gouda geweest.» «Flower In A Hurricane is geklommen naar nummer 7.»", 21.5)
b.para("Let op: zijn gebruik je bij gaan, komen, klimmen en blijven — «Ik ben naar Groningen gegaan.» Het voltooid deelwoord eindigt vaak op -d of -t: gestemd, gemaakt, gekeken. Of het is onregelmatig: gezongen, gewonnen, geschreven.", 21.5)
b.bridge("gestemd = já votei; geweest = já estive; gekeken = já vi; gezongen = já cantei. O perfeito fala do que já aconteceu.")
b.ex("B1", "Completar frases", "heb gestemd", "Perfeito de stemmen: heb gestemd",
     "Ik ___ (stemmen) op de Top 2000.", instr="Complete", size=20.5, gap=10)
b.ex("B1", "Completar frases", "zijn geweest", "Perfeito de gaan: zijn geweest",
     "Wij ___ (gaan) naar Gouda.", instr="Complete", size=20.5, gap=10)
b.ex("B1", "Completar frases", "is geklommen", "klimmen usa zijn: is geklommen",
     "Flower In A Hurricane ___ (klimmen) naar nummer 7.", instr="Complete", size=20.5, gap=10)
b.ex("B1", "Múltipla escolha", "B", "heb gestemd é o pretérito perfeito",
     "«Heb gestemd» is... A. de verleden tijd · B. het perfectum · C. de toekomst", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　DE LIJDENDE VORM", 24)
c.para("De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen. In de lijdende vorm zeg je: «Het plan wordt aangenomen.» «Het plan wordt verworpen.» «De boom wordt ontstoken.»", 21.5)
c.para("De lijdende vorm is: worden + voltooid deelwoord. In het perfectum: «Het plan is aangenomen.» Wie doet het? Dat staat er niet bij — de nadruk ligt op het plan, niet op de Kamer.", 21.5)
c.bridge("aannemen = aprovar; verwerpen = rejeitar; wijzigen = alterar. Passiva: wordt aangenomen = é aprovado.", w=370)
c.ex("B2", "Completar frases", "aangenomen", "Particípio passado passivo de aannemen: aangenomen",
     "Het plan wordt ___ door de Eerste Kamer.", instr="Complete", size=20.5, gap=10)
c.ex("B2", "Múltipla escolha", "B", "wordt aangenomen é a voz passiva",
     "«Het plan wordt aangenomen» is... A. actief · B. passief (lijdende vorm) · C. een vraag", size=20.5, gap=10)
c.ex("B2", "Completar frases", "wordt", "Presente de worden: wordt",
     "De boom ___ ontstoken rond 19:50 uur.", instr="Complete", size=20.5, gap=10)
c.ex("B2", "Completar frases", "verworpen", "Particípio passado passivo de verwerpen: verworpen",
     "Als de Eerste Kamer nee zegt, wordt het plan ___.", instr="Complete", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«Ik stem voor de Top 2000.»", "→ Je stemt op een liedje of een lijst: «Ik stem op de Top 2000.» Vóór stem je bij een voorstel of een plan.", "op = canções/listas; vóór = propostas."),
    ("«Ik ga naar de markt in Haarlem.»", "→ In december bedoel je: «Ik ga naar de kerstmarkt in Haarlem.»", "Em dezembro: kerstmarkt, não markt."),
    ("«De boom wordt ontsteken.»", "→ Het voltooid deelwoord is ontstoken: «De boom wordt ontstoken.»", "O particípio de ontsteken é ontstoken."),
    ("«Als de Eerste Kamer nee zegt, het plan valt.»", "→ Na de als-zin staat het werkwoord vooraan: «... valt het plan.»", "Após als, o verbo vem primeiro."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　Erros comuns", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«kaarslicht» betekent: het licht van kaarsen in het donker."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("kaarslicht = luz de velas no escuro.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　Palavra da semana", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "kaarslicht = luz de velas no escuro.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Sanne en ik leer Nederlands. Maandag stem ik op de Top 2000: mijn nummer één is Bohemian Rhapsody. Vrijdag kijk ik naar Gouda bij Kaarslicht — de boom gaat rond 19:50 uur aan!» — Sanne (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.8."
dt_zh = "Sem cartas reais nem melhores textos da página 8 — um exemplo; no VOL.8."
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("Envia-nos as tuas — VOL.8!", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Envia-nos as tuas — VOL.8!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- P7 photo (W47: every page carries a public-domain image) ----
ix7, iw7 = span_x(0, 2)
image(p, "boeken.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Boeken in een boekwinkel. In december leest heel Nederland — en zingt mee met de Top 2000.",
              "Foto: Cristina Gottardi / Unsplash — CC0")
print("P7 photo ends", cy7)

# ---- zinnen van de week (verbatim from this issue) ----
fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　Frases da semana (retiradas deste número, palavra por palavra)", 27, "sans", True, OLIVE)
quotes = [
    ("«Op maandag 7 december om 17:00 uur hoor je de top 10 van de Top 2000 op NPO Radio 2»", "Na segunda-feira, 7 de dezembro, às 17:00, ouves o top 10 da Top 2000.", "Página 1"),
    ("«Stemmen kan tot 16:00 uur — dan sluit de stemming»", "A votação fecha às 16:00.", "Página 1"),
    ("«Op 6 december zwaaien we Sinterklaas uit: tot volgend jaar!»", "A 6 de dezembro despedimo-nos do Sinterklaas.", "Página 7"),
    ("«De boom is een geschenk van de Noorse zusterstad Kongsberg, 20 tot 30 meter hoog»", "Esta árvore é um presente da cidade-irmã norueguesa Kongsberg.", "Página 3"),
    ("«PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten»", "O PSV venceu 4–0 em casa contra o Go Ahead Eagles e lidera com 32 pontos.", "Página 4"),
    ("«De 3voor12 Award 2026, de juryprijs voor het beste Nederlandse album, ging naar Elmer — voor het album MAN, OH MAN!»", "O prémio de 2026 foi para Elmer.", "Página 5"),
    ("«De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen»", "A Primeira Câmara só pode aprovar ou rejeitar um projeto de lei.", "Página 6"),
    ("«Wie werkt, betaalt belasting over het loon»", "Quem trabalha paga impostos sobre o salário.", "Página 6"),
]
colw = (RIGHT - MX - GUT) // 2
col_y = [fy + 66, fy + 66]
for i, (q, cn, pg) in enumerate(quotes):
    col = i // 4
    cx = MX + col * (colw + GUT)
    yyq = p.para(cx, col_y[col] + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    yyc = p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
    col_y[col] = yyc

# ---- volgende week ----
py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　Na próxima semana (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Maandag 14 december hoor je de hele Top 2000-lijst — en dinsdag 15 december stemt de Eerste Kamer over het Belastingplan. Verder: jullie brieven en de beste teksten van pagina 8. En de kerstvakantie begint op zaterdag 19 december. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
