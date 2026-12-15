# -*- coding: utf-8 -*-
# W52 ES core (VOL.9) — P8: 38 exercises + registry-generated answers.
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
f.ex("B1", "Texte à trous (choix)", "A", "La loterie de Noël est tirée le mardi",
     "El martes, El Gordo ___ en el Teatro Real. (A. se sortea · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "B", "Partager nous donne la vie",
     "Compartir nos ___ la vida. (A. quita · B. da)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Les nouvelles Cortes siègent le mercredi",
     "Las Cortes ___ el miércoles 23. (A. se constituyen · B. se duermen)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Trêve de Noël pour le championnat",
     "La Liga ___ en Navidad. (A. descansa · B. canta)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Les prix des aliments de Noël augmentent",
     "La mesa de Navidad ___ un 8,6 %. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Les cadeaux d’occasion ont la cote",
     "Mucha gente ___ regalos de segunda mano. (A. prepara · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Dîner de la veille de Noël à la maison",
     "El jueves ___ en casa con la familia. (A. cenamos · B. cantamos los números)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "B", "Stranger Things revient le 25 décembre",
     "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Choix multiple", "A", "El Gordo est tiré le mardi 22 décembre",
     "El Gordo se sortea el... A. martes 22 · B. lunes 21 · C. viernes 25", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "B", "Les nouvelles Cortes siègent le mercredi 23 à 10 h",
     "Las Cortes se constituyen el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "C", "La veille de Noël tombe le jeudi 24",
     "Nochebuena es el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "Course de Salamanque le dimanche 27",
     "La San Silvestre Salmantina es el... A. domingo 27 · B. jueves 31 · C. lunes 21", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "C", "La majorité absolue est de 176 voix",
     "La mayoría absoluta son... A. 350 votos · B. 174 votos · C. 176 votos", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "Un billet coûte 20 euros",
     "El décimo cuesta... A. 20 euros · B. 22 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Choix multiple", "B", "El Gordo laisse 328 000 euros après impôt",
     "El Gordo deja en mano... A. 400.000 euros · B. 328.000 euros · C. 72.000 euros", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "56 % envisagent l’occasion",
     "Se plantea regalar de segunda mano el... A. 56 % · B. 24,6 % · C. 7,7 %", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Bilbao: el lunes 21 irá a la feria de Santo Tomás y el jueves 24 cenará en casa. Diego vive en Madrid: el martes 22 escuchará El Gordo y el viernes 25 verá «Stranger Things». Los dos comparten un décimo con su familia.", 16.5, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "A", "Lucía va à Santo Tomás le lundi",
     "¿Quién va a Santo Tomás el lunes? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "B", "Diego écoute le tirage le mardi",
     "El martes 22, Diego... A. cena en casa · B. escucha El Gordo · C. duerme", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "Tous deux partagent un billet en famille",
     "Los dos comparten... A. un décimo · B. una entrada · C. un roscón", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "B", "Le titre résume deux villes, une semaine de Noël",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, una Navidad» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Former des phrases", "El martes se sortea El Gordo.", "Le temps d’abord, le verbe ensuite",
     "el martes / se sortea / El Gordo → ___", instr="Former la phrase", size=15.5, gap=1)
f.ex("A2", "Former des phrases", "Compartir nos da la vida.", "Sujet + verbe + complément",
     "compartir / nos da / la vida → ___", instr="Former la phrase", size=15.5, gap=1)
f.ex("B1", "Former des phrases", "El miércoles se constituyen las Cortes.", "Le temps d’abord",
     "el miércoles / se constituyen / las Cortes → ___", instr="Former la phrase", size=15.5, gap=1)
f.ex("B1", "Former des phrases", "¿A qué hora empieza el sorteo?", "Le mot interrogatif vient en premier",
     "¿ / a qué hora / empieza / el sorteo / ? → ___", instr="Former la phrase", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Traduction", "Partager nous donne la vie.", "Comme dans l’article",
     "Compartir nos da la vida. → ___", instr="Traduire", size=15.5, gap=1)
f.ex("A2", "Traduction", "Mercredi, les nouvelles Cortes sont constituées.", "Comme dans l’article",
     "El miércoles se constituyen las Cortes. → ___", instr="Traduire", size=15.5, gap=1)
f.ex("B1", "Traduction", "La mesa de Navidad sube un 8,6 %.", "mesa de Navidad = la table de Noël",
     "La table de Noël augmente de 8,6 % en moyenne. → ___", instr="Traduire", size=15.5, gap=1)
f.ex("B2", "Traduction", "Sin la mayoría absoluta, hay que pactar.", "hay que = il faut",
     "Sans majorité absolue, il faut négocier. → ___", instr="Traduire", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Associer les mots",
            ["compartir", "la corazonada", "la proclamación", "el parón"],
            ["la pausa de la Liga en Navidad",
             "repartir algo con otros",
             "un presentimiento, con el corazón dentro",
             "la declaración oficial de los electos"],
            ["b", "c", "d", "a"],
            ["compartir = partager, b", "corazonada = une intuition, c", "proclamación = proclamation, d", "parón = la trêve, a"])
f.head("G　EN LA ADMINISTRACIÓN", 22, OLIVE, 5)
f.ex("B1", "Texte à trous (choix)", "A", "un décimo = un billet de loterie",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "20 euros le billet",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "Le tirage a lieu le 22 décembre",
     "— El sorteo es el martes ___. (A. 22 · B. 23)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "¿dónde está el mercado? = où est le marché ?",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Texte à trous (choix)", "A", "¿a qué hora cierra la administración? = à quelle heure ferme le bureau ?",
     "— ¿A qué hora ___ la administración? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Tâche d’écriture (pas de réponse unique) ; texte modèle ci-dessous.")
f.ex("B1", "Écriture", "(tâche ouverte ; texte modèle ci-dessous)", "Voir le texte modèle, section H de cette page (89 mots)",
     "«Mi Navidad en casa» o una carta a los Reyes. Escribe 80–100 palabras.", instr="Écrire", size=15.5, gap=1)
MODELO = ("Queridos Reyes: este año he estudiado mucho español y he compartido un décimo "
          "con mi hermana. El martes escucharé El Gordo con la familia y el jueves cenaré "
          "en casa, en Nochebuena. El viernes veré una película y el domingo correré una "
          "carrera pequeña con mis amigos. Me gustaría un libro de segunda mano, una "
          "bufanda roja y tiempo para leer en enero. También pido salud para mi familia "
          "y una mesa grande para compartir con toda mi familia en enero. ¡Gracias, queridos Reyes, y feliz Navidad para todos!")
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
