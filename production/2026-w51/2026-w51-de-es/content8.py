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
    ("A2", "A", "zündet … an 3. Person"),
    ("A2", "A", "entscheidet 3. Person"),
    ("A2", "A", "trinkt 3. Person"),
    ("A2", "B", "schaut 3. Person"),
    ("A2", "A", "beginnt 3. Person"),
    ("A2", "A", "spielt 3. Person"),
    ("A2", "A", "gilt 3. Person"),
    ("A2", "B", "denkt … nach 3. Person"),
]
cnums = [reg_ex(lv, "Texto con huecos", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　LÜCKENTEXT", 24)
bf.para(f"Lena freut sich auf die vierte Adventswoche. Am Sonntag ({cnums[0]})___ sie die vierte Kerze an. Am Freitag ({cnums[1]})___ der Bundesrat über die Pflege. Am Samstag ({cnums[2]})___ sie einen Glühwein auf dem Weihnachtsmarkt. Am Freitag ({cnums[3]})___ sie die Darts-WM im Fernsehen: Martin Schindler gegen Vandenbogaerde. Am Freitag ({cnums[4]})___ der 14. Spieltag: Bayern gegen Bremen. Am Samstag ({cnums[5]})___ Leipzig gegen Dortmund. Im Januar ({cnums[6]})___ die Pflegereform — Lena ({cnums[7]})___ über die Rente nach. Am Mittwoch kam Spotify Wrapped.", 19.5)
bf.bridge("Opciones:")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. zündet … an · B. zünden … an · C. zündete … an",
    "A. entscheidet · B. entscheiden · C. entschied",
    "A. trinkt · B. trinken · C. trank",
    "A. sehen · B. schaut · C. sah",
    "A. beginnt · B. beginnen · C. begann",
    "A. spielt · B. spielen · C. spielte",
    "A. gilt · B. gelten · C. galt",
    "A. denken · B. denkt · C. dachte",
]):
    badge_opt(bf, lv, n, opts)

# ---- B. general MC ----
bf.head("B　WISSENSFRAGEN", 24)
bf.ex("B1", "Opción múltiple", "B", "20. Dezember",
      "Der vierte Advent ist am... A. 6. Dezember · B. 20. Dezember · C. 13. Dezember", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "C", "21. Dezember",
      "Die Wintersonnenwende ist am... A. 20. Dezember · B. 24. Dezember · C. 21. Dezember", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "B", "4,60 Euro",
      "Glühwein kostet im Schnitt... A. 3 Euro · B. 4,60 Euro · C. 7,50 Euro", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "Adventskranz hat vier Kerzen",
      "Wie viele Kerzen hat ein Adventskranz? A. drei · B. vier · C. 24", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "B", "18. Dezember",
      "Der Bundesrat entscheidet über die Pflege am... A. 11. Dezember · B. 18. Dezember · C. 1. Januar", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "39 von 83 Sitzen",
      "Die AfD hat in Sachsen-Anhalt... A. 42 Sitze · B. 39 von 83 Sitzen · C. 5 Sitze", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "B", "29:23",
      "Deutschland gewann bei der Handball-EM gegen Schweden... A. 33:13 · B. 29:23 · C. 22:22", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "2. Dezember",
      "Spotify Wrapped 2026 erschien am... A. 1. Dezember · B. 2. Dezember · C. 13. Dezember", size=20.5, gap=3)

# ---- C. reading ----
bf.head("C　LESEVERSTEHEN", 24)
bf.para("Familie Berger aus Stuttgart hat eine volle vierte Adventswoche. Am Sonntag, dem 20. Dezember, zündet die Familie die vierte Kerze an. Am Freitag, dem 18. Dezember, entscheidet der Bundesrat über die Pflege. Am Samstag, dem 19. Dezember, spielt Pietreczko gegen Klose bei der Darts-WM. Am Sonntag, dem 20. Dezember, ist das Handball-Finale. Am Mittwoch, dem 2. Dezember, kam Spotify Wrapped. „Eine schöne, volle Woche“, sagt Frau Berger.", 19.5)
bf.ex("B1", "Opción múltiple", "A", "vierte Kerze",
      "Was zündet die Familie am Sonntag, dem 20. Dezember, an? A. die vierte Kerze · B. den Adventskalender · C. einen Weihnachtsbaum", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "18. Dezember",
      "Wann entscheidet der Bundesrat über die Pflege? A. am 11. Dezember · B. am 18. Dezember · C. am 1. Januar", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "Darts-WM",
      "Was schaut die Familie am Samstag? A. Leipzig gegen Dortmund · B. die Darts-WM · C. die Handball-EM", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "A", "„Schöne, volle Woche“",
      "Was sagt Frau Berger über die Woche? A. „Eine schöne, volle Woche.“ · B. „Eine lange Woche.“ · C. „Eine kalte Woche.“", size=20.5, gap=3)

# ---- D. sentence building ----
bf.head("D　SÄTZE BAUEN", 24)
bf.ex("A2", "Construcción de oraciones", "Der vierte Advent ist am 20. Dezember.", "Subjekt-Verb-Objekt",
      "der vierte Advent / ist / am 20. Dezember → ___", instr="Ordena", size=20.5, gap=3)
bf.ex("A2", "Construcción de oraciones", "Wir zünden am Sonntag die vierte Kerze an.", "trennbar: an-",
      "wir / zünden / die vierte Kerze / am Sonntag / an → ___", instr="Ordena", size=20.5, gap=3)
bf.ex("B1", "Construcción de oraciones", "Am 21. Dezember ist die Wintersonnenwende.", "Verb an 2. Stelle",
      "am 21. Dezember / ist / die Wintersonnenwende → ___", instr="Ordena", size=20.5, gap=3)
bf.ex("B1", "Construcción de oraciones", "Die Familie geht am Sonntag auf den Weihnachtsmarkt.", "Subjekt-Verb-Objekt",
      "die Familie / geht / am Sonntag / auf den Weihnachtsmarkt → ___", instr="Ordena", size=20.5, gap=3)

# ---- E. paraphrase (Umschreiben) ----
bf.head("E　SÄTZE UMSCHREIBEN", 24)
bf.ex("A2", "Reescritura", "Am 20. Dezember ist der vierte Advent.", "Zeit zuerst",
      "Der vierte Advent ist am 20. Dezember. (Beginnen Sie mit „Am 20. Dezember ...“)", instr="Reescribe", size=20.5, gap=3)
bf.ex("A2", "Reescritura", "Am 21. Dezember ist die Wintersonnenwende.", "Zeit zuerst",
      "Die Wintersonnenwende ist am 21. Dezember. (Beginnen Sie mit „Am 21. Dezember ...“)", instr="Reescribe", size=20.5, gap=3)
bf.ex("B1", "Reescritura", "Über die Pflege wird am 18. Dezember vom Bundesrat entschieden.", "Passiv: wird + entschieden",
      "Der Bundesrat entscheidet am 18. Dezember über die Pflege. (Schreiben Sie den Satz im Passiv.)", instr="Reescribe", size=20.5, gap=3)
bf.ex("B1", "Reescritura", "Am 1. Januar 2027 gilt die Pflegereform.", "Zeit zuerst",
      "Die Pflegereform gilt ab 1. Januar 2027. (Beginnen Sie mit „Am 1. Januar 2027 ...“)", instr="Reescribe", size=20.5, gap=3)

# ---- F. matching ----
bf.head("F　WÖRTER PAAREN", 24, gap=5)
bf.match_set("B1", "Emparejamiento",
             ["der Adventskranz", "der Entlastungsbetrag", "die Wintersonnenwende", "der Preisdeckel"],
             ["der kürzeste Tag des Jahres",
              "der Kranz mit vier Kerzen",
              "ein höchster Preis",
              "Geld für Alltagshilfen"],
             ["b", "d", "a", "c"],
             ["Kranz: b", "Geld: d", "kürzester Tag: a", "höchster Preis: c"],
             instr="Relaciona", gap=0)

# ---- G. dialogue ----
ddefs = [
    ("A2", "A", "zünde 1. Person"),
    ("A2", "B", "machst 2. Person"),
    ("A2", "A", "warte 1. Person"),
    ("B1", "A", "trinke 1. Person"),
    ("A2", "A", "schaue 1. Person"),
]
dnums = [reg_ex(lv, "Diálogo", k, nt) for lv, k, nt in ddefs]
bf.head("G　DIALOG", 24, gap=5)
badge_strip(bf, [(lv, n) for n, (lv, _k, _nt) in zip(dnums, ddefs)], gap=3)
bf.para(f"— Hallo, Lena! Zündest du die vierte Kerze an? — Ja, am Sonntag! Am 20. Dezember ({dnums[0]})___ ich die vierte Kerze an. — Und was ({dnums[1]})___ du am Freitag, dem 18. Dezember? — Ich ({dnums[2]})___ auf das Handball-Halbfinale. — Und am Samstag? — Da ({dnums[3]})___ ich einen Glühwein auf dem Weihnachtsmarkt. — Und am Samstagabend? — Da ({dnums[4]})___ ich Leipzig gegen Dortmund.", 19.5, gap=3)
bf.bridge("Opciones:", gap=3)
for n, opts in zip(dnums, [
    "A. zünde · B. zündest · C. zünden",
    "A. mache · B. machst · C. macht",
    "A. warte · B. wartest · C. wartet",
    "A. trinke · B. trinkst · C. trinkt",
    "A. schaue · B. schaust · C. schaut",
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
reg_ex("B1", "Redacción", "offene Aufgabe", "frei bewerten")
wx, ww = span_x(0, 2)
chip(p, wx, wy, "B1")
p.text(wx + 72, wy + 26, "H　SCHREIBEN", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Schreiben Sie einen kurzen Text (80 bis 100 Wörter): «Meine Woche vor Weihnachten». Erzählen Sie: Welche Kerzen zünden Sie an? Welche Spiele schauen Sie? Mit wem? Schreiben Sie auch einen Satz über die Pflege oder die Rente! Die besten Texte drucken wir in VOL.9 (Seite 7, «Leserbriefe»).", 21.5, "serif", False, INK, ww, 1.45)
mx2, mw2 = span_x(2, 2)
MUSTER_TEXT = ("In dieser Woche zünde ich die vierte Kerze an. Am Sonntag, dem 20. Dezember, ist vierter Advent. Am Freitag, dem 18. Dezember, entscheidet der Bundesrat über die Pflege. Am Dienstag, dem 8. Dezember, wählt Sachsen-Anhalt einen neuen Ministerpräsidenten. Am Freitag, dem 11. Dezember, beginnt die Darts-WM. Am Samstag, dem 19. Dezember, spielt Pietreczko gegen Klose. Am Sonntag, dem 20. Dezember, ist das Handball-Finale. Am Mittwoch, dem 2. Dezember, kam Spotify Wrapped. Am Freitag, dem 18. Dezember, spielt Bayern gegen Bremen. Am Samstag, dem 19. Dezember, spielt Leipzig gegen Dortmund. Die Pflegereform gilt ab Januar 2027. Am Abend trinke ich Glühwein.")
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
    kf.para(f"— SEITE {pg} —", 17, "sans", True, OLIVE, 1.28, 2)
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
