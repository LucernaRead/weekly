# -*- coding: utf-8 -*-
# W49 ES core (VOL.6) — P7 language focus. Fresh text; golden sentences verbatim from P1–P6.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LENGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LENGUA　Sprache", "La Lucerna", "Sprachfokus　Tres niveles, tres herramientas　Drei Stufen, drei Werkzeuge")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　EL PRETÉRITO PERFECTO", 24)
a.para("Para hablar de esta semana, el pretérito perfecto: «he + participio». «He votado el domingo» — ya pasó, pero es esta semana. «He visto las luces de Madrid» y «he comprado un libro en el Cyber Monday».", 21.5)
a.para("El participio: votar → votado, ver → visto, comprar → comprado, encender → encendido. Y ojo: «he» nunca va con infinitivo: «he votar» está mal.", 21.5)
a.bridge("Perfekt: he + Partizip (he votado); nach he nie der Infinitiv.")
a.ex("A2", "Sätze vervollständigen", "He votado", "he + votado (ich habe gewählt)",
     "___ el domingo 29. (votar)", instr="Ausfüllen", size=20.5, gap=10)
a.ex("A2", "Sätze vervollständigen", "has visto", "has + visto (du hast gesehen)",
     "¿Tú ___ las luces de Madrid? (ver)", instr="Ausfüllen", size=20.5, gap=10)
a.ex("A2", "Sätze vervollständigen", "hemos comprado", "hemos + comprado (wir haben gekauft)",
     "Nosotros ___ un libro por internet. (comprar)", instr="Ausfüllen", size=20.5, gap=10)
a.ex("A2", "Multiple Choice", "B", "Partizip von ver: unregelmäßig visto",
     "¿Cuál es el participio de «ver»? A. Verado · B. Visto · C. Vido", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　DOS PASADOS", 24)
b.para("Para contar la semana, dos pasados: el imperfecto dice cómo era — «votaba por la mañana» — y el indefinido dice qué pasó — «voté el domingo 29». «Mientras votaba, sonaba el móvil» es el fondo; «voté y me fui» es la acción.", 21.5)
b.para("El indefinido: votar → voté, ver → vi, comprar → compré. El imperfecto: votar → votaba, ver → veía, comprar → compraba.", 21.5)
b.bridge("Imperfecto = Hintergrund (votaba), Indefinido = Handlung (voté).")
b.ex("B1", "Sätze vervollständigen", "voté", "Indefinido: votar → voté",
     "Yo ___ el domingo 29 por la mañana. (votar)", instr="Ausfüllen", size=20.5, gap=10)
b.ex("B1", "Sätze vervollständigen", "votaba", "Imperfecto: votar → votaba",
     "Mientras yo ___, sonaba el móvil. (votar)", instr="Ausfüllen", size=20.5, gap=10)
b.ex("B1", "Sätze vervollständigen", "compré", "Indefinido: comprar → compré",
     "El lunes 30, yo ___ un libro. (comprar)", instr="Ausfüllen", size=20.5, gap=10)
b.ex("B1", "Multiple Choice", "B", "votaba: Imperfecto, Hintergrund",
     "«Mientras votaba...» — «votaba» es... A. indefinido · B. imperfecto · C. futuro", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　EL SUBJUNTIVO", 24)
c.para("Después de «cuando» con futuro, va el subjuntivo: «Cuando se sepa el resultado, lo leeremos». Y después de «es posible que» y «ojalá que», también: «Es posible que el resultado sea ajustado» y «Ojalá que haya mayoría».", 21.5)
c.para("Es la gramática de la página 6: opinar sobre el resultado sin afirmar más de lo que sabemos. Pero «creo que» afirma y va con indicativo: creo que es.", 21.5)
c.bridge("cuando + Zukunft: Subjuntivo; es posible que / ojalá que: Subjuntivo; creo que: Indikativ.")
c.ex("B2", "Sätze vervollständigen", "sepa", "cuando + Subjuntivo sepa",
     "Cuando se ___ el resultado, lo leeremos. (saber)", instr="Ausfüllen", size=20.5, gap=10)
c.ex("B2", "Sätze vervollständigen", "sea", "es posible que + Subjuntivo sea",
     "Es posible que la noche ___ larga. (ser)", instr="Ausfüllen", size=20.5, gap=10)
c.ex("B2", "Sätze vervollständigen", "haya", "ojalá que + Subjuntivo haya",
     "Ojalá que ___ mayoría absoluta. (haber)", instr="Ausfüllen", size=20.5, gap=10)
c.ex("B2", "Multiple Choice", "B", "cuando + Zukunft: Subjuntivo sepa",
     "«Cuando ___ el resultado...» A. se sabe · B. se sepa · C. saber", size=20.5, gap=10)
c.end_report()

# ---- col 3: manuscript image + errores + palabra + lectores ----
bx = COLX[3]
image(p, "book_hours.jpg", bx, 200, CW, 120)
cy3 = caption(p, bx, 320, CW, "Un libro de horas medieval: letras decoradas que abrían la oración.",
              "Manuscrito medieval — dominio público")
errs = [
    ("«He votar el domingo.»", "→ «He votado el domingo.»", "Nach he steht das Partizip."),
    ("«La puente es larga.»", "→ «El puente es largo.»", "puente ist maskulin."),
    ("«En diciembre 6 es festivo.»", "→ «El 6 de diciembre es festivo.»", "Datum: el 6 de diciembre."),
    ("«Cuando se sabrá el resultado.»", "→ «Cuando se sepa el resultado.»", "cuando + Zukunft: Subjuntivo."),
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
# F-02 fix (2026-12-23, proof-es-de): whole line at 23 pt measured 427.1 px
# > 400.5 px from text x to box right edge (subtitle ran off the box).
# Spanish title stays 23 pt; German subtitle shrinks to 18.5 pt, whole line
# measures 387.5 px, fully inside the box with ~13 px right margin.
p.text(bx + 22, yy3 + 26, "ERRORES TÍPICOS", 23, "sans", True, OLIVE)
p.text(bx + 22 + text_w("ERRORES TÍPICOS", "sans", True, 23), yy3 + 26,
       "　Typische Fehler", 18.5, "sans", True, OLIVE)
yy3 += 44
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 17, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 17, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 16, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 4
wy = ey0 + eh + 16
wt = "« el escrutinio general » es el recuento oficial de los votos: del 4 al 7 de diciembre, provincia a provincia."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("escrutinio general = amtliche Auszählung (4.–7. Dez.)", "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PALABRA　Wort der Woche", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "escrutinio general = amtliche Auszählung (4.–7. Dez.)", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 16
lt = "«¡Hola! Soy Marta, estudio español en Pekín. He comprado un libro en el Cyber Monday. El domingo 6 veré el Athletic–Real Madrid. ¡Gracias por el periódico!» — Marta （ejemplo, escrito por la redacción）"
ld = "Nota de la redacción: sin cartas reales ni textos de la página 8 al cierre, publicamos este ejemplo; ambas promesas pasan al VOL.7."
ldcn = "Hinweis: Keine echten Briefe, keine Seite-8-Texte — Beispiel gedruckt, beide Versprechen auf VOL.7."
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
p.text(MX, fy + 24, "FRASES DE LA SEMANA　Sätze der Woche (wörtlich aus dieser Ausgabe)", 27, "sans", True, OLIVE)
quotes = [
    ("«Estaban llamados a votar 38.728.356 electores: 35.958.711 residen en España y 2.769.645 en el extranjero.»", "38,7 Mio. Berechtigte: 35,96 Mio. in Spanien, 2,77 Mio. Ausland.", "Página 1"),
    ("«Las nuevas Cortes se constituyen el 23 de diciembre.»", "Neues Parlament: 23. Dezember.", "Página 1"),
    ("«El lunes 30 de noviembre es el Cyber Monday: el lunes de las ofertas en internet, para cerrar la semana del Black Friday.»", "Mo., 30. Nov.: Cyber Monday, Online-Angebote nach Black Friday.", "Página 2"),
    ("«El domingo 6 es el Día de la Constitución: en 1978, los españoles votaron la Constitución que todavía nos rige.»", "So., 6. Dez.: Verfassungstag (Verfassung von 1978, bis heute gültig).", "Página 2"),
    ("«Es la segunda vez: la primera fue el 10 de mayo de 2021.»", "Zweites Mal; erstes: 10. Mai 2021.", "Página 3"),
    ("«La jornada 15 de Liga se juega del viernes 4 al lunes 7 de diciembre.»", "15. Spieltag: Fr., 4., bis Mo., 7. Dezember.", "Página 4"),
    ("«Diciembre es mes de exámenes y los estudiantes ya están en modo estudio.»", "Dezember: Prüfungszeit, Studierende im Lernmodus.", "Página 5"),
    ("«Una encuesta no es un resultado.»", "Eine Umfrage ist kein Ergebnis.", "Página 6"),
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
p.text(MX + 28, py + 40, "LA PRÓXIMA SEMANA　Nächste Woche (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 76, "El resultado oficial del 29-N, la Navidad en las calles, tus cartas y los mejores textos de la página 8. Además: la Champions sigue y el Gordo se acerca. ¡Hasta el lunes!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lengua.svg")
print("P7 saved, exercises so far:", len(REG))
