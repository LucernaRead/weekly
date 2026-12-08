# -*- coding: utf-8 -*-
# W51 ES core (VOL.8) — P8: 38 exercises + registry-generated answers. Dash style, as W50.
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
f.ex("B1", "Completar o texto", "A", "O sorteio de Natal é na terça-feira",
     "El martes, El Gordo ___ en el Teatro Real. (A. se sortea · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "B", "As luzes de Natal brilham",
     "Las luces de Navidad ___ en la calle Larios. (A. duermen · B. brillan)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "A investidura é de 15 a 20 de janeiro",
     "La investidura ___ entre el 15 y el 20 de enero. (A. será · B. fue)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "A Taça decide-se num só jogo",
     "La Copa ___ a partido único. (A. se juega · B. se canta)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "As canções de Benidorm saem na quinta-feira",
     "Las canciones del Benidorm Fest ___ el jueves 17. (A. suenan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "Granada é Capital da Cultura em 2031",
     "Granada ___ Capital Europea de la Cultura en 2031. (A. será · B. fue)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "Os preços dos alimentos de Natal sobem",
     "La cesta de Navidad ___ un 8,6 %. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "B", "«Stranger Things» regressa a 25 de dezembro",
     "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Múltipla escolha", "A", "El Gordo sai na terça-feira, 22 de dezembro",
     "El Gordo se sortea el... A. martes 22 · B. lunes 14 · C. domingo 20", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "B", "A Fira de Santa Llúcia acaba a 23 de dezembro",
     "La Fira de Santa Llúcia cierra el... A. 31 de diciembre · B. 23 de diciembre · C. 7 de enero", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "C", "A gala dos Forqué é no sábado, 19 de dezembro",
     "Los Forqué se celebran el... A. martes 15 · B. viernes 18 · C. sábado 19", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "A", "A final de Benidorm é a 30 de janeiro",
     "La final del Benidorm Fest es el... A. 30 de enero · B. 19 de diciembre · C. 17 de diciembre", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "C", "A maioria absoluta é 176 lugares",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "A", "20 euros por bilhete",
     "El décimo cuesta... A. 20 euros · B. 22 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Múltipla escolha", "B", "A investidura está prevista para 15–20 de janeiro",
     "La investidura será... A. en diciembre · B. del 15 al 20 de enero · C. el 23 de diciembre", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "A", "Granada venceu Cáceres, Las Palmas e Oviedo",
     "Granada ganó a... A. Cáceres, Las Palmas y Oviedo · B. Madrid y Sevilla · C. Barcelona y Valencia", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Granada: el jueves 3 celebró la capitalidad en la Plaza del Carmen y el martes 15 verá los Goya por YouTube. Diego vive en Madrid: el lunes 14 verá el Espanyol–Celta y el jueves 17 escuchará el Benidorm Fest. Los dos han comprado un décimo de El Gordo.", 16.5, lh=1.3, split=False)
f.ex("A2", "Múltipla escolha", "A", "Lucía celebra a Capital da Cultura em Granada",
     "¿Quién celebró la capitalidad en Granada? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "B", "Diego ouve as canções de Benidorm na quinta-feira",
     "El jueves 17, Diego... A. ve los Forqué · B. escucha el Benidorm Fest · C. duerme", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "A", "Os dois compraram um décimo de Natal",
     "Los dos han comprado... A. un décimo · B. una entrada · C. un belén", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "B", "O título resume duas cidades e uma semana de Natal",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, una semana» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Construir frases", "El martes se sortea El Gordo.", "Tempo primeiro",
     "el martes / se sortea / El Gordo → ___", instr="Construir frases", size=15.5, gap=1)
f.ex("A2", "Construir frases", "El jueves suenan las canciones.", "O tempo vem primeiro",
     "el jueves / suenan / las canciones → ___", instr="Construir frases", size=15.5, gap=1)
f.ex("B1", "Construir frases", "El sábado es la gala de los Forqué.", "tempo + verbo + sujeito",
     "el sábado / es / la gala de los Forqué → ___", instr="Construir frases", size=15.5, gap=1)
f.ex("B1", "Construir frases", "¿A qué hora empieza el sorteo?", "A interrogativa vem no início",
     "¿ / a qué hora / empieza / el sorteo / ? → ___", instr="Construir frases", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Traduzir", "Terça-feira é o dia do sorteio de Natal.", "Ver original",
     "El martes es El Gordo. → ___", instr="Traduzir", size=15.5, gap=1)
f.ex("A2", "Traduzir", "Na quinta-feira saem as canções.", "Ver original",
     "El jueves suenan las canciones. → ___", instr="Traduzir", size=15.5, gap=1)
f.ex("B1", "Traduzir", "La cesta de Navidad sube un 8,6 %.", "cesta de Navidad = cabaz de Natal",
     "Os alimentos de Natal subiram em média 8,6%. → ___", instr="Traduzir", size=15.5, gap=1)
f.ex("B2", "Traduzir", "Sin la mayoría absoluta, hay que pactar.", "hay que = ter de",
     "Sem maioria absoluta é preciso negociar. → ___", instr="Traduzir", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Emparelhamento",
            ["la investidura", "el escaño", "la mayoría", "la gestora"],
            ["un asiento en el Congreso",
             "más de la mitad de los votos",
             "la votación que elige presidente",
             "dirige un partido sin líder"],
            ["c", "a", "b", "d"],
            ["investidura = investidura c", "escaño = lugar a", "mayoría = maioria b", "gestora = comissão gestora d"],
            instr="Emparelhe as palavras")
f.head("G　EN LA ADMINISTRACIÓN", 22, OLIVE, 5)
f.ex("B1", "Completar o texto", "A", "un décimo = um bilhete",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "20 euros por bilhete",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "O sorteio é a 22 de dezembro",
     "— El sorteo es el martes ___. (A. 22 · B. 15)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "¿dónde está el mercado? onde fica o mercado?",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "¿a qué hora cierra la administración? a que horas fecha?",
     "— ¿A qué hora ___ la administración? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Questão de redação (sem resposta única); o texto modelo (99 palavras) está abaixo.")
f.ex("B1", "Redação", "(questão aberta; texto modelo abaixo)", "Ver o texto modelo na secção H (99 palavras)",
     "«Mi semana de Navidad» Escribe 80–100 palabras: tu mercado, tu décimo y tu película.", instr="Redação", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y esta semana es Navidad en la calle: el lunes 14 veo el Espanyol–Celta "
          "y el martes 15, las nominaciones a los Goya. El miércoles 16, la Copa; el jueves 17, "
          "las canciones del Benidorm Fest. El viernes 18 voy al cine: «Dune: Parte tres». "
          "El sábado 19, los Forqué y el Barça–Real Sociedad. El domingo 20, el Deportivo–Real Madrid. "
          "El martes 22, El Gordo: he comprado un décimo por veinte euros y lo guardo en el bolsillo "
          "para la suerte. La investidura se negocia en diciembre y las Cortes se constituyen el 23. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 100
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú. El texto modelo tiene 99 palabras.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　Respostas e notas — por página, procure o número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Uma nota por questão　✓ marca a redação", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
