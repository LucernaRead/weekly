# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　Jovens", "De Lucerna", "NIVEAU B1　Wie is de Mol? en een droge januari　Quem é a Toupeira? e um janeiro seco")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Zaterdag begint het raden weer", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Zaterdag 2 januari om 20:30 uur begint op NPO 1 het 27e seizoen van «Wie is de Mol?». Tien kandidaten reizen samen en doen opdrachten voor geld. Maar één van hen is de Mol: die persoon saboteert de opdrachten in het geheim. De anderen moeten raden wie het is. Rik van de Westelaken is de presentator.")
f.para("Dit seizoen speelt in Engeland: in Londen, Brighton en Cornwall. De Mol heeft de codenaam «0027» — een knipoog naar James Bond, want het is seizoen 27. De tien kandidaten zijn onder anderen Alkan Çöklü, Eva Laurenssen, Frank van Leeuwen, Isabelle Kafando en René van Meurs. In november stemden kijkers op de website wie volgens hen de Mol is: René van Meurs en Stefan de Vries stonden toen allebei op 14 procent. Dat is een gok van kijkers, geen bewijs.")
f.para("Na de aflevering is er om 21:30 uur «MolTalk», met dit jaar nieuwe presentatoren: Geraldine Kemper en Quinty Misiedjan. Daar praten fans over hints: kleine aanwijzingen in beeld of geluid die naar de Mol wijzen. Op sociale media gaat het raden de hele week door.")
f.para("En dan de goede voornemens. Op 1 januari begint Dry January: een maand geen alcohol. In Nederland heet de actie IkPas — «ik pas» betekent: ik sla over, ik doe niet mee met drinken. Nieuw dit jaar: studenten kunnen in heel Nederland meedoen. In januari 2026 was het nog een proef in Nijmegen, Tilburg en Leiden; nu doen mbo, hbo en universiteiten in het hele land mee, met een gratis app.")
f.para("Waarom doen jongeren mee? De Gezondheidsraad zei in juni 2026 dat er voor alcohol geen veilige ondergrens is. Dat is een advies, geen verbod. Voor veel studenten is Dry January vooral een test: lukt het een maand zonder bier op feestjes?")
f.para("Voornemens zijn makkelijk te maken en moeilijk vol te houden. Gedragswetenschappers zeggen in december in alle kranten hetzelfde: maak je voornemen klein en concreet. Niet «ik ga gezonder leven», maar «ik drink in januari geen alcohol» of «ik loop elke dag tien minuten». Klein beginnen werkt beter dan groot beloven.")
f.para("Zo begint het jaar voor jongeren: zaterdag raden wie de Mol is, en de hele maand januari proberen om een voornemen vol te houden. En maandag 4 januari begint de school weer — ook dat is een voornemen: op tijd naar bed.")
f.para("De andere kandidaten zijn Jade Olieberg, Kim Kötter, Margôt Ros, Stefan de Vries en Tom van 't Einde. Tien mensen, één Mol. Wie een opdracht saboteert, valt op; wie te goed speelt, valt ook op. Daarom is raden zo moeilijk — en zo leuk om naar te kijken met vrienden, elk met een eigen verdenking.")
f.head("JONGEREN EN JANUARI", 25)
f.para("Kiezen is lastig: zaterdagavond «Wie is de Mol?», zondag de dartsfinale — en maandag weer naar school. Vraag het je vrienden: wie is volgens hen de Mol?")
f.box("ZO DOE JE MEE", [
    ("1. Kijk zaterdag 20:30 uur naar Wie is de Mol? (vê no sábado)", "serif", False, INK, 21, 1.36),
    ("2. Schrijf je verdenking op: wie is de Mol? (anota o teu suspeito)", "serif", False, INK, 21, 1.36),
    ("3. Kies één klein voornemen voor januari (uma resolução pequena)", "serif", False, INK, 21, 1.36),
    ("4. Houd het vol tot 31 januari (aguenta até 31 de jan.)", "serif", False, INK, 21, 1.36),
])
f.gloss("de Mol a Toupeira (quem sabota) · saboteren sabotar · de hint pista · het voornemen resolução · volhouden aguentar.")
f.end_report()

# col 3: facts + en jij + photo (sequential, measured)
ix = COLX[3]
facts = ["Wie is de Mol?, seizoen 27: zaterdag 2 januari, 20:30 uur, NPO 1.",
         "Tien kandidaten, één Mol met codenaam «0027», in Engeland.",
         "MolTalk: 21:30 uur, met Geraldine Kemper en Quinty Misiedjan.",
         "Dry January / IkPas: vanaf 1 januari, nu ook voor studenten in heel Nederland."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JONGEREN IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Wat is jouw voornemen voor januari — en wie is volgens jou de Mol? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Qual é a tua resolução de janeiro — e quem achas que é a Toupeira? Escreve duas frases em neerlandês e envia-as.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Qual é a tua resolução de janeiro — e quem achas que é a Toupeira? Escreve duas frases em neerlandês e envia-as.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "londen-sneeuw.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Sneeuw in Londen (archiefbeeld). Het nieuwe seizoen van «Wie is de Mol?» speelt in Engeland: Londen, Brighton en Cornwall.",
              "Foto: Nationaal Archief — CC0")
print("P5 col3 ends", cy5)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Exercícios da página 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Níveis misturados; procura pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lê o artigo da página 5 e escolhe a resposta certa.")
e.ex("B1", "Escolha múltipla", "B", "27.ª temporada começa sábado, 2 de jan., 20:30",
     "Seizoen 27 van «Wie is de Mol?» begint op... A. vrijdag 1 januari · B. zaterdag 2 januari om 20:30 uur · C. maandag 4 januari", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "C", "Esta temporada foi filmada em Inglaterra",
     "Dit seizoen speelt in... A. Nederland · B. België · C. Engeland", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "Dez candidatos, uma Toupeira",
     "Er zijn... A. tien kandidaten en één Mol · B. tien Mollen · C. 27 kandidaten", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "IkPas quer dizer «passo» (sem álcool)",
     "«Ik pas» betekent hier... A. ik loop snel · B. ik sla over, ik drink niet mee · C. ik betaal", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "Edição dos estudantes em todo o país este ano",
     "Dry January voor studenten is dit jaar... A. in heel Nederland · B. alleen in Leiden · C. alleen in Amsterdam", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Preenche com as palavras da caixa.")
e.para("Mol · saboteren · hint · voornemen · volhouden · raden", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completar a frase", "Mol", "Mol = quem sabota no programa",
     "Eén kandidaat is de ___ en saboteert in het geheim.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "hint", "hint = pista",
     "In MolTalk praten fans over elke ___ in beeld.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "voornemen", "voornemen = resolução",
     "Mijn ___ voor januari: geen alcohol.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "raden", "raden = adivinhar",
     "De kandidaten moeten ___ wie de Mol is.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "volhouden", "volhouden = aguentar",
     "Een voornemen maken is makkelijk; het ___ is moeilijk.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "saboteren", "saboteren = sabotar",
     "De Mol probeert de opdrachten te ___.", instr="Preencher", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("Usa gaan + infinitivo para o futuro; o infinitivo vai no fim.")
e.ex("B1", "Completar a frase", "kijken", "Infinitivo no fim: ga … kijken",
     "Ik ga zaterdag naar «Wie is de Mol?» ___ (kijken).", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "raden", "Infinitivo no fim: gaan … raden",
     "Wij gaan de hele week ___ (raden) wie de Mol is.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "drinken", "Infinitivo no fim: ga … drinken",
     "In januari ga ik geen alcohol ___ (drinken).", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "beginnen", "Infinitivo no fim: gaat … beginnen",
     "Maandag gaat de school weer ___ (beginnen).", instr="Preencher", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Verdadeiro: nome de código 0027, da 27.ª temporada",
     "De codenaam van de Mol is «0027». Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Niet waar", "Falso: 14% é um palpite, não uma prova",
     "René van Meurs is zeker de Mol, want hij stond op 14 procent. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B2", "Verdadeiro ou falso", "Waar", "Verdadeiro: o Conselho de Saúde aconselha, não proíbe",
     "«Geen veilige ondergrens» is een advies van de Gezondheidsraad, geen verbod. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　Em profundidade", "De Lucerna", "NIVEAU B2　De wet achter het verbod en de kans op het lot　A lei por trás da proibição e as probabilidades")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Wie mag wat, en wie beslist?", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Donderdag 31 december is de eerste jaarwisseling met de Wet veilige jaarwisseling. Sinds 1 augustus 2026 mag een particulier geen vuurwerk van de categorieën F2, F3 en F4 kopen, bezitten of afsteken. Alleen F1 mag nog: sterretjes, knalerwten, trektouwtjes en kleine fonteintjes, het hele jaar door en vanaf 12 jaar. Op de verpakking staat de categorie.")
f.para("Waarom deze wet? Elk jaar vielen er rond oud en nieuw gewonden en was er schade en overlast voor mensen en dieren. De Eerste Kamer nam de wet op 1 juli 2025 aan. Oud vuurwerk kon je in het najaar anoniem inleveren. Wie toch verboden vuurwerk afsteekt of bezit, riskeert een boete en mogelijk een aantekening op het strafblad; politie en boa's controleren rond de jaarwisseling.")
f.para("Helemaal zonder vuurwerk hoeft oudjaar niet te zijn. Professionele shows mogen doorgaan, zoals «Het Nationale Vuurwerk» bij de Erasmusbrug in Rotterdam. Die show kostte vorig jaar 816.194 euro; de gemeente wilde eerst een drone- en lasershow, maar koos in oktober toch weer voor vuurwerk, omdat de tijd en het budget voor iets nieuws te krap waren. Amsterdam koos wel voor licht: «Electric Fireworks» op het Museumplein. En de burgemeester kan een lokale vereniging een ontheffing geven voor aangewezen F2-vuurwerk op oudejaarsavond; sommige gemeenten geven juist geen ontheffingen.")
f.para("Er is ook een andere kant: voor veel mensen hoort vuurwerk bij oud en nieuw en zij vinden het verbod jammer. Anderen zijn blij, omdat hun hond elk jaar bang was. Carbid valt buiten de wet: carbidschieten is geen vuurwerk en blijft een zaak van de gemeente (pagina 2). Dit jaar zien we voor het eerst hoe oudjaar zonder consumentenvuurwerk voelt.")
f.para("Nog een traditie die dit jaar ontbreekt: het NOS Journaal Jaaroverzicht, het nieuwsjaaroverzicht op tv, gaat volgens mediaberichten niet door vanwege bezuinigingen bij de publieke omroep — voor het eerst sinds 1956. Het sportjaaroverzicht was er wel, op zondag 27 december. Zo blijft de vraag: wie geeft het jaar een einde? De cabaretiers en de Top 2000 doen het nog wel (pagina 3).")
f.para("En het lot van pagina 2? De hoofdprijs van de Oudejaarstrekking is 30 miljoen euro voor een heel lot en 15 miljoen voor een half lot; er zijn ook 200 elektrische MINI's te winnen. Dit jaar maakte de Staatsloterij al 25 spelers miljonair. Hoe groot is je kans? Dat hangt af van het aantal verkochte loten. De grafiek hiernaast toont daarom alleen de prijzen, geen kansen.")
f.para("De ontheffing heeft voorwaarden: alleen een lokale vereniging kan hem krijgen, alleen voor aangewezen F2-vuurwerk, tussen 18:00 en 02:00 uur. Veel gemeenten, zoals Diemen, geven juist geen ontheffingen.")
f.head("WAT GEBEURT ER NU?", 25)
f.para("Deze week: oliebollen, sterretjes, een show in de stad — en daarna de eerste ervaring met de nieuwe wet. Hoe de avond verliep, staat in de volgende editie. 【TO-FILL T1 — verloop oudejaarsavond, 1 januari】")
f.head("VOOR WIE IS DIT BELANGRIJK?", 25)
f.para("Voor iedereen die vroeger vuurwerk kocht — en voor honden, katten en hun baasjes. En voor wie een lot koopt: droom gerust, maar reken eerst.")
f.gloss("de ontheffing licença de exceção · de boete multa · de bezuiniging corte orçamental · het jaaroverzicht retrospetiva do ano · de kans probabilidade.")
f.end_report()

# col 3: OEFENDATA chart + photo + box (sequential, measured)
ix = COLX[3]
rows = [
    ("Heel lot: hoofdprijs", "30 mln", 352),
    ("Half lot: hoofdprijs", "15 mln", 176),
]
cap = "Echte cijfers van de Oudejaarstrekking: hoofdprijs 30 miljoen euro (heel lot) en 15 miljoen (half lot), 200 MINI's, en al 25 miljonairs dit jaar. (bron: Nederlandse Loterij)"
capcn = "Números reais: prémio máximo 30 milhões, meio bilhete 15 milhões, 200 MINI elétricos, 25 novos milionários este ano."
capcn_w = CW - 25
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　O gráfico", 24, "sans", True, OLIVE)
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
iy6 = 200 + ch + 26
image(p, "binnenhof.jpg", ix, iy6, CW, 250)
cy6 = caption(p, ix, iy6 + 250, CW, "Het Binnenhof in Den Haag in 1934 (archiefbeeld), het oude huis van de Eerste Kamer. Sinds 2021 zit zij aan de Kazernestraat en het Lange Voorhout; daar nam zij op 1 juli 2025 de Wet veilige jaarwisseling aan.",
              "Foto: Berit Wallenberg, via Wikimedia Commons — publiek domein")
print("P6 photo ends", cy6)
by6 = cy6 + 26
bt = [
    "F1: sterretjes en knalerwten (estrelinhas, estalinhos)— mag wel, vanaf 12 jaar.",
    "F2, F3, F4: pijlen en cakes (foguetes, baterias)— verboden voor consumenten.",
    "Professionele shows mogen doorgaan.",
    "Ontheffing via de burgemeester is soms mogelijk.",
]
bh = 62 + sum(len(wrap(t, "serif", False, 21, CW - 44)) * 29.5 + 8 for t in bt) + 16 + 30
p.rect(ix, by6, CW, bh, fill="#f0eee5")
yy3 = by6 + 16
p.text(ix + 22, yy3 + 26, "VUURWERK: WAT MAG NOG?", 21, "sans", True, OLIVE)
yy3 += 52
for t in bt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends", by6 + bh)

# ---- P6 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Exercícios da página 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Níveis misturados; procura pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("Responde a partir do gráfico da página 6.")
e.ex("B2", "Completar a frase", "30", "Bilhete inteiro: 30 milhões de euros",
     "De hoofdprijs voor een heel lot is ___ miljoen euro.", instr="Preencher", size=21.5, gap=9)
e.ex("B2", "Completar a frase", "15", "Meio bilhete: 15 milhões de euros",
     "Een half lot wint ___ miljoen euro.", instr="Preencher", size=21.5, gap=9)
e.ex("B2", "Completar a frase", "200", "Mais 200 MINI elétricos",
     "Er zijn ___ elektrische MINI's te winnen.", instr="Preencher", size=21.5, gap=9)
e.ex("B2", "Completar a frase", "25", "25 milionários criados este ano",
     "De Staatsloterij maakte dit jaar al ___ spelers miljonair.", instr="Preencher", size=21.5, gap=9)
e.ex("B2", "Completar a frase", "45", "30 + 15 = 45",
     "Heel lot plus half lot: 30 + 15 = ___ miljoen euro.", instr="Preencher", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("Lê o artigo da página 6 e escolhe a resposta certa.")
e.ex("B2", "Escolha múltipla", "B", "Proibição do fogo de artifício desde 1 de ago. de 2026",
     "Het verbod geldt sinds... A. 1 juli 2025 · B. 1 augustus 2026 · C. 31 december 2026", size=21.5, gap=9)
e.ex("B2", "Escolha múltipla", "A", "Senado aprovou a lei a 1 de jul. de 2025",
     "De Eerste Kamer nam de wet aan op... A. 1 juli 2025 · B. 1 augustus 2026 · C. 31 december 2026", size=21.5, gap=9)
e.ex("B2", "Escolha múltipla", "B", "Espetáculo de Roterdão custou 816 194 euros",
     "De show in Rotterdam kostte vorig jaar... A. 200.000 euro · B. 816.194 euro · C. 30 miljoen euro", size=21.5, gap=9)
e.ex("B2", "Escolha múltipla", "C", "Retrospetiva da NOS cancelada por cortes (segundo a imprensa)",
     "Het NOS Jaaroverzicht gaat niet door vanwege... A. het vuurwerkverbod · B. het weer · C. bezuinigingen", size=21.5, gap=9)
e.ex("B2", "Escolha múltipla", "A", "Carbid: fora da lei, assunto municipal",
     "Carbidschieten... A. valt buiten de wet · B. is F2-vuurwerk · C. mag alleen in Rotterdam", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("Preenche com as palavras da caixa.")
e.para("ontheffing · boete · bezuinigingen · jaaroverzicht", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "Completar a frase", "ontheffing", "ontheffing = licença de exceção",
     "De burgemeester kan een vereniging een ___ geven.", instr="Preencher", size=21.5, gap=9)
e.ex("B2", "Completar a frase", "boete", "boete = multa",
     "Wie verboden vuurwerk afsteekt, riskeert een ___.", instr="Preencher", size=21.5, gap=9)
e.ex("B2", "Completar a frase", "bezuinigingen", "bezuinigingen = cortes orçamentais",
     "Het jaaroverzicht verdwijnt vanwege ___ bij de omroep.", instr="Preencher", size=21.5, gap=9)
e.ex("B2", "Completar a frase", "jaaroverzicht", "jaaroverzicht = retrospetiva do ano",
     "Het sport___ was op zondag 27 december op tv.", instr="Preencher", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("Põe as palavras na ordem certa.")
e.ex("B2", "Formar frases", "Het verbod geldt sinds 1 augustus.", "Sujeito + verbo + tempo",
     "het verbod / geldt / sinds 1 augustus → ___", instr="Formar frases", size=21.5, gap=9)
e.ex("B2", "Formar frases", "Sterretjes mogen nog wel.", "Sujeito + verbo",
     "sterretjes / mogen / nog wel → ___", instr="Formar frases", size=21.5, gap=9)
e.ex("B2", "Formar frases", "De burgemeester kan een ontheffing geven.", "Verbo modal + infinitivo no fim",
     "de burgemeester / kan / een ontheffing / geven → ___", instr="Formar frases", size=21.5, gap=9)
e.ex("B2", "Formar frases", "Oudjaar voelt dit jaar anders.", "Sujeito + verbo + predicativo",
     "oudjaar / voelt / dit jaar anders → ___", instr="Formar frases", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
