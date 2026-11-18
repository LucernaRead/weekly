# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　CULTURA", "De Lucerna", "NIVEAU A2 → B1　Een week na de intocht　Uma semana depois da chegada")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Een week na de intocht: de schoen en het boek", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2 → B1")
f.para("Een week geleden kwam Sinterklaas aan in Nederland: zaterdag 14 november in Grave, een vestingstad aan de Maas in Noord-Brabant, en zondag 15 november in Amsterdam — de 88e editie. Burgemeester Marieke Moorman ontving hem in Grave; in Amsterdam kreeg hij de sleutel van de stad.")
f.para("Nu is het de tijd van de schoen: elke avond een wortel voor het paard Ozosnel en een verlanglijstje in de schoen. Het Sinterklaasjournaal is er elke dag om 18:00 uur op NPO Zapp, met presentatrice Merel Westrik.")
f.para("November is ook de maand van Heel Nederland Leest: heel Nederland leest dit jaar Het diner van Herman Koch, uit 2009. Het boek is gratis af te halen in de bibliotheek, ook als je geen lid bent. Er is ook een grootletterboek, een Makkelijk Lezen-editie, een e-book en een luisterboek.")
f.para("En zondag 29 november is het de eerste zondag van de advent: vier zondagen tot Kerstmis, op vrijdag 25 december. In de bibliotheek zijn er leeskringen — ook voor mensen die Nederlands leren.")
f.head("LEZEN EN KIJKEN", 25)
f.para("Twee dingen in november: 's avonds om 18:00 uur het Sinterklaasjournaal kijken, en overdag een boek lezen. Neem Het diner mee naar huis en praat erover met vrienden: samen lezen is leuker dan alleen lezen.")
f.para("En wie zijn schoen zet, kan er een verlanglijstje in doen — of een tekening. Sinterklaas leest alles.")
f.gloss("de vestingstad cidade fortificada · ontvangen receber · de sleutel chave · de editie edição · de advent Advento.")
f.end_report()

# col 3: image + facts box (sequential, measured)
ix = COLX[3]
image(p, "gracht.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Een boot in een Amsterdamse gracht. In Amsterdam begon de intocht bij De Omval en reed Sinterklaas te paard naar het Leidseplein.",
              "Foto: W. Punt / Anefo, Nationaal Archief — CC0")
facts = ["Landelijke intocht: zaterdag 14 november, Grave, Maaskade, vanaf 12:00 uur op tv.",
         "Amsterdam: zondag 15 november, boot 10:15 uur, stoet 13:00 uur, 88e editie.",
         "Sinterklaasjournaal: elke dag 18:00 uur, NPO Zapp, met Merel Westrik.",
         "Eerste zondag van de advent: zondag 29 november; Kerstmis is op vrijdag 25 december."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "SINTERKLAAS IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　EXERCÍCIOS DA PÁGINA 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Os níveis estão misturados; procura o teu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lê o artigo da página 3 e escolhe a resposta certa.")
e.ex("A2", "Escolha múltipla", "B", "A chegada nacional é em Grave",
     "De landelijke intocht was in... A. Amsterdam · B. Grave · C. Utrecht", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "A chegada a Grave está na televisão a partir das 12:00",
     "De intocht in Grave is op tv vanaf... A. 18:00 uur · B. 12:00 uur · C. 20:45 uur", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "C", "O barco de Amesterdão chega a De Omval às 10:15",
     "De boot in Amsterdam kwam aan om... A. 12:00 uur · B. 13:00 uur · C. 10:15 uur", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "A", "A chegada a Amesterdão é a 88.ª edição",
     "De intocht in Amsterdam was de... A. 88e editie · B. 26e editie · C. 30e editie", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "Het diner levanta-se grátis na biblioteca",
     "Het diner is gratis af te halen in... A. de boekwinkel · B. de bibliotheek · C. het museum", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Completa com as palavras do quadro.")
e.para("vestingstad · ontvangen · sleutel · editie · advent", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completa a frase", "vestingstad", "vestingstad = cidade fortificada",
     "Grave is een oude ___ aan de Maas.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "ontving", "ontvangen no passado: ontving",
     "Burgemeester Moorman ___ Sinterklaas in Grave.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "sleutel", "sleutel = chave",
     "Sinterklaas kreeg de ___ van de stad.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "editie", "editie = edição",
     "Het was de 88e ___ van de Amsterdamse intocht.", instr="Complete", size=20, gap=8)
e.ex("A2", "Completa a frase", "advent", "advent = Advento",
     "Zondag 29 november is de eerste zondag van de ___.", instr="Complete", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("Completa no pretérito perfeito. Atenção aos auxiliares hebben/zijn.")  # W47 fix3 D6: 窄 40px 使句末 。 回上一行（原断行 。 独占一行）
e.ex("B1", "Completa a frase", "is aangekomen", "aankomen leva zijn: is aangekomen",
     "Sinterklaas ___ (aankomen) in Grave.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "heeft ontvangen", "ontvangen no perfeito: heeft ontvangen",
     "De burgemeester ___ (ontvangen) Sinterklaas.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "is gevaren", "varen com zijn: is gevaren",
     "De boot ___ (varen) van De Omval naar het Scheepvaartmuseum.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "hebben gelezen", "lezen no perfeito: hebben gelezen",
     "Veel mensen ___ (lezen) Het diner in november.", instr="Complete", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("Calcula: responde com números da página 3.")
e.ex("B1", "Completa a frase", "1", "De 14 a 15 de novembro é 1 dia",
     "Van zaterdag 14 tot zondag 15 november: ___ dag.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "5", "Do desfile das 13:00 ao noticiário das 18:00 são 5 horas",
     "Van 13:00 tot 18:00 uur: ___ uur.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "12", "Entre 23 de novembro e 5 de dezembro há 12 dias",
     "Van 23 november tot 5 december: ___ dagen.", instr="Complete", size=20, gap=8)
e.ex("B2", "Completa a frase", "17", "Het diner é de 2009: há 17 anos em 2026",
     "Het diner is uit 2009; in 2026 is dat ___ jaar geleden.", instr="Complete", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　DESPORTO", "De Lucerna", "NIVEAU B1　Europees voetbal en de Klassieker　Futebol europeu e dérbi neerlandês")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P4-feature")
f.title("Europees voetbal en de Klassieker", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Op dinsdag 24 november is het Europees voetbal: PSV speelt in Madrid tegen Real Madrid en Feyenoord speelt thuis in De Kuip tegen FC Porto. Beide wedstrijden beginnen om 21:00 uur. Het is de vijfde wedstrijd in de groepsfase van de Champions League.")
f.para("Voor Feyenoord is het een drukke week in De Kuip: zaterdag 21 november thuis tegen Excelsior, dinsdag tegen FC Porto en zondag 29 november thuis tegen Ajax. Drie wedstrijden in negen dagen — allemaal in Rotterdam.")
f.para("Zondag 29 november om 14:30 uur is het Feyenoord – Ajax: de Klassieker, de grootste wedstrijd van Nederland. Na twaalf wedstrijden staat PSV bovenaan met 26 punten; Feyenoord en Ajax hebben allebei 25 punten. De winnaar van de Klassieker doet bovenaan mee.")
f.para("Speelronde 14 begint vrijdag 27 november: Groningen speelt om 20:00 uur thuis tegen Willem II. Zaterdag speelt PSV om 18:45 uur thuis tegen Go Ahead Eagles en speelt Excelsior om 16:30 uur thuis tegen Telstar. Zondag speelt ADO om 12:15 uur thuis tegen Utrecht. Maandagavond 16 november viel in Berlijn de beslissing in groep 2 van de Nations League: Oranje speelde tegen Duitsland.")
f.head("DE STAND IN DE EREDIVISIE", 25)
f.para("PSV 26 punten, Feyenoord 25, Ajax 25. Drie clubs, één punt verschil. Zondag in De Kuip is dus bijna een finale — de Klassieker beslist wie bovenaan blijft.")
f.gloss("de groepsfase fase de grupos · de klassieker o dérbi neerlandês · thuis em casa · uit fora de casa · de stand a classificação.")
f.end_report()

# col 3: image + programme box (sequential, measured)
ix = COLX[3]
image(p, "kinderdijk.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "De molens van Kinderdijk, in Zuid-Holland — dezelfde provincie als De Kuip in Rotterdam, waar zondag de Klassieker is.",
              "Foto: Nationaal Archief — CC0")
facts = ["Dinsdag 24 november, 21:00 uur: Real Madrid – PSV, Madrid; Feyenoord – FC Porto, Rotterdam.",
         "Feyenoord speelt drie keer in De Kuip: 21 november Excelsior, 24 november FC Porto, 29 november Ajax.",
         "Speelronde 12: Heerenveen – Feyenoord 5–3; Cambuur – PSV 2–5; Twente – Ajax 2–2.",
         "Stand Eredivisie na 12 ronden: PSV 26, Feyenoord 25, Ajax 25 punten.",
         "Speelronde 14: zaterdag Excelsior – Telstar 16:30 uur; zondag Feyenoord – Ajax 14:30 uur."]
sy3 = cy3 + 24
# W47 fix5 D11: top reserve was 62 but box-top -> first baseline is really
# 16 (pad) + 52 (title block) + 21 (para y-offset) = 89; the 27px shortfall
# put the last baseline 6.89px below the box bottom. With 89 the simulated
# last baseline sits 617.89 below the top and sh=638 leaves 20.11px below it.
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32 + 30
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "HET PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

# ---- P4 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　EXERCÍCIOS DA PÁGINA 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Os níveis estão misturados; procura o teu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lê o artigo da página 4 e escolhe a resposta certa.")
e.ex("B1", "Escolha múltipla", "B", "Real Madrid–PSV na terça-feira, 24 de novembro",
     "Real Madrid – PSV is op... A. maandag 23 november · B. dinsdag 24 november · C. zondag 29 november", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "C", "O Feyenoord recebe o Porto em casa na terça-feira",
     "Feyenoord speelt dinsdag thuis tegen... A. Ajax · B. Excelsior · C. FC Porto", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "Feyenoord–Ajax no domingo, 29 de novembro",
     "Feyenoord – Ajax is op... A. zaterdag 28 november · B. zondag 29 november · C. dinsdag 24 november", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "A 14.ª jornada da Eredivisie começa na sexta-feira, 27 de novembro",
     "Speelronde 14 begint op... A. vrijdag 27 november · B. zaterdag 28 november · C. maandag 23 november", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "O PSV ganhou 2–5 ao Cambuur",
     "PSV won met 2–5 van... A. Feyenoord · B. Cambuur · C. Ajax", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Completa com as palavras do quadro. Atenção às formas verbais.")
e.para("groepsfase · klassieker · thuis · uit · stand", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completa a frase", "groepsfase", "groepsfase = fase de grupos",
     "Dinsdag is de vijfde wedstrijd in de ___.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "klassieker", "klassieker = o dérbi neerlandês",
     "Feyenoord – Ajax heet de ___.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "thuis", "thuis = em casa",
     "Feyenoord speelt ___ in De Kuip.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "uit", "uit = fora de casa",
     "PSV speelt dinsdag ___ in Madrid.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "stand", "stand = classificação",
     "Op de ___ staat PSV bovenaan met 26 punten.", instr="Complete", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("Completa no passado ou no perfeito.")
e.ex("B1", "Completa a frase", "speelde", "spelen no passado: speelde",
     "Cambuur ___ (spelen) 2–5 tegen PSV.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "won", "winnen no passado: won",
     "PSV ___ (winnen) met 2–5 van Cambuur.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completa a frase", "verloor", "verliezen no passado: verloor",
     "Feyenoord ___ (verliezen) met 5–3 bij Heerenveen.", instr="Complete", size=20, gap=8)
e.ex("B2", "Completa a frase", "speelden", "spelen no passado, plural: speelden",
     "Twente en Ajax ___ (spelen) 2–2 gelijk.", instr="Complete", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Verdadeiro: Real Madrid–PSV na terça-feira às 21:00",
     "Real Madrid – PSV begint dinsdag om 21:00 uur. Waar of niet waar?", instr="Verdadeiro ou falso?", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Niet waar", "Falso: o Feyenoord joga contra o Ajax no domingo",
     "Feyenoord speelt zondag tegen Real Madrid. Waar of niet waar?", instr="Verdadeiro ou falso?", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Niet waar", "Falso: o PSV lidera a Eredivisie com 26 pontos",
     "PSV staat onderaan in de Eredivisie. Waar of niet waar?", instr="Verdadeiro ou falso?", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Verdadeiro: o Heerenveen ganhou 5–3 ao Feyenoord",
     "Heerenveen won met 5–3 van Feyenoord. Waar of niet waar?", instr="Verdadeiro ou falso?", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
