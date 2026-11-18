# -*- coding: utf-8 -*-
# W48 ES core (VOL.5) — fresh text, week 23–29 Nov 2026. Structure/counts mirror W47.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PORTADA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 5　QUINTA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "CADA SEMANA EN ESPAÑOL　JEDE WOCHE　SPANISCH, WIE SPANIEN ES LIEST", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DEL 23 AL 29 DE NOVIEMBRE DE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SPANISCHE WOCHENZEITUNG　VOL.5　EL 29-N　LA CHAMPIONS　EL ADVIENTO", 36, "serif", True, OLIVE, anchor="middle", spacing=4)
p.text(975, 372, "EL PERIÓDICO SEMANAL PARA APRENDER — LA VIDA REAL, EN ESPAÑOL, DESDE ESPAÑA", 16, "sans", False, GREY, anchor="middle")
p.text(975, 614, "SPANISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "¡ESPAÑA VOTA EL DOMINGO!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "El 29-N: la última semana de campaña, el silencio y las urnas.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "WAHLWOCHE　AM SONNTAG, 29., WIRD GEWÄHLT", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "TITELTHEMA　SEITEN 2 UND 6", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "LA NOTICIA　SCHLAGZEILE", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "El domingo 29, España vota", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "De la redacción de La Lucerna　Nivel de lectura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("La campaña electoral termina el viernes 27 de noviembre, a las 24:00. El sábado 28 es la jornada de reflexión: un día de silencio, sin propaganda ni actos de campaña. El domingo 29, España vota en elecciones generales, de 9:00 a 20:00.")
f.para("Están llamados a votar 38.728.356 electores: 35.958.711 residen en España y 2.769.645 en el extranjero. Se eligen 350 diputados y los senadores. Las nuevas Cortes se constituyen el 23 de diciembre.")
f.para("El lunes 23, la tele manda: RTVE emite a las 22:00 el debate de los ocho portavoces, con Xabier Fortes. Atresmedia propone su debate a cuatro para ese mismo lunes, sin el PSOE confirmado: propuesto no es cerrado (página 6).")
f.para("¿Y el que vota por correo? Tiene que enviar su voto hasta el miércoles 25, en Correos. La documentación llegó a casa desde el lunes 9 (página 5).")
f.para("Y esta semana también manda el fútbol: el martes 24 y el miércoles 25, la jornada 5 de la Champions, y el viernes 27, el Black Friday y la jornada 14 de Liga (páginas 4 y 5).")
f.para("Y el domingo 29, además de votar, empieza el Adviento: se enciende la primera vela, la morada de la esperanza (página 3).")
f.bridge("Hinweis · la campaña electoral der Wahlkampf · la jornada de reflexión der Tag der Besinnung · el escrutinio die Stimmenauszählung · el voto por correo die Briefwahl · el Adviento der Advent.")
f.box("LA SEMANA EN CIFRAS　Zahlen", [
    ("29 — domingo, día de las elecciones generales, de 9:00 a 20:00 (Sonntag, 29.: Parlamentswahl, 9:00 bis 20:00 Uhr)", "serif", False, INK, 20.5, 1.35),
    ("38.728.356 — electores llamados a votar en el 29-N (etwa 38,73 Millionen Wählerinnen und Wähler)", "serif", False, INK, 20.5, 1.35),
    ("350 — diputados se eligen en el Congreso; la mayoría absoluta es 176 (350 Sitze im Kongress; die absolute Mehrheit liegt bei 176)", "serif", False, INK, 20.5, 1.35),
])
f.head("AHORA TÚ　DU BIST DRAN", 25)
f.ex("A2", "Sätze vervollständigen", "29", "Die Wahl ist am Sonntag, 29. November",
     "España vota en elecciones generales el domingo ___ de noviembre.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "27", "Wahlkampf endet Freitag, 27. November, um Mitternacht",
     "La campaña electoral termina el viernes ___ de noviembre.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "25", "Briefwahl bis zum 25. abschicken",
     "El voto por correo se envía hasta el miércoles ___ de noviembre.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "24", "Spieltag 5 beginnt Dienstag, 24. November",
     "La jornada 5 de la Champions empieza el martes ___ de noviembre.", size=20.5)
f.ex("B1", "Sätze vervollständigen", "350", "Der Kongress hat 350 Sitze",
     "El Congreso tiene ___ diputados.", size=20.5)
f.ex("B1", "Sätze vervollständigen", "176", "Die absolute Mehrheit liegt bei 176 Sitzen",
     "La mayoría absoluta son ___ escaños.", size=20.5)
f.end_report()

# ---- claves de la semana (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 720, fill=BOX)
p.text(gx + 22, gy + 40, "CINCO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "CLAVES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Fünf Themen　Para entender la semana", 19, "sans", False, GREY)
gt = [
    ("El voto del domingo 29", 250),
    ("El silencio del sábado 28", 226),
    ("Los debates del lunes 23", 196),
    ("La Champions, 24 y 25", 158),
    ("El Black Friday, viernes 27", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "Cinco claves, sin números", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "inventados: todo está explicado", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 68, "en esta edición.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 102, "Fünf Themen, keine erfundenen Zahlen.", 19, "sans", False, GREY)

# ---- sommaire (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "EN ESTA EDICIÓN　INHALT", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "La semana, día a día", "A2"),
    ("Pág. 3", "Adviento y Navidad", "A2→B1"),
    ("Pág. 4", "La Champions y la Liga", "B1"),
    ("Pág. 5", "Black Friday con cabeza", "B1"),
    ("Pág. 6", "Leer el resultado", "B2"),
    ("Pág. 7", "El futuro y el voto", "A2→B2"),
    ("Pág. 8", "Ejercicios y respuestas", "todos"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- word of the week (col 3) ----
my = 1652
p.text(gx, my + 24, "LA PALABRA DE LA SEMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« el escrutinio »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "el recuento de los votos después de cerrar las urnas.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "„Stimmenauszählung“: Auszählung ab 20 Uhr.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
p.rect(ix, iy, iw, 320, fill=BOX)
illus_voto(p, ix + 240, iy + 30, s=1.7)
caption(p, ix, iy + 320, iw,
        "La urna y el sobre: votar por correo o en persona, el 29 de noviembre España decide. En la página 5, cómo enviar el voto por correo hasta el miércoles 25, y en la página 6, cómo se cuentan los votos. (Ilustración de la redacción, no una fotografía)",
        "Ilustración: La Lucerna")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-otono")
f2.head("UNA SEMANA, TRES CITAS", 23)
f2.para("El lunes, los debates en la tele; el viernes, el Black Friday en las tiendas; y el domingo, las urnas. Esta semana España decide, compra y mira al fútbol a la vez.", 22.5)
f2.para("Nuestro consejo para esta semana: lee el programa antes de votar, no solo el titular. En la página 6 te enseñamos cómo se cuentan los votos.", 22.5)
f2.end_report()
# col 3 BREVES
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "BREVES　KURZNACHRICHTEN", 24, "sans", True, OLIVE)
brefs = [
    ("EL DEBATE", "El lunes 23, debate de portavoces en RTVE, 22:00. (Página 6)"),
    ("LA CHAMPIONS", "Martes 24: Real Madrid–PSV, 21:00. (Página 4)"),
    ("EL BLACK FRIDAY", "El viernes 27, ofertas en las tiendas y en internet. (Página 5)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÁMPAGO　BLITZQUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lies die Titelseite und wähle richtig　Antworten auf Seite 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Multiple Choice", "C", "Die Wahl ist am 29. November",
      "Las elecciones generales son el... A. 23 de noviembre · B. 27 de noviembre · C. 29 de noviembre", size=21)
qf.ex("A2", "Multiple Choice", "B", "Der Wahlkampf dauert 15 Tage",
      "La campaña electoral dura... A. una semana · B. 15 días · C. un mes", size=21)
qf.ex("A2", "Multiple Choice", "A", "Briefwahl bis zum 25. abschicken",
      "El voto por correo se envía hasta el... A. miércoles 25 · B. lunes 23 · C. domingo 29", size=21)
qf.ex("A2", "Multiple Choice", "B", "Der Advent beginnt am Sonntag, 29. November",
      "El Adviento empieza el... A. viernes 27 · B. domingo 29 · C. lunes 23", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-portada.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA　Leben", "La Lucerna", "NIVEL A2　La semana, día a día　Die Woche, Tag für Tag")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("La semana, día a día: del lunes 23 al domingo 29", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2")
f.para("El lunes 23 de noviembre empieza la última semana de campaña: los partidos cierran sus actos, la tele emite los debates y los votantes leen los programas.")
f.para("El lunes es también el día de los debates: RTVE emite a las 22:00 el debate de los ocho portavoces, con Xabier Fortes. Atresmedia propone su debate a cuatro para ese mismo día, pero el PSOE no lo ha confirmado: propuesto no es cerrado (página 6).")
f.para("El miércoles 25 es un día clave para el voto por correo: es el último día para enviar el sobre en Correos. Quien no lo envíe a tiempo, tendrá que votar en persona el domingo (página 5).")
f.para("Y el viernes 27, dos citas a la vez: termina la campaña a las 24:00 y empieza el Black Friday, con ofertas en las tiendas y en internet. El sábado 28, silencio: jornada de reflexión. Y el domingo 29, España vota — y empieza el Adviento (página 3).")
f.box("EL CALENDARIO　DIE WOCHE", [
    ("Lunes 23 — debates en la tele: RTVE, 22:00, ocho portavoces (Montag: Fernsehdebatten, die Debatte der acht Sprecher bei RTVE um 22:00 Uhr)", "serif", False, INK, 21, 1.36),
    ("Martes 24 — empieza la Champions, jornada 5; no se publican encuestas (Dienstag: Champions League, Spieltag 5; keine Umfragen mehr)", "serif", False, INK, 21, 1.36),
    ("Miércoles 25 — último día para enviar el voto por correo; Sabah–Barça, 18:45 (Mittwoch: letzter Tag für die Briefwahl; Barça auswärts)", "serif", False, INK, 21, 1.36),
    ("Jueves 26 — Está previsto un debate a cuatro de la Academia (sin confirmar) (Donnerstag: die Viererdebatte der Fernsehakademie ist geplant)", "serif", False, INK, 21, 1.36),
    ("Viernes 27 — termina la campaña, 24:00; Black Friday (Freitag: der Wahlkampf endet; Black Friday)", "serif", False, INK, 21, 1.36),
    ("Sábado 28 — jornada de reflexión: silencio, sin propaganda (Samstag: Tag der Besinnung, kein Wahlkampf)", "serif", False, INK, 21, 1.36),
    ("Domingo 29 — España vota, 9:00–20:00; primer domingo de Adviento (Sonntag: Parlamentswahl; erster Adventssonntag)", "serif", False, INK, 21, 1.36),
])
f.head("DECIR EL FUTURO", 25)
f.para("Para hablar del futuro, dos formas: «ir a + infinitivo» (voy a votar) y el futuro simple (votaré). «Voy a votar el domingo» es un plan; «España votará el domingo» es un hecho del calendario. Y para la hora: «a las 21:00», nunca «en las 21:00».", 23)
f.gloss("el escrutinio die Stimmenauszählung · la urna die Wahlurne · la papeleta der Stimmzettel · el debate die Debatte.")
f.end_report()

# col 3: facts + ¿Y tú? (sequential, measured)
ix = COLX[3]
facts = ["Del martes 24 al sábado 28 no se publican encuestas: así lo manda la ley.",
         "El voto por correo se envía hasta el miércoles 25: en Correos.",
         "El domingo 29 empieza el Adviento: se enciende la primera vela morada."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "¿SABÍAS QUE…?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Votarías en persona o por correo? ¿Qué harías el viernes 27: compras del Black Friday o fútbol? Escribe dos frases en español y envíalas a la redacción: las mejores salen en la página 7, «Cartas de los lectores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Würdest du per Briefwahl oder persönlich wählen? Was machst du am Freitag, 27. November: Black-Friday-Einkäufe oder Fußball? Schreib zwei Sätze auf Spanisch und schick sie an die Redaktion.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　UND DU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Würdest du per Briefwahl oder persönlich wählen? Was machst du am Freitag, 27. November: Black-Friday-Einkäufe oder Fußball? Schreib zwei Sätze auf Spanisch und schick sie an die Redaktion.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- Decir la hora wide box ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "LOS DÍAS DE LA SEMANA　SO SAGT MAN DAS DATUM", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "lunes 23 – domingo 29 de noviembre　Montag, 23., bis Sonntag, 29. November", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for d, t in [
    ("lunes 23", "el lunes 23 — debates en la tele"),
    ("martes 24", "el martes 24 — Champions y silencio de encuestas"),
    ("miércoles 25", "el miércoles 25 — último día del voto por correo"),
    ("jueves 26", "el jueves 26 — debate a cuatro de la Academia (sin confirmar)"),
]:
    p.text(lx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(lx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
ly = dy + 58
rx = MX + 910
for d, t in [
    ("viernes 27", "el viernes 27 — termina la campaña; Black Friday"),
    ("sábado 28", "el sábado 28 — jornada de reflexión"),
    ("domingo 29", "el domingo 29 — España vota, 9:00–20:00"),
]:
    p.text(rx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(rx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
p.para(lx, dy + 226, "Ojo: para el futuro, «voy a votar» es un plan y «votaré» es el futuro simple — y el partido se juega «a las 21:00», con la preposición a.", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen zu Seite 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　LAS FECHAS", 25)
e.bridge("Ergänze die Sätze mit der richtigen Datumsform.")
e.ex("A2", "Sätze vervollständigen", "23", "Die Fernsehdebatten, Montag, 23. November",
     "Los debates en la tele son el lunes ___ de noviembre.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "25", "Briefwahl bis zum 25. abschicken",
     "El voto por correo se envía hasta el miércoles ___ de noviembre.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "29", "Die Wahl ist am 29. November",
     "Las elecciones generales son el ___ de noviembre.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "27", "Der Wahlkampf endet am 27. November; Black Friday",
     "La campaña electoral termina el viernes ___ de noviembre.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "noviembre", "Monate klein",
     "El lunes 23 de ___ hay debates en la tele.", instr="Ausfüllen", size=20, gap=8)
e.head("B　EL FUTURO", 25)
e.bridge("Ergänze mit ir a + Infinitiv oder dem Futur.")
e.ex("A2", "Sätze vervollständigen", "voy a votar", "ir a + votar (mein Plan)",
     "El domingo, yo ___ en las elecciones.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "votará", "Futur: votar → votará",
     "España ___ el domingo 29. (votar)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "terminará", "Futur: terminar → terminará",
     "La campaña ___ el viernes 27. (terminar)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "encenderemos", "Futur: encender → encenderemos",
     "El domingo 29, nosotros ___ la primera vela. (encender)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "comprarás", "Futur: comprar → comprarás",
     "El viernes 27, tú ___ con cabeza. (comprar)", instr="Ausfüllen", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("Lies den Artikel und wähle die Antwort.")
e.ex("A2", "Multiple Choice", "B", "Die Fernsehdebatten, Montag, 23. November",
     "Los debates en la tele son... A. el viernes 27 · B. el lunes 23 · C. el domingo 29", size=20, gap=8)
e.ex("A2", "Multiple Choice", "A", "Briefwahl bis zum 25. abschicken",
     "El voto por correo se envía hasta... A. el miércoles 25 · B. el lunes 23 · C. el domingo 29", size=20, gap=8)
e.ex("A2", "Multiple Choice", "C", "Tag der Besinnung, Samstag, 28. November",
     "La jornada de reflexión es el... A. viernes 27 · B. domingo 29 · C. sábado 28", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Keine Umfragen vom 24. bis 28. November",
     "Del 24 al 28 de noviembre no se publican... A. debates · B. encuestas · C. partidos", size=20, gap=8)
e.head("D　LAS PALABRAS", 25)
e.match_set("A2", "Wörter zuordnen",
            ["el escrutinio", "la urna", "la papeleta", "el debate"],
            ["una discusión pública con turnos",
             "el papel con el nombre del partido",
             "el recuento de los votos",
             "la caja donde van los votos"],
            ["c", "d", "b", "a"],
            ["escrutinio = Stimmenauszählung c", "urna = Wahlurne d", "papeleta = Stimmzettel b", "debate = Debatte a"],
            instr="Zuordnen")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
