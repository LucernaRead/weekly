# -*- coding: utf-8 -*-
# 2027-w01 ES core (VOL.11) — P8: 38 exercises + registry-generated answers.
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
f.ex("B1", "Texte à trous (choix)", "A", "Mardi, le défilé des Rois",
     "El martes 5, España ___ la cabalgata. (A. celebra · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "B", "Mercredi, la couronne",
     "El miércoles comemos ___. (A. uvas · B. roscón)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Alcoy, le plus ancien",
     "La cabalgata de Alcoy ___ la más antigua. (A. es · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Coupe du mardi au jeudi",
     "La Copa ___ del martes al jueves. (A. se juega · B. canta)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "El Niño tiré mercredi",
     "El Niño ___ el miércoles a las 12:00. (A. se sortea · B. baja)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Écrire aux Rois mages",
     "Mucha gente ___ la carta a los Reyes. (A. escribe · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Jeudi, les soldes",
     "El jueves ___ a las rebajas con la lista. (A. vamos · B. cantamos números)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "B", "Rentrée le 11 janvier",
     "La vuelta al cole en Madrid ___ el lunes 11. (A. duerme · B. es)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Choix multiple", "A", "Défilé : mardi 5 janvier",
     "La cabalgata central es el... A. martes 5 · B. lunes 4 · C. jueves 7", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "B", "Départ à 18 h",
     "La cabalgata sale a las... A. 12:00 · B. 18:00 · C. 21:00", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "C", "Rois : mercredi 6 janvier",
     "El Día de Reyes es el... A. martes 5 · B. jueves 7 · C. miércoles 6", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "Alcoy depuis 1885 sans pause",
     "La cabalgata de Alcoy se celebra desde... A. 1885 · B. 1866 sin parar · C. 1924", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "C", "Premier prix : 200 000 euros",
     "El primer premio del Niño es de... A. 75.000 euros · B. 20 euros · C. 200.000 euros", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "Le dixième coûte 20 euros",
     "El décimo del Niño cuesta... A. 20 euros · B. 31 euros · C. 200 euros", size=15.5, gap=1)
f.ex("B2", "Choix multiple", "B", "Prix antérieur : plus bas des 30 jours",
     "El precio anterior es el más bajo de... A. 7 días · B. 30 días · C. 3 meses", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "Europa–Real mercredi 21 h",
     "El Europa–Real Madrid es el miércoles a las... A. 21:00 · B. 16:30 · C. 19:00", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Alcoy: el martes 5 verá la cabalgata más antigua y el miércoles comerá roscón. Diego vive en Madrid: el martes verá las carrozas en la Castellana y el jueves irá a las rebajas con su lista. Los dos escribirán la carta a los Reyes.", 16.5, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "A", "Lucía voit Alcoy mardi",
     "¿Quién ve la cabalgata más antigua? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "B", "Diego aux soldes jeudi",
     "El jueves 7, Diego... A. come roscón en Alcoy · B. va a las rebajas · C. duerme", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "Tous deux écrivent aux Rois",
     "Los dos escriben... A. la carta a los Reyes · B. la lista de la compra · C. un derbi", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "B", "Deux villes, un jour des Rois",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un Día de Reyes» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Former des phrases", "El martes sale la cabalgata.", "Temps d’abord, verbe ensuite",
     "el martes / sale / la cabalgata → ___", instr="Former la phrase", size=15.5, gap=1)
f.ex("A2", "Former des phrases", "Tres Reyes, tres carrozas.", "Deux groupes en parallèle",
     "tres Reyes / tres carrozas → ___", instr="Former la phrase", size=15.5, gap=1)
f.ex("B1", "Former des phrases", "El jueves empiezan las rebajas.", "Le temps d’abord",
     "el jueves / empiezan / las rebajas → ___", instr="Former la phrase", size=15.5, gap=1)
f.ex("B1", "Former des phrases", "¿A qué hora sale la cabalgata?", "Mot interrogatif en tête",
     "¿ / a qué hora / sale / la cabalgata / ? → ___", instr="Former la phrase", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Traduction", "Chaque Roi salue depuis son char.", "Voir le texte de la semaine",
     "Cada Rey saluda desde su carroza. → ___", instr="Traduire", size=15.5, gap=1)
f.ex("A2", "Traduction", "La semaine des Rois commence par une lettre.", "Voir le texte de la semaine",
     "La semana de Reyes empieza con una carta. → ___", instr="Traduire", size=15.5, gap=1)
f.ex("B1", "Traduction", "El primer premio es de 200.000 euros.", "primer premio = premier prix",
     "Le premier prix est de 200 000 euros. → ___", instr="Traduire", size=15.5, gap=1)
f.ex("B2", "Traduction", "Leer enero es leer qué cifra es ley.", "cifra = le chiffre",
     "Lire janvier, c’est voir quel chiffre est la loi. → ___", instr="Traduire", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Associer les mots",
            ["la carroza", "el roscón", "el décimo", "la rebaja"],
            ["el descuento de enero en las tiendas",
             "el vehículo decorado del desfile",
             "el bollo en forma de anillo de Reyes",
             "la décima parte de un billete de lotería"],
            ["b", "c", "d", "a"],
            ["carroza = char, b", "roscón = couronne, c", "décimo = dixième, d", "rebaja = solde, a"])
f.head("G　EN LA TIENDA", 22, OLIVE, 5)
f.ex("B1", "Texte à trous (choix)", "A", "roscón = la couronne des Rois",
     "— Buenos días, quiero un ___ de nata. (A. roscón · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "¿Cuánto cuesta? = combien ?",
     "— ¿Cuánto ___ el roscón mediano? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Le défilé le 5 janvier",
     "— La cabalgata es el martes ___. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "¿Dónde está…? = où est… ?",
     "— ¿Dónde está la ___ de Cibeles? (A. plaza · B. Liga)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "¿A qué hora abre? à quelle heure ?",
     "— ¿A qué hora ___ la tienda el jueves? (A. abre · B. corre)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Écriture (réponse libre) ; modèle ci-dessous.")
f.ex("B1", "Écriture", "(réponse libre, modèle ci-dessus)", "Modèle ci-dessus, section H",
     "«Mi carta a los Reyes» o una tarde de cabalgata. Escribe 80–100 palabras.", instr="Écrire", size=15.5, gap=1)
MODELO = ("Queridos Reyes Magos: este año he leído en español cada domingo y he "
          "aprendido muchas palabras nuevas. Me gustaría un libro de cuentos, una "
          "bufanda y tiempo para leer con mi familia. El martes voy a ver la cabalgata "
          "con mis amigos y voy a llevar una bolsa para los caramelos. El miércoles "
          "comeré roscón y buscaré la figurita con cuidado. Si encuentro el haba, "
          "pagaré el roscón del año que viene. ¡Gracias por venir cada enero con carrozas y caramelos para todos!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

iy8 = f.y + 24
ih8 = 100
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú tu carta a los Reyes.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　Corrigé — classé par page ; cherche ton numéro", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Une courte note en français par exercice　✓ marque l’écriture", 19.5, "sans", False, GREY, anchor="end")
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
