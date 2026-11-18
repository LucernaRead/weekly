# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　JUVENTUD", "De Lucerna", "NIVEAU B1　Robinson, de surprise en het gedicht　Robinson, el regalo disfrazado y el poemita")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Robinson op zondag — en de surprises", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Elke zondag om 20:00 uur is Expeditie Robinson te zien op RTL 4. Negentien bekende Nederlanders en Vlamingen leven 34 dagen op een onbewoond eiland in Maleisië. Nicolette Kluijver en Edson da Graça presenteren het programma, Camille Vanuxem is de verslaggever.")
f.para("De kandidaten slapen buiten en moeten alles zelf doen: vuur maken, eten zoeken, proeven winnen. Wie een proef verliest, kan naar huis worden gestemd. Wie het langst blijft, wint de expeditie. Het seizoen begon op zondag 1 november — en elke week wordt het spel harder. Zondag 29 november is er een nieuwe aflevering.")
f.para("Zondagavond is ook de avond van de surprises: over zes dagen is het pakjesavond, op zaterdag 5 december. Jongeren maken een surprise voor een vriend of vriendin: een cadeau in een gekke verpakking, met een gedicht erbij. Een surprise maken is ook Nederlands oefenen: schrijf het gedicht in het Nederlands.")
f.para("Een gedicht hoeft niet lang te zijn: vier regels zijn genoeg. Vertel in het gedicht wie het cadeau krijgt, waarom juist die persoon, en wat erin zit — maar verklap de surprise niet te snel. Sinterklaas leest Nederlands, zeggen kinderen — en de redactie ook.")
f.head("JONGEREN EN DE SURPRISE", 25)
f.para("Een surprise is niet alleen voor kleine kinderen. Jongeren maken surprises met een wortel voor het paard, een tekening — of een gedicht van vier regels. Klein of groot, een gedicht op papier is het begin van pakjesavond.")
f.box("ZO KIJK JE ROBINSON", [
    ("1. Kijk zondag om 20:00 uur op RTL 4 (ver en RTL 4, domingo a las 20:00)", "serif", False, INK, 21, 1.36),
    ("2. Let op de proeven: daar worden de punten verdeeld (fíjate en las pruebas: ahí se reparten los puntos)", "serif", False, INK, 21, 1.36),
    ("3. Raad met vrienden wie het langst blijft (adivina con amigos quién se quedará más tiempo)", "serif", False, INK, 21, 1.36),
    ("4. Schrijf daarna een gedicht voor je surprise (luego escribe un poema para tu regalo disfrazado)", "serif", False, INK, 21, 1.36),
])
f.gloss("de surprise regalo disfrazado · de aflevering (un) episodio · het gedicht poema · de verslaggever reportero · de proef prueba, reto.")  # order: de aflevering moved 2nd — at iw 386.5 the text-order list wraps with '）集。' alone on line 4 (orphan sweep class b); this order wraps 4 clean lines ending '项目、考验。' with （一）集 whole. All senses kept.
f.end_report()

# col 3: facts + en jij + photo (sequential, measured)
ix = COLX[3]
facts = ["Expeditie Robinson: 19 kandidaten; elke zondag 20:00 uur, RTL 4.",
         "34 dagen op een onbewoond eiland in Maleisië; presentatie: Nicolette Kluijver en Edson da Graça.",
         "Pakjesavond is op zaterdag 5 december — nog 6 dagen vanaf zondag 29 november."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JONGEREN IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Kijk jij zondag naar Expeditie Robinson, of maak je liever een surprise met een gedicht? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("El domingo, ¿ves Expeditie Robinson, o prefieres hacer un regalo disfrazado con un poemita? Escribe dos frases en neerlandés y envíalas.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "El domingo, ¿ves Expeditie Robinson, o prefieres hacer un regalo disfrazado con un poemita? Escribe dos frases en neerlandés y envíalas.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "strand.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Een tropische baai met palmen — net als het eiland in Maleisië waar Expeditie Robinson wordt opgenomen.",
              "Foto: Elise Iovenko / Unsplash — CC0")
print("P5 col3 ends", cy5)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　EJERCICIOS DE LA PÁGINA 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Los niveles están mezclados; busca tu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lee el artículo de la página 5 y elige la respuesta correcta.")
e.ex("B1", "Una opción", "B", "Robinson se emite cada domingo a las 20:00 en RTL 4",
     "Expeditie Robinson is elke zondag om... A. 18:00 uur · B. 20:00 uur · C. 12:00 uur", size=20, gap=8)
e.ex("B1", "Una opción", "A", "19 concursantes",
     "Expeditie Robinson heeft ___ kandidaten. A. 19 · B. 34 · C. 88", size=20, gap=8)
e.ex("B1", "Una opción", "C", "El programa se graba en una isla desierta de Malasia",
     "De kandidaten leven op een eiland in... A. Spanje · B. Grave · C. Maleisië", size=20, gap=8)
e.ex("B1", "Una opción", "B", "Los concursantes pasan 34 días en la isla",
     "De kandidaten blijven ___ dagen op het eiland. A. 19 · B. 34 · C. 88", size=20, gap=8)
e.ex("B1", "Una opción", "A", "Un regalo disfrazado lleva un poema",
     "Bij een surprise hoort... A. een gedicht · B. een boek · C. een lampion", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Completa con las palabras del recuadro.")
e.para("surprise · gedicht · verslaggever · proef · aflevering · kandidaat", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completar las frases", "surprise", "surprise = regalo disfrazado (de)",
     "Ik maak een ___ voor mijn vriendin.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar las frases", "verslaggever", "verslaggever = reportero, palabra con de",
     "Camille Vanuxem is de ___ van het programma.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar las frases", "proef", "proef = prueba, palabra con de",
     "Wie een ___ verliest, kan naar huis gaan.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar las frases", "gedicht", "gedicht = poema (het)",
     "In vier regels schrijf ik een ___.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar las frases", "aflevering", "aflevering = episodio",
     "Zondag is er een nieuwe ___ van Robinson.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar las frases", "kandidaten", "kandidaat, plural: kandidaten",
     "Er zijn 19 ___ op het eiland.", instr="Completar", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("Habla del futuro con gaan + infinitivo.")
e.ex("B1", "Completar las frases", "gaat winnen", "gaat winnen = va a ganar, solo una suposición",
     "Wie ___ (winnen) Expeditie Robinson, denk je?", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar las frases", "gaan kijken", "wij → gaan + infinitivo kijken",
     "Wij ___ (kijken) zondag naar de nieuwe aflevering.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar las frases", "gaat maken", "zij → gaat maken",
     "Zij ___ (maken) zondag een surprise voor pakjesavond.", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar las frases", "gaan schrijven", "zij (plural) → gaan schrijven",
     "De kinderen ___ (schrijven) een gedicht van vier regels.", instr="Completar", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Verdadero o falso", "Waar", "Verdadero: el programa empezó el 1 de noviembre",
     "Expeditie Robinson begon op 1 november. Waar of niet waar?", instr="¿Verdadero o falso?", size=20, gap=8)
e.ex("B1", "Verdadero o falso", "Niet waar", "Falso: el programa se graba en Malasia",
     "Expeditie Robinson speelt in Spanje. Waar of niet waar?", instr="¿Verdadero o falso?", size=20, gap=8)
e.ex("B2", "Verdadero o falso", "Niet waar", "Falso: cuatro versos bastan para un poema",
     "Een gedicht voor een surprise moet minstens twintig regels hebben. Waar of niet waar?", instr="¿Verdadero o falso?", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　EN PROFUNDIDAD", "De Lucerna", "NIVEAU B2　Kopen of zelf maken?　¿Comprar o hacerlo uno mismo?")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Kopen of zelf maken? Black Friday en pakjesavond", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Vrijdag 27 november is het Black Friday: winkels geven korting op speelgoed, boeken en elektronica. De acties beginnen vaak al op maandag 23 november — de hele week is het Black Week. Veel mensen kopen dan alvast een cadeau voor pakjesavond, op zaterdag 5 december.")
f.para("Maar is kopen de enige manier? Vroeger kreeg je een cadeau in een doos; nu maken veel families een surprise: het cadeau zit verstopt in iets geks, met een gedicht erbij. Het gedicht is vaak het leukste van de avond — grappig, lief of een beetje plagend.")
f.para("Een surprise maken kost tijd, maar geen geld voor een duur cadeau. Wie koopt, betaalt voor het cadeau — en soms voor de haast. Wie maakt, betaalt met tijd en aandacht. Een cadeau met een gedicht blijft vaak langer hangen dan een cadeau uit de winkel.")
f.para("Let op bij Black Friday: vergelijk de prijs met vorige week. Een korting is pas echt als de oude prijs ook echt was. En denk aan de levertijd: wie online bestelt voor pakjesavond, moet op tijd bestellen.")
f.para("Een traditie leeft als mensen haar blijven vieren. Op straat, in de huiskamer of allebei: de schoen staat klaar als het donker wordt, en het gedicht klinkt op pakjesavond bij elk cadeau.")
f.head("VOOR OF TEGEN KOPEN?", 25)
f.para("Voorstanders van kopen zeggen: zo krijgt iedereen precies wat hij wil, en snel. Tegenstanders zeggen: een surprise met een gedicht is persoonlijker dan een doos uit de winkel. De krant kiest niet: koop of maak — maar schrijf het gedicht in het Nederlands.")
f.gloss("de korting descuento · de surprise regalo disfrazado · het gedicht poema · de levertijd plazo de entrega · de traditie tradición.")
f.end_report()

# col 3: OEFENDATA chart + pro/contra box (sequential, measured)
ix = COLX[3]
rows = [
    ("Ik maak zelf een surprise", "42", 168),
    ("Ik koop een cadeau op Black Friday", "31", 124),
    ("Ik koop een cadeaubon", "15", 60),
    ("Nog niets", "12", 48),
]
cap = "OEFENDATA — verzonnen cijfers om mee te oefenen, geen echte enquête. Vraag: wat doe jij voor pakjesavond? (100 jongeren)"
capcn = "Datos de práctica: cifras inventadas, solo para practicar, no una encuesta real. Pregunta: ¿qué harás para Pakjesavond? (100 jóvenes)"
# W48 fan-out: capcn_w = CW-44 (width scan).
capcn_w = CW - 44
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　DATOS DE PRÁCTICA", 20, "sans", True, OLIVE)
yy3 += 58
for lab, val, bw in rows:
    p.text(ix + 22, yy3 + 20, lab, 19.5, "serif", True, INK)
    p.text(ix + CW - 22, yy3 + 20, val, 19.5, "sans", True, OLIVE, anchor="end")
    p.rect(ix + 22, yy3 + 30, bw, 18, fill=OLIVE)
    yy3 += 58
yy3 += 14
yy3 = p.para(ix + 22, yy3 + 19, cap, 19, "serif", False, GREY, CW - 44, 1.36)
yy3 = p.para(ix + 22, yy3 + 18.5, capcn, 18.5, "sans", False, GREY, capcn_w, 1.32) + 6  # W47 fix4 D8: capcn_w, see above
print("P6 chart ends", 200 + ch, "content to", yy3)
by6 = 200 + ch + 26
bt = [
    ("Voor kopen: zo krijgt iedereen precies wat hij wil, en snel.", "serif", False, INK, 21, 1.4),
    ("Tegen kopen: een surprise met een gedicht is persoonlijker.", "serif", False, INK, 21, 1.4),
    ("De krant kiest niet: koop of maak — en schrijf in het Nederlands.", "serif", False, INK, 21, 1.4),
]
bh = 62 + sum(len(wrap(t, "serif", False, 21, CW - 44)) * 29.5 + 8 for t, *_ in bt) + 16 + 30
p.rect(ix, by6, CW, bh, fill="#f0eee5")
yy3 = by6 + 16
p.text(ix + 22, yy3 + 26, "VOOR OF TEGEN?　¿SÍ O NO?", 21, "sans", True, OLIVE)
yy3 += 52
for t, k, b, fl, s, lh in bt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends", by6 + bh)

# ---- P6 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　EJERCICIOS DE LA PÁGINA 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Los niveles están mezclados; busca tu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("Responde con el gráfico de la página 6 (datos de práctica).")
e.ex("B2", "Completar las frases", "42", "42 jóvenes hacen ellos mismos una sorpresa",
     "___ van de 100 jongeren maken zelf een surprise.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar las frases", "31", "31 compran un regalo el Black Friday",
     "___ jongeren kopen een cadeau op Black Friday.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar las frases", "73", "42 + 31 = 73",
     "Surprise en Black Friday samen: ___ jongeren.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar las frases", "15", "15 compran una tarjeta regalo",
     "___ jongeren kopen een cadeaubon.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar las frases", "100", "El gráfico suma 100 personas en total: 42+31+15+12",
     "De grafiek telt in totaal ___ jongeren.", instr="Completar", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("Lee el artículo de la página 6 y elige la respuesta correcta.")
e.ex("B2", "Una opción", "B", "El Black Friday es el viernes 27 de noviembre",
     "Black Friday is op... A. maandag 23 november · B. vrijdag 27 november · C. zaterdag 5 december", size=21.5, gap=9)
e.ex("B2", "Una opción", "B", "Un surprise es un regalo escondido en un envoltorio extraño",
     "Een surprise is een cadeau... A. in een doos van de winkel · B. verstopt in iets geks · C. zonder gedicht", size=21.5, gap=9)
e.ex("B2", "Una opción", "C", "El noticiario de Sinterklaas es todos los días a las 18:00",
     "Het Sinterklaasjournaal is elke dag om... A. 12:00 uur · B. 20:00 uur · C. 18:00 uur", size=21.5, gap=9)
e.ex("B2", "Una opción", "B", "Una tradición vive cuando la gente sigue celebrándola",
     "Een traditie leeft als... A. ze oud is · B. mensen haar blijven vieren · C. ze op televisie is", size=21.5, gap=9)
e.ex("B2", "Una opción", "A", "Quien compre en línea un regalo para Pakjesavond debe pedirlo a tiempo",
     "Wie online bestelt voor pakjesavond, moet... A. op tijd bestellen · B. nooit bestellen · C. alleen op zondag bestellen", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("Completa con las palabras del recuadro.")
e.para("korting · surprise · gedicht · kopen", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "Completar las frases", "korting", "korting = descuento",
     "Op Black Friday is er ___ in de winkels.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar las frases", "surprise", "surprise = regalo disfrazado (de)",
     "Het cadeau zit verstopt in een ___.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar las frases", "gedicht", "gedicht = poema (het)",
     "Bij het cadeau hoort een ___ van vier regels.", instr="Completar", size=21.5, gap=9)
e.ex("B2", "Completar las frases", "kopen", "kopen = comprar",
     "Veel mensen ___ (kopen) hun cadeau op Black Friday.", instr="Completar", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("Pon las palabras en el orden correcto para formar frases.")
e.ex("B2", "Formar frases", "Black Friday is op vrijdag 27 november.", "Sujeto + verbo + tiempo",
     "black friday / is / op vrijdag 27 november → ___", instr="Formar la frase", size=21.5, gap=9)
e.ex("B2", "Formar frases", "Veel mensen kopen een cadeau voor pakjesavond.", "Sujeto + verbo + objeto + finalidad",
     "veel mensen / kopen / een cadeau / voor pakjesavond → ___", instr="Formar la frase", size=21.5, gap=9)
e.ex("B2", "Formar frases", "Een traditie leeft als mensen haar blijven vieren.", "La cláusula con als va al final",
     "een traditie / leeft / als mensen haar blijven vieren → ___", instr="Formar la frase", size=21.5, gap=9)
e.ex("B2", "Formar frases", "De schoen staat klaar als het donker wordt.", "Sujeto + verbo + oración temporal",
     "de schoen / staat klaar / als het donker wordt → ___", instr="Formar la frase", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
