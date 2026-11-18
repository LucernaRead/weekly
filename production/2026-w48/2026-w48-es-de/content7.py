# -*- coding: utf-8 -*-
# W48 ES core (VOL.5) — P7 language focus. Fresh text; golden sentences verbatim from P1–P6.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LENGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LENGUA　SPRACHE", "La Lucerna", "Sprachfokus　Tres niveles, tres herramientas　Drei Stufen, drei Werkzeuge")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　EL FUTURO", 24)
a.para("Para hablar del futuro, dos formas: «ir a + infinitivo» y el futuro simple. «Voy a votar el domingo» es un plan que ya tengo; «Votaré el domingo» es el futuro, sin más. Para el calendario, el futuro simple: «España votará el domingo 29».", 21.5)
a.para("Y ojo con la fecha: «el domingo 29 de noviembre», con el mes en minúscula y el 1 como «el uno».", 21.5)
a.bridge("Die Zukunft: voy a votar (ein Plan) / votaré (Futur); Monate schreibt man klein.")
a.ex("A2", "Sätze vervollständigen", "Voy", "ir a + votar (mein Plan)",
     "___ a votar el domingo.", instr="Ausfüllen", size=20.5, gap=10)
a.ex("A2", "Sätze vervollständigen", "votará", "Futur: votar → votará",
     "España ___ el domingo 29.", instr="Ausfüllen", size=20.5, gap=10)
a.ex("A2", "Sätze vervollständigen", "encenderé", "Futur: encender → encenderé",
     "El domingo, yo ___ la primera vela.", instr="Ausfüllen", size=20.5, gap=10)
a.ex("A2", "Multiple Choice", "B", "Die 1. Person Futur von votar ist votaré",
     "¿Cómo se dice el futuro de «votar» para «yo»? A. Voto · B. Votaré · C. Votaba", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　EL CONDICIONAL", 24)
b.para("El condicional dice lo que harías: «votaría», «compraría», «miraría». «¿Qué harías el domingo 29?» — «Yo votaría por la mañana y vería el fútbol por la tarde». Y para pedir con cortesía: «¿Me podría decir dónde voto?»", 21.5)
b.para("El condicional se forma con el infinitivo + -ía, -ías, -ía, -íamos, -íais, -ían: votar → votaría, comprar → compraría, ver → vería.", 21.5)
b.bridge("Der Konditional sagt, was du tun würdest: votaría, compraría; auch für höfliche Bitten.")
b.ex("B1", "Sätze vervollständigen", "votaría", "Konditional: votar → votaría",
     "Yo ___ por la mañana. (votar)", instr="Ausfüllen", size=20.5, gap=10)
b.ex("B1", "Sätze vervollständigen", "comprarías", "Konditional: comprar → comprarías",
     "Tú ___ con cabeza. (comprar)", instr="Ausfüllen", size=20.5, gap=10)
b.ex("B1", "Sätze vervollständigen", "veríamos", "Konditional: ver → veríamos",
     "Nosotros ___ el debate entero. (ver)", instr="Ausfüllen", size=20.5, gap=10)
b.ex("B1", "Multiple Choice", "B", "Die 1. Person Konditional von votar ist votaría",
     "¿Qué forma es el condicional de «votar» para «yo»? A. Votaré · B. Votaría · C. Votaba", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　EL SUBJUNTIVO", 24)
c.para("Después de «cuando» con futuro, va el subjuntivo: «Cuando se sepa el resultado, lo leeremos». Y después de «no creo que», también: «No creo que el resultado sea claro esta noche». Pero «creo que» afirma y va con indicativo: creo que es.", 21.5)
c.para("Es la gramática de la página 6: opinar sobre el resultado sin afirmar más de lo que sabemos.", 21.5)
c.bridge("Nach cuando mit Zukunft steht der Konjunktiv; nach no creo que auch; nach creo que der Indikativ.")
c.ex("B2", "Sätze vervollständigen", "sepa", "cuando + Konjunktiv: sepa",
     "Cuando se ___ el resultado, lo leeremos. (saber)", instr="Ausfüllen", size=20.5, gap=10)
c.ex("B2", "Sätze vervollständigen", "sea", "no creo que + Konjunktiv: sea",
     "No creo que la noche ___ tranquila. (ser)", instr="Ausfüllen", size=20.5, gap=10)
c.ex("B2", "Sätze vervollständigen", "es", "creo que + Indikativ: es",
     "Creo que el escrutinio ___ largo. (ser)", instr="Ausfüllen", size=20.5, gap=10)
c.ex("B2", "Multiple Choice", "B", "cuando + Futur mit Konjunktiv: sepa",
     "«Cuando ___ el resultado...» A. se sabe · B. se sepa · C. saber", size=20.5, gap=10)
c.end_report()

# ---- col 3: manuscript image + errores + palabra + lectores ----
bx = COLX[3]
image(p, "book_hours.jpg", bx, 200, CW, 120)
cy3 = caption(p, bx, 320, CW, "Un libro de horas medieval: letras decoradas que abrían la oración.",
              "Manuscrito medieval — dominio público")
errs = [
    ("«Mañana voy votar.»", "→ «Voy a votar.» Falta la a.", "ir a + Infinitiv: das a darf nicht fehlen."),
    ("«Si votaré, iré.»", "→ «Si voto, iré.» Si + presente.", "Nach si steht das Präsens, nicht das Futur."),
    ("«Habrán muchos votantes.»", "→ «Habrá muchos votantes.» Haber es singular.", "haber ist unpersönlich, immer Singular."),
    ("«No creo que el resultado es claro.»", "→ «No creo que el resultado sea claro.»", "Nach no creo que: Konjunktiv (sea)."),
]
ey0 = cy3 + 24
_sim = 216 + 44
for _w, _r, _n in errs:
    _sim += 17 + len(wrap(_w, "serif", True, 21.5, CW - 44)) * 21.5 * 1.36 \
          + 17 + len(wrap(_r, "serif", False, 20.5, CW - 44)) * 20.5 * 1.36 \
          + 16 + len(wrap(_n, "sans", False, 19.5, CW - 44)) * 19.5 * 1.36 + 4
eh = _sim - 200 + 12
p.rect(bx, ey0, CW, eh, fill=BOX)
yy3 = ey0 + 16
p.text(bx + 22, yy3 + 26, "ERRORES TÍPICOS　Fehler", 23, "sans", True, OLIVE)
yy3 += 44
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 17, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 17, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 16, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 4
wy = ey0 + eh + 16
wt = "« el escrutinio » es el recuento de los votos: el domingo 29, después de las 20:00, se abren las urnas y se cuentan las papeletas."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("escrutinio = Stimmenauszählung: Am 29. um 20:00 Uhr werden die Urnen geöffnet und die Stimmen gezählt.", "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PALABRA　Wort der Woche", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "escrutinio = Stimmenauszählung: Am 29. um 20:00 Uhr werden die Urnen geöffnet und die Stimmen gezählt.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 16
lt = "«¡Hola! Soy Diego, estudio español en Shanghái. El domingo 29 voto por primera vez, por correo: ya envié mi sobre. Y el viernes 27, Black Friday con cabeza: solo compro un libro. ¡Gracias por el periódico!» — Diego （ejemplo, escrito por la redacción）"
ld = "Nota de la redacción: sin cartas reales ni mejores textos al cierre, publicamos este ejemplo; la promesa pasa al VOL.6."
ldcn = "Keine echten Leserbriefe bis zum Redaktionsschluss; ein Beispielbrief. Das Versprechen gilt für VOL.6. Schreiben Sie uns!"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20, CW - 44)) * 29 + 10 + len(wrap(ldcn, "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DE LOS LECTORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, ldcn, 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases de la semana (verbatim from this issue) ----
fy = ly + lh + 20
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DE LA SEMANA　SÄTZE DER WOCHE (WÖRTLICH AUS DIESER AUSGABE)", 27, "sans", True, OLIVE)
quotes = [
    ("«La campaña electoral termina el viernes 27 de noviembre, a las 24:00.»", "Wahlkampf endet Freitag, 27. November, um Mitternacht.", "Página 1"),
    ("«Están llamados a votar 38.728.356 electores: 35.958.711 residen en España y 2.769.645 en el extranjero.»", "38,73 Mio. Wähler sind aufgerufen: 35,96 Mio. in Spanien, 2,77 Mio. im Ausland.", "Página 1"),
    ("«El miércoles 25 es un día clave para el voto por correo: es el último día para enviar el sobre en Correos.»", "Mittwoch, 25.: Schlüsseltag für die Briefwahl — letzter Tag, den Umschlag abzugeben.", "Página 2"),
    ("«El domingo 29 de noviembre empieza el Adviento: cuatro domingos de espera antes de la Navidad.»", "Der Advent beginnt am Sonntag, 29. November: vier Sonntage des Wartens.", "Página 3"),
    ("«La corona de Adviento es un círculo de ramas verdes con cuatro velas: tres moradas y una rosada.»", "Der Adventskranz ist ein Ring aus grünen Zweigen, vier Kerzen: drei lila, eine rosa.", "Página 3"),
    ("«La jornada 5 de la Champions se juega el martes 24 y el miércoles 25 de noviembre.»", "Champions-League-Spieltag 5: Dienstag, 24., und Mittwoch, 25. November.", "Página 4"),
    ("«El viernes 27 de noviembre es el Black Friday: las tiendas y las webs bajan los precios por un día.»", "Freitag, 27. November, ist Black Friday: Geschäfte und Websites senken die Preise.", "Página 5"),
    ("«El domingo 29, a las 20:00, cierran los colegios electorales.»", "Am Sonntag, 29. November, schließen die Wahllokale um 20:00 Uhr.", "Página 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 60 + (i % 4) * 108
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- próxima semana ----
py = fy + 60 + 3 * 108 + 95 + 20
p.rect(MX, py, RIGHT - MX, 96, fill=CLOTH)
p.text(MX + 28, py + 40, "LA PRÓXIMA SEMANA　Nächste Woche (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 76, "Los resultados del 29-N, tus cartas y los mejores textos de la página 8. Además: la Navidad se acerca y la Liga sigue. ¡Hasta el lunes!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lengua.svg")
print("P7 saved, exercises so far:", len(REG))
