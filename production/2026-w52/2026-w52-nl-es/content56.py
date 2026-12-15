# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　LOS JÓVENES", "De Lucerna", "NIVEAU B1　Efteling in de avond en radio　El parque de noche, y la radio")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Naar de Efteling in het donker", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Nieuw in de kerstvakantie: een avondticket voor de Winter Efteling. Van maandag 21 december tot en met zondag 3 januari kun je vanaf 16:00 uur naar binnen voor 33 euro — alleen op 31 december niet. Het park blijft in de kerstvakantie tot 20:00 uur open, dus je hebt vier uur in het verlichte park.")
f.para("De Winter Efteling loopt van 16 november tot en met 31 januari. Overdag kost een kaartje 40 tot 56 euro, afhankelijk van de dag. Alleen wie tegelijk met het avondticket een parkeerticket koopt, betaalt daarvoor 10 euro. Voor jongeren is het avondticket aantrekkelijk: goedkoper, donker en overal lichtjes.")
f.para("Maandag 21 december is ook de Dag van de Korte Film: in bioscopen in het hele land draaien korte films, op de kortste dag van het jaar. Een korte film op de kortste dag — de naam klopt. Daarna worden de dagen weer langer (pagina 2).")
f.para("En de radio? Tot donderdag 24 december kun je een plaat aanvragen bij Serious Request in Arnhem en doneren voor het kinderbrandwondencentrum (pagina 1). Vanaf vrijdag 25 december is het Top 2000-tijd: meezingen in de keuken, stemmen kan niet meer — de lijst is al bekend.")
f.para("Op tv: aflevering 8 van Expeditie Robinson was op zondag 20 december om 20:00 uur op RTL 4. Negentien kandidaten begonnen op 1 november op een eiland in Maleisië. De finale is pas op 28 februari 2027 — nog twee maanden overleven op tv.")
f.para("En in januari? Het vierde seizoen van Winter Vol Liefde start op maandag 4 januari 2027 bij RTL 4, maandag tot donderdag om 20:30 uur — een week vooruit te streamen via Videoland. Eerst kerst, dan de liefde in de sneeuw.")
f.para("Waarom in het donker naar een pretpark? Omdat alles er anders uitziet: de bomen hebben lichtjes, er is muziek en het ruikt naar warme chocolademelk. In de winter is het vroeg donker — om half vijf al. Een avondticket past dus precies bij december: je komt aan in het donker en je gaat weg in het donker.")
f.para("Ook thuis is het gezellig: de Top 2000 op de radio, een kerststol op tafel en vrienden op de bank. Jongeren stemden in november en december op hun liedjes; nu horen zij of hun nummer in de lijst staat. Staat jouw liedje erin? Zoek het op in de hele lijst van 14 december.")
f.para("En wie liever sport kijkt: zondag 27 december is er schaatsen in Thialf en darts in Londen (pagina 4). December is donker, maar er is genoeg te doen.")
f.head("JONGEREN EN DE KERST", 25)
f.para("Kiezen is lastig: maandag een korte film, donderdag het Glazen Huis, vrijdag de Top 2000 — of toch de Efteling in het donker? Vraag het je vrienden en ga samen.")
f.box("ZO DOE JE MEE", [
    ("1. Koop een avondticket voor de Efteling (entrada vespertina para Efteling)", "serif", False, INK, 21, 1.36),
    ("2. Vraag je plaat aan bij Serious Request (pide una canción en la Casa de Cristal)", "serif", False, INK, 21, 1.36),
    ("3. Zing mee met de Top 2000 (canta con el Top 2000)", "serif", False, INK, 21, 1.36),
    ("4. Kijk een korte film op 21 december (un cortometraje el 21 de diciembre)", "serif", False, INK, 21, 1.36),
])
f.gloss("het avondticket la entrada vespertina · verlicht iluminado · de korte film el cortometraje · streamen ver en streaming · doneren donar.")
f.end_report()

# col 3: facts + en jij + photo (sequential, measured)
ix = COLX[3]
facts = ["Winter Efteling: avondticket 33 euro, vanaf 16:00 uur, 21 december tot 3 januari (niet op 31 december).",
         "Dag van de Korte Film: maandag 21 december, de kortste dag.",
         "Serious Request: tot donderdag 24 december, Glazen Huis in Arnhem.",
         "Winter Vol Liefde: nieuw seizoen vanaf maandag 4 januari 2027."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JONGEREN IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Wat doe jij deze week — de Efteling in het donker, of de Top 2000 op de radio? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú, qué haces esta semana: Efteling de noche o escuchar el Top 2000? Escribe dos frases en neerlandés y envíalas.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú, qué haces esta semana: Efteling de noche o escuchar el Top 2000? Escribe dos frases en neerlandés y envíalas.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "strand.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Palmen en een blauwe baai — zo warm is het eiland in Maleisië, waar de kandidaten van Robinson overleven. Hier is het donker om 16:29 uur.",
              "Foto: Elise Iovenko / Unsplash — CC0")
print("P5 col3 ends", cy5)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　EJERCICIOS DE LA PÁGINA 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　niveles mezclados: busca tu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lee el artículo de la página 5 y elige la respuesta correcta.")
e.ex("B1", "Opción única", "B", "Entrada vespertina de Efteling: 33 euros",
     "Het avondticket voor de Winter Efteling kost... A. 10 euro · B. 33 euro · C. 56 euro", size=20, gap=8)
e.ex("B1", "Opción única", "C", "Entrada vespertina: acceso a partir de las 16:00",
     "Met het avondticket mag je naar binnen vanaf... A. 10:00 uur · B. 12:00 uur · C. 16:00 uur", size=20, gap=8)
e.ex("B1", "Opción única", "B", "Día del Cortometraje: el 21 de diciembre",
     "De Dag van de Korte Film is op... A. 20 december · B. 21 december · C. 25 december", size=20, gap=8)
e.ex("B1", "Opción única", "B", "Robinson, episodio 8: el 20 de diciembre",
     "Aflevering 8 van Robinson was op... A. 13 december · B. 20 december · C. 28 februari", size=20, gap=8)
e.ex("B1", "Opción única", "A", "Nueva temporada: 4 de enero de 2027",
     "Winter Vol Liefde start op... A. 4 januari 2027 · B. 20 december · C. 13 december", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Completa con las palabras del recuadro.")
e.para("avondticket · verlicht · streamen · doneren · overleven · film", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completar frases", "avondticket", "avondticket = la entrada vespertina",
     "Met een ___ mag je vanaf 16:00 uur de Efteling in.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "verlicht", "verlicht = iluminado",
     "In het donker is het park mooi ___.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "streamen", "streamen = ver en streaming",
     "Winter Vol Liefde kun je een week vooruit ___ via Videoland.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "film", "film = la película",
     "Op 21 december draait er een korte ___ in de bioscoop.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "doneren", "doneren = donar",
     "Je kunt ___ voor het kinderbrandwondencentrum.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "overleven", "overleven = sobrevivir",
     "Op het eiland moeten de kandidaten ___.", instr="Completar", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("Futuro con gaan + infinitivo: el infinitivo va al final.")
e.ex("B1", "Completar frases", "winnen", "Infinitivo winnen al final: gaat … winnen",
     "Wie gaat Expeditie Robinson ___ (winnen), denk je?", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "kijken", "Infinitivo kijken al final: gaan … kijken",
     "Wij gaan donderdag naar het Glazen Huis in Arnhem ___ (kijken).", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "luisteren", "Infinitivo luisteren al final: gaan … luisteren",
     "Wij gaan vrijdag naar de Top 2000 ___ (luisteren).", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar frases", "kopen", "Infinitivo kopen al final: ga … kopen",
     "Ik ga een avondticket voor de Efteling ___ (kopen).", instr="Completar", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Verdadero o falso", "Waar", "Verdadero: la Casa de Cristal está este año en Arnhem",
     "Het Glazen Huis staat dit jaar in Arnhem. Waar of niet waar?", instr="Verdadero o falso", size=20, gap=8)
e.ex("B1", "Verdadero o falso", "Niet waar", "Falso: no hay entrada vespertina el 31 de diciembre",
     "Op 31 december kun je ook een avondticket kopen. Waar of niet waar?", instr="Verdadero o falso", size=20, gap=8)
e.ex("B2", "Verdadero o falso", "Waar", "Verdadero: la final de Robinson es el 28 de febrero de 2027",
     "De finale van Expeditie Robinson is op 28 februari 2027. Waar of niet waar?", instr="Verdadero o falso", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　EN PROFUNDIDAD", "De Lucerna", "NIVEAU B2　Het vuurwerkverbod en het Belastingplan　La prohibición de fuegos artificiales y el plan fiscal")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Oudjaar zonder vuurwerk", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Donderdag 31 december wordt een bijzondere oudejaarsavond: voor het eerst geldt in heel Nederland een landelijk vuurwerkverbod voor consumenten. Sinds 1 augustus 2026 mag je als particulier geen vuurwerk van de categorieën F2, F3 en F4 meer kopen, bezitten of afsteken. Dat staat in de Wet veilige jaarwisseling.")
f.para("Wat mag nog wel? Alleen F1-vuurwerk: het lichtste vuurwerk, zoals sterretjes, knalerwten, trektouwtjes en kleine fonteintjes. Dat mag het hele jaar door, voor iedereen vanaf 12 jaar. Op de verpakking staat de categorie. Vuurpijlen, cakes en rotjes zijn dus verboden — ook als je ze nog in de schuur hebt liggen.")
f.para("Waarom deze wet? Elk jaar vielen er rond oud en nieuw gewonden, en was er schade en overlast voor mensen en dieren. De wet is een initiatief van Kamerleden Jesse Klaver en Esther Ouwehand; de Eerste Kamer nam hem op 1 juli 2025 aan. Oud vuurwerk kon je van 1 september tot 9 oktober anoniem inleveren.")
f.para("Helemaal zonder vuurwerk hoeft oudjaar niet te zijn. Professionele vuurwerkshows mogen doorgaan: gemeenten en bedrijven kunnen zo\u2019n show organiseren. Ook kan de burgemeester een lokale vereniging of stichting een ontheffing geven om op oudejaarsavond aangewezen F2-vuurwerk af te steken, tussen 18:00 en 02:00 uur. Sommige gemeenten geven juist geen ontheffingen.")
f.para("Wie toch verboden vuurwerk afsteekt of bezit, riskeert een boete — en mogelijk een aantekening op het strafblad. De politie en boa\u2019s controleren rond de jaarwisseling. Deze week, de laatste week van het jaar, is dus ook de week van de discussie: wordt oudjaar rustiger, of zoeken mensen andere manieren om te knallen?")
f.para("En het Belastingplan? Dinsdag 15 december stemde de Eerste Kamer over het pakket Belastingplan 2027. De Tweede Kamer had het op 12 november aangenomen met 76 tegen 74 stemmen — de kleinst mogelijke meerderheid. De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen, niet wijzigen. De uitslag: 【TO-FILL T2 — uitslag stemming Belastingplan 15 december, eerstekamer.nl】 Als het plan is aangenomen, gelden de meeste maatregelen vanaf 1 januari 2027.")
f.para("Er is ook een andere kant: voor veel mensen hoort vuurwerk bij oud en nieuw. Zij vinden het verbod jammer. Anderen zijn blij: hun hond was elk jaar bang. Dit jaar zien we voor het eerst hoe oudjaar zonder consumentenvuurwerk voelt — met sterretjes, oliebollen en de Top 2000.")
f.head("WAT GEBEURT ER NU?", 25)
f.para("Deze week: kerst aan tafel, radio aan — en nadenken over oudjaar. Sterretjes mogen, pijlen niet. De Top 2000 eindigt op oudejaarsavond met nummer 1; daarna is het stil, of juist niet.")
f.head("VOOR WIE IS DIT BELANGRIJK?", 25)
f.para("Voor wie is dit belangrijk? Voor iedereen die vroeger vuurwerk kocht — en voor honden, katten en hun baasjes. En het Belastingplan raakt iedereen die werkt: belasting gaat over je loon.")
f.gloss("het vuurwerkverbod la prohibición de los fuegos artificiales · de jaarwisseling el cambio de año · de ontheffing la exención · de boete la multa · aannemen aprobar (una ley).")
f.end_report()

# col 3: OEFENDATA chart + photo + fatbike box (sequential, measured)
ix = COLX[3]
rows = [
    ("Jolene: 98 naar 10", "88", 352),
    ("Avond: 8 naar 6", "2", 8),
    ("Black: 6 naar 5", "1", 4),
    ("Roller Coaster: 5 naar 7", "-2", 8),
]
cap = "Echte cijfers uit de Top 2000: hoeveel plekken steeg of daalde een liedje vergeleken met vorig jaar? (bron: NPO Radio 2, top 10 van 7 december)"
capcn = "Datos reales: cambio de puestos respecto al año pasado (fuente: NPO Radio 2)."
capcn_w = CW - 25
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　EL GRÁFICO", 24, "sans", True, OLIVE)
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
cy6 = caption(p, ix, iy6 + 250, CW, "Het Binnenhof in Den Haag in 1934. Hier stemt de Eerste Kamer over het Belastingplan.",
              "Foto: Berit Wallenberg / Zweeds Rijksantikvarieämbetet, via Wikimedia Commons — publiek domein")
print("P6 photo ends", cy6)
by6 = cy6 + 26
bt = [
    "F1: sterretjes en knalerwten (bengalas, petardos) — mag wel, vanaf 12 jaar.",
    "F2, F3, F4: pijlen en cakes (cohetes y baterías) — verboden voor consumenten.",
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
p.text(MX, ey + 28, "OEFENINGEN　EJERCICIOS DE LA PÁGINA 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　niveles mezclados: busca tu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("Responde con el gráfico de la página 6.")
e.ex("B2", "Completar frases", "88", "«Jolene» sube 88 puestos",
     "«Jolene» steeg ___ plekken.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar frases", "2", "«Avond» sube 2 puestos",
     "«Avond» steeg ___ plekken, van 8 naar 6.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar frases", "90", "88 + 2 = 90",
     "Jolene en Avond samen: ___ plekken omhoog.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar frases", "7", "«Roller Coaster» está ahora en el puesto 7",
     "«Roller Coaster» staat nu op plek ___.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar frases", "10", "«Jolene» está ahora en el puesto 10",
     "«Jolene» staat nu op plek ___.", instr="Completar", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("Lee el artículo de la página 6 y elige la respuesta correcta.")
e.ex("B2", "Opción única", "B", "Prohibición en vigor desde el 1 de agosto de 2026",
     "Het vuurwerkverbod geldt sinds... A. 1 juli 2025 · B. 1 augustus 2026 · C. 31 december 2026", size=21.5, gap=9)
e.ex("B2", "Opción única", "B", "Solo siguen permitidos los fuegos artificiales F1",
     "Welk vuurwerk mag nog voor consumenten? A. F2 · B. F1, zoals sterretjes · C. F4", size=21.5, gap=9)
e.ex("B2", "Opción única", "B", "Los F1 se pueden comprar desde los 12 años",
     "F1-vuurwerk mag je kopen vanaf... A. 10 jaar · B. 12 jaar · C. 18 jaar", size=21.5, gap=9)
e.ex("B2", "Opción única", "B", "La Cámara Baja aprobó el plan fiscal por 76 votos contra 74",
     "De Tweede Kamer nam het Belastingplan aan met... A. 74 tegen 76 stemmen · B. 76 tegen 74 stemmen · C. 75 tegen 75 stemmen", size=21.5, gap=9)
e.ex("B2", "Opción única", "A", "El Senado votó el plan fiscal el 15 de diciembre",
     "De Eerste Kamer stemde over het Belastingplan op... A. 15 december · B. 17 december · C. 15 januari", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("Completa con las palabras del recuadro.")
e.para("vuurwerkverbod · jaarwisseling · ontheffing · boete", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "Completar frases", "vuurwerkverbod", "vuurwerkverbod = prohibición de fuegos artificiales",
     "Sinds 1 augustus 2026 geldt een landelijk ___.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar frases", "jaarwisseling", "jaarwisseling = el cambio de año",
     "De Wet veilige ___ regelt het vuurwerk met oud en nieuw.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar frases", "ontheffing", "ontheffing = la exención",
     "De burgemeester kan een vereniging een ___ geven.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar frases", "boete", "boete = la multa",
     "Wie verboden vuurwerk afsteekt, riskeert een ___.", instr="Completar", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("Pon las palabras en el orden correcto.")
e.ex("B2", "Formar frases", "Het vuurwerkverbod geldt sinds 1 augustus.", "Sujeto-verbo-tiempo",
     "het vuurwerkverbod / geldt / sinds 1 augustus → ___", instr="Forma la frase", size=21.5, gap=9)
e.ex("B2", "Formar frases", "Sterretjes mogen nog wel.", "Sujeto-verbo",
     "sterretjes / mogen / nog wel → ___", instr="Forma la frase", size=21.5, gap=9)
e.ex("B2", "Formar frases", "De Eerste Kamer stemde op 15 december.", "Sujeto-verbo-tiempo",
     "de eerste kamer / stemde / op 15 december → ___", instr="Forma la frase", size=21.5, gap=9)
e.ex("B2", "Formar frases", "Oudjaar wordt dit jaar rustiger.", "Sujeto-verbo-atributo",
     "oudjaar / wordt / dit jaar rustiger → ___", instr="Forma la frase", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
