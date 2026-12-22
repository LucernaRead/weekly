# -*- coding: utf-8 -*-
# W53 ES core (VOL.10) — P8: 38 exercises + registry-generated answers.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　Exercícios e respostas", "La Lucerna", "Página 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Completar o texto", "A", "segunda-feira, dia das brincadeiras",
     "El lunes 28, España ___ bromas. (A. gasta · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "B", "doze uvas",
     "El jueves comemos doce ___. (A. campanas · B. uvas)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "a Porta Santa abre na quinta-feira",
     "La Puerta Santa ___ el jueves. (A. se abre · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "a Liga volta no sábado",
     "La Liga ___ el sábado 2. (A. vuelve · B. canta)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "o salário mínimo sobe",
     "El salario mínimo ___ a 1.286 euros. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "escrever três resoluções",
     "Mucha gente ___ tres propósitos. (A. escribe · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "quinta-feira à noite, jantar com a família",
     "El jueves ___ en casa con la familia. (A. cenamos · B. cantamos números)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "B", "o cortejo de 5 de janeiro",
     "La cabalgata ___ el 5 de enero. (A. duerme · B. sale)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Múltipla escolha", "A", "Nochevieja, quinta-feira, 31 de dezembro",
     "Nochevieja es el... A. jueves 31 · B. lunes 28 · C. viernes 1", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "B", "a Porta Santa abre às 11:30",
     "La Puerta Santa se abre a las... A. 9:00 · B. 11:30 · C. 21:00", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "C", "Inocentes, segunda-feira, 28 de dezembro",
     "Los Inocentes son el... A. jueves 31 · B. sábado 2 · C. lunes 28", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "A", "a Vallecana tem 10 quilómetros",
     "La San Silvestre Vallecana es de... A. 10 kilómetros · B. 42 kilómetros · C. 7 kilómetros", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "C", "salário mínimo: 1.286 euros",
     "El salario mínimo es de... A. 1.221 euros · B. 20 euros · C. 1.286 euros", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "A", "El Niño: 20 euros por bilhete",
     "El décimo del Niño cuesta... A. 20 euros · B. 31 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Múltipla escolha", "B", "pensões +3,5%",
     "Las pensiones suben un... A. 5,3 % · B. 3,5 % · C. 4,0 %", size=15.5, gap=1)
f.ex("B1", "Múltipla escolha", "A", "o dérbi de Barcelona é sábado às 21:00",
     "El Espanyol–Barcelona es el sábado a las... A. 21:00 · B. 14:00 · C. 16:15", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Santiago: el jueves 31 verá la Puerta Santa y por la noche comerá doce uvas. Diego vive en Madrid: el jueves correrá la San Silvestre y el sábado verá el derbi de Barcelona en la tele. Los dos brindarán por 2027.", 16.5, lh=1.3, split=False)
f.ex("A2", "Múltipla escolha", "A", "Lucía vê a Porta Santa na quinta-feira",
     "¿Quién ve la Puerta Santa el jueves? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "B", "Diego corre na corrida de fim de ano na quinta-feira",
     "El jueves 31, Diego... A. cena en Santiago · B. corre la San Silvestre · C. duerme", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "A", "ambos brindam a 2027",
     "Los dos brindan por... A. 2027 · B. la Liga · C. las rebajas", size=15.5, gap=1)
f.ex("A2", "Múltipla escolha", "B", "o título resume duas cidades e uma passagem de ano",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un Año Nuevo» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Construir frases", "El jueves se abre la Puerta Santa.", "o tempo primeiro, o verbo em segundo",
     "el jueves / se abre / la Puerta Santa → ___", instr="Construir frases", size=15.5, gap=1)
f.ex("A2", "Construir frases", "Doce uvas, doce meses.", "expressões coordenadas",
     "doce uvas / doce meses → ___", instr="Construir frases", size=15.5, gap=1)
f.ex("B1", "Construir frases", "El sábado vuelve la Liga.", "o tempo primeiro",
     "el sábado / vuelve / la Liga → ___", instr="Construir frases", size=15.5, gap=1)
f.ex("B1", "Construir frases", "¿A qué hora suenan las campanadas?", "a palavra interrogativa no início",
     "¿ / a qué hora / suenan / las campanadas / ? → ___", instr="Construir frases", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Traduzir", "Uma uva por badalada.", "Ver o original",
     "Una uva por cada campanada. → ___", instr="Traduzir", size=15.5, gap=1)
f.ex("A2", "Traduzir", "Na quinta-feira abre a Porta Santa.", "Ver o original",
     "El jueves se abre la Puerta Santa. → ___", instr="Traduzir", size=15.5, gap=1)
f.ex("B1", "Traduzir", "El salario mínimo sube a 1.286 euros.", "salario mínimo = salário mínimo",
     "O salário mínimo sobe para 1.286 euros. → ___", instr="Traduzir", size=15.5, gap=1)
f.ex("B2", "Traduzir", "Adelantado no es definitivo.", "adelantado = estimado, provisório",
     "A estimativa não é o valor final. → ___", instr="Traduzir", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Emparelhamento",
            ["la campanada", "la inocentada", "el propósito", "la rebaja"],
            ["el descuento de enero en las tiendas",
             "cada golpe de la campana del reloj",
             "una broma del 28 de diciembre",
             "lo que quieres hacer en 2027"],
            ["b", "c", "d", "a"],
            ["campanada=badalada b", "inocentada=brincadeira c", "propósito=resolução d", "rebaja=desconto a"])
f.head("G　EN LA TIENDA", 22, OLIVE, 5)
f.ex("B1", "Completar o texto", "A", "uvas = uvas",
     "— Buenos días, quiero doce ___ para el jueves. (A. uvas · B. derbis)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "quanto custa",
     "— ¿Cuánto ___ el kilo de Aledo? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "o cortejo de 5 de janeiro",
     "— La cabalgata es el martes ___. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "¿dónde está la Puerta del Sol? Onde fica a Puerta del Sol?",
     "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)", size=15.5, gap=1)
f.ex("B1", "Completar o texto", "A", "a que horas fecha",
     "— ¿A qué hora ___ la tienda el 31? (A. cierra · B. corre)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Redação (sem resposta única); texto modelo abaixo.")
f.ex("B1", "Redação", "(pergunta aberta; texto modelo abaixo)", "texto modelo na secção H desta página",
     "«Mi Año Nuevo» o tres propósitos para 2027. Escribe 80–100 palabras.", instr="Redação", size=15.5, gap=1)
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
p.text(MX, 1302, "RESPUESTAS　Respostas — por página; procura o número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Cada resposta traz uma explicação breve em português　✓ marca o texto modelo", 19.5, "sans", False, GREY, anchor="end")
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
