# -*- coding: utf-8 -*-
# W50 ES core (VOL.7) — P8: 38 exercises + registry-generated answers. Dash style, as W49.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · EJERCICIOS Y RESPUESTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　Exercícios e respostas", "La Lucerna", "Página 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Completar o texto", "A", "As luzes de Natal brilham",
     "El lunes, las luces de Navidad ___ en Madrid. (A. brillan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "B", "Contagem oficial: 4–7 de dezembro",
     "El escrutinio general ___ del 4 al 7 de diciembre. (A. termina · B. es)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "A segunda ronda da Taça começa a 1 de dezembro",
     "La segunda ronda de la Copa ___ el 1 de diciembre. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "B", "A Imaculada é na terça-feira",
     "La Inmaculada es el ___. (A. domingo · B. martes)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "A Champions regressa a 8 de dezembro",
     "La Champions ___ el martes 8. (A. vuelve · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "B", "O Dia da Constituição é no domingo, 6 de dezembro",
     "El Día de la Constitución es el ___. (A. lunes · B. domingo)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "A terceira vela do Advento acende-se a 13 de dezembro",
     "La tercera vela se ___. (A. enciende · B. apaga)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "GTA VI saiu a 19 de novembro",
     "GTA VI ___ el 19 de noviembre. (A. salió · B. durmió)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Múltipla escolha", "A", "O novo parlamento toma posse a 23 de dezembro",
     "Las nuevas Cortes se constituyen el... A. 23 de diciembre · B. 6 de diciembre · C. 29 de noviembre", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "B", "A Imaculada é na terça-feira, 8 de dezembro",
     "La Inmaculada es el... A. viernes 4 · B. martes 8 · C. lunes 7", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "A", "A segunda ronda da Taça é de 1 a 3 de dezembro",
     "La segunda ronda de la Copa es del... A. 1 al 3 de diciembre · B. 4 al 7 de diciembre · C. 8 al 9 de diciembre", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "C", "O Barça visita o Málaga no sábado, às 18:30",
     "El Barça visita al Málaga el sábado a las... A. 14:00 · B. 21:00 · C. 18:30", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "B", "El Gordo sai na terça-feira, 22 de dezembro",
     "El Gordo se sortea el... A. domingo 13 · B. martes 22 · C. viernes 4", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "C", "A maioria absoluta é 176 lugares",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B2", "Múltipla escolha", "B", "Às 18:00 já tinha votado 68,2% do censo",
     "A las 18:00 ya había votado el... A. 53,2% · B. 68,2% · C. 38,2%", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "C", "O novo dicionário tem 99.990 verbetes",
     "El nuevo diccionario tiene... A. 2.870 artículos · B. 209.000 artículos · C. 99.990 artículos", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Sevilla: el domingo 29 votó por la mañana y el martes 8 verá el Barça–Manchester City por la tele. Diego vive en Madrid: el lunes 7 hará puente, el viernes 11 verá el Elche–Sevilla y el domingo 13 encenderá la tercera vela. Los dos leen el resultado con su fecha.", 16.5, lh=1.3, split=False)
f.ex("A2", "Múltipla escolha", "A", "Lucía votou no domingo de manhã",
     "¿Quién votó el domingo por la mañana? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "B", "Na segunda-feira, Diego faz ponte",
     "El lunes 7, Diego... A. vota · B. hace puente · C. duerme", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "A", "Os dois leem o resultado com a sua data",
     "Los dos leen el resultado... A. con su fecha · B. sin fecha · C. en inglés", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "B", "O título resume duas cidades e uma ponte de uma semana",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un puente» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Construir frases", "El domingo votamos en España.", "Tempo primeiro",
     "el domingo / votamos / en España → ___", instr="Construir frases", size=15.5, gap=1)
f.ex("A2", "Construir frases", "El lunes hacemos puente en Madrid.", "O tempo vem primeiro",
     "el lunes / hacemos puente / en Madrid → ___", instr="Construir frases", size=15.5, gap=1)
f.ex("B1", "Construir frases", "El viernes empieza la jornada 16.", "sujeito + verbo + objeto",
     "el viernes / empieza / la jornada 16 → ___", instr="Construir frases", size=15.5, gap=1)
f.ex("B1", "Construir frases", "¿A qué hora empieza el escrutinio?", "Interrogativa no início",
     "¿ / a qué hora / empieza / el escrutinio / ? → ___", instr="Construir frases", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Traduzir", "Terça-feira é a festa da Imaculada.", "Ver original",
     "El martes es la Inmaculada. → ___", instr="Traduzir", size=15.5, gap=1)
f.ex("A2", "Traduzir", "Na segunda-feira fazemos ponte em Madrid.", "Ver original",
     "El lunes hacemos puente en Madrid. → ___", instr="Traduzir", size=15.5, gap=1)
f.ex("B1", "Traduzir", "El escrutinio general es del 4 al 7 de diciembre.", "escrutinio general = contagem oficial",
     "A contagem oficial é de 4 a 7 de dezembro. → ___", instr="Traduzir", size=15.5, gap=1)
f.ex("B2", "Traduzir", "Cada escaño tiene que contar.", "tener que = ter de",
     "Cada lugar tem de contar. → ___", instr="Traduzir", size=15.5, gap=1)
f.head("F　LAS PALABRAS DEL 29N", 22, OLIVE, 5)
f.match_set("B2", "Emparelhamento",
            ["el escrutinio", "el escaño", "la mayoría", "el pacto"],
            ["un acuerdo entre partidos",
             "el recuento de los votos",
             "un asiento en el Congreso",
             "más de la mitad de los votos"],
            ["b", "c", "d", "a"],
            ["escrutinio = contagem b", "escaño = lugar c", "mayoría = maioria d", "pacto = pacto a"],
            instr="Emparelhe as palavras")
f.head("G　DIÁLOGO EN EL MERCADO", 22, OLIVE, 5)
f.ex("B1", "Completar o texto", "A", "un décimo = um bilhete",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "20 euros por bilhete",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "o sorteio é a 22 de dezembro",
     "— El sorteo es el martes ___. (A. 22 · B. 13)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "¿dónde está el mercado? onde fica o mercado?",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "¿a qué hora cierra el mercado? a que horas fecha?",
     "— ¿A qué hora ___ el mercado? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Questão de escrita (sem resposta única); o texto modelo (99 palavras) está abaixo.")
f.ex("B1", "Redação", "(Questão aberta; modelo abaixo)", "Ver o modelo na secção H desta página (99 palavras)",
     "«Mi puente de diciembre» Escribe 80–100 palabras: tu lunes 7, tu martes 8 y tu domingo 13.", instr="Redação", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y el lunes 7 hago puente: en mi comunidad es festivo. "
          "El martes 8 es la Inmaculada, fiesta en toda España, y por la noche veo el Barça–Manchester City. "
          "El viernes 11 empieza la jornada 16: el domingo 13, Real Madrid–Osasuna, a las 21:00. "
          "Y el escrutinio general, del 4 al 7 de diciembre: leeré el resultado con su fecha, provincia a provincia. "
          "El domingo 13 también enciendo la tercera vela de Adviento. "
          "El martes 22, El Gordo: he comprado un décimo por veinte euros y lo guardo en el bolsillo para la suerte. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 130
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú. El texto modelo tiene 99 palabras.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Respostas e notas — por página, procure o número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Uma nota por questão　✓ marca a redação", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Página {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Redação":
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
