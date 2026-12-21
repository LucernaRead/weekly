# -*- coding: utf-8 -*-
# W53 ES core (VOL.10) — P8: 38 exercises + registry-generated answers.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　Exercices et réponses", "La Lucerna", "Page 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Texte à trous (choix)", "A", "Lundi, jour des blagues",
     "El lunes 28, España ___ bromas. (A. gasta · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "B", "Douze raisins",
     "El jueves comemos doce ___. (A. campanas · B. uvas)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "La Porte Sainte s’ouvre jeudi",
     "La Puerta Santa ___ el jueves. (A. se abre · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "La Liga revient samedi",
     "La Liga ___ el sábado 2. (A. vuelve · B. canta)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Le salaire minimum augmente",
     "El salario mínimo ___ a 1.286 euros. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Écrire trois résolutions",
     "Mucha gente ___ tres propósitos. (A. escribe · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Jeudi soir, dîner en famille",
     "El jueves ___ en casa con la familia. (A. cenamos · B. cantamos números)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "B", "Le défilé le 5 janvier",
     "La cabalgata ___ el 5 de enero. (A. duerme · B. sale)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Choix multiple", "A", "Nochevieja : jeudi 31 décembre",
     "Nochevieja es el... A. jueves 31 · B. lunes 28 · C. viernes 1", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "B", "Porte Sainte à 11 h 30",
     "La Puerta Santa se abre a las... A. 9:00 · B. 11:30 · C. 21:00", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "C", "Les Inocentes : lundi 28 décembre",
     "Los Inocentes son el... A. jueves 31 · B. sábado 2 · C. lunes 28", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "Vallecana : 10 kilomètres",
     "La San Silvestre Vallecana es de... A. 10 kilómetros · B. 42 kilómetros · C. 7 kilómetros", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "C", "Salaire minimum : 1 286 €",
     "El salario mínimo es de... A. 1.221 euros · B. 20 euros · C. 1.286 euros", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "El Niño : 20 € le billet",
     "El décimo del Niño cuesta... A. 20 euros · B. 31 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Choix multiple", "B", "Retraites : +3,5 %",
     "Las pensiones suben un... A. 5,3 % · B. 3,5 % · C. 4,0 %", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "Derby de Barcelone : samedi 21 h",
     "El Espanyol–Barcelona es el sábado a las... A. 21:00 · B. 14:00 · C. 16:15", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Santiago: el jueves 31 verá la Puerta Santa y por la noche comerá doce uvas. Diego vive en Madrid: el jueves correrá la San Silvestre y el sábado verá el derbi de Barcelona en la tele. Los dos brindarán por 2027.", 16.5, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "A", "Lucía voit la Porte Sainte jeudi",
     "¿Quién ve la Puerta Santa el jueves? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "B", "Diego court la San Silvestre jeudi",
     "El jueves 31, Diego... A. cena en Santiago · B. corre la San Silvestre · C. duerme", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "Tous deux trinquent à 2027",
     "Los dos brindan por... A. 2027 · B. la Liga · C. las rebajas", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "B", "Deux villes, un Nouvel An",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un Año Nuevo» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Former des phrases", "El jueves se abre la Puerta Santa.", "Temps d’abord, verbe ensuite",
     "el jueves / se abre / la Puerta Santa → ___", instr="Former la phrase", size=15.5, gap=1)
f.ex("A2", "Former des phrases", "Doce uvas, doce meses.", "Deux groupes en parallèle",
     "doce uvas / doce meses → ___", instr="Former la phrase", size=15.5, gap=1)
f.ex("B1", "Former des phrases", "El sábado vuelve la Liga.", "Le temps d’abord",
     "el sábado / vuelve / la Liga → ___", instr="Former la phrase", size=15.5, gap=1)
f.ex("B1", "Former des phrases", "¿A qué hora suenan las campanadas?", "Mot interrogatif au début",
     "¿ / a qué hora / suenan / las campanadas / ? → ___", instr="Former la phrase", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Traduction", "Un raisin par coup de cloche.", "Voir le texte",
     "Una uva por cada campanada. → ___", instr="Traduire", size=15.5, gap=1)
f.ex("A2", "Traduction", "Jeudi, la Porte Sainte s’ouvre.", "Voir le texte",
     "El jueves se abre la Puerta Santa. → ___", instr="Traduire", size=15.5, gap=1)
f.ex("B1", "Traduction", "El salario mínimo sube a 1.286 euros.", "salario mínimo = salaire minimum",
     "Le salaire minimum passe à 1 286 euros. → ___", instr="Traduire", size=15.5, gap=1)
f.ex("B2", "Traduction", "Adelantado no es definitivo.", "adelantado = estimé, provisoire",
     "L’estimation n’est pas le chiffre définitif. → ___", instr="Traduire", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Associer les mots",
            ["la campanada", "la inocentada", "el propósito", "la rebaja"],
            ["el descuento de enero en las tiendas",
             "cada golpe de la campana del reloj",
             "una broma del 28 de diciembre",
             "lo que quieres hacer en 2027"],
            ["b", "c", "d", "a"],
            ["campanada = coup de cloche b", "inocentada = blague c", "propósito = résolution d", "rebaja = solde a"])
f.head("G　EN LA TIENDA", 22, OLIVE, 5)
f.ex("B1", "Texte à trous (choix)", "A", "uvas = raisins",
     "— Buenos días, quiero doce ___ para el jueves. (A. uvas · B. derbis)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Combien ça coûte",
     "— ¿Cuánto ___ el kilo de Aledo? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Le défilé le mardi 5",
     "— La cabalgata es el martes ___. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "¿Dónde está la plaza ? Où est la place ?",
     "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "À quelle heure ça ferme",
     "— ¿A qué hora ___ la tienda el 31? (A. cierra · B. corre)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Écriture (réponse libre) ; modèle ci-dessous.")
f.ex("B1", "Écriture", "(réponse libre, modèle ci-dessous)", "Modèle dans la section H, page 8",
     "«Mi Año Nuevo» o tres propósitos para 2027. Escribe 80–100 palabras.", instr="Écrire", size=15.5, gap=1)
MODELO = ("El jueves 31 cenaré en casa con mi familia y prepararé doce uvas para cada "
          "persona. A medianoche escucharé las campanadas, comeré una uva por cada golpe "
          "y brindaré por 2027. El viernes descansaré y el sábado veré el derbi en la "
          "televisión con mis amigos. Mis tres propósitos son pequeños: leeré en español "
          "cada domingo, correré dos días por semana y ahorraré diez euros cada viernes. "
          "También quiero escribir una carta a los Reyes y ver la cabalgata el 5 de enero.")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

iy8 = f.y + 24
ih8 = 100
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú tus propósitos de 2027.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　Corrigé — classé par page ; cherche ton numéro", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Une courte note en français par exercice　✓ marque la tâche d’écriture", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Écriture":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-ejercicios.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("MODELO words:", len(MODELO.split()))
