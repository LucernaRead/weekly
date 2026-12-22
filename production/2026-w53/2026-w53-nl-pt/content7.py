# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　Língua", "De Lucerna", "Foco na língua　Drie niveaus, drie gereedschappen　Três níveis, três ferramentas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　OUD-EN-NIEUWWOORDEN", 24)
a.para("Drie woorden van deze week. De oliebol: een ronde bol van deeg met poedersuiker. «Op oudejaarsdag eten we oliebollen.» Sterretjes: klein vuurwerk dat vonken geeft. «Sterretjes mogen nog wel.» En de Nieuwjaarsduik: op 1 januari de koude zee in. «Om 12:00 uur is de Nieuwjaarsduik.»", 21.5)
a.bridge("de oliebol bola de massa frita; sterretjes estrelinhas; de Nieuwjaarsduik mergulho de Ano Novo.")
a.ex("A2", "Completar a frase", "oliebollen", "oliebollen = bolas de massa frita",
     "Op oudejaarsdag eten we ___ met poedersuiker.", instr="Preencher", size=20.5, gap=6)
a.ex("A2", "Completar a frase", "sterretjes", "sterretjes = estrelinhas",
     "Klein vuurwerk met vonken heet ___.", instr="Preencher", size=20.5, gap=6)
a.ex("A2", "Escolha múltipla", "B", "Mergulho: 1 de jan. ao meio-dia",
     "De Nieuwjaarsduik is op... A. 31 december om middernacht · B. 1 januari om 12:00 uur · C. 3 januari om 21:00 uur", size=20.5, gap=6)
a.head("AFTELLEN TOT MIDDERNACHT", 24)
a.para("Aftellen is terugtellen: tien, negen, acht … drie, twee, één — gelukkig nieuwjaar! Om middernacht begint het nieuwe jaar. In Rotterdam en Amsterdam kijken mensen naar de show; thuis kijk je naar de klok en naar het laatste liedje van de Top 2000.", 21.5)
a.ex("A2", "Escolha múltipla", "C", "Contagem decrescente: de dez a um",
     "Aftellen gaat van... A. één naar tien · B. tien naar twintig · C. tien naar één", size=20.5, gap=6)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　MOGEN EN MOETEN", 24)
b.para("Met mogen zeg je wat kan of mag: «Sterretjes mogen nog wel.» «Je mag vanaf 12 jaar F1-vuurwerk kopen.» Met moeten zeg je wat nodig is: «Je moet carbidschieten vooraf melden.» En met kunnen zeg je wat mogelijk is: «De burgemeester kan een ontheffing geven.»", 21.5)
b.para("Let op de vorm: ik mag, jij mag, hij mag, wij mogen. Ik moet, jij moet, wij moeten. Ik kan, jij kunt of kan, wij kunnen. Het tweede werkwoord staat als infinitief aan het einde: «Je mag sterretjes afsteken.»", 21.5)
b.bridge("mogen poder (permissão); moeten ter de; kunnen conseguir. O segundo verbo, no infinitivo, vai no fim.")
b.ex("B1", "Completar a frase", "mogen", "wij + mogen",
     "Wij ___ sterretjes afsteken, maar geen pijlen. (mogen)", instr="Preencher", size=20.5, gap=10)
b.ex("B1", "Completar a frase", "moet", "je + moet",
     "Je ___ carbidschieten vooraf melden. (moeten)", instr="Preencher", size=20.5, gap=10)
b.ex("B1", "Completar a frase", "kan", "de burgemeester + kan",
     "De burgemeester ___ een ontheffing geven. (kunnen)", instr="Preencher", size=20.5, gap=10)
b.ex("B1", "Escolha múltipla", "A", "Forma de wij de mogen: mogen",
     "«Wij ___ naar de show kijken.» A. mogen · B. mag · C. magt", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　INVERSIE NA TIJD", 24)
c.para("Begint de zin met een tijd, dan komt het werkwoord op de tweede plaats en het onderwerp erna: «Op 31 december eten we oliebollen.» «Om middernacht begint het nieuwe jaar.» «Zaterdag kijken wij naar Wie is de Mol?»", 21.5)
c.para("Niet: «Op 31 december we eten oliebollen.» Maar: «Op 31 december eten we oliebollen.» Het werkwoord blijft altijd op plaats twee — dat is de regel van de Nederlandse zin.", 21.5)
c.bridge("Tempo no início: verbo em segundo, sujeito depois: Op 31 december eten we…", w=370)
c.ex("B2", "Completar a frase", "eten", "Presente de eten: eten we",
     "Op 31 december ___ (eten) we oliebollen.", instr="Preencher", size=20.5, gap=10)
c.ex("B2", "Completar a frase", "begint", "Presente de beginnen: begint",
     "Om middernacht ___ (beginnen) het nieuwe jaar.", instr="Preencher", size=20.5, gap=10)
c.ex("B2", "Completar a frase", "kijken", "Presente de kijken: kijken wij",
     "Zaterdag ___ (kijken) wij naar «Wie is de Mol?».", instr="Preencher", size=20.5, gap=10)
c.ex("B2", "Escolha múltipla", "B", "Tempo no início, verbo em segundo",
     "In «Op 1 januari duiken wij de zee in» staat het werkwoord... A. aan het einde · B. op de tweede plaats · C. op de eerste plaats", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«Ik mag geen vuurpijlen afsteken niet.»", "→ Eén keer «niet» is genoeg: «Ik mag geen vuurpijlen afsteken.»", "geen já é negação; não juntes niet."),
    ("«Op 31 december we eten oliebollen.»", "→ «Op 31 december eten we oliebollen.» (werkwoord op plaats twee)", "Tempo no início, verbo em segundo: eten we."),
    ("«Ik kijk naar Wie is de Mol?»", "→ Dat klopt! Kijken doe je naar een programma.", "kijken pede naar: kijken naar tv."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　Clínica de erros", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«sterretjes» betekent: klein F1-vuurwerk dat vonken geeft. Het mag het hele jaar door, vanaf 12 jaar."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("sterretjes = estrelinhas: pequeno fogo de artifício F1, permitido todo o ano, a partir dos 12 anos.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　Palavra da semana", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "sterretjes = estrelinhas: pequeno fogo de artifício F1, permitido todo o ano, a partir dos 12 anos.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Joris en ik leer Nederlands. Op oudejaarsavond eet ik oliebollen en kijk ik naar de conference. Om middernacht tel ik af: tien, negen, acht … gelukkig nieuwjaar!» — Joris (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.11."
dt_zh = "Sem cartas reais ao fecho, por isso uma carta de exemplo; a promessa passa para o VOL.11."
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("Carta de exemplo da redação, não é real. Envia as tuas cartas e textos para o VOL.11!", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Carta de exemplo, não é real. Envia a tua para o VOL.11!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- P7 photo ----
ix7, iw7 = span_x(0, 2)
image(p, "poes-oliebollen.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Een poes bij de oliebollen en de wekker (archiefbeeld). Aftellen tot middernacht — ook de poes wacht mee.",
              "Foto: Hans Peters / Anefo, Nationaal Archief — CC0")
print("P7 photo ends", cy7)

# ---- zinnen van de week (verbatim from this issue) ----
fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　Frases da semana (tal como neste número)", 27, "sans", True, OLIVE)
quotes = [
    ("«Dit jaar steekt Nederland zelf geen vuurwerk af.»", "Este ano, os Países Baixos não lançam fogo de artifício próprio.", "Pagina 1"),
    ("«Sterretjes mogen, pijlen niet.»", "Estrelinhas sim, foguetes não.", "Pagina 1"),
    ("«Op 30 en 31 december staat er een lange rij bij de oliebollenkraam en bij de bakker.»", "A 30 e 31 de dezembro há uma longa fila na banca de oliebollen e na padaria.", "Pagina 2"),
    ("«Eén cabaretier staat alleen op het podium en vertelt grappen over het hele jaar.»", "Um artista de cabaret, sozinho no palco, conta piadas sobre o ano inteiro.", "Pagina 3"),
    ("«Maandag 28 december is de finaledag van het NK Allround & Sprint in Thialf in Heerenveen.»", "Segunda, 28 de dezembro: dia de finais do NK Allround & Sprint, no Thialf.", "Pagina 4"),
    ("«Zaterdag 2 januari om 20:30 uur begint op NPO 1 het 27e seizoen van «Wie is de Mol?».»", "Sábado, 2 de jan., 20:30, NPO 1: começa a 27.ª temporada de Quem é a Toupeira?", "Pagina 5"),
    ("«Alleen F1 mag nog: sterretjes, knalerwten, trektouwtjes en kleine fonteintjes, het hele jaar door en vanaf 12 jaar.»", "Só o F1: estrelinhas, estalinhos, fios de puxar e pequenas fontes, todo o ano, a partir dos 12.", "Pagina 6"),
    ("«Klein beginnen werkt beter dan groot beloven.»", "Começar pequeno resulta melhor do que prometer grande.", "Pagina 5"),
]
colw = (RIGHT - MX - GUT) // 2
col_y = [fy + 66, fy + 66]
for i, (q, cn, pg) in enumerate(quotes):
    col = i // 4
    cx = MX + col * (colw + GUT)
    yyq = p.para(cx, col_y[col] + 14, q, 21.5, "serif", False, INK, colw, 1.38)
    yyc = p.para(cx, yyq + 13, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
    col_y[col] = yyc

# ---- volgende week ----
py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　Na próxima semana (VOL.11)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Volgende week: de school begint weer op maandag 4 januari. De Eredivisie start weer op vrijdag 8 januari, en op dezelfde dag begint het EK schaatsen in Thialf. Wij vertellen hoe de eerste oudejaarsavond zonder eigen vuurwerk was. En jullie brieven en de beste teksten van pagina 8. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
