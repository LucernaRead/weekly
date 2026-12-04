# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　Jovens", "De Lucerna", "NIVEAU B1　Elmer, de Top 2000 en Robinson　Elmer, a Top 2000 e o Robinson")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Stemmen, zingen, overleven", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Vrijdag 4 december is het 3voor12 Song van het Jaar-festival in TivoliVredenburg in Utrecht: IJSLAND, De Staat, J.Bernardt, IDA en Milolaathetlukken spelen live. Stemmen kan vanaf 9 november — op het festival hoor je welk liedje het Song van het Jaar is.")
f.para("De 3voor12 Award 2026, de juryprijs voor het beste Nederlandse album, ging naar Elmer — voor het album MAN, OH MAN! Elmer is de 23e winnaar van de prijs. Een album winnen is iets anders dan een liedje winnen: de Song van het Jaar kies jij, de Award kiest een jury.")
f.para("En de Top 2000? Stemmen kan tot maandag 7 december 16:00 uur. Zaterdag 12 december om 10:00 uur begint de kaartverkoop voor het Top 2000 Café in Hilversum. Vorig jaar waren de kaarten snel weg — wil je erbij zijn, zet dan je wekker.")
f.para("Zondagavond om 20:00 uur is er een nieuwe aflevering van Expeditie Robinson op RTL 4: aflevering 7. Negentien kandidaten begonnen op 1 november op een eiland in Maleisië; na vier afleveringen zijn er drie uit: Maxime Meiland, Eliyha Altena en Omar Souidi. De finale is pas op 28 februari 2027.")
f.para("Wie wint er, denk je? Praat erover met je vrienden — in het Nederlands. Overleven op een eiland is ook een gesprek: wie is sterk, wie is slim, wie vertrouw je?")
f.head("JONGEREN EN DE MUZIEK", 25)
f.para("Stemmen is kiezen: welk liedje hoort in jouw Top 2000? En welk album is het beste van het jaar? Vraag het je vrienden — en stem samen.")
f.box("ZO STEM JE MEE", [
    ("1. Stem tot 7 december op NPO Radio 2 (vota até 7 de dezembro na NPO Radio 2)", "serif", False, INK, 21, 1.36),
    ("2. Koop je kaartje voor het Café op 12 december, 10:00 uur (compra o bilhete para o Café a 12 de dezembro, às 10:00)", "serif", False, INK, 21, 1.36),
    ("3. Luister maandag 17:00 uur naar de top 10 (ouve o top 10 na segunda-feira, às 17:00)", "serif", False, INK, 21, 1.36),
    ("4. Kijk zondag 20:00 uur naar Robinson (vê o Robinson no domingo, às 20:00)", "serif", False, INK, 21, 1.36),
])
f.gloss("het album = álbum · de prijs = prémio · de aflevering = episódio · overleven = sobreviver · de finale = final.")
f.end_report()

# col 3: facts + en jij + photo (sequential, measured)
ix = COLX[3]
facts = ["3voor12 Song van het Jaar: vrijdag 4 december, TivoliVredenburg Utrecht.",
         "3voor12 Award 2026: Elmer — MAN, OH MAN! (23e winnaar).",
         "Top 2000 Café: kaartverkoop vanaf zaterdag 12 december, 10:00 uur.",
         "Expeditie Robinson: aflevering 7, zondag 13 december, 20:00 uur, RTL 4."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JONGEREN IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Wat is jouw nummer 1 aller tijden? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Qual é o teu n.º 1 de sempre? Escreve duas frases em neerlandês e envia-as.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Qual é o teu n.º 1 de sempre? Escreve duas frases em neerlandês e envia-as.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "strand.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Een tropische baai met palmen — net als het eiland in Maleisië waar Expeditie Robinson wordt opgenomen.",
              "Foto: Elise Iovenko / Unsplash — CC0")
print("P5 col3 ends", cy5)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Exercícios da página 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　As questões podem misturar níveis; procure pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Leia o artigo da página 5 e escolha a resposta certa.")
e.ex("B1", "Múltipla escolha", "A", "O festival da Canção do Ano é a 4 de dezembro",
     "Het Song van het Jaar-festival is op... A. 4 december · B. 7 december · C. 12 december", size=20, gap=8)
e.ex("B1", "Múltipla escolha", "B", "O prémio 3voor12 foi para Elmer",
     "De 3voor12 Award ging naar... A. De Staat · B. Elmer · C. IJSLAND", size=20, gap=8)
e.ex("B1", "Múltipla escolha", "C", "Os bilhetes para o Café começam a 12 de dezembro, às 10:00",
     "De kaartverkoop voor het Top 2000 Café begint op... A. 7 december · B. 10 december · C. 12 december, 10:00 uur", size=20, gap=8)
e.ex("B1", "Múltipla escolha", "B", "O episódio 7 do Robinson é no domingo, 13 de dezembro",
     "Aflevering 7 van Expeditie Robinson is op... A. zondag 6 december · B. zondag 13 december · C. zondag 28 februari", size=20, gap=8)
e.ex("B1", "Múltipla escolha", "A", "Após quatro episódios, três já saíram",
     "Na vier afleveringen zijn er in Robinson... A. drie kandidaten uit · B. zes kandidaten uit · C. geen kandidaten uit", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Complete com as palavras do quadro.")
e.para("stemmen · album · prijs · aflevering · overleven · finale", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completar frases", "stemmen", "stemmen = votar",
     "Tot maandag 7 december kun je ___ op de Top 2000.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "album", "album = álbum",
     "Elmer won de Award voor het ___ MAN, OH MAN!", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "prijs", "prijs = prémio",
     "De 3voor12 Award is een ___ voor het beste album.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "aflevering", "aflevering = episódio",
     "Zondag is er een nieuwe ___ van Robinson.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "overleven", "overleven = sobreviver",
     "Op het eiland moeten de kandidaten ___.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "finale", "finale = final",
     "De ___ van Robinson is pas op 28 februari 2027.", instr="Complete", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("Use gaan + infinitivo para o futuro; o infinitivo vai para o fim da frase.")
e.ex("B1", "Completar frases", "winnen", "Infinitivo de winnen no fim: gaat … winnen",
     "Wie gaat Expeditie Robinson ___ (winnen), denk je?", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "stemmen", "Infinitivo de stemmen no fim: gaan … stemmen",
     "Wij gaan maandag op de Top 2000 ___ (stemmen).", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "zingen", "Infinitivo de zingen no fim: gaat … zingen",
     "De Staat gaat vrijdag in Utrecht ___ (zingen).", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "kopen", "Infinitivo de kopen no fim: gaat … kopen",
     "Ik ga zaterdag een kaartje voor het Café ___ (kopen).", instr="Complete", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Certo: o top 10 sai a 7 de dezembro",
     "De top 10 hoor je op maandag 7 december. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Niet waar", "Errado: o prémio é para o melhor álbum, não para a melhor canção",
     "De 3voor12 Award is de prijs voor het beste liedje. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B2", "Verdadeiro ou falso", "Niet waar", "Errado: a final é a 28 de fevereiro de 2027",
     "De finale van Expeditie Robinson is met Kerstmis. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　Aprofundamento", "De Lucerna", "NIVEAU B2　Het Belastingplan in de Eerste Kamer　O plano fiscal na Primeira Câmara")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Kan het Belastingplan door de Eerste Kamer?", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Maandag 7 en dinsdag 8 december debatteert de Eerste Kamer over het Pakket Belastingplan 2027. De stemming is op dinsdag 15 december. De Tweede Kamer nam het plan al aan op 12 november, met 76 tegen 74 stemmen.")
f.para("De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen. Daarom is de stemming zo spannend: als de Eerste Kamer nee zegt, valt het hele plan.")
f.para("De VVD-fractie in de Eerste Kamer, met negen senatoren, liet op 17 november al weten vóór te willen stemmen. Daarmee lijkt het plan verzekerd van een meerderheid — maar de stemming is pas op 15 december.")
f.para("Er komt ook een pakket voor het midden- en kleinbedrijf, maar het bedrag staat nog niet vast. De cijfers komen pas met de Voorjaarsnota van 2027: een ruimere winstvrijstelling en een hogere energie- en milieu-aftrek.")
f.para("Wat betekent dit voor jou? Belasting gaat over loon, sparen en kopen. Wie werkt, betaalt belasting over het loon. Wie spaart, betaalt belasting over het spaargeld. Een plan over belasting is dus een plan over je eigen geld.")
f.head("WAT GEBEURT ER NU?", 25)
f.para("Half december stemt de Eerste Kamer. Als het plan wordt aangenomen, geldt het vanaf 1 januari 2027. Als het wordt verworpen, moet het kabinet opnieuw naar de tekentafel — midden in de kersttijd.")
f.head("VOOR WIE IS DIT BELANGRIJK?", 25)
f.para("Voor wie is dit belangrijk? Voor iedereen die werkt: belasting gaat over je loon. Voor iedereen die spaart: belasting gaat over je spaargeld. En voor ondernemers: het mkb-pakket moet het leven van kleine bedrijven makkelijker maken — maar hoeveel steun er komt, weet niemand nog.")
f.para("Daarom kijkt heel Nederland naar 15 december. Op die dag stemt de Eerste Kamer. Een ja betekent: het plan geldt vanaf 1 januari 2027. Een nee betekent: het kabinet moet opnieuw onderhandelen — en de kersttijd wordt een werktijd.")
f.gloss("aannemen = aprovar · verwerpen = rejeitar · wijzigen = alterar · de stemming = votação · de senator = senador.")
f.end_report()

# col 3: OEFENDATA chart + pro/contra box (sequential, measured)
ix = COLX[3]
rows = [
    ("Ik bezoek een kerstmarkt", "34", 136),
    ("Ik stem op de Top 2000", "28", 112),
    ("Ik kijk Gouda bij Kaarslicht", "22", 88),
    ("Ik kijk Robinson", "16", 64),
]
cap = "OEFENDATA — verzonnen cijfers om mee te oefenen, geen echte enquête. Vraag: wat doe jij in december? (100 jongeren)"
capcn = "Dados de treino: números inventados, só para treinar, não é um inquérito verdadeiro."
capcn_w = CW - 25
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　Gráfico", 24, "sans", True, OLIVE)
yy3 += 58
for lab, val, bw in rows:
    p.text(ix + 22, yy3 + 20, lab, 19.5, "serif", True, INK)
    p.text(ix + CW - 22, yy3 + 20, val, 19.5, "sans", True, OLIVE, anchor="end")
    p.rect(ix + 22, yy3 + 30, bw, 18, fill=OLIVE)
    yy3 += 58
yy3 += 14
yy3 = p.para(ix + 22, yy3 + 19, cap, 19, "serif", False, GREY, CW - 44, 1.36)
yy3 = p.para(ix + 22, yy3 + 18.5, capcn, 18.5, "sans", False, GREY, capcn_w, 1.32) + 6
print("P6 chart ends", 200 + ch, "content to", yy3)
by6 = 200 + ch + 26
bt = [
    ("Voor het plan: de Eerste Kamer stemt snel, nog vóór het nieuwe jaar.", "serif", False, INK, 21, 1.4),
    ("Tegen het plan: een meerderheid van twee stemmen is wel erg krap.", "serif", False, INK, 21, 1.4),
    ("De krant kiest niet: lees, denk mee, en vorm je eigen mening.", "serif", False, INK, 21, 1.4),
]
bh = 62 + sum(len(wrap(t, "serif", False, 21, CW - 44)) * 29.5 + 8 for t, *_ in bt) + 16 + 30
p.rect(ix, by6, CW, bh, fill="#f0eee5")
yy3 = by6 + 16
p.text(ix + 22, yy3 + 26, "VOOR OF TEGEN?　Pró ou contra?", 21, "sans", True, OLIVE)
yy3 += 52
for t, k, b, fl, s, lh in bt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends", by6 + bh)
# M4 fix (proofread round 1): col 3 ended at y≈974, ~674px void to the
# exercises — fill it with a sourced explainer box (Eerste Kamer facts:
# 75 seats, 4-year term, elected by the Provinciale Staten, meets on
# Tuesdays; Wikipedia "Eerste Kamer der Staten-Generaal", checked 2026-11-30).
ky = by6 + bh + 26
kt = [
    "75 senatoren — de Tweede Kamer heeft er 150.",
    "De senatoren worden gekozen door de Provinciale Staten — niet rechtstreeks door de burgers.",
    "Zittingstermijn: vier jaar.",
    "De Kamer vergadert in principe op dinsdag.",
    "Een wetsvoorstel kan alleen worden aangenomen of verworpen — niet gewijzigd.",
]
# Box height from the real draw math: title block 68 + per item (first-line
# offset 21 + lines x pitch 29.4) + 15px below the last baseline. Verified
# against the shipped VOOR OF TEGEN box (6 lines / 3 items -> 309.0). The
# old +8/item formula undercounts ~21px per item and spills the last lines
# below the box (build 7: last line 47px under the box bottom).
_nl = sum(len(wrap(t, "serif", False, 21, CW - 44)) for t in kt)
kh = 74.6 + 29.4 * _nl + 29 * (len(kt) - 1)
p.rect(ix, ky, CW, kh, fill=BOX)
yy3 = ky + 16
p.text(ix + 22, yy3 + 26, "DE EERSTE KAMER　1.ª Câmara", 21, "sans", True, OLIVE)
yy3 += 52
for t in kt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends (met kamer-kader)", ky + kh)

# ---- P6 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Exercícios da página 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　As questões podem misturar níveis; procure pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("Responda com o gráfico da página 6 (dados de treino).")
e.ex("B2", "Completar frases", "34", "34 jovens visitam o mercado de Natal",
     "___ van de 100 jongeren bezoeken een kerstmarkt.", instr="Complete", size=21.5, gap=9)
e.ex("B2", "Completar frases", "28", "28 votam na Top 2000",
     "___ jongeren stemmen op de Top 2000.", instr="Complete", size=21.5, gap=9)
e.ex("B2", "Completar frases", "62", "34 + 28 = 62",
     "Kerstmarkt en Top 2000 samen: ___ jongeren.", instr="Complete", size=21.5, gap=9)
e.ex("B2", "Completar frases", "22", "22 veem o Gouda bij Kaarslicht",
     "___ jongeren kijken Gouda bij Kaarslicht.", instr="Complete", size=21.5, gap=9)
e.ex("B2", "Completar frases", "100", "O gráfico conta 100 jovens: 34+28+22+16",
     "De grafiek telt in totaal ___ jongeren.", instr="Complete", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("Leia o artigo da página 6 e escolha a resposta certa.")
e.ex("B2", "Múltipla escolha", "A", "A Primeira Câmara debate o plano fiscal a 7 e 8 de dezembro",
     "De Eerste Kamer debatteert over het Belastingplan op... A. 7 en 8 december · B. 14 december · C. 15 december", size=21.5, gap=9)
e.ex("B2", "Múltipla escolha", "C", "A votação é a 15 de dezembro",
     "De stemming over het Belastingplan is op... A. 8 december · B. 12 december · C. 15 december", size=21.5, gap=9)
e.ex("B2", "Múltipla escolha", "A", "A Segunda Câmara aprovou o plano por 76–74",
     "De Tweede Kamer nam het plan aan met... A. 76 tegen 74 · B. 79 tegen 71 · C. 75 tegen 75", size=21.5, gap=9)
e.ex("B2", "Múltipla escolha", "B", "A Primeira Câmara só pode aprovar ou rejeitar, não alterar",
     "De Eerste Kamer kan een wetsvoorstel... A. wijzigen · B. alleen aannemen of verwerpen · C. negeren", size=21.5, gap=9)
e.ex("B2", "Múltipla escolha", "A", "O grupo parlamentar do VVD na Primeira Câmara tem 9 senadores",
     "De VVD-fractie in de Eerste Kamer heeft... A. 9 senatoren · B. 66 senatoren · C. 75 senatoren", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("Complete com as palavras do quadro.")
e.para("aannemen · verwerpen · wijzigen · stemming", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "Completar frases", "aannemen", "aannemen = aprovar",
     "De Eerste Kamer kan het plan ___ of verwerpen.", instr="Complete", size=21.5, gap=9)
e.ex("B2", "Completar frases", "verwerpt", "Presente de verwerpen: verwerpt",
     "Als de Eerste Kamer nee zegt, ___ zij het plan.", instr="Complete", size=21.5, gap=9)
e.ex("B2", "Completar frases", "wijzigen", "wijzigen = alterar",
     "De Eerste Kamer kan een wetsvoorstel niet ___.", instr="Complete", size=21.5, gap=9)
e.ex("B2", "Completar frases", "stemming", "stemming = votação",
     "De ___ over het Belastingplan is op 15 december.", instr="Complete", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("Forme frases corretas com as palavras.")
e.ex("B2", "Formar frases", "De Eerste Kamer debatteert op 7 december.", "Sujeito + verbo + tempo",
     "de eerste kamer / debatteert / op 7 december → ___", instr="Formar frases", size=21.5, gap=9)
e.ex("B2", "Formar frases", "Het Belastingplan geldt vanaf 1 januari 2027.", "Sujeito + verbo + tempo",
     "het belastingplan / geldt / vanaf 1 januari 2027 → ___", instr="Formar frases", size=21.5, gap=9)
e.ex("B2", "Formar frases", "De VVD stemt vóór het Belastingplan.", "Sujeito + verbo + objeto",
     "de vvd / stemt / vóór het belastingplan → ___", instr="Formar frases", size=21.5, gap=9)
e.ex("B2", "Formar frases", "De Eerste Kamer kan het plan niet wijzigen.", "Verbo modal + infinitivo no fim",
     "de eerste kamer / kan / het plan niet wijzigen → ___", instr="Formar frases", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
