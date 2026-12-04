# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()

# ---- D5-de fix (W47 fix round 3): level chips for items that Flow.ex() never
# draws one for — the cloze option lines (Q113-120), the dialogue
# (Q145-149, one shared paragraph, no option lines) and writing (Q150).
# Copied from fr core content8.py D5 helpers, with de's own sizes
# (cloze option lines are 18.5 in de, not 19.5 as in fr).
# Both helpers DRAW ONLY: they never touch REG, so numbering is unchanged.
def badge_opt(flow, level, n, opts, size=18.5, lh=1.32, gap=2):
    """One cloze option line with its own level chip: chip at the row
    head, the option-line text shifted right by 72px.
    Under the text-export stubs (no _fit/_ph: export_text.py) this only
    records the option line, exactly as the old bf.para call did."""
    body = f"{n}. {opts}"
    if not hasattr(flow, "_fit"):
        flow.p.para(flow.x, flow.y + size, body, size, "sans", False, INK, 422.5, lh)
        return flow.y
    w = flow.w - 72
    lines = wrap(body, "sans", False, size, w)
    h = size + len(lines) * size * lh
    flow._fit(h + gap)
    x, y = flow.x, flow.y
    chip(flow.p, x, y, level)
    flow.y = flow.p.para(x + 72, y + size, body, size, "sans", False, INK, w, lh) + gap
    return flow.y

def badge_strip(flow, items, size=19.5, gap=9):
    """Row(s) of level chips, one per (level, n): chip + 'N.' per item,
    packed 3 per row. For items that share one paragraph (dialogue).
    Under the text-export stubs this draws nothing (chips carry no text
    for the export; the numbers already sit in the dialogue paragraph)."""
    if not hasattr(flow, "_fit"):
        return flow.y
    widths = [60 + 6 + text_w(f"{n}.", "sans", True, size) for _lv, n in items]
    rows, cur, curw = [], [], 0.0
    for it, w in zip(items, widths):
        if cur and curw + 14 + w > flow.w:
            rows.append(cur); cur, curw = [], 0.0
        cur.append((it, w)); curw += (14 if cur else 0) + w
    if cur:
        rows.append(cur)
    h = len(rows) * 30 + (len(rows) - 1) * 4
    flow._fit(h + gap)
    x0, y0 = flow.x, flow.y
    for ri, row in enumerate(rows):
        x = x0; y = y0 + ri * 34
        for (lv, n), _w in row:
            chip(flow.p, x, y, lv)
            flow.p.text(x + 66, y + 22, f"{n}.", size, "sans", True, OLIVE)
            x += _w + 14
    flow.y = y0 + h + gap
    return flow.y
p.band("ÜBUNGEN & ANTWORTEN　Ejercicios y respuestas", "Die Lucerna", "SCHLUSSTEST　Prueba final　Alle Antworten unten auf dieser Seite　Todas las respuestas al final de esta página")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "A", "zündet … an 3.ª persona"),
    ("A2", "A", "endet 3.ª persona"),
    ("A2", "A", "backt 3.ª persona"),
    ("A2", "B", "schaut 3.ª persona"),
    ("A2", "A", "beginnt 3.ª persona"),
    ("A2", "A", "spielt 3.ª persona"),
    ("A2", "A", "wird 3.ª persona"),
    ("A2", "B", "denkt … nach 3.ª persona"),
]
cnums = [reg_ex(lv, "Texto con huecos", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　LÜCKENTEXT", 24)
bf.para(f"Lena freut sich auf die dritte Adventswoche. Am Sonntag ({cnums[0]})___ sie die dritte Kerze an. Am Samstag ({cnums[1]})___ Chanukka. Am Freitag ({cnums[2]})___ sie Lussekatter für das Luciafest. Am Dienstag ({cnums[3]})___ sie die Handball-EM im Fernsehen: Deutschland gegen die Slowakei. Am Freitag ({cnums[4]})___ die Darts-WM. Am Sonntag ({cnums[5]})___ Hoffenheim gegen Bayern. Im Januar ({cnums[6]})___ das Deutschlandticket teurer — Lena ({cnums[7]})___ über den Haushalt nach. Am Mittwoch kommt voraussichtlich Spotify Wrapped.", 19.5)
bf.bridge("Opciones:")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. zündet … an · B. zünden … an · C. zündete … an",
    "A. endet · B. enden · C. endete",
    "A. backt · B. backen · C. buk",
    "A. sehen · B. schaut · C. sah",
    "A. beginnt · B. beginnen · C. begann",
    "A. spielt · B. spielen · C. spielte",
    "A. wird · B. werden · C. wurde",
    "A. denken · B. denkt · C. dachte",
]):
    badge_opt(bf, lv, n, opts)

# ---- B. general MC ----
bf.head("B　WISSENSFRAGEN", 24)
bf.ex("B1", "Opción múltiple", "B", "13. Dezember",
      "Der dritte Advent ist am... A. 6. Dezember · B. 13. Dezember · C. 20. Dezember", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "13 de diciembre, cada año",
      "Das Luciafest ist jedes Jahr am... A. 29. November · B. 13. Dezember · C. 24. Dezember", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "C", "12. Dezember",
      "Chanukka endet am... A. 4. Dezember · B. 11. Dezember · C. 12. Dezember", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "la corona de Adviento tiene cuatro velas",
      "Wie viele Kerzen hat ein Adventskranz? A. drei · B. vier · C. 24", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "A", "27. November",
      "Der Bundestag beschloss den Haushalt 2027 am... A. 27. November · B. 23. November · C. 13. Dezember", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "impuesto sobre la electricidad para los hogares: 2,05 Cent",
      "Die Stromsteuer für Haushalte beträgt heute... A. 0,1 Cent · B. 2,05 Cent · C. 20,50 Cent", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "B", "contra Eslovaquia",
      "Deutschland spielt bei der Handball-EM am Dienstag gegen... A. Schweden · B. die Slowakei · C. Serbien", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "2. Dezember",
      "Spotify Wrapped kommt voraussichtlich am... A. 1. Dezember · B. 2. Dezember · C. 13. Dezember", size=20.5, gap=3)

# ---- C. reading ----
bf.head("C　LESEVERSTEHEN", 24)
bf.para("Familie Berger aus Stuttgart hat eine volle dritte Adventswoche. Am Sonntag, dem 13. Dezember, zündet die Familie die dritte Kerze an. Am Samstag, dem 12. Dezember, endet Chanukka. Am Dienstag, dem 8. Dezember, schaut sie die Handball-EM: Deutschland gegen die Slowakei. Am Freitag, dem 11. Dezember, beginnt die Darts-WM. Am Sonntag, dem 13. Dezember, spielt Hoffenheim gegen Bayern. Am Mittwoch, dem 2. Dezember, kommt voraussichtlich Spotify Wrapped. „Eine schöne, volle Woche“, sagt Frau Berger.", 19.5)
bf.ex("B1", "Opción múltiple", "A", "tercera vela",
      "Was zündet die Familie am Sonntag, dem 13. Dezember, an? A. die dritte Kerze · B. den Adventskalender · C. einen Weihnachtsbaum", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "12. Dezember",
      "Wann endet Chanukka? A. am 13. Dezember · B. am 12. Dezember · C. am 4. Dezember", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "Handball-EM",
      "Was schaut die Familie am Dienstag? A. Hoffenheim gegen Bayern · B. die Handball-EM · C. die Darts-WM", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "A", "„Schöne, volle Woche“",
      "Was sagt Frau Berger über die Woche? A. „Eine schöne, volle Woche.“ · B. „Eine lange Woche.“ · C. „Eine kalte Woche.“", size=20.5, gap=3)

# ---- D. sentence building ----
bf.head("D　SÄTZE BAUEN", 24)
bf.ex("A2", "Construcción de oraciones", "Der dritte Advent ist am 13. Dezember.", "Sujeto–verbo–objeto",
      "der dritte Advent / ist / am 13. Dezember → ___", instr="Ordena", size=20.5, gap=3)
bf.ex("A2", "Construcción de oraciones", "Wir zünden am Sonntag die dritte Kerze an.", "separable: an-",
      "wir / zünden / die dritte Kerze / am Sonntag / an → ___", instr="Ordena", size=20.5, gap=3)
bf.ex("B1", "Construcción de oraciones", "Am 12. Dezember endet Chanukka.", "Verbo en 2.ª posición",
      "am 12. Dezember / endet / Chanukka → ___", instr="Ordena", size=20.5, gap=3)
bf.ex("B1", "Construcción de oraciones", "Die Familie geht am Sonntag auf den Weihnachtsmarkt.", "Sujeto–verbo–objeto",
      "die Familie / geht / am Sonntag / auf den Weihnachtsmarkt → ___", instr="Ordena", size=20.5, gap=3)

# ---- E. paraphrase (Umschreiben) ----
bf.head("E　SÄTZE UMSCHREIBEN", 24)
bf.ex("A2", "Reescritura", "Am 13. Dezember ist der dritte Advent.", "El tiempo primero",
      "Der dritte Advent ist am 13. Dezember. (Beginnen Sie mit „Am 13. Dezember ...“)", instr="Reescribe", size=20.5, gap=3)
bf.ex("A2", "Reescritura", "Am 12. Dezember endet Chanukka.", "El tiempo primero",
      "Chanukka endet am 12. Dezember. (Beginnen Sie mit „Am 12. Dezember ...“)", instr="Reescribe", size=20.5, gap=3)
bf.ex("B1", "Reescritura", "Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent.", "Activa: el Estado baja el impuesto sobre la electricidad",
      "Die Stromsteuer wird 2027 auf 0,1 Cent gesenkt. (Schreiben Sie den Satz im Aktiv.)", instr="Reescribe", size=20.5, gap=3)
bf.ex("B1", "Reescritura", "Am 1. Januar 2027 kostet das Deutschlandticket 66,80 Euro.", "El tiempo primero",
      "Das Deutschlandticket kostet ab 1. Januar 2027 66,80 Euro. (Beginnen Sie mit „Am 1. Januar 2027 ...“)", instr="Reescribe", size=20.5, gap=3)

# ---- F. matching ----
bf.head("F　WÖRTER PAAREN", 24, gap=5)
bf.match_set("B1", "Emparejamiento",
             ["der Adventskranz", "das Lichterfest", "der Schamasch", "das Deutschlandticket"],
             ["die monatliche Fahrkarte für ganz Deutschland",
              "der Kranz mit vier Kerzen",
              "ein Fest mit vielen Kerzen",
              "die neunte Kerze der Chanukkia"],
             ["b", "c", "d", "a"],
             ["Corona: b", "Fiesta: c", "9.ª vela: d", "Billete: a"],
             instr="Relaciona", gap=0)

# ---- G. dialogue ----
ddefs = [
    ("A2", "A", "zünde 1.ª persona"),
    ("A2", "B", "machst 2.ª persona"),
    ("A2", "A", "warte 1.ª persona"),
    ("B1", "A", "backe 1.ª persona"),
    ("A2", "A", "gehe 1.ª persona"),
]
dnums = [reg_ex(lv, "Diálogo", k, nt) for lv, k, nt in ddefs]
bf.head("G　DIALOG", 24, gap=5)
badge_strip(bf, [(lv, n) for n, (lv, _k, _nt) in zip(dnums, ddefs)], gap=3)
bf.para(f"— Hallo, Lena! Zündest du die dritte Kerze an? — Ja, am Sonntag! Am 13. Dezember ({dnums[0]})___ ich die dritte Kerze an. — Und was ({dnums[1]})___ du am Mittwoch, dem 2. Dezember? — Ich ({dnums[2]})___ auf Spotify Wrapped. — Und am Freitag? — Da ({dnums[3]})___ ich Lussekatter für das Luciafest. — Und am Sonntag? — Da ({dnums[4]})___ ich auf den Weihnachtsmarkt und trinke einen Glühwein.", 19.5, gap=3)
bf.bridge("Opciones:", gap=3)
for n, opts in zip(dnums, [
    "A. zünde · B. zündest · C. zünden",
    "A. mache · B. machst · C. macht",
    "A. warte · B. wartest · C. wartet",
    "A. backe · B. backst · C. backt",
    "A. gehe · B. gehst · C. geht",
]):
    bf.para(f"{n}. {opts}", 18.5, "sans", False, INK, 1.32, 0)
bf.end_report()

# ---- P8 image: football 1905, col 3 below the battery ----
wy = 1650
iy8 = bf.y + 12
ih8 = min(140, (wy - 14) - (iy8 + 72))
print("P8 image height", ih8)
image(p, "fussball1905.jpg", COLX[3], iy8, CW, ih8)
cy8 = caption(p, COLX[3], iy8 + ih8, CW,
              "Fußball 1905: Schweiz gegen Frankreich.",
              "Foto: unbekannter Fotograf, 1905 — public domain")
print("P8 battery ends col3", bf.y, "| image ends", cy8)

# ---- writing strip ----
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Redacción", "offene Aufgabe", "evaluar libremente")
wx, ww = span_x(0, 2)
chip(p, wx, wy, "B1")
p.text(wx + 72, wy + 26, "H　SCHREIBEN", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Schreiben Sie einen kurzen Text (80 bis 100 Wörter): «Meine Woche im Advent». Erzählen Sie: Welche Kerzen zünden Sie an? Welche Spiele schauen Sie? Mit wem? Schreiben Sie auch einen Satz über den Haushalt oder die Stromsteuer! Die besten Texte drucken wir in VOL.8 (Seite 7, «Leserbriefe»).", 21.5, "serif", False, INK, ww, 1.45)
mx2, mw2 = span_x(2, 2)
MUSTER_TEXT = ("In dieser Woche zünde ich die dritte Kerze an. Am Sonntag, dem 13. Dezember, ist dritter Advent und Luciafest. "
 "Am Samstag, dem 12. Dezember, endet Chanukka. Am Dienstag, dem 8. Dezember, spielt Deutschland gegen die Slowakei. "
 "Am Freitag, dem 11. Dezember, beginnt die Darts-WM. Am Sonntag, dem 13. Dezember, spielt Hoffenheim gegen Bayern. "
 "Am Mittwoch, dem 2. Dezember, kommt voraussichtlich Spotify Wrapped. Am Freitag, dem 27. November, beschloss der Bundestag "
 "den Haushalt: 555,94 Milliarden Euro. Die Stromsteuer sinkt 2027 für ein Jahr, das finde ich gut. Am Sonntag stelle ich "
 "Kerzen auf den Tisch. Am Abend trinke ich warmen Glühwein.")
# box height from the measured line count: the fixed 300px box let the last
# line ("Glühwein.") cross the keys rule (occlusion LINEX, 2026-11-30).
_muster_lines = len(wrap(MUSTER_TEXT, "serif", False, 21, mw2 - 44))
_mbox_h = 74 + _muster_lines * 21 * 1.42 + 26
p.rect(mx2, wy, mw2, _mbox_h, fill=BOX)
p.text(mx2 + 22, wy + 38, "MUSTER　Texto modelo (100 palabras)", 23, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 74, MUSTER_TEXT, 21, "serif", False, INK, mw2 - 44, 1.42)

# ---- keys ----
ky = wy + _mbox_h + 20
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANTWORTEN　TODAS LAS RESPUESTAS CON NOTAS BREVES (PÁGINAS 1–8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— PÁGINA {pg} —", 16, "sans", True, OLIVE, 1.28, 2)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"]:
            s += f" ({e['note']})"
        parts.append(s)
    kf.para(" · ".join(parts), 13.0, "sans", False, INK, 1.22, 6)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-uebungen.svg")
print("P8 saved, TOTAL exercises:", len(REG))
